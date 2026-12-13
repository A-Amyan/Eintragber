"""Extract wheel-arch profile dimensions with per-cell source anchors."""
from collections import defaultdict
from contextlib import closing
import json
from pathlib import Path
import re
import sqlite3

BASE=Path(__file__).resolve().parent
CODE=re.compile(r'^[A-Z0-9]{3}$')
NUMBER=r'(\d+(?:[.,]\d+)?)'


def j(x):
    return json.dumps(x,ensure_ascii=False)


def num(raw):
    return float(raw.replace(',','.'))


def main():
    with closing(sqlite3.connect(BASE/'wheel-sample-scoped.sqlite')) as db:
        db.row_factory=sqlite3.Row
        db.execute('PRAGMA foreign_keys=ON')
        with db:
            db.execute("""CREATE TABLE rework_profile_value(
                table_id TEXT,row_index INTEGER,document TEXT,page INTEGER,code TEXT,
                x_mm REAL,y_mm REAL,widen_by_mm REAL,inspection_axle TEXT,
                sources TEXT,state TEXT,PRIMARY KEY(table_id,row_index),
                FOREIGN KEY(table_id) REFERENCES category_table,
                FOREIGN KEY(document,page) REFERENCES page(document,number))""")
            db.execute("""CREATE TABLE rework_profile_binding(
                table_id TEXT,row_index INTEGER,field TEXT,code TEXT,profile_table_id TEXT,profile_row INTEGER,state TEXT,
                PRIMARY KEY(table_id,row_index,field,code,profile_table_id,profile_row),
                FOREIGN KEY(table_id,row_index,field,code) REFERENCES application_condition_review,
                FOREIGN KEY(profile_table_id,profile_row) REFERENCES rework_profile_value)""")
            db.execute("""CREATE TABLE rework_profile_row_issue(
                 table_id TEXT,row_index INTEGER,document TEXT,page INTEGER,sources TEXT,state TEXT,
                 PRIMARY KEY(table_id,row_index),FOREIGN KEY(table_id) REFERENCES category_table,
                 FOREIGN KEY(document,page) REFERENCES page(document,number))""")
            for t in db.execute("""SELECT t.* FROM category_table t WHERE EXISTS(
                SELECT 1 FROM block b WHERE b.document=t.document AND b.page=t.page AND trim(b.raw)='Nacharbeitsprofile Fahrzeug')"""):
                rows=defaultdict(dict)
                for cell in db.execute("""SELECT s.row_index,s.col_index,c.* FROM table_slot_verification s
                   LEFT JOIN table_cell_verification c ON c.cell_id=s.owner_cell_id
                   WHERE s.table_id=? ORDER BY s.row_index,s.col_index""",(t['id'],)):
                    rows[cell['row_index']][cell['col_index']]=cell
                if not rows or 0 not in rows:
                    continue
                header=[' '.join((r['raw'] or '').split()) for r in rows[0].values()]
                if len(header) not in (4,5) or header[0]!='Auflagen' or header[-1]!='Achse' or 'von [mm] bis [mm]' not in header[1]:
                    continue
                for i,slots in rows.items():
                    if i==0:
                        continue
                    raw=[(r['raw'] or '').strip() for r in slots.values()]
                    src=[dict(field=n,cell=r['cell_id'],document=r['document'],page=r['page'],literal=r['raw'],
                              lines=json.loads(r['lines']),bbox=json.loads(r['bbox'])) for n,r in slots.items() if r['cell_id']]
                    x=re.fullmatch(r'x\s*=\s*'+NUMBER,raw[1]) if len(raw)>2 else None
                    y=re.fullmatch(r'y\s*=\s*'+NUMBER,raw[2]) if len(raw)>2 else None
                    delta=re.fullmatch(NUMBER,raw[3]) if len(raw)==5 else None
                    if len(raw)!=len(header) or not CODE.fullmatch(raw[0]) or not x or not y or raw[-1] not in ('VA','HA') or len(raw)==5 and not delta:
                        db.execute('INSERT INTO rework_profile_row_issue VALUES(?,?,?,?,?,?)',
                                   (t['id'],i,t['document'],t['page'],j(src),'profile_shape_requires_literal_review'))
                        continue
                    db.execute('INSERT INTO rework_profile_value VALUES(?,?,?,?,?,?,?,?,?,?,?)',
                               (t['id'],i,t['document'],t['page'],raw[0],num(x[1]),num(y[1]),num(delta[1]) if delta else None,
                                'front' if raw[-1]=='VA' else 'rear',j(src),'inspection_axle_not_wheel_mounting_axis'))
            query="""SELECT c.table_id,c.row_index,c.field,c.code,p.table_id,p.row_index
                FROM application_condition_review c JOIN application_decision a USING(table_id,row_index)
                JOIN rework_profile_value p ON p.document=a.document AND p.code=c.code
                WHERE (SELECT count(*) FROM rework_profile_value x WHERE x.document=p.document AND x.code=p.code)=1"""
            for row in db.execute(query).fetchall():
                db.execute('INSERT INTO rework_profile_binding VALUES(?,?,?,?,?,?,?)',(*row,'same_vehicle_annex_code'))
        assert not db.execute('PRAGMA foreign_key_check').fetchall()
        assert db.execute('PRAGMA integrity_check').fetchone()[0]=='ok'
        p=BASE/'scope-coverage.json'
        report=json.loads(p.read_text(encoding='utf-8'))
        for t in ['rework_profile_value','rework_profile_binding','rework_profile_row_issue']:
            report[t]=db.execute(f'SELECT count(*) FROM {t}').fetchone()[0]
        p.write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
        print(j(report))


if __name__=='__main__':
    main()

