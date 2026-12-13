"""Bind source torque paragraphs and mixed-tire conditions to worksheet rows."""
from collections import Counter, defaultdict
from contextlib import closing
import json
import re
import sqlite3

import catalog

START=re.compile(r'^\s*(?:Anzugsmoment der Befestigungsteile\s*:\s*)?(\d{2,3})\s*Nm(?:\s*(\([^)]*\)))?(?:\s+für Typ\s*:\s*(.+))?\s*$',re.I)
BOUNDARY=re.compile(r'Verkaufsbezeichnung|Fahrzeugtyp.*Betriebserlaubnis|Befestigungsteile\s*:',re.I)
TYPE=re.compile(r'[A-Za-z0-9][A-Za-z0-9 /,()-]{0,34}')
TABLE_INTRO=re.compile(r'^\s*(V18|V19|AV9)\s+Bei Verwendung verschiedener Reifengrößen',re.I)
CODE_BOUNDARY=re.compile(r'^\s*[A-Z0-9]{3}\s+[A-ZÄÖÜ][a-zäöüß]+')


def j(x):
    return json.dumps(x,ensure_ascii=False)


def typed_lines(db,doc):
    lines=list(db.execute("""SELECT seq,raw,bbox FROM block WHERE document=? AND page=1
         AND kind NOT LIKE 'ocr_%' ORDER BY seq""",(doc,)))
    found=[]
    for i,row in enumerate(lines):
        m=START.fullmatch(row['raw'])
        if not m or not m[3]:
            continue
        group=[row]
        terms=m[3].strip()
        for following in lines[i+1:i+5]:
            raw=following['raw'].strip()
            if not raw or BOUNDARY.search(raw) or START.fullmatch(raw):
                break
            if not (terms.endswith(';') or re.search(r'erhöhtes\s*$',terms,re.I)
                    or raw.casefold()=='anzugsmoment'):
                break
            group.append(following)
            terms+=' '+raw
        slots=[re.sub(r'\s+erhöhtes Anzugsmoment\s*$','',s.strip(),flags=re.I) for s in terms.split(';') if s.strip()]
        if not slots or not all(TYPE.fullmatch(s) and any(c.isdigit() or c.isupper() for c in s) for s in slots):
            continue
        found.append(dict(document=doc,page=1,lines=[r['seq'] for r in group],
                          bboxes=[json.loads(r['bbox']) for r in group],value=int(m[1]),types=slots,
                          conditional=bool(m[2] or 'erhöhtes Anzugsmoment' in terms),
                          literal='\n'.join(r['raw'] for r in group)))
    return found


def universal_line(db,doc):
    # Require a single document-wide fastening statement, preceding the first application table.
    rows=list(db.execute("""SELECT page,seq,raw,bbox FROM block WHERE document=? AND kind NOT LIKE 'ocr_%'
          AND trim(raw) LIKE 'Anzugsmoment der Befestigungsteile%' ORDER BY page,seq""",(doc,)))
    if len(rows)!=1:
        return None
    row=rows[0]
    m=START.fullmatch(row['raw'])
    if not m or m[2] or m[3] or row['page']!=1 or not row['raw'].strip().startswith('Anzugsmoment der Befestigungsteile'):
        return None
    after=[x[0].strip() for x in db.execute("""SELECT raw FROM block WHERE document=? AND page=1 AND seq>?
           AND kind NOT LIKE 'ocr_%' ORDER BY seq LIMIT 10""",(doc,row['seq'])) if x[0].strip()]
    if not after or not re.match(r'^(?:Verkaufsbezeichnung|Handelsbezeichnung|Fahrzeugtyp)',after[0],re.I):
        return None
    return dict(document=doc,page=1,lines=[row['seq']],bboxes=[json.loads(row['bbox'])],
                value=int(m[1]),types=[],conditional=False,literal=row['raw'])


def mixed_intro(db,doc,code):
    tables=list(db.execute("""SELECT DISTINCT page,condition_line,header_line FROM staggered_tire_row
         WHERE document=? AND condition_code=?""",(doc,code)))
    out=[]
    for t in tables:
        lines=list(db.execute("""SELECT seq,raw,bbox FROM block WHERE document=? AND page=? AND seq>=? AND seq<?
           AND kind NOT LIKE 'ocr_%' AND trim(raw)<>'' ORDER BY seq""",
           (doc,t['page'],t['condition_line'],t['header_line'])))
        if not lines or not TABLE_INTRO.match(lines[0]['raw']):
            continue
        last=db.execute('SELECT max(line) FROM staggered_tire_row WHERE document=? AND page=? AND condition_code=?',
                        (doc,t['page'],code)).fetchone()[0]
        tail=[]
        for r in db.execute("""SELECT seq,raw,bbox FROM block WHERE document=? AND page=? AND seq>?
           AND kind NOT LIKE 'ocr_%' ORDER BY seq LIMIT 17""",(doc,t['page'],last)):
            text=r['raw'].strip()
            if not text:
                if tail:
                    break
                continue
            if CODE_BOUNDARY.match(text) or re.match(r'^(?:Seite|Benannt unter|Nr\\.|Hersteller)\\b',text):
                break
            if not tail and not re.match(r'^(?:Es sind nur Reifen|Die erforderlichen Auflagen|Bei Verwendung)',text):
                break
            tail.append(r)
        out.append((t,lines,tail))
    return out


def build(db):
    with db:
        db.execute("""CREATE TABLE IF NOT EXISTS web_torque_review(
           table_id TEXT,row_index INTEGER,document TEXT,page INTEGER,source_lines TEXT,regions TEXT,
           literal TEXT,torque_nm INTEGER,state TEXT,type_lines TEXT,type_literal TEXT,
           PRIMARY KEY(table_id,row_index,document,page,source_lines),
           FOREIGN KEY(table_id,row_index) REFERENCES application_decision,
           FOREIGN KEY(document,page) REFERENCES page(document,number))""")
        db.execute("""CREATE TABLE IF NOT EXISTS web_condition_table_review(
           table_id TEXT,row_index INTEGER,field TEXT,code TEXT,document TEXT,page INTEGER,
           source_lines TEXT,regions TEXT,literal TEXT,header_line INTEGER,state TEXT,
           PRIMARY KEY(table_id,row_index,field,code,document,page,header_line),
           FOREIGN KEY(table_id,row_index,field,code) REFERENCES application_condition_review,
           FOREIGN KEY(document,page) REFERENCES page(document,number))""")
        db.execute('DELETE FROM web_torque_review')
        db.execute('DELETE FROM web_condition_table_review')
        typed={}
        general={}
        for doc, in db.execute('SELECT DISTINCT document FROM web_application'):
            typed[doc]=typed_lines(db,doc)
            general[doc]=universal_line(db,doc)
        for r in db.execute("""SELECT a.*,e.literal AS types,e.lines AS type_lines
              FROM web_application a LEFT JOIN application_evidence e ON e.table_id=a.table_id
              AND e.row_index=a.row_index AND e.field='vehicle_type'"""):
            key=r['table_id'],r['row_index']
            existing=db.execute("""SELECT 1 FROM fastener_row_binding WHERE table_id=? AND row_index=?
                 UNION ALL SELECT 1 FROM scoped_reference_decision WHERE table_id=? AND row_index=? AND state='typed_torque_qualifier'""",(*key,*key)).fetchone()
            direct=db.execute("SELECT literal FROM application_evidence WHERE table_id=? AND row_index=? AND field='row_conditions'",key).fetchone()
            if existing or direct and re.search(r'Anzugsmoment[\s\S]{0,45}\d{2,3}\s*Nm',direct[0],re.I):
                continue
            doc=r['document']
            types={x.strip() for x in re.split(r'[;\n]',r['types'] or '') if x.strip()}
            options=[v for v in typed[doc] if types & set(v['types'])]
            if options:
                resolved=len({v['value'] for v in options})==1 and not any(v['conditional'] for v in options) and all(
                    any(t in v['types'] for v in options) for t in types)
                state='exact_vehicle_type' if resolved else 'type_match_with_open_conditions'
            elif direct and re.search(r'(?<!\w)BF1\)',direct[0]):
                block=list(db.execute("""SELECT seq,raw,bbox FROM block WHERE document=? AND page=4
                    AND seq BETWEEN 28 AND 31 AND kind NOT LIKE 'ocr_%' ORDER BY seq""",(doc,)))
                if len(block)!=4 or not block[0]['raw'].startswith('BF1) Es sind folgende Befestigungsteile') or not re.fullmatch(r'Anzugsmoment:\s*204\s*Nm\s*',block[-1]['raw']):
                    continue
                options=[dict(document=doc,page=4,lines=[x['seq'] for x in block],bboxes=[json.loads(x['bbox']) for x in block],
                              literal='\n'.join(x['raw'] for x in block),value=204)]
                state='explicit_fastener_condition_BF1'
            elif not typed[doc] and general[doc]:
                options=[general[doc]]
                state='annex_fastening_section'
            else:
                continue
            for v in options:
                db.execute('INSERT INTO web_torque_review VALUES(?,?,?,?,?,?,?,?,?,?,?)',(*key,doc,v['page'],j(v['lines']),j(v['bboxes']),
                    v['literal'],v['value'],state,r['type_lines'] or '[]',r['types'] or ''))
        for c in db.execute("""SELECT a.document,c.* FROM application_condition_review c JOIN web_application a USING(table_id,row_index)
           WHERE c.definitions='[]' AND c.state='same_pdf_explicit_axle_table'""").fetchall():
            for t,start,tail in mixed_intro(db,c['document'],c['code']):
                lines=start+tail
                db.execute('INSERT INTO web_condition_table_review VALUES(?,?,?,?,?,?,?,?,?,?,?)',
                    (c['table_id'],c['row_index'],c['field'],c['code'],c['document'],t['page'],j([r['seq'] for r in lines]),
                     j([json.loads(r['bbox']) for r in lines]),'\n'.join(r['raw'] for r in lines),t['header_line'],
                     'source_text_and_table_bound_vehicle_pair_conditions_apply'))


if __name__=='__main__':
    with closing(sqlite3.connect(catalog.DB)) as db:
        db.row_factory=sqlite3.Row
        db.execute('PRAGMA foreign_keys=ON')
        build(db)
        assert db.execute('PRAGMA integrity_check').fetchone()[0]=='ok'
        assert not db.execute('PRAGMA foreign_key_check').fetchall()
        for t in ['web_torque_review','web_condition_table_review']:
            print(t,dict(db.execute(f'SELECT state,count(*) FROM {t} GROUP BY state')))


