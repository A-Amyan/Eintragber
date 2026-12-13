"""Four linked selectors for the 54-document SQLite sample."""
from contextlib import closing
from http.server import ThreadingHTTPServer
import json
import re
from urllib.parse import parse_qs, urlencode, urlsplit

import catalog
import schema_worksheet

PORT = 8795
UNKNOWN = 'Nicht eindeutig im Gutachten benannt'
APPROVAL = re.compile(r'\be\d{1,2}\s*\*\s*(?:KS\s*)?\d{2,4}\s*/\s*\d+(?:/\d+)?\s*\*\s*\d+',re.I)
MAKE = re.compile(r'^(Volkswagen|VW|Audi|BMW|MINI|Škoda|Skoda|Seat|Cupra|Toyota|Lexus|Mazda|Subaru|Ford|Jaguar|Land Rover|Range Rover|Volvo|Mercedes(?:-Benz)?|Dacia|Renault|Citro[eë]n|Peugeot|Fiat|Alfa Romeo|Opel|Vauxhall|Hyundai|Kia|Mitsubishi|Suzuki|Honda|Nissan|Jeep|Aiways|Rover|Tesla|Smart|Chevrolet|Chrysler|Dodge|DS|MG)(?=\s|,|$)',re.I)
HEADER = re.compile(r'Verkaufsbezeichnung\s*:\s*(.+)',re.I)


def approval_key(value):
    national=re.fullmatch(r'[A-Za-z]\d{3}',re.sub(r'\s+','',value))
    if national:
        return 'national:'+national[0].upper()
    # Preserve the approval family and serial, ignoring the extension.
    parts=re.findall(r'[a-z]+|\d+',value.casefold())
    if len(parts)<5 or parts[0]!='e':
        return ''
    return ':'.join(str(int(x)) if x.isdigit() else x for x in parts)


def approval_matches(raw,keys):
    base=approval_key(raw)
    if not base:
        return False
    return any(base==key or base.startswith(key+':') for key in keys)


def model_label(group,trade,header,vehicle_type):
    if group:
        return group.splitlines()[0].strip()
    if trade:
        return trade.splitlines()[0].strip()
    if header:
        return header
    return vehicle_type.strip() or 'Ohne Verkaufsbezeichnung'


def prepare(db):
    result=[]
    for a in db.execute("""SELECT a.*,d.name,d.wheel_text,t.bbox FROM web_application a
                           JOIN web_document d ON d.id=a.document JOIN category_table t ON t.id=a.table_id"""):
        fields=dict(db.execute('SELECT field,literal FROM application_evidence WHERE table_id=? AND row_index=?',
                               (a['table_id'],a['row_index'])))
        fields=schema_worksheet.selector_fields(db,a['id'],fields)
        group,trade,typ=(fields.get(x,'') for x in ('vehicle_group','trade_name','vehicle_type'))
        top=json.loads(a['bbox'])[1]
        header=''
        for b in db.execute("""SELECT raw,bbox FROM block WHERE document=? AND page=?
                               AND kind NOT LIKE 'ocr_%' AND raw LIKE '%Verkaufsbezeichnung:%'
                               ORDER BY seq""",(a['document'],a['page'])):
            if json.loads(b['bbox'])[3]<=top+1 and (m:=HEADER.search(b['raw'])):
                header=m[1].strip()
        model=model_label(group,trade,header,typ)
        ann=re.search(r'ANLAGE:\s*\d+\s+(.+?)\s+Radtyp:',a['wheel_text'])
        make=None
        if ann:
            name=ann[1].strip()
            if re.match(r'BMW\b',name,re.I):
                make='BMW'
            elif name.upper()=='FUJI HEAVY':
                make='FUJI HEAVY'
            elif MAKE.match(name):
                make=MAKE.match(name)[1].upper()
        if not make and (m:=MAKE.match(model)):
            make=m[1].upper()
        if make=='VOLKSWAGEN':
            make='VW'
        if make:
            m=MAKE.match(model)
            if m and m[1].upper() in (make,'VOLKSWAGEN' if make=='VW' else make):
                model=model[m.end():].strip() or typ or model
        if not group and not trade and not header and typ:
            model='Typ '+typ.replace('\n',' / ')
        keys=[approval_key(m.group()) for m in APPROVAL.finditer(fields.get('type_approval','')+' '+group)]
        keys.extend(approval_key(v) for v in re.findall(r'(?<![A-Za-z0-9])[A-Z]\d{3}(?![A-Za-z0-9])',fields.get('type_approval','')))
        wheel=a['wheel_text'].strip()
        m=re.search(r'Radtyp:\s*(.*?)\s+Radgröße nach Norm\s*:\s*(.*?)\s+Einpre(?:ß|ss)tiefe\s*\(mm\)\s*:\s*(-?\d+)',wheel)
        if m:
            wheel=f'{m[1]} — {m[2]} ET{m[3]}'
        wheel=wheel or a['name']
        model,make,wheel=schema_worksheet.selector_identity(db,a['id'],model,make,wheel)
        result.append(dict(id=a['id'],make=make or UNKNOWN,model=model,wheel=wheel,
                           doc=a['document'],name=a['name'],page=a['page'],tire=' '.join(a['tire'].split()),keys=keys))
    return result


def options(rows,key,selected,label):
    counts={}
    for value in rows:
        v=value[key]
        counts[v]=counts.get(v,0)+1
    result=[f'<option value="">{catalog.e(label)}</option>']
    for value,n in sorted(counts.items(),key=lambda x:x[0].casefold()):
        if key=='doc':
            row=next(r for r in rows if r['doc']==value)
            text=f'{row["wheel"]} · {row["name"]}'
        elif key=='id':
            row=next(r for r in rows if r['id']==value)
            text=f'{row["tire"]} · PDF S. {row["page"]}'
        else:
            text=f'{value} ({n})'
        result.append(f'<option value="{catalog.e(value)}"{" selected" if value==selected else ""}>{catalog.e(text)}</option>')
    return ''.join(result)


def page(db,rows,query):
    def arg(k):
        return query.get(k,[''])[0][:180]
    search=arg('k')
    make,model,doc,case=(arg(k) for k in ('marke','modell','rad','fall'))
    if case and not any((make,model,doc)):
        direct=next((r for r in rows if r['id']==case),None)
        if direct:
            make,model,doc=(direct[k] for k in ('make','model','doc'))
    available=[r for r in rows if approval_matches(search,r['keys'])] if search else rows
    if search and not make:
        found_makes={r['make'] for r in available}
        if len(found_makes)==1:
            make=next(iter(found_makes))
    makes=[r for r in available if r['make']==make]
    if search and not model:
        found_models={r['model'] for r in makes}
        if len(found_models)==1:
            model=next(iter(found_models))
    models=[r for r in makes if r['model']==model]
    tyres=[r for r in models if r['doc']==doc]
    selected=next((r for r in tyres if r['id']==case),None)
    detail='<p class="none">Bitte Fahrzeugmarke, Verkaufsbezeichnung, Rad und Reifen auswählen.</p>'
    if selected:
        original=catalog.detail(db,case).decode()
        detail=original[original.index('<article'):original.index('</article>')+10]
    if search and not available:
        search_text='<p class="status" role="status">Kein Treffer für diese Grundnummer in den 54 Dokumenten. Nummer prüfen oder die Suche zurücksetzen.</p>'
    elif search:
        label=' · '+catalog.e(make) if make else ''
        search_text=f'<p class="hint" role="status"><strong>{len(available)} Quellzeilen gefunden{label}</strong>. Bitte die verbleibenden Listen auswählen.</p>'
    else:
        search_text=''
    # Previous searches do not select a wheel or open a worksheet.
    fields=[('marke','Fahrzeugmarke',options(available,'make',make,'Marke wählen')),
            ('modell','Verkaufsbezeichnung',options(makes,'model',model,'Bezeichnung wählen')),
            ('rad','Rad',options(models,'doc',doc,'Rad wählen')),
            ('fall','Reifen',options(tyres,'id',case,'Reifen wählen'))]
    selects=''.join(f'<label>{title}<select id="{name}" name="{name}">{items}</select></label>'
                    for name,title,items in fields)
    return f"""<!doctype html><html lang="de"><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Eintragbar · Gutachten-Stichprobe</title><link rel="stylesheet" href="/style.css"><link rel="stylesheet" href="/fonts.css"><link rel="stylesheet" href="/sample.css"><script defer src="/sample.js"></script>
<header><div class="wrap topbar"><a href="/" class="brand">eintragbar.</a><span>Für Werkstätten · Quellenprüfung</span></div></header>
<main class="wrap sample"><h1>Das Auftragsblatt zum Felgengutachten</h1>
<p class="intro-text">54 Gutachten und Anlagen · 422 PDF-Seiten · {format(len(rows), ',').replace(',', '.')} Quellzeilen</p>
<div class="picker"><form action="/" method="get" class="kform">
<label for="k">Genehmigungsnummer — Feld K der Zulassungsbescheinigung</label>
<div class="kline"><input id="k" name="k" value="{catalog.e(search)}" placeholder="e1*2007/46*1783*00">
<button class="button">Fahrzeug suchen</button></div>
<p class="hint">Die Grundnummer dient der Suche. Nachträge und Grenzen stehen im Auftragsblatt. <a href="/">Suche zurücksetzen</a></p>{search_text}</form>
<form id="selectors" action="/" method="get"><input type="hidden" name="k" value="{catalog.e(search)}">
<div class="sample-filters">{selects}</div><noscript><button class="button">Auswahl anwenden</button></noscript></form></div>
<p class="hint">Geprüfte Stichprobe. Offene Achsangaben und fehlende Fahrzeugbezeichnungen bleiben sichtbar. <a href="{catalog.ROUTE}">Alle Quellzeilen durchsuchen</a></p>
<div class="sample-sheet">{detail}</div></main></html>""".encode()


class Handler(catalog.Handler):
    def do_GET(self):
        if self.headers.get('Host') not in (f'127.0.0.1:{self.server.server_port}',f'localhost:{self.server.server_port}'):
            return self.send({'error':'Invalid Host'},status=400)

        url=urlsplit(self.path)
        if url.path in ('/','/index.html'):
            with closing(catalog.connect()) as db:
                content=page(db,self.server.rows,parse_qs(url.query))
            self.send_response(200)
            self.send_header('Content-Type','text/html; charset=utf-8')
            self.send_header('Content-Length',str(len(content)))
            self.send_header('Content-Security-Policy',"default-src 'self'; form-action 'self'; frame-ancestors 'none'")
            self.end_headers()
            self.wfile.write(content)
        elif url.path in ('/sample.js','/sample.css','/fonts.css'):
            data=(catalog.BASE/url.path[1:]).read_bytes()
            self.send(data,'application/javascript' if url.path.endswith('.js') else 'text/css')
        elif re.fullmatch(r'/fonts/[a-z0-9-]+\.woff2',url.path) and (catalog.BASE/url.path[1:]).is_file():
            self.send((catalog.BASE/url.path[1:]).read_bytes(),'font/woff2')
        elif url.path=='/style.css' or url.path.startswith(catalog.ROUTE):
            super().do_GET()
        else:
            self.send({'error':'Nicht gefunden'},status=404)


def main():
    import argparse
    parser=argparse.ArgumentParser(description='Run the local wheel and tyre worksheet.')
    parser.add_argument('--port',type=int,default=PORT)
    args=parser.parse_args()
    with closing(catalog.connect()) as db:rows=prepare(db)
    if not rows:raise SystemExit('Wheel dataset missing or empty. Restore the release data first.')
    with ThreadingHTTPServer(('127.0.0.1',args.port),Handler)as server:
        server.rows=rows
        print(f'http://127.0.0.1:{server.server_port}/',flush=True)
        server.serve_forever()
if __name__=='__main__':main()
