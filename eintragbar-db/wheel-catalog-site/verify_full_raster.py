"""Independent local raster OCR for every source page, with native geometry comparison."""
from collections import Counter,defaultdict
from concurrent.futures import ProcessPoolExecutor
from contextlib import closing
from hashlib import sha256
from io import BytesIO
import json
import os
from pathlib import Path
import re
import sqlite3
import sys
import unicodedata
import zlib

from PIL import Image
import catalog
from finish_information_audit import CID_DOC,decode
from reconcile_information import j
from verify_remaining_scope import RESULT

ROOT=Path(__file__).resolve().parent
STAGE=ROOT/'wheel-full-raster-observations.sqlite'
RUNTIME=ROOT.parent/'tools'/'ocr-runtime'
WORKER=None
DB=None
SCHEMA="""
CREATE TABLE raster_page(
 document TEXT,page INTEGER,image_sha256 TEXT NOT NULL,engine TEXT NOT NULL,
 state TEXT NOT NULL,reason TEXT NOT NULL,width_px INTEGER,height_px INTEGER,
 words INTEGER NOT NULL,PRIMARY KEY(document,page));
CREATE TABLE raster_word(
 document TEXT,page INTEGER,ordinal INTEGER,block_index INTEGER,line_index INTEGER,
 bbox TEXT NOT NULL,raw TEXT NOT NULL,confidence REAL NOT NULL,native_literal TEXT NOT NULL,native_lines TEXT NOT NULL,
 state TEXT NOT NULL,PRIMARY KEY(document,page,ordinal),FOREIGN KEY(document,page) REFERENCES raster_page);
CREATE INDEX raster_word_state ON raster_word(state);
"""


def norm(x):
    return re.sub(r'[\s\u00ad]+','',unicodedata.normalize('NFKC',x)).replace('−','-').replace('–','-')


def init():
    global DB,WORKER
    os.environ['OMP_THREAD_LIMIT']='1'
    sys.path.insert(0,str(RUNTIME))
    import tesserocr
    api=tesserocr.PyTessBaseAPI(path=str(RUNTIME/'tessdata'),lang='deu+eng',oem=tesserocr.OEM.LSTM_ONLY,psm=tesserocr.PSM.AUTO)
    WORKER=(api,tesserocr)
    DB=catalog.connect()


def recognize(task):
    doc,pg=task
    api,tess=WORKER
    row=DB.execute("""SELECT i.png,i.image_sha256,p.width,p.height,p.objects FROM page_image i
                        JOIN page p ON p.document=i.document AND p.number=i.page WHERE i.document=? AND i.page=?""",task).fetchone()
    if sha256(row['png']).hexdigest()!=row['image_sha256']:
        raise ValueError(f'Image digest mismatch for {task}')
    engine=tess.tesseract_version().splitlines()[0]+' deu+eng AUTO'
    with Image.open(BytesIO(row['png'])) as original:
        image=original.convert('RGB')
    api.SetImage(image)
    api.SetSourceResolution(144)
    api.Recognize()
    iterator=api.GetIterator()
    chars=json.loads(zlib.decompress(row['objects']))['chars']
    gx=defaultdict(list)
    by_seq={}
    for seq,packed in DB.execute("""SELECT seq,members FROM block WHERE document=? AND page=? AND kind NOT LIKE 'ocr_%'""",task):
        by_seq.update((x,seq) for x in json.loads(zlib.decompress(packed)))
    for c in chars:
        text=decode(c['text']) if doc==CID_DOC else c['text']
        if not text.strip():
            continue
        a,b,d,e=c['bbox']
        if d>a and e>b:
            gx[int((b+e)/2//8)].append((c['seq'],text,c['bbox'],by_seq.get(c['seq'])))
    sx,sy=row['width']/image.width,row['height']/image.height
    words=[]
    block=line=0
    if iterator:
        while True:
            level=tess.RIL.WORD
            if iterator.IsAtBeginningOf(tess.RIL.BLOCK):
                block+=1
            if iterator.IsAtBeginningOf(tess.RIL.TEXTLINE):
                line+=1
            box=iterator.BoundingBox(level)
            raw=iterator.GetUTF8Text(level)
            if raw and raw.strip() and box:
                x,y,u,v=[box[0]*sx,box[1]*sy,box[2]*sx,box[3]*sy]
                match=[]
                for bucket in range(int((y-1)//8),int((v+1)//8)+1):
                    for seq,text,b,ln in gx[bucket]:
                        cx,cy=(b[0]+b[2])/2,(b[1]+b[3])/2
                        if x-.8<=cx<=u+.8 and y-1<=cy<=v+1:
                            match.append((seq,text,ln))
                match.sort()
                native=''.join(m[1] for m in match)
                lines=sorted({m[2] for m in match if m[2] is not None})
                confidence=round(iterator.Confidence(level),2)
                if not native:
                    state='no_native_glyph_in_region'
                elif norm(raw)==norm(native):
                    state='native_geometry_agrees'
                else:
                    state='native_geometry_disagrees'
                words.append((doc,pg,len(words)+1,block,line,j([x,y,u,v]),raw.strip(),confidence,native,j(lines),state))
            if not iterator.Next(level):
                break
    state='processed' if words else 'processed_no_words'
    reason='Local OCR checked the page image. Word comparison is an observation and a match does not establish applicability.'
    return (doc,pg,row['image_sha256'],engine,state,reason,image.width,image.height,len(words)),words


def main():
    with closing(sqlite3.connect(STAGE)) as out:
        out.execute('PRAGMA foreign_keys=ON')
        out.execute('PRAGMA journal_mode=WAL')
        if not out.execute("SELECT 1 FROM sqlite_master WHERE name='raster_page'").fetchone():
            out.executescript(SCHEMA)
        prior=set(out.execute('SELECT document,page FROM raster_page'))
        with closing(catalog.connect()) as src:
            todo=[tuple(r) for r in src.execute('SELECT document,page FROM page_image ORDER BY document,page') if tuple(r) not in prior]
        with ProcessPoolExecutor(max_workers=4,initializer=init) as pool:
            for n,(page,words) in enumerate(pool.map(recognize,todo),1):
                with out:
                    out.execute('INSERT INTO raster_page VALUES(?,?,?,?,?,?,?,?,?)',page)
                    out.executemany('INSERT INTO raster_word VALUES(?,?,?,?,?,?,?,?,?,?,?)',words)
                if n%20==0 or n==len(todo):
                    print(f'{n+len(prior)}/{len(todo)+len(prior)} pages',flush=True)
        assert out.execute('SELECT count(*) FROM raster_page').fetchone()[0]==422
        assert out.execute('PRAGMA quick_check').fetchone()[0]=='ok'
        print(dict(out.execute('SELECT state,count(*) FROM raster_word GROUP BY state')),flush=True)


if __name__=='__main__':
    main()

