"""Close contextual OCR crops and extract explicit fastener tables."""
from contextlib import closing
import json
from pathlib import Path
import re
import sqlite3

from verify_inventory import recover_glossary
from review_evidence import diagrams

BASE=Path(__file__).resolve().parent
HEADER='Nr. Art der Befestigungsmittel Bund Anzugsmoment (Nm) Schaftlänge (mm)'
FASTENER=re.compile(r'^(S\d{2})\s+(Schraube|Mutter)\s+(M\d+\s*[x×]\s*\d+(?:[,.]\d+)?)\s+'
                    r'(.+?)\s+(\d+(?:[,.]\d+)?)\s+(\d+(?:[,.]\d+)?|[-–])$')
NEW_DRAWINGS={
 '66365410.pdf':'arch','66364410.pdf':'arch','66365610.pdf':'coverage','66364610.pdf':'coverage',
}


def fasteners(db):
    db.execute("""CREATE TABLE fastener_source_row(document TEXT,page INTEGER,line INTEGER,header_line INTEGER,
       code TEXT,kind TEXT,thread TEXT,seat TEXT,torque_nm REAL,shank_mm REAL,shank_literal TEXT,
       literal TEXT,bbox TEXT,PRIMARY KEY(document,page,line),
       FOREIGN KEY(document,page) REFERENCES page(document,number))""")
    db.execute("""CREATE TABLE fastener_row_binding(table_id TEXT,row_index INTEGER,field TEXT,code TEXT,
       document TEXT,page INTEGER,line INTEGER,state TEXT,
       PRIMARY KEY(table_id,row_index,field,code,document,page,line),
       FOREIGN KEY(table_id,row_index,field,code) REFERENCES application_condition_review,
       FOREIGN KEY(document,page,line) REFERENCES fastener_source_row)""")
    for head in db.execute("SELECT * FROM block WHERE raw LIKE 'Nr. Art der Befestigungsmittel Bund Anzugsmoment (Nm) Schaftlänge (mm)%'"):
        if ' '.join(head['raw'].split())!=HEADER:
            continue
        for row in db.execute('SELECT * FROM block WHERE document=? AND page=? AND seq>? ORDER BY seq',
                              (head['document'],head['page'],head['seq'])):
            m=FASTENER.fullmatch(row['raw'].strip())
            if not m:
                break
            code,kind,thread,seat,torque,shank=m.groups()
            number=lambda s: float(s.replace(',','.'))
            db.execute('INSERT INTO fastener_source_row VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?)',
                       (row['document'],row['page'],row['seq'],head['seq'],code,kind,thread,seat,number(torque),
                        None if shank in ('-','–') else number(shank),shank,row['raw'],row['bbox']))
    sql="""SELECT c.table_id,c.row_index,c.field,c.code,f.document,f.page,f.line
           FROM application_condition_review c JOIN application_decision a USING(table_id,row_index)
           JOIN fastener_source_row f ON f.document=a.document AND f.code=c.code
           WHERE (SELECT count(*) FROM fastener_source_row x WHERE x.document=f.document AND x.code=f.code)=1"""
    for r in db.execute(sql).fetchall():
        db.execute('INSERT INTO fastener_row_binding VALUES(?,?,?,?,?,?,?,?)',(*r,'unique_same_document_fastener_table_entry'))
    db.execute("""UPDATE application_condition_review AS c SET state='same_pdf_fastener_table'
       WHERE c.state='definition_unlocated' AND EXISTS(SELECT 1 FROM fastener_row_binding f
         WHERE f.table_id=c.table_id AND f.row_index=c.row_index AND f.field=c.field AND f.code=c.code)""")


def context(db):
    for row in db.execute("""SELECT q.check_id,d.disposition FROM ocr_visual_queue q
        JOIN ocr_visual_decision d USING(check_id)
        WHERE q.state='visual_crop_fragment_context_required'""").fetchall():
        if row['disposition']=='clipped_glyph':
            kind='logo_letter_T_seen_in_context'
        else:
            kind='tiny_rotated_mark_inside_drawing_untranscribed'
        db.execute('UPDATE ocr_visual_decision SET disposition=? WHERE check_id=?',(kind,row['check_id']))
        db.execute("UPDATE ocr_visual_queue SET state='visually_read_with_context' WHERE check_id=?",(row['check_id'],))


def main():
    with closing(sqlite3.connect(BASE/'wheel-sample-verified.sqlite')) as db:
        db.row_factory=sqlite3.Row
        db.execute('PRAGMA foreign_keys=ON')
        with db:
            recover_glossary(db)
            fasteners(db)
            context(db)
        with db:
            diagrams(db,NEW_DRAWINGS)
        assert db.execute('PRAGMA integrity_check').fetchone()[0]=='ok'
        assert not db.execute('PRAGMA foreign_key_check').fetchall()
        path=BASE/'verification-coverage.json'
        report=json.loads(path.read_text(encoding='utf-8'))
        for t in ['application_condition_review','ocr_visual_queue','drawing_review']:
            report[t]=dict(db.execute(f'SELECT state,count(*) FROM {t} GROUP BY state'))
        for t in ['glossary_recovery','glossary_row_binding','drawing_fact','drawing_application_reference','fastener_source_row','fastener_row_binding']:
            report[t]=db.execute(f'SELECT count(*) FROM {t}').fetchone()[0]
        path.write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
        print(json.dumps(report,ensure_ascii=False))


if __name__=='__main__':
    main()

