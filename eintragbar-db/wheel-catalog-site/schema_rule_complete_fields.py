"""Fill explicit Schema field omissions without rebuilding or replacing prior reviewed values."""
from collections import defaultdict,Counter
from contextlib import closing
from datetime import date
import json,re,sqlite3
import schema_alignment as a
import schema_complete_relations as rel
import schema_structured_values as typed
from schema_rules_runtime import approvals,power,manufacturing_date,FULL_APPROVAL
from schema_spec import load_specs
SQL="""
CREATE TABLE IF NOT EXISTS schema_rule_document_metadata(
 document TEXT,field TEXT,page INTEGER,line INTEGER,value TEXT,literal TEXT,source TEXT,state TEXT,
 PRIMARY KEY(document,field,page,line));
CREATE TABLE IF NOT EXISTS schema_rule_technical_cell(
 document TEXT,table_id TEXT,row_index INTEGER,field TEXT,value TEXT,source TEXT,label_source TEXT,state TEXT,
 PRIMARY KEY(document,table_id,row_index,field));
CREATE TABLE IF NOT EXISTS schema_rule_c_fastener(
 application TEXT,document TEXT,table_id TEXT,row_index INTEGER,code TEXT,vehicle_types TEXT,axles TEXT,hardware TEXT,kit TEXT,torque_nm REAL,
 sources TEXT,row_sources TEXT,state TEXT,PRIMARY KEY(application,table_id,row_index));
CREATE TABLE IF NOT EXISTS schema_rule_value_finding(
 document TEXT,application TEXT,field TEXT,kind TEXT,literal TEXT,source TEXT,reason TEXT,
 PRIMARY KEY(document,application,field,kind,literal));
"""
def metadata(src,out,specs):
    services=specs['01_erkennung.yaml']['data']['pruefstelle']['erkennung']
    for r in src.execute("SELECT * FROM block WHERE kind NOT LIKE 'ocr_%' ORDER BY document,page,seq"):
        p=rel.profile_source_line(src,r);text=a.norm(p['literal']);found={}
        if m:=re.search(r'\bKBA\s*[-–—]\s*P\s*(\d{5}-\d+)',text,re.I):found['kba_p_registration']='KBA-P '+m[1]
        for name,pattern in services.items():
            if re.search(pattern,text,re.I):found['technical_service_name']=name
        for pattern in [r'\bGutachten\s+(\d{3}-\S+)',r'(?:Prüfbericht\s+Nr\.?|Nummer)\s*:?\s*([A-Z0-9][A-Z0-9/.-]+)',r'^Nr\.\s*:?\s*((?:RA|RZ)-\S+)']:
            if m:=re.search(pattern,text,re.I):found['report_number']=m[1].strip('.,;');break
        if m:=re.search(r'\bABE(?:\s*-?\s*Nr\.?)?\s*(\d{5})\b',text,re.I):found['wheel_approval_number']=m[1]
        if m:=re.search(r'\((\d+)\.\s*Ausfertigung\)',text):found['report_edition_as_printed']=int(m[1])
        for label,field in [('Stand','report_date'),('Letzte Bearbeitung','last_edit_date')]:
            if m:=re.search(label+r'\s*:\s*(\d{1,2})\.(\d{1,2})\.(\d{4})',text,re.I):
                try:found[field]=date(int(m[3]),int(m[2]),int(m[1])).isoformat()
                except ValueError:found[field]=dict(as_printed=m[0],state='invalid_source_calendar_date')
        if re.search(r'^(?:Zubehör|Zubeh[oö]r)\s*:',text):
            found['accessory_statement']=dict(literal=text.split(':',1)[1].strip(),scope='document_section_no_vehicle_assignment_inferred')
        if re.search(r'VdT[ÜU]V|Merkblatt\s+\d+|Richtlinie für die Prüfung',text,re.I):
            found['test_standard_statement']=dict(literal=p['literal'],scope='printed_test_reference_not_approval')
        if re.search(r'^(?:Auftraggeber|Hersteller)\s*:',text):
            field='commissioning_party' if text.lower().startswith('auftraggeber') else 'wheel_manufacturer_label'
            found[field]=dict(labelled_literal=p['literal'])
        if re.search(r'^(?:Fahrzeughersteller(?: oder Marke)?|Verwendungsbereich(?:/Fz-Hersteller)?)\s*:',text,re.I):
            found['vehicle_manufacturer_label']=dict(labelled_literal=p['literal'],scope='printed_vehicle_selector_no_filename_inference')
        for field,value in found.items():
            out.execute('INSERT INTO schema_rule_document_metadata VALUES(?,?,?,?,?,?,?,?)',
                        (r['document'],field,r['page'],r['seq'],a.j(value),p['literal'],a.j(p),'explicit_source_label_or_name'))

def c_fields(src,out):
    labels=[(r'^Zentrierring(?:\b|:)', 'centring_ring'),(r'^ab Herstelldatum','manufacturing_date'),
            (r'^Radausführung\s*:','wheel_variant'),(r'^Radausführungskennz','wheel_marking')]
    for doc, in out.execute("SELECT document FROM schema_document WHERE family='C_motorleistung'"):
        for table in src.execute('SELECT * FROM category_table WHERE document=?',(doc,)):
            cs=a.cells(src,table);rows=defaultdict(dict)
            for cell in cs:rows[cell['row_index']][cell['col_index']]=cell
            for n,cols in rows.items():
                if set(cols)!={0,1} or cols[0]['id']==cols[1]['id']:continue
                label=a.norm(cols[0]['raw'])
                field=next((f for pat,f in labels if re.search(pat,label,re.I)),None)
                if not field:continue
                right=cols[1];p=a.proof_cell(src,table,right);heading=a.proof_cell(src,table,cols[0])
                value=dict(literal=right['raw'])
                if field=='centring_ring':value['without_ring']=bool(re.search(r'ohne\s+Ring',right['raw'],re.I))
                if field=='manufacturing_date' and (m:=re.search(r'(\d{1,2})/(\d{2,4})',right['raw'])):
                    value=manufacturing_date(right['raw'])
                out.execute('INSERT INTO schema_rule_technical_cell VALUES(?,?,?,?,?,?,?,?)',
                  (doc,table['id'],n,field,a.j(value),a.j(p),a.j(heading),'explicit_key_value_cell_no_variant_expansion'))
                # The existing technical presentation can read these fields; no website edits.
                item=out.execute("SELECT id FROM inventory_item WHERE kind='table_cell' AND source_key=?",(right['id'],)).fetchone()
                if item and not out.execute('SELECT 1 FROM schema_technical_value WHERE item=? AND field=?',(item[0],field)).fetchone():
                    out.execute('INSERT INTO schema_technical_value VALUES(?,?,?,?,?,?,?,?,?,?,?)',
                      (item[0],doc,table['page'],table['id'],n,field,right['raw'],a.j(value),p['lines'],p['bbox'],'printed_technical_key_value_row'))

            heads=[n for n,cols in rows.items() if any('Anzugs' in c['raw'] for c in cols.values()) and any('Zubehör' in c['raw'] for c in cols.values())]
            if not heads:continue
            head=min(heads);headcols=rows[head]
            rolemap={}
            for col,c in headcols.items():
                txt=a.norm(c['raw'])
                for marker,role in [('Kürzel','code'),('Achse','axle'),('Fahrzeugtyp','vehicle_types'),('Beschreibung','hardware'),('Zubehör','kit'),('Anzugs','torque')]:
                    if marker in txt:rolemap[role]=col
            if not {'hardware','kit','torque'}.issubset(rolemap):continue
            for n,cols in rows.items():
                if n<=head or not set(rolemap.values()).issubset(cols):continue
                get=lambda role:a.norm(cols[rolemap[role]]['raw']) if role in rolemap else ''
                torque=re.fullmatch(r'(\d+)\s*Nm',get('torque'))
                if not torque:continue
                code=get('code');literal_types=get('vehicle_types')
                source_types={v.replace(' ','') for v in re.split(r',',literal_types) if v.strip()}
                axes=[int(x) for x in re.findall('[12]',get('axle'))] if get('axle') in ('1','2','1+2') else []
                proofs=[a.proof_cell(src,table,cols[col]) for col in dict.fromkeys(rolemap.values())]
                for case in out.execute('SELECT * FROM schema_case WHERE document=?',(doc,)).fetchall():
                    pairs=list(out.execute('SELECT * FROM schema_type_approval WHERE application=?',(case['application'],)))
                    actual_types={r['vehicle_type'].replace(' ','') for r in pairs}
                    referenced=out.execute('SELECT 1 FROM schema_condition WHERE application=? AND code=?',(case['application'],code)).fetchone() if code else None
                    if not referenced and not (source_types and actual_types and actual_types.issubset(source_types)):continue
                    fields=json.loads(case['fields']);rowproofs=[fields[k] for k in ('row_conditions','tire_with_conditions') if k in fields]
                    rowproofs.extend(dict(p) for p in pairs)
                    out.execute('INSERT INTO schema_rule_c_fastener VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?)',
                      (case['application'],doc,table['id'],n,code,a.j(sorted(source_types)),a.j(axes),get('hardware'),get('kit'),int(torque[1]),a.j(proofs),a.j(rowproofs),
                       'explicit_condition_code_and_fastener_axle' if code else 'explicit_true_type_list_covers_complete_block'))
                    existing=out.execute('SELECT 1 FROM schema_fastener_option WHERE application=? AND code=?',(case['application'],code)).fetchone()
                    if not existing:
                        ordinal=out.execute('SELECT count(*) FROM schema_fastener_option WHERE application=?',(case['application'],)).fetchone()[0]
                        value=typed.parse_hardware(get('hardware'));value.update(printed_torque_nm=int(torque[1]),axles=axes,accessory_kit=get('kit'),binding_scope='fastener_axis_not_general_tire_mounting')
                        out.execute('INSERT INTO schema_fastener_option VALUES(?,?,?,?,?,?,?)',
                          (case['application'],ordinal,code,a.j(value),a.j(proofs),a.j(rowproofs),'schema_c_physical_fastener_row'))

def refresh_approvals(src,out):
    changed=0;added=0
    for case in out.execute('SELECT * FROM schema_case').fetchall():
        fields=json.loads(case['fields']);p=fields.get('type_approval') or fields.get('vehicle_group')
        if not p:continue
        values=approvals(p['literal'],national='type_approval' in fields)
        compact=re.sub(r'\s+','',p['literal'].replace(chr(92)+'n',''))
        starts={m.start() for m in re.finditer(r'e\d{1,2}\*',compact,re.I)}
        parsed={m.start() for m in FULL_APPROVAL.finditer(compact)}
        if starts-parsed:
            out.execute('INSERT OR REPLACE INTO schema_rule_value_finding VALUES(?,?,?,?,?,?,?)',
              (case['document'],case['application'],'approval_set','unparsed_printed_approval_fragment',p['literal'],a.j(p),
               'At least one printed e-approval start has no complete valid parse. Original source retained; malformed or truncated punctuation is not silently repaired.'))
        previous=out.execute("SELECT value FROM schema_value WHERE application=? AND field='approval_set'",(case['application'],)).fetchone()
        if previous and json.loads(previous[0])==values:continue
        if previous:
            old=set(json.loads(previous[0]));changed+=1;added+=len(set(values)-old)
            out.execute("UPDATE schema_value SET value=? WHERE application=? AND field='approval_set'",(a.j(values),case['application']))
        elif values:
            a.addvalue(out,case['application'],'approval_set',values,p,'printed_shared_cell_set_no_one_to_one_pairing_inferred');changed+=1;added+=len(values)
    return dict(changed_application_sets=changed,new_tokens=added)

def refresh_tires_power(out):
    tires=0;changes=0
    for case in out.execute('SELECT * FROM schema_case').fetchall():
        fields=json.loads(case['fields']);p=fields.get('tire') or fields.get('tire_with_conditions')
        actual=list(out.execute("SELECT * FROM schema_value WHERE application=? AND field='tire_specification' ORDER BY ordinal",(case['application'],)))
        parsed=a.parse_tire(p['literal']) if p else []
        assert len(actual)==len(parsed),(case['application'],len(actual),len(parsed))
        for row,value in zip(actual,parsed):
            if json.loads(row['value'])!=value:changes+=1
            out.execute("UPDATE schema_value SET value=? WHERE application=? AND field='tire_specification' AND ordinal=?",(a.j(value),case['application'],row['ordinal']))
            tires+=1
        if 'power' in fields:
            value=power(fields['power']['literal'])
            state='source_power_outside_plausibility_bounds' if value.get('plausible') is False else 'source_literal_bound'
            out.execute("UPDATE schema_value SET value=?,state=? WHERE application=? AND field='engine_power_kw'",(a.j(value),state,case['application']))
            if value.get('plausible') is False:
                p=fields['power']
                out.execute('INSERT INTO schema_rule_value_finding VALUES(?,?,?,?,?,?,?)',
                  (case['document'],case['application'],'engine_power_kw','source_power_outside_plausibility_bounds',p['literal'],a.j(p),'Printed value retained; falls outside the Schema 15–700 kW test range. No guessed correction.'))
    return dict(tires_checked=tires,tire_records_changed=changes)

def suspect_values(out):
    for row in out.execute('SELECT * FROM schema_fastener_option'):
        value=json.loads(row['value']);literal=value.get('literal','')
        if value.get('seat_kind')=='ball' and value.get('seat_diameter_mm',0)>=60:
            out.execute('INSERT INTO schema_rule_value_finding VALUES(?,?,?,?,?,?,?)',
              (json.loads(row['sources'])[0]['document'],row['application'],'fastener_seat','schema_suspect_60mm_ball_preserve_literal',literal,row['sources'],
               'Schema identifies this printed diameter as suspect. The original 60-mm value is not corrected or converted to a radius.'))

def complete_physical_fields(src,out):
    """Capture explicit physical header fields, without assigning variants to cars."""
    mapping={0:'wheel_variant',1:'wheel_marking',2:'centring_ring',3:'wheel_bore',
             4:'centring_ring_material',5:'wheel_load',6:'rolling_circumference',7:'manufacturing_date'}
    for table in src.execute('SELECT * FROM category_table'):
        cs=a.cells(src,table);rows=defaultdict(dict)
        for c in cs:rows[c['row_index']][c['col_index']]=c
        if not {0,1}.issubset(rows):continue
        head={n:a.norm(c['raw']) for n,c in rows[1].items()}
        if not (len(head)==8 and head.get(0)=='Ausführung' and head.get(2)=='Kennzeichnung Zentrierring'
                and 'Rad-' in head.get(5,'') and 'Fertig' in head.get(7,'')):continue
        for n,cols in rows.items():
            if n<=1 or len(cols)!=8:continue
            for col,field in mapping.items():
                c=cols[col];p=a.proof_cell(src,table,c)
                item=out.execute("SELECT id FROM inventory_item WHERE kind='table_cell' AND source_key=?",(c['id'],)).fetchone()
                if not item:raise ValueError('Technical cell missing from physical inventory')
                v=dict(literal=c['raw'])
                if field=='manufacturing_date':v=manufacturing_date(c['raw'])
                elif field=='centring_ring':v['without_ring']=a.norm(c['raw']).casefold() in ('ohne','ohne ring')
                elif field in ('wheel_load','rolling_circumference','wheel_bore') and re.fullmatch(r'\d+(?:[,.]\d+)?',a.norm(c['raw'])):
                    v['value']=float(a.norm(c['raw']).replace(',','.'))
                out.execute('INSERT OR REPLACE INTO schema_technical_value VALUES(?,?,?,?,?,?,?,?,?,?,?)',
                  (item[0],table['document'],table['page'],table['id'],n,field,c['raw'],a.j(v),p['lines'],p['bbox'],
                   'explicit_multirow_technical_header_no_application_assignment'))
    for row in out.execute("SELECT * FROM schema_technical_value WHERE field='manufacturing_date'").fetchall():
        v=manufacturing_date(row['literal'])
        out.execute("UPDATE schema_technical_value SET structured=? WHERE item=? AND field=?",(a.j(v),row['item'],row['field']))
        if v.get('state')=='printed_format_unresolved_not_calendar_month':
            p={k:row[k] for k in ('document','page','lines','bbox','literal')}
            out.execute('INSERT OR REPLACE INTO schema_rule_value_finding VALUES(?,?,?,?,?,?,?)',
              (row['document'],'','manufacturing_date',v['state'],row['literal'],a.j(p),v['reason']))
    # Combined B column explicitly labels Rad/Zentrierring; the full cell remains
    # authoritative, with ring literals extracted only after the printed slash.
    for row in out.execute("SELECT * FROM schema_technical_value WHERE field='wheel_marking'").fetchall():
        if not out.execute("SELECT 1 FROM schema_document WHERE document=? AND family='B_handelsbezeichnung'",(row['document'],)).fetchone():continue
        matches=re.findall(r'/\s*(Ø\s*\d+(?:[,.]\d+)?\s*[x/−–-]\s*Ø?\s*\d+(?:[,.]\d+)?)',row['literal'])
        if not matches:continue
        v=dict(literal=row['literal'],printed_ring_literals=list(dict.fromkeys(matches)),
               scope='combined_wheel_ring_marking_no_cross_product_or_variant_assignment')
        out.execute('INSERT OR REPLACE INTO schema_technical_value VALUES(?,?,?,?,?,?,?,?,?,?,?)',
          (row['item'],row['document'],row['page'],row['table_id'],row['row_index'],'centring_ring',row['literal'],a.j(v),
           row['lines'],row['bbox'],'printed_combined_wheel_ring_cell'))


def main():
    specs=load_specs()
    with closing(sqlite3.connect(a.SOURCE.as_uri()+'?mode=ro',uri=True)) as src,closing(sqlite3.connect(a.OUT)) as out:
        src.row_factory=out.row_factory=sqlite3.Row;out.executescript(SQL)
        with out:
            for table in ['schema_rule_document_metadata','schema_rule_technical_cell','schema_rule_c_fastener','schema_rule_value_finding']:out.execute('DELETE FROM '+table)
            metadata(src,out,specs);c_fields(src,out);complete_physical_fields(src,out);delta=refresh_approvals(src,out);suspect_values(out)
            refreshed=refresh_tires_power(out)
        result={t:out.execute('SELECT count(*) FROM '+t).fetchone()[0] for t in ['schema_rule_document_metadata','schema_rule_technical_cell','schema_rule_c_fastener','schema_rule_value_finding']}
        result['approval_delta']=delta;result['typed_refresh']=refreshed
        (a.BASE/'schema-rule-field-completion.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf8')
        print(a.j(result))
if __name__=='__main__':main()

