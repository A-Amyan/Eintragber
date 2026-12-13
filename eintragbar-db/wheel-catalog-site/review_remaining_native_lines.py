"""Resolve the final native-line queue using cited locations in the archived PDF originals."""
from collections import Counter
from contextlib import closing
from hashlib import file_digest, sha256
import json
from pathlib import Path
import re
import sqlite3
import zlib

from finalize_targeted_wheel_review import DB, REPORT, verify_and_report

MANIFEST = DB.with_name("remaining-native-line-decisions.jsonl")
CATALOG = DB.with_name("wheel-catalog.sqlite")
VISUAL = {58371, 120280, 92343, 98643, 98648, 63015, 68763, 112921, 112926, 131525}
TIRE_MARKING = 58371
SCHEMA = """
CREATE TABLE IF NOT EXISTS native_line_final_scope(
    item INTEGER PRIMARY KEY REFERENCES native_line_followup,
    anchor INTEGER NOT NULL REFERENCES inventory_item,
    field TEXT NOT NULL,
    condition_code TEXT,
    scope_kind TEXT NOT NULL,
    scope_detail TEXT NOT NULL,
    source_pdf_sha256 TEXT NOT NULL REFERENCES inventory_document,
    literal_bbox TEXT NOT NULL,
    excluded_margin_glyphs TEXT NOT NULL,
    visual_original_review INTEGER NOT NULL CHECK(visual_original_review IN (0,1))
);
CREATE TABLE IF NOT EXISTS native_line_final_application(
    item INTEGER REFERENCES native_line_final_scope,
    application TEXT, field TEXT, code TEXT,
    evidence INTEGER NOT NULL REFERENCES inventory_item,
    PRIMARY KEY(item,application,field,code),
    FOREIGN KEY(application,field,code) REFERENCES full_application_condition
);
CREATE VIEW IF NOT EXISTS native_line_final_with_source AS
SELECT l.*,s.anchor,a.page AS anchor_page,a.lines AS anchor_lines,a.bbox AS anchor_bbox,
       s.field,s.condition_code,s.scope_kind,s.scope_detail,s.literal_bbox,
       s.excluded_margin_glyphs,s.source_pdf_sha256,s.visual_original_review
FROM native_line_followup_with_source l JOIN native_line_final_scope s USING(item)
JOIN inventory_item a ON a.id=s.anchor;
CREATE VIEW IF NOT EXISTS native_line_final_application_with_source AS
SELECT a.item,c.application,c.field,c.code,c.row_document,c.row_page,c.row_lines,c.row_bbox,
       a.evidence,i.document AS condition_document,i.page AS condition_page,i.lines AS condition_lines
FROM native_line_final_application a JOIN full_application_condition c USING(application,field,code)
JOIN inventory_item i ON i.id=a.evidence;
"""


def pack(value):
    return json.dumps(value, ensure_ascii=False, separators=(",", ":"))


def clean(value):
    return " ".join(value.split())


def open_catalog():
    conn = sqlite3.connect(CATALOG.as_uri() + "?mode=ro", uri=True)
    conn.row_factory = sqlite3.Row
    return conn


def verify_sources(out, src, pending):
    paths = {}
    for document in sorted({r["document"] for r in pending}):
        row = src.execute("SELECT path FROM document WHERE hash=?", (document,)).fetchone()
        path = Path(row["path"])
        with path.open("rb") as stream:
            assert file_digest(stream, "sha256").hexdigest() == document, path
        paths[document] = path
    return paths


class NativeSources:
    def __init__(self, out, src):
        self.src = src
        self.out = out
        self.pages = {}
        self.lines = {}

    def at(self, document, page, line):
        key = (document, page)
        if key not in self.lines:
            self.lines[key] = {
                json.loads(r["lines"])[0]: r
                for r in self.out.execute("""SELECT i.*,f.decoded_literal FROM inventory_item i
                   LEFT JOIN font_decoding f ON f.item=i.id
                   WHERE i.document=? AND i.page=? AND i.kind='native_line'""", key)
            }
        return self.lines[key][line]

    def text(self, row):
        key = (row["document"], row["page"])
        if key not in self.pages:
            r = self.src.execute("""SELECT p.objects,i.png,i.image_sha256 FROM page p JOIN page_image i
                ON i.document=p.document AND i.page=p.number WHERE p.document=? AND p.number=?""", key).fetchone()
            expected = self.out.execute("SELECT image_sha256 FROM inventory_page WHERE document=? AND page=?", key).fetchone()[0]
            assert sha256(r["png"]).hexdigest() == r["image_sha256"] == expected
            self.pages[key] = {g["seq"]: g for g in json.loads(zlib.decompress(r["objects"]))["chars"]}
        block = self.src.execute("""SELECT raw,members,document,page,seq FROM block WHERE id=?""", (row["source_key"],)).fetchone()
        assert (block["document"], block["page"], block["seq"]) == (*key, json.loads(row["lines"])[0])
        assert block["raw"] == row["literal"]
        members = [self.pages[key][g] for g in json.loads(zlib.decompress(block["members"]))]
        main = [g for g in members if g["bbox"][0] >= 35]
        margin = [g for g in members if g["bbox"][2] <= 13]
        value = clean(row["decoded_literal"] or row["literal"])
        if margin and main:
            prefix = clean("".join(g["text"] for g in margin))
            if prefix:
                assert value.startswith(prefix + " "), (row["id"], prefix, value)
                value = value[len(prefix) + 1:]
        if not main:
            main = members
        box = [min(g["bbox"][0] for g in main), min(g["bbox"][1] for g in main),
               max(g["bbox"][2] for g in main), max(g["bbox"][3] for g in main)]
        return value, box, margin if main != members else []


def role_scope(role):
    if role.startswith("condition:"):
        return "condition_definition"
    if role in {"torque_type_selector", "torque_specification", "fastener_type_selector", "fastener_specification"}:
        return "printed_vehicle_or_hardware_selector"
    if role in {"vehicle_make_scope", "manufacturer_scope_continuation", "un_r124_annex_applicability",
                "vehicle_safety_systems_operation", "maximum_axle_load_and_tire_load_index",
                "torque_recheck_distance", "application_footnote_asterisk", "tire_pressure",
                "spare_wheel_instructions", "fitment_clearance_and_inspection"}:
        return "printed_annex_or_report_instruction"
    if role == "tire_winter_marking":
        return "exact_physical_tire_cell"
    if role in {"manufacturer_address_layout"}:
        return "non_data_layout"
    if role.endswith(("_heading", "_units")):
        return "printed_section_or_table_structure"
    if role == "open:issuer_block_marker":
        return "unexpanded_printed_marker"
    return "report_or_annex_metadata"


def application_links(out, item, anchor, code):
    if not code:
        return 0
    # A printed definition by itself does not prove assignment. Use exact
    # document-local anchors already tied to a physical application row.
    refs = out.execute("""SELECT DISTINCT c.application,c.field,c.code,a.item
       FROM full_application_condition c JOIN full_condition_anchor a USING(application,field,code)
       JOIN inventory_item i ON i.id=a.item WHERE i.document=c.row_document
       AND c.code=? AND a.item IN (?,?) AND a.role='condition_source' ORDER BY a.item""",
       (code, item, anchor)).fetchall()
    for ref in refs:
        out.execute("INSERT OR IGNORE INTO native_line_final_application VALUES (?,?,?,?,?)", (item, *ref))
    return out.execute("SELECT count(*) FROM native_line_final_application WHERE item=?", (item,)).fetchone()[0]


def review_line(out, source, row, decision):
    role, anchor_page, anchor_line, note = decision
    item, document = row["item"], row["document"]
    target = source.at(document, row["page"], json.loads(row["lines"])[0])
    anchor = source.at(document, anchor_page, anchor_line)
    assert target["id"] == item
    literal, box, margin = source.text(target)
    anchor_text, _, _ = source.text(anchor)
    assert literal and anchor_text, (item, literal, anchor_text)
    code = role.split(":", 1)[1] if role.startswith("condition:") else None
    if code:
        assert re.match(re.escape(code) + r"[.)](?: |$)", anchor_text), (item, role, anchor_page, anchor_line, anchor_text)
    state = "open" if role.startswith("open:") else "bound"
    detail = note or {
        "condition_definition": "This line is part of the cited same-document condition. Apply it only where a source row refers to that condition.",
        "printed_vehicle_or_hardware_selector": "Retain the printed vehicle type, fastener or qualifier together with the cited section. An individual application requires a unique matching selector.",
        "printed_annex_or_report_instruction": "Scope is the cited source section and its stated applicability; retain any printed restrictions.",
        "printed_section_or_table_structure": "This line defines the labeled section, columns or units of the cited physical source.",
        "report_or_annex_metadata": "Metadata belongs to this original report or annex, under the cited printed heading or label.",
    }.get(role_scope(role))
    assert detail, (item, role)
    refs = {anchor["id"]: "reviewed_scope_anchor"}
    if item == TIRE_MARKING:
        assert literal == "M+S" and "185/65HR15" in anchor_text
        physical_cells = {58433: "printed_vehicle_type_cell", 58434: "printed_type_approval_cell",
                          58435: "printed_power_cell", 58436: "exact_tire_and_marking_cell"}
        for cell in physical_cells:
            loc = out.execute("SELECT document,page FROM inventory_item WHERE id=? AND kind='table_cell'", (cell,)).fetchone()
            assert tuple(loc) == (document, row["page"])
        refs.update(physical_cells)
    out.execute("""UPDATE native_line_followup SET state=?,literal=?,role=?,reason=?,related_items=? WHERE item=?""",
                (state, literal, role.removeprefix("open:"), detail, pack(sorted(refs)), item))
    out.executemany("INSERT OR IGNORE INTO native_line_followup_anchor VALUES (?,?,?)",
                    ((item, evidence, relation) for evidence, relation in refs.items()))
    out.execute("INSERT INTO native_line_final_scope VALUES (?,?,?,?,?,?,?,?,?,?)",
                (item, anchor["id"], role.removeprefix("open:"), code, role_scope(role), detail, document,
                 pack(box), pack(margin), int(item in VISUAL)))
    application_links(out, item, anchor["id"], code)


def main():
    decisions = {i: data for i, *data in (json.loads(line) for line in MANIFEST.read_text(encoding="utf-8-sig").splitlines() if line.strip())}
    assert len(decisions) == 466
    with closing(open_catalog()) as src, closing(sqlite3.connect(DB)) as out:
        out.row_factory = sqlite3.Row
        out.execute("PRAGMA foreign_keys=ON")
        out.execute("PRAGMA busy_timeout=5000")
        out.executescript(SCHEMA)
        with out:
            pending = out.execute("SELECT * FROM native_line_followup_open ORDER BY document,page,item").fetchall()
            saved = out.execute("SELECT count(*) FROM native_line_final_scope").fetchone()[0]
            if not saved:
                assert {r["item"] for r in pending} == decisions.keys()
                verify_sources(out, src, pending)
                source = NativeSources(out, src)
                for row in pending:
                    review_line(out, source, row, decisions[row["item"]])
            reviewed = out.execute("SELECT * FROM native_line_final_with_source").fetchall()
            assert {r["item"] for r in reviewed} == decisions.keys()
            assert all(r["document"] == r["source_pdf_sha256"] and r["lines"] and r["anchor_lines"] and r["literal_bbox"]
                       for r in reviewed)
            assert all(r["scope_detail"] for r in reviewed)
            report = verify_and_report(out, {})
            report["remaining_466_review"] = {
                "items": len(reviewed), "documents": len({r["document"] for r in reviewed}),
                "pages": len({(r["document"], r["page"]) for r in reviewed}),
                "decisions": dict(Counter(r["state"] for r in reviewed)),
                "scope_kinds": dict(Counter(r["scope_kind"] for r in reviewed)),
                "cross_page_anchors": sum(r["page"] != r["anchor_page"] for r in reviewed),
                "open_reasons": dict(Counter(r["reason"] for r in reviewed if r["state"] == "open")),
                "application_links": out.execute("SELECT count(*) FROM native_line_final_application").fetchone()[0],
                "source_tire_missing_application_row": TIRE_MARKING,
            }
    REPORT.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(pack(report["remaining_466_review"]))


if __name__ == "__main__":
    main()



