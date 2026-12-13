#!/usr/bin/env python3
"""Deckungsprobe: findet sich jede ANGABE der Quelle in irgendeinem Feld wieder?

    python3 qa_deckung.py <verzeichnis mit den PDF>

WOZU. Alle anderen Prüfungen wissen, wonach sie suchen: `qa_daten.py` kennt die
Spannen der Zahlenfelder, `audit_leaks.py` kennt die Modellnamen,
`hersteller.py pruefen` kennt die Blocküberschrift. Jede von ihnen findet genau
die Fehler, an die jemand vorher gedacht hat.

Diese Prüfung weiss nichts. Sie zieht aus dem Quelltext alles heraus, was wie
eine ANGABE aussieht, und fragt nur: steht das irgendwo im Bestand? Welche
Spalte es verloren hat, interessiert sie nicht. Deshalb findet sie Verluste in
Spalten, an die niemand gedacht hat.

DREIZEHN WERTTYPEN, und das ist der Punkt. Die ersten vier (Reifengrösse,
Genehmigungsnummer, Nacharbeitsmass, Anzugsmoment) haben 1.146 halbe
Massangaben, 878 fehlende Momentpaare und 918 durch die Kodierung zerstörte
Typangaben zutage gefördert — alle drei fand niemand durch Nachdenken, alle
drei fand diese Prüfung. Danach blieb die Frage: und was ist mit den Spalten,
die hier gar nicht vorkommen? Neun weitere sind dazugekommen (Tragfähigkeit,
Leistung, Einpresstiefe, Lochkreis, Felgenmass, Mittenloch, Gewinde,
Schaftlänge, KBA-P), damit „ist noch etwas offen?" eine Zahl hat und keine
Meinung bleibt.

Wer eine Spalte ergänzt, zählt ihr Muster ZUERST und sieht sich Beispiele an.
Drei der neun fingen im ersten Versuch Rauschen (siehe bei den Mustern); ohne
das Nachzählen wären daraus drei Falschbefunde geworden.

So wurde sie gefunden: in `68764545.pdf` stehen 28 Massangaben zur Nacharbeit —
im Bestand steht **kein einziges** Nacharbeitsprofil. Das Dokument gilt nach
jeder anderen Prüfung als sauber: alle 48 Fahrzeugzeilen haben einen belegten
Hersteller, kein Widerspruch, keine unplausible Zahl. Es fehlt nur die Angabe,
wie weit das Radhaus zu bearbeiten ist.

WAS SIE NICHT TUT. Sie vergleicht keinen Fliesstext. Der erste Versuch zählte
alle Wörter und meldete 72 bis 87 Prozent „fehlend" — das waren die
Auflagentexte und das Amtsdeutsch, die gar nicht in diese Felder gehören. Eine
Deckungsprobe ohne Begriff davon, was ein Wert ist, misst nur Rauschen.

WARUM DIE NORMIERUNG DIE EIGENTLICHE ARBEIT IST. Die zweite Fassung verglich
Zeichenketten und meldete `66365506.pdf` mit „0 von 2 Reifengrössen". In der
Quelle steht `225/45R17`, im Bestand `225/45R17-90` — dieselbe Grösse mit
Tragfähigkeitsindex. Jeder Werttyp braucht seine eigene Normierung, sonst meldet
die Prüfung ihre eigene Nachlässigkeit als Datenverlust. Dreimal in dieser Reihe
war die Messung das Fehlerhafte, nicht die Daten (FALLSTRICKE 6.4, 6.2a).

Die Prüfung läuft nicht in `run.sh`: sie braucht die PDF, und die liegen nicht
auf jedem Rechner. Sie ist die Prüfung vor einer Auslieferung, nicht die vor
jedem Durchlauf.
"""
import os, re, sqlite3, subprocess, sys, glob, collections

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import hersteller                     # text_von() kann auch die verschobene Schrift

DB = os.environ.get("EB_DB", os.path.join(HERE, "eintragbar.db"))

# Ab wann gilt eine Angabenart als verloren.
SCHWELLE = 0.80


# ---------------------------------------------------------------- Werttypen
#
# Je Typ: wie er in der Quelle aussieht, wie er im Bestand steht, und wie beide
# auf eine vergleichbare Form gebracht werden. Die Normierung ist der Kern —
# siehe den Kopf dieser Datei.

def reifen_norm(s):
    """„225/45 R17 90Y" und „225/45R17-90" sind dieselbe Grösse."""
    m = re.match(r"(\d{3})/(\d{2})\s?([RZ]{1,2})(\d{2})", re.sub(r"\s", "", s or "").upper())
    return f"{m.group(1)}/{m.group(2)}{m.group(3)}{m.group(4)}" if m else None


def gen_norm(s):
    return re.sub(r"\s", "", s or "") or None


def komma(s):
    """“114,3” und “114.3” sind dieselbe Zahl."""
    return None if s is None else str(s).replace(",", ".").strip()


def lk_norm(s):
    """Lochkreis: „5x114,3", „5/114,3", „5 / 114.3" -> „5/114.3"."""
    m = re.search(r"\b([3-8])\s?[x/]\s?(1\d{2}(?:[.,]\d)?)\b", str(s or ""))
    if not m: return None
    z = komma(m.group(2)).rstrip("0").rstrip(".")
    return f"{m.group(1)}/{z}"


def felge_norm(s):
    """Felgenmass: „8,5Jx18H2", „8 1/2 J X 18 H2", „8½Jx18" -> „8.5Jx18".

    Der Hornzusatz (H2, EH2+) wird weggelassen: er steht mal da, mal nicht, und
    die Deckungsprobe fragt, ob das MASS ankommt, nicht die Schreibweise.
    """
    x = str(s or "").replace("½", ",5").replace("1/2", ",5")
    x = re.sub(r"\s", "", x).upper().replace(",", ".")
    m = re.search(r"(\d{1,2}(?:\.5)?)J[X](\d{2})", x)
    return f"{m.group(1)}Jx{m.group(2)}" if m else None


def gewinde_norm(s):
    m = re.search(r"M(\d{2})\s?[xX]\s?(\d(?:[.,]\d{1,2})?)", str(s or ""))
    return f"M{m.group(1)}x{komma(m.group(2))}" if m else None


RE_REIFEN = re.compile(r"\b\d{3}/\d{2}\s?[RZ]{1,2}\d{2}\b")
RE_GEN    = re.compile(r"\be\d{1,2}\*[\w/]+\*\d+\*")
RE_XY     = re.compile(r"\b[xy]\s?=\s?(\d{2,4})\b")
RE_NM     = re.compile(r"\b(\d{2,3})\s?Nm\b")

# --- die zweite Reihe: Werttypen, die bis jetzt NIE geprüft wurden.
#
# Jedes dieser Muster wurde vor dem Einbau gezählt und an Beispielen angesehen —
# drei von ihnen fingen beim ersten Versuch Rauschen und mussten enger werden:
#
#   Tragfähigkeit  „205/45R18 225/40R18" ist eine Mischbereifung, und das
#                  Muster nahm die 225 der ZWEITEN Grösse als Tragfähigkeit der
#                  ersten. Darum (?![\d/]) und die Spanne 60–130. Die
#                  verworfenen Treffer sind Auflagencodes (12A, 51G), die in
#                  derselben Spalte stehen, wo keine Tragfähigkeit angegeben
#                  ist.
#   Leistung       „74 - 104" ist nur in einer FAHRZEUGZEILE eine Leistung.
#                  Darum nur Zeilen mit einer Reifengrösse, und 20–600 kW.
#   Lochkreis      „(75/443/EWG" ist eine Richtlinie, kein Lochkreis. Darum
#                  3–8 Löcher und 1xx mm.
#
# Zeilenweise, nicht über den ganzen Text: `\s+` springt sonst über den
# Zeilenumbruch und nimmt die Zahl der nächsten Zeile (FALLSTRICKE 6.4a).
RE_LI   = re.compile(r"\b\d{3}/\d{2}\s?[RZ]{1,2}\d{2}\s+(\d{2,3})(?![\d/])")
RE_KW   = re.compile(r"\b(\d{2,3})\s?-\s?(\d{2,3})\b")
RE_ET   = re.compile(r"(?:ET|Einpre(?:ß|ss)tiefe(?:\s*\(mm\))?)\s*:?\s*(-?\d{1,3})\b")
RE_LK   = re.compile(r"\b[3-8]\s?[x/]\s?1\d{2}(?:[.,]\d)?\b")
RE_FELG = re.compile(r"\b\d{1,2}\s?(?:1/2|½|,5)?\s?J\s?[xX]\s?\d{2}\b")
RE_LOCH = re.compile(r"Ø\s?(\d{2,3}[.,]\d)")
RE_GEW  = re.compile(r"\bM\d{2}\s?[xX]\s?\d(?:[.,]\d{1,2})?\b")
RE_SCHA = re.compile(r"Schaftl\.?\s*:?\s*(\d{2})\s?mm")
RE_KBA  = re.compile(r"KBA-P\s?(\d{5}-\d{2})")


def aus_quelle(t):
    li, kw = set(), set()
    for ln in t.split("\n"):
        hat_reifen = bool(RE_REIFEN.search(ln))
        for m in RE_LI.finditer(ln):
            v = int(m.group(1))
            if 60 <= v <= 130: li.add(v)
        if hat_reifen:
            for m in RE_KW.finditer(ln):
                a, b = int(m.group(1)), int(m.group(2))
                if 20 <= a < b <= 600: kw.add((a, b))
    return {
        "Reifengröße":   {reifen_norm(x) for x in RE_REIFEN.findall(t)} - {None},
        "Genehmigung":   {gen_norm(x) for x in RE_GEN.findall(t)} - {None},
        "Nacharbeitsmaß": {int(x) for x in RE_XY.findall(t)},
        "Anzugsmoment":  {int(x) for x in RE_NM.findall(t)},
        "Tragfähigkeit": li,
        "Leistung":      kw,
        # Mit Spanne, nicht ohne: `5ET 225/40R18 92` lieferte sonst eine
        # Einpresstiefe von 225 mm — `5ET` ist das Ende eines Auflagencodes
        # und 225 die Reifenbreite. Eine Einpresstiefe ausserhalb -20…80 gibt
        # es nicht, und genau das trennt den Wert vom Zufallstreffer.
        "Einpresstiefe": {int(x) for x in RE_ET.findall(t) if -20 <= int(x) <= 80},
        "Lochkreis":     {lk_norm(x) for x in RE_LK.findall(t)} - {None},
        "Felgenmaß":     {felge_norm(x) for x in RE_FELG.findall(t)} - {None},
        "Mittenloch":    {komma(x) for x in RE_LOCH.findall(t)} - {None},
        "Gewinde":       {gewinde_norm(x) for x in RE_GEW.findall(t)} - {None},
        "Schaftlänge":   {int(x) for x in RE_SCHA.findall(t)},
        "KBA-P":         set(RE_KBA.findall(t)),
    }


def aus_bestand(con, doc_id):
    reifen, gen, mm, nm = set(), set(), set(), set()
    li, kw = set(), set()
    for r in con.execute("SELECT tire_size, type_approvals, load_index, "
                         "power_kw_min, power_kw_max FROM vehicle_row "
                         "WHERE document_id = ?", (doc_id,)):
        if r[0]: reifen.add(reifen_norm(r[0]))
        for x in RE_GEN.findall(r[1] or ""): gen.add(gen_norm(x))
        if r[2] is not None: li.add(int(r[2]))
        if r[3] is not None and r[4] is not None: kw.add((int(r[3]), int(r[4])))
    for r in con.execute("SELECT from_mm, to_mm, widen_by_mm FROM rework_profile "
                         "WHERE document_id = ?", (doc_id,)):
        mm |= {v for v in r if v is not None}
    for r in con.execute("SELECT torque_nm FROM document_torque WHERE document_id = ?",
                         (doc_id,)):
        if r[0] is not None: nm.add(r[0])

    d = con.execute("SELECT torque_nm, offset_et, bolt_pattern, rim_size, "
                    "fastener_text, kba_p_registration FROM document WHERE id = ?",
                    (doc_id,)).fetchone() or (None,) * 6
    if d[0] is not None: nm.add(d[0])
    et   = {int(d[1])} if d[1] is not None else set()
    lk   = {lk_norm(d[2])} - {None}
    felg = {felge_norm(d[3])} - {None}
    gew  = {gewinde_norm(d[4])} - {None}
    scha = {int(x) for x in RE_SCHA.findall(d[4] or "")}
    kba  = set(RE_KBA.findall("KBA-P " + (d[5] or ""))) | (
           {d[5].strip()} if d[5] and re.fullmatch(r"\d{5}-\d{2}", d[5].strip()) else set())

    # Einpresstiefe und Lochkreis stehen seit `raddaten.py` JE AUSFÜHRUNG in
    # `wheel_variant` — vorher gab es dafür nur das eine Feld im Dokument.
    # Wer hier weiter allein auf `document` sieht, meldet als fehlend, was
    # längst gespeichert ist: eine Prüfung, die am alten Ort sucht, erfindet
    # Lücken. Darum beide Orte, vereinigt.
    loch = set()
    for r in con.execute("SELECT centre_bore_mm, centring_ring, offset_et, "
                         "bolt_pattern FROM wheel_variant WHERE document_id = ?",
                         (doc_id,)):
        if r[0] is not None: loch.add(komma(f"{float(r[0]):.1f}"))
        for x in RE_LOCH.findall(r[1] or ""): loch.add(komma(x))
        if r[2] is not None: et.add(int(r[2]))
        if r[3]: lk |= {lk_norm(r[3])} - {None}

    return {"Reifengröße": reifen - {None}, "Genehmigung": gen - {None},
            "Nacharbeitsmaß": mm, "Anzugsmoment": nm,
            "Tragfähigkeit": li, "Leistung": kw, "Einpresstiefe": et,
            "Lochkreis": lk, "Felgenmaß": felg, "Mittenloch": loch,
            "Gewinde": gew, "Schaftlänge": scha, "KBA-P": kba}


def pdftotext_vorhanden():
    """Ohne pdftotext meldet jede Datei „keine Textschicht" — 426 Fehlbefunde.

    Das ist derselbe Fehler wie in FALLSTRICKE 6.5a: ein fehlendes Werkzeug und
    eine leere Seite sehen gleich aus. Deshalb wird einmal vorher gefragt und
    laut abgebrochen, statt 426 Zeilen Unsinn auszugeben.
    """
    try:
        subprocess.run(["pdftotext", "-v"], capture_output=True, timeout=20)
        return True
    except (OSError, subprocess.SubprocessError):
        return False


def verbinden():
    """Verbindung zur Datenbank — oder ein Abbruch, der sagt, was fehlt.

    `sqlite3.connect` legt eine fehlende Datei stillschweigend NEU an. Die
    Prüfung lief dann gegen eine leere Datenbank und hielte jede Angabe der
    Quelle für verloren: 414 Fehlbefunde, die aussehen wie ein Totalschaden.
    Das Archiv enthält die .db absichtlich nicht — sie wird hier also oft
    fehlen.
    """
    if not os.path.isfile(DB):
        sys.exit(f"ABBRUCH: keine Datenbank unter {DB}\n"
                 "  Gegen eine leere Datenbank gälte jede Angabe als verloren.\n"
                 "  Entweder eintragbar.db neben dieses Skript legen, oder:\n"
                 '    Windows:  $env:EB_DB = "C:\\Pfad\\zu\\eintragbar.db"\n'
                 "    Linux:    export EB_DB=/pfad/zu/eintragbar.db")
    con = sqlite3.connect(DB)
    try:
        con.execute("SELECT id FROM document LIMIT 1").fetchone()
    except sqlite3.DatabaseError as e:
        sys.exit(f"ABBRUCH: {DB} ist keine Eintragbar-Datenbank ({e}).")
    return con


def finde_pdfs(pfade):
    """Alle PDF unter den angegebenen Pfaden, auch in Unterordnern.

    Die Gutachten liegen beim Hersteller nach Archiven getrennt
    (006_oxigin, 009_01_aez, …). Ein flaches `*.pdf` findet dort nichts und
    meldet „0 Dokumente geprüft" — was wie ein sauberer Bestand aussieht.
    """
    gefunden = {}
    for pfad in pfade:
        if os.path.isfile(pfad) and pfad.lower().endswith(".pdf"):
            gefunden[os.path.basename(pfad)] = pfad
            continue
        for p in glob.glob(os.path.join(pfad, "**", "*.pdf"), recursive=True):
            gefunden[os.path.basename(p)] = p
    return gefunden


def main():
    if len(sys.argv) < 2:
        sys.exit("Aufruf: qa_deckung.py <verzeichnis> [weitere verzeichnisse]\n"
                 "        Unterordner werden mitgesucht.")
    if not pdftotext_vorhanden():
        sys.exit("ABBRUCH: `pdftotext` ist nicht aufrufbar.\n"
                 "  Ohne das Werkzeug meldet diese Pruefung jede Datei als\n"
                 "  'ohne Textschicht' - das waere ein Fehlbefund, kein Ergebnis.\n"
                 "  Windows: poppler herunterladen und den Ordner bin\\ in PATH\n"
                 "           aufnehmen (z. B. über die Systemumgebungsvariablen).\n"
                 "  Linux:   apt install poppler-utils\n"
                 "  macOS:   brew install poppler")

    con = verbinden()
    im_bestand = {r[0]: r[1] for r in con.execute(
        "SELECT source_file, id FROM document WHERE status = 'ok'")}
    pdfs = finde_pdfs(sys.argv[1:])
    if not pdfs:
        sys.exit(f"ABBRUCH: unter {', '.join(sys.argv[1:])} liegt keine einzige PDF.")

    geprueft, auffaellig = 0, []
    ohne_text, unlesbar = [], []
    verlust = collections.Counter()
    for datei, doc_id in sorted(im_bestand.items()):
        if datei not in pdfs: continue
        try:
            t, _ = hersteller.text_von(pdfs[datei])
        except hersteller.LeseFehler as e:
            unlesbar.append(str(e)); continue
        if not t.strip():
            ohne_text.append(datei); continue
        geprueft += 1
        q, h = aus_quelle(t), aus_bestand(con, doc_id)
        luecken = []
        for art in q:
            if not q[art]: continue
            gefunden = len(q[art] & h[art])
            if gefunden / len(q[art]) < SCHWELLE:
                luecken.append(f"{art} {gefunden}/{len(q[art])}")
                verlust[art] += len(q[art]) - gefunden
        if luecken:
            offen = con.execute("SELECT COUNT(*) FROM vehicle_row WHERE document_id = ? "
                                "AND make_confidence <> 'certain'", (doc_id,)).fetchone()[0]
            auffaellig.append((datei, "; ".join(luecken), offen))

    # Drei Gruende, warum ein Dokument nicht geprueft wurde, getrennt gezaehlt.
    # Zusammengezaehlt hiessen sie „fehlende PDF" und eine kaputte Mappe saehe
    # aus wie eine unvollstaendige.
    ohne_pdf = len(im_bestand) - geprueft - len(ohne_text) - len(unlesbar)
    print(f"{geprueft} Dokumente geprüft, {ohne_pdf} ohne PDF im Verzeichnis")
    print(f"{len(pdfs) - geprueft} PDF gehören zu keinem Dokument im Bestand")
    if ohne_text:
        print(f"\n  {len(ohne_text)} PDF ohne Textschicht — nicht prüfbar:")
        for d in ohne_text[:12]: print(f"    {d}")
    if unlesbar:
        print(f"\n  {len(unlesbar)} PDF NICHT LESBAR — das ist ein Fehler, "
              "kein Befund:")
        for e in unlesbar[:12]: print(f"    {e}")
    print()
    if auffaellig:
        print(f"{'Datei':38} {'Lücke':40} offene Zeilen")
        for datei, l, offen in sorted(auffaellig, key=lambda x: -x[2]):
            print(f"  {datei:36} {l:40} {offen}")
        print()
        for art, n in verlust.most_common():
            print(f"  {n:5} fehlende Angaben vom Typ {art}")
        # Der stille Fall: Dokumente, die nach jeder anderen Pruefung sauber sind.
        still = [a for a in auffaellig if a[2] == 0]
        if still:
            print(f"\n  {len(still)} davon haben KEINE offene Zeile — sie gelten nach")
            print("  allen anderen Prüfungen als in Ordnung:")
            for datei, l, _ in still[:12]:
                print(f"    {datei:36} {l}")
    else:
        print("  keine Lücke über der Schwelle")

    # Das Ergebnis als Datei: es ist die Prüfliste für den neuen Extraktor.
    # Eine Bildschirmausgabe, die niemand aufhebt, ist keine Messung.
    ziel = os.path.join(HERE, "deckung.tsv")
    with open(ziel, "w", encoding="utf-8") as fh:
        fh.write("# Angaben der Quelle, die im Bestand nicht ankommen.\n")
        fh.write("# Erzeugt von qa_deckung.py. Spalten: Datei · Art · gefunden ·\n")
        fh.write("# erwartet · offene Zeilen des Dokuments.\n")
        for datei, l, offen in sorted(auffaellig, key=lambda x: -x[2]):
            for teil in l.split("; "):
                art, _, quote = teil.rpartition(" ")
                g, _, e = quote.partition("/")
                fh.write(f"{datei}\t{art}\t{g}\t{e}\t{offen}\n")
    print(f"\n  Prüfliste nach {ziel}")
    con.close()
    return 1 if auffaellig else 0


if __name__ == "__main__":
    sys.exit(main())
