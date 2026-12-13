"""Recheck candidate clauses against complete native text and direct application cells."""
from collections import Counter,defaultdict
from contextlib import closing
import json
import re
import sqlite3
import zlib

import catalog
from build_comprehensive_inventory import DB,REPORT
from reconcile_information import j

SCHEMA="""
CREATE TABLE IF NOT EXISTS full_condition_check(
 application TEXT,field TEXT,code TEXT,method TEXT NOT NULL,result TEXT NOT NULL,reason TEXT NOT NULL,
 row_cell INTEGER REFERENCES inventory_item,definition_items TEXT NOT NULL,
 PRIMARY KEY(application,field,code),
 FOREIGN KEY(application,field,code) REFERENCES full_application_condition(application,field,code));
CREATE TABLE IF NOT EXISTS full_logo_literal(
 item INTEGER PRIMARY KEY REFERENCES inventory_item,representative INTEGER REFERENCES inventory_item,
 literal TEXT NOT NULL,scope TEXT NOT NULL,reason TEXT NOT NULL);
"""
LOGOS={
 115:'TÜV | TÜV Pfalz | TÜV Rheinland Group',5625:'TÜV | TÜV Pfalz | TÜV Rheinland Group',
 42017:'TÜVRheinland® | Precisely Right.',70557:'ALCAR | YOUR WHEEL PARTNER',
 165020:'TÜVNORD',165467:'TÜVNORD',165851:'TÜV NORD',
}


def norm(s):
    return ' '.join((s or '').split())


def review(src,out):
    native={}
    for r in out.execute("SELECT id,document,page,lines,source_key,literal FROM inventory_item WHERE kind='native_line'"):
        native[r['document'],r['page'],json.loads(r['lines'])[0]]=r
    conflicts=defaultdict(set)
    for r in out.execute("SELECT row_document,code,definition FROM full_application_condition"):
        for e in json.loads(r['definition']):
            if e.get('document')==r['row_document'] and e.get('literal'):
                conflicts[r['row_document'],r['code']].add(norm(e['literal']))
    external={}
    for r in src.execute('SELECT * FROM cross_page_condition'):
        external[r['document'],r['page'],r['code']]=r
    membership={}
    pages={}
    def has_margin(i):
        k=i['document'],i['page']
        if k not in pages:
            row=src.execute('SELECT objects,width FROM page WHERE document=? AND number=?',k).fetchone()
            ch=json.loads(zlib.decompress(row['objects']))['chars']
            pages[k]={c['seq'] for c in ch if c['text'].strip() and
                     (c['bbox'][2]<27 or c['bbox'][0]>row['width']-27)}
        if i['id'] not in membership:
            b=src.execute('SELECT members FROM block WHERE id=?',(i['source_key'],)).fetchone()[0]
            membership[i['id']]=bool(pages[k].intersection(json.loads(zlib.decompress(b))))
        return membership[i['id']]
    row_locations={r['id']:(r['table_id'],r['row_index']) for r in src.execute('SELECT id,table_id,row_index FROM web_application')}
    owners={(r['table_id'],r['row_index'],r['owner_cell_id']) for r in src.execute(
        'SELECT table_id,row_index,owner_cell_id FROM table_slot_verification WHERE owner_cell_id IS NOT NULL')}
    rows=out.execute("""SELECT c.*,f.item,f.literal AS field_literal,f.method,i.literal AS cell_literal,i.source_key AS physical_cell
                       FROM full_condition_open c LEFT JOIN full_application_field f USING(application,field)
                       LEFT JOIN inventory_item i ON i.id=f.item""").fetchall()
    for r in rows:
        doc,code=r['row_document'],r['code']
        defs=json.loads(r['definition'])
        table,row_index=row_locations[r['application']]
        has_physical_slot=(table,row_index,r['physical_cell']) in owners
        direct=r['method'] in ('direct_cell','verified_geometric_span') and r['item'] is not None and has_physical_slot
        token=re.compile(r'(?<![A-Za-z0-9])'+re.escape(code)+r'(?![A-Za-z0-9])')
        row_ok=direct and token.search(r['field_literal'] or '') and token.search(r['cell_literal'] or '')
        ids=[]
        ok=False
        method='complete_same_pdf_native_paragraph_and_direct_row_cell'
        if r['method']=='verified_geometric_span':
            method='complete_same_pdf_native_paragraph_and_verified_shared_cell_owner'
        if not row_ok:
            why='The reference is retained, but the code has not been proven in one direct application cell.'
        elif len(defs)!=1 or defs[0].get('document')!=doc:
            why='A single same-document definition has not been established.'
        else:
            e=defs[0]
            target=norm(e['literal'])
            part=e.get('continuation')
            locations=[(e['page'],e['lines'])]
            if part:
                locations.append((part['page'],part['lines']))
                method='matched_two_page_continuation_and_direct_row_cell'
            sequence=[native.get((doc,p,n)) for p,lines in locations for n in lines]
            ids=[i['id'] for i in sequence if i]
            cross=external.get((doc,e['page'],code))
            exact_cont=part and cross and cross['next_page']==part['page'] and (
                json.loads(cross['lines_first'])==e['lines'] and json.loads(cross['lines_next'])==part['lines']) and norm(cross['literal'])==target
            if not sequence or any(i is None for i in sequence) or norm(' '.join(i['literal'] for i in sequence))!=target:
                why='The cited native lines do not reproduce the complete candidate literally.'
            elif len(conflicts[doc,code])!=1:
                why='More than one text for the code occurs in this document. Row or subsection scope requires further proof.'
            elif part and not exact_cont:
                why='The transition across the page break does not match the recorded continuation evidence.'
            elif not re.match('^'+re.escape(code)+r'(?:[.)]|\s)\s*\D',target):
                why='The printed condition code does not start the extracted passage.'
            elif re.search(r'(?:^|\s)(?=[A-Z0-9]{0,2}\d)[A-Z0-9]{3}\)\s+(?=[A-ZÄÖÜ])',target[4:]):
                why='The candidate contains a second printed code. The boundary between the two definitions needs review.'
            elif any(has_margin(i) for i in sequence) or re.search(r'Benannt unter der Registriernummer|von der Benennungsstelle des Kraftfahrt',target):
                why='The candidate includes a margin mark or report footer. Preserve it as observed until the paragraph can be separated.'
            elif not target.endswith(('.','!','?')):
                why='The cited text does not end as a complete clause. A continuation, table, or later line may change its scope.'
            else:
                ok=True
                why='The printed code is present in the application cell. The complete, uniquely matched same-document text is reproduced verbatim by the cited native lines.'
        out.execute('INSERT OR REPLACE INTO full_condition_check VALUES(?,?,?,?,?,?,?,?)',
                    (r['application'],r['field'],code,method,'confirmed' if ok else 'open',why,r['item'],j(ids)))
        out.execute('UPDATE full_application_condition SET state=?,reason=? WHERE application=? AND field=? AND code=?',
                    ('verified_physical_row_and_literal' if ok else r['state'],why,r['application'],r['field'],code))


def logos(out):
    for i in out.execute("""SELECT i.id,i.literal,g.representative FROM inventory_item i JOIN inventory_visual_group g ON g.item=i.id
                             WHERE i.status='visual_brand_read'""").fetchall():
        literal=LOGOS.get(i['representative'],i['literal'])
        why='All representative images were inspected visually. Repeated instances have the same rendered pixels. The text is issuer or manufacturer artwork.'
        out.execute('INSERT OR IGNORE INTO full_logo_literal VALUES(?,?,?,?,?)',(i['id'],i['representative'],literal,'branding_only',why))


def main():
    with closing(catalog.connect()) as src, closing(sqlite3.connect(DB)) as out:
        out.row_factory=sqlite3.Row
        out.execute('PRAGMA foreign_keys=ON')
        out.executescript(SCHEMA)
        with out:
            review(src,out)
            logos(out)
            assert not out.execute('PRAGMA foreign_key_check').fetchall()
            assert out.execute('PRAGMA integrity_check').fetchone()[0]=='ok'
        report=json.loads(REPORT.read_text(encoding='utf-8'))
        report['application_conditions']=dict(out.execute('SELECT state,count(*) FROM full_application_condition GROUP BY state'))
        report['new_clause_checks']=dict(out.execute('SELECT result,count(*) FROM full_condition_check GROUP BY result'))
        report['unresolved_clause_reasons']=dict(out.execute("SELECT reason,count(*) FROM full_condition_check WHERE result='open' GROUP BY reason"))
        report['logo_literals']=out.execute('SELECT count(*) FROM full_logo_literal').fetchone()[0]
        REPORT.write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
        print(j(report))


if __name__=='__main__':
    main()


