"""Record visually checked continuations of truncated condition candidates."""
from contextlib import closing
import json
import sqlite3
import zlib

import catalog
from build_comprehensive_inventory import DB,REPORT
from reconcile_information import j
from verify_comprehensive_conditions import norm

CASES=[
 ('a372fabb','10B',[(7,[67,68,69,70]),(8,[8,9,10,11])]),
 ('44226fba','10B',[(7,[63,64,65,66]),(8,[8,9,10,11])]),
 ('bd836484','10B',[(6,[62,63,64,65,66,67]),(7,[8,9])]),
 ('4bccb6bb','10B',[(3,[64,65,66,67,68,69]),(4,[8,9])]),
 ('bd836484','24M',[(8,[62,63,64,65,66]),(9,[8,9])]),
 ('a1dfe37b','248',[(12,[52,53,54,55]),(13,[7,8])]),
 ('a372fabb','246',[(9,[60,61,62,63]),(10,[8,9])]),
 ('eee92d94','74A',[(3,[62,63]),(4,[8,9])]),
 ('0e35494a','246',[(7,[55,56]),(8,[7,8,9,10])]),
 ('711302d1','10B',[(1,[61,62]),(2,[8,9,10,11,12,13])]),
 ('2f0585a4','10B',[(1,[59,60,61,62,63,64]),(2,[8,9])]),
 ('6b9c6eec','10B',[(1,[60,61,62]),(2,[8,9,10,11,12])]),
 ('0a600d35','248',[(17,[39,43,45,46,47,48])]),
 ('4bccb6bb','247',[(5,[27,28,29,31,34,36])]),
 ('020d419c','830',[(5,[49,50,51])]),
 ('bd836484','245',[(8,[27,28,29,31,34,37])]),
 ('135a8ae7','BF1',[(4,[28,29,30,31])]),
 ('4bccb6bb','241',[(4,[63,64,65]),(5,[8,9])]),
 ('2f0585a4','247',[(2,[62,63,64,65]),(3,[8,9])]),
 ('0a600d35','246',[(17,[27,28,29,30,32,35])]),
 ('11449de8','124',[(2,[39,42])]),
 ('4bccb6bb','7HZ',[(7,[63,64]),(8,[8,9])]),
]
SCHEMA="""
CREATE TABLE IF NOT EXISTS full_visual_clause_continuation(
 application TEXT,field TEXT,code TEXT,original_candidate TEXT NOT NULL,
 final_literal TEXT NOT NULL,source_locations TEXT NOT NULL,reason TEXT NOT NULL,
 PRIMARY KEY(application,field,code),FOREIGN KEY(application,field,code)
 REFERENCES full_application_condition(application,field,code));
"""


def anchors(src,out,doc,page,lines):
    p=src.execute('SELECT objects,width FROM page WHERE document=? AND number=?',(doc,page)).fetchone()
    glyphs={g['seq']:g for g in json.loads(zlib.decompress(p['objects']))['chars']}
    evidence=[]
    for n in lines:
        b=src.execute("""SELECT id,raw,members FROM block WHERE document=? AND page=? AND seq=?""",(doc,page,n)).fetchone()
        members=json.loads(zlib.decompress(b['members']))
        g=sorted([glyphs[x] for x in members],key=lambda c:(c['bbox'][0],c['seq']))
        chars=[(x,c) for c in g for x in c['text'] if not x.isspace()]
        assert ''.join(x for x,c in chars)==''.join(b['raw'].split()),(doc[:8],page,n)
        p1=0
        outtext=[]
        kept=[]
        margin=[]
        for x in b['raw']:
            if x.isspace():
                outtext.append(x)
                continue
            _,c=chars[p1]
            p1+=1
            if c['bbox'][2]<27:
                assert all(a in '0123456789§*' for a in c['text'])
                margin.append({'seq':c['seq'],'literal':c['text'],'bbox':c['bbox']})
            else:
                outtext.append(x)
                kept.append(c)
        box=[min(c['bbox'][0] for c in kept),min(c['bbox'][1] for c in kept),
             max(c['bbox'][2] for c in kept),max(c['bbox'][3] for c in kept)]
        item=out.execute("SELECT id FROM inventory_item WHERE kind='native_line' AND source_key=?",(b['id'],)).fetchone()[0]
        evidence.append({'item':item,'page':page,'line':n,'bbox':box,'literal':norm(''.join(outtext)),'removed_margin':margin})
    return evidence


def main():
    with closing(catalog.connect()) as src,closing(sqlite3.connect(DB)) as out:
        out.row_factory=sqlite3.Row
        out.execute('PRAGMA foreign_keys=ON')
        out.executescript(SCHEMA)
        with out:
            for prefix,code,pages in CASES:
                doc=out.execute("SELECT document FROM inventory_document WHERE document LIKE ?",(prefix+'%',)).fetchone()[0]
                e=[i for page,lines in pages for i in anchors(src,out,doc,page,lines)]
                text=norm(' '.join(i['literal'] for i in e))
                assert text.startswith(code+')') and (text.endswith(('.','"')) or code=='BF1' and text.endswith('204 Nm')),(prefix,code,text)
                reason='The printed continuation was checked visually at the cited line boundaries. All retained lines come from the same document and the application cell preserves its code.'
                payload=[{'document':doc,'literal':text,'evidence':e}]
                rows=out.execute("SELECT * FROM full_condition_open WHERE row_document=? AND code=?",(doc,code)).fetchall()
                if not rows:
                    continue
                for r in rows:
                    out.execute('INSERT INTO full_visual_clause_continuation VALUES(?,?,?,?,?,?,?)',
                                (r['application'],r['field'],code,r['definition'],text,j(e),reason))
                    out.execute("UPDATE full_application_condition SET state='verified_physical_row_and_literal',definition=?,reason=? WHERE application=? AND field=? AND code=?",
                                (j(payload),reason,r['application'],r['field'],code))
                    out.execute("""UPDATE full_condition_check SET result='confirmed',method='visual_clause_continuation',
                                reason=?,definition_items=? WHERE application=? AND field=? AND code=?""",
                                (reason,j([i['item'] for i in e]),r['application'],r['field'],code))
            assert not out.execute('PRAGMA foreign_key_check').fetchall()
            assert out.execute('PRAGMA integrity_check').fetchone()[0]=='ok'
        report=json.loads(REPORT.read_text(encoding='utf-8'))
        report['application_conditions']=dict(out.execute('SELECT state,count(*) FROM full_application_condition GROUP BY state'))
        report['new_clause_checks']=dict(out.execute('SELECT result,count(*) FROM full_condition_check GROUP BY result'))
        report['unresolved_clause_reasons']=dict(out.execute("SELECT reason,count(*) FROM full_condition_check WHERE result='open' GROUP BY reason"))
        report['visual_clause_continuation_rows']=out.execute('SELECT count(*) FROM full_visual_clause_continuation').fetchone()[0]
        REPORT.write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
        print(j(report))


if __name__=='__main__':
    main()


