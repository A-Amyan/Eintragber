"""Make every condition source and conditional-table anchor queryable."""
from collections import defaultdict
from contextlib import closing
import json
import sqlite3

import catalog
from build_comprehensive_inventory import DB,REPORT
from reconcile_information import j

SCHEMA="""
CREATE TABLE full_condition_anchor(
 application TEXT,field TEXT,code TEXT,item INTEGER REFERENCES inventory_item,role TEXT NOT NULL,
 PRIMARY KEY(application,field,code,item,role),FOREIGN KEY(application,field,code)
 REFERENCES full_application_condition(application,field,code));
"""


def anchor(src,out):
    rows={r['id']:(r['table_id'],r['row_index']) for r in src.execute('SELECT id,table_id,row_index FROM web_application')}
    table_refs=defaultdict(list)
    for r in src.execute('SELECT * FROM web_condition_table_review'):
        table_refs[r['table_id'],r['row_index'],r['field'],r['code']].append(r)
    definitions={r['id']:r for r in src.execute('SELECT * FROM scoped_definition')}
    items={}
    locations={}
    for i in out.execute("SELECT id,document,page,lines FROM inventory_item WHERE kind='native_line'"):
        items[i['id']]=(i['document'],i['page'])
        locations[i['document'],i['page'],json.loads(i['lines'])[0]]=i['id']
    all_rows=out.execute('SELECT * FROM full_application_condition').fetchall()
    for r in all_rows:
        application,field,code=r['application'],r['field'],r['code']
        key=application,field,code
        doc=r['row_document']
        actual=[]
        for loc in json.loads(r['row_lines']):
            if (doc,r['row_page'],loc) in locations:
                actual.append((locations[doc,r['row_page'],loc],'application_row'))
        state=r['state']
        observed=json.loads(r['definition'])
        if state=='cited_table_with_conditional_scope':
            candidates=table_refs[(*rows[application],field,code)]
            assert len(candidates)==1,(key,len(candidates))
            t=candidates[0]
            assert t['document']==doc
            observed=[{'document':doc,'page':t['page'],'lines':json.loads(t['source_lines']),
                       'regions':json.loads(t['regions']),'literal':t['literal'],'table_header_line':t['header_line'],
                       'table_state':t['state']}]
            out.execute('UPDATE full_application_condition SET definition=? WHERE application=? AND field=? AND code=?',(j(observed),*key))
        elif observed and observed[0].get('definitions'):
            entries=[]
            for reference in observed[0]['definitions']:
                d=definitions[reference]
                assert d['document']==doc
                entries.append({'document':doc,'page':d['page'],'lines':json.loads(d['source_lines']),
                                'bbox':json.loads(d['bbox']),'literal':d['literal'],'source_state':d['state']})
            observed=entries
            out.execute('UPDATE full_application_condition SET definition=? WHERE application=? AND field=? AND code=?',(j(observed),*key))
        for e in observed:
            assert e['document']==doc
            for item in e.get('source_items',[]):
                assert items[item][0]==doc
                actual.append((item,'condition_source'))
            for a in e.get('evidence',[]):
                assert items[a['item']]==(doc,a['page'])
                actual.append((a['item'],'condition_source'))
            p=e.get('page')
            for n in e.get('lines',[]):
                if (doc,p,n) in locations:
                    actual.append((locations[doc,p,n],'condition_source'))
            for n in e.get('continuation',{}).get('lines',[]):
                next_page=e['continuation']['page']
                if (doc,next_page,n) in locations:
                    actual.append((locations[doc,next_page,n],'condition_continuation'))
            head=e.get('table_header_line')
            if head and (doc,p,head) in locations:
                actual.append((locations[doc,p,head],'conditional_table_header'))
        assert actual,key
        out.executemany('INSERT INTO full_condition_anchor VALUES(?,?,?,?,?)',((*key,item,role) for item,role in set(actual)))


def main():
    with closing(catalog.connect()) as src,closing(sqlite3.connect(DB)) as out:
        out.row_factory=sqlite3.Row
        out.execute('PRAGMA foreign_keys=ON')
        out.executescript(SCHEMA)
        with out:
            anchor(src,out)
            assert not out.execute('PRAGMA foreign_key_check').fetchall()
            assert out.execute('PRAGMA integrity_check').fetchone()[0]=='ok'
        report=json.loads(REPORT.read_text(encoding='utf-8'))
        report['condition_anchor_count']=out.execute('SELECT count(*) FROM full_condition_anchor').fetchone()[0]
        report['condition_records_without_source_anchor']=out.execute("""SELECT count(*) FROM full_application_condition r WHERE NOT EXISTS(
            SELECT 1 FROM full_condition_anchor a WHERE a.application=r.application AND a.field=r.field AND a.code=r.code AND a.role<>'application_row')""").fetchone()[0]
        REPORT.write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
        print(j({k:report[k] for k in ('condition_anchor_count','condition_records_without_source_anchor')}))


if __name__=='__main__':
    main()

