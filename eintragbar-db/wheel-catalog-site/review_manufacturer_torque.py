"""Add source-preserving OEM torque research to the derived worksheet audit."""
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
import hashlib
import json
import re
import sqlite3
import pypdfium2 as pdfium

BASE = Path(__file__).resolve().parent
SOURCES = BASE / 'manufacturer-torque-sources'
DB = BASE / 'wheel-information-final-review.sqlite'
AUDI = 'https://manuals.plus/m/3d2bec4a29eba6dfccb615e803842d339a5a5b7690fdd67260508729d51193f2.pdf'
VW = 'https://manualzz.com/doc/11050776/volkswagen-passat-b5-car-maintenance-service-manual'
FAQ = 'https://www.faq.mazda.com/faq/show/7147?site_domain=default'
NOW = datetime.now(timezone.utc).isoformat()
DOCUMENTS = [
 ('audi-2020', 'Audi AG · Wheel and Tire General Information · 01.2020 · D3E80023161', 'Audi AG', AUDI,
  'https://audi-us.erwin-store.com/erwin/showArticleProperties.do?articleId=156396', 'manufacturer_manual_mirror', 'English / USA service literature', None),
 ('vw-b5', 'Volkswagen · Passat B5 1997–2004 · Description of work', 'Volkswagen AG', VW,
  None, 'manufacturer_manual_mirror_transcript', 'English service literature / host identification', None),
 ('sonata-ef', 'Hyundai · Sonata 2002–2006 · Käyttöohjekirja', 'Hyundai',
  'https://www.hyundai.fi/wp-content/uploads/sonata_kacc88sikirja_2002-2006.pdf',
  'https://www.hyundai.fi/omistajalle/kayttoohjekirjat/', 'official_manufacturer_pdf', 'Finland / 2002–2006', 'hyundai-sonata-2002-2006.pdf'),
 ('mazda3-bl', 'Mazda3 · 2013 Owner’s Manual', 'Mazda Motor Corporation',
  'https://www.mazdausa.com/siteassets/pdf/owners-optimized/2013/mazda3-5door/2013-mazda3-owners-manual.pdf',
  None, 'official_manufacturer_pdf', 'USA / Canada / Mexico · 2013', 'mazda3-2013-owners.pdf'),
 ('mazda3-bm', 'Mazda3 4-door · 2014 Owner’s Manual', 'Mazda Motor Corporation',
  'https://www.mazdausa.com/siteassets/pdf/owners-optimized/2014/mazda3-4door/2014-mazda3-4-door-owners-manual.pdf',
  None, 'official_manufacturer_pdf', 'USA / Canada / Mexico · 2014', 'mazda3-2014-owners.pdf'),
 ('cx5-ke', 'Mazda CX-5 · 2015 Owner’s Manual', 'Mazda Motor Corporation',
  'https://www.mazdausa.com/siteassets/pdf/owners-optimized/2015/cx5/2015-cx-5-owners-manual.pdf',
  None, 'official_manufacturer_pdf', 'USA / Canada / Mexico · 2015', 'mazda-cx5-2015-owners.pdf'),
 ('cx5-kf', 'Mazda CX-5 · 2018 Owner’s Manual', 'Mazda Motor Corporation',
  'https://www.mazdausa.com/siteassets/global-resources/vehicle-resources/owner-manuals/2018/cx-5/2018-cx5-owners-manual.pdf',
  None, 'official_manufacturer_pdf', 'USA / Canada / Mexico · 2018', 'mazda-cx5-2018-owners.pdf'),
 ('mazda-faq', 'Mazda FAQ 7147 · Aluminium wheel nuts by model code', 'Mazda Motor Corporation', FAQ,
  None, 'official_manufacturer_html', 'Japan · aluminium wheels', None),
]
PDF_SPECS = [
 ('sonata-ef', 90, '90', r'90\s*-\s*110', 90, 110, 'Steel and aluminium wheels. Model-year and original nut configuration must match.'),
 ('mazda3-bl', 451, '7-15', r'88\s*[―—–-]\s*118', 88, 118, 'Mazda3 2013 original nuts. Comparison for pre-2013 BL / MPS. European MPS and aftermarket nut applicability remains unproven.'),
 ('mazda3-bm', 482, '7-12', r'108\s*[―—–-]\s*147', 108, 147, 'Mazda3 2014 sedan original nuts. Comparison for BM/BN condition, body style and market applicability remain unproven.'),
 ('cx5-ke', 437, '7-13', r'108\s*[―—–-]\s*147', 108, 147, 'CX-5 2015 original nuts. European GH approval alias is selected only because the application explicitly says CX-5.'),
]

def pdf_evidence(db, source, page, printed, pattern, low, high, scope):
    fn = next(x[7] for x in DOCUMENTS if x[0] == source)
    doc = pdfium.PdfDocument(SOURCES / fn)
    pg = doc[page - 1]
    tp = pg.get_textpage()
    text = tp.get_text_range()
    match = re.search(pattern, text)
    assert match, (source, page, pattern)
    search = tp.search(match.group())
    hit = search.get_next()
    assert hit, (source, page, 'PDFium character location absent')
    char_start, char_count = hit
    rectangles = [tp.get_charbox(i) for i in range(char_start, char_start + char_count)
                  if tp.get_text_range(i, 1).strip()]
    search.close()
    left = min(x[0] for x in rectangles)
    bottom = min(x[1] for x in rectangles)
    right = max(x[2] for x in rectangles)
    top = max(x[3] for x in rectangles)
    region = [left, pg.get_height() - top, right, pg.get_height() - bottom]
    first_line = text[:match.start()].count('\n') + 1
    last_line = first_line + text[match.start():match.end()].count('\n')
    # Preserve the complete page extraction with explicitly numbered PDFium text lines.
    db.execute('INSERT OR REPLACE INTO manufacturer_torque_page VALUES (?,?,?,?,?,?)',
               (source, page, printed, text, 'PDFium get_text_range splitlines, one-based',
                json.dumps([pg.get_width(), pg.get_height()])))
    db.execute('INSERT OR REPLACE INTO manufacturer_torque_evidence VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?)',
               (source, source, page, printed, 'pdf_page', json.dumps(list(range(first_line, last_line+1))),
                json.dumps(region), match.group(), low, high, scope, 'visual_verified_numeric_and_context', NOW))
    tp.close()
    pg.close()
    doc.close()

def main():
    db = sqlite3.connect(DB)
    db.row_factory = sqlite3.Row
    db.execute('PRAGMA foreign_keys=ON')
    db.executescript("""
    CREATE TABLE IF NOT EXISTS manufacturer_torque_document(
      id TEXT PRIMARY KEY,title TEXT NOT NULL,issuer TEXT NOT NULL,source_url TEXT NOT NULL,
      official_url TEXT,host_kind TEXT NOT NULL,market TEXT NOT NULL,local_path TEXT,pdf_sha256 TEXT,
      pages INTEGER,retrieved_at TEXT NOT NULL);
    CREATE TABLE IF NOT EXISTS manufacturer_torque_page(
      document TEXT REFERENCES manufacturer_torque_document,pdf_page INTEGER,printed_page TEXT,
      literal TEXT NOT NULL,line_system TEXT NOT NULL,page_size TEXT NOT NULL,
      PRIMARY KEY(document,pdf_page));
    CREATE TABLE IF NOT EXISTS manufacturer_torque_evidence(
      id TEXT PRIMARY KEY,document TEXT REFERENCES manufacturer_torque_document,pdf_page INTEGER,
      printed_page TEXT,locator_kind TEXT NOT NULL,source_lines TEXT NOT NULL,bbox TEXT NOT NULL,
      literal TEXT NOT NULL,min_nm INTEGER NOT NULL,max_nm INTEGER NOT NULL,scope TEXT NOT NULL,
      visual_state TEXT NOT NULL,reviewed_at TEXT NOT NULL);
    CREATE TABLE IF NOT EXISTS manufacturer_torque_review(
      application TEXT PRIMARY KEY REFERENCES inventory_workshop,initial_state TEXT NOT NULL,
      result TEXT NOT NULL,evidence TEXT REFERENCES manufacturer_torque_evidence,reason TEXT NOT NULL,
      note_de TEXT NOT NULL,model_basis TEXT NOT NULL,candidates TEXT NOT NULL,
      additional_sources TEXT NOT NULL,reviewed_at TEXT NOT NULL);
    """)
    with db:
        for key, title, issuer, url, official, host, market, filename in DOCUMENTS:
            sha = pages = local = None
            if filename:
                f = SOURCES / filename
                data = f.read_bytes()
                assert b'%%EOF' in data[-2048:], filename
                pdf = pdfium.PdfDocument(data)
                pages = len(pdf)
                pdf.close()
                sha = hashlib.sha256(data).hexdigest()
                local = f.relative_to(BASE).as_posix()
            db.execute('INSERT OR REPLACE INTO manufacturer_torque_document VALUES (?,?,?,?,?,?,?,?,?,?,?)',
                       (key,title,issuer,url,official,host,market,local,sha,pages,NOW))
        for args in PDF_SPECS:
            pdf_evidence(db, *args)
        # Locate the 2018 numeric table in the actual downloaded PDF, never guess a PDF page offset.
        pdf = pdfium.PdfDocument(SOURCES / 'mazda-cx5-2018-owners.pdf')
        candidates = []
        for i in range(len(pdf)):
            tp = pdf[i].get_textpage()
            text = tp.get_text_range()
            if 'Nut tightening torque' in text and re.search(r'108\s*[―—–-]\s*147', text):
                candidates.append((i+1,text))
            tp.close()
        pdf.close()
        assert candidates, '2018 CX-5 wheel torque table absent'
        kf_page, text = candidates[-1]
        printed_match = re.findall(r'\b[79][–-]\d{1,2}\b',text)
        assert printed_match, '2018 printed page must be identified'
        pdf_evidence(db,'cx5-kf',kf_page,printed_match[-1],r'108\s*[―—–-]\s*147',108,147,
                     'CX-5 2018 original nuts. Comparison for KF. Confirm VIN, market and wheel/nut configuration.')
        web_evidence = [
          ('audi-a4','audi-2020',57,'53','pdf_page',[2265,2266,2267],
           'A4, all types (except RS 4, type 8D) 120 Nm',120,120,
           'Mirrored Audi AG manual, section 7.2. A4 B5 must be standard A4, not RS4. Correct original bolts required.'),
          ('audi-a6','audi-2020',58,'54','pdf_page',[2278],
           'A6, all types 120 Nm',120,120,
           'Mirrored Audi AG manual, section 7.2. PAX and security variants have separate values. Correct original bolts required.'),
          ('vw-b5','vw-b5',None,'58 / 118','host_transcript_page',[2795,2807,2809],
           'Retighten wheel securing bolts. Tightening torque: 120 Nm',120,120,
           'OEM service-text reproduction on Manualzz. Host identifies Passat B5 1997–2004. Exact PDF edition and physical PDF page unavailable.'),
        ]
        for key,doc,page,printed,kind,lines,literal,low,high,scope in web_evidence:
            db.execute('INSERT OR REPLACE INTO manufacturer_torque_evidence VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?)',
                       (key,doc,page,printed,kind,json.dumps(lines),'[]',literal,low,high,scope,
                        'web_text_verified_image_not_verified',NOW))
        db.execute('''CREATE TABLE IF NOT EXISTS manufacturer_torque_locator(
                      evidence TEXT PRIMARY KEY REFERENCES manufacturer_torque_evidence,
                      line_system TEXT NOT NULL,coordinate_system TEXT NOT NULL)''')
        for ev in db.execute('SELECT id,visual_state FROM manufacturer_torque_evidence').fetchall():
            visual = ev['visual_state'] == 'visual_verified_numeric_and_context'
            db.execute('INSERT OR REPLACE INTO manufacturer_torque_locator VALUES (?,?,?)',
                       (ev['id'], 'One-based PDFium text lines in manufacturer_torque_page.literal'
                        if visual else 'Global web extraction lines from the cited external document, not printed PDF line numbers',
                        'PDF points, top-left origin, [left,top,right,bottom]' if visual else 'No image coordinates verified'))
        targets = db.execute("""SELECT * FROM application_scope_recheck WHERE field='mounting_torque'
          AND state IN ('manufacturer_torque_required','conflicting_printed_type_values')
          ORDER BY application""").fetchall()
        assert Counter(r['state'] for r in targets) == {
            'manufacturer_torque_required':24,'conflicting_printed_type_values':38}
        for target in targets:
            app = target['application']
            fields = {r['field']:dict(r) for r in db.execute(
                "SELECT * FROM full_application_field WHERE application=? AND field IN ('vehicle_type','type_approval','row_conditions','power')",(app,))}
            vehicle_type = fields['vehicle_type']['literal'].replace(' ','').strip()
            condition = fields['row_conditions']['literal']
            torques = [dict(r) for r in db.execute(
                'SELECT * FROM application_type_torque WHERE application=? ORDER BY vehicle_type,torque_nm',(app,))]
            extra = []
            if target['state'] == 'manufacturer_torque_required':
                evidence = {'B5':'audi-a4','4B':'audi-a6','EF':'sonata-ef','3B':'vw-b5','3BG':'vw-b5'}.get(vehicle_type)
                result = 'oem_specification_conditional' if evidence else 'manufacturer_document_or_identity_unresolved'
                reason = 'Exact vehicle, model year and original wheel hardware must be verified before applying this OEM specification.'
                note = 'Herstellervorgabe nur bei passender Fahrzeugausführung und den in Auflage 33 verlangten Original-Befestigungsteilen anwenden. Baujahr, FIN und Teileausführung am Fahrzeug abgleichen.'
                if vehicle_type == 'B5':
                    assert 'nur Audi A4' in condition
                    note += ' Das Audi-Handbuch nennt für A4 120 Nm und behandelt RS4 8D gesondert. Die Modellbezeichnung A4 und der Ausschluss der RS4-Ausführung sind abzugleichen. Quelle ist eine Spiegelkopie des Audi-Handbuchs.'
                elif vehicle_type == '4B':
                    assert 'nur Audi A6' in condition
                    note += ' Für A6 nennt die Tabelle 120 Nm. Für PAX-Räder und Security-Ausführungen stehen Sonderwerte im Handbuch. Quelle ist eine Spiegelkopie des Audi-Handbuchs.'
                elif vehicle_type in ('3B','3BG'):
                    note += ' Für Passat B5 ist 120 Nm im gespiegelten Wartungstext belegt. Der Host bezeichnet die Dokumentseiten als 58/118. Eine Original-PDF mit eindeutigem Ausgabestand und Seitenbild liegt hier noch nicht vor. Vor Montage mit fahrzeugbezogener VW-Unterlage bestätigen.'
                    reason = 'Numeric value proven in OEM service-text reproduction. Original PDF edition, page image and exact VIN applicability remain open.'
                elif vehicle_type == 'EF':
                    note += ' Das offizielle finnische Sonata-Handbuch 2002–2006 nennt 90–110 Nm für Stahl- und Aluminiumräder. Für EF außerhalb dieses Baujahrbereichs und für abweichende Muttern ist die Zuordnung offen.'
                elif vehicle_type == 'C4':
                    reason = 'C4 report excludes S4/S6 but does not unambiguously identify Audi 100 versus A6. Reviewed 2020 manual has an A6 row, no explicit Audi 100/C4 torque row.'
                    note = 'Für die Quellzeile C4 ist die Zuordnung zu Audi 100 oder A6 mit der Fahrzeugunterlage zu klären. Das geprüfte Audi-Handbuch nennt A6, aber keinen eigenen Anzugswert für Audi 100/C4. Für diese Zeile bleibt das Anzugsmoment offen. S4/S6 sind im Gutachten ausgeschlossen. Fahrzeugbezogene Herstellerunterlage anfordern.'
                    extra = [{'url':AUDI+'#page=58','title':'Audi AG · Tabelle A6 · PDF S. 58 / Druckseite 54 · Spiegelkopie','status':'comparison_only_identity_unresolved'}]
                else:
                    assert vehicle_type == 'GD'
                    reason = 'No accessible, verified manufacturer wheel-fastener torque page matched to Magentis GD was obtained. Other Kia generations and Hyundai specifications were rejected as substitutes.'
                    note = 'Für Kia Magentis GD fehlt eine geprüfte Herstellerseite zum Radmuttern-Anzugsmoment. Baujahr, FIN und Originalmuttern mit Kia abgleichen und die passende Betriebs- oder Werkstattanleitung beschaffen. Der Hyundai-Wert wird nicht auf Kia übertragen.'
                    extra = [
                     {'url':'https://www.kia.com/de/service/garantien-und-anleitungen/bedienungsanleitungen/','title':'Kia Deutschland · Betriebsanleitungen','status':'manufacturer_search_no_matching_torque_page'},
                     {'url':'https://www.onlymanuals.com/kia/magentis/kia_auto_kia_magentis_2003_owner_s_manual_75206','title':'Spiegelverzeichnis · Magentis 2003','status':'retrieval_failed_no_numeric_evidence'}]
            else:
                result = 'gutachten_conflict_remains'
                if vehicle_type == 'BL':
                    evidence = 'mazda3-bm' if 'BM/BN' in condition else 'mazda3-bl'
                    assert ('BM/BN' in condition) or 'bis Mj.2013' in condition
                    if evidence == 'mazda3-bm':
                        reason = 'BL homologation row explicitly restricts to BM/BN from 2013 and extension 10. OEM 108–147 range contains both printed 120/140 values and cannot choose a unique aftermarket setting.'
                        note = 'Die Anwendungszeile trägt den Genehmigungstyp BL, begrenzt sich aber ausdrücklich auf BM/BN ab Modelljahr 2013 und Nachtrag 10. Der Herstellervergleich 108–147 Nm umfasst beide Gutachtenwerte 120/140 Nm und entscheidet den Widerspruch nicht.'
                    else:
                        reason = 'Pre-2013 BL/MPS row has conflicting 120/140 Nm. OEM 2013 manual gives 88–118 Nm for original nuts. Values are outside the OEM range, but aftermarket hardware and EU MPS scope are not matched.'
                        note = 'Für die Zeile bis Modelljahr 2013 stehen im Gutachten 120/140 Nm. Die Mazda3-Anleitung 2013 nennt 88–118 Nm für Originalmuttern. Beide Gutachtenwerte liegen außerhalb dieses Vergleichsbereichs. Die Übertragbarkeit auf die europäische MPS-Ausführung und die Sonderradmuttern ist offen.'
                else:
                    assert vehicle_type in ('GH','KF') and re.search(r'nur CX-\s*5',condition)
                    evidence = 'cx5-ke' if vehicle_type == 'GH' else 'cx5-kf'
                    reason = 'Application explicitly says CX-5. OEM 108–147 range contains both printed 110/120 values. Model-year, market and aftermarket hardware match remain unproven.'
                    note = 'Die Anwendungszeile gilt ausdrücklich nur für CX-5. Der Genehmigungstyp GH darf hier nicht mit Mazda6/ATENZA GH gleichgesetzt werden. ' if vehicle_type == 'GH' else 'Die Anwendungszeile gilt für CX-5 KF. '
                    note += 'Der Herstellervergleich 108–147 Nm umfasst beide Gutachtenwerte 110/120 Nm und entscheidet den Widerspruch nicht.'
                note += ' Die verlinkte Mazda-Anleitung stammt aus Nordamerika. Baujahr, Markt und Mutternausführung sind abzugleichen. Vor Montage muss der Radhersteller die widersprüchliche Gutachtenzuordnung für diese Ausführung klären.'
                extra = [{'url':FAQ,'title':'Mazda Japan · FAQ 7147 · Modellcode-Tabelle','status':'corroborating_model_code_context_only'}]
            db.execute('INSERT OR IGNORE INTO manufacturer_torque_review VALUES (?,?,?,?,?,?,?,?,?,?)',
                       (app,target['state'],result,evidence,reason,note,json.dumps(fields,ensure_ascii=False),
                        json.dumps(torques,ensure_ascii=False),json.dumps(extra,ensure_ascii=False),NOW))
        assert db.execute('SELECT count(*) FROM manufacturer_torque_review').fetchone()[0] == 62
        assert not db.execute('PRAGMA foreign_key_check(manufacturer_torque_review)').fetchall()
    counts = dict(db.execute('SELECT result,count(*) FROM manufacturer_torque_review GROUP BY result').fetchall())
    summary = {'reviewed_applications':62,'oem_referrals':24,'conflicting_applications':38,'results':counts,
               'numeric_pdf_pages_visually_checked':['sonata-ef:90','mazda3-bl:451','mazda3-bm:482','cx5-ke:437','cx5-kf:'+str(kf_page)],
               'mirror_text_evidence_image_review_pending':['audi-a4','audi-a6','vw-b5'],
               'method':'OEM values remain separate from report values. All 38 report conflicts remain open. VIN/hardware matching is required.'}
    (BASE/'manufacturer-torque-audit.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2),encoding='utf8')
    print(json.dumps(summary,ensure_ascii=False))
    db.close()

if __name__ == '__main__':
    main()

