"""Record representative visual readings and typed observations without inferring fitment."""
from collections import defaultdict
from contextlib import closing
from hashlib import sha256
from io import BytesIO
import json
import math
import re
import sqlite3

from PIL import Image

import catalog
from inventory_information import OUT, REPORT, j

# Each prefix identifies a visually inspected exact-pixel representative in this sample.
LOGOS={
 'ff7ea3':'ALCAR','d72192':'TÜV AUSTRIA','209465':'TÜV AUSTRIA','2b6014':'TÜV AUSTRIA',
 'bda6d0':'TÜV AUSTRIA','fcaa11':'TÜV Rheinland','2f0d14':'TÜV Rheinland Group',
 'b1c04b':'TÜV NORD','adc8a5':'TÜV Rheinland Group','112845':'TÜV AUSTRIA',
 '725728':'TÜV AUSTRIA','202cb4':'TÜV NORD','c7a28f':'TÜV AUSTRIA',
 'bdd05f':'TÜV AUSTRIA','0071d1':'TÜV AUSTRIA','4d314e':'TÜV NORD','8f85b7':'TÜV AUSTRIA',
}
FIGURES={'10d23f','225bf2','43c2dc','559e1b','9a79b6','cac1c3','d3278f',
         '018980','238f0a','2dec8b','41fdfb','5b757d','d1facb'}
QR={'30ca0b','c83bda','50862d','2c97a3','8e43ce','b335f6','fa761d'}
STAMPS={'c30d95','a88c03','53d670','865056','9095e6','f7ce34'}
SIGNATURES={'5481a5','05c9f7','382eb1'}
UNIT=re.compile(r'(?<![\w.,])(?P<number>[+-]?\d+(?:[,.]\d+)?)\s*(?P<unit>km/h|Nm|kW|mm|cm|kg|bar|%|°)(?![A-Za-z])')
HEADER_RE=re.compile(r'^(?:Seite\s*:?\s*\d+\s+von\s+\d+|Stand:\s*\d{2}\.\d{2}\.\d{4}|(?:Gutachten|Anlage|Prüfgegenstand|Hersteller)\s*[:–])',re.I)


def visual(src,out):
    last=None
    groups=defaultdict(list)
    for r in out.execute("SELECT * FROM inventory_item WHERE kind='visual_image' ORDER BY document,page,source_key"):
        k=r['document'],r['page']
        if k!=last:
            blob,w,h=src.execute("""SELECT i.png,p.width,p.height FROM page_image i JOIN page p
                ON p.document=i.document AND p.number=i.page WHERE i.document=? AND i.page=?""",k).fetchone()
            image=Image.open(BytesIO(blob)).convert('RGB')
            last=k
        x,y,u,v=json.loads(r['bbox'])
        x,y,u,v=max(0,x),max(0,y),min(w,u),min(h,v)
        assert u>x and v>y
        crop=image.crop((int(x*image.width/w),int(y*image.height/h),math.ceil(u*image.width/w),math.ceil(v*image.height/h)))
        digest=sha256(str(crop.size).encode()+crop.tobytes()).hexdigest()
        groups[digest].append((r['id'],crop.size))
    expected=set(LOGOS)|FIGURES|QR|STAMPS|SIGNATURES
    assert {x[:6] for x in groups}==expected and len(groups)==46
    for h,items in groups.items():
        prefix=h[:6]
        ids=[x[0] for x in items]
        if prefix in LOGOS:
            label,state,reason=LOGOS[prefix],'visual_brand_read','Visible logo wording read on an identical rendered-pixel representative.'
        elif prefix in FIGURES:
            label,state,reason='Technische Abbildung','visual_illustration_classified','Technical illustration identified. Existing drawing readings are separate; overlap alone does not establish the meaning of each feature.'
        elif prefix in QR:
            label,state,reason='QR-Code','visual_read_required','QR mark identified visually. Payload is not decoded or verified.'
        elif prefix in STAMPS:
            label,state,reason='Stempel','visual_read_required','Stamp or seal identified. Small lettering and authorization have not been certified.'
        else:
            label,state,reason='Unterschrift','visual_read_required','Handwritten signature identified. Identity and literal transcription are unresolved.'
        for item,size in items:
            out.execute('INSERT INTO inventory_visual_group VALUES(?,?,?,?,?)',(item,h,ids[0],*size))
            out.execute('UPDATE inventory_item SET literal=?,status=?,reason=? WHERE id=?',(label,state,reason,item))


def language(out):
    for row in out.execute("SELECT id,literal FROM inventory_item WHERE kind IN ('native_line','table_cell') AND literal<>''"):
        for m in UNIT.finditer(row['literal']):
            value=float(m['number'].replace(',','.'))
            out.execute('INSERT INTO inventory_unit_observation VALUES(?,?,?,?,?,?,?)',
                        (row['id'],m.start(),m.end(),m[0],value,m['unit'],'literal_quantity_scope_separate'))
        if HEADER_RE.match(row['literal'].strip()):
            out.execute('INSERT INTO inventory_line_role VALUES(?,?,?)',
                        (row['id'],'document_label_candidate','Label pattern retained verbatim; does not imply application to a vehicle.'))
    out.execute("""CREATE VIEW inventory_unit_source AS
        SELECT u.*,i.document,i.page,i.kind,i.lines,i.bbox FROM inventory_unit_observation u
        JOIN inventory_item i ON i.id=u.item""")


def main():
    with closing(catalog.connect()) as src,closing(sqlite3.connect(OUT)) as out:
        out.row_factory=sqlite3.Row
        out.execute('PRAGMA foreign_keys=ON')
        with out:
            out.execute("""CREATE TABLE inventory_visual_group(item INTEGER PRIMARY KEY REFERENCES inventory_item,
                pixel_sha256 TEXT,representative INTEGER REFERENCES inventory_item,width INTEGER,height INTEGER)""")
            out.execute("""CREATE TABLE inventory_unit_observation(item INTEGER REFERENCES inventory_item,start_offset INTEGER,
                end_offset INTEGER,literal TEXT,number REAL,unit TEXT,state TEXT,PRIMARY KEY(item,start_offset,end_offset))""")
            out.execute("""CREATE TABLE inventory_line_role(item INTEGER PRIMARY KEY REFERENCES inventory_item,role TEXT,reason TEXT)""")
            visual(src,out)
            language(out)
        assert out.execute('SELECT count(*) FROM inventory_visual_group').fetchone()[0]==747
        assert not out.execute('PRAGMA foreign_key_check').fetchall()
        assert out.execute('PRAGMA integrity_check').fetchone()[0]=='ok'
        report=json.loads(REPORT.read_text(encoding='utf-8'))
        report['statuses']=[dict(kind=k,status=s,count=n) for k,s,n in out.execute('SELECT kind,status,count(*) FROM inventory_item GROUP BY kind,status')]
        report['visually_classified_raster_groups']=out.execute('SELECT count(distinct pixel_sha256) FROM inventory_visual_group').fetchone()[0]
        report['literal_quantity_observations']=out.execute('SELECT count(*) FROM inventory_unit_observation').fetchone()[0]
        report['document_label_candidates']=out.execute('SELECT count(*) FROM inventory_line_role').fetchone()[0]
        REPORT.write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
        print(j(report))


if __name__=='__main__':
    main()

