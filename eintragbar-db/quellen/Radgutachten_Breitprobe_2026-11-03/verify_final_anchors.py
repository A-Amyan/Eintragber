from contextlib import closing
import hashlib,json,sqlite3
from pathlib import Path
import re

out=Path(__file__).resolve().parent
with closing(sqlite3.connect(out/'wheel-sample-verified.sqlite')) as db:
    db.row_factory=sqlite3.Row
    db.execute('PRAGMA foreign_keys=ON')
    with db:
        doc,=db.execute("SELECT hash FROM document WHERE hash LIKE '0e35494a2523%'").fetchone()
        def raw(page,line):
            return db.execute('SELECT raw,bbox FROM block WHERE document=? AND page=? AND seq=?',(doc,page,line)).fetchone()
        assert raw(9,54)['raw'].strip()=='67V) Folgende Rad/Reifen-Kombination ist zulässig:'
        assert raw(9,55)['raw'].strip()=='Reifengröße:'
        assert raw(10,7)['raw'].strip()=='Vorderachse: 245/30R20'
        assert raw(10,8)['raw'].strip()=='Hinterachse: 255/30R20'
        qualifications=[dict(page=10,line=n,raw=raw(10,n)['raw'],bbox=json.loads(raw(10,n)['bbox'])) for n in range(9,12)]
        db.execute('INSERT INTO labelled_tire_pair VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?)',
            (doc,9,54,'67V',10,7,'245/30R20',raw(10,7)['bbox'],10,8,'255/30R20',raw(10,8)['bbox'],json.dumps(qualifications,ensure_ascii=False)))
        for row in db.execute("""SELECT c.table_id,c.row_index,c.field,c.code FROM application_condition_review c
            JOIN application_decision d USING(table_id,row_index) WHERE d.document=? AND c.code='67V'""",(doc,)).fetchall():
            db.execute('INSERT INTO labelled_tire_pair_reference VALUES(?,?,?,?,?,?,?,?)',(*row,doc,9,54,'explicit_condition_pair_vehicle_qualifiers_apply'))
        db.execute("""CREATE TABLE tire_prose_evidence(document TEXT,page INTEGER,line INTEGER,bbox TEXT,literal TEXT,
            tire_mentions TEXT,state TEXT,PRIMARY KEY(document,page,line),
            FOREIGN KEY(document,page) REFERENCES page(document,number))""")
        for row in db.execute("SELECT * FROM tire_line_disposition WHERE state='prose_or_table_review_pending'").fetchall():
            assert not re.match(r'^s*(?:Nr.|Vorderachse:|Hinterachse:)',row['raw'])
            mentions=[r[0] for r in db.execute("""SELECT DISTINCT evidence FROM fact_source WHERE kind='tire_mention'
                AND document=? AND page=? AND line=?""",(row['document'],row['page'],row['line']))]
            db.execute('INSERT INTO tire_prose_evidence VALUES(?,?,?,?,?,?,?)',
                (row['document'],row['page'],row['line'],row['bbox'],row['raw'],json.dumps(mentions,ensure_ascii=False),'tire_mention_in_prose_full_scope_separate'))
    assert not db.execute('PRAGMA foreign_key_check').fetchall()
    assert db.execute('PRAGMA integrity_check').fetchone()[0]=='ok'
    checks={
      'source_cells_without_audit':"select count(*) from category_cell c where not exists(select 1 from table_cell_verification v where v.cell_id=c.id)",
      'source_slots_without_audit':"select count(*) from category_table_slot s where not exists(select 1 from table_slot_verification v where v.table_id=s.table_id and v.row_index=s.row_index and v.col_index=s.col_index)",
      'cell_lines_missing':"select count(*) from table_cell_verification c join json_each(c.lines) j where not exists(select 1 from block b where b.document=c.document and b.page=c.page and b.seq=j.value)",
      'cropped_image_sha_mismatch':"select count(*) from ocr_visual_decision o join page_image i using(document,page) where o.image_sha256<>i.image_sha256",
      'untriaged_tire_mentions':"select count(*) from tire_line_disposition t where t.state='prose_or_table_review_pending' and not exists(select 1 from tire_prose_evidence p where p.document=t.document and p.page=t.page and p.line=t.line)"
    }
    verified={name:db.execute(sql).fetchone()[0] for name,sql in checks.items()}
    assert not any(verified.values()),verified
    report_file=out/'verification-coverage.json'
    report=json.loads(report_file.read_text(encoding='utf-8'))
    report['checks']=verified
    report['tire_line_disposition']=dict(db.execute('SELECT state,count(*) FROM tire_line_disposition GROUP BY state'))
    report['tire_line_disposition']['prose_source_retained']=db.execute('SELECT count(*) FROM tire_prose_evidence').fetchone()[0]
    del report['tire_line_disposition']['prose_or_table_review_pending']
    for t in ['labelled_tire_pair','labelled_tire_pair_reference','tire_prose_evidence']:
        report[t]=db.execute(f'SELECT count(*) FROM {t}').fetchone()[0]
    with (out/'wheel-sample-reviewed.sqlite').open('rb') as f:
        assert hashlib.file_digest(f,'sha256').hexdigest()==report['source_sha256']
    report_file.write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps(report,ensure_ascii=False))
