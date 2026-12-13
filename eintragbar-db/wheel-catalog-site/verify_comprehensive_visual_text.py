"""Record seal readings and use verified clauses as exact native-line evidence."""
from collections import defaultdict
from contextlib import closing
import json
import sqlite3

from build_comprehensive_inventory import DB,REPORT
from reconcile_information import j
from verify_comprehensive_conditions import norm

SCHEMA="""
CREATE TABLE full_seal_signature_reading(
 item INTEGER PRIMARY KEY REFERENCES inventory_item,representative INTEGER REFERENCES inventory_item,
 literal TEXT,state TEXT NOT NULL,reason TEXT NOT NULL);
CREATE TABLE full_native_clause_link(
 item INTEGER PRIMARY KEY REFERENCES inventory_item,application TEXT,field TEXT,code TEXT,
 literal TEXT NOT NULL,reason TEXT NOT NULL,FOREIGN KEY(application,field,code)
 REFERENCES full_application_condition(application,field,code));
CREATE VIEW full_component_evidence AS
 SELECT b.*,coalesce(q.payload,s.literal,l.literal,n.literal,b.recorded_literal) AS verified_or_observed_value,
 CASE WHEN q.item IS NOT NULL THEN q.state WHEN s.item IS NOT NULL THEN s.state
 WHEN n.item IS NOT NULL THEN 'verified_native_condition_line' WHEN l.item IS NOT NULL THEN 'branding_visually_read'
 ELSE b.evidence_state END AS final_state,coalesce(q.reason,s.reason,n.reason,l.reason,b.reason) AS final_reason
 FROM full_source_inventory b LEFT JOIN full_qr_reading q ON q.item=b.id
 LEFT JOIN full_seal_signature_reading s ON s.item=b.id LEFT JOIN full_logo_literal l ON l.item=b.id
 LEFT JOIN full_native_clause_link n ON n.item=b.id;
"""

SEALS={
 3022:('Technischer Dienst | TÜVRheinland® | Typprüfstelle Fahrzeuge/Fahrzeugteile | M',True),
 7677:('Technischer Dienst | TÜVRheinland® | Typprüfstelle Fahrzeuge/Fahrzeugteile | M',True),
 7681:('Technischer Dienst | TÜVRheinland® | Typprüfstelle Fahrzeuge/Fahrzeugteile | M',True),
 57927:('Technischer Dienst | TÜVRheinland',True),
 68772:('TÜV AUSTRIA GMBH | TÜV AUSTRIA',False),
 120289:('TÜV AUSTRIA GMBH | TÜV AUSTRIA',False),
 166827:('IFM | TÜV NORD Mobilität | KBA-P00004-96 | DIN EN ISO/IEC 17025, 17020',False),
}


def write(out):
    for r in out.execute("SELECT item,representative,classification FROM graphic_open_details WHERE classification<>'qr'").fetchall():
        if r['classification']=='signature':
            literal=None
            state='handwriting_unresolved'
            why='Handwriting is visible. The strokes do not establish a reliable name or authenticate a signer.'
        else:
            literal,signature=SEALS[r['representative']]
            state='seal_read_handwriting_open' if signature else 'seal_literal_read'
            why='Seal wording transcribed from the rendered source crop. This records the printed text, not stamp authentication.'
            if signature:
                why+=' Handwriting remains unresolved.'
            if r['representative']==57927:
                why+=' Faint outer lettering is only partly legible.'
        out.execute('INSERT INTO full_seal_signature_reading VALUES(?,?,?,?,?)',
                    (r['item'],r['representative'],literal,state,why))

    pending={r['item']:r for r in out.execute("SELECT * FROM scope_review_open WHERE kind='native_line'")}
    proof=defaultdict(set)
    row_evidence={}
    for r in out.execute("""SELECT k.application,k.field,k.code,k.method,k.definition_items,c.definition
      FROM full_condition_check k JOIN full_application_condition c USING(application,field,code)
      WHERE k.result='confirmed'"""):
        key=tuple(r[:3])
        definitions=json.loads(r['definition'])
        if len(definitions)!=1:
            continue
        e=definitions[0]
        evidence=e.get('evidence',[])
        if evidence:
            scoped={x['item']:norm(x['literal']) for x in evidence}
        elif r['method']=='geometric_paragraph_boundary_and_physical_row':
            # The segment may cover only part of the source line.
            continue
        else:
            scoped={i:norm(pending[i]['source_literal']) for i in json.loads(r['definition_items']) if i in pending}
        for i,literal in scoped.items():
            if i in pending and literal and literal==norm(pending[i]['source_literal']):
                proof[i].add(r['code'])
                row_evidence.setdefault((i,r['code']),(key,literal))
    for i,codes in proof.items():
        if len(codes)!=1:
            continue
        code=next(iter(codes))
        key,literal=row_evidence[i,code]
        why='The whole native line is reproduced by one verified condition paragraph and its physical row reference.'
        out.execute('INSERT INTO full_native_clause_link VALUES(?,?,?,?,?,?)',(i,*key,literal,why))
        out.execute("UPDATE item_scope_review SET review_state='field_bound',scope='verified_document_local_condition',reason=?,reviewed_literal=?,structured=? WHERE item=?",
                    (why,literal,j({'condition_code':code,'reference':key}),i))
        out.execute("UPDATE inventory_item SET status='scope_field_bound',reason=? WHERE id=?",(why,i))


def main():
    with closing(sqlite3.connect(DB)) as out:
        out.row_factory=sqlite3.Row
        out.execute('PRAGMA foreign_keys=ON')
        out.executescript(SCHEMA)
        with out:
            write(out)
            assert not out.execute('PRAGMA foreign_key_check').fetchall()
            assert out.execute('PRAGMA integrity_check').fetchone()[0]=='ok'
        report=json.loads(REPORT.read_text(encoding='utf-8'))
        report['open_native_lines']=out.execute("SELECT count(*) FROM scope_review_open WHERE kind='native_line'").fetchone()[0]
        report['new_native_clause_line_links']=out.execute('SELECT count(*) FROM full_native_clause_link').fetchone()[0]
        report['seal_and_signature_status']=dict(out.execute('SELECT state,count(*) FROM full_seal_signature_reading GROUP BY state'))
        REPORT.write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
        print(j({k:report[k] for k in ('open_native_lines','new_native_clause_line_links','seal_and_signature_status')}))


if __name__=='__main__':
    main()

