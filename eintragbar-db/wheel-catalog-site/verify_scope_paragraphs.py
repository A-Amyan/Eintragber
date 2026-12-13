"""Complete the residual cell patterns and bind prose to document-local condition blocks."""
from collections import defaultdict
from contextlib import closing
from hashlib import sha256
import json
import re
import sqlite3

import catalog
from finish_information_audit import CID_DOC, decode
from reconcile_information import j
from verify_remaining_scope import RESULT, REPORT, normalized

SCHEMA="""
CREATE TABLE scope_condition_text(
 id INTEGER PRIMARY KEY,document TEXT NOT NULL,page INTEGER NOT NULL,code TEXT,
 classification TEXT NOT NULL,literal TEXT NOT NULL,source_ids TEXT NOT NULL,
 FOREIGN KEY(document,page) REFERENCES inventory_page);
CREATE TABLE scope_condition_text_source(
 paragraph INTEGER NOT NULL REFERENCES scope_condition_text,item INTEGER NOT NULL REFERENCES inventory_item,
 PRIMARY KEY(paragraph,item));
CREATE TABLE scope_condition_row_reference(
 paragraph INTEGER NOT NULL REFERENCES scope_condition_text,table_id TEXT,row_index INTEGER,field TEXT,
 source_cell INTEGER NOT NULL REFERENCES inventory_item,
 PRIMARY KEY(paragraph,table_id,row_index,field));
"""


def update(db,item,state,scope,literal,reason,context,refs=()):
    db.execute("UPDATE item_scope_review SET review_state=?,scope=?,reviewed_literal=?,reason=?,structured=? WHERE item=?",
               (state,scope,literal,reason,j(context),item))
    db.execute("UPDATE inventory_item SET status=?,reason=? WHERE id=?",('scope_'+state,reason,item))
    for ref,relation in set(refs):
        db.execute("INSERT OR IGNORE INTO item_scope_evidence VALUES(?,?,?)",(item,ref,relation))


def cells(db,src):
    by_key={r['source_key']:r for r in db.execute("""SELECT i.id,i.source_key,i.document,i.page,
             coalesce(f.decoded_literal,i.literal) reading FROM inventory_item i LEFT JOIN font_decoding f ON f.item=i.id
             WHERE i.kind='table_cell'""")}
    slots={}
    for table,r,c,k in src.execute("SELECT table_id,row_index,col_index,owner_cell_id FROM table_slot_verification WHERE owner_cell_id IS NOT NULL"):
        slots.setdefault(table,{})[r,c]=by_key[k]
    for i in db.execute("SELECT * FROM scope_review_open WHERE kind='table_cell'").fetchall():
        s=json.loads(i['structured'])['slots']
        if not s:
            continue
        t,r,c=s[0]
        p=t[:7]
        value=i['reviewed_literal']
        key=value.casefold().replace('- ','')
        val=lambda rr,cc: normalized(slots[t][rr,cc]['reading'])
        iid=lambda rr,cc: slots[t][rr,cc]['id']
        scope='table_header'
        state='header_bound'
        role=None
        context={}
        refs=[]
        if not value and i['document']==CID_DOC:
            role,scope,state='decoded_spacing','layout','layout_recorded'
        elif p in ('83c97c8','f696ef6','063dcbe','1ab0392','8c5e86f','20771db') and r==0 and key in ('radgröße','radausführung'):
            role={'radgröße':'wheel_size_header','radausführung':'wheel_variant_header'}[key]
        elif p in ('e1af37d','533c5e8') and val(r,0) in ('Radgröße:','Einpreßtiefe [mm]: ET'):
            role='wheel_size' if val(r,0)=='Radgröße:' else 'wheel_offset_mm'
            scope,state='report_form_value_only','header_bound' if c==0 else 'field_bound'
            refs=[(iid(r,0),'field_label')]
        elif key in ('radbefestigung','radfestigkeit','kennzeichnungen rad / zentrierring'):
            role='report_section_heading'
        elif p in ('b64d994','f1c7b5e') and re.fullmatch(r'Bereich (?:30-Grad vor(?: und 50-Grad hinter)?|50-Grad hinter) der Radmitte',value):
            role,scope,state='coverage_illustration_angles','illustrated_coverage_not_vehicle_assignment','field_bound'
            refs=[(iid(0,c),'illustrated_axle_heading')]
            context={'axle':1 if p=='b64d994' else 2,'before_deg':30 if ' vor' in value else None,'after_deg':50 if ' hinter' in value else None}
        elif p in ('90cb2dd','4309431','818ee15','12e421d','06fa9ca') and r==0:
            assert val(0,0)=='Technischer Bericht' and re.fullmatch(r'\d{2}\.\d{2}\.\d{4}',val(0,2))
            role=('supporting_document_subject','supporting_document_identifier','supporting_document_date','supporting_document_issuer')[c]
            scope,state='listed_supporting_document_only','field_bound'
            refs=[(iid(0,0),'row_subject')]
        elif p in ('69b37cc','0ffabf4') and c==3 and val(0,3)=='Mitten loch (mm)':
            role='wheel_bore_mm'
            scope,state=('table_header','header_bound') if r==0 else ('wheel_variant_row','field_bound')
            refs=[(iid(0,3),'column_heading')]
        elif p=='def12b0' and c==8 and r>1 and val(r,1)=='AKS 6' and value=='09/25':
            role,scope,state='valid_from_manufacture_month','wheel_variant_row','field_bound'
            refs=[(iid(1,8),'column_heading'),(iid(r,0),'wheel_variant_selector'),(iid(r,1),'wheel_marking')]
            context={'wheel_variant':val(r,0),'wheel_marking':'AKS 6'}
        elif p in ('4dc2809','dccf27f'):
            scope='worked_example_only'
            if r<2:
                role='worked_example_heading'
            elif r in (2,3,4):
                role=('example_field_label','old_registration_field','registration_part_I_field',
                      'example_axle_load_or_speed','example_required_li_gsy','example_alternative_li_gsy')[c]
                state='field_bound'
                context={'axle':r-1 if r in (2,3) else None}
                refs=[(iid(r,0),'printed_example_row_label')]
        elif p=='4166ca8':
            if r==0:
                role='speed_reference_chart_heading'
            elif re.fullmatch(r'bis \d+',val(r,0)) and val(r,1).isdigit() and val(r,2) in 'PQRSTUH':
                role=('registered_max_speed_limit_kmh','speed_with_tolerance_kmh','required_speed_symbol')[c]
                scope,state='report_reference_chart_only','field_bound'
                refs=[(iid(0,c),'reference_chart_heading'),(iid(r,0),'reference_speed_threshold')]
                context={'registered_speed':val(r,0),'speed_with_tolerance':val(r,1)}
        if role:
            why='Physical table and printed label establish this role. Scope is limited to the cited section or row.'
            update(db,i['item'],state,scope,value,why,{'role':role,**context},refs)
            db.execute("INSERT INTO scope_cell_role VALUES(?,?,?,?,?,?,?,?)",
                       (i['item'],t,r,c,role,scope,value,j(context)))


def paragraphs(db,src):
    by_page=defaultdict(list)
    by_loc={}
    for i in db.execute("""SELECT i.id,i.document,i.page,i.lines,i.bbox,coalesce(f.decoded_literal,i.literal) reading
         FROM inventory_item i LEFT JOIN font_decoding f ON f.item=i.id WHERE i.kind='native_line' ORDER BY i.document,i.page"""):
        seq=json.loads(i['lines'])[0]
        by_page[i['document'],i['page']].append((seq,i))
        by_loc[i['document'],i['page'],seq]=i
    target={r[0] for r in db.execute("SELECT item FROM scope_review_open WHERE kind='native_line'")}
    sources=defaultdict(list)
    candidates={}
    required={}
    cell_refs={}
    for t,r,field,cell in src.execute('SELECT table_id,row_index,field,cell_id FROM application_evidence WHERE cell_id IS NOT NULL'):
        cell_refs.setdefault((t,r,field),set()).add(cell)
    cell_ids=dict(db.execute("SELECT source_key,id FROM inventory_item WHERE kind='table_cell'"))
    for row in src.execute("""SELECT a.table_id,a.row_index,a.field,a.code,a.state,a.definitions,t.document
         FROM application_condition_review a JOIN category_table t ON t.id=a.table_id
         WHERE a.state IN ('same_pdf_glossary_paragraph','unique_same_pdf_candidate')"""):
        defs=json.loads(row['definitions'])
        if len(defs)!=1:
            continue
        e=defs[0]
        if e['document']!=row['document'] or not e.get('lines') or not e.get('literal'):
            continue
        k=e['document'],e['page'],tuple(e['lines']),row['code']
        if k not in candidates:
            source=[by_loc.get((k[0],k[1],x)) for x in k[2]]
            if any(x is None for x in source):
                candidates[k]=None
                continue
            raw=normalized(' '.join(x['reading'] for x in source))
            literal=normalized(e['literal'])
            if not raw or not re.match(r'^'+re.escape(row['code'])+r'(?:[.)]|\s)',raw) or raw!=literal:
                candidates[k]=None
                continue
            if re.search(r'(?:^| )\d[A-Z0-9]{2}\)',raw[4:]):
                candidates[k]=None
                continue
            candidates[k]=(source,literal)
        if candidates[k] and row['state']=='same_pdf_glossary_paragraph':
            loc=(row['table_id'],row['row_index'],row['field'])
            ids=cell_refs.get(loc,set())
            if len(ids)==1:
                identifier=next(iter(ids))
                if identifier in cell_ids:
                    required.setdefault(k,set()).add((*loc,cell_ids[identifier]))

    for (doc,page),pairs in by_page.items():
        physical=[]
        for seq,i in sorted(pairs,key=lambda x:x[0]):
            value=normalized(i['reading'])
            if not value or not i['bbox']:
                continue
            box=json.loads(i['bbox'])
            if box[2]<=28:
                continue
            physical.append((seq,i,value,box))
        for n,(seq,i,value,box) in enumerate(physical):
            m=re.match(r'^([A-Z0-9]{3})\)\s+\D',value)
            if m and any(c.isdigit() for c in m[1]) and 62<=box[0]<=78:
                stop=n+1
                for _,_,v,b in physical[stop:]:
                    if not (box[0]+18<=b[0]<=box[0]+34) or not (0<b[1]-physical[stop-1][3][1]<=16):
                        break
                    stop+=1
                fragment=physical[n:stop]
                if not fragment[-1][2].endswith(('.','!','?')) or any(re.search(r'(?:^| )\d[A-Z0-9]{2}\)',x[2][4:] if x==fragment[0] else x[2]) for x in fragment):
                    continue
                k=doc,page,tuple(x[0] for x in fragment),m[1]
                literal=' '.join(x[2] for x in fragment)
                if not candidates.get(k):
                    candidates[k]=([x[1] for x in fragment],literal)
            if n+1>=len(physical):
                continue
            seq2,i2,v2,b2=physical[n+1]
            if abs(b2[0]-box[0])>1 or not (0<b2[1]-box[1]<=15):
                continue
            literal=value+' '+v2
            if re.fullmatch(r'Im Fahrzeug vorgeschriebene Fahrzeugsysteme, z\. B\. Reifendruckkontrollsysteme, müssen nach Anbau der Sonderräder funktionsfähig bleiben\.',literal):
                k=doc,page,(seq,seq2),'vehicle_system_function_after_wheel_installation'
            elif re.fullmatch(r'Der Fahrzeughalter muss auf die Kontrolle des Anzugsmoments der Befestigungsmittel nach einer Wegstrecke von 50\s*km hingewiesen werden\.',literal):
                k=doc,page,(seq,seq2),'fastener_torque_recheck_after_50_km_notice'
            else:
                continue
            candidates[k]=([i,i2],literal)

    for k,entry in candidates.items():
        if entry:
            for i in entry[0]:
                if i['id'] in target:
                    sources[i['id']].append(k)
    stored={}
    for item,kk in sources.items():
        codes={k[3] for k in kk}
        if len(codes)!=1:
            continue
        k=max(kk,key=lambda x:(len(x[2]),bool(required.get(x))))
        source,literal=candidates[k]
        key=k[3]
        if k not in stored:
            ids=[x['id'] for x in source]
            mode='general_installation_statement' if len(key)>3 else 'document_local_coded_condition'
            pid=db.execute('INSERT INTO scope_condition_text(document,page,code,classification,literal,source_ids) VALUES(?,?,?,?,?,?)',
                           (k[0],k[1],None if len(key)>3 else key,mode,literal,j(ids))).lastrowid
            db.executemany('INSERT INTO scope_condition_text_source VALUES(?,?)',((pid,x) for x in ids))
            db.executemany('INSERT INTO scope_condition_row_reference VALUES(?,?,?,?,?)',
                           ((pid,*r) for r in sorted(required.get(k,set()))))
            stored[k]=pid
        local=next(x['reading'] for x in source if x['id']==item)
        if len(key)>3:
            scope='printed_general_installation_statement'
            reason='Adjacent source lines form one complete general installation statement. It carries no new torque or vehicle assignment.'
        elif required.get(k):
            scope='document_local_condition_with_explicit_glossary_references'
            reason='This line belongs to a source-verbatim condition. Only cited physical rows with confirmed same-PDF glossary references are linked.'
        else:
            scope='document_local_coded_condition_only'
            reason='The printed code and adjacent source lines establish the condition text. A specific vehicle or axle still requires a separately resolved row reference.'
        update(db,item,'field_bound',scope,local,reason,{'paragraph_id':stored[k],'role':key},
               [(x['id'],'same_printed_paragraph_line') for x in source if x['id']!=item])


def main():
    with closing(catalog.connect()) as src,closing(sqlite3.connect(RESULT)) as db:
        db.row_factory=sqlite3.Row
        db.execute('PRAGMA foreign_keys=ON')
        db.executescript(SCHEMA)
        with db:
            cells(db,src)
            paragraphs(db,src)
            assert not db.execute('PRAGMA foreign_key_check').fetchall()
            assert db.execute('PRAGMA integrity_check').fetchone()[0]=='ok'
        report=json.loads(REPORT.read_text(encoding='utf-8'))
        report['decisions']=[dict(r) for r in db.execute('SELECT kind,review_state,count(*) AS items FROM scope_review_with_source GROUP BY 1,2')]
        report['cell_scopes']=dict(db.execute('SELECT scope,count(*) FROM scope_cell_role GROUP BY scope'))
        report['condition_paragraphs']=db.execute('SELECT count(*) FROM scope_condition_text').fetchone()[0]
        report['explicit_condition_row_references']=db.execute('SELECT count(*) FROM scope_condition_row_reference').fetchone()[0]
        report['evidence_links']=db.execute('SELECT count(*) FROM item_scope_evidence').fetchone()[0]
        REPORT.write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
        print(j(report))


if __name__=='__main__':
    main()


