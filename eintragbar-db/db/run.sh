#!/usr/bin/env bash
# Der ganze Durchlauf: Rohdaten -> Datenbank -> Prüfung -> dataset.json.
# Bricht bei jedem Fehler ab, damit nie eine halbe Auswertung auf die Seite geht.
set -euo pipefail
cd "$(dirname "$0")"

echo "== 1/11 Rohdaten einlesen"
python3 load.py

echo
echo "== 2/11 Korrekturen einspielen"
python3 override.py --load overrides.tsv

echo
echo "== 3/11 Anzugsmomente stur nachlesen"
# Die Rohauswertung gab von 1.222 Paaren (Moment, Fahrzeugtyp) nur 344 zurueck.
# Das Moment steht im Gutachten JE FAHRZEUGTYP; wo die Zuordnung fehlt, sagt das
# Blatt "im Gutachten nachschlagen", obwohl der Wert dasteht. momente_gelesen.tsv
# entsteht einmal mit `python3 momente.py lesen <pdf-verzeichnis>`.
# LAEUFT VOR repair_moment.py: die 14 von Hand am Seitenbild geprueften
# Dokumente sind die letzte Instanz und duerfen nicht ueberschrieben werden.
python3 momente.py setzen

echo
echo "== 4/11 Anzugsmomente richtigstellen (von Hand geprueft)"
# load.py schreibt die Momente aus der Rohauswertung — und die sind fuer 14
# Gutachten falsch: die Zahl stammt dort aus der Spalte rechts vom Moment, dem
# Fahrzeugtyp. Ohne diesen Schritt stehen nach jedem Durchlauf wieder 1 bis 23 Nm
# in der Datenbank. Dann verschweigt sie der Waechter im Export, das Blatt sagt
# "im Gutachten nachschlagen", und es sieht aus, als sei alles in Ordnung.
python3 repair_moment.py setzen

echo
echo "== 5/11 Beiblätter ohne Auswertung einspielen"
# Zwölf Dokumente haben keine Auswertung — auf ihnen steht kein Fließtext:
# Skizzen der Nacharbeitsprofile, Verzeichnisse der technischen Unterlagen, der
# Vordruck der Anbauabnahme. Ihre Köpfe stehen von Hand in anhaenge.tsv. Ohne
# diesen Schritt nennt das Werkstattblatt die Zeichnung, auf die jede
# Nacharbeitsauflage verweist, wieder nur allgemein.
python3 annex.py setzen

echo
echo "== 6/11 Raddaten stur nachlesen"
# KBA-P stand in 230 von 414 Dokumenten als `00126-` statt `00126-00` — das
# Modell hat die letzten zwei Ziffern abgeschnitten, und niemand hat es
# bemerkt, weil die Spalte gefuellt war. Dazu Lochkreis, Einpresstiefe und
# Mittenloch je Radausfuehrung: die Tabelle "Technische Daten" fuehrt bis zu
# sechs Einpresstiefen, die Datenbank hatte ein Feld. raddaten.tsv entsteht
# einmal mit `python3 raddaten.py lesen <pdf-verzeichnis>`.
python3 raddaten.py setzen

echo
echo "== 7/11 Nacharbeitsprofile stur nachlesen"
# Die Rohauswertung hat von 10.492 Masszeilen der Quelle nur 9.472 zurueckgegeben
# und bei 1.146 davon nur das erste Mass — und das bei der regelmaessigsten
# Tabelle des Bestands. nacharbeit.tsv traegt sie Zeile fuer Zeile aus der
# Textschicht, mit Marker (xy / yy / xx), damit das Blatt weiss, ob a + b eine
# Breite ist oder a bis b eine Spanne. Ersetzt die Profile der Dokumente, die in
# der TSV stehen. Die TSV entsteht EINMAL mit
#   python3 nacharbeit.py lesen <pdf-verzeichnis>
# und bleibt dann liegen; sie wird NICHT mitgeliefert, sonst ueberschriebe das
# Entpacken eines Archivs die selbst gelesene Fassung (FALLSTRICKE 4.6).
python3 nacharbeit.py setzen

echo
echo "== 8/11 Hersteller aus der Blockueberschrift nachtragen"
# In vielen Gutachten steht der Fahrzeughersteller nicht in der Zeile, sondern
# als Ueberschrift ueber einem Block von Zeilen. Die Auswertung hat ihn nicht
# durchgereicht: 4.494 Zeilen hatten gar keine Herstellerangabe. Dieser Schritt
# traegt sie als raw_make nach — entschieden wird danach wie immer in resolve.py.
python3 hersteller.py setzen

echo
echo "== 9/11 Hersteller zuordnen"
python3 resolve.py

echo
echo "== 10/11 Prüfen"
python3 audit_leaks.py

echo
echo "== 11/11 dataset.json schreiben"
python3 export.py
