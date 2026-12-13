#!/usr/bin/env python3
"""Prüfung, nicht Zuordnung.

Dieses Skript schreibt nichts. Es hält eine kleine Liste unstrittiger Modellnamen
gegen die Zuordnung der Datenbank und meldet jeden Widerspruch. Die Liste ist
absichtlich NICHT Teil des Resolvers: aus Modellnamen zu schliessen war der Fehler,
den die Datenbank beseitigt. Als unabhängiger Prüfstein ist sie dagegen genau das
Richtige — sie stammt aus einer anderen Quelle als die geprüfte Zuordnung.
"""
import os, re, sqlite3, sys, collections
import makes

ORACLE = {
 "VW": r"\b(golf|passat|jetta|beetle|tiguan|touran|t-roc|caddy|arteon|scirocco|eos|"
       # „polo" nur, wo nicht „Marco Polo" steht: der Marco Polo ist das
       # Reisemobil auf der Mercedes V-Klasse. Ohne diesen Ausschluss meldete
       # der Prüfstein vier Mercedes-Zeilen als VW-Modell — ein Fehler des
       # Prüfsteins, der erst auffiel, als die Zeilen überhaupt eine Marke
       # bekamen.
       r"(?<!marco )polo|sharan|touareg|amarok|multivan|transporter|crafter|"
       r"bora|lupo|phaeton|id\.\d)\b",
 "Audi": r"\b(a[1-8]|s[1-8]|rs\s?[1-8]|q[1-8]|sq[1-8]|tt|tts)\b|\be-tron\b|\ballroad\b",
 "Skoda": r"\b(octavia|fabia|superb|yeti|kodiaq|karoq|enyaq|elroq|scala|kamiq|citigo|roomster)\b",
 "Seat / Cupra": r"\b(altea|toledo|leon|ateca|exeo|tarraco|formentor|born|ibiza|arona|alhambra)\b",
 "Ford": r"\b(focus|galaxy|s-max|c-max|mondeo|kuga|fiesta|mustang|ranger|ecosport|puma|"
         r"transit|tourneo|explorer|capri|escort)\b",
 "Mercedes-Benz": r"klasse|\bamg\b|\beq[a-z]\b|\bsl[kc]\b|\bgl[abcekse]\b|\bcl[aes]\b|"
                  r"\bvito\b|\bsprinter\b|\bcitan\b|\bviano\b|marco\s*polo",
 "BMW": r"\b\d\s*er\b|\bx[1-7]\b|\bz4\b|\bix[13]\b",
 "MINI": r"\b(countryman|clubman|cooper|paceman|aceman)\b",
 "Volvo": r"\b(xc\d\d|[sv][4-9]0|c30|c40|ex\d\d|ec\d\d)\b",
 "Porsche": r"\b(macan|cayenne|panamera|taycan|boxster|cayman|911)\b",
 "Kia": r"\b(venga|soul|carens|rondo|niro|optima|sorento|sportage|cee.?d|picanto|rio|stonic)\b",
 "Hyundai": r"\b(i[1-4]0|ix\d\d|kona|kauai|tucson|santa\s*fe|elantra|veloster|nexo|ioniq)\b",
 "Toyota / Lexus": r"\b(auris|proace|yaris|corolla|avensis|rav\s?4|prius|aygo|hilux|verso|c-hr)\b",
 "Jaguar Land Rover": r"\b(discovery|freelander|defender|evoque|velar|[efi]-pace|range\s*rover)\b",
 "Jeep / Chrysler": r"\b(caliber|compass|patriot|sebring|avenger|flavia|wrangler|cherokee|renegade)\b",
 "Alfa Romeo": r"\b(tonale|giulia|giulietta|stelvio|mito|brera)\b",
 "Maserati": r"\b(quattroporte|ghibli|levante|grecale|granturismo)\b",
 "MG": r"\bmg\s?\d|\bmg[bcf]\b|\broewe\b|\bcyberster\b",
 "Suzuki": r"\b(swift|vitara|kizashi|sx4|ignis|jimny|baleno|splash|celerio)\b",
 "Mitsubishi": r"\b(lancer|pajero|outlander|asx|colt|space\s*star|eclipse|l200|carisma)\b",
 "Opel": r"\b(astra|corsa|insignia|meriva|zafira|mokka|adam|karl|agila|antara|vectra|signum|"
         r"combo|vivaro|movano|crossland|grandland|tigra|omega|manta)\b",
}
# Marken, die sich ein Modell teilen: hier ist ein Treffer kein Widerspruch.
SHARED = [{"MINI", "BMW"}, {"Volvo", "Polestar"}, {"Jaguar Land Rover", "Rover"},
          {"Toyota / Lexus", "Subaru"}, {"Renault / Dacia", "Nissan"},
          {"Chevrolet / GM", "SsangYong"}, {"MG", "Rover"}, {"Audi", "VW"},
          {"Fiat / Lancia", "Jeep / Chrysler"}, {"Citroen / DS", "Peugeot"}]

def ok_pair(a, b):
    return any({a, b} <= s for s in SHARED)

ALL_MAKES = list(makes.VEHICLE_MAKES)

# Ein relativer Pfad legt bei SQLite eine LEERE Datenbank an, statt zu
# scheitern — der Lauf meldet dann "no such table" statt "Datei nicht
# gefunden", und im falschen Verzeichnis liegt eine 0-Byte-Datei herum.
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common
DB = sys.argv[1] if len(sys.argv) > 1 else common.db_pfad()
if not os.path.isfile(DB) or os.path.getsize(DB) == 0:
    sys.exit(f"Datenbank nicht gefunden oder leer: {DB}")
con = sqlite3.connect(DB)
rx = {m: re.compile(p, re.I) for m, p in ORACLE.items()}
bad = collections.Counter(); seen = 0
for make, des, method, src in con.execute(
        "SELECT make, designation, make_method, source_file FROM v_row_resolved "
        "WHERE designation IS NOT NULL"):
    seen += 1
    # Schreibt die Bezeichnung die zugeordnete Marke selbst aus ("MG S5 EV"), ist
    # sie belegt; der Prüfstein darf dann nicht dagegen sprechen ("S5" ist dort
    # kein Audi, sondern Teil des MG-Modellnamens).
    if makes.prefix_make(des, ALL_MAKES) == make: continue
    for oracle_make, pat in rx.items():
        if oracle_make == make or ok_pair(make, oracle_make): continue
        if pat.search(des): bad[(make, oracle_make, des, method)] += 1

print(f"{seen:,} belegte Zeilen geprüft".replace(",", "."))
if not bad:
    print("kein Widerspruch")
else:
    print(f"{sum(bad.values())} Widersprüche in {len(bad)} Bezeichnungen:")
    for (mk, om, des, meth), n in bad.most_common(40):
        print(f"  {n:5d}  als {mk:18s} / Modell von {om:18s} [{meth}]  {des[:46]}")
    # Mit Status 1 aussteigen, damit run.sh abbricht.
    #
    # Vorher endete dieses Skript immer mit 0 — auch mit Widersprüchen auf dem
    # Schirm. `run.sh` lief also weiter und schrieb dataset.json, obwohl der
    # Schritt „Prüfen" gerade Alarm geschlagen hatte. Die Kopfzeile von run.sh
    # verspricht das Gegenteil („bricht bei jedem Fehler ab, damit nie eine
    # halbe Auswertung auf die Seite geht"), und `set -euo pipefail` half
    # nicht: ohne Status ungleich null gibt es für die Shell keinen Fehler.
    #
    # Ein Widerspruch heisst: dieselbe Bezeichnung steht unter zwei Marken, und
    # eine davon ist falsch. Das gehört nicht auf ein Werkstattblatt.
    sys.exit(1)
