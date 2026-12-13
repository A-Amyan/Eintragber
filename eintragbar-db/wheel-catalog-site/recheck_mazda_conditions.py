"""Recheck Mazda application columns, complete same-document clauses and qualified appendices."""
from collections import Counter, defaultdict
from contextlib import closing
from pathlib import Path
import hashlib
import json
import re
import sqlite3

from verify_visual_clause_continuations import anchors

BASE = Path(__file__).resolve().parent
VERSION = 'mazda-columns-and-clauses-v1'
DOCS = [
 ('0e35494a2523bc224b37f92960320189c0ae8648aace8f67c58a6a65a0a16e6d',6,11,12,26),
 ('a372fabbf6d6b93a3b4810d0d07bbdd4f137cfce4b70e6954ae44b13d7ad49ba',7,13,14,19),
 ('bd8364849e851eb0e38a1bab30b6b8569f73426a3d4e8bf73003160d5208a172',6,10,11,15),
]
def j(value):
    return json.dumps(value,ensure_ascii=False,separators=(',',':'))
def norm(text):
    return ' '.join((text or '').replace('\\n',' ').replace('\\"','"').split())

def page_lines(src,out,doc,page):
    seqs = []
    for row in src.execute('SELECT seq,raw,bbox FROM block WHERE document=? AND page=? ORDER BY seq',(doc,page)):
        box = json.loads(row['bbox'])
        if (111 <= box[1] < 741 and box[2]>28 and row['raw'].strip()
                and not re.search(r'Benannt unter|von der Benennungsstelle',row['raw'])
                and not re.fullmatch(r'[\d§*\s]+',row['raw'])):
            seqs.append(row['seq'])
    return anchors(src,out,doc,page,seqs)

def paragraphs(src,out,doc,first,last):
    result = {}
    current = None
    for page in range(first,last+1):
        for line in page_lines(src,out,doc,page):
            match = re.match(r'^([0-9A-Z]{3})\)\s',line['literal'])
            if match:
                current = match[1]
                assert current not in result,(doc,current)
                result[current] = []
            if current:
                result[current].append(line)
    return result

def profile(src,out,doc,page):
    lines = page_lines(src,out,doc,page)
    start = next(i for i,e in enumerate(lines) if e['literal']=='Fahrzeug:')
    lines = lines[start:]
    selector = {}
    selector_proof = []
    for e in lines:
        match = re.match(r'^(Hersteller|Fahrzeugtyp|Genehm\.Nr\.|Handelsbez\.|Variante\(n\)):\s*(.*)',e['literal'])
        if match:
            selector[match[1]] = match[2]
            selector_proof.append(e)
    assert 'Fahrzeugtyp' in selector and 'Genehm.Nr.' in selector,(doc,page)
    values = []
    for e in lines:
        match = re.match(r'^([0-9A-Z]{3})\s+x\s*=\s*(\d+)\s+[xy]\s*=\s*(\d+)\s+(?:(\d+)\s+)?(VA|HA)$',e['literal'])
        if match:
            code,x,y,widen,axle = match.groups()
            values.append(dict(code=code,x_mm=int(x),y_mm=int(y),
                               widen_by_mm=int(widen) if widen else None,axle=axle,source=e))
    assert values,(doc,page)
    return selector,selector_proof,values

SCHEMA = """
CREATE TABLE IF NOT EXISTS mazda_recheck_history(
 application TEXT,field TEXT,code TEXT,version TEXT,snapshot TEXT NOT NULL,
 PRIMARY KEY(application,field,code,version));
CREATE TABLE IF NOT EXISTS mazda_condition_review(
 application TEXT,field TEXT,code TEXT,version TEXT,literal TEXT NOT NULL,sources TEXT NOT NULL,
 row_source TEXT NOT NULL,torque_relation TEXT NOT NULL,state TEXT NOT NULL,
 PRIMARY KEY(application,field,code),
 FOREIGN KEY(application,field,code) REFERENCES full_application_condition);
CREATE TABLE IF NOT EXISTS mazda_profile_page(
 document TEXT,page INTEGER,selector TEXT NOT NULL,selector_sources TEXT NOT NULL,
 profile_values TEXT NOT NULL,source_png_sha256 TEXT NOT NULL,torque_statement TEXT NOT NULL,
 PRIMARY KEY(document,page),FOREIGN KEY(document,page) REFERENCES inventory_page);
CREATE TABLE IF NOT EXISTS mazda_condition_appendix(
 application TEXT,field TEXT,code TEXT,document TEXT,page INTEGER,kind TEXT,
 scope_state TEXT NOT NULL,note_de TEXT NOT NULL,source TEXT NOT NULL,profile_values TEXT NOT NULL,
 PRIMARY KEY(application,field,code,document,page,kind),
 FOREIGN KEY(application,field,code) REFERENCES mazda_condition_review);
CREATE TABLE IF NOT EXISTS mazda_torque_scope(
 application TEXT PRIMARY KEY REFERENCES inventory_workshop,version TEXT NOT NULL,
 vehicle_selector TEXT NOT NULL,hardware_code TEXT NOT NULL,hardware_options TEXT NOT NULL,
 hardware_sources TEXT NOT NULL,candidates TEXT NOT NULL,result TEXT NOT NULL,note_de TEXT NOT NULL);
"""

def main():
    with closing(sqlite3.connect((BASE/'wheel-catalog.sqlite').as_uri()+'?mode=ro',uri=True)) as src, closing(sqlite3.connect(BASE/'wheel-information-final-review.sqlite')) as out:
        src.row_factory = out.row_factory = sqlite3.Row
        out.execute('PRAGMA foreign_keys=ON')
        out.executescript(SCHEMA)
        targets = [dict(r) for r in out.execute("""SELECT * FROM manufacturer_torque_review
                       WHERE initial_state='conflicting_printed_type_values'""")]
        assert len(targets)==38
        target_ids = {r['application'] for r in targets}
        all_paragraphs = {}
        profile_pages = {}
        counts = Counter()
        with out:
            for doc,lo,hi,first,last in DOCS:
                definitions = paragraphs(src,out,doc,lo,hi)
                all_paragraphs[doc] = definitions
                for page in range(first,last+1):
                    selector,proof,values = profile(src,out,doc,page)
                    image = src.execute('SELECT png FROM page_image WHERE document=? AND page=?',(doc,page)).fetchone()[0]
                    assert not re.search(r'\bNm\b|Anzug', ' '.join(e['literal'] for e in proof+ [v['source'] for v in values]),re.I)
                    out.execute('INSERT OR REPLACE INTO mazda_profile_page VALUES (?,?,?,?,?,?,?)',
                                (doc,page,j(selector),j(proof),j(values),hashlib.sha256(image).hexdigest(),
                                 'Printed profile rows specify bodywork dimensions and VA/HA inspection locations. No wheel-fastener torque assignment in these rows.'))
                    profile_pages[doc,page] = (selector,proof,values)
                    counts['profile_pages_checked'] += 1
            for target in targets:
                app = target['application']
                fields = {r['field']:dict(r) for r in out.execute('SELECT * FROM full_application_field WHERE application=?',(app,))}
                records = out.execute('SELECT * FROM full_application_condition WHERE application=? ORDER BY field,code',(app,)).fetchall()
                for field in ['row_conditions','tire_conditions']:
                    raw = fields[field]['literal']
                    tokens = {x.strip() for x in raw.replace('\n',' ').split(';') if re.fullmatch(r'[0-9A-Z]{3}',x.strip())}
                    observed = {r['code'] for r in records if r['field']==field}
                    assert tokens==observed,(app,field,tokens-observed,observed-tokens)
                for row in records:
                    doc,field,code = row['row_document'],row['field'],row['code']
                    evidence = all_paragraphs[doc][code]
                    literal = norm(' '.join(e['literal'] for e in evidence))
                    assert literal.startswith(code+')')
                    assert not re.search(r'Benannt unter|Benennungsstelle',literal)
                    assert not re.search(r'\s[0-9A-Z]{3}\)\s',literal[4:]),(doc,code,'second clause')
                    out.execute('INSERT OR IGNORE INTO mazda_recheck_history VALUES (?,?,?,?,?)',
                                (app,field,code,VERSION,j(dict(row))))
                    saved = json.loads(out.execute('SELECT snapshot FROM mazda_recheck_history WHERE application=? AND field=? AND code=? AND version=?',
                                                   (app,field,code,VERSION)).fetchone()[0])
                    old_literal = norm(' '.join(e.get('literal','') for e in json.loads(saved['definition'])))
                    if old_literal!=literal:
                        counts['corrected_condition_bindings']+=1
                        counts['corrected_'+doc[:8]+'_'+code]+=1
                    numeric = bool(re.search(r'(?<!\w)(?:110|120|140)\s*(?:Nm|N[·.]m)\b',literal,re.I))
                    relation = ('numeric_torque_rule_requires_review' if numeric else
                                'hardware_selection_only' if code in ('74A','74C') else
                                'condition_does_not_assign_numeric_torque')
                    payload = [dict(document=doc,literal=literal,evidence=evidence)]
                    why = 'Both application columns and complete same-report paragraph boundaries were rechecked against native glyphs, including page continuations and alphabetic next-clause headings.'
                    out.execute('UPDATE full_application_condition SET definition=?,state=?,reason=? WHERE application=? AND field=? AND code=?',
                                (j(payload),'glyph_paragraph_rechecked',why,app,field,code))
                    out.execute("DELETE FROM full_condition_anchor WHERE application=? AND field=? AND code=? AND role IN ('condition_source','condition_continuation')",(app,field,code))
                    for e in evidence:
                        role = 'condition_source' if e['page']==evidence[0]['page'] else 'condition_continuation'
                        out.execute('INSERT OR IGNORE INTO full_condition_anchor VALUES (?,?,?,?,?)',(app,field,code,e['item'],role))
                    out.execute('UPDATE full_condition_check SET method=?,result=?,reason=?,definition_items=? WHERE application=? AND field=? AND code=?',
                                ('same_report_glyph_and_paragraph_boundary_recheck','confirmed',why,j([e['item'] for e in evidence]),app,field,code))
                    out.execute('INSERT OR REPLACE INTO mazda_condition_review VALUES (?,?,?,?,?,?,?,?,?)',
                                (app,field,code,VERSION,literal,j(evidence),j(fields[field]),relation,'source_and_column_rechecked'))
                    counts[field]+=1
                    # Document-local bodywork profiles retain all their printed qualifiers.
                    out.execute('DELETE FROM mazda_condition_appendix WHERE application=? AND field=? AND code=?',(app,field,code))
                    if 'Nacharbeitsprofile' in literal:
                        vehicle_type = fields['vehicle_type']['literal'].replace(' ','')
                        approval = fields.get('type_approval',{}).get('literal','').strip()
                        candidates = [(p,sel,proof,vals) for (dd,p),(sel,proof,vals) in profile_pages.items()
                                      if dd==doc and sel['Fahrzeugtyp'].replace(' ','')==vehicle_type
                                      and sel['Genehm.Nr.'].strip()==approval
                                      and any(v['code']==code for v in vals)]
                        for page,selector,proof,values in candidates:
                            variant = selector.get('Variante(n)','')
                            row_text = fields['row_conditions']['literal']
                            if vehicle_type=='BL' and 'BM/BN' in row_text and '*10' in variant and '2013' in variant:
                                state = 'printed_generation_qualifiers_match'
                                note = 'Der Profilbogen nennt denselben Typ und dieselbe Genehmigung sowie Nachtrag 10 / Modelljahr 2013 wie die Fahrzeugzeile. Maße gelten für die jeweilige Auflage und die bezeichnete Radhausachse.'
                            else:
                                state = 'additional_vehicle_qualifiers_require_check'
                                note = 'Profilbogen nur nach Abgleich seiner zusätzlichen Fahrzeugmerkmale anwenden. '+variant+'. Die vollständige Erfüllung dieser Merkmale ist durch diese Quellzeile nicht belegt.'
                            out.execute('INSERT OR REPLACE INTO mazda_condition_appendix VALUES (?,?,?,?,?,?,?,?,?,?)',
                                        (app,field,code,doc,page,'bodywork_profile',state,note,j(proof),
                                         j([v for v in values if v['code']==code])))
                            counts['bodywork_profile_bindings']+=1
                        if not candidates:
                            counts['profile_reference_without_matching_vehicle_sheet']+=1
                    # Preserve generic drawings as illustrations, with their existing scope restriction.
                    w = src.execute('SELECT table_id,row_index FROM web_application WHERE id=?',(app,)).fetchone()
                    for drawing in src.execute("""SELECT f.*,a.relation FROM drawing_application_reference a
                        JOIN drawing_fact f USING(document,page,kind)
                        WHERE a.table_id=? AND a.row_index=? AND a.field=? AND a.code=?""",(*w,field,code)):
                        source = dict(document=drawing['document'],page=drawing['page'],
                                      lines=json.loads(drawing['lines']),bbox=json.loads(drawing['region']),literal=drawing['value'])
                        out.execute('INSERT OR REPLACE INTO mazda_condition_appendix VALUES (?,?,?,?,?,?,?,?,?,?)',
                                    (app,field,code,drawing['document'],drawing['page'],drawing['kind'],
                                     'generic_condition_illustration_only',
                                     'Allgemeine Auflagenzeichnung. Sie belegt den dargestellten Radabdeckungsbereich und ersetzt keine fahrzeugspezifische Zuordnung.',
                                     j([source]),'[]'))
                        counts['generic_drawing_bindings']+=1
                doc = fields['vehicle_type']['document']
                hardware_code = '74C' if doc.startswith('bd836484') else '74A'
                hardware = all_paragraphs[doc][hardware_code]
                assert any(r['code']==hardware_code and r['field']=='row_conditions' for r in records)
                options = (['Serienmäßige Radbefestigungsteile des Fahrzeugherstellers','Vom Radhersteller mitgelieferte Radbefestigungsteile']
                           if hardware_code=='74C' else ['Vom Radhersteller mitgelieferte Radbefestigungsteile'])
                candidates = [dict(r) for r in out.execute('SELECT * FROM application_type_torque WHERE application=? ORDER BY vehicle_type,torque_nm',(app,))]
                assert len({r['torque_nm'] for r in candidates})==2
                note = ('Die Fahrzeugausführung ist durch beide Auflagenspalten eingeschränkt. Auflage '+hardware_code+
                        (' erlaubt Original-Befestigungsteile oder die mitgelieferten Teile. ' if hardware_code=='74C'
                         else ' verlangt die vom Radhersteller mitgelieferten Befestigungsteile. ')+
                        'Die geprüften Auflagentexte und Radhausprofile ordnen die beiden gedruckten Anzugsmomente keinem einzelnen Baujahr, Nachtrag oder Befestigungssatz eindeutig zu. '
                        'Vor Montage ist diese Zuordnung für die konkrete Fahrzeugausführung und den verwendeten Befestigungssatz zu klären.')
                selector = {key:fields[key] for key in ['vehicle_type','type_approval','power','row_conditions','tire_conditions']}
                out.execute('INSERT OR REPLACE INTO mazda_torque_scope VALUES (?,?,?,?,?,?,?,?,?)',
                            (app,VERSION,j(selector),hardware_code,j(options),j(hardware),j(candidates),
                             'vehicle_and_hardware_scoped_numeric_torque_open',note))
                counts['applications']+=1
            assert counts['applications']==38
            assert counts['row_conditions']==603 and counts['tire_conditions']==137
            assert not out.execute("SELECT 1 FROM mazda_condition_review WHERE torque_relation='numeric_torque_rule_requires_review'").fetchone()
            for table in ['mazda_condition_review','mazda_profile_page','mazda_condition_appendix','mazda_torque_scope','full_condition_anchor']:
                assert not out.execute('PRAGMA foreign_key_check('+table+')').fetchall(),table
        result = dict(counts)
        result['numeric_torque_assignments_resolved']=0
        result['numeric_torque_assignments_open']=38
        result['verification']='native glyph/column/paragraph and appendix selector checks; critical boundaries and relevant profile pages visually reviewed'
        (BASE/'mazda-condition-review.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf8')
        print(j(result))

if __name__=='__main__':
    main()

