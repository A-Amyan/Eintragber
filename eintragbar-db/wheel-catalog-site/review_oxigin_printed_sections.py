"""Bind source-specific OXIGIN report headers, scope and condition continuations."""
from contextlib import closing
import json
import sqlite3

import save_remaining_wheel_ocr_review as review


def identity(marking, inspection, makes_first, makes_last):
    return [(10, 13, "manufacturer_address_and_quality_id"), (15, 19, "wheel_identification"),
            (21, 24, "wheel_variant_table_heading"), (marking, marking + 6, "wheel_marking"),
            (inspection, inspection + 1, "wheel_test_report_reference"),
            (makes_first, makes_last, "vehicle_manufacturers")]


def conclusion(first, date, issuer, file_line):
    return [(first, first + 10, "test_result_scope"), (date, date, "printed_issuer_place_date"),
            (issuer, issuer, "printed_issuer_name"), (file_line, file_line, "printed_report_file_reference")]


SECTIONS = {
    "4c3245fc": {
        1: identity(28, 47, 56, 58),
        3: [(54, 58, "inspection_submission_instructions")],
        4: [(10, 12, "standard_suspension_and_brakes"), (14, 17, "spare_wheel_instructions"),
            (19, 20, "tire_pressure"), (22, 22, "condition_section_heading"),
            (54, 55, "condition_Car"), (57, 57, "condition_Cpe"), (59, 60, "condition_Flh")],
        6: [(49, 49, "condition_Lim")],
        7: [(21, 21, "condition_Sth"), (37, 38, "test_place_date")],
        8: conclusion(10, 27, 29, 30),
    },
    "539446bb": {
        1: identity(27, 45, 54, 56),
        4: [(44, 45, "condition_Car"), (47, 48, "condition_Cbo"),
            (50, 50, "condition_Cpe"), (52, 53, "condition_Flh")],
        6: [(49, 49, "condition_Lim"), (61, 62, "condition_S01")],
        7: [(18, 18, "condition_Sth")],
        8: [(46, 48, "test_place_date")],
        9: conclusion(10, 27, 29, 30),
    },
    "a7d99d43": {
        1: identity(27, 43, 52, 57),
        5: [(29, 30, "condition_Car"), (32, 32, "condition_Cpe"), (34, 35, "condition_Flh")],
        8: [(23, 23, "condition_Lim"), (33, 35, "condition_Rld"), (43, 43, "condition_Sth")],
        10: [(10, 13, "test_place_date"), *conclusion(15, 32, 35, 36)],
    },
}


def main():
    review.SECTIONS = SECTIONS
    with closing(sqlite3.connect(review.DB)) as conn:
        conn.row_factory = sqlite3.Row
        conn.execute("PRAGMA foreign_keys=ON")
        with conn:
            changed = review.review_sections(conn)
            report = review.verify_and_report(conn, {})
            if changed:
                report["oxigin_printed_section_bindings"] = changed
    review.REPORT.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report["native_lines"]))


if __name__ == "__main__":
    main()


