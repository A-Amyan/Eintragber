"""Resolve the inspected edge cases and verify SQLite source anchors."""
from contextlib import closing
import json
from pathlib import Path
import re
import sqlite3

BASE=Path(__file__).resolve().parent
COORD=re.compile(r'^(?:([xy])\s*=\s*)?(\d+(?:[.,]\d+)?)$')
QUALIFIERS={
 'FZG':r'FZG-\s*Breite',
 'S60':r'nicht S60 Cross\s+Country',
 'V60':r'nicht V60\s+Cross Country',
 'MPV':r';\s*MPV;',
 '974':r'Nur bis 974 kg\s+Achslast',
 '975':r'Nur bis 975 kg zul\.\s+Achslast',
 '161':r'LEVANTE \(Modell 161\)',
 'MAX':r'Galaxy;\s*S-MAX;',
 'MPS':r'Mazda 3 MPS;',
 'FOX':r'nicht FOX Cross;',
 '147':r'nur Alfa 147\s+\(Schrägheck\)',
 'GTA':r'nicht\s+GTA;',
}


def j(x):
    return json.dumps(x,ensure_ascii=False)


def exceptions(db):
    for r in db.execute("SELECT * FROM scoped_reference_decision WHERE state='definition_not_located_in_available_source'").fetchall():
        pattern=QUALIFIERS.get(r['code'])
        m=re.search(pattern,r['literal']) if pattern else None
        if not m:
            continue
        state='explicit_vehicle_text_qualifier'
        value={'literal':m[0]}
        if r['code'] in ('974','975'):
            state='typed_axle_load_ceiling_axle_unspecified'
            value.update(value=int(r['code']),unit='kg',axle=None)
        db.execute("""UPDATE scoped_reference_decision SET state=?,qualifier_value=?
          WHERE table_id=? AND row_index=? AND field=? AND code=?""",
          (state,j(value),r['table_id'],r['row_index'],r['field'],r['code']))
    for r in db.execute("SELECT * FROM scoped_definition WHERE state='source_body_found_boundary_open'").fetchall():
        n=json.loads(r['source_lines'])[-1]
        subsequent=db.execute("""SELECT seq,raw FROM block WHERE document=? AND page=? AND seq>?
          AND kind NOT LIKE 'ocr_%' AND trim(raw)<>'' ORDER BY seq LIMIT 1""",(r['document'],r['page'],n)).fetchone()
        expected={'G81':'K1a Die Radabdeckung','K32':'K3a An Achse 1'}.get(r['code'])
        if expected and subsequent and subsequent['raw'].startswith(expected):
            db.execute("UPDATE scoped_definition SET state='end_verified_next_code_no_terminal_punctuation' WHERE id=?",(r['id'],))
            db.execute("""UPDATE scoped_reference_decision SET state='same_document_definition_bound'
                WHERE state='same_document_definition_partial' AND definition_ids=?""",(j([r['id']]),))
        elif r['code']=='10B' and r['literal'].endswith('als das Zweifache'):
            lines=list(db.execute("""SELECT seq,raw,bbox FROM block WHERE document=? AND page=? AND seq BETWEEN 8 AND 12
                AND kind NOT LIKE 'ocr_%' ORDER BY seq""",(r['document'],r['page']+1)))
            if len(lines)!=5 or not lines[0]['raw'].startswith('der auf Seite 1 dieser Anlage') or not lines[4]['raw'].startswith('11A)'):
                continue
            db.execute('INSERT INTO scoped_definition_continuation VALUES(?,?,?,?,?,?)',
                (r['id'],r['document'],r['page']+1,j([x['seq'] for x in lines[:4]]),
                 j([json.loads(x['bbox']) for x in lines[:4]]),'\n'.join(x['raw'] for x in lines[:4])))
            db.execute("UPDATE scoped_definition SET state='end_verified_next_page_and_next_code' WHERE id=?",(r['id'],))


def rework(db):
    for r in db.execute('SELECT * FROM rework_profile_row_issue').fetchall():
        cells=json.loads(r['sources'])
        vals=[x['literal'].strip() for x in cells]
        if len(vals) not in (4,5):
            continue
        a,b=COORD.fullmatch(vals[1]),COORD.fullmatch(vals[2])
        if not a or not b or vals[-1] not in ('VA','HA'):
            continue
        if any(m[1] is None and m[2]!='0' for m in [a,b]):
            continue
        width=float(vals[3]) if len(vals)==5 else None
        db.execute('INSERT INTO rework_coordinate_range VALUES(?,?,?,?,?,?,?,?,?,?,?,?)',
            (r['table_id'],r['row_index'],r['document'],r['page'],vals[0],a[1],float(a[2]),b[1],float(b[2]),width,
             'front' if vals[-1]=='VA' else 'rear',r['sources']))
    for r in db.execute("""SELECT c.table_id,c.row_index,c.field,c.code,p.table_id,p.row_index
        FROM application_condition_review c JOIN application_decision a USING(table_id,row_index)
        JOIN rework_coordinate_range p ON p.document=a.document AND p.code=c.code
        WHERE (SELECT count(*) FROM rework_coordinate_range x WHERE x.document=p.document AND x.code=p.code)=1"""):
        db.execute('INSERT INTO rework_coordinate_binding VALUES(?,?,?,?,?,?,?)',(*r,'same_vehicle_annex_code_inspection_axis_only'))


def main():
    with closing(sqlite3.connect(BASE/'wheel-sample-scoped.sqlite')) as db:
        db.row_factory=sqlite3.Row
        db.execute('PRAGMA foreign_keys=ON')
        with db:
            db.execute("""CREATE TABLE scoped_definition_continuation(id INTEGER PRIMARY KEY REFERENCES scoped_definition,
                document TEXT,page INTEGER,lines TEXT,regions TEXT,literal TEXT,
                FOREIGN KEY(document,page) REFERENCES page(document,number))""")
            db.execute("""CREATE TABLE rework_coordinate_range(table_id TEXT,row_index INTEGER,document TEXT,page INTEGER,
                code TEXT,from_axis_label TEXT,from_mm REAL,to_axis_label TEXT,to_mm REAL,widen_by_mm REAL,
                inspection_axle TEXT,sources TEXT,PRIMARY KEY(table_id,row_index),
                FOREIGN KEY(table_id,row_index) REFERENCES rework_profile_row_issue,
                FOREIGN KEY(document,page) REFERENCES page(document,number))""")
            db.execute("""CREATE TABLE rework_coordinate_binding(table_id TEXT,row_index INTEGER,field TEXT,code TEXT,
                profile_table_id TEXT,profile_row INTEGER,state TEXT,
                PRIMARY KEY(table_id,row_index,field,code,profile_table_id,profile_row),
                FOREIGN KEY(table_id,row_index,field,code) REFERENCES application_condition_review,
                FOREIGN KEY(profile_table_id,profile_row) REFERENCES rework_coordinate_range)""")
            exceptions(db)
            rework(db)
        assert not db.execute('PRAGMA foreign_key_check').fetchall()
        assert db.execute('PRAGMA integrity_check').fetchone()[0]=='ok'
        for table in ['scoped_reference_decision','scoped_row_axis','scoped_definition','scoped_inline_tire']:
            assert db.execute(f"""SELECT count(*) FROM {table} r JOIN json_each(r.source_lines) j WHERE NOT EXISTS
               (SELECT 1 FROM block b WHERE b.document=r.document AND b.page=r.page AND b.seq=j.value)""").fetchone()[0]==0
        assert db.execute("""SELECT count(*) FROM scoped_reference_decision r JOIN json_each(r.definition_ids) j
             WHERE NOT EXISTS (SELECT 1 FROM scoped_definition d WHERE d.id=j.value AND d.code=r.code)""").fetchone()[0]==0
        assert db.execute("""SELECT count(*) FROM scoped_row_axis r JOIN json_each(r.conditional_evidence) j
             WHERE NOT EXISTS (SELECT 1 FROM block b WHERE b.document=json_extract(j.value,'$.document')
             AND b.page=json_extract(j.value,'$.page') AND b.seq=json_extract(j.value,'$.line'))""").fetchone()[0]==0
        assert db.execute("""SELECT count(*) FROM scoped_drawing_screen s JOIN page_image i USING(document,page)
             WHERE s.sha256<>i.image_sha256""").fetchone()[0]==0
        p=BASE/'scope-coverage.json'
        report=json.loads(p.read_text(encoding='utf-8'))
        for t in ['scoped_definition','scoped_reference_decision','scoped_row_axis']:
            report[t]=dict(db.execute(f'SELECT state,count(*) FROM {t} GROUP BY state'))
        for t in ['rework_coordinate_range','rework_coordinate_binding','scoped_definition_continuation']:
            report[t]=db.execute(f'SELECT count(*) FROM {t}').fetchone()[0]
        report['verified_source_links']=True
        p.write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
        print(j(report))


if __name__=='__main__':
    main()

