"""Record the 43 visually inspected crop groups by exact raster identity."""
from contextlib import closing
import hashlib
import io
import json
from pathlib import Path
import sqlite3

from PIL import Image

BASE=Path(__file__).resolve().parent
PENDING={
 '0084448b':('', 'dot'), '017c3e0c':('', 'partial_logo'),
 '0326789e':('', 'clipped_rotated_glyph'), '046f9433':('', 'vertical_stroke'),
 '074120e7':('', 'vertical_stroke'), '07590543':('', 'vertical_stroke'), '07ff95ff':('', 'dot'),
 '0873e13b':('', 'clipped_glyph'), '0974d21c':('', 'partial_logo'),
 '0b9d3645':('', 'vertical_stroke'), '0cdad234':('[mm]', 'dimension_unit'),
 '0dbd14cb':('', 'drawing_dots'), '172a8742':('', 'wheel_arch_illustration'),
 '1990acb1':('', 'vertical_stroke'), '1a43c41a':('[mm]', 'dimension_unit'),
 '1bc87278':('', 'vertical_stroke'), '1d71c5f0':('n', 'partial_word'),
 '2016c017':('', 'drawing_dots'), '25e36611':('', 'vertical_stroke'),
 '2b4e6b23':('', 'vertical_stroke'), '2b8e9e09':('y', 'drawing_axis_label'),
 '2e536bf5':('', 'dot'), '3002051a':('fl', 'partial_word'), '318e2836':('', 'wheel_arch_illustration'),
 '34f04601':('harbei', 'partial_word'), '47d30d2e':('', 'partial_logo'),
 '50adc21c':('', 'thick_stroke'), '564fba11':('', 'thick_stroke'),
 '5be7b75a':('', 'drawing_dot'), '6965bcc1':('', 'partial_logo'),
 '733e2bd2':('', 'vertical_stroke'), '88a3cff3':('', 'dot'),
 '8b418b65':('', 'clipped_glyph'), '935aba3d':('', 'vertical_stroke'),
 'a13c4e01':('', 'vertical_stroke'), 'a98e372a':('', 'wheel_arch_illustration'),
 'b2daa5f8':('', 'thick_stroke'), 'cf99b1d5':('', 'clipped_glyph'),
 'dd1c4117':('', 'thick_stroke'), 'f78db091':('', 'thick_stroke'),
 'fcda0744':('', 'partial_logo'), 'fce747d8':('', 'partial_logo'),
 'fda7ebbb':('', 'thick_stroke'),
}


def main():
    with closing(sqlite3.connect(BASE/'wheel-sample-verified.sqlite')) as db:
        db.row_factory=sqlite3.Row
        db.execute('PRAGMA foreign_keys=ON')
        groups={}
        images={}
        rows=db.execute("""SELECT q.*,i.png,i.image_sha256 AS render_sha,p.width,p.height
           FROM ocr_visual_queue q JOIN page_image i USING(document,page)
           JOIN page p ON p.document=q.document AND p.number=q.page
           WHERE q.state='visual_read_required' ORDER BY q.check_id""")
        for r in rows:
            doc=(r['document'],r['page'])
            if doc not in images:
                images[doc]=Image.open(io.BytesIO(r['png'])).convert('L')
            pic=images[doc]
            x,y,u,v=json.loads(r['bbox'])
            w,h=r['width'],r['height']
            crop=pic.crop((int(x*pic.width/w),int(y*pic.height/h),int(u*pic.width/w+.99),int(v*pic.height/h+.99)))
            digest=hashlib.sha256(crop.tobytes()).hexdigest()
            key=r['primary_text'],r['secondary_text'],crop.size,digest
            groups.setdefault(key,[]).append(r)
        assert len(groups)==len(PENDING)==43
        assert sum(map(len,groups.values()))==132
        with db:
            db.execute("""CREATE TABLE ocr_crop_equivalence(check_id TEXT PRIMARY KEY REFERENCES ocr_visual_decision,
                 representative_check_id TEXT REFERENCES ocr_visual_decision,raster_sha256 TEXT NOT NULL,
                 pixel_width INTEGER,pixel_height INTEGER)""")
            for (_,_,size,digest),items in groups.items():
                rep=items[0]['check_id']
                literal,kind=PENDING[rep[:8]]
                for row in items:
                    check=row['check_id']
                    db.execute('INSERT INTO ocr_visual_decision VALUES(?,?,?,?,?,?,?)',
                               (check,row['document'],row['page'],row['bbox'],row['render_sha'],literal,kind))
                    db.execute('INSERT INTO ocr_crop_equivalence VALUES(?,?,?,?,?)',(check,rep,digest,*size))
                    # A clipped glyph has been seen but cannot be transcribed safely from this region.
                    state='visual_crop_fragment_context_required' if kind=='clipped_glyph' or kind=='clipped_rotated_glyph' else 'visually_classified_exact_crop'
                    db.execute('UPDATE ocr_visual_queue SET state=? WHERE check_id=?',(state,check))
        assert not db.execute('PRAGMA foreign_key_check').fetchall()
        assert db.execute('PRAGMA integrity_check').fetchone()[0]=='ok'
        report_path=BASE/'verification-coverage.json'
        report=json.loads(report_path.read_text(encoding='utf-8'))
        report['ocr_visual_queue']=dict(db.execute('SELECT state,count(*) FROM ocr_visual_queue GROUP BY state'))
        report['ocr_visually_compared_crop_groups']=len(groups)
        report_path.write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
        print(json.dumps(report,ensure_ascii=False))


if __name__=='__main__':
    main()

