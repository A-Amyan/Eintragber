"""Extract cited speed/load limits and explicit bodywork requirements."""
from collections import Counter
from contextlib import closing
import json
import re
import sqlite3
import zlib

SPEED=re.compile(r'\bGeschwindigkeitssymbol\s+([VWY])\b')
POINT=re.compile(r'\bbei\s+(\d{2,3})\s*km/h\s+bis\s+zu\s+(\d{2,3})\s*%',re.I)
BODY=re.compile(r'Radabdeckung|Radhaus(?:ausschnitt|innen)|Kotflügel|Heckschürze|Frontschürze',re.I)
WORK=re.compile(r'Nacharbeit|Aufweiten|Ausstellen|Anlegen|umzulegen|auszuschneiden|Anbau von dauerhaft befestigten Karosserieteilen',re.I)
REQUIRED=re.compile(r'herzustellen|zu (?:entfernen|biegen|bearbeiten|befestigen)|muss|sind .*? (?:anzulegen|auszuschneiden|umzulegen)|ist .*? (?:auszuschneiden|aufzuweiten)',re.I)
NEXT_CODE=re.compile(r'^(?:[0-9§*]{1,4}\s+)?([A-Z0-9]{3,5}[a-z]?)(?:\)\s*|\s+)(?=[A-ZÄÖÜ][a-zäöüß]+)')
CONDITIONAL=re.compile(r'Je nach|falls|sofern|nur bei|nur wenn|Bei Fahrzeugausführungen|gegebenenfalls|ggf\.|kann es möglich|nicht erforderlich|entfällt|bereits ausreichend',re.I)
SCHEMA=(
"""CREATE TABLE IF NOT EXISTS web_speed_load(
 document TEXT,page INTEGER,line INTEGER,symbol TEXT,speed_kmh INTEGER,percent INTEGER,
 bbox TEXT,interpolation_line INTEGER,literal TEXT,
 PRIMARY KEY(document,page,line,symbol,speed_kmh),
 FOREIGN KEY(document,page) REFERENCES page(document,number))""",
"""CREATE TABLE IF NOT EXISTS web_bodywork(
 table_id TEXT,row_index INTEGER,field TEXT,code TEXT,document TEXT,page INTEGER,
 source_lines TEXT,literal TEXT,state TEXT,application_page INTEGER,application_lines TEXT,application_bbox TEXT,
 PRIMARY KEY(table_id,row_index,field,code),
 FOREIGN KEY(table_id,row_index,field,code) REFERENCES application_condition_review,
 FOREIGN KEY(document,page) REFERENCES page(document,number))""")


def j(x):
    return json.dumps(x,ensure_ascii=False)


def glyph_box(objects,members,point):
    wanted=set(json.loads(zlib.decompress(members)))
    chars=sorted((c for c in objects if c['seq'] in wanted),key=lambda c:(c['bbox'][0],c['seq']))
    literal=''.join(c['text'] for c in chars)
    for m in POINT.finditer(literal):
        if m.groups()!=point:
            continue
        picked=chars[m.start():m.end()]
        if len(literal)!=len(chars) or not picked:
            break
        return [min(c['bbox'][0] for c in picked),min(c['bbox'][1] for c in picked),
                max(c['bbox'][2] for c in picked),max(c['bbox'][3] for c in picked)]
    return None


def build(db):
    with db:
        for sql in SCHEMA:
            db.execute(sql)
        db.execute('DELETE FROM web_speed_load')
        db.execute('DELETE FROM web_bodywork')
        for doc,page in db.execute("""SELECT DISTINCT document,page FROM block
           WHERE raw LIKE '%Geschwindigkeitssymbol%' AND kind NOT LIKE 'ocr_%'"""):
            packed=db.execute('SELECT objects FROM page WHERE document=? AND number=?',(doc,page)).fetchone()[0]
            chars=json.loads(zlib.decompress(packed))['chars']
            lines=list(db.execute("""SELECT seq,raw,members FROM block WHERE document=? AND page=?
                AND kind NOT LIKE 'ocr_%' ORDER BY seq""",(doc,page)))
            for i,r in enumerate(lines):
                symbol=SPEED.search(r['raw'])
                if not symbol:
                    continue
                points=list(POINT.finditer(r['raw']))
                if len(points)!=2 or int(points[0][1])>=int(points[1][1]) or not all(0<int(m[2])<=100 for m in points):
                    continue
                interp=next((x['seq'] for x in lines[i:i+3] if 'Dazwischen wird linear interpoliert.' in x['raw']),None)
                for m in points:
                    box=glyph_box(chars,r['members'],m.groups())
                    db.execute('INSERT INTO web_speed_load VALUES(?,?,?,?,?,?,?,?,?)',
                               (doc,page,r['seq'],symbol[1],int(m[1]),int(m[2]),j(box),interp,m[0]))
        rows=db.execute("""SELECT c.*,e.document,e.page AS application_page,e.lines AS application_lines,e.bbox,
                      s.state AS review_state,s.definition_ids
              FROM application_condition_review c JOIN application_evidence e USING(table_id,row_index,field)
              LEFT JOIN scoped_reference_decision s USING(table_id,row_index,field,code)
              WHERE c.state IN ('unique_same_pdf_candidate','same_pdf_glossary_paragraph')
                 OR s.state='same_document_definition_bound'""").fetchall()
        for r in rows:
            if r['definition_ids'] and r['review_state']=='same_document_definition_bound':
                defs=[dict(t,lines=json.loads(t['source_lines'])) for t in db.execute(
                    'SELECT * FROM scoped_definition WHERE id IN (SELECT value FROM json_each(?))',(r['definition_ids'],))]
            else:
                defs=json.loads(r['definitions'])
            if len(defs)!=1 or r['field'] not in ('row_conditions','tire_conditions'):
                continue
            d=defs[0]
            if d.get('document')!=r['document'] or not d.get('lines'):
                continue
            proof=[]
            for n in d['lines']:
                row=db.execute('SELECT raw FROM block WHERE document=? AND page=? AND seq=?',
                               (r['document'],d['page'],n)).fetchone()
                if not row:
                    continue
                literal=row['raw'].strip()
                next_code=NEXT_CODE.match(literal)
                if proof and next_code and next_code[1]!=r['code']:
                    break
                if len(literal)>3:
                    proof.append((n,literal))
            raw='\n'.join(t for _,t in proof)
            text=' '.join(raw.split())
            # Confirm the literal starts with the cited code, allowing a native watermark prefix.
            if not re.match(r'^(?:[0-9§*]{1,4}\s+)?'+re.escape(r['code'])+r'(?:\)|\s)',text):
                continue
            if not (BODY.search(text[:220]) and WORK.search(text[:260]) and REQUIRED.search(text)):
                continue
            state='check_vehicle_condition' if CONDITIONAL.search(text) else 'bodywork_required'
            db.execute('INSERT INTO web_bodywork VALUES(?,?,?,?,?,?,?,?,?,?,?,?)',
                (r['table_id'],r['row_index'],r['field'],r['code'],r['document'],d['page'],j([n for n,_ in proof]),
                 raw,state,r['application_page'],r['application_lines'],r['bbox']))


def badge(db,case,esc,link):
    key=case['table_id'],case['row_index']
    rows=list(db.execute('SELECT * FROM web_bodywork WHERE table_id=? AND row_index=? ORDER BY state,code',key))
    if not rows:
        return ''
    required=any(r['state']=='bodywork_required' for r in rows)
    label='Nacharbeit' if required else 'Nacharbeit prüfen'
    hint=('Karosseriearbeiten laut zugeordneter Auflage erforderlich.' if required else
          'Ob Karosseriearbeiten erforderlich sind, hängt vom Fahrzeugzustand und der Auflage ab.')
    refs=[]
    for r in rows:
        refs.append(f'<li><b>{esc(r["code"])}</b> · Auflage {link(r["document"],r["page"],r["source_lines"])}'
                    f' · Zuordnung {link(r["document"],r["application_page"],r["application_lines"],r["application_bbox"])}</li>')
    return f'<div class="workshop-bodywork"><b class="bodywork-stamp">{label}</b><div><strong>{hint}</strong><ul>{"".join(refs)}</ul></div></div>'


def speed_table(db,doc,esc,link):
    rows=list(db.execute("""SELECT DISTINCT s.* FROM web_speed_load s WHERE s.document=?
       OR EXISTS(SELECT 1 FROM axle_related_document d WHERE d.application_document=?
          AND d.reviewed_document=s.document AND d.relation='general_notes_exact_report_authorization_date_wheel_type')
       ORDER BY s.document,s.symbol,s.speed_kmh""",(doc,doc)))
    if not rows:
        return ''
    result=[]
    interp=set()
    for r in rows:
        result.append(f'<tr><td>{esc(r["symbol"])}</td><td>{r["speed_kmh"]} km/h</td><td>{r["percent"]} % {link(r["document"],r["page"],[r["line"]],r["bbox"])}</td></tr>')
        if r['interpolation_line']:
            interp.add((r['document'],r['page'],r['interpolation_line']))
    note=''
    if interp:
        note='<p>Dazwischen wird linear interpoliert. '+ ' · '.join(link(d,p,[n]) for d,p,n in sorted(interp))+'</p>'
    return ('<div class="general-item"><b>Tragfähigkeit nach Geschwindigkeitssymbol</b>'
            '<div class="table-wrap"><table class="source-table speed-table"><thead><tr>'
            '<th>Symbol</th><th>Geschwindigkeit</th><th>Zulässige Last</th></tr></thead>'
            '<tbody>'+''.join(result)+'</tbody></table></div>'+note+'</div>')


if __name__=='__main__':
    import catalog
    with closing(sqlite3.connect(catalog.DB)) as db:
        db.row_factory=sqlite3.Row
        db.execute('PRAGMA foreign_keys=ON')
        build(db)
        assert not db.execute('PRAGMA foreign_key_check').fetchall()
        assert db.execute('PRAGMA integrity_check').fetchone()[0]=='ok'
        print('Speed/load:',db.execute('SELECT count(*) FROM web_speed_load').fetchone()[0])
        print('Bodywork:',dict(db.execute('SELECT state,count(*) FROM web_bodywork GROUP BY state')))


