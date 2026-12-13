"""Evidence and worksheet regression checks for the frozen 363-case follow-up."""
from collections import Counter
from contextlib import closing
from hashlib import sha256
from pathlib import Path
import argparse,ast,json,sqlite3,sys,urllib.request
import catalog
import schema_alignment as a
import torque_followup as ui

def main():
    (a.BASE/'schema-audit').mkdir(parents=True,exist_ok=True)
    parser=argparse.ArgumentParser()
    parser.add_argument('--offline',action='store_true',help='Run source/database and worksheet-render checks without a running HTTP service.')
    args=parser.parse_args()
    counts=Counter()
    baseline=json.loads((a.BASE/'torque-followup-baseline.json').read_text(encoding='utf8'))
    with closing(catalog.connect()) as db:
        rows=list(db.execute('SELECT * FROM worksheet_audit.torque_followup_review'))
        assert len(rows)==363 and {r['application'] for r in rows}=={r['application'] for r in baseline}
        assert Counter(r['status'] for r in rows)=={'resolved_source_type_scope':176,'unresolved_source':187}
        source_lines={(r['document'],r['page'],r['seq']) for r in db.execute('SELECT document,page,seq FROM block')}
        for r in rows:
            case=db.execute('SELECT * FROM worksheet_audit.schema_case WHERE application=?',(r['application'],)).fetchone()
            html=catalog.detail(db,r['application']).decode()
            assert catalog.e(r['note_de']) in html
            candidates=json.loads(r['candidates']);types=json.loads(r['type_values'])
            if r['status'].startswith('resolved'):
                assert r['selected_nm'] is not None
                assert 'data-torque-followup="resolved"' in html and 'data-row-torque="open"' not in html
                assert 'Kein Drehmoment eindeutig dieser Quellzeile zugeordnet' not in html
                assert all(v['resolved'] and v['possible']==v['proven']==[r['selected_nm']] for v in types.values())
                assert all(c['value_nm']==r['selected_nm'] for c in candidates if c['match_state']!='excluded')
                assert not db.execute('SELECT 1 FROM worksheet_audit.manufacturer_torque_review WHERE application=?',(r['application'],)).fetchone()
                assert not db.execute("SELECT 1 FROM worksheet_audit.torque_followup_condition_check WHERE application=? AND state='explicit_vehicle_manual_torque_referral'",(r['application'],)).fetchone()
                if case['new_kind']!='existing':assert '<details data-torque-outgoing="reference">' in html
                counts['resolved_worksheets']+=1
            else:
                assert r['selected_nm'] is None and r['reason'] and 'data-torque-followup="unresolved"' in html
                assert 'data-row-torque="open"' in html or 'Kein Drehmoment eindeutig dieser Quellzeile zugeordnet' in html
                counts['unresolved_with_reason']+=1
            # Sources remain original document/page/line references; selected values cannot cross PDFs.
            for p in json.loads(r['evidence']):
                assert p['document']==case['document'],(r['application'],p['document'])
                lines=json.loads(p['lines']) if isinstance(p['lines'],str) else p['lines']
                if not lines:
                    assert not p['literal'].strip()
                    assert db.execute('SELECT 1 FROM page_image WHERE document=? AND page=?',(p['document'],p['page'])).fetchone()
                    if p.get('cell_id'):assert db.execute('SELECT 1 FROM table_cell_verification WHERE cell_id=?',(p['cell_id'],)).fetchone()
                for n in lines:assert (p['document'],p['page'],n) in source_lines
                box=json.loads(p['bbox']) if isinstance(p['bbox'],str) else p['bbox']
                boxes=[box] if len(box)==4 and all(isinstance(v,(int,float)) for v in box) else box
                assert boxes or lines
                assert all(len(q)==4 and q[0]<q[2] and q[1]<q[3] for q in boxes)
                counts['evidence_records_checked']+=1
            f=json.loads(case['fields']);typ=a.norm(f.get('vehicle_type',{}).get('literal'))
            if case['document'].startswith('020d419c') and typ in ('3','E'):
                assert r['selected_nm']==(110 if typ=='3' else 115)
                counts['manufacturer_boundary_gold_cases']+=1
            if case['document'].startswith('cec8618d'):assert r['selected_nm']==110
            if case['document'].startswith('ef03') and 'DM2' in typ:
                text=f['row_conditions']['literal']
                expected=120 if 'Nur C-MAX' in text else 130
                assert r['selected_nm']==expected
                counts['cmax_kuga_gold_cases']+=1
            if case['document'].startswith('0e35494a') and typ=='QL QLE':
                assert r['selected_nm']==120 and {p['page'] for p in json.loads(r['evidence'])} >= {2,3}
                counts['ql_qle_two_page_gold_cases']+=1
            counts['worksheets']+=1
        for issue in db.execute('SELECT * FROM worksheet_audit.torque_followup_source_issue'):
            original=db.execute('SELECT * FROM worksheet_audit.schema_open_issue WHERE id=?',(issue['issue'],)).fetchone()
            assert original and issue['status']=='reviewed_unresolved_source'
            assert issue['reason'] and json.loads(issue['checks']) and json.loads(issue['evidence'])
            html=catalog.detail(db,issue['application']).decode()
            assert catalog.e(issue['note_de']) in html
            counts['source_issues_with_visible_reasons']+=1
        assert counts['source_issues_with_visible_reasons']==20
        checks=list(db.execute('SELECT * FROM worksheet_audit.torque_followup_condition_check'))
        assert len(checks)==5910
        assert sum(r['state']=='explicit_vehicle_manual_torque_referral' for r in checks)==3
        for r in checks:
            original=db.execute('SELECT literal,sources,row_source FROM worksheet_audit.schema_condition WHERE application=? AND field=? AND code=?',(r['application'],r['field'],r['code'])).fetchone()
            assert tuple(original)==(r['literal'],r['sources'],r['row_source'])
        counts['conditions_with_source_screening']=len(checks)
        counts['same_pdf_and_related_part_links']=db.execute('SELECT count(*) FROM worksheet_audit.torque_followup_annex_check').fetchone()[0]
        for table, in db.execute("SELECT name FROM worksheet_audit.sqlite_master WHERE type='table' AND name LIKE 'torque_followup_%'").fetchall():
            assert not db.execute('PRAGMA worksheet_audit.foreign_key_check('+table+')').fetchall()
        for doc,pdf in db.execute('SELECT document,pdf FROM source_pdf'):assert sha256(pdf).hexdigest()==doc
        counts['unchanged_pdf_hashes']=54
        if not args.offline:
            picked={r[0] for r in db.execute("SELECT min(application) FROM worksheet_audit.torque_followup_review GROUP BY status")}
            picked.update(r[0] for r in db.execute('SELECT min(application) FROM worksheet_audit.schema_open_issue GROUP BY kind'))
            for app in picked:
                html=urllib.request.urlopen('http://127.0.0.1:8794/?fall='+app,timeout=20).read().decode()
                if ui.row(db,app):assert 'data-torque-followup=' in html
                assert app in html
                counts['live_worksheets_checked']+=1
    for name in ['review_torque_followup.py','torque_followup.py','schema_worksheet.py','catalog.py']:
        ast.parse((a.BASE/name).read_text(encoding='utf-8-sig'))
    result=dict(status='passed',mode='offline_source_and_render' if args.offline else 'source_render_and_live_http',**counts)
    (a.BASE/('schema-audit/torque-followup-offline-validation.json' if args.offline else 'torque-followup-validation.json')).write_text(json.dumps(result,indent=2),encoding='utf8')
    print(json.dumps(result))
if __name__=='__main__':main()

