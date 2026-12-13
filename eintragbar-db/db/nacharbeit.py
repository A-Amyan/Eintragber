#!/usr/bin/env python3
"""Liest die Nacharbeitsprofile aus der Textschicht — ohne Sprachmodell.

    python3 nacharbeit.py lesen   <verzeichnis>   PDF -> nacharbeit.tsv
    python3 nacharbeit.py pruefen <verzeichnis>   Fund gegen rework_profile

WARUM OHNE MODELL. `deckung.tsv` zeigt 21 Dokumente, in denen die Quelle
Nacharbeitsmasse führt und der Bestand KEIN einziges Profil hat, und weitere 30
mit Teilverlust — zusammen 400 von 761 Massangaben. Alle 21 sind kurz (5 bis 21
Seiten) und wurden als ganze Datei gesandt, nicht stückweise: es ist also kein
Zuschnittfehler. Das Modell hat die Tabelle schlicht nicht zurückgegeben, mal
ganz, mal zur Hälfte.

Und das ausgerechnet bei der regelmässigsten Tabelle des ganzen Bestands. Über
135 lokale Gutachten gezählt: 835 Blöcke „Nacharbeit Radhausausschnitt-
kantenbereich", 802 Blöcke „Aufweiten …", und in jedem der 751 Fahrzeugköpfe
stehen dieselben fünf Felder. Was eine feste Form hat, gehört nicht vor ein
Modell, das jedes Mal neu entscheidet. Diese Datei liest sie stur.

DIE FORM

    Nacharbeitsprofile Fahrzeug
    Fahrzeug:
           Hersteller:      KIA MOTORS
           Fahrzeugtyp:     QV1
           Genehm.Nr.:      e4*2018/858*00310*..
           Handelsbez.:     EV2
           Variante(n):
    Nacharbeit Radhausausschnittkantenbereich:
                 Auflagen        Nacharbeit im Bereich        Achse
                                von [mm]      bis [mm]
                    27B          x = 250       y = 250         HA
    Aufweiten Radhausausschnittkantenbereich:
                 Auflagen        Im Bereich      Aufweiten     Achse
                                von [mm] bis [mm]  um [mm]
                    27H          x = 250  y = 250      8        HA

ZU x UND y. Die Spalte heisst „von [mm] / bis [mm]", die Zelle sagt „x = 250 /
y = 250". Das ist KEINE Spanne von 250 bis 250. Es sind zwei Strecken von der
Radmitte aus in entgegengesetzte Richtungen: x in Fahrtrichtung, y entgegen.
Der bearbeitete Bereich ist x + y breit und liegt mittig über der Radmitte.
Diese Lesart hat 9.472 Profile im Bestand einmal falsch gehabt
(FALLSTRICKE 2.13) — deshalb heissen die Felder hier `x_mm`/`y_mm` und nicht
`von`/`bis`.

DREI ABWEICHUNGEN, die die Zeilenform in der Wirklichkeit hat. Keine davon ist
gedacht; alle drei sind gezählt:

  * 31 Zeilen schreiben „x = 250  x = 250" — zweimal x statt x und y. Ein
    Tippfehler der Verfasser. Die zweite Zahl ist trotzdem y, und die Zeile
    wird gelesen, aber als `abweichung = zweimal_x` vermerkt. Stillschweigend
    zu heilen hiesse, einen Quellfehler zu verstecken.
  * 26 Zeilen haben ein Dezimalkomma in der Aufweitung („7,5").
  * Seitenumbrüche schneiden mitten in die Tabelle. Zwischen zwei Datenzeilen
    können Kopfzeile, Fusszeile und der senkrechte Vermerk „§22 54566*09"
    stehen. Darum wird zeilenweise gesucht und nicht blockweise geschnitten.

WAS SIE NICHT ENTSCHEIDET. Sie ordnet keine Marke zu und prüft keine
Plausibilität. Sie liest, was dasteht, und schreibt daneben, woher es stammt
(Datei, Zeilennummer). Das Zuordnen macht `resolve.py`, das Prüfen `qa_*`.
Eine Stufe, eine Aufgabe — sonst weiss am Ende niemand, welche Stufe geraten
hat.
"""
import argparse, collections, json, os, re, sqlite3, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import hersteller
import makes, common                            # norm() für designation_norm

DB  = os.environ.get("EB_DB", os.path.join(HERE, "eintragbar.db"))
TSV = os.path.join(HERE, "nacharbeit.tsv")

ABSCHNITT = "Nacharbeitsprofile Fahrzeug"
T_NACHARBEIT = re.compile(r"^\s*Nacharbeit Radhausausschnitt", re.I)
T_AUFWEITEN  = re.compile(r"^\s*Aufweiten Radhausausschnitt", re.I)

# Kopffelder des Fahrzeugs. Alle fünf kommen in 751 von 751 Köpfen vor.
KOPF = {
    "raw_make":    re.compile(r"^\s*Hersteller:\s*(.+?)\s*$"),
    "vehicle_type": re.compile(r"^\s*Fahrzeugtyp:\s*(.+?)\s*$"),
    "approval":    re.compile(r"^\s*Genehm\.?\s?Nr\.?:\s*(.+?)\s*$"),
    "designation": re.compile(r"^\s*Handelsbez\.?:\s*(.+?)\s*$"),
    # „Variante(n)" bricht in fünf Dateien zu „Variante n" um.
    "variant":     re.compile(r"^\s*Variante\s?\(?n\)?:\s*(.*?)\s*$"),
}

# CODE  [xy] = N  [xy] = N  [um]  VA|HA
#
# BEIDE Marken werden gelesen, nicht nur die zweite. Die erste Fassung verlangte
# vorn ein festes „x" und übersprang damit 116 Zeilen der Form „y = 140 y = 220"
# stillschweigend — und ich habe die zugehörigen Zeilen des Bestands daraufhin
# in einem Bericht als erfunden bezeichnet. Sie waren echt (FALLSTRICKE 6.8).
# Das Gleichheitszeichen und sogar die Marke fehlen in einzelnen Zellen. Beides
# steht so in der Quelle, jeweils zwischen tadellosen Nachbarzeilen:
#     27F   x230      y = 300   30   HA      (Gleichheitszeichen fehlt)
#     27F     0       y = 300   25   HA      (Marke fehlt ganz; x ist null)
# Eine Zelle ohne Marke wird als „·" vermerkt, nicht zu x ergänzt. Mindestens
# eine der beiden Zellen MUSS eine Marke tragen, sonst ist die Zeile keine
# Masszeile und das Muster würde beliebige Zahlenpaare einsammeln.
ZELLE = r"(?:([xy])\s*=?\s*)?(\d{1,4})"
ZEILE = re.compile(r"^\s*([A-Z0-9]{2,4})\s+" + ZELLE + r"\s+" + ZELLE +
                   r"(?:\s+(\d{1,3}(?:[.,]\d+)?))?\s+(VA|HA|VA/HA)\s*$")

# Wie die beiden Zahlen einer Zeile zu lesen sind. Über 135 Gutachten gezählt:
#
#   x/y   5445 Zeilen   zwei Strecken von der Radmitte aus in
#                       entgegengesetzte Richtungen; bearbeitet wird x + y,
#                       mittig über der Radmitte.
#   y/y    116 Zeilen   beide Strecken entgegen der Fahrtrichtung: eine Spanne
#                       VON a BIS b, die die Radmitte NICHT überspannt. 85 von
#                       116 haben a < b, was dazu passt. Fast nur bei 27U/27V,
#                       und 27U lautet „Kürzen der Befestigungslasche der
#                       Heckschürzenbefestigung" — hinter dem Rad, nicht um es
#                       herum. Das ist keine Schreibschwäche, sondern eine
#                       andere Angabe.
#   x/x     31 Zeilen   ungeklärt. Für eine Spanne müsste a < b sein; das gilt
#                       nur in 5 von 31, in 16 ist a > b und in 10 sind beide
#                       gleich. Diese Zeilen werden gelesen und als
#                       `marker = x/x` vermerkt, aber es wird KEINE Gesamtbreite
#                       aus ihnen errechnet. Eine Zahl, deren Richtung unklar
#                       ist, darf nicht auf ein Werkstattblatt.
#
# Darum heissen die Felder `mass_a_mm`/`mass_b_mm` und nicht `x`/`y`: der Name
# darf nicht behaupten, was erst der Marker entscheidet.
#   ·y     Marke fehlt in der Quelle; a ist dort stets 0. Gelesen wie x/y,
#          aber eigens vermerkt, damit die Lücke sichtbar bleibt.
MARKER_DEUTUNG = {"xy": "zwei Richtungen, Bereich = a + b",
                  "yy": "Spanne entgegen Fahrtrichtung, von a bis b",
                  "xx": "ungeklärt — keine Gesamtbreite ableiten",
                  "·y": "Marke fehlt in der Quelle, a = 0; wie x/y gelesen",
                  "x·": "Marke der zweiten Zelle fehlt in der Quelle"}

# Bei welchen Markerformen die Summe a + b eine Breite ist.
BEREICH_AUS = {"xy", "·y", "x·"}


def zahl(s):
    return None if s is None else float(s.replace(",", "."))


def profile_aus_text(t, datei=""):
    """Alle Profilzeilen eines Gutachtens, in Lesereihenfolge."""
    aktuell, art, funde = {}, None, []
    seq = 0
    for nr, ln in enumerate(t.split("\n"), 1):
        if ABSCHNITT in ln:
            # Neuer Abschnitt: der Fahrzeugkopf gilt erst ab der nächsten Zeile.
            # NICHT zurücksetzen — der Abschnitt wiederholt sich nach einem
            # Seitenumbruch mit demselben Fahrzeug, und ein Reset hier liesse
            # die Zeilen nach dem Umbruch ohne Fahrzeug stehen.
            art = None
            continue
        for feld, rx in KOPF.items():
            m = rx.match(ln)
            if m:
                if feld == "raw_make":
                    aktuell = {}            # Hersteller eröffnet einen Kopf
                aktuell[feld] = m.group(1)
                break
        if T_NACHARBEIT.match(ln): art = "nacharbeit"; continue
        if T_AUFWEITEN.match(ln):  art = "aufweiten";  continue
        m = ZEILE.match(ln)
        if not m: continue
        code, marke1, a, marke2, b, um, achse = m.groups()
        marker = (marke1 or "·") + (marke2 or "·")
        if marker == "··":
            continue            # keine Masszeile, nur zwei Zahlen
        seq += 1
        funde.append({
            "datei": datei, "zeile": nr, "seq": seq,
            "art": art or "unbekannt",
            "code": code,
            "marker": marker,
            "mass_a_mm": int(a), "mass_b_mm": int(b),
            # Nur bei x/y ist die Summe eine Breite. Sonst leer — lieber eine
            # leere Spalte als eine Zahl, die etwas anderes meint.
            "bereich_mm": int(a) + int(b) if marker in BEREICH_AUS else None,
            "aufweiten_mm": zahl(um),
            "achse": achse,
            "deutung": MARKER_DEUTUNG.get(marker, "unbekannte Markerform"),
            **{k: aktuell.get(k, "") for k in KOPF},
        })
    return funde


def text(pfad):
    try:
        t, _ = hersteller.text_von(pfad)
        return t
    except hersteller.LeseFehler as e:
        sys.exit(f"ABBRUCH: {e}")


def lesen(verzeichnis):
    import qa_deckung
    pdfs = qa_deckung.finde_pdfs([verzeichnis])
    if not pdfs:
        sys.exit(f"ABBRUCH: unter {verzeichnis} liegt keine einzige PDF.")
    alle, ohne = [], 0
    for datei, pfad in sorted(pdfs.items()):
        t = text(pfad)
        if "x =" not in t:
            ohne += 1; continue
        alle += profile_aus_text(t, datei)

    spalten = ["datei", "zeile", "seq", "art", "code", "marker",
               "mass_a_mm", "mass_b_mm", "bereich_mm", "aufweiten_mm", "achse",
               "deutung",
               "raw_make", "vehicle_type", "approval", "designation", "variant"]
    with open(TSV, "w", encoding="utf-8") as fh:
        fh.write("# Nacharbeitsprofile, stur aus der Textschicht gelesen.\n")
        fh.write("# ERZEUGT von nacharbeit.py lesen — von Hand nichts ändern.\n")
        fh.write("#\n")
        fh.write("# marker sagt, WIE die beiden Masse zu lesen sind. Ohne ihn\n")
        fh.write("# bedeuten mass_a/mass_b nichts:\n")
        fh.write("#   xy  zwei Strecken von der Radmitte in entgegengesetzte\n")
        fh.write("#       Richtungen; bearbeitet wird a + b (= bereich_mm).\n")
        fh.write("#   yy  eine Spanne entgegen der Fahrtrichtung, von a bis b.\n")
        fh.write("#       Überspannt die Radmitte NICHT. Fast nur 27U/27V.\n")
        fh.write("#   xx  ungeklärt. bereich_mm bleibt leer; aus diesen Zeilen\n")
        fh.write("#       wird keine Gesamtbreite abgeleitet.\n")
        fh.write("\t".join(spalten) + "\n")
        for p in alle:
            fh.write("\t".join("" if p[s] is None else str(p[s])
                               for s in spalten) + "\n")

    ohne_kopf = sum(1 for p in alle if not p["raw_make"])
    print(f"{len(pdfs) - ohne} PDF mit Nacharbeitstabelle, {ohne} ohne")
    print(f"{len(alle)} Profilzeilen gelesen -> {TSV}")
    print(f"  {ohne_kopf} ohne Fahrzeugkopf")
    for art, n in collections.Counter(p["art"] for p in alle).most_common():
        print(f"  {n:6}  {art}")
    print("  Markerformen:")
    for mk, n in collections.Counter(p["marker"] for p in alle).most_common():
        print(f"  {n:6}  {mk}   {MARKER_DEUTUNG.get(mk,'?')}")

    # Die Gesamtzahl ist KEIN Vergleichswert. `lesen` nimmt jede PDF unter dem
    # Verzeichnis — auch Beiblätter und die Gutachten, die nie ausgewertet
    # wurden. Wer sie gegen die 9.472 Profile des Bestands hält, vergleicht
    # zwei verschiedene Mengen (FALLSTRICKE 6.7). Darum wird hier, wenn die
    # Datenbank erreichbar ist, sofort getrennt. Ohne sie bleibt nur der
    # ausdrückliche Hinweis.
    if common.db_vorhanden(DB):
        con = sqlite3.connect(DB)
        try:
            bestand = {r[0] for r in con.execute(
                "SELECT source_file FROM document WHERE status = 'ok'")}
        except sqlite3.DatabaseError:
            bestand = None
        con.close()
        if bestand is not None:
            drin = sum(1 for p in alle if p["datei"] in bestand)
            dateien = {p["datei"] for p in alle}
            print(f"\n  davon im Bestand : {drin} Zeilen aus "
                  f"{len(dateien & bestand)} Dokumenten")
            print(f"  nicht im Bestand : {len(alle)-drin} Zeilen aus "
                  f"{len(dateien - bestand)} PDF (Beiblätter und noch nicht\n"
                  "                     ausgewertete Gutachten)")
            print("  Nur die erste Zahl ist mit dem Bestand vergleichbar.")
            return 0
    print("\n  HINWEIS: Diese Summe enthält auch Beiblätter und Gutachten, die\n"
          "  nie ausgewertet wurden. Sie ist NICHT mit den Profilen des\n"
          "  Bestands vergleichbar — das trennt erst `pruefen` mit der\n"
          "  Datenbank (EB_DB).")
    return 0


def pruefen(verzeichnis):
    """Fund gegen Bestand — Datei für Datei, mit dem Vollstaendigkeitsmass.

    Der Massstab ist NICHT die Datenbank, sondern die Quelle: gezaehlt wird,
    wie viele Zeilen mit „x =" in der Textschicht stehen und wie viele davon
    gelesen wurden. Eine Prüfung, die den Bestand zum Massstab nimmt, bestätigt
    nur sich selbst (FALLSTRICKE 2.12d).
    """
    import qa_deckung
    pdfs = qa_deckung.finde_pdfs([verzeichnis])
    if not pdfs:
        sys.exit(f"ABBRUCH: unter {verzeichnis} liegt keine einzige PDF.")
    con = qa_deckung.verbinden()
    ids = {r[0]: r[1] for r in con.execute(
        "SELECT source_file, id FROM document WHERE status = 'ok'")}

    # Die drei Summen MÜSSEN über dieselbe Dateimenge laufen. Beim ersten Lauf
    # zählte „Quelle" auch PDF, die in keinem Dokument des Bestands stehen; der
    # Bestand kam dadurch auf 70 %, obwohl die Einzelvergleiche nur 294 Zeilen
    # Rückstand zeigten. Eine Quote aus zwei verschiedenen Grundgesamtheiten
    # ist keine Quote (FALLSTRICKE 6.2a).
    roh_ges = gelesen_ges = bestand_ges = 0
    fremd = 0
    luecke, ungelesen, ueberhang = [], [], []
    for datei, pfad in sorted(pdfs.items()):
        t = text(pfad)
        # BEIDE Marken zählen. Solange hier nur „x =" stand, fehlten die
        # y/y-Zeilen im Nenner und der Leser meldete 102,2 % — eine Quote über
        # hundert ist immer ein Fehler der Quote.
        roh = sum(1 for ln in t.split("\n") if re.search(r"\b[xy]\s*=\s*\d", ln))
        if not roh: continue
        p = profile_aus_text(t, datei)
        if len(p) < roh:
            ungelesen.append((roh - len(p), datei, roh, len(p)))
        if datei not in ids:
            fremd += 1; continue
        im_bestand = con.execute(
            "SELECT COUNT(*) FROM rework_profile WHERE document_id = ?",
            (ids[datei],)).fetchone()[0]
        roh_ges += roh; gelesen_ges += len(p); bestand_ges += im_bestand
        if im_bestand < len(p):
            luecke.append((len(p) - im_bestand, datei, len(p), im_bestand))
        elif im_bestand > len(p):
            ueberhang.append((im_bestand - len(p), datei, len(p), im_bestand))

    print(f"Grundlage: PDF mit Nacharbeitstabelle, die im Bestand stehen "
          f"({fremd} weitere nicht mitgezählt)")
    print(f"Quelle  : {roh_ges} Masszeilen (x = … oder y = …)")
    print(f"gelesen : {gelesen_ges} ({100*gelesen_ges/max(roh_ges,1):.1f} %)")
    print(f"Bestand : {bestand_ges} ({100*bestand_ges/max(roh_ges,1):.1f} %)")

    if ungelesen:
        print(f"\n{len(ungelesen)} Dateien, in denen DIESER Leser Zeilen "
              "stehen lässt — das sind seine eigenen Lücken:")
        for n, d, roh, g in sorted(ungelesen, reverse=True)[:15]:
            print(f"  {d:36} Quelle {roh:4}  gelesen {g:4}  offen {n}")
    else:
        print("\nkeine Masszeile blieb ungelesen")

    if luecke:
        print(f"\n{len(luecke)} Dateien, in denen der Bestand hinter dem "
              "Leser zurückbleibt — das ist der Gewinn:")
        for n, d, g, b in sorted(luecke, reverse=True)[:15]:
            print(f"  {d:36} gelesen {g:4}  Bestand {b:4}  Gewinn {n}")

    if ueberhang:
        print(f"\n{len(ueberhang)} Dateien, in denen der Bestand MEHR Zeilen "
              "führt als die Quelle hergibt — das wäre erfunden und muss\n"
              "einzeln angesehen werden, bevor hier etwas ersetzt wird:")
        for n, d, g, b in sorted(ueberhang, reverse=True)[:15]:
            print(f"  {d:36} gelesen {g:4}  Bestand {b:4}  zuviel {n}")
    con.close()
    return 0


def spalte_sichern(con, tabelle, spalte, typ="TEXT"):
    """Legt eine fehlende Spalte nach — `CREATE TABLE IF NOT EXISTS` tut es nicht."""
    if spalte not in {r[1] for r in con.execute(f"PRAGMA table_info({tabelle})")}:
        con.execute(f"ALTER TABLE {tabelle} ADD COLUMN {spalte} {typ}")
        print(f"  Spalte {tabelle}.{spalte} nachgelegt")


def tsv_lesen():
    if not os.path.isfile(TSV):
        sys.exit(f"ABBRUCH: {TSV} fehlt.\n"
                 "  Erst `nacharbeit.py lesen <verzeichnis>` laufen lassen —\n"
                 "  dieser Schritt liest die TSV, nicht die PDF, damit er auch\n"
                 "  auf einem Rechner ohne die Gutachten läuft.")
    with open(TSV, encoding="utf-8") as fh:
        zeilen = [l.rstrip("\n") for l in fh if not l.startswith("#") and l.strip()]
    kopf = zeilen[0].split("\t")
    return [dict(zip(kopf, z.split("\t"))) for z in zeilen[1:]]


def setzen():
    """Ersetzt die Profile der Dokumente, die in nacharbeit.tsv stehen.

    ERSETZT, nicht ergänzt. Die Zeilen der Rohauswertung und die stur gelesenen
    beschreiben dieselbe Tabelle; nebeneinander stünde jedes Mass doppelt, und
    das Blatt zeigte zwei Bereiche für einen Schnitt. Dokumente, die nicht in
    der TSV stehen, bleiben unberührt.

    `make_id` wird NICHT gesetzt. Zuordnen ist Sache von `resolve.py`, und
    dieser Schritt läuft davor — eine Stufe, eine Aufgabe.
    """
    daten = tsv_lesen()
    import qa_deckung
    con = qa_deckung.verbinden()
    # Deckt diese TSV ueberhaupt den Bestand ab? Ein Archiv, das eine fertige
    # nacharbeit.tsv mitliefert, ueberschreibt beim Entpacken die selbst
    # gelesene — dann ersetzt dieser Schritt 64 statt 248 Dokumente und meldet
    # trotzdem Erfolg. Genau das ist einmal passiert.
    dok_mit_profilen = {r[0] for r in con.execute(
        "SELECT DISTINCT d.source_file FROM rework_profile p "
        "JOIN document d ON d.id = p.document_id WHERE d.status = 'ok'")}
    in_tsv = {z["datei"] for z in daten}
    fehlen = dok_mit_profilen - in_tsv
    if fehlen and len(fehlen) > 0.1 * len(dok_mit_profilen):
        print(f"  WARNUNG: die TSV kennt {len(in_tsv & dok_mit_profilen)} der "
              f"{len(dok_mit_profilen)} Dokumente, die Profile führen.")
        print(f"  {len(fehlen)} Dokumente bleiben bei der Rohauswertung. Ist das "
              "die selbst\n  gelesene TSV, oder eine mitgelieferte? Neu lesen mit:")
        print("    python nacharbeit.py lesen <verzeichnis mit den PDF>")
    for sp, typ in (("marker", "TEXT"), ("mass_a_mm", "INTEGER"),
                    ("mass_b_mm", "INTEGER")):
        spalte_sichern(con, "rework_profile", sp, typ)

    ids = {r[0]: r[1] for r in con.execute(
        "SELECT source_file, id FROM document WHERE status = 'ok'")}
    nach_datei = collections.defaultdict(list)
    for z in daten:
        nach_datei[z["datei"]].append(z)

    ersetzt = neu = unbekannt = 0
    vorher_ges = 0
    for datei, zs in sorted(nach_datei.items()):
        if datei not in ids:
            unbekannt += 1; continue
        did = ids[datei]
        vorher = con.execute("SELECT COUNT(*) FROM rework_profile "
                             "WHERE document_id = ?", (did,)).fetchone()[0]
        vorher_ges += vorher
        con.execute("DELETE FROM rework_profile WHERE document_id = ?", (did,))
        for seq, z in enumerate(zs):
            a = int(z["mass_a_mm"]); b = int(z["mass_b_mm"])
            spanne = z["marker"] in BEREICH_AUS
            des = z["designation"] or None
            con.execute("""
                INSERT INTO rework_profile (document_id, seq, raw_make, make_id,
                  vehicle_type, designation, designation_norm, code, operation,
                  from_mm, to_mm, widen_by_mm, axle, variant,
                  marker, mass_a_mm, mass_b_mm)
                VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)""", (
                did, seq, z["raw_make"] or None, None,
                z["vehicle_type"] or None, des, makes.norm(des),
                z["code"], "Aufweiten" if z["art"] == "aufweiten" else "Nacharbeit",
                # from_mm/to_mm NUR bei x/y-artigen Zeilen. Bei y/y und x/x
                # stünde dort eine Spanne, die die Quelle nicht behauptet; die
                # alten Leser dieser Spalten zeigten sie als Bereich an.
                a if spanne else None, b if spanne else None,
                int(float(z["aufweiten_mm"])) if z["aufweiten_mm"] else None,
                z["achse"] or None, (z["variant"] or None),
                z["marker"], a, b))
            neu += 1
        ersetzt += 1
    con.commit()

    print(f"{ersetzt} Dokumente ersetzt: {vorher_ges} Zeilen raus, {neu} rein "
          f"({neu - vorher_ges:+d})")
    if unbekannt:
        print(f"  {unbekannt} Dateien der TSV sind kein Dokument im Bestand "
              "(Beiblätter, nicht ausgewertete Gutachten) — übersprungen")
    mk = collections.Counter(r[0] for r in con.execute(
        "SELECT marker FROM rework_profile WHERE marker IS NOT NULL"))
    for k, n in mk.most_common():
        print(f"  {n:6}  {k}   {MARKER_DEUTUNG.get(k,'?')}")
    ohne = con.execute("SELECT COUNT(*) FROM rework_profile "
                       "WHERE marker IS NULL").fetchone()[0]
    if ohne:
        print(f"  {ohne} Zeilen ohne Marker — aus der Rohauswertung, noch nicht "
              "stur nachgelesen")
    con.close()
    return 0


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("befehl", choices=["lesen", "pruefen", "setzen"])
    ap.add_argument("verzeichnis", nargs="?",
                    help="Verzeichnis mit den PDF (nicht bei `setzen`)")
    a = ap.parse_args()
    if a.befehl == "setzen":
        return setzen()
    if not a.verzeichnis:
        ap.error(f"`{a.befehl}` braucht ein Verzeichnis mit den PDF")
    return lesen(a.verzeichnis) if a.befehl == "lesen" else pruefen(a.verzeichnis)


if __name__ == "__main__":
    sys.exit(main())
