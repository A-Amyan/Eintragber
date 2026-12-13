"""Review general and annex axle scope for the 1,514 open application rows."""
from collections import defaultdict
from contextlib import closing
import hashlib
import json
from pathlib import Path
import re
import sqlite3

BASE=Path(__file__).resolve().parent
SOURCE=BASE/'wheel-sample-scoped.sqlite'
OUT=BASE/'wheel-sample-axle-reviewed.sqlite'
WORK=BASE/'wheel-sample-axle-reviewed.building.sqlite'
REPORT=re.compile(r'\b\d{3}-\d{4}-\d{2}-WIRD(?:/N\d+)?\b')
AUTH=re.compile(r'\b(?:ABE|TTG)\s+(?:Nr\.\s*)?\d{5,6}\b')
STAMP=re.compile(r'\bStand:\s*\d{2}\.\d{2}\.\d{4}\b')
RAD=re.compile(r'\bRadtyp:\s*(\S+)')
CODE=re.compile(r'^\s*(?:[0-9§*]{1,4}\s+)?([A-Za-z0-9]{3})\)(?=\s+[A-ZÄÖÜ])')
BRAKE_CODES={'83K','84C','DEG','PDI','PDK','82U','83L','FGC'}
AXLE=re.compile(r'\b(Vorderachse|Hinterachse)\b')
SCAN=re.compile(r'Achs(?:e[n]?(?:\s*[12])?|weise)|Vorder[- /]?|Hinter[- /]?|\bVA\b|\bHA\b|\bvorn(?:e)?\b|\bhinten\b',re.I)
SCHEMA="""
CREATE TABLE axle_related_document(
 application_document TEXT, reviewed_document TEXT, relation TEXT, source_identity TEXT, reviewed_identity TEXT,
 PRIMARY KEY(application_document,reviewed_document),
 FOREIGN KEY(application_document) REFERENCES document(hash),FOREIGN KEY(reviewed_document) REFERENCES document(hash));
CREATE TABLE axle_review_source(
 id INTEGER PRIMARY KEY, document TEXT,page INTEGER,lines TEXT,bboxes TEXT,literal TEXT,kind TEXT,axle TEXT,code TEXT,
 UNIQUE(document,page,lines,kind), FOREIGN KEY(document,page) REFERENCES page(document,number));
CREATE TABLE axle_document_source(
 application_document TEXT,source_id INTEGER,relation TEXT,PRIMARY KEY(application_document,source_id),
 FOREIGN KEY(application_document) REFERENCES document(hash),FOREIGN KEY(source_id) REFERENCES axle_review_source(id));
CREATE TABLE axle_review_result(
 table_id TEXT,row_index INTEGER,document TEXT,page INTEGER,lines TEXT,bbox TEXT,
 result TEXT,mounting_axle TEXT,workshop_note TEXT,
 PRIMARY KEY(table_id,row_index),FOREIGN KEY(table_id,row_index) REFERENCES scoped_row_axis,
 FOREIGN KEY(document,page) REFERENCES page(document,number));
CREATE TABLE axle_row_source(
 table_id TEXT,row_index INTEGER,source_id INTEGER,relation TEXT,
 PRIMARY KEY(table_id,row_index,source_id),FOREIGN KEY(table_id,row_index) REFERENCES axle_review_result,
 FOREIGN KEY(source_id) REFERENCES axle_review_source(id));
CREATE VIEW axle_workshop_review AS
 SELECT r.*,a.literal AS tire_literal FROM axle_review_result r JOIN scoped_row_axis a USING(table_id,row_index);
"""


def j(v):
    return json.dumps(v,ensure_ascii=False)


def anchor(row):
    return dict(page=row['page'],line=row['seq'],literal=row['raw'],bbox=json.loads(row['bbox']))


def identify(rows):
    key=[]
    sources=[]
    for pat in [REPORT,AUTH,STAMP,RAD]:
        hits=[(m.group(1) if pat is RAD else m.group(),row) for row in rows if (m:=pat.search(row['raw']))]
        if len({x[0] for x in hits})!=1:
            return None,[]
        key.append(hits[0][0])
        sources.append(anchor(hits[0][1]))
    return tuple(key),sources


def source(db,rows,kind,axle=None,code=None):
    doc,page=rows[0]['document'],rows[0]['page']
    assert all(r['document']==doc and r['page']==page for r in rows)
    lines=j([r['seq'] for r in rows])
    text='\n'.join(r['raw'] for r in rows)
    db.execute("""INSERT OR IGNORE INTO axle_review_source(document,page,lines,bboxes,literal,kind,axle,code)
         VALUES(?,?,?,?,?,?,?,?)""",(doc,page,lines,j([json.loads(r['bbox']) for r in rows]),text,kind,axle,code))
    return db.execute('SELECT id FROM axle_review_source WHERE document=? AND page=? AND lines=? AND kind=?',
                      (doc,page,lines,kind)).fetchone()[0]


def inspect_clauses(db,doc,blocks):
    relevant=defaultdict(list)
    for i,row in enumerate(blocks):
        m=CODE.match(row['raw'])
        if not m or m[1] not in BRAKE_CODES|{'573','V00'}:
            continue
        group=[row]
        for r in blocks[i+1:i+5]:
            if r['page']!=row['page'] or CODE.match(r['raw']) or not r['raw'].strip():
                break
            group.append(r)
            if re.search(r'[.!]\s*$',r['raw']):
                break
        text=' '.join(r['raw'].strip() for r in group)
        if m[1] in BRAKE_CODES:
            hit=AXLE.search(text)
            if not hit or not re.search(r'Bremsscheib|Bremssatt|Festsattel',text,re.I) or 'nicht zulässig' not in text:
                continue
            axle='front' if hit[1]=='Vorderachse' else 'rear'
            sid=source(db,group,'brake_dependent_axle_exclusion',axle,m[1])
        else:
            if not re.search(r'unterschiedlicher?\s+Reifengrößen',text,re.I) or 'nicht zulässig' not in text:
                continue
            sid=source(db,group,'mixed_size_restriction',None,m[1])
        relevant[doc,m[1]].append(sid)
    return relevant


def build(db):
    targets=list(db.execute("SELECT * FROM scoped_row_axis WHERE state='no_explicit_mounting_axis_in_row_or_bound_pair'"))
    docs={r['document'] for r in targets}
    all_ids=[r[0] for r in db.execute('SELECT hash FROM document')]
    blocks={}
    identity={}
    families=defaultdict(list)
    for doc in all_ids:
        rows=list(db.execute("SELECT * FROM block WHERE document=? AND kind NOT LIKE 'ocr_%' ORDER BY page,seq",(doc,)))
        blocks[doc]=rows
        key,anchors=identify([r for r in rows if r['page']==1 and r['seq']<=13])
        identity[doc]=(key,anchors)
        if key:
            families[key].append(doc)
    general=defaultdict(set)
    restrictions={}
    for doc in docs:
        key,anchors=identity[doc]
        candidates=families[key] if key else [doc]
        for sibling in candidates:
            # Another vehicle annex only proves the scope of its own application.
            first=[r for r in blocks[sibling] if r['page']==1 and r['seq']<=13]
            heading=next((r for r in first if 'ANLAGE: Allgemeine Hinweise' in r['raw']),None)
            if sibling!=doc and not heading:
                continue
            relation='vehicle_document' if sibling==doc else 'general_notes_exact_report_authorization_date_wheel_type'
            db.execute('INSERT INTO axle_related_document VALUES(?,?,?,?,?)',
                       (doc,sibling,relation,j(anchors),j(identity[sibling][1])))
            if heading:
                sid=source(db,[heading],'general_annex_heading')
                general[doc].add(sid)
            rows=blocks[sibling]
            for i,r in enumerate(rows):
                if 'Um ungünstige Einflüsse auf das Fahrverhalten' in r['raw']:
                    group=[r]
                    for follow in rows[i+1:i+8]:
                        if follow['page']!=r['page']:
                            break
                        if len(follow['raw'].strip())<=2:
                            continue
                        group.append(follow)
                        if 'unberührt.' in follow['raw']:
                            break
                    if 'Profiltyp' in ' '.join(x['raw'] for x in group) and 'unberührt.' in group[-1]['raw']:
                        general[doc].add(source(db,group,'same_tire_characteristics_general_note_not_axle_assignment'))
                if sibling==doc and 'achsweise eines Reifentyps' in r['raw'] and 'Bei Verwendung' in r['raw']:
                    group=[r]
                    for follow in rows[i+1:i+5]:
                        if follow['page']!=r['page'] or not follow['raw'].strip() or CODE.match(follow['raw']):
                            break
                        group.append(follow)
                        if re.search(r'\.\s*$',follow['raw']):
                            break
                    general[doc].add(source(db,group,'per_axle_tire_type_rule_not_axle_assignment'))
        restrictions.update(inspect_clauses(db,doc,blocks[doc]))
        for sid in general[doc]:
            db.execute('INSERT INTO axle_document_source VALUES(?,?,?)',(doc,sid,'reviewed_general_rule'))
    for r in targets:
        key=r['table_id'],r['row_index']
        codes={x[0] for x in db.execute('SELECT code FROM application_condition_review WHERE table_id=? AND row_index=?',key)}
        selected=[sid for code in codes for sid in restrictions.get((r['document'],code),[])]
        applied=[]
        for sid in sorted(set(selected)):
            s=db.execute('SELECT * FROM axle_review_source WHERE id=?',(sid,)).fetchone()
            applied.append(s)
        braking=[s for s in applied if s['kind']=='brake_dependent_axle_exclusion']
        mixed=[s for s in applied if s['kind']=='mixed_size_restriction']
        note='Keine eindeutige Montageachse in der geprüften Zeile und den zugeordneten Unterlagen. Achsfreigabe vor Montage anhand Fahrzeugausführung, Rad-/Reifenkombination und Gutachten prüfen.'
        if braking:
            limits=', '.join(s['code']+' ('+('Vorderachse' if s['axle']=='front' else 'Hinterachse')+')' for s in braking)
            note+=' Bedingten Ausschluss für die Bremsausführung beachten: '+limits+'.'
        if mixed:
            note+=' Einschränkung für unterschiedliche Reifengrößen aus Auflage '+', '.join(s['code'] for s in mixed)+' prüfen.'
        state='conditional_axle_exclusion_vehicle_brakes_to_check' if braking else 'axis_unspecified_mixed_size_restriction_retained' if mixed else 'axis_unspecified_after_general_and_annex_review'
        db.execute('INSERT INTO axle_review_result VALUES(?,?,?,?,?,?,?,?,?)',
                   (*key,r['document'],r['page'],r['source_lines'],r['bbox'],state,None,note))
        for sid in general[r['document']]:
            db.execute('INSERT OR IGNORE INTO axle_row_source VALUES(?,?,?,?)',(*key,sid,'general_rule_context'))
        for s in applied:
            db.execute('INSERT OR IGNORE INTO axle_row_source VALUES(?,?,?,?)',(*key,s['id'],s['kind']))
    return len(docs)


def main():
    if OUT.exists() or WORK.exists():
        raise SystemExit('Review output already exists')
    with SOURCE.open('rb') as f:
        digest=hashlib.file_digest(f,'sha256').hexdigest()
    with closing(sqlite3.connect(SOURCE.as_uri()+'?mode=ro',uri=True)) as src, closing(sqlite3.connect(WORK)) as db:
        src.backup(db)
        db.row_factory=sqlite3.Row
        db.execute('PRAGMA foreign_keys=ON')
        db.executescript(SCHEMA)
        with db:
            docs=build(db)
        assert db.execute('SELECT count(*) FROM axle_review_result').fetchone()[0]==1514
        assert db.execute("""SELECT count(*) FROM axle_review_source r JOIN json_each(r.lines) j
          WHERE NOT EXISTS(SELECT 1 FROM block b WHERE b.document=r.document AND b.page=r.page AND b.seq=j.value)""").fetchone()[0]==0
        assert db.execute("""SELECT count(*) FROM axle_row_source x JOIN axle_review_result r USING(table_id,row_index)
          JOIN axle_review_source s ON s.id=x.source_id
          WHERE NOT EXISTS(SELECT 1 FROM axle_related_document d
             WHERE d.application_document=r.document AND d.reviewed_document=s.document)""").fetchone()[0]==0
        assert not db.execute('PRAGMA foreign_key_check').fetchall()
        assert db.execute('PRAGMA integrity_check').fetchone()[0]=='ok'
        report=dict(source_sha256=digest,application_documents=docs,states=dict(db.execute(
            'SELECT result,count(*) FROM axle_review_result GROUP BY result')))
        for t in ['axle_related_document','axle_review_source','axle_row_source']:
            report[t]=db.execute(f'SELECT count(*) FROM {t}').fetchone()[0]
        report['general_notes_documents']=db.execute("SELECT count(DISTINCT reviewed_document) FROM axle_related_document WHERE relation<>'vehicle_document'").fetchone()[0]
    with SOURCE.open('rb') as f:
        assert hashlib.file_digest(f,'sha256').hexdigest()==digest
    WORK.rename(OUT)
    (BASE/'axle-review-coverage.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
    print(j(report))


if __name__=='__main__':
    main()

