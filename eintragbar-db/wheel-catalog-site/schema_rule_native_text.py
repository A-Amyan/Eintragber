"""Explicit native sections, hardware statements and ordered text accounting."""
from collections import defaultdict,Counter
from contextlib import closing
import json,re,sqlite3
import schema_alignment as a
import schema_complete_relations as rel
import schema_structured_values as typed

SQL="""
CREATE TABLE IF NOT EXISTS schema_rule_native_section(
 document TEXT,page INTEGER,line INTEGER,field TEXT,literal TEXT,sources TEXT,state TEXT,
 PRIMARY KEY(document,page,line,field));
CREATE TABLE IF NOT EXISTS schema_rule_section_anchor(
 document TEXT,page INTEGER,line INTEGER,field TEXT,anchor TEXT,PRIMARY KEY(document,page,line,field));
CREATE TABLE IF NOT EXISTS schema_rule_hardware_statement(
 document TEXT,page INTEGER,line INTEGER,literal TEXT,value TEXT,sources TEXT,scope TEXT,
 PRIMARY KEY(document,page,line));
CREATE TABLE IF NOT EXISTS schema_rule_text_accounting(
 item INTEGER PRIMARY KEY,document TEXT,page INTEGER,lines TEXT,bbox TEXT,literal TEXT,
 physical_tables TEXT,semantic_fields TEXT,prior_state TEXT,prior_scope TEXT,state TEXT,reason TEXT);
"""
def native_sections(src,out):
    """Only explicit headings start a section; keep page/line proof per paragraph."""
    heads={'allgemeine hinweise':'general_notes','allgemeine anforderungen':'general_requirements',
           'hinweise für den fahrzeughalter':'vehicle_owner_section'}
    stops={'spezielle auflagen und hinweise','verwendungsbereich','radbefestigung',
           'technische angaben zu den sonderrädern','schlussbescheinigung','ergebnis der prüfungen','anlagen'}
    out.execute("DELETE FROM schema_general_note WHERE scope='explicit_heading_delimited_native_section'")
    for doc, in src.execute('SELECT id FROM web_document'):
        rows=[rel.profile_source_line(src,r) for r in src.execute(
          "SELECT * FROM block WHERE document=? AND kind NOT LIKE 'ocr_%' ORDER BY page,seq",(doc,))]
        active=None;proofs=[];anchor=None
        def flush():
            nonlocal proofs
            if not proofs:return
            bypage=defaultdict(list)
            for p in proofs:bypage[p['page']].append(p)
            for page,ps in bypage.items():
                line=min(json.loads(p['lines'])[0] for p in ps)
                literal='\n'.join(p['literal'].strip() for p in ps)
                out.execute('INSERT OR REPLACE INTO schema_rule_native_section VALUES(?,?,?,?,?,?,?)',
                  (doc,page,line,active,literal,a.j(ps),'explicit_heading_delimited_native_section'))
                out.execute('INSERT OR REPLACE INTO schema_rule_section_anchor VALUES(?,?,?,?,?)',
                  (doc,page,line,active,a.j(anchor)))
                ordinal=out.execute('SELECT coalesce(max(ordinal),-1)+1 FROM schema_general_note WHERE document=? AND page=?',(doc,page)).fetchone()[0]
                out.execute('INSERT INTO schema_general_note VALUES(?,?,?,?,?,?,?)',
                  (doc,page,ordinal,active,literal,a.j([anchor]+ps),'explicit_heading_delimited_native_section'))
            proofs=[]
        for p in rows:
            text=a.norm(p['literal']);lower=text.casefold().rstrip(':')
            if lower in heads:
                flush();active=heads[lower];anchor=p;continue
            if active and (lower in stops or lower.startswith('verwendungsbereich/') or re.match(r'^(?:gutachten|prüfbericht)\s+nr',lower)):
                flush();active=None
            if not active or not text:continue
            box=json.loads(p['bbox']) if isinstance(p['bbox'],str) else p['bbox']
            if box and (box[1]<110 and p['page']!=anchor['page'] or box[1]>785):continue
            if re.match(r'^(?:Hersteller|Teiletyp|Anlage-Nr|Seite|Nr\.|Gutachten|GUTACHTEN|Benannt unter|Technischer Dienst)\b',text):continue
            proofs.append(p)
        flush()

def unlabelled_safety_paragraphs(src,out):
    """Printed paragraph start, not a guessed global condition promotion."""
    for doc, in src.execute('SELECT id FROM web_document'):
        rows=[rel.profile_source_line(src,r) for r in src.execute(
          "SELECT * FROM block WHERE document=? AND page=1 AND kind NOT LIKE 'ocr_%' ORDER BY seq",(doc,))]
        for i,p in enumerate(rows):
            if not re.match(r'^Im Fahrzeug vorgeschriebene Fahrzeugsysteme',a.norm(p['literal'])):continue
            ps=[p]
            for nxt in rows[i+1:]:
                if not a.norm(nxt['literal']):break
                if re.match(r'^(?:Verwendungsbereich|Befestigungsteile|Anzugsmoment)',a.norm(nxt['literal'])):break
                ps.append(nxt)
                if a.norm(nxt['literal']).endswith('.'):break
            line=json.loads(p['lines'])[0];literal='\\n'.join(v['literal'] for v in ps)
            out.execute('INSERT OR REPLACE INTO schema_rule_native_section VALUES(?,?,?,?,?,?,?)',
              (doc,1,line,'vehicle_safety_systems_operation',literal,a.j(ps),'explicit_safety_paragraph_start'))
            existing=out.execute("SELECT 1 FROM schema_general_note WHERE document=? AND role='vehicle_safety_systems_operation' AND scope='explicit_safety_paragraph_start'",(doc,)).fetchone()
            if not existing:
                n=out.execute('SELECT coalesce(max(ordinal),-1)+1 FROM schema_general_note WHERE document=? AND page=1',(doc,)).fetchone()[0]
                out.execute('INSERT INTO schema_general_note VALUES(?,?,?,?,?,?,?)',
                  (doc,1,n,'vehicle_safety_systems_operation',literal,a.j(ps),'explicit_safety_paragraph_start'))

def hardware_statements(src,out):
    # Captures the complete printed selector too; never assigns a hardware option
    # to a vehicle merely because it is on the same page.
    for doc,page in src.execute('SELECT document,number FROM page'):
        rows=[rel.profile_source_line(src,r) for r in src.execute(
          "SELECT * FROM block WHERE document=? AND page=? AND kind NOT LIKE 'ocr_%' ORDER BY seq",(doc,page))]
        for i,p in enumerate(rows):
            text=a.norm(p['literal'])
            if not re.match(r'^Befestigungsteile\s*:',text):continue
            ps=[p]
            for nxt in rows[i+1:]:
                tx=a.norm(nxt['literal'])
                if not tx:break
                if re.match(r'^(?:Zubehör|Anzugsmoment|Befestigungsteile|Verkaufsbezeichnung|Fahrzeugtyp|Hersteller|Verwendungsbereich)\b',tx):break
                # Continuations only belong to this immediately preceding statement.
                if len(ps)>8:break
                ps.append(nxt)
            literal='\n'.join(x['literal'] for x in ps)
            v=typed.parse_hardware(literal)
            out.execute('INSERT INTO schema_rule_hardware_statement VALUES(?,?,?,?,?,?,?)',
              (doc,page,json.loads(p['lines'])[0],literal,a.j(v),a.j(ps),'printed_hardware_statement_selector_not_resolved'))

def text_accounting(src,out):
    table_by_page=defaultdict(list)
    for r in src.execute('SELECT id,document,page,bbox FROM category_table'):
        table_by_page[r['document'],r['page']].append((r['id'],json.loads(r['bbox'])))
    fields=defaultdict(set)
    def add(p,label):
        if not isinstance(p,dict) or not p.get('document') or not p.get('page'):return
        ns=p.get('lines',[])
        if isinstance(ns,str):
            try:ns=json.loads(ns)
            except (TypeError,ValueError):return
        for n in ns:fields[p['document'],p['page'],n].add(label)
    for table,column,label in [
      ('schema_document_section','sources','field'),('schema_rule_native_section','sources','field'),('schema_general_note','sources','role'),
      ('schema_condition','sources','field'),('schema_rule_document_metadata','source','field'),
      ('schema_rule_technical_cell','source','field'),('schema_rule_hardware_statement','sources',None)]:
        for r in out.execute('SELECT * FROM '+table):
            ps=json.loads(r[column]);ps=ps if isinstance(ps,list) else [ps]
            for p in ps:add(p,table+':'+(r[label] if label else 'hardware_statement'))
    for r in out.execute('SELECT * FROM schema_value'):add(dict(r),'schema_value:'+r['field'])
    for r in out.execute('''SELECT i.*,f.decoded_literal,x.review_state,x.scope prior_scope,x.reason prior_reason,

       n.field final_field,n.scope_kind final_scope,n.scope_detail final_detail FROM inventory_item i
       LEFT JOIN font_decoding f ON f.item=i.id LEFT JOIN item_scope_review x ON x.item=i.id
       LEFT JOIN native_line_final_scope n ON n.item=i.id WHERE i.kind='native_line' ORDER BY i.document,i.page,i.id'''):
        text=r['decoded_literal'] or r['literal'];box=json.loads(r['bbox']) if r['bbox'] else None
        tabs=[]
        if box:
            cx=(box[0]+box[2])/2;cy=(box[1]+box[3])/2
            tabs=[tid for tid,b in table_by_page[r['document'],r['page']] if b[0]<=cx<=b[2] and b[1]<=cy<=b[3]]
        ns=json.loads(r['lines']);assigned=sorted({f for n in ns for f in fields[r['document'],r['page'],n]})
        if r['final_field']:assigned.append('native_line_final_scope:'+r['final_field'])
        prior=r['final_scope'] or r['prior_scope'] or ''
        if assigned:
            state='source_field_references_indexed_scope_not_automatically_closed'
            reason='Native line is referenced by the listed semantic field records; candidate/conditional scope stays as stated by those records.'
        elif tabs:
            state='physical_table_membership_semantic_assignment_open'
            reason='Centre falls inside the named captured table; this physical membership alone does not prove semantic field ownership or row scope.'
        elif not a.norm(text):
            state='blank_layout'
            reason='Native line has no non-whitespace text; its source identity is retained.'
        elif prior:
            state='prior_review_preserved_no_new_closure'
            reason=r['final_detail'] or r['prior_reason'] or 'Existing source review retained; no independent semantic completion claimed.'
        else:
            state='ordered_text_rest_requires_source_role'
            reason='Outside captured tables and no typed source reference found; source role/application scope requires review.'
        out.execute('INSERT INTO schema_rule_text_accounting VALUES(?,?,?,?,?,?,?,?,?,?,?,?)',
          (r['id'],r['document'],r['page'],r['lines'],r['bbox'],text,a.j(tabs),a.j(assigned),
           r['review_state'],prior,state,reason))

def main():
    with closing(sqlite3.connect(a.SOURCE.as_uri()+'?mode=ro',uri=True)) as src,closing(sqlite3.connect(a.OUT)) as out:
        src.row_factory=out.row_factory=sqlite3.Row
        out.executescript(SQL)
        with out:
            out.execute('DELETE FROM schema_rule_section_anchor')
            out.execute('DELETE FROM schema_rule_native_section')
            out.execute("DELETE FROM schema_document_section WHERE field IN ('general_notes','general_requirements','vehicle_owner_section','vehicle_safety_systems_operation') AND state IN ('explicit_heading_delimited_native_section','explicit_safety_paragraph_start')")
            out.execute('DELETE FROM schema_rule_hardware_statement')
            out.execute('DELETE FROM schema_rule_text_accounting')
            for doc, in out.execute("SELECT document FROM schema_document WHERE family IS NOT NULL").fetchall():rel.role_scope(src,out,doc)
            native_sections(src,out);unlabelled_safety_paragraphs(src,out);hardware_statements(src,out);text_accounting(src,out)
        result=dict(hardware_statements=out.execute('SELECT count(*) FROM schema_rule_hardware_statement').fetchone()[0],
          native_sections=out.execute("SELECT count(*) FROM schema_general_note WHERE scope='explicit_heading_delimited_native_section'").fetchone()[0],
          text_states=dict(out.execute('SELECT state,count(*) FROM schema_rule_text_accounting GROUP BY state')))
        (a.BASE/'schema-audit/native-text-result.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf8')
        print(a.j(result))
if __name__=='__main__':main()


