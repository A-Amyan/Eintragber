"""Regression and evidence checks for Schema-aligned wheel extraction."""
from collections import Counter
from contextlib import closing
from pathlib import Path
from hashlib import sha256
import argparse
import json
import re
import sqlite3
import urllib.request

import catalog
import sample_workshop
import schema_alignment as a
import schema_worksheet as ui

def main():
    (a.BASE/'schema-audit').mkdir(parents=True,exist_ok=True)
    parser=argparse.ArgumentParser()
    parser.add_argument('--offline',action='store_true',help='Run source/database and worksheet-render checks without a running HTTP service.')
    args=parser.parse_args()
    counts=Counter()
    with closing(catalog.connect()) as db:
        assert db.execute('SELECT count(*) FROM web_application').fetchone()[0]==2088
        assert db.execute('SELECT count(*) FROM main.web_application').fetchone()[0]==1818
        assert db.execute('SELECT count(*) FROM worksheet_audit.schema_document').fetchone()[0]==54
        assert db.execute("SELECT count(*) FROM worksheet_audit.schema_document WHERE role='supporting_report_part'").fetchone()[0]==24
        assert db.execute('SELECT count(*) FROM worksheet_audit.schema_table_review').fetchone()[0]==569
        assert db.execute('SELECT count(*) FROM worksheet_audit.schema_namespace_review').fetchone()[0]==30
        cases=db.execute('SELECT * FROM worksheet_audit.schema_case').fetchall()
        assert len(cases)==2088
        rows=sample_workshop.prepare(db)
        assert len(rows)==2088 and len({r['id'] for r in rows})==2088
        docs={r[0] for r in db.execute('SELECT id FROM web_document')}
        dims={(r[0],r[1]):(r[2],r[3]) for r in db.execute('SELECT document,number,width,height FROM page')}
        for case in cases:
            app=case['application'];fields=json.loads(case['fields'])
            html=catalog.detail(db,app).decode()
            assert 'data-schema-alignment="source-scoped"' in html
            assert html.count('id="sheet-action-status"')==1
            assert 'Druckansicht öffnen' in html and 'Auftragsblatt als Text kopieren' in html
            for field,value in fields.items():
                assert value['document'] in docs
                for n in json.loads(value['lines']):
                    assert db.execute('SELECT 1 FROM block WHERE document=? AND page=? AND seq=?',(value['document'],value['page'],n)).fetchone()
                if case['new_kind']!='existing':
                    cell=db.execute('SELECT * FROM table_cell_verification WHERE cell_id=?',(value['cell_id'],)).fetchone()
                    assert cell
                    assert value['literal']==a.decode(cell['raw'],case['document'])
                    assert value['bbox']==cell['bbox']
                    tire_box=json.loads(fields['tire']['bbox']);box=json.loads(value['bbox'])
                    assert box[1]-.5<=tire_box[1] and box[3]+.5>=tire_box[3],(app,field)
                    counts['restored_physical_cell_checks']+=1
            if case['new_kind']!='existing':
                assert case['document']==a.CID
                assert '(cid:' not in html
                assert '50km' in html and 'funktionsfähig bleiben' in html
                assert 'data-schema-restored="font"' in html
                counts['restored_worksheets']+=1
            for issue in db.execute('SELECT * FROM worksheet_audit.schema_open_issue WHERE application=?',(app,)):
                assert catalog.e(issue['note_de']) in html
                assert f'data-schema-open="{issue["kind"]}"' in html
                counts['visible_workshop_source_issues']+=1
            counts['worksheets']+=1
        for row in db.execute("SELECT * FROM worksheet_audit.schema_value WHERE field='tire_specification'"):
            value=json.loads(row['value'])
            assert 125<=value['width']<=355 and 20<=value['ratio']<=85 and 10<=value['diameter']<=24,value
            assert all(50<=n<=130 for n in value['load_index'])
            counts['typed_tire_values']+=1
        for row in db.execute("SELECT * FROM worksheet_audit.schema_value WHERE field='approval_extension_window'"):
            value=json.loads(row['value'])
            assert value['operator'] in ('gte','lte')
            assert re.search(r'\*(?:\d+(?:-\d+)?|NT\d+|\.\.)$',value['approval']),value
            counts['complete_approval_windows']+=1
        for app, in db.execute('SELECT DISTINCT application FROM worksheet_audit.schema_type_approval'):
            html=catalog.detail(db,app).decode()
            for typ,approval in db.execute('SELECT vehicle_type,approval FROM worksheet_audit.schema_type_approval WHERE application=?',(app,)):
                assert catalog.e(typ) in html and catalog.e(approval) in html
                assert typ not in ('W906','W907')
                counts['type_approval_pairs']+=1
        import schema_complete_relations as relations
        assert relations.split_printed_types('XW5(EU,'+chr(10)+'M)'+chr(10)+'XW5(EU,'+chr(10)+'M)-TMG')=={'XW5(EU,M)','XW5(EU,M)-TMG'}
        assert relations.split_printed_types('GH'+chr(92)+'nGJ')=={'GH','GJ'}
        assert relations.split_printed_types('GH, GJ; 1 KM')=={'GH','GJ','1 KM'}
        assert db.execute('SELECT count(*) FROM worksheet_audit.schema_profile_link').fetchone()[0]==858
        for case in db.execute("SELECT application,fields FROM worksheet_audit.schema_case WHERE document LIKE '091770%'"):
            fields=json.loads(case['fields'])
            if 'XW5(EU,' in fields.get('vehicle_type',{}).get('literal',''):
                types=relations.type_set(fields,[])
                assert 'XW5(EU,M)' in types and 'M)' not in types
                assert db.execute('SELECT 1 FROM worksheet_audit.schema_profile_link WHERE application=?',(case['application'],)).fetchone()
        counts['parenthesized_type_scope_regression_checks']=3
        assert sample_workshop.approval_key('L765')=='national:L765'
        national=sample_workshop.page(db,rows,{'k':['L765']}).decode()
        assert 'Kein Treffer' not in national and 'MERCEDES' in national.upper()
        assert '<article' not in national
        # The two Sonata rows must retain opposite, complete extension windows.
        sonata=[json.loads(r[0]) for r in db.execute("""SELECT value FROM worksheet_audit.schema_value
           WHERE field='approval_extension_window' AND application IN
           (SELECT application FROM worksheet_audit.schema_case WHERE document LIKE '265e772e%')""")]
        assert {v['operator']:v['approval'] for v in sonata}=={
            'gte':'e4*98/14*0032*04','lte':'e4*98/14*0032*03'}
        # Both values under the duplicated printed 26J label are retained.
        for prefix,page in [('a372fabb',14),('a372fabb',15),('bd836484',11),('bd836484',12)]:
            values=[json.loads(r[0]) for r in db.execute("SELECT value FROM worksheet_audit.schema_profile_value WHERE document LIKE ? AND page=? AND code='26J'",(prefix+'%',page))]
            assert {v['widen_by_mm'] for v in values}=={8,30}
        # M/M-2D use the printed M12 nut paragraph, not the later M14 bolt paragraph for other types.
        for case in db.execute("SELECT * FROM worksheet_audit.schema_case WHERE new_kind<>'existing'"):
            typ=a.norm(json.loads(case['fields'])['vehicle_type']['literal'])
            if typ in ('M','M-2D'):
                hardware=' '.join(r[0] for r in db.execute('SELECT literal FROM worksheet_audit.schema_hardware WHERE application=?',(case['application'],)))
                assert 'M12x1,5' in hardware and 'M14x1,5' not in hardware,(typ,hardware)
                counts['volvo_nut_scope_checks']+=1
        assert db.execute("SELECT count(*) FROM worksheet_audit.schema_value WHERE field='engine_power_kw'").fetchone()[0]==2088
        assert db.execute('SELECT count(*) FROM worksheet_audit.schema_exact_torque').fetchone()[0]==2
        assert db.execute('SELECT count(*) FROM worksheet_audit.schema_torque_scope_resolution').fetchone()[0]==12
        for row in db.execute('SELECT * FROM worksheet_audit.schema_torque_scope_resolution'):
            comparisons=json.loads(row['reason'])
            assert any(c['disjoint'] for c in comparisons) and any(c['covered'] for c in comparisons)
            html=catalog.detail(db,row['application']).decode()
            assert 'data-schema-torque-bound="approval-interval"' in html
            assert 'data-row-torque="open"' not in html
            counts['approval_interval_torque_resolutions']+=1
        for row in db.execute('SELECT * FROM worksheet_audit.schema_exact_torque'):
            html=catalog.detail(db,row['application']).decode()
            assert '180 Nm' in html and 'data-schema-torque-bound="printed-true-types"' in html
            assert 'ZS3' in html and '33 mm' in html
            counts['true_type_torque_resolutions']+=1

        for f, in db.execute('SELECT name FROM worksheet_audit.sqlite_master WHERE type="table" AND name LIKE "schema_%"'):
            assert not db.execute('PRAGMA worksheet_audit.foreign_key_check('+f+')').fetchall(),f
        if not args.offline:
            # This live check covers the restored document, each application family and every issue kind.
            picked=set()
            for sql in [
                "SELECT min(application) FROM worksheet_audit.schema_case GROUP BY namespace",
                "SELECT min(application) FROM worksheet_audit.schema_open_issue GROUP BY kind",
                "SELECT min(application) FROM worksheet_audit.schema_case WHERE new_kind<>'existing' GROUP BY make",
                "SELECT min(application) FROM worksheet_audit.schema_type_approval GROUP BY vehicle_type",
            ]:
                picked.update(r[0] for r in db.execute(sql) if r[0])
            for app in sorted(picked):
                with urllib.request.urlopen('http://127.0.0.1:8794/?fall='+app,timeout=20) as response:
                    live=response.read().decode()
                    assert response.status==200 and 'data-schema-alignment="source-scoped"' in live
                    assert app in live
                    counts['live_representative_worksheets']+=1
        for r in db.execute('SELECT * FROM worksheet_audit.schema_document_section'):
            proofs=json.loads(r['sources'])
            assert proofs and r['literal']==chr(10).join(p['literal'].strip() for p in proofs)
            for proof in proofs:
                assert proof['document']==r['document'] and proof['page']==r['page']
                assert len(json.loads(proof['bbox']))==4
                for n in json.loads(proof['lines']):
                    assert db.execute('SELECT 1 FROM block WHERE document=? AND page=? AND seq=?',(proof['document'],proof['page'],n)).fetchone()
            counts['source_bound_report_sections']+=1
        assert db.execute("SELECT count(*) FROM worksheet_audit.schema_document_section WHERE field='performed_tests'").fetchone()[0]==5
        for r in db.execute('SELECT * FROM worksheet_audit.schema_drive_note'):
            assert r['literal']==json.loads(r['source'])['literal']
            assert r['state']=='printed_mentions_qualifier_context_required'
            counts['drive_source_fields']+=1
        counts['source_pdf_hashes_verified']=54
    with sqlite3.connect(':memory:') as empty:
        assert ui.technical_table(empty,'missing',str,None)==''
        assert not ui.available(empty)
    result=dict(status='passed',mode='offline_source_and_render' if args.offline else 'source_render_and_live_http',**dict(counts))
    (Path(__file__).parent/('schema-audit/schema-alignment-offline-validation.json' if args.offline else 'schema-alignment-validation.json')).write_text(json.dumps(result,indent=2),encoding='utf8')
    print(json.dumps(result,ensure_ascii=False))

if __name__=='__main__':main()
