"""Display Schema-aligned evidence without publishing source PDFs."""
from collections import defaultdict
import json
import re
import schema_alignment as data
import torque_followup

def available(db):
    if not any(r[1]=='worksheet_audit' for r in db.execute('PRAGMA database_list')):return False
    if not db.execute("SELECT 1 FROM worksheet_audit.sqlite_master WHERE name='schema_case'").fetchone():return False
    return bool(db.execute('SELECT 1 FROM worksheet_audit.schema_case LIMIT 1').fetchone())

def attach_views(db):
    if not available(db):return
    db.execute("""CREATE TEMP VIEW web_application AS SELECT * FROM main.web_application
      UNION ALL SELECT application,document,row_index,table_id,page,vehicle,tire,search
      FROM worksheet_audit.schema_case WHERE new_kind<>'existing'""")
    db.execute("""CREATE TEMP VIEW web_tire AS SELECT * FROM main.web_tire
      UNION SELECT v.application,json_extract(v.value,'$.size')
      FROM worksheet_audit.schema_value v JOIN worksheet_audit.schema_case c USING(application)
      WHERE c.new_kind<>'existing' AND v.field='tire_specification'""")

def selector_fields(db,application,original):
    if not available(db):return original
    case=db.execute('SELECT fields,new_kind FROM worksheet_audit.schema_case WHERE application=?',(application,)).fetchone()
    if not case:return original
    fields=original if case['new_kind']=='existing' else {k:v['literal'] for k,v in json.loads(case['fields']).items()}
    pairs=list(db.execute('SELECT * FROM worksheet_audit.schema_type_approval WHERE application=? ORDER BY ordinal',(application,)))
    if pairs:
        fields=dict(fields,vehicle_type='\n'.join(dict.fromkeys(r['vehicle_type'] for r in pairs)),
                    type_approval='\n'.join(dict.fromkeys(r['approval'] for r in pairs)))
    return fields

def selector_identity(db,application,model,make,wheel):
    if not available(db):return model,make,wheel
    row=db.execute('SELECT * FROM worksheet_audit.schema_case WHERE application=?',(application,)).fetchone()
    if row and row['new_kind']!='existing':
        model=row['model'];make=row['make'] or make
        # Decode this one known font only. The mapping is limited to its source PDF hash.
        lines=[data.norm(data.decode(r[0],row['document'])) for r in db.execute('SELECT raw FROM block WHERE document=? AND page=1 ORDER BY seq',(row['document'],))]
        typ=next((re.search(r'Radtyp:\s*(.+)',v)[1].strip() for v in lines if re.search(r'Radtyp:\s*(.+)',v)),None)
        dim=next((v.strip() for v in lines if 'Radgröße nach Norm' in v),'')
        wheel=' · '.join(v for v in [typ,dim] if v) or wheel
    return model,make,wheel

def source(proof,link):
    lines=proof.get('lines','[]')
    box=proof.get('bbox')
    if isinstance(box,str):
        try:box=json.loads(box)
        except ValueError:box=None
    if not isinstance(box,list) or len(box)!=4:box=None
    return link(proof['document'],proof['page'],lines,box)

def references(proofs,link):
    # One link per page/physical region, preserving separate continuation pages.
    pages=defaultdict(list)
    for proof in proofs:pages[proof['document'],proof['page']].append(proof)
    links=[]
    for (doc,page),items in pages.items():
        lines=sorted({n for p in items for n in (json.loads(p['lines']) if isinstance(p.get('lines'),str) else p.get('lines',[]))})
        boxes=[]
        for p in items:
            box=p.get('bbox',[])
            if isinstance(box,str):box=json.loads(box)
            if isinstance(box,list) and len(box)==4 and all(isinstance(v,(int,float)) for v in box):boxes.append(box)
        box=[min(b[0] for b in boxes),min(b[1] for b in boxes),max(b[2] for b in boxes),max(b[3] for b in boxes)] if boxes else None
        links.append(link(doc,page,lines,box))
    return ' '.join(links)

def conditions(db,application,esc,link):
    if not available(db):return None
    if db.execute('SELECT 1 FROM worksheet_audit.mazda_condition_review WHERE application=?',(application,)).fetchone():return None
    rows=list(db.execute('SELECT * FROM worksheet_audit.schema_condition WHERE application=? ORDER BY field,code',(application,)))
    if not rows:return None
    result=[]
    for row in rows:
        label={'tire_conditions':'Auflagen zu Reifen','tire_with_conditions':'Auflagen zu Reifen','row_conditions':'Auflagen'}.get(row['field'],row['field'])
        where=source(json.loads(row['row_source']),link)
        proof=references(json.loads(row['sources']),link)
        text=row['literal'] or 'Wortlaut nicht eindeutig zugeordnet; Original und Verweis prüfen.'
        qualifier=row['state']=='cited_typed_qualifier'
        drawings=[]
        case=db.execute('SELECT table_id,row_index FROM worksheet_audit.schema_case WHERE application=?',(application,)).fetchone()
        for drawing in db.execute('''SELECT f.* FROM drawing_application_reference r JOIN drawing_fact f USING(document,page,kind)
            WHERE r.table_id=? AND r.row_index=? AND r.field=? AND r.code=?''',(*case,row['field'],row['code'])):
            box=json.loads(drawing['region'])
            if max(box)<=1:
                page=db.execute('SELECT width,height FROM page WHERE document=? AND number=?',(drawing['document'],drawing['page'])).fetchone()
                box=[box[0]*page[0],box[1]*page[1],box[2]*page[0],box[3]*page[1]]
            drawings.append(f'<p>Allgemeine Auflagenzeichnung {link(drawing["document"],drawing["page"],drawing["lines"],box)}. '
                            'Sie erläutert den Auflagenbereich und ersetzt keine fahrzeugspezifische Zuordnung.</p>')
        result.append(f'<li class="condition" data-schema-condition="{esc(row["field"])}:{esc(row["code"])}">'
                      f'<span class="code">{esc(row["code"])}</span><div><div class="category">{esc(label)}</div>'
                      f'<p>{"Quellenwert" if qualifier else "Aufruf in der Quellenzelle"} {where}</p>'
                      f'<p class="literal">{esc(text)} {proof or where}</p>{"".join(drawings)}</div></li>')
    return result

def alignment_section(db,application,esc,link):
    if not available(db):return ''
    case=db.execute('SELECT * FROM worksheet_audit.schema_case WHERE application=?',(application,)).fetchone()
    if not case:return ''
    out=['<section class="sheet-section" data-schema-alignment="source-scoped"><h2>Reifenwerte und Geltungsbereich</h2>']
    pairs=list(db.execute('SELECT * FROM worksheet_audit.schema_type_approval WHERE application=? ORDER BY ordinal',(application,)))
    if pairs:
        out.append('<h3>Fahrzeugtypen und Genehmigungen aus dem Typ(en)-Block</h3><table class="source-table"><thead><tr><th>Fahrzeugtyp</th><th>Genehmigung</th></tr></thead><tbody>')
        for p in pairs:
            q=source(dict(p),link)
            out.append(f'<tr><td>{esc(p["vehicle_type"])} {q}</td><td>{esc(p["approval"])} {q}</td></tr>')
        out.append('</tbody></table><p class="hint">Der gedruckte Block gilt für die zugehörige Tabelle. Nationale Nummern bleiben Genehmigungen und werden nicht zu Fahrzeugtypen. Baureihen im Handelsnamen ersetzen diese Typ-/Genehmigungsangaben nicht.</p>')
    for issue in db.execute('SELECT * FROM worksheet_audit.schema_open_issue WHERE application=? ORDER BY kind,field,code',(application,)):
        issue=torque_followup.source_issue(db,dict(issue))
        out.append(f'<p class="open-notice" data-schema-open="{esc(issue["kind"])}"><strong>Quellenhinweis für die Werkstatt:</strong> {esc(issue["note_de"])} {references(json.loads(issue["sources"]),link)}</p>')
    values=list(db.execute('SELECT * FROM worksheet_audit.schema_value WHERE application=? AND field NOT LIKE ? ORDER BY field,ordinal',(application,'source_%')))
    tyres=[r for r in values if r['field']=='tire_specification']
    if tyres:
        out.append('<div class="table-wrap"><table class="source-table"><thead><tr><th>Reifen</th><th>Lastindex</th><th>Geschwindigkeitskennzeichen</th><th>Zusatz</th></tr></thead><tbody>')
        for row in tyres:
            v=json.loads(row['value']);q=source(dict(row),link)
            li=' / '.join(map(str,v['load_index'])) or 'Im Reifenfeld nicht angegeben'
            speed=v['speed'] or 'Im Reifenfeld nicht angegeben'
            extra=' · '.join(x for x in ['HL' if v.get('high_load') else '', 'C' if v['commercial'] else '',v.get('winter_marking') or ''] if x) or '—'
            out.append(f'<tr><td>{esc(v["size"])} {q}</td><td>{esc(li)} {q}</td><td>{esc(speed)} {q}</td><td>{esc(extra)} {q}</td></tr>')
        out.append('</tbody></table></div>')
    for row in values:
        if row['field']=='approval_extension_window':
            v=json.loads(row['value']);word='ab' if v['operator']=='gte' else 'bis einschließlich'
            out.append(f'<p class="open-notice" data-approval-window="{v["operator"]}"><strong>Genehmigungsstand beachten:</strong> {word} {esc(v["approval"])} {source(dict(row),link)}. '
                       'Grundnummer-Suche allein entscheidet diese Einschränkung nicht; den vollständigen Nachtrag im Feld K abgleichen.</p>')
        elif row['field']=='mounting_position_statement':
            out.append(f'<p data-schema-axle="conditional"><strong>Achsenangabe im Tabellenkopf:</strong> {esc(row["literal"])} {source(dict(row),link)}. Die zusätzlichen Auflagen der einzelnen Reifengröße bleiben maßgeblich.</p>')
        elif row['field']=='model_year_qualifier':
            out.append(f'<p>Modelljahr-/Facelift-Zusatz im Wortlaut: <span class="literal">{esc(row["literal"])}</span> {source(dict(row),link)}</p>')
        elif row['field']=='engine_power_kw' and json.loads(row['value'])['kind']=='list':
            v=json.loads(row['value']);out.append(f'<p><strong>Einzelne Leistungswerte:</strong> {esc(", ".join(map(str,v["values"])))} kW {source(dict(row),link)}. Keine durchgehende Leistungsspanne.</p>')
    inline=list(db.execute('SELECT * FROM worksheet_audit.schema_inline_tire WHERE application=? ORDER BY ordinal',(application,)))
    if inline:
        out.append('<h3>Reifengrößen mit ihren eigenen Auflagen</h3><p>Die Auflagen der rechten Spalte gelten zusätzlich. Die folgenden Reifencodes werden nicht auf andere Größen übertragen.</p><table class="source-table"><thead><tr><th>Reifen</th><th>Reifenbezogene Auflagen</th></tr></thead><tbody>')
        for row in inline:
            try:codes=', '.join(json.loads(row['conditions']))
            except (ValueError,TypeError):codes=row['conditions']
            q=source(dict(row),link)
            out.append(f'<tr data-inline-tire="{row["ordinal"]}"><td>{esc(row["tire"])} {q}</td><td>{esc(codes or "Keine zusätzlichen Codes in dieser Zeile")} {q}</td></tr>')
        out.append('</tbody></table>')
    mixed=list(db.execute('SELECT * FROM worksheet_audit.schema_pair_link WHERE application=? ORDER BY code,page,line',(application,)))
    matching=[r for r in mixed if r['state']=='current_size_appears_pair_other_vehicle_conditions_apply']
    if mixed:
        out.append('<h3>Gedruckte Vorder-/Hinterachskombinationen</h3>')
        if not matching:
            out.append('<p class="open-notice">Die Größe dieser Quellzeile erscheint in keiner der verknüpften Paarzeilen. Daraus keine Mischbereifung oder Montageachse ableiten.</p>')
        else:
            out.append('<table class="source-table"><thead><tr><th>Auflage</th><th>Vorderachse</th><th>Hinterachse</th></tr></thead><tbody>')
            for row in matching:
                q=references(json.loads(row['sources']),link)
                out.append(f'<tr data-tire-pair="{esc(row["code"])}"><td>{esc(row["code"])}</td><td>{esc(row["front"])} {q}</td><td>{esc(", ".join(json.loads(row["rear"])))} {q}</td></tr>')
            out.append('</tbody></table>')
            for code in dict.fromkeys(r['code'] for r in matching):
                row=next(r for r in matching if r['code']==code)
                cond=db.execute('SELECT sources FROM worksheet_audit.schema_condition WHERE application=? AND field=? AND code=?',(application,row['field'],code)).fetchone()
                out.append(f'<p class="open-notice">{esc(row["qualification"])} {references(json.loads(cond[0]),link) if cond else ""}</p>')
    if not db.execute('SELECT 1 FROM worksheet_audit.mazda_condition_review WHERE application=?',(application,)).fetchone():
        profiles=list(db.execute('''SELECT l.*,p.value,p.sources,s.selector,s.sources AS selector_sources
             FROM worksheet_audit.schema_profile_link l JOIN worksheet_audit.schema_profile_value p
             USING(document,page,code,ordinal) JOIN worksheet_audit.schema_profile_page s USING(document,page)
             WHERE l.application=? ORDER BY l.code,l.page,l.ordinal''',(application,)))
        if profiles:
            out.append('<h3>Nacharbeitsprofile und ihre Fahrzeugmerkmale</h3>')
            for row in profiles:
                selector=json.loads(row['selector']);v=json.loads(row['value'])
                context=' · '.join(k+': '+text for k,text in selector.items())
                labels={'x_mm':'x [mm]','y_mm':'y [mm]','widen_by_mm':'Aufweiten um [mm]','inspection_axle':'Achse der Radhausarbeit','from_mm':'von [mm]','to_mm':'bis [mm]','from_axis_label':'von','to_axis_label':'bis'}
                text=' · '.join(f'{labels.get(k,k)}: {value}' for k,value in v.items() if value is not None)
                out.append(f'<div data-schema-profile="{esc(row["state"])}"><p>{esc(context)} {references(json.loads(row["selector_sources"]),link)}</p>'
                           f'<p><strong>{esc(row["code"])}</strong> · {esc(text)} {references(json.loads(row["sources"]),link)}</p>'
                           f'<p class="open-notice">{esc(row["note_de"])}</p></div>')
    if db.execute("SELECT 1 FROM worksheet_audit.sqlite_master WHERE name='schema_drive_note'").fetchone():
        for r in db.execute('SELECT * FROM worksheet_audit.schema_drive_note WHERE application=?',(application,)):
            out.append(f'<p data-schema-drive="source-context"><strong>Antriebshinweis im Wortlaut:</strong> {esc(r["literal"])} {source(json.loads(r["source"]),link)}. Ausschlüsse und Alternativen im Wortlaut beachten.</p>')
    if db.execute("SELECT 1 FROM worksheet_audit.sqlite_master WHERE name='schema_document_section'").fetchone():
        sections=list(db.execute('SELECT * FROM worksheet_audit.schema_document_section WHERE document=? ORDER BY page,line',(case['document'],)))
        if sections:
            labels={'performed_tests':'Durchgeführte Prüfungen','chassis_strength_tests':'Fahrwerksfestigkeit','test_results':'Prüfergebnis im Bericht','commissioning_party':'Auftraggeber','manufacturer_label':'Herstellerangabe','wheel_load_test_report':'Radlastprüfung'}
            out.append('<details data-schema-report="source"><summary>Berichtsangaben · Auftraggeber und Prüfungen</summary><p>Berichtsebene; daraus keine zusätzliche Fahrzeug- oder Änderungsfreigabe ableiten.</p>')
            seen=set()
            for r in sections:
                key=(r['field'],data.norm(r['literal']))
                if key in seen:continue
                seen.add(key)
                out.append(f'<p><strong>{esc(labels[r["field"]])}:</strong> {esc(r["literal"])} {references(json.loads(r["sources"]),link)}</p>')
                if r['state']=='section_continuation_requires_context':out.append('<p class="open-notice">Abschnittsfortsetzung im Quellenkontext prüfen.</p>')
            out.append('</details>')
    out.append('</section>')
    return ''.join(out)

def general_note_section(db,doc,esc,link):
    if not available(db):return ''
    docs=[doc]+[r[0] for r in db.execute("SELECT DISTINCT reviewed_document FROM axle_related_document WHERE application_document=? AND relation='general_notes_exact_report_authorization_date_wheel_type'",(doc,))]
    out=[];seen=set()
    for source_doc in dict.fromkeys(docs):
        for row in db.execute('SELECT * FROM worksheet_audit.schema_general_note WHERE document=? ORDER BY page,ordinal',(source_doc,)):
            key=data.norm(row['literal'])
            if key in seen:continue
            seen.add(key)
            out.append(f'<div class="general-item" data-schema-general="source"><p>{esc(row["literal"])} {references(json.loads(row["sources"]),link)}</p></div>')
    return ''.join(out)

def source_badge(db,application,esc,link):
    if not available(db):return None
    from worksheet_tables import BODY,WORK,REQUIRED,CONDITIONAL
    found=[]
    for row in db.execute('SELECT * FROM worksheet_audit.schema_condition WHERE application=?',(application,)):
        text=data.norm(row['literal'])
        if BODY.search(text[:220]) and WORK.search(text[:260]) and REQUIRED.search(text):
            found.append((row,bool(CONDITIONAL.search(text))))
    if not found:return ''
    required=any(not conditional for _,conditional in found)
    label='Nacharbeit' if required else 'Nacharbeit prüfen'
    hint='Karosseriearbeiten laut zugeordneter Auflage erforderlich.' if required else 'Ob Karosseriearbeiten erforderlich sind, hängt vom Fahrzeugzustand und der Auflage ab.'
    refs=''.join(f'<li><b>{esc(r["code"])}</b> · {references(json.loads(r["sources"]),link)} · Zuordnung {source(json.loads(r["row_source"]),link)}</li>' for r,_ in found)
    return f'<div class="workshop-bodywork"><b class="bodywork-stamp">{label}</b><div><strong>{hint}</strong><ul>{refs}</ul></div></div>'

def technical_table(db,doc,esc,link):
    if not available(db):return ""
    rows=list(db.execute('SELECT * FROM worksheet_audit.schema_technical_value WHERE document=? ORDER BY page,table_id,row_index,field',(doc,)))
    labels={'tested_wheel_load':'Geprüfte Radlast (Prüfangabe)','permitted_wheel_load':'Zulässige Radlast laut Quellenzeile','test_rolling_circumference':'Prüf-Abrollumfang','bolt_count':'Lochzahl','centring_type':'Zentrierart','rim_size':'Radgröße','wheel_variant':'Ausführung','wheel_marking':'Kennzeichnung','centring_ring':'Zentrierring','wheel_bore':'Mittenloch','centring_ring_material':'Zentrierringwerkstoff','wheel_load':'Radlast laut Quellenzeile','rolling_circumference':'Abrollumfang','manufacturing_date':'Gültig ab Fertigdatum','offset':'Einpresstiefe','wheel_pcd':'Lochkreis','wheel_pcd_bore':'Lochkreis / Mittenloch','fastener':'Befestigungsteil','fastener_seat':'Sitzform','fastener_shank':'Schaftlänge','torque':'Anzugsmoment'}
    out=['<p>Dokument-/Ausführungsebene. Kennzeichnung und Bedingungen zur konkreten Anwendung abgleichen.</p>']
    if rows:
        out.append('<details><summary>Technische Werte mit ihrer Quellenzeile</summary><table class="source-table"><thead><tr><th>Feld</th><th>Wert</th><th>Geltung</th></tr></thead><tbody>')
        for r in rows:
            out.append(f'<tr><td>{esc(labels.get(r["field"],r["field"]))}</td><td>{esc(r["literal"])} {source(dict(r),link)}</td><td>{"Nur für die bezeichnete Ausführungs-/Prüfzeile. Zuordnung prüfen."}</td></tr>')
            structured=json.loads(r['structured'])
            if structured.get('qualification'):
                out.append(f'<tr><td colspan="3"><strong>Vorbehalt zur Prüfangabe:</strong> {esc(" ".join(v["literal"] for v in structured["qualification"]))} {references(structured["qualification"],link)}</td></tr>')
        out.append('</tbody></table></details>')
    return ''.join(out)

def torque_resolution(db,application):
    if not available(db):return None
    if not db.execute("SELECT 1 FROM worksheet_audit.sqlite_master WHERE name='schema_torque_scope_resolution'").fetchone():return None
    return db.execute('SELECT * FROM worksheet_audit.schema_torque_scope_resolution WHERE application=?',(application,)).fetchone()

def proven_torque_section(db,application,esc,link):
    if not available(db):return ''
    followup=torque_followup.numeric(db,application,esc,link)
    if followup:return followup
    row=torque_resolution(db,application)
    if row:
        proofs=json.loads(row['evidence'])
        selected=[p for p in proofs if re.search(r'\b'+format(row['selected_value_nm'],'g')+r'\s*Nm\b',p['literal'])]
        out=[f'<div data-schema-torque-bound="approval-interval"><p><strong>{row["selected_value_nm"]:g} Nm</strong> {references(selected or proofs,link)}</p>',
             f'<p>{esc(row["note_de"])} {references(proofs,link)}</p>']
        for r in db.execute("SELECT * FROM worksheet_audit.application_scope_reference WHERE application=? AND field='mounting_torque' AND role='torque_hardware_scope'",(application,)):
            out.append(f'<p class="literal">{esc(r["literal"])} {source(dict(r),link)}</p>')
        out.append('</div>');return ''.join(out)
    if not db.execute("SELECT 1 FROM worksheet_audit.sqlite_master WHERE name='schema_exact_torque'").fetchone():return ''
    row=db.execute('SELECT * FROM worksheet_audit.schema_exact_torque WHERE application=?',(application,)).fetchone()
    if not row:return ''
    proofs=json.loads(row['sources'])
    return (f'<div data-schema-torque-bound="printed-true-types"><p><strong>{row["value_nm"]:g} Nm</strong> {source(proofs[3],link)}</p>'
            f'<p>Befestigungsteile: {esc(row["hardware"])} {source(proofs[1],link)}</p>'
            f'<p>Zubehör-Kit: {esc(row["kit"])} {source(proofs[2],link)}</p>'
            f'<p>Die Befestigungszeile nennt alle Fahrzeugtypen des zugehörigen Typ(en)-Blocks. Der Wert gilt für diese gedruckten Typcodes und Befestigungsteile; Fahrzeugpapiere abgleichen. {source(proofs[0],link)} '
            f'{references(json.loads(row["type_sources"]),link)}</p></div>')

def fastener_table(db,application,esc,link):
    if not available(db) or not db.execute("SELECT 1 FROM worksheet_audit.sqlite_master WHERE name='schema_fastener_option'").fetchone():return ''
    rows=list(db.execute('SELECT * FROM worksheet_audit.schema_fastener_option WHERE application=? ORDER BY ordinal',(application,)))
    if not rows:return ''
    out=['<details><summary>Befestigungsteile · einzelne technische Merkmale</summary><div class="table-wrap"><table class="source-table"><thead><tr><th>Verweis</th><th>Art / Gewinde</th><th>Sitz</th><th>Schaftlänge</th></tr></thead><tbody>']
    for row in rows:
        v=json.loads(row['value']);q=references(json.loads(row['sources']),link)
        thread=v.get('thread',{}).get('literal') or v.get('printed_thread') or 'Im Quellenfeld nicht einzeln angegeben'
        kind={'nut':'Mutter','bolt':'Schraube'}.get(v.get('kind'),'Befestigungsteil')
        seat=v.get('printed_seat') or ('Kegel '+str(v['seat_angle_deg'])+'°' if 'seat_angle_deg' in v else
              'Kugel R'+str(v['seat_radius_mm'])+' mm' if 'seat_radius_mm' in v else
              'Kugel · Durchmesser '+str(v['seat_diameter_mm'])+' mm' if 'seat_diameter_mm' in v else 'Sitzform im Wortlaut prüfen')
        shank=v.get('printed_shank_mm') or v.get('shank_mm')
        shank=str(shank)+' mm' if shank is not None else 'Nicht einzeln angegeben'
        out.append(f'<tr><td>{esc(row["code"] or "Typzuordnung")}</td><td>{esc(kind+" · "+thread)} {q}</td><td>{esc(seat)} {q}</td><td>{esc(shank)} {q}</td></tr>')
    out.append('</tbody></table></div><p class="hint">Verweis und gedruckte Typzuordnung beachten. Gleiche Gewinde bedeuten nicht automatisch gleiche Drehmomente.</p></details>')
    return ''.join(out)

def new_detail(db,application):
    if not available(db):return None
    case=db.execute("SELECT * FROM worksheet_audit.schema_case WHERE application=? AND new_kind<>'existing'",(application,)).fetchone()
    if not case:return None
    import catalog
    esc,link=catalog.e,catalog.link
    fields=json.loads(case['fields'])
    name=db.execute('SELECT name FROM web_document WHERE id=?',(case['document'],)).fetchone()[0]
    head=[]
    for field,label in [('vehicle_type','Fahrzeugtyp'),('type_approval','Betriebserlaubnis / Feld K'),('power','Leistung'),('tire','Reifen')]:
        r=fields.get(field)
        if r:head.append(f'<div><dt>{label}</dt><dd>{esc(r["literal"])} {source(r,link)}</dd></div>')
    options=list(db.execute('SELECT * FROM worksheet_audit.schema_torque_candidate WHERE application=? ORDER BY ordinal',(application,)))
    resolution=torque_resolution(db,application)
    ambiguous=(any(r['state']!='printed_type_or_section_value' for r in options) or not options) and not resolution and not torque_followup.resolved(db,application)
    torque=[proven_torque_section(db,application,esc,link),'<p>Quellenwerte mit gedruckter Typ-/Ausführungszuordnung und zugehörigen Befestigungsteilen.</p>']
    if ambiguous:
        torque.append('<div class="open-notice" data-row-torque="open"><strong>Anzugsmoment prüfen.</strong> Mehrere Werte oder zusätzliche Fahrzeug-/Nachtragsbedingungen. Vor Montage eindeutig zuordnen; keine Auswahl aus der Typbezeichnung allein.</div>')
    if torque_followup.resolved(db,application):torque.append('<details data-torque-outgoing="reference"><summary>Weitere gedruckte Werte · nicht pauschal auf diese Zeile anwenden</summary>')
    torque.append('<table class="source-table"><thead><tr><th>Anzugsmoment</th><th>Fahrzeugtypen und Bedingungen</th></tr></thead><tbody>')
    for row in options:
        scope=', '.join(json.loads(row['vehicle_types'])) or 'gedruckter Fahrzeughersteller-Abschnitt'
        torque.append(f'<tr><td>{row["value_nm"]:g} Nm {source(dict(row),link)}</td><td>{esc(scope)} · {esc(row["qualification"])}</td></tr>')
    torque.append('</tbody></table>')
    if torque_followup.resolved(db,application):torque.append('</details>')
    torque.append(torque_followup.review_note(db,application,esc,link))
    for row in db.execute('SELECT * FROM worksheet_audit.schema_hardware WHERE application=? ORDER BY ordinal',(application,)):
        torque.append(f'<p class="literal">{esc(row["literal"])} {source(dict(row),link)}</p>')
    clauses=conditions(db,application,esc,link) or []
    specs=[]
    for row in db.execute('SELECT * FROM worksheet_audit.schema_document_fact WHERE document=? AND page=1 ORDER BY line',(case['document'],)):
        proof=dict(row,lines=json.dumps([row['line']]))
        specs.append(f'<li class="literal">{esc(row["literal"])} {source(proof,link)}</li>')
    axle='<strong>Montageachse aus dieser Quellzeile nicht eindeutig belegt.</strong> Achsbezogene Auflagen prüfen. Achsen von Radhausprofilen sind keine allgemeine Reifenmontagefreigabe.'
    body=f'''<p><a href="{catalog.ROUTE}">← Zur Suche</a></p><article class="sheet" data-schema-restored="font">
      <div class="sheet-title"><p class="eyebrow">QUELLZEILE · {esc(name)}</p><h1>{esc(case["model"] if case["model"].upper().startswith(case["make"].upper()+" ") else case["make"]+" "+case["model"])}</h1></div>
      {source_badge(db,application,esc,link)}
      <div class="status"><b>Werkstattprüfung</b>{axle} {source(fields["tire"],link)}</div>
      <dl class="specs">{"".join(head)}</dl>
      <section class="sheet-section"><h2>Befestigungsteile und Anzugsmoment</h2>{"".join(torque)}{fastener_table(db,application,esc,link)}</section>
      <section class="sheet-section"><h2>Zentrierringe und Nabenbohrung</h2>{technical_table(db,case["document"],esc,link)}</section>
      <section class="sheet-section"><h2>Radangaben im Dokument</h2><ul>{"".join(specs)}</ul></section>
      <section class="sheet-section"><h2>Abkürzungen</h2><p>Nm = Newtonmeter · kW = Kilowatt · VA/HA = Vorder-/Hinterachse. Achsenbezeichnungen immer im Kontext der jeweiligen Auflage lesen.</p></section>
      {alignment_section(db,application,esc,link)}
      <section class="sheet-section"><h2>Auflagen und Hinweise <span class="condition-count">· {len(clauses)}</span></h2><ul class="condition-list">{"".join(clauses)}</ul></section>
      <section class="sheet-section"><h2>Allgemeine Hinweise des Gutachtens</h2>{general_note_section(db,case["document"],esc,link)}</section>
      <section class="sheet-section"><h2>Quelle</h2><p>{esc(name)} · PDF-Seite {case["page"]} · <a href="https://www.oxigin.de/Gutachten/" rel="noopener noreferrer">Gutachten beim Hersteller suchen ↗</a></p></section>
      <div class="sheet-actions"><button class="button" data-sheet-action="preview">Druckansicht öffnen</button><button class="button ghost" data-sheet-action="print">Jetzt drucken</button><button class="button ghost" data-sheet-action="copy">Auftragsblatt als Text kopieren</button><span role="status" id="sheet-action-status"></span></div>
      </article>'''
    return catalog.frame(case['model'],body)
