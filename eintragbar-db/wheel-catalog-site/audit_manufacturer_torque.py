"""Regression check for source-scoped OEM torque comparison on all 62 target rows."""
from collections import Counter
from contextlib import closing
from html import unescape
from pathlib import Path
from urllib.parse import urlsplit
import hashlib
import json
import re
import urllib.request

import catalog

def main():
    totals = Counter()
    with closing(catalog.connect()) as db:
        rows = db.execute('SELECT * FROM worksheet_audit.manufacturer_torque_review').fetchall()
        assert len(rows) == 62
        assert Counter(r['result'] for r in rows) == {
            'gutachten_conflict_remains':38,
            'oem_specification_conditional':24}
        for row in rows:
            html = catalog.detail(db, row['application']).decode()
            assert html.count('data-manufacturer-review=') == 1
            assert 'data-row-torque="open"' in html
            assert catalog.e(row['note_de']) in html
            assert json.loads(row['model_basis'])['vehicle_type']['document']
            if row['evidence']:
                ev = db.execute('''SELECT e.*, d.source_url, d.local_path, d.pdf_sha256
                  FROM worksheet_audit.manufacturer_torque_evidence e
                  JOIN worksheet_audit.manufacturer_torque_document d ON d.id=e.document
                  WHERE e.id=?''',(row['evidence'],)).fetchone()
                value = (f'{ev["min_nm"]} Nm' if ev['min_nm'] == ev['max_nm']
                         else f'{ev["min_nm"]}–{ev["max_nm"]} Nm')
                assert value in html
                assert ev['source_url'] in unescape(html)
                assert json.loads(ev['source_lines'])
                if ev['pdf_page']:
                    assert f'#page={ev["pdf_page"]}' in html
                if ev['local_path']:
                    page = db.execute('''SELECT * FROM worksheet_audit.manufacturer_torque_page
                                         WHERE document=? AND pdf_page=?''',
                                      (ev['document'],ev['pdf_page'])).fetchone()
                    if ev['locator_kind'] == 'pdf_image_page':
                        assert ev['id'] == 'kia-magentis-2001'
                        assert ev['min_nm'] == ev['max_nm'] == 103
                        assert '103' in page['literal']
                    else:
                        assert ev['literal'] in page['literal']
                    x,y,right,bottom = json.loads(ev['bbox'])
                    width,height = json.loads(page['page_size'])
                    assert 0 <= x < right <= width and 0 <= y < bottom <= height
                totals['numeric_evidence_rows'] += 1
            else:
                assert 'Kein ausreichend zugeordnetes' in html
            if row['initial_state'] == 'conflicting_printed_type_values':
                assert 'data-torque-scope="conflict"' in html
                for candidate in json.loads(row['candidates']):
                    assert str(candidate['torque_nm'])+' Nm' in html
                fields = json.loads(row['model_basis'])
                kind = fields['vehicle_type']['literal'].strip()
                text = fields['row_conditions']['literal']
                if kind == 'BL':
                    expected = 'mazda3-bm' if 'BM/BN' in text else 'mazda3-bl'
                    assert row['evidence'] == expected
                    totals['bm_bn_rows' if 'BM/BN' in text else 'old_bl_rows'] += 1
                else:
                    assert re.search(r'nur CX-\s*5',text)
                    assert row['evidence'] == ('cx5-ke' if kind == 'GH' else 'cx5-kf')
                    totals['cx5_rows'] += 1
            # Exercise the running local server rather than only the rendering helper.
            url = 'http://127.0.0.1:8794/?fall='+row['application']
            with urllib.request.urlopen(url,timeout=20) as response:
                live = response.read().decode()
                assert response.status == 200
                assert 'data-manufacturer-review="'+row['result']+'"' in live
            totals['live_worksheets'] += 1
        versions = db.execute('SELECT * FROM worksheet_audit.manufacturer_report_retrieval').fetchall()
        assert len(versions) == 3
        assert db.execute('SELECT count(*) FROM worksheet_audit.manufacturer_report_application').fetchone()[0] == 38
        assert db.execute('SELECT count(*) FROM worksheet_audit.manufacturer_torque_review_history').fetchone()[0] == 45
        for source in versions:
            assert source['annex_sha256'] == source['original_document']
            assert hashlib.sha256((catalog.BASE/source['annex_path']).read_bytes()).hexdigest() == source['original_document']
            assert hashlib.sha256((catalog.BASE/source['pdf_path']).read_bytes()).hexdigest() == source['pdf_sha256']
            totals['official_current_annexes_verified'] += 1
        for row in rows:
            source = db.execute('SELECT pdf_page FROM worksheet_audit.manufacturer_torque_evidence WHERE id=?',(row['evidence'],)).fetchone()
            if row['initial_state'] == 'conflicting_printed_type_values':
                assert 'bytegleich' in row['note_de']
                refs = json.loads(row['additional_sources'])
                assert any(x['status'] == 'official_current_byte_identical_conflict_remains' for x in refs)
            if row['evidence'] == 'audi-2013-c4':
                assert source['pdf_page'] is None
                assert 'Sammelgruppe' in row['note_de']
                totals['c4_conditional_rows'] += 1
            if row['evidence'] == 'kia-magentis-2001':
                assert source['pdf_page'] == 155
                assert '103 N·m' in row['note_de']
                assert '2001' in row['note_de']
                totals['gd_conditional_rows'] += 1
        for doc in db.execute('SELECT * FROM worksheet_audit.manufacturer_torque_document WHERE local_path IS NOT NULL'):
            data = (catalog.BASE/doc['local_path']).read_bytes()
            assert hashlib.sha256(data).hexdigest() == doc['pdf_sha256']
            totals['pdf_hashes_verified'] += 1
        for table in ('manufacturer_torque_review','manufacturer_torque_evidence','manufacturer_torque_page','manufacturer_torque_locator'):
            assert not db.execute(f'PRAGMA worksheet_audit.foreign_key_check({table})').fetchall()
    # Internal research PDFs are not published through the local website.
    try:
        urllib.request.urlopen('http://127.0.0.1:8794/manufacturer-torque-sources/hyundai-sonata-2002-2006.pdf',timeout=10)
        raise AssertionError('Internal research PDF exposed')
    except urllib.error.HTTPError as error:
        assert error.code == 404
    result = {'status':'passed',**dict(totals)}
    (catalog.BASE/'manufacturer-torque-validation.json').write_text(json.dumps(result,indent=2),encoding='utf8')
    print(json.dumps(result))

if __name__ == '__main__':
    main()

