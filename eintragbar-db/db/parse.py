#!/usr/bin/env python3
"""Lesehilfen für die Gutachten-Rohdaten.

Aus dem früheren Einzelskript übernommen und am ganzen Korpus erprobt: Reifen- und
Felgenmaße, Lochkreise, Leistungsangaben, die Erkennung von Auflagen-Codes und die
Einordnung einer Auflage danach, WAS ZU TUN IST.

Sie gehören hierher, weil Loader und Export dieselbe Lesart brauchen müssen. Was
eine Auflage bedeutet, darf nicht davon abhängen, welches Skript sie anfasst.
"""
import json, re, collections

# ------------------------------------------------------------------ small utils
def clean(s):
    return re.sub(r"\s+", " ", str(s)).strip() if s not in (None, "") else ""

def norm_code(c):
    if c is None: return None
    if isinstance(c, dict): c = c.get("code") or c.get("value") or c.get("id")
    c = re.sub(r"[^\w]", "", str(c)).upper()
    return c or None

def as_list(v):
    if v is None: return []
    if isinstance(v, list):
        out = []
        for x in v:
            if isinstance(x, dict):
                x = x.get("value") or x.get("name") or x.get("code") or ""
            x = clean(x)
            if x: out.append(x)
        return out
    s = clean(v)
    return [s] if s else []

def fnum(x):
    if x in (None, ""): return None
    m = re.search(r"-?\d+(?:[.,]\d+)?", str(x))
    if not m: return None
    try: return float(m.group(0).replace(",", "."))
    except Exception: return None

def inum(x):
    v = fnum(x)
    return int(round(v)) if v is not None else None

# ------------------------------------------------------------------ parsing bits
TYRE_RE = re.compile(r"(\d{3})\s*/\s*(\d{2})\s*[RZ]{0,2}\s*(\d{2})", re.I)
def tyre_parts(s):
    if not s: return (None, None, None)
    m = TYRE_RE.search(str(s).replace(" ", ""))
    return (int(m.group(1)), int(m.group(2)), int(m.group(3))) if m else (None, None, None)

# "8 J X 18 EH2+"  "6 1/2 J X 16 H2"  "8,5Jx20H2"
SIZE_RE = re.compile(r"(\d+)\s*(?:(\d)\s*/\s*(\d)|[.,](\d))?\s*J?\s*[xX×]\s*(\d+(?:[.,]\d+)?)")
def rim_parts(raw):
    s = clean(raw)
    if not s: return (None, None, "")
    m = SIZE_RE.search(s)
    if not m: return (None, None, s)
    w = float(m.group(1))
    if m.group(2) and m.group(3):
        try: w += float(m.group(2)) / float(m.group(3))
        except Exception: pass
    elif m.group(4):
        w = float(f"{m.group(1)}.{m.group(4)}")
    d = float(m.group(5).replace(",", "."))
    return (round(w, 2), d, s)

def lk_norm(raw):
    s = clean(raw)
    if not s: return ""
    # forms seen: "114.3/5", "112/5", "5/114,3/60,1", "5x112"
    nums = [n.replace(",", ".") for n in re.findall(r"\d+(?:[.,]\d+)?", s)]
    if len(nums) >= 2:
        a, b = float(nums[0]), float(nums[1])
        holes, pcd = (a, b) if a < 12 else (b, a)
        if holes < 12 and pcd >= 90:
            p = f"{pcd:.1f}".rstrip("0").rstrip(".")
            return f"{int(holes)}x{p}"
    return s

# ------------------------------------------------------------------ taxonomy
# What the reader actually has to DO. Ordered — first match wins.
# `cat` is the extractor's own category string (freeform), `t` the German text.
RULES = [
    # An outright exclusion for certain vehicle builds (brake size, engine, equipment).
    # Checked first: this is a fitment FAIL condition, not a task, and it is the single
    # most expensive thing for a retailer to miss.
    ("exclusion", r"^prohibition$|^exclusion$|brake_exclusion|vehicle_compatibility|"
                  r"axle_restriction|tire_size_restriction|incompatib",
                  r"verwendung\s+der\s+räder\s+ist\s+.{0,40}nicht\s+zulässig|"
                  r"nicht\s+zulässig\s+an\s+fahrzeug|"
                  r"ist\s+nicht\s+zulässig\s+(an|bei|für)\s+fahrzeug|"
                  r"an\s+fahrzeugausführungen\s+mit.{0,80}nicht\s+zulässig"),
    # The rest of the car must stay in series condition.
    ("stock",    r"^chassis$|series_condition|serienstand|unmodified",
                 r"müssen.{0,60}dem\s+serienstand\s+entsprechen|serienzustand|"
                 r"serienmäßigen\s+zustand"),
    ("bodywork", r"wheel_well|wheel_arch|wheel_cover|wheel_covering|bodywork|body_mod|"
                 r"fender|fender_|liner|flare|clearance|freigäng|radabdeck|radhaus|"
                 r"kotflüg|kotflug|mud_flap|trim|cut",
                 r"radabdeckung|radhaus|kotflügel|kotflugel|innenkotflügel|ausstellen|"
                 r"bördel|boerdel|heckschürze|frontschürze|schürze|verbreiter|"
                 r"nacharbeit|abschneid|dauerhaft\s+befestigten\s+karosserieteil|"
                 r"freigängigkeit\s+der\s+rad|karosserie.{0,20}(ändern|anpass|bearbeit)"),
    ("tpms",     r"tpms|tire_pressure|pressure_monitoring|tire_monitoring|sensor",
                 r"reifendruckkontroll|rdks|luftdruckkontroll|tpms|drucksensor"),
    ("brakes",   r"brake",
                 r"bremssattel|bremsscheibendurchmesser|bremsscheibe|bremsanlage"),
    ("hardware", r"fasten|centering|centring|valve|balanc|wheel_bolt|nut|cap|ring|"
                 r"spacer|hub|accessor",
                 r"zentrierring|nabenkappe|radschraub|radmutter|radbolzen|zentrierstift|"
                 r"distanzscheib|spurplat|ventil\b|gummiventil|metallschraubventil|"
                 r"klebegewicht|auswucht|anzugsmoment|befestigungsteil|schaftlänge"),
    ("tyres",    r"tire|tyre|reifen|snow|chain|speed|load_limit|axle_load|rim_combination",
                 r"schneekett|winterreif|m\+s\b|ganzjahres|schlauchlos|reifenfabrikat|"
                 r"reifentyp|höchstgeschwindigkeit|geschwindigkeitsbegrenz|km/h|"
                 r"tragfähigkeit|traglast|achslast|lastindex|reifengröße|reifenbreite"),
    ("paperwork", r"inspection|approval|documentation|registration|abnahme|report",
                 r"abnahme|begutachtung|§\s*19|§\s*21|eintrag|technischen\s+dienst|"
                 r"sachverständ|prüfingenieur|prüfer\b|fahrzeugpapier|teilegutachten\s+ist"),
]
LABEL = {
    "exclusion": "Not permitted on some builds",
    "bodywork":  "Body modification",
    "brakes":    "Brake clearance",
    "tpms":      "Tyre-pressure system",
    "hardware":  "Specific parts required",
    "tyres":     "Tyre restriction",
    "stock":     "Rest of car must be standard",
    "paperwork": "Inspection / paperwork",
    "info":      "Note",
    "unknown":   "Not yet read",
}
ORDER = ["exclusion", "bodywork", "brakes", "tpms", "hardware", "tyres",
         "stock", "paperwork", "info", "unknown"]
def classify(text, cat):
    c = (cat or "").lower()
    t = (text or "").lower()
    for kind, cat_rx, txt_rx in RULES:
        if re.search(cat_rx, c) or re.search(txt_rx, t):
            return kind
    return "info"

def is_code(tok):
    """A condition code is a short alphanumeric token (11A, 24J, 721, A01, K1a, DC8).
    The extractor sometimes drops a body style, a drive type or a torque value into the
    same column; those are facts about the vehicle line, not conditions, and letting them
    into the code dictionary both pollutes it and drags the row into 'unreadable'."""
    if not tok or len(tok) > 4: return False
    if len(tok) > 3 and not any(ch.isdigit() for ch in tok): return False
    return True

NOT_RE = re.compile(r"^(nicht|ohne|kein)", re.I)
TORQUE_RE = re.compile(r"\d+\s*nm|anzugsmoment", re.I)

def kw_of(r):
    lo = fnum(r.get("power_kw_min") or r.get("power_kw_from"))
    hi = fnum(r.get("power_kw_max") or r.get("power_kw_to"))
    if lo is None and hi is None:
        raw = r.get("power_kw_raw") or r.get("power_kw")
        nums = re.findall(r"\d+(?:[.,]\d+)?", str(raw or ""))
        if nums:
            lo = float(nums[0].replace(",", "."))
            hi = float(nums[-1].replace(",", "."))
    f = lambda x: int(round(x)) if x is not None else None
    return [f(lo), f(hi)]

# ------------------------------------------------------------------ Betriebserlaubnis
# Die EG-Typgenehmigungsnummer, wie sie in Feld K der Zulassungsbescheinigung Teil I
# steht und wie die Gutachten sie in der Spalte "Betriebserlaubnis" führen:
#
#     e1 * 2007/46 * 0490 * 02
#     ^^   ^^^^^^^   ^^^^   ^^
#     |    |         |      Nachtrag (Änderungsstand)
#     |    |         laufende Nummer
#     |    Richtlinie / Verordnung
#     Land der erteilenden Behörde (e1 = Deutschland)
#
# Die Gutachten kürzen den Nachtrag fast immer ab ("*..") oder geben eine Spanne
# an ("*00-19", "*14-.."). Die Grundnummer — die ersten drei Teile — ist daher der
# Schlüssel, nach dem gesucht wird; der Nachtrag grenzt zusätzlich ein, wo er
# angegeben ist. Eine Zeile ohne Nachtragsangabe gilt für jeden Nachtrag.
APPROVAL_RE = re.compile(
    r"^\s*(?:(e\d{1,2})|(DE|D))\s*\*\s*([0-9]{2,4}\s*/\s*[0-9]{2,3})\s*\*\s*"
    r"([0-9]+)\s*(?:\*\s*(.*))?$", re.I)
_EXT_RANGE = re.compile(r"^\s*(\d{1,3})\s*-\s*(\d{1,3}|\.+)\s*$")
_EXT_ONE   = re.compile(r"^\s*(\d{1,3})\s*$")

def approval_parts(raw):
    """(Grundnummer, Nachtrag von, Nachtrag bis) oder (None, None, None).

    Die Grundnummer wird vereinheitlicht: "DE" steht in einigen Gutachten für
    Deutschland und wird zu "e1", Leerzeichen fallen weg. Beim Nachtrag heisst
    None "nicht angegeben, gilt für alle"."""
    m = APPROVAL_RE.match(str(raw or ""))
    if not m: return (None, None, None)
    land = (m.group(1) or "e1").lower()
    base = f"{land}*{re.sub(r'\s+', '', m.group(3))}*{m.group(4).lstrip('0') or '0'}"
    ext = (m.group(5) or "").strip()
    if not ext or set(ext) <= {"."}:
        return (base, None, None)
    r = _EXT_RANGE.match(ext)
    if r:
        lo = int(r.group(1))
        hi = None if set(r.group(2)) <= {"."} else int(r.group(2))
        return (base, lo, hi)
    o = _EXT_ONE.match(ext)
    if o: return (base, int(o.group(1)), int(o.group(1)))
    return (base, None, None)

def approval_key(raw):
    """Nur die Grundnummer — der Schlüssel, unter dem gesucht wird."""
    return approval_parts(raw)[0]


# ------------------------------------------------------------------ Radmodell
# Ein Gutachten gilt für EIN Radmodell, wird aber in viele Anlagen zerlegt — eine
# je Fahrzeughersteller. Die 75 AEZ-Dateien im Bestand sind deshalb nicht 75
# Räder, sondern 75 Anlagen zum selben Rad (AMO1). Wer Dateien zählt, hält vier
# Räder für 334 und die Abdeckung für fast vollständig.
#
# Die Zählgröße, die zählt, ist das Radmodell. Es steckt im Radtyp, dem die
# Gutachten meist die Maulweite und den Durchmesser anhängen:
#
#     CARMANI CA 20 8519   -> CARMANI CA20      (8,5 J x 19)
#     OXIGIN OX25 7517     -> OXIGIN OX25       (7,5 J x 17)
#     OXMP1 21X10,5        -> OXMP1
#     AMO1                 -> AMO1              (ohne Maßangabe)
_SIZE_TAIL = re.compile(
    r"(?:"
    r"[\s_-]*\d{1,2}[.,]?\d?\s*[xX]\s*\d{1,2}[.,]?\d?"   # 8,5x18 · 21X10,5 · 22X10.5
    r"|[\s_-]+A?\d{4,5}"                                  # 8519 · 10521 · A7518
    r"|_A\s*\d{4,5}"
    r")\s*$")
_LK_TAIL = re.compile(r"\s*LK\s*\d+\s*$", re.I)

def wheel_model(raw, brand=None):
    """Das Radmodell ohne Maßangabe, vereinheitlicht geschrieben.

    brand ist die Radmarke des Archivs. Einzelne Gutachten schreiben nur die
    Modellnummer ohne Marke ("14 8,5x18"); ohne den Hinweis stünde dann ein
    Modell namens "14" im Bestand."""
    s = clean(raw)
    if not s: return None
    s = _LK_TAIL.sub("", s)
    for _ in range(2):                      # "CA 20_A7518" braucht zwei Durchgänge
        neu = _SIZE_TAIL.sub("", s)
        if neu == s: break
        s = neu
    s = s.strip(" -_")
    if not s: return None
    s = s.upper()
    # "CA 20" und "CA20" sind dasselbe Modell
    s = re.sub(r"\b(CA|OX|OXMP)\s+(\d)", r"\1\2", s)
    s = re.sub(r"\s+", " ", s).strip()
    if s and re.fullmatch(r"\d{1,3}", s) and brand:
        s = f"{clean(brand).split('/')[0].strip().upper()} {s}"
    return s or None
