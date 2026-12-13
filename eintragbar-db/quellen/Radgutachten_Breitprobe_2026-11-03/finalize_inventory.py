from contextlib import closing
import json,sqlite3,sys
from pathlib import Path
d=Path('eintragbar-db/quellen/Radgutachten_Breitprobe_2026-11-03').resolve()
sys.path.insert(0,str(d))
from verify_inventory import recover_glossary
with closing(sqlite3.connect(d/'wheel-sample-verified.sqlite')) as db:
    db.row_factory=sqlite3.Row
    db.execute('PRAGMA foreign_keys=ON')
    with db:
        db.execute("""UPDATE application_condition_review AS c SET state='definition_unlocated',definitions='[]'
            WHERE EXISTS(SELECT 1 FROM glossary_row_binding g WHERE g.table_id=c.table_id AND
             g.row_index=c.row_index AND g.field=c.field AND g.code=c.code)""")
        db.execute('DELETE FROM glossary_row_binding')
        db.execute('DELETE FROM glossary_recovery')
        recover_glossary(db)
        db.execute("""UPDATE ocr_visual_queue SET state='engine_output_whitespace_only'
            WHERE state='visual_read_required' AND trim(primary_text)='' AND trim(secondary_text)=''""")
        doc,page='135a8ae767d8fb11450bd1898d64d21cfe0e706b7590488aed359f960d4fd8c0',6
        source=db.execute('select image_sha256 from page_image where document=? and page=?',(doc,page)).fetchone()[0]
        regions=[('front_30_before','front',[.10,.29,.40,.575],30,None),
                 ('front_30_before_50_behind','front',[.40,.29,.89,.575],30,50),
                 ('rear_50_behind','rear',[.10,.59,.40,.88],None,50),
                 ('rear_30_before_50_behind','rear',[.40,.59,.89,.88],30,50)]
        for key,axle,region,before,behind in regions:
            db.execute('INSERT INTO drawing_fact VALUES(?,?,?,?,?,?,?,?,?)',
                (doc,page,json.dumps(region),source,key,axle,'[]',
                 json.dumps(dict(degrees_before=before,degrees_behind=behind,scope='illustration sectors only; check K01/K02/K03/K04 text separately')),'[]'))
        db.execute("UPDATE drawing_review SET state='visual_panels_read_scope_by_code' WHERE document=? AND page=?",(doc,page))
        row,=db.execute("select * from ocr_visual_queue where check_id like 'c33b189b%' and document=? and page=?",(doc,page)).fetchall()
        db.execute('INSERT INTO ocr_visual_decision VALUES(?,?,?,?,?,?,?)',
                   (row['check_id'],doc,page,row['bbox'],source,'','illustration_region_OCR_garble_see_drawing_fact'))
        db.execute("update ocr_visual_queue set state='visually_read_crop' where check_id=?",(row['check_id'],))
    assert not db.execute('pragma foreign_key_check').fetchall()
    assert db.execute('pragma integrity_check').fetchone()[0]=='ok'
    path=d/'verification-coverage.json'
    report=json.loads(path.read_text(encoding='utf-8'))
    for t in ['application_condition_review','ocr_visual_queue','drawing_review','application_decision']:
        column='axle_state' if t=='application_decision' else 'state'
        report[t]=dict(db.execute(f'SELECT {column},count(*) FROM {t} GROUP BY {column}'))
    for t in ['glossary_recovery','glossary_row_binding','drawing_fact']:
        report[t]=db.execute(f'SELECT count(*) FROM {t}').fetchone()[0]
    path.write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps(report,ensure_ascii=False))
    print(db.execute("select code,count(*) from application_condition_review where state='definition_unlocated' group by code order by count(*) desc limit 20").fetchall())
