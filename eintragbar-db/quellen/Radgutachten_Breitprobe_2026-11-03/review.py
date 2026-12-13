"""Add source-bounded application, OCR and drawing review records to a sample copy."""
from collections import Counter, defaultdict
from contextlib import closing
import hashlib
import json
from pathlib import Path
import re
import sqlite3

OUT = Path(__file__).resolve().parent
SOURCE = OUT / 'wheel-sample.sqlite'
FINAL = OUT / 'wheel-sample-reviewed.sqlite'
WORK = OUT / 'wheel-sample-review-working.sqlite'
TIRE = re.compile(r'\b\d{3}\s*/\s*\d{2}\s*[ZR]{1,2}\s*\d{2}', re.I)
CODE = re.compile(r'(?<![\w*])(?:[A-Z]\d{2}|\d[A-Z]\d|\d{2}[A-Z]|\d{3}|[A-Z]{2}\d|[A-Z]\d[A-Za-z]|\d[A-Z]{2}|[A-Z]{3})(?![\w*])')
DEFINITION = re.compile(r'^\s*([A-Za-z0-9]{3})\)\s*\S')
AXLE = re.compile(r'\bnur\s+(?:(?:an|auf|für)\s+(?:der\s+|die\s+)?)?(Vorderachse|Hinterachse)\b', re.I)
SCHEMA = """
CREATE TABLE application_decision(
 table_id TEXT REFERENCES category_table(id), row_index INTEGER, document TEXT, page INTEGER,
 profile TEXT, row_bbox TEXT, vehicle_state TEXT, axle TEXT, axle_state TEXT,
 condition_state TEXT, state TEXT, PRIMARY KEY(table_id,row_index),
 FOREIGN KEY(document,page) REFERENCES page(document,number));
CREATE TABLE application_evidence(
 table_id TEXT, row_index INTEGER, field TEXT, cell_id TEXT REFERENCES category_cell(id),
 document TEXT, page INTEGER, bbox TEXT NOT NULL, lines TEXT NOT NULL, literal TEXT NOT NULL, method TEXT,
 PRIMARY KEY(table_id,row_index,field), FOREIGN KEY(table_id,row_index) REFERENCES application_decision,
 FOREIGN KEY(document,page) REFERENCES page(document,number));
CREATE TABLE application_condition_review(
 table_id TEXT,row_index INTEGER,field TEXT,code TEXT,state TEXT,definitions TEXT,
 PRIMARY KEY(table_id,row_index,field,code),
 FOREIGN KEY(table_id,row_index,field) REFERENCES application_evidence);
CREATE TABLE ocr_visual_queue(
 check_id TEXT PRIMARY KEY REFERENCES category_literal_check(id),document TEXT,page INTEGER,bbox TEXT,
 image_sha256 TEXT NOT NULL,primary_text TEXT,secondary_text TEXT,priority TEXT,state TEXT,
 FOREIGN KEY(document,page) REFERENCES page(document,number));
CREATE TABLE drawing_review(
 document TEXT,page INTEGER,image_sha256 TEXT,bbox TEXT,roles TEXT,source_lines TEXT,state TEXT,
 PRIMARY KEY(document,page),FOREIGN KEY(document,page) REFERENCES page_image(document,page));
"""
PROFILES = {
    'Handelsbezeichnung Fahrzeug-Typ ABE/EWG-Nr.': ('oxigin', ['vehicle_group','power','tire','tire_conditions','row_conditions']),
    'Fahrzeugtyp|Betriebserlaubnis|kW|Reifen|Auflagen zu Reifen|Auflagen': ('alcar', ['vehicle_type','type_approval','power','tire','tire_conditions','row_conditions']),
    'Fahrzeugtyp|Betriebserlaubnis|kW|Reifen|Radgröße|Radaus- führung|Hinweise': ('wheel_variant', ['vehicle_type','type_approval','power','tire','wheel_size','wheel_variant','row_conditions']),
    'Motorleistung (kW)|Handelsbezeichnungen|zulässige Reifengrößen vorne und hinten, ggf. Auflagen|Auflagen und Hinweise': ('both_header', ['power','trade_name','tire_with_conditions','row_conditions']),
}


def dump(value):
    return json.dumps(value, ensure_ascii=False)


def columns(rows):
    for index in sorted(rows):
        if index > 6:
            break
        row = rows[index]
        keys = [' '.join((cell['raw'] or '').split()) for cell in row.values()]
        joined = '|'.join(keys)
        for pattern,(name,fields) in PROFILES.items():
            if (joined==pattern or joined.startswith(pattern+'|') and name=='oxigin') and len(fields)==len(row):
                return index,name,dict(zip(row,fields))
    return -1,'unrecognized',{}


def evidence(db, cell, table, lines):
    return dict(document=table['document'],page=table['page'],bbox=json.loads(cell['bbox']),
                lines=[lines[x] for x in json.loads(cell['block_ids']) if x in lines],
                literal=cell['raw'])


def definitions(db):
    result = defaultdict(list)
    for row in db.execute("SELECT * FROM category_clause WHERE code IS NOT NULL AND kind='coded_condition'"):
        match = DEFINITION.match(row['raw'])
        if not match:
            continue
        ids = json.loads(row['block_ids'])
        blocks = [db.execute('SELECT seq,page,bbox,document FROM block WHERE id=?',(bid,)).fetchone() for bid in ids]
        if any(b is None or b['document']!=row['document'] or b['page']!=row['page'] for b in blocks):
            raise ValueError('Clause source mismatch')
        result[row['document'],match[1].upper()].append(dict(
            document=row['document'],page=row['page'],lines=[b['seq'] for b in blocks],
            regions=[json.loads(b['bbox']) for b in blocks],literal=row['raw'],clause=row['id']))
    return result


def bind_rows(db):
    by_code = definitions(db)
    candidates = defaultdict(set)
    for t,r in db.execute('SELECT table_id,row_index FROM application_review WHERE table_id IS NOT NULL'):
        candidates[t].add(r)
    for tid, expected in candidates.items():
        table = db.execute('SELECT * FROM category_table WHERE id=?',(tid,)).fetchone()
        lines = dict(db.execute('SELECT id,seq FROM block WHERE document=? AND page=?',(table['document'],table['page'])))
        rows = defaultdict(dict)
        physical = defaultdict(dict)
        for cell in db.execute("""SELECT s.row_index,s.col_index,c.id,c.bbox,c.raw,c.block_ids
            FROM category_table_slot s LEFT JOIN category_cell c ON c.id=s.cell_id
            WHERE s.table_id=? ORDER BY s.row_index,s.col_index""",(tid,)):
            rows[cell['row_index']][cell['col_index']] = cell
            if cell['id']:
                physical[cell['col_index']][cell['id']] = cell
        header,profile,fields = columns(rows)
        for idx in sorted(expected):
            slots = rows[idx]
            captured = {}
            scope = []
            vehicle = 'unresolved'
            axis, axis_state = None,'not_explicitly_assigned'
            condition_state = 'scope_pending'
            state = 'geometry_review_pending'
            band = None
            if fields and idx > header:
                tire_col = next(c for c,f in fields.items() if f.startswith('tire') and f!='tire_conditions')
                tire = slots[tire_col]
                if tire['id'] and TIRE.search(tire['raw'] or ''):
                    band = json.loads(tire['bbox'])
                    for col,field in fields.items():
                        cell = slots[col]
                        method = 'direct_cell'
                        if not cell['id']:
                            covering = []
                            for item in physical[col].values():
                                box = json.loads(item['bbox'])
                                if item['row_index']>header and item['row_index']<idx and box[1]<=band[1]+.5 and box[3]>=band[3]-.5:
                                    covering.append(item)
                            if len(covering)!=1:
                                continue
                            cell,method = covering[0],'verified_geometric_span'
                        box = json.loads(cell['bbox'])
                        if box[1]>band[1]+.5 or box[3]<band[3]-.5:
                            continue
                        captured[field] = cell,method
                    fields_needed = {
                        'oxigin': {'vehicle_group'},'alcar': {'vehicle_type','type_approval'},
                        'wheel_variant': {'vehicle_type','type_approval'},'both_header': {'trade_name'},
                    }[profile]
                    if all(f in captured and captured[f][0]['raw'].strip() for f in fields_needed):
                        vehicle = 'source_identity_group_bound'
                    if profile=='both_header' and len(TIRE.findall(tire['raw']))==1:
                        axis,axis_state = 'front_and_rear','explicit_table_header'
                    for field in ('tire_conditions','row_conditions'):
                        if field not in captured:
                            continue
                        raw = captured[field][0]['raw']
                        for code in sorted(set(CODE.findall(raw))):
                            options = by_code[table['document'],code]
                            scope.append((field,code,'unique_same_pdf_candidate' if len(options)==1 else 'ambiguous' if options else 'definition_unlocated',options))
                    expected_conditions = set(fields.values()) & {'tire_conditions','row_conditions'}
                    if expected_conditions <= captured.keys():
                        condition_state = 'source_columns_bound_definitions_review_pending' if scope else 'source_columns_bound'
                    state = 'source_row_bound_axis_or_scope_pending'
                else:
                    state = 'tire_not_in_designated_cell'
            db.execute('INSERT INTO application_decision VALUES(?,?,?,?,?,?,?,?,?,?,?)',
                       (tid,idx,table['document'],table['page'],profile,dump(band),vehicle,axis,axis_state,condition_state,state))
            for field,(cell,method) in captured.items():
                src = evidence(db,cell,table,lines)
                db.execute('INSERT INTO application_evidence VALUES(?,?,?,?,?,?,?,?,?,?)',
                           (tid,idx,field,cell['id'],src['document'],src['page'],dump(src['bbox']),dump(src['lines']),src['literal'],method))
            if axis:
                cell = rows[header][tire_col]
                src = evidence(db,cell,table,lines)
                db.execute('INSERT INTO application_evidence VALUES(?,?,?,?,?,?,?,?,?,?)',
                           (tid,idx,'axis_header',cell['id'],src['document'],src['page'],dump(src['bbox']),dump(src['lines']),src['literal'],'explicit_header'))
            for field,code,state,options in scope:
                db.execute('INSERT INTO application_condition_review VALUES(?,?,?,?,?,?)',(tid,idx,field,code,state,dump(options)))


def visual_queues(db):
    for r in db.execute("""SELECT c.*,o.image_sha256 FROM category_literal_check c
        JOIN category_ocr_page o ON o.document=c.document AND o.page=c.page"""):
        changed = r['state']!='two_engine_exact_agreement'
        sensitive = re.search(r'\d|[<>≤≥]|\b(?:nicht|nur|ohne)\b',r['primary_text']+' '+r['secondary_text'],re.I)
        db.execute('INSERT INTO ocr_visual_queue VALUES(?,?,?,?,?,?,?,?,?)',
                   (r['id'],r['document'],r['page'],r['bbox'],r['image_sha256'],r['primary_text'],r['secondary_text'],
                    'numeric_symbol_or_negation' if sensitive else 'standard',
                    'visual_read_required' if changed else 'ocr_agreement_unverified'))
    for row in db.execute("""SELECT p.document,p.number,p.width,p.height,i.image_sha256,
            group_concat(DISTINCT f.role) AS roles FROM page p
            JOIN page_image i ON i.document=p.document AND i.page=p.number
            JOIN sample_file f ON f.document=p.document
            GROUP BY p.document,p.number"""):
        blocks = [dict(x) for x in db.execute("""SELECT seq,raw,bbox FROM block
            WHERE document=? AND page=? AND (raw LIKE '%Nacharbeitsprofile%' OR raw LIKE '%Fahrtrichtung%'
              OR raw LIKE '%Skizze%' OR raw LIKE '%Radmitte%')""",(row['document'],row['number']))]
        if 'DIAGRAM' not in row['roles'].split(',') and not blocks:
            continue
        db.execute('INSERT INTO drawing_review VALUES(?,?,?,?,?,?,?)',
                   (row['document'],row['number'],row['image_sha256'],dump([0,0,row['width'],row['height']]),
                    row['roles'],dump(blocks),'drawing_or_reference_visual_review_required'))


def build():
    if FINAL.exists() or WORK.exists():
        raise SystemExit('Review output exists already.')
    digest = hashlib.file_digest(SOURCE.open('rb'),'sha256').hexdigest()
    with closing(sqlite3.connect(SOURCE.as_uri()+'?mode=ro',uri=True)) as source, closing(sqlite3.connect(WORK)) as db:
        source.backup(db)
        db.row_factory = sqlite3.Row
        db.execute('PRAGMA foreign_keys=ON')
        db.executescript(SCHEMA)
        with db:
            bind_rows(db)
            visual_queues(db)
        assert db.execute('SELECT count(*) FROM application_decision').fetchone()[0]==1817
        assert not db.execute('PRAGMA foreign_key_check').fetchall()
        assert db.execute('PRAGMA integrity_check').fetchone()[0]=='ok'
        report = {'source_sha256':digest}
        for table,column in [('application_decision','vehicle_state'),('application_decision','axle_state'),
                             ('application_decision','condition_state'),('application_decision','state'),
                             ('application_condition_review','state'),('ocr_visual_queue','state'),('drawing_review','state')]:
            report[table+'.'+column] = dict(db.execute(f'SELECT {column},count(*) FROM {table} GROUP BY {column}'))
        report['evidence'] = db.execute('SELECT count(*) FROM application_evidence').fetchone()[0]
    with SOURCE.open('rb') as source:
        assert hashlib.file_digest(source,'sha256').hexdigest()==digest
    WORK.rename(FINAL)
    (OUT/'review-coverage.json').write_text(dump(report),encoding='utf-8')
    print(dump(report),flush=True)


if __name__=='__main__':
    build()

