"""Record visually read OCR crops and same-page numeric condition definitions."""
from collections import defaultdict
from contextlib import closing
import json
from pathlib import Path
import re
import sqlite3

OUT = Path(__file__).resolve().parent
KEYS = {
    '8883f1ec': ('', 'graphic_stroke'),
    'f36ec430': ('0', 'drawing_origin_label'),
    '777157d5': ('REIFENPRÜFUNG', 'footer_word'),
    '26416ce4': ('0', 'drawing_origin_label'),
    '6a3e422d': ('REIFENPRÜFUNG', 'footer_word'),
    'd636298a': ('0', 'drawing_origin_label'),
    '871b708b': ('REIFENPRÜFUNG', 'footer_word'),
    '418477d9': ('0', 'drawing_origin_label'),
    'd24be6e2': ('REIFENPRÜFUNG', 'footer_word'),
    '248f36b3': ('REIFENPRÜFUNG', 'footer_word'),
}
START = re.compile(r'^\s*([A-Za-z0-9]{3})\)\s+([A-ZÄÖÜ][a-zäöüß]{2,}\b)')


def j(x):
    return json.dumps(x,ensure_ascii=False)


def record_crops(db):
    db.execute("""CREATE TABLE ocr_visual_decision(
        check_id TEXT PRIMARY KEY REFERENCES ocr_visual_queue,document TEXT,page INTEGER,
        bbox TEXT,image_sha256 TEXT,literal TEXT,disposition TEXT,
        FOREIGN KEY(document,page) REFERENCES page_image(document,page))""")
    for prefix,(literal,disposition) in KEYS.items():
        row, = db.execute("""SELECT q.*,i.image_sha256 AS render_sha FROM ocr_visual_queue q
            JOIN page_image i USING(document,page) WHERE q.check_id LIKE ? AND q.state='visual_read_required'""",(prefix+'%',)).fetchall()
        db.execute('INSERT INTO ocr_visual_decision VALUES(?,?,?,?,?,?,?)',
                   (row['check_id'],row['document'],row['page'],row['bbox'],row['render_sha'],literal,disposition))
        db.execute("UPDATE ocr_visual_queue SET state='visually_read_crop' WHERE check_id=?",(row['check_id'],))


def numeric_definitions(db):
    requested = defaultdict(set)
    for doc,code in db.execute("""SELECT DISTINCT d.document,c.code FROM application_condition_review c
         JOIN application_decision d USING(table_id,row_index)
         WHERE c.state='definition_unlocated' AND c.code GLOB '[0-9][0-9][0-9]'"""):
        requested[doc].add(code)
    found = defaultdict(list)
    for doc,wanted in requested.items():
        tables=defaultdict(list)
        for p,box in db.execute('SELECT page,bbox FROM category_table WHERE document=?',(doc,)):
            tables[p].append(json.loads(box))
        for p,height in db.execute('SELECT number,height FROM page WHERE document=?',(doc,)):
            lines=list(db.execute("""SELECT seq,raw,bbox FROM block WHERE document=? AND page=?
                AND kind NOT LIKE 'ocr_%' ORDER BY seq""",(doc,p)))
            for i,line in enumerate(lines):
                m=START.match(line['raw'])
                if not m or m[1] not in wanted:
                    continue
                x,y,u,v=json.loads(line['bbox'])
                if y>height*.91 or any(a<=x+.5<=c and b<=(y+v)/2<=d for a,b,c,d in tables[p]):
                    continue
                group=[line]
                for follow in lines[i+1:]:
                    a,b,c,d=json.loads(follow['bbox'])
                    if (not follow['raw'].strip() or b>height*.91 or START.match(follow['raw'])
                        or b-json.loads(group[-1]['bbox'])[3]>8 or a<x-1):
                        break
                    group.append(follow)
                found[doc,m[1]].append(dict(document=doc,page=p,lines=[x['seq'] for x in group],
                    regions=[json.loads(x['bbox']) for x in group],literal='\n'.join(x['raw'] for x in group),
                    boundary='same_page_paragraph_candidate'))
    for doc,wanted in requested.items():
        for code in wanted:
            matches=found[doc,code]
            if matches:
                db.execute("""UPDATE application_condition_review SET state=?,definitions=?
                     WHERE code=? AND state='definition_unlocated' AND table_id IN
                       (SELECT id FROM category_table WHERE document=?)""",
                    ('unique_same_pdf_candidate' if len(matches)==1 else 'ambiguous',j(matches),code,doc))


def main():
    with closing(sqlite3.connect(OUT/'wheel-sample-reviewed.sqlite')) as db:
        db.row_factory=sqlite3.Row
        db.execute('PRAGMA foreign_keys=ON')
        with db:
            record_crops(db)
            numeric_definitions(db)
        assert db.execute('PRAGMA integrity_check').fetchone()[0]=='ok'
        assert not db.execute('PRAGMA foreign_key_check').fetchall()
        path=OUT/'review-coverage.json'
        summary=json.loads(path.read_text(encoding='utf-8'))
        for t in ['application_condition_review','ocr_visual_queue']:
            summary[t+'.state']=dict(db.execute(f'SELECT state,count(*) FROM {t} GROUP BY state'))
        summary['ocr_visual_decision']=db.execute('SELECT count(*) FROM ocr_visual_decision').fetchone()[0]
        path.write_text(json.dumps(summary,ensure_ascii=False,indent=2),encoding='utf-8')
        print(j(summary))


if __name__=='__main__':
    main()

