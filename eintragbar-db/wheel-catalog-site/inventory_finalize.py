"""Make the inventory review queue actionable and verify its source anchors."""
from collections import Counter
from contextlib import closing
import json
import sqlite3

import catalog
from inventory_information import OUT, REPORT, filehash, j


def main():
    with closing(catalog.connect()) as src,closing(sqlite3.connect(OUT)) as out:
        src.row_factory=out.row_factory=sqlite3.Row
        out.execute('PRAGMA foreign_keys=ON')
        with out:
            out.execute("""CREATE TABLE inventory_page_numeric_review(document TEXT,page INTEGER,direction TEXT,
                literal TEXT,occurrences INTEGER,reason TEXT,PRIMARY KEY(document,page,direction,literal),
                FOREIGN KEY(document,page) REFERENCES inventory_page)""")
            out.execute("""CREATE TABLE inventory_application_issue(application TEXT REFERENCES inventory_workshop,
                field TEXT,state TEXT,reason TEXT,source_candidates TEXT,PRIMARY KEY(application,field))""")
            out.execute("""CREATE TABLE inventory_table(document TEXT,page INTEGER,table_id TEXT PRIMARY KEY,
                bbox TEXT,slots INTEGER,physical_cells INTEGER,heading_cells TEXT,
                FOREIGN KEY(document,page) REFERENCES inventory_page)""")
            for r in out.execute('SELECT document,page,pdfium_numeric_delta FROM inventory_page'):
                for direction,counts in json.loads(r['pdfium_numeric_delta']).items():
                    out.executemany('INSERT INTO inventory_page_numeric_review VALUES(?,?,?,?,?,?)',
                        [(r['document'],r['page'],direction,value,n,
                          'Numeric token count differs between native layout and independent PDFium text. Compare page and glyph positions before treating it as a missing or incorrect value.')
                         for value,n in counts.items()])
            for t in src.execute('SELECT id,document,page,bbox FROM category_table'):
                slots=list(src.execute("""SELECT s.row_index,s.col_index,s.owner_cell_id,c.raw,c.lines
                       FROM table_slot_verification s LEFT JOIN table_cell_verification c ON c.cell_id=s.owner_cell_id
                       WHERE s.table_id=? ORDER BY s.row_index,s.col_index""",(t['id'],)))
                headings=[dict(column=s['col_index'],literal=s['raw'],source_cell=s['owner_cell_id'],
                               lines=json.loads(s['lines']) if s['lines'] else [])
                          for s in slots if s['row_index']==0]
                out.execute('INSERT INTO inventory_table VALUES(?,?,?,?,?,?,?)',
                    (t['document'],t['page'],t['id'],t['bbox'],len(slots),
                     len({s['owner_cell_id'] for s in slots if s['owner_cell_id']}),j(headings)))
            for r in out.execute("SELECT * FROM inventory_workshop"):
                a=src.execute('SELECT table_id,row_index FROM web_application WHERE id=?',(r['application'],)).fetchone()
                if r['torque_status']=='torque_scope_open':
                    exact=list(src.execute("""SELECT document,page,source_lines AS lines,torque_nm,literal,state
                         FROM web_torque_review WHERE table_id=? AND row_index=?""",tuple(a)))
                    other=[] if exact else list(src.execute("""SELECT DISTINCT document,page,line,raw
                         FROM fact_source WHERE document=? AND kind='torque'""",(r['document'],)))
                    reason=('Candidate torque is linked to this type, but differing values or additional scope conditions remain.'
                            if exact else 'No unique torque-to-row binding in the available source. Document-level hits are only candidates.')
                    out.execute('INSERT INTO inventory_application_issue VALUES(?,?,?,?,?)',
                                (r['application'],'mounting_torque','scope_open',reason,j([dict(x) for x in exact or other])))
                if r['axis_status']=='no_explicit_mounting_axis_in_row_or_bound_pair':
                    rules=[dict(x) for x in src.execute("""SELECT s.document,s.page,s.lines,s.bboxes,s.literal,s.kind FROM axle_row_source a
                       JOIN axle_review_source s ON s.id=a.source_id WHERE a.table_id=? AND a.row_index=?""",tuple(a))]
                    out.execute('INSERT INTO inventory_application_issue VALUES(?,?,?,?,?)',
                                (r['application'],'mounting_axle','scope_open',r['workshop_note'],j(rules)))
            out.execute("""CREATE VIEW repeated_review_text AS
                SELECT kind,trim(literal) AS literal,count(*) AS occurrences,count(DISTINCT document) AS documents
                FROM inventory_item WHERE status='semantic_review_required' AND trim(literal)<>''
                GROUP BY kind,trim(literal)""")
        assert not out.execute('PRAGMA foreign_key_check').fetchall()
        assert out.execute('PRAGMA integrity_check').fetchone()[0]=='ok'
        assert out.execute('SELECT count(*) FROM inventory_table').fetchone()[0]==569
        assert out.execute('SELECT sum(slots) FROM inventory_table').fetchone()[0]==29692
        refs={(d,p,n) for d,p,n in src.execute('SELECT document,page,seq FROM block')}
        for r in out.execute("SELECT document,page,lines FROM inventory_item WHERE lines<>'[]'"):
            assert all((r['document'],r['page'],n) in refs for n in json.loads(r['lines']))
        assert out.execute("""SELECT count(*) FROM inventory_unit_observation o JOIN inventory_item i ON i.id=o.item
            WHERE substr(i.literal,o.start_offset+1,o.end_offset-o.start_offset)<>o.literal""").fetchone()[0]==0
        report=json.loads(REPORT.read_text(encoding='utf-8'))
        assert filehash(catalog.DB)==report['source_sha256']
        report['inventoried_tables']=569
        report['open_workshop_fields']=dict(out.execute('SELECT field,count(*) FROM inventory_application_issue GROUP BY field'))
        report['numeric_token_difference_records']=out.execute('SELECT count(*) FROM inventory_page_numeric_review').fetchone()[0]
        report['verified_source_line_anchors']=True
        REPORT.write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
        print(j(report['open_workshop_fields']),report['numeric_token_difference_records'])


if __name__=='__main__':
    main()

