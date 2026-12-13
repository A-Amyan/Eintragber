#!/usr/bin/env python3
"""Liest die Köpfe der Beiblätter ohne Auswertung und spielt sie ein.

    python3 annex.py lesen <verzeichnis>   PDF-Texte -> anhaenge.tsv + anhang_unterlagen.tsv
    python3 annex.py setzen                beide TSV -> Datenbank
    python3 annex.py zeigen                was im Bestand steht und was noch fehlt

Zwölf Dokumente haben keine Auswertung: acht Skizzen der Nacharbeitsprofile,
drei Verzeichnisse „Technische Unterlagen", ein Vordruck der Anbauabnahme. Auf
ihnen steht kein Fließtext, den eine Auswertung lesen könnte — wohl aber ein
Kopf, und auf der Skizze die Liste der Auflagennummern, für die sie gilt.

Dieser Kopf ist die Anschrift der Zeichnung. Die Auflage sagt im Wortlaut „Die
genauen Maße / Bereiche sind dem beigefügten Anhang / Hinweisblatt
‚Nacharbeitsprofile Fahrzeug' am Ende dieser Anlage zu entnehmen" — und das
Werkstattblatt konnte diesen Satz bisher nur wiederholen. Jetzt nennt es Titel,
Gutachten, Radtyp und Auflagennummern.

Die Zeichnung selbst wird nicht weitergegeben. Sie gehört der Prüfstelle; das
Blatt gibt den Weg zum kostenlosen Original an, nicht das Original.

Warum zwei Schritte: `lesen` braucht die PDF, `setzen` nicht. So lässt sich der
Bestand auch auf einem Rechner ohne die Gutachten neu aufbauen. Und wie
overrides.tsv und momente.tsv überleben die beiden TSV damit jedes Neuladen;
ohne diesen Schritt in run.sh stünde nach dem nächsten Durchlauf wieder nichts da.

Zur Quelle: `lesen` wertet die Textschicht aus (`pdftotext -layout`). Das ist
dieselbe Quelle, die beim Anzugsmoment die falsche Spalte geliefert hat — darum
wurde **jede** Zeile dieser Dateien zusätzlich am Seitenbild nachgesehen, und
die Spalte `quelle` hält fest, woher sie stammt:

    text   aus der Textschicht gelesen, am Seitenbild bestätigt
    bild   nur am Seitenbild lesbar; die Datei hat keine Textschicht

`lesen` lässt Zeilen mit `quelle = bild` unangetastet stehen, sonst würde ein
erneuter Lauf gerade die Angaben löschen, die kein Programm wiederbeschaffen
kann.
"""
import json, os, re, sqlite3, sys

HERE  = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import common
# Nur der Pfad; `lesen` braucht keine Datenbank (siehe hersteller.py).
DB    = common.db_pfad()           # EIN Ort fuer den Pfad, siehe common.db_pfad
KOEPFE = os.path.join(HERE, "anhaenge.tsv")
POSTEN = os.path.join(HERE, "anhang_unterlagen.tsv")

ARTEN = ("skizze", "radabdeckung", "unterlagen", "formular")

KOPF_KOEPFE = """# Köpfe der Beiblätter, die keine Auswertung haben.
#
# ERZEUGT von `annex.py lesen <verzeichnis>`. Von Hand geändert wird hier nur
# eine Zeile mit quelle = bild; alles andere überschreibt der nächste Lauf.
#
# Spalten: Datei · Art · Titel · Gutachten · Radtyp · Stand · Seiten ·
#          Auflagen (;) · Quelle
#
# Art:  skizze        Anhang „Nacharbeitsprofile - Skizze Radhaus"
#       radabdeckung  Anlage „Radabdeckung"
#       unterlagen    Anlage „Technische Unterlagen" (Zeilen in anhang_unterlagen.tsv)
#       formular      Vordruck der Anbauabnahme
#
# Quelle: text = aus der Textschicht gelesen und am Seitenbild bestätigt
#         bild = nur am Seitenbild lesbar, die Datei hat keine Textschicht.
#                Solche Zeilen lässt `lesen` stehen, statt sie zu löschen.
#
# WOZU: die Nacharbeitsauflagen verweisen im Wortlaut auf „den beigefügten
# Anhang / das Hinweisblatt ‚Nacharbeitsprofile Fahrzeug'", die
# Radabdeckungsauflagen auf die Anlage „Radabdeckung". Ohne diese Datei kennt
# das Werkstattblatt diese Sätze, aber nicht die Blätter, die sie meinen.
#
# ACHTUNG, nicht ableitbar: welche Auflagennummern auf einem Blatt stehen, lässt
# sich NICHT aus der Datenbank errechnen. Im Gutachten 366-0191-22-WIRD/N9
# tragen die Fahrzeugzeilen zwölf Auflagen, die auf ein Hinweisblatt verweisen;
# die Skizze „Radhaus" nennt davon acht, und die übrigen vier stehen auf
# keinem der beiden Beiblätter des Bündels.
#
# Wird in run.sh nach dem Laden eingespielt und überlebt damit jedes Neuladen,
# so wie overrides.tsv und momente.tsv.
#
"""

KOPF_POSTEN = """# Zeilen des Verzeichnisses „Technische Unterlagen" — der Begutachtung zugrunde
# liegende Unterlagen.
#
# ERZEUGT von `annex.py lesen <verzeichnis>`, zusammen mit anhaenge.tsv.
#
# Spalten: Datei · Nr · Bezeichnung · Unterlage · Datum
#
# Die Spalte „Datum / Änderung / Datum" trägt im Dokument bis zu zwei Daten;
# beide stehen hier, getrennt durch „ / ", im Wortlaut der Seite.
#
# WOZU: hier stehen die Teilebezeichnungen, nach denen die Werkstatt beim Händler
# fragt — die Befestigungsteile, die Nabenkappe, vor allem die Zentrierringe
# („Ring for BASE-System 71,6"). Diese Namen stehen in keiner Fahrzeugtabelle;
# ohne dieses Blatt kennt die Datenbank sie nicht.
#
"""

# ------------------------------------------------------------------ Lesen

# Der Kopf ist bei allen Blättern derselbe Vierzeiler.
RE_GUT   = re.compile(r"^\s*Gutachten\s+(\S+)", re.M)
RE_ERT   = re.compile(r"^\s*zur\s+Erteilung\s+(.+?)\s*$", re.M)
RE_TITEL = re.compile(r"^\s*(?:ANHANG|ANLAGE)\s*:\s*(.+?)\s{2,}", re.M)
RE_TYP   = re.compile(r"Radtyp\s*:\s*(\S+)")
RE_STAND = re.compile(r"Stand\s*:\s*(\S+)")
RE_SEITE = re.compile(r"Seite\s*:\s*(\d+\s+von\s+\d+)")

# Die Auflagenliste. Nacharbeit nennt jede Nummer einzeln auf der Folgezeile,
# Radabdeckung schreibt eine Spanne: „Nr. 241 - 248, 24C, 24D, 24J und 24M."
#
# Die Liste endet an der ersten Zeile, die keine Liste mehr ist — darunter steht
# der Aktenvermerk („§22 53344*07"). Ein Muster, das bis zur nächsten Leerzeile
# läuft, findet deshalb gar nichts: zwischen Liste und Vermerk steht keine.
RE_NACH  = re.compile(r"Nacharbeitsauflagen\s+Nr\.[^\n]*\n"
                      r"((?:[^\S\n]*[0-9][0-9A-Z]{2}[^\S\n]*(?:[,;][^\n]*)?\n)+)")
RE_ABDE  = re.compile(r"Radabdeckungsauflagen\s+Nr\.\s*([^\n.]+)\.")

# Die Zeilen des Unterlagenverzeichnisses: drei Spalten, durch mehrere Leerzeichen
# getrennt, die dritte sind ein oder zwei Daten.
#
# Die Trennung darf KEINEN Zeilenumbruch enthalten. Mit `\s{2,}` tat sie es:
# der Treffer begann in der Kopfzeile, sprang über den Umbruch und verschluckte
# damit die erste Datenzeile jeder Tabelle. Aufgefallen ist das nur, weil die
# Seitenbilder danebenlagen — elf Zeilen im Bild, zehn im Ergebnis.
RE_POSTEN = re.compile(
    r"^[^\S\n]{2,}([^\n]*?\S)[^\S\n]{2,}([^\n]*?\S)[^\S\n]{2,}"
    r"(\d{2}\.\d{2}\.\d{4}(?:[^\S\n]+\d{2}\.\d{2}\.\d{4})?)[^\S\n]*$", re.M)

# Das Abnahmeformular hat einen anderen Kopf.
RE_FORM  = re.compile(r"(Anbauabnahme nach § ?19 Abs\. ?3 StVZO)")
RE_FORM2 = re.compile(r"(Nachweis gemäß § ?19 Abs\. ?4 Satz 1 StVZO)")
RE_FTYP  = re.compile(r"Typ\s*:\s*(\S+)")
RE_FDAT  = re.compile(r"Datum\s*:\s*(\d{2}\.\d{2}\.\d{4})")


def spanne_aufloesen(roh):
    """„241 - 248, 24C, 24D, 24J und 24M" -> die zwölf Nummern einzeln.

    Die Spanne wird aufgelöst, nicht geraten: dasselbe Blatt nennt in seinen
    sechs Bildfeldern 241 bis 248 jede einzeln („Zu Auflage 241 bzw. 245" …).
    Wer eine Spanne ohne solche Bestätigung aufzählt, erfindet Nummern.
    """
    roh = roh.replace("–", "-").replace("—", "-").replace(" und ", ", ")
    out = []
    for teil in [t.strip(" .") for t in roh.split(",")]:
        if not teil: continue
        m = re.fullmatch(r"(\d{3})\s*-\s*(\d{3})", teil)
        if m and int(m.group(1)) < int(m.group(2)):
            out += [str(n) for n in range(int(m.group(1)), int(m.group(2)) + 1)]
        elif re.fullmatch(r"[0-9][0-9A-Z]{2}", teil):
            out.append(teil)
    gesehen, eindeutig = set(), []
    for c in out:
        if c not in gesehen: gesehen.add(c); eindeutig.append(c)
    return eindeutig


def kopf_lesen(text):
    """(art, titel, gutachten, radtyp, stand, seiten, codes, posten) oder None."""
    if RE_FORM.search(text):
        titel = RE_FORM.search(text).group(1)
        m2 = RE_FORM2.search(text)
        if m2: titel += " — " + m2.group(1)
        t = RE_FTYP.search(text); d = RE_FDAT.search(text)
        return ("formular", titel, None, t.group(1) if t else None,
                d.group(1) if d else None, None, [], [])

    mt = RE_TITEL.search(text)
    if not mt: return None
    titel = re.sub(r"\s+", " ", mt.group(1)).strip()
    gut = RE_GUT.search(text)
    gut = gut.group(1) if gut else None
    typ = RE_TYP.search(text); std = RE_STAND.search(text); sei = RE_SEITE.search(text)

    codes, art = [], None
    m = RE_NACH.search(text)
    if m:
        art = "skizze"
        codes = [c for c in (x.strip() for x in re.split(r"[,;\n]", m.group(1)))
                 if re.fullmatch(r"[0-9][0-9A-Z]{2}", c)]
    else:
        m = RE_ABDE.search(text)
        if m:
            art = "radabdeckung"
            codes = spanne_aufloesen(m.group(1))
    posten = []
    if art is None:
        if "Technische Unterlagen" in titel or "zugrunde liegende Unterlagen" in text:
            art = "unterlagen"
            for mm in RE_POSTEN.finditer(text):
                bez = re.sub(r"\s+", " ", mm.group(1)).strip()
                unt = re.sub(r"\s+", " ", mm.group(2)).strip()
                dat = re.sub(r"\s+", " / ", mm.group(3).strip())
                if bez.lower().startswith("bezeichnung"): continue
                posten.append((bez, "" if unt in ("---", "--", "-") else unt, dat))
        else:
            return None
    return (art, titel, gut, typ.group(1) if typ else None,
            std.group(1) if std else None, sei.group(1) if sei else None,
            codes, posten)


def lesen(verzeichnis):
    """Liest JEDE PDF im Verzeichnis, die zu einem übersprungenen Dokument gehört.

    Zeilen, die beim letzten Mal nur am Seitenbild zu lesen waren (quelle=bild),
    bleiben erhalten: ein Programm kann sie nicht wiederbeschaffen, und ein Lauf,
    der sie löscht, verschlechtert den Bestand.
    """
    import glob, subprocess
    con = sqlite3.connect(DB); con.row_factory = sqlite3.Row
    offen = {r["source_file"] for r in con.execute(
        "SELECT source_file FROM document WHERE status = 'skipped'")}

    alt_koepfe = {t[0]: t for _, t in (zeilen(KOEPFE, 2) or [])}
    alt_posten = {}
    for _, t in (zeilen(POSTEN, 3) or []):
        alt_posten.setdefault(t[0], []).append(t)

    koepfe, posten, nur_bild, ungelesen = [], [], 0, []
    # Unterordner mitsuchen — die Gutachten liegen nach Archiven getrennt, und
    # ein flaches `*.pdf` fand dort nichts und meldete es als „nichts zu tun".
    # Dieselbe Suche wie in qa_deckung.py und hersteller.py.
    import qa_deckung
    gefunden = qa_deckung.finde_pdfs([verzeichnis])
    if not gefunden:
        sys.exit(f"ABBRUCH: unter {verzeichnis} liegt keine einzige PDF.")
    for datei, pfad in sorted(gefunden.items()):
        if datei not in offen: continue
        try:
            text = subprocess.run(["pdftotext", "-layout", pfad, "-"],
                                  capture_output=True, text=True, timeout=60).stdout
        except (OSError, subprocess.SubprocessError) as e:
            print(f"  {datei:16} pdftotext nicht ausführbar: {e}"); text = ""
        gelesen = kopf_lesen(text) if text.strip() else None
        if not gelesen:
            alt = alt_koepfe.get(datei)
            if alt and (alt + [""] * 9)[8].strip() == "bild":
                koepfe.append(alt)
                posten += alt_posten.get(datei, [])
                nur_bild += 1
                print(f"  {datei:16} keine Textschicht — Zeile vom Seitenbild behalten")
            else:
                ungelesen.append(datei)
                print(f"  {datei:16} keine Textschicht und keine Zeile vom Seitenbild")
            continue
        art, titel, gut, typ, stand, seiten, codes, pos = gelesen
        koepfe.append([datei, art, titel or "", gut or "", typ or "", stand or "",
                       seiten or "", ";".join(codes), "text"])
        for i, (bez, unt, dat) in enumerate(pos, 1):
            posten.append([datei, str(i), bez, unt, dat])
        print(f"  {datei:16} {art:12} {str(gut):22} {str(typ):6} "
              + (f"{len(codes)} Auflagen" if codes else "")
              + (f"{len(pos)} Posten" if pos else ""))

    # Zeilen vom Seitenbild, zu denen in diesem Lauf keine PDF vorlag, bleiben
    # erhalten. Ohne das löscht ein Lauf mit unvollständigem Verzeichnis gerade
    # die Angaben, die kein Programm wiederbeschaffen kann.
    erzeugt = {z[0] for z in koepfe}
    for datei, alt in sorted(alt_koepfe.items()):
        if datei in erzeugt: continue
        if (alt + [""] * 9)[8].strip() != "bild": continue
        koepfe.append(alt)
        posten += alt_posten.get(datei, [])
        nur_bild += 1
        print(f"  {datei:16} keine PDF im Verzeichnis — Zeile vom Seitenbild behalten")

    koepfe.sort(key=lambda z: (z[1], z[0]))
    with open(KOEPFE, "w", encoding="utf-8") as fh:
        fh.write(KOPF_KOEPFE)
        for z in koepfe: fh.write("\t".join(z) + "\n")
    with open(POSTEN, "w", encoding="utf-8") as fh:
        fh.write(KOPF_POSTEN)
        for z in sorted(posten, key=lambda z: (z[0], int(z[1]))):
            fh.write("\t".join(z) + "\n")
    print(f"\n  {len(koepfe)} Köpfe ({nur_bild} davon vom Seitenbild), "
          f"{len(posten)} Unterlagenzeilen")
    if ungelesen:
        print(f"  {len(ungelesen)} ohne jede Quelle: {', '.join(ungelesen)}")
    fehlend = sorted(offen - {z[0] for z in koepfe})
    if fehlend:
        print(f"  {len(fehlend)} übersprungene Dokumente ohne PDF im Verzeichnis: "
              f"{', '.join(fehlend)}")
    con.close()
    return 0


def zeilen(pfad, mindest):
    """Nutzzeilen einer TSV. Kommentare und Leerzeilen fallen weg."""
    if not os.path.isfile(pfad):
        return None
    out = []
    for nr, z in enumerate(open(pfad, encoding="utf-8"), 1):
        if z.startswith("#") or not z.strip():
            continue
        teil = z.rstrip("\n").split("\t")
        if len(teil) < mindest:
            print(f"  {os.path.basename(pfad)}:{nr} hat {len(teil)} Spalten, "
                  f"erwartet {mindest} — übergangen")
            continue
        out.append((nr, teil))
    return out


def spalte_sichern(con, tabelle, spalte, typ="TEXT"):
    """Legt eine fehlende Spalte nach.

    `schema.sql` legt jede Tabelle mit CREATE TABLE IF NOT EXISTS an. Das ist für
    neue Tabellen richtig und für neue SPALTEN wirkungslos: steht die Tabelle
    schon, wird die Anweisung übersprungen, und die neue Spalte fehlt still — bis
    der erste INSERT mit „table ... has no column named ..." abbricht. Hier wird
    sie deshalb nachgelegt, statt den Bestand löschen zu müssen.
    """
    vorhanden = {r[1] for r in con.execute(f"PRAGMA table_info({tabelle})")}
    if spalte not in vorhanden:
        con.execute(f"ALTER TABLE {tabelle} ADD COLUMN {spalte} {typ}")
        print(f"  Spalte {tabelle}.{spalte} nachgelegt")


def setzen():
    common.db_muss_da_sein(DB)
    con = sqlite3.connect(DB)
    con.execute("PRAGMA foreign_keys = ON")
    con.row_factory = sqlite3.Row
    spalte_sichern(con, "annex_sheet", "source")

    # Ersetzend: der Bestand ist genau das, was in den beiden Dateien steht.
    # Eine aus der TSV entfernte Zeile verschwindet damit auch aus der Datenbank,
    # statt als Rest stehenzubleiben.
    con.execute("DELETE FROM annex_sheet")
    con.execute("DELETE FROM annex_item")

    koepfe = zeilen(KOEPFE, 2)
    if koepfe is None:
        print(f"  {KOEPFE} fehlt — nichts einzuspielen")
        con.close(); return 0

    gesetzt = fehlt = 0
    bekannt = set()
    for nr, t in koepfe:
        t = (t + [""] * 9)[:9]
        (datei, art, titel, gut, radtyp, stand, seiten, auflagen,
         quelle) = [x.strip() for x in t]
        if art not in ARTEN:
            print(f"  anhaenge.tsv:{nr} unbekannte Art {art!r} — übergangen")
            continue
        d = con.execute("SELECT id, bundle_role FROM document WHERE source_file = ?",
                        (datei,)).fetchone()
        if not d:
            print(f"  {datei}: nicht im Bestand"); fehlt += 1; continue
        codes = [c.strip() for c in auflagen.split(";") if c.strip()]
        if art in ("skizze", "radabdeckung") and not codes:
            # Ein Verweisblatt ohne Auflagenliste nützt dem Blatt nichts: der
            # Verweis soll ja gerade sagen, FÜR WELCHE Auflage es gilt.
            print(f"  {datei}: {art} ohne Auflagennummern — trotzdem übernommen")
        con.execute("""INSERT INTO annex_sheet (document_id, source_file, kind,
                       title, gutachten, wheel_type, stand, pages, codes, source)
                       VALUES (?,?,?,?,?,?,?,?,?,?)""",
                    (d["id"], datei, art, titel or None, gut or None,
                     radtyp or None, stand or None, seiten or None,
                     json.dumps(codes, ensure_ascii=False) if codes else None,
                     quelle or None))
        bekannt.add(datei); gesetzt += 1

    posten = zeilen(POSTEN, 3) or []
    p_gesetzt = p_lose = 0
    for nr, t in posten:
        t = (t + [""] * 5)[:5]
        datei, lfd, bez, unterlage, datum = [x.strip() for x in t]
        if datei not in bekannt:
            # Ein Posten ohne Kopf wäre eine Zeile ohne Fundstelle.
            print(f"  anhang_unterlagen.tsv:{nr}: {datei} hat keinen Kopf in "
                  f"anhaenge.tsv — übergangen"); p_lose += 1; continue
        d = con.execute("SELECT id FROM document WHERE source_file = ?",
                        (datei,)).fetchone()
        try: seq = int(lfd)
        except ValueError:
            print(f"  anhang_unterlagen.tsv:{nr}: Nr {lfd!r} ist keine Zahl"); continue
        con.execute("""INSERT OR REPLACE INTO annex_item (document_id, source_file,
                       seq, label, reference, item_date) VALUES (?,?,?,?,?,?)""",
                    (d["id"], datei, seq, bez, unterlage or None, datum or None))
        p_gesetzt += 1

    con.commit()
    offen = con.execute("""SELECT COUNT(*) FROM document d
                           WHERE d.status = 'skipped'
                             AND NOT EXISTS (SELECT 1 FROM annex_sheet a
                                             WHERE a.document_id = d.id)""").fetchone()[0]
    print(f"  {gesetzt} Beiblatt-Köpfe, {p_gesetzt} Unterlagenzeilen gesetzt; "
          f"{fehlt} Dateien nicht im Bestand, {p_lose} Posten ohne Kopf")
    print(f"  {offen} übersprungene Dokumente noch ohne gelesenen Kopf")
    con.close()
    return 0


def zeigen():
    con = sqlite3.connect(DB); con.row_factory = sqlite3.Row
    print("Gelesen:")
    for r in con.execute("""SELECT a.*, (SELECT COUNT(*) FROM annex_item i
                            WHERE i.source_file = a.source_file) n
                            FROM annex_sheet a ORDER BY a.source_file"""):
        codes = json.loads(r["codes"]) if r["codes"] else []
        print(f"  {r['source_file']:16} {r['kind']:11} {str(r['gutachten']):22} "
              f"{str(r['wheel_type']):6} {str(r['title'])[:46]:48}"
              + (f" Auflagen {', '.join(codes)}" if codes else "")
              + (f" {r['n']} Posten" if r["n"] else ""))
    print("\nNoch ohne gelesenen Kopf:")
    for r in con.execute("""SELECT source_file, bundle_role, bundle_key FROM document d
                            WHERE status = 'skipped'
                              AND NOT EXISTS (SELECT 1 FROM annex_sheet a
                                              WHERE a.document_id = d.id)
                            ORDER BY bundle_role, source_file"""):
        print(f"  {r['source_file']:16} {str(r['bundle_role']):16} {r['bundle_key'] or '—'}")
    con.close()
    return 0


if __name__ == "__main__":
    modus = sys.argv[1] if len(sys.argv) > 1 else "setzen"
    if modus not in ("lesen", "setzen", "zeigen"):
        sys.exit("Aufruf: annex.py [lesen <verzeichnis>|setzen|zeigen]")
    if modus == "lesen":
        if len(sys.argv) < 3:
            sys.exit("'lesen' braucht ein Verzeichnis mit den PDF der Beiblätter")
        sys.exit(lesen(sys.argv[2]))
    sys.exit(setzen() if modus == "setzen" else zeigen())
