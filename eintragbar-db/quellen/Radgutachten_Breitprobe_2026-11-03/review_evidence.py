"""Add native-text corroboration, explicit axle rules and visually read drawings."""
import json
from collections import defaultdict
from contextlib import closing
from pathlib import Path
import re
import sqlite3
import zlib

OUT = Path(__file__).resolve().parent
DB = OUT/'wheel-sample-reviewed.sqlite'
SPACED_CODE = re.compile(r'^\s*([A-Za-z0-9]{3})[ \t]+([A-ZÄÖÜ][a-zäöüß]{2,}\b)')
AXLE_57F = re.compile(r'^57F\)\s+Die Verwendung (?:dieser|der angegebenen) Reifengröße ist auf dieser Radgröße nur an der Hinterachse zulässig\.$')
REPORT = re.compile(r'\b366-\d{4}-\d{2}-WIRD(?:/N\d+)?\b')


def j(v):
    return json.dumps(v,ensure_ascii=False)


def read_native(db):
    db.execute("""CREATE TABLE IF NOT EXISTS ocr_native_resolution(check_id TEXT PRIMARY KEY
        REFERENCES ocr_visual_queue(check_id), document TEXT,page INTEGER, bbox TEXT,lines TEXT,
        literal TEXT,reading TEXT,state TEXT, FOREIGN KEY(document,page) REFERENCES page(document,number))""")
    pages = {}
    for row in db.execute("SELECT * FROM ocr_visual_queue WHERE state='visual_read_required'"):
        key = row['document'],row['page']
        if key not in pages:
            p = db.execute('SELECT objects FROM page WHERE document=? AND number=?',key).fetchone()
            chars = json.loads(zlib.decompress(p[0]))['chars']
            by_char = {}
            for line,raw in db.execute("SELECT seq,members FROM block WHERE document=? AND page=? AND kind NOT LIKE 'ocr_%'",key):
                for seq in json.loads(zlib.decompress(raw)):
                    by_char[seq] = line
            pages[key] = chars,by_char
        chars,by_char = pages[key]
        x,y,u,v = json.loads(row['bbox'])
        if v-y>27 or u-x>225:
            continue
        picked = [c for c in chars if c['text'].strip() and x-.45<=(c['bbox'][0]+c['bbox'][2])/2<=u+.45
                  and y-.45<=(c['bbox'][1]+c['bbox'][3])/2<=v+.45]
        if not picked:
            continue
        lines = sorted({by_char[c['seq']] for c in picked})
        if len(lines)!=1:
            continue
        picked.sort(key=lambda c:c['bbox'][0])
        literal = ''.join(c['text'] for c in picked)
        primary,secondary = (''.join(row[k].split()) for k in ('primary_text','secondary_text'))
        if not literal or literal not in (primary,secondary) or primary==secondary:
            continue
        # Require an isolated glyph run to avoid accepting a truncated native word.
        left,right = min(c['bbox'][0] for c in picked),max(c['bbox'][2] for c in picked)
        line_chars = [c for c in chars if by_char.get(c['seq'])==lines[0] and c['text'].strip()]
        selected = {c['seq'] for c in picked}
        if any(c['seq'] not in selected and c['bbox'][0]<right+1 and c['bbox'][2]>left-1
               and y<=(c['bbox'][1]+c['bbox'][3])/2<=v for c in line_chars):
            continue
        db.execute('INSERT INTO ocr_native_resolution VALUES(?,?,?,?,?,?,?,?)',
                   (row['check_id'],*key,row['bbox'],j(lines),literal,'primary' if literal==primary else 'secondary',
                    'corroborated_by_native_glyphs_visual_certification_pending'))
        db.execute("UPDATE ocr_visual_queue SET state='native_glyph_corroboration' WHERE check_id=?",(row['check_id'],))


def add_space_conditions(db):
    defs = defaultdict(list)
    for doc, in db.execute("SELECT DISTINCT document FROM application_decision WHERE profile='oxigin'"):
        for page, in db.execute('SELECT number FROM page WHERE document=?',(doc,)):
            blocks = list(db.execute("SELECT * FROM block WHERE document=? AND page=? AND kind='conditions' ORDER BY seq",(doc,page)))
            for i,block in enumerate(blocks):
                match = SPACED_CODE.match(block['raw'])
                if not match:
                    continue
                band = [block]
                for item in blocks[i+1:]:
                    if not item['raw'].strip() or SPACED_CODE.match(item['raw']):
                        break
                    if json.loads(item['bbox'])[1]-json.loads(band[-1]['bbox'])[3]>13:
                        break
                    band.append(item)
                defs[doc,match[1]].append(dict(document=doc,page=page,lines=[b['seq'] for b in band],
                    regions=[json.loads(b['bbox']) for b in band],literal='\n'.join(b['raw'] for b in band)))
    for row in db.execute("""SELECT c.*,d.document FROM application_condition_review c
        JOIN application_decision d USING(table_id,row_index)
        WHERE c.state='definition_unlocated' AND d.profile='oxigin'""").fetchall():
        options = defs[row['document'],row['code']]
        if options:
            db.execute('UPDATE application_condition_review SET state=?,definitions=? WHERE table_id=? AND row_index=? AND field=? AND code=?',
                       ('unique_same_pdf_candidate' if len(options)==1 else 'ambiguous',j(options),
                        row['table_id'],row['row_index'],row['field'],row['code']))


def apply_axle(db):
    rows = db.execute("""SELECT c.*,d.document,d.page FROM application_condition_review c
        JOIN application_decision d USING(table_id,row_index)
        WHERE c.code='57F' AND c.field='tire_conditions' AND c.state='unique_same_pdf_candidate'""").fetchall()
    for row in rows:
        definition, = json.loads(row['definitions'])
        first = definition['literal'].splitlines()[0].strip()
        if not AXLE_57F.fullmatch(first):
            continue
        db.execute("""INSERT INTO application_evidence VALUES(?,?,?,NULL,?,?,?,?,?,?)""",
                   (row['table_id'],row['row_index'],'axle_condition_57F',definition['document'],definition['page'],
                    j(definition['regions'][0]),j(definition['lines'][:1]),first,'explicit_same_pdf_tire_condition'))
        db.execute("UPDATE application_decision SET axle='rear_only',axle_state='explicit_same_pdf_tire_condition' WHERE table_id=? AND row_index=?",
                   (row['table_id'],row['row_index']))


def diagrams(db, additional=None):
    db.executescript("""CREATE TABLE IF NOT EXISTS drawing_fact(document TEXT,page INTEGER,region TEXT,
        image_sha256 TEXT,kind TEXT,axle TEXT,codes TEXT,value TEXT,lines TEXT,
        PRIMARY KEY(document,page,kind),FOREIGN KEY(document,page) REFERENCES drawing_review);
        CREATE TABLE IF NOT EXISTS drawing_application_reference(table_id TEXT,row_index INTEGER,
        field TEXT,code TEXT,document TEXT,page INTEGER,kind TEXT,relation TEXT,
        PRIMARY KEY(table_id,row_index,field,code,document,page,kind),
        FOREIGN KEY(table_id,row_index,field,code) REFERENCES application_condition_review,
        FOREIGN KEY(document,page,kind) REFERENCES drawing_fact);""")
    reviewed = {
        '67884410.pdf':'arch','64396410.pdf':'arch','68764410.pdf':'arch',
        '67884610.pdf':'coverage','64396610.pdf':'coverage','68764610.pdf':'coverage',
    }
    if additional is not None: reviewed = additional
    def report(doc):
        codes = {m for row in db.execute('SELECT raw FROM block WHERE document=? AND page=1 AND seq<15',(doc,))
                 for m in REPORT.findall(row[0])}
        return next(iter(codes)) if len(codes)==1 else None
    docs = defaultdict(list)
    for d,f in db.execute('SELECT document,folder FROM sample_file'):
        number = report(d)
        if number:
            docs[f,number].append(d)
    for row in db.execute("""SELECT r.*,f.path,f.folder FROM drawing_review r JOIN sample_file f USING(document)
        WHERE (f.role='DIAGRAM' OR f.role IN ('archive_bundle_member','offroad_archive_bundle')) AND r.page=1""").fetchall():
        kind = reviewed.get(Path(row['path']).name)
        if not kind:
            continue
        document,page = row['document'],row['page']
        blocks = list(db.execute('SELECT seq,raw,bbox FROM block WHERE document=? AND page=? ORDER BY seq',(document,page)))
        facts = []
        if kind=='arch':
            codes = ['26B','26P','27B','27I','26N','26J','27F','27H']
            lines = [b['seq'] for b in blocks if all(c in b['raw'] for c in codes)]
            if not lines:
                continue
            facts.append(('arch_reference',None,codes,{'axes':'x/y','unit':'mm','origin':'Radmitte','arrow':'Fahrtrichtung'},[.29,.19,.81,.56],lines))
        else:
            for axis,top,bottom,parts in [
                ('front',.20,.54,[['241','245'],['242','246'],['241','242','245','246','24C','24J']]),
                ('rear',.56,.90,[['243','247'],['244','248'],['243','244','247','248','24D','24M']]),
            ]:
                source = 'Vorderachse' if axis=='front' else 'Hinterachse'
                lines = [b['seq'] for b in blocks if b['raw'].strip()==source]
                for index,(codes,angles) in enumerate(zip(parts,([30,0],[0,50],[30,50]))):
                    left = .105 + .285*index
                    facts.append((axis+'_panel_'+str(index+1),axis,codes,
                                  {'degrees_before_wheel_centre':angles[0],'degrees_behind_wheel_centre':angles[1],
                                   'zero_means_panel_does_not_show_that_sector':True},
                                  [left,top,left+.285,bottom],lines))
        for name,axis,codes,value,region,lines in facts:
            db.execute('INSERT INTO drawing_fact VALUES(?,?,?,?,?,?,?,?,?)',
                       (document,page,j(region),row['image_sha256'],name,axis,j(codes),j(value),j(lines)))
            for target in set(docs[row['folder'],report(document)]):
                marks = ','.join('?' for _ in codes)
                matches = db.execute(f"""SELECT c.table_id,c.row_index,c.field,c.code FROM application_condition_review c
                    JOIN application_decision d USING(table_id,row_index)
                    WHERE d.document=? AND c.code IN ({marks})""",(target,*codes)).fetchall()
                for match in matches:
                    db.execute('INSERT OR IGNORE INTO drawing_application_reference VALUES(?,?,?,?,?,?,?,?)',
                               (*match,document,page,name,'same_report_revision_illustrates_code_not_mounting_axis'))
        db.execute("UPDATE drawing_review SET state='visual_panels_read_scope_by_code' WHERE document=? AND page=?",(document,page))


def main():
    with closing(sqlite3.connect(DB)) as db:
        db.row_factory=sqlite3.Row
        db.execute('PRAGMA foreign_keys=ON')
        with db:
            read_native(db)
            add_space_conditions(db)
            apply_axle(db)
        with db:
            diagrams(db)
        assert not db.execute('PRAGMA foreign_key_check').fetchall()
        assert db.execute('PRAGMA integrity_check').fetchone()[0]=='ok'
        report_path = OUT/'review-coverage.json'
        summary=json.loads(report_path.read_text(encoding='utf-8'))
        for t,c in [('application_decision','axle_state'),('application_condition_review','state'),
                    ('ocr_visual_queue','state'),('drawing_review','state')]:
            summary[t+'.'+c] = dict(db.execute(f'SELECT {c},count(*) FROM {t} GROUP BY {c}'))
        for t in ['application_evidence','drawing_fact','drawing_application_reference','ocr_native_resolution']:
            summary[t]=db.execute(f'SELECT count(*) FROM {t}').fetchone()[0]
        report_path.write_text(j(summary),encoding='utf-8')
        print(j(summary))


if __name__=='__main__':
    main()


