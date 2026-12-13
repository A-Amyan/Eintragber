"""Executable checks used by the item-by-item Schema ledger. No UI/cloud work."""
from collections import Counter,defaultdict
from contextlib import closing
from pathlib import Path
from hashlib import sha256
import ast,json,re,sqlite3,zlib
import schema_alignment as a
import schema_complete_relations as rel
import schema_rules_runtime as r
from schema_spec import load_specs,all_items

def fixtures():
    events=[]
    def check(name,group,actual,expected,why):
        if actual!=expected:raise AssertionError((name,actual,expected))
        events.append(dict(id=name,group=group,kind='synthetic_fixture',result='passed',assertion=why,actual=actual,expected=expected))
    check('type.unbalanced_parentheses','identity',sorted(rel.split_printed_types('AX1T(EU,\nM)\nJC\nJC-HME')),['AX1T(EU,M)','JC','JC-HME'],'Wrapped parentheses join inside a name; distinct physical lines remain distinct types.')
    check('type.comma','identity',sorted(rel.split_printed_types('164, 164 AMG')),['164','164 AMG'],'Comma separates names only outside parentheses.')
    check('type.slash_is_not_alias','identity',sorted(rel.split_printed_types('A-H/Monocab/V\nGG/GY')),['A-H/Monocab/V','GG/GY'],'Slash identity preserved; no guessed alias expansion.')
    for kind,text,types in [
      ('stack_extras','VW Golf VII\n1,5TSI\nPHEV\n- incl. Facelift 2016\nAU\ne1*2007/46*2060*..',['AU']),
      ('stack_trailing_name','Kia cee d\nED\ne4*2007/46*0123*..\n- pro_cee d\n-SW',['ED']),
      ('stack_blank','NISSAN\n370Z\nZ34\n\ne13*2001/116*1006*..',['Z34'])]:
        check('type.'+kind,'identity',sorted(rel.type_set({'vehicle_group':{'literal':text}},[])),types,'Type is anchored before approval; engine, year and trade-name continuations do not replace it.')
    for name,text,expected in [
      ('wrap','e6*2001/116*\n0103*00-05',['e6*2001/116*0103*00-05']),
      ('shared','e1*2001/116*\n0369*00-16;\n0374*00-01;\n0375*00',['e1*2001/116*0369*00-16','e1*2001/116*0374*00-01','e1*2001/116*0375*00']),
      ('five_digit','e5*2018/858*00192*..',['e5*2018/858*00192*..']),
      ('ks','e1*KS*0007*..',['e1*KS*0007*..']),
      ('national','906 KA 30 / L765; F619/1',['L765','F619/1']),
      ('retain_bad_d','e1*98/14D0043*..',[])]:
        check('approval.'+name,'approvals',r.approvals(text,national=name=='national'),expected,'Preserve the complete printed approval, inherited prefix or national suffix; do not repair D.')
    for label,text,kind,values in [
      ('range','85 - 135','range',[85,135]),('single','32','single',[32]),('list','55, 60','list',[55,60]),
      ('parenthesis','65 (130)','range',[65,130]),('written','81 bis 125','range',[81,125]),
      ('engine_list','180,228','list',[180,228])]:
        actual=r.power(text);check('power.'+label,'power',[actual['kind'],actual['values']],[kind,values],'Lists, singleton and ranges remain different kinds.')
    check('power.year_not_plausible','power',r.power('2006-2017')['plausible'],False,'A model-year-shaped range cannot pass the 15–700 kW plausibility check.')
    check('power.no_approval_fragment','power',r.power('2*.. 32')['kind'],'unparsed_source_literal','An approval fragment is not a motor-power value.')
    check('power.empty','power',r.power('')['kind'],'not_stated_in_source_cell','An empty source cell is retained without inventing a power restriction.')
    for label,text,size,li,speed in [
      ('load','215/50R17 91','215/50R17',[91],None),
      ('load_speed','225/35R18 87W','225/35R18',[87],'W'),
      ('dash','195/65R15-91V','195/65R15',[91],'V'),
      ('zr','235/30ZR20 88Y','235/30ZR20',[88],'Y'),
      ('legacy_hr','185/65HR15 M+S','185/65HR15',[],'H'),
      ('code_not_li','215/50R17 11A','215/50R17',[],None)]:
        value=a.parse_tire(text)[0];check('tyre.'+label,'tyres',[value['size'],value['load_index'],value['speed']],[size,li,speed],'Tyre suffix is local to the source tyre cell; invalid load index is not accepted.')
    check('tyre.winter_not_shared','tyres',[v['winter_marking'] for v in a.parse_tire('205/50R17 89 M+S\n225/45R17 91W')],['M+S',None],'M+S on one inline tyre cannot qualify another.')
    check('tyre.commercial','tyres',a.parse_tire('215/65R16C')[0]['commercial'],True,'Commercial C suffix retained.')
    check('tyre.highload','tyres',a.parse_tire('HL 245/40R19 101Y')[0]['high_load'],True,'HL prefix retained.')
    headers=[
      ('A',['Fahrzeugtyp','Betriebserlaubnis','kW','Reifen','Auflagen zu Reifen','Auflagen'],'A_fahrzeugtyp'),
      ('A_wrap',['Fahrzeugtyp','Betriebserlaubnis','kW','Reifen','Auflagen\nzu Reifen','Auflagen'],'A_fahrzeugtyp'),
      ('A_wheel',['Fahrzeugtyp','Betriebserlaubnis','kW','Reifen','Radgröße','Radaus-\nführung','Hinweise'],'A_fahrzeugtyp'),
      ('B_wrap',['Handelsbezeichnung\nFahrzeug-Typ\nABE/EWG-Nr.','kW-\nBereich','Reifen','Reifenbezogene Auflagen und Hin-\nweise','Auflagen und Hinweise'],'B_handelsbezeichnung'),
      ('B_space',['Handelsbezeichnung','kW Bereich','Reifen/','Reifenbezogene Auflagen','Allgemeine Auflagen'],'B_handelsbezeichnung'),
      ('B_bilingual',['Handelsbezeichnung\nFahrzeug-Typ\nABE/EWG-Nr.\nVehicle manufacturer/\nmodel name/ type/\napproval number','kW-Bereich\nPower range','Reifen\nTire size','Reifenbezogene Auflagen und Hinweise','Auflagen und Hinweise'],'B_handelsbezeichnung'),
      ('C',['Motorleistung\n(kW)','Handelsbezeichnungen','zulässige Reifengrößen\nvorne und hinten, ggf. Auflagen','Auflagen und Hinweise'],'C_motorleistung')]
    for name,cells,family in headers:
        decision=r.header_decision(cells);check('header.'+name,'headers',[decision['state'],decision.get('family')],['known',family],'Physical header-cell roles handle wraps, bilingual lines and special columns.')
    for name,cells in [('two',['Fahrzeugtyp','kW','Reifen','Reifen']),('zero',['Fahrzeugtyp','kW','Auflagen zu Reifen'])]:
        check('header.quarantine_'+name,'headers',r.header_decision(cells)['state'],'quarantine_ambiguous_tire_columns','Never import a table with zero/two tyre columns as a guessed fitment table.')
    check('approval.followed_qualifier','approvals',r.approvals('e8*2007/46*0272*..\\n- Frontantrieb'),['e8*2007/46*0272*..'],'A qualifier on the following line cannot invalidate a complete approval.')
    check('approval.open_then_qualifier','approvals',r.approvals('e1*2001/116*0307*37-..\\n- Limousine / Variant'),['e1*2001/116*0307*37-..'],'Open-ended extension followed by body text remains complete.')
    check('approval.ks_directive','approvals',r.approvals('e13*KS07/46*1629*..'),['e13*KS07/46*1629*..'],'Printed KS directive prefix must not be dropped.')
    check('approval.open_extension','approvals',r.approvals('e2*2001/116*0363*07-..'),['e2*2001/116*0363*07-..'],'Open upper extension is retained as printed, not truncated to 07.')
    check('approval.single_dot','approvals',r.approvals('e11*2001/116*0308*.'),[],'A single final source dot is not guessed into two dots.')
    check('date.no_18th_month','technical',r.manufacturing_date('18/12')['month'],None,'Printed 18/12 is not a valid calendar-month token; no week convention is inferred.')
    check('date.year_not_guessed','technical',r.manufacturing_date('08/20')['full_year'],None,'Two-digit year retains its literal century uncertainty.')
    check('date.full_year','technical',r.manufacturing_date('04/2019')['full_year'],2019,'Explicit full year remains a full year.')
    check('namespace.same_code_different_family','conditions',[r.namespace_contract(f,['A10'])['namespace'] for f in ('B_handelsbezeichnung','C_motorleistung')],['ALPHA_RHEINLAND','ALPHA_RA'],'A10 spelling cannot select its semantic meaning across families.')
    check('namespace.numeric_does_not_override','conditions',r.namespace_contract('B_handelsbezeichnung',['141','10B','0A1'])['namespace'],'ALPHA_RHEINLAND','Numeric code spelling alone cannot override the known B namespace or copy a numeric-family definition.')
    check('namespace.numbered_local','conditions',r.namespace_contract('A_fahrzeugtyp',['1','2','33'])['namespace'],'DOCUMENT_LOCAL_NUMBERED','Short local numbered clauses stay document-local.')
    check('namespace.unknown_family','conditions',r.namespace_contract('unknown',['A10'])['namespace'],None,'Unknown family cannot select a namespace from a familiar-looking code.')
    check('namespace.verified_issuer_conflict','conditions',r.namespace_contract('B_handelsbezeichnung',['A10'],'ALPHA_RA')['namespace'],None,'An explicitly verified contradictory annex-issuer context requires review, not a guessed namespace.')
    specs=load_specs();own=[v['muster'] for v in specs['01_erkennung.yaml']['data']['einlass']['eigene_ausgabe']['marken']]
    features={'legal_basis':'StVZO','subject':'Sonderrad','issuer':'Hersteller'}
    for i,marker in enumerate(['Eintragbar · Auftragsblatt','https://eintragbar.de/','Datenstand 2026-11-05','Erfasst sind zurzeit die Räder von']):
        check('admission.own_'+str(i),'admission',r.source_admission(marker+' StVZO Sonderrad Hersteller',own,features)['rejected'],True,'Every configured own-output marker rejects even an otherwise plausible report.')
    check('admission.no_features','admission',r.source_admission('unrelated text',own,features)['rejected'],True,'No legal/subject/issuer source feature means rejection.')
    check('admission.partial_features','admission',r.source_admission('Sonderrad',own,features)['missing_features'],['legal_basis','issuer'],'Missing individual source features are explicitly recorded.')
    check('admission.any_conflict','admission',r.identity_consistency(['53344'],['53344','54566']),'conflict','Intersection alone cannot conceal another contradictory ABE.')
    check('admission.identity_match','admission',r.identity_consistency(['53344'],['53344']),'match','Equal explicit ABE sets agree.')
    check('admission.no_identity','admission',r.identity_consistency(['53344'],[]),'not_evaluable_both_identifiers_not_stated','Missing footer is not a successful comparison.')
    check('role.abe_impact','roles',r.classifier_guard('Verwendungsbereichsgutachten zu entnehmen 215/45R20',False,True,True),'pure_abe_no_fitment_rows','Impact-test tyres cannot create application rows.')
    check('role.general','roles',r.classifier_guard('Raddaten',False,True,True),'general_part_no_fitment_rows','A general part stays present without invented application rows.')
    check('role.unknown','roles',r.classifier_guard('unknown',False,False,False),'unknown_quarantine_no_import','Unknown construction is quarantined.')
    check('absence.no_false_bodywork','absence',r.missing_message('nacharbeit','meist',{}),'Keine Maßangabe zugeordnet; die Auflagen dieser Zeile prüfen.','An empty bodywork field is not proof of no work required.')
    check('absence.unknown_sentence','absence',r.missing_message('unknown','nie',{}),None,'No invented absence wording for a field without a configured sentence.')
    check('metrics.rare_excluded','occurrence',r.occurrence_metric('selten',2,4,'exclude')['denominator'],0,'02 header rare-exclusion policy is computed separately.')
    check('metrics.rare_included','occurrence',r.occurrence_metric('selten',2,4,'include')['denominator'],4,'03 rare-inclusion policy is computed separately; no silent reconciliation.')
    check('metrics.never','occurrence',r.occurrence_metric('nie',0,4)['denominator'],0,'Never-expected families do not inflate the denominator.')
    check('hardware.unf','technical',__import__('schema_structured_values').parse_hardware('Kegelbundmuttern 1/2" UNF')['thread']['system'],'UNF','Imperial thread literal retained.')
    value=__import__('schema_structured_values').parse_hardware('Kugelbundschrauben M14x1,5, Durchm. 60 mm')
    check('hardware.suspect_preserved','technical',value['seat_diameter_mm'],60.0,'A suspect 60-mm printed ball diameter is not corrected or treated as radius.')
    check('hardware.radius','technical',__import__('schema_structured_values').parse_hardware('Kugel R13 M14x1,5')['seat_radius_mm'],13.0,'Radius and diameter remain different attributes.')
    check('geometry.native_segments_fixtures','geometry',__import__('schema_rules_geometry').fixtures(),3,'Native geometry rectangles, finite edge coverage and segment joining have three independent assertions.')
    return events

def corpus(src,out):
    tests=[];findings=[];headers=[];snap=Counter()
    def test(name,group,value,assertion):
        tests.append(dict(id=name,group=group,kind='frozen_54_corpus',result='passed',assertion=assertion,actual=value))
    def finding(group,doc,page,reason,proof=None,severity='FUND',application=None):
        findings.append(dict(group=group,document=doc,page=page,reason=reason,proof=proof or {},severity=severity,application=application))
    specs=load_specs()
    applications=list(out.execute('SELECT * FROM schema_case'))
    family_docs=dict(out.execute('SELECT document,family FROM schema_document WHERE family IS NOT NULL'))
    classifications=defaultdict(set)
    table_rows=list(src.execute('SELECT * FROM category_table'))
    for table in table_rows:
        cs=a.cells(src,table);head,roles,family=a.classify(cs)
        if not family:continue
        classifications[table['document']].add(family)
        values=[c for c in cs if c['row_index']==head]
        lines=sorted({n for cell in values for n in json.loads(a.proof_cell(src,table,cell)['lines'])})
        actual=[rel.profile_source_line(src,row)['literal'] for row in src.execute('SELECT * FROM block WHERE document=? AND page=? AND seq IN (SELECT value FROM json_each(?)) ORDER BY seq',(table['document'],table['page'],a.j(lines)))]
        zone=' / '.join(a.norm(v) for v in actual if a.norm(v))
        allowed=specs['04_abnahme.yaml']['data']['kopfzonen'][family]
        vocabulary=set(specs['04_abnahme.yaml']['data']['wortschatz'][family])
        tokens=set(' '.join(a.norm(v) for v in actual).split())
        unknown=sorted(tokens-vocabulary)
        if unknown:finding('headers',table['document'],table['page'],'Header vocabulary not present in the learned catalogue: '+', '.join(unknown),dict(table_id=table['id'],lines=lines,zone=zone))
        headers.append(dict(table_id=table['id'],document=table['document'],page=table['page'],family=family,head=head,roles=roles,zone=zone,
                            known_exact_zone=zone in allowed,unknown_words=unknown,lines=lines))
    assert len(headers)==250,len(headers)
    assert all(len(v)==1 for v in classifications.values())
    assert dict((k,next(iter(v))) for k,v in classifications.items())==family_docs
    test('corpus.header_roles','headers',dict(all_grids=len(table_rows),application_grids=len(headers),family_documents=len(family_docs)),'Every known application grid classified from its physical header; no filename classification.')
    test('corpus.no_mixed_family','roles',len(classifications),'No document mixes incompatible application header forms.')
    assert len(applications)==2088
    checked=0;empty=0
    for case in applications:
        fields=json.loads(case['fields']);tire=fields.get('tire') or fields.get('tire_with_conditions')
        assert tire
        for field,p in fields.items():
            if not p.get('cell_id'):continue
            physical=src.execute('SELECT * FROM table_cell_verification WHERE cell_id=?',(p['cell_id'],)).fetchone()
            assert physical and physical['document']==case['document'] and physical['page']==case['page']
            source_literal=a.norm(a.decode(physical['raw'],case['document']))
            if p.get('method')=='verified_printed_qualifier':
                assert a.norm(p['literal']) in source_literal,(case['application'],field)
            else:assert source_literal==a.norm(p['literal']),(case['application'],field)
            checked+=1
            if not a.norm(p['literal']):empty+=1
        typed_approval=out.execute("SELECT value FROM schema_value WHERE application=? AND field='approval_set'",(case['application'],)).fetchone()
        source=fields.get('type_approval') or fields.get('vehicle_group')
        if source:
            tokens=r.approvals(source['literal'],national='type_approval' in fields)
            assert (json.loads(typed_approval[0]) if typed_approval else [])==tokens
        if 'power' in fields:
            actual=out.execute("SELECT value FROM schema_value WHERE application=? AND field='engine_power_kw'",(case['application'],)).fetchone()
            assert actual and json.loads(actual[0])==r.power(fields['power']['literal'])
        values=[json.loads(v[0]) for v in out.execute("SELECT value FROM schema_value WHERE application=? AND field='tire_specification' ORDER BY ordinal",(case['application'],))]
        assert values==a.parse_tire(tire['literal'])
        for v in values:
            assert all(50<=li<=130 for li in v['load_index'])
            assert 125<=v['width']<=355 and 20<=v['ratio']<=85 and 10<=v['diameter']<=24
            snap['typed_tyres']+=1
    test('corpus.physical_source_cells','geometry',dict(applications=2088,source_fields=checked,empty_source_cells=empty),'Every application raw field equals its own captured physical cell, including empty cells; no neighbour carry-over.')
    assert src.execute('SELECT count(*) FROM table_unassigned_glyph').fetchone()[0]==0
    test('corpus.table_glyph_rest','geometry',0,'No captured table glyph remains unassigned in the stored independent grid verification.')
    test('corpus.tyre_values','tyres',snap['typed_tyres'],'All structured tyre values reproduce their own source tyre cells, with bounded load/size fields.')
    test('corpus.approval_sets','approvals',len(applications),'Every typed approval set matches the corrected same-cell parser; original spelling remains separately stored.')
    test('corpus.power_values','power',len(applications),'Every power record equals its source-only parse, preserving list/range/parenthesis distinction.')
    pairs=0
    for case in out.execute("SELECT * FROM schema_case WHERE document IN (SELECT document FROM schema_document WHERE family='C_motorleistung')"):
        table=src.execute('SELECT * FROM category_table WHERE id=?',(case['table_id'],)).fetchone()
        actual=a.c_types(src,table)
        stored=[(v['vehicle_type'],v['approval']) for v in out.execute('SELECT * FROM schema_type_approval WHERE application=? ORDER BY ordinal',(case['application'],))]
        assert [(x,y) for x,y,p in actual]==stored and all(t not in ('W906','W907') for t,g in stored)
        pairs+=len(stored)
    test('corpus.c_true_types','identity',pairs,'C type blocks anchored by printed markers and header source lines, including national approvals; no 80-point cutoff.')
    assert pairs==15
    assert out.execute('SELECT count(*) FROM schema_namespace_review').fetchone()[0]==30
    for row in out.execute('SELECT * FROM schema_condition'):
        doc=json.loads(row['row_source'])['document']
        assert doc==out.execute('SELECT document FROM schema_case WHERE application=?',(row['application'],)).fetchone()[0]
        for p in json.loads(row['sources']):assert p['document']==doc
        assert row['namespace']
    test('corpus.document_local_namespace','conditions',out.execute('SELECT count(*) FROM schema_condition').fetchone()[0],'Every code retains a namespace and same-document definition; absent meaning is not borrowed from another namespace.')
    cbindings=list(out.execute('SELECT * FROM schema_rule_c_fastener'))
    assert len(cbindings)==5
    for row in cbindings:
        if row['code']=='BF1':
            assert row['torque_nm']==204 and json.loads(row['axles'])==[1,2]
            assert out.execute("SELECT 1 FROM schema_condition WHERE application=? AND code='BF1'",(row['application'],)).fetchone()
        else:assert row['torque_nm']==180
        assert json.loads(row['sources']) and json.loads(row['row_sources'])
    test('corpus.c_fastener_axes','technical',len(cbindings),'C hardware bindings preserve code/type scope, fastening axle, original kit cell (including blank) and numeric torque.')
    mm=list(out.execute('SELECT * FROM schema_rule_document_metadata'))
    for row in mm:
        p=json.loads(row['source'])
        assert src.execute('SELECT 1 FROM block WHERE document=? AND page=? AND seq=?',(p['document'],p['page'],json.loads(p['lines'])[0])).fetchone()
    test('corpus.typed_document_metadata','metadata',len(mm),'Typed report/ABE/service/date/party values have explicit label or name and native source lines.')
    assert out.execute("SELECT 1 FROM schema_rule_document_metadata WHERE document LIKE '7cc4%' AND field='kba_p_registration' AND value=?", (a.j('KBA-P 00004-96'),)).fetchone()
    test('corpus.kba_en_dash','metadata',1,'RZ KBA – P spelling is captured with its original source.')
    cdate=list(out.execute("SELECT * FROM schema_rule_technical_cell WHERE field='manufacturing_date'"))
    assert len(cdate)==1
    for row in cdate:finding('occurrence',row['document'],json.loads(row['source'])['page'],'Schema says C manufacturing date never occurs, but this source explicitly states 04/2019.',json.loads(row['source']),severity='HINWEIS')
    test('corpus.c_manufacturing_date_counterexample','occurrence',1,'A real source counterexample is retained; Schema never does not erase an explicit value.')
    admission=list(out.execute('SELECT * FROM schema_document_admission'))
    matched=missing=0
    for row in admission:
        heads=json.loads(row['abe_head']);feet=json.loads(row['abe_footer'])
        state=r.identity_consistency(heads,feet)
        assert row['state']=='accepted_source_shape_not_authentication' and state!='conflict'
        if state=='match':matched+=1
        else:missing+=1
        for p in json.loads(row['evidence']):
            if p.get('method')=='original_vertical_glyphs_exact_position_overprint_dedup':
                assert len(p['bbox'] if isinstance(p['bbox'],list) else json.loads(p['bbox']))==4
    test('corpus.admission_and_footer','admission',dict(documents=len(admission),head_footer_matches=matched,identity_not_evaluable=missing),'Vertical footer glyph evidence enables actual equality checks; absent footer is explicitly unevaluable.')
    assert matched==30 and missing==24
    for doc,pdf in src.execute('SELECT document,pdf FROM source_pdf'):assert sha256(pdf).hexdigest()==doc
    test('corpus.source_hashes','source_integrity',54,'All embedded original source PDF hashes still equal their document identities.')
    for table in ['schema_rule_document_metadata','schema_rule_technical_cell','schema_rule_c_fastener','schema_rule_value_finding']:
        assert not out.execute('PRAGMA foreign_key_check('+table+')').fetchall()
    test('corpus.field_table_integrity','source_integrity',4,'No foreign-key errors in the additive field-completion tables.')

    # Independently specified expected values from the printed technical rows.
    for prefix,variant,load in [('593f6793','8955',625),('cec8618d','8860',615)]:
        doc=next(d for d in family_docs if d.startswith(prefix))
        for field,expected in [('wheel_load',str(load)),('rolling_circumference','1937'),('manufacturing_date','18/12'),('centring_ring','ohne')]:
            got=[a.norm(v[0]) for v in out.execute("SELECT literal FROM schema_technical_value WHERE document=? AND field=? ORDER BY row_index",(doc,field))]
            assert got==[expected,expected],(prefix,field,got)
        vals=[json.loads(v[0]) for v in out.execute("SELECT structured FROM schema_technical_value WHERE document=? AND field='manufacturing_date'",(doc,))]
        assert all(v['month'] is None and v['first_token']==18 for v in vals)
    test('corpus.steel_technical_rows','technical',dict(documents=2,rows=4),
         'Both printed steel-wheel variant rows retain 625/615 kg, 1937 mm, ohne ring and unresolved 18/12; no impossible month.')
    expected_rings={'020d1c62':'Ø66,6x57,1','4c3245fc':'Ø72,6-Ø66,1','539446bb':'Ø72,6-Ø66,1','a7d99d43':'Ø72,6-Ø67,1'}
    for prefix,ring in expected_rings.items():
        values=[json.loads(v[0]) for v in out.execute("SELECT structured FROM schema_technical_value WHERE field='centring_ring' AND document LIKE ?",(prefix+'%',))]
        assert any(ring in v.get('printed_ring_literals',[]) for v in values),(prefix,ring)
    test('corpus.b_combined_rings','technical',4,'Four independently annotated B ring literals are present; combined marking cell and variant uncertainty remain available.')
    sections=list(out.execute("SELECT * FROM schema_general_note WHERE scope='explicit_heading_delimited_native_section'"))
    assert len(sections)==7
    for prefix in ('135a8ae7','7cc4b405'):
        assert out.execute("SELECT 1 FROM schema_general_note WHERE document LIKE ? AND role='general_requirements' AND literal LIKE '%Fahrzeugsysteme%'",(prefix+'%',)).fetchone()
    for prefix in ('0c23de1a','265e772e'):
        assert out.execute("SELECT 1 FROM schema_general_note WHERE document LIKE ? AND scope='explicit_safety_paragraph_start' AND literal LIKE '%funktionsfähig bleiben.%'",(prefix+'%',)).fetchone()
    for r0 in sections:
        for p in json.loads(r0['sources']):
            ns=json.loads(p['lines']) if isinstance(p['lines'],str) else p['lines']
            assert p['document']==r0['document'] and all(src.execute('SELECT 1 FROM block WHERE document=? AND page=? AND seq=?',(p['document'],p['page'],n)).fetchone() for n in ns)
    test('corpus.explicit_general_sections','general',len(sections),'Explicit general headings and two source-only safety paragraphs preserve original lines across page breaks; no conditional code is promoted to a global rule.')
    known_report_fields={'performed_tests','chassis_strength_tests','test_results','commissioning_party','manufacturer_label','wheel_load_test_report'}
    assert {row[0] for row in out.execute('SELECT DISTINCT field FROM schema_document_section')}.issubset(known_report_fields)
    assert out.execute('SELECT count(*) FROM schema_rule_native_section').fetchone()[0]>=7
    test('corpus.report_section_compatibility','general',len(known_report_fields),'New general/source sections use their own typed table; the existing report-section contract and worksheet renderer remain compatible.')

    for row in out.execute('SELECT * FROM schema_pair_link'):
        assert row['document']==out.execute('SELECT document FROM schema_case WHERE application=?',(row['application'],)).fetchone()[0]
        assert out.execute('SELECT 1 FROM schema_condition WHERE application=? AND field=? AND code=?',(row['application'],row['field'],row['code'])).fetchone()
        assert row['front'] and row['rear'] and json.loads(row['sources'])
    test('corpus.pair_link_provenance','pairing',out.execute('SELECT count(*) FROM schema_pair_link').fetchone()[0],
         'Pair records retain both printed sizes and exact document-local row-code reference. This does not prove every fitment restriction.')
    for row in out.execute('SELECT * FROM schema_profile_link'):
        assert out.execute('SELECT 1 FROM schema_profile_value WHERE document=? AND page=? AND code=? AND ordinal=?',(row['document'],row['page'],row['code'],row['ordinal'])).fetchone()
        assert out.execute('SELECT 1 FROM schema_condition WHERE application=? AND field=? AND code=?',(row['application'],row['field'],row['code'])).fetchone()
    test('corpus.profile_links','profiles',out.execute('SELECT count(*) FROM schema_profile_link').fetchone()[0],
         'Every stored profile link has its exact printed target and source row-code; scope review remains separate.')
    amount=out.execute('SELECT count(*) FROM schema_rule_text_accounting').fetchone()[0]
    assert amount==out.execute("SELECT count(*) FROM inventory_item WHERE kind='native_line'").fetchone()[0]==24585
    assert not out.execute("SELECT 1 FROM schema_rule_text_accounting WHERE reason IS NULL OR trim(reason)='' LIMIT 1").fetchone()
    assert not out.execute("SELECT 1 FROM schema_rule_text_accounting q LEFT JOIN inventory_item i ON i.id=q.item WHERE i.id IS NULL OR q.document<>i.document OR q.page<>i.page OR q.lines<>i.lines LIMIT 1").fetchone()
    test('corpus.ordered_text_accounting','source_integrity',amount,'All native inventory lines have ordered source identity and a typed-reference, physical-table, prior-review, blank or explicit-open reason; this is accounting, not semantic closure.')
    hw=list(out.execute('SELECT * FROM schema_rule_hardware_statement'))
    for row in hw:
        assert re.match(r'^Befestigungsteile\s*:',a.norm(row['literal'])) and json.loads(row['sources'])
        assert row['scope']=='printed_hardware_statement_selector_not_resolved'
    test('corpus.hardware_statements','technical',len(hw),'Explicit hardware paragraphs preserve complete local type selector; capture does not assign one candidate to every vehicle on a page.')
    for row in out.execute('SELECT * FROM schema_rule_value_finding'):
        p=json.loads(row['source']);p=p[0] if isinstance(p,list) else p
        assert p['document']==row['document'] and p['page'] and p['lines']
        finding(('approvals' if row['field']=='approval_set' else 'technical'),row['document'],p['page'],row['reason'],
                dict(source=p,field=row['field'],kind=row['kind']),severity='HINWEIS',application=row['application'] or None)
    test('corpus.unparsed_values_retained','source_integrity',out.execute('SELECT count(*) FROM schema_rule_value_finding').fetchone()[0],
         'Malformed or ambiguous printed values retain their source and explicit unresolved reason; no guessed correction.')

    return tests,findings,headers

def run():
    (a.BASE/'schema-audit').mkdir(parents=True,exist_ok=True)
    f=fixtures()
    with closing(sqlite3.connect(a.SOURCE.as_uri()+'?mode=ro',uri=True)) as src,closing(sqlite3.connect(a.OUT)) as out:
        src.row_factory=out.row_factory=sqlite3.Row
        c,findings,headers=corpus(src,out)
    result=dict(status='passed',tests=f+c,findings=findings,headers=headers,
                note='Fixture tests and frozen-corpus checks are separate. Source findings do not become guessed corrections.')
    (a.BASE/'schema-audit/check-results.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf8')
    print(a.j(dict(tests=len(f+c),fixtures=len(f),corpus=len(c),findings=len(findings))))
    return result
if __name__=='__main__':run()

