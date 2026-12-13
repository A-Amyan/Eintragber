"""Typed component fields and explicit true-type torque links for Schema."""
from collections import Counter
from contextlib import closing
from fractions import Fraction
from hashlib import sha256
from pathlib import Path
import json
import re
import sqlite3
import schema_alignment as a
import schema_complete_relations as rel

SCHEMA="""
CREATE TABLE IF NOT EXISTS schema_document_dimension(
 document TEXT,page INTEGER,line INTEGER,kind TEXT,value TEXT,literal TEXT,bbox TEXT,
 PRIMARY KEY(document,page,line,kind));
CREATE TABLE IF NOT EXISTS schema_fastener_option(
 application TEXT REFERENCES schema_case,ordinal INTEGER,code TEXT,value TEXT,sources TEXT,row_source TEXT,state TEXT,
 PRIMARY KEY(application,ordinal));
CREATE TABLE IF NOT EXISTS schema_torque_scope_resolution(
 application TEXT PRIMARY KEY REFERENCES schema_case,selected_value_nm REAL,state TEXT,evidence TEXT,note_de TEXT,reason TEXT);
CREATE TABLE IF NOT EXISTS schema_exact_torque(
 application TEXT REFERENCES schema_case,value_nm REAL,hardware TEXT,kit TEXT,sources TEXT,type_sources TEXT,
 state TEXT,reason TEXT,PRIMARY KEY(application));
"""
def typed_identities(src,out):
    for case in out.execute('SELECT * FROM schema_case').fetchall():
        fields=json.loads(case['fields']);family=out.execute('SELECT family FROM schema_document WHERE document=?',(case['document'],)).fetchone()[0]
        if family=='C_motorleistung':continue
        types=rel.type_set(fields,[])
        source=fields.get('vehicle_type') or fields.get('vehicle_group')
        if types and source:a.addvalue(out,case['application'],'vehicle_type_set',sorted(types),source,'printed_type_tokens_slash_names_not_guessed')
        if family=='B_handelsbezeichnung':
            source=fields.get('vehicle_group')
            approvals=a.approval_literals(source['literal']) if source else []
            if approvals:a.addvalue(out,case['application'],'approval_set',approvals,source,'approval_set_in_identity_cell_no_one_to_one_type_pairing_inferred')
    rim=re.compile(r'(?P<width>\d+(?:[.,]\d+)?(?:\s+\d/\d)?½?)\s*(?:JJ|J)\s*[xX]\s*(?P<diameter>\d{2})(?P<hump>[A-Z0-9+]+)?')
    for row in src.execute("SELECT * FROM block WHERE page=1 AND kind NOT LIKE 'ocr_%'"):
        proof=rel.profile_source_line(src,row);text=a.norm(proof['literal']);values={}
        if re.search(r'Radgröße|Raddimension|Prüfgegenstand|Fahrzeugteil|Sonderrad',text,re.I) and (m:=rim.search(text)):
            width=m['width'].replace(',','.').replace('½',' 1/2')
            number=sum(float(Fraction(p)) for p in width.split())
            values['rim_dimensions']=dict(width_in=number,diameter_in=int(m['diameter']),hump=m['hump'],notation=m[0],scope='document_or_variant_statement')
        if m:=re.search(r'Einpre(?:ß|ss)tiefe(?:\s*\(mm\)|\s*\[mm\])?\s*:\s*(-?\d+(?:[,.]\d+)?)',text,re.I):
            values['offset_mm']=float(m[1].replace(',','.'))
        if m:=re.search(r'Lochkreis\s*\(mm\)\s*/\s*Lochzahl\s*:\s*(\d+(?:[,.]\d+)?)/(\d+)',text,re.I):
            values['bolt_pattern']=dict(pcd_mm=float(m[1].replace(',','.')),bolt_count=int(m[2]))
        for kind,value in values.items():
            out.execute('INSERT OR REPLACE INTO schema_document_dimension VALUES(?,?,?,?,?,?,?)',
                        (row['document'],row['page'],row['seq'],kind,a.j(value),proof['literal'],proof['bbox']))
    # Preserve two-digit manufacturing years as printed, without choosing a century.
    for row in out.execute('SELECT * FROM schema_technical_value').fetchall():
        v=json.loads(row['structured']);literal=a.norm(row['literal'])
        if row['field']=='manufacturing_date' and (m:=re.fullmatch(r'(\d{1,2})/(\d{2,4})',literal)):
            v=__import__('schema_rules_runtime').manufacturing_date(row['literal'])
        if row['field']=='wheel_pcd_bore' and (m:=re.fullmatch(r'(\d{1,2})/(\d+(?:[,.]\d+)?)/(\d+(?:[,.]\d+)?)',literal)):
            v.update(bolt_count=int(m[1]),pcd_mm=float(m[2].replace(',','.')),bore_mm=float(m[3].replace(',','.')))
        out.execute('UPDATE schema_technical_value SET structured=? WHERE item=? AND field=?',(a.j(v),row['item'],row['field']))

def parse_hardware(literal):
    text=a.norm(literal);v=dict(literal=literal)
    v['kind']='nut' if re.search('mutter|muttern',text,re.I) else 'bolt' if re.search('schraube|schrauben',text,re.I) else None
    if m:=re.search(r'M\s*(\d+)\s*[xX]\s*(\d+(?:[,.]\d+)?)',text):
        v['thread']=dict(system='metric',diameter_mm=int(m[1]),pitch_mm=float(m[2].replace(',','.')),literal=m[0])
    elif m:=re.search(r'\d+/\d+\s*["″]\s*UNF',text,re.I):v['thread']=dict(system='UNF',literal=m[0])
    if re.search('Kegel',text,re.I):
        v['seat_kind']='cone'
        if m:=re.search(r'Kegel(?:w\.?|winkel)?\s*(\d+(?:[,.]\d+)?)\s*(?:Grad|°)',text,re.I):v['seat_angle_deg']=float(m[1].replace(',','.'))
    elif re.search('Kugel',text,re.I):
        v['seat_kind']='ball'
        if m:=re.search(r'\bR\s*(\d+(?:[,.]\d+)?)',text):v['seat_radius_mm']=float(m[1].replace(',','.'))
        if m:=re.search(r'Durchm\.?\s*(\d+(?:[,.]\d+)?)\s*mm',text,re.I):v['seat_diameter_mm']=float(m[1].replace(',','.'))
    if m:=re.search(r'Schaft(?:l\.?|länge)\s*(\d+(?:[,.]\d+)?)\s*mm',text,re.I):v['shank_mm']=float(m[1].replace(',','.'))
    return v

def hardware(src,out):
    for case in out.execute('SELECT * FROM schema_case').fetchall():
        app=case['application'];n=0
        if case['new_kind']=='existing':
            for row in src.execute('''SELECT f.*,a.field FROM fastener_row_binding a JOIN fastener_source_row f USING(document,page,line)
               WHERE a.table_id=? AND a.row_index=? ORDER BY f.code,f.line''',(case['table_id'],case['row_index'])):
                value=parse_hardware(row['literal'])
                value.update(printed_torque_nm=row['torque_nm'],printed_thread=row['thread'],printed_seat=row['seat'],printed_shank_mm=row['shank_mm'])
                source=dict(document=row['document'],page=row['page'],lines=a.j([row['line']]),bbox=row['bbox'],literal=row['literal'])
                fields=json.loads(case['fields']);binding=fields.get(row['field'],{})
                out.execute('INSERT INTO schema_fastener_option VALUES(?,?,?,?,?,?,?)',
                            (app,n,row['code'],a.j(value),a.j([source]),a.j(binding),'printed_code_binding'));n+=1
        else:
            rows=list(out.execute('SELECT * FROM schema_hardware WHERE application=? ORDER BY ordinal',(app,)))
            for i,row in enumerate(rows):
                if not re.search(r'Befestigungsteile',row['literal']):continue
                proofs=[dict(row)]
                for follow in rows[i+1:]:
                    if re.search(r'Befestigungsteile|Zubehör',follow['literal']):break
                    proofs.append(dict(follow))
                value=parse_hardware(' '.join(r['literal'] for r in proofs))
                out.execute('INSERT INTO schema_fastener_option VALUES(?,?,?,?,?,?,?)',
                            (app,n,'',a.j(value),a.j(proofs),case['fields'],'printed_type_selector_within_manufacturer_section'));n+=1
    # RZ table binds 180 Nm and ZS3 to an explicit list of real vehicle types.
    for case in out.execute('SELECT * FROM schema_case WHERE application IN (SELECT application FROM schema_type_approval)').fetchall():
        types={r[0].replace(' ','') for r in out.execute('SELECT vehicle_type FROM schema_type_approval WHERE application=?',(case['application'],))}
        for table in src.execute('SELECT * FROM category_table WHERE document=?',(case['document'],)):
            rows={}
            for cell in src.execute('''SELECT s.row_index,s.col_index,c.* FROM table_slot_verification s JOIN table_cell_verification c
                 ON c.cell_id=s.owner_cell_id WHERE s.table_id=? ORDER BY s.row_index,s.col_index''',(table['id'],)):
                rows.setdefault(cell['row_index'],{})[cell['col_index']]=cell
            head=next((n for n,cols in rows.items() if any('Fahrzeugtyp(en)' in c['raw'] for c in cols.values()) and any('Anzugs' in c['raw'] for c in cols.values())),None)
            if head is None:continue
            for n,cols in rows.items():
                if n<=head or not set([0,1,2,3]).issubset(cols):continue
                printed={a.norm(v).replace(' ','') for v in cols[0]['raw'].split(',')}
                if not types or not types.issubset(printed):continue
                moment=re.fullmatch(r'(\d+)\s*Nm',a.norm(cols[3]['raw']))
                if not moment:continue
                proofs=[dict(document=case['document'],page=table['page'],lines=cols[c]['lines'],bbox=cols[c]['bbox'],literal=cols[c]['raw']) for c in [0,1,2,3]]
                typeproof=[dict(r) for r in out.execute('SELECT * FROM schema_type_approval WHERE application=?',(case['application'],))]
                out.execute('INSERT OR REPLACE INTO schema_exact_torque VALUES(?,?,?,?,?,?,?,?)',
                            (case['application'],int(moment[1]),cols[1]['raw'],cols[2]['raw'],a.j(proofs),a.j(typeproof),
                             'all_printed_vehicle_types_covered_by_same_hardware_row',
                             'Every true type in the table-specific Typ(en) block is explicitly named by this one hardware/torque row. No model-year alias inferred.'))

def resolve_explicit_approval_torque(src,out):
    for case in out.execute('SELECT * FROM schema_case').fetchall():
        app=case['application']
        if out.execute('SELECT 1 FROM manufacturer_torque_review WHERE application=?',(app,)).fetchone():continue
        fields=json.loads(case['fields'])
        types=rel.type_set(fields,[])
        if len(types)!=1:continue
        windows=[dict(r,value=json.loads(r['value'])) for r in out.execute("SELECT * FROM schema_value WHERE application=? AND field='approval_extension_window'",(app,))]
        if not windows:continue
        candidates=[dict(r) for r in out.execute('SELECT * FROM schema_torque_candidate WHERE application=?',(app,))]
        if not candidates:
            for r in out.execute('SELECT * FROM application_type_torque WHERE application=?',(app,)):
                if r['vehicle_type'] not in types:continue
                proofs=[a.line(src,src.execute('SELECT * FROM block WHERE document=? AND page=? AND seq=?',(r['document'],r['page'],n)).fetchone()) for n in json.loads(r['lines'])]
                text=a.norm(' '.join(v['literal'] for v in proofs))
                candidates.append(dict(value_nm=r['torque_nm'],qualification=text,document=r['document'],page=r['page'],lines=r['lines'],bbox=r['bbox'],literal=text))
        if len({c['value_nm'] for c in candidates})<2:continue
        surviving=[];proofs=[];comparisons=[]
        for c in candidates:
            text=c['qualification'];tokens=a.approval_literals(text);discard=False;covered=False
            for token in tokens:
                base,extension=token.rsplit('*',1)
                if not extension.isdigit():continue
                scope=re.search(r'\b(ab|bis)\s+e',text,re.I)
                if not scope:continue
                matching=[w for w in windows if w['value']['approval'].rsplit('*',1)[0].casefold()==base.casefold()
                          and w['value']['approval'].rsplit('*',1)[1].isdigit()]
                if not matching:continue
                lo=max([int(w['value']['approval'].rsplit('*',1)[1]) for w in matching if w['value']['operator']=='gte'] or [0])
                hi=min([int(w['value']['approval'].rsplit('*',1)[1]) for w in matching if w['value']['operator']=='lte'] or [10**9])
                if lo>hi:continue
                n=int(extension);clo,chi=(n,10**9) if scope[1].lower()=='ab' else (0,n)
                disjoint=hi<clo or lo>chi
                discard|=disjoint
                covered|=clo<=lo<=hi<=chi
                comparisons.append(dict(value_nm=c['value_nm'],row_interval=[lo,hi],torque_interval=[clo,chi],disjoint=disjoint,covered=covered))
                proofs.extend({k:w[k] for k in ('document','page','lines','bbox','literal')} for w in matching)
            if not discard:surviving.append((c,covered))
            proofs.append({k:c[k] for k in ('document','page','lines','bbox','literal')})
        if len({c['value_nm'] for c,covered in surviving})!=1 or not all(covered for c,covered in surviving):continue
        value=surviving[0][0]['value_nm']
        note=('Für den ausdrücklich in dieser Fahrzeugzeile genannten Genehmigungsbereich sind '+format(value,'g')+
              ' Nm belegt. Die andere gedruckte Drehmomentzeile betrifft einen getrennten Nachtragsbereich. '
              'Den vollständigen Nachtrag am Fahrzeug und die vorgeschriebenen Befestigungsteile vor Montage abgleichen.')
        out.execute('INSERT INTO schema_torque_scope_resolution VALUES(?,?,?,?,?,?)',
                    (app,value,'explicit_approval_intervals_select_one_printed_value',a.j(proofs),note,a.j(comparisons)))

def main():
    with closing(sqlite3.connect(a.SOURCE.as_uri()+'?mode=ro',uri=True)) as src,closing(sqlite3.connect(a.OUT)) as out:
        src.row_factory=out.row_factory=sqlite3.Row;out.execute('PRAGMA foreign_keys=ON');out.executescript(SCHEMA)
        with out:
            out.execute('DELETE FROM schema_document_dimension');out.execute('DELETE FROM schema_fastener_option');out.execute('DELETE FROM schema_exact_torque');out.execute('DELETE FROM schema_torque_scope_resolution')
            out.execute("DELETE FROM schema_value WHERE field='vehicle_type_set' OR (field='approval_set' AND state='approval_set_in_identity_cell_no_one_to_one_type_pairing_inferred')")
            typed_identities(src,out);hardware(src,out);resolve_explicit_approval_torque(src,out)
            for t in ['schema_fastener_option','schema_exact_torque']:assert not out.execute('PRAGMA foreign_key_check('+t+')').fetchall(),t
            typed=dict(dimensions=out.execute('SELECT count(*) FROM schema_document_dimension').fetchone()[0],
                       fasteners=out.execute('SELECT count(*) FROM schema_fastener_option').fetchone()[0],
                       type_sets=out.execute("SELECT count(*) FROM schema_value WHERE field='vehicle_type_set'").fetchone()[0])
            out.execute('INSERT OR REPLACE INTO schema_gap_review VALUES(?,?,?,?,?)',
              ('typed_identity_component_values','Compound source literals not uniformly split into component fields','implemented',a.j(typed),
               'Printed type/approval sets, rim dimensions, offset/bolt pattern, thread/seat/shank and manufacturing date tokens are retained with source scope. Two-digit years keep their printed form.'))
            resolved=dict(approval_intervals=out.execute('SELECT count(*) FROM schema_torque_scope_resolution').fetchone()[0],
                          true_types=out.execute('SELECT count(*) FROM schema_exact_torque').fetchone()[0])
            out.execute('INSERT OR REPLACE INTO schema_gap_review VALUES(?,?,?,?,?)',
              ('explicit_torque_scope_completion','Printed candidates not selected by complete true-type or approval interval evidence','implemented',a.j(resolved),
               'Only a proven subset relation of true vehicle types or disjoint printed approval intervals selects a value. Original candidates are preserved. Mazda and OEM research decisions are unchanged.'))

        result={t:out.execute('SELECT count(*) FROM '+t).fetchone()[0] for t in ['schema_document_dimension','schema_fastener_option','schema_exact_torque','schema_torque_scope_resolution']}
        (a.BASE/'schema-typed-values-result.json').write_text(json.dumps(result,indent=2),encoding='utf8')
        print(a.j(result))

if __name__=='__main__':main()
