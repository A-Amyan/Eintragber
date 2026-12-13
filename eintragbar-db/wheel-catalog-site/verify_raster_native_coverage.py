"""Record the reverse check, from every native line to raster word geometry."""
from collections import defaultdict
from contextlib import closing
import json
import sqlite3
import zlib

import catalog
from build_comprehensive_inventory import DB,REPORT
from finish_information_audit import CID_DOC,decode
from reconcile_information import j

SCHEMA="""
CREATE TABLE raster_native_line_coverage(
 item INTEGER PRIMARY KEY REFERENCES inventory_item,significant_glyphs INTEGER NOT NULL,
 glyphs_under_ocr_words INTEGER NOT NULL,state TEXT NOT NULL,reason TEXT NOT NULL);
"""


def coverage(src,out):
    for doc,page in out.execute('SELECT document,page FROM raster_page'):
        index=defaultdict(list)
        for w, in out.execute('SELECT bbox FROM raster_word WHERE document=? AND page=?',(doc,page)):
            x,y,u,v=json.loads(w)
            for n in range(int((y-1)//8),int((v+1)//8)+1):
                index[n].append((x,y,u,v))
        p=src.execute('SELECT objects FROM page WHERE document=? AND number=?',(doc,page)).fetchone()[0]
        chars=json.loads(zlib.decompress(p))['chars']
        body=set()
        seen=set()
        for g in chars:
            text=decode(g['text']) if doc==CID_DOC else g['text']
            if not text.strip():
                continue
            body.add(g['seq'])
            a,b,u,v=g['bbox']
            x,y=(a+u)/2,(b+v)/2
            if any(k-.8<=x<=m+.8 and l-1<=y<=n+1 for k,l,m,n in index[int(y//8)]):
                seen.add(g['seq'])
        rows=out.execute("""SELECT id,source_key FROM inventory_item WHERE document=? AND page=? AND kind='native_line'""",(doc,page)).fetchall()
        for item,key in rows:
            m=src.execute('SELECT members FROM block WHERE id=?',(key,)).fetchone()[0]
            members=set(json.loads(zlib.decompress(m)))
            significant=len(members & body)
            covered=len(members & seen)
            if not significant:
                state,why='spacing','Only native spacing characters occur in this line.'
            elif not covered:
                state,why='native_only','No recognized OCR word covers the native glyph centers. The native line and its original coordinates remain recorded.'
            elif covered<significant:
                state,why='partial_geometry','Part of the native line falls outside recognized raster words. This does not invalidate the native text.'
            else:
                state,why='all_glyph_centers_in_raster_words','Every significant native glyph center lies in a recognized word region. This is geometric coverage, not letter agreement.'
            out.execute('INSERT INTO raster_native_line_coverage VALUES(?,?,?,?,?)',(item,significant,covered,state,why))


def main():
    with closing(catalog.connect()) as src,closing(sqlite3.connect(DB)) as out:
        out.execute('PRAGMA foreign_keys=ON')
        out.executescript(SCHEMA)
        with out:
            coverage(src,out)
            assert out.execute("SELECT count(*) FROM raster_native_line_coverage").fetchone()[0]==24585
            assert not out.execute('PRAGMA foreign_key_check').fetchall()
            assert out.execute('PRAGMA integrity_check').fetchone()[0]=='ok'
        report=json.loads(REPORT.read_text(encoding='utf-8'))
        report['native_to_raster_geometry']=dict(out.execute('SELECT state,count(*) FROM raster_native_line_coverage GROUP BY state'))
        report['native_nonspace_glyphs_and_raster_covered']=list(out.execute(
            'SELECT sum(significant_glyphs),sum(glyphs_under_ocr_words) FROM raster_native_line_coverage').fetchone())
        REPORT.write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
        print(j(report['native_to_raster_geometry']))


if __name__=='__main__':
    main()

