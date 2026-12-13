#!/usr/bin/env python3
"""Das Markenverzeichnis — die einzige Stelle, an der Schreibweisen auf eine Marke
abgebildet werden.

Es gibt genau zwei Arten von Einträgen:

  VEHICLE_MAKES  Fahrzeughersteller. Jeder Eintrag nennt den Anzeigenamen und die
                 Schreibweisen, unter denen er in den Gutachten vorkommt.
  NON_VEHICLE    Namen, die in der Herstellerspalte stehen, aber kein Fahrzeug
                 bezeichnen: der Radhersteller selbst, Konzernnamen, Auftrags-
                 fertiger, Logonamen. Sie werden erkannt und als solche abgelegt,
                 nicht stillschweigend als Marke verbucht.

Hier stehen keine Modellnamen. Ein Modellname sagt nichts darüber aus, was in der
Herstellerspalte eines Gutachtens steht; aus Modellnamen auf die Marke zu schliessen
war der Fehler, den diese Datenbank ersetzt.
"""
import re, unicodedata

def norm(s):
    """Eine Schreibweise auf ihre Vergleichsform bringen."""
    if not s: return ""
    s = unicodedata.normalize("NFKD", str(s))
    s = "".join(c for c in s if not unicodedata.combining(c))
    s = s.replace("ß", "ss")
    return re.sub(r"[^a-z0-9]+", "", s.lower())

# Anzeigename -> Schreibweisen aus den Dokumenten.
VEHICLE_MAKES = {
    "VW":                 ["VW", "VOLKSWAGEN", "Volkswagen AG", "VOLKSWAGEN AG",
                           "VW Nutzfahrzeuge", "Volkswagen Nutzfahrzeuge", "VWN",
                           "VOLKSWAGEN SACHSEN", "VOLKSWAGEN BRATISLAVA"],
    "Audi":               ["AUDI", "AUDI AG", "QUATTRO GmbH", "Audi Hungaria",
                           "AUDI HUNGARIA MOTOR", "AUDI BRUSSELS"],
    "Skoda":              ["SKODA", "ŠKODA", "SKODA AUTO", "ŠKODA AUTO a.s."],
    "Seat / Cupra":       ["SEAT", "SEAT S.A.", "SEAT, S.A.", "CUPRA"],
    "Porsche":            ["PORSCHE", "Dr. Ing. h.c. F. Porsche AG", "PORSCHE AG"],
    "Mercedes-Benz":      ["MERCEDES", "MERCEDES-BENZ", "MERCEDES BENZ", "DAIMLER",
                           "DAIMLER AG", "Daimler Truck", "DB", "EVOBUS",
                           "Mercedes-Benz Group", "MERCEDES-AMG", "MAYBACH",
                           "DAIMLER BENZ", "DAIMLER BENZ AG", "DAIMLER-BENZ"],
    "BMW":                ["BMW", "Bayerische Motoren Werke", "BMW AG", "BMW M GmbH"],
    "MINI":               ["MINI", "MINI (BMW)"],
    "smart":              ["SMART", "smart"],
    "Opel":               ["OPEL", "ADAM OPEL", "Adam Opel AG", "VAUXHALL",
                           "OPEL AUTOMOBILE GMBH"],
    "Ford":               ["FORD", "FORD-WERKE", "Ford Werke GmbH", "FORD MOTOR CO",
                           "FORD OTOSAN"],
    "Renault / Dacia":    ["RENAULT", "RENAULT s.a.s.", "DACIA", "AUTOMOBILE DACIA"],
    "Nissan":             ["NISSAN", "NISSAN MOTOR", "INFINITI"],
    "Peugeot":            ["PEUGEOT", "AUTOMOBILES PEUGEOT"],
    "Citroen / DS":       ["CITROEN", "CITROËN", "AUTOMOBILES CITROEN", "DS",
                           "DS AUTOMOBILES"],
    "Fiat / Lancia":      ["FIAT", "FIAT GROUP", "ABARTH", "LANCIA",
                           "FIAT CHRYSLER AUTOMOBILES"],
    "Alfa Romeo":         ["ALFA ROMEO", "ALFA"],
    "Jeep / Chrysler":    ["JEEP", "CHRYSLER", "CHRYSLER (USA)", "DODGE", "RAM"],
    "Hyundai":            ["HYUNDAI", "Hyundai Motor Company", "HYUNDAI Motor Company",
                           "HYUNDAI MOTOR (CZ)", "HYUNDAI MOTOR EUROPE",
                           "HYUNDAI ASSAN", "HYUNDAI MOTOR INDIA"],
    "Kia":                ["KIA", "KIA MOTORS", "KIA MOTORS (SK)", "KIA MOTORS SLOVAKIA",
                           "KIA CORPORATION"],
    "Toyota / Lexus":     ["TOYOTA", "TOYOTA MOTOR", "TMMF", "TMUK", "TMMT",
                           "Toyota Motor Europe", "LEXUS", "DAIHATSU (Toyota)"],
    "Mazda":              ["MAZDA", "Mazda Motor Corporation",
                           "Mazda Motor Logistics Europe"],
    "Honda":              ["HONDA", "HONDA MOTOR", "Honda of the UK Manufacturing"],
    "Mitsubishi":         ["MITSUBISHI", "MITSUBISHI MOTORS", "MMC", "DIAMOND"],
    # „FUJI HEAVY IND.(J)" steht so in den Blocküberschriften der Oxigin-Anlagen;
    # Fuji Heavy Industries ist der frühere Name von Subaru.
    "Subaru":             ["SUBARU", "FUJI HEAVY", "Fuji Heavy Industries",
                           "FUJI HEAVY IND.", "FUJI HEAVY IND.(J)"],
    "Suzuki":             ["SUZUKI", "SUZUKI MOTOR", "MAGYAR SUZUKI"],
    "Daihatsu":           ["DAIHATSU"],
    "Volvo":              ["VOLVO", "VOLVO CAR", "Volvo Car Corporation"],
    "Polestar":           ["POLESTAR"],
    "Jaguar Land Rover":  ["JAGUAR", "LAND ROVER", "RANGE ROVER", "JLR",
                           "Jaguar Land Rover Limited"],
    "SAAB":               ["SAAB", "SAAB AUTOMOBILE"],
    "Cadillac":           ["CADILLAC"],
    "Chevrolet / GM":     ["CHEVROLET", "DAEWOO", "GENERAL MOTORS", "GM",
                           "GM DAEWOO", "CHEVROLET KOREA", "GM KOREA", "DAEWOO-FSO",
                           "FSO"],
    "Tesla":              ["TESLA", "TESLA MOTORS"],
    "MG":                 ["MG", "MG MOTOR", "SAIC", "SAIC MOTOR", "MORRIS GARAGES",
                           "ROEWE"],
    "BYD":                ["BYD", "BYD AUTO"],
    "NIO":                ["NIO"],
    "Chery":              ["CHERY", "OMODA", "JAECOO"],
    "Geely / Lynk&Co":    ["GEELY", "LYNK", "LYNK & CO", "LYNK&CO"],
    "GWM / Ora":          ["GREAT WALL", "GWM", "ORA", "WEY", "HAVAL"],
    "Maxus":              ["MAXUS", "LDV", "SAIC MAXUS"],
    "VinFast":            ["VINFAST"],
    "Aiways":             ["AIWAYS", "JIANGLING", "JMC"],
    "SsangYong":          ["SSANGYONG", "KGM", "KG Mobility"],
    "Isuzu":              ["ISUZU"],
    "Maserati":           ["MASERATI", "MASERATI S.p.A."],
    "Iveco":              ["IVECO"],
    "MAN":                ["MAN", "MAN Truck & Bus"],
    "LEVC":               ["LEVC", "LONDON ELECTRIC VEHICLE COMPANY", "LONDON TAXI"],
    "Lotus":              ["LOTUS", "GROUP LOTUS"],
    "Ferrari":            ["FERRARI"],
    "Lamborghini":        ["LAMBORGHINI", "Automobili Lamborghini"],
    "Bentley":            ["BENTLEY", "BENTLEY MOTORS"],
    "Rolls-Royce":        ["ROLLS-ROYCE", "ROLLS ROYCE"],
    "Aston Martin":       ["ASTON MARTIN"],
    "Rover":              ["ROVER", "MG ROVER", "AUSTIN ROVER"],
}

# Namen, die kein Fahrzeug bezeichnen. kind sagt, was sie stattdessen sind.
NON_VEHICLE = {
    "wheelmaker": ["AD VIMOTION", "AD VIMOTION GmbH", "VIMOTION", "ALCAR",
                   "ALCAR WHEELS", "ALCAR HOLDING", "OXIGIN", "CARMANI", "AEZ",
                   "DOTZ", "DEZENT", "ALCAR STAHLRAD"],
    "group":      ["STELLANTIS", "PSA", "GROUPE PSA", "PSA GROUPE", "FCA",
                   "PEUGEOT CITROEN", "PSA PEUGEOT CITROEN",
                   "FCA ITALY", "VW KONZERN", "VOLKSWAGEN KONZERN",
                   "VOLKSWAGEN GROUP", "RENAULT NISSAN", "HYUNDAI-KIA"],
}

# Rechtsformen und Ortszusätze, die beim Vergleich wegfallen dürfen.
_SUFFIX = re.compile(
    r"\b(ag|se|gmbh|co|kg|kgaa|mbh|inc|llc|ltd|plc|bv|nv|sa|sas|spa|srl|as|a\.s|"
    r"holding|group|gruppe|konzern|motor|motors|motoren|company|corporation|corp|"
    r"europe|european|deutschland|germany|austria|hungaria|espana|italia|france|"
    r"polska|slovakia|slovenia|turkiye|usa|uk|cz|sk|pl|hu|automobile|automobiles|"
    r"automotive|werke|werk|vertrieb|manufacturing|industries|nutzfahrzeuge|"
    r"international|korea|japan|limited|ireland|belgium|portugal|romania|"
    r"brasil|mexico|china|india|nederland|sverige|norge|suisse|schweiz)\b\.?"
    r"|\bs\.\s*a\.?|\ba\.\s*s\.?|\bs\.\s*p\.\s*a\.?",
    re.I)

_PAREN = re.compile(r"\(([^)]{1,12})\)")

def strip_suffix(s):
    """Rechtsformen, Orts- und Länderzusätze entfernen. "DAIMLER (D)" und
    "Daimler AG" müssen auf denselben Eintrag treffen."""
    s = _PAREN.sub(" ", s or "")
    return re.sub(r"\s+", " ", _SUFFIX.sub(" ", s)).strip(" .,-")


def alias_table():
    """Alle Schreibweisen als {norm: (raw, canonical_or_None, kind)}.

    Neben der vollen Schreibweise wird auch die um Rechtsformen gekürzte Form
    eingetragen, damit "VOLKSWAGEN AG" und "Volkswagen" denselben Eintrag treffen.
    """
    out = {}
    def put(raw, canonical, kind):
        for form in (raw, strip_suffix(raw)):
            n = norm(form)
            if n and n not in out:
                out[n] = (raw, canonical, kind)
    for canonical, aliases in VEHICLE_MAKES.items():
        put(canonical, canonical, "vehicle")
        for a in aliases:
            put(a, canonical, "vehicle")
    for kind, names in NON_VEHICLE.items():
        for a in names:
            put(a, None, kind)
    return out


def split_names(raw):
    """Eine Herstellerzelle in ihre einzelnen Namen zerlegen, in Reihenfolge.

    Die Gutachten trennen mit Komma, Semikolon, Schrägstrich oder "und". Ein Punkt
    trennt nicht: "SEAT, S.A." ist ein Name, nicht zwei.
    """
    if not raw: return []
    if isinstance(raw, (list, tuple)):
        parts = []
        for item in raw: parts += split_names(item)
        return parts
    s = str(raw)
    # "S.A." und "a.s." vor dem Trennen schützen
    s = re.sub(r"\bS\.\s*A\.", "S.A.", s, flags=re.I)
    parts = re.split(r"\s*[,;/]\s*|\s+und\s+|\s*&\s*", s)
    out, seen = [], set()
    for p in parts:
        p = re.sub(r"\s+", " ", p).strip(" .,-")
        if not p: continue
        # "SEAT" und "SEAT, S.A." sind dieselbe Nennung; der Rest einer zerlegten
        # Firmierung ("S.A.", "AG") ist für sich kein Name.
        if not strip_suffix(p) and not norm(p) in ALIASES: continue
        k = norm(p)
        if k in seen: continue
        seen.add(k); out.append(p)
    return out

ALIASES = alias_table()

def lookup(name):
    """(canonical, kind) für eine Schreibweise; (None, 'unknown') wenn unbekannt."""
    for form in (name, strip_suffix(name or "")):
        hit = ALIASES.get(norm(form))
        if hit: return hit[1], hit[2]
    return None, "unknown"


def tokens(s):
    return [t for t in re.split(r"[^0-9A-Za-zÄÖÜäöüß]+", s or "") if t]


def prefix_make(designation, candidates):
    """Die Marke, mit der eine Verkaufsbezeichnung beginnt.

    Verglichen wird wortweise, nicht als Zeichenkette: der Opel MANTA darf nicht
    als MAN gelesen werden, die Bezeichnung "DSG" nicht als DS. Ein Markenwort
    unmittelbar gefolgt von einer Zahl zählt dagegen als dieselbe Nennung, denn
    so schreiben die Gutachten die Modellreihen: "MG4", "MG5".

    "FORD MONDEO" ist ein Beleg; "MONDEO" allein ist keiner.
    """
    tk = [norm(t) for t in tokens(designation)]
    if not tk: return None
    best = None
    for canonical in candidates:
        for alias in [canonical] + VEHICLE_MAKES.get(canonical, []):
            at = [norm(t) for t in tokens(alias)]
            at = [t for t in at if t]
            if not at or len(at) > len(tk): continue
            if any(len(t) < 2 for t in at): continue
            if tk[:len(at)] == at:
                hit = len(at) * 10
            elif (len(at) == 1 and len(tk) >= 1 and
                  re.fullmatch(re.escape(at[0]) + r"\d+", tk[0])):
                hit = 5          # "MG4" ist MG; zählt schwächer als ein ganzes Wort
            else:
                continue
            score = (hit, sum(len(t) for t in at))
            if best is None or score > best[1]: best = (canonical, score)
    return best[0] if best else None
