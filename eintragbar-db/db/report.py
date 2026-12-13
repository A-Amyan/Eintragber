#!/usr/bin/env python3
"""
Prüfbericht. Beantwortet die Frage, die den Anlass gab: stimmt die Zuordnung?

  python3 report.py                  Überblick
  python3 report.py --make MG        alle Bezeichnungen einer Marke, mit Beleg
  python3 report.py --issues         offene Prüffälle
  python3 report.py --cross          Verdacht auf Markenverwechslung:
                                     eine Bezeichnung, die mehr als eine Marke
                                     trägt, und eine, deren Modellmuster einer
                                     anderen Marke gehört als der zugeordneten
  python3 report.py --row 12345      eine Zeile samt Fundstelle und Beleg
"""
import sqlite3, os, sys, re, json, collections

HERE = os.path.dirname(os.path.abspath(__file__))
con = sqlite3.connect(os.path.join(HERE, "eintragbar.db"))
con.row_factory = sqlite3.Row
n = lambda x: f"{x:,}".replace(",", ".")


def overview():
    g = lambda q, *a: con.execute(q, a).fetchone()[0]
    print("Bestand")
    for label, q in (
            ("Archive",            "SELECT COUNT(*) FROM archive"),
            ("Dokumente",          "SELECT COUNT(*) FROM document WHERE status='ok'"),
            ("davon nicht lesbar", "SELECT COUNT(*) FROM document WHERE status<>'ok'"),
            ("Anhänge",            "SELECT COUNT(*) FROM annex"),
            ("Fahrzeugzeilen",     "SELECT COUNT(*) FROM vehicle_row"),
            ("Auflagen-Codes",     "SELECT COUNT(*) FROM code"),
            ("mit Wortlaut",       "SELECT COUNT(DISTINCT code_id) FROM code_definition"),
            ("Nacharbeitsprofile", "SELECT COUNT(*) FROM rework_profile"),
            ("Marken",             "SELECT COUNT(DISTINCT make_id) FROM v_row_make")):
        print(f"  {label:22s} {n(g(q)):>10s}")

    total = g("SELECT COUNT(*) FROM vehicle_row")
    print("\nZuordnung")
    for r in con.execute("""SELECT method, COUNT(*) c, ROUND(AVG(confidence),3) k
                              FROM v_row_make GROUP BY method ORDER BY c DESC"""):
        print(f"  {r['method']:24s} {n(r['c']):>10s} {r['c']*100/total:5.1f} %"
              f"   Konfidenz {r['k']}")
    offen = total - g("SELECT COUNT(*) FROM v_row_make")
    print(f"  {'ohne Marke':24s} {n(offen):>10s} {offen*100/total:5.1f} %")

    print("\nOffene Prüffälle")
    for r in con.execute("""SELECT kind, COUNT(*) c FROM row_issue
                             WHERE closed_at IS NULL GROUP BY kind ORDER BY c DESC"""):
        print(f"  {r['kind']:24s} {n(r['c']):>10s}")

    print("\nAbdeckung je Felgenmarke")
    for r in con.execute("""
        SELECT ar.brand, ar.pdf_count,
               COUNT(DISTINCT d.id)  docs,
               SUM(CASE WHEN d.status='ok' THEN 1 ELSE 0 END) ok,
               (SELECT COUNT(*) FROM vehicle_row vr JOIN annex an ON an.id=vr.annex_id
                 JOIN document dd ON dd.id=an.document_id WHERE dd.archive_id=ar.id) rows
          FROM archive ar LEFT JOIN document d ON d.archive_id=ar.id
         GROUP BY ar.id ORDER BY rows DESC"""):
        share = f"{r['ok']*100//r['pdf_count']:>3d} %" if r['pdf_count'] else "   —"
        print(f"  {r['brand']:20s} {r['ok'] or 0:>4} von {r['pdf_count']:>4} PDF  {share}"
              f"   {n(r['rows'] or 0):>8s} Zeilen")

    print("\nMarken nach Zeilenzahl")
    rows = con.execute("""SELECT m.name, COUNT(*) c FROM v_row_make v
                            JOIN make m ON m.id=v.make_id GROUP BY m.name ORDER BY c DESC""").fetchall()
    for r in rows:
        print(f"  {r['name']:22s} {n(r['c']):>8s}")


def per_make(make):
    rows = con.execute("""
        SELECT r.sales_designation model, COUNT(*) c, v.method, MIN(v.confidence) k,
               MIN(v.evidence) ev
          FROM v_row_make v JOIN vehicle_row r ON r.id=v.row_id
          JOIN make m ON m.id=v.make_id
         WHERE m.name = ? COLLATE NOCASE
         GROUP BY r.sales_designation, v.method ORDER BY c DESC""", (make,)).fetchall()
    if not rows:
        print(f"keine Zeilen für „{make}“. Vorhanden:")
        print("  " + ", ".join(r[0] for r in con.execute(
            "SELECT DISTINCT m.name FROM v_row_make v JOIN make m ON m.id=v.make_id ORDER BY 1")))
        return
    print(f"{make} — {len(rows)} Bezeichnungen, {n(sum(r['c'] for r in rows))} Zeilen\n")
    for r in rows:
        print(f"  {r['c']:>5}  {r['model'][:46]:46s} {r['method']:22s} "
              f"{r['k']:.2f}  {(r['ev'] or '')[:40]}")


def issues():
    for r in con.execute("""SELECT kind, rows, sales_designation, declared_manufacturer, detail
                              FROM v_open_issues LIMIT 60"""):
        print(f"  {r['rows']:>5}  {r['kind']:16s} {(r['sales_designation'] or '')[:34]:34s} "
              f"{(r['detail'] or '')[:76]}")


def cross():
    """Zwei Verdachtsmuster, die eine Verwechslung sichtbar machen."""
    print("A) Bezeichnungen, die unter mehr als einer Marke stehen")
    found = False
    for r in con.execute("""
        SELECT r.sales_designation model, COUNT(DISTINCT v.make_id) k,
               GROUP_CONCAT(DISTINCT m.name) makes, COUNT(*) c
          FROM v_row_make v JOIN vehicle_row r ON r.id=v.row_id
          JOIN make m ON m.id=v.make_id
         WHERE COALESCE(r.sales_designation,'') <> ''
         GROUP BY r.sales_designation HAVING k > 1 ORDER BY c DESC"""):
        print(f"  {r['c']:>5}  {r['model'][:40]:40s} {r['makes']}")
        found = True
    if not found: print("  keine")

    print("\nB) Zuordnung, der ein Modellmuster einer anderen Marke widerspricht")
    pats = [(re.compile(p, re.I), m) for p, m in con.execute("""
        SELECT p.pattern, mk.name FROM model_pattern p JOIN make mk ON mk.id=p.make_id
         ORDER BY p.priority, p.id""")]
    agg = collections.Counter()
    for make, model, c in con.execute("""
            SELECT m.name, r.sales_designation, COUNT(*) FROM v_row_make v
              JOIN vehicle_row r ON r.id=v.row_id JOIN make m ON m.id=v.make_id
             WHERE COALESCE(r.sales_designation,'') <> ''
             GROUP BY m.name, r.sales_designation"""):
        for rx, owner in pats:
            if owner != make and rx.search(model):
                # Nennt die Bezeichnung die zugeordnete Marke ausdrücklich, ist
                # es eine gemeinsame Zeile zweier Marken, kein Fehler.
                agg[(make, owner, model)] += c
                break
    if not agg:
        print("  keine")
    else:
        for (make, owner, model), c in agg.most_common(40):
            print(f"  {c:>5}  zugeordnet {make:18s} Muster gehört {owner:18s} {model[:44]}")
        print(f"\n  {len(agg)} Fälle. Prüfen und entweder vocab.sql ergänzen oder, wenn die "
              f"Zeile wirklich\n  beide Marken betrifft, mit row_make_override festlegen.")


def one_row(rid):
    r = con.execute("SELECT * FROM vehicle_row WHERE id=?", (rid,)).fetchone()
    if not r: sys.exit(f"keine Zeile {rid}")
    p = con.execute("SELECT * FROM v_row_provenance WHERE row_id=?", (rid,)).fetchone()
    v = con.execute("""SELECT m.name, v.method, v.confidence, v.evidence FROM v_row_make v
                         JOIN make m ON m.id=v.make_id WHERE v.row_id=?""", (rid,)).fetchone()
    print(f"Zeile {rid}")
    print(f"  Bezeichnung   {r['sales_designation']}")
    print(f"  Reifen        {r['tire_size']}   LI {r['tire_load_index']}   "
          f"{r['power_kw_from']}–{r['power_kw_to']} kW")
    print(f"  Typ           {r['chassis_types']}")
    print(f"  Genehmigung   {r['type_approvals']}")
    print(f"\n  Marke         {v['name'] if v else '— keine'}")
    if v: print(f"  Beleg         {v['method']}, Konfidenz {v['confidence']}: {v['evidence']}")
    print(f"\n  Fundstelle    {p['wheel_brand']} · {p['approval_type']} "
          f"{p['gutachten_number']} · Anhang {p['annex_number']} · Zeile {p['row_index']}")
    print(f"  Datei         {p['source_file']}")
    print(f"  Familie       {p['format_family']} / Namensraum {p['code_namespace']}")
    codes = con.execute("""SELECT c.code, rc.scope,
                             (SELECT text FROM code_definition WHERE code_id=c.id LIMIT 1) t
                           FROM row_code rc JOIN code c ON c.id=rc.code_id
                          WHERE rc.row_id=? ORDER BY rc.scope, c.code""", (rid,)).fetchall()
    print(f"\n  Auflagen ({len(codes)})")
    for c in codes:
        print(f"    {c['scope']:9s} {c['code']:5s} {(c['t'] or '— Wortlaut fehlt')[:90]}")
    for i in con.execute("SELECT kind, detail FROM row_issue WHERE row_id=?", (rid,)):
        print(f"\n  Prüffall      {i['kind']}: {i['detail']}")


if __name__ == "__main__":
    a = sys.argv[1:]
    if   "--make"   in a: per_make(a[a.index("--make") + 1])
    elif "--issues" in a: issues()
    elif "--cross"  in a: cross()
    elif "--row"    in a: one_row(int(a[a.index("--row") + 1]))
    else: overview()
