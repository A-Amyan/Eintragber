"""Build a standalone SQLite inventory from the audited wheel sample."""
from collections import Counter, defaultdict
from contextlib import closing
from hashlib import sha256, file_digest
from io import BytesIO
import json
import math
from pathlib import Path
import re
import sqlite3
import zlib

import pypdfium2 as pdfium
from pypdf import PdfReader

import catalog
from sheet_evidence import render

BASE=Path(__file__).resolve().parent
OUT=BASE/'wheel-information-inventory.sqlite'
WORK=BASE/'wheel-information-inventory.building.sqlite'
REPORT=BASE/'information-inventory-report.json'
TOKEN=re.compile(r'\S+')
NUMBER=re.compile(r'(?<!\w)[+-]?\d+(?:[.,]\d+)?')
SCHEMA="""
CREATE TABLE inventory_document(
 document TEXT PRIMARY KEY,filename TEXT NOT NULL,family TEXT NOT NULL,pages INTEGER NOT NULL,
 pdf_hash_verified INTEGER NOT NULL);
CREATE TABLE inventory_page(
 document TEXT, page INTEGER, width REAL,height REAL,image_sha256 TEXT NOT NULL,
 native_glyphs INTEGER NOT NULL,pdfium_text TEXT NOT NULL,pdfium_numeric_delta TEXT NOT NULL,
 annotation_count INTEGER NOT NULL,ocr_engines INTEGER NOT NULL,
 PRIMARY KEY(document,page), FOREIGN KEY(document) REFERENCES inventory_document);
CREATE TABLE inventory_item(
 id INTEGER PRIMARY KEY,document TEXT NOT NULL,page INTEGER NOT NULL,kind TEXT NOT NULL,
 source_key TEXT NOT NULL,lines TEXT NOT NULL,bbox TEXT,literal TEXT,value TEXT,status TEXT NOT NULL,reason TEXT NOT NULL,
 UNIQUE(kind,source_key),FOREIGN KEY(document,page) REFERENCES inventory_page);
CREATE INDEX inventory_item_page ON inventory_item(document,page,kind);
CREATE TABLE inventory_relation(
 item INTEGER REFERENCES inventory_item,evidence_table TEXT,evidence_key TEXT,relation TEXT,
 PRIMARY KEY(item,evidence_table,evidence_key,relation));
CREATE TABLE inventory_token(
 item INTEGER REFERENCES inventory_item,ordinal INTEGER,start_offset INTEGER,end_offset INTEGER,
 literal TEXT,classification TEXT,PRIMARY KEY(item,ordinal));
CREATE TABLE inventory_workshop(
 application TEXT PRIMARY KEY,document TEXT,page INTEGER,lines TEXT,bbox TEXT,
 torque_status TEXT,axis_status TEXT,workshop_note TEXT,
 FOREIGN KEY(document,page) REFERENCES inventory_page);
CREATE VIEW review_queue AS
 SELECT i.document,d.filename,i.page,i.kind,i.source_key,i.lines,i.bbox,i.literal,i.reason
 FROM inventory_item i JOIN inventory_document d USING(document)
 WHERE i.status IN ('semantic_review_required','visual_read_required','readings_not_certified',
                    'recognized_with_open_scope','annotation_review_required');
CREATE VIEW document_coverage AS
 SELECT d.document,d.filename,d.pages,i.kind,i.status,count(*) AS items
 FROM inventory_document d JOIN inventory_item i USING(document) GROUP BY d.document,i.kind,i.status;
"""


def j(x):
    return json.dumps(x,ensure_ascii=False,separators=(',',':'))


def filehash(path):
    with path.open('rb') as f:
        return file_digest(f,'sha256').hexdigest()


def key(*values):
    return j(values)


def tokens(out,item,text):
    out.executemany('INSERT INTO inventory_token VALUES(?,?,?,?,?,?)',
        [(item,i,m.start(),m.end(),m.group(),'contains_digit' if any(c.isdigit() for c in m.group()) else 'text_or_symbol')
         for i,m in enumerate(TOKEN.finditer(text),1)])


def add(out,doc,page,kind,source_key,lines,box,text,value,state,reason):
    return out.execute("""INSERT INTO inventory_item(document,page,kind,source_key,lines,bbox,literal,value,status,reason)
           VALUES(?,?,?,?,?,?,?,?,?,?)""",(doc,page,kind,source_key,j(lines),j(box) if box is not None else None,
                                           text,j(value) if value is not None else None,state,reason)).lastrowid


def bind(out,item,table,ident,relation):
    out.execute('INSERT OR IGNORE INTO inventory_relation VALUES(?,?,?,?)',(item,table,str(ident),relation))


def numeric_delta(a,b):
    norm=lambda text: Counter(NUMBER.findall(text))
    x,y=norm(a),norm(b)
    return {'native_only':dict(x-y),'pdfium_only':dict(y-x)}


def bounds(data):
    box=json.loads(data) if isinstance(data,str) else data
    if isinstance(box,list) and len(box)==4 and all(isinstance(n,(float,int)) and math.isfinite(n) for n in box):
        return box
    return None


def overlap(a,b):
    return max(0,min(a[2],b[2])-max(a[0],b[0]))*max(0,min(a[3],b[3])-max(a[1],b[1]))


def index_refs(src,doc):
    by_line=defaultdict(set)
    by_cell=defaultdict(set)
    for r in src.execute("""SELECT b.page,b.seq,fb.fact,f.kind FROM fact_source f
      JOIN fact ON fact.id=f.id JOIN fact_block fb ON fb.fact=f.id
      JOIN block b ON b.id=fb.block AND b.document=f.document AND b.page=f.page AND b.seq=f.line
      WHERE f.document=?""",(doc,)):
        by_line[r['page'],r['seq']].add(('fact',r['fact'],'structured_candidate'))
    for r in src.execute('SELECT * FROM application_evidence WHERE document=?',(doc,)):
        ident=key(r['table_id'],r['row_index'],r['field'])
        for n in json.loads(r['lines']):
            by_line[r['page'],n].add(('application_evidence',ident,'application_field'))
        if r['cell_id']:
            by_cell[r['cell_id']].add(('application_evidence',ident,'application_field'))
    for table,pcol,lcol,idcols in (
        ('fastener_source_row','page','line',('document','page','line')),
        ('web_speed_load','page','line',('document','page','line','symbol','speed_kmh')),
        ('staggered_tire_row','page','line',('document','page','line')),
        ('scoped_definition','page','source_lines',('id',)),
        ('web_bodywork','page','source_lines',('table_id','row_index','field','code')),
        ('web_torque_review','page','source_lines',('table_id','row_index','document','page','source_lines')),
        ('web_condition_table_review','page','source_lines',('table_id','row_index','field','code','document','page','header_line')),
        ('axle_review_source','page','lines',('id',)),
        ('tire_prose_evidence','page','line',('document','page','line')),
        ('glossary_recovery','page','lines',('document','page','start_line')),
    ):
        for r in src.execute(f'SELECT * FROM {table} WHERE document=?',(doc,)):
            lines=[r[lcol]] if isinstance(r[lcol],int) else json.loads(r[lcol])
            for n in lines:
                by_line[r[pcol],n].add((table,key(*(r[c] for c in idcols)),'source_reference'))
    return by_line,by_cell


def review_page(src,out,doc,row,pdf,pdf_page,refs,cells):
    page=row['number']
    w,h=row['width'],row['height']
    native=json.loads(zlib.decompress(row['objects']))
    glyphs=native['chars']
    image=src.execute('SELECT png,image_sha256 FROM page_image WHERE document=? AND page=?',(doc,page)).fetchone()
    assert sha256(image['png']).hexdigest()==image['image_sha256']
    with closing(pdf[page-1]) as img_page:
        with closing(img_page.get_textpage()) as textpage:
            second=textpage.get_text_bounded()
    annotation_refs=pdf_page.get('/Annots',[])
    if hasattr(annotation_refs,'get_object'):
        annotation_refs=annotation_refs.get_object()
    annotation_refs=annotation_refs or []
    ocr=sum(src.execute(f'SELECT EXISTS(SELECT 1 FROM {t} WHERE document=? AND page=?)',(doc,page)).fetchone()[0]
            for t in ('category_ocr_page','category_ocr_second'))
    out.execute('INSERT INTO inventory_page VALUES(?,?,?,?,?,?,?,?,?,?)',
                (doc,page,w,h,image['image_sha256'],len(glyphs),second,j(numeric_delta(row['layout'],second)),len(annotation_refs),ocr))
    lines={}
    glyph_members=[]
    for b in src.execute('SELECT * FROM block WHERE document=? AND page=? ORDER BY seq',(doc,page)):
        text=b['raw']
        relation=refs[page,b['seq']]
        is_ocr=b['kind'].startswith('ocr_')
        if not is_ocr:
            glyph_members.extend(json.loads(zlib.decompress(b['members'])))
        if not text.strip():
            state,reason='blank_or_spacing','Only spacing in the recorded block.'
        elif is_ocr:
            state,reason='readings_not_certified','OCR line is an observation. See individual OCR decisions.'
        elif relation:
            state,reason='linked_to_extraction','At least one field or observation cites the line. Other words on this line may still need review.'
        else:
            state,reason='semantic_review_required','Literal text retained. No structured field links this line.'
        ident=add(out,doc,page,'ocr_line' if is_ocr else 'native_line',b['id'],[b['seq']],
                  bounds(b['bbox']),text,None,state,reason)
        lines[b['seq']]=ident
        tokens(out,ident,text)
        for table,ref,kind in relation:
            bind(out,ident,table,ref,kind)
    assert sorted(glyph_members)==list(range(len(glyphs))),(doc,page,'glyph anchors')
    for c in src.execute('SELECT * FROM table_cell_verification WHERE document=? AND page=?',(doc,page)):
        refs_here=json.loads(c['lines'])
        if c['glyph_count']==0:
            state,reason='blank_or_spacing','The detected cell has no non-space native glyphs.'
        elif cells[c['cell_id']]:
            state,reason='linked_to_extraction','Physical cell linked to a structured application field.'
        else:
            state,reason='semantic_review_required','Cell glyph membership checked; the literal has no application-field binding.'
        cid=add(out,doc,page,'table_cell',c['cell_id'],refs_here,bounds(c['bbox']),c['raw'],None,state,reason)
        for n in refs_here:
            assert n in lines
            bind(out,cid,'inventory_item',lines[n],'source_line')
        for table,ref,kind in cells[c['cell_id']]:
            bind(out,cid,table,ref,kind)
    for s in src.execute("""SELECT s.* FROM table_slot_verification s JOIN category_table t ON t.id=s.table_id
             WHERE t.document=? AND t.page=?""",(doc,page)):
        ident=key(s['table_id'],s['row_index'],s['col_index'])
        state='grid_geometry_recorded' if s['owner_cell_id'] else 'recognized_with_open_scope'
        why='Grid slot cites the recorded physical cell. Ownership may span multiple slots.' if s['owner_cell_id'] else 'No unique physical owner in the detected geometry.'
        item=add(out,doc,page,'table_slot',ident,[],bounds(s['bbox']),None,s['state'],state,why)
        if s['owner_cell_id']:
            bind(out,item,'category_cell',s['owner_cell_id'],'owner_cell')
    drawings=[]
    for r in src.execute('SELECT * FROM drawing_fact WHERE document=? AND page=?',(doc,page)):
        assert r['image_sha256']==image['image_sha256']
        box=bounds(r['region'])
        if box and all(0<=n<=1 for n in box):
            box=[box[0]*w,box[1]*h,box[2]*w,box[3]*h]
        ident=key(doc,page,r['kind'])
        add(out,doc,page,'drawing_reading',ident,json.loads(r['lines']),box,None,
            dict(kind=r['kind'],axle=r['axle'],codes=json.loads(r['codes']),value=json.loads(r['value'])),
            'visually_read_region','Previously visually read drawing region. Axle refers to this drawing or inspection scope.')
        drawings.append((ident,box))
    for r in src.execute('SELECT * FROM visual_region WHERE document=? AND page=?',(doc,page)):
        box=bounds(r['bbox'])
        if r['kind'] in ('rect','line') and box and min(abs(box[2]-box[0]),abs(box[3]-box[1]))<=1:
            state,why='graphic_stroke_recorded','Thin PDF path retained. Role as divider, grid line, or diagram stroke has not been inferred.'
        else:
            state,why='visual_read_required','PDF object retained with bounding box. Meaning or legibility requires visual review.'
        item=add(out,doc,page,'visual_'+r['kind'],key(doc,page,r['seq']),[],box,None,None,state,why)
        for ident,region in drawings:
            if box and region and overlap(box,region)>0:
                bind(out,item,'drawing_fact',ident,'geometric_overlap_not_semantic_assignment')
    for r in src.execute("""SELECT q.*,v.literal AS visually_read,v.disposition,n.literal AS native_read
                FROM ocr_visual_queue q LEFT JOIN ocr_visual_decision v USING(check_id)
                LEFT JOIN ocr_native_resolution n USING(check_id) WHERE q.document=? AND q.page=?""",(doc,page)):
        value=dict(primary=r['primary_text'],secondary=r['secondary_text'],review=r['state'],
                   disposition=r['disposition'],visual=r['visually_read'],native=r['native_read'])
        if r['visually_read'] is not None:
            state,why='visual_disposition_recorded','The crop has a recorded visual disposition. An empty literal can be an image mark.'
        elif r['native_read']:
            state,why='native_reading_supported','The original text supports one reading. See the linked OCR native resolution.'
        elif r['state']=='engine_output_whitespace_only':
            state,why='blank_or_spacing','Both OCR observations have whitespace only.'
        else:
            state,why='readings_not_certified','OCR agreement alone does not verify the printed text.'
        item=add(out,doc,page,'ocr_comparison',r['check_id'],[],bounds(r['bbox']),
                 r['visually_read'] if r['visually_read'] is not None else r['native_read'],value,state,why)
        bind(out,item,'ocr_visual_queue',r['check_id'],'ocr_record')
    for n,ref in enumerate(annotation_refs,1):
        a=ref.get_object()
        rect=[float(x) for x in a.get('/Rect',[])]
        box=[rect[0],h-rect[3],rect[2],h-rect[1]] if len(rect)==4 else None
        subtype=str(a.get('/Subtype',''))
        literal=str(a.get('/Contents') or a.get('/V') or '')
        action=a.get('/A')
        if hasattr(action,'get_object'):
            action=action.get_object()
        url=str(action.get('/URI','')) if isinstance(action,dict) else ''
        add(out,doc,page,'pdf_annotation',key(doc,page,n),[],box,literal,dict(subtype=subtype,uri=url),
            'annotation_review_required','PDF annotation inventory. Appearance and scope have not been visually certified.')


def workshop(src,out):
    for r in src.execute("""SELECT a.*,s.source_lines,s.bbox,s.state AS axis_state,
        coalesce(o.workshop_note,x.workshop_note) AS note FROM web_application a
        JOIN scoped_row_axis s USING(table_id,row_index)
        JOIN scoped_workshop_axis_note x USING(table_id,row_index)
        LEFT JOIN axle_review_result o USING(table_id,row_index)"""):
        _,torque,_=render(src,r,catalog.e,catalog.link)
        status='torque_scope_open' if 'Kein Drehmoment eindeutig dieser Quellzeile zugeordnet' in torque else 'torque_with_source_context'
        out.execute('INSERT INTO inventory_workshop VALUES(?,?,?,?,?,?,?,?)',
                    (r['id'],r['document'],r['page'],r['source_lines'],r['bbox'],status,r['axis_state'],r['note']))


def main():
    if WORK.exists():
        raise SystemExit(f'Unfinished inventory exists: {WORK}')
    before=filehash(catalog.DB)
    with closing(catalog.connect()) as src, closing(sqlite3.connect(WORK)) as out:
        out.execute('PRAGMA foreign_keys=ON')
        out.executescript(SCHEMA)
        for d in src.execute('SELECT id,name,family FROM web_document ORDER BY name,id'):
            doc=d['id']
            data=src.execute('SELECT pdf FROM source_pdf WHERE document=?',(doc,)).fetchone()[0]
            assert sha256(data).hexdigest()==doc
            reader=PdfReader(BytesIO(data))
            with pdfium.PdfDocument(data) as independent, out:
                pages=list(src.execute('SELECT * FROM page WHERE document=? ORDER BY number',(doc,)))
                assert len(pages)==len(reader.pages)==len(independent)
                out.execute('INSERT INTO inventory_document VALUES(?,?,?,?,1)',(doc,d['name'],d['family'],len(pages)))
                refs,cells=index_refs(src,doc)
                for r in pages:
                    review_page(src,out,doc,r,independent,reader.pages[r['number']-1],refs,cells)
            print('Inventoried',d['name'],len(pages),flush=True)
        with out:
            workshop(src,out)
        assert not out.execute('PRAGMA foreign_key_check').fetchall()
        assert out.execute('PRAGMA integrity_check').fetchone()[0]=='ok'
        sizes=lambda q:out.execute(q).fetchone()[0]
        for parent,kind in [('table_cell_verification','table_cell'),('table_slot_verification','table_slot'),('drawing_fact','drawing_reading'),('ocr_visual_queue','ocr_comparison')]:
            assert sizes(f"SELECT count(*) FROM inventory_item WHERE kind='{kind}'")==src.execute(f'SELECT count(*) FROM {parent}').fetchone()[0]
        assert sizes("SELECT count(*) FROM inventory_item WHERE kind IN ('native_line','ocr_line')")==src.execute('SELECT count(*) FROM block').fetchone()[0]
        assert sizes("SELECT count(*) FROM inventory_item WHERE kind LIKE 'visual_%'")==src.execute('SELECT count(*) FROM visual_region').fetchone()[0]
        assert sizes('SELECT count(*) FROM inventory_workshop')==1817
        report=dict(source_database=catalog.DB.name,source_sha256=before,documents=sizes('SELECT count(*) FROM inventory_document'),
            pages=sizes('SELECT count(*) FROM inventory_page'),native_glyphs=sizes('SELECT sum(native_glyphs) FROM inventory_page'),
            tokens=sizes('SELECT count(*) FROM inventory_token'),links=sizes('SELECT count(*) FROM inventory_relation'),
            ocr_pages=sizes('SELECT count(*) FROM inventory_page WHERE ocr_engines>0'),
            numeric_delta_pages=sizes("""SELECT count(*) FROM inventory_page WHERE pdfium_numeric_delta<>'{"native_only":{},"pdfium_only":{}}'"""),
            statuses=[dict(kind=k,status=s,count=n) for k,s,n in out.execute('SELECT kind,status,count(*) FROM inventory_item GROUP BY kind,status')],
            torque=dict(out.execute('SELECT torque_status,count(*) FROM inventory_workshop GROUP BY torque_status')),
            axis=dict(out.execute('SELECT axis_status,count(*) FROM inventory_workshop GROUP BY axis_status')),
            semantic_exhaustiveness_proven=False,integrity_check='ok')
    assert filehash(catalog.DB)==before
    WORK.replace(OUT)
    REPORT.write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
    print(j(report),flush=True)


if __name__=='__main__':
    main()



