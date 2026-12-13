#!/usr/bin/env python3
"""Korrekturen der Herstellerzuordnung verwalten.

Eine Korrektur ist eine von Hand geprüfte Entscheidung mit Begründung. Sie gewinnt
gegen jede automatische Methode und bleibt über jedes Neuladen hinweg bestehen.

    python3 override.py --load overrides.tsv        Datei einlesen
    python3 override.py --list                      alle Korrekturen zeigen
    python3 override.py --add "VENGA" "Kia" "..."   einzeln eintragen
    python3 override.py --remove "VENGA"            entfernen

Nach jeder Änderung resolve.py erneut laufen lassen.
"""
import argparse, csv, os, sqlite3, sys
import common
import makes

DB = common.db_muss_da_sein()     # EIN Ort fuer den Pfad

def make_id(con, canonical):
    row = con.execute("SELECT id FROM make WHERE canonical = ?", (canonical,)).fetchone()
    if row: return row[0]
    if canonical not in makes.VEHICLE_MAKES:
        sys.exit(f"  Unbekannte Marke: {canonical!r}\n"
                 f"  Bekannt sind: {', '.join(sorted(makes.VEHICLE_MAKES))}")
    return con.execute("INSERT INTO make (canonical) VALUES (?)", (canonical,)).lastrowid

def add(con, designation, canonical, reason):
    dn = makes.norm(designation)
    if not dn: sys.exit("  Leere Bezeichnung")
    con.execute("INSERT INTO make_override (designation_norm, document_id, make_id, reason) "
                "VALUES (?, NULL, ?, ?) ON CONFLICT(designation_norm, document_id) "
                "DO UPDATE SET make_id = excluded.make_id, reason = excluded.reason",
                (dn, make_id(con, canonical), reason))
    return dn

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--db", default=DB)
    ap.add_argument("--load", metavar="DATEI")
    ap.add_argument("--add", nargs=3, metavar=("BEZEICHNUNG", "MARKE", "BEGRÜNDUNG"))
    ap.add_argument("--remove", metavar="BEZEICHNUNG")
    ap.add_argument("--list", action="store_true")
    args = ap.parse_args()
    con = sqlite3.connect(args.db)
    con.execute("PRAGMA foreign_keys = ON")

    if args.load:
        n = 0
        with open(args.load, encoding="utf-8") as fh:
            for line in fh:
                line = line.rstrip("\n")
                if not line.strip() or line.lstrip().startswith("#"): continue
                parts = line.split("\t")
                if len(parts) < 3:
                    print(f"  übersprungen (braucht 3 Tab-Felder): {line[:60]}"); continue
                add(con, parts[0].strip(), parts[1].strip(), parts[2].strip()); n += 1
        con.commit(); print(f"  {n} Korrekturen eingelesen aus {args.load}")

    if args.add:
        add(con, *[p.strip() for p in args.add]); con.commit(); print("  eingetragen")

    if args.remove:
        dn = makes.norm(args.remove)
        cur = con.execute("DELETE FROM make_override WHERE designation_norm = ?", (dn,))
        con.commit(); print(f"  {cur.rowcount} entfernt")

    if args.list or not (args.load or args.add or args.remove):
        rows = con.execute("""
            SELECT o.designation_norm, m.canonical, o.reason, o.created_at,
                   (SELECT COUNT(*) FROM vehicle_row r
                     WHERE r.designation_norm = o.designation_norm) AS rows_hit
            FROM make_override o JOIN make m ON m.id = o.make_id
            ORDER BY rows_hit DESC""").fetchall()
        print(f"  {len(rows)} Korrekturen")
        for dn, mk, reason, created, hit in rows:
            print(f"   {hit:5d} Zeilen  {dn[:34]:34s} -> {mk:18s}  {reason[:50]}")
    con.close()

if __name__ == "__main__":
    main()
