#!/usr/bin/env python3
"""Liest die Befestigungsteile je Fahrzeugtyp aus der Textschicht.

    python3 befestigung.py lesen   <verzeichnis>   PDF -> befestigung.tsv
    python3 befestigung.py pruefen <verzeichnis>   Fund gegen den Bestand
    python3 befestigung.py setzen                  TSV -> Datenbank

WARUM DIESER ZUERST UND NICHT DER GRÖSSTE. Die Deckungsprobe zählt über 414
Dokumente 687 fehlende Reifengrössen und nur 195 fehlende Befestigungsangaben
(102 Gewinde, 93 Schaftlängen). Trotzdem kommt dieser Leser vorher.

`Befestigungsteile` ist eine BLOCKüberschrift wie das Anzugsmoment — sie gilt
für die Fahrzeugzeilen darunter, und ein Gutachten führt mehrere. Die Datenbank
hatte dafür ein einziges Feld je Dokument, `document.fastener_text`, zu 95 %
gefüllt. Also galt die Spalte als in Ordnung. In `366-0029-16-WIRD-N5-2` steht:

    Befestigungsteile : Kegelbundschrauben M12x1,25, Schaftl. 28 mm, Kegelw. 60 Grad
    Befestigungsteile : Kegelbundschrauben M14x1,5,  Schaftl. 32 mm, Kegelw. 60 Grad

Zwei Gewinde, zwei Schaftlängen, ein Feld. 34 von 80 lokal geprüften Dokumenten
führen mehrere. Ein falsches Anzugsmoment merkt der Drehmomentschlüssel; eine
falsche Gewindegrösse merkt erst das Gewinde, und eine zu kurze Schaftlänge
merkt niemand, bis das Rad sich löst.

DIE FORM. Wie beim Moment: Kopf in Spalte 0, Wert hinter dem Doppelpunkt,
eingerückte Folgezeilen gehören dazu. Über 135 Gutachten gezählt: 331
Befestigungszeilen in 18 Schreibweisen, 16 Fortsetzungszeilen.

    Kegelbundschrauben M14x1,5, Schaftl. 28 mm, Kegelw. 60 Grad, für Typ : 1KP;
                                                                3C; AU; AUV
    Kegelbund-muttern  M12x1,5, Kegelw. 60 Grad
    Kugelbundschrauben M14x1,5, Schaftl. 30 mm, Durchm. 28 mm

Sechs Bauarten (Kegelbund-/Kugelbund-/Lochkreisversatz-, Schrauben wie
Muttern), manche mit Trennstrich mitten im Wort. Muttern haben keine
Schaftlänge — ihr Fehlen ist dort kein Verlust, und der Leser darf es nicht als
einen melden. Der Sitz ist entweder ein Kegelwinkel in Grad oder ein
Kugeldurchmesser in mm; beides zu „Sitz" zusammenzuziehen wäre bequem und
falsch, denn eine Kugelbundschraube in einem Kegelsitz trägt nicht.

WAS SIE NICHT ENTSCHEIDET. Nennt ein Dokument zwei Befestigungen OHNE Typliste,
bleibt offen, welche für welche Zeile gilt — dann stehen beide da, und das
Blatt muss beide zeigen. Raten wäre hier besonders teuer.
"""
import argparse, collections, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import hersteller, common

DB  = common.db_pfad()
TSV = os.path.join(HERE, "befestigung.tsv")

RE_KOPF  = re.compile(r"^\s*Befestigungsteile\s*:\s*(.*)$")
RE_MAKER = re.compile(r"^\s*Verwendungsbereich/Fz-Hersteller\s*:\s*(.+?)\s*$")
RE_ANDER = re.compile(r"^\s*(Zubehör|Anzugsmoment|Verkaufsbezeichnung|"
                      r"Verwendungsbereich|Fahrzeugtyp|Radgröße|Lochkreis)\b")

# Bauart: der Trennstrich steht mitten im Wort („Kegelbund-muttern"), darum
# optional. Gezählt: 6 Bauarten in 18 Schreibweisen.
RE_ART   = re.compile(r"\b((?:Kegelbund|Kugelbund|Lochkreisversatz)-?"
                      r"(?:schrauben|muttern)|Radschrauben|Radmuttern)\b", re.I)
RE_GEW   = re.compile(r"\bM\s?(\d{2})\s?[xX]\s?(\d(?:[.,]\d{1,2})?)")
# Nicht jedes Radgewinde ist metrisch. `Kegelbundmuttern 1/2" UNF` steht so im
# Gutachten (amerikanische Bauart, hier zweimal) und wurde als „Gewinde nicht
# erkannt" gemeldet — die wichtigste Angabe überhaupt, und sie stand lesbar da.
# Das Zoll-Gewinde zu lesen ist kein Raten: es ist dieselbe Treue zum Wortlaut
# wie bei M14x1,5. Die Anführungszeichen kommen aus pdftotext in drei Formen.
RE_ZOLL  = re.compile(r"\b(\d{1,2}/\d{1,2})\s*[\"”″']?\s*(UNF|UNC)\b", re.I)


def gewinde_von(roh):
    """Metrisch oder Zoll — in dieser Reihenfolge, beides wörtlich."""
    m = RE_GEW.search(roh)
    if m:
        return f"M{m.group(1)}x{m.group(2).replace(',', '.')}"
    z = RE_ZOLL.search(roh)
    if z:
        return f'{z.group(1)}"{z.group(2).upper()}'
    return ""
# Die Schaftlänge kann eine SPANNE sein: „Schaftl. 22-26 mm" (einmal in 235
# Angaben). Nur den Anfang zu nehmen wäre eine stille Verengung, nur das Ende
# eine stille Verlängerung — beide Enden werden gelesen.
RE_SCHA  = re.compile(r"Schaftl\.?\s*:?\s*(\d{2}(?:[.,]\d)?)(?:\s?-\s?(\d{2}(?:[.,]\d)?))?\s?mm")
RE_KEGEL = re.compile(r"Kegelw\.?\s*:?\s*(\d{2})\s?Grad")
RE_KUGEL = re.compile(r"Durchm\.?\s*:?\s*(\d{2}(?:[.,]\d)?)\s?mm")
RE_TYP   = re.compile(r"f(?:ü|ue)r\s*Typ\s*:\s*(.*)$")


def norm_art(s):
    """„Kegelbund-muttern" und „Kegelbundmuttern" sind dieselbe Bauart."""
    return re.sub(r"-", "", " ".join((s or "").split())).capitalize() or ""


def komma(s):
    return None if s is None else float(str(s).replace(",", "."))


def eintraege_aus_text(t, datei=""):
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
        spalte = zl[i].index(":") + 1
        teile = [k.group(1)]
        kopfzeile = i
        j = i + 1
        # Folgezeilen: eingerückt bis zur Wertspalte und keine neue
        # Beschriftung. Dieselbe Regel wie in momente.py — der Einzug
        # entscheidet, nicht das Wort (FALLSTRICKE 6.12).
        while j < len(zl):
            z = zl[j]
            if not z.strip(): break
            if RE_ANDER.match(z) or RE_KOPF.match(z): break
            if len(z) - len(z.lstrip()) < spalte - 6: break
            teile.append(z.strip()); j += 1
        roh = " ".join(" ".join(teile).split())
        i = j

        art = RE_ART.search(roh)
        gew = gewinde_von(roh)
        sch = RE_SCHA.search(roh)
        keg = RE_KEGEL.search(roh)
        kug = RE_KUGEL.search(roh)
        typ = RE_TYP.search(roh)
        # Ein Klammerzusatz MIT Leerzeichen davor ist eine Bedingung, keine
        # Typangabe: „PDE (Kegelbund)", „(Nur BMW X1)", „(ab e11*2007/46*0243*01)".
        # OHNE Leerzeichen gehört die Klammer zum Code selbst — `XA5P(S)(EU,M)`
        # ist ein Fahrzeugtyp, und ihn abzuschneiden hiesse ihn zu verlieren
        # (derselbe Unterschied wie bei den Momenten, FALLSTRICKE 6.12).
        # 73 von 970 Typangaben tragen einen solchen Zusatz; 20 davon sind NUR
        # ein Zusatz und gar kein Typ.
        typen, hinweise = [], []
        if typ:
            # Das Semikolon trennt die Typen — aber nicht INNERHALB einer
            # Klammer: „(nur BMW 3er; 4er)" zerfiel sonst in „(nur BMW 3er"
            # und „4er)", und aus einer Bedingung wurden zwei Scherben.
            stuecke, offen = [], ""
            for roh_s in typ.group(1).split(";"):
                offen = (offen + ";" + roh_s) if offen else roh_s
                if offen.count("(") <= offen.count(")"):
                    stuecke.append(offen); offen = ""
            if offen: stuecke.append(offen)
            for stueck in stuecke:
                s = " ".join(stueck.split())
                if not s: continue
                # Reihenfolge entscheidet. „(nur BMW 3er (F30) ab 2012)" ist
                # eine Bedingung MIT verschachtelter Klammer; die allgemeine
                # Regel „Text, Leerzeichen, Klammer" griff auf die INNERE
                # Klammer zu und machte aus „(nur BMW 3er" einen Fahrzeugtyp.
                # Darum zuerst prüfen, ob die ganze Angabe eine Klammer ist.
                if s.startswith("(") and s.endswith(")"):
                    hinweise.append(s[1:-1])
                    continue
                # Gierig, nicht sparsam: `XW6(M) (Flachbund lose)` ist der Typ
                # `XW6(M)` mit einer Bedingung. Ein Muster, das vor der
                # Klammer keine Klammer duldet, findet hier gar nichts.
                m2 = re.match(r"^(.*\S)\s+\((.+)\)\s*$", s)
                if m2:
                    typen.append(m2.group(1))
                    hinweise.append(m2.group(2))
                else:
                    typen.append(s)
        seq += 1
        funde.append({
            "datei": datei, "zeile": kopfzeile + 1, "seq": seq,
            "art": norm_art(art.group(1)) if art else "",
            "gewinde": gew,
            "schaftlaenge_mm": sch.group(1).replace(",", ".") if sch else "",
            "schaftlaenge_bis_mm": (sch.group(2).replace(",", ".")
                                    if sch and sch.group(2) else ""),
            # Kegelwinkel und Kugeldurchmesser sind NICHT dasselbe Feld.
            "kegelwinkel_grad": keg.group(1) if keg else "",
            "kugeldurchm_mm": kug.group(1).replace(",", ".") if kug else "",
            "typen": ";".join(typen),
            "typ_hinweise": "; ".join(hinweise),
            "raw_make": marke,
            "roh": roh[:200],
        })
    return funde


# ---------------------------------------------------------------------------
# ZWEITE FORM: die Tabelle `Befestigungsmittel` der Familie 55* (TÜV Rheinland
# und PSA). Sie sieht anders aus und ist BESSER als die Blocküberschrift:
#
#     Befestigungsmittel
#      Nr.   Art der Befestigungsmittel   Bund         Anzugsmoment (Nm)   Schaftlänge (mm)
#      S01   Schraube M14x1,5             Kegel 60°    120                 28
#      S02   Schraube M14x1,5             Kegel 60°    140                 28
#      S03   Serienschraube M14x1,5       Kugel 26 mm  120                 31,5
#      S04   Mutter M12x1,25              Kegel 60°    110                 -
#
# Die Fahrzeugzeile verweist am Ende ihrer Auflagenspalte auf die Nummer:
#
#      245/35R18   K1c K2c K44 K46 T88 T89 T92   V18 S01
#
# Das ist eine Zuordnung JE ZEILE, keine je Block — genauer als alles, was die
# anderen Familien hergeben. Der Code `S01` steht bereits in der Datenbank
# (3.848 Zeilen) und seine Auflage sagt wörtlich „siehe Seite 1"; was fehlte,
# war allein die Tabelle auf Seite 1. Darum liest dieser Teil sie nach und
# bringt gleich DREI Angaben je Zeile mit: Bauart samt Gewinde, Anzugsmoment
# und Schaftlänge.
#
# Drei Dinge, die hier nicht zusammengezogen werden:
#  * `Serienschraube` ist nicht `Schraube`. Sie bedeutet: die mitgelieferten
#    Teile NICHT verwenden, sondern die des Fahrzeugs. Wer das Wort einebnet,
#    schickt die Werkstatt mit der falschen Schraube los.
#  * `Kugel 26 mm` ist ein Durchmesser, `Kegel 60°` ein Winkel. Eine
#    Kugelbundschraube in einem Kegelsitz trägt nicht.
#  * `Klasse 10` ist die Festigkeitsklasse und gehört in den Hinweis, nicht in
#    die Bauart.
RE_MITTEL_KOPF = re.compile(r"^\s*Nr\.\s+Art der Befestigungsmittel\b")
RE_MITTEL_NR   = re.compile(r"^S\d{2}$")
RE_BUND_KEGEL  = re.compile(r"Kegel\s*(\d{2})\s*°")
# Drei Schreibweisen für denselben Durchmesser: `Kugel 26 mm`, `Kugel d=28mm`
# und `Kugel d=28` (dann steht das mm in der Folgezeile oder gar nicht).
RE_BUND_KUGEL  = re.compile(r"Kugel\s*(?:d\s*=\s*)?(\d{2}(?:[.,]\d)?)\s*(?:mm)?\b")

# Die Spaltentitel der Tabelle. Ihre Anfänge in der Kopfzeile sind die
# Spaltenanfänge; daran wird jede Zelle gemessen.
MITTEL_TITEL = ("Nr.", "Art der Befestigungsmittel", "Bund", "Anzugsmoment",
                "Schaftlänge")


def kopf_spalten(kopfzeile):
    """[(name, startspalte)] — in der Reihenfolge der Kopfzeile."""
    raus = []
    for titel in MITTEL_TITEL:
        k = kopfzeile.find(titel)
        if k >= 0: raus.append((titel, k))
    raus.sort(key=lambda x: x[1])
    return raus


def zellen_nach_spalten(teile, spalten):
    """Jede Zelle der Spalte zuordnen, unter der sie steht.

    Nicht am Trennmuster `zwei Leerzeichen`: `Kugel d=28` ist EINE Zelle mit
    einem Leerzeichen, `160                    34,5` sind zwei. Und eine
    Folgezeile ergänzt die Zelle, unter der sie steht — so kommt `d=28mm`
    zum `Kugel` der Zeile darüber und nicht in die Bauart.
    """
    zellen = ["" for _ in range(max(5, len(spalten)))]
    for z in teile:
        for m in re.finditer(r"\S(?:.*?\S)?(?=\s{2,}|$)", z.rstrip()):
            start, text = m.start(), m.group().strip()
            if not text: continue
            # Die letzte Spalte, die nicht rechts von der Zelle beginnt; eine
            # um bis zu zwei Zeichen nach links verrutschte Zelle gehört noch
            # dazu (Zahlen werden gelegentlich rechtsbündig gesetzt).
            k = 0
            for idx, (_, anfang) in enumerate(spalten):
                if start + 2 >= anfang: k = idx
            if k >= len(zellen): continue
            zellen[k] = (zellen[k] + " " + text).strip() if zellen[k] else text
    return zellen
RE_ART_MITTEL  = re.compile(r"^(Serienschraube|Serienmutter|Schraube|Mutter|"
                            r"Radschraube|Radmutter)\b\s*(.*)$", re.I)


def mittel_aus_text(t, datei=""):
    """Die Tabelle `Befestigungsmittel` — eine Zeile je Nummer S01, S02, ...

    Eine Tabellenzeile kann über ZWEI Textzeilen laufen:

        S01       Serienschraube M14x1,5       Kugel         160    36
                  (2-teilig)                   d=28mm
        S02       Serienschraube M14x1,5       Kugel d=28    160    34,5

    Die erste Fassung endete beim ersten Satz, der nicht mit einer Nummer
    beginnt — also bei `(2-teilig)`, und S02 und S03 kamen nie an. Gemerkt hat
    das nicht der Leser, sondern der Abgleich mit den Fahrzeugzeilen: die
    verweisen auf S02, und die Tabelle kannte nur S01.

    Die Folgezeile trägt dabei ECHTE Angaben: `d=28mm` ist der Kugeldurchmesser
    aus Spalte `Bund`, abgetrennt vom Rest seiner Zeile. Sie zu überspringen
    hiesse, den Durchmesser zu verlieren.

    Darum: die Spaltenanfänge kommen aus der Kopfzeile, jede Zelle wird der
    Spalte zugeordnet, unter der sie STEHT, und eine Folgezeile ergänzt die
    Zellen der Zeile darüber. Dieselbe Regel wie in momente.py und im
    Blockleser — der Einzug entscheidet, nicht das Wort (FALLSTRICKE 6.12).
    """
    zl = t.split("\n")
    funde, seq, i = [], 0, 0
    while i < len(zl):
        if not RE_MITTEL_KOPF.match(zl[i]):
            i += 1; continue
        kopf = i
        spalten = kopf_spalten(zl[i])
        roh_zeilen, j = [], i + 1
        while j < len(zl):
            z = zl[j]
            if not z.strip():
                # Eine Leerzeile beendet die Tabelle nur, wenn danach keine
                # Nummer mehr kommt: zwischen Kopf und erster Zeile steht oft
                # eine, und manche Tabellen setzen eine zwischen die Zeilen.
                nach = next((x for x in zl[j + 1:j + 4] if x.strip()), "")
                if not re.match(r"^\s*S\d{2}\b", nach): break
                j += 1; continue
            if re.match(r"^\s*S\d{2}\b", z):
                roh_zeilen.append([z]); j += 1; continue
            # Folgezeile: eingerückt bis mindestens zur zweiten Spalte und
            # unter einer Zeile, zu der sie gehören kann.
            einzug = len(z) - len(z.lstrip())
            if roh_zeilen and len(spalten) > 1 and einzug >= spalten[1][1] - 4:
                roh_zeilen[-1].append(z); j += 1; continue
            break

        for teile in roh_zeilen:
            zellen = zellen_nach_spalten(teile, spalten)
            nr       = zellen[0]
            art_roh  = zellen[1]
            bund     = zellen[2]
            moment   = zellen[3]
            schaft   = zellen[4]
            z = " ".join(" ".join(x.split()) for x in teile)
            seq += 1

            # Manche Tabellen verlieren beim Textauszug ihre Spaltenabstände —
            # dann steht alles in EINER Zelle:
            #
            #   'Nr.    Art der Befestigungsmittel Bund    Anzugsmoment (Nm)   Schaftlänge (mm)'
            #   'S01    Serienschraube M14x1,5 Kugel 26 mm 120                 27'
            #
            # Schon die Kopfzeile trennt `Befestigungsmittel` und `Bund` nur
            # durch EIN Leerzeichen; über die Spaltenanfänge ist da nichts mehr
            # zu holen. Die Reihenfolge der Spalten liegt aber fest (Art, Bund,
            # Moment, Schaftlänge), und `Kegel`/`Kugel` ist der Anfang der
            # zweiten. Also wird nur die eine zusammengelaufene Zelle von links
            # nach rechts aufgeteilt — und nur dort, wo die Zielspalte LEER ist,
            # damit eine richtig gelesene Zeile nie überschrieben wird.
            if not bund:
                tren = re.search(r"\b(Kegel|Kugel)\b", art_roh)
                if tren:
                    bund, art_roh = art_roh[tren.start():].strip(), art_roh[:tren.start()].strip()
                    # Was hinter dem Bund als freistehende Zahl steht, ist das
                    # Moment — die nächste Spalte in der Reihenfolge.
                    nach = re.search(r"\b(\d{2,3})\s*$", bund)
                    if nach and not moment:
                        moment = nach.group(1)
                        bund = bund[:nach.start()].strip()

            am = RE_ART_MITTEL.match(art_roh)
            art, rest = (am.group(1), am.group(2)) if am else ("", art_roh)
            gew = gewinde_von(art_roh)
            # Was nach Bauart und Gewinde übrig bleibt, ist ein Zusatz
            # („Klasse 10"), kein Teil der Bauart.
            zusatz = re.sub(r"\bM\s?\d{2}\s?[xX]\s?\d(?:[.,]\d{1,2})?", "", rest).strip(" ,")
            # `(2-teilig)` steht in der Quelle in Klammern, weil es dort hinter
            # der Bauart hängt. Als eigenes Feld braucht es sie nicht — der
            # Wortlaut bleibt in `roh`. Zweiteilig heisst: Schraube mit
            # mitlaufender Scheibe; das gehört auf das Blatt.
            zusatz = re.sub(r"^\((.*)\)$", r"\1", zusatz.strip()).strip()
            keg = RE_BUND_KEGEL.search(bund)
            kug = RE_BUND_KUGEL.search(bund)
            funde.append({
                "datei": datei, "zeile": kopf + 1, "seq": seq,
                "code": nr,
                # Die Bauart heisst hier „Schraube", nicht „Kegelbundschrauben".
                # Zusammen mit dem Bund ergibt das dieselbe Aussage; den Namen
                # der anderen Familie darüberzuschreiben hiesse, den Wortlaut
                # des Gutachtens zu ersetzen.
                "art": art[:1].upper() + art[1:].lower() if art else "",
                "gewinde": gew,
                "schaftlaenge_mm": (schaft.replace(",", ".")
                                    if re.match(r"^\d{2}([.,]\d)?$", schaft) else ""),
                "schaftlaenge_bis_mm": "",
                "kegelwinkel_grad": keg.group(1) if keg else "",
                "kugeldurchm_mm": kug.group(1).replace(",", ".") if kug else "",
                "moment_nm": moment if re.match(r"^\d{2,3}$", moment) else "",
                # Keine Typliste: die Zuordnung läuft über den Code, nicht über
                # den Fahrzeugtyp. Das Feld bleibt leer, damit niemand die
                # beiden Wege vermischt.
                "typen": "",
                "typ_hinweise": zusatz,
                "raw_make": "",
                "roh": " ".join(z.split())[:200],
            })
        i = max(j, kopf + 1)
    return funde


def text(pfad):
    try:
        t, _ = hersteller.text_von(pfad)
        return t
    except hersteller.LeseFehler as e:
        sys.exit(f"ABBRUCH: {e}")


SPALTEN = ["datei", "zeile", "seq", "code", "art", "gewinde", "schaftlaenge_mm",
           "schaftlaenge_bis_mm",
           "kegelwinkel_grad", "kugeldurchm_mm", "moment_nm",
           "typen", "typ_hinweise", "raw_make", "roh"]


def leer_ergaenzen(funde):
    """Beide Formen schreiben in dieselbe TSV, also braucht jede jede Spalte."""
    for e in funde:
        for s in SPALTEN:
            e.setdefault(s, "")
    return funde


def lesen(verzeichnis):
    import qa_deckung
    pdfs = qa_deckung.finde_pdfs([verzeichnis])
    if not pdfs:
        sys.exit(f"ABBRUCH: unter {verzeichnis} liegt keine einzige PDF.")
    alle, ohne, mittel_dateien = [], 0, set()
    for datei, pfad in sorted(pdfs.items()):
        t = text(pfad)
        # Zwei Formen, zwei Leser. Ein Dokument kann theoretisch beide führen;
        # darum wird nicht nach der ersten abgebrochen.
        gefunden = False
        if "Befestigungsteile" in t:
            neu = leer_ergaenzen(eintraege_aus_text(t, datei))
            if neu: alle += neu; gefunden = True
        if "Befestigungsmittel" in t:
            neu = leer_ergaenzen(mittel_aus_text(t, datei))
            if neu:
                alle += neu; gefunden = True; mittel_dateien.add(datei)
        if not gefunden:
            ohne += 1

    with open(TSV, "w", encoding="utf-8") as fh:
        fh.write("# Befestigungsteile je Block, stur aus der Textschicht.\n")
        fh.write("# ERZEUGT von befestigung.py lesen — von Hand nichts ändern.\n")
        fh.write("# Eine Zeile je Befestigungsangabe. `typen` leer = die Angabe\n")
        fh.write("# gilt für den ganzen Block, ohne Typeinschränkung.\n")
        fh.write("# Muttern haben keine Schaftlänge; leer heisst dort NICHT\n")
        fh.write("# 'fehlt', sondern 'gibt es nicht'.\n")
        fh.write("\t".join(SPALTEN) + "\n")
        for e in alle:
            fh.write("\t".join(str(e[s]) for s in SPALTEN) + "\n")

    dateien = {e["datei"] for e in alle}
    mehrere = sum(1 for d in dateien
                  if len({(e["gewinde"], e["schaftlaenge_mm"])
                          for e in alle if e["datei"] == d}) > 1)
    print(f"{len(pdfs) - ohne} PDF mit Befestigungszeile, {ohne} ohne")
    print(f"{len(alle)} Angaben aus {len(dateien)} Dateien -> {TSV}")
    print(f"  {mehrere} Dateien führen MEHRERE verschiedene Befestigungen")
    mit_code = [e for e in alle if e.get("code")]
    if mit_code:
        print(f"  {len(mit_code)} Angaben aus der Tabelle `Befestigungsmittel` "
              f"in {len(mittel_dateien)} Dateien (Zuordnung je Zeile über S01, S02, ...),")
        print(f"      davon {sum(1 for e in mit_code if e.get('moment_nm'))} "
              "mit Anzugsmoment aus derselben Zeile")
    for f in ("art", "gewinde", "schaftlaenge_mm", "kegelwinkel_grad",
              "kugeldurchm_mm", "typen"):
        print(f"  {sum(1 for e in alle if e[f]):6}  {f}")
    fehlt_gew = [e for e in alle if not e["gewinde"]]
    if fehlt_gew:
        print(f"\n  {len(fehlt_gew)} Angaben OHNE erkanntes Gewinde — das ist die\n"
              "  wichtigste Angabe überhaupt, hier sind die ersten:")
        for e in fehlt_gew[:5]: print(f"      {e['datei'][:26]:26} {e['roh'][:60]}")
    # Das Gewinde ist die Angabe, bei der ein Irrtum das Rad kostet. Was nicht
    # zu den vier üblichen gehört, wird gemeldet — nicht stillschweigend
    # berichtigt: die Quelle sagt, was sie sagt, und ein Mensch sieht nach.
    UEBLICH = {"M12x1.25", "M12x1.5", "M14x1.25", "M14x1.5"}
    selten = [e for e in alle if e["gewinde"] and e["gewinde"] not in UEBLICH]
    if selten:
        print(f"\n  {len(selten)} Angaben mit unüblichem Gewinde — am Seitenbild "
              "nachsehen, nicht raten:")
        for e in selten[:6]:
            print(f"      {e['datei'][:26]:26} {e['gewinde']:10} {e['roh'][:52]}")
    # Eine Zelle, die in der FALSCHEN Spalte landet, sieht für sich harmlos aus:
    # sie steht da, nur eben als Zusatz statt als Bund und Moment. Gefunden habe
    # ich das erste Vorkommen mit dem Auge in der Ausgabe („Kugel 26 mm 120" als
    # Hinweis) — das ist kein Verfahren. Der Hinweis darf keinen Bund und keine
    # dreistellige Zahl enthalten; beides gehört in eine eigene Spalte.
    verrutscht = [e for e in alle if e.get("code") and e.get("typ_hinweise")
                  and re.search(r"\bKugel\b|\bKegel\b|\b\d{3}\b", e["typ_hinweise"])]
    if verrutscht:
        print(f"\n  {len(verrutscht)} Tabellenzeilen, deren Spalten nicht "
              "aufgegangen sind:\n  im Zusatz steht ein Bund oder eine "
              "dreistellige Zahl, also fehlt sie\n  in ihrer eigenen Spalte:")
        for e in verrutscht[:6]:
            print(f"      {e['datei'][:30]:30} {e['code']}  Zusatz "
                  f"{e['typ_hinweise'][:34]!r}")
    # Der Sitz hat eine physikalische Spanne: ein Kugelbund misst 20 bis 35 mm
    # (R12 bis R14 im Handel, als Durchmesser geschrieben), ein Kegel 60 Grad.
    # Gemeldet wurde bisher nur das unübliche GEWINDE — ein unmöglicher Bund
    # lief durch. Im Bestand steht `Kugelbundschrauben M14x1,5, Schaftl. 28 mm,
    # Durchm. 60 mm`: 60 mm gibt es nicht, und die Zahl ist verdächtig genau
    # der Kegelwinkel. Berichtigt wird nichts — die Quelle sagt, was sie sagt;
    # aber sie wird GEZEIGT, statt als Messwert weiterzulaufen.
    unmoeglich = []
    for e in alle:
        kd = e.get("kugeldurchm_mm")
        kw = e.get("kegelwinkel_grad")
        if kd and not (20 <= float(kd) <= 35):
            unmoeglich.append((e, f"Kugeldurchmesser {kd} mm"))
        elif kw and int(kw) != 60:
            unmoeglich.append((e, f"Kegelwinkel {kw} Grad"))
    if unmoeglich:
        print(f"\n  {len(unmoeglich)} Angaben mit einem Sitz ausserhalb des "
              "Möglichen — am Seitenbild\n  nachsehen; berichtigt wird hier nichts:")
        for e, was in unmoeglich[:6]:
            print(f"      {e['datei'][:30]:30} {was:26} {e['roh'][:44]}")
    spanne = [e for e in alle if e.get("schaftlaenge_bis_mm")]
    if spanne:
        print(f"\n  {len(spanne)} Angaben mit einer Schaftlängen-SPANNE:")
        for e in spanne[:4]:
            print(f"      {e['datei'][:26]:26} {e['schaftlaenge_mm']}–"
                  f"{e['schaftlaenge_bis_mm']} mm")
    arten = collections.Counter(e["art"] for e in alle if e["art"])
    print("\n  Bauarten:", dict(arten.most_common()))
    return 0


def tsv_lesen():
    if not os.path.isfile(TSV):
        sys.exit(f"ABBRUCH: {TSV} fehlt.\n"
                 "  Erst `befestigung.py lesen <verzeichnis>` laufen lassen.")
    with open(TSV, encoding="utf-8") as fh:
        zeilen = [l.rstrip("\n") for l in fh
                  if not l.startswith("#") and l.strip()]
    kopf = zeilen[0].split("\t")
    return [dict(zip(kopf, z.split("\t"))) for z in zeilen[1:]]


def pruefen(verzeichnis):
    import qa_deckung
    pdfs = qa_deckung.finde_pdfs([verzeichnis])
    if not pdfs:
        sys.exit(f"ABBRUCH: unter {verzeichnis} liegt keine einzige PDF.")
    con = qa_deckung.verbinden()
    ids = {r[0]: r[1] for r in con.execute(
        "SELECT source_file, id FROM document WHERE status = 'ok'")}

    q_ges = b_ges = 0
    luecke, abweichend, haenger = [], [], []
    for datei, pfad in sorted(pdfs.items()):
        if datei not in ids: continue
        t = text(pfad)
        # Hängende Verweise: eine Fahrzeugzeile nennt S02, die gelesene Tabelle
        # kennt aber nur S01. Dann FEHLT eine Tabellenzeile — in der Regel, weil
        # die Tabelle über einen Seitenumbruch läuft oder anders gesetzt ist.
        # Dieser Abgleich ist der einzige, der so eine Lücke zeigen kann: beide
        # Seiten sehen für sich vollständig aus.
        if "Befestigungsmittel" in t:
            gelesen = {x["code"] for x in mittel_aus_text(t, datei) if x.get("code")}
            verwiesen = {r[0] for r in con.execute(
                "SELECT DISTINCT rc.code FROM row_code rc "
                "JOIN vehicle_row r ON r.id = rc.row_id "
                "WHERE r.document_id = ? AND rc.code GLOB 'S[0-9][0-9]'",
                (ids[datei],))}
            fehlt = sorted(verwiesen - gelesen)
            if fehlt:
                haenger.append((datei, fehlt, sorted(gelesen)))
        if "Befestigungsteile" not in t: continue
        e = eintraege_aus_text(t, datei)
        quelle = {(x["gewinde"], x["schaftlaenge_mm"]) for x in e if x["gewinde"]}
        b = con.execute("SELECT fastener_text FROM document WHERE id = ?",
                        (ids[datei],)).fetchone()[0] or ""
        sb = RE_SCHA.search(b)
        bestand = {(gewinde_von(b),
                    sb.group(1).replace(",", ".") if sb else "")} if b else set()
        q_ges += len(quelle); b_ges += len(quelle & bestand)
        if len(quelle) > 1:
            luecke.append((len(quelle) - len(quelle & bestand), datei,
                           sorted(quelle), sorted(bestand)))
        elif quelle and not (quelle & bestand):
            abweichend.append((datei, sorted(quelle), sorted(bestand)))

    print(f"Quelle  : {q_ges} verschiedene (Gewinde, Schaftlänge) in den Blöcken")
    print(f"Bestand : {b_ges} davon im Feld fastener_text\n")
    print(f"{len(luecke)} Dokumente führen MEHRERE Befestigungen — "
          "das Feld kann nur eine halten:")
    for n, d, q, b in sorted(luecke, reverse=True)[:12]:
        print(f"  {d:34} Quelle {q}  Bestand {b}")
    if abweichend:
        print(f"\n{len(abweichend)} Dokumente mit EINER Befestigung, die der "
              "Bestand anders führt:")
        for d, q, b in abweichend[:8]:
            print(f"  {d:34} Quelle {q}  Bestand {b}")
    if haenger:
        print(f"\n{len(haenger)} Dokumente, in denen eine Fahrzeugzeile auf eine "
              "NUMMER verweist,\ndie in der gelesenen Tabelle fehlt — dort ist eine "
              "Tabellenzeile\nnicht angekommen (Seitenumbruch? anderer Satz?). "
              "Am Seitenbild nachsehen:")
        for d, fehlt, da in haenger[:10]:
            print(f"  {d:34} verwiesen {','.join(fehlt)}  gelesen "
                  f"{','.join(da) or 'nichts'}")
    else:
        print("\nKeine hängenden Verweise: jede Nummer, auf die eine "
              "Fahrzeugzeile zeigt, steht in der Tabelle.")
    con.close()
    return 0


def setzen():
    daten = tsv_lesen()
    import qa_deckung
    con = qa_deckung.verbinden()
    # Eigene Tabelle, nach dem Vorbild von `document_torque`: eine Zeile je
    # Angabe, mit ihrer Typliste. Das eine Feld `document.fastener_text` bleibt
    # unangetastet — das Blatt liest es noch, und ein Schritt, der zwei Dinge
    # gleichzeitig umstellt, lässt sich nicht einzeln zurücknehmen.
    con.execute("""CREATE TABLE IF NOT EXISTS document_fastener (
        document_id INTEGER NOT NULL, seq INTEGER NOT NULL,
        art TEXT, gewinde TEXT, schaftlaenge_mm REAL,
        kegelwinkel_grad INTEGER, kugeldurchm_mm REAL,
        vehicle_types TEXT, raw_make TEXT, roh TEXT,
        PRIMARY KEY (document_id, seq))""")
    # Zwei Spalten für die Tabellenform: `code` ist die Nummer S01, über die
    # die Fahrzeugzeile verweist, `moment_nm` das Anzugsmoment aus DERSELBEN
    # Tabellenzeile. `CREATE TABLE IF NOT EXISTS` legt in einer bestehenden
    # Tabelle keine fehlende Spalte nach — dieselbe Falle wie in nacharbeit.py.
    vorhanden = {r[1] for r in con.execute("PRAGMA table_info(document_fastener)")}
    for spalte, typ in (("code", "TEXT"), ("moment_nm", "INTEGER"),
                        ("typ_hinweise", "TEXT")):
        if spalte not in vorhanden:
            con.execute(f"ALTER TABLE document_fastener ADD COLUMN {spalte} {typ}")

    ids = {r[0]: r[1] for r in con.execute(
        "SELECT source_file, id FROM document WHERE status = 'ok'")}
    je_datei = collections.defaultdict(list)
    for z in daten:
        je_datei[z["datei"]].append(z)

    dok = neu = 0
    vorher = con.execute("SELECT COUNT(*) FROM document_fastener").fetchone()[0]
    # GANZ leeren, nicht je Dokument: `load.py` baut die Tabelle `document` neu
    # auf und vergibt die IDs von vorn. Ein `DELETE WHERE document_id = ?` trifft
    # dann die Zeilen des VORIGEN Laufs nicht mehr — sie bleiben verwaist liegen
    # und hängen beim nächsten Lauf an einer fremden Datei, die zufällig dieselbe
    # ID bekommen hat. Nach drei Durchläufen standen hier 750 Zeilen statt 250,
    # 500 davon verwaist. Diese Tabelle stammt vollständig aus befestigung.tsv;
    # was nicht in der TSV steht, hat hier nichts zu suchen.
    con.execute("DELETE FROM document_fastener")
    for datei, zs in sorted(je_datei.items()):
        if datei not in ids: continue
        did = ids[datei]
        for seq, z in enumerate(zs):
            con.execute("""INSERT INTO document_fastener (document_id, seq, art,
                  gewinde, schaftlaenge_mm, kegelwinkel_grad, kugeldurchm_mm,
                  vehicle_types, raw_make, roh, code, moment_nm, typ_hinweise)
                  VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?)""", (
                did, seq, z["art"] or None, z["gewinde"] or None,
                komma(z["schaftlaenge_mm"]) if z["schaftlaenge_mm"] else None,
                int(z["kegelwinkel_grad"]) if z["kegelwinkel_grad"] else None,
                komma(z["kugeldurchm_mm"]) if z["kugeldurchm_mm"] else None,
                json.dumps([x for x in z["typen"].split(";") if x],
                           ensure_ascii=False),
                z["raw_make"] or None, z["roh"] or None,
                z.get("code") or None,
                int(z["moment_nm"]) if z.get("moment_nm") else None,
                z.get("typ_hinweise") or None))
            neu += 1
        dok += 1
    con.commit()
    print(f"{dok} Dokumente: {vorher} Zeilen raus, {neu} rein")
    # Beide Zahlen NUR über Zeilen mit lebendem Dokument: zählte man die ganze
    # Tabelle, meldete sie nach drei Läufen 48 statt 22 Dokumente mit mehr als
    # einem Gewinde — und die Meldung sähe nach Fortschritt aus.
    mt = con.execute("SELECT COUNT(*) FROM document_fastener f "
                     "JOIN document d ON d.id = f.document_id "
                     "WHERE f.vehicle_types NOT IN ('[]','')").fetchone()[0]
    md = con.execute("SELECT COUNT(*) FROM (SELECT f.document_id "
                     "FROM document_fastener f "
                     "JOIN document d ON d.id = f.document_id "
                     "GROUP BY f.document_id "
                     "HAVING COUNT(DISTINCT f.gewinde) > 1)").fetchone()[0]
    verwaist = con.execute(
        "SELECT COUNT(*) FROM document_fastener f WHERE NOT EXISTS "
        "(SELECT 1 FROM document d WHERE d.id = f.document_id)").fetchone()[0]
    print(f"  {mt} Angaben mit Typliste")
    print(f"  {md} Dokumente mit MEHR ALS EINEM Gewinde")
    # Die Tabellenform zählt gesondert: ihre Zuordnung läuft über den Code und
    # ist je Zeile exakt. Und sie bringt das Moment mit — darum wird gezählt,
    # wie viele Fahrzeugzeilen den Code wirklich tragen. Eine Tabelle, auf die
    # keine Zeile verweist, ist gelesen und nutzlos.
    mc = con.execute("SELECT COUNT(*) FROM document_fastener f "
                     "JOIN document d ON d.id = f.document_id "
                     "WHERE f.code IS NOT NULL").fetchone()[0]
    if mc:
        zeilen = con.execute("""
            SELECT COUNT(DISTINCT r.id) FROM vehicle_row r
            JOIN row_code rc ON rc.row_id = r.id
            JOIN document_fastener f ON f.document_id = r.document_id
                 AND f.code = rc.code
            JOIN document d ON d.id = r.document_id AND d.status = 'ok'""").fetchone()[0]
        print(f"  {mc} Angaben mit Nummer (S01, S02, ...), "
              f"davon erreichen {zeilen} Fahrzeugzeilen ihre Befestigung genau")
    if verwaist:
        print(f"  WARNUNG: {verwaist} Zeilen ohne Dokument — bitte melden")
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
