"""Read-only presentation of the 363-case torque/source follow-up."""
import json
def row(db,app):
    if not any(r[1]=='worksheet_audit' for r in db.execute('PRAGMA database_list')):return None
    if not db.execute("SELECT 1 FROM worksheet_audit.sqlite_master WHERE name='torque_followup_review'").fetchone():return None
    return db.execute('SELECT * FROM worksheet_audit.torque_followup_review WHERE application=?',(app,)).fetchone()
def resolved(db,app):
    r=row(db,app);return bool(r and r['status'].startswith('resolved'))
def numeric(db,app,esc,link):
    r=row(db,app)
    if not r or not r['status'].startswith('resolved'):return ''
    from schema_worksheet import references
    candidates=json.loads(r['candidates'])
    proof=[p for c in candidates if c['match_state']=='applicable' for p in c['sources']]
    text=f'{r["selected_nm"]:g} Nm' if r['selected_nm'] is not None else 'Typbezogene Drehmomente'
    out=[f'<div data-torque-followup="resolved"><p><strong>{esc(text)}</strong> {references(proof,link)}</p><p>{esc(r["note_de"])}</p>']
    for typ,scope in sorted(json.loads(r['type_values']).items()):
        out.append(f'<p>Fahrzeugtyp {esc(typ)}: {esc(", ".join(str(v)+" Nm" for v in scope["proven"]))} {references([p for c in candidates if typ in c["matching_types"] and c["match_state"]=="applicable" for p in c["sources"]],link)}</p>')
    out.append('</div>')
    return ''.join(out)
def review_note(db,app,esc,link):
    r=row(db,app)
    if not r:return ''
    from schema_worksheet import references
    out=[]
    if not r['status'].startswith('resolved'):
        out.append(f'<div class="open-notice" data-torque-followup="unresolved"><strong>Nachprüfung des Anzugsmoments:</strong> {esc(r["note_de"])} {references(json.loads(r["evidence"])[:6],link)}</div>')
    candidates=json.loads(r['candidates'])
    if candidates:
        labels={'applicable':'Für den gedruckten Zeilenbereich belegt','excluded':'Durch Zeilenbedingung ausgeschlossen','unknown':'Zusatzbedingung nicht vollständig zugeordnet'}
        out.append('<details data-torque-followup-evidence="source"><summary>Nachprüfung · Typen, Bedingungen und Befestigungsteile</summary><table class="source-table"><thead><tr><th>Wert</th><th>Typ und Bedingung</th><th>Zuordnung</th></tr></thead><tbody>')
        for c in candidates:
            scope=', '.join(c['matching_types'])+' · '+c['qualification']
            out.append(f'<tr data-candidate-match="{esc(c["match_state"])}"><td>{c["value_nm"]} Nm {references(c["sources"],link)}</td><td>{esc(scope)}</td><td>{esc(labels[c["match_state"]])}</td></tr>')
        out.append('</tbody></table>')
        if not r['status'].startswith('resolved'):
            for typ,v in sorted(json.loads(r['type_values']).items()):
                out.append(f'<p><strong>Typ {esc(typ)}:</strong> '+esc(', '.join(str(n)+' Nm' for n in v['possible']) or 'Kein vollständiger Wertbeleg')+'. '+('Mehrere Quellenwerte bleiben möglich.' if len(v['possible'])>1 else 'Vollständige Zeilenzuordnung prüfen.')+'</p>')
        # Exact row and hardware paragraphs, not a bare audit status.
        seen=set()
        for p in json.loads(r['evidence']):
            key=(p['document'],p['page'],str(p.get('lines')),p['literal'])
            if key in seen:continue
            seen.add(key)
            out.append(f'<p class="literal">{esc(p["literal"])} {references([p],link)}</p>')
        out.append('</details>')
    return ''.join(out)
def source_issue(db,issue):
    if not db.execute("SELECT 1 FROM worksheet_audit.sqlite_master WHERE name='torque_followup_source_issue'").fetchone():return issue
    r=db.execute('SELECT * FROM worksheet_audit.torque_followup_source_issue WHERE issue=?',(issue['id'],)).fetchone()
    return dict(issue,note_de=r['note_de'],sources=r['evidence']) if r else issue

