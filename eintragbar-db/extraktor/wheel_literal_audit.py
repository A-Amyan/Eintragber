"""Exhaustive character comparison of two local OCR observations. Agreement is not truth."""
import argparse,hashlib,json,re
from pathlib import Path
from contextlib import closing
from collections import Counter
from difflib import SequenceMatcher
from .storage import connect,stable

ROOT=Path(__file__).resolve().parents[1]
VERSION='literal-comparison-v1'
SCHEMA='''CREATE TABLE IF NOT EXISTS category_literal_check(id TEXT PRIMARY KEY,document TEXT,page INTEGER,bbox TEXT,primary_text TEXT,secondary_text TEXT,character_edits TEXT,state TEXT,detail TEXT,version TEXT);'''


def compare(primary,secondary):
    edits=[dict(operation=tag,primary_range=[i,j],secondary_range=[a,b],primary=primary[i:j],secondary=secondary[a:b]) for tag,i,j,a,b in SequenceMatcher(None,primary,secondary,autojunk=False).get_opcodes() if tag!='equal']
    return edits


def run(dbpath):
    from PIL import Image
    out=dbpath.parent/'review-deep';out.mkdir(exist_ok=True)
    summary=Counter();critical=[]
    with closing(connect(dbpath)) as db:
        db.executescript(SCHEMA)
        pages=list(db.execute('SELECT o.*,p.width,s.source_id,s.category,x.payload AS secondary FROM category_ocr_page o JOIN page p ON p.document=o.document AND p.number=o.page JOIN category_source s ON s.document=o.document JOIN category_ocr_second x ON x.document=o.document AND x.page=o.page'))
        for page in pages:
            with Image.open(dbpath.parent/'ocr'/f"{page['document'][:12]}-{page['page']}.png") as picture:scale=picture.width/page['width']
            original=json.loads(page['payload']);second=json.loads(page['secondary'])
            symbols=[s for p in second['passes'] for l in p['lines'] for w in l['words'] for s in w['symbols']]
            with db:
                for li,line in enumerate(original['lines']):
                    for wi,word in enumerate(line['words']):
                        if not word['text'].strip():continue
                        box=[word['x']/scale,word['y']/scale,(word['x']+word['width'])/scale,(word['y']+word['height'])/scale]
                        margin=max(.8,(box[3]-box[1])*.12)
                        found=[(i,s) for i,s in enumerate(symbols) if box[0]-margin<=(s['bbox'][0]+s['bbox'][2])/2<=box[2]+margin and box[1]-margin<=(s['bbox'][1]+s['bbox'][3])/2<=box[3]+margin]
                        found.sort(key=lambda x:x[1]['bbox'][0])
                        text=''.join(s['raw'] or '' for i,s in found);edits=compare(word['text'],text)
                        state='two_engine_exact_agreement' if not edits else 'character_disagreement' if found else 'missing_in_secondary'
                        sensitive=bool(re.search(r'\d|[<>≤≥]|\b(?:nicht|nur|ohne|not|no|only)\b',word['text']+' '+text,re.I))
                        detail=dict(source_id=page['source_id'],primary_word=[li,wi],secondary_symbols=[s for i,s in found],sensitive=sensitive,image_sha256=page['image_sha256'],semantic_or_character_certification=False)
                        ident=stable(VERSION,page['document'],page['page'],li,wi,word['text'],text)
                        db.execute('INSERT OR REPLACE INTO category_literal_check VALUES(?,?,?,?,?,?,?,?,?,?)',(ident,page['document'],page['page'],json.dumps(box),word['text'],text,json.dumps(edits,ensure_ascii=False),state,json.dumps(detail,ensure_ascii=False),VERSION))
                        summary[state]+=1;summary['primary_characters_compared']+=len(word['text'])
                        if edits and sensitive:critical.append(dict(id=ident,source_id=page['source_id'],page=page['page'],bbox=box,primary=word['text'],secondary=text,kind=state))
                for pi,p in enumerate(second['passes']):
                    for li,l in enumerate(p['lines']):
                        for wi,w in enumerate(l['words']):
                            if not w['symbols']:continue
                            # Additional text is identified geometrically, not inferred.
                            centre=((w['bbox'][0]+w['bbox'][2])/2,(w['bbox'][1]+w['bbox'][3])/2)
                            overlap=any(ow['x']/scale-1<=centre[0]<=(ow['x']+ow['width'])/scale+1 and ow['y']/scale-1<=centre[1]<=(ow['y']+ow['height'])/scale+1 for ol in original['lines'] for ow in ol['words'])
                            if overlap:continue
                            ident=stable(VERSION,'secondary-only',page['document'],page['page'],pi,li,wi,w['raw'])
                            detail=dict(source_id=page['source_id'],secondary_word=[pi,li,wi],confidence=w['confidence'],image_sha256=page['image_sha256'],semantic_or_character_certification=False)
                            db.execute('INSERT OR REPLACE INTO category_literal_check VALUES(?,?,?,?,?,?,?,?,?,?)',(ident,page['document'],page['page'],json.dumps(w['bbox']),'',w['raw'],json.dumps(compare('',w['raw']),ensure_ascii=False),'new_in_secondary',json.dumps(detail),VERSION));summary['new_in_secondary']+=1
                summary['pages']+=1
        result=dict(version=VERSION,counts=dict(summary),complete_character_certification=False,independent_engines=['Windows.Media.Ocr','Tesseract 5.5.3'],new_external_model_calls=0)
        (out/'literal-comparison.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
        (out/'sensitive-disagreements.json').write_text(json.dumps(critical,ensure_ascii=False,indent=2),encoding='utf-8')
        print(json.dumps(result))


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--db',type=Path,default=ROOT/'audit/multicategory/extraction.sqlite');a=p.parse_args();run(a.db.resolve())
