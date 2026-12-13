from contextlib import closing
import json,re,sqlite3
from pathlib import Path

out=Path(__file__).resolve().parent
with closing(sqlite3.connect(out/'wheel-sample-scoped.sqlite')) as db:
    db.row_factory=sqlite3.Row
    db.execute('PRAGMA foreign_keys=ON')
    with db:
        remaining=db.execute("SELECT * FROM scoped_reference_decision WHERE state='definition_not_located_in_available_source'").fetchall()
        assert len(remaining)==12
        for r in remaining:
            if r['code'] in ('S60','V60'):
                match=re.search(r'\b'+r['code']+r' Cross Country;',r['literal'])
                assert match
                state='explicit_vehicle_text_qualifier'
                value={'literal':match[0]}
            else:
                assert r['code']=='974' and re.search(r'nur bis 974 kg zul\.\s+Achslast',r['literal'])
                state='typed_axle_load_ceiling_axle_unspecified'
                value={'value':974,'unit':'kg','axle':None}
            db.execute("""UPDATE scoped_reference_decision SET state=?,qualifier_value=?
                WHERE table_id=? AND row_index=? AND field=? AND code=?""",
                (state,json.dumps(value,ensure_ascii=False),r['table_id'],r['row_index'],r['field'],r['code']))
        db.execute("""CREATE VIEW scoped_workshop_axis_note AS
            SELECT table_id,row_index,document,page,source_lines,bbox,literal,conditional_evidence,state,
            CASE state
              WHEN 'no_explicit_mounting_axis_in_row_or_bound_pair'
              THEN 'Für diesen Eintrag ist keine Montageachse ausdrücklich genannt. Achszuordnung am Original und Fahrzeug prüfen.'
              WHEN 'axis_only_inside_cited_conditional_combination'
              THEN 'Die genannte Achse gilt im Rahmen der zitierten Reifenkombination. Bedingungen und beide Größen prüfen.'
              WHEN 'both_axes_heading_per_size_conditions_preserved'
              THEN 'Tabellenüberschrift nennt Vorder- und Hinterachse. Bedingungen der einzelnen Reifengröße beachten.'
              ELSE 'Ausdrückliche Achsangabe in der Tabelle oder in der zugeordneten Auflage beachten.'
            END AS workshop_note
            FROM scoped_row_axis""")
    assert not db.execute('PRAGMA foreign_key_check').fetchall()
    assert db.execute('PRAGMA integrity_check').fetchone()[0]=='ok'
    p=out/'scope-coverage.json'
    report=json.loads(p.read_text(encoding='utf-8'))
    report['scoped_reference_decision']=dict(db.execute('SELECT state,count(*) FROM scoped_reference_decision GROUP BY state'))
    assert sum(report['scoped_reference_decision'].values())==2079
    report['reviewed_original_unlocated_references']=2079
    report['workshop_axis_note_rows']=db.execute('SELECT count(*) FROM scoped_workshop_axis_note').fetchone()[0]
    p.write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps(report,ensure_ascii=False))
