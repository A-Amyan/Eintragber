"""Save the second visual pass and the associated printed report sections."""
from contextlib import closing
from hashlib import sha256
from io import BytesIO
import json
import sqlite3

from PIL import Image

import catalog
from finalize_targeted_wheel_review import DB, REPORT, bind_line, verify_and_report


def source_box(box, width, height, margin):
    x, y, u, v = box
    left, above, right, below = margin
    return [max(0, x-left), max(0, y-above), min(width, u+right), min(height, v+below)]


def pixels(image, box, width, height):
    sx, sy = image.width / width, image.height / height
    return image.crop(tuple(int(a * f) for a, f in zip(box, (sx, sy, sx, sy))))


def digest(image):
    return sha256(str(image.size).encode() + image.tobytes()).hexdigest()


def visual(src, out):
    manifest = DB.with_name("final-ocr-remaining-crops.json")
    records = json.loads(manifest.read_text(encoding="utf-8-sig"))
    h, a, b, doc, page, word = json.loads(r'''["23791065ebbb832c3aa979813f3ba5cf70efc8cec395b0d76ca576be7f34b092","Radh:","Radh","ef03a89debfaeeaf2109b4d3c20d565a949a288dc52fb81dc81c067c4b3e7a03",27,42]''')
    records.append([h, a, b, "Radhausausschnittkantenbereich:", doc, page, word, True])
    decisions = {(h, a, b): (value, (doc, pg, word), broad) for h, a, b, value, doc, pg, word, broad in records}
    n = 0
    key = None
    for row in out.execute("SELECT * FROM ocr_disagreement_followup_open ORDER BY document,page,ordinal").fetchall():
        position = row["document"], row["page"]
        if position != key:
            png, width, height, image_hash = src.execute("""SELECT png,width,height,image_sha256
                FROM page_image i JOIN page p ON p.document=i.document AND p.number=i.page
                WHERE i.document=? AND i.page=?""", position).fetchone()
            assert sha256(png).hexdigest() == image_hash == row["image_sha256"]
            image = Image.open(BytesIO(png)).convert("L")
            key = position
        coords = json.loads(row["ocr_bbox"])
        box = source_box(coords, width, height, (5, 3, 7, 3))
        crop_hash = digest(pixels(image, box, width, height))
        value, representative, broad = decisions[(crop_hash, row["ocr_literal"], row["prior_native_literal"])]
        if broad:
            right = 140 if value == "Radhausausschnittkantenbereich:" else 60
            box = source_box(coords, width, height, (15, 2, right, 2))
            crop_hash = digest(pixels(image, box, width, height))
        reason = ("The retained source image resolves this OCR reading in the cited crop. "
                  "If the OCR window straddles a grid, the reading belongs to the visibly separated field, not to the adjacent cell.")
        out.execute("""UPDATE ocr_disagreement_followup SET state='visually_confirmed',confirmed_literal=?,reason=?,
                    evidence_bbox=?,crop_sha256=?,visual_representative=? WHERE document=? AND page=? AND ordinal=?""",
                    (value, reason, json.dumps(box), crop_hash, json.dumps(representative), *key, row["ordinal"]))
        n += 1
    return n


SECTIONS = {
    "020d1c62": {
        1: [(10, 13, "report_requester"), (15, 19, "wheel_identification"),
            (21, 24, "wheel_variant_table_heading"), (30, 36, "wheel_marking"),
            (52, 58, "vehicle_manufacturers")],
        17: [(10, 12, "speed_load_table_heading"), (13, 22, "speed_load_table_row", 12),
             (28, 30, "standard_suspension_and_brakes"), (32, 35, "spare_wheel_instructions"),
             (37, 38, "tire_pressure"), (40, 40, "condition_section_heading")],
        18: [(43, 45, "condition_Au9"), (55, 55, "condition_BnK"), (57, 59, "condition_Car"),
             (61, 62, "condition_Cbo")],
        19: [(9, 10, "condition_Cpe"), (17, 18, "condition_Flh")],
        23: [(51, 52, "condition_Lim"), (54, 54, "condition_M+S"),
             (56, 57, "condition_MpH"), (63, 63, "condition_NoE")],
        24: [(9, 10, "condition_NoP"), (12, 13, "condition_Npf"), (50, 51, "condition_SeF"),
             (53, 54, "condition_Sth")],
        26: [(59, 59, "condition_VoA")],
        27: [(25, 27, "test_place_date"), (29, 39, "test_result_scope"),
             (47, 47, "printed_issuer_place_date"), (50, 50, "printed_issuer_name"),
             (51, 51, "printed_report_file_reference")],
    },
    "135a8ae7": {
        1: [(8, 8, "wheel_specifications_heading"), (24, 24, "wheel_load_footnote"),
            (32, 32, "fastener_table_heading")],
        3: [(27, 31, "condition_A01"), (37, 41, "condition_A03"),
            (42, 45, "condition_A04"), (46, 49, "condition_A05")],
        4: [(7, 8, "condition_A06"), (9, 10, "condition_A07"), (11, 14, "condition_A08"),
            (15, 17, "condition_A09"), (24, 25, "condition_A93"), (26, 27, "condition_A93a"),
            (36, 37, "condition_E100a")],
        5: [(7, 10, "condition_G01"), (11, 16, "condition_K01"), (17, 22, "condition_K04"),
            (23, 25, "condition_T98"), (26, 28, "condition_T99"), (29, 31, "condition_T100"),
            (32, 34, "condition_T102"), (35, 37, "condition_T104"), (38, 40, "condition_T105"),
            (41, 42, "appendix_reference_scope"), (43, 43, "printed_issuer_place_date")],
        6: [(2, 4, "appendix_contents"), (7, 18, "illustrated_wheel_coverage_instructions"),
            (20, 21, "front_coverage_figure_labels"), (26, 27, "rear_coverage_figure_labels")],
    },
}


def review_sections(out):
    changed = 0
    for prefix, pages in SECTIONS.items():
        doc = out.execute("SELECT document FROM inventory_document WHERE document LIKE ?", (prefix + "%",)).fetchone()[0]
        for page, sections in pages.items():
            items = {json.loads(r["lines"])[0]: r for r in out.execute("""SELECT id,lines,literal FROM inventory_item
                        WHERE document=? AND page=? AND kind='native_line'""", (doc, page))}
            for first, last, role, *separate_heading in sections:
                anchor = items[separate_heading[0] if separate_heading else first]
                if role.startswith("condition_") and role != "condition_section_heading":
                    assert anchor["literal"].strip().startswith(role.removeprefix("condition_"))
                for n in range(first, last + 1):
                    item = items.get(n)
                    if item and item["literal"].strip():
                        changed += bind_line(out, item["id"], item["literal"], role, anchor["id"],
                             "This literal is part of the cited printed condition, table, figure label, or report section.")
    return changed


def main():
    with closing(catalog.connect()) as src, closing(sqlite3.connect(DB)) as out:
        out.row_factory = sqlite3.Row
        out.execute("PRAGMA foreign_keys=ON")
        with out:
            n = visual(src, out)
            assert n == 243 or n == 0
            assert not out.execute("SELECT 1 FROM ocr_disagreement_followup_open LIMIT 1").fetchone()
            changed = review_sections(out)
            report = verify_and_report(out, {})
            report["ocr"] = dict(out.execute("SELECT state,count(*) FROM ocr_disagreement_followup GROUP BY state"))
            report["ocr_open_reasons"] = {}
            if n:
                report["second_visual_pass_occurrences"] = n
            if changed:
                report["additional_printed_section_bindings"] = changed
    REPORT.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({key: report[key] for key in ("ocr", "native_lines", "additional_printed_section_bindings",
                                                   "integrity_check", "foreign_key_violations")}))


if __name__ == "__main__":
    main()



