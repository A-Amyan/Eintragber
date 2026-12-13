"""Build workshop sections from cited sample evidence."""
import json
import re

WHEEL_LINE=re.compile(r'(?:^\s*(?:\d{2}\s+)?(?:Modell|Radtyp und Ausführung|Radgröße|Zentrierart|Einpresstiefe|Einpreßtiefe|Lochkreis|Lochzahl|Mittenloch)|Radgröße nach Norm|Radtyp:)',re.I)
OXIGIN_VARIANT=re.compile(r'(?P<count>\d{1,2})/(?P<pcd>\d{2,3}(?:[,.]\d+)?)/(?P<bore>\d{2,3}(?:[,.]\d+)?)\s+(?P<offset>-?\d{1,3})\s+(?P<load>\d{2,4})\s+(?P<roll>\d{3,4})\s*$')
ABBR={'ET':'Einpresstiefe','VA':'Vorderachse','HA':'Hinterachse','Nm':'Newtonmeter',
      'kW':'Kilowatt','ABE':'Allgemeine Betriebserlaubnis','TTG':'Teiletypgenehmigung','LK':'Lochkreis',
      'HL':'High Load','M+S':'Matsch und Schnee'}


def torque_table(items):
    rows=[]
    for item in items:
        match=re.fullmatch(r'<li><strong>(.*?)</strong>(.*?)</li>',item,re.S)
        if match:
            rows.append(f'<tr><td>{match[1]}</td><td>{match[2].removeprefix(" · ")}</td></tr>')
    return ('<div class="table-wrap"><table class="source-table"><thead><tr>'
            '<th>Anzugsmoment</th><th>Zuordnung, Bedingung und Quelle</th>'
            '</tr></thead><tbody>'+''.join(rows)+'</tbody></table></div>')


def render(db,case,esc,link):
    key=case['table_id'],case['row_index']
    doc=case['document']
    wheel=[]
    seen=set()
    abbr={}
    def track(text,doc,page,lines):
        for word in ABBR:
            if word not in abbr and re.search(r'(?<![A-Za-z])'+re.escape(word)+r'(?![A-Za-z])',text):
                abbr[word]=(doc,page,lines)
    for r in db.execute("""SELECT * FROM block WHERE document=? AND page=1 AND kind NOT LIKE 'ocr_%' ORDER BY seq""",(doc,)):
        raw=r['raw'].strip()
        if raw in seen:
            continue
        match=OXIGIN_VARIANT.search(raw) if 'OXIGIN' in raw.upper() else None
        if not WHEEL_LINE.search(raw) and not match:
            continue
        seen.add(raw)
        where=link(doc,1,[r['seq']])
        wheel.append(f'<li class="literal">{esc(raw)} · {where}</li>')
        track(raw,doc,1,[r['seq']])
        if match:
            values=match.groupdict()
            for label,value in [
                ('Lochkreis',values['count']+'×'+values['pcd']),('Mittenbohrung',values['bore']+' mm'),
                ('Einpresstiefe',values['offset']+' mm'),('Radlast',values['load']+' kg'),
                ('Abrollumfang',values['roll']+' mm')]:
                wheel.append(f'<li>{label} <strong>{esc(value)}</strong> · {where}</li>')
    torques=[]
    for r in db.execute("""SELECT DISTINCT f.*,c.lines AS application_lines,c.page AS application_page
        FROM fastener_row_binding a JOIN fastener_source_row f USING(document,page,line)
        JOIN application_evidence c ON c.table_id=a.table_id AND c.row_index=a.row_index AND c.field=a.field
        WHERE a.table_id=? AND a.row_index=? ORDER BY f.code,f.page,f.line""",key):
        torques.append(f'<li><strong>{esc(format(r["torque_nm"],"g"))} Nm</strong> · {esc(r["literal"])} '
                       f'{link(r["document"],r["page"],[r["line"]])} · '
                       f'Zuordnung {link(doc,r["application_page"],r["application_lines"])}</li>')
        track('Nm',r['document'],r['page'],[r['line']])
    for r in db.execute("""SELECT page,source_lines,literal,qualifier_value FROM scoped_reference_decision
        WHERE table_id=? AND row_index=? AND state='typed_torque_qualifier'""",key):
        value=json.loads(r['qualifier_value'])
        torques.append(f'<li><strong>{esc(value["value"])} Nm</strong> · Auflagenfeld '
                       f'{link(doc,r["page"],r["source_lines"])}<div class="literal">{esc(r["literal"])}</div></li>')
        track('Nm',doc,r['page'],r['source_lines'])
    for r in db.execute("""SELECT page,lines,bbox,literal FROM application_evidence
        WHERE table_id=? AND row_index=?""",key):
        literal=r['literal']
        if not torques and re.search(r'\bAnzugsmoment\b',literal,re.I):
            match=re.search(r'\b(\d{2,3}(?:[,.]\d+)?)\s*Nm\b',literal)
            if match:
                torques.append(f'<li><strong>{esc(match[1])} Nm</strong> · '
                               f'{link(doc,r["page"],r["lines"],r["bbox"])}'
                               f'<div class="literal">{esc(literal)}</div></li>')
        track(r['literal'],doc,r['page'],r['lines'])
    conditional=[]
    available=db.execute("SELECT 1 FROM sqlite_master WHERE name='web_torque_review'").fetchone()
    if available and not torques:
        for r in db.execute('SELECT * FROM web_torque_review WHERE table_id=? AND row_index=? ORDER BY page,source_lines',key):
            typelink=link(doc,case['page'],r['type_lines']) if r['type_lines']!='[]' else ''
            item=f'<li><strong>{r["torque_nm"]} Nm</strong> · {link(doc,r["page"],r["source_lines"])}'
            if typelink:
                item+=f' · Fahrzeugtyp {esc(r["type_literal"])} {typelink}'
            item+=f'<div class="literal">{esc(r["literal"])}</div></li>'
            if r['state']=='type_match_with_open_conditions':
                conditional.append(item)
            else:
                torques.append(item)
            track('Nm',doc,r['page'],r['source_lines'])
    if not torques:
        candidates=[]
        for r in db.execute("""SELECT DISTINCT page,line,raw FROM fact_source WHERE document=? AND kind='torque'
            ORDER BY page,line""",(doc,)):
            candidates.append(f'<li class="literal">{esc(r["raw"])} · {link(doc,r["page"],[r["line"]])}</li>')
        torque_text='<p>Kein Drehmoment eindeutig dieser Quellzeile zugeordnet.</p>'
        if candidates:
            torque_text+='<details><summary>Fundstellen im Gutachten · Fahrzeugtyp und Bedingungen prüfen</summary><ul>'+''.join(candidates)+'</ul></details>'
    else:
        torque_text='<p>Quellenwerte mit ihren Bedingungen. Bei mehreren Angaben gilt die Fahrzeug- und Ausführungszuordnung.</p>'+torque_table(torques)
    if conditional:
        torque_text+='<div class="open-notice">Mehrere Werte oder zusätzliche Geltungsbedingungen. Fahrzeugausführung und Nachtrag vor Montage anhand der Quelle prüfen.</div>'+torque_table(conditional)
    legend=''.join(f'<dt>{esc(k)}</dt><dd>{esc(ABBR[k])} · Verwendung {link(*v)}</dd>' for k,v in sorted(abbr.items()))
    wheel_text='<ul>'+''.join(wheel)+'</ul>' if wheel else '<p>Keine technische Radangabe als separate Zeile erkannt.</p>'
    return wheel_text,torque_text,legend




