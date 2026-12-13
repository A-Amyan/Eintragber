"""Gemeinsame Lesehilfen. Rein lesend: nichts hier trifft eine Entscheidung
über eine Marke — das tut allein resolve.py, und zwar nachvollziehbar.

Dazu der EINE Ort, an dem der Pfad zur Datenbank steht — siehe `db_pfad`.
"""
import os, re


def db_pfad():
    """Der Pfad zur Datenbank. Genau eine Stelle, für alle Schritte.

    VORHER WAR ES ZWEI. Fünf Skripte lasen `EB_DB`, vier hatten den Pfad fest
    eingetragen (`repair_moment.py`, `annex.py`, `hersteller.py`,
    `audit_leaks.py`). Wer `EB_DB` auf eine Datenbank setzte, die NICHT neben
    den Skripten liegt, zerlegte damit den Durchlauf in zwei Hälften:

      Schritt 1, 2, 5, 7, 9  ->  die Datenbank aus EB_DB
      Schritt 3, 4, 6, 8     ->  db/eintragbar.db, von sqlite3 notfalls NEU
                                 angelegt

    Und weil `sqlite3.connect` eine fehlende Datei stillschweigend anlegt, war
    das kein Fehler, sondern ein Erfolg: die Momente wurden in einer leeren
    Datenbank richtiggestellt, die Hersteller in eine leere nachgetragen, und
    der Wächter `audit_leaks.py` prüfte eine leere und meldete „kein
    Widerspruch". Vier Schritte ohne Wirkung, neun Zeilen Erfolgsmeldung.

    Ab jetzt holt JEDES Skript den Pfad hier. Wer `EB_DB` setzt, verschiebt
    damit den ganzen Durchlauf, nicht die Hälfte.
    """
    return os.environ.get(
        "EB_DB", os.path.join(os.path.dirname(os.path.abspath(__file__)),
                              "eintragbar.db"))


def db_vorhanden(pfad=None):
    """Liegt dort eine Datenbank — nicht bloss eine Datei?

    `sqlite3.connect` legt eine fehlende Datei mit 0 Byte an. Danach sagt
    `os.path.isfile` ja, `connect` gelingt, und erst die erste Abfrage
    scheitert. Eine solche Leiche entsteht bei jedem Fehlversuch und macht
    hinterher jede Prüfung „gibt es die Datenbank?" wertlos: sie hat einmal
    einen Test bestehen lassen, den sie hätte scheitern lassen müssen
    (FALLSTRICKE 6.11). Darum zählt hier die Grösse mit.
    """
    p = pfad or db_pfad()
    return os.path.isfile(p) and os.path.getsize(p) > 0


def db_muss_da_sein(pfad=None):
    """Wie `db_pfad`, bricht aber ab, wenn die Datei fehlt.

    Für jeden Schritt AUSSER `load.py`: der darf sie anlegen, alle anderen
    würden gegen eine frisch erzeugte leere Datenbank arbeiten und Erfolg
    melden.
    """
    import sys
    p = pfad or db_pfad()
    if not db_vorhanden(p):
        leiche = "" if not os.path.isfile(p) else (
            "  Dort liegt eine 0-Byte-Datei — die hat `sqlite3.connect` bei\n"
            "  einem Fehlversuch angelegt. Sie kann weg.\n")
        sys.exit(f"ABBRUCH: keine Datenbank unter {p}\n" + leiche +
                 "  Dieser Schritt arbeitet nicht gegen eine leere Datenbank.\n"
                 "  Entweder eintragbar.db dorthin legen, oder EB_DB setzen:\n"
                 '    Windows:  $env:EB_DB = "C:\\Pfad\\zu\\eintragbar.db"\n'
                 "    Linux:    export EB_DB=/pfad/zu/eintragbar.db")
    return p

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

TYRE_RE = re.compile(r"(\d{3})\s*/\s*(\d{2})\s*[RZ]{0,2}\s*(\d{2})", re.I)
def tyre_parts(s):
    if not s: return (None, None, None)
    m = TYRE_RE.search(str(s).replace(" ", ""))
    return (int(m.group(1)), int(m.group(2)), int(m.group(3))) if m else (None, None, None)

def kw_range(r):
    lo = fnum(r.get("power_kw_min") or r.get("power_kw_from"))
    hi = fnum(r.get("power_kw_max") or r.get("power_kw_to"))
    if lo is None and hi is None:
        nums = re.findall(r"\d+(?:[.,]\d+)?", str(r.get("power_kw_raw") or r.get("power_kw") or ""))
        if nums:
            lo = float(nums[0].replace(",", "."))
            hi = float(nums[-1].replace(",", "."))
    f = lambda x: int(round(x)) if x is not None else None
    return f(lo), f(hi)

def is_code(tok):
    """Ein Auflagen-Code ist kurz und alphanumerisch (11A, 24J, 721, A01, K1a).
    Karosserieformen, Antriebsarten und Anzugsmomente landen gelegentlich in
    derselben Spalte; das sind Angaben zum Fahrzeug, keine Auflagen."""
    if not tok or len(tok) > 4: return False
    if len(tok) > 3 and not any(ch.isdigit() for ch in tok): return False
    return True

CODE_FIELDS = {
    "general_codes":        "general",
    "tire_specific_codes":  "tire",
    "codes":                "general",
    "condition_codes":      "general",
    "excluded_qualifiers":  None,   # Text, kein Code
}

def row_codes(r):
    """(Liste von (bare_code, scope), Liste übrig gebliebener Texte)."""
    out, seen, leaked = [], set(), []
    for field, scope in (("general_codes", "general"), ("tire_specific_codes", "tire"),
                         ("codes", "general"), ("condition_codes", "general")):
        v = r.get(field)
        if v is None: continue
        if not isinstance(v, list): v = [v]
        for c in v:
            raw = c.get("code") if isinstance(c, dict) else c
            n = norm_code(c)
            if not n: continue
            if not is_code(n):
                t = clean(raw)
                if t and t not in leaked: leaked.append(t)
                continue
            if (n, scope) not in seen:
                seen.add((n, scope)); out.append((n, scope))
    return out, leaked

def harvest_definitions(container, out, _depth=0):
    """Definitionen kommen in zwei Formen. Die meisten Familien legen eine Liste
    unter "definitions" ab; die Familien TÜV Rheinland, PSA und RA verschachteln
    sie eine Ebene tiefer, weil der Definitionsaufruf ein eigenes Objekt liefert.
    Diese Verschachtelung zu übersehen kostete vier von fünf Namensräumen den
    gesamten Wortlaut."""
    if not isinstance(container, dict) or _depth > 2: return
    for key in ("definitions", "condition_codes", "code_definitions", "codes"):
        v = container.get(key)
        if isinstance(v, dict):
            harvest_definitions(v, out, _depth + 1)
            continue
        if not isinstance(v, list): continue
        for d in v:
            if not isinstance(d, dict): continue
            bare = norm_code(d.get("code") or d.get("id"))
            if not bare: continue
            txt = clean(d.get("full_text") or d.get("text") or d.get("description") or
                        d.get("meaning") or "")
            if txt and len(txt) > len(out.get(bare, "")):
                out[bare] = txt
