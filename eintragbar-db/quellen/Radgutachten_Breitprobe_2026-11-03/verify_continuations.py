"""Recover unruled staggered tables and source-anchored cross-page conditions."""
from contextlib import closing
from collections import defaultdict
import json
from pathlib import Path
import re
import sqlite3
import zlib

BASE=Path(__file__).resolve().parent
CODE=re.compile(r'^\s*([A-Z0-9]{3})\)\s+[A-ZÄÖÜ][a-zäöüß]+')
V_CODE=re.compile(r'^\s*(V\d{2}|AV\d)\)?\s+Bei Verwendung (?:verschiedener|unterschiedlicher) Reifengrößen')
TIRE=re.compile(r'\d{3}\s*/\s*\d{2}\s*(?:ZR|R)\s*\d{2}',re.I)
PAGE_LABEL=re.compile(r'^\s*Seite\s*:?\s*(\d+)\s+von\s+(\d+)',re.I)
SENTENCE=re.compile(r'[.!?]\s*$')
SCHEMA="""
CREATE TABLE cross_page_condition(
 document TEXT,page INTEGER,line INTEGER,code TEXT,next_page INTEGER,lines_first TEXT,
 lines_next TEXT,regions_first TEXT,regions_next TEXT,literal TEXT,state TEXT,
 PRIMARY KEY(document,page,line),FOREIGN KEY(document,page) REFERENCES page(document,number),
 FOREIGN KEY(document,next_page) REFERENCES page(document,number));
CREATE TABLE staggered_tire_row(
 document TEXT,page INTEGER,line INTEGER,condition_code TEXT,condition_line INTEGER,
 header_line INTEGER,front TEXT,rear_options TEXT,front_bbox TEXT,rear_bbox TEXT,literal TEXT,state TEXT,
 PRIMARY KEY(document,page,line),FOREIGN KEY(document,page) REFERENCES page(document,number));
CREATE TABLE staggered_condition_reference(
 table_id TEXT,row_index INTEGER,field TEXT,code TEXT,document TEXT,page INTEGER,
 mixed_line INTEGER,relation TEXT,
 PRIMARY KEY(table_id,row_index,field,code,document,page,mixed_line),
 FOREIGN KEY(table_id,row_index,field,code) REFERENCES application_condition_review,
 FOREIGN KEY(document,page,mixed_line) REFERENCES staggered_tire_row);
"""


def j(x):
    return json.dumps(x,ensure_ascii=False)


def rect(items):
    return [min(c['bbox'][0] for c in items),min(c['bbox'][1] for c in items),
            max(c['bbox'][2] for c in items),max(c['bbox'][3] for c in items)]


def source_lines(db,doc,page):
    return list(db.execute("SELECT * FROM block WHERE document=? AND page=? AND kind NOT LIKE 'ocr_%' ORDER BY seq",(doc,page)))


def cross_page(db):
    remaining=defaultdict(set)
    for doc,code in db.execute("""SELECT DISTINCT a.document,c.code FROM application_condition_review c
       JOIN application_decision a USING(table_id,row_index) WHERE c.state='definition_unlocated'"""):
        remaining[doc].add(code)
    found=defaultdict(list)
    for doc,codes in remaining.items():
        pages=list(db.execute('SELECT number,height FROM page WHERE document=? ORDER BY number',(doc,)))
        for page,height in pages[:-1]:
            first=source_lines(db,doc,page)
            next_lines=source_lines(db,doc,page+1)
            label1=next((m for r in first[:18] if (m:=PAGE_LABEL.match(r['raw']))),None)
            label2=next(((i,m) for i,r in enumerate(next_lines[:18]) if (m:=PAGE_LABEL.match(r['raw']))),None)
            if not label1 or not label2 or int(label2[1][1])!=int(label1[1])+1 or label1[2]!=label2[1][2]:
                continue
            start_next=label2[0]+1
            for i,r in enumerate(first):
                m=CODE.match(r['raw'])
                box=json.loads(r['bbox'])
                if not m or m[1] not in codes or box[1]<height*.68:
                    continue
                before=[r]
                for b in first[i+1:]:
                    if not b['raw'].strip() or CODE.match(b['raw']) or json.loads(b['bbox'])[1]>height*.90:
                        break
                    before.append(b)
                if len(before)<2 or SENTENCE.search(before[-1]['raw']):
                    continue
                y=json.loads(before[-1]['bbox'])
                if y[3]<height*.82:
                    continue
                after=[]
                for b in next_lines[start_next:]:
                    if not b['raw'].strip():
                        if after:
                            break
                        continue
                    bb=json.loads(b['bbox'])
                    if CODE.match(b['raw']) or abs(bb[0]-y[0])>2 or bb[1]>height*.33:
                        break
                    if after and bb[1]-json.loads(after[-1]['bbox'])[3]>7:
                        break
                    after.append(b)
                if not after or not SENTENCE.search(after[-1]['raw']):
                    continue
                one=[b['seq'] for b in before]
                two=[b['seq'] for b in after]
                b1=[json.loads(b['bbox']) for b in before]
                b2=[json.loads(b['bbox']) for b in after]
                literal='\n'.join(b['raw'] for b in before+after)
                db.execute('INSERT INTO cross_page_condition VALUES(?,?,?,?,?,?,?,?,?,?,?)',
                           (doc,page,r['seq'],m[1],page+1,j(one),j(two),j(b1),j(b2),literal,'candidate_same_annex_continuation'))
                found[doc,m[1]].append(dict(document=doc,page=page,lines=one,regions=b1,
                    continuation=dict(page=page+1,lines=two,regions=b2),literal=literal))
    for (doc,code),options in found.items():
        db.execute("""UPDATE application_condition_review SET state=?,definitions=? WHERE code=? AND state='definition_unlocated'
           AND table_id IN (SELECT id FROM category_table WHERE document=?)""",
           ('cross_page_source_candidate' if len(options)==1 else 'ambiguous',j(options),code,doc))


def split_staggered(db):
    for doc,page,packed in db.execute("""SELECT p.document,p.number,p.objects FROM page p WHERE EXISTS(
       SELECT 1 FROM block b WHERE b.document=p.document AND b.page=p.number AND b.raw LIKE '%Vorderachse%Hinterachse%')"""):
        chars={x['seq']:x for x in json.loads(zlib.decompress(packed))['chars']}
        blocks=source_lines(db,doc,page)
        for idx,b in enumerate(blocks):
            if not re.fullmatch(r'\s*Vorderachse\s+Hinterachse\s*',b['raw']):
                continue
            start=next((row for row in reversed(blocks[max(idx-9,0):idx]) if V_CODE.match(row['raw'])),None)
            if not start:
                continue
            code=V_CODE.match(start['raw'])[1]
            members=[chars[i] for i in json.loads(zlib.decompress(b['members'])) if chars[i]['text'].strip()]
            members.sort(key=lambda c:c['bbox'][0])
            if ''.join(c['text'] for c in members)!='VorderachseHinterachse':
                continue
            front_x=members[0]['bbox'][0]
            rear_x=members[len('Vorderachse')]['bbox'][0]
            for row in blocks[idx+1:]:
                if not row['raw'].strip():
                    continue
                if not re.match(r'^\s*Nr\.\s*\d+\s+\d{3}\s*/',row['raw']):
                    break
                items=[chars[i] for i in json.loads(zlib.decompress(row['members'])) if chars[i]['text'].strip()]
                items.sort(key=lambda c:c['bbox'][0])
                front=[c for c in items if front_x-1<=c['bbox'][0]<rear_x-1]
                rear=[c for c in items if c['bbox'][0]>=rear_x-1]
                fs=TIRE.findall(''.join(c['text'] for c in front))
                rs=TIRE.findall(''.join(c['text'] for c in rear))
                if len(fs)!=1 or not rs or len(TIRE.findall(row['raw']))!=len(fs)+len(rs):
                    continue
                db.execute('INSERT OR IGNORE INTO staggered_tire_row VALUES(?,?,?,?,?,?,?,?,?,?,?,?)',
                           (doc,page,row['seq'],code,start['seq'],b['seq'],fs[0],j(rs),j(rect(front)),j(rect(rear)),
                            row['raw'],'explicit_columns_source_verified_applicability_separate'))
    for doc,page,code in db.execute('SELECT DISTINCT document,page,condition_code FROM staggered_tire_row'):
        candidates=db.execute("""SELECT c.table_id,c.row_index,c.field,c.code FROM application_condition_review c
            JOIN application_decision a USING(table_id,row_index) WHERE a.document=? AND c.code=?""",(doc,code)).fetchall()
        mixed=db.execute('SELECT line FROM staggered_tire_row WHERE document=? AND page=? AND condition_code=?',(doc,page,code)).fetchall()
        for row in candidates:
            for line, in mixed:
                db.execute('INSERT OR IGNORE INTO staggered_condition_reference VALUES(?,?,?,?,?,?,?,?)',
                           (*row,doc,page,line,'same_document_condition_table_check_both_sizes_listed_for_vehicle'))
        db.execute("""UPDATE application_condition_review SET state='same_pdf_explicit_axle_table'
             WHERE state='definition_unlocated' AND code=? AND table_id IN (SELECT id FROM category_table WHERE document=?)
             AND EXISTS(SELECT 1 FROM staggered_condition_reference s WHERE s.table_id=application_condition_review.table_id
                        AND s.row_index=application_condition_review.row_index AND s.field=application_condition_review.field
                        AND s.code=application_condition_review.code)""",(code,doc))


def main():
    with closing(sqlite3.connect(BASE/'wheel-sample-verified.sqlite')) as db:
        db.row_factory=sqlite3.Row
        db.execute('PRAGMA foreign_keys=ON')
        db.executescript(SCHEMA)
        with db:
            cross_page(db)
            split_staggered(db)
        assert not db.execute('PRAGMA foreign_key_check').fetchall()
        assert db.execute('PRAGMA integrity_check').fetchone()[0]=='ok'
        path=BASE/'verification-coverage.json'
        report=json.loads(path.read_text(encoding='utf-8'))
        report['application_condition_review']=dict(db.execute('SELECT state,count(*) FROM application_condition_review GROUP BY state'))
        for t in ['cross_page_condition','staggered_tire_row','staggered_condition_reference']:
            report[t]=db.execute(f'SELECT count(*) FROM {t}').fetchone()[0]
        path.write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
        print(j(report))


if __name__=='__main__':
    main()


