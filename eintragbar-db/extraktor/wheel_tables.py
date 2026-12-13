"""Physical wheel-source grids and document-local clauses; no other category readers."""
import json,re,zlib
from .storage import stable
VERSION="category-readers-v2"

SCHEMA='''
CREATE TABLE IF NOT EXISTS category_document(document TEXT,category TEXT,version TEXT,role TEXT,state TEXT,PRIMARY KEY(document,category,version));
CREATE TABLE IF NOT EXISTS category_field(fact TEXT PRIMARY KEY REFERENCES fact(id),category TEXT,name TEXT,row_id TEXT,source_origin TEXT,state TEXT);
CREATE TABLE IF NOT EXISTS category_table(id TEXT PRIMARY KEY,document TEXT,page INTEGER,category TEXT,bbox TEXT,status TEXT,version TEXT);
CREATE TABLE IF NOT EXISTS category_cell(id TEXT PRIMARY KEY,table_id TEXT REFERENCES category_table(id),bbox TEXT,raw TEXT,char_members BLOB,block_ids TEXT,origin TEXT);
CREATE TABLE IF NOT EXISTS category_table_slot(table_id TEXT,row_index INTEGER,col_index INTEGER,cell_id TEXT,state TEXT,PRIMARY KEY(table_id,row_index,col_index));
CREATE TABLE IF NOT EXISTS category_application(id TEXT PRIMARY KEY,document TEXT,page INTEGER,category TEXT,kind TEXT,payload TEXT,evidence TEXT,state TEXT);
CREATE TABLE IF NOT EXISTS category_condition(id TEXT PRIMARY KEY,document TEXT,category TEXT,code TEXT,raw TEXT,block_ids TEXT,state TEXT);
CREATE TABLE IF NOT EXISTS category_block_coverage(block TEXT,category TEXT,version TEXT,disposition TEXT,semantic_state TEXT,PRIMARY KEY(block,category,version));
CREATE TABLE IF NOT EXISTS category_page_issue(document TEXT,page INTEGER,kind TEXT,detail TEXT,version TEXT,PRIMARY KEY(document,page,kind,version));
'''

def bbox_union(boxes):return [min(b[0] for b in boxes),min(b[1] for b in boxes),max(b[2] for b in boxes),max(b[3] for b in boxes)]

def cell_chars(chars,bbox):
    a,b,c,d=bbox
    return [ch for ch in chars if ch['text'].strip() and a<=(ch['bbox'][0]+ch['bbox'][2])/2<c and b<=(ch['bbox'][1]+ch['bbox'][3])/2<d]

def cell_text(chars):
    from .pipeline import page_blocks
    return '\n'.join(b['text'] for b in page_blocks(chars)) if chars else ''

def extract_tables(db,source,page_number,plumber_page,observed,blocks,category):
    from .pipeline import page_blocks
    text='\n'.join(b['raw'] for b in blocks)
    if category=='wheels' and not re.search(r'Nacharbeitsprofile|Nacharbeit Radhaus',text,re.I):return
    actual='bodywork' if category=='wheels' else category
    try:tables=plumber_page.find_tables()
    except Exception as e:
        db.execute('INSERT OR REPLACE INTO category_page_issue VALUES(?,?,?,?,?)',(source['hash'],page_number,'table_detection_failed',type(e).__name__,VERSION));return
    char_blocks={i:b['id'] for b in blocks if b['kind']!='ocr_unverified' for i in json.loads(zlib.decompress(b['members']))}
    for index,table in enumerate(tables):
        if table.bbox[1]>plumber_page.height-80:continue # Footer grid retained as raw capture, never discarded.
        tid=stable(source['hash'],page_number,actual,index,table.bbox,VERSION)
        db.execute('INSERT OR IGNORE INTO category_table VALUES(?,?,?,?,?,?,?)',(tid,source['hash'],page_number,actual,json.dumps(table.bbox),'geometry_cells_unreviewed',VERSION))
        seen=set()
        for r,row in enumerate(table.rows):
            for col,box in enumerate(row.cells):
                if box is None:
                    db.execute('INSERT OR IGNORE INTO category_table_slot VALUES(?,?,?,?,?)',(tid,r,col,None,'merged_or_absent_no_value_inheritance'));continue
                cid=stable(tid,box)
                if cid not in seen:
                    seen.add(cid);members=cell_chars(observed['chars'],box);raw=cell_text(members)
                    bids=list(dict.fromkeys(char_blocks[x['seq']] for x in members if x['seq'] in char_blocks))
                    db.execute('INSERT OR IGNORE INTO category_cell VALUES(?,?,?,?,?,?,?)',(cid,tid,json.dumps(box),raw,zlib.compress(json.dumps([c['seq'] for c in members]).encode()),json.dumps(bids),'native_pdf_characters'))
                db.execute('INSERT OR IGNORE INTO category_table_slot VALUES(?,?,?,?,?)',(tid,r,col,cid,'captured_cell'))

def conditions(db,source,category,blocks):
    from .wheel_conditions import build
    build(db,source,category,blocks)
