"""Render Mazda's rechecked columns, complete clauses and qualified appendices."""
from collections import defaultdict
import json

LABELS = {'vehicle_type':'Fahrzeugtyp', 'type_approval':'Betriebserlaubnis',
          'power':'Leistung laut Quellzelle', 'row_conditions':'Auflagen',
          'tire_conditions':'Auflagen zu Reifen'}


def available(db):
    if not any(row[1]=='worksheet_audit' for row in db.execute('PRAGMA database_list')):
        return False
    return db.execute("SELECT 1 FROM worksheet_audit.sqlite_master WHERE name='mazda_torque_scope'").fetchone()


def cell_link(row, link):
    return link(row['document'], row['page'], row['lines'], row['bbox'])


def fragments(evidence, document, esc, link):
    """A separate exact page region for each printed paragraph fragment."""
    pages = defaultdict(list)
    for item in evidence:
        pages[item.get('document', document), item['page']].append(item)
    out = []
    for (doc, page), items in pages.items():
        lines = [e['line'] for e in items]
        boxes = [e['bbox'] for e in items]
        box = [min(b[0] for b in boxes), min(b[1] for b in boxes),
               max(b[2] for b in boxes), max(b[3] for b in boxes)]
        literal = ' '.join(e['literal'] for e in items)
        out.append(f'<p class="literal">{esc(literal)} {link(doc,page,lines,box)}</p>')
    return ''.join(out)


def torque_scope(db, application, esc, link):
    if not available(db):
        return ''
    row = db.execute('SELECT * FROM worksheet_audit.mazda_torque_scope WHERE application=?',
                     (application,)).fetchone()
    if not row:
        return ''
    fields = json.loads(row['vehicle_selector'])
    document = fields['vehicle_type']['document']
    out = ['<div class="mazda-scope" data-mazda-torque="numeric-assignment-open">'
           '<h3>Fahrzeugausführung und Befestigungssatz</h3>']
    for field, value in fields.items():
        out.append(f'<p><strong>{LABELS[field]}:</strong> '
                   f'<span class="literal">{esc(value["literal"].replace(chr(92)+"n"," "))}</span> {cell_link(value,link)}</p>')
    out.append(f'<h3>Befestigungsteile · Auflage {esc(row["hardware_code"])}</h3>')
    out.append(fragments(json.loads(row['hardware_sources']),document,esc,link))
    out.append(f'<p class="open-notice">{esc(row["note_de"])}</p></div>')
    return ''.join(out)


def reviewed_conditions(db, application, esc, link):
    """None means this row still uses its existing catalog renderer."""
    if not available(db):
        return None
    rows = db.execute('''SELECT * FROM worksheet_audit.mazda_condition_review
                       WHERE application=? ORDER BY field,code''',(application,)).fetchall()
    if not rows:
        return None
    app = db.execute('SELECT table_id,row_index FROM web_application WHERE id=?',(application,)).fetchone()
    has_tables = db.execute("SELECT 1 FROM sqlite_master WHERE name='web_condition_table_review'").fetchone()
    out = []
    for row in rows:
        cell = json.loads(row['row_source'])
        doc = cell['document']
        texts = [f'<p>Aufruf in der Spalte {LABELS[row["field"]]} {cell_link(cell,link)}</p>',
                 fragments(json.loads(row['sources']),doc,esc,link)]
        if has_tables:
            for table in db.execute('''SELECT * FROM web_condition_table_review
                     WHERE table_id=? AND row_index=? AND field=? AND code=?''',
                     (*app,row['field'],row['code'])):
                texts.append(f'<p class="literal">{esc(table["literal"])} '
                             f'{link(table["document"],table["page"],table["source_lines"])}</p>'
                             f'<p>Vorder-/Hinterachstabelle '
                             f'{link(table["document"],table["page"],[table["header_line"]])}. '
                             'Kombination anhand der Fahrzeugzeile und beider Reifengrößen prüfen.</p>')
        for appendix in db.execute('''SELECT * FROM worksheet_audit.mazda_condition_appendix
                  WHERE application=? AND field=? AND code=? ORDER BY document,page,kind''',
                  (application,row['field'],row['code'])):
            state = appendix['scope_state']
            texts.append(f'<div class="condition-appendix" data-appendix-scope="{esc(state)}">')
            if appendix['kind'] == 'bodywork_profile':
                texts.append('<h4>Nacharbeitsprofil · Fahrzeugmerkmale abgleichen</h4>')
                texts.append(fragments(json.loads(appendix['source']),appendix['document'],esc,link))
                for value in json.loads(appendix['profile_values']):
                    width = (f' · Verbreiterung {value["widen_by_mm"]} mm'
                             if value['widen_by_mm'] is not None else '')
                    text = (f'{value["code"]}: x = {value["x_mm"]} mm · y = {value["y_mm"]} mm'
                            f'{width} · {value["axle"]}')
                    proof = value['source']
                    texts.append(f'<p>{esc(text)} '
                                 f'{link(appendix["document"],proof["page"],[proof["line"]],proof["bbox"])}</p>')
                texts.append('<p class="hint">VA/HA bezeichnet hier die Achse der Radhausarbeit. '
                             'Daraus folgt keine allgemeine Zuordnung der Reifenmontageachse.</p>')
            else:
                for proof in json.loads(appendix['source']):
                    box = proof['bbox']
                    # Drawing inventory regions are fractions of page dimensions.
                    if max(box) <= 1:
                        page = db.execute('SELECT width,height FROM page WHERE document=? AND number=?',
                                          (proof['document'],proof['page'])).fetchone()
                        box = [box[0]*page[0],box[1]*page[1],box[2]*page[0],box[3]*page[1]]
                    texts.append(f'<p>Auflagenzeichnung '
                                 f'{link(proof["document"],proof["page"],proof["lines"],box)}</p>')
            texts.append(f'<p class="{"open-notice" if state=="additional_vehicle_qualifiers_require_check" else "hint"}">'
                         f'{esc(appendix["note_de"])}</p></div>')
        out.append(f'<li class="condition" data-mazda-condition="{esc(row["field"])}:{esc(row["code"])}">'
                   f'<span class="code">{esc(row["code"])}</span><div>'
                   f'<div class="category">{LABELS[row["field"]]}</div>{"".join(texts)}</div></li>')
    return out
