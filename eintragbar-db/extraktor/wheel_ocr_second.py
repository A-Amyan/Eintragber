"""Offline independent OCR observations, with per-symbol coordinates and confidence."""
import argparse,hashlib,json,os,sys
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor,as_completed
from contextlib import closing
from .storage import connect,stable

ROOT=Path(__file__).resolve().parents[1]
VERSION='local-tesseract-comparison-v1'
SCHEMA='''CREATE TABLE IF NOT EXISTS category_ocr_second(document TEXT,page INTEGER,version TEXT,payload TEXT,state TEXT,PRIMARY KEY(document,page,version));'''


def recognize(task):
    os.environ['OMP_THREAD_LIMIT']='1'
    sys.path.insert(0,str(ROOT/'tools/ocr-runtime'))
    import tesserocr
    from PIL import Image
    source=Path(task['image']);out=Path(task['out'])
    if hashlib.sha256(source.read_bytes()).hexdigest()!=task['image_sha256']:raise ValueError('Source image changed')
    if out.exists():
        data=json.loads(out.read_text(encoding='utf-8'))
        if data['image_sha256']==task['image_sha256'] and data['version']==VERSION:return data
        raise ValueError('Different cached OCR observation')
    picture=Image.open(source).convert('RGB');scale=picture.width/task['width']
    panels=[(0,picture.width//2),(picture.width//2,picture.width)] if task['split'] else [(0,picture.width)]
    passes=[]
    with tesserocr.PyTessBaseAPI(path=str(ROOT/'tools/ocr-runtime/tessdata'),lang='deu+eng',oem=tesserocr.OEM.LSTM_ONLY) as api:
        for panel,(x0,x1) in enumerate(panels):
            crop=picture.crop((x0,0,x1,picture.height))
            modes=[tesserocr.PSM.AUTO] if task['category']!='brakes' else [tesserocr.PSM.SPARSE_TEXT]
            for mode in modes:
                api.SetPageSegMode(mode);api.SetImage(crop);api.SetSourceResolution(300);api.Recognize()
                text=api.GetUTF8Text();it=api.GetIterator();lines=[];word=None;line=None
                if it:
                    while True:
                        if not it.Empty(tesserocr.RIL.SYMBOL):
                            if it.IsAtBeginningOf(tesserocr.RIL.TEXTLINE):
                                box=it.BoundingBox(tesserocr.RIL.TEXTLINE);line=dict(raw=it.GetUTF8Text(tesserocr.RIL.TEXTLINE),bbox=[(box[0]+x0)/scale,box[1]/scale,(box[2]+x0)/scale,box[3]/scale],words=[]);lines.append(line)
                            if it.IsAtBeginningOf(tesserocr.RIL.WORD) or word is None:
                                box=it.BoundingBox(tesserocr.RIL.WORD);word=dict(raw=it.GetUTF8Text(tesserocr.RIL.WORD),confidence=it.Confidence(tesserocr.RIL.WORD),bbox=[(box[0]+x0)/scale,box[1]/scale,(box[2]+x0)/scale,box[3]/scale],symbols=[])
                                if line is None:line=dict(raw='',bbox=word['bbox'],words=[]);lines.append(line)
                                line['words'].append(word)
                            box=it.BoundingBox(tesserocr.RIL.SYMBOL)
                            word['symbols'].append(dict(raw=it.GetUTF8Text(tesserocr.RIL.SYMBOL),confidence=it.Confidence(tesserocr.RIL.SYMBOL),bbox=[(box[0]+x0)/scale,box[1]/scale,(box[2]+x0)/scale,box[3]/scale]))
                        if not it.Next(tesserocr.RIL.SYMBOL):break
                passes.append(dict(panel=panel,psm=mode,text=text,lines=lines,mean_confidence=api.MeanTextConf()))
    data=dict(document=task['document'],page=task['page'],version=VERSION,image_sha256=task['image_sha256'],engine=tesserocr.tesseract_version().splitlines()[0],languages='deu+eng',passes=passes,verification='independent_ocr_not_ground_truth')
    out.write_text(json.dumps(data,ensure_ascii=False),encoding='utf-8');return data


def run(dbpath,workers=2):
    out=dbpath.parent/'review-deep';out.mkdir(exist_ok=True);raw=out/'tesseract';raw.mkdir(exist_ok=True)
    with closing(connect(dbpath)) as db:
        db.executescript(SCHEMA)
        tasks=[dict(document=r['document'],page=r['page'],width=r['width'],category=r['category'],image_sha256=r['image_sha256'],split=bool(json.loads(r['detail'])['two_page_scan']),image=str(dbpath.parent/'ocr'/f"{r['document'][:12]}-{r['page']}.png"),out=str(raw/f"{r['document'][:12]}-{r['page']}.json")) for r in db.execute('SELECT o.*,p.width,s.category,l.detail FROM category_ocr_page o JOIN page p ON p.document=o.document AND p.number=o.page JOIN category_source s ON s.document=o.document JOIN category_ocr_layout l ON l.document=o.document AND l.page=o.page')]
        done=0
        with ProcessPoolExecutor(max_workers=workers) as pool:
            pending=[pool.submit(recognize,t) for t in tasks]
            for future in as_completed(pending):
                data=future.result()
                with db:db.execute('INSERT OR REPLACE INTO category_ocr_second VALUES(?,?,?,?,?)',(data['document'],data['page'],VERSION,json.dumps(data,ensure_ascii=False),'unreviewed_independent_observation'))
                done+=1;print(json.dumps(dict(done=done,total=len(tasks),page=data['page'],document=data['document'][:12],words=sum(len(l['words']) for p in data['passes'] for l in p['lines']))),flush=True)
        print(json.dumps(dict(processed=done,external_model_calls=0)))


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--db',type=Path,default=ROOT/'audit/multicategory/extraction.sqlite');p.add_argument('--workers',type=int,choices=[1,2],default=2);a=p.parse_args();run(a.db.resolve(),a.workers)
