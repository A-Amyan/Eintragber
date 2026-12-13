"""Reconcile source-anchored OCR words without assuming agreement or applicability."""
from collections import defaultdict
from contextlib import closing
from hashlib import sha256
from io import BytesIO
import json
import math
import re
import sqlite3
import unicodedata
import zlib

from PIL import Image

import catalog
from finish_information_audit import CID_DOC,decode
from reconcile_information import j
from verify_workshop_final_review import DB,REPORT

SCHEMA="""
CREATE TABLE ocr_disagreement_followup(
 document TEXT,page INTEGER,ordinal INTEGER,state TEXT NOT NULL,
 confirmed_literal TEXT,reason TEXT NOT NULL,native_lines TEXT NOT NULL,evidence_bbox TEXT NOT NULL,
 image_sha256 TEXT NOT NULL,crop_sha256 TEXT,visual_representative TEXT,
 PRIMARY KEY(document,page,ordinal),FOREIGN KEY(document,page,ordinal) REFERENCES raster_word);
CREATE VIEW ocr_disagreement_followup_with_source AS
 SELECT a.*,d.filename,w.raw AS ocr_literal,w.native_literal AS prior_native_literal,w.bbox AS ocr_bbox,w.confidence
 FROM ocr_disagreement_followup a JOIN raster_word w USING(document,page,ordinal)
 JOIN inventory_document d USING(document);
"""
SAMPLES={
 ('Ww','W'):('W','A single printed speed symbol W appears in the cell.'),
 ('Vv','V'):('V','A single printed speed symbol V appears in the cell.'),
 ('Registriernummer','RegistriernummerKBA-P'):('Registriernummer','The adjacent registration prefix is a separate printed token.'),
 ('|Betriebserlaubnis','Betriebserlaubnis'):('Betriebserlaubnis','The vertical bar is the grid rule.'),
 ('271','27I'):('27I','The last glyph is the letter I in the printed condition code.'),
 ('221;','22I;'):('22I;','The last code glyph is the letter I, followed by the printed semicolon.'),
 ('67.1','67,1'):('67,1','The printed decimal separator is a comma.'),
 ('Freigangigkeit','Freigängigkeit'):('Freigängigkeit','The source word has an umlaut.'),
 ('©','Ø'):('Ø','The printed symbol is the diameter sign.'),
 ('2251|','2251'):('2251','The vertical bar is a neighboring grid rule.'),
 ('won','von'):('von','The printed word is von.'),
 ('X=','x='):('x =','The drawing or table uses lowercase x for this coordinate.'),
}
CONFUSIONS={
 ('Ww','W'),('Vv','V'),('won','von'),('©','Ø'),
}
NUM=re.compile(r'^[+-]?\d+(?:[.,]\d+)?$')
CODE=re.compile(r'^[A-Z0-9]{3}[,;.)]?$')


def norm(t):
    return ''.join(unicodedata.normalize('NFKC',t).split()).replace('−','-').replace('–','-')


def no_marks(t):
    return ''.join(c for c in unicodedata.normalize('NFD',t) if not unicodedata.combining(c))


def bounds(g):
    return [min(x[1][0] for x in g),min(x[1][1] for x in g),max(x[1][2] for x in g),max(x[1][3] for x in g)]


def overlap(a,b):
    return max(0,min(a[2],b[2])-max(a[0],b[0]))*max(0,min(a[3],b[3])-max(a[1],b[1]))


def area(b):
    return max(0,b[2]-b[0])*max(0,b[3]-b[1])


def image_crop(im,w,h,box):
    x,y,u,v=box
    review=[max(0,x-8),max(0,y-4),min(w,u+8),min(h,v+4)]
    crop=im.crop((int(review[0]*im.width/w),int(review[1]*im.height/h),
                  int(review[2]*im.width/w),int(review[3]*im.height/h)))
    return sha256(str(crop.size).encode()+crop.tobytes()).hexdigest(),review


def native_page(src,doc,page):
    r=src.execute('SELECT objects,width,height FROM page WHERE document=? AND number=?',(doc,page)).fetchone()
    chars=json.loads(zlib.decompress(r['objects']))['chars']
    glyphs={g['seq']:g for g in chars}
    line_index=defaultdict(list)
    token_index=defaultdict(list)
    for seq,packed in src.execute("""SELECT seq,members FROM block WHERE document=? AND page=? AND kind NOT LIKE 'ocr_%'""",(doc,page)):
        m=json.loads(zlib.decompress(packed))
        group=[]
        prev=None
        for g in sorted((glyphs[n] for n in m),key=lambda g:(g['bbox'][0],g['seq'])):
            b=g['bbox']
            txt=decode(g['text']) if doc==CID_DOC else g['text']
            if not txt.strip() or prev is not None and b[0]-prev>1.6:
                if group:
                    tok=''.join(g[0] for g in group)
                    token_index[norm(tok)].append((seq,tok,bounds(group)))
                    group=[]
            if txt.strip():
                group.append((txt,b,seq))
                line_index[int((b[1]+b[3])/2//8)].append((txt,b,seq))
            prev=b[2]
        if group:
            tok=''.join(g[0] for g in group)
            token_index[norm(tok)].append((seq,tok,bounds(group)))
    return line_index,token_index,r['width'],r['height']


def grid_mark(box,refs):
    x,y,u,v=box
    for q in refs:
        a,b,c,d=q
        if c-a<=2.1 and d-b>=5 and b<v+1 and d>y-1 and (abs(a-x)<=4 or abs(a-u)<=4):
            return True
    return False


def review(src,out):
    words=out.execute("""SELECT * FROM raster_review_open WHERE assessment='native_readers_disagree'
                           ORDER BY document,page,ordinal""").fetchall()
    assert len(words)==10808
    rep={}
    for w in words:
        pair=w['raw'],w['native_literal']
        if pair in SAMPLES:
            rep.setdefault(pair,w)
    assert len(rep)==len(SAMPLES)
    pixels={}
    for pair,r in rep.items():
        png,width,height=src.execute("""SELECT png,width,height FROM page_image i JOIN page p
                    ON p.document=i.document AND p.number=i.page WHERE i.document=? AND i.page=?""",(r['document'],r['page'])).fetchone()
        im=Image.open(BytesIO(png)).convert('L')
        digest,review_box=image_crop(im,width,height,json.loads(r['bbox']))
        pixels[pair]=(digest,[r['document'],r['page'],r['ordinal']])
    code_docs={(r[0],r[1]) for r in out.execute("SELECT DISTINCT row_document,code FROM full_application_condition")}
    current=None
    for w in words:
        k=w['document'],w['page']
        if current!=k:
            index,tokens,width,height=native_page(src,*k)
            rects=[json.loads(x[0]) for x in out.execute("""SELECT bbox FROM inventory_item WHERE document=? AND page=?
                    AND kind IN ('visual_rect','visual_line')""",k)]
            pic=None
            current=k
        raw,native=w['raw'],w['native_literal']
        pair=raw,native
        box=json.loads(w['bbox'])
        x,y,u,v=box
        a,b=norm(raw),norm(native)
        groups=defaultdict(list)
        for level in range(int((y-1)//8),int((v+1)//8)+1):
            for text,p,seq in index.get(level,[]):
                cx,cy=(p[0]+p[2])/2,(p[1]+p[3])/2
                if x-.8<=cx<=u+.8 and y-1<=cy<=v+1:
                    groups[seq].append((text,p,seq))
        main=None
        if len(groups)==1:
            seq,g=next(iter(groups.items()))
            g=sorted(g,key=lambda z:z[1][0])
            literal=''.join(z[0] for z in g)
            bb=bounds(g)
            if norm(literal)==b and area(bb)>0 and overlap(box,bb)/area(bb)>=.55:
                main=(seq,literal,bb)
        state='open'
        val=None
        why='The raster spelling differs and no unique word-level reconciliation is proven. Preserve both readings.'
        lines=json.loads(w['native_lines'])
        evidence_box=box
        digest=representative=None
        if pair in pixels:
            if pic is None:
                png=src.execute('SELECT png FROM page_image WHERE document=? AND page=?',k).fetchone()[0]
                assert sha256(png).hexdigest()==w['image_sha256']
                pic=Image.open(BytesIO(png)).convert('L')
            h,bb=image_crop(pic,width,height,box)
            ph,represent=pixels[pair]
            if h==ph:
                digest,representative=h,j(represent)
                state='visually_confirmed'
                val,why=SAMPLES[pair]
                evidence_box=bb
        if state=='open':
            hit=[q for q in tokens.get(a,[]) if overlap(q[2],box)/max(area(q[2]),.1)>=.72
                 and overlap(q[2],box)/max(area(box),.1)>=.44]
            if len(hit)==1:
                lines=[hit[0][0]]
                val=hit[0][1]
                evidence_box=hit[0][2]
                state='native_exact_token'
                why='One complete native token matches the OCR word exactly at the same position. The former word window grouped neighboring glyphs.'
            elif main:
                seq,actual,bb=main
                lines=[seq]
                evidence_box=bb
                if a==b:
                    state,why='source_spelling_supported','Only spacing, a typographic dash, or Unicode character composition differs. The original glyph spelling is retained.'
                elif a.casefold()==b.casefold():
                    state,why='source_spelling_supported','The positions agree. The native glyphs supply the printed letter case.'
                elif len(b)>=3 and no_marks(a.casefold())==no_marks(b.casefold()):
                    state,why='source_spelling_supported','The aligned native glyphs preserve diacritics omitted by OCR.'
                elif NUM.fullmatch(a) and NUM.fullmatch(b) and a.replace(',','.')==b.replace(',','.'):
                    state,why='source_spelling_supported','The aligned native glyphs preserve the printed decimal separator. The digit sequence agrees.'
                elif a.strip('|[]')==b and a!=b and b and grid_mark(box,rects):
                    state,why='source_grid_boundary_supported','Removing OCR boundary strokes gives the aligned native spelling. A printed grid rule meets the word boundary.'
                elif pair in CONFUSIONS:
                    state,why='source_spelling_supported','The aligned native spelling matches a confusion verified on a representative source crop. This occurrence is supported by glyph geometry.'
                elif CODE.fullmatch(b) and CODE.fullmatch(a) and (k[0],b.rstrip(';.,)')) in code_docs and (
                      a==b.replace('I','1') or a==b.replace('O','0')):
                    state,why='source_condition_code_supported','The aligned source glyphs and same-document condition reference identify the printed code. OCR substituted a digit for a letter.'
                if state!='open':
                    val=actual
        if state=='open':
            if re.search(r'\d|[<>≤≥]',raw+native):
                why='A numeral, symbol, or condition token differs. The saved crop and glyph references require visual confirmation before this difference can be used.'
            elif not main:
                why='The OCR window cannot be attributed to one exact native word. It may cover adjacent words, a grid boundary, or part of a line.'
        out.execute('INSERT INTO ocr_disagreement_followup VALUES(?,?,?,?,?,?,?,?,?,?,?)',
                    (*k,w['ordinal'],state,val,why,j(lines),j(evidence_box),w['image_sha256'],digest,representative))


def main():
    with closing(catalog.connect()) as src,closing(sqlite3.connect(DB)) as out:
        out.row_factory=sqlite3.Row
        out.execute('PRAGMA foreign_keys=ON')
        out.executescript(SCHEMA)
        with out:
            review(src,out)
            assert out.execute('SELECT count(*) FROM ocr_disagreement_followup').fetchone()[0]==10808
            assert not out.execute('PRAGMA foreign_key_check').fetchall()
            assert out.execute('PRAGMA integrity_check').fetchone()[0]=='ok'
        report=json.loads(REPORT.read_text(encoding='utf-8'))
        report['ocr']=dict(out.execute('SELECT state,count(*) FROM ocr_disagreement_followup GROUP BY state'))
        report['ocr_open_reasons']=dict(out.execute("SELECT reason,count(*) FROM ocr_disagreement_followup WHERE state='open' GROUP BY reason"))
        REPORT.write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
        print(j(report['ocr']))


if __name__=='__main__':
    main()


