"""Item-by-item evidence ledger for all six unmodified Schema sources."""
from collections import Counter,defaultdict
from contextlib import closing
from datetime import datetime,timezone
from hashlib import sha256
from pathlib import Path
import argparse,ast,json,re,sqlite3,sys
from functools import lru_cache
import schema_alignment as a
from schema_spec import load_specs,all_items
import schema_rule_checks as checks

SQL="""
CREATE TABLE IF NOT EXISTS schema_rule_source_snapshot(
 file TEXT PRIMARY KEY,path TEXT,sha256 TEXT,content BLOB,lines INTEGER);
CREATE TABLE IF NOT EXISTS schema_rule_ledger(
 id TEXT PRIMARY KEY,file TEXT,path TEXT,line_start INTEGER,line_end INTEGER,record_kind TEXT,
 original TEXT,source_raw TEXT,status TEXT,implementation TEXT,tests TEXT,result TEXT,reason TEXT,next_action TEXT,updated_at TEXT);
CREATE TABLE IF NOT EXISTS schema_rule_check(
 id TEXT PRIMARY KEY,kind TEXT,check_group TEXT,result TEXT,assertion TEXT,payload TEXT,implementation TEXT);
CREATE TABLE IF NOT EXISTS schema_rule_finding(
 id TEXT PRIMARY KEY,rule_id TEXT,group_name TEXT,document TEXT,page INTEGER,application TEXT,severity TEXT,reason TEXT,evidence TEXT);
CREATE TABLE IF NOT EXISTS schema_rule_header_observation(
 table_id TEXT PRIMARY KEY,document TEXT,page INTEGER,family TEXT,zone TEXT,known_exact_zone INTEGER,unknown_words TEXT,source TEXT);
CREATE TABLE IF NOT EXISTS schema_rule_geometry_observation(
 cell_id TEXT PRIMARY KEY,document TEXT,page INTEGER,state TEXT,stored_bbox TEXT,native_enclosure TEXT,lines TEXT,literal TEXT,reason TEXT);
CREATE TABLE IF NOT EXISTS schema_rule_line_coverage(
 file TEXT,line INTEGER,line_kind TEXT,rule_ids TEXT,literal TEXT,PRIMARY KEY(file,line));
CREATE TABLE IF NOT EXISTS schema_rule_field_document(
 field TEXT,document TEXT,family TEXT,expected TEXT,present INTEGER,targets TEXT,state TEXT,reason TEXT,evidence TEXT,
 PRIMARY KEY(field,document));
CREATE TABLE IF NOT EXISTS schema_rule_field_presence(
 field TEXT,family TEXT,documents INTEGER,present INTEGER,expected TEXT,source_tables TEXT,state TEXT,reason TEXT,
 PRIMARY KEY(field,family));
"""
GROUPS={
 'identity': [('schema_complete_relations.py','split_printed_types'),('schema_complete_relations.py','type_set'),('schema_alignment.py','c_types')],
 'approvals':[('schema_rules_runtime.py','approvals'),('schema_rule_complete_fields.py','refresh_approvals')],
 'tyres':[('schema_alignment.py','parse_tire'),('schema_rule_complete_fields.py','refresh_tires_power')],
 'power':[('schema_rules_runtime.py','power'),('schema_alignment.py','main')],
 'headers':[('schema_rules_runtime.py','header_role'),('schema_rules_runtime.py','header_decision'),('schema_alignment.py','classify')],
 'roles':[('schema_rules_runtime.py','classifier_guard'),('schema_source_admission.py','check_all')],
 'admission':[('schema_source_admission.py','check_all'),('schema_rules_runtime.py','margin_approval'),('schema_rules_runtime.py','identity_consistency')],
 'conditions':[('schema_complete_relations.py','role_scope'),('schema_alignment.py','source_fragments'),('schema_rules_runtime.py','namespace_contract')],
 'technical':[('schema_structured_values.py','parse_hardware'),('schema_rule_complete_fields.py','c_fields'),('schema_rules_runtime.py','manufacturing_date'),('schema_rule_complete_fields.py','complete_physical_fields')],
 'metadata':[('schema_rule_complete_fields.py','metadata'),('schema_document_sections.py','report_sections')],
 'geometry':[('schema_rules_geometry.py','segments'),('schema_rules_geometry.py','enclosing'),('schema_rules_geometry.py','validate_application_cells')],
 'absence':[('schema_rules_runtime.py','missing_message')],
 'occurrence':[('schema_rules_runtime.py','occurrence_metric')],
 'pairing':[('schema_complete_relations.py','pairs')],
 'profiles':[('schema_complete_relations.py','profiles'),('schema_finalize_review.py','profile_issues')],
 'torque':[('review_torque_followup.py','choose_case'),('review_torque_followup.py','screen_conditions')],
 'general':[('schema_finalize_review.py','note_records'),('schema_rule_native_text.py','native_sections'),('schema_rule_native_text.py','unlabelled_safety_paragraphs')],
 'years':[('schema_alignment.py','main')],
 'drive':[('schema_document_sections.py','drives')],
 'source_integrity':[('schema_rule_checks.py','corpus'),('schema_rule_native_text.py','text_accounting')],
 'workflow':[('schema_rule_audit.py','main')]
}
FIELDS={
 'fahrzeugtyp':('identity',["schema_value:vehicle_type_set","schema_type_approval"]),
 'reifengroesse':('tyres',["schema_value:tire_specification"]),
 'betriebserlaubnis':('approvals',["schema_value:approval_set","schema_type_approval"]),
 'verkaufsbezeichnung':('identity',["schema_value:trade_name","schema_case:model"]),
 'leistung':('power',["schema_value:engine_power_kw"]),
 'auflagen':('conditions',["schema_condition"]),
 'radgroesse':('technical',["schema_document_dimension:rim_dimensions","schema_technical_value:rim_size"]),
 'einpresstiefe':('technical',["schema_document_dimension:offset_mm","schema_technical_value:offset"]),
 'lochkreis':('technical',["schema_document_dimension:bolt_pattern","schema_technical_value:wheel_pcd","schema_technical_value:wheel_pcd_bore"]),
 'befestigungsmittel':('technical',["schema_fastener_option","schema_rule_c_fastener","schema_rule_hardware_statement"]),
 'anzugsmoment':('torque',["torque_followup_review","schema_torque_candidate","schema_fastener_option","schema_rule_c_fastener","full_mounting_torque","schema_exact_torque","application_type_torque","manufacturer_torque_review"]),
 'lastindex':('tyres',["schema_value:tire_specification.load_index"]),
 'geschwindigkeitsindex':('tyres',["schema_value:tire_specification.speed","schema_value:tire_specification.construction"]),
 'nacharbeit':('profiles',["schema_profile_value","schema_profile_link","schema_condition"]),
 'radlast':('technical',["schema_technical_value:wheel_load","schema_technical_value:tested_wheel_load"]),
 'abrollumfang':('technical',["schema_technical_value:rolling_circumference","schema_technical_value:test_rolling_circumference"]),
 'gueltig_ab_fertigdatum':('technical',["schema_technical_value:manufacturing_date","schema_rule_technical_cell:manufacturing_date"]),
 'zentrierring':('technical',["schema_technical_value:centring_ring","schema_rule_technical_cell:centring_ring"]),
 'montageposition':('technical',["schema_value:mounting_position_statement","application_scope_recheck:mounting_axle","schema_rule_c_fastener:axles"]),
 'mischbereifung':('pairing',["schema_pair_link","staggered_tire_row","labelled_tire_pair","schema_inline_tire"]),
 'genehmigungsfenster':('approvals',["schema_value:approval_extension_window"]),
 'fahrzeughersteller':('identity',["schema_value:vehicle_make","schema_case:make"]),
 'gutachten_nummer':('metadata',["schema_rule_document_metadata:report_number"]),
 'abe_nummer':('metadata',["schema_rule_document_metadata:wheel_approval_number","schema_document_admission"]),
 'benennungsstelle':('metadata',["schema_rule_document_metadata:kba_p_registration"]),
 'stand':('metadata',["schema_rule_document_metadata:report_date","schema_document_fact:report_date"]),
 'zubehoer':('metadata',["schema_rule_document_metadata:accessory_statement","schema_rule_c_fastener:kit","schema_condition"]),
 'allgemeine_hinweise':('general',["schema_general_note"]),
 'modelljahr':('years',["schema_value:model_year_qualifier"]),
 'antriebsart':('drive',["schema_drive_note"]),
 'ausfuehrungen':('technical',["schema_technical_value","schema_rule_technical_cell","schema_value:source_wheel_variant"]),
 'pruefungen':('metadata',["schema_document_section:performed_tests","schema_document_section:chassis_strength_tests","schema_rule_document_metadata:test_standard_statement"]),
 'auftraggeber':('metadata',["schema_document_section:commissioning_party","schema_document_section:manufacturer_label","schema_rule_document_metadata:commissioning_party","schema_rule_document_metadata:wheel_manufacturer_label"])
}
@lru_cache(maxsize=None)
def code_pointer(file,function):
    p=a.BASE/file;source=p.read_text(encoding='utf-8-sig')
    node=next(n for n in ast.walk(ast.parse(source)) if isinstance(n,(ast.FunctionDef,ast.AsyncFunctionDef)) and n.name==function)
    return dict(file=p.relative_to(a.ROOT).as_posix(),function=function,line=node.lineno,end_line=node.end_lineno,sha256=sha256(p.read_bytes()).hexdigest())

def group_of(item):
    p=item['path'];section=item['section'];file=item['file']
    if file.startswith(('02','03')):return FIELDS.get(section,('source_integrity',[]))[0]
    if file.startswith('04'):return 'headers'
    if file.startswith('05'):return 'geometry'
    if file.startswith('06'):return 'geometry'
    if section in ('rolle','kopfform','einstufung','sonderfaelle','dokumente_ohne_tabelle'):return 'roles'
    if section in ('erkennung','codeform','namensraum'):return 'conditions'
    if section=='pruefstelle':return 'metadata'
    if section=='neue_familie':return 'workflow'
    if section=='umbrochene_kopfzeilen':return 'headers'
    if section=='einlass':return 'admission'
    if section=='nicht_gefuehrt':return 'absence'
    if section=='abnahme':
        return {'4_kopfzone':'headers','5_wortschatz':'headers','6_tabellenrest':'geometry','7_textrest':'source_integrity','8_plausibel':'power','9_stimmigkeit':'admission','10_nie_treue':'occurrence'}.get(str(p[2]) if len(p)>2 else '', 'workflow')
    return 'source_integrity'

def decision(item,testids,counts):
    p=[str(x) for x in item['path']];key=p[-1];text=item['text'];file=item['file'];section=item['section'];group=group_of(item)
    status='partial_rule_test_coverage';kind='requirement'
    reason='Linked checks verify the named implementation domain on fixtures and/or this corpus, but do not independently prove every assertion in this complete clause.'
    action='Keep this clause open until its unexercised assertion has a targeted source/fixture or explicit scope proof.'
    # These items carry source history/examples, not current-corpus numerical requirements.
    historic={'anzahl','anteil','bestand','vorrat','gemessen','ausnahmen','stand_im_bestand','heute','stand_vorher',
              'typisch_fuer','beleg','beispiele','gemessene_staemme','gemessen_am','gehoert_zu_kopfform','wirkung'}
    if key in historic or any(x in ('gemessen_ueber_1132_dateien','messung_gegen_den_bestand','zensus','gemessene_schreibweisen') for x in p) or any(x in historic or x in ('beispiele','beispiel','auszug') for x in p[:-1]) or file=='04_abnahme.yaml':
        status='reference_preserved_not_current_measurement';kind='reference'
        reason='Historical census, example or learned template preserved byte-for-byte. It is not treated as a target count or as independent truth for the 54-document corpus.'
        action='No extraction correction follows from a historical number alone.'
    elif item['kind'] in ('comment','inline_comment'):
        status='comment_contract_recorded';kind='comment_contract'
        reason='Full comment instructions are retained with source lines. Related executable checks are linked; this block is not declared wholly implemented merely because the YAML parsed.'
        action='Use the explicit conflicts/open clauses below when this comment contains a normative exception.'
    elif key in ('bedeutung','verwendung','beschreibung','frage','name','codes','umfang','form','ziel'):
        status='data_contract_mapped';kind='definition'
        reason='Meaning/target/notation is mapped to actual SQLite fields and code. This is a mapping result, not a claim that every source application is semantically resolved.'
        action='See field observations and linked open source findings for completeness limits.'
    elif key=='kunde':
        status='presentation_contract_not_reassessed';kind='presentation_contract'
        reason='Customer-display intent is recorded. This requested phase changes extractor/SQLite; it does not overwrite earlier explicit user requests about the worksheet.'
        action='Reconcile presentation intent against those user requests before any later UI change.'
    elif key=='offen':
        status='legacy_open_flag_reassessed';kind='reference'
        reason='The source flag describes the old extractor. Current implementation/checks are recorded separately; a historic true flag is neither deleted nor counted as a present defect by itself.'
        action='Use current field/condition findings rather than the historical flag as completion evidence.'
    elif key=='vorkommen':
        status='occurrence_measured_in_frozen_corpus';kind='occurrence_contract'
        reason='Expected family occurrence is retained and the 54-document sample is counted separately; rare policies remain explicit and source counterexamples are not erased.'
        action='Do not extrapolate this sample to the full historical inventory.'
    elif key in ('ort','namensraum','spalten') or 'spalten_aus_muster' in p:
        status='source_location_contract_checked'
        reason='Physical cell/source-role checks establish the recorded location and namespace on the frozen corpus. Named examples outside that corpus are not claimed visually rechecked.'
        action='Re-test a new source layout before admitting it.'
    elif any(x in ('schreibweise','fallstricke','muster','umbrueche','gemessene_faelle') for x in p):
        # Each such item is still listed individually. A broad group test is insufficient for full closure.
        status='partial_rule_test_coverage'
        reason='Source spelling/hazard is individually indexed. Existing linked tests cover named cases only; the whole clause stays open where it extends beyond those cases.'
        action='Add a dedicated regression fixture/source before calling this complete.'
    # Explicit Schema conflicts, not reader errors.
    conflict=None
    if file=='01_erkennung.yaml' and '/'.join(p)=='nicht_gefuehrt/wortlaut/nacharbeit/leer':
        conflict='An empty profile field does not prove no bodywork; the configured sentence conflicts with source-condition preservation. A conservative sentence is used by the extractor contract.'
    if file=='03_felder_familienabhaengig.yaml' and section=='lastindex' and 'B_handelsbezeichnung' in p and key=='regel':
        conflict='This clause includes rare B in the denominator; the 02 header excludes selten. Both metrics are retained and tested instead of silently choosing one.'
    if file=='02_felder_pflicht.yaml' and item['kind']=='comment' and 'NICHT in den Nenner' in text:
        conflict='The selten denominator policy in this comment conflicts with 03 lastindex/B/regel. The API exposes include/exclude policies explicitly.'
    if file=='03_felder_familienabhaengig.yaml' and section=='gueltig_ab_fertigdatum' and 'C_motorleistung' in p and key=='vorkommen':
        conflict='C says nie, but RZ-066314-A0-473 explicitly states 04/2019. Value and source are retained in SQLite; Schema needs a documented correction.'
    if file=='01_erkennung.yaml' and p[:2]==['codeform','numerisch_klammer'] and key=='muster':
        conflict='The stated regex does not accept 5ET, although Schema NUMERISCH lists it and the corpus contains it. Reader uses document-local wider code handling.'
    if file=='02_felder_pflicht.yaml' and section=='reifengroesse' and key=='form':
        conflict='The printed 185/65HR15 case is not covered by the narrow [RZ] pattern. The reader preserves HR/VR forms and separates their speed prefix.'
    if file=='03_felder_familienabhaengig.yaml' and section=='mischbereifung' and 'C_motorleistung' in p and key in ('ort','vorkommen'):
        conflict='A vorne-und-hinten header describes both axles with size-specific conditions; by itself it does not prove different front/rear sizes. No staggered pair is invented.'
    if conflict:
        status='schema_conflict_open';reason=conflict;action='Retain the source value and both competing rules; update the Schema only after explicitly resolving the contradiction.'
    joined='/'.join(p)
    if 'naechster_schritt_offen' in p:
        status='not_implemented_external_authority';reason='No KBA-directory authenticity integration is implemented. Source hashes, internal ABE equality and manufacturer labels do not establish authenticity.'
        action='Add an independently sourced KBA verification integration and tests; do not label the current gate an authenticity check.'
    if section=='neue_familie':
        status='manual_workflow_not_triggered'
        reason='The 54 sources use already known families. The six-step visual/new-family admission workflow is recorded; no new family is promoted by this run.'
        action='Require the named page-image reviews and Schema update before accepting a genuinely new family.'
    if section=='nicht_gefuehrt' and not conflict and key not in ('grundsatz',):
        if status not in ('reference_preserved_not_current_measurement',):
            status='extractor_contract_ready_display_integration_open'
            reason='Configured messages and absence/occurrence logic are executable, but current legacy worksheet templates are not all generated from this centralized table.'
            action='A later explicitly scoped presentation integration must consume this configuration; this rule is not marked complete now.'
    if section=='abnahme' and '7_textrest' in p and key not in historic:
        status='semantic_textrest_review_open'
        reason='All 24,585 native inventory lines now have ordered source accounting and an explicit state/reason. Physical membership and an index of existing field references still do not prove complete semantic assignment of text outside tables.'
        action='Resolve remaining semantic text-rest items in schema_rule_text_accounting from source evidence; preserve the recorded reasons instead of treating inventory coverage as semantic completion.'
    if group=='torque' and status not in ('reference_preserved_not_current_measurement','presentation_contract_not_reassessed'):
        status='implemented_source_scope_open'
        reason='Values, printed type/condition/hardware relations and follow-up checks are implemented. 187 source-dependent torque worksheets remain unresolved with per-case reasons.'
        action='Resolve remaining cases only from explicit vehicle/manual/hardware evidence, retaining contradictions.'
    if section=='montageposition' and status not in ('reference_preserved_not_current_measurement','presentation_contract_not_reassessed','legacy_open_flag_reassessed'):
        status='implemented_source_scope_open'
        reason='Explicit axle statements and fastening-axis bindings are retained separately; an unspecified mounting axle is not inferred from bodywork or paired-tyre drawings.'
        action='Keep the per-case source uncertainty until a document explicitly establishes the mounting scope.'
    if status=='partial_rule_test_coverage':
        limits={
          'identity':'Covers printed true-type blocks and common separators; does not independently prove every wrapped vehicle name, parenthesized trade name and cross-page identity variant named here.',
          'headers':'Known headers and explicit wrap/bilingual fixtures are tested; a named historic header absent from the 54 sources has not been visually rechecked.',
          'conditions':'Same-document namespace and definition links are checked; semantic meaning, negation and every illustrated code/footnote scope are not independently proven by those link checks.',
          'geometry':'Finite-segment native geometry is checked separately; the historic whitespace-window operation in this clause is not an executable equivalent and is not silently claimed implemented.',
          'technical':'Physical technical cells and selected hardware/date fixtures are tested; all variant expansions and application-specific selectors described by this clause are not independently resolved.',
          'metadata':'Explicit native labels and names are indexed; a full independently annotated expected-value set for every metadata spelling in this clause is not available.',
          'approvals':'Printed same-cell approval sets and named wrap/national fixtures are checked; one-to-one pairing and every local shorthand scope require the separate source relation.',
          'tyres':'Common and legacy suffix fixtures and all frozen tyre cells are checked; examples outside the frozen corpus have no independent visual source annotation.',
          'power':'Numeric list/range/parenthesis fixtures and frozen cells are tested; unrepresented layout variants still require a separately annotated source.',
          'pairing':'Stored pair links retain source evidence; the 54-document corpus does not prove all historic table/stack forms or complete pair-only restriction propagation.',
          'profiles':'Printed profile values retain sources; all manufacturer/profile and actual-size restriction combinations in the historic clause are not independently annotated.',
          'general':'Explicit sections and existing general-note reviews are preserved; source absence or an unlabelled continuation is not converted into an unconditional general rule.',
          'drive':'Literal drive mentions are indexed with the whole qualifier; negation and model-version eligibility cannot be inferred from token occurrence.',
          'years':'Year qualifiers are separate from power; not every historic facelift/body-year combination has an independently annotated expected scope.',
          'roles':'Source-shape/classification fixtures are tested; every historical role exception is not represented in this small corpus.',
          'workflow':'The requested CLI contracts are separately exercised; the human new-family review/adoption actions are not automatically performed.',
          'admission':'Own markers, footer identities and classification gates are checked; shape checks do not establish authenticity.',
          'source_integrity':'Original identities and physical inventories are checked; that does not establish complete semantic assignment of each source fragment.'}
        reason=limits.get(group,reason)+' Rule: '+item['pointer']
        action='Keep this specific assertion open; supply an independent expected source/fixture for '+item['pointer']+' before declaring full closure.'
    if not testids and status=='partial_rule_test_coverage':
        reason='No executable test currently proves this complete clause. '+reason
    return kind,status,reason,action

def explicit_presence(out,field):
    if field in ('lastindex','geschwindigkeitsindex'):
        expr="json_array_length(value,'$.load_index')>0" if field=='lastindex' else "(json_extract(value,'$.speed') IS NOT NULL OR json_extract(value,'$.construction') IN ('HR','VR','ZR'))"
        return {r[0] for r in out.execute("SELECT DISTINCT document FROM schema_value WHERE field='tire_specification' AND "+expr)}
    if field=='nacharbeit':return {r[0] for r in out.execute('SELECT DISTINCT document FROM schema_profile_value')}
    if field=='zubehoer':
        docs={r[0] for r in out.execute("SELECT DISTINCT document FROM schema_rule_document_metadata WHERE field='accessory_statement'")}
        docs.update(r[0] for r in out.execute("SELECT DISTINCT document FROM schema_rule_c_fastener WHERE trim(kit)<>''"))
        docs.update(r[0] for r in out.execute("SELECT DISTINCT c.document FROM schema_condition t JOIN schema_case c USING(application) WHERE t.literal LIKE '%Zubehör%'"))
        return docs
    if field=='anzugsmoment':
        docs={r[0] for r in out.execute('SELECT DISTINCT document FROM full_mounting_torque')}
        docs.update(r[0] for r in out.execute("SELECT DISTINCT c.document FROM schema_fastener_option f JOIN schema_case c USING(application) WHERE json_extract(f.value,'$.printed_torque_nm') IS NOT NULL"))
        docs.update(r[0] for r in out.execute('SELECT DISTINCT document FROM schema_torque_candidate'))
        docs.update(r[0] for r in out.execute('SELECT DISTINCT document FROM schema_rule_c_fastener'))
        return docs
    if field=='montageposition':return {r[0] for r in out.execute("SELECT DISTINCT document FROM schema_value WHERE field IN ('mounting_position_statement','source_axis_header','source_axle_condition_57F')")}
    return None

def presence(out,specs):
    rows=[]
    docs=list(out.execute("SELECT document,family FROM schema_document WHERE family IS NOT NULL"))
    for file in ('02_felder_pflicht.yaml','03_felder_familienabhaengig.yaml'):
        for field,contract in specs[file]['data'].items():
            for family,info in contract.get('je_familie',{}).items():
                selected=[d for d,f in docs if f==family];present=set();sources=FIELDS[field][1]
                for source in sources:
                    table,_,filter_field=source.partition(':')
                    if not out.execute("SELECT 1 FROM sqlite_master WHERE name=?",(table,)).fetchone():continue
                    columns=[r[1] for r in out.execute('PRAGMA table_info('+table+')')]
                    if 'document' in columns:
                        query='SELECT DISTINCT document FROM '+table
                    elif 'application' in columns:
                        query='SELECT DISTINCT c.document FROM '+table+' t JOIN schema_case c USING(application)'
                    else:continue
                    args=[];conditions=[]
                    if filter_field:
                        col='field' if 'field' in columns else 'kind' if 'kind' in columns else filter_field if filter_field in columns else None
                        prefix='t.' if 'document' not in columns else ''
                        if col in ('field','kind'):
                            conditions.append(prefix+col+'=?');args=[filter_field.split('.')[0]]
                        elif col:conditions.append("trim(coalesce("+prefix+col+",''))<>''")
                    if conditions:query+=' WHERE '+' AND '.join(conditions)
                    present.update(r[0] for r in out.execute(query,args))
                explicit=explicit_presence(out,field)
                if explicit is not None:present=explicit
                measured=len(set(selected)&present);expected=info.get('vorkommen','not_specified')
                for doc in selected:
                    has=doc in present
                    cue={'radlast':'Radlast|Rad-|geprüfte','abrollumfang':'Abroll','gueltig_ab_fertigdatum':'Fertig|Herstelldatum',
                         'zentrierring':'Zentrier','allgemeine_hinweise':'Allgemeine|Fahrzeugsysteme|Prüfungen|0A1',
                         'befestigungsmittel':'Befestigung|WVTA','antriebsart':'Antrieb|Allrad|4x4',
                         'pruefungen':'Prüf|Radfestigkeit','ausfuehrungen':'Ausführung|Radaus|Typ:'}.get(field,field)
                    evidence=[]
                    for rr in out.execute("SELECT document,page,lines,bbox,literal FROM inventory_item WHERE document=? AND kind='native_line' ORDER BY page,id",(doc,)):
                        if re.search(cue,rr['literal'] or '',re.I):evidence.append(dict(rr))
                        if len(evidence)>=8:break
                    why='At least one listed typed/literal target exists. This measures presence, not per-vehicle fitment completeness.' if has else 'No listed typed target found. Do not manufacture a value or infer absence from a column; inspect the attached native candidates and report parts.'
                    state0='target_present_scope_separate' if has else 'no_target_source_or_mapping_review_open'
                    if not has and doc.startswith(('0c23de1a','265e772e')) and field in ('radlast','abrollumfang','gueltig_ab_fertigdatum','zentrierring','befestigungsmittel'):
                        state0='supporting_technical_part_or_oem_spec_required'
                        why='These supplied steel-wheel annexes contain application-specific wheel-size/variant columns but no typed technical variant table. WVTA/OEM references cannot supply a missing number, ring or hardware value. A matching technical part/OEM source is still required.'
                    if not has and field=='zubehoer':
                        printed=list(out.execute('SELECT kit,sources FROM schema_rule_c_fastener WHERE document=?',(doc,)))
                        if printed and all(not x['kit'].strip() for x in printed):
                            state0='explicit_blank_kit_cell_no_missing_reading'
                            why='The printed accessory-kit cell is explicitly blank and preserved with its physical bounds. This is not a missed extraction. Schema always expectation needs to distinguish an existing blank column from an explicitly specified kit; absence of other required accessories is not inferred.'
                            evidence.extend(json.loads(printed[0]['sources']))
                    if not has and field=='antriebsart':
                        why='No explicit front/rear/all-wheel literal is assigned in the scanned row qualifiers. Schema always expectation does not authorize guessing the vehicle drivetrain.'
                    if not has and field=='allgemeine_hinweise':
                        why='No unconditional general-note record found. Existing document-local coded clauses and performed-test sections stay separate; they cannot be promoted into global workshop instructions merely to satisfy always.'
                    out.execute('INSERT INTO schema_rule_field_document VALUES(?,?,?,?,?,?,?,?,?)',
                      (field,doc,family,expected,int(has),a.j(sources),state0,why,a.j(evidence)))
                state='source_counterexample_to_never' if expected=='nie' and measured else 'required_field_coverage_gap' if expected=='immer' and measured<len(selected) else 'sample_presence_recorded'
                reason=('Presence counts are table-level typed-or-literal coverage, not semantic fitment completeness; source-table qualifiers and absent data remain explicit.')
                row=(field,family,len(selected),measured,expected,a.j(sources),state,reason)
                out.execute('INSERT INTO schema_rule_field_presence VALUES(?,?,?,?,?,?,?,?)',row)
                rows.append(dict(zip(['field','family','documents','present','expected','sources','state','reason'],row)))
    return rows

def build(run_checks=True):
    (a.BASE/'schema-audit').mkdir(parents=True,exist_ok=True)
    specs=load_specs();items=all_items(specs)
    checked=checks.run() if run_checks else json.loads((a.BASE/'schema-audit/check-results.json').read_text(encoding='utf8'))
    if run_checks:
        import schema_rules_geometry as geometry_checks
        geometry_checks.fixtures()
        with closing(sqlite3.connect(a.SOURCE.as_uri()+'?mode=ro',uri=True)) as src:
            src.row_factory=sqlite3.Row
            geometry=geometry_checks.check_source(src)
            geometry['application_gate']=geometry_checks.validate_application_cells(src)
        (a.BASE/'schema-audit/native-geometry-result.json').write_text(json.dumps(geometry,ensure_ascii=False,indent=2),encoding='utf8')
    else:
        geometry=json.loads((a.BASE/'schema-audit/native-geometry-result.json').read_text(encoding='utf8'))
    if geometry['application_gate']['conflicts']:raise ValueError('Application-geometry gate failed')
    extra=dict(id='corpus.native_application_geometry',group='geometry',kind='frozen_54_corpus',result='passed',
               assertion='All 6,748 application data cells reproduce native finite-length enclosing segments.',actual=geometry['application_gate'])
    checked['tests'].append(extra)
    stamp=datetime.now(timezone.utc).isoformat()
    counts=Counter();rows=[]
    with closing(sqlite3.connect(a.OUT)) as out:
        out.row_factory=sqlite3.Row;out.executescript(SQL)
        with out:
            for table in ['schema_rule_source_snapshot','schema_rule_ledger','schema_rule_check','schema_rule_finding','schema_rule_header_observation','schema_rule_geometry_observation','schema_rule_line_coverage','schema_rule_field_presence','schema_rule_field_document']:out.execute('DELETE FROM '+table)
            for file,spec in specs.items():
                out.execute('INSERT INTO schema_rule_source_snapshot VALUES(?,?,?,?,?)',(file,(__import__('schema_spec').SPEC/file).relative_to(a.ROOT).as_posix(),spec['sha256'],spec['raw'],len(spec['raw'].decode('utf-8-sig').splitlines())))
            for t in checked['tests']:
                out.execute('INSERT INTO schema_rule_check VALUES(?,?,?,?,?,?,?)',
                  (t['id'],t['kind'],t['group'],t['result'],t['assertion'],a.j(t),a.j(code_pointer('schema_rules_geometry.py','validate_application_cells') if t['id']=='corpus.native_application_geometry'
                    else code_pointer('schema_rule_checks.py','fixtures' if t['kind']=='synthetic_fixture' else 'corpus'))))
            for item in items:
                group=group_of(item);testids=[t['id'] for t in checked['tests'] if t['group']==group]
                kind,status,reason,action=decision(item,testids,counts)
                pointers=[code_pointer(f,fn) for f,fn in GROUPS[group]]
                result=dict(group=group,scope='frozen_54_docs_or_explicit_fixture_only',test_count=len(testids),
                            mapped_sqlite_targets=FIELDS.get(item['section'],('',[]))[1],
                            full_clause_proven=False,
                            note='Related test success is not automatically a pass of every sentence in this clause.')
                row=dict(item,record_kind=kind,status=status,implementation=pointers,tests=testids,result=result,reason=reason,next_action=action)
                rows.append(row);counts[status]+=1
                out.execute('INSERT INTO schema_rule_ledger VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)',
                  (item['id'],item['file'],item['pointer'],item['first'],item['last'],kind,item['text'],item['raw'],status,a.j(pointers),a.j(testids),a.j(result),reason,action,stamp))
            for f in checked['findings']:
                source_field=f.get('proof',{}).get('field')
                section={'manufacturing_date':'gueltig_ab_fertigdatum','approval_set':'betriebserlaubnis'}.get(source_field)
                if 'manufacturing date never' in f['reason']:section='gueltig_ab_fertigdatum'
                related=[r for r in rows if (r['section']==section if section else r['result']['group']==f['group'])]
                rid=related[0]['id'] if related else ''
                out.execute('INSERT INTO schema_rule_finding VALUES(?,?,?,?,?,?,?,?,?)',
                  (sha256(a.j(f).encode()).hexdigest(),rid,f['group'],f['document'],f['page'],f.get('application'),f['severity'],f['reason'],a.j(f['proof'])))
            for h in checked['headers']:
                out.execute('INSERT INTO schema_rule_header_observation VALUES(?,?,?,?,?,?,?,?)',
                  (h['table_id'],h['document'],h['page'],h['family'],h['zone'],int(h['known_exact_zone']),a.j(h['unknown_words']),a.j(h)))
            for f in geometry['findings']:
                out.execute('INSERT INTO schema_rule_geometry_observation VALUES(?,?,?,?,?,?,?,?,?)',
                  (f['cell_id'],f['document'],f['page'],f['state'],a.j(f['stored_bbox']),a.j(f['native_enclosure']),f['lines'],f['literal'],
                   'Non-application cell: native-centre segmentation differs for a composite/technical/borderless capture. Original capture and native comparison both retained; no application value changed.'))
            per_file=defaultdict(list)
            for row in rows:per_file[row['file']].append(row)
            for file,spec in specs.items():
                for n,line in enumerate(spec['raw'].decode('utf-8-sig').splitlines(),1):
                    linked=[row['id'] for row in per_file[file] if row['first']<=n<=row['last']]
                    kind='blank' if not line.strip() else 'comment' if line.lstrip().startswith('#') else 'yaml_scalar'
                    if not linked and kind=='yaml_scalar':
                        kind='yaml_structure'
                        indent=len(line)-len(line.lstrip())
                        following=spec['raw'].decode('utf-8-sig').splitlines()
                        end=n
                        while end<len(following):
                            v=following[end]
                            if v.strip() and not v.lstrip().startswith('#') and len(v)-len(v.lstrip())<=indent:break
                            end+=1
                        linked=[row['id'] for row in per_file[file] if n<row['first']<=end]
                    out.execute('INSERT INTO schema_rule_line_coverage VALUES(?,?,?,?,?)',(file,n,kind,a.j(linked),line))
            measured=presence(out,specs)
            for f in measured:
                if f['state']!='sample_presence_recorded':
                    item=next(row for row in rows if row['section']==f['field'] and f['family'] in row['path'] and row['path'][-1]=='vorkommen')
                    status='schema_conflict_open' if f['state']=='source_counterexample_to_never' else 'typed_field_coverage_open'
                    why=('Typed source presence contradicts the family never expectation.' if f['state']=='source_counterexample_to_never' else
                         'The source target is not populated for every expected document. This is an explicit open extraction/field-mapping item, not silently treated as absence.')
                    out.execute('UPDATE schema_rule_ledger SET status=?,reason=?,next_action=? WHERE id=?',
                      (status,why,'Inspect the named typed source target and source literal before closing this occurrence rule.',item['id']))
                    item.update(status=status,reason=why,next_action='Inspect the named typed source target and source literal before closing this occurrence rule.')
            for row in rows:
                observations=[x for x in measured if x['field']==row['section'] and (not any(str(y).startswith(('A_','B_','C_')) for y in row['path']) or x['family'] in row['path'])]
                row['result']['field_observations']=observations
                row['result']['test_relation']='related_domain_checks_not_independent_full_clause_proof'
                out.execute('UPDATE schema_rule_ledger SET result=? WHERE id=?',(a.j(row['result']),row['id']))
        states=dict(out.execute('SELECT status,count(*) FROM schema_rule_ledger GROUP BY status'))
        result=dict(source_files=6,yaml_scalars=sum(r['kind']=='scalar' for r in rows),comment_blocks=sum(r['kind']=='comment' for r in rows),inline_comments=sum(r['kind']=='inline_comment' for r in rows),ledger_rows=len(rows),
                    statuses=states,checks=len(checked['tests']),source_findings=len(checked['findings']),field_presence=measured,
                    application_geometry=geometry['application_gate'],non_application_geometry_differences=len(geometry['findings']),
                    scope_note='Complete source inventory and explicit statuses; not a claim that every Schema rule or every source scope is closed.')
        (a.BASE/'schema-audit/rule-ledger.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2),encoding='utf8')
        (a.BASE/'schema-audit/summary.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf8')
    print(a.j({k:v for k,v in result.items() if k not in ('field_presence',)}))
    return result

def main():
    parser=argparse.ArgumentParser();parser.add_argument('command',nargs='?',default='check',choices=['check','pruefen','inventory','show','zeigen','learn','lernen']);parser.add_argument('identifier',nargs='?');parser.add_argument('--reuse-checks',action='store_true');args=parser.parse_args()
    if args.command in ('inventory','show','zeigen'):
        saved=a.BASE/'schema-audit/rule-ledger.json'
        rows=json.loads(saved.read_text(encoding='utf8')) if args.command!='inventory' and saved.exists() else all_items(load_specs())
        if args.identifier:rows=[r for r in rows if args.identifier in r['id'] or args.identifier in r['pointer']]
        print(json.dumps(rows,ensure_ascii=False,indent=2));return
    if args.command in ('learn','lernen'):
        source=a.BASE/'schema-audit/check-results.json'
        if not source.exists():checks.run()
        headings=json.loads(source.read_text(encoding='utf8'))['headers']
        target=a.BASE/'schema-audit/observed-headings.json'
        target.write_text(json.dumps(headings,ensure_ascii=False,indent=2),encoding='utf8')
        print(str(target)+'; original 04_abnahme.yaml is not overwritten.');return
    build(not args.reuse_checks)
if __name__=='__main__':main()

