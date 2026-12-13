"""Index unresolved codes against candidate sources from the exact same report revision."""
from collections import defaultdict
from contextlib import closing
import json
from pathlib import Path
import re
import sqlite3

BASE=Path(__file__).resolve().parent
REPORT=re.compile(r'^\s*Gutachten\s+(\d{3}-\d{4}-\d{2}-WIRD(?:/N\d+)?)\b',re.I)
AUTH=re.compile(r'\b(ABE|TTG)\s+(?:Nr\.\s*)?(\d{5,6})\b',re.I)
DATE=re.compile(r'\bStand:\s*(\d{2}\.\d{2}\.\d{4})\b',re.I)
START=re.compile(r'^\s*([A-Z0-9]{3})\)\s+([A-ZÄÖÜ][a-zäöüß]{2,})')


def main():
    with closing(sqlite3.connect(BASE/'wheel-sample-verified.sqlite')) as db:
        db.row_factory=sqlite3.Row
        db.execute('PRAGMA foreign_keys=ON')
        titles={}
        by_family=defaultdict(list)
        for doc, in db.execute('SELECT hash FROM document'):
            parts=list(db.execute("""SELECT seq,raw,bbox FROM block WHERE document=? AND page=1
                 AND kind NOT LIKE 'ocr_%' AND seq<=15 ORDER BY seq""",(doc,)))
            keys=[]
            anchors=[]
            for pat in [REPORT,AUTH,DATE]:
                matches=[(m.groups(),r) for r in parts if (m:=pat.search(r['raw']))]
                if len({m for m,_ in matches})!=1:
                    break
                keys.extend(matches[0][0])
                r=matches[0][1]
                anchors.append(dict(page=1,line=r['seq'],literal=r['raw'],bbox=json.loads(r['bbox'])))
            if len(keys)==4:
                key=tuple(keys)
                titles[doc]=(key,anchors)
                by_family[key].append(doc)
        sources=defaultdict(list)
        for row in db.execute("""SELECT document,page,seq,raw,bbox FROM block WHERE kind NOT LIKE 'ocr_%'
             AND raw GLOB '[A-Z0-9][A-Z0-9][A-Z0-9])*'"""):
            match=START.match(row['raw'])
            if match and row['document'] in titles:
                sources[row['document'],match[1]].append(dict(page=row['page'],line=row['seq'],
                    literal=row['raw'],bbox=json.loads(row['bbox'])))
        with db:
            db.execute("""CREATE TABLE sibling_condition_candidate(
                source_document TEXT,code TEXT,candidate_document TEXT,page INTEGER,line INTEGER,
                source_report_anchors TEXT,candidate_report_anchors TEXT,literal TEXT,bbox TEXT,state TEXT,
                PRIMARY KEY(source_document,code,candidate_document,page,line),
                FOREIGN KEY(source_document) REFERENCES document(hash),
                FOREIGN KEY(candidate_document,page) REFERENCES page(document,number))""")
            for doc,code in db.execute("""SELECT DISTINCT a.document,c.code FROM application_condition_review c
                JOIN application_decision a USING(table_id,row_index) WHERE c.state='definition_unlocated'"""):
                if doc not in titles:
                    continue
                key,anchors=titles[doc]
                for sibling in by_family[key]:
                    if sibling==doc:
                        continue
                    for row in sources[sibling,code]:
                        db.execute('INSERT INTO sibling_condition_candidate VALUES(?,?,?,?,?,?,?,?,?,?)',
                            (doc,code,sibling,row['page'],row['line'],json.dumps(anchors,ensure_ascii=False),
                             json.dumps(titles[sibling][1],ensure_ascii=False),row['literal'],json.dumps(row['bbox']),
                             'same_revision_candidate_no_scope_propagation'))
            db.execute("""CREATE VIEW unresolved_condition_source_status AS
              SELECT a.document,c.code,count(*) AS row_references,
              CASE WHEN EXISTS(SELECT 1 FROM sibling_condition_candidate s
                 WHERE s.source_document=a.document AND s.code=c.code)
                 THEN 'sibling_revision_candidate_check_scope' ELSE 'no_sibling_source_candidate_found' END AS state
              FROM application_condition_review c JOIN application_decision a USING(table_id,row_index)
              WHERE c.state='definition_unlocated' GROUP BY a.document,c.code""")
        assert not db.execute('PRAGMA foreign_key_check').fetchall()
        assert db.execute('PRAGMA integrity_check').fetchone()[0]=='ok'
        path=BASE/'verification-coverage.json'
        report=json.loads(path.read_text(encoding='utf-8'))
        report['unresolved_condition_source_status']={r[0]:dict(document_code_pairs=r[1],row_references=r[2]) for r in db.execute(
            'SELECT state,count(*),sum(row_references) FROM unresolved_condition_source_status GROUP BY state')}
        path.write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
        print(json.dumps(report['unresolved_condition_source_status']))


if __name__=='__main__':
    main()

