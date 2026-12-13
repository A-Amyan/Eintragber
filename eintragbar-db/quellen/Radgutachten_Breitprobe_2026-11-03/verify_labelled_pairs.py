"""Preserve axle-labelled condition pairs and classify unruled tire lines."""
from collections import defaultdict
from contextlib import closing
import json
from pathlib import Path
import re
import sqlite3

from verify_continuations import split_staggered, source_lines, PAGE_LABEL

BASE=Path(__file__).resolve().parent
PAIR=re.compile(r'^\s*([0-9A-Z]{3})\)\s+Folgende Rad/Reifen-Kombination ist zulässig:\s*$')
FRONT=re.compile(r'^\s*Vorderachse:\s*(\d{3}/\d{2}(?:ZR|R)\d{2}C?)\s*$')
REAR=re.compile(r'^\s*Hinterachse:\s*(\d{3}/\d{2}(?:ZR|R)\d{2}C?)\s*$')


def pairs(db):
    db.execute("""CREATE TABLE labelled_tire_pair(document TEXT,clause_page INTEGER,clause_line INTEGER,code TEXT,
       front_page INTEGER,front_line INTEGER,front TEXT,front_bbox TEXT,
       rear_page INTEGER,rear_line INTEGER,rear TEXT,rear_bbox TEXT,qualification TEXT,
       PRIMARY KEY(document,clause_page,clause_line),
       FOREIGN KEY(document,front_page) REFERENCES page(document,number),
       FOREIGN KEY(document,rear_page) REFERENCES page(document,number))""")
    db.execute("""CREATE TABLE labelled_tire_pair_reference(table_id TEXT,row_index INTEGER,field TEXT,code TEXT,
       document TEXT,clause_page INTEGER,clause_line INTEGER,relation TEXT,
       PRIMARY KEY(table_id,row_index,field,code,document,clause_page,clause_line),
       FOREIGN KEY(table_id,row_index,field,code) REFERENCES application_condition_review,
       FOREIGN KEY(document,clause_page,clause_line) REFERENCES labelled_tire_pair)""")
    for doc,page in db.execute("SELECT DISTINCT document,page FROM block WHERE raw LIKE '%Folgende Rad/Reifen-Kombination ist zulässig:%'"):
        rows=[r for r in source_lines(db,doc,page) if r['raw'].strip()]
        for index,start in enumerate(rows):
            match=PAIR.fullmatch(start['raw'])
            if not match or index+2>=len(rows):
                continue
            title,fr=rows[index+1:index+3]
            if title['raw'].strip()!='Reifengröße:' or not (f:=FRONT.fullmatch(fr['raw'])):
                continue
            rear_page=page
            rears=rows[index+3:]
            if not rears or not REAR.fullmatch(rears[0]['raw']):
                next_rows=[r for r in source_lines(db,doc,page+1) if r['raw'].strip()]
                label1=next((m for r in rows[:12] if (m:=PAGE_LABEL.match(r['raw']))),None)
                label2=next(((n,m) for n,r in enumerate(next_rows[:12]) if (m:=PAGE_LABEL.match(r['raw']))),None)
                if not label1 or not label2 or label1[2]!=label2[1][2] or int(label1[1])+1!=int(label2[1][1]):
                    continue
                rears=next_rows[label2[0]+1:]
                rear_page=page+1
            if not rears or not (r:=REAR.fullmatch(rears[0]['raw'])):
                continue
            rr=rears[0]
            qualification=[dict(page=rear_page,line=x['seq'],bbox=json.loads(x['bbox']),raw=x['raw']) for x in rears[1:3]
                           if x['raw'].startswith(('Ist eine der beiden','nur auf einer anderen'))]
            db.execute('INSERT INTO labelled_tire_pair VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?)',
                       (doc,page,start['seq'],match[1],page,fr['seq'],f[1],fr['bbox'],
                        rear_page,rr['seq'],r[1],rr['bbox'],json.dumps(qualification,ensure_ascii=False)))
            for ref in db.execute("""SELECT c.table_id,c.row_index,c.field,c.code FROM application_condition_review c
               JOIN application_decision a USING(table_id,row_index) WHERE a.document=? AND c.code=?""",(doc,match[1])):
                db.execute('INSERT INTO labelled_tire_pair_reference VALUES(?,?,?,?,?,?,?,?)',
                           (*ref,doc,page,start['seq'],'explicit_condition_pair_vehicle_qualifiers_apply'))


def classify(db):
    db.execute("""CREATE VIEW tire_line_disposition AS
      SELECT DISTINCT f.document,f.page,f.line,f.bbox,f.raw,
      CASE
       WHEN EXISTS (SELECT 1 FROM staggered_tire_row s WHERE s.document=f.document AND s.page=f.page AND s.line=f.line)
          THEN 'unruled_staggered_table'
       WHEN EXISTS (SELECT 1 FROM labelled_tire_pair p WHERE p.document=f.document AND
        ((p.front_page=f.page AND p.front_line=f.line) OR (p.rear_page=f.page AND p.rear_line=f.line)))
          THEN 'explicit_axis_pair'
       ELSE 'prose_or_table_review_pending' END AS state
      FROM fact_source f JOIN application_review a ON a.document=f.document AND a.page=f.page AND a.table_bbox=f.bbox
      WHERE f.kind='tire_mention' AND a.table_id IS NULL""")


def main():
    with closing(sqlite3.connect(BASE/'wheel-sample-verified.sqlite')) as db:
        db.row_factory=sqlite3.Row
        db.execute('PRAGMA foreign_keys=ON')
        with db:
            split_staggered(db)
            pairs(db)
            classify(db)
        assert not db.execute('PRAGMA foreign_key_check').fetchall()
        assert db.execute('PRAGMA integrity_check').fetchone()[0]=='ok'
        p=BASE/'verification-coverage.json'
        report=json.loads(p.read_text(encoding='utf-8'))
        for t in ['staggered_tire_row','staggered_condition_reference','labelled_tire_pair','labelled_tire_pair_reference']:
            report[t]=db.execute(f'SELECT count(*) FROM {t}').fetchone()[0]
        report['application_condition_review']=dict(db.execute('SELECT state,count(*) FROM application_condition_review GROUP BY state'))
        report['tire_line_disposition']=dict(db.execute('SELECT state,count(*) FROM tire_line_disposition GROUP BY state'))
        p.write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
        print(json.dumps(report,ensure_ascii=False))


if __name__=='__main__':
    main()

