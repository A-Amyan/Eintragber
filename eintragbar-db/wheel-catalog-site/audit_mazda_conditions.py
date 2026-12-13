"""Verify all Mazda rechecked columns, exact evidence links and guarded appendix scopes."""
from collections import Counter
from contextlib import closing
from html import unescape
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit,parse_qs
import json
import re
import urllib.request

import catalog
import mazda_worksheet

class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links=[]
    def handle_starttag(self,tag,attrs):
        attrs=dict(attrs)
        if tag=='a' and '/quelle/' in attrs.get('href',''):
            self.links.append(attrs['href'])

def main():
    totals=Counter()
    with closing(catalog.connect()) as db:
        rows=db.execute('SELECT * FROM worksheet_audit.mazda_torque_scope ORDER BY application').fetchall()
        assert len(rows)==38
        for row in rows:
            app=row['application']
            fields=json.loads(row['vehicle_selector'])
            candidates=json.loads(row['candidates'])
            assert len({r['torque_nm'] for r in candidates})==2
            assert row['result']=='vehicle_and_hardware_scoped_numeric_torque_open'
            assert '74Averlangt' not in row['note_de']
            records=db.execute('SELECT * FROM worksheet_audit.mazda_condition_review WHERE application=?',(app,)).fetchall()
            for field in ['row_conditions','tire_conditions']:
                tokens={v.strip() for v in fields[field]['literal'].replace('\\n',' ').split(';') if re.fullmatch('[0-9A-Z]{3}',v.strip())}
                assert tokens=={v['code'] for v in records if v['field']==field}
            html=catalog.detail(db,app).decode()
            with urllib.request.urlopen('http://127.0.0.1:8794/?fall='+app,timeout=20) as response:
                live=response.read().decode()
                assert response.status==200
                assert live.count('data-mazda-torque="numeric-assignment-open"')==1
                assert live.count('data-mazda-condition=')==len(records)
                assert catalog.e(row['note_de']) in live
                totals['live_worksheets']+=1
            assert html.count('data-mazda-torque="numeric-assignment-open"')==1
            assert html.count('data-mazda-condition=')==len(records)
            assert 'Auflagen zu Reifen' in html and '>Auflagen<' in html
            assert catalog.e(row['note_de']) in html
            for record in records:
                refs=json.loads(record['sources'])
                doc=json.loads(record['row_source'])['document']
                assert refs and record['literal'].startswith(record['code']+')')
                assert not re.search(r'Benannt unter|Benennungsstelle',record['literal'])
                for ref in refs:
                    item=db.execute('SELECT * FROM worksheet_audit.inventory_item WHERE id=?',(ref['item'],)).fetchone()
                    assert item['document']==doc and item['page']==ref['page']
                    assert ref['line'] in json.loads(item['lines'])
                totals[record['field']]+=1
            links=Links();links.feed(html)
            for raw in links.links:
                parsed=urlsplit(unescape(raw));doc,page=parsed.path.split('/')[-2:];page=int(page)
                args=parse_qs(parsed.query)
                page_html=catalog.source_page(db,doc,page,args)
                assert page_html and b'class="source-marker"' in page_html,(app,raw)
                # Serving only an image of the source page; never the PDF.
                assert b'data:image/png;base64,' in page_html
                totals['verified_source_links']+=1
            for a in db.execute('SELECT * FROM worksheet_audit.mazda_condition_appendix WHERE application=?',(app,)):
                assert f'data-appendix-scope="{a["scope_state"]}"' in html
                if a['scope_state']=='printed_generation_qualifiers_match':
                    assert 'BM/BN' in fields['row_conditions']['literal']
                    assert fields['vehicle_type']['literal'].strip()=='BL'
                if a['scope_state']=='additional_vehicle_qualifiers_require_check':
                    assert catalog.e(a['note_de']) in html
                totals[a['scope_state']]+=1
            totals['applications']+=1
        fixes=[('bd836484','10B','Tragfähigkeit'),('0e35494a','11A','FAHRZEUGIDENTIFIZIERUNGSNUMMER'),
               ('0e35494a','74P','Zentrierringe'),('a372fabb','27H','Nacharbeitsprofile'),
               ('bd836484','12T','Schneekette')]
        for prefix,code,word in fixes:
            record=db.execute('SELECT * FROM worksheet_audit.mazda_condition_review WHERE row_source LIKE ? AND code=? LIMIT 1',('%'+prefix+'%',code)).fetchone()
            assert word in record['literal']
            if prefix=='0e35494a' and code=='74P':
                assert not re.search('DEG|PDI|360|380|Brems',record['literal'])
            if code in ('10B','11A'):
                assert len({r['page'] for r in json.loads(record['sources'])})==2
        totals['numeric_torque_assignments_open']=38
    print(json.dumps(totals,ensure_ascii=False,indent=2))
    (Path(__file__).parent/'mazda-condition-validation.json').write_text(json.dumps(totals,indent=2),encoding='utf8')

if __name__=='__main__':
    main()
