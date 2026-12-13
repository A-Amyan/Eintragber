"""Derived OCR reading order. Original engine lines and word boxes stay immutable."""
from contextlib import closing
import argparse,hashlib,json,statistics,zlib
from pathlib import Path
from PIL import Image
from .storage import connect,stable

VERSION='ocr-layout-v2'
ROOT=Path(__file__).resolve().parents[1]


def layout(payload,width,height,image_width):
    scale=image_width/width
    words=[dict(w,line_index=i,word_index=j) for i,line in enumerate(payload['lines']) for j,w in enumerate(line['words']) if w['text'].strip()]
    # A two-page scan requires both landscape geometry and an empty central gutter.
    crossing=[w for w in words if w['x']<image_width/2<w['x']+w['width']]
    left=sum(w['x']+w['width']<image_width*.49 for w in words)
    right=sum(w['x']>image_width*.51 for w in words)
    split=width>height*1.2 and left>=30 and right>=30 and len(crossing)<=max(1,len(words)*.003)
    panels=[(0,width/2),(width/2,width)] if split else [(0,width)]
    rows=[]
    for panel,(x0,x1) in enumerate(panels):
        selected=[w for w in words if x0*scale<=(w['x']+w['width']/2)<x1*scale]
        bands=[]
        for w in sorted(selected,key=lambda w:(w['y']+w['height']/2,w['x'])):
            cy=w['y']+w['height']/2
            options=[(abs(cy-statistics.median(v['y']+v['height']/2 for v in band)),band) for band in bands[-4:]]
            match=min(options,key=lambda x:x[0],default=(1e9,None))
            tolerance=max(2,w['height']*.36)
            if match[0]<=tolerance:match[1].append(w)
            else:bands.append([w])
        for band in bands:
            band.sort(key=lambda w:w['x'])
            box=[min(w['x'] for w in band)/scale,min(w['y'] for w in band)/scale,max(w['x']+w['width'] for w in band)/scale,max(w['y']+w['height'] for w in band)/scale]
            rows.append(dict(raw=' '.join(w['text'] for w in band),bbox=box,panel=panel,panel_bbox=[x0,0,x1,height],word_refs=[[w['line_index'],w['word_index']] for w in band]))
    assigned=[tuple(r) for row in rows for r in row['word_refs']]
    assert len(assigned)==len(words)==len(set(assigned))
    return rows,dict(two_page_scan=split,words=len(words),rows=len(rows),panels=len(panels),unassigned_words=0)


def run(dbpath):
    with closing(connect(dbpath)) as db:
        db.executescript('''CREATE TABLE IF NOT EXISTS category_ocr_layout(document TEXT,page INTEGER,version TEXT,detail TEXT,state TEXT,PRIMARY KEY(document,page,version));''')
        counts=[]
        for page in list(db.execute('SELECT o.*,p.width,p.height FROM category_ocr_page o JOIN page p ON p.document=o.document AND p.number=o.page')):
            image=dbpath.parent/'ocr'/f"{page['document'][:12]}-{page['page']}.png"
            if hashlib.sha256(image.read_bytes()).hexdigest()!=page['image_sha256']:raise ValueError('OCR image changed')
            with Image.open(image) as im:iw=im.width
            payload=json.loads(page['payload']);rows,detail=layout(payload,page['width'],page['height'],iw)
            original={}
            for b in db.execute("SELECT b.id,p.detail FROM block b JOIN block_provenance p ON p.block=b.id WHERE b.document=? AND b.page=? AND b.kind='ocr_unverified'",(page['document'],page['page'])):
                # Payload line order and retained text give a stable parent binding.
                raw=db.execute('SELECT raw FROM block WHERE id=?',(b['id'],)).fetchone()[0]
                for i,l in enumerate(payload['lines']):
                    if l['text']==raw:original.setdefault(i,[]).append(b['id'])
            seq=db.execute('SELECT coalesce(max(seq),0) FROM block WHERE document=? AND page=?',(page['document'],page['page'])).fetchone()[0]
            with db:
                for index,row in enumerate(rows,1):
                    bid=stable(VERSION,page['document'],page['page'],row)
                    db.execute('INSERT OR IGNORE INTO block VALUES(?,?,?,?,?,?,?,?,?)',(bid,page['document'],page['page'],seq+index,'ocr_layout_row',row['raw'],json.dumps(row['bbox']),zlib.compress(b'[]'),'ocr_unverified'))
                    detail_row=dict(version=VERSION,panel=row['panel'],panel_bbox=row['panel_bbox'],word_refs=row['word_refs'],parent_blocks=sorted({b for i,j in row['word_refs'] for b in original.get(i,[])}),image_sha256=page['image_sha256'])
                    db.execute('INSERT OR REPLACE INTO block_provenance VALUES(?,?,?)',(bid,'ocr_derived_layout',json.dumps(detail_row)))
                db.execute('INSERT OR REPLACE INTO category_ocr_layout VALUES(?,?,?,?,?)',(page['document'],page['page'],VERSION,json.dumps(detail),'layout_checked_text_unverified'))
            counts.append(dict(document=page['document'],page=page['page'],**detail))
        (dbpath.parent/'ocr-layout-report.json').write_text(json.dumps(counts,indent=2),encoding='utf-8')
        print(json.dumps(dict(pages=len(counts),two_page_scans=sum(c['two_page_scan'] for c in counts),words=sum(c['words'] for c in counts),derived_rows=sum(c['rows'] for c in counts))))


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--db',type=Path,default=ROOT/'audit/multicategory/extraction.sqlite');run(p.parse_args().db)
