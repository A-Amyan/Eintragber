"""Record the remaining audited visual groups and explicit paired-tire screens."""
from collections import defaultdict
from contextlib import closing
from hashlib import sha256
from io import BytesIO
import json
import sqlite3

from PIL import Image

import catalog
from reconcile_information import j
from verify_workshop_final_review import DB,REPORT

SCHEMA="""
CREATE TABLE axle_pair_followup(
 application TEXT REFERENCES inventory_workshop,document TEXT,page INTEGER,line INTEGER,code TEXT,
 header_item INTEGER REFERENCES inventory_item,condition_item INTEGER REFERENCES inventory_item,
 pair_item INTEGER REFERENCES inventory_item,front_size TEXT NOT NULL,rear_sizes TEXT NOT NULL,
 front_bbox TEXT NOT NULL,rear_bbox TEXT NOT NULL,application_sizes TEXT NOT NULL,
 state TEXT NOT NULL,reason TEXT NOT NULL,
 PRIMARY KEY(application,document,page,line,code),FOREIGN KEY(document,page) REFERENCES inventory_page);
CREATE VIEW workshop_followup_open AS SELECT * FROM workshop_followup_with_source WHERE state='scope_open';
CREATE VIEW native_line_followup_open AS SELECT * FROM native_line_followup_with_source WHERE state='open';
CREATE VIEW ocr_disagreement_followup_open AS SELECT * FROM ocr_disagreement_followup_with_source WHERE state='open';
"""


def visual(src,out):
    manifest=DB.with_name('final-ocr-reviewed-crops.json')
    reviewed={(a,b,h):(literal,[doc,page,word]) for h,a,b,literal,doc,page,word
              in json.loads(manifest.read_text(encoding='utf-8-sig'))}
    n=0
    key=None
    for r in out.execute("""SELECT * FROM ocr_disagreement_followup_open ORDER BY document,page,ordinal""").fetchall():
        k=r['document'],r['page']
        if k!=key:
            p=src.execute("""SELECT png,width,height,image_sha256 FROM page_image i JOIN page p
                            ON p.document=i.document AND p.number=i.page WHERE i.document=? AND i.page=?""",k).fetchone()
            assert sha256(p['png']).hexdigest()==p['image_sha256']
            im=Image.open(BytesIO(p['png'])).convert('L')
            width,height=p['width'],p['height']
            key=k
        x,y,u,v=json.loads(r['ocr_bbox'])
        box=[max(0,x-5),max(0,y-3),min(width,u+7),min(height,v+3)]
        cr=im.crop(tuple(int(a*f) for a,f in zip(box,(im.width/width,im.height/height,im.width/width,im.height/height))))
        digest=sha256(str(cr.size).encode()+cr.tobytes()).hexdigest()
        kk=r['ocr_literal'],r['prior_native_literal'],digest
        if kk in reviewed:
            value,representative=reviewed[kk]
            reason='The crop was visually read directly or has identical pixels to the cited visual representative. Contextual values remain limited to the printed line or illustrated example.'
            if '?' in value:
                reason='The source visibly prints question-mark placeholders. The missing characters cannot be inferred from OCR.'
            out.execute("""UPDATE ocr_disagreement_followup SET state='visually_confirmed',confirmed_literal=?,reason=?,
                          evidence_bbox=?,crop_sha256=?,visual_representative=? WHERE document=? AND page=? AND ordinal=?""",
                        (value,reason,j(box),digest,j(representative),*k,r['ordinal']))
            n+=1
    return n


def pairs(src,out):
    loc={(r['document'],r['page'],json.loads(r['lines'])[0]):r['id']
         for r in out.execute("SELECT id,document,page,lines FROM inventory_item WHERE kind='native_line'")}
    apps={r['application'] for r in out.execute("SELECT application FROM workshop_followup WHERE field='mounting_axle'")}
    sizes=defaultdict(set)
    for a,size in src.execute('SELECT application,size FROM web_tire'):
        sizes[a].add(''.join(size.upper().split()))
    rows={(r['document'],r['page'],r['line'],r['condition_code']):r for r in src.execute('SELECT * FROM staggered_tire_row')}
    for r in src.execute("""SELECT s.*,w.id FROM staggered_condition_reference s JOIN web_application w USING(table_id,row_index)"""):
        app=r['id']
        if app not in apps:
            continue
        doc,page,line,code=r['document'],r['page'],r['mixed_line'],r['code']
        x=rows[doc,page,line,code]
        front=''.join(x['front'].upper().split())
        rear={''.join(v.upper().split()) for v in json.loads(x['rear_options'])}
        matching=({front}|rear)&sizes[app]
        assert not matching,(app,matching)
        why='The condition references this printed front/rear combination. The size in the application row is absent from both columns. This reference does not assign its mounting axle.'
        items=[loc[doc,page,x['header_line']],loc[doc,page,x['condition_line']],loc[doc,page,line]]
        out.execute('INSERT OR IGNORE INTO axle_pair_followup VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)',
                    (app,doc,page,line,code,*items,front,j(sorted(rear)),x['front_bbox'],x['rear_bbox'],
                     j(sorted(sizes[app])),'application_size_absent_in_pair',why))
        out.executemany('INSERT OR IGNORE INTO workshop_followup_anchor VALUES(?,?,?,?)',
                        ((app,'mounting_axle',i,'conditional_pair_comparison') for i in items))


def main():
    with closing(catalog.connect()) as src,closing(sqlite3.connect(DB)) as out:
        out.row_factory=sqlite3.Row
        out.execute('PRAGMA foreign_keys=ON')
        out.executescript(SCHEMA)
        with out:
            n=visual(src,out)
            pairs(src,out)
            assert out.execute('SELECT count(*) FROM ocr_disagreement_followup').fetchone()[0]==10808
            assert out.execute('SELECT count(*) FROM native_line_followup').fetchone()[0]==1236
            assert out.execute('SELECT count(*) FROM workshop_followup').fetchone()[0]==1833
            assert out.execute("""SELECT count(*) FROM ocr_disagreement_followup f JOIN inventory_page p USING(document,page)
                                WHERE f.image_sha256<>p.image_sha256 OR trim(f.reason)=''""").fetchone()[0]==0
            assert out.execute("""SELECT count(*) FROM workshop_followup w WHERE NOT EXISTS(
                    SELECT 1 FROM workshop_followup_anchor a WHERE a.application=w.application AND a.field=w.field)""").fetchone()[0]==0
            assert not out.execute('PRAGMA foreign_key_check').fetchall()
            assert out.execute('PRAGMA integrity_check').fetchone()[0]=='ok'
        report=json.loads(REPORT.read_text(encoding='utf-8'))
        report['ocr']=dict(out.execute('SELECT state,count(*) FROM ocr_disagreement_followup GROUP BY state'))
        report['ocr_open_reasons']=dict(out.execute("SELECT reason,count(*) FROM ocr_disagreement_followup_open GROUP BY reason"))
        report['final_visual_group_occurrences']=n
        report['axle_pair_comparisons']=out.execute('SELECT count(*) FROM axle_pair_followup').fetchone()[0]
        report['axle_pair_applications']=out.execute('SELECT count(DISTINCT application) FROM axle_pair_followup').fetchone()[0]
        report['workshop_anchors']=out.execute('SELECT count(*) FROM workshop_followup_anchor').fetchone()[0]
        report['integrity_check']='ok'
        report['foreign_key_violations']=0
        REPORT.write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
        print(j(report))


if __name__=='__main__':
    main()


