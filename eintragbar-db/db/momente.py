#!/usr/bin/env python3
"""Liest die Anzugsmomente je Fahrzeugtyp aus der Textschicht — ohne Modell.

    python3 momente.py lesen   <verzeichnis>   PDF -> momente_gelesen.tsv
    python3 momente.py pruefen <verzeichnis>   Fund gegen document_torque
    python3 momente.py setzen                  TSV -> Datenbank

WARUM. `deckung.tsv` nennt 82 Dokumente, in denen Anzugsmomente der Quelle im
Bestand nicht ankommen — mehr als bei jeder anderen Angabenart. Der Grund ist
nicht, dass die Zahl fehlt, sondern dass sie im Gutachten **je Fahrzeugtyp**
steht und die Rohauswertung nur eine oder zwei von vielen zurückgab:

    366-0028-16-WIRD-N5-12   Quelle 14 verschiedene Momente, Bestand 1

Das Werkstattblatt sagt dann „im Gutachten nachschlagen", obwohl der richtige
Wert dasteht und an seinen Typ gebunden ist. 69 von 179 Zeilen in
`document_torque` tragen überhaupt keine Typliste.

DIE FORM — und sie ist spaltenweise, nicht textlich:

    Anzugsmoment der Befestigungsteile         : 110 Nm für Typ : BJ; BJD; ER; KF;
                                                 KFE; LW; LWD; SE
                                                 120 Nm für Typ : GH; GJ
    Verkaufsbezeichnung:     MAZDA CX-30

Der Kopf steht in Spalte 0, jeder Wert hinter dem Doppelpunkt. Eine Zeile, die
bis auf die Wertspalte eingerückt ist, gehört noch zum Block; eine Zeile, die in
Spalte 0 beginnt (`Verkaufsbezeichnung:`), beendet ihn. Über 135 Gutachten
gezählt: 301 eingerückte Zeilen mit Nm (= ein neuer Wert), 61 eingerückte ohne
Nm (= Fortsetzung der Typliste), 213 flache (= Ende). Keine einzige
Zweifelhafte.

DIE FALLE, DIE EINE TEXTLICHE REGEL ZERRISSEN HÄTTE. Die Typliste bricht um,
und der Umbruch kann mitten durch den Zusatz „erhöhtes Anzugsmoment" gehen:

    145 Nm für Typ : CWB erhöhtes Anzugsmoment; CW0 erhöhtes
                     Anzugsmoment; GA0 erhöhtes Anzugsmoment; GF0 erhöhtes
                     Anzugsmoment

Drei Zeilen, und zwei davon beginnen mit dem Wort „Anzugsmoment". Die Regel
„Zeile enthält Anzugsmoment, also neuer Block" hätte hier die halbe Liste
verloren und wäre dabei still geblieben. Der Einzug entscheidet, nicht das Wort.

WAS SIE NICHT ENTSCHEIDET. Steht ein Typ unter ZWEI Momenten — in
366-0142-22/N1-11 trägt `GH` sowohl 110 als auch 120 Nm —, dann wird das
vermerkt und nicht aufgelöst. Ein Widerspruch der Quelle ist eine Angabe, keine
Störung. Die Hand entscheidet ihn in `momente.tsv`, am Seitenbild geprüft; diese
Datei liest nur.
"""
import argparse, collections, os, re, sqlite3, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import hersteller, common

DB  = common.db_pfad()
TSV = os.path.join(HERE, "momente_gelesen.tsv")
HAND = os.path.join(HERE, "momente.tsv")

RE_KOPF  = re.compile(r"^\s*Anzugsmoment der Befestigungsteile\s*:\s*(.*)$")
RE_MAKER = re.compile(r"^\s*Verwendungsbereich/Fz-Hersteller\s*:\s*(.+?)\s*$")
RE_NM    = re.compile(r"(\d{2,3})\s?Nm")
# „140 Nm ( bis *01*01 bzw. *01*NT23 ) für Typ : X" — die Klammer ist eine
# Bedingung an die Genehmigungsnummer, kein Teil des Wertes.
RE_EINTRAG = re.compile(r"(\d{2,3})\s?Nm\s*(?:\(([^)]*)\))?\s*"
                        r"(?:f(?:ü|ue)r\s*Typ\s*:\s*)?(.*)")
# Typ und Zusatz trennen. ZWEI Irrtümer stecken in dieser Zeile:
#
# 1. Eine enge Zeichenklasse (`[\w\-+/.]`) verwarf 43 tadellose Typangaben als
#    „unlesbar": `6*****`, `XA5P(S)(EU,M)`, `4J****`. Sterne und Klammern
#    gehören in diesen Gutachten zum Code.
# 2. „Der Typ ist das erste Wort" zerschnitt `1 KM`, `XM FL`, `GLE AMG` — Typen
#    MIT Leerzeichen. Gemerkt habe ich es daran, dass der Bestand `1 KM` führte
#    und mein Leser `1`; der Bestand hatte recht.
#
# Richtig ist: hinten eine der tatsächlich vorkommenden Zusatzfloskeln
# abschneiden, der Rest IST der Typ. Über 135 Gutachten gezählt gibt es genau
# zwei solche Floskeln (71 + 13 Vorkommen); die übrigen 14 vermeintlichen
# „Zusätze" waren Namensteile. Eine Liste, die man zählt, statt sie sich
# auszudenken.
ZUSAETZE = ("erhöhtes Anzugsmoment", "erhoehtes Anzugsmoment",
            "erhöht", "erhoeht")


def typ_trennen(stueck):
    """('1 KM', '') bzw. ('CWB', 'erhöhtes Anzugsmoment')."""
    s = " ".join(stueck.split())
    for z in ZUSAETZE:
        if s.lower().endswith(z.lower()) and len(s) > len(z):
            return s[:-len(z)].strip(), z
    return s, ""


def eintraege_aus_text(t, datei=""):
    """Alle Momentangaben eines Gutachtens, in Lesereihenfolge."""
    zl = t.split("\n")
    funde, marke, seq = [], "", 0
    i = 0
    while i < len(zl):
        m = RE_MAKER.match(zl[i])
        if m:
            marke = m.group(1); i += 1; continue
        k = RE_KOPF.match(zl[i])
        if not k:
            i += 1; continue

        # Wertspalte = Position hinter dem Doppelpunkt dieser Kopfzeile.
        spalte = zl[i].index(":") + 1
        rohzeilen = [k.group(1)]
        kopfzeile = i
        j = i + 1
        while j < len(zl):
            z = zl[j]
            if not z.strip():
                j += 1; continue                  # Leerzeile trennt nicht
            tiefe = len(z) - len(z.lstrip())
            if tiefe < spalte - 6:
                break                             # Spalte 0: Block zu Ende
            if RE_KOPF.match(z):
                break                             # neuer Kopf
            rohzeilen.append(z.strip())
            j += 1

        # Die Zeilen zu Einträgen bündeln: ein Eintrag beginnt bei „N Nm",
        # jede folgende Zeile ohne Nm setzt seine Typliste fort.
        gebuendelt = []
        for z in rohzeilen:
            if RE_NM.search(z) or not gebuendelt:
                gebuendelt.append(z)
            else:
                gebuendelt[-1] += " " + z
        for roh in gebuendelt:
            e = RE_EINTRAG.search(roh)
            if not e: continue
            nm, bedingung, rest = e.group(1), (e.group(2) or "").strip(), e.group(3)
            seq += 1
            typen = []
            for stueck in rest.split(";"):
                if not stueck.strip(): continue
                typ, zusatz = typ_trennen(stueck)
                if typ: typen.append((typ, zusatz))
            if not typen: typen = [("", "")]          # gilt für den ganzen Block
            for typ, zusatz in typen:
                funde.append({
                    "datei": datei, "zeile": kopfzeile + 1, "seq": seq,
                    "nm": int(nm), "typ": typ, "typ_zusatz": zusatz,
                    "bedingung": bedingung, "raw_make": marke,
                    "roh": " ".join(roh.split())[:160],
                })
        i = j
    return funde


def text(pfad):
    try:
        t, _ = hersteller.text_von(pfad)
        return t
    except hersteller.LeseFehler as e:
        sys.exit(f"ABBRUCH: {e}")


SPALTEN = ["datei", "zeile", "seq", "nm", "typ", "typ_zusatz", "bedingung",
           "raw_make", "roh"]


def lesen(verzeichnis):
    import qa_deckung
    pdfs = qa_deckung.finde_pdfs([verzeichnis])
    if not pdfs:
        sys.exit(f"ABBRUCH: unter {verzeichnis} liegt keine einzige PDF.")
    alle, ohne = [], 0
    for datei, pfad in sorted(pdfs.items()):
        t = text(pfad)
        if "Anzugsmoment der Befestigungsteile" not in t:
            ohne += 1; continue
        alle += eintraege_aus_text(t, datei)

    with open(TSV, "w", encoding="utf-8") as fh:
        fh.write("# Anzugsmomente je Fahrzeugtyp, stur aus der Textschicht.\n")
        fh.write("# ERZEUGT von momente.py lesen — von Hand nichts ändern.\n")
        fh.write("# Eine Zeile je (Moment, Fahrzeugtyp). Leerer Typ = der Wert\n")
        fh.write("# gilt für den ganzen Block, ohne Typeinschränkung.\n")
        fh.write("# typ_zusatz: was in der Quelle hinter dem Typ steht, z. B.\n")
        fh.write("#   „erhöhtes Anzugsmoment\". bedingung: der Klammerzusatz am\n")
        fh.write("#   Wert, z. B. „ab *01*NT15 bzw. *01*NT24\".\n")
        fh.write("\t".join(SPALTEN) + "\n")
        for e in alle:
            fh.write("\t".join(str(e[s]) for s in SPALTEN) + "\n")

    # Ein Typ, in dem noch „Typ :" oder „Nm" steht, ist kein Typ, sondern ein
    # Satzrest — das Muster hat die Vorsilbe nicht abgeschnitten. Genau so sah
    # es beim Auftraggeber aus, weil die Umlaute verdreht waren und „für Typ : "
    # darum nicht traf: 918 solche Angaben in 204 Dokumenten, und niemand
    # merkte es, weil eine Typliste ja „gefüllt" war.
    reste = [e for e in alle if re.search(r"\bTyp\b|\bNm\b", e["typ"])]
    if reste:
        print(f"\n  ACHTUNG: {len(reste)} Typangaben enthalten noch Satzreste, "
              f"z. B. {reste[0]['typ']!r}.")
        print("  Das Muster hat die Vorsilbe nicht getroffen — meist verdrehte")
        print("  Umlaute in der Textschicht. Diese Angaben sind unbrauchbar.")

    dateien = {e["datei"] for e in alle}
    werte = {(e["datei"], e["seq"]) for e in alle}
    ohne_typ = sum(1 for e in alle if not e["typ"])
    unlesbar = sum(1 for e in alle if not e["typ"] and e["typ_zusatz"])
    print(f"{len(pdfs) - ohne} PDF mit Momentzeile, {ohne} ohne")
    print(f"{len(werte)} Momentangaben in {len(dateien)} Dateien, "
          f"{len(alle)} Zeilen (je Typ) -> {TSV}")
    print(f"  {ohne_typ} ohne Typeinschränkung, davon {unlesbar} mit "
          "unlesbarem Typfeld")

    # Widersprüche der Quelle: derselbe Typ unter zwei verschiedenen Momenten.
    #
    # Der Schlüssel ist NICHT der Typ allein. Beim ersten Lauf waren es 80
    # „Widersprüche", und 79 davon blieben auch, als ich die Marke dazunahm —
    # aber fast alle verschwinden, sobald `typ_zusatz` mitzählt: die Quelle
    # schreibt `F3` mit 140 Nm und `F3 erhöhtes Anzugsmoment` mit 180. Das sind
    # zwei Angaben zu einem Typ, keine zwei Antworten auf eine Frage. Ebenso
    # trennt `bedingung` („ab *01*NT15") zwei Werte eines Typs nach
    # Genehmigungsstand. Wer danach nicht schlüsselt, erfindet Widersprüche.
    je = collections.defaultdict(set)
    for e in alle:
        if e["typ"]:
            je[(e["datei"], e["raw_make"], e["typ"],
                e["typ_zusatz"], e["bedingung"])].add(e["nm"])
    streit = {k: v for k, v in je.items() if len(v) > 1}
    if streit:
        print(f"\n  {len(streit)} Fälle, in denen die QUELLE denselben Typ — bei")
        print("  gleicher Marke, gleichem Zusatz und gleicher Bedingung — unter")
        print("  zwei Momenten führt. Nicht aufgelöst; das entscheidet die Hand")
        print("  in momente.tsv am Seitenbild:")
        for k, nms in sorted(streit.items())[:10]:
            print(f"    {k[0]:34} Typ {k[2]:10} {sorted(nms)} Nm")
    else:
        print("\n  kein Widerspruch: jeder Typ trägt bei gleicher Marke, gleichem")
        print("  Zusatz und gleicher Bedingung genau ein Moment")
    return 0


def tsv_lesen():
    if not os.path.isfile(TSV):
        sys.exit(f"ABBRUCH: {TSV} fehlt.\n"
                 "  Erst `momente.py lesen <verzeichnis>` laufen lassen.")
    with open(TSV, encoding="utf-8") as fh:
        zeilen = [l.rstrip("\n") for l in fh
                  if not l.startswith("#") and l.strip()]
    kopf = zeilen[0].split("\t")
    return [dict(zip(kopf, z.split("\t"))) for z in zeilen[1:]]


def hand_dateien():
    """Dokumente, deren Momente von Hand am Seitenbild geprüft sind."""
    if not os.path.isfile(HAND): return set()
    return {l.split("\t")[0] for l in open(HAND, encoding="utf-8")
            if not l.startswith("#") and l.strip()}


def pruefen(verzeichnis):
    import qa_deckung
    pdfs = qa_deckung.finde_pdfs([verzeichnis])
    if not pdfs:
        sys.exit(f"ABBRUCH: unter {verzeichnis} liegt keine einzige PDF.")
    con = qa_deckung.verbinden()
    ids = {r[0]: r[1] for r in con.execute(
        "SELECT source_file, id FROM document WHERE status = 'ok'")}

    # Verglichen wird (Moment, Fahrzeugtyp) auf BEIDEN Seiten.
    #
    # Der erste Lauf zählte links Momentangaben (5) und rechts Zeilen in
    # document_torque (20) — und meldete prompt drei Dateien, in denen der
    # Bestand „mehr" führe. Er führte dasselbe, nur anders geschnitten: in
    # manchen Dokumenten steht eine Zeile je Typ, in anderen eine Zeile mit
    # einer Typliste. Zwei Schnitte, eine Quote, kein Ergebnis
    # (FALLSTRICKE 6.7 — in einem Werkzeug, das ich eine Stunde vorher aus
    # genau diesem Grund geschrieben hatte).
    import json as _json
    q_ges = b_ges = 0
    luecke, ueberhang, fremd = [], [], 0
    for datei, pfad in sorted(pdfs.items()):
        t = text(pfad)
        if "Anzugsmoment der Befestigungsteile" not in t: continue
        e = eintraege_aus_text(t, datei)
        quelle = {(x["nm"], x["typ"]) for x in e}
        if datei not in ids:
            fremd += 1; continue
        bestand = set()
        for nm, tys in con.execute("SELECT torque_nm, vehicle_types FROM "
                                   "document_torque WHERE document_id = ?",
                                   (ids[datei],)):
            try: liste = _json.loads(tys or "[]")
            except ValueError: liste = []
            liste = [x for x in liste if x and x != "ALL"]
            bestand |= {(nm, x) for x in liste} or {(nm, "")}
        q_ges += len(quelle); b_ges += len(quelle & bestand)
        fehlt = len(quelle - bestand)
        # Eine Zeile OHNE Typliste im Bestand ist nicht „zuviel", sondern nur
        # unschärfer als die Quelle: sie nennt denselben Wert, ohne zu sagen,
        # für welchen Typ. Als Überhang gezählt hätte sie den Leser verdächtigt,
        # wo nichts zu verdächtigen ist.
        nm_quelle = {nm for nm, _ in quelle}
        zuviel = len([(nm, ty) for nm, ty in bestand - quelle
                      if ty or nm not in nm_quelle])
        if fehlt: luecke.append((fehlt, datei, len(quelle), len(quelle & bestand)))
        if zuviel: ueberhang.append((zuviel, datei, len(quelle), len(bestand)))

    print(f"Grundlage: PDF mit Momentzeile, die im Bestand stehen "
          f"({fremd} weitere nicht mitgezählt)")
    print(f"Quelle  : {q_ges} Paare (Moment, Fahrzeugtyp)")
    print(f"Bestand : {b_ges} ({100*b_ges/max(q_ges,1):.1f} %) davon belegt")
    if luecke:
        print(f"\n{len(luecke)} Dateien, in denen der Bestand zurückbleibt:")
        for n, d, q, b in sorted(luecke, reverse=True)[:15]:
            print(f"  {d:36} gelesen {q:3}  Bestand {b:3}  Gewinn {n}")
    if ueberhang:
        print(f"\n{len(ueberhang)} Dateien, in denen der Bestand MEHR führt — "
              "zuerst ist das eine Lücke DIESES Lesers,\nnicht eine erfundene "
              "Angabe. Drei davon im Seitenbild nachsehen (FALLSTRICKE 6.8):")
        for n, d, q, b in sorted(ueberhang, reverse=True)[:15]:
            print(f"  {d:36} gelesen {q:3}  Bestand {b:3}  zuviel {n}")
    con.close()
    return 0


def setzen():
    daten = tsv_lesen()
    import qa_deckung
    con = qa_deckung.verbinden()
    for sp, typ in (("raw_make", "TEXT"), ("typ_zusatz", "TEXT")):
        if sp not in {r[1] for r in con.execute("PRAGMA table_info(document_torque)")}:
            con.execute(f"ALTER TABLE document_torque ADD COLUMN {sp} {typ}")
            print(f"  Spalte document_torque.{sp} nachgelegt")

    ids = {r[0]: r[1] for r in con.execute(
        "SELECT source_file, id FROM document WHERE status = 'ok'")}
    # Von Hand geprüfte Dokumente bleiben unberührt. `repair_moment.py` läuft
    # ohnehin danach, aber ein Schritt, der sich auf die Reihenfolge eines
    # anderen verlässt, bricht beim ersten Umstellen (FALLSTRICKE 4.7).
    hand = hand_dateien()
    je_datei = collections.defaultdict(list)
    for z in daten:
        je_datei[z["datei"]].append(z)

    ersetzt = neu = uebersprungen = 0
    vorher_ges = 0
    for datei, zs in sorted(je_datei.items()):
        if datei not in ids: continue
        if datei in hand:
            uebersprungen += 1; continue
        did = ids[datei]
        vorher_ges += con.execute("SELECT COUNT(*) FROM document_torque "
                                  "WHERE document_id = ?", (did,)).fetchone()[0]
        con.execute("DELETE FROM document_torque WHERE document_id = ?", (did,))
        # Eine Zeile je Momentangabe, mit ihrer Typliste als JSON.
        nach_seq = collections.defaultdict(list)
        for z in zs: nach_seq[int(z["seq"])].append(z)
        for seq, (s, gruppe) in enumerate(sorted(nach_seq.items())):
            typen = [g["typ"] for g in gruppe if g["typ"]]
            zusatz = sorted({g["typ_zusatz"] for g in gruppe if g["typ_zusatz"]})
            con.execute("INSERT INTO document_torque (document_id, seq, torque_nm,"
                        " vehicle_types, condition, raw_make, typ_zusatz)"
                        " VALUES (?,?,?,?,?,?,?)",
                        (did, seq, int(gruppe[0]["nm"]),
                         __import__("json").dumps(typen, ensure_ascii=False),
                         gruppe[0]["bedingung"] or None,
                         gruppe[0]["raw_make"] or None,
                         "; ".join(zusatz) or None))
            neu += 1
        ersetzt += 1
    con.commit()

    print(f"{ersetzt} Dokumente ersetzt: {vorher_ges} Zeilen raus, {neu} rein "
          f"({neu - vorher_ges:+d})")
    if uebersprungen:
        print(f"  {uebersprungen} Dokumente übersprungen — ihre Momente stehen "
              "von Hand\n  in momente.tsv, am Seitenbild geprüft")
    mit = con.execute("SELECT COUNT(*) FROM document_torque "
                      "WHERE vehicle_types NOT IN ('[]','')").fetchone()[0]
    ges = con.execute("SELECT COUNT(*) FROM document_torque").fetchone()[0]
    print(f"  {mit} von {ges} Zeilen tragen jetzt eine Typliste")
    con.close()
    return 0


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("befehl", choices=["lesen", "pruefen", "setzen"])
    ap.add_argument("verzeichnis", nargs="?")
    a = ap.parse_args()
    if a.befehl == "setzen": return setzen()
    if not a.verzeichnis:
        ap.error(f"`{a.befehl}` braucht ein Verzeichnis mit den PDF")
    return lesen(a.verzeichnis) if a.befehl == "lesen" else pruefen(a.verzeichnis)


if __name__ == "__main__":
    sys.exit(main())
