"""Reconcile numeric reader differences, column roles and OCR against source geometry."""
from collections import Counter,defaultdict
from contextlib import closing
import json
import math
from pathlib import Path
import re
import sqlite3
import zlib

import pypdfium2 as pdfium

import catalog

BASE=Path(__file__).resolve().parent
SOURCE=BASE/'wheel-information-inventory.sqlite'
OUT=BASE/'wheel-information-audited.sqlite'
WORK=BASE/'wheel-information-audited.building.sqlite'
REPORT=BASE/'information-audit-followup.json'
NUM=re.compile(r'(?<!\w)[+-]?\d+(?:[.,]\d+)?')
RANGE=re.compile(r'(?<=\d)[ \t]*[-–][ \t]*(?=\d)')
COLUMN=[
 ('vehicle_trade_name',r'handelsbezeichn|verkaufsbezeichn'),
 ('vehicle_type',r'fahrzeugtyp'),
 ('type_approval',r'betriebserlaubnis|eg.genehmigung|abe/ewg'),
 ('power',r'^kw\b|motorleistung'),
 ('tire_conditions',r'auflagen zu reifen|reifenbezogene auflagen'),
 ('tire',r'^reifen\b|zulässige reifengrößen'),
 ('torque',r'anzugsmoment'),
 ('fastener',r'befestigungsmittel|befestigungsteile'),
 ('fastener_shank',r'schaftlänge'),
 ('fastener_seat',r'^bund$'),
 ('wheel_variant',r'^ausführung$'),
 ('wheel_marking',r'kennzeichnung|ausführungsbezeichnung'),
 ('wheel_pcd_bore',r'lochzahl.*lochkreis.*mittenloch'),
 ('wheel_pcd',r'lochkreis|lochzahl'),
 ('wheel_bore',r'mittenloch|nabenbohrung'),
 ('centring_ring',r'zentrierring'),
 ('wheel_size',r'radgröße'),
 ('offset',r'einpresstiefe|einpreßtiefe'),
 ('wheel_load',r'radlast'),
 ('rolling_circumference',r'abrollumf'),
 ('condition',r'^auflagen|^hinweise'),
 ('inspection_axle',r'^achse$'),
 ('rework_range',r'von \[mm\] bis \[mm\]'),
 ('rework_widening',r'aufweiten'),
]
SCHEMA="""
CREATE TABLE numeric_page_resolution(document TEXT,page INTEGER,state TEXT,reason TEXT,
 original_differences TEXT,remaining_differences TEXT,margin_evidence TEXT,
 PRIMARY KEY(document,page),FOREIGN KEY(document,page) REFERENCES inventory_page);
CREATE TABLE field_binding(item INTEGER REFERENCES inventory_item,role TEXT,literal TEXT,header_item INTEGER REFERENCES inventory_item,
 method TEXT, scope TEXT,PRIMARY KEY(item,role,header_item));
CREATE TABLE ocr_geometry_review(item INTEGER PRIMARY KEY REFERENCES inventory_item,document TEXT,page INTEGER,
 literal TEXT,native_lines TEXT,matched_bbox TEXT,state TEXT,reason TEXT,
 FOREIGN KEY(document,page) REFERENCES inventory_page);
"""


def j(v):
    return json.dumps(v,ensure_ascii=False,separators=(',',':'))


def canonical(text):
    return Counter(NUM.findall(RANGE.sub(' ~ ',text)))


def margin_glyphs(src,doc,page,w):
    mapping={}
    for r in src.execute("SELECT seq,members FROM block WHERE document=? AND page=? AND kind NOT LIKE 'ocr_%'",(doc,page)):
        for n in json.loads(zlib.decompress(r['members'])):
            mapping[n]=r['seq']
    raw=src.execute('SELECT objects FROM page WHERE document=? AND number=?',(doc,page)).fetchone()[0]
    chars=json.loads(zlib.decompress(raw))['chars']
    margin=[c for c in chars if (c['bbox'][2]<27 or c['bbox'][0]>w-27) and c['text'].strip()]
    return [dict(line=mapping[c['seq']],value=c['text'],bbox=c['bbox'],glyph=c['seq']) for c in margin]


def reconcile(src,out):
    docs=out.execute("""SELECT DISTINCT document FROM inventory_page_numeric_review ORDER BY document""").fetchall()
    for doc, in docs:
        pdf_bytes=src.execute('SELECT pdf FROM source_pdf WHERE document=?',(doc,)).fetchone()[0]
        with pdfium.PdfDocument(pdf_bytes) as pdf:
            pages=out.execute("""SELECT DISTINCT p.* FROM inventory_page p JOIN inventory_page_numeric_review q USING(document,page)
                WHERE p.document=? ORDER BY p.page""",(doc,)).fetchall()
            for r in pages:
                page,w,h=r['page'],r['width'],r['height']
                stored=src.execute('SELECT layout FROM page WHERE document=? AND number=?',(doc,page)).fetchone()[0]
                native=canonical(stored)
                full=canonical(r['pdfium_text'])
                margin=[]
                if full==native:
                    rest={'native_only':{},'pdfium_only':{}}
                    state='same_numeric_multiset_after_range_separator_normalization'
                    reason='Numeric multisets agree after normalizing hyphen placement between digits. This comparison does not certify individual application values.'
                else:
                    with closing(pdf[page-1]) as pp:
                        with closing(pp.get_textpage()) as tt:
                            body=canonical(tt.get_text_bounded(left=27,right=w-27))
                    margin=margin_glyphs(src,doc,page,w)
                    rest={'native_only':dict(native-body),'pdfium_only':dict(body-native)}
                    if body==native and margin:
                        state='body_numeric_multiset_agrees_margin_glyphs_present'
                        reason='Body counts agree after cropping 27 PDF units from both sides and normalizing range separators. Margin glyphs are separately cited; this does not certify each occurrence.'
                    else:
                        state='body_comparison_requires_visual_review'
                        reason='A count difference survives the independent body read or the margin explanation lacks glyph evidence. No value is selected from the count comparison.'
                out.execute('INSERT INTO numeric_page_resolution VALUES(?,?,?,?,?,?,?)',
                    (doc,page,state,reason,r['pdfium_numeric_delta'],j(rest),j(margin)))


def header_role(s):
    raw=re.sub(r'[-‐]\s*\n','',s or '')
    flat=' '.join(raw.casefold().split())
    if 'handelsbezeichnung' in flat and ('fahrzeug-typ' in flat or 'abe/ewg' in flat):
        return 'combined_vehicle_identity'
    return next((role for role,p in COLUMN if re.search(p,flat)),None)


def fields(src,out):
    for t in out.execute('SELECT * FROM inventory_table'):
        headings=json.loads(t['heading_cells'])
        roles={h['column']:(header_role(h['literal']),h['source_cell']) for h in headings}
        if sum(bool(x[0]) for x in roles.values())<2:
            continue
        for r in src.execute("""SELECT DISTINCT s.col_index,s.owner_cell_id FROM table_slot_verification s
             WHERE s.table_id=? AND s.row_index>0 AND s.owner_cell_id IS NOT NULL""",(t['table_id'],)):
            role,head=roles.get(r['col_index'],(None,None))
            if not role or not head or head==r['owner_cell_id']:
                continue
            item=out.execute("SELECT id,literal,status,lines FROM inventory_item WHERE kind='table_cell' AND source_key=?",(r['owner_cell_id'],)).fetchone()
            source=out.execute("SELECT id FROM inventory_item WHERE kind='table_cell' AND source_key=?",(head,)).fetchone()
            if not item or not source or not item['literal'] or not item['literal'].strip():
                continue
            # Refuse a value cell that occupies multiple columns with different labeled roles.
            colset={x[0] for x in src.execute("""SELECT DISTINCT col_index FROM table_slot_verification
                       WHERE table_id=? AND owner_cell_id=?""",(t['table_id'],r['owner_cell_id']))}
            distinct={roles.get(c,(None,None))[0] for c in colset} - {None}
            if len(distinct)!=1:
                continue
            out.execute('INSERT OR IGNORE INTO field_binding VALUES(?,?,?,?,?,?)',
                (item['id'],role,item['literal'],source[0],'explicit_table_column_heading','column_role_only_vehicle_scope_separate'))
            out.execute("""UPDATE inventory_item SET status='field_role_bound',reason=
                 'Literal cell bound to the identified header; vehicle scope still depends on the physical row and any stated conditions.'
                 WHERE id=? AND status='semantic_review_required'""",(item['id'],))


def ocr(src,out):
    cache={}
    for r in out.execute("""SELECT * FROM inventory_item WHERE kind='ocr_comparison'
           AND status='readings_not_certified' ORDER BY document,page"""):
        k=r['document'],r['page']
        if k not in cache:
            raw=src.execute('SELECT objects FROM page WHERE document=? AND number=?',k).fetchone()[0]
            glyphs=json.loads(zlib.decompress(raw))['chars']
            members={}
            for line,packed in src.execute("SELECT seq,members FROM block WHERE document=? AND page=? AND kind NOT LIKE 'ocr_%'",k):
                members.update({i:line for i in json.loads(zlib.decompress(packed))})
            cache[k]=(glyphs,members)
        glyphs,members=cache[k]
        v=json.loads(r['value'])
        x,y,u,w=json.loads(r['bbox'])
        selected=[c for c in glyphs if c['text'].strip() and x-.5<=(c['bbox'][0]+c['bbox'][2])/2<=u+.5
                    and y-.5<=(c['bbox'][1]+c['bbox'][3])/2<=w+.5]
        found=sorted({members[c['seq']] for c in selected})
        chosen=''.join(c['text'] for c in sorted(selected,key=lambda c:c['bbox'][0]))
        expected=''.join(v['primary'].split())
        if expected and len(found)==1 and chosen==expected:
            box=[min(c['bbox'][0] for c in selected),min(c['bbox'][1] for c in selected),
                 max(c['bbox'][2] for c in selected),max(c['bbox'][3] for c in selected)]
            state,why='native_glyph_corroboration','Both OCR readings agree and the same literal is present in native glyphs inside the cited region.'
        else:
            box=None
            state,why='visual_read_still_required','No exact one-line native-glyph corroboration; engine agreement has not been accepted as visual confirmation.'
        out.execute('INSERT INTO ocr_geometry_review VALUES(?,?,?,?,?,?,?,?)',(
                    r['id'],*k,chosen,j(found),j(box),state,why))
        if box:
            out.execute("UPDATE inventory_item SET status='native_reading_supported',reason=?,literal=? WHERE id=?",(why,chosen,r['id']))


def main():
    if WORK.exists():
        raise SystemExit('Unfinished audit exists')
    with closing(catalog.connect()) as src,closing(sqlite3.connect(SOURCE.as_uri()+'?mode=ro',uri=True)) as old,closing(sqlite3.connect(WORK)) as out:
        old.backup(out)
        out.row_factory=sqlite3.Row
        out.execute('PRAGMA foreign_keys=ON')
        out.executescript(SCHEMA)
        with out:
            reconcile(src,out)
            fields(src,out)
            ocr(src,out)
        assert out.execute('SELECT count(*) FROM numeric_page_resolution').fetchone()[0]==315
        assert out.execute('SELECT count(*) FROM ocr_geometry_review').fetchone()[0]==914
        assert not out.execute('PRAGMA foreign_key_check').fetchall()
        assert out.execute('PRAGMA integrity_check').fetchone()[0]=='ok'
        report={'numeric_pages':dict(out.execute('SELECT state,count(*) FROM numeric_page_resolution GROUP BY state')),
                'ocr':dict(out.execute('SELECT state,count(*) FROM ocr_geometry_review GROUP BY state')),
                'bound_cells':out.execute('SELECT count(DISTINCT item) FROM field_binding').fetchone()[0],
                'newly_bound_cells':out.execute("SELECT count(*) FROM inventory_item WHERE kind='table_cell' AND status='field_role_bound'").fetchone()[0]}
    WORK.replace(OUT)
    REPORT.write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
    print(j(report))


if __name__=='__main__':
    main()

