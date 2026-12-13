"""Recheck the frozen 363 open worksheets against source type/condition/hardware scopes."""
from collections import Counter,defaultdict
from contextlib import closing
from pathlib import Path
from hashlib import sha256
import json,re,sqlite3
import schema_alignment as a
import schema_complete_relations as rel
BASE=a.BASE
VERSION='torque-followup-2026-11-05-v1'
SQL="""
CREATE TABLE IF NOT EXISTS torque_followup_review(
 application TEXT PRIMARY KEY REFERENCES schema_case,initial_state TEXT,status TEXT,selected_nm REAL,
 type_values TEXT,reason TEXT,note_de TEXT,evidence TEXT,candidates TEXT,version TEXT);
CREATE TABLE IF NOT EXISTS torque_followup_source_issue(
 issue TEXT PRIMARY KEY,application TEXT REFERENCES schema_case,status TEXT,reason TEXT,note_de TEXT,
 evidence TEXT,checks TEXT,version TEXT);
CREATE TABLE IF NOT EXISTS torque_followup_condition_check(
 application TEXT REFERENCES schema_case,field TEXT,code TEXT,literal TEXT,numeric_nm TEXT,hardware_directive INTEGER,
 sources TEXT,row_source TEXT,state TEXT,PRIMARY KEY(application,field,code));
CREATE TABLE IF NOT EXISTS torque_followup_annex_check(
 application TEXT REFERENCES schema_case,document TEXT,page INTEGER,line INTEGER,literal TEXT,source TEXT,relation TEXT,state TEXT,
 PRIMARY KEY(application,document,page,line));
CREATE TABLE IF NOT EXISTS torque_followup_visual(
 document TEXT,page INTEGER,image_sha256 TEXT,focus TEXT,result TEXT,PRIMARY KEY(document,page,focus));
"""
def norm_type(x):return a.norm(x).replace(' ','')
def point(p):return p['page'],min(json.loads(p['lines']))
def proof_fields(fields):return [v for k,v in fields.items() if k in ('vehicle_type','vehicle_group','type_approval','row_conditions','tire_conditions','tire')]
def type_tokens(text):
    return {norm_type(t) for t in rel.split_printed_types(re.sub(r'erhöhtes\s*Anzugsmoment','',text,flags=re.I)) if t}

def source_groups(src,doc):
    rows=[rel.profile_source_line(src,r) for r in src.execute("SELECT * FROM block WHERE document=? AND kind NOT LIKE 'ocr_%' ORDER BY page,seq",(doc,))]
    sections=[];section=None;group=None;active=None;hardware_active=False
    for p in rows:
        text=a.norm(p['literal'])
        if 'Verwendungsbereich/Fz-Hersteller' in text:
            if section:section['end']=point(p)
            section=dict(start=point(p),end=(10**6,10**6),proof=p,groups=[],hardware=[])
            sections.append(section);group=None;active=None;hardware_active=False
            continue
        if not section:continue
        if 'Anzugsmoment der Befestigungsteile' in text:
            group=dict(start=point(p),rows=[]);section['groups'].append(group);active=None;hardware_active=False
        elif re.match('Verkaufsbezeichnung|Fahrzeugtyp Betriebserlaubnis|Fahrzeugtyp',text):
            group=None;active=None
        if group and (m:=re.search(r'(?:^|:\s*)(\d{2,3})\s*Nm\b(.*)',text)):
            active=dict(value_nm=int(m[1]),tail=m[2],sources=[p]);group['rows'].append(active)
            continue
        # Continuation of the selector, not arbitrary following paragraphs.
        if group and active and text and not re.search(r'^(?:Gutachten|zur Erteilung|ANLAGE|Hersteller:|Seite:|Benannt|von der|_|§|\d+$)',text):
            active['tail']+=' '+text;active['sources'].append(p)
        if not group and text.startswith('Befestigungsteile'):hardware_active=True
        if hardware_active and text and not re.search(r'^(?:Gutachten|zur Erteilung|ANLAGE|Hersteller:|Seite:|Benannt|von der|_|§|\d+$)',text):
            section['hardware'].append(p)
    for sec in sections:
        for g in sec['groups']:
            for row in g['rows']:
                m=re.search(r'für\s+Typ\s*:\s*(.*)',row['tail'])
                row['types']=sorted(type_tokens(m[1])) if m else []
                row['qualification']=row['tail'][:m.start()].strip(' :') if m else row['tail'].strip()
    return sections

def applicability(candidate,fields,types):
    q=a.norm(candidate['qualification']);row=a.norm(fields.get('row_conditions',{}).get('literal',''))
    if not q:return 'applicable','Unqualified printed type/section value.'
    if re.search(r'^\(?\s*nur\s+C-MAX\s*\)?$',q,re.I):
        return ('applicable','Exact printed Nur C-MAX restriction matches.') if re.search(r'\bNur C-MAX\b',row,re.I) else ('excluded','Row is explicitly Kuga.') if re.search(r'\bNur Kuga\b',row,re.I) else ('unknown','C-MAX restriction not proven.')
    if 'Kuga' in q:
        if re.search(r'\bNur C-MAX\b',row,re.I):return 'excluded','Row explicitly restricts C-MAX.'
        m=re.search(r'Kuga\s+(ab|bis)\s+Model[l]?jahr\s+(\d{4})',q,re.I)
        r=re.search(r'Kuga\s+(ab|bis)\s+Model[l]?jahr\s+(\d{4})',row,re.I)
        if m and r:
            lo,hi=(int(m[2]),9999) if m[1].lower()=='ab' else (0,int(m[2]))
            rlo,rhi=(int(r[2]),9999) if r[1].lower()=='ab' else (0,int(r[2]))
            return ('excluded','Disjoint printed Kuga model-year ranges.') if rhi<lo or rlo>hi else ('applicable','Printed Kuga model-year range covers the whole row.') if lo<=rlo<=rhi<=hi else ('unknown','Only a partial year-range intersection.')
    if re.fullmatch(r'\(\s*Radschrauben M12x1,25\s*\)',q,re.I):
        # Keep this alternative visible; an unqualified same-value row supplies the value.
        return 'unknown','Printed M12 hardware restriction must be checked.'
    return 'unknown','Qualification not established for the complete row.'

def choose_case(src,out,case,sections):
    fields=json.loads(case['fields']);types={norm_type(t) for t in rel.type_set(fields,[])}
    p=fields.get('tire') or fields.get('tire_with_conditions');pt=point(p)
    eligible=[s for s in sections if s['start']<pt<s['end']]
    evidence=proof_fields(fields);candidates=[];bytype={};reason=''
    if not eligible:return [],{},evidence,'No manufacturer section with a printed torque header assigned.'
    sec=eligible[-1];evidence.append(sec['proof']);evidence.extend(sec['hardware'])
    groups=[g for g in sec['groups'] if g['start']<pt]
    if not groups:return [],{},evidence,'No printed torque block precedes this row in its manufacturer section.'
    for row in groups[-1]['rows']:
        matching=types.intersection(row['types']) if row['types'] else types
        if not matching:continue
        status,why=applicability(row,fields,types)
        cand=dict(row,matching_types=sorted(matching),match_state=status,reason=why)
        evidence.extend(row['sources']);candidates.append(cand)
    # Visually verified same-document QL/QLE bridge; do not generalize to other aliases.
    if case['document'].startswith('0e35494a') and types=={'QL','QLE'}:
        for other in sections:
            if 'KIA' not in other['proof']['literal']:continue
            hardware=[a.norm(p['literal']) for p in other['hardware'] if 'Befestigungsteile' in p['literal']]
            primary=[a.norm(p['literal']) for p in sec['hardware'] if 'Befestigungsteile' in p['literal']]
            if hardware!=primary or not hardware:continue
            for group in other['groups']:
                for row in group['rows']:
                    for typ in types:
                        if typ not in row['types'] or any(typ in c['matching_types'] for c in candidates):continue
                        if row['qualification']:continue
                        candidates.append(dict(row,matching_types=[typ],match_state='applicable',
                          reason='Same-document QL/QLE bridge: exact type, KIA sections, identical M12 cone-nut hardware; both pages visually checked.'))
                        evidence.extend([other['proof'],*other['hardware'],*row['sources']])
    # A complete independently proven window can exclude a printed alternative.
    windows=[json.loads(r[0]) for r in out.execute("SELECT value FROM schema_value WHERE application=? AND field='approval_extension_window'",(case['application'],))]
    for cand in candidates:
        q=cand['qualification']
        full=a.approval_literals(q)
        if not full:
            # Abbreviations *0487*NT15 / *0450*NT24 are scoped only by the row's full approval base.
            for number,ext in re.findall(r'\*(\d+)\*(?:NT)?(\d+)',q):
                for w in windows:
                    token=w['approval'];base,tail=token.rsplit('*',1)
                    if base.rsplit('*',1)[1]!=number:continue
                    full.append(base+'*'+ext)
        comparisons=[]
        for token in full:
            base,ext=token.rsplit('*',1)
            m=re.search(r'\b(ab|bis)\b',q,re.I)
            ws=[w for w in windows if w['approval'].rsplit('*',1)[0].lower()==base.lower() and w['approval'].rsplit('*',1)[1].isdigit()]
            if not m or not ext.isdigit() or not ws:continue
            lo=max([int(w['approval'].rsplit('*',1)[1]) for w in ws if w['operator']=='gte'] or [0])
            hi=min([int(w['approval'].rsplit('*',1)[1]) for w in ws if w['operator']=='lte'] or [10**9])
            clo,chi=(int(ext),10**9) if m[1].lower()=='ab' else (0,int(ext))
            comparisons.append(dict(base=base,row=[lo,hi],candidate=[clo,chi],disjoint=hi<clo or lo>chi,covered=clo<=lo<=hi<=chi))
        if comparisons:
            cand['interval_comparisons']=comparisons
            if all(v['disjoint'] for v in comparisons):cand.update(match_state='excluded',reason='Printed approval windows are disjoint for every matched base.')
            elif all(v['covered'] for v in comparisons):cand.update(match_state='applicable',reason='Printed approval window covers the complete row.')
    for typ in types:
        rows=[r for r in candidates if typ in r['matching_types'] and r['match_state']!='excluded']
        possible={r['value_nm'] for r in rows}
        proven={r['value_nm'] for r in rows if r['match_state']=='applicable'}
        bytype[typ]=dict(possible=sorted(possible),proven=sorted(proven),
                        resolved=len(possible)==1 and possible==proven)
    return candidates,bytype,evidence,reason

def review_issues(src,out):
    for issue in out.execute('SELECT * FROM schema_open_issue').fetchall():
        case=out.execute('SELECT * FROM schema_case WHERE application=?',(issue['application'],)).fetchone()
        fields=json.loads(case['fields']);proofs=json.loads(issue['sources'])+proof_fields(fields)
        checks=[];reason=issue['reason'];note=issue['note_de']
        if issue['kind'] in ('profile_code_not_on_matching_vehicle_sheet','multiple_values_under_same_profile_code'):
            types={norm_type(t) for t in rel.type_set(fields,[])}
            approvals=set(a.approval_literals(' '.join(v['literal'] for v in fields.values())))
            for sheet in out.execute('SELECT * FROM schema_profile_page WHERE document=?',(case['document'],)):
                selector=json.loads(sheet['selector'])
                if not types.intersection(norm_type(t) for t in rel.split_printed_types(selector.get('Fahrzeugtyp',''))):continue
                bases={v.rsplit('*',1)[0].casefold() for v in a.approval_literals(selector.get('Genehm.Nr.',''))}
                if not bases.intersection(v.rsplit('*',1)[0].casefold() for v in approvals):continue
                proofs.extend(json.loads(sheet['sources']))
                vals=list(out.execute('SELECT * FROM schema_profile_value WHERE document=? AND page=?',(sheet['document'],sheet['page'])))
                for val in vals:proofs.extend(json.loads(val['sources']))
                checks.append(dict(page=sheet['page'],selector=selector,codes=sorted({v['code'] for v in vals}),exact_code_found=any(v['code']==issue['code'] for v in vals)))
            reason+=' Rechecked exact type, complete approval base, variant and every printed profile code on the matching sheets. Similar geometry or another vehicle/annex is not a corrected code.'
            note+=' Nachprüfung: Typ, Genehmigungsgrundnummer und Variantenblatt wurden verglichen. Ein abweichender Code wird durch gleiche Maße nicht belegt.'
        elif issue['kind']=='unparsed_printed_approval_token':
            checks.append(dict(original_spelling='e1*98/14D0043*..',action='retain_literal_and_other_valid_approvals',not_assumed='D is not silently changed to *'))
            note+=' Nachprüfung: Andere gültig gedruckte Genehmigungen bleiben separat suchbar; diese Schreibweise selbst muss mit den Fahrzeugpapieren abgeglichen werden.'
        else:
            checks.append(dict(role='legal_manufacturer_group_not_commercial_brand',action='retain_group_label_without_external_brand_inference'))
            note+=' Dies betrifft die Markenzuordnung; Typ und Genehmigung bleiben die eigentlichen Prüfschlüssel.'
        out.execute('INSERT INTO torque_followup_source_issue VALUES(?,?,?,?,?,?,?,?)',
            (issue['id'],issue['application'],'reviewed_unresolved_source',reason,note,a.j(proofs),a.j(checks),VERSION))

def screen_conditions(src,out,baseline):
    for case in baseline:
        app=case['application']
        for row in out.execute('SELECT * FROM schema_condition WHERE application=?',(app,)).fetchall():
            nums=re.findall(r'(\d{2,3})\s*Nm\b',a.norm(row['literal']),re.I)
            hardware=bool(re.search('Befestigung|Schaftl|Serienschrauben|Radschrauben|Radmuttern',row['literal'],re.I))
            state='explicit_vehicle_manual_torque_referral' if re.search('Anzugsmoment.*Betriebsanleitung',a.norm(row['literal']),re.I) else 'numeric_torque_present_scope_reviewed' if nums else 'hardware_instruction_no_numeric_torque' if hardware else 'no_numeric_torque_in_clause'
            out.execute('INSERT INTO torque_followup_condition_check VALUES(?,?,?,?,?,?,?,?,?)',
              (app,row['field'],row['code'],row['literal'],a.j(nums),int(hardware),row['sources'],row['row_source'],state))
        docs=list(src.execute('SELECT DISTINCT reviewed_document,relation FROM axle_related_document WHERE application_document=?',(case['document'],)))
        for doc,relation in docs:
            for row in src.execute("SELECT * FROM block WHERE document=? AND kind NOT LIKE 'ocr_%' ORDER BY page,seq",(doc,)):
                proof=rel.profile_source_line(src,row);text=a.norm(proof['literal'])
                if not re.search('Anzugsmoment|Befestigung|Schaftl|Radschrauben|Radmuttern|Nm\\b',text,re.I):continue
                out.execute('INSERT OR IGNORE INTO torque_followup_annex_check VALUES(?,?,?,?,?,?,?,?)',
                  (app,doc,row['page'],row['seq'],proof['literal'],a.j(proof),relation,'related_report_instruction_not_automatic_torque_assignment'))

def main():
    baseline=json.loads((BASE/'torque-followup-baseline.json').read_text(encoding='utf8'))
    assert len(baseline)==363 and len({r['application'] for r in baseline})==363
    with closing(sqlite3.connect(a.SOURCE.as_uri()+'?mode=ro',uri=True)) as src,closing(sqlite3.connect(a.OUT)) as out:
        src.row_factory=out.row_factory=sqlite3.Row
        out.execute('PRAGMA foreign_keys=ON');out.executescript(SQL)
        sections={d:source_groups(src,d) for d in {r['document'] for r in baseline}}
        with out:
            out.execute('DELETE FROM torque_followup_review');out.execute('DELETE FROM torque_followup_source_issue')
            out.execute('DELETE FROM torque_followup_condition_check');out.execute('DELETE FROM torque_followup_annex_check')
            screen_conditions(src,out,baseline)
            for case in baseline:
                app=case['application'];cands,types,proofs,why=choose_case(src,out,case,sections[case['document']])
                manufacturer=out.execute('SELECT * FROM manufacturer_torque_review WHERE application=?',(app,)).fetchone()
                referrals=out.execute("SELECT * FROM torque_followup_condition_check WHERE application=? AND state='explicit_vehicle_manual_torque_referral'",(app,)).fetchall()
                for referral in referrals:proofs.extend(json.loads(referral['sources']))
                # Manufacturer-research cases retain their reviewed hardware/version restrictions.
                resolved=bool(types) and all(v['resolved'] for v in types.values()) and not manufacturer and not referrals
                values={v['proven'][0] for v in types.values() if v['resolved']}
                if resolved and len(values)==1:
                    status='resolved_source_type_scope';value=next(iter(values))
                    reason='Every printed true vehicle type has the same single value. Nonmatching type/model/year/approval candidates excluded with saved comparisons.'
                    note=f'{value:g} Nm sind für alle Typen dieser Quellenzeile mit den gedruckten Einschränkungen belegt. Vorgeschriebene Befestigungsteile und Fahrzeugversion vor Montage abgleichen.'
                elif resolved:
                    status='resolved_by_printed_type';value=None
                    reason='Every type is individually resolved, but the row combines types with different values.'
                    note='Das Drehmoment ist nach dem echten Fahrzeugtyp getrennt belegt. Den Typ aus den Fahrzeugpapieren auswählen; keinen Mittelwert verwenden.'
                else:
                    status='unresolved_source';value=None
                    if manufacturer:
                        reason=manufacturer['reason'];note=manufacturer['note_de']
                        # Preserve original instructions and research identifiers in addition to row evidence.
                        for r in out.execute("SELECT * FROM application_scope_reference WHERE application=? AND field='mounting_torque'",(app,)):
                            proofs.append({k:r[k] for k in ('document','page','lines','bbox','literal')})
                    elif any(len(v['possible'])>1 for v in types.values()):
                        reason='More than one printed value remains for at least one exact true type after checking row/model/approval restrictions. No clause explicitly assigns the remaining alternatives to a unique hardware/version.'
                        note='Mehrere Drehmomente bleiben für denselben echten Fahrzeugtyp möglich. Die Fahrzeugzeile und ihre Auflagen trennen diese Werte nicht eindeutig. Vor Montage Zuordnung der Befestigungsteile/Fahrzeugversion durch eine eindeutige Herstellerunterlage klären; keinen Wert schätzen.'
                    else:
                        reason=why or 'At least one true vehicle type has no fully applicable printed torque after checking the complete row scope.'
                        note='Für mindestens einen Fahrzeugtyp dieser Zeile ist kein vollständiger Drehmomentbeleg zugeordnet. Die vorhandenen Werte und Bedingungen prüfen; fehlenden Typ-/Befestigungsnachweis vor Montage beschaffen.'
                if status=='unresolved_source' and not manufacturer:
                    prefix=case['document'][:8]
                    if prefix=='0a600d35':
                        note='Für Typ 5N nennt der Kopf 140 Nm ohne Grenze und zusätzlich 120 Nm bis *0487*14 bzw. *0450*NT23. Diese Zeile liegt im älteren Bereich; der allgemeine 140-Nm-Eintrag bleibt überlappend. Der Text löst die Überlappung nicht ausdrücklich auf. Vor Montage klären; keinen Wert automatisch auswählen.'
                        reason='The 120-Nm upper-extension window matches the complete row, but a separate unqualified 140-Nm entry also names 5N. No explicit exclusion/precedence sentence proves removal of that overlapping entry.'
                    elif prefix=='a1dfe37b':
                        note='Für WA6 stehen allgemein 160 Nm und zusätzlich 180 Nm ab e13*2001/116*0185*24. Die Fahrzeugzeile liegt ab Nachtrag 24; der allgemeine 160-Nm-Eintrag bleibt überlappend. Eine ausdrückliche Auflösung fehlt. Vor Montage die Zuordnung klären.'
                        reason='The explicit 180-Nm interval matches the row, but an unqualified 160-Nm entry names the same WA6 type. Unlike disjoint 133/180 intervals, these two printed statements overlap.'
                    elif prefix=='ef03a89d' and 'M' in types:
                        note='Für Typ M nennt der Bericht 90, 110 und 130 Nm. Der Zusatz „nur V40“ bei einer 130-Nm-Zeile ordnet die übrigen unbeschränkten Werte nicht eindeutig zu. Die Auflagen dieser Fahrzeugzeile liefern keinen zusätzlichen Zahlenwert. Originalbefestigung und Fahrzeugversion vor Montage durch eindeutige Unterlage zuordnen.'
                        reason='Exact M type appears in three unqualified torque entries. The extra V40-only line does not negate the other entries. Row model/body and referenced clauses do not allocate the remaining 90/110/130 alternatives.'
                    elif prefix=='ef03a89d':
                        note='PJ2 steht sowohl bei 120 als auch bei 135 Nm und in Befestigungsabsätzen mit M12- sowie M14-Muttern. Der Bericht verknüpft die Drehmomentzeilen nicht ausdrücklich einzeln mit diesen Gewinden/Nachträgen. Bei gemischter PJ2/PT2-Zeile sind 120 Nm für PT2 belegt; PJ2 bleibt offen.'
                        reason='PJ2 occurs in both 120/135-Nm entries and both M12/M14 hardware lists; their one-to-one pairing is not printed. For mixed rows PT2 has a unique 120-Nm value, but that cannot resolve PJ2.'
                if referrals:
                    reason='The row explicitly invokes condition 744: the installation torque is to be taken from the vehicle operating manual. Header values alone cannot satisfy that source instruction; an exact vehicle/manual/hardware match is missing.'
                    note='Auflage 744 verweist für das Anzugsmoment ausdrücklich auf die Betriebsanleitung des Fahrzeuges. Die Kopfwerte 120/135 Nm ersetzen diesen fahrzeugbezogenen Nachweis nicht. Vor Montage passende Anleitung und Serienbefestigung zuordnen; ohne diesen Beleg bleibt der Montagewert offen.'
                out.execute('INSERT INTO torque_followup_review VALUES(?,?,?,?,?,?,?,?,?,?)',
                  (app,case['old_state'],status,value,a.j(types),reason,note,a.j(proofs),a.j(cands),VERSION))
            review_issues(src,out)
            reviewed=[('ef03a89d',[1,7,11]),('020d419c',[1]),('cec8618d',[1,2]),
                      ('0e35494a',[2,3]),('0a600d35',[1,14,22,33]),('44226fba',[20]),
                      ('a372fabb',[14,15]),('0c23de1a',[2])]
            for prefix,pages in reviewed:
                doc=src.execute('SELECT id FROM web_document WHERE id LIKE ?',(prefix+'%',)).fetchone()[0]
                for page in pages:
                    digest=src.execute('SELECT image_sha256 FROM page_image WHERE document=? AND page=?',(doc,page)).fetchone()[0]
                    out.execute('INSERT OR REPLACE INTO torque_followup_visual VALUES(?,?,?,?,?)',
                      (doc,page,digest,'focused_torque_and_source_issue_scope',
                       'Visual comparison of original page: manufacturer/torque boundary, real type, model-year qualifier, profile code/value or literal D0043. No claim of whole-page glyph-by-glyph review.'))
            assert not out.execute('PRAGMA foreign_key_check(torque_followup_review)').fetchall()
        counts=dict(out.execute('SELECT status,count(*) FROM torque_followup_review GROUP BY status'))
        result=dict(baseline=363,statuses=counts,source_issues_reviewed=out.execute('SELECT count(*) FROM torque_followup_source_issue').fetchone()[0])
        (BASE/'torque-followup-result.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf8')
        print(a.j(result))
        for doc,n in out.execute("SELECT c.document,count(*) FROM torque_followup_review r JOIN schema_case c USING(application) WHERE r.status LIKE 'resolved%' GROUP BY c.document"):print(doc[:8],n)
if __name__=='__main__':main()

