"""Complete source-scoped table/appendix and Schema coverage links after schema_alignment."""
from collections import Counter,defaultdict
from contextlib import closing
from pathlib import Path
import json
import re
import sqlite3
import schema_alignment as a

BASE=a.BASE
SCHEMA="""
CREATE TABLE IF NOT EXISTS schema_pair_link(
 application TEXT REFERENCES schema_case,field TEXT,code TEXT,document TEXT,page INTEGER,line INTEGER,
 front TEXT,rear TEXT,sources TEXT,qualification TEXT,state TEXT,
 PRIMARY KEY(application,field,code,document,page,line));
CREATE TABLE IF NOT EXISTS schema_profile_page(
 document TEXT,page INTEGER,selector TEXT,sources TEXT,PRIMARY KEY(document,page));
CREATE TABLE IF NOT EXISTS schema_profile_value(
 document TEXT,page INTEGER,code TEXT,ordinal INTEGER,value TEXT,sources TEXT,
 PRIMARY KEY(document,page,code,ordinal));
CREATE TABLE IF NOT EXISTS schema_profile_link(
 application TEXT REFERENCES schema_case,field TEXT,code TEXT,document TEXT,page INTEGER,ordinal INTEGER,
 state TEXT,note_de TEXT,PRIMARY KEY(application,field,code,document,page,ordinal));
CREATE TABLE IF NOT EXISTS schema_technical_value(
 item INTEGER,document TEXT,page INTEGER,table_id TEXT,row_index INTEGER,field TEXT,literal TEXT,
 structured TEXT,lines TEXT,bbox TEXT,scope TEXT,
 PRIMARY KEY(item,field));
CREATE TABLE IF NOT EXISTS schema_visual_review(
 document TEXT,page INTEGER,kind TEXT,source_sha256 TEXT,regions TEXT,result TEXT,
 PRIMARY KEY(document,page,kind));
CREATE TABLE IF NOT EXISTS schema_namespace_review(
 document TEXT PRIMARY KEY,namespace TEXT,code_form TEXT,source TEXT,reason TEXT);
"""
def numbered_clauses(src,out):
    definitions={}
    cases=[
      ('51072502.pdf','1',1,[31,32,33,34,35,36]),
      ('51072502.pdf','2',1,[37]),
      ('51072501.pdf','1',2,[19,20,21,22,23,24]),
      ('51072501.pdf','2',2,[25]),
      ('575125101.pdf','1',1,[60,61,62,63,64,65]),
      ('575125101.pdf','2',1,[67]),
      ('575125101.pdf','33',2,[8,9,10]),
    ]
    for name,code,page,seqs in cases:
        doc=src.execute('SELECT id FROM web_document WHERE name=?',(name,)).fetchone()[0]
        proofs=[a.line(src,src.execute('SELECT * FROM block WHERE document=? AND page=? AND seq=?',(doc,page,n)).fetchone()) for n in seqs]
        literal=a.norm(' '.join(v['literal'] for v in proofs))
        assert literal.startswith(code+')')
        definitions[doc,code]=(literal,proofs)
    for row in out.execute("SELECT c.* FROM schema_condition c JOIN schema_case x USING(application) WHERE x.document LIKE '0c23de1a%' AND c.code IN ('*','1','2','33')"):
        definitions[json.loads(row['row_source'])['document'],row['code']]=(row['literal'],json.loads(row['sources']))
    for case in out.execute('SELECT * FROM schema_case').fetchall():
        fields=json.loads(case['fields'])
        for field in ('row_conditions','tire_conditions'):
            if field not in fields:continue
            source=fields[field]
            for code in set(re.findall(r'(?<![A-Za-z0-9])(\*|\d{1,2})\)',source['literal'])):
                if (case['document'],code) not in definitions:continue
                literal,proofs=definitions[case['document'],code]
                out.execute('INSERT OR REPLACE INTO schema_condition VALUES(?,?,?,?,?,?,?,?)',
                            (case['application'],field,code,'DOCUMENT_LOCAL_NUMBERED',
                             'document_local_numbered_clause_recovered',literal,a.j(proofs),a.j(source)))

def role_scope(src,out,doc):
    refs=out.execute('SELECT field,code,literal,sources FROM schema_condition WHERE application IN (SELECT application FROM schema_case WHERE document=?) ORDER BY code',(doc,)).fetchall()
    seen={r['code'] for r in refs}
    from schema_rules_runtime import namespace_contract
    family=out.execute('SELECT family FROM schema_document WHERE document=?',(doc,)).fetchone()[0]
    decision=namespace_contract(family,seen)
    if decision['namespace'] is None:
        raise ValueError('Namespace cannot be guessed from code spelling: '+doc+' '+a.j(decision))
    ns=decision['namespace'];form='+'.join(decision['code_forms']) or 'not_stated'
    proof=[dict(r) for r in refs if r['code'] in ('10B','11G','A06','A10','K1a','BF1')][:8]
    out.execute('INSERT OR REPLACE INTO schema_namespace_review VALUES(?,?,?,?,?)',
                (doc,ns,form,a.j(proof),'Namespace follows the known printed header family; lexical code forms are separate observations. Numeric spelling alone never overrides the semantic namespace. Meanings remain keyed by document, field and code. Annex issuer identification, where unavailable or conflicting, remains a separate source-context review; cited test laboratories are not automatically treated as annex issuer.'))
    out.execute('UPDATE schema_document SET namespace=? WHERE document=?',(ns,doc))
    out.execute('UPDATE schema_case SET namespace=? WHERE document=?',(ns,doc))
    out.execute('UPDATE schema_condition SET namespace=? WHERE application IN (SELECT application FROM schema_case WHERE document=?)',(ns,doc))

def split_printed_types(raw):
    rows=[];buffer='';depth=0
    for line in (raw or '').replace('\\n','\n').splitlines():
        text=line.strip()
        if not text:continue
        buffer+=text
        depth+=text.count('(')-text.count(')')
        if depth<=0:
            rows.append(buffer);buffer='';depth=0
    if buffer:rows.append(buffer)
    values=[]
    for row in rows:
        depth=0;token=''
        for c in row:
            if c=='(':depth+=1
            elif c==')':depth-=1
            if c in ',;' and depth==0:
                if a.norm(token):values.append(a.norm(token))
                token=''
            else:token+=c
        if a.norm(token):values.append(a.norm(token))
    return set(values)

def type_set(fields,pairs):
    if pairs:return {r['vehicle_type'] for r in pairs}
    if 'vehicle_type' in fields:return split_printed_types(fields['vehicle_type']['literal'])
    group=fields.get('vehicle_group',{}).get('literal','').replace('\\n','\n')
    lines=[a.norm(v) for v in group.splitlines() if a.norm(v)]
    for n,literal in enumerate(lines):
        marker=re.search(r'\be\d{1,2}\s*\*',literal)
        if marker and n:
            prefix=literal[:marker.start()].strip()
            candidate=prefix or lines[n-1]
            if candidate.count(')')>candidate.count('(') and n>=2:candidate=lines[n-2]+candidate
            return split_printed_types(candidate)
    return set()

_PAGE_GLYPHS={}
def profile_source_line(src,row):
    proof=a.line(src,row)
    if row['document']==a.CID or json.loads(row['bbox'])[0]>=27:return proof
    import zlib
    key=row['document'],row['page']
    if key not in _PAGE_GLYPHS:
        packed=src.execute('SELECT objects FROM page WHERE document=? AND number=?',key).fetchone()[0]
        _PAGE_GLYPHS[key]={g['seq']:g for g in json.loads(zlib.decompress(packed))['chars']}
    members=json.loads(zlib.decompress(row['members']))
    glyphs=sorted((_PAGE_GLYPHS[key][n] for n in members),key=lambda g:(g['bbox'][0],g['seq']))
    chars=[(c,g) for g in glyphs for c in g['text'] if not c.isspace()]
    if ''.join(c for c,g in chars)!=''.join(row['raw'].split()):return proof
    raw=[];kept=[];n=0
    for c in row['raw']:
        if c.isspace():raw.append(c);continue
        _,g=chars[n];n+=1
        if g['bbox'][2]>=27:raw.append(c);kept.append(g)
    if kept:
        proof['literal']=''.join(raw)
        proof['bbox']=a.j([min(g['bbox'][0] for g in kept),min(g['bbox'][1] for g in kept),max(g['bbox'][2] for g in kept),max(g['bbox'][3] for g in kept)])
    return proof

def profiles(src,out):
    for doc,page in src.execute('SELECT document,number FROM page'):
        rows=list(src.execute("SELECT * FROM block WHERE document=? AND page=? AND kind NOT LIKE 'ocr_%' ORDER BY seq",(doc,page)))
        lines=[profile_source_line(src,r) for r in rows]
        start=next((n for n,v in enumerate(lines) if a.norm(v['literal'])=='Fahrzeug:'),None)
        if start is None:continue
        selector={};proof=[];active=None;values=[]
        for line in lines[start+1:]:
            text=a.norm(line['literal'])
            if m:=re.match(r'^(Hersteller|Fahrzeugtyp|Genehm\.Nr\.|Handelsbez\.|Variante\(n\)):\s*(.*)',text):
                active=m[1];selector[active]=m[2];proof.append(line)
            elif active and text and not re.search(r'^(?:Nacharbeit|Aufweiten|Auflagen|von |bis |Achse|Im Bereich|um |\d{2}[A-Z]|x\s*=)',text):
                if re.fullmatch(r'[\d§*\s]+',text):continue
                if 'KBA' in text or 'Benannt' in text or 'Fahrtrichtung' in text:active=None;continue
                selector[active]+=' '+text;proof.append(line)
            else:active=None
            m=re.fullmatch(r'([A-Z0-9]{3})\s+x\s*=\s*(\d+)\s+[xy]\s*=\s*(\d+)\s+(?:(\d+)\s+)?(VA|HA)',text)
            if m:
                code,x,y,width,axle=m.groups()
                values.append((code,dict(x_mm=int(x),y_mm=int(y),widen_by_mm=int(width) if width else None,inspection_axle=axle),[line]))
        if selector.get('Fahrzeugtyp'):
            out.execute('INSERT INTO schema_profile_page VALUES(?,?,?,?)',(doc,page,a.j(selector),a.j(proof)))
            for code,value,proof in values:
                n=out.execute('SELECT count(*) FROM schema_profile_value WHERE document=? AND page=? AND code=?',(doc,page,code)).fetchone()[0]
                out.execute('INSERT INTO schema_profile_value VALUES(?,?,?,?,?,?)',(doc,page,code,n,a.j(value),a.j(proof)))
    # Preserve nonstandard coordinate ranges already read from physical cells.
    for table in ('rework_profile_value','rework_coordinate_range'):
        for r in src.execute('SELECT * FROM '+table):
            exists=out.execute('SELECT 1 FROM schema_profile_value WHERE document=? AND page=? AND code=?',(r['document'],r['page'],r['code'])).fetchone()
            if exists:continue
            values={k:r[k] for k in r.keys() if k.endswith('_mm') or k in ('inspection_axle','from_axis_label','to_axis_label')}
            proofs=[]
            for s in json.loads(r['sources']):
                proofs.append(dict(document=r['document'],page=r['page'],lines=a.j(s['lines']),bbox=a.j(s.get('bbox') or []),literal=s['literal']))
            out.execute('INSERT INTO schema_profile_value VALUES(?,?,?,?,?,?)',(r['document'],r['page'],r['code'],0,a.j(values),a.j(proofs)))

def technical(src,out):
    # Role binding alone is not application approval. Keep the exact physical row scope.
    fields={'wheel_variant','wheel_marking','centring_ring','wheel_bore','centring_ring_material',
            'wheel_load','rolling_circumference','manufacturing_date','offset','wheel_pcd','wheel_pcd_bore',
            'fastener','fastener_seat','fastener_shank','torque'}
    for r in out.execute('''SELECT f.*,i.document,i.page,i.lines,i.bbox,i.source_key
        FROM field_binding f JOIN inventory_item i ON i.id=f.item''').fetchall():
        if r['role'] not in fields:continue
        cell=src.execute('SELECT table_id FROM category_cell WHERE id=?',(r['source_key'],)).fetchone()
        if not cell:continue
        row=src.execute('SELECT min(row_index) FROM table_slot_verification WHERE table_id=? AND owner_cell_id=?',
                        (cell[0],r['source_key'])).fetchone()[0]
        text=r['literal'];value=dict(literal=text)
        if re.fullmatch(r'-?\d+(?:[,.]\d+)?',a.norm(text)):
            value['number']=float(a.norm(text).replace(',','.'))
        scope=out.execute('SELECT scope FROM scope_cell_role WHERE item=?',(r['item'],)).fetchone()
        out.execute('INSERT INTO schema_technical_value VALUES(?,?,?,?,?,?,?,?,?,?,?)',
                    (r['item'],r['document'],r['page'],cell[0],row,r['role'],text,a.j(value),r['lines'],r['bbox'],
                     scope[0] if scope else 'document_technical_row_application_scope_not_inferred'))

    key_value_technical(src,out)

def key_value_technical(src,out):
    labels=[(r'^geprüfte Radlast','tested_wheel_load'),(r'^zulässige Radlast','permitted_wheel_load'),
      (r'^(?:bei )?Reifenabrollumfang','test_rolling_circumference'),
      (r'^Lochkreisdurchmesser','wheel_pcd'),(r'^Lochzahl','bolt_count'),
      (r'^Mittenlochdurchmesser','wheel_bore'),(r'^Zentrierart','centring_type'),
      (r'^Rad.?Einpresstiefe|^Einpresstiefe|^Einpreßtiefe','offset'),
      (r'^Radgröße','rim_size'),(r'^Radausführungskennz','wheel_marking'),(r'^Radausführung','wheel_variant')]
    for table in src.execute('SELECT * FROM category_table'):
        if src.execute('SELECT count(DISTINCT col_index) FROM table_slot_verification WHERE table_id=?',(table['id'],)).fetchone()[0]!=2:continue
        byrow=defaultdict(dict)
        for r in src.execute("""SELECT s.row_index,s.col_index,c.* FROM table_slot_verification s
          JOIN table_cell_verification c ON c.cell_id=s.owner_cell_id WHERE s.table_id=?""",(table['id'],)):
            byrow[r['row_index']][r['col_index']]=r
        for n,cols in byrow.items():
            if set(cols)!={0,1} or cols[0]['cell_id']==cols[1]['cell_id']:continue
            left,right=cols[0],cols[1];label=a.norm(a.decode(left['raw'],table['document']))
            field=next((field for pattern,field in labels if re.search(pattern,label,re.I)),None)
            if not field:continue
            item=out.execute("SELECT id FROM inventory_item WHERE kind='table_cell' AND source_key=?",(right['cell_id'],)).fetchone()
            if not item:continue
            literal=a.decode(right['raw'],table['document']);value=dict(literal=literal,printed_heading=label,
              heading_source=dict(document=table['document'],page=table['page'],lines=left['lines'],bbox=left['bbox'],literal=label))
            if re.fullmatch(r'-?\d+(?:[,.]\d+)?',a.norm(literal)):value['number']=float(a.norm(literal).replace(',','.'))
            if field=='tested_wheel_load':
                notes=[]
                rows=list(src.execute('SELECT * FROM block WHERE document=? AND page=? ORDER BY seq',(table['document'],table['page'])))
                for i,r in enumerate(rows):
                    if not re.search(r'^\s*\*\).*Radlast',r['raw']):continue
                    for part in rows[i:i+4]:
                        notes.append(a.line(src,part))
                        if a.norm(part['raw']).endswith('.'):break
                value['qualification']=notes
            out.execute('INSERT OR IGNORE INTO schema_technical_value VALUES(?,?,?,?,?,?,?,?,?,?,?)',
              (item[0],table['document'],table['page'],table['id'],n,field,literal,a.j(value),right['lines'],right['bbox'],
               'printed_test_value_not_vehicle_approval' if field.startswith('test') else 'printed_technical_key_value_row'))

def pairs(src,out,case,conditions,tires):
    # This joins the printed reference code, rather than arbitrary front/rear rows.
    for condition in conditions:
        code=condition['code'];field=condition['field']
        for row in src.execute('SELECT * FROM staggered_tire_row WHERE document=? AND condition_code=?',(case['document'],code)):
            fronts=[row['front']];rear=json.loads(row['rear_options'])
            sources=[dict(document=row['document'],page=row['page'],lines=a.j([row['line']]),
                          bbox='[]',literal=row['literal'])]
            match=bool(tires.intersection(fronts+rear))
            state='current_size_appears_pair_other_vehicle_conditions_apply' if match else 'current_size_absent_pair_not_assigned'
            out.execute('INSERT OR IGNORE INTO schema_pair_link VALUES(?,?,?,?,?,?,?,?,?,?,?)',
                        (case['application'],field,code,row['document'],row['page'],row['line'],row['front'],a.j(rear),a.j(sources),
                         'Nur anwenden, wenn beide Größen im Fahrzeug-Verwendungsbereich stehen; Auflagenwortlaut, Reifenhersteller-/Fahrzeugeignung und achsweisen Profiltyp beachten.',state))
        for row in src.execute('SELECT * FROM labelled_tire_pair WHERE document=? AND code=?',(case['document'],code)):
            sources=[dict(document=row['document'],page=row['front_page'],lines=a.j([row['front_line']]),bbox=row['front_bbox'],literal=row['front']),
                     dict(document=row['document'],page=row['rear_page'],lines=a.j([row['rear_line']]),bbox=row['rear_bbox'],literal=row['rear'])]
            state='current_size_appears_pair_other_vehicle_conditions_apply' if tires.intersection([row['front'],row['rear']]) else 'current_size_absent_pair_not_assigned'
            out.execute('INSERT OR IGNORE INTO schema_pair_link VALUES(?,?,?,?,?,?,?,?,?,?,?)',
                        (case['application'],field,code,row['document'],row['front_page'],row['front_line'],row['front'],a.j([row['rear']]),
                         a.j(sources),row['qualification'],state))

def gap_matrix(src,out):
    count=lambda sql:out.execute(sql).fetchone()[0]
    records=[
      ('document_roles','Not compared to Schema','implemented',dict(documents=count('SELECT count(*) FROM schema_document')),
       'All 54 documents retained. 24 supporting report parts correctly have no vehicle application table.'),
      ('table_geometry','Capture already verified; no Schema-wide comparison','implemented',
       dict(tables=count('SELECT count(*) FROM schema_table_review'),application_tables=count("SELECT count(*) FROM schema_table_review WHERE family IS NOT NULL")),
       'Printed heading roles, physical tyre cells and shared-cell ownership compared across every captured table.'),
      ('font_application_loss','270 physical tyre cells had no application record','implemented',dict(restored=270),
       'Document-hash-limited CID mapping reused with original glyph/cell bounds. Original raw text retained.'),
      ('condition_namespace','No explicit Schema namespace on all cases','implemented',dict(documents=count('SELECT count(*) FROM schema_namespace_review')),
       'Table family and code namespace stored separately; clause lookup stays local to its source document.'),
      ('short_numbered_conditions','Numbered 1), 2), 33) clauses missing from most steel-wheel worksheets','implemented',
       dict(links=count("SELECT count(*) FROM schema_condition WHERE state='document_local_numbered_clause_recovered'")),
       'Explicit references in the source cell linked to same-document numbered paragraphs, including the separately paginated 33) continuation.'),
      ('absence_semantics','No Schema-wide distinction between missing value and absent information','implemented',
       dict(cases=count('SELECT count(*) FROM schema_case')),
       'Worksheet says not stated in the source field when absent. No missing bodywork entry is converted to no work required. Family-frequency percentages are not treated as current corpus coverage.'),
      ('canonical_condition_display','Worksheet used legacy clauses except Mazda','implemented',dict(links=count('SELECT count(*) FROM schema_condition')),
       'Complete audited clauses, continuations and row evidence used for display, including the newly decoded report.'),
      ('load_and_speed_indices','Suffix mostly stored within tyre literal','implemented',dict(tyres=count("SELECT count(*) FROM schema_value WHERE field='tire_specification'")),
       'Structured size, construction, load-index list and speed symbol retained separately; missing suffix is not invented.'),
      ('approval_extension_windows','Conditions shown mainly as unstructured text','implemented',dict(windows=count("SELECT count(*) FROM schema_value WHERE field='approval_extension_window'")),
       'Explicit ab/bis operators and complete approval token recorded per source field. Search remains a base-number lookup; no automatic eligibility claim.'),
      ('power_lists','Power literal not uniformly typed','implemented',dict(values=count("SELECT count(*) FROM schema_value WHERE field='engine_power_kw'")),
       'Lists remain lists, not continuous min/max ranges. Empty values remain absent with their source cell.'),
      ('family_c_identity','True type/approval block not available in worksheet summary','implemented',
       dict(pairs=count('SELECT count(*) FROM schema_type_approval')),
       'Typ(en) marker and printed approval anchor preserve national approvals L765/L766; trade-name chassis text is not used as type identity.'),
      ('inline_tire_condition_scope','23 inline tyre subrecords hidden in block-level worksheet','implemented',
       dict(subrecords=count('SELECT count(*) FROM schema_inline_tire')),
       'Each tyre keeps its own following condition line and shared general conditions; no redistribution of all tyre conditions to each tyre.'),
      ('mixed_tire_pairs','Pairs extracted, not fully exposed with code/vehicle scope','implemented',
       dict(links=count('SELECT count(*) FROM schema_pair_link')),
       'Both table and vertical forms linked by the actual row condition code; current-size membership is separate from legal applicability.'),
      ('bodywork_profiles','Only selected profile rows joined to worksheet cases','implemented',
       dict(values=count('SELECT count(*) FROM schema_profile_value'),links=count('SELECT count(*) FROM schema_profile_link')),
       'Dimensions and inspection axle retained. Additional variant qualifiers remain explicit; no wheel mounting axle is inferred from bodywork VA/HA.'),
      ('technical_variant_data','Values captured in physical cells but unevenly structured/displayed','implemented',
       dict(values=count('SELECT count(*) FROM schema_technical_value')),
       'Variant, load, circumference, centring, manufacturing date and hardware kept with the physical technical row scope. Test/reference values are not vehicle approvals.'),
      ('document_metadata','Metadata spread across raw text and inventory roles','implemented',
       dict(values=count('SELECT count(*) FROM schema_document_fact')),
       'Report/approval/date/service and technical labelled literals indexed with page/line/bounds; absence not filled from filename.'),
      ('source_residuals','Known unresolved marks already recorded','retained_unresolved_from_source',
       dict(meaning=count("SELECT count(*) FROM native_line_final_scope WHERE scope_kind='unexpanded_printed_marker'")),
       'KUB expansion, unreadable handwriting/signature detail and unsupported applicability are not reconstructed from assumptions.'),
      ('torque_and_mounting_axle','Source-dependent ambiguity already recorded','retained_unresolved_from_source',
       dict(mazda=count('SELECT count(*) FROM mazda_torque_scope')),
       'Existing torque and axle audit decisions retained. New candidates distinguish explicit qualifiers and multiple values. Measurement and missing manufacturer instructions cannot be replaced by parsing.'),
    ]
    for rule,before,after,counts,why in records:
        out.execute('INSERT OR REPLACE INTO schema_gap_review VALUES(?,?,?,?,?)',(rule,before,after,a.j(counts),why))

def main():
    with closing(sqlite3.connect(a.SOURCE.as_uri()+'?mode=ro',uri=True)) as src,closing(sqlite3.connect(a.OUT)) as out:
        src.row_factory=out.row_factory=sqlite3.Row;out.execute('PRAGMA foreign_keys=ON');out.executescript(SCHEMA)
        with out:
            for t in ['schema_pair_link','schema_profile_link','schema_profile_value','schema_profile_page','schema_technical_value','schema_namespace_review']:
                out.execute('DELETE FROM '+t)
            numbered_clauses(src,out)
            for doc, in out.execute('SELECT document FROM schema_document').fetchall():role_scope(src,out,doc)
            profiles(src,out);technical(src,out)
            profile_rows=list(out.execute('SELECT * FROM schema_profile_value'))
            selectors={(r['document'],r['page']):dict(r) for r in out.execute('SELECT * FROM schema_profile_page')}
            for case in out.execute('SELECT * FROM schema_case').fetchall():
                fields=json.loads(case['fields'])
                known=list(out.execute('SELECT * FROM schema_type_approval WHERE application=?',(case['application'],)))
                types=type_set(fields,known)
                approvals=set(a.approval_literals(' '.join(v['literal'] for v in fields.values())))
                conditions=list(out.execute('SELECT * FROM schema_condition WHERE application=?',(case['application'],)))
                tires={json.loads(r[0])['size'] for r in out.execute("SELECT value FROM schema_value WHERE application=? AND field='tire_specification'",(case['application'],))}
                pairs(src,out,case,conditions,tires)
                for condition in conditions:
                    if 'Nacharbeitsprofile' not in condition['literal']:continue
                    for profile in profile_rows:
                        if profile['document']!=case['document'] or profile['code']!=condition['code']:continue
                        sheet=selectors.get((profile['document'],profile['page']))
                        if not sheet:continue
                        selector=json.loads(sheet['selector'])
                        ptypes=split_printed_types(selector.get('Fahrzeugtyp',''))
                        papprovals=set(a.approval_literals(selector.get('Genehm.Nr.','')))
                        if not {v.replace(' ','') for v in types}.intersection(v.replace(' ','') for v in ptypes):continue
                        if not {v.rsplit('*',1)[0].casefold() for v in approvals}.intersection(v.rsplit('*',1)[0].casefold() for v in papprovals):continue
                        variant=selector.get('Variante(n)','').strip()
                        state='printed_type_and_approval_variant_check_required' if variant or not approvals.intersection(papprovals) else 'printed_type_and_approval_match'
                        note=('Genehmigungsnachtrag und Profilbogen '+a.norm(variant)+'. Zusätzliche Merkmale am Fahrzeug abgleichen. ' if variant or not approvals.intersection(papprovals) else '')+'Die Achse bezeichnet die Radhausarbeit; daraus keine Reifenmontageachse ableiten.'
                        out.execute('INSERT INTO schema_profile_link VALUES(?,?,?,?,?,?,?,?)',
                                    (case['application'],condition['field'],condition['code'],profile['document'],profile['page'],profile['ordinal'],state,note))
            gap_matrix(src,out)
            for table in ['schema_pair_link','schema_profile_link','schema_technical_value']:
                assert not out.execute('PRAGMA foreign_key_check('+table+')').fetchall(),table
        result={t:out.execute('SELECT count(*) FROM '+t).fetchone()[0] for t in ['schema_namespace_review','schema_profile_page','schema_profile_value','schema_profile_link','schema_pair_link','schema_technical_value','schema_gap_review']}
        (BASE/'schema-completion-result.json').write_text(json.dumps(result,indent=2),encoding='utf8');print(a.j(result))

if __name__=='__main__':main()
