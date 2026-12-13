"""Resolve condition evidence and axis scopes without changing the verified source DB."""
from collections import defaultdict
from contextlib import closing
import hashlib
import json
from pathlib import Path
import re
import sqlite3
import zlib

BASE=Path(__file__).resolve().parent
SOURCE=BASE/'wheel-sample-verified.sqlite'
OUT=BASE/'wheel-sample-scoped.sqlite'
WORK=BASE/'wheel-sample-scoped.building.sqlite'
DEFINITION=re.compile(r'^([A-Za-z0-9]{3,5})\)\s*(?=[A-ZÄÖÜ][a-zäöüß]+)|^([A-Z0-9]{3})\s+(?=[A-ZÄÖÜ][a-zäöüß]+)')
TIRE=re.compile(r'(?<!\d)(?:HL\s+)?\d{3}\s*/\s*\d{2}\s*(?:ZR|R)\s*\d{2}C?',re.I)
TORQUE=re.compile(r'(?<!\d)(\d{3})\s*Nm\b',re.I)
VEHICLE=re.compile(r'(?<!\w)(BMW|F39|F45|F46|F48|F54|F55|F56|F57|ONE|1ER|2ER|GTI|GTD|GTE|TGI|FOX|MPV|MAX|C30|C70|S40|S60|V40|V50|V60|V70)(?!\w)',re.I)
SCHEMA="""
CREATE TABLE scoped_definition(
 id INTEGER PRIMARY KEY,document TEXT,page INTEGER,line INTEGER,code TEXT,source_lines TEXT,
 glyph_ids TEXT,bbox TEXT,literal TEXT,state TEXT,UNIQUE(document,page,line,code),
 FOREIGN KEY(document,page) REFERENCES page(document,number));
CREATE TABLE scoped_reference_decision(
 table_id TEXT,row_index INTEGER,field TEXT,code TEXT,document TEXT,page INTEGER,source_lines TEXT,
 bbox TEXT,literal TEXT,state TEXT,definition_ids TEXT,qualifier_value TEXT,
 PRIMARY KEY(table_id,row_index,field,code),FOREIGN KEY(table_id,row_index,field,code) REFERENCES application_condition_review,
 FOREIGN KEY(document,page) REFERENCES page(document,number));
CREATE TABLE scoped_row_axis(
 table_id TEXT,row_index INTEGER,document TEXT,page INTEGER,source_lines TEXT,bbox TEXT,literal TEXT,
 state TEXT,conditional_evidence TEXT,
 PRIMARY KEY(table_id,row_index), FOREIGN KEY(table_id,row_index) REFERENCES application_decision,
 FOREIGN KEY(document,page) REFERENCES page(document,number));
CREATE TABLE scoped_inline_tire(
 table_id TEXT,row_index INTEGER,ordinal INTEGER,document TEXT,page INTEGER,source_lines TEXT,bbox TEXT,
 tire TEXT,qualifier TEXT,codes TEXT,axis_heading TEXT,inline_literal TEXT,state TEXT,
 PRIMARY KEY(table_id,row_index,ordinal),FOREIGN KEY(table_id,row_index) REFERENCES application_decision,
 FOREIGN KEY(document,page) REFERENCES page(document,number));
CREATE TABLE scoped_drawing_screen(
 document TEXT,page INTEGER,sha256 TEXT,bbox TEXT,source_lines TEXT,state TEXT,
 PRIMARY KEY(document,page),FOREIGN KEY(document,page) REFERENCES page_image(document,page));
"""


def j(v):
    return json.dumps(v,ensure_ascii=False)


def bounds(chars):
    return [min(c['bbox'][0] for c in chars),min(c['bbox'][1] for c in chars),
            max(c['bbox'][2] for c in chars),max(c['bbox'][3] for c in chars)]


def clipped_lines(db,doc,page,packed):
    chars={c['seq']:c for c in json.loads(zlib.decompress(packed))['chars']}
    for seq,raw,packed_ids in db.execute("""SELECT seq,raw,members FROM block WHERE document=? AND page=?
         AND kind NOT LIKE 'ocr_%' ORDER BY seq""",(doc,page)):
        cs=sorted((chars[i] for i in json.loads(zlib.decompress(packed_ids)) if chars[i]['bbox'][0]>=48),
                  key=lambda c:(c['bbox'][0],c['seq']))
        if not cs:
            continue
        s=''.join(c['text'] for c in cs).strip()
        yield seq,s,cs,bounds(cs)


def definitions(db, wanted):
    result=defaultdict(list)
    for doc,codes in wanted.items():
        for page,height,width,packed in db.execute('SELECT number,height,width,objects FROM page WHERE document=?',(doc,)):
            rows=list(clipped_lines(db,doc,page,packed))
            for i,(line,s,cs,box) in enumerate(rows):
                m=DEFINITION.match(s)
                code=(m[1] or m[2]) if m else None
                if code not in codes or box[0]>width*.24 or box[1]>height*.92 or len(s.split())<5:
                    continue
                # Guard the glossary prose against starts that are cells in an application table.
                grids=[json.loads(r[0]) for r in db.execute('SELECT bbox FROM category_table WHERE document=? AND page=?',(doc,page))]
                if any(x<=box[0]+.3<=u and y<=(box[1]+box[3])/2<=v for x,y,u,v in grids):
                    continue
                group=[(line,s,cs,box)]
                for n,text,glyphs,rect in rows[i+1:]:
                    if not text or DEFINITION.match(text) or rect[1]>height*.92:
                        break
                    if rect[1]-group[-1][3][3]>8 or rect[0]<box[0]-2 or rect[0]>box[0]+55:
                        break
                    if re.match(r'^(?:Benannt unter|Seite\s*:|Gutachten\s+\d|Auflagen und Hinweise\b)',text):
                        break
                    group.append((n,text,glyphs,rect))
                text='\n'.join(x[1] for x in group)
                complete=bool(re.search(r'[.!?]\s*$',text))
                state='source_body_complete_same_page' if complete else 'source_body_found_boundary_open'
                glyphs=[c for x in group for c in x[2]]
                id_=db.execute("""INSERT INTO scoped_definition(document,page,line,code,source_lines,glyph_ids,bbox,literal,state)
                     VALUES(?,?,?,?,?,?,?,?,?)""",(doc,page,line,code,j([x[0] for x in group]),j([c['seq'] for c in glyphs]),
                     j(bounds(glyphs)),text,state)).lastrowid
                result[doc,code].append((id_,state))
    return result


def classify_reference(r):
    code,txt=r['code'],r['literal']
    # Require every occurrence to be the same lexical kind before dismissing a token.
    hits=list(re.finditer(r'(?<!\w)'+re.escape(code)+r'(?!\w)',txt))
    if hits and all(re.match(r'\s*Nm\b',txt[h.end():],re.I) for h in hits):
        return 'typed_torque_qualifier',{'value':int(code),'unit':'Nm'}
    if hits and re.fullmatch(VEHICLE,code):
        fragments=[x.strip() for x in txt.replace('\n',' ').split(';')
                   if re.search(r'(?<!\w)'+re.escape(code)+r'(?!\w)',x)]
        if fragments and all(not re.fullmatch(r'[A-Za-z0-9]{3}',x) for x in fragments):
            if (code in ('BMW','F39','F45','F46','F48','F54','F55','F56','F57','ONE','1ER','2ER')
                and r['path'].endswith('68764539.pdf')) or any(re.search(r'\b(?:Ford|Volvo|BMW|VW|Golf|Polo|Focus|nur|außer|inkl|Variant|Cabrio)\b',s,re.I) for s in fragments):
                return 'vehicle_text_qualifier',fragments
    return None,None


def refs(db):
    rows=list(db.execute("""SELECT c.table_id,c.row_index,c.field,c.code,e.document,e.page,e.lines,e.bbox,e.literal,d.path
        FROM application_condition_review c JOIN application_evidence e USING(table_id,row_index,field)
        JOIN document d ON d.hash=e.document WHERE c.state='definition_unlocated'"""))
    wanted=defaultdict(set)
    for r in rows:
        wanted[r['document']].add(r['code'])
    # A same-revision sibling may help locate the text, but does not itself prove scope.
    for doc,code in db.execute('SELECT DISTINCT candidate_document,code FROM sibling_condition_candidate'):
        wanted[doc].add(code)
    recovered=definitions(db,wanted)
    for r in rows:
        key=r['table_id'],r['row_index'],r['field'],r['code']
        candidates=recovered[r['document'],r['code']]
        state,value=classify_reference(r)
        ids=[]
        if candidates:
            ids=[x[0] for x in candidates]
            state=('same_document_definition_bound' if candidates[0][1]=='source_body_complete_same_page'
                   else 'same_document_definition_partial') if len(candidates)==1 else 'multiple_same_document_definitions'
        elif not state:
            if db.execute("""SELECT 1 FROM drawing_application_reference WHERE table_id=? AND row_index=? AND field=? AND code=?""",key).fetchone():
                state='same_revision_drawing_scope_only_text_still_open'
            elif db.execute("SELECT 1 FROM sibling_condition_candidate WHERE source_document=? AND code=?",
                            (r['document'],r['code'])).fetchone():
                state='sibling_revision_requires_scope_proof'
                ids=[i for doc, in db.execute("""SELECT DISTINCT candidate_document FROM sibling_condition_candidate
                       WHERE source_document=? AND code=?""",(r['document'],r['code'])) for i,_ in recovered[doc,r['code']]]
            else:
                state='definition_not_located_in_available_source'
        db.execute('INSERT INTO scoped_reference_decision VALUES(?,?,?,?,?,?,?,?,?,?,?,?)',
                   (*key,r['document'],r['page'],r['lines'],r['bbox'],r['literal'],state,j(ids),j(value)))
    assert len(rows)==2079


def axes(db):
    for row in db.execute("""SELECT a.*,e.lines,e.bbox,e.literal FROM application_decision a
       JOIN application_evidence e USING(table_id,row_index) WHERE e.field IN ('tire','tire_with_conditions')"""):
        key=row['table_id'],row['row_index']
        tire=[''.join(m.group().upper().split()) for m in TIRE.finditer(row['literal'])]
        conditional=[]
        pairs=db.execute("""SELECT p.* FROM labelled_tire_pair_reference r JOIN labelled_tire_pair p
           USING(document,clause_page,clause_line) WHERE r.table_id=? AND r.row_index=?""",key)
        for p in pairs:
            for axle in ('front','rear'):
                if p[axle] in tire:
                    conditional.append(dict(kind='explicit_pair_only',axle=axle,code=p['code'],tire=p[axle],
                        document=p['document'],page=p[axle+'_page'],line=p[axle+'_line'],bbox=json.loads(p[axle+'_bbox'])))
        for p in db.execute("""SELECT s.* FROM staggered_condition_reference r JOIN staggered_tire_row s
           ON r.document=s.document AND r.page=s.page AND r.mixed_line=s.line
           WHERE r.table_id=? AND r.row_index=?""",key):
            for axle,matches,box in [('front',[p['front']],p['front_bbox']),('rear',json.loads(p['rear_options']),p['rear_bbox'])]:
                for value in set(matches)&set(tire):
                    conditional.append(dict(kind='staggered_option_if_other_size_also_listed',axle=axle,code=p['condition_code'],
                        tire=value,document=p['document'],page=p['page'],line=p['line'],bbox=json.loads(box)))
        if row['axle_state']!='not_explicitly_assigned':
            state=row['axle_state']
        elif conditional:
            state='axis_only_inside_cited_conditional_combination'
        elif row['profile']=='both_header':
            state='both_axes_heading_per_size_conditions_preserved'
        else:
            state='no_explicit_mounting_axis_in_row_or_bound_pair'
        db.execute('INSERT INTO scoped_row_axis VALUES(?,?,?,?,?,?,?,?,?)',
                   (*key,row['document'],row['page'],row['lines'],row['bbox'],row['literal'],state,j(conditional)))
        if row['profile']=='both_header':
            literals=row['literal']
            matches=list(TIRE.finditer(literals))
            for i,m in enumerate(matches):
                end=matches[i+1].start() if i+1<len(matches) else len(literals)
                span=literals[m.start():end].strip()
                value=m.group()
                hl=value.upper().startswith('HL ')
                codes=re.findall(r'([A-Za-z0-9]{2,6})\)',span[len(value):])
                db.execute('INSERT INTO scoped_inline_tire VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?)',
                           (*key,i+1,row['document'],row['page'],row['lines'],row['bbox'],value[3:] if hl else value,
                            'HL' if hl else '',j(codes),'vorne und hinten',span,'axis_heading_and_inline_codes_retained'))


def diagrams(db):
    rows=db.execute("""SELECT d.*,p.width,p.height FROM drawing_review d JOIN page p ON p.document=d.document AND p.number=d.page
       ORDER BY d.document,d.page""")
    for r in rows:
        state='technical_drawing_read' if r['state']=='visual_panels_read_scope_by_code' else 'thumbnail_screen_text_or_table_no_large_technical_drawing'
        db.execute('INSERT INTO scoped_drawing_screen VALUES(?,?,?,?,?,?)',
                   (r['document'],r['page'],r['image_sha256'],j([0,0,r['width'],r['height']]),r['source_lines'],state))


def main():
    if OUT.exists() or WORK.exists():
        raise SystemExit('Output exists.')
    with SOURCE.open('rb') as f:
        sha=hashlib.file_digest(f,'sha256').hexdigest()
    with closing(sqlite3.connect(SOURCE.as_uri()+'?mode=ro',uri=True)) as src, closing(sqlite3.connect(WORK)) as db:
        src.backup(db)
        db.row_factory=sqlite3.Row
        db.execute('PRAGMA foreign_keys=ON')
        db.executescript(SCHEMA)
        with db:
            refs(db)
            axes(db)
            diagrams(db)
        assert db.execute('SELECT count(*) FROM scoped_reference_decision').fetchone()[0]==2079
        assert db.execute('SELECT count(*) FROM scoped_row_axis').fetchone()[0]==1817
        assert db.execute('SELECT count(*) FROM scoped_drawing_screen').fetchone()[0]==129
        assert not db.execute('PRAGMA foreign_key_check').fetchall()
        assert db.execute('PRAGMA integrity_check').fetchone()[0]=='ok'
        report={'source_sha256':sha}
        for t in ['scoped_reference_decision','scoped_row_axis','scoped_drawing_screen','scoped_definition','scoped_inline_tire']:
            report[t]=dict(db.execute(f'SELECT state,count(*) FROM {t} GROUP BY state'))
    with SOURCE.open('rb') as f:
        assert hashlib.file_digest(f,'sha256').hexdigest()==sha
    WORK.rename(OUT)
    (BASE/'scope-coverage.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
    print(j(report),flush=True)


if __name__=='__main__':
    main()

