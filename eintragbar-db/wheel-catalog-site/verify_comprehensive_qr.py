"""Decode the inventoried QR crops locally and retain their exact source positions."""
from contextlib import closing
from hashlib import sha256
from io import BytesIO
import json
import math
import os
from pathlib import Path
import sqlite3
import sys

from PIL import Image,ImageOps
import pypdfium2 as pdfium
import catalog
from build_comprehensive_inventory import DB,REPORT
from reconcile_information import j

sys.path.insert(0,str(Path(os.environ.get('TEMP',str(Path.cwd()/'.tmp')))/'eintragbar-qr-verification'))
import zxingcpp

SCHEMA="""
CREATE TABLE full_qr_reading(
 item INTEGER PRIMARY KEY REFERENCES inventory_item,source_image_sha256 TEXT NOT NULL,
 crop_sha256 TEXT NOT NULL,render_scale REAL NOT NULL,state TEXT NOT NULL,
 payload TEXT,payload_bytes_hex TEXT,reason TEXT NOT NULL);
"""


def read(src,out):
    for i in out.execute("""SELECT i.id,i.document,i.page,i.bbox,p.width,p.height,p.image_sha256
             FROM graphic_open_details g JOIN inventory_item i ON i.id=g.item JOIN inventory_page p USING(document,page)
             WHERE g.classification='qr'""").fetchall():
        doc,page=i['document'],i['page']
        png=src.execute('SELECT png FROM page_image WHERE document=? AND page=?',(doc,page)).fetchone()[0]
        assert sha256(png).hexdigest()==i['image_sha256']
        x,y,u,v=json.loads(i['bbox'])
        code=None
        for scale in (2,4,6):
            if scale==2:
                pic=Image.open(BytesIO(png)).convert('RGB')
            else:
                blob=src.execute('SELECT pdf FROM source_pdf WHERE document=?',(doc,)).fetchone()[0]
                with pdfium.PdfDocument(blob) as pdf:
                    with closing(pdf[page-1]) as p:
                        pic=p.render(scale=scale).to_pil().convert('RGB')
            width,height=pic.size
            crop=pic.crop((max(0,math.floor(x*width/i['width'])),max(0,math.floor(y*height/i['height'])),
                           min(width,math.ceil(u*width/i['width'])),min(height,math.ceil(v*height/i['height']))))
            digest=sha256(str(crop.size).encode()+crop.tobytes()).hexdigest()
            code=zxingcpp.read_barcode(ImageOps.expand(crop,border=18,fill='white'),formats=zxingcpp.BarcodeFormat.QRCode)
            if code and code.valid:
                break
        if code and code.valid:
            why='Local QR decoder recovered the exact symbol payload. This is printed document metadata. Any URL is retained as a literal.'
            row=(i['id'],i['image_sha256'],digest,scale,'decoded',code.text,code.bytes.hex(),why)
        else:
            why='The source shows a QR pattern. Local decoding at three render resolutions yielded no valid payload.'
            row=(i['id'],i['image_sha256'],digest,scale,'decoding_unresolved',None,None,why)
        out.execute('INSERT INTO full_qr_reading VALUES(?,?,?,?,?,?,?,?)',row)


def main():
    with closing(catalog.connect()) as src, closing(sqlite3.connect(DB)) as out:
        out.row_factory=sqlite3.Row
        out.execute('PRAGMA foreign_keys=ON')
        out.executescript(SCHEMA)
        with out:
            read(src,out)
            assert out.execute('SELECT count(*) FROM full_qr_reading').fetchone()[0]==18
            assert not out.execute('PRAGMA foreign_key_check').fetchall()
            assert out.execute('PRAGMA integrity_check').fetchone()[0]=='ok'
        report=json.loads(REPORT.read_text(encoding='utf-8'))
        report['qr_status']=dict(out.execute('SELECT state,count(*) FROM full_qr_reading GROUP BY state'))
        report['qr_distinct_payloads']=out.execute('SELECT count(DISTINCT payload_bytes_hex) FROM full_qr_reading').fetchone()[0]
        REPORT.write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
        print(j(report['qr_status']))


if __name__=='__main__':
    main()

