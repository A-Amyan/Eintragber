"""Bind reference-table columns, explicit labels, and page furniture to source evidence."""
from collections import defaultdict
from contextlib import closing
import json
import re
import sqlite3

import catalog
from finish_information_audit import role
from reconcile_information import OUT, REPORT, j


META = [
    ('report_identifier',r'^Gutachten\s+(?P<value>[\d]+-[\w/-]+)'),
    ('report_page_number',r'^Seite\s*:\s*(?P<value>\d+\s*(?:von|/)\s*\d+)\s*$'),
    ('abe_identifier',r'^zur Erteilung (?:eines Nachtrags zur ABE|der ABE)\s+(?P<value>\d+)\s*$'),
    ('ttg_identifier',r'^zur Erteilung der TTG\s+(?P<value>\d+)\s*$'),
    ('issuing_body_registration',r'^Benannt unter der Registriernummer\s+(?P<value>KBA-P\s+\d{5}-\d{2})\s*$'),
    ('report_revision_date',r'\bStand:\s*(?P<value>\d{2}\.\d{2}\.\d{4})\s*$'),
    ('wheel_manufacturer',r'^Hersteller:\s*(?P<value>.+?)(?=\s+Stand:|$)'),
    ('wheel_type',r'\bRadtyp:\s*(?P<value>\S.*?)\s*$'),
]
EXACT_LABELS={
    'fahrzeugtyp','betriebserlaubnis','kw','reifen','auflagen','auflagen zu reifen','achse',
    'nacharbeit im bereich von [mm] bis [mm]','im bereich von [mm] bis [mm]','aufweiten um [mm]',
    'ausführung','ausführungsbezeichnung','zentrierring- werkstoff','radgröße','nabenbohrung',
}
SCHEMA="""
CREATE TABLE IF NOT EXISTS source_role_disposition(
 item INTEGER REFERENCES inventory_item,role TEXT,observed_literal TEXT NOT NULL,method TEXT NOT NULL,
 scope TEXT NOT NULL,reason TEXT NOT NULL,PRIMARY KEY(item,role));
CREATE TABLE IF NOT EXISTS reference_table_value(
 item INTEGER PRIMARY KEY REFERENCES inventory_item,
 header INTEGER NOT NULL REFERENCES inventory_item,table_id TEXT NOT NULL,
 row_index INTEGER NOT NULL,col_index INTEGER NOT NULL,role TEXT NOT NULL,
 literal TEXT NOT NULL,structured TEXT NOT NULL,scope TEXT NOT NULL);
"""


def reference_charts(src,out):
    labels={'v max':'vehicle_speed_kmh','v m.tol max':'speed_with_tolerance_kmh',
            'erf. gsy':'required_speed_symbol','alt. gsy':'alternative_speed_symbol'}
    for table in out.execute("SELECT * FROM inventory_table WHERE heading_cells LIKE '%GSY%'"):
        if not table['document'].startswith('7cc4b405d20e'):
            continue
        heads={h['column']:h for h in json.loads(table['heading_cells'])}
        if not any(' '.join(h['literal'].casefold().split())=='alt. gsy' for h in heads.values()):
            continue
        by_owner=defaultdict(list)
        for r,c,key in src.execute("""SELECT row_index,col_index,owner_cell_id FROM table_slot_verification
             WHERE table_id=? AND row_index>0 AND owner_cell_id IS NOT NULL""",(table['table_id'],)):
            by_owner[key].append((r,c))
        for key,slots in by_owner.items():
            if len(slots)!=1:
                continue
            r,c=slots[0]
            head=heads.get(c)
            if not head or head['source_cell']==key:
                continue
            h=' '.join(head['literal'].casefold().split())
            tag=labels.get(h)
            if h.isdecimal():
                tag='axle_load_limit_at_li'
            if not tag:
                continue
            i=out.execute("SELECT id,literal FROM inventory_item WHERE kind='table_cell' AND source_key=?",(key,)).fetchone()
            header=out.execute("SELECT id FROM inventory_item WHERE kind='table_cell' AND source_key=?",(head['source_cell'],)).fetchone()[0]
            literal=' '.join(i['literal'].split())
            if tag=='axle_load_limit_at_li':
                m=re.fullmatch(r'(\d+)\s*/\s*(\d*)',literal)
                if not m:
                    continue
                value={'load_index':int(h),'required_kg':int(m[1]),'alternative_kg':int(m[2]) if m[2] else None}
            elif tag.endswith('_kmh') and literal.isdecimal():
                value={'speed_kmh':int(literal)}
            elif tag.endswith('_symbol') and literal in ('P','Q','R','S','T','U','H','V','W','Y','ZR'):
                value={'symbol':literal}
            else:
                continue
            scope='report_reference_chart_only'
            out.execute('INSERT INTO reference_table_value VALUES(?,?,?,?,?,?,?,?,?)',
                        (i['id'],header,table['table_id'],r,c,tag,literal,j(value),scope))
            out.execute('INSERT OR IGNORE INTO field_binding VALUES(?,?,?,?,?,?)',
                        (i['id'],tag,i['literal'],header,'report_reference_chart_heading',scope))
            out.execute("""UPDATE inventory_item SET status='field_role_bound',reason=?
                           WHERE id=? AND status='semantic_review_required'""",
                        ('Physical chart cell has an explicit column heading. Required and alternative values are retained separately and the chart is not a vehicle-row assignment.',i['id']))


def roles(out):
    heading=set()
    for table in out.execute('SELECT heading_cells FROM inventory_table'):
        for h in json.loads(table[0]):
            if role(h['literal']):
                heading.add(h['source_cell'])
    for i in out.execute("""SELECT i.*,p.width,coalesce(f.decoded_literal,i.literal) AS reading
        FROM inventory_item i JOIN inventory_page p USING(document,page)
        LEFT JOIN font_decoding f ON f.item=i.id
        WHERE i.status='semantic_review_required' AND i.kind IN ('native_line','table_cell')""").fetchall():
        literal=(i['reading'] or '').strip()
        bindings=[]
        full=True
        if i['kind']=='table_cell':
            if (i['source_key'] in heading or ' '.join(literal.casefold().split()) in EXACT_LABELS):
                tag=role(literal)
                if tag:
                    bindings.append((tag,literal,'table_header_label','printed_field_label',
                                     'Literal is a printed heading or field label. Individual value rows use physical column evidence.'))
        else:
            if re.fullmatch(r'[_–—-]{5,}',literal):
                bindings.append(('rule',literal,'printed_rule','page_layout','The native line contains only printed rule marks.'))
            elif i['bbox']:
                x,_,u,_=json.loads(i['bbox'])
                if (u<27 or x>i['width']-27) and re.fullmatch(r'[\d§*.\- ]{1,60}',literal):
                    bindings.append(('margin_fragment',literal,'page_geometry_and_character_class','page_margin',
                                     'The bounding box lies wholly outside the body and the literal is a margin token. Fragments are retained separately.'))
            if not bindings:
                covered=[]
                for tag,pattern in META:
                    m=re.search(pattern,literal)
                    if m:
                        covered.append(m.span())
                        bindings.append((tag,m['value'],'explicit_printed_label','report_metadata',
                                         'Source label and literal identify report metadata. This is not vehicle applicability.'))
                if covered:
                    full=all(c.isspace() or any(a<=n<b for a,b in covered) for n,c in enumerate(literal))
        if not bindings:
            continue
        out.executemany('INSERT INTO source_role_disposition VALUES(?,?,?,?,?,?)',
                        ((i['id'],*binding) for binding in bindings))
        if full:
            out.execute('UPDATE inventory_item SET status=?,reason=? WHERE id=?',
                        ('literal_role_recorded',bindings[0][-1],i['id']))
        else:
            out.execute('UPDATE inventory_item SET reason=? WHERE id=?',
                        ('Explicit metadata values are bound. Other parts of this source line remain in the semantic review queue.',i['id']))


def main():
    with closing(catalog.connect()) as src,closing(sqlite3.connect(OUT)) as out:
        out.row_factory=sqlite3.Row
        out.execute('PRAGMA foreign_keys=ON')
        out.executescript(SCHEMA)
        with out:
            reference_charts(src,out)
            roles(out)
            assert not out.execute('PRAGMA foreign_key_check').fetchall()
            assert out.execute('PRAGMA integrity_check').fetchone()[0]=='ok'
        report=json.loads(REPORT.read_text(encoding='utf-8'))
        report['bound_cells']=out.execute('SELECT count(DISTINCT item) FROM field_binding').fetchone()[0]
        report['newly_bound_cells']=out.execute("SELECT count(*) FROM inventory_item WHERE kind='table_cell' AND status='field_role_bound'").fetchone()[0]
        report['reference_chart_cells']=out.execute('SELECT count(*) FROM reference_table_value').fetchone()[0]
        report['source_role_dispositions']=dict(out.execute('SELECT role,count(*) FROM source_role_disposition GROUP BY role'))
        report['open_by_kind']=dict(out.execute('SELECT kind,count(*) FROM review_queue GROUP BY kind'))
        REPORT.write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
        print(j(report))


if __name__=='__main__':
    main()

