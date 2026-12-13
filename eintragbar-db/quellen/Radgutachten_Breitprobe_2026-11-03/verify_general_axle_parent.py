"""Attach parent-report evidence and exact AWD conditions to the axle review."""
from contextlib import closing
import json
from pathlib import Path
import re
import sqlite3

from verify_general_axle_scope import BASE,REPORT,anchor,j,source

PARENTS={'67884100.pdf','64396100.pdf','68764100.pdf','66364100.pdf','66365100.pdf'}
MIXED=re.compile(r'^\s*(573\)|V00)\s+')


def parent_reports(db):
    main={}
    for doc,path in db.execute('SELECT document,path FROM sample_file'):
        if Path(path).name not in PARENTS:
            continue
        rows=list(db.execute("""SELECT * FROM block WHERE document=? AND kind NOT LIKE 'ocr_%'
            ORDER BY page,seq""",(doc,)))
        ids=[r for r in rows if r['page']==1 and REPORT.fullmatch(r['raw'].strip())]
        if len(ids)!=1:
            continue
        report=ids[0]['raw'].strip()
        evidence=[]
        for i,r in enumerate(rows):
            if 'I.4. Verwendungsbereich' in r['raw']:
                group=[r]
                for follow in rows[i+1:i+7]:
                    text=follow['raw'].strip()
                    if follow['page']!=r['page'] or re.match(r'^(?:I{1,3}\.|\d+\.)',text) or not text and len(group)>1:
                        break
                    if text:
                        group.append(follow)
                if len(group)>1:
                    evidence.append(source(db,group,'main_application_scope_section'))
            if 'Die Kombination unterschiedlicher Radausführungen dieses Radtyps' in r['raw']:
                group=rows[i:i+3]
                if all(a['page']==r['page'] for a in group) and 'Auflagen in den Verwendungsbereichen' in group[1]['raw']:
                    evidence.append(source(db,group,'main_combination_subject_to_vehicle_annex'))
        main[report]=(doc,ids[0],evidence)
    for r in db.execute("SELECT * FROM axle_related_document WHERE relation='vehicle_document'").fetchall():
        identity=json.loads(r['source_identity'])
        if not identity:
            continue
        match=REPORT.search(identity[0]['literal'])
        if not match or match[0] not in main:
            continue
        doc,report_line,sids=main[match[0]]
        db.execute('INSERT INTO axle_related_document VALUES(?,?,?,?,?)',
            (r['application_document'],doc,'main_report_exact_number_and_revision',r['source_identity'],j([anchor(report_line)])))
        for sid in sids:
            db.execute('INSERT INTO axle_document_source VALUES(?,?,?)',(r['application_document'],sid,'parent_report_scope_context'))
            for key in db.execute('SELECT table_id,row_index FROM axle_review_result WHERE document=?',(r['application_document'],)):
                db.execute('INSERT OR IGNORE INTO axle_row_source VALUES(?,?,?,?)',(*key,sid,'parent_report_scope_context'))


def mixed(db):
    clauses={}
    for doc, in db.execute('SELECT DISTINCT document FROM axle_review_result'):
        rows=list(db.execute("""SELECT * FROM block WHERE document=? AND kind NOT LIKE 'ocr_%'
          ORDER BY page,seq""",(doc,)))
        for i,row in enumerate(rows):
            match=MIXED.match(row['raw'])
            if not match:
                continue
            code=match[1].rstrip(')')
            n=5 if code=='573' else 2
            group=rows[i:i+n]
            if len(group)!=n or any(r['page']!=row['page'] for r in group):
                continue
            text=' '.join(r['raw'] for r in group)
            if code=='573' and not all(s in text for s in ['unterschiedlicher Reifengrößen','Allradantrieb nur zulässig',
                                                           'Abrollumfänge gleich','Bestätigung des Reifenherstellers']):
                continue
            if code=='V00' and not all(s in text for s in ['Unterschiedliche Reifengrößen','nicht zulässig','mit Allradantrieb']):
                continue
            k=doc,code
            clauses.setdefault(k,[]).append(source(db,group,'awd_equal_rolling_circumference' if code=='573' else 'awd_mixed_sizes_prohibited',code=code))
    affected={}
    for r in db.execute("""SELECT a.table_id,a.row_index,a.document,c.code FROM axle_review_result a
         JOIN application_condition_review c USING(table_id,row_index) WHERE c.code IN ('573','V00')""").fetchall():
        sids=clauses.get((r['document'],r['code']),[])
        if len(sids)!=1:
            continue
        key=r['table_id'],r['row_index']
        db.execute('INSERT OR IGNORE INTO axle_row_source VALUES(?,?,?,?)',(*key,sids[0],'row_bound_awd_mixed_size_rule'))
        affected.setdefault(key,set()).add(r['code'])
    for key,codes in affected.items():
        txt=[]
        if '573' in codes:
            txt.append('Bei Allrad und unterschiedlichen Größen verlangt 573 gleiche Abrollumfänge und eine Herstellerbestätigung.')
        if 'V00' in codes:
            txt.append('V00 untersagt unterschiedliche Vorder-/Hinterachsgrößen bei Allrad.')
        db.execute("""UPDATE axle_review_result SET workshop_note=workshop_note||' '||?,
          result=CASE WHEN result='axis_unspecified_after_general_and_annex_review'
               THEN 'axis_unspecified_mixed_size_restriction_retained' ELSE result END
          WHERE table_id=? AND row_index=?""",(' '.join(txt),*key))


def main():
    with closing(sqlite3.connect(BASE/'wheel-sample-axle-reviewed.sqlite')) as db:
        db.row_factory=sqlite3.Row
        db.execute('PRAGMA foreign_keys=ON')
        with db:
            parent_reports(db)
            mixed(db)
        assert db.execute('PRAGMA integrity_check').fetchone()[0]=='ok'
        assert not db.execute('PRAGMA foreign_key_check').fetchall()
        assert db.execute("""SELECT count(*) FROM axle_review_result r JOIN json_each(r.lines) j
           WHERE NOT EXISTS(SELECT 1 FROM block b WHERE b.document=r.document AND b.page=r.page AND b.seq=j.value)""").fetchone()[0]==0
        assert db.execute("""SELECT count(*) FROM axle_review_source s JOIN json_each(s.lines) j
           WHERE NOT EXISTS(SELECT 1 FROM block b WHERE b.document=s.document AND b.page=s.page AND b.seq=j.value)""").fetchone()[0]==0
        assert db.execute("""SELECT count(*) FROM axle_row_source x JOIN axle_review_result r USING(table_id,row_index)
          JOIN axle_review_source s ON s.id=x.source_id
          WHERE NOT EXISTS(SELECT 1 FROM axle_related_document d
             WHERE d.application_document=r.document AND d.reviewed_document=s.document)""").fetchone()[0]==0
        assert db.execute("SELECT count(*) FROM axle_review_result WHERE mounting_axle IS NULL AND trim(workshop_note)<>''").fetchone()[0]==1514
        p=BASE/'axle-review-coverage.json'
        report=json.loads(p.read_text(encoding='utf-8'))
        report['states']=dict(db.execute('SELECT result,count(*) FROM axle_review_result GROUP BY result'))
        for t in ['axle_related_document','axle_review_source','axle_row_source']:
            report[t]=db.execute(f'SELECT count(*) FROM {t}').fetchone()[0]
        report['main_documents']=db.execute("SELECT count(DISTINCT reviewed_document) FROM axle_related_document WHERE relation='main_report_exact_number_and_revision'").fetchone()[0]
        report['rows_with_awd_condition']=db.execute("SELECT count(*) FROM (SELECT DISTINCT table_id,row_index FROM axle_row_source WHERE relation='row_bound_awd_mixed_size_rule')").fetchone()[0]
        report['rows_with_conditional_brake_exclusion']=db.execute("SELECT count(*) FROM (SELECT DISTINCT table_id,row_index FROM axle_row_source WHERE relation='brake_dependent_axle_exclusion')").fetchone()[0]
        report['workshop_notes']=1514
        report['verified_source_links']=True
        p.write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
        print(j(report))


if __name__=='__main__':
    main()

