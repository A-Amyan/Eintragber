"""Source-linked wheel catalogue and read-only Eintragbar preview."""
from contextlib import closing
from hashlib import sha256
from html import escape
from http.server import ThreadingHTTPServer
import json
from pathlib import Path
import re
import sqlite3
import sys
from urllib.parse import parse_qs, urlencode, urlsplit

BASE = Path(__file__).resolve().parent
PROJECT = BASE.parent
sys.path.insert(0, str(PROJECT))
import wheel_http
from sheet_evidence import render as render_sheet_evidence
from sheet_layout import variants, general_notes, source_footer
from worksheet_tables import badge, speed_table, build as build_worksheet_tables
import worksheet_audit
import mazda_worksheet
import schema_worksheet
from source_excerpt import signature, source_excerpt

SOURCE = PROJECT/'quellen/Radgutachten_Breitprobe_2026-11-03/wheel-sample-axle-reviewed.sqlite'
DB = BASE/'wheel-catalog.sqlite'
WORKSHEET_AUDIT = BASE/'wheel-information-final-review.sqlite'
ROUTE = '/gutachten-datenbank'
LABELS = {'vehicle_type':'Fahrzeugtyp','type_approval':'Betriebserlaubnis / Feld K',
          'vehicle_group':'Handelsbezeichnung, Typ und Genehmigung','trade_name':'Handelsbezeichnung',
          'tire':'Reifen','tire_with_conditions':'Reifen mit Auflagen','power':'Leistung',
          'wheel_size':'Radgröße','wheel_variant':'Radausführung','tire_conditions':'Reifenbezogene Auflagen',
          'row_conditions':'Auflagen und Hinweise','axis_header':'Achsen laut Tabellenkopf',
          'axle_condition_57F':'Achse laut Auflage 57F'}
TIRE = re.compile(r'(?<!\d)\d{3}\s*/\s*\d{2}\s*(?:ZR|R)\s*\d{2}', re.I)
SCHEMA = """
CREATE TABLE web_document(
 id TEXT PRIMARY KEY REFERENCES document(hash), name TEXT NOT NULL, family TEXT NOT NULL,
 wheel_text TEXT NOT NULL);
CREATE TABLE web_application(
 id TEXT PRIMARY KEY,document TEXT NOT NULL REFERENCES web_document,row_index INTEGER NOT NULL,
 table_id TEXT NOT NULL, page INTEGER NOT NULL,vehicle TEXT NOT NULL,tire TEXT NOT NULL,
 search TEXT NOT NULL, UNIQUE(table_id,row_index),
 FOREIGN KEY(table_id,row_index) REFERENCES application_decision,
 FOREIGN KEY(document,page) REFERENCES page(document,number));
CREATE TABLE web_tire(
 application TEXT NOT NULL REFERENCES web_application, size TEXT NOT NULL,PRIMARY KEY(application,size));
CREATE INDEX web_tire_size ON web_tire(size,application);
CREATE INDEX web_document_apps ON web_application(document,page,row_index);
CREATE TABLE web_document_wheel_source(
 document TEXT REFERENCES web_document, page INTEGER, line INTEGER, block TEXT REFERENCES block(id),
 PRIMARY KEY(document,page,line),FOREIGN KEY(document,page) REFERENCES page(document,number));
"""


def connect(path=DB):
    db = sqlite3.connect(path.resolve().as_uri()+'?mode=ro', uri=True)
    db.row_factory = sqlite3.Row
    if path.resolve() == DB.resolve() and WORKSHEET_AUDIT.is_file():
        try:
            db.execute('ATTACH DATABASE ? AS worksheet_audit', (WORKSHEET_AUDIT.as_uri()+'?mode=ro',))
        except sqlite3.Error:
            db.close()
            raise
    schema_worksheet.attach_views(db)
    return db


def build():
    working = DB.with_suffix('.building.sqlite')
    if working.exists():
        raise SystemExit(f'Unfinished build exists: {working}')
    with closing(connect(SOURCE)) as source, closing(sqlite3.connect(working)) as db:
        source.backup(db)
        db.row_factory = sqlite3.Row
        db.execute('PRAGMA foreign_keys=ON')
        db.executescript(SCHEMA)
        with db:
            for doc in db.execute("""SELECT d.hash,d.path,coalesce(min(f.folder),'') AS family
                 FROM document d LEFT JOIN sample_file f ON f.document=d.hash GROUP BY d.hash"""):
                name=Path(doc['path']).name
                wheel=list(db.execute("""SELECT * FROM block WHERE document=? AND page=1
                     AND kind NOT LIKE 'ocr_%' AND (raw LIKE '%Radtyp:%' OR raw LIKE '%Prüfgegenstand%Sonderrad%'
                     OR raw LIKE '%Radgröße nach Norm%' OR raw LIKE '%Raddimension%') ORDER BY seq LIMIT 8""",(doc['hash'],)))
                db.execute('INSERT INTO web_document VALUES(?,?,?,?)',
                           (doc['hash'],name,doc['family'],' '.join(r['raw'].strip() for r in wheel)))
                db.executemany('INSERT INTO web_document_wheel_source VALUES(?,?,?,?)',
                               [(doc['hash'],r['page'],r['seq'],r['id']) for r in wheel])
            for r in db.execute("""SELECT a.*,d.name,d.family,d.wheel_text FROM application_decision a
                 JOIN web_document d ON d.id=a.document ORDER BY a.document,a.page,a.row_index"""):
                values=dict(db.execute('SELECT field,literal FROM application_evidence WHERE table_id=? AND row_index=?',
                                       (r['table_id'],r['row_index'])))
                vehicle=' · '.join(' '.join(values.get(k,'').split()) for k in
                    ('vehicle_group','trade_name','vehicle_type','type_approval') if values.get(k))
                tire=values.get('tire') or values['tire_with_conditions']
                key=sha256(f"{r['table_id']}:{r['row_index']}".encode()).hexdigest()
                search=' '.join([vehicle,tire,r['wheel_text'],r['name'],r['family'],*values.values()]).casefold()
                db.execute('INSERT INTO web_application VALUES(?,?,?,?,?,?,?,?)',
                           (key,r['document'],r['row_index'],r['table_id'],r['page'],vehicle,tire,search))
                sizes={re.sub(r'\s+','',x.group().upper()) for x in TIRE.finditer(tire)}
                db.executemany('INSERT INTO web_tire VALUES(?,?)',[(key,size) for size in sorted(sizes)])
        assert db.execute('SELECT count(*) FROM web_application').fetchone()[0]==1817
        assert db.execute('SELECT count(*) FROM web_document').fetchone()[0]==54
        assert db.execute("SELECT count(*) FROM web_document WHERE name LIKE '%55571%'").fetchone()[0]==0
        assert db.execute("SELECT count(*) FROM web_application a WHERE NOT EXISTS(SELECT 1 FROM web_tire t WHERE t.application=a.id)").fetchone()[0]==0
        assert not db.execute('PRAGMA foreign_key_check').fetchall()
        assert db.execute('PRAGMA integrity_check').fetchone()[0]=='ok'
        build_worksheet_tables(db)
    working.replace(DB)


def e(value):
    return escape('' if value is None else str(value),quote=True)


def link(doc,page,lines='[]',bbox=None):
    nums=json.loads(lines) if isinstance(lines,str) else lines
    anchor=f'#line-{nums[0]}' if nums else ''
    region=''
    if bbox:
        box=json.loads(bbox) if isinstance(bbox,str) else bbox
        if isinstance(box,list) and len(box)==4:
            region=','.join(map(str,box))
            anchor='#seitenbereich'
    ids=','.join(map(str,nums))
    query=urlencode({'zeilen':ids,'bereich':region,'nachweis':signature(doc,page,ids,region)})
    return f'<a class="quelle-link" href="{ROUTE}/quelle/{doc}/{page}?{e(query)}{anchor}">Quelle</a>'


def frame(title,body):
    return f"""<!doctype html><html lang="de"><meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>{e(title)} · Eintragbar</title><link rel="stylesheet" href="/style.css"><link rel="stylesheet" href="/fonts.css"><link rel="stylesheet" href="/sample.css">
    <style>
    .catalog{{max-width:1050px;padding-block:30px}} .catalog section{{margin-bottom:20px}}
    .catalog .finder{{padding-bottom:20px}} .catalog .status{{margin:0 0 20px}}
    .catalog table{{overflow-wrap:anywhere}} .catalog td{{font-size:13px}}
    .catalog .literal{{white-space:pre-line;overflow-wrap:anywhere}} .catalog li{{margin-bottom:9px}}
    .catalog :target{{background:#fce9a9;scroll-margin-top:20px}}
    .source-document{{position:relative;width:100%;max-width:900px;margin:0;background:white}}
    .source-document img{{display:block;width:100%;height:auto}}
    .source-marker{{position:absolute;box-sizing:border-box;outline:2px solid #d45112;background:#ffa94d22;pointer-events:none;scroll-margin-top:30vh}}
    .source-marker:target{{background:#ffa94d33}}
    .catalog .document-facts dd{{padding-bottom:5px}}
    </style>
    <header><div class="wrap topbar"><a class="brand" href="/">eintragbar.</a>
    <a href="{ROUTE}">Gutachten-Datenbank</a></div></header>
    <main class="wrap catalog">{body}</main></html>""".encode()


def listing(db,args):
    q=args.get('q',[''])[0][:180].strip()
    tyre=args.get('reifen',[''])[0][:24].strip().upper().replace(' ','')
    doc=args.get('dokument',[''])[0][:64]
    page=int(args.get('seite',['1'])[0]) if re.fullmatch(r'\d{1,3}',args.get('seite',['1'])[0]) else 1
    page=max(1,page)
    filters,params=[],[]
    for word in q.casefold().split():
        filters.append('instr(a.search,?)>0')
        params.append(word)
    if tyre:
        filters.append('EXISTS(SELECT 1 FROM web_tire t WHERE t.application=a.id AND t.size=?)')
        params.append(tyre)
    if doc:
        filters.append('a.document=?')
        params.append(doc)
    where=' WHERE '+' AND '.join(filters) if filters else ''
    total=db.execute('SELECT count(*) FROM web_application a'+where,params).fetchone()[0]
    rows=db.execute("""SELECT a.*,d.name FROM web_application a JOIN web_document d ON d.id=a.document"""
                    +where+' ORDER BY d.family,d.name,a.page,a.row_index LIMIT 40 OFFSET ?',(*params,(page-1)*40))
    options=''.join(f'<option value="{d[0]}"{" selected" if doc==d[0] else ""}>{e(d[1])}</option>'
                    for d in db.execute("""SELECT DISTINCT d.id,d.name FROM web_document d JOIN web_application a
                    ON a.document=d.id ORDER BY d.name,d.id"""))
    table=''.join(f'<tr><td><a href="{ROUTE}/fall/{r["id"]}">{e(r["vehicle"])}</a></td>'
                  f'<td>{e(" ".join(r["tire"].split()))}</td><td>{e(r["name"])} · S. {r["page"]}</td></tr>' for r in rows)
    nav=[]
    for number,label in ((page-1,'Zurück'),(page+1,'Weiter')):
        if 1<=number<=max(1,(total+39)//40):
            url=urlencode(dict(q=q,reifen=tyre,dokument=doc,seite=number))
            nav.append(f'<a class="button ghost" href="{ROUTE}?{e(url)}">{label}</a>')
    return frame('Gutachten-Datenbank',f"""<p class="eyebrow">QUELLENKATALOG · RAD UND REIFEN</p>
    <h1>Gutachten-Datenbank</h1><p>54 Dokumente · 422 PDF-Seiten · {db.execute("SELECT count(*) FROM web_application").fetchone()[0]:,} Quellzeilen</p>
    <div class="status">Prüfansicht. Anwendungen, Auflagen und offene Achsangaben bleiben am Original überprüfbar.</div>
    <section class="finder"><form method="get" action="{ROUTE}">
    <div class="filters"><div><label for="q">Fahrzeug, Feld K oder Rad</label>
    <input id="q" name="q" value="{e(q)}" placeholder="z. B. AUDI oder OSA7"></div>
    <div><label for="reifen">Reifengröße</label><input id="reifen" name="reifen" value="{e(tyre)}" placeholder="215/60R17"></div>
    <div><label for="dokument">Dokument</label><select id="dokument" name="dokument"><option value="">Alle</option>{options}</select></div>
    <div><button class="button" type="submit">Suchen</button></div></div></form></section>
    <p>{total} Treffer · Seite {page}</p>
    <div class="sheet table-wrap"><table><thead><tr><th>Fahrzeug laut Quelle</th><th>Reifen</th><th>Dokument</th></tr></thead>
    <tbody>{table}</tbody></table></div><p>{' '.join(nav)}</p>""")


def detail(db,case):
    restored=schema_worksheet.new_detail(db,case)
    if restored is not None:
        return restored
    r=db.execute("""SELECT a.*,d.name,d.wheel_text,x.workshop_note,x.conditional_evidence,
         o.workshop_note AS latest_note FROM web_application a JOIN web_document d ON d.id=a.document
         JOIN scoped_workshop_axis_note x USING(table_id,row_index)
         LEFT JOIN axle_workshop_review o USING(table_id,row_index) WHERE a.id=?""",(case,)).fetchone()
    if not r:
        return None
    key=r['table_id'],r['row_index']
    fields=[]
    summary=[]
    for x in db.execute('SELECT * FROM application_evidence WHERE table_id=? AND row_index=? ORDER BY field',key):
        if x['field'] in ('vehicle_type','vehicle_group','trade_name','type_approval','power','tire','tire_with_conditions','wheel_size','wheel_variant'):
            summary.append(f'<div><dt>{e(LABELS.get(x["field"],x["field"]))}</dt><dd>{e(x["literal"])} {link(x["document"],x["page"],x["lines"],x["bbox"])}</dd></div>')
        fields.append(f'<dt>{e(LABELS.get(x["field"],x["field"]))}</dt><dd class="literal">{e(x["literal"] or "Leere Quellenzelle")} '
                      f'{link(x["document"],x["page"],x["lines"],x["bbox"])}</dd>')
    wheel=[]
    for x in db.execute("""SELECT b.* FROM web_document_wheel_source w JOIN block b ON b.id=w.block
                            WHERE w.document=? ORDER BY b.seq""",(r['document'],)):
        wheel.append(f'<li>{e(x["raw"])} {link(x["document"],x["page"],[x["seq"]])}</li>')
    audits, type_torques, audit_sources = worksheet_audit.read_case(db, case)
    audit_torque = worksheet_audit.torque_section(audits.get('mounting_torque'), type_torques, audit_sources, e, link)
    axle_note = worksheet_audit.axle_section(audits.get('mounting_axle'), audit_sources, e, link)
    if not axle_note:
        axle_note = e(r['latest_note'] or r['workshop_note'])
    technical_wheel,torque,legend=render_sheet_evidence(db,r,e,link)
    schema_badge=schema_worksheet.source_badge(db,case,e,link)
    sheet_badge=badge(db,r,e,link) if schema_badge is None else schema_badge
    torque = audit_torque or torque
    torque = schema_worksheet.proven_torque_section(db,case,e,link) or torque
    torque += schema_worksheet.fastener_table(db,case,e,link)
    import torque_followup
    torque += torque_followup.review_note(db,case,e,link)
    if audit_torque:
        torque += mazda_worksheet.torque_scope(db,case,e,link)
    conditions=[]
    table_review_available=db.execute("SELECT 1 FROM sqlite_master WHERE name='web_condition_table_review'").fetchone()
    for x in db.execute("""SELECT c.*,s.state AS review_state,s.definition_ids,s.qualifier_value FROM application_condition_review c
         LEFT JOIN scoped_reference_decision s USING(table_id,row_index,field,code)
         WHERE c.table_id=? AND c.row_index=? ORDER BY c.field,c.code""",key):
        defs=json.loads(x['definitions'])
        if x['definition_ids']:
            defs=[dict(z,lines=json.loads(z['source_lines'])) for z in db.execute(
                'SELECT * FROM scoped_definition WHERE id IN (SELECT value FROM json_each(?))',(x['definition_ids'],))]
        cell=db.execute('SELECT document,page,lines,bbox FROM application_evidence WHERE table_id=? AND row_index=? AND field=?',
                        (*key,x['field'])).fetchone()
        texts=[f'<p>Aufruf in der Tabellenzelle · {link(cell["document"],cell["page"],cell["lines"],cell["bbox"])}</p>'] if cell else []
        table_conditions=[]
        if table_review_available:
            table_conditions=list(db.execute("""SELECT * FROM web_condition_table_review
                WHERE table_id=? AND row_index=? AND field=? AND code=?""",(*key,x['field'],x['code'])))
        for t in table_conditions:
            texts.append(f'<p class="literal">{e(t["literal"])} {link(t["document"],t["page"],t["source_lines"])}</p>'
                         f'<p>Vorder-/Hinterachstabelle · {link(t["document"],t["page"],[t["header_line"]])}. '
                         'Anwendung der Kombination anhand der Fahrzeugzeile und beider Reifengrößen prüfen.</p>')
        if not defs and not x['qualifier_value'] and not table_conditions:
            texts.append('<p>Kein eindeutiger Wortlaut zugeordnet. Verknüpfte Quellen prüfen.</p>')
        for z in defs:
            texts.append(f'<p class="literal">{e(z.get("literal"))} {link(z["document"],z["page"],z.get("lines",[]))}</p>')
            if z.get('id') and x['definition_ids']:
                y=db.execute('SELECT * FROM scoped_definition_continuation WHERE id=?',(z['id'],)).fetchone()
                if y:
                    texts.append(f'<p class="literal">{e(y["literal"])} {link(y["document"],y["page"],y["lines"])}</p>')
            if z.get('continuation'):
                y=z['continuation']
                texts.append(link(z['document'],y['page'],y['lines']))
        if x['qualifier_value'] and x['qualifier_value']!='null':
            texts.append(f'<p>Wert oder Fahrzeugmerkmal im Quellfeld: {e(x["qualifier_value"])}</p>')
        conditions.append(f'<li class="condition"><span class="code">{e(x["code"])}</span><div><div class="category">{e(LABELS.get(x["field"],x["field"]))}</div>'
                          f'{"".join(texts) or "<p>Siehe Quellenzelle und verknüpfte Tabellen.</p>"}</div></li>')
    reviewed = mazda_worksheet.reviewed_conditions(db,case,e,link)
    if reviewed is not None:
        conditions = reviewed
    canonical=schema_worksheet.conditions(db,case,e,link)
    if canonical is not None:
        conditions=canonical
    schema_section=schema_worksheet.alignment_section(db,case,e,link)
    extras=[]
    for x in db.execute("""SELECT s.*,a.relation FROM axle_row_source a JOIN axle_review_source s ON s.id=a.source_id
                           WHERE a.table_id=? AND a.row_index=? ORDER BY s.document,s.page,s.id""",key):
        if audits.get('mounting_axle') and x['relation'] in (
                'brake_dependent_axle_exclusion', 'row_bound_awd_mixed_size_rule'):
            continue
        extras.append(f'<li class="literal">{e(x["literal"])} {link(x["document"],x["page"],x["lines"])}</li>')
    for x in json.loads(r['conditional_evidence']):
        extras.append(f'<li>{e(x["tire"])} · {"Vorderachse" if x["axle"]=="front" else "Hinterachse"}'
                      f' · nur in der Kombination {e(x["code"])} {link(x["document"],x["page"],[x["line"]])}</li>')
    for x in db.execute("""SELECT f.* FROM fastener_row_binding a JOIN fastener_source_row f USING(document,page,line)
                           WHERE a.table_id=? AND a.row_index=?""",key):
        extras.append(f'<li>{e(x["literal"])} {link(x["document"],x["page"],[x["line"]])}</li>')
    for relation,table in [('rework_profile_binding','rework_profile_value'),('rework_coordinate_binding','rework_coordinate_range')]:
        for x in db.execute(f"""SELECT p.* FROM {relation} a JOIN {table} p
           ON p.table_id=a.profile_table_id AND p.row_index=a.profile_row WHERE a.table_id=? AND a.row_index=?""",key):
            cell=json.loads(x['sources'])
            lines=sorted({n for c in cell for n in c['lines']})
            raw=' · '.join(c['literal'] for c in cell)
            extras.append(f'<li>Radhausprofil {e(raw)} {link(x["document"],x["page"],lines)}</li>')
    return frame(r['vehicle'],f"""<p><a href="{ROUTE}">← Zur Suche</a></p><article class="sheet">
    <div class="sheet-title"><p class="eyebrow">QUELLZEILE · {e(r['name'])}</p><h1>{e(r['vehicle'])}</h1></div>
    {sheet_badge}<div class="status"><b>Werkstattprüfung</b>{axle_note}</div><dl class="specs">{''.join(summary)}</dl>
    <section class="sheet-section"><h2>Befestigungsteile und Anzugsmoment</h2>{torque}</section>
    <section class="sheet-section"><h2>Zentrierringe und Nabenbohrung</h2><p>Ausführungen laut Dokument. Zuordnung zur gewählten Anwendung prüfen.</p>{variants(db,r["document"],e,link)}{schema_worksheet.technical_table(db,r["document"],e,link)}</section>
    <section class="sheet-section"><h2>Radangaben im Dokument</h2><p>Dokumentebene. Die konkrete Radausführung anhand der Quellzeile prüfen.</p>
    {technical_wheel}<details><summary>Dokumentkopf und Radangaben im Wortlaut</summary><ul>{''.join(wheel)}</ul></details></section>
    <section class="sheet-section"><h2>Abkürzungen</h2><dl class="document-facts">{legend}</dl>
      <p>Auflagencodes und ihr belegter Wortlaut folgen im nächsten Abschnitt.</p></section>
    {schema_section}
    <section class="sheet-section"><h2>Auflagen und Hinweise <span class="condition-count">· {len(conditions)}</span></h2><ul class="condition-list">{''.join(conditions)}</ul></section>
    <section class="sheet-section"><h2>Verknüpfte Quellen und Werkstattangaben</h2><ul>{''.join(extras)}</ul></section>
    <section class="sheet-section"><h2>Allgemeine Hinweise des Gutachtens</h2>{general_notes(db,r["document"],e,link)}{schema_worksheet.general_note_section(db,r["document"],e,link)}{speed_table(db,r["document"],e,link)}</section>
    <section class="sheet-section"><h2>Quelle</h2>{source_footer(db,r,e,link,ROUTE)}
      <details><summary>Anwendung · Quellenzellen</summary><dl class="document-facts">{''.join(fields)}</dl></details></section>
    <div class="sheet-actions"><button class="button" data-sheet-action="preview">Druckansicht öffnen</button>
      <button class="button ghost" data-sheet-action="print">Jetzt drucken</button>
      <button class="button ghost" data-sheet-action="copy">Auftragsblatt als Text kopieren</button>
      <span role="status" id="sheet-action-status"></span></div>
    </article>""")


def source_page(db,doc,page,args):
    return source_excerpt(db,doc,page,args,e,frame,ROUTE)


class Handler(wheel_http.Handler):
    def send(self,data,content_type='application/json; charset=utf-8',status=200):
        if not self.path.startswith(ROUTE):
            return super().send(data,content_type,status)
        if not isinstance(data,bytes):
            data=json.dumps(data,ensure_ascii=False).encode()
        self.send_response(status)
        self.send_header('Content-Type',content_type)
        self.send_header('Content-Length',str(len(data)))
        self.send_header('X-Content-Type-Options','nosniff')
        self.send_header('Content-Security-Policy',"default-src 'self'; img-src 'self' data:; style-src 'self' 'unsafe-inline'; form-action 'self'; frame-ancestors 'none'")
        self.send_header('Cache-Control','no-store')
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        if self.headers.get('Host') not in (f'127.0.0.1:{self.server.server_port}',f'localhost:{self.server.server_port}'):
            return self.send({'error':'Ungültiger Host'},status=400)
        url=urlsplit(self.path)
        if url.path in ('/','/index.html'):
            from sample_workshop import page,prepare
            with closing(connect()) as db:
                return self.send(page(db,prepare(db),parse_qs(url.query)),'text/html; charset=utf-8')
        if not url.path.startswith(ROUTE):
            return super().do_GET()
        with closing(connect()) as db:
            body=None
            mime='text/html; charset=utf-8'
            if url.path in (ROUTE,ROUTE+'/'):
                body=listing(db,parse_qs(url.query))
            elif m:=re.fullmatch(ROUTE+r'/fall/([0-9a-f]{64})',url.path):
                body=detail(db,m[1])
            elif m:=re.fullmatch(ROUTE+r'/quelle/([0-9a-f]{64})/([1-9]\d{0,3})',url.path):
                body=source_page(db,m[1],int(m[2]),parse_qs(url.query))
            if body is None:
                return self.send(frame('Nicht gefunden','<h1>Quelle oder Fall nicht gefunden</h1>'),'text/html; charset=utf-8',404)
            self.send(body,mime)


def serve():
    if not DB.is_file():
        raise SystemExit('Run catalog.py build first.')
    with ThreadingHTTPServer(('127.0.0.1',8792),Handler) as server:
        print(f'http://127.0.0.1:{server.server_port}/',flush=True)
        server.serve_forever()


if __name__=='__main__':
    if sys.argv[1:]==['build']:
        build()
    elif not sys.argv[1:]:
        serve()
    else:
        raise SystemExit('Usage: catalog.py [build]')








