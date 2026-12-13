"""Attach reviewed report sections to individual wheel-audit decisions."""
import json
import re
import sqlite3
from collections import Counter
from contextlib import closing
from pathlib import Path

BASE = Path(__file__).resolve().parent
DB = BASE / "wheel-information-final-review.sqlite"
REPORT = BASE / "information-final-review.json"

SPRINTER_SECTIONS = {
    1: [(4, 4, 4, "printed_branding"), (6, 8, 6, "report_title"),
        (11, 13, 11, "report_application_identity"), (21, 27, 21, "vehicle_owner_instructions"),
        (29, 29, 29, "wheel_specifications_heading"), (53, 53, 53, "laboratory_metadata"),
        (56, 56, 56, "laboratory_metadata")],
    2: [(25, 27, 22, "test_result_scope")],
    5: [(13, 18, 12, "condition_E120"), (21, 23, 20, "condition_E120a"),
        (36, 38, 35, "condition_GDX"), (42, 44, 40, "condition_GGG"),
        (48, 50, 46, "condition_GGS")],
    6: [(27, 30, 26, "condition_N255"), (33, 36, 32, "condition_N265"),
        (39, 42, 38, "condition_N275"), (45, 48, 44, "condition_N285"),
        (51, 52, 50, "condition_T101"), (55, 56, 54, "condition_T103"),
        (59, 60, 58, "condition_T104")],
    7: [(13, 14, 12, "condition_T105"), (17, 18, 16, "condition_T106"),
        (21, 35, 21, "other_report_conditions")],
    8: [(9, 27, 9, "general_tire_load_instructions"), (29, 31, 29, "load_index_chart_heading"),
        (33, 34, 33, "load_index_chart_method"), (42, 45, 33, "load_index_chart_method"),
        (46, 48, 33, "worked_example_only"), (55, 56, 33, "load_index_chart_context"),
        (66, 66, 33, "load_index_chart_context")],
    9: [(9, 11, 9, "worked_example_only"), (13, 15, 13, "report_reference_scope"),
        (17, 18, 17, "load_index_chart_method"), (26, 40, 17, "load_index_chart_method"),
        (50, 50, 17, "load_index_chart_context"), (59, 61, 59, "worked_example_only"),
        (63, 65, 63, "report_reference_scope")],
}
SPRINTER_SECTIONS[7] += [(line, line, line, "printed_issuer_metadata")
                         for line in (38, 40, 42, 43, 45, 48)]


def encode(value):
    return json.dumps(value, ensure_ascii=False)


def bind_line(conn, item, literal, role, anchor, reason):
    changed = conn.execute("""UPDATE native_line_followup SET state='bound',literal=?,role=?,reason=?,
                              related_items=? WHERE item=? AND state='open'""",
                           (literal.strip(), role, reason, encode([anchor]), item)).rowcount
    if changed:
        conn.execute("INSERT OR IGNORE INTO native_line_followup_anchor VALUES (?,?,?)",
                     (item, anchor, "printed_field_or_section"))
    return changed


def review_sprinter(conn, doc, locations):
    app = "ba24d9ef901c99a728e71518f6a7cff9d69f9717ce28316034b2105a9e154904"
    def source(page, line):
        return locations[doc, page, line]
    assert "180 Nm" in source(2, 38)["literal"]
    assert "906 AC 35" in source(2, 38)["literal"]
    assert all(value in source(2, 39)["literal"] for value in ("906BB35", "906BB50", "M14x1,5"))
    assert "E120a)" in source(3, 47)["literal"] and "W907" in source(3, 49)["literal"]
    thresholds = {"906 AC 35": "e1*2001/116*0354*21",
                  "906 BB 35": "e1*2007/46*0301*16",
                  "906 BB 50": "e1*2007/46*0296*09"}
    for line, (typ, approval) in enumerate(thresholds.items(), 21):
        assert typ in source(5, line)["literal"] and approval in source(5, line)["literal"]
    value = {"torque_nm": 180, "qualifier": "E120a", "first_approval_revision_by_type": thresholds,
             "fastener_kit": "ZS3", "fastener_thread": "M14x1,5", "cone_degrees": 60, "shank_mm": 33}
    reason = ("All three types printed above the W907 application are named in the 180 Nm fastener row. "
              "E120a limits the exact vehicle approval revisions for each type.")
    note = ("180 Nm mit Zubehör-Kit ZS3 gemäß Gutachten. E120a und den Nachtragsstand in Feld K prüfen: "
            + ", ".join(f"{typ} ab {approval}" for typ, approval in thresholds.items()) + ".")
    row = conn.execute("""SELECT context FROM workshop_followup WHERE application=?
                          AND field='mounting_torque'""", (app,)).fetchone()
    context = json.loads(row["context"])
    context["method"] = "printed_fastener_types_and_E120a"
    conn.execute("""UPDATE workshop_followup SET state='conditional_value_bound',value=?,reason=?,note_de=?,context=?
                    WHERE application=? AND field='mounting_torque'""",
                 (encode(value), reason, note, encode(context), app))
    refs = [(2, 38, "printed_torque"), (2, 39, "printed_fastener_types_and_dimensions")]
    refs += [(2, n, "printed_section_scope") for n in range(35, 38)]
    refs += [(3, n, "printed_application_selector") for n in range(40, 51) if source(3, n)["literal"].strip()]
    refs += [(5, n, "printed_revision_selector") for n in range(20, 24)]
    conn.executemany("INSERT OR IGNORE INTO workshop_followup_anchor VALUES (?,?,?,?)",
                     [(app, "mounting_torque", source(p, n)["id"], role) for p, n, role in refs])
    changed = Counter()
    for page, sections in SPRINTER_SECTIONS.items():
        for first, last, heading, role in sections:
            anchor = source(page, heading)["id"]
            for line in range(first, last + 1):
                item = locations.get((doc, page, line))
                if item and item["literal"].strip():
                    reason = "The cited printed heading or condition binds this literal to its report section."
                    changed[role] += bind_line(conn, item["id"], item["literal"], role, anchor, reason)
    return changed


def review_decoded_fasteners(conn, doc, locations):
    torque = re.compile(r"(?:Anzugsmoment der Befestigungsteile\s*:\s*)?\d+ Nm(?:\s*\([^()]+\))?(?:\s+für Typ\s*:\s*.+)?")
    headings = {
        1: [(7, 9, "vehicle_manufacturers"), (11, 11, "wheel_dimensions_and_offset"),
            (12, 12, "bolt_pattern_and_centring"), (43, 45, "fastener_specification"),
            (47, 48, "fastener_specification"), (50, 56, "torque_table_entry")],
        2: [(7, 10, "torque_table_entry")],
        7: [(59, 60, "fastener_specification")],
        8: [(8, 9, "fastener_specification"), (11, 15, "torque_table_entry")],
    }
    changed = Counter()
    for row in conn.execute("""SELECT * FROM native_line_followup_with_source WHERE state='open'
                               AND document=?""", (doc,)).fetchall():
        page, line, value = row["page"], json.loads(row["lines"])[0], row["literal"].strip()
        for first, last, role in headings.get(page, []):
            if not first <= line <= last:
                continue
            anchor_page, anchor_line = (1, 50) if page == 2 else (page, first)
            if role == "torque_table_entry" and not torque.fullmatch(value):
                continue
            anchor = locations[doc, anchor_page, anchor_line]["id"]
            changed[role] += bind_line(conn, row["item"], value, role, anchor,
                "Decoded embedded glyphs match the cited field or table sequence. Application selection is separate.")
            break
    return changed


def verify_and_report(conn, updates):
    expected = {"native_line_followup_with_source": 1236, "ocr_disagreement_followup_with_source": 10808,
                "workshop_followup_with_source": 1833}
    for view, total in expected.items():
        assert conn.execute(f"SELECT count(*) FROM {view}").fetchone()[0] == total
        assert not conn.execute(f"""SELECT 1 FROM {view}
                 WHERE document IS NULL OR page < 1 OR reason IS NULL OR trim(reason)='' LIMIT 1""").fetchone()
    for view in ("native_line_followup_with_source", "workshop_followup_with_source"):
        assert not conn.execute(f"SELECT 1 FROM {view} WHERE (lines IS NULL OR lines='[]') AND bbox IS NULL LIMIT 1").fetchone()
    assert not conn.execute("""SELECT 1 FROM ocr_disagreement_followup_with_source
                              WHERE evidence_bbox IS NULL AND ocr_bbox IS NULL LIMIT 1""").fetchone()
    assert not conn.execute("""SELECT 1 FROM workshop_followup f WHERE field='mounting_torque'
         AND state<>'scope_open' AND NOT EXISTS (SELECT 1 FROM workshop_followup_anchor a
         WHERE a.application=f.application AND a.field=f.field AND a.role='printed_torque') LIMIT 1""").fetchone()
    assert not conn.execute("PRAGMA foreign_key_check").fetchall()
    assert conn.execute("PRAGMA integrity_check").fetchone()[0] == "ok"
    report = json.loads(REPORT.read_text(encoding="utf-8"))
    report["workshop"] = [dict(row) for row in conn.execute("""SELECT field,state,count(*) AS items
                            FROM workshop_followup GROUP BY field,state""")]
    report["workshop_anchors"] = conn.execute("SELECT count(*) FROM workshop_followup_anchor").fetchone()[0]
    report["native_lines"] = dict(conn.execute("SELECT state,count(*) FROM native_line_followup GROUP BY state"))
    if any(updates.values()):
        report["final_report_section_bindings"] = {role: count for role, count in updates.items() if count}
    report["torque_open_reasons"] = dict(conn.execute("""SELECT reason,count(*) FROM workshop_followup
                                  WHERE field='mounting_torque' AND state='scope_open' GROUP BY reason"""))
    return report


def main():
    with closing(sqlite3.connect(DB)) as conn:
        conn.row_factory = sqlite3.Row
        conn.execute("PRAGMA foreign_keys=ON")
        conn.execute("PRAGMA busy_timeout=5000")
        locations = {(row["document"], row["page"], json.loads(row["lines"])[0]): row
                     for row in conn.execute("""SELECT id,document,page,lines,literal FROM inventory_item
                     WHERE kind='native_line' AND (document LIKE '7cc4b405%' OR document LIKE 'ef03a89d%')""")}
        docs = {key[0][:8]: key[0] for key in locations}
        with conn:
            updates = review_sprinter(conn, docs["7cc4b405"], locations)
            updates.update(review_decoded_fasteners(conn, docs["ef03a89d"], locations))
            report = verify_and_report(conn, updates)
    REPORT.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()


