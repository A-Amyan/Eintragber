"""Audit physical table inventory and recover source-bound glossary paragraphs."""
from collections import Counter, defaultdict
from contextlib import closing
import hashlib
import json
from pathlib import Path
import re
import sqlite3
import zlib

BASE = Path(__file__).resolve().parent
SOURCE = BASE/'wheel-sample-reviewed.sqlite'
FINAL = BASE/'wheel-sample-verified.sqlite'
WORK = BASE/'wheel-sample-verified.building.sqlite'
START = re.compile(r'^\s*((?:[A-Z][A-Z0-9]{2}|[0-9][A-Z0-9]{2}|[A-Z][0-9][a-z]))(?:\)\s*|\s{1,})(?=[A-ZÄÖÜ][a-zäöüß]{1,})')
SENTENCE = re.compile(r'[.!?]["”»)]*\s*$')
FOOTER = re.compile(r'^\s*(?:Seite\s*:?\s*\d+\s+von\s+\d+\s*$|Page\s+\d+\s+of\s+\d+\s*$|Technischer Dienst|TÜV\s+(?:AUSTRIA|RHEINLAND)|Benennung/)',re.I)
SCHEMA = """
CREATE TABLE IF NOT EXISTS table_cell_verification(
 cell_id TEXT PRIMARY KEY REFERENCES category_cell,document TEXT,page INTEGER,bbox TEXT,lines TEXT,
 raw TEXT, glyph_count INTEGER,state TEXT, FOREIGN KEY(document,page) REFERENCES page(document,number));
CREATE TABLE IF NOT EXISTS table_slot_verification(
 table_id TEXT,row_index INTEGER,col_index INTEGER,cell_id TEXT REFERENCES category_cell,
 owner_cell_id TEXT REFERENCES category_cell,bbox TEXT,state TEXT,
 PRIMARY KEY(table_id,row_index,col_index),
 FOREIGN KEY(table_id,row_index,col_index) REFERENCES category_table_slot);
CREATE TABLE IF NOT EXISTS table_unassigned_glyph(
 table_id TEXT REFERENCES category_table,glyph_seq INTEGER,document TEXT,page INTEGER,line INTEGER,
 literal TEXT,bbox TEXT,PRIMARY KEY(table_id,glyph_seq), FOREIGN KEY(document,page) REFERENCES page(document,number));
CREATE TABLE IF NOT EXISTS glossary_recovery(
 document TEXT,page INTEGER,start_line INTEGER,code TEXT,lines TEXT,regions TEXT,literal TEXT,state TEXT,
 PRIMARY KEY(document,page,start_line),FOREIGN KEY(document,page) REFERENCES page(document,number));
CREATE TABLE IF NOT EXISTS glossary_row_binding(
 table_id TEXT,row_index INTEGER,field TEXT,code TEXT,document TEXT,page INTEGER,start_line INTEGER,state TEXT,
 PRIMARY KEY(table_id,row_index,field,code,document,page,start_line),
 FOREIGN KEY(table_id,row_index,field,code) REFERENCES application_condition_review,
 FOREIGN KEY(document,page,start_line) REFERENCES glossary_recovery);
"""


def j(x):
    return json.dumps(x,ensure_ascii=False)


def geom_contains(bbox, glyph):
    x,y,u,v=bbox
    a,b,c,d=glyph['bbox']
    return x <= (a+c)/2 < u and y <= (b+d)/2 < v


def page_data(db, doc, page, packed):
    chars = json.loads(zlib.decompress(packed))['chars']
    lines = {}
    for row in db.execute("""SELECT seq,members FROM block WHERE document=? AND page=?
         AND kind NOT LIKE 'ocr_%'""",(doc,page)):
        for key in json.loads(zlib.decompress(row['members'])):
            if key in lines:
                raise ValueError('Duplicate native glyph anchor')
            lines[key]=row['seq']
    if len(lines)!=len(chars):
        raise ValueError('Incomplete native glyph anchor')
    return chars,lines


def verify_tables(db):
    for p in db.execute('SELECT p.* FROM page p WHERE EXISTS(SELECT 1 FROM category_table t WHERE t.document=p.document AND t.page=p.number)'):
        doc,number=p['document'],p['number']
        chars,lines=page_data(db,doc,number,p['objects'])
        for table in db.execute('SELECT id,bbox FROM category_table WHERE document=? AND page=?',(doc,number)):
            tid=table['id']
            tablebox=json.loads(table['bbox'])
            inside=[c for c in chars if c['text'].strip() and geom_contains(tablebox,c)]
            counts=Counter()
            cells={}
            for cell in db.execute('SELECT * FROM category_cell WHERE table_id=?',(tid,)):
                box=json.loads(cell['bbox'])
                recorded=json.loads(zlib.decompress(cell['char_members']))
                observed=[c['seq'] for c in inside if geom_contains(box,c)]
                if recorded!=observed:
                    raise ValueError(f'Cell glyph membership mismatch {cell["id"]}')
                source_lines=sorted({lines[x] for x in observed})
                source_ids=set(json.loads(cell['block_ids']))
                anchored={r['id'] for r in db.execute(
                    'SELECT id,seq FROM block WHERE document=? AND page=? AND seq IN (SELECT value FROM json_each(?))',
                    (doc,number,j(source_lines))) if r['seq'] in source_lines}
                if source_ids!=anchored:
                    raise ValueError(f'Cell line membership mismatch {cell["id"]}')
                counts.update(observed)
                cells[cell['id']]=box
                db.execute('INSERT INTO table_cell_verification VALUES(?,?,?,?,?,?,?,?)',
                           (cell['id'],doc,number,cell['bbox'],j(source_lines),cell['raw'],len(observed),
                            'geometry_and_native_glyph_membership_verified' if observed else 'empty_native_cell'))
            if any(n>1 for n in counts.values()):
                raise ValueError(f'Double-counted table glyph {tid}')
            for glyph in inside:
                key=glyph['seq']
                if key not in counts:
                    db.execute('INSERT INTO table_unassigned_glyph VALUES(?,?,?,?,?,?,?)',
                               (tid,key,doc,number,lines[key],glyph['text'],j(glyph['bbox'])))
            slots=list(db.execute('SELECT * FROM category_table_slot WHERE table_id=? ORDER BY row_index,col_index',(tid,)))
            row_top={}
            cols=defaultdict(set)
            for s in slots:
                if s['cell_id']:
                    x,y,_,_=cells[s['cell_id']]
                    row_top[s['row_index']]=min(y,row_top.get(s['row_index'],y))
                    cols[s['col_index']].add(x)
            for s in slots:
                r,c,cell=s['row_index'],s['col_index'],s['cell_id']
                owner,box,state=None,None,'geometry_unresolved'
                if cell:
                    owner,box,state=cell,cells[cell],'physical_cell_verified'
                elif r in row_top and c in cols and len({round(x,1) for x in cols[c]})==1:
                    y=row_top[r]
                    bottom=min((a for rr,a in row_top.items() if rr>r and a>y),default=tablebox[3])
                    x=min(cols[c])
                    matches=[(i,b) for i,b in cells.items() if b[0]-.25<=x<b[2]-.25
                             and b[1]<=y+.25 and b[3]>=bottom-.25]
                    if bottom>y and len(matches)==1:
                        owner,box=matches[0]
                        state='covered_by_physical_cell'
                db.execute('INSERT INTO table_slot_verification VALUES(?,?,?,?,?,?,?)',(tid,r,c,cell,owner,j(box),state))


def recover_glossary(db):
    requested=defaultdict(set)
    for doc,code in db.execute("""SELECT DISTINCT a.document,c.code FROM application_condition_review c
         JOIN application_decision a USING(table_id,row_index) WHERE c.state='definition_unlocated'"""):
        requested[doc].add(code)
    recovered=defaultdict(list)
    for doc,wanted in requested.items():
        for page,height,width in db.execute('SELECT number,height,width FROM page WHERE document=?',(doc,)):
            tables=[json.loads(r[0]) for r in db.execute('SELECT bbox FROM category_table WHERE document=? AND page=?',(doc,page))]
            lines=list(db.execute("""SELECT seq,raw,bbox FROM block WHERE document=? AND page=?
                AND kind NOT LIKE 'ocr_%' ORDER BY seq""",(doc,page)))
            for idx,line in enumerate(lines):
                first=START.match(line['raw'])
                if not first or first[1] not in wanted:
                    continue
                x,y,u,v=json.loads(line['bbox'])
                if x>width*.30 or y>height*.91 or any(a<=x+.5<=c and b<=(y+v)/2<=d for a,b,c,d in tables):
                    continue
                if len(line['raw'].split())<5:
                    continue
                paragraph=[line]
                stop='page_end'
                for item in lines[idx+1:]:
                    raw=item['raw']
                    a,b,c,d=json.loads(item['bbox'])
                    if not raw.strip():
                        stop='blank_line'
                    elif START.match(raw):
                        stop='next_glossary_code'
                    elif FOOTER.match(raw) or b>height*.91:
                        stop='footer'
                    elif b-json.loads(paragraph[-1]['bbox'])[3]>10 or a<x-2 or a>x+45:
                        stop='geometry_break'
                    else:
                        paragraph.append(item)
                        continue
                    break
                literal='\n'.join(t['raw'] for t in paragraph)
                # A bare reference does not become a definition.
                if not SENTENCE.search(literal):
                    continue
                item=dict(document=doc,page=page,lines=[r['seq'] for r in paragraph],
                          regions=[json.loads(r['bbox']) for r in paragraph],literal=literal,
                          boundary=stop,source='native_glossary_prose')
                key=(doc,page,line['seq'])
                db.execute('INSERT INTO glossary_recovery VALUES(?,?,?,?,?,?,?,?)',
                           (*key,first[1],j(item['lines']),j(item['regions']),literal,'native_glossary_prose_candidate'))
                recovered[doc,first[1]].append((key,item))
    for r in db.execute("""SELECT c.*,a.document FROM application_condition_review c JOIN application_decision a
          USING(table_id,row_index) WHERE c.state='definition_unlocated'""").fetchall():
        options=recovered[r['document'],r['code']]
        if not options:
            continue
        key=(r['table_id'],r['row_index'],r['field'],r['code'])
        state='same_pdf_glossary_paragraph' if len(options)==1 else 'ambiguous'
        db.execute("""UPDATE application_condition_review SET state=?,definitions=?
            WHERE table_id=? AND row_index=? AND field=? AND code=?""",(state,j([i for _,i in options]),*key))
        for evidence,_ in options:
            db.execute('INSERT INTO glossary_row_binding VALUES(?,?,?,?,?,?,?,?)',(*key,*evidence,state))


def main():
    if FINAL.exists() or WORK.exists():
        raise SystemExit('Use a new output filename.')
    with SOURCE.open('rb') as f:
        digest=hashlib.file_digest(f,'sha256').hexdigest()
    with closing(sqlite3.connect(SOURCE.as_uri()+'?mode=ro',uri=True)) as source, closing(sqlite3.connect(WORK)) as db:
        source.backup(db)
        db.row_factory=sqlite3.Row
        db.execute('PRAGMA foreign_keys=ON')
        db.executescript(SCHEMA)
        with db:
            verify_tables(db)
            recover_glossary(db)
        assert not db.execute('PRAGMA foreign_key_check').fetchall()
        assert db.execute('PRAGMA integrity_check').fetchone()[0]=='ok'
        for old,new in [('category_cell','table_cell_verification'),('category_table_slot','table_slot_verification')]:
            assert db.execute(f'SELECT (SELECT count(*) FROM {old})=(SELECT count(*) FROM {new})').fetchone()[0]
        report={'source_sha256':digest}
        for t in ['table_cell_verification','table_slot_verification','application_condition_review']:
            report[t]=dict(db.execute(f'SELECT state,count(*) FROM {t} GROUP BY state'))
        for t in ['category_table','table_unassigned_glyph','glossary_recovery','glossary_row_binding']:
            report[t]=db.execute(f'SELECT count(*) FROM {t}').fetchone()[0]
    with SOURCE.open('rb') as f:
        assert hashlib.file_digest(f,'sha256').hexdigest()==digest
    WORK.rename(FINAL)
    (BASE/'verification-coverage.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
    print(j(report),flush=True)


if __name__=='__main__':
    main()



