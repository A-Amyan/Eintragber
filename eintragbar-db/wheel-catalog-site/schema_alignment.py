"""Schema-driven additive alignment of the frozen 54-document wheel corpus.
Never edits original PDFs, original wheel database or the captured source catalogue.
"""
from collections import Counter, defaultdict
from contextlib import closing
from hashlib import sha256
from pathlib import Path
import json
import re
import sqlite3
import zlib

BASE=Path(__file__).resolve().parent
ROOT=BASE.parent.parent
SOURCE=BASE/'wheel-catalog.sqlite'
OUT=BASE/'wheel-information-final-review.sqlite'
CID='ef03a89debfaeeaf2109b4d3c20d565a949a288dc52fb81dc81c067c4b3e7a03'
VERSION='schema-alignment-2026-11-05-v1'
TIRE=re.compile(r'(?<!\d)(?P<w>\d{3})/(?P<r>\d{2})\s*(?P<before>HR|VR|ZR|R)(?P<d>\d{2})(?P<c>C)?(?P<suffix>(?:\s*[- ]?\s*\d{2,3}(?:/\d{2,3})?[A-Z]?)?)(?=\s|;|$|\))')
APPROVAL=re.compile(r'\be\d{1,2}\*(?:KS)?\d{2,4}/\d+(?:/\d+)?\*\d+\*(?:\.\.|\d+(?:-\d+)?)',re.I)
CODE=re.compile(r'^\s*([0-9A-Z]{3})\)\s+')
def j(v):return json.dumps(v,ensure_ascii=False,separators=(',',':'))
def norm(v):return ' '.join((v or '').replace('\\n',' ').split())
def decode(text,doc):
    return re.sub(r'\(cid:(\d+)\)',lambda m:chr(int(m[1])+28),text or '') if doc==CID else text or ''
def role(text):
    from schema_rules_runtime import header_role
    return header_role(text)

SCHEMA="""
CREATE TABLE IF NOT EXISTS schema_source(
 name TEXT PRIMARY KEY,sha256 TEXT NOT NULL,version TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS schema_document(
 document TEXT PRIMARY KEY REFERENCES inventory_document,family TEXT,role TEXT,namespace TEXT,
 evidence TEXT NOT NULL,reason TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS schema_table_review(
 table_id TEXT PRIMARY KEY,document TEXT,page INTEGER,family TEXT,header_row INTEGER,
 roles TEXT NOT NULL,tire_cells INTEGER NOT NULL,disposition TEXT NOT NULL,reason TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS schema_case(
 application TEXT PRIMARY KEY,document TEXT REFERENCES inventory_document,page INTEGER,table_id TEXT,row_index INTEGER,
 new_kind TEXT NOT NULL,fields TEXT NOT NULL,model TEXT NOT NULL,make TEXT NOT NULL,
 tire TEXT NOT NULL,vehicle TEXT NOT NULL,search TEXT NOT NULL,namespace TEXT NOT NULL,note_de TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS schema_value(
 application TEXT REFERENCES schema_case,field TEXT,ordinal INTEGER,value TEXT NOT NULL,literal TEXT NOT NULL,
 document TEXT,page INTEGER,lines TEXT NOT NULL,bbox TEXT NOT NULL,state TEXT NOT NULL,
 PRIMARY KEY(application,field,ordinal));
CREATE TABLE IF NOT EXISTS schema_type_approval(
 application TEXT REFERENCES schema_case,ordinal INTEGER,vehicle_type TEXT NOT NULL,approval TEXT NOT NULL,
 document TEXT,page INTEGER,lines TEXT NOT NULL,bbox TEXT NOT NULL,literal TEXT NOT NULL,
 PRIMARY KEY(application,ordinal));
CREATE TABLE IF NOT EXISTS schema_inline_tire(
 application TEXT REFERENCES schema_case,ordinal INTEGER,tire TEXT,conditions TEXT,qualification TEXT,
 document TEXT,page INTEGER,lines TEXT,bbox TEXT,literal TEXT,PRIMARY KEY(application,ordinal));
CREATE TABLE IF NOT EXISTS schema_condition(
 application TEXT REFERENCES schema_case,field TEXT,code TEXT,namespace TEXT NOT NULL,state TEXT NOT NULL,
 literal TEXT NOT NULL,sources TEXT NOT NULL,row_source TEXT NOT NULL,
 PRIMARY KEY(application,field,code));
CREATE TABLE IF NOT EXISTS schema_torque_candidate(
 application TEXT REFERENCES schema_case,ordinal INTEGER,value_nm REAL,vehicle_types TEXT,
 qualification TEXT,document TEXT,page INTEGER,lines TEXT,bbox TEXT,literal TEXT,state TEXT,
 PRIMARY KEY(application,ordinal));
CREATE TABLE IF NOT EXISTS schema_hardware(
 application TEXT REFERENCES schema_case,ordinal INTEGER,document TEXT,page INTEGER,lines TEXT,bbox TEXT,
 literal TEXT,state TEXT,PRIMARY KEY(application,ordinal));
CREATE TABLE IF NOT EXISTS schema_document_fact(
 document TEXT REFERENCES inventory_document,field TEXT,page INTEGER,line INTEGER,literal TEXT,
 value TEXT,bbox TEXT,state TEXT,PRIMARY KEY(document,field,page,line));
CREATE TABLE IF NOT EXISTS schema_gap_review(
 rule TEXT PRIMARY KEY,before_state TEXT NOT NULL,after_state TEXT NOT NULL,counts TEXT NOT NULL,reason TEXT NOT NULL);
CREATE INDEX IF NOT EXISTS schema_cases_doc ON schema_case(document);
CREATE INDEX IF NOT EXISTS schema_values_field ON schema_value(field);
"""
def approval_literals(raw, national=False):
    from schema_rules_runtime import approvals
    return approvals(raw,national)

def cells(src,t):
    result=[]
    for row in src.execute("""SELECT v.row_index,v.col_index,c.id,c.raw,c.bbox,v.owner_cell_id
      FROM table_slot_verification v JOIN category_cell c ON c.id=v.owner_cell_id
      WHERE v.table_id=? ORDER BY v.row_index,v.col_index""",(t['id'],)):
        r=dict(row);r['raw']=decode(r['raw'],t['document']);result.append(r)
    return result

def classify(cs):
    for head in range(4):
        part=[c for c in cs if c['row_index']==head]
        roles={c['col_index']:role(c['raw']) for c in part}
        if 'power' in roles.values() and list(roles.values()).count('tire')==1 and ('identity' in roles.values() or 'trade_name' in roles.values()):
            texts=norm(' '.join(c['raw'] for c in part))
            family='C_motorleistung' if 'Motorleistung' in texts else 'B_handelsbezeichnung' if 'Handelsbezeichnung' in texts else 'A_fahrzeugtyp'
            return head,roles,family
    return None,{},None

def proof_cell(src,t,cell):
    row=src.execute('SELECT lines FROM table_cell_verification WHERE cell_id=?',(cell['id'],)).fetchone()
    return dict(document=t['document'],page=t['page'],lines=row[0],bbox=cell['bbox'],
                literal=cell['raw'],cell_id=cell['id'],method='verified_drawn_cell_and_document_specific_font_mapping' if t['document']==CID else 'verified_drawn_cell')

_CID_PAGE_GLYPHS={}
def line(src,row):
    literal=decode(row['raw'],row['document'])
    bbox=row['bbox']
    if row['document']==CID:
        page=row['page']
        if page not in _CID_PAGE_GLYPHS:
            packed=src.execute('SELECT objects FROM page WHERE document=? AND number=?',(CID,page)).fetchone()[0]
            _CID_PAGE_GLYPHS[page]={g['seq']:g for g in json.loads(zlib.decompress(packed))['chars']}
        members=json.loads(zlib.decompress(row['members']))
        glyphs=sorted((_CID_PAGE_GLYPHS[page][n] for n in members),key=lambda g:(g['bbox'][0],g['seq']))
        chars=[(c,g) for g in glyphs for c in g['text'] if not c.isspace()]
        assert ''.join(c for c,g in chars)==''.join(row['raw'].split())
        kept=[];raw=[];pos=0
        for c in row['raw']:
            if c.isspace():raw.append(c);continue
            _,g=chars[pos];pos+=1
            if g['bbox'][2]<27:
                assert all(x in '0123456789§*' for x in decode(g['text'],CID))
            else:
                raw.append(c);kept.append(g)
        literal=decode(''.join(raw),CID)
        if kept:bbox=j([min(g['bbox'][0] for g in kept),min(g['bbox'][1] for g in kept),max(g['bbox'][2] for g in kept),max(g['bbox'][3] for g in kept)])
    return dict(document=row['document'],page=row['page'],lines=j([row['seq']]),bbox=bbox,literal=literal)

def source_fragments(audit,definition):
    result=[]
    for entry in json.loads(definition):
        doc=entry['document']
        if entry.get('evidence'):
            for e in entry['evidence']:
                result.append(dict(document=doc,page=e['page'],lines=j([e['line']]),bbox=j(e['bbox']),literal=e['literal']))
        elif entry.get('source_items'):
            for item in entry['source_items']:
                r=audit.execute('SELECT * FROM inventory_item WHERE id=?',(item,)).fetchone()
                d=audit.execute('SELECT decoded_literal FROM font_decoding WHERE item=?',(item,)).fetchone()
                result.append(dict(document=doc,page=r['page'],lines=r['lines'],bbox=r['bbox'],literal=d[0] if d else r['literal']))
        elif entry.get('page') and entry.get('lines'):
            result.append(dict(document=doc,page=entry['page'],lines=j(entry['lines']),
                               bbox=j(entry.get('bbox') or []),literal=entry.get('literal','')))
            if entry.get('continuation'):
                e=entry['continuation']
                result.append(dict(document=doc,page=e['page'],lines=j(e['lines']),bbox=j(e.get('bbox') or []),literal=e.get('literal','')))
    return result

def reconstruct_cid_clauses(src):
    result={};current=None
    for row in src.execute('SELECT * FROM block WHERE document=? AND page BETWEEN 13 AND 18 ORDER BY page,seq',(CID,)):
        b=json.loads(row['bbox']);text=line(src,row)['literal'].strip()
        if b[1]<110 or b[1]>741 or re.search('Benannt unter|von der Benennungsstelle',text) or not text or re.fullmatch(r'[\d§*\s]+',text):continue
        if m:=CODE.match(text):
            current=m[1];result[current]=[]
        if current:result[current].append(line(src,row))
    return result

def parse_tire(text):
    results=[]
    matches=list(TIRE.finditer(norm(text)))
    for index,m in enumerate(matches):
        suffix=m['suffix'].strip(' -')
        li=re.match(r'^(\d{2,3})(?:/(\d{2,3}))?([A-Z])?$',suffix)
        valid_li=bool(li and all(50<=int(x)<=130 for x in li.groups()[:2] if x))
        following=m.string[m.end():matches[index+1].start() if index+1<len(matches) else len(m.string)]
        results.append(dict(size=f'{m["w"]}/{m["r"]}{m["before"]}{m["d"]}{m["c"] or ""}',
                            width=int(m['w']),ratio=int(m['r']),diameter=int(m['d']),
                            load_index=[int(x) for x in li.groups()[:2] if x] if valid_li else [],
                            suffix_state='typed' if valid_li else 'invalid_load_index_literal_preserved' if li else 'not_stated',
                            speed=li[3] if valid_li and li[3] else m['before'][0] if m['before'] in ('HR','VR') else None,
                            construction=m['before'],commercial=bool(m['c']),high_load=norm(m.string[:m.start()]).endswith('HL'),winter_marking='M+S' if re.search(r'^\s*M\+S\b',following) else None,literal=m[0]))
    return results

def addvalue(out,app,field,value,source,state='source_literal_bound'):
    n=out.execute('SELECT count(*) FROM schema_value WHERE application=? AND field=?',(app,field)).fetchone()[0]
    out.execute('INSERT INTO schema_value VALUES (?,?,?,?,?,?,?,?,?,?)',
                (app,field,n,j(value),source['literal'],source['document'],source['page'],
                 source['lines'],source.get('bbox') or '[]',state))

def c_types(src,t):
    # Printed Typ(en) marker anchors the block. National approvals stay approvals.
    rows=list(src.execute('SELECT * FROM block WHERE document=? AND page=? ORDER BY seq',(t['document'],t['page'])))
    # Anchor to the native Motorleistung header belonging to this physical table.
    # The free Typ(en) block may lie below the drawn frame's upper edge.
    header_lines=set()
    for cell in cells(src,t):
        if 'Motorleistung' not in cell['raw']:continue
        header_lines.update(json.loads(proof_cell(src,t,cell)['lines']))
    anchors=[r['seq'] for r in rows if r['seq'] in header_lines and 'Motorleistung' in r['raw']]
    if not anchors:return []
    header_seq=min(anchors)
    markers=[r for r in rows if 'Typ(en):' in r['raw'] and r['seq']<header_seq]
    if not markers:return []
    start=markers[-1]['seq'];found=[]
    for r in rows:
        if r['seq']<=start:continue
        text=norm(r['raw'])
        m=re.fullmatch(r'(.+?)\s+((?:e\d+\*\S+)|(?:[A-Z]\d{3}))',text)
        if not m:
            if text:break
            continue
        found.append((m[1],m[2],line(src,r)))
    return found

def models(src,t,fields):
    top=json.loads(t['bbox'])[1]
    header=None
    for r in src.execute('SELECT * FROM block WHERE document=? AND page=? ORDER BY seq',(t['document'],t['page'])):
        text=decode(r['raw'],t['document'])
        if json.loads(r['bbox'])[3]<=top+1 and (m:=re.search(r'Verkaufsbezeichnung\s*:\s*(.+)',text,re.I)):
            header=(m[1].strip(),line(src,r))
    group=fields.get('vehicle_group',{}).get('literal','')
    trade=fields.get('trade_name',{}).get('literal','')
    model=group.splitlines()[0].strip() if group else trade.splitlines()[0].strip() if trade else header[0] if header else 'Typ '+norm(fields.get('vehicle_type',{}).get('literal',''))
    make=re.match(r'^(VW|Volkswagen|Audi|BMW|Mini|Skoda|Škoda|Seat|Cupra|Toyota|Lexus|Mazda|Subaru|Ford|Jaguar|Land Rover|Range Rover|Volvo|Mercedes(?:-Benz)?|Dacia|Renault|Citro[eë]n|Peugeot|Fiat|Alfa Romeo|Opel|Vauxhall|Hyundai|Kia|Mitsubishi|Suzuki|Honda|Nissan|Jeep|Aiways|Rover|Tesla|Smart|Chevrolet|Chrysler|Dodge|DS|MG)(?=\s|,|$)',model,re.I)
    return model,('VW' if make and make[1].upper()=='VOLKSWAGEN' else make[1].upper() if make else ''),header

def printed_make(src,t,fields):
    tire=fields.get('tire') or fields.get('tire_with_conditions')
    point=(t['page'],min(json.loads(tire['lines']))) if tire else (t['page'],100000)
    chosen=None
    for row in src.execute('SELECT * FROM block WHERE document=? ORDER BY page,seq',(t['document'],)):
        if (row['page'],row['seq'])>=point:break
        text=decode(row['raw'],t['document'])
        m=re.search(r'Verwendungsbereich/Fz-Hersteller\s*:\s*(.+)',text,re.I)
        if m:
            name=norm(m[1]).split(',')[0]
            name=re.sub(r'\s*\([^)]*\)$','',name).strip()
            chosen=(name.upper(),line(src,row))
    return chosen

def cid_torque(src,app,fields,out):
    application=fields.get('tire') or fields['tire_with_conditions']
    seq=min(json.loads(application['lines']))
    point=(application['page'],seq)
    groups=[];group=None
    for r in src.execute('SELECT * FROM block WHERE document=? ORDER BY page,seq',(CID,)):
        text=norm(decode(r['raw'],CID))
        if 'Anzugsmoment der Befestigungsteile' in text:
            group=dict(start=(r['page'],r['seq']),rows=[]);groups.append(group)
        if group and (m:=re.search(r'\b(\d{2,3})\s*Nm\b(.*)',text)):
            tail=m[2];selector=re.search(r'für\s+Typ\s*:\s*(.*)',tail)
            types=[norm(v) for v in selector[1].split(';') if norm(v)] if selector else []
            qualification=tail[:selector.start()].strip(' :') if selector else tail.strip()
            group['rows'].append((int(m[1]),types,qualification,line(src,r)))
    eligible=[g for g in groups if g['start']<point]
    if not eligible:return
    group=eligible[-1]
    types={norm(v) for v in fields['vehicle_type']['literal'].splitlines() if norm(v)}
    selected=[v for v in group['rows'] if not v[1] or types.intersection(v[1])]
    for i,(value,selectors,qualification,proof) in enumerate(selected):
        state='type_and_hardware_qualification_requires_check' if qualification or len({v[0] for v in selected})>1 else 'printed_type_or_section_value'
        out.execute('INSERT INTO schema_torque_candidate VALUES(?,?,?,?,?,?,?,?,?,?,?)',
                    (app,i,value,j(selectors),qualification,proof['document'],proof['page'],proof['lines'],proof['bbox'],proof['literal'],state))
    # Select hardware within the same printed manufacturer section, not merely the nearest paragraph.
    rows=list(src.execute('SELECT * FROM block WHERE document=? ORDER BY page,seq',(CID,)))
    sections=[r for r in rows if (r['page'],r['seq'])<group['start'] and 'Verwendungsbereich/Fz-Hersteller' in decode(r['raw'],CID)]
    section=(sections[-1]['page'],sections[-1]['seq']) if sections else (1,0)
    eligible_rows=[r for r in rows if section<(r['page'],r['seq'])<group['start']]
    blocks=[];active=None;accessories=[]
    for r in eligible_rows:
        text=norm(decode(r['raw'],CID))
        if 'Befestigungsteile' in text:
            active=[];blocks.append(active)
        elif text.startswith('Zubehör'):
            active=None;accessories.append(line(src,r));continue
        elif re.search('Benannt|Benennungsstelle|Hersteller:|ANLAGE:|Gutachten|Seite:',text):
            active=None;continue
        if active is not None and text:active.append(line(src,r))
    proofs=[]
    for block in blocks:
        text=norm(' '.join(v['literal'] for v in block))
        selector=re.search(r'für\s+Typ\s*:\s*(.*)',text)
        selected_types={norm(v) for v in selector[1].split(';') if norm(v)} if selector else set()
        if not selected_types or types.intersection(selected_types):proofs.extend(block)
    proofs.extend(accessories)
    for i,proof in enumerate(proofs):
        out.execute('INSERT INTO schema_hardware VALUES(?,?,?,?,?,?,?,?)',
                    (app,i,proof['document'],proof['page'],proof['lines'],proof['bbox'],proof['literal'],
                     'same_manufacturer_section_and_printed_type_selector'))

def main():
    with closing(sqlite3.connect(SOURCE.as_uri()+'?mode=ro',uri=True)) as src,closing(sqlite3.connect(OUT)) as out:
        src.row_factory=out.row_factory=sqlite3.Row
        out.execute('PRAGMA foreign_keys=ON');out.executescript(SCHEMA)
        from schema_source_admission import check_all
        rejected=check_all(src,out)
        if rejected:raise ValueError('Source admission failed; no derived application import performed: '+str(rejected))
        from schema_rules_geometry import validate_application_cells
        geometry=validate_application_cells(src)
        if geometry['conflicts']:raise ValueError('Application cell geometry needs review before derived import: '+str(geometry['conflicts']))
        tables={r['id']:dict(r) for r in src.execute('SELECT * FROM category_table')}
        counts=Counter();document_families=defaultdict(set);classifications={};cid_clauses=reconstruct_cid_clauses(src)
        # This namespace is fully derived and can be rebuilt without mutating previous review decisions.
        with out:
            for name in ['torque_followup_condition_check','torque_followup_annex_check','torque_followup_source_issue','torque_followup_review','schema_drive_note','schema_torque_scope_resolution','schema_exact_torque','schema_fastener_option','schema_open_issue','schema_pair_link','schema_profile_link','schema_profile_value','schema_profile_page','schema_technical_value','schema_namespace_review']:
                if out.execute("SELECT 1 FROM sqlite_master WHERE name=?",(name,)).fetchone():out.execute('DELETE FROM '+name)
            for name in ['schema_torque_candidate','schema_hardware','schema_condition','schema_inline_tire','schema_type_approval','schema_value','schema_case','schema_document_fact','schema_document','schema_table_review','schema_source','schema_gap_review']:
                out.execute('DELETE FROM '+name)
            for f in sorted((ROOT/'Schema').glob('*.yaml')):
                out.execute('INSERT INTO schema_source VALUES(?,?,?)',(f.name,sha256(f.read_bytes()).hexdigest(),VERSION))
            for t in tables.values():
                cs=cells(src,t);head,roles,family=classify(cs)
                unique={}
                if family:
                    col=next(c for c,r in roles.items() if r=='tire')
                    for c in cs:
                        if c['row_index']>head and c['col_index']==col and parse_tire(c['raw']):unique.setdefault(c['id'],c)
                    classifications[t['id']]=(head,roles,family,cs,unique)
                    document_families[t['document']].add(family)
                out.execute('INSERT INTO schema_table_review VALUES(?,?,?,?,?,?,?,?,?)',
                            (t['id'],t['document'],t['page'],family,head,j(roles),len(unique),
                             'application_grid' if family else 'non_application_grid',
                             'Column roles determined by printed heading cells; each physical tyre cell defines one source row.' if family else
                             'No vehicle-application header. Retained as technical, profile, reference or test table; not converted to vehicle approval.'))
            for doc in src.execute('SELECT * FROM web_document'):
                families=document_families[doc['id']]
                family=next(iter(families)) if len(families)==1 else 'mixed' if families else None
                ns={'A_fahrzeugtyp':'NUMERISCH','B_handelsbezeichnung':'ALPHA_RHEINLAND','C_motorleistung':'ALPHA_RA'}.get(family)
                proof=[dict(t) for t in out.execute('SELECT table_id,page,roles FROM schema_table_review WHERE document=? AND family IS NOT NULL',(doc['id'],))]
                text=norm(' '.join(decode(r[0],doc['id']) for r in src.execute('SELECT raw FROM block WHERE document=?',(doc['id'],))))
                docrole='application_annex' if families else 'approval_only' if 'Verwendungsbereichsgutachten zu entnehmen' in text else 'supporting_report_part'
                out.execute('INSERT INTO schema_document VALUES(?,?,?,?,?,?)',(doc['id'],family,docrole,ns,j(proof),
                            'Text and drawn headers establish role; absence of application rows in supporting parts is expected. Corpus folder is not a semantic family.'))
                for r in src.execute('SELECT * FROM block WHERE document=? ORDER BY page,seq',(doc['id'],)):
                    text=decode(r['raw'],doc['id']);clean=norm(text);field=None
                    if re.match(r'^(?:Gutachten\b|Nr\.\s*:|Anlage.*Prüfbericht)',clean):field='report_identity'
                    elif re.search(r'\bStand\s*:',clean):field='report_date'
                    elif re.search(r'(?:zur (?:Erteilung|ABE)|GUTACHTEN zur ABE|KBA-Nummer|§22).*\d{5,6}',clean):field='wheel_approval_identity'
                    elif re.search(r'KBA\s*[-–]\s*P\s*\d',clean):field='technical_service_registration'
                    elif re.match(r'^(?:Befestigungsteile|Zubehör|Radgröße|Einpreßtiefe|Lochkreis|Zentrierart)',clean):field='wheel_or_hardware_specification'
                    if field:
                        out.execute('INSERT OR IGNORE INTO schema_document_fact VALUES(?,?,?,?,?,?,?,?)',
                                    (doc['id'],field,r['page'],r['seq'],text,j(dict(literal=clean)),r['bbox'],'printed_document_scope_only'))
            # Original physical application rows retain their public identifiers.
            cases=[]
            for app in src.execute('SELECT * FROM web_application'):
                fields={r['field']:dict(r) for r in src.execute('SELECT * FROM application_evidence WHERE table_id=? AND row_index=?',(app['table_id'],app['row_index']))}
                cases.append((dict(app),fields,'existing'))
            for tid,(head,roles,family,cs,tires) in classifications.items():
                t=tables[tid]
                for cell in tires.values():
                    exists=src.execute("""SELECT 1 FROM application_evidence WHERE table_id=? AND field IN ('tire','tire_with_conditions')
                       AND (cell_id=? OR row_index=?)""",(tid,cell['id'],cell['row_index'])).fetchone()
                    if exists:continue
                    assert t['document']==CID,('Unexpected omitted source row must be reviewed',tid,cell['id'])
                    row=cell['row_index'];fields={}
                    for c in cs:
                        if c['row_index']!=row:continue
                        field=roles[c['col_index']]
                        if field=='identity':field='vehicle_type' if family=='A_fahrzeugtyp' else 'vehicle_group'
                        if field:fields[field]=proof_cell(src,t,c)
                    aid=sha256(j([VERSION,tid,row]).encode()).hexdigest()
                    app=dict(id=aid,document=t['document'],table_id=tid,row_index=row,page=t['page'],tire=cell['raw'],vehicle='',search='')
                    cases.append((app,fields,'font_recovered_application'))
            for app,fields,kind in cases:
                aid=app['id'];t=tables[app['table_id']];family=classifications[app['table_id']][2]
                ns={'A_fahrzeugtyp':'NUMERISCH','B_handelsbezeichnung':'ALPHA_RHEINLAND','C_motorleistung':'ALPHA_RA'}[family]
                model,make,header=models(src,t,fields)
                make_proof=printed_make(src,t,fields)
                if make_proof:make=make_proof[0]
                tire=norm(app['tire']);vehicle=app['vehicle'] or norm(fields.get('vehicle_type',{}).get('literal',''))
                note='Prüfansicht: Fahrzeugausführung, Auflagen und Befestigungsteile abgleichen. Nicht aus einer Typ-/Reifenliste allein auf die Zulässigkeit schließen.'
                out.execute('INSERT INTO schema_case VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?)',
                            (aid,app['document'],app['page'],app['table_id'],app['row_index'],kind,j(fields),model,make,tire,vehicle,
                             norm(' '.join(v['literal'] for v in fields.values())),ns,note))
                counts['applications']+=1;counts[kind]+=1
                for field,source in fields.items():
                    addvalue(out,aid,'source_'+field,dict(literal=source['literal']),source)
                if header:addvalue(out,aid,'trade_name',header[0],header[1])
                if make_proof:addvalue(out,aid,'vehicle_make',make,make_proof[1])
                if family=='C_motorleistung':
                    head,roles,_,cs,_=classifications[app['table_id']]
                    heading=next(c for c in cs if c['row_index']==head and roles[c['col_index']]=='tire')
                    heading_source=proof_cell(src,t,heading)
                    addvalue(out,aid,'mounting_position_statement',dict(literal=heading_source['literal'],scope='front_and_rear_subject_to_size_conditions'),heading_source,'explicit_heading_with_condition_reservation')
                    pairs=c_types(src,t)
                    for i,(typ,approval,proof) in enumerate(pairs):
                        out.execute('INSERT INTO schema_type_approval VALUES(?,?,?,?,?,?,?,?,?)',
                                    (aid,i,typ,approval,proof['document'],proof['page'],proof['lines'],proof['bbox'],proof['literal']))
                        counts['type_approval_pairs']+=1
                tire_source=fields.get('tire') or fields.get('tire_with_conditions')
                if tire_source:
                    for value in parse_tire(tire_source['literal']):
                        addvalue(out,aid,'tire_specification',value,tire_source)
                        counts['typed_tire_values']+=1
                power=fields.get('power')
                if power:
                    from schema_rules_runtime import power as parse_power_contract
                    parsed=parse_power_contract(power['literal'])
                    state='source_power_outside_plausibility_bounds' if parsed.get('plausible') is False else 'source_literal_bound'
                    addvalue(out,aid,'engine_power_kw',parsed,power,state)
                approval=fields.get('type_approval')
                if approval:
                    values=approval_literals(approval['literal'],national=True)
                    if values:addvalue(out,aid,'approval_set',values,approval,'printed_shared_cell_set_no_one_to_one_pairing_inferred')
                for field in ('row_conditions','tire','tire_conditions','vehicle_group','trade_name'):
                    if field not in fields:continue
                    source=fields[field];text=norm(source['literal'])
                    for m in re.finditer(r'(?P<operator>\bnur\s+bis|\bbis|\bab)\s+(?P<approval>e\s*\d{1,2}\s*\*\s*(?:KS\s*)?\d{2,4}\s*/\s*\d+(?:\s*/\s*\d+)?\s*\*\s*\d+\s*\*\s*(?:\.\s*\.|(?:NT\s*)?\d+(?:\s*-\s*\d+)?))',text,re.I):
                        value=dict(operator='lte' if 'bis' in m['operator'].lower() else 'gte',approval=re.sub(r'\s+','',m['approval']),source_field=field)
                        addvalue(out,aid,'approval_extension_window',value,source,'explicit_printed_window')
                    for m in re.finditer(r'(?P<operator>ab|bis|inkl\.?|auch)?\s*(?:Mj\.?|MJ|Modelljahr|Modeljahr|Facelift)\s*(?P<year>(?:19|20)\d{2})(?:\s*-\s*(?P<end>(?:19|20)\d{2}))?',text,re.I):
                        addvalue(out,aid,'model_year_qualifier',dict(operator=m['operator'],year=int(m['year']),end_year=int(m['end']) if m['end'] else None),source,'literal_qualifier_not_model_identity')
                for sub in src.execute('SELECT * FROM scoped_inline_tire WHERE table_id=? AND row_index=? ORDER BY ordinal',(app['table_id'],app['row_index'])):
                    out.execute('INSERT INTO schema_inline_tire VALUES(?,?,?,?,?,?,?,?,?,?)',
                                (aid,sub['ordinal'],sub['tire'],sub['codes'],sub['qualifier'],sub['document'],sub['page'],sub['source_lines'],sub['bbox'],sub['inline_literal']))
                    counts['inline_tire_scopes']+=1
                if kind=='existing':
                    for c in out.execute('SELECT * FROM full_application_condition WHERE application=?',(aid,)).fetchall():
                        sources=source_fragments(out,c['definition'])
                        row_source=fields.get(c['field'],dict(document=c['row_document'],page=c['row_page'],lines=c['row_lines'],bbox=c['row_bbox'],literal=''))
                        literal=' '.join(e['literal'] for e in json.loads(c['definition']) if e.get('literal'))
                        out.execute('INSERT INTO schema_condition VALUES(?,?,?,?,?,?,?,?)',
                                    (aid,c['field'],c['code'],ns,c['state'],literal,j(sources),j(row_source)))
                        counts['canonical_condition_links']+=1
                else:
                    for field in ('row_conditions','tire_conditions'):
                        source=fields.get(field)
                        if not source:continue
                        tokens={v.strip() for v in norm(source['literal']).split(';') if re.fullmatch(r'[0-9A-Z]{3}',v.strip()) and (re.search(r'\d',v) or v.strip() in cid_clauses)}
                        for code in sorted(tokens):
                            refs=cid_clauses.get(code,[])
                            state='same_document_font_recovered_clause' if refs else 'definition_unlocated'
                            out.execute('INSERT INTO schema_condition VALUES(?,?,?,?,?,?,?,?)',
                                        (aid,field,code,ns,state,norm(' '.join(v['literal'] for v in refs)),j(refs),j(source)))
                            counts['recovered_condition_links']+=1
                    cid_torque(src,aid,fields,out)
            assert counts['existing']==1818 and counts['font_recovered_application']==270
            assert not out.execute("SELECT 1 FROM schema_condition WHERE application IN (SELECT application FROM schema_case WHERE new_kind<>'existing') AND state='definition_unlocated'").fetchone()
            counts['classified_application_tables']=len(classifications)
            counts['documents']=out.execute('SELECT count(*) FROM schema_document').fetchone()[0]
            counts['canonical_condition_links']=out.execute('SELECT count(*) FROM schema_condition').fetchone()[0]
            counts['new_torque_candidates']=out.execute('SELECT count(*) FROM schema_torque_candidate').fetchone()[0]
            for table in ['schema_case','schema_condition','schema_value','schema_inline_tire','schema_type_approval','schema_document_fact']:
                assert not out.execute('PRAGMA foreign_key_check('+table+')').fetchall(),table
        (BASE/'schema-alignment-result.json').write_text(json.dumps(counts,ensure_ascii=False,indent=2),encoding='utf8')
        print(j(counts))

if __name__=='__main__':main()
