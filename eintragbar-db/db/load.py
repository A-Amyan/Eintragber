#!/usr/bin/env python3
"""Rohe Extraktionen -> Datenbank.

Idempotent und je Dokument ersetzend: ein erneuter Lauf, auch wenn nur ein einzelnes
PDF neu extrahiert wurde, schreibt genau dessen Zeilen neu. Von Hand gepflegte
Korrekturen (make_override) bleiben unberührt.

    python3 load.py                      alle Archive
    python3 load.py --only 006_oxigin    ein Archiv
    python3 load.py --file 366-0028-16-WIRD-N5-12-8-001.pdf   ein Dokument

Die vier Formatfamilien liefern ihre Fahrzeugtabelle in verschiedenen Formen; alle
werden hier auf ein Schema gebracht. Was nicht gelesen werden konnte, wird als
Dokument mit status != 'ok' festgehalten, nicht verschwiegen — nur so bleibt die
Abdeckungsrechnung ehrlich.
"""
import argparse, collections, datetime, json, os, re, sqlite3, sys
import common
import makes, parse

_HIER = os.path.dirname(os.path.abspath(__file__))
_OBEN = os.path.dirname(_HIER)

# Wo die Rohauswertungen liegen. Der Ort ist von Rechner zu Rechner verschieden,
# darum wird gesucht statt geraten: der erste Ordner, in dem tatsächlich eine
# analysis.json steht, gewinnt. EB_SRC oder --src schlagen alles.
#
# Vorher stand hier ein einziger fester Pfad. Lag die Auswertung woanders, fand
# der Lader nichts, sagte „übersprungen" und endete zufrieden — siehe den
# Abbruch am Ende von main().
_KANDIDATEN = (os.path.join(_OBEN, "gutachten"),
               os.path.join(_OBEN, "roh", "gutachten"),
               "/mnt/user-data/uploads/gutachten")


def _quelle():
    if os.environ.get("EB_SRC"): return os.environ["EB_SRC"]
    import glob
    for p in _KANDIDATEN:
        if glob.glob(os.path.join(p, "*", "analysis.json")): return p
    return _KANDIDATEN[0]


SRC = _quelle()
DB  = common.db_pfad()      # EIN Ort fuer den Pfad; load.py darf sie anlegen

# Ordner, Radmarke, Radhersteller, Anzahl PDFs im Ordner.
# Die PDF-Zahl ist der Nenner der Abdeckung: eine Marke, von der weniger Dokumente
# ausgewertet sind als der Ordner enthält, ist unvollständig, und das muss sichtbar
# bleiben, statt dass ein Händler die Marke für vollständig hält.
ARCHIVES = [
    ("006_oxigin",                 "OXIGIN / CARMANI", "AD Vimotion GmbH", 655),
    ("009_01_aez",                 "AEZ",              "ALCAR Wheels",      78),
    ("009_02_dotz_obis_ttg100327", "DOTZ",             "ALCAR Wheels",      97),
    ("009_02_dotz_osa7_abe",       "DOTZ",             "ALCAR Wheels",     105),
    ("009_03_dezent",              "DEZENT",           "ALCAR Wheels",      87),
    ("009_4_dotz4x4",              "DOTZ 4x4",         "ALCAR Wheels",     104),
    ("009_5_stahlrad",             "ALCAR STAHLRAD",   "ALCAR Wheels",       4),
]

# ------------------------------------------------------------------ Hilfsmittel

def clean(s):
    if s is None: return ""
    return re.sub(r"\s+", " ", str(s)).strip()

def as_list(v):
    """Ein Feld, das eine Liste sein soll, als Liste von Strings.

    Die Extraktion liefert hier je nach Familie einen String, eine Liste von
    Strings oder eine Liste von Objekten ({"value": ..., "format": "EU"}).
    """
    if v is None: return []
    if isinstance(v, str):
        return [clean(x) for x in re.split(r"[,;]\s*", v) if clean(x)]
    if isinstance(v, dict):
        return [clean(v.get("value") or v.get("number") or "")] if (
            v.get("value") or v.get("number")) else []
    out = []
    for x in (v if isinstance(v, (list, tuple)) else [v]):
        if isinstance(x, dict):
            t = clean(x.get("value") or x.get("number") or x.get("text") or "")
        else:
            t = clean(x)
        if t: out.append(t)
    return out

def inum(x):
    if x is None: return None
    m = re.search(r"-?\d+", str(x).replace(",", "."))
    return int(m.group()) if m else None

TYRE_RE = re.compile(r"(\d{3})\s*/\s*(\d{2})\s*[RZrz]+\s*(\d{2})")
def tyre_parts(s):
    m = TYRE_RE.search(clean(s))
    return (int(m.group(1)), int(m.group(2)), int(m.group(3))) if m else (None, None, None)

KW_RE = re.compile(r"(\d{2,3})")
def kw_range(r):
    raw = clean(r.get("power_kw_raw") or r.get("power_kw") or r.get("engine_power_kw"))
    nums = [int(n) for n in KW_RE.findall(raw)]
    if not nums: return (None, None)
    return (min(nums), max(nums))

def is_code(tok):
    """Ein Auflagen-Code, nicht Freitext. Codes sind kurz und haben ein festes
    Muster je Familie: 51A, 721, A05, 11G."""
    t = clean(tok).upper().replace(" ", "")
    return bool(t) and len(t) <= 5 and bool(re.fullmatch(r"[0-9A-Z]{2,5}", t))

# ------------------------------------------------------------------ Satzformen

def doc_records(raw):
    """Die Dokumentsätze eines Archivs, unabhängig von der obersten Form."""
    if isinstance(raw, list): return [r for r in raw if isinstance(r, dict)]
    for key in ("results", "documents", "analyses", "records"):
        v = raw.get(key)
        if isinstance(v, list): return [r for r in v if isinstance(r, dict)]
        if isinstance(v, dict): return [r for r in v.values() if isinstance(r, dict)]
    return []

def content_of(rec):
    """Der Kopf eines Dokuments. Je Familie liegt er unter "content" oder "header",
    bei zerlegten Dokumenten verteilt auf beides."""
    out = {}
    for key in ("header", "content"):
        v = rec.get(key)
        if isinstance(v, dict): out.update({k: val for k, val in v.items() if val is not None})
    return out

def row_buckets(rec):
    """Alle Fahrzeugzeilen eines Dokuments in Dokumentreihenfolge, mit der Nummer
    des Seitenabschnitts, aus dem sie stammen.

    Die Reihenfolge ist nicht Beiwerk. Die Herstellerspalte der Gutachten ist eine
    verbundene Zelle über einen Block von Zeilen; wer die Reihenfolge verliert,
    kann die Blöcke nicht mehr abgrenzen.
    """
    out = []
    c = rec.get("content")
    if isinstance(c, dict) and isinstance(c.get("vehicle_rows"), list):
        out += [(None, r) for r in c["vehicle_rows"] if isinstance(r, dict)]
    if isinstance(rec.get("vehicle_rows"), list):
        out += [(None, r) for r in rec["vehicle_rows"] if isinstance(r, dict)]
    for i, ch in enumerate(rec.get("table_chunks") or []):
        if not isinstance(ch, dict): continue
        for key in ("rows", "vehicle_rows"):
            for r in (ch.get(key) or []):
                if isinstance(r, dict): out.append((i, r))
    return out

def harvest_definitions(container, out, _depth=0):
    """Code-Definitionen aus jeder Form, in der sie vorkommen.

    Die meisten Familien legen eine Liste unter "definitions" ab; die Familien
    TÜV Rheinland, PSA und RA schachteln sie eine Ebene tiefer:
    {"definitions": {"definitions": [...], "definition_count": n}}.

    Mitgenommen wird nicht nur der Wortlaut, sondern auch, was das Gutachten selbst
    über die Auflage sagt: ob sie ein Verbot ist und ob sie eine Nacharbeit am
    Fahrzeug verlangt. Das sind die beiden Angaben, an denen das Urteil hängt.
    """
    if not isinstance(container, dict) or _depth > 4: return out
    for key in ("definitions", "condition_codes", "code_definitions", "codes"):
        v = container.get(key)
        if isinstance(v, dict):
            harvest_definitions(v, out, _depth + 1); continue
        if not isinstance(v, list): continue
        for d in v:
            if not isinstance(d, dict): continue
            code = clean(d.get("code") or d.get("id") or d.get("key"))
            text = clean(d.get("full_text") or d.get("text") or d.get("definition")
                         or d.get("description") or d.get("condition"))
            if not (code and text): continue
            out[code.upper().replace(" ", "")] = (
                text,
                clean(d.get("category")) or None,
                1 if d.get("is_prohibition") else 0,
                1 if d.get("requires_physical_modification") else 0,
                clean(d.get("referenced_part_number")) or None)
    for v in container.values():
        if isinstance(v, dict): harvest_definitions(v, out, _depth + 1)
        elif isinstance(v, list):
            for e in v[:200]:
                if isinstance(e, dict): harvest_definitions(e, out, _depth + 1)
    return out

def rework_rows(rec):
    out = []
    for src in (rec.get("content") or {}, rec):
        v = src.get("rework_profiles") if isinstance(src, dict) else None
        if isinstance(v, list): out += [r for r in v if isinstance(r, dict)]
    for ch in (rec.get("table_chunks") or []):
        if isinstance(ch, dict) and isinstance(ch.get("rework_profiles"), list):
            out += [r for r in ch["rework_profiles"] if isinstance(r, dict)]
    return out

def wheel_data(rec, c):
    """Raddaten eines Dokuments: Maß, ET, Lochkreis, Anzugsmomente, Ausführungen.

    Die Felder heissen je Formatfamilie anders und kommen in verschiedenen Formen
    (Zahl, Liste, Liste von Objekten). Das Anzugsmoment hängt oft am Fahrzeugtyp —
    genau diese Aufschlüsselung braucht die Werkstatt, also wird sie behalten.
    """
    def g(*keys):
        for k in keys:
            for src in (c, rec):
                v = src.get(k) if isinstance(src, dict) else None
                if v not in (None, "", [], {}): return v
        return None

    wd = g("wheel_data") or {}
    if not isinstance(wd, dict): wd = {}
    w_in, d_in, size_txt = parse.rim_parts(
        wd.get("size") or wd.get("rim_size") or g("wheel_size") or "")
    et = inum(wd.get("offset_et") or wd.get("et"))
    ov = g("offset_values")
    if et is None and isinstance(ov, list) and ov: et = inum(ov[0])
    lk = parse.lk_norm(wd.get("bolt_pattern") or wd.get("lochkreis") or "")

    variants = g("variants") or []
    vout = []
    for v in (variants if isinstance(variants, list) else [])[:80]:
        if not isinstance(v, dict): continue
        if et is None: et = inum(v.get("offset_et"))
        if not lk: lk = parse.lk_norm(v.get("bolt_pattern"))
        vout.append((
            clean(v.get("execution_code") or v.get("ausfuehrung") or
                  v.get("part_number")) or None,
            clean(v.get("designation") or v.get("marking_wheel") or
                  v.get("marking")) or None,
            clean(v.get("centring_ring") or v.get("marking_centring_ring")) or None,
            parse.fnum(v.get("centre_bore_mm")),
            inum(v.get("wheel_load_kg")),
            inum(v.get("rolling_circumference_mm"))))

    # Die Auswertung legt dieselbe Momenttabelle unter sieben verschiedenen
    # Namen ab und in drei verschiedenen Gestalten. Gemessen: 13 Dokumente
    # trugen ihre Tabelle unter einem Namen, den der Lader nicht kannte — bei
    # dreien stand deshalb GAR KEIN Moment auf dem Blatt, obwohl es extrahiert
    # war. Darum werden hier alle bekannten Namen gelesen und jede Gestalt
    # erkannt; ein unbekannter Name faellt auf, weil das Moment dann fehlt.
    MOMENT_FELDER = ("fastening_torques", "fastening_torque",
                     "fastening_torque_table", "fastening_torque_specifications",
                     "fastening_by_type", "torque_specifications", "torque_by_type")
    TYP_FELDER = ("vehicle_types", "chassis_types", "applies_to_types", "types")

    # `type` heisst nicht ueberall dasselbe: in {"type":"G","torque_nm":100} ist es
    # der Fahrzeugtyp, in {"type":"M14x1,5","description":…} die Schraubenart.
    # Blind gelesen stand nach dem ersten Versuch „Schraube M14x1" und „5" als
    # Fahrzeugtyp in der Tabelle — die Zeichenkette war am Komma zerlegt worden.
    # Ein Fahrzeugtyp ist kurz, zusammenhaengend und keine Gewindeangabe.
    TYP_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9/\-]{0,7}$")
    def ist_fahrzeugtyp(s):
        s = str(s).strip()
        if not TYP_RE.match(s): return False
        return not re.search(r"\dx\d|^[Mm]\d", s)

    torques, fast_txt = [], ""
    def typen_aus(e, vorgabe=None):
        for k in TYP_FELDER:
            if e.get(k): return as_list(e[k])
        einzeln = e.get("type")
        if einzeln is not None:
            kandidaten = as_list(einzeln)
            if kandidaten and all(ist_fahrzeugtyp(x) for x in kandidaten):
                return kandidaten
        return as_list(vorgabe)

    def take(tq, types, cond=""):
        if isinstance(tq, list):
            for e in tq:
                if isinstance(e, dict):
                    take(e.get("torque_nm") if e.get("torque_nm") is not None
                         else e.get("value"),
                         typen_aus(e, types),
                         clean(e.get("condition") or e.get("note")))
                else: take(e, types, cond)
            return
        if isinstance(tq, dict):
            # Drei Gestalten mit Schluessel:
            #   {"85": ["EY","FY"]}              — der Schluessel ist das Moment
            #   {"RFE": 130} / {"RFE": {...}}    — der Schluessel ist der Typ
            #   {"standard": 108, "types": "…"}  — benannte Paare
            #
            # Der Schluessel gilt nur als Moment, wenn er AUSSCHLIESSLICH aus
            # Ziffern besteht. Ein Fahrzeugtyp heisst "C1", "5Z", "6R" — und
            # inum() liest daraus 1, 5 und 6. Genau so sind beim ersten Versuch
            # dieser Erweiterung Momente von 1 Nm entstanden: derselbe Fehler,
            # den sie beheben sollte, eine Ebene hoeher.
            paare = []
            for marke in ("", "alternate", "secondary"):
                wert = tq.get(marke or "standard")
                typen = tq.get((marke + "_types") if marke else "types")
                if isinstance(wert, (int, float)) and typen is not None:
                    paare.append((wert, typen, ""))
            if paare:
                for n, ty, c2 in paare: take(n, ty, c2 or cond)
                return
            for k, v in tq.items():
                ks = str(k).strip()
                if re.fullmatch(r"\d+", ks):
                    take(int(ks), v, cond)
                elif isinstance(v, dict):
                    take(v.get("torque_nm") if v.get("torque_nm") is not None
                         else v.get("value"), [ks],
                         clean(v.get("condition") or v.get("note")))
                elif isinstance(v, (int, float)):
                    take(v, [ks], cond)
                # Fliesstext unter "types" oder "note" ist kein Moment und
                # wird verworfen, statt eine Ziffer daraus zu lesen.
            return
        n = inum(tq)
        if n is not None:
            torques.append((n, as_list(types)[:40], cond[:120]))

    f = g("fastening")
    for e in ([f] if isinstance(f, dict) else
              [x for x in (f or []) if isinstance(x, dict)]):
        if not fast_txt: fast_txt = clean(e.get("description") or e.get("type"))
        take(e.get("torque_nm"), typen_aus(e))
    for key in MOMENT_FELDER:
        v = g(key)
        if v is not None: take(v, None)
    fl = g("fasteners")
    if isinstance(fl, list) and fl:
        for x in fl:
            if isinstance(x, dict): take(x.get("torque_nm"), typen_aus(x))
        if not fast_txt:
            fast_txt = "; ".join(sorted({clean(x.get("type")) for x in fl
                                         if isinstance(x, dict) and x.get("type")}))
    if not fast_txt:
        # NICHT fastening_torque: das ist eine Momenttabelle, kein Beschreibungs-
        # text. Stand es hier, landete eine Tabelle als Zeichenkette im Feld
        # „Befestigungsteile" und die Werkstatt las sie auf dem Blatt.
        fast_txt = clean(g("fasteners_text") or g("accessories"))

    # Dasselbe Moment kann aus mehreren Feldern kommen; doppelte Zeilen
    # zusammenlegen, sonst steht es mehrfach in der Tabelle auf dem Blatt.
    gesehen, eindeutig = set(), []
    for n, ty, cond in torques:
        schluessel = (n, tuple(ty), cond)
        if schluessel in gesehen: continue
        gesehen.add(schluessel); eindeutig.append((n, ty, cond))
    torques = eindeutig

    wheel = clean(g("wheel_type", "product_type", "radtyp", "product_model",
                    "trade_mark", "brand_mark"))
    return dict(wheel=wheel or None, size=size_txt or None, w=w_in, d=d_in,
                et=et, lk=lk or None, fast=fast_txt[:300] or None,
                torque=max((t[0] for t in torques), default=None),
                torques=torques, variants=vout)


# Was die Rolle eines übersprungenen Dokuments bedeutet. Die Rolle hat die
# Auswertung selbst vergeben; der Klammertext hier ist unsere Lesart davon und
# steht deshalb getrennt vom Satz „die Auswertung nennt keinen Grund".
ROLLE_ALS_GRUND = {
    "DIAGRAM":         "Zeichnungsblatt — Nacharbeitsprofil als Skizze, kein Fließtext",
    "ANLAGE_DOCS":     "Anlage „Technische Unterlagen“ — Aktenverzeichnis, "
                       "keine Fahrzeugzeilen",
    "ANLAGE_NOTES":    "Beiblatt mit allgemeinen Hinweisen",
    "INSPECTION_FORM": "Vordruck der Anbauabnahme — leeres Formular",
}


_ENDE_TRENNER = re.compile(r"[;,]\s*$")


def bezeichnung_saeubern(des):
    """Ein Trennzeichen am Ende der Verkaufsbezeichnung fällt weg.

    Drei Bezeichnungen enden auf ein Komma, ein Semikolon oder einen
    Bindestrich — „A3 Sportback, RS3 Limousine/Sportback;",
    „A6/S6 Avant, A6 allroad quattro, A7/S7 Sportback,". Im Dokument läuft die
    Aufzählung dort in die nächste Spalte oder Zeile weiter; in der Auswahlliste
    steht dann ein Modellname, der mitten im Satz abbricht.

    Nur Komma und Semikolon, NICHT der Bindestrich: „MG- /ROEWE- ZS-, ZST-, ZX-"
    endet mit Absicht so — der Bindestrich steht dort für den abgetrennten
    Modellzusatz und gehört zum Namen. Die erste Fassung dieser Funktion hat ihn
    weggeschnitten und aus „ZX-" ein „ZX" gemacht.

    Das ist Kosmetik an wenigen Zeilen, aber es ist die Liste, in der die
    Werkstatt ihr Auto sucht. Mehr wird hier NICHT getan: die eine Bezeichnung, in der die
    Auswertung die Spalte „Auflagen" in den Namen gezogen hat
    („CLA; Sportfahrwerk; CLA Limousine; …" statt „CLA"), bleibt stehen. Sie
    liesse sich nur mit einer Wortliste für Karosserieformen abschneiden — eine
    Textregel gegen einen Strukturfehler, und genau davon handelt Abschnitt 2
    der FALLSTRICKE. Der Fehler gehört in die Extraktion, nicht hierher.
    """
    if not des: return des
    gekuerzt = _ENDE_TRENNER.sub("", des)
    return gekuerzt or des


def record_status(rec):
    """Status und ein Grund, der sich später lesen lässt.

    `_skipped` ist in den Rohdaten ein blankes `true`. `clean(True)` daraus
    machte die Zeichenkette „True" — und damit stand in `status_note` der Wert
    des Schalters statt eines Grundes. Wer die Datenbank später fragte, warum
    zwölf Dokumente fehlen, bekam zwölfmal „True" zurück.

    Einen Grund nennt die Auswertung nicht, also wird auch keiner erfunden. Der
    Satz sagt genau das und hängt die Rolle an, die die Auswertung vergeben hat
    — die ist die einzige belastbare Auskunft darüber, was auf dem Blatt steht.
    Nennt `_skipped` ausnahmsweise doch einen Text, hat der Vorrang.
    """
    if rec.get("_skipped"):
        wortlaut = rec["_skipped"]
        if isinstance(wortlaut, str) and wortlaut.strip().lower() not in ("true", "1", "ja"):
            return "skipped", clean(wortlaut)
        rolle = clean(rec.get("bundle_role")) or ""
        deutung = ROLLE_ALS_GRUND.get(rolle)
        grund = "übersprungen; die Rohauswertung nennt keinen Grund"
        if rolle:
            grund += f" — Rolle {rolle}"
            if deutung: grund += f" ({deutung})"
        return "skipped", grund
    if rec.get("_error"):    return "error",   clean(rec["_error"])
    return "ok", None

# ------------------------------------------------------------------ Marken-Cache

class MakeCache:
    """make und make_alias füllen und Schreibweisen auflösen.

    Unbekannte Schreibweisen werden mit make_id = NULL eingetragen statt verworfen.
    Danach zeigt
        SELECT * FROM make_alias WHERE make_id IS NULL AND kind = 'unknown'
    genau die Namen, die die Gutachten nennen und das Verzeichnis noch nicht kennt.
    """
    def __init__(self, con):
        self.con = con
        self.ids = {}
        for canonical in makes.VEHICLE_MAKES:
            self.ids[canonical] = self._make_id(canonical)

    def _make_id(self, canonical):
        cur = self.con.execute("SELECT id FROM make WHERE canonical = ?", (canonical,))
        row = cur.fetchone()
        if row: return row[0]
        return self.con.execute(
            "INSERT INTO make (canonical) VALUES (?)", (canonical,)).lastrowid

    def resolve(self, raw_name):
        """(make_id, canonical, kind) für eine Schreibweise."""
        canonical, kind = makes.lookup(raw_name)
        n = makes.norm(raw_name)
        mid = self.ids.get(canonical) if canonical else None
        if canonical and mid is None:
            mid = self.ids[canonical] = self._make_id(canonical)
        self.con.execute(
            "INSERT INTO make_alias (alias_norm, alias_raw, make_id, kind, seen) "
            "VALUES (?,?,?,?,1) ON CONFLICT(alias_norm) DO UPDATE SET seen = seen + 1",
            (n, clean(raw_name), mid, kind))
        return mid, canonical, kind

# ------------------------------------------------------------------ Laden

def load_document(con, mc, archive_id, rec, now, brand_label=None):
    src = clean(rec.get("source_file") or rec.get("file") or rec.get("pdf"))
    if not src: return None
    status, note = record_status(rec)
    c = content_of(rec)
    wd = wheel_data(rec, c)
    ps = rec.get("page_split") or {}

    # Ersetzend: alles, was an diesem Dokument hängt, fällt mit ihm weg (ON DELETE
    # CASCADE). make_override hängt an document_id und würde mitfallen, also vorher
    # sichern und danach zurückschreiben.
    old = con.execute("SELECT id FROM document WHERE archive_id = ? AND source_file = ?",
                      (archive_id, src)).fetchone()
    saved_overrides = []
    if old:
        saved_overrides = con.execute(
            "SELECT designation_norm, make_id, reason, created_at FROM make_override "
            "WHERE document_id = ?", (old[0],)).fetchall()
        con.execute("DELETE FROM document WHERE id = ?", (old[0],))

    doc_id = con.execute("""
        INSERT INTO document (archive_id, source_file, status, status_note,
          format_family, code_namespace, gutachten_number, approval_type,
          approval_number, document_date, annex_number, annex_manufacturer,
          bundle_key, bundle_role,
          wheel_type, wheel_model, wheel_manufacturer, rim_size, rim_width_in,
          rim_diameter_in, offset_et, bolt_pattern, torque_nm, fastener_text,
          kba_p_registration, pages_total,
          pages_sent, chunked, analysed_at, model_used, tokens_in, tokens_out,
          loaded_at)
        VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)""", (
        archive_id, src, status, note,
        clean(rec.get("format_family")) or None,
        clean(rec.get("code_namespace")) or None,
        clean(c.get("gutachten_number")) or None,
        clean(c.get("approval_type")) or None,
        clean(c.get("approval_number")) or None,
        clean(c.get("document_date")) or None,
        clean(rec.get("annex_number") or c.get("annex_number")) or None,
        clean(rec.get("annex_manufacturer")) or None,
        clean(rec.get("bundle_key")) or None,
        clean(rec.get("bundle_role")) or None,
        wd["wheel"] or clean(c.get("wheel_type")) or None,
        parse.wheel_model(wd["wheel"] or c.get("wheel_type"), brand_label),
        clean(c.get("wheel_manufacturer")) or None,
        wd["size"], wd["w"], wd["d"], wd["et"], wd["lk"], wd["torque"], wd["fast"],
        clean(rec.get("kba_p_registration")) or None,
        inum(ps.get("total_pages")),
        clean(ps.get("sent")) or None,
        1 if rec.get("_chunked") else 0,
        clean(rec.get("analysed_at")) or None,
        clean(rec.get("model") or rec.get("_model")) or None,
        inum((rec.get("_tokens") or {}).get("input")),
        inum((rec.get("_tokens") or {}).get("output")),
        now)).lastrowid

    for dn, mid, reason, created in saved_overrides:
        con.execute("INSERT OR IGNORE INTO make_override "
                    "(designation_norm, document_id, make_id, reason, created_at) "
                    "VALUES (?,?,?,?,?)", (dn, doc_id, mid, reason, created))

    # --- Herstellerliste der Kopfzeile, in Reihenfolge
    header_makes = (rec.get("annex_manufacturer") or c.get("vehicle_manufacturer")
                    or c.get("vehicle_manufacturers") or rec.get("vehicle_manufacturers"))
    for i, name in enumerate(makes.split_names(header_makes)):
        mid, canonical, kind = mc.resolve(name)
        con.execute("INSERT OR REPLACE INTO document_manufacturer "
                    "(document_id, seq, raw_name, make_id) VALUES (?,?,?,?)",
                    (doc_id, i, name, mid))

    # --- Ausführungen und Anzugsmomente
    for i, v in enumerate(wd["variants"]):
        con.execute("INSERT OR REPLACE INTO wheel_variant (document_id, seq, code, "
                    "name, centring_ring, centre_bore_mm, wheel_load_kg, "
                    "rolling_circumference_mm) VALUES (?,?,?,?,?,?,?,?)",
                    (doc_id, i) + tuple(v))
    for i, (nm, types, cond) in enumerate(wd["torques"]):
        con.execute("INSERT OR REPLACE INTO document_torque (document_id, seq, "
                    "torque_nm, vehicle_types, condition) VALUES (?,?,?,?,?)",
                    (doc_id, i, nm, json.dumps(types, ensure_ascii=False),
                     cond or None))

    # --- Allgemeine Hinweise aus dem Beiblatt
    for i, sec in enumerate((c.get("sections") or [])):
        if not isinstance(sec, dict): continue
        txt = clean(sec.get("full_text") or sec.get("text"))
        if not txt: continue
        con.execute("INSERT OR REPLACE INTO general_note "
                    "(document_id, seq, heading, text) VALUES (?,?,?,?)",
                    (doc_id, i, clean(sec.get("heading")) or None, txt))
    for grp in (c.get("load_capacity_rules") or []):
        if not isinstance(grp, dict): continue
        sym = clean(grp.get("symbol"))
        if not sym: continue
        note = clean(grp.get("interpolation_note")) or None
        for j, rule in enumerate(grp.get("rules") or []):
            if not isinstance(rule, dict): continue
            con.execute("INSERT OR REPLACE INTO load_capacity_rule "
                        "(document_id, symbol, seq, speed_kmh, max_load_percent, note) "
                        "VALUES (?,?,?,?,?,?)",
                        (doc_id, sym, j, inum(rule.get("speed_kmh")),
                         parse.fnum(rule.get("max_load_percent")), note))

    # --- Anomalien, die die Extraktion selbst gemeldet hat
    for i, a in enumerate(as_list(c.get("anomalies") or rec.get("anomalies"))):
        con.execute("INSERT INTO anomaly (document_id, seq, text) VALUES (?,?,?)",
                    (doc_id, i, a))

    # --- Code-Definitionen
    ns = clean(rec.get("code_namespace")) or "UNKNOWN"
    for code, (text, cat, proh, mod, part) in harvest_definitions(rec, {}).items():
        con.execute("INSERT INTO code_definition (namespace, code, text, category, "
                    "is_prohibition, requires_modification, part_number, document_id) "
                    "VALUES (?,?,?,?,?,?,?,?) ON CONFLICT(namespace, code) DO NOTHING",
                    (ns, code, text, cat, proh, mod, part, doc_id))

    # --- Fahrzeugzeilen
    n_rows = 0
    for seq, (chunk, r) in enumerate(row_buckets(rec)):
        des = bezeichnung_saeubern(
            clean(r.get("sales_designation") or r.get("vehicle_model")
                  or r.get("model_variant") or r.get("vehicle_name")))
        tw, tr, td = tyre_parts(r.get("tire_size") or r.get("tire_designation"))
        kw_lo, kw_hi = kw_range(r)
        row_id = con.execute("""
            INSERT INTO vehicle_row (document_id, seq, chunk, designation,
              designation_norm, chassis_types, type_approvals, tire_size,
              tire_width, tire_ratio, tire_diameter, load_index,
              power_kw_min, power_kw_max, year_from, year_to, diff_condition,
              raw_make)
            VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)""", (
            doc_id, seq, chunk, des or None, makes.norm(des),
            json.dumps(as_list(r.get("chassis_types") or r.get("chassis_code")),
                       ensure_ascii=False),
            json.dumps(as_list(r.get("type_approvals") or r.get("eu_type_approvals")
                               or r.get("national_approvals")), ensure_ascii=False),
            clean(r.get("tire_size") or r.get("tire_designation")) or None,
            tw, tr, td, inum(r.get("tire_load_index")), kw_lo, kw_hi,
            clean(r.get("model_year_from")) or None,
            clean(r.get("model_year_to")) or None,
            clean(r.get("differentiating_condition")) or None,
            clean(r.get("vehicle_manufacturer") or r.get("manufacturer")) or None,
            )).lastrowid
        n_rows += 1

        # Eine Zeile, die ihren Hersteller doch selbst nennt (Familie TÜV Rheinland),
        # wird hier schon festgehalten; der Resolver liest sie als Methode "row".
        own = clean(r.get("vehicle_manufacturer") or r.get("manufacturer"))
        if own:
            mid, canonical, kind = mc.resolve(own)
            if mid:
                con.execute("UPDATE vehicle_row SET make_id = ?, make_method = 'row', "
                            "make_confidence = 'certain', make_note = ? WHERE id = ?",
                            (mid, own, row_id))

        for i, a in enumerate(as_list(r.get("type_approvals") or
                                      r.get("eu_type_approvals") or
                                      r.get("national_approvals"))):
            base, lo, hi = parse.approval_parts(a)
            con.execute("INSERT OR REPLACE INTO row_approval "
                        "(row_id, seq, raw, base, ext_from, ext_to) VALUES (?,?,?,?,?,?)",
                        (row_id, i, a, base, lo, hi))

        # seq zählt je Zeile und Art fortlaufend hoch, in der Reihenfolge, in der
        # das Dokument die Angaben führt. Ein laufender Zähler und kein hash(): der
        # String-Hash von Python ist je Prozess zufällig gesalzen, ein daraus
        # gebildeter Schlüssel ergäbe bei jedem Laden eine andere Reihenfolge — und
        # damit bei gleichen Daten ein anderes dataset.json. Dann lässt sich nicht
        # mehr prüfen, ob die veröffentlichte Fassung die gebaute ist.
        qseq = collections.Counter()
        def put_qualifier(kind, text):
            text = clean(text)
            if not text: return
            con.execute("INSERT OR IGNORE INTO row_qualifier "
                        "(row_id, kind, seq, text) VALUES (?,?,?,?)",
                        (row_id, kind, qseq[kind], text))
            qseq[kind] += 1

        for scope, key in (("general", "general_codes"),
                           ("tire_specific", "tire_specific_codes")):
            for tok in as_list(r.get(key)):
                if is_code(tok):
                    con.execute("INSERT OR IGNORE INTO row_code (row_id, code, scope) "
                                "VALUES (?,?,?)", (row_id, tok.upper().replace(" ", ""), scope))
                else:
                    put_qualifier("note", tok)
        for kind, key in (("body", "body_style_qualifiers"),
                          ("body", "body_features"),
                          ("excluded", "excluded_qualifiers"),
                          ("exclusive", "exclusive_qualifiers"),
                          ("series", "series_qualifiers"),
                          ("note", "notes_on_vehicle")):
            for t in as_list(r.get(key)):
                put_qualifier(kind, t)

    # --- Nacharbeitsprofile. Diese Tabelle nennt den Hersteller meist selbst und ist
    #     damit die beste Belegquelle, die die Dokumente von sich aus liefern.
    for seq, rp in enumerate(rework_rows(rec)):
        raw_make = clean(rp.get("manufacturer") or rp.get("vehicle_manufacturer"))
        mid = None
        if raw_make:
            mid, canonical, kind = mc.resolve(raw_make)
        des = clean(rp.get("vehicle_designation") or rp.get("sales_designation"))
        con.execute("""
            INSERT OR REPLACE INTO rework_profile (document_id, seq, raw_make, make_id,
              vehicle_type, designation, designation_norm, code, operation,
              from_mm, to_mm, widen_by_mm, axle, variant)
            VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?)""", (
            doc_id, seq, raw_make or None, mid,
            clean(rp.get("vehicle_type")) or None, des or None, makes.norm(des),
            clean(rp.get("code")).upper().replace(" ", "") or None,
            clean(rp.get("operation")) or None,
            inum(rp.get("from_mm")), inum(rp.get("to_mm")), inum(rp.get("widen_by_mm")),
            clean(rp.get("axle")) or None,
            clean(rp.get("vehicle_variant"))[:200] or None))
    return doc_id, n_rows


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--only", help="nur dieses Archiv (Ordnername)")
    ap.add_argument("--file", help="nur dieses Dokument (source_file)")
    ap.add_argument("--db", default=DB)
    ap.add_argument("--src", default=SRC)
    args = ap.parse_args()

    con = sqlite3.connect(args.db)
    con.execute("PRAGMA foreign_keys = ON")
    schema = os.path.join(os.path.dirname(os.path.abspath(__file__)), "schema.sql")
    con.executescript(open(schema, encoding="utf-8").read())
    mc = MakeCache(con)
    now = datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")

    total_docs = total_rows = 0
    gefunden = 0
    for folder, brand, maker, pdfs in ARCHIVES:
        if args.only and folder != args.only: continue
        path = os.path.join(args.src, folder, "analysis.json")
        if not os.path.exists(path):
            print(f"  {folder:30s} — keine analysis.json, übersprungen")
            continue
        gefunden += 1
        con.execute("INSERT INTO archive (folder, brand, wheel_maker, pdf_count) "
                    "VALUES (?,?,?,?) ON CONFLICT(folder) DO UPDATE SET "
                    "brand = excluded.brand, wheel_maker = excluded.wheel_maker, "
                    "pdf_count = excluded.pdf_count", (folder, brand, maker, pdfs))
        archive_id = con.execute("SELECT id FROM archive WHERE folder = ?",
                                 (folder,)).fetchone()[0]
        raw = json.load(open(path, encoding="utf-8"))
        n_d = n_r = 0
        for rec in doc_records(raw):
            if args.file and clean(rec.get("source_file")) != args.file: continue
            res = load_document(con, mc, archive_id, rec, now, brand)
            if res: n_d += 1; n_r += res[1]
        con.commit()
        print(f"  {folder:30s} {n_d:4d} Dokumente, {n_r:6d} Fahrzeugzeilen")
        total_docs += n_d; total_rows += n_r

    print(f"\n  {total_docs} Dokumente, {total_rows} Fahrzeugzeilen in {args.db}")

    # Ein Lauf, der nichts findet, darf nicht wie ein gelungener aussehen.
    #
    # Zeigt --src ins Leere, meldete der Lader siebenmal „keine analysis.json,
    # übersprungen", schrieb „0 Dokumente" und endete mit Status 0. run.sh lief
    # weiter: Korrekturen, Zuordnung, Prüfung und Export arbeiteten auf dem ALTEN
    # Datenbankstand und meldeten lauter gute Zahlen. Wer danach eine Änderung am
    # Lader suchte, fand sie nicht wieder — nicht weil sie falsch war, sondern
    # weil sie nie ausgeführt wurde.
    if gefunden == 0:
        print(f"\n  ABBRUCH: unter {args.src} liegt keine einzige analysis.json.")
        print("  Erwartet wird je Archiv ein Ordner mit analysis.json darin.")
        print("  Anderer Ort: --src <Verzeichnis> oder EB_SRC setzen.")
        con.close()
        sys.exit(1)
    if total_docs == 0:
        ziel = f" zu --file {args.file}" if args.file else ""
        print(f"\n  ABBRUCH: {gefunden} Auswertung(en) gelesen, aber kein Dokument{ziel} "
              f"geladen.")
        con.close()
        sys.exit(1)
    unknown = con.execute("SELECT alias_raw, seen FROM make_alias "
                          "WHERE kind = 'unknown' ORDER BY seen DESC").fetchall()
    if unknown:
        print(f"\n  {len(unknown)} unbekannte Herstellerschreibweisen "
              f"(in makes.py ergänzen):")
        for raw, seen in unknown[:20]:
            print(f"     {seen:5d}x  {raw}")
    con.close()

if __name__ == "__main__":
    main()
