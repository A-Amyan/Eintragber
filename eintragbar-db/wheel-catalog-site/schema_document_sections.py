"""Source-bound report sections and drive mentions required by Schema 03.
A drive mention is not an unconditional drivetrain eligibility decision.
"""
from collections import Counter
from contextlib import closing
import json,re,sqlite3
import schema_alignment as a
from schema_complete_relations import profile_source_line

SCHEMA="""
CREATE TABLE IF NOT EXISTS schema_document_section(
 document TEXT REFERENCES inventory_document,page INTEGER,line INTEGER,field TEXT,literal TEXT,sources TEXT,state TEXT,
 PRIMARY KEY(document,page,line,field));
CREATE TABLE IF NOT EXISTS schema_drive_note(
 application TEXT REFERENCES schema_case,field TEXT,literal TEXT,mentions TEXT,source TEXT,state TEXT,
 PRIMARY KEY(application,field));
"""

def report_sections(src,out):
    kinds=[
      (r'^(?:Durchgeführte\s+)?Prüfungen\s*$', 'performed_tests'),
      (r'^Fahrwerksfestigkeit\s*$', 'chassis_strength_tests'),
      (r'^Ergebnis der Prüfungen\s*$', 'test_results'),
      (r'^Auftraggeber\s*:?\s+\S', 'commissioning_party'),
      (r'^Hersteller(?:\s*:\s*|\s+)\S', 'manufacturer_label'),
      (r'^Radlastprüfung\s*:', 'wheel_load_test_report')]
    def boundary(text):
        headings=('Verwendungsbereich','Fahrwerksfestigkeit','Ergebnis der Prüfungen','Allgemeine Anforderungen','Auflagen und Hinweise','Befestigungsmittel','Hinweise zum Sonderrad','Allgemeine Hinweise','Schlussbescheinigung','Anlagen')
        return text.casefold().rstrip(':') in {h.casefold() for h in headings} or bool(re.match(r'^(?:Prüfgegenstand|Modell|Typ\\s*:|Radgröße)\\b',text,re.I))
    for doc,page in src.execute('SELECT document,number FROM page'):
        rows=list(src.execute("SELECT * FROM block WHERE document=? AND page=? AND kind NOT LIKE 'ocr_%' ORDER BY seq",(doc,page)))
        lines=[profile_source_line(src,r) for r in rows]
        for i,line in enumerate(lines):
            text=a.norm(line['literal'])
            field=next((field for pat,field in kinds if re.search(pat,text,re.I)),None)
            if not field:continue
            proofs=[line];state='explicit_label_literal'
            if field in ('performed_tests','chassis_strength_tests','test_results'):
                state='heading_delimited_section'
                for nxt in lines[i+1:]:
                    literal=a.norm(nxt['literal'])
                    if not literal:continue
                    if boundary(literal) or re.fullmatch(r'Prüfungen',literal,re.I):break
                    bbox=json.loads(nxt['bbox']) if isinstance(nxt['bbox'],str) else nxt['bbox']
                    if bbox[1]>755 or re.search(r'^(?:Technologiezentrum|Benannt unter|Seite \d|§22)',literal):break
                    if len(proofs)>=22:
                        state='section_continuation_requires_context'
                        break
                    proofs.append(nxt)
            elif field in ('commissioning_party','manufacturer_label'):
                # Only the address block immediately following an explicit label;
                # a blank line terminates it. Never follow a repeated page header.
                for nxt in lines[i+1:i+5]:
                    literal=a.norm(nxt['literal'])
                    if not literal or boundary(literal):break
                    if not (re.search(r'QM-Nr|^\d{5}\b|straße|strasse|str\.|GmbH|Vimotion',literal,re.I)):break
                    proofs.append(nxt)
            literal='\n'.join(p['literal'].strip() for p in proofs)
            out.execute('INSERT INTO schema_document_section VALUES(?,?,?,?,?,?,?)',
                        (doc,page,json.loads(line['lines'])[0],field,literal,a.j(proofs),state))

def drives(out):
    for case in out.execute('SELECT * FROM schema_case').fetchall():
        fields=json.loads(case['fields'])
        for field in ('row_conditions','vehicle_group','tire_with_conditions'):
            proof=fields.get(field)
            if not proof:continue
            literal=proof['literal']
            tokens=[]
            for pat,value in [(r'\bFrontantrieb\b','front'),(r'\bHeckantrieb\b','rear'),
                              (r'\bAllradantrieb\b|\bAllrad\b|\b4x4\b','all_wheel')]:
                if re.search(pat,literal,re.I):tokens.append(value)
            if not tokens:continue
            out.execute('INSERT INTO schema_drive_note VALUES(?,?,?,?,?,?)',
                (case['application'],field,literal,a.j(tokens),a.j(proof),'printed_mentions_qualifier_context_required'))

def main():
    with closing(sqlite3.connect(a.SOURCE.as_uri()+'?mode=ro',uri=True)) as src, closing(sqlite3.connect(a.OUT)) as out:
        src.row_factory=out.row_factory=sqlite3.Row
        out.execute('PRAGMA foreign_keys=ON')
        out.executescript(SCHEMA)
        with out:
            out.execute('DELETE FROM schema_document_section')
            out.execute('DELETE FROM schema_drive_note')
            report_sections(src,out);drives(out)
            counts=dict(out.execute('SELECT field,count(*) FROM schema_document_section GROUP BY field'))
            drive=out.execute('SELECT count(*) FROM schema_drive_note').fetchone()[0]
            out.execute('INSERT OR REPLACE INTO schema_gap_review VALUES(?,?,?,?,?)',
              ('report_test_and_party_sections','Tests and commissioning party lacked separate source-bound fields','implemented',a.j(counts),
               'Explicit heading/label sections captured with each original line and bounds; no test success or certification inferred. Truncated sections stay context-required.'))
            out.execute('INSERT OR REPLACE INTO schema_gap_review VALUES(?,?,?,?,?)',
              ('drive_qualifier_mentions','Drive restrictions only in compound row literals','implemented',a.j(dict(mentions=drive)),
               'Front/rear/all-wheel mentions preserve the whole source field. Negation, alternatives and version scope remain in the quoted text; this is not an unconditional fitment classification.'))
        result=dict(report_sections=counts,drive_source_fields=drive)
        (a.BASE/'schema-report-sections-result.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf8')
        print(json.dumps(result,ensure_ascii=False))
if __name__=='__main__':main()

