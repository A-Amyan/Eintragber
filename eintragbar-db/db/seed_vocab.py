#!/usr/bin/env python3
"""
Überträgt den Wortschatz aus build_payload.py in die Datenbank.

Danach sind Marken, Schreibweisen und Modellnamen Daten: eine neue Schreibweise
oder ein fehlender Modellname ist ein INSERT, keine Codeänderung. Das Skript ist
wiederholbar — es überschreibt den Wortschatz, lässt aber alles andere stehen.
"""
import sqlite3, datetime, re, sys, os

DB = os.path.join(os.path.dirname(os.path.abspath(__file__)), "eintragbar.db")

# Aus build_payload.py übernommen. priority: niedriger wird zuerst geprüft.
# Reihenfolge ist bedeutungstragend — "Marco Polo" muss vor "Polo" greifen,
# "AMG" vor "A 45", deshalb bekommt Mercedes die kleinste Zahl.
MAKE_ALIASES = [
    ("VW",                r"volkswagen|^vw\b|\bvw\b|\bvolksw"),
    ("Mercedes-Benz",     r"mercedes|daimler|\bbenz\b|^db$|\bdb\b|evobus"),
    ("BMW",               r"\bbmw\b|bayerische\s*motoren"),
    ("Audi",              r"\baudi\b|\bquattro\b"),
    ("Skoda",             r"skoda|škoda"),
    ("Seat / Cupra",      r"\bseat\b|cupra"),
    ("Opel",              r"\bopel\b|vauxhall|adam\s*opel"),
    ("Ford",              r"\bford\b"),
    ("Renault / Dacia",   r"renault|dacia"),
    ("Peugeot",           r"peugeot"),
    ("Citroen / DS",      r"citro|^ds$|\bds\s*auto"),
    ("Fiat / Lancia",     r"\bfiat\b|abarth|lancia|^fca\b|\bfca\b"),
    ("Alfa Romeo",        r"alfa"),
    ("Jeep / Chrysler",   r"\bjeep\b|chrysler|\bdodge\b|\bram\b"),
    ("Hyundai",           r"hyundai"),
    ("Kia",               r"\bkia\b"),
    ("Toyota / Lexus",    r"toyota|lexus|\btmmf\b|\btmuk\b"),
    ("Nissan",            r"nissan|infiniti"),
    ("Mazda",             r"mazda"),
    ("Honda",             r"honda"),
    ("Mitsubishi",        r"mitsubishi"),
    ("Mitsubishi",        r"^diamond$"),   # ein Anhang nennt das Logo statt der Marke
    ("Subaru",            r"subaru|fuji\s*heavy"),
    ("Suzuki",            r"suzuki"),
    ("Volvo",             r"volvo"),
    ("Jaguar Land Rover", r"land\s*rover|jaguar|range\s*rover|\bjlr\b"),
    ("Porsche",           r"porsche"),
    ("MINI",              r"\bmini\b"),
    ("smart",             r"\bsmart\b"),
    ("Tesla",             r"tesla"),
    ("MG",                r"\bmg\b|\bsaic\b|morris\s*gar"),
    ("Chevrolet / GM",    r"chevrolet|daewoo|general\s*motors|\bgm\b"),
    ("BYD",               r"\bbyd\b"),
    ("Iveco",             r"iveco"),
    ("MAN",               r"\bman\b(?!u)"),
    ("NIO",               r"\bnio\b"),
    ("Polestar",          r"polestar"),
    ("Cadillac",          r"\bcadillac\b"),
    ("Maserati",          r"maserati"),
    ("SsangYong",         r"\bssangyong\b|\bkgm\b"),
    ("Isuzu",             r"\bisuzu\b"),
    ("Chery",             r"\bchery\b|omoda|jaecoo"),
    ("Geely / Lynk&Co",   r"\blynk\b|geely"),
    ("GWM / Ora",         r"\bora\b|great\s*wall|\bgwm\b|\bwey\b"),
    ("VinFast",           r"\bvinfast\b"),
    ("Maxus",             r"\bmaxus\b|\bldv\b"),
    ("SAAB",              r"\bsaab\b"),
    ("Daihatsu",          r"\bdaihatsu\b"),
    ("LEVC",              r"\blevc\b|london\s*electric"),
    ("Aiways",            r"\baiways\b|\bjiangling\b"),
]

# Modellnamen. priority staffelt die Prüfung: Mercedes vor VW, damit
# "Marco Polo" nicht als Polo gelesen wird; MG vor Audi, damit "MG S5 EV"
# kein S5 wird. Innerhalb einer Stufe ist die Reihenfolge gleichgültig.
MODEL_PATTERNS = [
    (10, "Mercedes-Benz",
     r"\bamg\b|klasse|\beq[a-z]\b|\bsl[kc]\b|\bgl[abcekse]\b|\bcl[aes]\b|"
     r"\bml\s*\d|\bmarco\s*polo\b|\bvito\b|\bsprinter\b|\bcitan\b|\bviano\b|\bmaybach\b"),
    (10, "MG",            r"\bmg\b|\bmg\s?\d\b|\bmg[bcf]\b|\bmarvel\b|\bcyberster\b|\bzs\s?ev\b"),
    (10, "Maserati",      r"\bquattroporte\b|\bghibli\b|\blevante\b|\bgrecale\b|\bgranturismo\b"),
    (20, "BMW",           r"\b\d\s*er\s*reihe\b|\bx[1-7]\b|\bi[34578]\b|\bz4\b|\bix[13]\b"),
    (20, "Volvo",         r"\bxc\d{2}\b|\b[sv][4-9]0\b|\bc30\b|\bc40\b|\bex\d{2}\b|\bec\d{2}\b"),
    (30, "Audi",
     r"\b(?:rs\s?)?[as]\s?[3-8]\b|\b(?:rs\s?)?s?q[2-8]\b|\btts?\b|\brs\s?[3-8]\b|"
     r"\be-tron\b|\ballroad\b"),
    (30, "VW",
     r"\bgolf\b|\bpassat\b|\bjetta\b|\bbeetle\b|\btiguan\b|\btouran\b|\bt-roc\b|"
     r"\bt-cross\b|\bcaddy\b|\barteon\b|\bscirocco\b|\beos\b|\bid\.?\s?\d\b|"
     r"\btouareg\b|\bsharan\b|\bamarok\b|\bpolo\b|\bbora\b|\blupo\b|\bphaeton\b|"
     r"\bcrafter\b|\bmultivan\b|\btransporter\b"),
    (30, "Seat / Cupra",
     r"\baltea\b|\btoledo\b|\bleon\b|\bfreetrack\b|\bx-perience\b|\bateca\b|\bexeo\b|"
     r"\btarraco\b|\bformentor\b|\bborn\b|\bibiza\b|\barona\b|\balhambra\b|"
     r"\bterramar\b|\btavascan\b|\bcordoba\b|\braval\b"),
    (30, "Skoda",
     r"\boctavia\b|\bfabia\b|\bsuperb\b|\byeti\b|\bkodiaq\b|\bkaroq\b|\benyaq\b|"
     r"\belroq\b|\bscala\b|\bkamiq\b|\brapid\b|\bcitigo\b|\broomster\b|\bfelicia\b|"
     r"\bpraktik\b"),
    (30, "Ford",
     r"\bfocus\b|\bgalaxy\b|\bs-max\b|\bc-max\b|\bmondeo\b|\bedge\b|\bpuma\b|"
     r"\btransit\b|\btourneo\b|\bexplorer\b|\bcapri\b|\bkuga\b|\bfiesta\b|"
     r"\bmustang\b|\branger\b|\becosport\b|\bb-max\b|\bescort\b|\bprobe\b|\bmaverick\b|"
     r"\bescape\b"),
    (40, "Hyundai",
     r"\bi\s?[12345]0\b|\bix\d{2}\b|\bkona\b|\bkauai\b|\btucson\b|\bsanta\s*fe\b|"
     r"\belantra\b|\bveloster\b|\bnexo\b|\bioniq\d?\b|\bxg\d{3}\b|\bgetz\b|\baccent\b|"
     r"\bterracan\b|\bsonata\b|\bbayon\b|\btrajet\b|\bgalloper\b|\bgrandeur\b"),
    (40, "Kia",
     r"\bvenga\b|\bsoul\b|\bcarens\b|\brondo\b|\bniro\b|\boptima\b|\bsorento\b|"
     r"\bsportage\b|\bcee'?d\b|\bceed\b|\bpicanto\b|\brio\b|\bstonic\b|\bxceed\b|"
     r"\bproceed\b|\bstinger\b|\bev[2-9]\b|\bcarnival\b|\bmagentis\b|\bmohave\b|"
     r"\bopirus\b|\bk4\b"),
    (40, "Toyota / Lexus",
     r"\bauris\b|\bproace\b|\byaris\b|\bcorolla\b|\bavensis\b|\brav\s?4\b|\bprius\b|"
     r"\baygo\b|\bhilux\b|\bverso\b|\bcamry\b|\bc-hr\b|\bland\s*cruiser\b|\bsupra\b|"
     r"\bbz4x\b|\bcarina\b|\bcelica\b|\bprevia\b|\bmr2\b|\burban\s*cruiser\b|"
     r"\bhighlander\b|\bgr\s?86\b|\bgt86\b"),
    (40, "Jaguar Land Rover",
     r"\bdiscovery\b|\bfreelander\b|\bdefender\b|\bevoque\b|\bvelar\b|"
     r"\brange\s*rover\b|\b[efi]-pace\b|\bxf\b|\bxe\b|\bxj\b"),
    (40, "Jeep / Chrysler",
     r"\bcaliber\b|\bcompass\b|\bpatriot\b|\bsebring\b|\bavenger\b|\bflavia\b|"
     r"\bwrangler\b|\bcherokee\b|\brenegade\b|\bvoyager\b|\b300c\b|\bpt\s*cruiser\b|"
     r"\bnitro\b|\bjourney\b|\bgladiator\b"),
    (40, "Mitsubishi",
     r"\blancer\b|\bpajero\b|\boutlander\b|\basx\b|\bcolt\b|\bspace\s*star\b|"
     r"\beclipse\b|\bl200\b|\bgrandis\b|\bcarisma\b"),
    (40, "Suzuki",
     r"\bswift\b|\bvitara\b|\bkizashi\b|\bsx4\b|\bignis\b|\bjimny\b|\bbaleno\b|"
     r"\bsplash\b|\bcelerio\b|\bacross\b|\bswace\b"),
    (40, "Porsche",  r"\bmacan\b|\bcayenne\b|\bpanamera\b|\btaycan\b|\bboxster\b|\bcayman\b"),
    (40, "MINI",     r"\bcountryman\b|\bclubman\b|\bcooper\b|\bpaceman\b|\baceman\b"),
    (40, "Alfa Romeo",
     r"\btonale\b|\bgiulia\b|\bgiulietta\b|\bstelvio\b|\bmito\b|\bbrera\b|\bjunior\b"),
    (40, "BYD",      r"\bdolphin\b|\batto\b|\bseal\b|\bsealion\b|\btang\b|\bsong\b"),
    (40, "Citroen / DS",
     r"\bc-crosser\b|\bberlingo\b|\bjumpy\b|\bjumper\b|\bc-zero\b|\bc-elysee\b|"
     r"\bspacetourer\b|\bxsara\b|\bsaxo\b|\bnemo\b|\bc[1-8]\s*(?:picasso|aircross)\b|"
     r"\bds\s?\d\b"),
    (40, "Peugeot",
     r"\bpartner\b|\bexpert\b|\bboxer\b|\brifter\b|\btraveller\b|"
     r"\b(?:10[678]|20[5678]|30[6789]|40[5678]|508|60[57]|1007|2008|3008|4007|4008|5008)\b"),
    (40, "Renault / Dacia",
     r"\bclio\b|\bmegane\b|\bscenic\b|\bkangoo\b|\blaguna\b|\btwingo\b|\bcaptur\b|"
     r"\bkadjar\b|\bzoe\b|\btalisman\b|\bespace\b|\btrafic\b|\bmaster\b|\bduster\b|"
     r"\bsandero\b|\blogan\b|\bjogger\b|\bspring\b|\barkana\b|\baustral\b|\bmodus\b|"
     r"\bfluence\b|\bkoleos\b|\blodgy\b|\bdokker\b|\bbigster\b"),
    (40, "Opel",
     r"\bastra\b|\bcorsa\b|\binsignia\b|\bmeriva\b|\bzafira\b|\bmokka\b|\badam\b|"
     r"\bkarl\b|\bagila\b|\bantara\b|\bvectra\b|\bsignum\b|\bcombo\b|\bvivaro\b|"
     r"\bmovano\b|\bcrossland\b|\bgrandland\b|\bampera\b|\btigra\b|\bomega\b|"
     r"\bfrontera\b|\bcampo\b"),
    (40, "Fiat / Lancia",
     r"\bpunto\b|\bpanda\b|\btipo\b|\bdoblo\b|\bducato\b|\bbravo\b|\bstilo\b|"
     r"\bcroma\b|\bsedici\b|\bqubo\b|\bfiorino\b|\bfreemont\b|\bmultipla\b|"
     r"\bypsilon\b|\bmusa\b|\bphedra\b"),
    (40, "Nissan",
     r"\bqashqai\b|\bjuke\b|\bmicra\b|\bx-trail\b|\bnavara\b|\bprimera\b|\balmera\b|"
     r"\bpathfinder\b|\bmurano\b|\bleaf\b|\bariya\b|\bpulsar\b|\bnv[23]00\b|"
     r"\bkubistar\b|\binterstar\b|\btownstar\b|\bmaxima\b|\b200sx\b|\bqx\d{2}\b|"
     r"\bq[356]0\b"),
    (40, "Mazda",   r"\bcx-\d\b|\bmx-\d\b|\brx-8\b"),
    (40, "Honda",
     r"\bcivic\b|\bjazz\b|\bcr-v\b|\bhr-v\b|\baccord\b|\binsight\b|\bstream\b|"
     r"\bfr-v\b|\blegend\b"),
    (40, "Subaru",
     r"\bimpreza\b|\bforester\b|\blegacy\b|\boutback\b|\blevorg\b|\btribeca\b|"
     r"\bjusty\b|\bbrz\b|\bsolterra\b"),
    (40, "Chevrolet / GM",
     r"\baveo\b|\bcruze\b|\bcaptiva\b|\bspark\b|\borlando\b|\btrax\b|\bmatiz\b|"
     r"\blacetti\b|\bkalos\b|\bnubira\b|\bepica\b|\bleganza\b|\bmalibu\b"),
    (40, "SsangYong",
     r"\bkorando\b|\brexton\b|\btivoli\b|\bactyon\b|\bmusso\b|\brodius\b|\btorres\b"),
    (40, "Daihatsu", r"\bterios\b|\bcuore\b|\bsirion\b|\bmateria\b|\bcopen\b"),
    (40, "Tesla",    r"\bmodel\s*[3sxy]\b"),
    (40, "Polestar", r"\bpolestar\s*\d\b"),
    (40, "smart",    r"\bfortwo\b|\bforfour\b"),
    (40, "Aiways",   r"\bu5\b"),
    (40, "LEVC",     r"\btx\b"),
]

NON_MAKES = [
    (r"^(ad\s*vimotion|vimotion)$",          "Felgenhersteller, kein Fahrzeughersteller"),
    (r"^alcar$",                             "Felgenhersteller"),
    (r"^(stellantis|psa|groupe\s*psa|fca)$", "Konzernname, keine Fahrzeugmarke"),
]


def main():
    now = datetime.datetime.now().isoformat(timespec="seconds")
    con = sqlite3.connect(DB)
    con.execute("PRAGMA foreign_keys = ON")
    cur = con.cursor()

    # Marken: niemals löschen — row_make und Overrides zeigen darauf.
    names = {n for n, _ in MAKE_ALIASES} | {n for _, n, _ in MODEL_PATTERNS}
    for n in sorted(names):
        cur.execute("INSERT OR IGNORE INTO make(name, sort_name) VALUES (?,?)",
                    (n, re.sub(r"[^a-z0-9]", "", n.lower())))
    ids = {n: i for i, n in cur.execute("SELECT id, name FROM make")}

    # Wortschatz: wird ersetzt, damit das Skript wiederholbar bleibt.
    cur.execute("DELETE FROM make_alias")
    cur.execute("DELETE FROM model_pattern")
    cur.execute("DELETE FROM non_make")

    for i, (name, pat) in enumerate(MAKE_ALIASES):
        try:
            re.compile(pat)
        except re.error as e:
            sys.exit(f"Ungültiges Muster für {name}: {pat} ({e})")
        cur.execute("INSERT INTO make_alias(make_id, pattern, priority) VALUES (?,?,?)",
                    (ids[name], pat, i))
    for prio, name, pat in MODEL_PATTERNS:
        try:
            re.compile(pat)
        except re.error as e:
            sys.exit(f"Ungültiges Modellmuster für {name}: {pat} ({e})")
        cur.execute("INSERT INTO model_pattern(make_id, pattern, priority) VALUES (?,?,?)",
                    (ids[name], pat, prio))
    for pat, note in NON_MAKES:
        cur.execute("INSERT INTO non_make(pattern, note) VALUES (?,?)", (pat, note))

    con.commit()
    for label, q in (("Marken", "SELECT COUNT(*) FROM make"),
                     ("Schreibweisen", "SELECT COUNT(*) FROM make_alias"),
                     ("Modellmuster", "SELECT COUNT(*) FROM model_pattern"),
                     ("Nicht-Marken", "SELECT COUNT(*) FROM non_make")):
        print(f"{label:16s} {cur.execute(q).fetchone()[0]}")
    con.close()


if __name__ == "__main__":
    main()
