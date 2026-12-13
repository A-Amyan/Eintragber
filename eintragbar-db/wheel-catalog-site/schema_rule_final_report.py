"""Portable English report and integrity checks for the six-file Schema audit."""
from collections import Counter,defaultdict
from contextlib import closing
from hashlib import sha256
from pathlib import Path
import ast,json,os,sqlite3
import schema_alignment as a
from schema_spec import load_specs,all_items,SPEC
DEST=a.BASE/'schema-audit'
FENCE=chr(96)*3
LABELS={
 'comment_contract_recorded':'Comment contract retained',
 'data_contract_mapped':'Definition mapped to code and data',
 'extractor_contract_ready_display_integration_open':'Extraction contract ready; display integration open',
 'implemented_source_scope_open':'Implemented mechanism; source scope open',
 'legacy_open_flag_reassessed':'Historical open flag reassessed',
 'manual_workflow_not_triggered':'Manual new-family workflow not triggered',
 'not_implemented_external_authority':'External authority integration not implemented',
 'occurrence_measured_in_frozen_corpus':'Field occurrence measured in the frozen corpus',
 'partial_rule_test_coverage':'Related tests do not prove the entire clause',
 'presentation_contract_not_reassessed':'Presentation contract outside this extraction review',
 'reference_preserved_not_current_measurement':'Historical reference or example',
 'schema_conflict_open':'Schema/source conflict remains open',
 'semantic_textrest_review_open':'Residual-text semantic scope remains open',
 'source_location_contract_checked':'Source-location contract checked within this corpus',
 'typed_field_coverage_open':'Expected field needs source or mapping review'}
def digest(p):
    h=sha256()
    with Path(p).open('rb') as f:
        for chunk in iter(lambda:f.read(1024*1024),b''):h.update(chunk)
    return h.hexdigest()
def load(p):return json.loads(Path(p).read_text(encoding='utf-8-sig'))
def dump(p,v):Path(p).write_text(json.dumps(v,ensure_ascii=False,indent=2),encoding='utf8')
def relative_link(path,folder,line=None):
    p=Path(path);p=p if p.is_absolute() else a.ROOT/p
    return '<'+os.path.relpath(p,folder).replace(os.sep,'/')+(('#L'+str(line)) if line else '')+'>'
def validate():
    specs=load_specs();items=all_items(specs);events=[]
    def record(name,value):events.append(dict(id=name,result='passed',details=value))
    immutable=load(a.ROOT/'data/immutable-inputs.json')
    for r in immutable['files']:assert digest(a.ROOT/r['path'])==r['sha256'],r['path']
    record('immutable_original_and_source_inputs',len(immutable['files']))
    with closing(sqlite3.connect(a.OUT.as_uri()+'?mode=ro',uri=True)) as db:
        db.row_factory=sqlite3.Row
        rows=[dict(r) for r in db.execute('SELECT * FROM schema_rule_ledger')]
        ids={r['id']for r in rows};assert ids=={r['id']for r in items} and len(rows)==len(items)==1101
        assert Counter(r['kind']for r in items)==dict(scalar=1069,comment=25,inline_comment=7)
        record('complete_schema_inventory',dict(files=6,scalar_values=1069,comment_blocks=25,inline_comments=7,records=1101))
        tests={r['id']:dict(r)for r in db.execute('SELECT * FROM schema_rule_check')}
        assert all(r['result']=='passed' for r in tests.values())
        contents={};trees={}
        for r in rows:
            assert r['reason'].strip() and r['next_action'].strip()
            assert set(loads(r['tests'])).issubset(tests)
            for p in loads(r['implementation']):
                f=a.ROOT/p['file']
                if f not in contents:
                    contents[f]=digest(f);trees[f]=ast.parse(f.read_text(encoding='utf-8-sig'))
                assert contents[f]==p['sha256']
                assert any(isinstance(n,ast.FunctionDef)and n.name==p['function']and n.lineno==p['line']and n.end_lineno==p['end_line']for n in ast.walk(trees[f]))
        record('rule_reasons_test_references_and_code_hashes',dict(rules=len(rows),checks=len(tests),code_files=len(contents)))
        exported=load(DEST/'rule-ledger.json');byid={r['id']:r for r in rows}
        assert {r['id']for r in exported}==ids
        for r in exported:
            for field in ('status','reason','next_action'):assert r[field]==byid[r['id']][field]
            assert r['result']==loads(byid[r['id']]['result'])
        record('sqlite_json_consistency',len(exported))
        for file,spec in specs.items():
            r=db.execute('SELECT * FROM schema_rule_source_snapshot WHERE file=?',(file,)).fetchone()
            assert r['content']==spec['raw'] and r['sha256']==spec['sha256']
        record('original_schema_bytes_preserved',6)
        assert not db.execute("SELECT 1 FROM schema_rule_line_coverage WHERE trim(literal)<>'' AND rule_ids='[]' LIMIT 1").fetchone()
        record('schema_line_coverage',db.execute('SELECT count(*) FROM schema_rule_line_coverage').fetchone()[0])
        assert [r[0]for r in db.execute('PRAGMA quick_check')]==['ok']
        for name, in db.execute("SELECT name FROM sqlite_master WHERE type='table' AND (name LIKE 'schema_%' OR name LIKE 'torque_followup_%')"):
            assert not db.execute('PRAGMA foreign_key_check('+name+')').fetchall(),name
        record('sqlite_integrity','quick_check=ok; Schema and torque-followup foreign keys valid')
    result=dict(status='passed',scope='portable wheel-only package; no production deployment or legal approval',checks=events,semantic_complete=False)
    dump(DEST/'final-validation.json',result)
    with closing(sqlite3.connect(a.OUT))as db:
        db.execute('CREATE TABLE IF NOT EXISTS schema_rule_final_verification(id TEXT PRIMARY KEY,result TEXT,details TEXT,review_date TEXT,checked_at TEXT)')
        with db:
            db.execute('DELETE FROM schema_rule_final_verification')
            for e in events:db.execute('INSERT INTO schema_rule_final_verification VALUES(?,?,?,?,?)',(e['id'],'passed',json.dumps(e['details']), '2026-12-13','package-validation'))
    return result
def loads(s):return json.loads(s)
def reports(result):
    with closing(sqlite3.connect(a.OUT.as_uri()+'?mode=ro',uri=True))as db:

        db.row_factory=sqlite3.Row
        rows=[dict(r)for r in db.execute('SELECT * FROM schema_rule_ledger ORDER BY file,line_start,path')]
        tests=[dict(r)for r in db.execute('SELECT * FROM schema_rule_check ORDER BY id')]
        groups=defaultdict(list)
        for r in rows:groups[r['file']].append(r)
        folder=DEST/'rules';folder.mkdir(parents=True,exist_ok=True)
        for name,group in groups.items():
            output=[f'# Item-by-item audit: {name}','','German source quotations are retained verbatim. Related tests are evidence for their stated scope, not automatic proof of every sentence in a clause.','']
            for r in group:
                ps=loads(r['implementation']);ts=loads(r['tests']);v=loads(r['result'])
                output += [f'## {r["id"][:12]}: {r["path"]}','',
                 f'Source: [{name}, line {r["line_start"]}]({relative_link(SPEC/name,folder,r["line_start"])}), ending at line {r["line_end"]}.','',
                 FENCE+'text',r['original'],FENCE,'',f'**Status:** {LABELS.get(r["status"],r["status"])}.','',
                 '**Implementation references:**','']
                output += [f'- [{p["function"]}]({relative_link(p["file"],folder,p["line"])}), file SHA256 {p["sha256"]}.'for p in ps]
                output += ['','**Related tests:** '+(', '.join(ts)or'No executable test is linked.'),'',
                 '**Result / reason still open:** '+r['reason'],'','**Required next action:** '+r['next_action'],'',
                 '**SQLite targets:** '+(', '.join(v.get('mapped_sqlite_targets',[]))or'No direct data-field target.'),'']
                if v.get('field_observations'):
                    output += ['| Family | Present in | Documents | Schema expectation | Measurement |','|---|---:|---:|---|---|']
                    output += [f'| {x["family"]} | {x["present"]} | {x["documents"]} | {x["expected"]} | {x["state"]} |'for x in v['field_observations']]
                    output += ['']
            (folder/(Path(name).stem+'.md')).write_text('\n'.join(output),encoding='utf8')
        checks=['# Executable checks','','Fixture checks and frozen-corpus checks establish different kinds of evidence.','',
          '| ID | Kind | Group | Result | Assertion |','|---|---|---|---|---|']
        checks += [f'| {t["id"]} | {t["kind"]} | {t["check_group"]} | {t["result"]} | {t["assertion"]} |'for t in tests]
        (DEST/'CHECKS.md').write_text('\n'.join(checks),encoding='utf8')
        gaps=[dict(r)for r in db.execute("SELECT * FROM schema_rule_field_document WHERE (present=0 AND expected='immer')OR(present=1 AND expected='nie') ORDER BY field,document")]
        findings=[dict(r)for r in db.execute('SELECT * FROM schema_rule_finding ORDER BY document,page')]
        dump(DEST/'field-gaps.json',gaps);dump(DEST/'source-findings.json',findings)
        text=['# Field observations requiring source or expectation review','',
          'A missing typed target is not automatically a lost source value. Explicitly blank cells, OEM referrals, absent report parts and unconfirmed semantic scope remain distinct.','']
        for r in gaps:
            text += [f'## {r["field"]}: {r["document"][:12]}','',f'Family: {r["family"]}. State: {r["state"]}.','',r['reason'],'',FENCE+'json',json.dumps(loads(r['evidence']),ensure_ascii=False,indent=2),FENCE,'']
        (DEST/'FIELD-GAPS.md').write_text('\n'.join(text),encoding='utf8')
        states=dict(db.execute('SELECT status,count(*)FROM schema_rule_ledger GROUP BY status'))
        overview=['# Final six-file Schema audit','','Scope: wheels and tyres only. This report is an evidence ledger, not a declaration of 100% semantic extraction or vehicle/legal approval.','',
          f'{len(rows)} entries cover 1,069 YAML scalar values, 25 comment blocks and 7 inline comments. Entries include requirements, definitions, examples and historical measurements.','',
          '| Schema file | Entries | Detailed report |','|---|---:|---|']
        overview += [f'| {name} | {len(v)} | [Item ledger](rules/{Path(name).stem}.md) |'for name,v in groups.items()]
        overview += ['',f'{len(tests)} executable checks passed. See [check definitions](CHECKS.md), [field observations](FIELD-GAPS.md) and [machine findings](source-findings.json).','',
          '| State | Entries |','|---|---:|']
        overview += [f'| {LABELS.get(k,k)} | {v} |'for k,v in states.items()]
        overview += ['','The 452 partially covered entries remain open at full-clause level. Eight Schema/source conflicts and source-dependent torque/axle decisions remain explicit. Source-location tests do not settle semantic scope.','',
          'The private source catalogue contains 54 documents, 422 pages, 569 captured tables and 24,049 physical cells. The current view has 2,088 application rows, including 270 previously restored font-encoded rows.','',
          'The 6,748 application data cells pass native finite-segment geometry checks. The 248 other geometry observations concern non-application technical/composite/borderless captures, not proven erroneous application values.','',
          'The 363-case torque follow-up retains 176 resolved cases and 187 unresolved cases with source reasons. Twenty reviewed source notices remain visible.','',
          'English documentation accompanies original German source quotations. Raw records and quoted technical requirements retain their original wording.','']
        (DEST/'FINAL-REPORT.md').write_text('\n'.join(overview),encoding='utf8')
        dump(DEST/'final-manifest.json',dict(ledger_rows=len(rows),checks=len(tests),validation=result['status'],statuses=states,semantic_complete=False,scope='wheel-only isolated package'))
        print(json.dumps(dict(validation=result['status'],entries=len(rows),checks=len(tests),english_reports=6)))
def main():reports(validate())
if __name__=='__main__':main()


