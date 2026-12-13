#!/usr/bin/env python3
"""
ÜBERHOLT — NICHT MEHR BENUTZEN. Der gültige Lader ist load.py, und nur der steht
in run.sh. Diese Datei schreibt in die Tabellen `extraction_run`, `code` und
`row_make_override`, die das heutige Schema nicht mehr führt; sie läuft also gar
nicht mehr durch. Sie bleibt nur als Beleg der früheren Form liegen.

Wer hier etwas ändert, ändert nichts am Bestand. Wer von hier etwas abschreibt,
holt sich alte Fehler zurück: der Grund für ein übersprungenes Dokument stand
hier als „True" in der Datenbank, weil `_skipped` ein blanker Schalter ist —
siehe record_status() in load.py.

Liest die Rohauswertungen der Archive in die Datenbank.

Grundsatz: hier wird nichts gedeutet. Jede Zeile kommt wortwörtlich an, samt
ihrem vollständigen JSON, damit auch die siebzig seltenen Felder erhalten
bleiben, die keine eigene Spalte haben. Welche Marke zu einer Zeile gehört,
entscheidet erst resolve.py — und schreibt dazu Methode und Beleg.

Wiederholbar: ein Dokument, das schon eingelesen ist, wird samt Anhängen und
Zeilen ersetzt. Manuelle Korrekturen in row_make_override bleiben erhalten,
weil sie an der Zeilen-ID hängen; deshalb wird ein unverändertes Dokument
übersprungen, statt neu angelegt zu werden.

  python3 ingest.py                 alle Archive
  python3 ingest.py 006_oxigin      nur dieses
  python3 ingest.py --force         auch unveränderte Dokumente neu einlesen
"""
import json, sqlite3, os, sys, datetime, hashlib
from common import (clean, as_list, inum, tyre_parts, kw_range, row_codes,
                    harvest_definitions, norm_code)

HERE = os.path.dirname(os.path.abspath(__file__))
DB   = os.path.join(HERE, "eintragbar.db")
SRC  = "/mnt/user-data/uploads/gutachten"

# Ordner, Felgenmarke, Hersteller, Anzahl PDFs im Ordner.
# Die PDF-Zahl macht die Abdeckung ehrlich: eine Marke, deren Auswertung
# weniger Dokumente umfasst als der Ordner hält, ist unvollständig.
ARCHIVES = [
    ("006_oxigin",                 "OXIGIN / CARMANI", "AD Vimotion GmbH", 655),
    ("009_01_aez",                 "AEZ",              "ALCAR Wheels",      78),
    ("009_02_dotz_obis_ttg100327", "DOTZ",             "ALCAR Wheels",      97),
    ("009_02_dotz_osa7_abe",       "DOTZ",             "ALCAR Wheels",     105),
    ("009_03_dezent",              "DEZENT",           "ALCAR Wheels",      87),
    ("009_4_dotz4x4",              "DOTZ 4x4",         "ALCAR Wheels",     104),
    ("009_5_stahlrad",             "ALCAR STAHLRAD",   "ALCAR Wheels",       4),
]


def digest(obj):
    return hashlib.sha256(json.dumps(obj, sort_keys=True,
                                     ensure_ascii=False).encode()).hexdigest()[:16]


def row_buckets(rec, content):
    """Die Zeilen liegen je nach Dokumentform an drei Stellen. Der Name der
    Stelle wird mitgeschrieben, damit die Fundstelle eindeutig bleibt."""
    out = []
    if isinstance(content, dict) and isinstance(content.get("vehicle_rows"), list):
        out.append(("content", content["vehicle_rows"]))
    if isinstance(rec.get("vehicle_rows"), list):
        out.append(("record", rec["vehicle_rows"]))
    for i, ch in enumerate(rec.get("table_chunks") or []):
        if not isinstance(ch, dict): continue
        for k in ("rows", "vehicle_rows"):
            if isinstance(ch.get(k), list):
                out.append((f"chunk{i}", ch[k]))
    return out


def main():
    args   = [a for a in sys.argv[1:] if not a.startswith("-")]
    force  = "--force" in sys.argv
    picked = set(args) or {a[0] for a in ARCHIVES}

    con = sqlite3.connect(DB)
    con.execute("PRAGMA foreign_keys = ON")
    cur = con.cursor()
    now = datetime.datetime.now().isoformat(timespec="seconds")

    cur.execute("INSERT INTO extraction_run(started_at, note) VALUES (?,?)",
                (now, "Einlesen der vorhandenen analysis.json"))
    run_id = cur.lastrowid

    code_id = {}
    def get_code(ns, bare):
        key = (ns, bare)
        if key not in code_id:
            cur.execute("INSERT OR IGNORE INTO code(namespace, code) VALUES (?,?)", key)
            code_id[key] = cur.execute(
                "SELECT id FROM code WHERE namespace=? AND code=?", key).fetchone()[0]
        return code_id[key]

    tally = {"documents": 0, "skipped_unchanged": 0, "annexes": 0, "rows": 0,
             "codes": 0, "definitions": 0, "reworks": 0, "not_ok": 0}

    for slug, brand, maker, n_pdfs in ARCHIVES:
        cur.execute("""INSERT INTO archive(slug, brand, wheel_maker, pdf_count)
                       VALUES (?,?,?,?)
                       ON CONFLICT(slug) DO UPDATE SET
                         brand=excluded.brand, wheel_maker=excluded.wheel_maker,
                         pdf_count=excluded.pdf_count""",
                    (slug, brand, maker, n_pdfs))
        archive_id = cur.execute("SELECT id FROM archive WHERE slug=?", (slug,)).fetchone()[0]
        if slug not in picked: continue

        path = os.path.join(SRC, slug, "analysis.json")
        if not os.path.exists(path):
            print(f"{slug:30s} noch nicht ausgewertet")
            continue
        with open(path, encoding="utf-8") as fh:
            records = json.load(fh)
        if not isinstance(records, list): records = [records]

        for rec in records:
            if not isinstance(rec, dict): continue
            src = clean(rec.get("source_file") or rec.get("file") or "")
            if not src: continue

            status, detail = "ok", None
            if rec.get("_skipped"):   status, detail = "skipped", clean(rec["_skipped"])
            elif rec.get("_error"):   status, detail = "error",   clean(rec["_error"])

            content = rec.get("content") if isinstance(rec.get("content"), dict) else {}
            header  = rec.get("header")  if isinstance(rec.get("header"), dict)  else {}
            merged  = {**header, **content}
            if status == "ok" and not merged and not rec.get("table_chunks"):
                status, detail = "empty", "kein Inhalt im Datensatz"

            fp = digest(rec)
            prev = cur.execute("""SELECT id, raw_json FROM document
                                  WHERE archive_id=? AND source_file=?""",
                               (archive_id, src)).fetchone()
            if prev and not force:
                try:
                    if digest(json.loads(prev[1])) == fp:
                        tally["skipped_unchanged"] += 1
                        continue
                except Exception:
                    pass
            if prev:
                cur.execute("DELETE FROM document WHERE id=?", (prev[0],))

            ps = rec.get("page_split") if isinstance(rec.get("page_split"), dict) else {}
            cur.execute("""INSERT INTO document(
                    archive_id, run_id, source_file, analysed_at, status, status_detail,
                    format_family, code_namespace, kba_p_registration, bundle_role,
                    bundle_key, gutachten_number, approval_type, approval_number,
                    document_date, wheel_type, wheel_manufacturer, pages_total,
                    pages_sent, raw_json)
                  VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)""",
                (archive_id, run_id, src, clean(rec.get("analysed_at")), status, detail,
                 clean(rec.get("format_family")) or "UNKNOWN",
                 clean(rec.get("code_namespace")) or "UNKNOWN",
                 clean(rec.get("kba_p_registration")), clean(rec.get("bundle_role")),
                 clean(rec.get("bundle_key")),
                 clean(merged.get("gutachten_number") or merged.get("abe_number")),
                 clean(merged.get("approval_type")), clean(merged.get("approval_number")),
                 clean(merged.get("document_date")),
                 clean(merged.get("wheel_type") or merged.get("radtyp")),
                 clean(merged.get("wheel_manufacturer") or merged.get("manufacturer")),
                 inum(ps.get("total_pages")), clean(ps.get("sent")),
                 json.dumps(rec, ensure_ascii=False)))
            doc_id = cur.lastrowid
            tally["documents"] += 1
            if status != "ok":
                tally["not_ok"] += 1
                continue

            ns = clean(rec.get("code_namespace")) or "UNKNOWN"

            # Ein Datensatz trägt genau einen Anhang. Die Herstellerangabe des
            # Anhangs und die des Dokuments werden beide festgehalten: fehlt die
            # erste, erbt die Zeile die zweite — und genau dort entstehen die
            # Verwechslungen, die dieses Modell belegbar machen soll.
            annex_no = clean(rec.get("annex_number") or merged.get("annex_number")) or "—"
            cur.execute("""INSERT INTO annex(document_id, annex_number,
                             declared_manufacturer, document_manufacturers, raw_json)
                           VALUES (?,?,?,?,?)""",
                (doc_id, annex_no, clean(rec.get("annex_manufacturer")),
                 clean(merged.get("vehicle_manufacturer") or
                       ", ".join(as_list(merged.get("vehicle_manufacturers")))),
                 json.dumps({k: v for k, v in merged.items()
                             if k not in ("vehicle_rows", "definitions",
                                          "rework_profiles")}, ensure_ascii=False)))
            annex_id = cur.lastrowid
            tally["annexes"] += 1

            # ---- Definitionen: der Wortlaut der Auflagen, je Dokument
            defs = {}
            harvest_definitions(merged, defs)
            harvest_definitions(rec, defs)
            for ch in (rec.get("table_chunks") or []):
                if isinstance(ch, dict): harvest_definitions(ch, defs)
            for bare, txt in defs.items():
                cur.execute("""INSERT OR IGNORE INTO code_definition(code_id, document_id, text)
                               VALUES (?,?,?)""", (get_code(ns, bare), doc_id, txt))
                tally["definitions"] += 1

            # ---- Fahrzeugzeilen
            for bucket, rows in row_buckets(rec, merged):
                for idx, r in enumerate(rows):
                    if not isinstance(r, dict): continue
                    # Jede Dokumentfamilie nennt die Verkaufsbezeichnung anders.
                    # Die Reihenfolge ist die Häufigkeit im Bestand; "commercial_name"
                    # der TÜV-Rheinland-Familie zu übersehen kostete 107 Zeilen
                    # ihre Bezeichnung und damit jede Zuordnung.
                    desig = clean(r.get("sales_designation") or r.get("vehicle_name") or
                                  r.get("commercial_name") or r.get("vehicle_model") or
                                  r.get("vehicle_description") or r.get("model_variant") or "")
                    tw, tr, rd = tyre_parts(r.get("tire_size") or r.get("tire_designation"))
                    kw_lo, kw_hi = kw_range(r)
                    cur.execute("""INSERT INTO vehicle_row(
                            annex_id, row_index, source_bucket, sales_designation,
                            manufacturer_raw, chassis_types, type_approvals, tire_size,
                            tire_width, tire_ratio, rim_diameter, tire_load_index,
                            power_kw_from, power_kw_to, model_year_from, model_year_to,
                            raw_json)
                          VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)""",
                        (annex_id, idx, bucket, desig,
                         ", ".join(as_list(r.get("vehicle_manufacturer"))),
                         json.dumps(as_list(r.get("chassis_types")) or
                                    as_list(r.get("chassis_code")) or
                                    as_list(r.get("vehicle_type")), ensure_ascii=False),
                         json.dumps(as_list(r.get("type_approvals")) or
                                    as_list(r.get("eu_type_approvals")) or
                                    as_list(r.get("national_approvals")), ensure_ascii=False),
                         clean(r.get("tire_size") or r.get("tire_designation")),
                         tw, tr, rd, inum(r.get("tire_load_index")), kw_lo, kw_hi,
                         clean(r.get("model_year_from")), clean(r.get("model_year_to")),
                         json.dumps(r, ensure_ascii=False)))
                    row_id = cur.lastrowid
                    tally["rows"] += 1

                    codes, _leaked = row_codes(r)
                    for bare, scope in codes:
                        cur.execute("""INSERT OR IGNORE INTO row_code(row_id, code_id, scope)
                                       VALUES (?,?,?)""", (row_id, get_code(ns, bare), scope))
                        tally["codes"] += 1
                    for field, scope in (("excluded_qualifiers", "excluded"),
                                         ("exclusive_qualifiers", "exclusive")):
                        for t in as_list(r.get(field)):
                            n = norm_code(t)
                            if n and len(n) <= 4:
                                cur.execute("""INSERT OR IGNORE INTO
                                        row_code(row_id, code_id, scope) VALUES (?,?,?)""",
                                            (row_id, get_code(ns, n), scope))

            # ---- Nacharbeitsprofile
            for i, rp in enumerate(merged.get("rework_profiles") or []):
                if not isinstance(rp, dict): continue
                bare = norm_code(rp.get("code"))
                cur.execute("""INSERT INTO rework_profile(
                        annex_id, profile_index, manufacturer_raw, vehicle_type,
                        vehicle_designation, code_id, operation, from_mm, to_mm,
                        widen_by_mm, axle, raw_json)
                      VALUES (?,?,?,?,?,?,?,?,?,?,?,?)""",
                    (annex_id, i, clean(rp.get("manufacturer")),
                     clean(rp.get("vehicle_type")), clean(rp.get("vehicle_designation")),
                     get_code(ns, bare) if bare else None,
                     clean(rp.get("operation")), inum(rp.get("from_mm")),
                     inum(rp.get("to_mm")), inum(rp.get("widen_by_mm")),
                     clean(rp.get("axle")), json.dumps(rp, ensure_ascii=False)))
                tally["reworks"] += 1

        con.commit()
        print(f"{slug:30s} gelesen")

    con.commit()
    print()
    for k in ("documents", "skipped_unchanged", "not_ok", "annexes", "rows",
              "codes", "definitions", "reworks"):
        print(f"  {k:20s} {tally[k]:>8,}".replace(",", "."))
    con.close()


if __name__ == "__main__":
    main()
