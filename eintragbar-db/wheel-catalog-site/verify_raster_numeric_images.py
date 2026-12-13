"""Persist targeted visual readings for conflicting numeric OCR values."""
from collections import Counter
from contextlib import closing
from decimal import Decimal
from hashlib import sha256
from io import BytesIO
import json
import math
import re
import sqlite3

from PIL import Image
import catalog
from build_comprehensive_inventory import DB,REPORT
from reconcile_information import j

NUM=re.compile(r'^\d+(?:[.,]\d+)?$')
MANUAL=DB.with_name('raster-numeric-reviewed-crops.json')
SCHEMA="""
CREATE TABLE raster_numeric_review_detail(
 document TEXT,page INTEGER,ordinal INTEGER,crop_sha256 TEXT NOT NULL,review_bbox TEXT NOT NULL,
 PRIMARY KEY(document,page,ordinal),FOREIGN KEY(document,page,ordinal) REFERENCES raster_visual_confirmation);
"""


def review(src,out):
    decisions={k:(value,reason) for k,value,reason in json.loads(MANUAL.read_text(encoding='utf-8-sig'))}
    pages={}
    found=Counter()
    for w in out.execute("""SELECT * FROM raster_word WHERE state='native_geometry_disagrees' AND confidence>=80""").fetchall():
        a,b=w['raw'],w['native_literal']
        if not NUM.fullmatch(a) or not NUM.fullmatch(b) or Decimal(a.replace(',','.'))==Decimal(b.replace(',','.')):
            continue
        key=w['document'],w['page']
        if key not in pages:
            p=src.execute("""SELECT i.png,p.width,p.height,i.image_sha256 FROM page_image i
                          JOIN page p ON p.document=i.document AND p.number=i.page WHERE i.document=? AND i.page=?""",key).fetchone()
            pages[key]=Image.open(BytesIO(p[0])).convert('RGB'),p
        im,p=pages[key]
        x,y,u,v=json.loads(w['bbox'])
        width,height=p['width'],p['height']
        b=[max(0,x-3),max(0,y-2),min(width,u+3),min(height,v+2)]
        crop=im.crop((max(0,math.floor((x-3)*im.width/width)),max(0,math.floor((y-2)*im.height/height)),
                      min(im.width,math.ceil((u+3)*im.width/width)),min(im.height,math.ceil((v+2)*im.height/height))))
        digest=sha256(str(crop.size).encode()+crop.tobytes()).hexdigest()
        if digest not in decisions:
            found['not_resolved']+=1
            continue
        literal,reason=decisions[digest]
        if digest[:8] in {'b3f27410','34b7f7dc','4fd2780d','1dffd392'}:
            b=[max(0,x-25),max(0,y-9),min(width,u+55),min(height,v+9)]
        elif digest[:8] in {'91573902','c080d6c7','a4835fb2'}:
            b=[max(0,x-20),max(0,y-6),min(width,u+50),min(height,v+7)]
        out.execute('INSERT INTO raster_visual_confirmation VALUES(?,?,?,?,?,?)',
                    (*key,w['ordinal'],literal,p['image_sha256'],reason))
        out.execute('INSERT INTO raster_numeric_review_detail VALUES(?,?,?,?,?)',(*key,w['ordinal'],digest,j(b)))
        found['resolved']+=1
    return dict(found)


def main():
    with closing(catalog.connect()) as src,closing(sqlite3.connect(DB)) as out:
        out.row_factory=sqlite3.Row
        out.execute('PRAGMA foreign_keys=ON')
        out.executescript(SCHEMA)
        with out:
            counts=review(src,out)
            assert not out.execute('PRAGMA foreign_key_check').fetchall()
            assert out.execute('PRAGMA integrity_check').fetchone()[0]=='ok'
        report=json.loads(REPORT.read_text(encoding='utf-8'))
        report['numeric_raster_visual_review']=counts
        report['raster_open_priority']=dict(out.execute('SELECT priority,count(*) FROM raster_review_open GROUP BY priority'))
        REPORT.write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
        print(j(counts))


if __name__=='__main__':
    main()


