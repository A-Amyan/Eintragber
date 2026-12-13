"""Freeze remaining source discrepancies, general instructions and visual proof."""
from collections import Counter,defaultdict
from contextlib import closing
from hashlib import sha256
from pathlib import Path
import json
import re
import sqlite3
import schema_alignment as a
import schema_complete_relations as rel

BASE=a.BASE
SQL="""
CREATE TABLE IF NOT EXISTS schema_open_issue(
 id TEXT PRIMARY KEY,application TEXT REFERENCES schema_case,field TEXT,code TEXT,kind TEXT,
 document TEXT,page INTEGER,sources TEXT,note_de TEXT,reason TEXT);
CREATE TABLE IF NOT EXISTS schema_general_note(
 document TEXT,page INTEGER,ordinal INTEGER,role TEXT,literal TEXT,sources TEXT,scope TEXT,
 PRIMARY KEY(document,page,ordinal));
"""
def issue(out,case,field,code,kind,proofs,note,reason):
    doc=case['document'];page=proofs[0]['page'] if proofs else case['page']
    key=sha256(a.j([case['application'],field,code,kind,page]).encode()).hexdigest()
    out.execute('INSERT OR REPLACE INTO schema_open_issue VALUES(?,?,?,?,?,?,?,?,?,?)',
                (key,case['application'],field,code,kind,doc,page,a.j(proofs),note,reason))

def profile_issues(out):
    query="""SELECT c.*,x.document,x.fields,x.page FROM schema_condition c JOIN schema_case x USING(application)
       WHERE c.literal LIKE '%Nacharbeitsprofile%' AND NOT EXISTS(
       SELECT 1 FROM schema_profile_link l WHERE l.application=c.application AND l.field=c.field AND l.code=c.code)"""
    for row in out.execute(query).fetchall():
        fields=json.loads(row['fields']);types=rel.type_set(fields,[])
        proofs=json.loads(row['sources'])
        for sheet in out.execute('SELECT * FROM schema_profile_page WHERE document=?',(row['document'],)):
            selector=json.loads(sheet['selector'])
            if a.norm(selector.get('Fahrzeugtyp','')) in types:proofs.extend(json.loads(sheet['sources']))
        prefix=row['document'][:8]
        if prefix=='0a600d35':
            note=('Die Fahrzeugzeile verweist auf '+row['code']+'. Die zu Typ 1T passenden Profilseiten 22/33 nennen hinten 27U/27V, aber nicht diesen Code. '
                  'Keine Maße anderer Fahrzeugtypen oder Auflagencodes übernehmen; Zuordnung vor der Karosseriearbeit klären.')
        elif prefix=='44226fba':
            note=('Die Fahrzeugzeile verweist auf 27I. Das Profil für FMCA auf PDF-Seite 20 nennt hinten 27Q. '
                  'Die Codes werden nicht gleichgesetzt; Maße für 27I vor der Arbeit beim Radhersteller klären.')
        elif prefix=='a372fabb':
            note=('Die Zeile verweist auf 26N. Die passenden Profilseiten für BP/BPE nennen zweimal 26J, mit 30 und 8 mm, aber kein 26N. '
                  'Der gedruckte Code wird nicht korrigiert; die Zuordnung des 8-mm-Werts zu 26N ist nicht belegt und muss geklärt werden.')
        else:
            note='Für diesen Profilverweis ist kein Blatt mit passendem Typ, Genehmigung und Code eindeutig zugeordnet. Vor der Arbeit klären.'
        issue(out,dict(row),row['field'],row['code'],'profile_code_not_on_matching_vehicle_sheet',proofs,note,
              'Printed referenced code is absent from the matching vehicle profile. All alternative profile values and selectors retained; no substitution inferred.')
    # Two different values under the very same printed profile code are retained as alternatives.
    groups=out.execute('SELECT document,page,code FROM schema_profile_value GROUP BY document,page,code HAVING count(*)>1').fetchall()
    for doc,page,code in groups:
        values=list(out.execute('SELECT * FROM schema_profile_value WHERE document=? AND page=? AND code=?',(doc,page,code)))
        if len({r['value'] for r in values})<2:continue
        for row in out.execute("""SELECT DISTINCT c.*,x.document,x.page FROM schema_condition c JOIN schema_case x USING(application)
             JOIN schema_profile_link l ON l.application=c.application AND l.field=c.field AND l.code=c.code
             WHERE l.document=? AND l.page=? AND l.code=?""",(doc,page,code)).fetchall():
            proofs=json.loads(row['sources'])
            for v in values:proofs.extend(json.loads(v['sources']))
            issue(out,dict(row),row['field'],code,'multiple_values_under_same_profile_code',proofs,
                  'Im Profil stehen unterschiedliche Werte unter demselben Code '+code+'. Beide Quellenwerte bleiben sichtbar. Vor der Karosseriearbeit eindeutig zuordnen; keinen Wert automatisch auswählen.',
                  'Distinct x/y/widening values share the same printed code and vehicle profile. A corrected key is not inferred.')

def note_records(src,out):
    chosen={}
    fields={'vehicle_safety_systems_operation','torque_recheck_distance','tire_pressure','spare_wheel_instructions',
            'printed_report_validity_statement','un_r124_annex_applicability','maximum_axle_load_and_tire_load_index'}
    for r in out.execute('''SELECT n.*,i.document,i.page,i.lines,i.bbox,i.literal,f.decoded_literal
       FROM native_line_final_scope n JOIN inventory_item i ON i.id=n.item LEFT JOIN font_decoding f ON f.item=i.id'''):
        if r['field'] in fields and r['scope_kind']!='condition_definition':
            chosen[r['item']]=dict(document=r['document'],page=r['page'],lines=r['lines'],bbox=r['bbox'],
                                  literal=r['decoded_literal'] or r['literal'],role=r['field'],scope=r['scope_kind'])
    for r in out.execute('''SELECT i.*,x.scope,x.reviewed_literal,f.decoded_literal
       FROM item_scope_review x JOIN inventory_item i ON i.id=x.item LEFT JOIN font_decoding f ON f.item=i.id
       WHERE i.kind='native_line' AND x.scope IN ('printed_general_installation_statement','printed_general_notes_section')'''):
        chosen.setdefault(r['id'],dict(document=r['document'],page=r['page'],lines=r['lines'],bbox=r['bbox'],
                          literal=r['decoded_literal'] or r['reviewed_literal'] or r['literal'],role='general_installation_note',scope=r['scope']))
    # Directly anchored owner instructions, including the newly decoded report.
    start=re.compile(r'^(?:Im Fahrzeug vorgeschriebene Fahrzeugsysteme|Der Fahrzeughalter (?:muss|muß|ist))')
    for doc, in src.execute('SELECT id FROM web_document'):
        rows=list(src.execute('SELECT * FROM block WHERE document=? AND page=1 ORDER BY seq',(doc,)))
        for i,row in enumerate(rows):
            if not start.match(a.norm(rel.profile_source_line(src,row)['literal'])):continue
            for part in rows[i:i+7]:
                text=a.norm(rel.profile_source_line(src,part)['literal'])
                if not text:continue
                if part['seq']!=row['seq'] and re.search('^(?:Verwendungsbereich|Befestigungsteile|Anzugsmoment|Hersteller:)',text):break
                proof=rel.profile_source_line(src,part)
                item=out.execute("SELECT id FROM inventory_item WHERE kind='native_line' AND source_key=?",(part['id'],)).fetchone()[0]
                chosen[item]=dict(proof,role='vehicle_owner_instructions',scope='printed_general_installation_statement')
                if text.endswith('.'):break
    for value in chosen.values():
        lines=json.loads(value['lines'])
        if len(lines)==1:
            original=src.execute('SELECT * FROM block WHERE document=? AND page=? AND seq=?',(value['document'],value['page'],lines[0])).fetchone()
            if original:
                clean=rel.profile_source_line(src,original)
                value.update(literal=clean['literal'],bbox=clean['bbox'])
    groups=defaultdict(list)
    for r in chosen.values():
        groups[r['document'],r['page'],r['role'],r['scope']].append(r)
    for (doc,page,role,scope),proofs in groups.items():
        proofs.sort(key=lambda r:min(json.loads(r['lines'])))
        runs=[];run=[]
        for proof in proofs:
            if run and min(json.loads(proof['lines']))>max(json.loads(run[-1]['lines']))+2:
                runs.append(run);run=[]
            run.append(proof)
        if run:runs.append(run)
        for proof in runs:
            n=out.execute('SELECT count(*) FROM schema_general_note WHERE document=? AND page=?',(doc,page)).fetchone()[0]
            literal=a.norm(' '.join(r['literal'] for r in proof))
            out.execute('INSERT INTO schema_general_note VALUES(?,?,?,?,?,?,?)',(doc,page,n,role,literal,a.j(proof),scope))

def main():
    with closing(sqlite3.connect(a.SOURCE.as_uri()+'?mode=ro',uri=True)) as src,closing(sqlite3.connect(a.OUT)) as out:
        src.row_factory=out.row_factory=sqlite3.Row;out.execute('PRAGMA foreign_keys=ON');out.executescript(SQL)
        with out:
            out.execute('DELETE FROM schema_open_issue');out.execute('DELETE FROM schema_general_note')
            profile_issues(out);note_records(src,out)
            for case in out.execute("SELECT * FROM schema_case WHERE new_kind<>'existing' AND (make='JAGUAR' OR make LIKE 'HERSTELLERGRUPPE JAGUAR%')").fetchall():
                match=re.match(r'^(Jaguar|Range Rover)\b',a.norm(case['model']),re.I)
                if match:
                    make=match[1].upper()
                    out.execute('UPDATE schema_case SET make=? WHERE application=?',(make,case['application']))
                    trade=out.execute("SELECT * FROM schema_value WHERE application=? AND field='trade_name' LIMIT 1",(case['application'],)).fetchone()
                    if trade:
                        out.execute("UPDATE schema_value SET value=?,literal=?,document=?,page=?,lines=?,bbox=?,state=? WHERE application=? AND field='vehicle_make'",
                          (a.j(make),trade['literal'],trade['document'],trade['page'],trade['lines'],trade['bbox'],'explicit_trade_name_prefix_with_manufacturer_context',case['application']))
                else:
                    make='HERSTELLERGRUPPE JAGUAR / JAGUAR LAND ROVER'
                    out.execute('UPDATE schema_case SET make=? WHERE application=?',(make,case['application']))
                    out.execute("UPDATE schema_value SET value=?,state=? WHERE application=? AND field='vehicle_make'",(a.j(make),'printed_manufacturer_group_brand_not_inferred',case['application']))
                    proof=out.execute("SELECT * FROM schema_value WHERE application=? AND field='vehicle_make' LIMIT 1",(case['application'],)).fetchone()
                    issue(out,case,'vehicle_make','','manufacturer_group_not_single_brand',[dict(proof)],
                      'Das Gutachten nennt hier eine Herstellergruppe JAGUAR / JAGUAR LAND ROVER. Aus dieser Gruppenüberschrift wird keine einzelne Fahrzeugmarke abgeleitet. Marke am Fahrzeug abgleichen.',
                      'Shared legal-manufacturer section does not identify the commercial make of an unprefixed trade name.')
            for case in out.execute('SELECT * FROM schema_case').fetchall():
                fields=json.loads(case['fields'])
                for field,r in fields.items():
                    if field=='type_approval' and 'D0043' in r['literal']:
                        issue(out,case,field,'','unparsed_printed_approval_token',[r],
                              'In der Genehmigungszelle steht „e1*98/14D0043*..“. Das D ist auch im Original sichtbar. '
                              'Die Angabe wird nicht stillschweigend in eine Stern-Nummer geändert. Vollständige Genehmigung am Fahrzeug und Original abgleichen.',
                              'Printed token does not follow the parser approval structure. Original spelling and other independently printed approvals preserved.')
            # Pin the actual pages inspected, not an unearned full-document visual check.
            reviewed=[('ef03a89d',[1,2,8,10,11,12,18]),('135a8ae7',[2]),('7cc4b405',[2,3]),
                      ('0a600d35',[14,22]),('44226fba',[20]),('a372fabb',[15]),
                      ('0c23de1a',[2]),('265e772e',[1]),('593f6793',[1]),('cec8618d',[2])]
            for prefix,pages in reviewed:
                doc=src.execute('SELECT id FROM web_document WHERE id LIKE ?',(prefix+'%',)).fetchone()[0]
                for page in pages:
                    p=out.execute('SELECT * FROM inventory_page WHERE document=? AND page=?',(doc,page)).fetchone()
                    out.execute('INSERT OR REPLACE INTO schema_visual_review VALUES(?,?,?,?,?,?)',
                                (doc,page,'focused_schema_comparison',p['image_sha256'],a.j([0,0,p['width'],p['height']]),
                                 'Focused visual comparison of cell ownership, type/approval blocks, hardware scope, clause boundaries or conflicting profile labels. This is not a claim of individual visual reading of every glyph on this page.'))
            count=out.execute('SELECT count(*) FROM schema_general_note').fetchone()[0]
            out.execute('INSERT OR REPLACE INTO schema_gap_review VALUES(?,?,?,?,?)',
                        ('general_owner_instructions','Own-report installation and owner instructions incompletely exposed','implemented',a.j(dict(paragraphs=count)),
                         'Reviewed general-note scopes and directly anchored TPMS/50-km owner instructions retained; sibling propagation uses the existing exact report/authorization/date/wheel identity relation.'))
            drawing_links=src.execute('SELECT count(*) FROM drawing_application_reference').fetchone()[0]
            out.execute('INSERT OR REPLACE INTO schema_gap_review VALUES(?,?,?,?,?)',
                        ('generic_drawing_source_links','Illustration facts extracted but largely absent from the worksheet','implemented',
                         a.j(dict(source_links=drawing_links)),
                         'Known row/code illustration references exposed as generic drawings, with their explicit image region. No drawing is promoted to vehicle fitment approval.'))
            counts=dict(out.execute('SELECT kind,count(*) FROM schema_open_issue GROUP BY kind'))
            out.execute('INSERT OR REPLACE INTO schema_gap_review VALUES(?,?,?,?,?)',
                        ('source_format_and_profile_discrepancies','Not visible as a named per-worksheet issue','retained_unresolved_from_source',a.j(counts),
                         'Printed profile code differences, duplicate profile values and D0043 spelling are preserved with source evidence and a workshop note.'))
            for table in ['schema_open_issue','schema_general_note','schema_value','schema_case']:
                assert not out.execute('PRAGMA foreign_key_check('+table+')').fetchall(),table
            hashes=0
            for r in src.execute('SELECT document,pdf FROM source_pdf'):
                assert sha256(r['pdf']).hexdigest()==r['document']
                hashes+=1
            assert hashes==54
        result=dict(documents=54,worksheets=out.execute('SELECT count(*) FROM schema_case').fetchone()[0],
                    general_note_paragraphs=out.execute('SELECT count(*) FROM schema_general_note').fetchone()[0],
                    open_issues=counts,source_pdf_hashes_verified=hashes,
                    rules=out.execute('SELECT count(*) FROM schema_gap_review').fetchone()[0],
                    caveat='Source contradictions and remaining documented torque/axle/graphic uncertainties are preserved, not claimed resolved.')
        (BASE/'schema-final-review.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf8')
        print(a.j(result))

if __name__=='__main__':main()
