"""Persist the visual checks and the parent ABE search with immutable page provenance."""
from contextlib import closing
from datetime import datetime, timezone
from pathlib import Path
import hashlib
import json
import sqlite3
import pdfplumber

BASE=Path(__file__).resolve().parent
def j(v):return json.dumps(v,ensure_ascii=False,separators=(',',':'))

def main():
    with closing(sqlite3.connect((BASE/'wheel-catalog.sqlite').as_uri()+'?mode=ro',uri=True)) as src, closing(sqlite3.connect(BASE/'wheel-information-final-review.sqlite')) as db:
        src.row_factory=db.row_factory=sqlite3.Row
        db.execute('PRAGMA foreign_keys=ON')
        db.executescript("""
        CREATE TABLE IF NOT EXISTS mazda_visual_review(
          document TEXT,page INTEGER,kind TEXT,code TEXT,locations TEXT NOT NULL,result TEXT NOT NULL,
          image_sha256 TEXT NOT NULL,reviewed_at TEXT NOT NULL,PRIMARY KEY(document,page,kind,code),
          FOREIGN KEY(document,page) REFERENCES inventory_page);
        CREATE TABLE IF NOT EXISTS mazda_parent_document(
          id TEXT PRIMARY KEY,local_path TEXT NOT NULL,sha256 TEXT NOT NULL,source_url TEXT NOT NULL,
          extraction TEXT NOT NULL);
        CREATE TABLE IF NOT EXISTS mazda_parent_page(
          document TEXT REFERENCES mazda_parent_document,page INTEGER,width REAL,height REAL,
          lines TEXT NOT NULL,search_result TEXT NOT NULL,PRIMARY KEY(document,page));
        CREATE TABLE IF NOT EXISTS mazda_parent_application(
          application TEXT REFERENCES inventory_workshop,document TEXT REFERENCES mazda_parent_document,
          pages TEXT NOT NULL,result TEXT NOT NULL,reason TEXT NOT NULL,PRIMARY KEY(application,document));
        """)
        date=datetime.now(timezone.utc).isoformat()
        with db:
            for prefix,code in [('bd836484','10B'),('0e35494a','11A'),('0e35494a','74P'),('a372fabb','27H'),('bd836484','12T')]:
                r=db.execute('SELECT * FROM mazda_condition_review WHERE row_source LIKE ? AND code=? LIMIT 1',('%'+prefix+'%',code)).fetchone()
                doc=json.loads(r['row_source'])['document'];pages={}
                for item in json.loads(r['sources']):pages.setdefault(item['page'],[]).append(item)
                for page,proof in pages.items():
                    png=src.execute('SELECT png FROM page_image WHERE document=? AND page=?',(doc,page)).fetchone()[0]
                    db.execute('INSERT OR REPLACE INTO mazda_visual_review VALUES (?,?,?,?,?,?,?,?)',
                               (doc,page,'critical_clause_boundary',code,j(proof),
                                'Source image visually compared with the complete clause fragments. Footer and adjacent alphabetic clauses excluded; original spelling retained.',
                                hashlib.sha256(png).hexdigest(),date))
            for prefix,page in [('a372fabb',18),('bd836484',15),('0e35494a',23),('0e35494a',25)]:
                r=db.execute('SELECT * FROM mazda_profile_page WHERE document LIKE ? AND page=?',(prefix+'%',page)).fetchone()
                db.execute('INSERT OR REPLACE INTO mazda_visual_review VALUES (?,?,?,?,?,?,?,?)',
                           (r['document'],page,'profile_vehicle_and_dimensions','',j(dict(selector=json.loads(r['selector_sources']),values=json.loads(r['profile_values']))),
                            'Vehicle selectors, x/y dimensions, widening and VA/HA visually checked. Additional GH qualifiers remain conditional; work-axis labels do not establish tyre mounting axle.',
                            r['source_png_sha256'],date))
            for prefix,name,val in [('a372fabb','official-generated-64396599.pdf','64396599'),('bd836484','official-generated-68764581.pdf','68764581')]:
                path=BASE/'manufacturer-torque-sources/followup-2026-11-05'/name
                sha=hashlib.sha256(path.read_bytes()).hexdigest()
                url='https://bbimg.alcar-wheels.com/certificates/zusatzdok_creator/create_pdf.php?val='+val+'&val2=ABE&hdc=T31&lng=de'
                db.execute('INSERT OR REPLACE INTO mazda_parent_document VALUES (?,?,?,?,?)',
                           (sha,str(path.relative_to(BASE)),sha,url,'pdfplumber native text lines with PDF-point bounds; line numbers are extraction indexes'))
                with pdfplumber.open(path) as pdf:
                    for n,page in enumerate(pdf.pages[:20],1):
                        lines=[dict(line=i+1,literal=v['text'],bbox=[v['x0'],v['top'],v['x1'],v['bottom']]) for i,v in enumerate(page.extract_text_lines())]
                        assert lines
                        text=' '.join(v['literal'] for v in lines)
                        import re
                        assert not re.search(r'Anzug|Drehmoment|\b(?:110|120|140)\s*Nm\b',text,re.I),(name,n)
                        db.execute('INSERT OR REPLACE INTO mazda_parent_page VALUES (?,?,?,?,?,?)',
                                   (sha,n,page.width,page.height,j(lines),'No numeric wheel-fastener torque selector found in searchable parent text; application conditions remain those of the annex.'))
                for row in db.execute('SELECT application FROM mazda_torque_scope WHERE vehicle_selector LIKE ?',('%'+prefix+'%',)).fetchall():
                    db.execute('INSERT OR REPLACE INTO mazda_parent_application VALUES (?,?,?,?,?)',
                               (row['application'],sha,j(list(range(1,21))),'no_numeric_torque_rule_found_in_searchable_preface',
                                'Searched all 20 parent ABE/report pages for wheel-fastener torque rules. No added numerical assignment found. This is text-search evidence, not full visual verification of the parent document.'))
        for table in ['mazda_visual_review','mazda_parent_document','mazda_parent_page','mazda_parent_application']:
            assert not db.execute('PRAGMA foreign_key_check('+table+')').fetchall()
        print(j({t:db.execute('SELECT COUNT(*) FROM '+t).fetchone()[0] for t in ['mazda_visual_review','mazda_parent_document','mazda_parent_page','mazda_parent_application']}))

if __name__=='__main__':main()
