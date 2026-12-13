#!/usr/bin/env python3
"""Holt den Fahrzeughersteller zurück, den die Auswertung fallen gelassen hat.

    python3 hersteller.py lesen <verzeichnis>   PDF-Texte -> hersteller.tsv
    python3 hersteller.py setzen                hersteller.tsv -> Datenbank

DAS PROBLEM. 4.494 Fahrzeugzeilen (16,7 %) haben keinen belegten Hersteller, und
bei allen 4.494 ist `raw_make` leer — die Zeile sagt also gar nichts über ihre
Marke. Das ist kein Zuordnungsproblem, sondern ein Extraktionsproblem: der
Hersteller steht in diesen Gutachten nicht in der Zeile, sondern als Überschrift
über einem BLOCK von Zeilen:

    Verwendungsbereich/Fz-Hersteller : FORD
    Befestigungsteile                : Kugelbundschrauben M14x1,5 …
      Verkaufsbezeichnung: TOURNEO CONNECT
        Fahrzeugtyp  Betriebserlaubnis  kW  Reifen  …
        SK           e13*2018/858*00270*  55-90  205/50R17 93  …
      Verkaufsbezeichnung: TOURNEO CONNECT, TRANSIT CONNECT
        …
    Verwendungsbereich/Fz-Hersteller : MG
      …

Alles zwischen zwei `Verwendungsbereich`-Zeilen gehört zur dort genannten Marke.
Die Auswertung hat diese Überschrift nicht auf die Zeilen durchgereicht.

WAS DIESES SKRIPT TUT. Es liest die Textschicht, bildet
(Datei, Verkaufsbezeichnung) -> Hersteller und schreibt das als `raw_make` auf
die Zeilen zurück. Mehr nicht. Es entscheidet NICHTS: die Zuordnung macht danach
`resolve.py` wie bei jeder anderen Zeile, mit seiner eigenen Rangfolge
(Korrektur > Zeilenangabe > Schreibweise in der Bezeichnung) und seinen eigenen
Begründungen. Ein zweiter Zuordner neben dem ersten wäre eine zweite Wahrheit.

Nur Zeilen ohne `raw_make` werden gefüllt. Was die Auswertung selbst aus der
Spalte gelesen hat, bleibt unangetastet.

ZWEI TEXTSCHICHTEN. Ein Teil der Gutachten trägt eine verschobene
Schriftkodierung: `pdftotext` liefert dort „+YXEGLXIR;-6(2" statt
„Gutachten/WIRD". Das ist keine kaputte Datei, sondern eine Verschiebung um 28
Zeichenwerte — rückgängig gemacht, steht der vollständige Text da, Ziffern
eingeschlossen. Diese vier Dokumente galten als „nur noch als Bild lesbar".
Siehe `entschluesseln()`.

BELEGE. Die Zuordnung wurde gegen die Zeilen geprüft, die bereits auf anderem
Weg belegt waren: **723 von 723 stimmen überein, keine einzige widerspricht**.
Zusätzlich wurden die Blockgrenzen am Seitenbild nachgesehen — gerade dort, wo
ein Fehler sich zeigen müsste: „TT Coupe" steht knapp ÜBER der FORD-Überschrift
und bleibt bei AUDI, „TOURNEO CONNECT" knapp darunter und wird FORD; „SEAT
ALHAMBRA" steht auf derselben Seite wie die SKODA-Überschrift, aber davor, und
bleibt SEAT.
"""
import argparse, collections, os, re, sqlite3, subprocess, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import makes, common

HERE = os.path.dirname(os.path.abspath(__file__))
# Nur der PFAD beim Laden des Moduls — NICHT die Pruefung, ob die Datei da
# ist. `lesen` braucht keine Datenbank: es liest PDF und schreibt eine TSV.
# Eine Pruefung hier brach auch `lesen` ab, und zwar auf einem Rechner, auf dem
# die Datenbank erst noch gebaut werden sollte. Ein Waechter, der den falschen
# Befehl trifft, ist ein Fehler, kein Schutz.
DB   = common.db_pfad()            # EIN Ort fuer den Pfad, siehe common.db_pfad
TSV  = os.path.join(HERE, "hersteller.tsv")
TSV_DOK = os.path.join(HERE, "hersteller_dokument.tsv")

RE_BLOCK = re.compile(r"^\s*Verwendungsbereich\s*/\s*Fz-Hersteller\s*:\s*(.+?)\s*$", re.M)
RE_BEZ   = re.compile(
    r"^([^\S\n]*)Verkaufsbezeichnung[^\S\n]*:([^\S\n]*)(\S[^\n]*?)[^\S\n]*$", re.M)

# Eine Zeile, die eine neue Angabe beginnt — dort endet eine umbrochene
# Verkaufsbezeichnung.
RE_NEUE_ANGABE = re.compile(
    r"^\s*(Fahrzeugtyp|Verkaufsbezeichnung|Verwendungsbereich|Befestigungsteile|"
    r"Zubehör|Anzugsmoment|Hinweis|Benannt|Gutachten|ANLAGE|ANHANG)", re.I)


def bezeichnung_ganz(t, m):
    """Die vollständige Verkaufsbezeichnung, Folgezeilen eingeschlossen.

    Lange Bezeichnungen brechen im Dokument um und stehen eingerückt weiter:

        Verkaufsbezeichnung:     COUNTRYMAN C/D/E, JCW COUNTRYMAN ALL4,
                                 COUNTRYMAN SE ALL4

    Wer nur die erste Zeile liest, bekommt eine andere Zeichenkette als die, die
    in der Datenbank steht — und findet die Zeile beim Abgleich nicht wieder.
    Betroffen sind 8 von 1.373 Bezeichnungen; sie erklären einen Teil der
    Dokumente, die trotz vorliegender PDF offen blieben.

    Das ist derselbe Fehler wie bei der Herstellerliste in `hersteller_liste()`:
    eine eingerückte Folgezeile ohne eigene Beschriftung. Zweimal dieselbe
    Falle, zweimal zuerst hineingetreten.
    """
    spalte = len(m.group(1)) + len("Verkaufsbezeichnung:") + len(m.group(2))
    teile = [m.group(3).strip()]
    for z in t[m.end():].split("\n")[1:]:
        if not z.strip(): break
        if len(z) - len(z.lstrip()) < spalte - 3: break
        if RE_NEUE_ANGABE.match(z): break
        teile.append(z.strip())
    return " ".join(teile)

VERSATZ = 28


def entschluesseln(s, v=VERSATZ):
    """Macht die verschobene Schriftkodierung rückgängig.

    `pdftotext` gibt für diese Dokumente die Zeichenwerte der Schrift aus, nicht
    die Buchstaben: aus „Gutachten" wird „+YXEGLXIR". Der Abstand ist konstant
    28 — '+' (0x2B) + 28 = 'G' (0x47), 'Y' + 28 = 'u', und so weiter bis in die
    Umlaute hinein ('Ú' + 28 = 'ö').

    Die Leerzeichen, mit denen `pdftotext -layout` die Spalten auffüllt, stammen
    NICHT aus der Schrift und werden nicht verschoben; das schrifteigene
    Leerzeichen (0x04) dagegen schon. Wer das vertauscht, verliert entweder die
    Spaltenstruktur oder alle Ziffern — die liegen bei 0x14 bis 0x1D und sehen
    unverschoben wie Steuerzeichen aus. Genau daran scheiterte der erste
    Versuch, und das Dokument galt danach als „ohne Ziffern".
    """
    out = []
    for c in s:
        if c in " \n\t":
            out.append(c); continue
        n = ord(c) + v
        out.append(chr(n) if n <= 0xFF else c)
    return "".join(out)


# Spuren einer Kodierung, die zweimal umgerechnet wurde: UTF-8-Bytes, als
# cp1252 oder Latin-1 gelesen. „für" wird zu „fÃ¼r", „Zubehör" zu „ZubehÃ¶r".
_MOJIBAKE = ("Ã¼", "Ã¶", "Ã¤", "Ã\x9f", "Ã„", "Ã–", "Ãœ")
_GEMELDET = set()


def _umlaute_pruefen(t, pfad):
    """Repariert doppelt umgerechnete Umlaute und sagt EINMAL Bescheid.

    Reparieren allein genügt nicht: ein stiller Automatismus verdeckt, dass die
    Kodierung irgendwo falsch gesetzt ist, und beim nächsten Werkzeug tritt es
    wieder auf. Darum wird es gemeldet — einmal je Lauf, nicht je Datei.
    """
    if not any(m in t for m in _MOJIBAKE):
        return t
    try:
        klar = t.encode("cp1252", errors="strict").decode("utf-8")
    except (UnicodeEncodeError, UnicodeDecodeError):
        try:
            klar = t.encode("latin-1", errors="strict").decode("utf-8")
        except (UnicodeEncodeError, UnicodeDecodeError):
            klar = None
    if "umlaute" not in _GEMELDET:
        _GEMELDET.add("umlaute")
        print("  HINWEIS: verdrehte Umlaute in der Textschicht "
              f"({os.path.basename(pfad)} u. a.) —")
        print("  " + ("repariert." if klar else "NICHT reparierbar."),
              "pdftotext liefert UTF-8; gelesen wurde es als")
        print("  cp1252 (deutsches Windows). Ohne Reparatur greift jedes Muster")
        print("  mit Umlaut nicht mehr, z. B. „für Typ : \".")
    return klar if klar else t


class LeseFehler(Exception):
    """Die Datei war nicht lesbar. NICHT dasselbe wie: sie hat keinen Text."""


def text_von(pfad):
    """(Text, Quelle) — bei Bedarf entschlüsselt.

    Wirft `LeseFehler`, wenn die Datei fehlt oder pdftotext abbricht. Vorher gab
    diese Funktion in beiden Fällen ("" , None) zurück, genau wie bei einer
    Seite ohne Textschicht — und jeder Aufrufer meldete den falschen Pfad als
    „nicht prüfbar" und ging weiter. Ein fehlendes Werkzeug, eine fehlende Datei
    und eine leere Seite sahen gleich aus (FALLSTRICKE 6.5a, zum dritten Mal).
    """
    if not os.path.isfile(pfad):
        raise LeseFehler(f"Datei nicht gefunden: {pfad}")
    try:
        # encoding FESTLEGEN. Ohne das nimmt Python die Kodierung des Systems:
        # auf Linux UTF-8, auf deutschem Windows cp1252. `pdftotext` liefert
        # immer UTF-8, also wird aus „für" auf Windows „fÃ¼r" — und jedes
        # Muster mit Umlaut greift nicht mehr. Beim Auftraggeber blieb dadurch
        # in 204 Dokumenten die Wortfolge „für Typ : " in der Typliste stehen
        # (918 Typangaben), und 5.531 Fahrzeugzeilen fanden ihr Anzugsmoment
        # nicht. Bei mir lief dasselbe Skript fehlerfrei.
        p = subprocess.run(["pdftotext", "-layout", pfad, "-"],
                           capture_output=True, text=True, timeout=120,
                           encoding="utf-8", errors="replace")
    except (OSError, subprocess.SubprocessError) as e:
        raise LeseFehler(f"pdftotext scheitert an {pfad}: {e}") from e
    if p.returncode != 0:
        raise LeseFehler(f"pdftotext endet mit {p.returncode} bei {pfad}: "
                         f"{(p.stderr or '').strip()[:200]}")
    roh = p.stdout
    if not roh.strip():
        return "", None             # wirklich leer: Seite ohne Textschicht
    roh = _umlaute_pruefen(roh, pfad)
    if "Verwendungsbereich" in roh or "Gutachten" in roh:
        return roh, "text"
    klar = entschluesseln(roh)
    if "Verwendungsbereich" in klar or "Gutachten" in klar:
        return klar, f"schrift{VERSATZ}"
    return roh, "text"          # unbekannte Form; der Aufrufer merkt es am Ergebnis


def norm(s):
    return makes.norm(re.sub(r"\s+", " ", s or ""))


def marke_aufloesen(roh):
    """Kanonische Marke zu einer Blocküberschrift, oder None.

    „SEAT, SEAT, S.A." ist EINE Marke in zwei Schreibweisen, keine Liste zweier
    Marken. Geht die Überschrift als Ganzes nicht auf, werden die Teile einzeln
    nachgeschlagen; nur wenn alle auflösbaren Teile dieselbe Marke ergeben, gilt
    sie. Sonst bleibt die Zeile offen — eine benannte Lücke ist brauchbar, eine
    geratene Marke nicht.
    """
    kanon, art = makes.lookup(re.sub(r"\s+", " ", roh))
    if kanon: return kanon
    # Ein Konzernname bleibt offen. „PSA Automobiles SA" und „PEUGEOT CITROEN
    # AUTOMOBILES" stehen über Blöcken mit Peugeot UND Citroën; eine der beiden
    # Marken daraus zu machen wäre eine Münze.
    if art == "group": return None
    # Getrennt wird an Komma UND Schrägstrich: „OPEL / VAUXHALL" ist eine Marke
    # in zwei Namen, „SEAT, SEAT, S.A." eine Marke in zwei Schreibweisen.
    teile = {makes.lookup(t.strip())[0] for t in re.split(r"[,/]", roh)}
    teile.discard(None)
    return teile.pop() if len(teile) == 1 else None


def karte_aus_text(t):
    """{normierte Verkaufsbezeichnung: Blocküberschrift} für ein Dokument.

    Eine Bezeichnung gehört zu dem Block, dessen Überschrift ZULETZT VOR ihr
    steht. Das ist die ganze Logik, und sie ist am Seitenbild geprüft: steht die
    Bezeichnung knapp über der nächsten Überschrift, gehört sie noch zum alten
    Block.
    """
    marken = [(m.start(), m.group(1).strip()) for m in RE_BLOCK.finditer(t)]
    if not marken: return {}, []

    # Erst alle Vorkommen sammeln. Eine Bezeichnung kann in MEHREREN Blöcken
    # stehen — „KIA SPORTAGE" unter „KIA" und unter „KIA MOTORS (SK)", aber auch
    # „ix35,TUCSON, LM" unter HYUNDAI und unter KIA MOTORS. Das erste Vorkommen
    # zu nehmen hiesse, bei echter Uneinigkeit zu würfeln.
    alle = collections.defaultdict(list)
    roh_text = {}
    for m in RE_BEZ.finditer(t):
        aktuell = None
        for pos, name in marken:
            if pos < m.start(): aktuell = name
            else: break
        if not aktuell: continue
        ganz = bezeichnung_ganz(t, m)
        k = norm(ganz)
        alle[k].append(aktuell)
        roh_text.setdefault(k, ganz)

    karte, mehrdeutig = {}, []
    for k, bloecke in alle.items():
        kanon = {marke_aufloesen(b) for b in bloecke}
        kanon.discard(None)
        if len(kanon) > 1:
            # Zwei verschiedene Marken für dieselbe Bezeichnung: die Zeile bleibt
            # offen. resolve.py hat dafür bessere Belege — die Bezeichnung nennt
            # die Marke oft selbst, und overrides.tsv kennt genau diese Fälle.
            mehrdeutig.append((roh_text[k], sorted(set(bloecke))))
            continue
        karte[k] = bloecke[0]
    return karte, mehrdeutig


KOPF = """# Fahrzeughersteller je Verkaufsbezeichnung, aus der Blocküberschrift des
# Gutachtens gelesen.
#
# ERZEUGT von `hersteller.py lesen <verzeichnis>`.
#
# Spalten: Datei · Verkaufsbezeichnung · Überschrift im Wortlaut · Marke · Quelle
#
# Quelle: text       gewöhnliche Textschicht
#         schrift28  verschobene Schriftkodierung, zurückgerechnet
#
# WOZU: in diesen Gutachten steht der Hersteller nicht in der Fahrzeugzeile,
# sondern als Überschrift „Verwendungsbereich/Fz-Hersteller: FORD" über einem
# Block von Zeilen. Die Auswertung hat ihn nicht durchgereicht — 4.494 Zeilen
# (16,7 %) blieben ohne jede Herstellerangabe und damit aus dem Markenindex
# draußen. Diese Datei trägt ihn als `raw_make` nach; die Zuordnung selbst macht
# unverändert `resolve.py`.
#
# Wird in run.sh vor resolve.py eingespielt und überlebt damit jedes Neuladen,
# so wie overrides.tsv, momente.tsv und anhaenge.tsv.
#
"""


RE_VERWENDUNG = re.compile(r"^[^\S\n]*Verwendungsbereich[^\S\n]*$", re.M)
RE_HERST_KOPF = re.compile(r"^([^\S\n]*)Hersteller([^\S\n]{2,})(\S.*?)[^\S\n]*$", re.M)


def hersteller_liste(t):
    """Die Herstellerliste aus dem Abschnitt „Verwendungsbereich".

    Die Familien aus Lambsheim (PSA, TÜV Rheinland, RA) kennen die
    Blocküberschrift „Verwendungsbereich/Fz-Hersteller" nicht. Sie führen die
    Fahrzeughersteller stattdessen einmal gesammelt auf:

        Verwendungsbereich

        Hersteller                        Audi
                                          Mercedes-Benz

        Spurverbreiterung                 innerhalb 2%

    Zwei Fallen stecken darin. Erstens heisst dieselbe Beschriftung
    „Hersteller" in der Seitenkopfzeile den RADhersteller („AD Vimotion GmbH"),
    und der steht auf jeder Seite — deshalb wird nur im Abschnitt
    „Verwendungsbereich" gesucht. Zweitens stehen die weiteren Marken ohne
    eigene Beschriftung in den Folgezeilen; wer nur die erste Zeile liest,
    bekommt aus sechs Herstellern einen. Genau das ist hier zuerst passiert:
    55060624 schien einen einzigen Hersteller (Audi) zu führen und damit 107
    Zeilen auf einen Schlag zu klären — tatsächlich sind es sechs.
    """
    m = RE_VERWENDUNG.search(t)
    if not m: return []
    seg = t[m.end(): m.end() + 1500]
    h = RE_HERST_KOPF.search(seg)
    if not h: return []
    spalte = len(h.group(1)) + len("Hersteller") + len(h.group(2))
    namen = [h.group(3).strip()]
    for z in seg[h.end():].split("\n")[1:]:
        if not z.strip(): break
        # Eine Folgezeile steht unter der Namensspalte. Rückt sie weiter nach
        # links, beginnt die nächste Beschriftung („Spurverbreiterung").
        if len(z) - len(z.lstrip()) < spalte - 2: break
        namen.append(z.strip())
    return namen


KOPF_DOK = """# Fahrzeughersteller je DOKUMENT, aus dem Abschnitt „Verwendungsbereich".
#
# ERZEUGT von `hersteller.py lesen <verzeichnis>`.
#
# Spalten: Datei · Nr · Wortlaut · Marke · Quelle
#
# WOZU: die Familien aus Lambsheim (PSA, TÜV Rheinland, RA) kennen die
# Blocküberschrift „Verwendungsbereich/Fz-Hersteller" nicht und hatten deshalb
# gar keine Herstellerliste im Bestand — 0 von 28 Dokumenten. resolve.py klärt
# damit jede Zeile eines Anhangs, der genau EINEN Hersteller führt
# (`annex_single`); bei mehreren bleibt die Liste die Auskunft darüber, welche
# Marken überhaupt in Frage kommen.
#
"""


def alte_zeilen(pfad=None):
    """Was schon in der TSV steht, nach Datei geordnet."""
    alt = collections.defaultdict(list)
    pfad = pfad or TSV
    if not os.path.isfile(pfad): return alt
    for z in open(pfad, encoding="utf-8"):
        if z.startswith("#") or not z.strip(): continue
        t = (z.rstrip("\n").split("\t") + [""] * 5)[:5]
        alt[t[0].strip()].append([x.strip() for x in t])
    return alt


def lesen(verzeichnis):
    """Liest jede PDF des Verzeichnisses, die zu einem Dokument im Bestand gehört.

    ERGÄNZEND, nicht ersetzend: Dateien, die beim letzten Lauf gelesen wurden und
    diesmal nicht im Verzeichnis liegen, behalten ihre Zeilen. Die Gutachten
    kommen stapelweise herein, und ein Lauf über einen Teilstapel darf nicht die
    Arbeit des vorigen löschen — er täte es lautlos, und der nächste `setzen`
    würde einfach weniger Zeilen setzen, ohne dass es jemandem auffällt.
    """
    import glob
    import qa_deckung
    # Die Datenbank ist hier NUR ein Filter: welche PDF sind überhaupt
    # Dokumente des Bestands. Fehlt sie, wird nicht gefiltert, statt
    # abzubrechen — auf einem frischen Rechner muss `lesen` VOR `load.py`
    # laufen können, und `setzen` überspringt unbekannte Dateien ohnehin.
    bestand = None
    if common.db_vorhanden(DB):
        try:
            con = sqlite3.connect(DB); con.row_factory = sqlite3.Row
            bestand = {r["source_file"] for r in con.execute(
                "SELECT source_file FROM document WHERE status = 'ok'")}
            con.close()
        except sqlite3.DatabaseError:
            bestand = None
    if bestand is None:
        print("  HINWEIS: keine Datenbank erreichbar — es werden ALLE PDF "
              "gelesen.\n  `setzen` lässt die weg, die kein Dokument sind.")

    alt = alte_zeilen()
    alt_dok = alte_zeilen(TSV_DOK)
    zeilen, dok_zeilen, ohne_bloecke, nicht_im_bestand = [], [], [], 0
    gesehen, gesehen_dok = set(), set()
    # Unterordner mitsuchen. Ein flaches `*.pdf` fand in den nach Archiven
    # getrennten Verzeichnissen (006_oxigin, 009_01_aez, …) KEINE Datei und
    # meldete das als „0 PDF" — dasselbe wie bei einem leeren Verzeichnis
    # (FALLSTRICKE 2.12g). Dieselbe Suche wie in qa_deckung.py.
    gefunden = qa_deckung.finde_pdfs([verzeichnis])
    if not gefunden:
        sys.exit(f"ABBRUCH: unter {verzeichnis} liegt keine einzige PDF.")
    for datei, pfad in sorted(gefunden.items()):
        if bestand is not None and datei not in bestand:
            nicht_im_bestand += 1; continue
        try:
            t, quelle = text_von(pfad)
        except LeseFehler as e:
            sys.exit(f"ABBRUCH: {e}\n"
                     "  Eine halb gelesene Mappe schriebe eine hersteller.tsv,\n"
                     "  der die Marken der ungelesenen Dokumente fehlen.")
        if not t:
            print(f"  {datei:34} keine Textschicht"); continue

        # Herstellerliste des Dokuments — unabhaengig davon, ob es auch
        # Blockueberschriften fuehrt. Beides kann nebeneinander vorkommen.
        liste = hersteller_liste(t)
        if liste:
            gesehen_dok.add(datei)
            for i, name in enumerate(liste, 1):
                dok_zeilen.append([datei, str(i), name,
                                   marke_aufloesen(name) or "", quelle])

        karte, mehrdeutig = karte_aus_text(t)
        if not karte:
            ohne_bloecke.append(datei)
            print(f"  {datei:34} keine Blockueberschriften ({quelle})"
                  + (f", aber {len(liste)} Hersteller im Verwendungsbereich" if liste else ""))
            continue
        gesehen.add(datei)
        for bez, roh in sorted(karte.items()):
            marke = marke_aufloesen(roh)
            zeilen.append([datei, bez, re.sub(r"\s+", " ", roh), marke or "", quelle])
        offen = sum(1 for _, roh in karte.items() if marke_aufloesen(roh) is None)
        print(f"  {datei:34} {len(karte):3} Bezeichnungen, {quelle}"
              + (f", {offen} ohne auflösbare Marke" if offen else "")
              + (f", {len(mehrdeutig)} MEHRDEUTIG" if mehrdeutig else ""))
        for b, bloecke in mehrdeutig[:4]:
            print(f"      offen gelassen: {b!r} steht unter {bloecke}")

    uebernommen = 0
    for datei, rs in alt.items():
        if datei in gesehen: continue
        zeilen += rs; uebernommen += len(rs)
    if uebernommen:
        print(f"  {uebernommen} Zeilen aus früheren Läufen behalten "
              f"({len(alt) - len(gesehen & set(alt))} Dateien lagen nicht vor)")

    for datei, rs in alt_dok.items():
        if datei not in gesehen_dok: dok_zeilen += rs

    zeilen.sort(key=lambda z: (z[0], z[1]))
    dok_zeilen.sort(key=lambda z: (z[0], int(z[1])))
    with open(TSV, "w", encoding="utf-8") as fh:
        fh.write(KOPF)
        for z in zeilen: fh.write("\t".join(z) + "\n")
    with open(TSV_DOK, "w", encoding="utf-8") as fh:
        fh.write(KOPF_DOK)
        for z in dok_zeilen: fh.write("\t".join(z) + "\n")
    print(f"  {len(dok_zeilen)} Herstellerzeilen nach {TSV_DOK}")
    print(f"\n  {len(zeilen)} Zeilen nach {TSV}")
    if ohne_bloecke:
        print(f"  {len(ohne_bloecke)} Dokumente ohne Blockstruktur: "
              f"{', '.join(ohne_bloecke[:6])}")
    if nicht_im_bestand:
        print(f"  {nicht_im_bestand} PDF im Verzeichnis gehören zu keinem Dokument")
    # Die Verbindung wird oben geschlossen, sobald der Filter gelesen ist, und
    # besteht hier gar nicht mehr. Ein `con.close()` an dieser Stelle lief in
    # ein UnboundLocalError — nach dem Schreiben beider TSV, also ohne Schaden,
    # aber mit einem Traceback als letztem Wort eines gelungenen Laufs.
    return 0


def setzen():
    # KEIN stilles Weitergehen. Vorher stand hier „fehlt — nichts einzuspielen"
    # und return 0: der Durchlauf lief weiter, 4.494 Zeilen blieben ohne Marke,
    # und am Ende meldeten alle neun Schritte Erfolg (FALLSTRICKE 4.5). Da die
    # TSV erzeugt wird und darum NICHT im Auslieferungsarchiv liegt (4.6),
    # fehlt sie nach jedem frischen Entpacken — genau dann muss es krachen.
    common.db_muss_da_sein(DB)
    if not os.path.isfile(TSV):
        sys.exit(f"ABBRUCH: {TSV} fehlt.\n"
                 "  Ohne sie bleiben 4.494 Fahrzeugzeilen ohne Hersteller, und\n"
                 "  der Durchlauf würde das nicht melden. Erst lesen:\n"
                 "    python hersteller.py lesen <verzeichnis mit den PDF>")
    con = sqlite3.connect(DB); con.row_factory = sqlite3.Row
    mk_id = {r["canonical"]: r["id"] for r in con.execute("SELECT id, canonical FROM make")}

    je_datei = collections.defaultdict(dict)
    for z in open(TSV, encoding="utf-8"):
        if z.startswith("#") or not z.strip(): continue
        t = (z.rstrip("\n").split("\t") + [""] * 5)[:5]
        datei, bez, roh, marke, _q = [x.strip() for x in t]
        if not marke: continue
        je_datei[datei][bez] = (roh, marke)

    alle_marken = set(makes.VEHICLE_MAKES)
    gesetzt = ohne_marke = ohne_treffer = eigener_name = 0
    namensfaelle = collections.Counter()
    for datei, karte in je_datei.items():
        d = con.execute("SELECT id FROM document WHERE source_file = ?", (datei,)).fetchone()
        if not d: continue
        # Nur Zeilen ohne eigene Herstellerangabe. Was die Auswertung selbst aus
        # der Spalte gelesen hat, ist der genauere Beleg und bleibt stehen.
        for r in con.execute("""SELECT id, designation FROM vehicle_row
                                WHERE document_id = ? AND raw_make IS NULL""", (d["id"],)):
            treffer = karte.get(norm(r["designation"]))
            if not treffer: ohne_treffer += 1; continue
            roh, marke = treffer
            mid = mk_id.get(marke)
            if mid is None: ohne_marke += 1; continue

            # Nennt die Bezeichnung selbst eine andere Marke als die
            # Blocküberschrift, bleibt die Zeile unberührt.
            #
            # Die Überschrift nennt oft den Konzern, die Bezeichnung die Marke:
            # „MINI (COUNTRYMAN)" unter „BMW, BMW AG", „ALFA ROMEO 156" unter
            # „FIAT". Für die Werkstatt zählt die Marke — sie sucht den MINI
            # unter MINI. resolve.py hat dafür schon eine Regel (die Marke im
            # Namen schlägt die Kopfzeile), aber `raw_make` steht in seiner
            # Rangfolge DARÜBER; dieser Schritt würde die Regel also aushebeln.
            #
            # Gemessen: 102 MINI-Zeilen standen unter MINI, 6 wären unter BMW
            # gelandet — dieselbe Bezeichnung in zwei Marken, also genau die
            # Zersplitterung, gegen die die Auswahllisten gebaut sind. Der
            # Neuzugang weicht aus, statt die Rangfolge umzustellen.
            selbst = makes.prefix_make(r["designation"] or "", alle_marken)
            if selbst and selbst != marke:
                eigener_name += 1
                namensfaelle[(r["designation"] or "")[:34] + " → " + selbst +
                             " statt " + marke] += 1
                continue

            con.execute("UPDATE vehicle_row SET raw_make = ?, make_id = ? WHERE id = ?",
                        (roh, mid, r["id"]))
            gesetzt += 1
    # ---- Herstellerliste je Dokument
    #
    # Nur fuer Dokumente, die noch gar keine haben. Was die Auswertung selbst
    # aus der Kopfzeile gelesen hat, bleibt stehen — auch dann, wenn es
    # unvollstaendig ist: resolve.py hat eine eigene Logik dafuer (`truncated`),
    # und die wuerde ausgehebelt, wenn hier eine vollstaendige Liste
    # nachgeschoben wuerde, ohne dass jemand die Zeilen nachgeprueft hat.
    dok_gesetzt = dok_schon = 0
    for datei, rs in sorted(alte_zeilen(TSV_DOK).items()):
        d = con.execute("SELECT id FROM document WHERE source_file = ?", (datei,)).fetchone()
        if not d: continue
        if con.execute("SELECT COUNT(*) FROM document_manufacturer WHERE document_id = ?",
                       (d["id"],)).fetchone()[0]:
            dok_schon += 1; continue
        n = 0
        for _, seq, name, marke, _q in rs:
            if not marke: continue
            con.execute("INSERT OR REPLACE INTO document_manufacturer "
                        "(document_id, seq, raw_name, make_id) VALUES (?,?,?,?)",
                        (d["id"], int(seq), name, mk_id.get(marke)))
            n += 1
        if n: dok_gesetzt += 1
    con.commit()
    if dok_gesetzt or dok_schon:
        print(f"  Herstellerliste: {dok_gesetzt} Dokumente neu versehen, "
              f"{dok_schon} hatten schon eine")

    offen = con.execute("SELECT COUNT(*) FROM vehicle_row WHERE raw_make IS NULL").fetchone()[0]
    print(f"  {gesetzt} Zeilen mit Hersteller versehen; {ohne_treffer} Zeilen ohne "
          f"passende Bezeichnung, {ohne_marke} mit unbekannter Marke")
    if eigener_name:
        print(f"  {eigener_name} Zeilen ausgelassen, weil die Bezeichnung selbst eine "
              f"andere Marke nennt als die Überschrift:")
        for k, n in namensfaelle.most_common(6):
            print(f"      {k} ({n}x)")
    print(f"  {offen} Zeilen weiterhin ohne Herstellerangabe im Dokument")
    # Deckt die TSV den Bestand ab? Eine aus 80 Dokumenten gelesene TSV sieht
    # genauso erfolgreich aus wie eine aus 414 — nur bleiben dann tausende
    # Zeilen ohne Marke, und niemand sagt es. Dieselbe Wache wie in
    # nacharbeit.py setzen (FALLSTRICKE 4.6).
    im_bestand = {r[0] for r in con.execute(
        "SELECT source_file FROM document WHERE status = 'ok'")}
    in_tsv = set(je_datei) & im_bestand
    if len(in_tsv) < 0.5 * len(im_bestand):
        print(f"  WARNUNG: die TSV kennt {len(in_tsv)} der {len(im_bestand)} "
              "Dokumente des Bestands.")
        print("  Ist das die selbst gelesene Fassung? Sonst neu lesen mit:")
        print("    python hersteller.py lesen <verzeichnis mit den PDF>")
    con.close()
    return 0


def pruefen():
    """Hält die Blocküberschrift gegen die unabhängig belegten Zeilen.

    Die Zuordnung aus der Überschrift ist nur so viel wert wie ihre Gegenprobe.
    Geprüft wird gegen Zeilen, die `resolve.py` auf ANDEREM Weg belegt hat —
    aus der Schreibweise der Bezeichnung, aus dem Korpuswissen, aus einer
    Korrektur. Stimmen die überein, stützen sich zwei unabhängige Wege
    gegenseitig; widersprechen sie, ist eine der beiden Quellen falsch gelesen,
    und dann darf nichts davon ausgeliefert werden.

    Diese Prüfung läuft in `qa_daten.py` mit. Ohne sie wäre die Herkunft der
    Zuordnung eine Behauptung aus einem einmaligen Lauf.
    """
    common.db_muss_da_sein(DB)
    if not os.path.isfile(TSV):
        print("  hersteller.tsv fehlt"); return 0
    con = sqlite3.connect(DB); con.row_factory = sqlite3.Row
    je_datei = collections.defaultdict(dict)
    for z in open(TSV, encoding="utf-8"):
        if z.startswith("#") or not z.strip(): continue
        t = (z.rstrip("\n").split("\t") + [""] * 5)[:5]
        if t[3].strip(): je_datei[t[0].strip()][t[1].strip()] = t[3].strip()

    # Unabhängig ist nur, was die BEZEICHNUNG SELBST schreibt: „KIA SPORTAGE"
    # nennt ihre Marke im Namen, „SEAT ALHAMBRA" ihre. Das lässt sich aus der
    # Zeichenkette allein bestimmen, ohne resolve.py zu fragen.
    #
    # Die naheliegende Prüfung — gegen `make_method` — taugt dafür NICHT, und
    # zwar in beide Richtungen: Korpus- und Dokumentpaare baut resolve.py aus
    # eben den Zeilen, die dieses Skript gesetzt hat (die stützten sich selbst),
    # und nach einem vollständigen Durchlauf tragen genau diese Zeilen die
    # Methode „row" — die unabhängigen Belege sind dann aufgebraucht, und die
    # Prüfung meldet triumphierend „0 von 0". Eine Prüfung, die nur vor ihrem
    # eigenen Schritt etwas misst, ist keine.
    alle_marken = set(makes.VEHICLE_MAKES)

    ok = falsch = ausgewichen = 0; bsp = []
    korrigiert = []          # Überschrift und Handkorrektur widersprechen sich
    for datei, karte in je_datei.items():
        d = con.execute("SELECT id FROM document WHERE source_file = ?", (datei,)).fetchone()
        if not d: continue
        for r in con.execute("""SELECT DISTINCT v.designation, v.make_method,
                                       (SELECT canonical FROM make WHERE id = v.make_id) kanon
                                FROM vehicle_row v WHERE v.document_id = ?""", (d["id"],)):
            soll = karte.get(norm(r["designation"]))
            if not soll: continue
            selbst = makes.prefix_make(r["designation"] or "", alle_marken)
            if r["make_method"] == "override" and r["kanon"] and soll != r["kanon"]:
                # Kein Fehler, sondern der Zweck der Korrektur: der FREELANDER
                # steht in einem ROVER-Anhang, der VENGA in einem HYUNDAI-Anhang.
                # overrides.tsv sagt genau das, mit Begründung, und gewinnt.
                korrigiert.append(((r["designation"] or "")[:28], soll, r["kanon"]))
                continue
            if not selbst: continue
            if selbst == soll:
                ok += 1
                continue
            # Name und Überschrift sind verschieden — das ist der Konzernfall
            # (MINI unter BMW, Alfa Romeo unter Fiat). Entscheidend ist nicht,
            # DASS sie sich unterscheiden, sondern WO die Zeile gelandet ist:
            # beim Namen gehört sie hin, bei der Überschrift wäre sie ein Fehler.
            if r["kanon"] == selbst:
                ausgewichen += 1
            else:
                falsch += 1
                if len(bsp) < 8:
                    bsp.append((datei[:26], (r["designation"] or "")[:30], selbst, soll))
    con.close()
    print(f"  Blocküberschrift gegen die Marke, die die Bezeichnung selbst nennt: "
          f"{ok} stimmen überein, {ausgewichen} Konzernfälle beim Markennamen "
          f"geblieben, {falsch} falsch zugeordnet")
    for b in bsp:
        print(f"    {b[0]:28} {b[1]:32} Name sagt={b[2]:16} Block sagt={b[3]}")
    if korrigiert:
        gezaehlt = collections.Counter(korrigiert)
        print(f"  {len(korrigiert)} Zeilen, die overrides.tsv absichtlich gegen die "
              f"Überschrift stellt:")
        for (bez, block, ist), n in gezaehlt.most_common(6):
            print(f"    {bez:30} Überschrift {block:16} -> korrigiert zu {ist} ({n}x)")
    return 1 if falsch else 0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("modus", choices=["lesen", "setzen", "pruefen"])
    ap.add_argument("verzeichnis", nargs="?")
    a = ap.parse_args()
    if a.modus == "lesen":
        if not a.verzeichnis:
            sys.exit("'lesen' braucht ein Verzeichnis mit den PDF")
        sys.exit(lesen(a.verzeichnis))
    if a.modus == "pruefen":
        sys.exit(pruefen())
    sys.exit(setzen())


if __name__ == "__main__":
    main()
