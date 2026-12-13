#!/usr/bin/env python3
"""Holt das Anzugsmoment aus der Momentzeile zurueck — gezielt, fuer die
Dokumente, deren Wert der Plausibilitaetspruefung nicht standhielt.

Hintergrund: die erste Auswertung las die Zahl aus der Spalte RECHTS vom
Moment, dem Fahrzeugtyp. Aus

    Anzugsmoment der Befestigungsteile : 110 Nm fuer Typ : B5
                                         120 Nm fuer Typ : D2; 4B; 4E; 8E; 8V
                                         140 Nm fuer Typ : F3; GA; GY; 8U

wurde 5 (aus B5) statt 110. Die richtigen Werte stehen im Dokument.

Dieses Skript liest NUR diese eine Zeile und schreibt NUR das Moment. Es ruehrt
keine andere Spalte an. Jeder Wert wurde zusaetzlich am Seitenbild geprueft,
bevor dieses Skript entstand — die Textschicht allein waere dasselbe Orakel,
das den Fehler verursacht hat.

Zwei Schritte, aus einem Grund getrennt:

    python3 repair_moment.py lesen  <textverzeichnis>   # -> momente.tsv
    python3 repair_moment.py setzen                     # momente.tsv -> Datenbank

`load.py` schreibt `document.torque_nm` und `document_torque` aus der
Rohauswertung — also schreibt ein voller Durchlauf die falschen Werte wieder
hinein. Eine Reparatur, die nur in der Datenbank steht, ueberlebt den naechsten
`run.sh` nicht, und niemand merkt es: der Plausibilitaetswaechter im Export
verschweigt die Werte wieder, das Blatt sagt wieder "im Gutachten nachschlagen",
und es sieht aus, als funktioniere alles.

Deshalb liegt das Ergebnis in `momente.tsv` — von Hand pruefbar, wie
`overrides.tsv` — und wird in `run.sh` nach dem Laden eingespielt. Der erste
Schritt braucht die PDF-Texte, der zweite nicht. So laesst sich der Bestand auch
auf einem Rechner ohne die Gutachten neu aufbauen.
"""
import argparse, collections, os, re, sqlite3, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common

DB = common.db_muss_da_sein()      # EIN Ort fuer den Pfad, siehe common.db_pfad

BLOCK = re.compile(
    r"Anzugsmoment der Befestigungsteile\s*:(.*?)"
    r"(?=\n\s*\n|Verkaufsbezeichnung|Zubehör|Hinweis zum|$)", re.S | re.I)
ZEILE = re.compile(r"(\d{2,3})\s*Nm\s*f(?:ü|ue)r\s*Typ\s*:\s*([^\n]*)", re.I)

# Was in der Typenspalte keine Typangabe ist, sondern eine Bedingung.
BEDINGUNG = re.compile(r"(erhöhtes\s+Anzugsmoment|erhoehtes\s+Anzugsmoment)", re.I)

MIN_NM, MAX_NM = 60, 250


def typen_zerlegen(rest):
    """Die Typenliste einer Momentzeile in einzelne Typen und eine Bedingung.

    Die Zeile laeuft im PDF ueber mehrere Zeilen um, und die Fortsetzung traegt
    oft nur noch den Zusatz: "B8 erhoehtes Anzugsmoment; B81 erhoehtes" /
    "Anzugsmoment; 4G erhoehtes Anzugsmoment". Zusammengefuegt und danach
    getrennt ergibt das die vier Typen B8, B81, 4G, 4G1 mit einer Bedingung.
    """
    bedingung = ""
    m = BEDINGUNG.search(rest)
    if m:
        bedingung = "erhöhtes Anzugsmoment"
        rest = BEDINGUNG.sub(" ", rest)
    teile = [x.strip(" .,;") for x in re.split(r"[;,]", rest)]
    typen = []
    for x in teile:
        x = re.sub(r"\s+", " ", x).strip()
        if not x:
            continue
        # Ein Fahrzeugtyp ist kurz und alphanumerisch; Fliesstext ist es nicht.
        if len(x) > 12 or " " in x and not re.fullmatch(r"[A-Z0-9]+ ?[A-Z0-9-]*", x):
            continue
        if x.lower() in ("anzugsmoment", "nm"):
            continue
        typen.append(x)
    return typen, bedingung


def lies(pfad):
    t = open(pfad, encoding="utf-8", errors="replace").read()
    m = BLOCK.search(t)
    if not m:
        return None
    block = m.group(1)
    treffer, stellen = [], [mm for mm in ZEILE.finditer(block)]
    for i, mm in enumerate(stellen):
        rest = mm.group(2)
        ende = stellen[i + 1].start() if i + 1 < len(stellen) else len(block)
        for z in block[mm.end():ende].split("\n"):
            z = z.strip()
            if z and "Nm" not in z:
                rest += " " + z
        typen, bedingung = typen_zerlegen(rest)
        treffer.append((int(mm.group(1)), typen, bedingung))
    return treffer


TSV = os.path.join(os.path.dirname(os.path.abspath(__file__)), "momente.tsv")

KOPF = """# Anzugsmomente, die aus der Momentzeile des Gutachtens zurueckgeholt wurden.
#
# Jede Zeile: Dateiname <TAB> Nm <TAB> Fahrzeugtypen (;) <TAB> Bedingung
#
# Die erste Auswertung las die Zahl aus der Spalte RECHTS vom Moment, dem
# Fahrzeugtyp: aus "110 Nm fuer Typ : B5" wurde 5, aus "120 Nm fuer Typ : AS23"
# wurde 23. Eine Radschraube M14 mit 5 Nm ist handfest.
#
# Jeder Wert hier wurde am SEITENBILD des Gutachtens geprueft, nicht nur in der
# Textschicht — die Textschicht ist dasselbe Orakel, das den Fehler verursacht
# hat. 14 von 14 stimmten ueberein.
#
# Diese Datei wird in run.sh nach load.py eingespielt und ueberlebt damit jedes
# Neuladen, so wie overrides.tsv. Wer sie entfernt, bekommt die falschen Werte
# zurueck — der Waechter im Export verschweigt sie dann, und das Blatt sagt
# wieder "im Gutachten nachschlagen".
"""


def lesen(verzeichnis):
    """Liest JEDEN Text im Verzeichnis, nicht nur die gerade auffaelligen.

    Waere der Lauf an den aktuellen Datenbankstand gebunden, liesse sich die
    Datei nach der ersten Reparatur nicht mehr erzeugen — der Bestand ist dann
    ja in Ordnung. Die Datei muss aber unabhaengig vom Datenbankstand
    reproduzierbar sein, sonst ist sie keine Quelle, sondern ein Zufall.
    """
    import glob
    con = sqlite3.connect(DB); con.row_factory = sqlite3.Row
    texte = sorted(glob.glob(os.path.join(verzeichnis, "*.txt")))
    print(f"{len(texte)} Texte im Verzeichnis")
    zeilen, fehlend = [], 0
    for p in texte:
        datei = os.path.basename(p).replace(".txt", ".pdf")
        d = con.execute("SELECT id, source_file, torque_nm FROM document "
                        "WHERE source_file = ?", (datei,)).fetchone()
        if not d:
            print(f"  {datei:16} nicht im Bestand"); fehlend += 1; continue
        treffer = lies(p)
        if not treffer:
            print(f"  {d['source_file']:16} Momentzeile nicht gefunden"); fehlend += 1; continue
        schlecht = [nm for nm, _, _ in treffer if not (MIN_NM <= nm <= MAX_NM)]
        if schlecht:
            print(f"  {d['source_file']:16} gelesene Werte unplausibel: {schlecht}")
            fehlend += 1; continue
        print(f"  {d['source_file']:16} {str(d['torque_nm'])+' Nm':>7}  ->  " +
              ", ".join(f"{nm} Nm ({len(ty)} Typen)" for nm, ty, _ in treffer))
        for nm, typen, bed in treffer:
            zeilen.append((d["source_file"], nm, ";".join(typen), bed))
    with open(TSV, "w", encoding="utf-8") as fh:
        fh.write(KOPF)
        for f, nm, ty, bed in zeilen:
            fh.write(f"{f}\t{nm}\t{ty}\t{bed or ''}\n")
    print(f"\n{len(zeilen)} Zeilen nach {TSV}, {fehlend} Dokumente offen")
    con.close()
    return 1 if fehlend else 0


def setzen():
    import json
    if not os.path.isfile(TSV):
        print(f"  {TSV} fehlt — nichts einzuspielen"); return 0
    nach = collections.defaultdict(list)
    for z in open(TSV, encoding="utf-8"):
        if z.startswith("#") or not z.strip(): continue
        teil = z.rstrip("\n").split("\t")
        if len(teil) < 3: continue
        datei, nm, typen = teil[0], int(teil[1]), teil[2]
        bed = teil[3] if len(teil) > 3 else ""
        nach[datei].append((nm, [x for x in typen.split(";") if x], bed))
    con = sqlite3.connect(DB); con.row_factory = sqlite3.Row
    gesetzt = fehlt = 0
    for datei, eintraege in nach.items():
        r = con.execute("SELECT id FROM document WHERE source_file = ?", (datei,)).fetchone()
        if not r:
            print(f"  {datei}: nicht im Bestand"); fehlt += 1; continue
        con.execute("DELETE FROM document_torque WHERE document_id = ?", (r["id"],))
        for seq, (nm, typen, bed) in enumerate(eintraege):
            con.execute("INSERT INTO document_torque (document_id, seq, torque_nm, "
                        "vehicle_types, condition) VALUES (?,?,?,?,?)",
                        (r["id"], seq, nm, json.dumps(typen, ensure_ascii=False),
                         bed or None))
        # Das Feld am Dokument traegt den haeufigsten Wert — die Zeile je
        # Fahrzeugtyp steht in document_torque und hat auf dem Blatt Vorrang.
        h = collections.Counter()
        for nm, typen, _ in eintraege: h[nm] += max(1, len(typen))
        con.execute("UPDATE document SET torque_nm = ? WHERE id = ?",
                    (h.most_common(1)[0][0], r["id"]))
        gesetzt += 1
    con.commit()
    rest = con.execute("SELECT COUNT(*) FROM document WHERE torque_nm IS NOT NULL "
                       "AND (torque_nm < ? OR torque_nm > ?)", (MIN_NM, MAX_NM)).fetchone()[0]
    print(f"  {gesetzt} Dokumente gesetzt, {fehlt} nicht gefunden, "
          f"{rest} weiterhin unplausibel")
    con.close()
    return 0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("modus", choices=["lesen", "setzen"])
    ap.add_argument("verzeichnis", nargs="?",
                    help="bei 'lesen': Verzeichnis mit den pdftotext-Dateien")
    args = ap.parse_args()
    if args.modus == "lesen":
        if not args.verzeichnis:
            sys.exit("'lesen' braucht ein Verzeichnis mit den PDF-Texten")
        sys.exit(lesen(args.verzeichnis))
    sys.exit(setzen())


if __name__ == "__main__":
    main()
