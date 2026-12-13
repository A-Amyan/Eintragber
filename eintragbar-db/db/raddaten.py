#!/usr/bin/env python3
"""Liest die Raddaten aus der Textschicht — Kopfblock und Ausführungstabelle.

    python3 raddaten.py lesen   <verzeichnis>   PDF -> raddaten.tsv
    python3 raddaten.py pruefen <verzeichnis>   Fund gegen den Bestand
    python3 raddaten.py setzen                  TSV -> Datenbank

WARUM. Die erweiterte Deckungsprobe (`qa_deckung.py`, 13 Werttypen) nennt über
414 Dokumente:

    KBA-P          233 von 233 fehlen   in 233 Dateien
    Mittenloch     114 von 201          in 107 Dateien
    Einpresstiefe   84 von 117          in  47 Dateien
    Felgenmaß       14 von  18          in  11 Dateien
    Lochkreis        2 von   2          in   2 Dateien

Alle fünf stehen in DERSELBEN Stelle des Gutachtens — im Kopf „Raddaten:" und
in der Tabelle „Technische Daten" darunter. Ein Leser, fünf Spalten.

DER FUND, DER DIESEN LESER AUSGELÖST HAT. `document.kba_p_registration` trägt
in 230 von 414 Dokumenten `00126-` statt `00126-00`: die letzten zwei Ziffern
fehlen. `load.py` reicht nur durch, was in der Auswertung steht — abgeschnitten
hat es das Modell, und nichts hat es bemerkt, weil die Spalte ja „gefüllt" war.
Das ist die Registriernummer der Benennungsstelle beim Kraftfahrt-Bundesamt und
steht als amtlicher Beleg auf dem Werkstattblatt.

DIE ZWEI FORMEN

1) Kopfblock, zwei Beschriftungspaare je Zeile:

    Raddaten:
    Radgröße nach Norm      : 8 J X 19 H2        Einpreßtiefe (mm) : 30
    Lochkreis (mm)/Lochzahl : 112/5              Zentrierart       : Mittenzentrierung

2) Ausführungstabelle, deren SPALTENSATZ sich unterscheidet. In den
   Anlagen-Gutachten:

    Ausführung    Kennzeichnung Rad   Kennzeichnung Zentrierring  Mittenloch  Werkstoff  Radlast  Abrollumf.  gültig ab
    511230571     CA19 8019 ET30 H7   FZ 60 Ø57,1                 57,1        Kunststoff 800      2350        10/20

   In den Blättern „Technische Daten" (je Archiv eines) kommen zwei Spalten
   hinzu, Lochkreis und Einpresstiefe:

    OBIS6FL35K541 AKS 6               Ø 54.1/Ø 60.1    100/5      54,1        35         715      2105        09/25

WIE DIE SPALTEN GEFUNDEN WERDEN — und warum nicht anders. Erster Versuch:
Spaltengrenzen aus den Stellen, an denen JEDE Zeile der Tabelle ein Leerzeichen
hat. Das trifft bei zwölf Datenzeilen genau, bei zweien klebt die letzte Spalte
an der vorletzten (`2105 09/25`). Zweiter Versuch: die Kopfzeilen mitzählen —
schlechter, denn „Zentrierring-werkstoff" ist breiter als `Kunststoff` und
überlappt die Nachbarspalte, am Ende blieben vier Spalten statt neun.

Darum wird die Lage nur zum ZERLEGEN benutzt und die BEDEUTUNG aus der Form des
Wertes gelesen: `112/5` ist ein Lochkreis, `57,1` ein Mittenloch, `09/25` ein
Datum, `2350` ein Abrollumfang. So ist es gleichgültig, welche Spalten eine
Tabelle führt und in welcher Reihenfolge — was nicht erkannt wird, bleibt als
Rohtext stehen und wird gemeldet, statt still zu verschwinden.
"""
import argparse, collections, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import hersteller, common

DB  = common.db_pfad()
TSV = os.path.join(HERE, "raddaten.tsv")

RE_KBA   = re.compile(r"KBA-P\s?(\d{5}-\d{2})")
RE_PAAR  = re.compile(r"([A-ZÄÖÜ][\w .,()/äöüß-]{3,30}?)\s*:\s{1,}([^:]{1,40}?)(?=\s{2,}[A-ZÄÖÜ][\w .,()/äöüß-]{3,30}\s*:|\s*$)")
RE_TAB   = re.compile(r"^\s*Ausführung\b")
# Der Ausführungscode ist NICHT immer lang: in der Lambsheimer Form heisst er
# `H7`. Mit {4,24} blieb deren ganze Tabelle ungelesen.
RE_CODE  = re.compile(r"^\s*([A-Z0-9][\w.\-/]{1,24})\s\s")

# Welcher Wert ist das? Der Reihe nach geprüft; die erste Form gewinnt.
FORMEN = (
    ("gueltig_ab",      re.compile(r"^\d{2}/\d{2}$"), None),
    # „5/112/57,1" fasst Lochzahl, Lochkreis und Mittenloch in EINER Zelle
    # zusammen (Lambsheimer Form). Erst prüfen, sonst schluckt `lochkreis`
    # den Anfang und der Rest geht verloren.
    ("lochdrei",        re.compile(r"^\d/\d{2,3}([.,]\d)?/\d{2,3}[.,]\d$"), None),
    ("lochkreis",       re.compile(r"^\d{2,3}([.,]\d)?/\d$"), None),
    ("mittenloch_mm",   re.compile(r"^\d{2,3}[.,]\d$"), None),
    # Die Stellenzahl allein entscheidet NICHT. `1010` hat vier Stellen und ist
    # eine Radlast (1010 kg, schweres SUV-Rad), kein Abrollumfang von einem
    # Meter. Darum zu jeder Form auch ihre Spanne — und die Spanne ist das
    # Entscheidende, nicht das Muster.
    ("abrollumfang_mm", re.compile(r"^\d{4}$"), lambda v: 1500 <= int(v) <= 2800),
    ("radlast_kg",      re.compile(r"^\d{3,4}$"), lambda v: 400 <= int(v) <= 1300),
    ("et_mm",           re.compile(r"^-?\d{1,2}$"), lambda v: -20 <= int(v) <= 80),
    ("werkstoff",       re.compile(r"^[A-Za-zÄÖÜäöüß]{4,20}$"), None),
)


def spalten(zeilen, mindest=None):
    """Spaltenspannen aus den Stellen, an denen JEDE Zeile Leerzeichen hat.

    Der Mindestabstand hängt davon ab, wie viele Zeilen es gibt. Bei vielen
    Zeilen genügen zwei Leerzeichen: dass sie bei ALLEN an derselben Stelle
    stehen, ist Beleg genug. Bei einer einzigen Zeile ist er es nicht — dort
    sieht `CARMANI  CA 16  7517` wie drei Spalten aus, und der Leser machte aus
    der Radkennzeichnung `7517` einen Abrollumfang von siebeneinhalb Metern.
    Darum bei wenigen Zeilen vier.
    """
    if mindest is None:
        mindest = 2 if len(zeilen) >= 4 else 4
    breite = max(len(z) for z in zeilen)
    z = [x.ljust(breite) for x in zeilen]
    frei = [all(r[i] == " " for r in z) for i in range(breite)]
    spann, i = [], 0
    while i < breite:
        if not frei[i]:
            j = i
            while j < breite and not all(frei[k] for k in range(j, min(j + mindest, breite))):
                j += 1
            spann.append((i, j)); i = j
        else:
            i += 1
    return spann


def zelle_deuten(text):
    """Einen Zellinhalt in (Feld, Wert)-Paare zerlegen — nach der FORM."""
    out = []
    for stueck in text.split():
        for feld, rx, pruef in FORMEN:
            if rx.match(stueck) and (pruef is None or pruef(stueck)):
                out.append((feld, stueck)); break
        else:
            out.append(("rest", stueck))
    return out


def ist_datenzeile(z):
    """Eine Datenzeile beginnt mit einem Ausführungscode und trägt Zahlen.

    NICHT „alles, was mit einem Grosswort beginnt": die Kopfzeilen der Tabelle
    fangen mit `Kennzeichnung` an und wurden so als Daten gelesen — `umf.` und
    `(kg)` landeten als Messwerte in der Ausgabe. Und umgekehrt brach die
    Tabelle beim ersten kleingeschriebenen Kopfwort (`kreis`, `loch`) ab, womit
    die Blätter „Technische Daten" GAR NICHT gelesen wurden. Darum wird die
    Zeile an ihrem Inhalt erkannt, nicht an ihrer Reihenfolge.
    """
    if not RE_CODE.match(z): return False
    if re.match(r"\s*(Kennzeichnung|Zentrierring|Ausführung|Loch|Mitten|zul\.)\b", z):
        return False
    # Eine FAHRZEUGzeile ist keine Ausführungszeile. `225/40R18  11A; 24J; 51G`
    # erfüllt sonst alles: ein Code vorn, genug Ziffern, eine Dreiergruppe.
    # Aufgefallen beim Nachzählen — mein Zähler hielt 13 Fahrzeugzeilen für
    # übersehene Ausführungen und den Leser für lückenhaft.
    if re.search(r"\d{3}/\d{2}\s?[RZ]{1,2}\d{2}", z): return False
    # Und auch die BEFESTIGUNGStabelle ist keine Ausführungstabelle. Sie steht
    # unmittelbar darunter und sieht gleich aus:
    #     S01   Schraube M14x1,5   Kegel 60°   ...   28   120
    # Gelesen wurden daraus eine Einpresstiefe von 28 mm (es ist die
    # Schaftlänge) und eine Radlast von 120 kg (es ist das Anzugsmoment in Nm).
    # Ein Rad hat eine Zentrierung (Ø oder „ohne") oder einen Abrollumfang;
    # eine Schraube hat beides nicht.
    hat_rad = ("Ø" in z or re.search(r"\bohne\b", z, re.I)
               or any(1500 <= int(x) <= 2800 for x in re.findall(r"\b\d{4}\b", z)))
    return len(re.findall(r"\d", z)) >= 6 and hat_rad


def tabelle_lesen(zl, i):
    """Ab der Kopfzeile „Ausführung" die Datenzeilen holen.

    Erst wird die erste Datenzeile gesucht (die Kopfzeilen dazwischen werden
    übersprungen, wie viele es auch sind), dann werden die folgenden gesammelt,
    bis eine Zeile keine Datenzeile mehr ist.
    """
    j = i + 1
    while j < len(zl) and j < i + 10 and not ist_datenzeile(zl[j]):
        if RE_TAB.match(zl[j]): return [], j, {}
        j += 1
    # Ein Abschnitt, an dem die Tabelle wirklich zu Ende ist — alles andere
    # dazwischen (Seitenkopf, Fusszeile, der senkrechte Vermerk „§22 100327*00")
    # ist ein SEITENUMBRUCH, kein Tabellenende. In 66365100.pdf steht genau
    # eine Kopfzeile „Ausführung" und die Tabelle läuft über drei Seiten: wer
    # beim ersten Fremdtext abbricht, liest 24 von 79 Zeilen und merkt nichts.
    ENDE = re.compile(r"\s*(Im\s+Fahrzeug|Der\s+Fahrzeughalter|Verwendungsbereich|"
                      r"Raddaten|Technische\s+Daten|[IVX]+\.\s|Auflagen|"
                      r"Anzugsmoment|Verkaufsbezeichnung)", re.I)
    daten, fortsetzung, luecke = [], {}, 0
    while j < len(zl):
        if not zl[j].strip(): j += 1; continue
        if ist_datenzeile(zl[j]):
            daten.append(zl[j]); j += 1; luecke = 0; continue
        if daten and not ENDE.match(zl[j]) and luecke < 15 \
           and not RE_TAB.match(zl[j]):
            luecke += 1; j += 1; continue
        # Die Radkennzeichnung bricht um: unter `CARMANI CA 16 7517` steht
        # `LK112`. Eine kurze, eingerückte Zeile ohne Code gehört zur
        # vorhergehenden Datenzeile und wird dort angehängt, statt still zu
        # verschwinden.
        z = zl[j]
        if daten and len(z.strip()) <= 24 and not re.search(r"[.;]\s*$", z) \
           and len(z) - len(z.lstrip()) >= 8:
            fortsetzung.setdefault(len(daten) - 1, []).append(z.strip())
            j += 1; continue
        break
    return daten, j, fortsetzung


def aus_text(t, datei=""):
    zl = t.split("\n")
    kopf, varianten = {}, []
    kbas = set(RE_KBA.findall(t))

    # --- Kopfblock: Beschriftung : Wert, zweimal je Zeile
    for ln in zl:
        if ":" not in ln: continue
        for m in RE_PAAR.finditer(ln):
            k = " ".join(m.group(1).split())
            v = " ".join(m.group(2).split())
            if k.startswith(("Radgröße", "Radgroesse")):      kopf["felgenmass"] = v
            elif k.startswith(("Einpreßtiefe", "Einpresstiefe")): kopf["et_mm"] = v
            elif k.startswith("Lochkreis"):                    kopf["lochkreis"] = v
            elif k.startswith("Zentrierart"):                  kopf["zentrierart"] = v

    # --- Ausführungstabellen
    i = 0
    while i < len(zl):
        if not RE_TAB.match(zl[i]): i += 1; continue
        daten, weiter, fortsetzung = tabelle_lesen(zl, i)
        i = weiter
        if not daten: continue
        sp = spalten(daten)
        for nr, z in enumerate(daten):
            zellen = [z[a:b].strip() for a, b in sp]
            satz = {"datei": datei, "ausfuehrung": zellen[0] if zellen else "",
                    "kennz_rad": "", "zentrierring": "", "rest": ""}
            rest = []
            # Die zweite Spalte ist in BEIDEN Tabellenformen die „Kennzeichnung
            # Rad" — und sie wird NICHT nach Form gedeutet. `CA19 8019 ET30 H7`
            # ist eine Radkennzeichnung; nach Form gelesen wurde daraus ein
            # Abrollumfang von 8019 mm (8 J x 19 Zoll, nicht acht Meter). Was
            # seinen Platz hat, wird an seinem Platz gelesen; nur was wandern
            # kann, wird an seiner Form erkannt.
            uebrig = list(zellen[1:])
            if uebrig and "Ø" not in uebrig[0] and uebrig[0].lower() != "ohne":
                satz["kennz_rad"] = uebrig.pop(0)
            for c in uebrig:
                if not c: continue
                if "Ø" in c or c.lower() == "ohne":
                    # „Ø71.6 Ø56.1" ist EINE Kennzeichnung (aussen/innen) und
                    # steht in manchen Blättern so weit auseinander, dass die
                    # Spaltenerkennung zwei Zellen daraus macht. Zusammenfügen,
                    # statt die zweite Hälfte in `rest` abzulegen.
                    satz["zentrierring"] = (satz["zentrierring"] + " " + c).strip()
                    continue
                for f, v in zelle_deuten(c):
                    if f == "lochdrei":
                        # „5/112/57,1" = Lochzahl / Lochkreis / Mittenloch
                        zahl_, kreis, loch = v.split("/")
                        satz.setdefault("lochkreis", f"{kreis}/{zahl_}")
                        satz.setdefault("mittenloch_mm", loch)
                    elif f == "rest": rest.append(v)
                    elif f not in satz: satz[f] = v
            for extra in fortsetzung.get(nr, []):
                satz["kennz_rad"] = (satz["kennz_rad"] + " " + extra).strip()
            satz["rest"] = " ".join(rest)
            varianten.append(satz)
    return kopf, varianten, kbas


def text(pfad):
    try:
        t, _ = hersteller.text_von(pfad)
        return t
    except hersteller.LeseFehler as e:
        sys.exit(f"ABBRUCH: {e}")


SPALTEN = ["datei", "ausfuehrung", "kennz_rad", "zentrierring", "lochkreis",
           "mittenloch_mm", "et_mm", "radlast_kg", "abrollumfang_mm",
           "werkstoff", "gueltig_ab", "kba_p", "kopf_felgenmass",
           "kopf_lochkreis", "kopf_et", "zentrierart", "rest"]


def lesen(verzeichnis):
    import qa_deckung
    pdfs = qa_deckung.finde_pdfs([verzeichnis])
    if not pdfs:
        sys.exit(f"ABBRUCH: unter {verzeichnis} liegt keine einzige PDF.")
    zeilen, ohne, mit_rest = [], 0, 0
    kba_dateien = 0
    for datei, pfad in sorted(pdfs.items()):
        t = text(pfad)
        kopf, varianten, kbas = aus_text(t, datei)
        if kbas: kba_dateien += 1
        if not varianten and not kopf and not kbas:
            ohne += 1; continue
        if not varianten:                       # nur Kopfdaten / nur KBA-P
            varianten = [{"datei": datei, "ausfuehrung": "", "kennz_rad": "",
                          "zentrierring": "", "rest": ""}]
        for v in varianten:
            v["kba_p"] = ";".join(sorted(kbas))
            v["kopf_felgenmass"] = kopf.get("felgenmass", "")
            v["kopf_lochkreis"]  = kopf.get("lochkreis", "")
            v["kopf_et"]         = kopf.get("et_mm", "")
            v["zentrierart"]     = kopf.get("zentrierart", "")
            if v.get("rest"): mit_rest += 1
            zeilen.append(v)

    with open(TSV, "w", encoding="utf-8") as fh:
        fh.write("# Raddaten, stur aus der Textschicht gelesen.\n")
        fh.write("# ERZEUGT von raddaten.py lesen — von Hand nichts ändern.\n")
        fh.write("# Eine Zeile je Radausführung. Die kopf_*-Spalten gelten für\n")
        fh.write("# das ganze Dokument, die übrigen für die eine Ausführung.\n")
        fh.write("# rest: Zellinhalte, deren Form der Leser NICHT erkannt hat —\n")
        fh.write("#   sie werden mitgeschrieben statt weggeworfen.\n")
        fh.write("\t".join(SPALTEN) + "\n")
        for v in zeilen:
            fh.write("\t".join(str(v.get(s, "")) for s in SPALTEN) + "\n")

    dateien = {v["datei"] for v in zeilen}
    print(f"{len(pdfs) - ohne} PDF mit Raddaten, {ohne} ohne")
    print(f"{len(zeilen)} Ausführungszeilen aus {len(dateien)} Dateien -> {TSV}")
    print(f"  {kba_dateien} Dateien nennen eine KBA-P-Nummer")
    for f in ("lochkreis", "mittenloch_mm", "et_mm", "radlast_kg",
              "abrollumfang_mm", "gueltig_ab", "werkstoff"):
        n = sum(1 for v in zeilen if v.get(f))
        print(f"  {n:6}  {f}")
    if mit_rest:
        print(f"\n  {mit_rest} Zeilen mit nicht erkanntem Zellinhalt (Spalte rest).")
        proben = [v["rest"] for v in zeilen if v.get("rest")][:5]
        for p in proben: print(f"      {p[:70]}")
    return 0


def pruefen(verzeichnis):
    import qa_deckung, sqlite3
    pdfs = qa_deckung.finde_pdfs([verzeichnis])
    if not pdfs:
        sys.exit(f"ABBRUCH: unter {verzeichnis} liegt keine einzige PDF.")
    con = qa_deckung.verbinden()
    ids = {r[0]: r[1] for r in con.execute(
        "SELECT source_file, id FROM document WHERE status = 'ok'")}

    kba_falsch, kba_fehlt, et_gewinn, ml_gewinn = [], [], [], []
    for datei, pfad in sorted(pdfs.items()):
        if datei not in ids: continue
        t = text(pfad)
        kopf, varianten, kbas = aus_text(t, datei)
        d = con.execute("SELECT kba_p_registration, offset_et FROM document "
                        "WHERE id = ?", (ids[datei],)).fetchone()
        if kbas:
            q = sorted(kbas)[0]
            if not d[0]:              kba_fehlt.append((datei, q))
            elif d[0].strip() != q:   kba_falsch.append((datei, q, d[0]))
        q_et = {v["et_mm"] for v in varianten if v.get("et_mm")}
        kopf_et = et_zahl(kopf.get("et_mm"))
        if kopf_et is not None: q_et.add(str(int(kopf_et)) if kopf_et == int(kopf_et)
                                         else str(kopf_et))
        b_et = {str(d[1])} if d[1] is not None else set()
        if len(q_et) > len(b_et): et_gewinn.append((len(q_et) - len(b_et), datei, sorted(q_et), sorted(b_et)))
        q_ml = {v["mittenloch_mm"].replace(",", ".") for v in varianten if v.get("mittenloch_mm")}
        b_ml = {f"{r[0]:.1f}" for r in con.execute(
            "SELECT centre_bore_mm FROM wheel_variant WHERE document_id = ? "
            "AND centre_bore_mm IS NOT NULL", (ids[datei],))}
        if q_ml - b_ml: ml_gewinn.append((len(q_ml - b_ml), datei, sorted(q_ml - b_ml)))

    print(f"KBA-P:  {len(kba_falsch)} Dokumente mit ABWEICHENDEM Wert, "
          f"{len(kba_fehlt)} ohne")
    for datei, q, b in kba_falsch[:8]:
        print(f"    {datei:34} Quelle {q!r}  Bestand {b!r}")
    print(f"\nEinpresstiefe: {len(et_gewinn)} Dokumente führen mehr Werte als "
          "der Bestand halten kann")
    for n, datei, q, b in sorted(et_gewinn, reverse=True)[:8]:
        print(f"    {datei:34} Quelle {q[:6]}  Bestand {b}")
    print(f"\nMittenloch: {len(ml_gewinn)} Dokumente mit Werten, die im Bestand "
          "fehlen")
    for n, datei, q in sorted(ml_gewinn, reverse=True)[:8]:
        print(f"    {datei:34} fehlt {q[:6]}")
    con.close()
    return 0


def tsv_lesen():
    if not os.path.isfile(TSV):
        sys.exit(f"ABBRUCH: {TSV} fehlt.\n"
                 "  Erst `raddaten.py lesen <verzeichnis>` laufen lassen.")
    with open(TSV, encoding="utf-8") as fh:
        zeilen = [l.rstrip("\n") for l in fh
                  if not l.startswith("#") and l.strip()]
    kopf = zeilen[0].split("\t")
    return [dict(zip(kopf, z.split("\t"))) for z in zeilen[1:]]


def et_zahl(s):
    r"""Einpresstiefe aus einem Kopfwert — oder None, wenn sie keine sein kann.

    Vorher stand hier `re.sub(r"\D", "", s)`: alle Ziffern aneinander. Aus
    „52,5" wurde damit 525, und eine Einpresstiefe von einem halben Meter ging
    glatt durch, weil nichts sie auf Plausibilität ansah. Blindes Entfernen
    von Nichtziffern ist keine Umwandlung, sondern ein Zusammenkleben.
    """
    m = re.search(r"-?\d{1,3}(?:[.,]\d)?", str(s or ""))
    if not m: return None
    v = float(m.group(0).replace(",", "."))
    return v if -20 <= v <= 80 else None


def zahl(s):
    s = (s or "").replace(",", ".").strip()
    try: return float(s)
    except ValueError: return None


def setzen():
    daten = tsv_lesen()
    import qa_deckung
    con = qa_deckung.verbinden()
    # `wheel_variant` kennt Lochkreis und Einpresstiefe gar nicht — die Tabelle
    # „Technische Daten" führt beide JE AUSFÜHRUNG, die Datenbank hatte dafür
    # nur das eine Feld `document.offset_et`. In 67884100.pdf stehen sechs
    # Einpresstiefen und im Bestand eine. Ohne diese Spalten hätte der Leser
    # nichts, wo er sein Ergebnis hinlegen könnte.
    vorhanden = {r[1] for r in con.execute("PRAGMA table_info(wheel_variant)")}
    for sp, typ in (("bolt_pattern", "TEXT"), ("offset_et", "INTEGER"),
                    ("valid_from", "TEXT")):
        if sp not in vorhanden:
            con.execute(f"ALTER TABLE wheel_variant ADD COLUMN {sp} {typ}")
            print(f"  Spalte wheel_variant.{sp} nachgelegt")

    ids = {r[0]: r[1] for r in con.execute(
        "SELECT source_file, id FROM document WHERE status = 'ok'")}
    je_datei = collections.defaultdict(list)
    for z in daten:
        je_datei[z["datei"]].append(z)

    kba_gesetzt = kba_gleich = 0
    dok_ersetzt = neu = 0
    vorher_ges = 0
    for datei, zs in sorted(je_datei.items()):
        if datei not in ids: continue
        did = ids[datei]

        # --- KBA-P: nur setzen, wenn die Quelle eine Nummer nennt.
        kba = next((z["kba_p"].split(";")[0] for z in zs if z["kba_p"]), "")
        if kba:
            alt = con.execute("SELECT kba_p_registration FROM document WHERE id = ?",
                              (did,)).fetchone()[0]
            if (alt or "").strip() == kba: kba_gleich += 1
            else:
                con.execute("UPDATE document SET kba_p_registration = ? WHERE id = ?",
                            (kba, did))
                kba_gesetzt += 1

        # --- Ausführungen: ersetzen, wo die Quelle welche nennt.
        ausf = [z for z in zs if z["ausfuehrung"]]
        if not ausf: continue
        vorher_ges += con.execute("SELECT COUNT(*) FROM wheel_variant "
                                  "WHERE document_id = ?", (did,)).fetchone()[0]
        con.execute("DELETE FROM wheel_variant WHERE document_id = ?", (did,))
        for seq, z in enumerate(ausf):
            con.execute("""INSERT INTO wheel_variant (document_id, seq, code, name,
                  centring_ring, centre_bore_mm, wheel_load_kg,
                  rolling_circumference_mm, bolt_pattern, offset_et, valid_from)
                  VALUES (?,?,?,?,?,?,?,?,?,?,?)""", (
                did, seq, z["ausfuehrung"], z["kennz_rad"] or None,
                z["zentrierring"] or None, zahl(z["mittenloch_mm"]),
                int(z["radlast_kg"]) if z["radlast_kg"] else None,
                int(z["abrollumfang_mm"]) if z["abrollumfang_mm"] else None,
                z["lochkreis"] or z["kopf_lochkreis"] or None,
                int(z["et_mm"]) if z["et_mm"] else
                    (int(et_zahl(z["kopf_et"])) if et_zahl(z["kopf_et"]) is not None else None),
                z["gueltig_ab"] or None))
            neu += 1
        dok_ersetzt += 1
    con.commit()

    print(f"KBA-P: {kba_gesetzt} Dokumente berichtigt, {kba_gleich} waren schon richtig")
    print(f"Ausführungen: {dok_ersetzt} Dokumente ersetzt, {vorher_ges} Zeilen raus, "
          f"{neu} rein ({neu - vorher_ges:+d})")
    for sp in ("bolt_pattern", "offset_et", "valid_from", "centre_bore_mm"):
        n = con.execute(f"SELECT COUNT(*) FROM wheel_variant WHERE {sp} IS NOT NULL").fetchone()[0]
        g = con.execute("SELECT COUNT(*) FROM wheel_variant").fetchone()[0]
        print(f"  {n:5} von {g} Ausführungen mit {sp}")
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
