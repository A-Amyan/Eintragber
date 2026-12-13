"""Restore a visually verified Audi application and record KUB comparison evidence."""
from contextlib import closing
from hashlib import file_digest, sha256
import json
from pathlib import Path
import re
import sqlite3

from finalize_targeted_wheel_review import DB, REPORT

CATALOG = DB.with_name("wheel-catalog.sqlite")
DOC = "0c23de1a63a5a9320a6a07ea5cc19b9a5cf67b7f190a4c7dc09391bebbf17df0"
TABLE = "83c97c8d5c888a272e22b0266ea374726b47bdb2227108cb3a5df0e5fe46daff"
ROW = 4
APP = sha256(f"{TABLE}:{ROW}".encode()).hexdigest()
TIRE = "185/65HR15\nM+S"
FIELDS = {"vehicle_type": 58433, "type_approval": 58434, "power": 58435,
          "tire": 58436, "wheel_size": 58427, "wheel_variant": 58428, "row_conditions": 58429}
CONDITIONS = {
    "*": (59101, 59102, 59103),
    "1": (59107, 59110, 59112, 59115, 59118, 59121),
    "2": (59128,),
    "33": (59134, 59135, 59136),
}
AXLE_NOTE = "Montageachse im Gutachten für diese Reifengröße nicht ausdrücklich genannt. Am Fahrzeug und anhand der Herstellerunterlagen prüfen."
TORQUE_NOTE = "Serienmäßige Befestigungsteile und Zubehör laut Auflage 33 verwenden. Das Anzugsmoment nach Herstellervorgabe für das konkrete Fahrzeug ermitteln."
KUB_SOURCES = [
    ("366-0177-09-WIRD/N9", "47675", 23, "Abel", "2012-10-04",
     "https://www.rofatec.de/upload/Gutachten/KBA47675.pdf", 1487, 1483, 1486),
    ("366-0128-04-WIRD/N17", "45717", 6, "Abel", "2012-10-04",
     "https://doczz.net/doc/5934321/rad-gutachten-alcar-deutschland-gmbh", 1248, 1244, 1247),
    ("366-0240-20-WIRD", "53523", 20, "Fleischer", "2021-06-02",
     "https://www1.tyre24.com/public/technical_reports/14/TNreate_pdf.pdf", 1480, 1476, 1479),
    ("366-0041-20-WIRD/N4", "53357", 11, "Fleischer", "2023-03-02",
     "https://www.tunershop.de/media/gutachten/alcar/ALE0MH__385E.pdf", 2281, 2276, 2280),
]
KUB_REASON = ("KUB is printed beneath the Vienna place and date in the issuer block. Additional TÜV Austria "
              "reports show it with named experts Abel and Fleischer. These sources establish its placement and "
              "reuse. They do not state its expansion or internal function.")
SCHEMA = """
CREATE TABLE IF NOT EXISTS kub_external_evidence(
    report TEXT PRIMARY KEY, abe TEXT NOT NULL, printed_page INTEGER NOT NULL,
    named_expert TEXT NOT NULL, report_date TEXT NOT NULL, url TEXT NOT NULL,
    marker_line INTEGER NOT NULL, expert_line INTEGER NOT NULL, place_date_line INTEGER NOT NULL,
    line_numbering TEXT NOT NULL, literal TEXT NOT NULL, observation TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS kub_external_comparison(
    item INTEGER REFERENCES native_line_final_scope, report TEXT REFERENCES kub_external_evidence,
    PRIMARY KEY(item,report)
);
"""


def encode(obj):
    return json.dumps(obj, ensure_ascii=False)


def item(db, key):
    row = db.execute("SELECT * FROM inventory_item WHERE id=?", (key,)).fetchone()
    assert row and row["document"] == DOC and row["bbox"] and row["lines"] != "[]"
    return row


def definition(db, keys):
    rows = [item(db, key) for key in keys]
    assert all(row["page"] == 2 for row in rows)
    # Drop the independently reviewed margin glyphs for the exact clauses.
    return {"document": DOC, "page": 2, "lines": [json.loads(row["lines"])[0] for row in rows],
            "literal": " ".join(db.execute("SELECT literal FROM native_line_followup WHERE item=?",
                          (r["id"],)).fetchone()[0] if r["id"] in (59110,59112,59115,59121,59128)
                          else r["literal"].strip() for r in rows)}


def read_fields(db):
    result = {}
    for field, key in FIELDS.items():
        r = item(db, key)
        assert r["kind"] == "table_cell" and r["page"] == 1
        cell = db.execute("""SELECT v.cell_id,v.raw,v.lines,v.bbox FROM catalog.table_cell_verification v
           JOIN catalog.category_cell c ON c.id=v.cell_id WHERE c.table_id=? AND v.document=?
           AND v.page=? AND v.cell_id=?""", (TABLE, DOC, 1, r["source_key"])).fetchone()
        assert cell and cell["raw"] == r["literal"], (field, key)
        assert json.loads(cell["lines"]) == json.loads(r["lines"])
        assert json.loads(cell["bbox"]) == json.loads(r["bbox"])
        result[field] = (r, cell["cell_id"])
    tire = result["tire"][0]
    x,y,u,v = json.loads(tire["bbox"])
    for field,(r,_) in result.items():
        bx,by,bu,bv = json.loads(r["bbox"])
        assert by <= y and bv >= v, field
    assert (tire["literal"], tire["lines"]) == (TIRE, "[28,30]")
    assert result["row_conditions"][0]["literal"] == "*); nur Audi A4; 1);\n2); 33)"
    return result


def add_catalog_application(db, fields, definitions):
    tire = fields["tire"][0]
    row_key = (TABLE, ROW)
    axstate = "no_explicit_mounting_axis_in_row_or_bound_pair"
    db.execute("""INSERT INTO catalog.application_decision VALUES (?,?,?,?,?,?,?,?,?,?,?)""",
               (*row_key, DOC, 1, "wheel_variant", tire["bbox"], "source_identity_group_bound", None,
                "not_explicitly_assigned", "source_columns_bound", "source_row_bound_axis_or_scope_pending"))
    for name,(r,cell) in fields.items():
        method = "direct_cell" if name in ("tire","vehicle_type","type_approval","power") else "verified_geometric_span"
        db.execute("INSERT INTO catalog.application_evidence VALUES (?,?,?,?,?,?,?,?,?,?)",
                   (*row_key, name, cell, DOC, 1, r["bbox"], r["lines"], r["literal"], method))
    for code, evidence in definitions.items():
        db.execute("INSERT INTO catalog.application_condition_review VALUES (?,?,?,?,?,?)",
                   (*row_key, "row_conditions", code, "definition_linked", encode([evidence])))
    note, note_cell = fields["row_conditions"]
    db.execute("INSERT INTO catalog.application_evidence VALUES (?,?,?,?,?,?,?,?,?,?)",
               (*row_key, "trade_name", note_cell, DOC, 1, note["bbox"], note["lines"],
                "Audi A4", "verified_printed_qualifier"))
    db.execute("INSERT INTO catalog.application_condition_review VALUES (?,?,?,?,?,?)",
               (*row_key, "row_conditions", "nur Audi A4", "typed_qualifier", "[]"))
    db.execute("INSERT INTO catalog.scoped_reference_decision VALUES (?,?,?,?,?,?,?,?,?,?,?,?)",
               (*row_key, "row_conditions", "nur Audi A4", DOC, 1, note["lines"], note["bbox"],
                "nur Audi A4", "typed_vehicle_qualifier", "[]", encode({"model":"Audi A4"})))
    db.execute("INSERT INTO catalog.scoped_row_axis VALUES (?,?,?,?,?,?,?,?,?)",
               (*row_key, DOC, 1, tire["lines"], tire["bbox"], TIRE, axstate, "[]"))
    db.execute("INSERT INTO catalog.axle_review_result VALUES (?,?,?,?,?,?,?,?,?)",
               (*row_key, DOC, 1, tire["lines"], tire["bbox"], "axis_unspecified_after_general_and_annex_review",
                None, AXLE_NOTE + " " + TORQUE_NOTE))
    doc = db.execute("SELECT name,family,wheel_text FROM catalog.web_document WHERE id=?", (DOC,)).fetchone()
    vehicle = "B5 · e1*98/14*0013*.."
    search = " ".join([vehicle, "Audi A4", "185/65R15", TIRE, *doc, *(r["literal"] for r,_ in fields.values())]).casefold()
    db.execute("INSERT INTO catalog.web_application VALUES (?,?,?,?,?,?,?,?)",
               (APP, DOC, ROW, TABLE, 1, vehicle, TIRE, search))
    db.executemany("INSERT INTO catalog.web_tire VALUES (?,?)", [(APP,"185/65R15"),(APP,"185/65HR15")])


def add_audit_application(db, fields, definitions):
    tire = fields["tire"][0]
    db.execute("INSERT INTO inventory_workshop VALUES (?,?,?,?,?,?,?,?)",
               (APP, DOC, 1, tire["lines"], tire["bbox"], "torque_scope_open",
                "no_explicit_mounting_axis_in_row_or_bound_pair", AXLE_NOTE + " " + TORQUE_NOTE))
    extras = {"trade_name": (58429,"Audi A4"), "tire_winter_marking": (58371,"M+S"),
              "wheel_offset": (58350,"45 mm")}
    for name,(r,_) in fields.items():
        db.execute("INSERT INTO full_application_field VALUES (?,?,?,?,?,?,?,?,?)",
                   (APP,name,r["id"],DOC,1,r["lines"],r["bbox"],r["literal"],"visually_verified_physical_cell"))
    for name,(source,value) in extras.items():
        r = item(db, source)
        box = r["bbox"]
        if name == "tire_winter_marking":
            box = db.execute("SELECT literal_bbox FROM native_line_final_scope WHERE item=?", (source,)).fetchone()[0]
        db.execute("INSERT INTO full_application_field VALUES (?,?,?,?,?,?,?,?,?)",
                   (APP,name,source,DOC,1,r["lines"],box,value,"visually_verified_printed_value"))
    notes = fields["row_conditions"][0]
    for code,evidence in definitions.items():
        db.execute("INSERT INTO full_application_condition VALUES (?,?,?,?,?,?,?,?,?,?,?)",
                   (APP,"row_conditions",code,"definition_linked","cited_same_pdf_paragraph",
                    DOC,1,notes["lines"],notes["bbox"],encode([evidence]),
                    "The shared printed notes cell spans this exact tire row. Definition is on page 2 of the same annex."))
        for key in CONDITIONS[code]:
            db.execute("INSERT INTO full_condition_anchor VALUES (?,?,?,?,?)",
                       (APP,"row_conditions",code,key,"condition_source"))
        db.execute("INSERT INTO full_condition_anchor VALUES (?,?,?,?,?)",
                   (APP,"row_conditions",code,notes["id"],"application_row"))
    db.execute("INSERT INTO full_application_condition VALUES (?,?,?,?,?,?,?,?,?,?,?)",
               (APP,"row_conditions","nur Audi A4","typed_qualifier","cited_typed_qualifier",
                DOC,1,notes["lines"],notes["bbox"],encode([{"document":DOC,"page":1,"lines":[21,22],"literal":"nur Audi A4"}]),
                "The printed qualifier applies across the shared notes cell."))
    db.execute("INSERT INTO full_condition_anchor VALUES (?,?,?,?,?)",
               (APP,"row_conditions","nur Audi A4",notes["id"],"application_row"))
    db.executemany("INSERT INTO inventory_application_issue VALUES (?,?,?,?,?)", [
        (APP,"mounting_torque","torque_scope_open",TORQUE_NOTE,encode(list(CONDITIONS["33"]))),
        (APP,"mounting_axle","scope_open",AXLE_NOTE,encode([tire["id"]])),
    ])
    explanation = ("M+S belongs only to the 185/65HR15 tire cell for Audi A4 B5, e1*98/14*0013*.., "
                   "55–92 kW. The restored application record is linked to the same physical cell.")
    db.execute("UPDATE native_line_followup SET reason=? WHERE item=58371", (explanation,))
    db.execute("UPDATE native_line_final_scope SET scope_detail=? WHERE item=58371", (explanation,))


def add_kub_evidence(db):
    db.executemany("INSERT OR IGNORE INTO kub_external_evidence VALUES (?,?,?,?,?,?,?,?,?,?,?,?)",
                   [(*row,"web PDF/text extraction line number (global to linked file)","KUB",
                     "Marker follows the Vienna date; the named expert appears separately in the same issuer block.")
                    for row in KUB_SOURCES])
    marker_ids = [r[0] for r in db.execute("""SELECT item FROM native_line_final_scope
                                    WHERE scope_kind='unexpanded_printed_marker'""")]
    assert len(marker_ids) == 5
    for marker in marker_ids:
        db.executemany("INSERT OR IGNORE INTO kub_external_comparison VALUES (?,?)",
                       [(marker,row[0]) for row in KUB_SOURCES])
        db.execute("UPDATE native_line_followup SET reason=? WHERE item=?", (KUB_REASON,marker))
        db.execute("UPDATE native_line_final_scope SET scope_detail=? WHERE item=?", (KUB_REASON,marker))


def main():
    with closing(sqlite3.connect(DB)) as db:
        db.row_factory = sqlite3.Row
        db.execute("PRAGMA foreign_keys=ON")
        db.execute("PRAGMA busy_timeout=5000")
        db.execute("ATTACH DATABASE ? AS catalog", (str(CATALOG),))
        assert all(db.execute(f"PRAGMA {schema}.journal_mode").fetchone()[0] == "delete" for schema in ("main","catalog"))
        source = Path(db.execute("SELECT path FROM catalog.document WHERE hash=?", (DOC,)).fetchone()[0])
        with source.open("rb") as pdf:
            assert file_digest(pdf,"sha256").hexdigest() == DOC
        db.executescript(SCHEMA)
        db.execute("BEGIN IMMEDIATE")
        with db:
            fields = read_fields(db)
            definitions = {code:definition(db,keys) for code,keys in CONDITIONS.items()}
            for code,evidence in definitions.items():
                assert re.match(re.escape(code)+r"\)", evidence["literal"]), (code,evidence)
            present = db.execute("SELECT 1 FROM inventory_workshop WHERE application=?", (APP,)).fetchone()
            in_catalog = db.execute("SELECT 1 FROM catalog.web_application WHERE id=?", (APP,)).fetchone()
            if not in_catalog:
                add_catalog_application(db, fields, definitions)
            if not present:
                add_audit_application(db, fields, definitions)
            add_kub_evidence(db)
            for schema in ("main","catalog"):
                assert db.execute(f"PRAGMA {schema}.integrity_check").fetchone()[0] == "ok"
                assert not db.execute(f"PRAGMA {schema}.foreign_key_check").fetchall()
            assert db.execute("SELECT count(*) FROM catalog.web_application").fetchone()[0] == 1818
            assert db.execute("SELECT count(*) FROM inventory_workshop").fetchone()[0] == 1818
            assert db.execute("SELECT count(*) FROM full_application_condition WHERE application=?", (APP,)).fetchone()[0] == 5
            assert db.execute("SELECT count(*) FROM kub_external_comparison").fetchone()[0] == 20
    report = json.loads(REPORT.read_text(encoding="utf-8"))
    report["remaining_466_review"].pop("source_tire_missing_application_row",None)
    report["remaining_466_review"]["open_reasons"] = {KUB_REASON:5}
    report["audi_b5_restoration"] = {"id":APP,"document":"575125170.pdf","page":1,"tire_lines":[28,30],
                                     "condition_page":2,"condition_codes":list(CONDITIONS),
                                     "total_application_rows":1818,"mounting_torque_and_axle":"unresolved_from_report"}
    report["kub_external_review"] = {"reports":len(KUB_SOURCES),"state":"unexpanded_issuer_block_marker"}
    REPORT.write_text(json.dumps(report,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    print(encode(report["audi_b5_restoration"]))


if __name__ == "__main__":
    main()






