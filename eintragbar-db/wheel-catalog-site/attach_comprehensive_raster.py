"""Attach independent raster observations and preserve a reason for each unmatched region."""
from collections import defaultdict
from contextlib import closing
from io import BytesIO
import json
import math
import re
import sqlite3
import zlib

from PIL import Image
import catalog
from build_comprehensive_inventory import DB,REPORT
from finish_information_audit import CID_DOC,decode
from reconcile_information import j
from verify_full_raster import STAGE,norm

SCHEMA="""
CREATE TABLE raster_page(
 document TEXT,page INTEGER,image_sha256 TEXT NOT NULL,engine TEXT NOT NULL,
 state TEXT NOT NULL,reason TEXT NOT NULL,width_px INTEGER,height_px INTEGER,
 words INTEGER NOT NULL,PRIMARY KEY(document,page),FOREIGN KEY(document,page) REFERENCES full_page_check);
CREATE TABLE raster_word(
 document TEXT,page INTEGER,ordinal INTEGER,block_index INTEGER,line_index INTEGER,
 bbox TEXT NOT NULL,raw TEXT NOT NULL,confidence REAL NOT NULL,native_literal TEXT NOT NULL,native_lines TEXT NOT NULL,
 state TEXT NOT NULL,PRIMARY KEY(document,page,ordinal),FOREIGN KEY(document,page) REFERENCES raster_page);
CREATE INDEX full_raster_state ON raster_word(state);
CREATE TABLE raster_region_assessment(
 document TEXT,page INTEGER,ordinal INTEGER,state TEXT NOT NULL,reason TEXT NOT NULL,
 source_item INTEGER REFERENCES inventory_item,priority TEXT NOT NULL,
 PRIMARY KEY(document,page,ordinal),FOREIGN KEY(document,page,ordinal) REFERENCES raster_word);
CREATE TABLE raster_visual_confirmation(
 document TEXT,page INTEGER,ordinal INTEGER,observed_literal TEXT NOT NULL,image_sha256 TEXT NOT NULL,
 reason TEXT NOT NULL,PRIMARY KEY(document,page,ordinal),FOREIGN KEY(document,page,ordinal) REFERENCES raster_word);
CREATE VIEW raster_review_open AS
 SELECT w.*,a.state AS assessment,a.priority,a.reason,a.source_item,p.image_sha256,d.filename
 FROM raster_word w JOIN raster_region_assessment a USING(document,page,ordinal)
 JOIN raster_page p USING(document,page) JOIN inventory_document d USING(document)
 WHERE a.state IN ('image_only_candidate','native_readers_disagree','possible_layout_mark','reviewed_image_region')
   AND NOT EXISTS(SELECT 1 FROM raster_visual_confirmation v WHERE v.document=w.document AND v.page=w.page AND v.ordinal=w.ordinal);
"""


def overlap(a,b):
    return max(0,min(a[2],b[2])-max(a[0],b[0]))*max(0,min(a[3],b[3])-max(a[1],b[1]))


def area(b):
    return max(0,b[2]-b[0])*max(0,b[3]-b[1])


def fold(x):
    return re.sub(r'[^0-9a-zäöüß]','',x.casefold())


def assess(src,out):
    for doc,page in out.execute('SELECT document,page FROM raster_page'):
        rows=out.execute("""SELECT i.id,i.kind,i.bbox,l.literal AS logo,b.value AS drawing,i.literal AS source_literal
                  FROM inventory_item i LEFT JOIN full_logo_literal l ON l.item=i.id
                  LEFT JOIN full_illustration_binding b ON b.item=i.id
                  WHERE i.document=? AND i.page=? AND i.kind IN ('visual_image','ocr_line','drawing_reading')""",(doc,page)).fetchall()
        evidence=[(r,json.loads(r['bbox'])) for r in rows]
        words=out.execute("""SELECT * FROM raster_word WHERE document=? AND page=? AND state<>'native_geometry_agrees'""",(doc,page)).fetchall()
        glyphs=[]
        if words:
            stored=src.execute('SELECT objects FROM page WHERE document=? AND number=?',(doc,page)).fetchone()[0]
            for g in json.loads(zlib.decompress(stored))['chars']:
                literal=decode(g['text']) if doc==CID_DOC else g['text']
                if literal.strip():
                    glyphs.append((g['bbox'],literal))
        for w in words:
            b=json.loads(w['bbox'])
            raw=w['raw']
            native=w['native_literal']
            ref=None
            priority='ordinary'
            if any(c.isdecimal() for c in raw+native) or re.search(r'[<>≤≥]|\b(?:nicht|nur|ohne)\b',raw+' '+native,re.I):
                priority='numeric_or_scope_sensitive'
            if w['state']=='no_native_glyph_in_region':
                hits=[r for r,bb in evidence if area(b)>0 and overlap(bb,b)/area(b)>=.80]
                supported=[r for r in hits if r['logo'] and fold(raw) and fold(raw) in fold(r['logo'])]
                if supported:
                    ref=supported[0]['id']
                    state='existing_visual_literal'
                    why='The region overlaps a visually transcribed image and the recognized token occurs within that literal. Scope is the image wording.'
                elif hits:
                    ref=hits[0]['id']
                    state='reviewed_image_region'
                    why='The observation lies within an inventoried visual or OCR region. Its exact OCR wording is not confirmed by overlap alone.'
                elif re.fullmatch(r'[\s|:;.,+*_\-—–=~<>()[\]{}]+',raw):
                    state='possible_layout_mark'
                    why='OCR detected punctuation or a stroke without native text. Its role remains a visual candidate.'
                else:
                    state='image_only_candidate'
                    why='The OCR observation has no matching native character at these coordinates. The raster reading needs source confirmation.'
            else:
                x,y,u,v=b
                # Restrict to the original vertical reading band. Expand the horizontal crop
                # only enough to cover nearby characters clipped by a word boundary.
                bounded=[(p,t) for p,t in glyphs if y-.8<=(p[1]+p[3])/2<=v+.8
                         and x-3<=(p[0]+p[2])/2<=u+3]
                bounded.sort(key=lambda q:q[0][0])
                near=''.join(t for p,t in bounded)
                t=norm(raw)
                if len(t)>=2 and norm(near)==t and native and norm(native) in t:
                    state='native_crop_edge_agrees'
                    why='The exact OCR spelling is reproduced by native characters after extending only the horizontal word boundary by three PDF units.'
                else:
                    state='native_readers_disagree'
                    why='The exact native and raster spellings differ in this region. Both observations and the native source line numbers are retained.'
            out.execute('INSERT INTO raster_region_assessment VALUES(?,?,?,?,?,?,?)',
                        (doc,page,w['ordinal'],state,why,ref,priority))


def main():
    with closing(catalog.connect()) as src,closing(sqlite3.connect(DB)) as out,closing(sqlite3.connect(STAGE.as_uri()+'?mode=ro',uri=True)) as check:
        assert check.execute('SELECT count(*) FROM raster_page').fetchone()[0]==422
        out.row_factory=sqlite3.Row
        out.execute('PRAGMA foreign_keys=ON')
        out.executescript(SCHEMA)
        with out:
            out.executemany('INSERT INTO raster_page VALUES(?,?,?,?,?,?,?,?,?)',check.execute('SELECT * FROM raster_page'))
            out.executemany('INSERT INTO raster_word VALUES(?,?,?,?,?,?,?,?,?,?,?)',check.execute('SELECT * FROM raster_word'))
            assert out.execute("""SELECT count(*) FROM raster_page r JOIN full_page_check p USING(document,page)
                                  WHERE r.image_sha256<>p.image_sha256""").fetchone()[0]==0
            assert out.execute("SELECT sum(words) FROM raster_page").fetchone()[0]==out.execute("SELECT count(*) FROM raster_word").fetchone()[0]
            assess(src,out)
            assert out.execute("SELECT count(*) FROM raster_region_assessment").fetchone()[0]==out.execute(
                               "SELECT count(*) FROM raster_word WHERE state<>'native_geometry_agrees'").fetchone()[0]
            assert not out.execute('PRAGMA foreign_key_check').fetchall()
            assert out.execute('PRAGMA integrity_check').fetchone()[0]=='ok'
        report=json.loads(REPORT.read_text(encoding='utf-8'))
        report['raster_pages']=out.execute('SELECT count(*) FROM raster_page').fetchone()[0]
        report['raster_raw_states']=dict(out.execute('SELECT state,count(*) FROM raster_word GROUP BY state'))
        report['raster_assessments']=dict(out.execute('SELECT state,count(*) FROM raster_region_assessment GROUP BY state'))
        report['raster_open_priority']=dict(out.execute('SELECT priority,count(*) FROM raster_review_open GROUP BY priority'))
        REPORT.write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
        print(j(report))


if __name__=='__main__':
    main()

