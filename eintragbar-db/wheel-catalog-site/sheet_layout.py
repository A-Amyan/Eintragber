"""Worksheet layout helpers. Values are read from the sample's cited cells."""
import json
import re

from source_excerpt import manufacturer_url


def variants(db,doc,esc,link):
    output=[]
    for table, in db.execute('SELECT id FROM category_table WHERE document=? AND page=1 ORDER BY bbox',(doc,)):
        rows={}
        for r in db.execute("""SELECT s.row_index,s.col_index,c.* FROM table_slot_verification s
          LEFT JOIN table_cell_verification c ON c.cell_id=s.owner_cell_id
          WHERE s.table_id=? ORDER BY s.row_index,s.col_index""",(table,)):
            rows.setdefault(r['row_index'],[]).append(r)
        head=rows.get(0,[])
        headings=[(r['raw'] or '').replace('-\n','').replace('\n',' ') for r in head]
        signature=''.join(headings).lower().replace(' ','')
        if not ('ausführung' in signature and 'radlast' in signature and ('mittenloch' in signature or 'zentrierring' in signature)):
            continue
        def td(r):
            raw=esc(r['raw'] or '—')
            if r['cell_id']:
                raw+=f'<small class="sheet-ref">{link(doc,1,r["lines"],r["bbox"])}</small>'
            return f'<td>{raw}</td>'
        output.append('<div class="table-wrap"><table class="source-table"><thead><tr>'+
                      ''.join(f'<th>{esc(h or "—")}</th>' for h in headings)+'</tr></thead><tbody>'+
                      ''.join('<tr>'+''.join(td(r) for r in rs)+'</tr>' for i,rs in rows.items() if i)+
                      '</tbody></table></div>')
    return ''.join(output) or '<p>Keine separat erkannte Ausführungstabelle. Radangaben und Original prüfen.</p>'


def general_notes(db,doc,esc,link):
    items=[]
    for sibling, in db.execute("""SELECT DISTINCT reviewed_document FROM axle_related_document
       WHERE application_document=? AND relation='general_notes_exact_report_authorization_date_wheel_type'""",(doc,)):
        lines=list(db.execute("""SELECT seq,raw FROM block WHERE document=? AND page=1 AND kind NOT LIKE 'ocr_%'
           AND trim(raw)<>'' ORDER BY seq""",(sibling,)))
        headings={'Wuchtgewichte','Allgemeine Reifenhinweise','Ersatzrad','Allgemeine Radhinweise'}
        section=None
        content=[]
        for r in lines:
            text=re.sub(r'^\s*(?:[0-9§*]{1,4})\s+(?=[A-Za-zÄÖÜäöü])','',r['raw'].strip())
            if text in headings or 'Benannt unter der Registriernummer' in text or ('TÜV AUSTRIA GMBH' in text and 'RÄDER' in text):
                if section and content:
                    items.append(f'<div class="general-item"><b>{esc(section)}</b><p>{esc(" ".join(x[0] for x in content))} {link(sibling,1,[x[1] for x in content])}</p></div>')
                section=text if text in headings else None
                content=[]
            elif section and len(text)>2:
                content.append((text,r['seq']))
        if section and content:
            items.append(f'<div class="general-item"><b>{esc(section)}</b><p>{esc(" ".join(x[0] for x in content))} {link(sibling,1,[x[1] for x in content])}</p></div>')
    return ''.join(items) or '<p>Kein separates Blatt mit allgemeinen Hinweisen für diese Anlage zugeordnet. Hinweise und Originalquellen unten prüfen.</p>'


def source_footer(db,case,esc,link,route):
    doc=case['document']
    entries=[]
    for r in db.execute("""SELECT seq,raw FROM block WHERE document=? AND page=1
       AND kind NOT LIKE 'ocr_%' AND seq<=18 ORDER BY seq""",(doc,)):
        raw=r['raw'].strip()
        if re.search(r'^(?:Gutachten|Nummer|ANLAGE:|zur Erteilung|Hersteller|Prüfgegenstand)',raw,re.I):
            entries.append(f'<li>{esc(raw)} · {link(doc,1,[r["seq"]])}</li>')
    family=db.execute('SELECT family FROM web_document WHERE id=?',(doc,)).fetchone()[0]
    url=manufacturer_url(family)
    external=f'<a href="{url}" rel="noopener noreferrer">Gutachten beim Hersteller suchen ↗</a>' if url else 'Herstellerlink noch offen.'
    return (f'<p><strong>{esc(case["name"])}</strong> · PDF-Seite {case["page"]} · {external}</p>'
            '<ul>'+''.join(entries)+'</ul>')

