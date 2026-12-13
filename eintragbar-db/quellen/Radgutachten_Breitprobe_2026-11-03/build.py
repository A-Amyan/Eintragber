"""Build an independent, source-backed wheel sample from the fixed archive."""
from contextlib import closing
import os
import hashlib
import json
from pathlib import Path
import re
import sqlite3
import subprocess
import sys
import zlib

import pdfplumber
import pypdfium2 as pdfium
from pypdf import PdfReader

ROOT = Path(__file__).resolve().parents[3]
PROJECT = ROOT / 'eintragbar-db'
OUT = Path(__file__).resolve().parent
sys.path.insert(0, str(PROJECT))
from extraktor import wheel_literal_audit as category_literal_audit, wheel_ocr as category_ocr, wheel_ocr_layout as category_ocr_layout, wheel_ocr_second as category_ocr_second, wheel_tables as category_parse
from extraktor.wheel_capture import SCHEMA as SOURCE_SCHEMA
from extraktor.pipeline import process
from extraktor.rules import extract_line
from extraktor.storage import add_fact, connect, filehash

ARCHIVE = Path(os.environ.get('EINTRAGBER_ARCHIVE',str(ROOT/'data/wheel-document-archive')))
LEGACY = PROJECT / 'db/eintragbar.db'


def sample(legacy):
    for folder in sorted(p for p in ARCHIVE.iterdir() if p.is_dir()):
        files = sorted(folder.rglob('*.pdf'))
        by_name = {}
        for path in files:
            by_name.setdefault(path.name, []).append(path)
        rows = legacy.execute('''
            SELECT d.source_file,d.bundle_role,d.bundle_key,d.format_family,d.annex_manufacturer
            FROM document d JOIN archive a ON a.id=d.archive_id WHERE a.folder=?
            ORDER BY d.source_file
        ''', (folder.name,)).fetchall()
        if folder.name.endswith('stahlrad'):
            yield from ((folder.name, p, 'steel_archive') for p in files)
        elif folder.name.endswith('dotz4x4'):
            directory = sorted(p for p in folder.iterdir() if p.is_dir())[0]
            yield from ((folder.name, p, 'offroad_archive_bundle') for p in sorted(directory.glob('*.pdf')))
        elif folder.name.endswith('oxigin'):
            seen = set()
            picks = []
            for row in rows:
                family = row[3] or 'unknown'
                if row[0] in by_name and family not in seen:
                    seen.add(family)
                    picks.append(row[0])
            pool = [r[0] for r in rows if r[0] in by_name and r[0] not in picks]
            for i in range(5):
                if pool:
                    picks.append(pool[i*(len(pool)-1)//4])
            yield from ((folder.name, by_name[name][0], 'format_sample') for name in dict.fromkeys(picks))
        else:
            mains = [r for r in rows if r[1]=='MAIN' and r[2] and r[0] in by_name]
            if not mains:
                directory = sorted(p for p in folder.iterdir() if p.is_dir())[0]
                yield from ((folder.name, p, 'archive_bundle_member') for p in sorted(directory.glob('*.pdf')))
                continue
            main = mains[0]
            candidates = [r for r in rows if r[2]==main[2] and r[0] in by_name]
            ancillary = [r for r in candidates if r[1]!='ANLAGE_VEHICLE']
            vehicle = [r for r in candidates if r[1]=='ANLAGE_VEHICLE']
            preferred = [r for r in vehicle if re.search(r'\b(VW|BMW|AUDI|TOYOTA|SUZUKI|HYUNDAI)\b', r[4] or '', re.I)]
            picks = list(dict.fromkeys(preferred[:2]+[vehicle[i*(len(vehicle)-1)//2] for i in range(3)])) if vehicle else []
            bundle_dir = by_name[main[0]][0].parent
            for name, role, *_ in ancillary+picks:
                path = next((p for p in by_name[name] if p.parent==bundle_dir), by_name[name][0])
                yield folder.name, path, role


def render_pages(db, digest, path):
    with pdfium.PdfDocument(path) as pdf:
        for row in db.execute('SELECT * FROM page WHERE document=? ORDER BY number',(digest,)):
            page = pdf[row['number']-1]
            bitmap = page.render(scale=min(2,1800/max(page.get_size())))
            from io import BytesIO
            image = BytesIO()
            bitmap.to_pil().save(image, format='PNG')
            bitmap.close()
            page.close()
            picture = image.getvalue()
            db.execute('INSERT INTO page_image VALUES(?,?,?,?)',(digest,row['number'],picture,hashlib.sha256(picture).hexdigest()))
            objects = json.loads(zlib.decompress(row['objects']))
            for seq, item in enumerate(objects['visuals'],1):
                db.execute('INSERT INTO visual_region VALUES(?,?,?,?,?,?)',
                           (digest,row['number'],seq,item['kind'],json.dumps(item['bbox']),'visual_meaning_pending'))


def mixed_page_ocr(dbpath):
    """Run the two OCR observations for pages with a substantial raster object."""
    out = OUT/'ocr'
    with closing(connect(dbpath)) as db:
        pages = list(db.execute("""SELECT p.*,d.path FROM page p JOIN document d ON d.hash=p.document
            WHERE (p.document,p.number) NOT IN (SELECT document,page FROM category_ocr_page)"""))
        for row in pages:
            objects = json.loads(zlib.decompress(row['objects']))
            threshold = .03 * row['width'] * row['height']
            if not any((box[2]-box[0])*(box[3]-box[1])>=threshold for box in
                       [v['bbox'] for v in objects['visuals'] if v['kind']=='image']):
                continue
            path = out/f"{row['document'][:12]}-{row['number']}.png"
            with pdfium.PdfDocument(row['path']) as pdf:
                page = pdf[row['number']-1]
                bitmap = page.render(scale=min(2.7,2500/max(page.get_size())))
                bitmap.to_pil().save(path)
                bitmap.close()
                page.close()
            result = path.with_suffix('.json')
            subprocess.run(['powershell.exe','-NoProfile','-File',str(PROJECT/'werkzeug/Read-EintragbarOcr.ps1'),
                            '-Image',str(path),'-Out',str(result)],check=True,capture_output=True,timeout=50)
            payload = json.loads(result.read_text(encoding='utf-8-sig'))
            with db:
                db.execute('INSERT INTO category_ocr_page VALUES(?,?,?,?,?,?)',
                           (row['document'],row['number'],payload['engine'],json.dumps(payload,ensure_ascii=False),
                            filehash(path),'mixed_page_review_required'))
            print('mixed OCR',row['document'][:12],row['number'],flush=True)


WHEEL_FIELDS = {
    'rim_size': r'(?i)\b\d{1,2}(?:[.,]\d+|\s+1/2)?\s*J{1,2}\s*[x×]\s*\d{1,2}(?:\s*H2)?\b',
    'bolt_circle_literal': r'(?i)Lochkreis[^:\n]{0,35}:\s*\d+(?:[.,]\d+)?\s*/\s*\d+',
    'fastener_thread': r'\bM\s*\d{2}\s*[x×]\s*\d(?:[,.]\d{1,2})?\b',
    'fastener_shank_length': r'(?i)\b(?:Schaftlänge|Schaftl\.)\s*:?\s*\d+(?:[.,]\d+)?\s*mm\b',
    'centre_bore_literal': r'(?i)\b(?:Mittenloch|Mittenlochdurchmesser|Zentrierbohrung)\s*(?:\(mm\))?\s*:\s*\d+(?:[.,]\d+)?',
    'kba_literal': r'(?i)\b(?:ABE|TTG|KBA)(?:[- ]Nr\.?)?\s*[: ]\s*\d{5,6}\b',
}


def build():
    final = OUT/'wheel-sample.sqlite'
    dbpath = OUT/'working.sqlite'
    if final.exists():
        raise SystemExit('Choose a fresh output folder for a new extraction.')
    original_hash = filehash(LEGACY)
    with closing(sqlite3.connect(LEGACY.as_uri()+'?mode=ro',uri=True)) as legacy:
        selection = list(sample(legacy))
    (OUT/'selection.json').write_text(json.dumps([
        dict(folder=group,path=path.relative_to(ROOT).as_posix(),role=role)
        for group,path,role in selection],ensure_ascii=False,indent=2),encoding='utf-8')
    with closing(connect(dbpath)) as db:
        db.executescript(SOURCE_SCHEMA+category_ocr.SCHEMA+'''
            CREATE TABLE IF NOT EXISTS source_pdf(document TEXT PRIMARY KEY REFERENCES document(hash), pdf BLOB NOT NULL);
            CREATE TABLE IF NOT EXISTS sample_file(path TEXT PRIMARY KEY,folder TEXT,role TEXT,document TEXT REFERENCES source_pdf(document));
            CREATE TABLE IF NOT EXISTS page_image(document TEXT,page INTEGER,png BLOB NOT NULL,image_sha256 TEXT NOT NULL,
                PRIMARY KEY(document,page),FOREIGN KEY(document,page) REFERENCES page(document,number));
            CREATE TABLE IF NOT EXISTS visual_region(document TEXT,page INTEGER,seq INTEGER,kind TEXT,bbox TEXT,state TEXT,
                PRIMARY KEY(document,page,seq),FOREIGN KEY(document,page) REFERENCES page(document,number));
        ''')
        for group,path,role in selection:
            digest = filehash(path)
            if not db.execute('SELECT 1 FROM source_pdf WHERE document=?',(digest,)).fetchone():
                process(db,path)
                with db:
                    data = path.read_bytes()
                    assert hashlib.sha256(data).hexdigest()==digest
                    assert db.execute('SELECT count(*) FROM page WHERE document=?',(digest,)).fetchone()[0]==len(PdfReader(path).pages)
                    db.execute('INSERT INTO source_pdf VALUES(?,?)',(digest,data))
                    db.execute('INSERT INTO category_source VALUES(?,?,?,?,?,?,?)',(digest,digest,'wheel_sample',group,None,role,digest))
                    render_pages(db,digest,path)
            with db:
                db.execute('INSERT OR IGNORE INTO sample_file VALUES(?,?,?,?)',(path.relative_to(ROOT).as_posix(),group,role,digest))
            print(group,path.name,flush=True)
    category_ocr.run(dbpath)
    mixed_page_ocr(dbpath)
    category_ocr_layout.run(dbpath)
    category_ocr_second.run(dbpath)
    category_literal_audit.run(dbpath)
    with closing(connect(dbpath)) as db:
        db.executescript(category_parse.SCHEMA)
        for source in list(db.execute('SELECT * FROM document')):
            with db,pdfplumber.open(source['path']) as pdf:
                blocks = list(db.execute('SELECT b.*,p.height FROM block b JOIN page p ON p.document=b.document AND p.number=b.page WHERE b.document=? ORDER BY b.page,b.seq',(source['hash'],)))
                category_parse.conditions(db,source,'wheel_sample',[b for b in blocks if not b['kind'].startswith('ocr_')])
                for block in blocks:
                    if block['kind']=='ocr_unverified':
                        continue
                    origin = 'ocr_candidate' if block['kind']=='ocr_layout_row' else 'deterministic'
                    for name,pattern in WHEEL_FIELDS.items():
                        for match in re.finditer(pattern,block['raw']):
                            add_fact(db,source['hash'],name,{'literal':match.group(),'scope':'unresolved'},
                                     match.group(),[block['id']],'wheel-sample-v1',origin)
                    if block['kind']=='ocr_layout_row':
                        for kind,value,quote in extract_line(block['raw'],'unknown'):
                            add_fact(db,source['hash'],kind,value,quote,[block['id']],'wheel-sample-v1','ocr_candidate')
                for number,page in enumerate(pdf.pages,1):
                    objects = db.execute('SELECT objects FROM page WHERE document=? AND number=?',(source['hash'],number)).fetchone()[0]
                    category_parse.extract_tables(db,source,number,page,json.loads(zlib.decompress(objects)),
                                                  [b for b in blocks if b['page']==number and not b['kind'].startswith('ocr_')],'wheel_sample')
                    page.close()
        record_visual_examples(db)
        finish(db,original_hash)
    dbpath.rename(final)


def record_visual_examples(db):
    db.execute("""CREATE TABLE IF NOT EXISTS visual_review_example(
        document TEXT,page INTEGER,field TEXT,line INTEGER,region_normalized TEXT,
        image_sha256 TEXT,observation TEXT,scope TEXT,PRIMARY KEY(document,page,field),
        FOREIGN KEY(document,page) REFERENCES page_image(document,page))""")
    examples = [
        ('67884501/67884501.pdf', 47, '120 Nm', 'torque', None,
         'Anzugsmoment der Befestigungsteile: 120 Nm', 'AUDI annex, PDF page 1'),
        ('67884501/67884410.pdf', 9, '26B, 26P, 27B', 'wheel_arch_diagram',
         [.21,.19,.81,.56],
         'Drawing labels wheel centre, direction of travel and x/y areas in mm.',
         'Only the codes printed on the cited line. No vehicle scope inferred.'),
    ]
    with db:
        for path,line,expected,field,region,observation,scope in examples:
            row = db.execute("""SELECT f.document,i.image_sha256,b.raw FROM sample_file f
                JOIN page_image i ON i.document=f.document AND i.page=1
                JOIN block b ON b.document=f.document AND b.page=1 AND b.seq=?
                WHERE f.path LIKE ?""",(line,'%/009_01_aez/'+path)).fetchone()
            if not row or expected not in row['raw']:
                raise ValueError('Visual sample no longer matches the source line')
            db.execute('INSERT OR REPLACE INTO visual_review_example VALUES(?,1,?,?,?,?,?,?)',
                       (row['document'],field,line,json.dumps(region),row['image_sha256'],observation,scope))


def finish(db, original_hash):
    with db:
        db.execute("UPDATE job SET status='awaiting_local_review' WHERE status='pending'")
    db.executescript('''
        CREATE VIEW IF NOT EXISTS fact_source AS
          SELECT f.id,f.kind,f.value,f.state,f.evidence,b.document,b.page,b.seq AS line,b.bbox,b.raw
          FROM fact f JOIN fact_block fb ON fb.fact=f.id JOIN block b ON b.id=fb.block;
        CREATE VIEW IF NOT EXISTS table_row_source AS
          SELECT t.document,t.page,t.id AS table_id,s.row_index,s.col_index,t.bbox AS table_bbox,
                 c.bbox AS cell_bbox,c.raw,c.block_ids,s.state,'application_scope_pending' AS scope
          FROM category_table_slot s JOIN category_table t ON t.id=s.table_id
          LEFT JOIN category_cell c ON c.id=s.cell_id;
        CREATE VIEW IF NOT EXISTS application_review AS
          WITH mapped AS MATERIALIZED (
            SELECT r.document,r.page,r.table_id,r.row_index,r.table_bbox,line.value AS block_id
            FROM table_row_source r JOIN json_each(r.block_ids) AS line
          ), tire AS MATERIALIZED (
            SELECT b.id,b.document,b.page,b.bbox
            FROM fact f JOIN fact_block fb ON fb.fact=f.id JOIN block b ON b.id=fb.block
            WHERE f.kind='tire_mention'
          )
          SELECT DISTINCT m.document,m.page,m.table_id,m.row_index,m.table_bbox,
                 'tire_lexical_candidate' AS detection,
                 'vehicle_variant_axle_and_conditions_pending' AS state
          FROM mapped m JOIN tire t ON t.id=m.block_id
          UNION ALL
          SELECT DISTINCT t.document,t.page,NULL,NULL,t.bbox,'tire_line_without_table_match',
                 'application_or_prose_review_pending'
          FROM tire t LEFT JOIN mapped m ON m.block_id=t.id
          WHERE m.block_id IS NULL;
        CREATE VIEW IF NOT EXISTS page_coverage AS
          SELECT p.document,p.number AS page,
                 (SELECT count(*) FROM block b WHERE b.document=p.document AND b.page=p.number AND b.kind NOT LIKE 'ocr_%') AS native_lines,
                 (SELECT count(*) FROM visual_region v WHERE v.document=p.document AND v.page=p.number) AS visual_regions,
                 (SELECT count(*) FROM category_ocr_second o WHERE o.document=p.document AND o.page=p.number) AS second_ocr,
                 CASE WHEN EXISTS(SELECT 1 FROM visual_region v WHERE v.document=p.document AND v.page=p.number AND v.kind='image')
                       AND NOT EXISTS(SELECT 1 FROM category_ocr_page o WHERE o.document=p.document AND o.page=p.number)
                      THEN 'image_text_review_required'
                      ELSE 'literal_and_semantic_review_pending' END AS state
          FROM page p;
    ''')
    assert db.execute('PRAGMA integrity_check').fetchone()[0]=='ok'
    assert not db.execute('PRAGMA foreign_key_check').fetchall()
    assert not db.execute('SELECT 1 FROM fact WHERE id NOT IN (SELECT fact FROM fact_block)').fetchone()
    assert not db.execute('SELECT 1 FROM category_ocr_page WHERE (document,page) NOT IN (SELECT document,page FROM category_ocr_second)').fetchone()
    assert db.execute('SELECT count(*) FROM page_image').fetchone()[0]==db.execute('SELECT sum(pages) FROM document').fetchone()[0]
    char_total = 0
    for page in db.execute('SELECT document,number,objects FROM page'):
        chars = json.loads(zlib.decompress(page['objects']))['chars']
        members = [seq for row in db.execute(
            "SELECT members FROM block WHERE document=? AND page=? AND kind NOT LIKE 'ocr_%'",
            (page['document'],page['number'])) for seq in json.loads(zlib.decompress(row[0]))]
        assert sorted(members)==list(range(len(chars)))
        char_total += len(chars)
    assert filehash(LEGACY)==original_hash
    names = ['sample_file','source_pdf','page','page_image','block','fact','fact_block','visual_region',
             'category_table','category_cell','category_table_slot','category_ocr_page','category_ocr_second','category_page_issue','finding','category_clause','category_reference','category_literal_check','visual_review_example']
    report = {name:db.execute(f'SELECT count(*) FROM {name}').fetchone()[0] for name in names}
    report['native_characters_accounted_for'] = char_total
    report['archive_groups'] = dict(db.execute('SELECT folder,count(*) FROM sample_file GROUP BY folder'))
    report['page_review_states'] = dict(db.execute('SELECT state,count(*) FROM page_coverage GROUP BY state'))
    report['ocr_comparison_states'] = dict(db.execute('SELECT state,count(*) FROM category_literal_check GROUP BY state'))
    report['reference_states'] = dict(db.execute('SELECT status,count(*) FROM category_reference GROUP BY status'))
    report['application_review_states'] = dict(db.execute('SELECT state,count(*) FROM application_review GROUP BY state'))
    report['meaning_complete'] = False
    report['scope_complete'] = False
    report['legacy_sha256_verified_unchanged'] = original_hash
    (OUT/'coverage.json').write_text(json.dumps(report,indent=2),encoding='utf-8')
    print(json.dumps(report),flush=True)


if __name__ == '__main__':
    build()









