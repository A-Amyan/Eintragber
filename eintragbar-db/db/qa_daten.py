#!/usr/bin/env python3
"""Prueft die Datenbank auf Widersprueche, Luecken und Unmoeglichkeiten.
Jeder Test meldet BESTANDEN / WARNUNG / FEHLER mit Zahlen."""
import sqlite3, sys, os, re

DB = os.path.join(os.path.dirname(os.path.abspath(__file__)), "eintragbar.db")
con = sqlite3.connect(DB)
con.row_factory = sqlite3.Row

fehler, warnung = [], []

def q(sql, *a):  return con.execute(sql, a).fetchall()
def one(sql, *a):
    r = con.execute(sql, a).fetchone()
    return r[0] if r else None

def pruefe(name, ok, text, hart=True):
    marke = "BESTANDEN" if ok else ("FEHLER" if hart else "WARNUNG")
    print(f"  [{marke:9}] {name}: {text}")
    if not ok:
        (fehler if hart else warnung).append(f"{name}: {text}")

print("\n=== 1 - Struktur ===")
con.execute("PRAGMA foreign_keys = ON")
v = q("PRAGMA foreign_key_check")
pruefe("Fremdschluessel", len(v) == 0, f"{len(v)} Verletzungen")
ic = one("PRAGMA integrity_check")
pruefe("Dateiintegritaet", ic == "ok", str(ic))

print("\n=== 2 - Zeilen ohne Aussage ===")
n_row = one("SELECT COUNT(*) FROM vehicle_row")
# Diese Zeilen erreichen die Seite nicht: der Export nimmt nur Zeilen mit
# belegter Marke. Sie bleiben trotzdem meldepflichtig — eine Zeile ohne
# Bezeichnung heisst, dass ein Dokument nicht auswertbar war.
leer = one("SELECT COUNT(*) FROM vehicle_row WHERE COALESCE(designation,'') = ''")
pruefe("Zeile ohne Bezeichnung", leer == 0,
       f"{leer} von {n_row} — nicht im Export", hart=False)
ohne_reifen = one("SELECT COUNT(*) FROM vehicle_row WHERE COALESCE(tire_size,'') = ''")
pruefe("Zeile ohne Reifengroesse", ohne_reifen == 0,
       f"{ohne_reifen} von {n_row}", hart=False)
ohne_marke = one("SELECT COUNT(*) FROM vehicle_row WHERE make_id IS NULL")
pruefe("Zeile ohne Marke", ohne_marke == 0,
       f"{ohne_marke} von {n_row} ({100*ohne_marke/n_row:.1f} %)", hart=False)

print("\n=== 3 - Unmoegliche Werte ===")
def bereich(name, tab, sp, lo, hi, einheit, hart=True):
    r = q(f"SELECT MIN({sp}), MAX({sp}) FROM {tab} WHERE {sp} IS NOT NULL")[0]
    if r[0] is None:
        pruefe(name, False, "keine Werte vorhanden", hart=False); return
    ok = lo <= r[0] and r[1] <= hi
    pruefe(name, ok, f"{r[0]} ... {r[1]} {einheit} (erlaubt {lo}...{hi})", hart)
    if not ok:
        for x in q(f"SELECT DISTINCT {sp} FROM {tab} WHERE {sp} < ? OR {sp} > ? LIMIT 12", lo, hi):
            print(f"        Ausreisser: {x[0]}")

bereich("Einpresstiefe", "document", "offset_et", -60, 90, "mm")
bereich("Felgenbreite", "document", "rim_width_in", 4.0, 15.0, "Zoll")
bereich("Felgendurchmesser", "document", "rim_diameter_in", 12, 26, "Zoll")
bereich("Reifenbreite", "vehicle_row", "tire_width", 125, 365, "mm")
bereich("Reifenquerschnitt", "vehicle_row", "tire_ratio", 20, 85, "%")
bereich("Reifendurchmesser", "vehicle_row", "tire_diameter", 12, 24, "Zoll")
# Der Lastindex wird nicht angezeigt; die Ausreisser stammen aus der
# benachbarten Auflagenspalte (11A -> 11, 51A -> 51).
bereich("Tragfaehigkeitsindex", "vehicle_row", "load_index", 60, 130, "LI", hart=False)
bereich("Leistung von", "vehicle_row", "power_kw_min", 10, 700, "kW")
bereich("Leistung bis", "vehicle_row", "power_kw_max", 10, 700, "kW")
bereich("Nabenbohrung", "wheel_variant", "centre_bore_mm", 40, 130, "mm")
bereich("Radlast", "wheel_variant", "wheel_load_kg", 300, 1500, "kg")
# 204 Nm steht so im Gutachten (schwere Ausfuehrung) und ist echt; die Werte
# unter 60 Nm stammen aus der Gewindeangabe. Der Export liefert nichts
# ausserhalb 60...250 aus, deshalb hier nur Warnung — der Fehlerfall wird
# weiter unten gegen den ECHTEN Export geprueft.
bereich("Anzugsmoment", "document", "torque_nm", 60, 250, "Nm", hart=False)

dreh = one("SELECT COUNT(*) FROM vehicle_row WHERE power_kw_min IS NOT NULL "
           "AND power_kw_max IS NOT NULL AND power_kw_min > power_kw_max")
pruefe("Leistung von <= bis", dreh == 0, f"{dreh} verdrehte Spannen")

jahr = one("SELECT COUNT(*) FROM vehicle_row WHERE year_from IS NOT NULL AND "
           "year_to IS NOT NULL AND year_from > year_to")
pruefe("Baujahr von <= bis", jahr == 0, f"{jahr} verdrehte Spannen")

print("\n=== 4 - Marken-Zuordnung ===")
unb = one("SELECT COUNT(*) FROM make_alias WHERE kind = 'unknown'")
pruefe("Keine unbekannten Marken-Aliasse", unb == 0, f"{unb} Eintraege")

vert = q("""SELECT m.canonical n, COUNT(*) k FROM vehicle_row r
  JOIN make m ON m.id = r.make_id GROUP BY 1 ORDER BY k DESC LIMIT 10""")
ges = one("SELECT COUNT(*) FROM vehicle_row WHERE make_id IS NOT NULL")
print(f"    Top-Marken von {ges} belegten Zeilen:")
for r in vert:
    print(f"      {r['n']:24} {r['k']:6}  {100*r['k']/ges:5.1f} %")
gr = 100 * vert[0]["k"] / ges if vert else 0
pruefe("Keine Marke dominiert unplausibel", gr < 35,
       f"groesster Anteil {gr:.1f} % ({vert[0]['n']})", hart=False)

mehrfach = q("""SELECT r.designation_norm d, COUNT(DISTINCT r.make_id) k,
       GROUP_CONCAT(DISTINCT m.canonical) marken
  FROM vehicle_row r JOIN make m ON m.id = r.make_id
  WHERE r.designation_norm IS NOT NULL
  GROUP BY 1 HAVING k > 1 ORDER BY k DESC""")
pruefe("Keine Bezeichnung an mehreren Marken", len(mehrfach) == 0,
       f"{len(mehrfach)} Faelle")
for r in mehrfach[:15]:
    print(f"      {str(r['d'])[:38]:40} -> {r['marken']}")

print("\n=== 5 - Codes und Auflagen ===")
try:
    offen = one("SELECT COUNT(*) FROM v_row_unresolved")
    gesz  = one("SELECT COUNT(*) FROM v_row")
    a = 100 * offen / gesz if gesz else 0
    pruefe("Codes aufgeloest", a < 25, f"{offen} von {gesz} offen ({a:.1f} %)",
           hart=False)
except sqlite3.Error as e:
    print(f"    (v_row_unresolved: {e})")

# Code auf Zeile, aber keine Definition im Namensraum des Dokuments
verwaist = one("""SELECT COUNT(*) FROM row_code rc
  JOIN vehicle_row r ON r.id = rc.row_id
  JOIN document d ON d.id = r.document_id
  WHERE NOT EXISTS (SELECT 1 FROM code_definition cd
     WHERE cd.namespace = d.code_namespace AND cd.code = rc.code)""")
n_rc = one("SELECT COUNT(*) FROM row_code")
pruefe("Jeder Code hat eine Definition", verwaist == 0,
       f"{verwaist} von {n_rc} ohne Definition "
       f"({100*verwaist/n_rc:.1f} %)", hart=False)
if verwaist:
    for r in q("""SELECT d.code_namespace ns, rc.code, COUNT(*) k FROM row_code rc
      JOIN vehicle_row r ON r.id = rc.row_id JOIN document d ON d.id = r.document_id
      WHERE NOT EXISTS (SELECT 1 FROM code_definition cd
         WHERE cd.namespace = d.code_namespace AND cd.code = rc.code)
      GROUP BY 1,2 ORDER BY k DESC LIMIT 10"""):
        print(f"        {r['ns']:22} {r['code']:8} {r['k']:6}x")

# Die Kategorie ist Freitext aus der Extraktion (160 verschiedene Werte, zwei
# Sprachen, gemischte Schreibweise). Ein Gleichheitsvergleich auf einen festen
# Namen trifft nichts. Das Urteil faellt in export.py, also wird es dort
# gemessen - gegen die Datei, die ausgeliefert wird.

print("\n=== 6 - Hinweise und Buendel ===")
print("    Rollen im Bestand:")
for r in q("SELECT bundle_role, COUNT(*) n FROM document GROUP BY 1 ORDER BY n DESC"):
    print(f"      {str(r['bundle_role'] or '(ohne)'):20} {r['n']:4}")
nt = one("SELECT COUNT(*) FROM general_note")
lc = one("SELECT COUNT(*) FROM load_capacity_rule")
pruefe("Allgemeine Hinweise geladen", nt > 0, f"{nt} Abschnitte")
pruefe("Tragfaehigkeitsregeln geladen", lc > 0, f"{lc} Regeln")

schlecht = []
for (sym,) in q("SELECT DISTINCT symbol FROM load_capacity_rule"):
    w = [(r["speed_kmh"], r["max_load_percent"]) for r in
         q("SELECT speed_kmh, max_load_percent FROM load_capacity_rule "
           "WHERE symbol=? ORDER BY speed_kmh", sym)
         if r["speed_kmh"] is not None and r["max_load_percent"] is not None]
    for (s1, p1), (s2, p2) in zip(w, w[1:]):
        if p2 > p1: schlecht.append(f"{sym}: {s1}->{p1}% dann {s2}->{p2}%")
pruefe("Tragfaehigkeit faellt mit Geschwindigkeit", not schlecht,
       "; ".join(schlecht) or "monoton")

print("\n=== 6a - Beiblaetter ohne Auswertung ===")
# Zwoelf Dokumente tragen keinen auswertbaren Text: Skizzen der
# Nacharbeitsprofile, Verzeichnisse der technischen Unterlagen, der Vordruck der
# Anbauabnahme. Ihre Koepfe stehen von Hand in anhaenge.tsv.
#
# Diese Pruefung haelt zwei Dinge fest. Erstens: der Grund, warum ein Dokument
# uebersprungen wurde, muss lesbar sein. Frueher stand dort die Zeichenkette
# "True" - der Wert des Schalters statt eines Grundes. Zweitens: wieviele
# Koepfe noch nicht gelesen sind. Ohne diese Zahl verschwinden die ungelesenen
# Blaetter still aus dem Blick, weil der Bestand ja "sauber" aussieht.
uebersprungen = one("SELECT COUNT(*) FROM document WHERE status = 'skipped'")
blind = one("""SELECT COUNT(*) FROM document WHERE status = 'skipped'
               AND (status_note IS NULL OR status_note IN ('True','true','1'))""")
pruefe("Jedes uebersprungene Dokument nennt einen Grund", blind == 0,
       f"{blind} von {uebersprungen} ohne lesbaren Grund")
gelesen = one("SELECT COUNT(*) FROM annex_sheet")
posten  = one("SELECT COUNT(*) FROM annex_item")
print(f"    {gelesen} von {uebersprungen} Beiblatt-Koepfen gelesen, "
      f"{posten} Zeilen technischer Unterlagen")
for r in q("""SELECT source_file, bundle_role FROM document d
              WHERE status = 'skipped'
                AND NOT EXISTS (SELECT 1 FROM annex_sheet a WHERE a.document_id = d.id)
              ORDER BY bundle_role, source_file"""):
    print(f"      offen: {r['source_file']:16} {r['bundle_role'] or '(ohne Rolle)'}")
pruefe("Beiblatt-Koepfe gelesen", gelesen >= uebersprungen,
       f"{uebersprungen - gelesen} Blatt/Blaetter noch ungelesen "
       f"- die PDF ansehen und anhaenge.tsv ergaenzen", hart=False)
# Eine Skizze ohne Auflagenliste nuetzt dem Blatt nichts: der Verweis soll ja
# gerade sagen, FUER WELCHE Auflage die Zeichnung gilt.
ohne_codes = one("SELECT COUNT(*) FROM annex_sheet WHERE kind='skizze' "
                 "AND (codes IS NULL OR codes = '')")
pruefe("Jede gelesene Skizze nennt ihre Auflagen", ohne_codes == 0,
       f"{ohne_codes} Skizze(n) ohne Auflagenliste")

print("\n=== 6b - Hersteller aus der Blockueberschrift ===")
# Die Blockueberschrift „Verwendungsbereich/Fz-Hersteller" ist die Quelle fuer
# 4.843 Zeilen, die sonst gar keine Herstellerangabe haetten. Geprueft wird sie
# gegen die Marke, die die BEZEICHNUNG selbst schreibt - die einzige davon
# unabhaengige Auskunft, und eine, die ohne resolve.py auskommt.
import subprocess as _sp
_r = _sp.run([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)),
              "hersteller.py"), "pruefen"], capture_output=True, text=True)
for _z in _r.stdout.rstrip().split("\n"):
    if _z.strip(): print("  " + _z.strip())
_m = re.search(r"(\d+) falsch zugeordnet", _r.stdout)
pruefe("Blockueberschrift widerspricht dem Markennamen nicht",
       _r.returncode == 0 and _m is not None and _m.group(1) == "0",
       f"{_m.group(1) if _m else '?'} Zeilen falsch zugeordnet")

print("\n=== 7 - Quellenangabe ===")
ohne = one("""SELECT COUNT(*) FROM document
  WHERE COALESCE(gutachten_number,'') = '' AND COALESCE(approval_number,'') = ''
    AND COALESCE(source_file,'') = ''""")
pruefe("Jedes Dokument hat eine Fundstelle", ohne == 0, f"{ohne} ohne jede Angabe")
ohne_nr = one("""SELECT COUNT(*) FROM document
  WHERE COALESCE(gutachten_number,'') = '' AND COALESCE(approval_number,'') = ''""")
n_doc = one("SELECT COUNT(*) FROM document")
pruefe("Dokument mit Gutachten-/ABE-Nummer", ohne_nr == 0,
       f"{ohne_nr} von {n_doc} nur mit Dateinamen", hart=False)

print("\n=== 8 - Genehmigungsnummern (Feld K) ===")
n_base = one("SELECT COUNT(DISTINCT base) FROM row_approval WHERE base IS NOT NULL")
mehrd = q("""SELECT ra.base b, COUNT(DISTINCT r.make_id) k,
       GROUP_CONCAT(DISTINCT m.canonical) marken
  FROM row_approval ra JOIN vehicle_row r ON r.id = ra.row_id
  JOIN make m ON m.id = r.make_id
  WHERE ra.base IS NOT NULL GROUP BY 1 HAVING k > 1 ORDER BY k DESC""")
pruefe("Genehmigungsnummer trifft eine Marke", len(mehrd) == 0,
       f"{len(mehrd)} von {n_base} Basisnummern mehrdeutig", hart=False)
for r in mehrd[:10]:
    print(f"      {r['b']:30} -> {r['marken']}")
spanne = one("SELECT COUNT(*) FROM row_approval WHERE ext_from IS NOT NULL "
             "AND ext_to IS NOT NULL AND ext_from > ext_to")
pruefe("Nachtragsspanne nicht verdreht", spanne == 0, f"{spanne} verdreht")

print("\n=== 9 - Dubletten ===")
dub = one("""SELECT COUNT(*) FROM (
  SELECT document_id, seq, chunk, COUNT(*) k FROM vehicle_row
  GROUP BY 1,2,3 HAVING k > 1)""")
pruefe("Keine doppelten Zeilen je Dokument", dub == 0, f"{dub} Dubletten")
dubd = q("""SELECT gutachten_number g, annex_number a, COUNT(*) k FROM document
  WHERE gutachten_number IS NOT NULL GROUP BY 1,2 HAVING k > 1 ORDER BY k DESC""")
pruefe("Keine doppelt geladenen Anlagen", len(dubd) == 0,
       f"{len(dubd)} Gutachten/Anlage doppelt", hart=False)
for r in dubd[:8]:
    print(f"      {r['g']} Anlage {r['a']}: {r['k']}x")

print("\n=== 9a - Was der Auswerter selbst angemerkt hat ===")
# Die Extraktion legt zu jedem Dokument Anmerkungen ab ("Spalten wirken
# verschmolzen", "Seite 4 von 8 zeigt nur Definitionen"). Sie wurden nie
# gelesen. Gemessen: Dokumente mit bekanntem Fehler tragen im Median 8
# Anmerkungen, fehlerfreie 1,5 — das ist kein Beweis, aber eine Rangfolge.
# Als Auswahlregel: mehr als 3 Anmerkungen trifft in 41 % der Faelle einen
# Fehler, gegenueber 24 % im Bestand. 1,7-mal besser als blind pruefen.
n_anom = one("SELECT COUNT(*) FROM anomaly")
pruefe("Anmerkungen vorhanden", n_anom > 0, f"{n_anom} zu "
       f"{one('SELECT COUNT(DISTINCT document_id) FROM anomaly')} Dokumenten",
       hart=False)
bekannt = {r[0] for r in q("""SELECT DISTINCT d.source_file FROM document d
    JOIN vehicle_row r ON r.document_id=d.id WHERE r.make_id IS NULL""")}
print("    Ungeprueft und auffaellig — hier zuerst nachsehen:")
gezeigt = 0
for r in q("""SELECT d.source_file f, COUNT(a.id) n FROM document d
   JOIN anomaly a ON a.document_id=d.id GROUP BY d.id
   HAVING n > 3 ORDER BY n DESC"""):
    if r["f"] in bekannt: continue
    print(f"      {r['n']:3} Anmerkungen  {r['f']}")
    gezeigt += 1
    if gezeigt >= 8: break

print("\n=== 10 - Gegen die ausgelieferte Datei ===")
import json
PFAD = "/home/claude/out/dataset.json"
if not os.path.isfile(PFAD):
    print(f"    (kein Export unter {PFAD} - uebersprungen)")
else:
    D = json.load(open(PFAD, encoding="utf-8"))
    s = D["summary"]
    v = s.get("verdict_pct", {})
    a = v.get("3", 0)
    pruefe("Ausschlussanteil erklaerbar", 20 < a < 70, f"{a:.1f} % der Zeilen")
    ohne = v.get("4", 0)
    pruefe("Wenige Zeilen ohne Wortlaut", ohne < 10, f"{ohne:.1f} % ohne Wortlaut",
           hart=False)
    schlecht = [d["file"] + ": " + str(d["torque"]) for d in D["docs"]
                if d.get("torque") is not None and not (60 <= d["torque"] <= 250)]
    schlecht += [d["file"] + ": " + str(x["nm"]) for d in D["docs"]
                 for x in (d.get("tq") or [])
                 if x.get("nm") is not None and not (60 <= x["nm"] <= 250)]
    pruefe("Kein unmoegliches Anzugsmoment ausgeliefert", not schlecht,
           "; ".join(schlecht[:5]) or f"{len(D['docs'])} Dokumente sauber")
    ohne_nm = sum(1 for d in D["docs"]
                  if d.get("torque") is None and not (d.get("tq") or []))
    print(f"    {ohne_nm} von {len(D['docs'])} Dokumenten ohne Moment - das Blatt "
          f"fordert dort zum Nachschlagen auf")
    pruefe("Datenstand und Pruefsumme gesetzt",
           bool(s.get("datenstand")) and bool(s.get("pruefsumme")),
           f"{s.get('datenstand')} / {s.get('pruefsumme')}")
    leer_zeilen = [r for r in D["rows"] if not r.get("mo") and r.get("mo") != 0]
    pruefe("Keine Zeile ohne Bezeichnung im Export", not leer_zeilen,
           f"{len(leer_zeilen)} Zeilen")

print("\n" + "=" * 62)
print(f"FEHLER:   {len(fehler)}")
for f in fehler: print("   -", f)
print(f"WARNUNG:  {len(warnung)}")
for w in warnung: print("   -", w)
sys.exit(1 if fehler else 0)
