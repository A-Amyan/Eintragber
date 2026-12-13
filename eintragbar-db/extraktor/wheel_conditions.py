"""Page/panel-bounded clauses and explicit reference candidates, without fitment inference."""
import json,re
from collections import defaultdict
from .storage import stable

VERSION='category-clauses-v2'
SCHEMA='''
CREATE TABLE IF NOT EXISTS category_clause(id TEXT PRIMARY KEY,document TEXT,category TEXT,page INTEGER,panel INTEGER,section TEXT,code TEXT,kind TEXT,raw TEXT,block_ids TEXT,state TEXT,version TEXT);
CREATE TABLE IF NOT EXISTS category_reference(id TEXT PRIMARY KEY,document TEXT,source_type TEXT,source_id TEXT,source_block TEXT,token TEXT,relation TEXT,targets TEXT,status TEXT,evidence TEXT,version TEXT);
CREATE INDEX IF NOT EXISTS ix_category_clause_doc ON category_clause(document,code,page);
'''
SECTION=re.compile(r'^\s*([IVX]+(?:\.\s*\d+){0,3})\.(?!\d)')
CODE=re.compile(r'^\s*((?:[A-Z]{1,3}\s*\d{1,3}[a-z]?|\d{1,3}[A-Z]{1,3}))\)\s*')
NUMBER=re.compile(r'^\s*(\d{1,2})[.)]\s+')
REF=re.compile(r'\b(?:siehe|see|CP|Abschnitt|section|Auflage(?:n)?|requirement(?:s)?)\s*:?\s*((?:[IVX]+(?:\.\d+)*|[A-Z]{1,3}\s*\d{1,3}[a-z]?))(?![\w-])',re.I)


def parsing_blocks(db,blocks):
    derived={b['page'] for b in blocks if b['kind']=='ocr_layout_row'}
    exists=db.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name='category_text_correction'").fetchone()
    replaced={r[0] for r in db.execute('SELECT original_block FROM category_text_correction WHERE original_block IS NOT NULL')} if exists else set()
    return [b for b in blocks if b['id'] not in replaced and not (b['kind']=='ocr_unverified' and b['page'] in derived)]


def build(db,source,category,blocks):
    db.executescript(SCHEMA)
    doc=source['hash']
    # Superseded paragraphs remain available for audit, never used as current clauses.
    db.execute("UPDATE category_condition SET state='superseded_by_page_bounded_clauses_v2' WHERE document=?",(doc,))
    db.execute('DELETE FROM category_reference WHERE document=? AND version=?',(doc,VERSION))
    db.execute('DELETE FROM category_clause WHERE document=? AND version=?',(doc,VERSION))
    groups=defaultdict(list)
    for b in parsing_blocks(db,blocks):
        if not b['raw'].strip():continue
        provenance=db.execute('SELECT detail FROM block_provenance WHERE block=?',(b['id'],)).fetchone()
        panel=json.loads(provenance[0]).get('panel',0) if provenance else 0
        groups[(b['page'],panel)].append(b)
    section=None
    for (page,panel),items in sorted(groups.items()):
        geometric=any(b['kind'] in ['ocr_layout_row','ocr_unverified'] for b in items)
        def source_order(b):
            if geometric:return (json.loads(b['bbox'])[1],json.loads(b['bbox'])[0])
            # A visual correction of native PDF text occupies its parent's
            # reading position, even though its audit block was appended later.
            anchor=b;visited=set()
            while anchor['kind']=='ocr_reviewed_transcription' and anchor['id'] not in visited:
                visited.add(anchor['id'])
                parent=db.execute('SELECT original_block FROM category_text_correction WHERE corrected_block=?',(anchor['id'],)).fetchone()
                if not parent or not parent[0]:break
                original=db.execute('SELECT * FROM block WHERE id=?',(parent[0],)).fetchone()
                if not original:break
                anchor=original
            return (anchor['seq'],0)
        items.sort(key=source_order)
        active=[];code=None;kind='paragraph_fragment'
        def save():
            if not active:return
            raw='\n'.join(b['raw'] for b in active);ids=[b['id'] for b in active]
            ident=stable(VERSION,doc,page,panel,section,code,kind,ids)
            db.execute('INSERT INTO category_clause VALUES(?,?,?,?,?,?,?,?,?,?,?,?)',(ident,doc,category,page,panel,section,code,kind,raw,json.dumps(ids),'scope_unresolved',VERSION))
        for b in items:
            text=b['raw'];box=json.loads(b['bbox']);height=b['height']
            # Running headers/footers are excluded only from clause assembly.
            header=re.search(r'Teilegutachten\s+Nr|Gutachten\s+Nr|TGA-Art|T.V Rheinland|Pr.fgegenstand|Hersteller\s*/|KBA-P|Benennung/|Master_TL|Technischer Dienst|Technologiezentrum|Am Grauen Stein',text,re.I)
            if (box[1]<height*.24 and header and not SECTION.match(text)) or box[1]>height*.91 or re.match(r'^\s*(?:NIGHT BREAKER|LED SPEED|Bis zu.*Hellig)',text):
                save();active=[];code=None;kind='paragraph_fragment';continue
            sm=SECTION.match(text);cm=CODE.match(text);nm=NUMBER.match(text)
            if cm:
                width=db.execute('SELECT width FROM page WHERE document=? AND number=?',(doc,page)).fetchone()[0]
                panel_x0=panel*width/2 if any(x['kind'].startswith('ocr_') for x in items) and width>height*1.2 else 0
                panel_width=width/2 if panel_x0 or width>height*1.2 else width
                # Codes in the right-hand Auflagen column are REFERENCES,
                # not dozens of duplicate definitions of A1/H2/etc.
                if box[0]>panel_x0+panel_width*.40 or re.match(r'^\s*[,;–-]',text[cm.end():]):cm=None
            if sm:
                save();active=[];section=re.sub(r'\s+','',sm[1]);code=section;kind='section';active=[b];save();active=[];code=None;kind='paragraph_fragment';continue
            if cm or nm:
                save();active=[]
                code=re.sub(r'\s+','',cm[1]) if cm else ((section+'.') if section else '')+nm[1]
                kind='coded_condition' if cm else 'numbered_clause';active=[b]
                # A code/value/axle table row must not absorb the shared paragraph
                # below the table as if that paragraph applied to the last row only.
                if cm and re.fullmatch(r'\s*\d+(?:[.,]\d+)?\s+[12]\s*',text[cm.end():]):
                    kind='coded_table_row';save();active=[];code=None;kind='paragraph_fragment'
                continue
            if active:
                prev=json.loads(active[-1]['bbox']);gap=box[1]-prev[3]
                # An explicit coded/numbered clause may contain several paragraphs.
                if kind=='paragraph_fragment' and gap>max(18,(prev[3]-prev[1])*2.3) or sum(len(x['raw']) for x in active)+len(text)>3500:
                    save();active=[];code=None;kind='paragraph_fragment'
            active.append(b)
        save()
    by_code=defaultdict(list)
    for r in db.execute('SELECT id,code FROM category_clause WHERE document=? AND code IS NOT NULL AND version=?',(doc,VERSION)):by_code[r['code'].upper()].append(r['id'])
    for b in parsing_blocks(db,blocks):
        for m in REF.finditer(b['raw']):
            token=re.sub(r'\s+','',m[1]).rstrip('.').upper();targets=by_code.get(token,[])
            if token in ['I','II','III','IV','V'] and re.match(r'(?i)(?:Auflage|requirement)',m.group()):continue
            evidence=dict(quote=m.group(),page=b['page'],line=b['seq'],bbox=json.loads(b['bbox']),block=b['id'])
            ident=stable(VERSION,b['id'],m.start(),token)
            db.execute('INSERT INTO category_reference VALUES(?,?,?,?,?,?,?,?,?,?,?)',(ident,doc,'block',b['id'],b['id'],token,'explicit_text_reference',json.dumps(targets),'linked_same_document' if len(targets)==1 else 'ambiguous' if targets else 'missing_target',json.dumps(evidence),VERSION))
        if category!='lighting':
            for m in re.finditer(r'\b([A-Z]{1,3}\s*\d{1,3}[a-z]?)\)',b['raw']):
                token=re.sub(r'\s+','',m[1]).upper();targets=by_code.get(token,[])
                if not targets:continue
                if any(json.loads(db.execute('SELECT block_ids FROM category_clause WHERE id=?',(t,)).fetchone()[0])[0]==b['id'] for t in targets):continue
                evidence=dict(quote=m.group(),page=b['page'],line=b['seq'],bbox=json.loads(b['bbox']),block=b['id'])
                ident=stable(VERSION,'code-list',b['id'],m.start(),token)
                db.execute('INSERT INTO category_reference VALUES(?,?,?,?,?,?,?,?,?,?,?)',(ident,doc,'block',b['id'],b['id'],token,'code_list_reference',json.dumps(targets),'linked_same_document' if len(targets)==1 else 'ambiguous',json.dumps(evidence),VERSION))


def lighting_links(db):
    db.executescript(SCHEMA)
    for row in db.execute("SELECT * FROM category_application WHERE category='lighting'").fetchall():
        for index,note in enumerate(json.loads(row['payload']).get('footnotes',[])):
            targets=[r[0] for r in db.execute('SELECT id FROM category_clause WHERE document=? AND code=? AND version=?',(row['document'],note['code'],VERSION))]
            ident=stable(VERSION,row['id'],index,note)
            evidence=dict(note,page=row['page'])
            source=note['block_ids'][0] if note['block_ids'] else None
            db.execute('INSERT OR REPLACE INTO category_reference VALUES(?,?,?,?,?,?,?,?,?,?,?)',(ident,row['document'],'lighting_application',row['id'],source,note['code'],'superscript_footnote',json.dumps(targets),'linked_same_document' if len(targets)==1 else 'ambiguous' if targets else 'missing_target',json.dumps(evidence),VERSION))
