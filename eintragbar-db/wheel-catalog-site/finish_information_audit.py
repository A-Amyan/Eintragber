"""Save visually checked evidence and bind literals to explicit physical column headings."""
from collections import defaultdict
from contextlib import closing
from hashlib import sha256
from io import BytesIO
import json
import math
import re
import sqlite3
import zlib

from PIL import Image

import catalog
from reconcile_information import OUT, REPORT, header_role, j

CID_DOC = 'ef03a89debfaeeaf2109b4d3c20d565a949a288dc52fb81dc81c067c4b3e7a03'
CID = re.compile(r'\(cid:(\d+)\)')
NUMERIC = [
    ('0e35494a2523',4,41,'Mazda CX-5','Hyphen joins the model name; 5 is not a negative number.'),
    ('2a62ba831b20',1,10,'ABE 54328','Spaced letters and digits form one approval identifier.'),
    ('484eeffce681',1,9,'TTG 100326','Spaced letters and digits form one approval identifier.'),
    ('50460a04f551',1,9,'ABE 53344','Spaced letters and digits form one approval identifier.'),
    ('d35d6c42b2d4',1,9,'TTG 100327','Spaced letters and digits form one approval identifier.'),
    ('e812427b018a',1,10,'ABE 54566','Spaced letters and digits form one approval identifier.'),
]
OCR = {
    '731e60cc':'Radmitte','15fa9675':'x','827db444':'Fahrtrichtung','a4cdfe73':'27I,',
    'f67d76bc':'ALCAR','a41d04e1':'AUSTRIA','b6b71cb3':'','ab533969':'x',
    '075ceb7a':'Fahrtrichtung','b4f9f600':'AUSTRIA','7736674b':'Radmitte','5ce12e7e':'TÜVNORD',
}
PAGES = [
    ('7cc4b405d20e',9,'Text and tables'),('135a8ae767d8',1,'Tables and form'),
    ('7cc4b405d20e',8,'Text and tables'),('7cc4b405d20e',2,'Text'),
    ('7cc4b405d20e',3,'Tables and text'),('7cc4b405d20e',7,'Text, seal and signature'),
    ('7cc4b405d20e',4,'Predominantly text'),('7cc4b405d20e',5,'Predominantly text'),
    ('7cc4b405d20e',6,'Predominantly text'),('ef03a89d',12,'Vehicle application tables'),
    ('135a8ae767d8',6,'Existing marked front and rear bodywork drawings'),
    ('0e35494a2523',12,'Tables and text'),
]
SCHEMA = """
CREATE TABLE IF NOT EXISTS numeric_visual_resolution(
 document TEXT,page INTEGER,item INTEGER NOT NULL REFERENCES inventory_item,
 literal TEXT NOT NULL,reason TEXT NOT NULL,image_sha256 TEXT NOT NULL,
 PRIMARY KEY(document,page),FOREIGN KEY(document,page) REFERENCES numeric_page_resolution);
CREATE TABLE IF NOT EXISTS ocr_visual_followup(
 item INTEGER PRIMARY KEY REFERENCES inventory_item,representative INTEGER NOT NULL REFERENCES inventory_item,
 pixel_sha256 TEXT NOT NULL,image_sha256 TEXT NOT NULL,literal TEXT NOT NULL,
 disposition TEXT NOT NULL,reason TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS visual_page_followup(
 document TEXT,page INTEGER,image_sha256 TEXT NOT NULL,bbox TEXT NOT NULL,
 observation TEXT NOT NULL,limitation TEXT NOT NULL,
 PRIMARY KEY(document,page),FOREIGN KEY(document,page) REFERENCES inventory_page);
CREATE TABLE IF NOT EXISTS font_decoding(
 item INTEGER PRIMARY KEY REFERENCES inventory_item,decoded_literal TEXT NOT NULL,
 method TEXT NOT NULL,state TEXT NOT NULL,reason TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS font_decoding_sample(
 item INTEGER PRIMARY KEY REFERENCES font_decoding,image_sha256 TEXT NOT NULL,
 visual_literal TEXT NOT NULL,reason TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS line_field_binding(
 line INTEGER REFERENCES inventory_item,cell INTEGER REFERENCES inventory_item,
 glyph_count INTEGER NOT NULL,line_glyph_count INTEGER NOT NULL,
 PRIMARY KEY(line,cell));
CREATE INDEX IF NOT EXISTS audit_line_cell ON line_field_binding(cell);
CREATE INDEX IF NOT EXISTS audit_header ON field_binding(header_item);
"""


def decode(raw):
    return CID.sub(lambda m: chr(int(m[1])+28),raw or '')


def document(out,prefix):
    docs=out.execute('SELECT document FROM inventory_document WHERE document LIKE ?',(prefix+'%',)).fetchall()
    assert len(docs)==1,prefix
    return docs[0][0]


def visual(src,out):
    for prefix,page,seq,literal,reason in NUMERIC:
        doc=document(out,prefix)
        page_row=out.execute('SELECT * FROM inventory_page WHERE document=? AND page=?',(doc,page)).fetchone()
        raw=src.execute('SELECT id FROM block WHERE document=? AND page=? AND seq=?',(doc,page,seq)).fetchone()[0]
        item=out.execute("SELECT id,bbox,literal FROM inventory_item WHERE kind='native_line' AND source_key=?",(raw,)).fetchone()
        compact=lambda s: re.sub(r'[^A-Za-z0-9-]','',s)
        assert item['bbox'] and compact(literal) in compact(item['literal']),(prefix,item['literal'])
        out.execute('INSERT OR REPLACE INTO numeric_visual_resolution VALUES(?,?,?,?,?,?)',
                    (doc,page,item['id'],literal,reason,page_row['image_sha256']))
        out.execute("UPDATE numeric_page_resolution SET state='visually_explained_residual',reason=? WHERE document=? AND page=?",
                    (reason,doc,page))
    groups={}
    pages={}
    rows=out.execute("""SELECT i.*,r.state FROM ocr_geometry_review r JOIN inventory_item i ON i.id=r.item
        WHERE r.state='visual_read_still_required' ORDER BY i.source_key""").fetchall()
    assert len(rows)==41
    for row in rows:
        key=row['document'],row['page']
        if key not in pages:
            p=src.execute("""SELECT i.png,p.width,p.height,i.image_sha256 FROM page_image i
               JOIN page p ON p.document=i.document AND p.number=i.page WHERE i.document=? AND i.page=?""",key).fetchone()
            assert sha256(p['png']).hexdigest()==p['image_sha256']
            pages[key]=Image.open(BytesIO(p['png'])).convert('RGB'),p
        im,p=pages[key]
        w,h=p['width'],p['height']
        x,y,u,v=json.loads(row['bbox'])
        crop=im.crop((max(0,int(x*im.width/w)),max(0,int(y*im.height/h)),
                      min(im.width,math.ceil(u*im.width/w)),min(im.height,math.ceil(v*im.height/h))))
        digest=sha256(str(crop.size).encode()+crop.tobytes()).hexdigest()
        representative=groups.setdefault(digest,row['id'])
        literal=OCR[digest[:8]]
        disposition='visually_read_literal' if literal else 'visually_read_graphic_mark'
        reason='Crop was read directly or is pixel-identical to the cited reviewed crop.'
        if not literal:
            reason+=' A horizontal stroke belongs to the drawing and supplies no text value.'
        elif literal=='27I,':
            reason+=' The final code character is uppercase I, corroborated by the cited diagram code family and the condition table, rather than OCR digit 1.'
        out.execute('INSERT INTO ocr_visual_followup VALUES(?,?,?,?,?,?,?)',
                    (row['id'],representative,digest,p['image_sha256'],literal,disposition,reason))
        out.execute('UPDATE ocr_geometry_review SET state=?,reason=? WHERE item=?',(disposition,reason,row['id']))
        out.execute('UPDATE inventory_item SET status=?,literal=?,reason=? WHERE id=?',
                    ('visual_disposition_recorded',literal,reason,row['id']))
    assert len(groups)==len(OCR)
    for prefix,page,observation in PAGES:
        doc=document(out,prefix)
        p=out.execute('SELECT * FROM inventory_page WHERE document=? AND page=?',(doc,page)).fetchone()
        out.execute('INSERT OR REPLACE INTO visual_page_followup VALUES(?,?,?,?,?,?)',
                    (doc,page,p['image_sha256'],j([0,0,p['width'],p['height']]),observation,
                     'Page-level visual screening. Individual graphic objects retain their own review state.'))


def font(out):
    for i in out.execute("""SELECT * FROM inventory_item WHERE document=? AND kind IN ('table_cell','native_line')
                            AND literal LIKE '%(cid:%'""",(CID_DOC,)):
        literal=decode(i['literal'])
        assert all(c.isprintable() or c.isspace() for c in literal),(i['id'],literal)
        out.execute('INSERT INTO font_decoding VALUES(?,?,?,?,?)',
                    (i['id'],literal,'CID plus 28 for this document hash only','font_mapping_sample_checked',
                     'Raw glyph IDs and geometry are retained. Sample image comparison verifies the mapping for observed characters; each occurrence has not been individually checked.'))
        if i['status']=='semantic_review_required':
            out.execute('UPDATE inventory_item SET reason=? WHERE id=?',
                        ('Literal recovered via document-specific font mapping. See font_decoding. Field assignment or applicability remains to be established.',i['id']))
    samples=[(1,4,'11.09.2023'),(1,11,'Einpreßtiefe'),(12,7,'VOLVO S40'),(12,8,'Betriebserlaubnis'),
             (12,9,'215/50R17'),(12,10,'225/45R17'),(12,19,'27I')]
    for page,seq,visual_literal in samples:
        row=out.execute("""SELECT i.id,f.decoded_literal,p.image_sha256 FROM inventory_item i
              JOIN font_decoding f ON i.id=f.item JOIN inventory_page p USING(document,page)
              WHERE i.document=? AND i.page=? AND i.kind='native_line' AND i.lines=?""",
              (CID_DOC,page,j([seq]))).fetchone()
        assert row and visual_literal in row['decoded_literal'],(page,seq,visual_literal)
        out.execute('INSERT INTO font_decoding_sample VALUES(?,?,?,?)',
                    (row['id'],row['image_sha256'],visual_literal,'Visible text checked against this source line.'))


def role(raw):
    text=' '.join((raw or '').casefold().split())
    for pattern,label in [
        (r'mittenl\s*och','wheel_bore'),(r'zentrierring\s*-?\s*werkstoff','centring_ring_material'),
        (r'rad\s*-?\s*last','wheel_load'),(r'abroll\s*-?\s*umf','rolling_circumference'),
        (r'fertig\s*-?\s*datum','manufacturing_date'),(r'^anforderung','requirement'),
    ]:
        if re.search(pattern,text):
            return label
    return header_role(raw)


def table_fields(src,out):
    cells={r['source_key']:r for r in out.execute("""SELECT i.id,i.document,i.source_key,i.literal,f.decoded_literal
          FROM inventory_item i LEFT JOIN font_decoding f ON i.id=f.item WHERE i.kind='table_cell'""")}
    for t in out.execute('SELECT * FROM inventory_table'):
        headings=json.loads(t['heading_cells'])
        roles={}
        for h in headings:
            source=cells.get(h['source_cell'])
            if source:
                heading=source['decoded_literal'] or h['literal']
                roles[h['column']]=(role(heading),source['id'])
        if sum(bool(x[0]) for x in roles.values())<2:
            continue
        slots=defaultdict(set)
        for col,key in src.execute("""SELECT DISTINCT col_index,owner_cell_id FROM table_slot_verification
            WHERE table_id=? AND row_index>0 AND owner_cell_id IS NOT NULL""",(t['table_id'],)):
            slots[key].add(col)
        header_ids={x[1] for x in roles.values()}
        for key,cols in slots.items():
            cell=cells[key]
            literal=cell['decoded_literal'] or cell['literal']
            found={roles.get(col,(None,None)) for col in cols}
            labels={label for label,_ in found}
            if not literal or not literal.strip() or cell['id'] in header_ids or len(labels)!=1 or None in labels:
                continue
            for label,head in found:
                out.execute('INSERT OR IGNORE INTO field_binding VALUES(?,?,?,?,?,?)',
                            (cell['id'],label,literal,head,'explicit_table_column_heading_with_font_recovery',
                             'column_role_only_vehicle_scope_separate'))
            out.execute("""UPDATE inventory_item SET status='field_role_bound',reason=?
              WHERE id=? AND status='semantic_review_required'""",
              ('Literal cell bound to an explicit column heading. Check application and conditions separately.',cell['id']))


def line_fields(src,out):
    def unpack(data):
        return json.loads(zlib.decompress(data))
    for doc,page in out.execute('SELECT document,page FROM inventory_page'):
        chars=unpack(src.execute('SELECT objects FROM page WHERE document=? AND number=?',(doc,page)).fetchone()[0])['chars']
        significant={c['seq'] for c in chars if (decode(c['text']) if doc==CID_DOC else c['text']).strip()}
        by_glyph=defaultdict(set)
        for item,key in out.execute("""SELECT DISTINCT i.id,i.source_key FROM inventory_item i
            JOIN field_binding f ON f.item=i.id WHERE i.document=? AND i.page=?""",(doc,page)):
            members=src.execute('SELECT char_members FROM category_cell WHERE id=?',(key,)).fetchone()[0]
            for glyph in significant.intersection(unpack(members)):
                by_glyph[glyph].add(item)
        for item,key,status in out.execute("""SELECT id,source_key,status FROM inventory_item
            WHERE document=? AND page=? AND kind='native_line' AND status IN
            ('semantic_review_required','linked_to_extraction')""",(doc,page)).fetchall():
            glyphs=significant.intersection(unpack(src.execute('SELECT members FROM block WHERE id=?',(key,)).fetchone()[0]))
            matched=defaultdict(int)
            for glyph in glyphs:
                for cell in by_glyph.get(glyph,()):
                    matched[cell]+=1
            if not matched:
                continue
            out.executemany('INSERT OR IGNORE INTO line_field_binding VALUES(?,?,?,?)',
                            ((item,cell,count,len(glyphs)) for cell,count in matched.items()))
            if status=='semantic_review_required':
                covered=sum(glyph in by_glyph for glyph in glyphs)
                if covered==len(glyphs):
                    out.execute('UPDATE inventory_item SET status=?,reason=? WHERE id=?',
                                ('line_bound_to_labeled_cells','Every non-space native glyph belongs to at least one labeled physical cell. The application scope is assessed separately.',item))
                else:
                    out.execute('UPDATE inventory_item SET reason=? WHERE id=?',
                                (f'{covered} of {len(glyphs)} non-space native glyphs match labeled physical cells. Remaining glyphs still need a semantic role.',item))


def main():
    with closing(catalog.connect()) as src, closing(sqlite3.connect(OUT)) as out:
        out.row_factory=sqlite3.Row
        out.execute('PRAGMA foreign_keys=ON')
        out.executescript(SCHEMA)
        with out:
            visual(src,out)
            font(out)
            table_fields(src,out)
            line_fields(src,out)
            assert out.execute('SELECT count(*) FROM numeric_visual_resolution').fetchone()[0]==6
            assert out.execute('SELECT count(*) FROM ocr_visual_followup').fetchone()[0]==41
            assert not out.execute('PRAGMA foreign_key_check').fetchall()
            assert out.execute('PRAGMA integrity_check').fetchone()[0]=='ok'
        def scalar(sql):
            return out.execute(sql).fetchone()[0]
        report={
            'numeric_pages':dict(out.execute('SELECT state,count(*) FROM numeric_page_resolution GROUP BY state')),
            'ocr':dict(out.execute('SELECT state,count(*) FROM ocr_geometry_review GROUP BY state')),
            'bound_cells':scalar('SELECT count(DISTINCT item) FROM field_binding'),
            'newly_bound_cells':scalar("SELECT count(*) FROM inventory_item WHERE kind='table_cell' AND status='field_role_bound'"),
            'lines_with_labeled_cells':scalar('SELECT count(DISTINCT line) FROM line_field_binding'),
            'previously_unbound_lines_now_fully_bound':scalar("SELECT count(*) FROM inventory_item WHERE status='line_bound_to_labeled_cells'"),
            'font_decoding':dict(out.execute('SELECT kind,count(*) FROM font_decoding f JOIN inventory_item i ON i.id=f.item GROUP BY kind')),
            'visually_screened_pages':scalar('SELECT count(*) FROM visual_page_followup'),
            'retained_drawing_readings':scalar("SELECT count(*) FROM inventory_item WHERE kind='drawing_reading'"),
            'open_by_kind':dict(out.execute('SELECT kind,count(*) FROM review_queue GROUP BY kind')),
            'integrity_check':'ok','foreign_key_violations':0,
        }
    REPORT.write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print(j(report))


if __name__=='__main__':
    main()


