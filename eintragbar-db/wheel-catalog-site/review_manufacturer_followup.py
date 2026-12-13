"""Preserve the second-pass manufacturer evidence and the current report editions."""
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
import hashlib
import json
import sqlite3
import zipfile

import pypdfium2 as pdfium
from PIL import Image

BASE = Path(__file__).resolve().parent
ROOT = BASE / 'manufacturer-torque-sources' / 'followup-2026-11-05'
VERSION = 'manufacturer-followup-2026-11-05'
NOW = datetime.now(timezone.utc).isoformat()
AUDI_ROOT = 'https://image.slidesharecdn.com/repairgroup44-wheelstiresvehiclegeometry-150721084452-lva1-app6892/75/AUDI-R-e-p-a-i-r-gr-o-u-p-44-wheels-tires-vehicle-geometry-'
AUDI_URL = AUDI_ROOT + '10-2048.jpg'
KIA_URL = 'https://manuals.opinautos.com/published/Kia-Magentis_2001_EN__cb08bb014c.pdf'
REPORTS = [
 ('0e35494a2523bc224b37f92960320189c0ae8648aace8f67c58a6a65a0a16e6d',
  'oxigin-current-annex8.pdf', None, None,
  'https://oxigin.de/gt/366-0090-16-WIRD-N1-8-8-001.pdf',
  4, '366-0090-16-WIRD/N1 · ABE 50887 · Anlage 8 · 11.09.2018'),
 ('a372fabbf6d6b93a3b4810d0d07bbdd4f137cfce4b70e6954ae44b13d7ad49ba',
  'official-64396599.pdf', 'alcar-official-64396.zip', '64396599.pdf',
  'https://bbimg.alcar-wheels.com/certificates/zusatzdok_creator/create_pdf.php?val=64396599&val2=ABE&hdc=T31&lng=de',
  21, '366-0042-20-WIRD/N7 · ABE 53344 · Anlage 99 · 20.08.2024'),
 ('bd8364849e851eb0e38a1bab30b6b8569f73426a3d4e8bf73003160d5208a172',
  'official-68764581.pdf', 'alcar-official-68764.zip', '68764581.pdf',
  'https://bbimg.alcar-wheels.com/certificates/zusatzdok_creator/create_pdf.php?val=68764581&val2=ABE&hdc=T31&lng=de',
  21, '366-0191-22-WIRD/N9 · ABE 54566 · Anlage 81 · 03.08.2026'),
]

def encode(value):
    return json.dumps(value, ensure_ascii=False, separators=(',', ':'))

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def word_region(ocr, indices):
    words = [word for number in indices for word in ocr['lines'][number-1]['words']]
    return [min(w['x'] for w in words), min(w['y'] for w in words),
            max(w['x']+w['width'] for w in words), max(w['y']+w['height'] for w in words)]

def main():
    db = sqlite3.connect(BASE/'wheel-information-final-review.sqlite')
    db.row_factory = sqlite3.Row
    db.execute('PRAGMA foreign_keys=ON')
    db.executescript("""
    CREATE TABLE IF NOT EXISTS manufacturer_torque_review_history(
      application TEXT REFERENCES inventory_workshop,version TEXT,snapshot TEXT NOT NULL,
      saved_at TEXT NOT NULL,PRIMARY KEY(application,version));
    CREATE TABLE IF NOT EXISTS manufacturer_source_asset(
      path TEXT PRIMARY KEY,document TEXT REFERENCES manufacturer_torque_document,
      source_url TEXT NOT NULL,sha256 TEXT NOT NULL,kind TEXT NOT NULL,
      page_label TEXT,metadata TEXT NOT NULL);
    CREATE TABLE IF NOT EXISTS manufacturer_image_page(
      document TEXT REFERENCES manufacturer_torque_document,page_label TEXT,image_path TEXT,
      image_sha256 TEXT NOT NULL,width INTEGER NOT NULL,height INTEGER NOT NULL,
      raw_ocr TEXT NOT NULL,verified_literal TEXT NOT NULL,
      PRIMARY KEY(document,page_label));
    CREATE TABLE IF NOT EXISTS manufacturer_report_retrieval(
      original_document TEXT REFERENCES inventory_document,version TEXT,
      report_identity TEXT NOT NULL,annex_path TEXT NOT NULL,annex_sha256 TEXT NOT NULL,
      package_path TEXT,package_sha256 TEXT,package_member TEXT,
      official_url TEXT NOT NULL,pdf_path TEXT NOT NULL,pdf_sha256 TEXT NOT NULL,
      pdf_page INTEGER NOT NULL,printed_page TEXT NOT NULL,source_lines TEXT NOT NULL,
      bbox TEXT NOT NULL,literal TEXT NOT NULL,result TEXT NOT NULL,
      reviewed_at TEXT NOT NULL,PRIMARY KEY(original_document,version));
    CREATE TABLE IF NOT EXISTS manufacturer_report_application(
      application TEXT REFERENCES inventory_workshop,version TEXT,
      original_document TEXT NOT NULL,review_result TEXT NOT NULL,reason TEXT NOT NULL,
      PRIMARY KEY(application,version),
      FOREIGN KEY(original_document,version) REFERENCES manufacturer_report_retrieval);
    """)
    with db:
        targets = db.execute("""SELECT * FROM manufacturer_torque_review
                                WHERE initial_state='conflicting_printed_type_values'
                                OR result='manufacturer_document_or_identity_unresolved'""").fetchall()
        # Reruns recover the original 45 reviewed rows from the retained history.
        if len(targets) != 45:
            targets = [json.loads(r[0]) for r in db.execute(
                'SELECT snapshot FROM manufacturer_torque_review_history WHERE version=?',(VERSION,))]
        assert len(targets) == 45
        for row in targets:
            db.execute('INSERT OR IGNORE INTO manufacturer_torque_review_history VALUES (?,?,?,?)',
                       (row['application'],VERSION,encode(dict(row)),NOW))
        docs = [
          ('audi-2013-c4','Audi AG · Wheels and tyres · Edition 11.2013 · A00ARRA0020',
           'Audi AG',AUDI_URL,'https://www.slideshare.net/slideshow/audi-r-e-p-a-i-r-gr-o-u-p-44-wheels-tires-vehicle-geometry/50749522',
           'manufacturer_manual_mirror_images','Englisches Werkstatthandbuch · 11.2013 · gespiegelte Seitenbilder',None,None,None),
          ('kia-magentis-2001','Kia Motors · Magentis Owner’s Manual · Fundkatalog 2001',
           'Kia Motors',KIA_URL,'https://www.startmycar.com/au/kia/magentis/info/manuals/2001',
           'manufacturer_manual_mirror','Englisch · Fundkatalog 2001 · Markt und Baujahr der konkreten Ausführung abgleichen',
           (ROOT/'kia-magentis-2001.pdf').relative_to(BASE).as_posix(),digest(ROOT/'kia-magentis-2001.pdf'),211),
        ]
        for data in docs:
            db.execute('INSERT OR REPLACE INTO manufacturer_torque_document VALUES (?,?,?,?,?,?,?,?,?,?,?)',(*data,NOW))
        kia = json.loads((ROOT/'kia-page-155-ocr.json').read_text('utf8'))
        audi = json.loads((ROOT/'audi-2013-page-10-ocr.json').read_text('utf8'))
        assert '103' in kia['lines'][22]['text']
        assert audi['lines'][19]['text'] == 'All other Audi models'
        assert audi['lines'][11]['text'] == '120 Nm'
        pdf = pdfium.PdfDocument(ROOT/'kia-magentis-2001.pdf')
        page = pdf[154]
        width,height = page.get_size()
        image_width,image_height = Image.open(ROOT/'kia-page-155.png').size
        region = word_region(kia,[23,24])
        kia_region = [region[0]*width/image_width,region[1]*height/image_height,
                      region[2]*width/image_width,region[3]*height/image_height]
        assert pdf[0].get_textpage().get_text_range().strip().startswith('Downloaded from')
        db.execute('INSERT OR REPLACE INTO manufacturer_torque_page VALUES (?,?,?,?,?,?)',
                   ('kia-magentis-2001',155,'6-21',
                    '\n'.join(row['text'] for row in kia['lines']),
                    'Windows.Media.Ocr lines in retained OCR JSON, one-based, image manually reviewed',
                    encode([width,height])))
        page.close()
        pdf.close()
        original_width,original_height = Image.open(ROOT/'audi-2013-page-10.jpg').size
        ocr_width,ocr_height = Image.open(ROOT/'audi-2013-page-10-ocr.png').size
        region = word_region(audi,[20,12])
        audi_region = [region[0]*original_width/ocr_width,region[1]*original_height/ocr_height,
                       region[2]*original_width/ocr_width,region[3]*original_height/ocr_height]
        db.execute('INSERT OR REPLACE INTO manufacturer_image_page VALUES (?,?,?,?,?,?,?,?)',
                   ('audi-2013-c4','4', (ROOT/'audi-2013-page-10.jpg').relative_to(BASE).as_posix(),
                    digest(ROOT/'audi-2013-page-10.jpg'), original_width, original_height, encode(audi),
                    'All other Audi models 120 Nm'))
        evidence = [
          ('kia-magentis-2001','kia-magentis-2001',155,'6-21','pdf_image_page',[23,24],kia_region,
           'tightening torque is 76 ft. lb. (103 N·m).',103,103,
           'Original Kia Magentis manual, scanned page. Exact GD year/market and original metric nut configuration require confirmation against VIN and vehicle documents.'),
          ('audi-2013-c4','audi-2013-c4',None,'4 · Bild 10/123','image_document_page',[20,12],audi_region,
           'All other Audi models 120 Nm',120,120,
           'Audi 2013 manual covers Audi100 1991 onwards and A6 1995 onwards. Read together with exceptions on printed page3. Standard C4 assignment is an explicit inference from the catch-all row and report exclusions, subject to model/hardware matching.'),
        ]
        for key,doc,pdf_page,printed,kind,lines,box,literal,low,high,scope in evidence:
            db.execute('INSERT OR REPLACE INTO manufacturer_torque_evidence VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?)',
                       (key,doc,pdf_page,printed,kind,encode(lines),encode(box),literal,low,high,scope,
                        'visual_verified_numeric_and_context',NOW))
            coordinate = ('PDF points, top-left origin, [left,top,right,bottom]' if pdf_page
                          else 'Original published image pixels, top-left origin, [left,top,right,bottom]')
            db.execute('INSERT OR REPLACE INTO manufacturer_torque_locator VALUES (?,?,?)',
                       (key,'One-based Windows OCR JSON line indices. Literal was checked against the page image.',coordinate))
        assets = [
          ('kia-magentis-2001.pdf','kia-magentis-2001',KIA_URL,'source_pdf','155 / 6-21'),
          ('kia-page-155.png','kia-magentis-2001',KIA_URL+'#page=155','rendered_page','155 / 6-21'),
          ('kia-page-155-ocr.json','kia-magentis-2001',KIA_URL+'#page=155','unverified_ocr_observation','155 / 6-21'),
        ]
        for n in [1,2,9,10,11]:
            assets.append((f'audi-2013-page-{n}.jpg','audi-2013-c4',AUDI_ROOT+str(n)+'-2048.jpg',
                           'published_page_image','image '+str(n)))
        assets.append(('audi-2013-page-10-ocr.json','audi-2013-c4',AUDI_URL,'unverified_ocr_observation','4 / image 10'))
        for filename,doc,url,kind,label in assets:
            f = ROOT/filename
            db.execute('INSERT OR REPLACE INTO manufacturer_source_asset VALUES (?,?,?,?,?,?,?)',
                       (f.relative_to(BASE).as_posix(),doc,url,digest(f),kind,label,
                        encode({'review':'numeric evidence and relevant instructions visually checked',
                                'ocr_role':'location observation, literal verified separately'})))
        for original,annex,package,member,url,number,identity in REPORTS:
            annex_file = ROOT/annex
            assert digest(annex_file) == original, (annex,'Official current annex differs')
            pdf_file = annex_file
            package_hash = None
            if package:
                z = zipfile.ZipFile(ROOT/package)
                assert hashlib.sha256(z.read(member)).hexdigest() == original
                package_hash = digest(ROOT/package)
                pdf_file = ROOT/('official-generated-'+member)
            pdf = pdfium.PdfDocument(pdf_file)
            page = pdf[number-1]
            tp = page.get_textpage()
            literal = tp.get_text_range()
            lines = literal.splitlines()
            selected = [i+1 for i,t in enumerate(lines) if re_torque_line(t)]
            assert selected
            boxes = []
            search = tp.search('110 Nm')
            while hit := search.get_next():
                index,count = hit
                boxes.extend(tp.get_charbox(k) for k in range(index,index+count))
            search.close()
            search = tp.search('140 Nm' if package else '120 Nm')
            while hit := search.get_next():
                index,count = hit
                boxes.extend(tp.get_charbox(k) for k in range(index,index+count))
            search.close()
            assert boxes
            box = [min(x[0] for x in boxes),page.get_height()-max(x[3] for x in boxes),
                   max(x[2] for x in boxes),page.get_height()-min(x[1] for x in boxes)]
            db.execute('INSERT OR REPLACE INTO manufacturer_report_retrieval VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)',
                       (original,VERSION,identity,annex_file.relative_to(BASE).as_posix(),original,
                        (ROOT/package).relative_to(BASE).as_posix() if package else None,package_hash,member,url,
                        pdf_file.relative_to(BASE).as_posix(),digest(pdf_file),number,
                        '4 / 26' if not package else ('1 / 19' if '64396' in annex else '1 / 15'),
                        encode(selected),encode(box),literal,'official_current_annex_byte_identical_conflict_retained',NOW))
            tp.close()
            page.close()
            pdf.close()
        report_map = {x[0]:x for x in REPORTS}
        history = [json.loads(r[0]) for r in db.execute(
            'SELECT snapshot FROM manufacturer_torque_review_history WHERE version=?',(VERSION,))]
        for row in history:
            app = row['application']
            extra = json.loads(row['additional_sources'])
            if row['initial_state'] == 'conflicting_printed_type_values':
                original = db.execute("SELECT document FROM application_scope_recheck WHERE application=? AND field='mounting_torque'",(app,)).fetchone()[0]
                source = report_map[original]
                number,identity = source[5],source[6]
                note = (row['note_de']+' Erneute Prüfung am 05.11.2026. Der aktuell vom Radhersteller abgerufene '
                        'Anhang ist bytegleich mit der hier ausgewerteten Fassung. Auch die vollständige '
                        'Befestigungs- und Drehmomenttabelle enthält die widersprüchlichen Typzuordnungen. '
                        'In den geprüften Herstellerpaketen wurde keine korrigierte Fassung gefunden. '
                        'Vor Montage eine eindeutige, ausführungsspezifische Herstellerklärung einholen.')
                extra.append({'url':source[4]+'#page='+str(number),
                              'title':'Aktuell beim Radhersteller geprüft · '+identity+' · PDF S. '+str(number),
                              'status':'official_current_byte_identical_conflict_remains'})
                db.execute('UPDATE manufacturer_torque_review SET note_de=?,reason=?,additional_sources=?,reviewed_at=? WHERE application=?',
                           (note,row['reason']+' Current official annex SHA-256 equals the original. No corrected type-to-torque split found in the retrieved manufacturer package.',
                            encode(extra),NOW,app))
                db.execute('INSERT OR REPLACE INTO manufacturer_report_application VALUES (?,?,?,?,?)',
                           (app,VERSION,original,'gutachten_conflict_remains',
                            'Published current exact annex is byte-identical. OEM ranges do not select a unique report value.'))
            else:
                kind = json.loads(row['model_basis'])['vehicle_type']['literal'].replace(' ','')
                if kind == 'C4':
                    evidence = 'audi-2013-c4'
                    note = ('Das Audi-Werkstatthandbuch Ausgabe 11.2013 nennt auf Druckseite 4 für die Sammelgruppe '
                            '„All other Audi models“ 120 Nm. Der Titel umfasst Audi 100 ab 1991 und A6 ab 1995. '
                            'Die Zuordnung der Standardausführung C4 folgt aus dieser Sammelgruppe und den Gutachtenausschlüssen S4/S6. '
                            'FIN, Fahrzeugausführung und die nach Auflage 33 erforderlichen Original-Radschrauben vor Montage abgleichen. '
                            'Quelle ist eine Bildkopie des Audi-Handbuchs auf einer fremden Website. '
                            'Die Werte gelten mit den Montagevorgaben des Handbuchs und den passenden Schrauben.')
                    reason = '120 Nm is explicit in the all-other-Audi-models row on printed page4. Application to standard C4 is an explicit inference from document coverage and report exclusions, conditional on VIN/model/original hardware matching.'
                    extra = [{'url':AUDI_ROOT+'9-2048.jpg','title':'Audi · Druckseite 3 · Tabellenanfang und Ausnahmen · Spiegelbild','status':'scope_exceptions'},
                             {'url':AUDI_ROOT+'1-2048.jpg','title':'Audi · Titel und Ausgabestand 11.2013 · Spiegelbild','status':'document_identity'}]
                else:
                    assert kind == 'GD'
                    evidence = 'kia-magentis-2001'
                    note = ('Die Kia-Magentis-Betriebsanleitung nennt auf PDF-Seite 155, Druckseite 6-21, ausdrücklich '
                            '76 ft. lb. (103 N·m) für Radmuttern. Daneben verlangt sie metrische Originalmuttern oder Ersatzmuttern '
                            'gleicher Konfiguration. Der externe Katalog ordnet die Anleitung dem Modelljahr 2001 zu. '
                            'Eine eigenständige Bestätigung aller GD-Baujahre und der deutschen Ausführung fehlt. '
                            'Vor Anwendung auf diese Zeile FIN, Baujahr, Markt und Originalmuttern nach Auflage 33 abgleichen. '
                            'Quelle ist eine gespiegelte Herstelleranleitung.')
                    reason = 'Manufacturer manual explicitly prints 103 Nm with metric-nut configuration instructions. Host year2001 is catalog metadata, not independent proof of every GD model year or German market applicability.'
                    extra = [{'url':'https://www.startmycar.com/au/kia/magentis/info/manuals/2001',
                              'title':'Fundkatalog · Kia Magentis 2001 · Zuordnung des Hosts','status':'host_model_year_metadata_only'}]
                db.execute('UPDATE manufacturer_torque_review SET result=?,evidence=?,reason=?,note_de=?,additional_sources=?,reviewed_at=? WHERE application=?',
                           ('oem_specification_conditional',evidence,reason,note,encode(extra),NOW,app))
        for table in ['manufacturer_torque_review','manufacturer_torque_evidence','manufacturer_torque_locator',
                      'manufacturer_source_asset','manufacturer_image_page','manufacturer_report_retrieval',
                      'manufacturer_report_application','manufacturer_torque_review_history']:
            assert not db.execute('PRAGMA foreign_key_check('+table+')').fetchall(),table
    counts = dict(db.execute('SELECT result,count(*) FROM manufacturer_torque_review GROUP BY result').fetchall())
    assert counts == {'gutachten_conflict_remains':38,'oem_specification_conditional':24}
    summary = dict(review_version=VERSION,reviewed_previous_unresolved=7,
                   new_conditional_values={'Audi_C4':{'rows':4,'nm':120},'Kia_Magentis_GD':{'rows':3,'nm':103}},
                   mazda_rows_reviewed=38,mazda_conflicts_remaining=38,current_exact_annexes_byte_identical=3,
                   results=counts,scope='Source values verified. Vehicle-specific VIN/year/market and hardware matching is conditional.')
    (BASE/'manufacturer-torque-followup.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2),encoding='utf8')
    write_report(db, summary)
    print(json.dumps(summary,ensure_ascii=False))
    db.close()

def re_torque_line(text):
    import re
    return bool(re.search(r'\b(?:110|120|126|130|133|135|140)\s*Nm',text))

def write_report(db, summary):
    content = [
      '# متابعة البحث عن عزم الربط ووثائق Mazda',
      '',
      'تاريخ المراجعة 2026-11-05.',
      '',
      'أضيفت أدلة عددية للسجلات السبعة التي كانت بلا قيمة مصنّع. تبقى مطابقة المركبة وسنة الصنع والسوق وأدوات التثبيت شرطًا ظاهرًا في ورقة العمل.',
      '',
      '| المجموعة | السجلات | ما يثبته المصدر | ما يحتاج مطابقة |',
      '| --- | --- | --- | --- |',
      '| Audi C4 | 4 | 120 Nm في دليل Audi، إصدار11.2013، الصفحة المطبوعة4، الصورة10/123 | تطبيق بند بقية طرازات Audi على C4 استدلال من نطاق الدليل واستثناءات تقرير الجنط. يلزم مطابقة الطراز والبراغي الأصلية. المصدر نسخة صور مرآة |',
      '| Kia Magentis GD | 3 | 76 ft. lb. (103 N·m)، PDF ص155، مطبوعة6-21 | الصواميل المترية من التكوين نفسه. سنة2001 من فهرس الموقع. نطاق كل سنواتGD والسوق الألمانية يتطلب مطابقة المركبة |',
      '',
      'أصبح عدد سجلات إحالة المصنّع ذات القيمة المشروطة 24 من أصل24. تبقى سجلات Mazda الـ38 متعارضة.',
      '',
      '## التحقق من الإصدارات الرسمية',
      '',
      'نُزّلت حزمتا ALCAR الحاليتان وملحق Oxigin من المصنّعين. كل واحد من الملاحق الثلاثة المطابقة مطابق بايتًا ببايت للملف الذي استُخرجت منه بيانات الموقع. حُفظت البصمات وملفات الحزم واسم كل ملحق وصفحة العزم ومطابقة سجلاته في SQLite.',
      '',
      '| التقرير المطابق | الحالة المنشورة التي تم التحقق منها | رابط صفحة العزم الرسمية |',
      '| --- | --- | --- |'
    ]
    for r in db.execute('SELECT * FROM manufacturer_report_retrieval WHERE version=? ORDER BY original_document',(VERSION,)):
        content.append('| '+r['report_identity']+' | نفس الملحق في البحث الحالي، والتعارض مستمر | [Quelle]('+r['official_url']+'#page='+str(r['pdf_page'])+')، PDF ص'+str(r['pdf_page'])+' |')
    content += [
      '',
      'لم يُعثر في المصادر والحزم التي جرى فحصها على إصدار مصحح يفصل القيم المتعارضة. تاريخ تنزيل الملف وتاريخ الحزمة محفوظان منفصلين عن تاريخ إصدار التقرير. يتطلب حسم القيمة تعليمات من مصنّع الجنط تربط العزم بالمركبة وأدوات التثبيت المحددة.',
      '',
      'أدلة Mazda USA ونطاقاتها ما زالت معروضة للمقارنة. تشمل السجلات7 لتطبيق BL القديم، و9 لـBM/BN، و22 لـCX-5. النطاق العام للمصنّع لا يختار تلقائيًا إحدى القيم المطبوعة في تقرير الجنط.',
      '',
      '## الأدلة وإعادة التحقق',
      '',
      '- قاعدة التدقيق المشتقة هي wheel-information-final-review.sqlite.',
      '- manufacturer_torque_evidence وmanufacturer_torque_locator تحفظان قيمة كل مصدر وصفحته وأسطره أو إحداثيات الصورة، مع تمييز أنظمة ترقيم الأسطر.',
      '- manufacturer_source_asset وmanufacturer_image_page تحفظان مصادر صور Audi ونسخة Kia وقراءات OCR الأصلية وبصماتها. تمت مراجعة النص المعتمد بصريًا.',
      '- manufacturer_report_retrieval يثبت هوية الملحق الرسمي وبصمته ومكانه داخل حزمة المصنّع. manufacturer_report_application يربط هذا الفحص بالسجلات الـ38.',
      '- manufacturer_torque_review_history يحتفظ بالحالة السابقة للسجلات الـ45 التي شملتها هذه المتابعة.',
      '- ملفات البحث محفوظة داخليًا، وروابط ورقة العمل تقود إلى المصدر الخارجي. روابط المصادر السابقة وبيانات التطبيق محفوظة.',
      '',
      '## السجلات وروابط ورقة العمل',
      '',
      '| صف التطبيق | نتيجة المراجعة | مصدر القيمة أو المقارنة |',
      '| --- | --- | --- |'
    ]
    query = '''SELECT r.*,e.min_nm,e.max_nm,e.pdf_page,e.printed_page,m.source_url
               FROM manufacturer_torque_review r JOIN manufacturer_torque_evidence e ON e.id=r.evidence
               JOIN manufacturer_torque_document m ON m.id=e.document ORDER BY r.initial_state,r.application'''
    for r in db.execute(query):
        label = 'تعارض تقرير الجنط مستمر' if r['result']=='gutachten_conflict_remains' else 'قيمة مصنّع مشروطة بالمطابقة'
        value = str(r['min_nm']) if r['min_nm']==r['max_nm'] else str(r['min_nm'])+'–'+str(r['max_nm'])
        url = r['source_url']+('#page='+str(r['pdf_page']) if r['pdf_page'] else '')
        where = 'PDF ص'+str(r['pdf_page']) if r['pdf_page'] else 'صفحة '+r['printed_page']
        content.append('| ['+r['application'][:12]+'](http://127.0.0.1:8794/?fall='+r['application']+') | '+label+' | '+value+' Nm · ['+where+']('+url+') |')
    (BASE/'MANUFACTURER_TORQUE_REVIEW.md').write_text('\n'.join(content)+'\n',encoding='utf8')


if __name__ == '__main__':
    main()

