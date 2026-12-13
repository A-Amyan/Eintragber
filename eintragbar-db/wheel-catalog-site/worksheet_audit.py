"""Render source-linked audit results for the selected worksheet row."""
from collections import defaultdict
import json


def read_case(db, application):
    if not any(row[1] == 'worksheet_audit' for row in db.execute('PRAGMA database_list')):
        return {}, [], {}
    audits = {row['field']: row for row in db.execute(
        'SELECT * FROM worksheet_audit.application_scope_recheck WHERE application=?', (application,))}
    if not audits:
        return {}, [], {}
    torques = db.execute("""SELECT * FROM worksheet_audit.application_type_torque
                            WHERE application=? ORDER BY vehicle_type,torque_nm""", (application,)).fetchall()
    sources = defaultdict(list)
    for row in db.execute("""SELECT * FROM worksheet_audit.application_scope_reference WHERE application=?
                             ORDER BY document,page,json_extract(lines,'$[0]'),role""", (application,)):
        sources[row['field'], row['role']].append(row)
    for row in db.execute('''SELECT r.*, e.min_nm, e.max_nm, e.pdf_page, e.printed_page,
                            e.locator_kind, d.source_url, d.title, d.host_kind, d.market
                            FROM worksheet_audit.manufacturer_torque_review r
                            LEFT JOIN worksheet_audit.manufacturer_torque_evidence e ON e.id=r.evidence
                            LEFT JOIN worksheet_audit.manufacturer_torque_document d ON d.id=e.document
                            WHERE r.application=?''', (application,)):
        sources['mounting_torque', 'manufacturer_review'].append(row)
    return audits, torques, sources


def source_link(row, link):
    lines = json.loads(row['lines'])
    return link(row['document'], row['page'], lines, None if lines else row['bbox'])


def external_source(url, esc):
    from urllib.parse import urlsplit
    parsed = urlsplit(url)
    if parsed.scheme != 'https' or not parsed.hostname:
        return ''
    return (f'<a class="quelle" href="{esc(url)}" target="_blank" '
            'rel="noopener noreferrer">Quelle</a>')


def manufacturer_section(sources, esc):
    reviews = sources.get(('mounting_torque', 'manufacturer_review'), [])
    if not reviews:
        return ''
    row = reviews[0]
    result = row['result']
    heading = ('Herstellervergleich · Gutachtenwiderspruch bleibt offen'
               if result == 'gutachten_conflict_remains'
               else 'Herstellerrecherche · Zuordnung vor Montage prüfen')
    out = [f'<div class="manufacturer-torque" data-manufacturer-review="{esc(result)}">'
           f'<h3>{heading}</h3>']
    if row['evidence']:
        low, high = row['min_nm'], row['max_nm']
        value = f'{low} Nm' if low == high else f'{low}–{high} Nm'
        url = row['source_url']
        location = f'Dokumentseite {row["printed_page"]}'
        if row['pdf_page']:
            url += f'#page={row["pdf_page"]}'
            location = f'PDF S. {row["pdf_page"]} · Druckseite {row["printed_page"]}'
        elif row['locator_kind'] == 'host_transcript_page':
            url += '#:~:text=Retighten%20wheel%20securing%20bolts'
            location += ' · Seitenzählung des Spiegeltranskripts'
        out.append(f'<p class="literal"><strong>{value}</strong> {external_source(url, esc)}</p>')
        out.append(f'<p class="hint">{esc(row["title"])} · {esc(location)}</p>')
        origin = ('Herstellerunterlage auf der Website des Herstellers'
                  if row['host_kind'] == 'official_manufacturer_pdf'
                  else 'Herstellerunterlage als Spiegelkopie auf einer fremden Website')
        out.append(f'<p class="hint">{origin} · {esc(row["market"])}</p>')
    else:
        out.append('<p><strong>Kein ausreichend zugeordnetes Hersteller-Anzugsmoment belegt.</strong></p>')
    out.append(f'<p class="open-notice">{esc(row["note_de"])}</p>')
    for source in json.loads(row['additional_sources']):
        out.append(f'<p class="hint">{esc(source["title"])} {external_source(source["url"], esc)}</p>')
    out.append('</div>')
    return ''.join(out)


def torque_section(audit, torques, sources, esc, link):
    if not audit:
        return ''
    field = 'mounting_torque'
    note = audit['note_de'] if audit['state'] == 'manufacturer_torque_required' else (
        'Fahrzeugtyp und Befestigungsteile am Fahrzeug abgleichen. '
        'Bei widersprüchlichen Angaben vor der Montage die Zuordnung klären.')
    out = [f'<div class="open-notice" data-row-torque="open"><strong>Anzugsmoment prüfen.</strong> '
           f'{esc(note)}</div>']
    if audit['state'] == 'manufacturer_torque_required':
        for r in sources.get((field, 'original_hardware_instruction'), []):
            code = f'Auflage {esc(r["condition_code"])} · ' if r['condition_code'] else ''
            out.append(f'<p class="literal">{code}{esc(r["literal"])} {source_link(r, link)}</p>')
        out.append(manufacturer_section(sources, esc))
        return ''.join(out)
    types = defaultdict(list)
    for r in torques:
        types[r['vehicle_type']].append(r)
    type_sources = sources.get((field, 'printed_vehicle_type'), [])
    if type_sources:
        out.append(f'<p>Fahrzeugtypen in dieser Quellzeile {source_link(type_sources[0], link)}</p>')
    rows = []
    for vehicle_type, candidates in types.items():
        conflict = any(r['state'] == 'conflicting_for_exact_type' for r in candidates)
        values = '<br>'.join(f'{r["torque_nm"]} Nm {source_link(r, link)}' for r in candidates)
        state = 'Widerspruch im Gutachten · vor Montage klären' if conflict else 'Nur für diesen Fahrzeugtyp belegt'
        kind = 'conflict' if conflict else 'exact-type'
        rows.append(f'<tr data-torque-scope="{kind}"><th scope="row">{esc(vehicle_type)}</th>'
                    f'<td>{values}</td><td>{state}</td></tr>')
    if rows:
        out.append('<div class="table-wrap"><table class="source-table"><thead><tr>'
                   '<th scope="col">Fahrzeugtyp</th><th scope="col">Anzugsmoment laut Gutachten</th>'
                   '<th scope="col">Geltung</th></tr></thead><tbody>' + ''.join(rows) + '</tbody></table></div>')
    for r in sources.get((field, 'torque_hardware_scope'), []):
        out.append(f'<p class="literal">Befestigungsteile laut Gutachten · {esc(r["literal"])} '
                   f'{source_link(r, link)}</p>')
    out.append(manufacturer_section(sources, esc))
    return ''.join(out)


def axle_section(audit, sources, esc, link):
    if not audit:
        return ''
    field = 'mounting_axle'
    physical_row = sources[field, 'application_region'][0]
    out = [f'<strong>Montageachse nicht eindeutig belegt.</strong> {esc(audit["note_de"])} '
           f'{source_link(physical_row, link)}']
    conditions = []
    for role, label in (('brake_dependent_axle_exclusion', 'Ausschluss bei bestimmter Bremsausführung'),
                        ('row_bound_awd_mixed_size_rule', 'Auflage für Mischbereifung bei Allradantrieb')):
        for r in sources.get((field, role), []):
            code = f' · {esc(r["condition_code"])}' if r['condition_code'] else ''
            conditions.append(f'<li><strong>{label}{code}</strong><div class="literal">'
                              f'{esc(r["literal"])} {source_link(r, link)}</div></li>')
    if conditions:
        out.append('<ul>' + ''.join(conditions) + '</ul>')
    pairs = sources.get((field, 'conditional_pair_size_absent'), [])
    if pairs:
        refs = ''.join(f'<li class="literal">{esc(r["condition_code"] or "")} · {esc(r["literal"])} '
                       f'{source_link(r, link)}</li>' for r in pairs)
        out.append('<details><summary>Verglichene Vorder-/Hinterachstabellen</summary>'
                   '<p>Die Reifengröße dieser Quellzeile erscheint in keiner der verknüpften Tabellenzeilen.</p>'
                   f'<ul>{refs}</ul></details>')
    return ''.join(out)

