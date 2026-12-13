"""Local German Windows OCR, retained separately from immutable native observations."""
import argparse
from contextlib import closing
import json
from pathlib import Path
import subprocess
import zlib
from .storage import connect,stable

ROOT=Path(__file__).resolve().parents[1]
SCHEMA='''CREATE TABLE IF NOT EXISTS category_ocr_page(
 document TEXT,page INTEGER,engine TEXT,payload TEXT,image_sha256 TEXT,
 status TEXT NOT NULL DEFAULT 'unverified',PRIMARY KEY(document,page,engine));
CREATE TABLE IF NOT EXISTS block_provenance(block TEXT PRIMARY KEY REFERENCES block(id),origin TEXT NOT NULL,detail TEXT);'''


def run(dbpath):
    import pypdfium2 as pdfium
    import hashlib
    out=dbpath.parent/'ocr';out.mkdir(exist_ok=True)
    results=[]
    with closing(connect(dbpath)) as db:
        db.executescript(SCHEMA)
        sources=list(db.execute("SELECT d.hash,d.path FROM document d JOIN category_source s ON s.document=d.hash WHERE s.category IN ('wheel_sample','wheels')"))
        for source in sources:
            doc=pdfium.PdfDocument(source['path'])
            try:
                for row in list(db.execute('SELECT * FROM page WHERE document=? ORDER BY number',(source['hash'],))):
                    observed=json.loads(zlib.decompress(row['objects']))
                    if sum(bool(c['text'].strip()) for c in observed['chars'])>=100 or not observed['visuals']:continue
                    if db.execute('SELECT 1 FROM category_ocr_page WHERE document=? AND page=?',(source['hash'],row['number'])).fetchone():continue
                    page=doc[row['number']-1];scale=min(2.7,2500/max(page.get_size()))
                    image=out/f"{source['hash'][:12]}-{row['number']}.png";result=image.with_suffix('.json')
                    page.render(scale=scale).to_pil().save(image);page.close()
                    subprocess.run(['powershell.exe','-NoProfile','-File',str(ROOT/'werkzeug/Read-EintragbarOcr.ps1'),'-Image',str(image.resolve()),'-Out',str(result.resolve())],check=True,capture_output=True,timeout=50)
                    payload=json.loads(result.read_text(encoding='utf-8-sig'))
                    with db:
                        db.execute('INSERT INTO category_ocr_page VALUES(?,?,?,?,?,?)',(source['hash'],row['number'],payload['engine'],json.dumps(payload,ensure_ascii=False),hashlib.sha256(image.read_bytes()).hexdigest(),'unverified'))
                        seq=db.execute('SELECT coalesce(max(seq),0) FROM block WHERE document=? AND page=?',(source['hash'],row['number'])).fetchone()[0]
                        for index,line in enumerate(payload['lines'],1):
                            if not line['words']:continue
                            boxes=[[w['x']/scale,w['y']/scale,(w['x']+w['width'])/scale,(w['y']+w['height'])/scale] for w in line['words']]
                            bbox=[min(b[0] for b in boxes),min(b[1] for b in boxes),max(b[2] for b in boxes),max(b[3] for b in boxes)]
                            bid=stable(source['hash'],row['number'],payload['engine'],index,line['text'])
                            db.execute('INSERT OR IGNORE INTO block VALUES(?,?,?,?,?,?,?,?,?)',(bid,source['hash'],row['number'],seq+index,'ocr_unverified',line['text'],json.dumps(bbox),zlib.compress(b'[]'),'ocr_unverified'))
                            db.execute('INSERT OR REPLACE INTO block_provenance VALUES(?,?,?)',(bid,'ocr_unverified',json.dumps(dict(engine=payload['engine'],language=payload['language'],image=str(image.name),word_boxes=line['words'],scale=scale))))
                    results.append(dict(document=source['hash'],page=row['number'],lines=len(payload['lines']),status='unverified_ocr'))
                    print(json.dumps(results[-1]),flush=True)
            finally:doc.close()
    (dbpath.parent/'ocr-report.json').write_text(json.dumps(results,indent=2),encoding='utf-8')


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--db',type=Path,default=ROOT/'audit/multicategory/extraction.sqlite');run(p.parse_args().db)
