#!/usr/bin/env python3
"""Welcher Hersteller gehört zu welcher Fahrzeugzeile.

Ein eigener Schritt, getrennt vom Laden, damit er wiederholbar und prüfbar ist:
die Rohdaten bleiben unberührt, und jeder Lauf schreibt neben das Ergebnis, WORAUS
es folgt (make_method) und wie belastbar das ist (make_confidence).

Die Methoden, in dieser Reihenfolge. Die erste, die greift, gewinnt.

  override            Von Hand eingetragen in make_override. Gewinnt immer.
  row                 Die Zeile nennt ihren Hersteller selbst.
  annex_single        Der Anhang nennt genau einen Hersteller — dann gilt er für
                      jede Zeile des Anhangs. Kein Spielraum.
  designation_prefix  Die Verkaufsbezeichnung beginnt mit einem Herstellernamen,
                      der auch in der Kopfzeile des Dokuments steht ("FORD MONDEO"
                      in einem Anhang, der FORD führt). Das Dokument sagt beides.
  document_pair       Die Nacharbeitstabelle DESSELBEN Dokuments nennt für diese
                      Verkaufsbezeichnung einen Hersteller. Diese Tabelle hat eine
                      Herstellerspalte, die Fahrzeugtabelle oft nicht.
  row_name_prefix     Die Familie TÜV Rheinland führt keine Herstellerspalte,
                      sondern schreibt Hersteller und Modell in eine Zelle:
                      "Audi A3", "Aiways U5". In einem Dokument, dessen Kopfzeile
                      gar keinen Fahrzeughersteller nennt, ist der erste Teil
                      dieser Zelle die Herstellerangabe des Dokuments — die Spalte
                      wird gelesen, nicht geraten.
  corpus_pair         Ein anderes Dokument nennt für dieselbe Verkaufsbezeichnung
                      einen Hersteller, und dieser steht in der Kopfzeile dieses
                      Dokuments. Beide Bedingungen müssen gelten.

Was keine dieser Methoden belegt, bleibt unresolved. Es wird NICHT geraten: aus
einem Modellnamen auf die Marke zu schliessen hat genau die Vermischung erzeugt,
die diese Datenbank beseitigt. Solche Zeilen bleiben in der Datenbank, erscheinen
aber nicht im Markenindex, und
    SELECT * FROM v_document_needs_reextraction
nennt die Dokumente, deren Herstellerspalte nachextrahiert werden muss.

    python3 resolve.py            auflösen und Bericht ausgeben
    python3 resolve.py --report   nur berichten, nichts schreiben
"""
import argparse, collections, json, os, sqlite3
import common
import makes

DB = common.db_muss_da_sein()     # EIN Ort fuer den Pfad

CERTAIN = ("override", "row", "annex_single", "designation_prefix",
           "row_name_prefix", "document_pair", "corpus_pair")
ALL_MAKES = list(makes.VEHICLE_MAKES)


def resolve(con, dry=False):
    make_ids = {c: i for i, c in con.execute("SELECT id, canonical FROM make")}

    # ---- Kopfzeilen-Hersteller je Dokument, in Reihenfolge
    header = collections.defaultdict(list)
    for doc_id, seq, mid, canonical in con.execute("""
            SELECT dm.document_id, dm.seq, dm.make_id, m.canonical
            FROM document_manufacturer dm
            LEFT JOIN make m ON m.id = dm.make_id
            ORDER BY dm.document_id, dm.seq"""):
        if mid: header[doc_id].append((mid, canonical))

    # ---- Belege aus den Nacharbeitstabellen: (Dokument, Bezeichnung) -> Hersteller
    # Nur was das Dokument SELBST geschrieben hat (raw_make) zählt als Beleg.
    # Der Resolver trägt am Ende auch geerbte Hersteller in rework_profile ein; die
    # dürfen beim nächsten Lauf nicht als Beleg zurückkommen, sonst hängt das
    # Ergebnis davon ab, wie oft der Resolver gelaufen ist.
    doc_pair, corpus_pair = {}, collections.defaultdict(collections.Counter)
    for doc_id, dnorm, mid in con.execute("""
            SELECT document_id, designation_norm, make_id FROM rework_profile
            WHERE make_id IS NOT NULL AND raw_make IS NOT NULL
              AND designation_norm <> ''"""):
        doc_pair.setdefault((doc_id, dnorm), mid)
        corpus_pair[dnorm][mid] += 1

    # ---- Belege aus Zeilen, die ihren Hersteller selbst nennen (Spalte vorhanden)
    for dnorm, mid, n in con.execute("""
            SELECT designation_norm, make_id, COUNT(*) FROM vehicle_row
            WHERE raw_make IS NOT NULL AND make_id IS NOT NULL
              AND designation_norm <> '' GROUP BY designation_norm, make_id"""):
        corpus_pair[dnorm][mid] += n

    # ---- Von Hand eingetragene Korrekturen
    ov_doc, ov_any = {}, {}
    for dnorm, doc_id, mid in con.execute(
            "SELECT designation_norm, document_id, make_id FROM make_override"):
        (ov_doc if doc_id else ov_any)[(dnorm, doc_id) if doc_id else dnorm] = mid

    rows = con.execute("""
        SELECT id, document_id, designation, designation_norm, make_id, raw_make
        FROM vehicle_row ORDER BY document_id, seq""").fetchall()

    # ---------------------------------------------------------------- erster Gang
    # Nur Methoden, die nicht davon abhängen, dass die Kopfzeile vollständig ist:
    # eine Korrektur, eine Zeile mit eigener Herstellerangabe, oder eine Zeile, die
    # die Marke selbst ausschreibt. Diese drei sind unabhängig voneinander belegt.
    settled = {}
    for row_id, doc_id, des, dnorm, had_mid, raw_make in rows:
        cand = [c for _, c in header[doc_id]]
        spelled = makes.prefix_make(des or "", ALL_MAKES)
        if (dnorm, doc_id) in ov_doc:
            settled[row_id] = (ov_doc[(dnorm, doc_id)], "override")
        elif dnorm in ov_any:
            settled[row_id] = (ov_any[dnorm], "override")
        elif raw_make and had_mid:
            settled[row_id] = (had_mid, "row")
        elif spelled:
            # Nennt die Zeile selbst eine Marke, ist das der genauere Beleg — auch
            # genauer als eine eindeutige Kopfzeile. Der Cadillac BLS steht in einem
            # SAAB-Anhang, weil er auf dem SAAB 9-3 aufbaut, der MINI Countryman in
            # einem BMW-Anhang. Die Werkstatt sucht nach dem, was die Zeile nennt.
            settled[row_id] = (make_ids[spelled],
                               "designation_prefix" if cand else "row_name_prefix")

    # Aus dem ersten Gang und den Nacharbeitstabellen wird das Korpuswissen gebaut:
    # Bezeichnung -> Hersteller, aber nur, wo der ganze Korpus sich einig ist.
    by_row = {r[0]: r for r in rows}
    for row_id, (mid, _m) in settled.items():
        dnorm = by_row[row_id][3]
        if dnorm: corpus_pair[dnorm][mid] += 1
    corpus = {d: c.most_common(1)[0][0] for d, c in corpus_pair.items() if len(c) == 1}
    conflicting = {d for d, c in corpus_pair.items() if len(c) > 1}

    # ---- Welche Kopfzeilen sind überhaupt vollständig?
    # Mehrere Anhänge nennen genau einen Hersteller, enthalten aber nachweislich
    # Zeilen anderer Marken: der SEAT Leon in einem AUDI-Anhang, der Volvo V70 in
    # einem FORD-Anhang. Dort hat die Extraktion nur den ersten Hersteller der
    # Spalte erfasst. Eine solche Kopfzeile ist kein Beleg mehr — auch nicht für
    # die übrigen Zeilen desselben Dokuments, denn dieselbe Spalte fehlt ja überall.
    # Widerlegt wird eine Kopfzeile durch eine Zeile, deren Marke anderswo belegt
    # ist und nicht in der Kopfzeile steht.
    truncated = set()
    for row_id, doc_id, des, dnorm, had_mid, raw_make in rows:
        if not header[doc_id]: continue
        in_header = {m for m, _ in header[doc_id]}
        evidence = None
        if row_id in settled:                 evidence = settled[row_id][0]
        elif (doc_id, dnorm) in doc_pair:     evidence = doc_pair[(doc_id, dnorm)]
        elif dnorm in corpus:                 evidence = corpus[dnorm]
        if evidence and evidence not in in_header:
            truncated.add(doc_id)

    # ---------------------------------------------------------------- zweiter Gang
    stat = collections.Counter()
    updates = []
    for row_id, doc_id, des, dnorm, had_mid, raw_make in rows:
        cand = [c for _, c in header[doc_id]]
        mid = method = None

        if row_id in settled:
            mid, method = settled[row_id]
        elif (doc_id, dnorm) in doc_pair:
            mid, method = doc_pair[(doc_id, dnorm)], "document_pair"
        elif dnorm in corpus:
            # Korpuswissen schlägt die Kopfzeile. Mehrere Anhänge nennen genau
            # einen Hersteller, enthalten aber Zeilen anderer Marken — der Leon in
            # einem AUDI-Anhang, der Volvo V70 in einem FORD-Anhang. Die Kopfzeile
            # dieser Dokumente ist unvollständig extrahiert und damit kein Beleg;
            # dass ein anderes Dokument "SEAT LEON" ausschreibt, ist einer.
            mid, method = corpus[dnorm], "corpus_pair"
        elif (len(header[doc_id]) == 1 and dnorm not in conflicting
              and doc_id not in truncated):
            mid, method = header[doc_id][0][0], "annex_single"

        if method:
            conf, note = "certain", None
        else:
            conf, mid, method = "none", None, "unresolved"
            note = ("Bezeichnung widersprüchlich belegt" if dnorm in conflicting else
                    "Kopfzeile des Anhangs unvollständig extrahiert"
                    if doc_id in truncated else
                    f"{len(cand)} Hersteller im Anhang, kein Beleg in der Zeile")
        stat[method] += 1
        updates.append((mid, method, conf, note, row_id))

    if not dry:
        con.executemany("UPDATE vehicle_row SET make_id = ?, make_method = ?, "
                        "make_confidence = ?, make_note = ? WHERE id = ?", updates)
        # Nacharbeitsprofile ohne eigene Herstellerangabe erben die des Anhangs,
        # aber nur wenn er eindeutig ist.
        con.execute("""
            UPDATE rework_profile SET make_id = (
              SELECT dm.make_id FROM document_manufacturer dm
              WHERE dm.document_id = rework_profile.document_id)
            WHERE make_id IS NULL AND (
              SELECT COUNT(*) FROM document_manufacturer dm
              WHERE dm.document_id = rework_profile.document_id) = 1""")
        con.execute("INSERT INTO resolve_run (rows_total, by_method) VALUES (?,?)",
                    (len(updates), json.dumps(dict(stat), ensure_ascii=False)))
        con.commit()
    return stat


def report(con):
    total = con.execute("SELECT COUNT(*) FROM vehicle_row").fetchone()[0]
    print("\n  Zuordnung der Fahrzeugzeilen")
    print("  " + "-" * 62)
    for method, n in con.execute("""
            SELECT make_method, COUNT(*) FROM vehicle_row
            GROUP BY make_method ORDER BY COUNT(*) DESC"""):
        flag = "belegt  " if method in CERTAIN else "OFFEN   "
        print(f"  {flag} {method:20s} {n:7,d}  {n*100/total:5.1f}%".replace(",", "."))
    certain = con.execute("SELECT COUNT(*) FROM vehicle_row "
                          "WHERE make_confidence = 'certain'").fetchone()[0]
    print("  " + "-" * 62)
    print(f"           belegt insgesamt     {certain:7,d}  "
          f"{certain*100/total:5.1f}%".replace(",", "."))

    print("\n  Marken im Index (nur belegte Zuordnungen)")
    mk = con.execute("SELECT make, COUNT(*) n FROM v_row_resolved "
                     "GROUP BY make ORDER BY n DESC").fetchall()
    print(f"  {len(mk)} Marken")
    for name, n in mk:
        print(f"     {n:6,d}  {name}".replace(",", "."))

    open_docs = con.execute("SELECT COUNT(*), SUM(rows_open) "
                            "FROM v_document_needs_reextraction").fetchone()
    print(f"\n  Nachzuextrahieren: {open_docs[0]} Dokumente, "
          f"{open_docs[1] or 0} offene Zeilen")
    for _id, folder, brand, src, fam, nmk, nr, nc, no in con.execute(
            "SELECT * FROM v_document_needs_reextraction LIMIT 10"):
        print(f"     {no:5d} offen / {nr:5d} Zeilen, {nmk:2d} Hersteller  {src[:44]}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--db", default=DB)
    ap.add_argument("--report", action="store_true", help="nur berichten")
    args = ap.parse_args()
    con = sqlite3.connect(args.db)
    con.execute("PRAGMA foreign_keys = ON")
    resolve(con, dry=args.report)
    report(con)
    con.close()

if __name__ == "__main__":
    main()
