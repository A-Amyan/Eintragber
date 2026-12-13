#!/usr/bin/env python3
"""Datenbank -> dataset.json für die Website.

Die Seite bekommt nur, was belegt ist. Eine Fahrzeugzeile ohne nachgewiesenen
Hersteller bleibt in der Datenbank, erscheint aber nicht im Markenindex: lieber
eine Lücke, die die Seite benennt, als ein Golf unter MG.

    python3 export.py                     nach ../out/dataset.json
    python3 export.py --out pfad.json

Die Form der Datei ist unverändert, damit core.js nichts davon merkt.
"""
import argparse, collections, hashlib, json, os, re, sqlite3
import common
import parse

HERE = os.path.dirname(os.path.abspath(__file__))
DB   = common.db_muss_da_sein()   # EIN Ort fuer den Pfad
OUT  = os.path.join(HERE, "..", "out", "dataset.json")

# Eine leere Code-Zelle ist nur dort glaubwürdig, wo das ganze Dokument keine Codes
# verwendet. In einem Dokument, dessen übrige Zeilen Auflagen führen, ist eine leere
# Zelle weit eher eine verbundene Zelle, die die Extraktion nicht mitgeführt hat.
# "Ohne Auflagen" ist das einzige Urteil, das einen Fahrer unzulässig auf die Strasse
# bringen kann; es darf nur auf positiven Befund stehen.
CODE_DENSITY_TRUSTED_BLANK = 0.05

# Das Gutachten markiert eine Auflage als Verbot (is_prohibition), aber ein Verbot
# ist nicht immer ein Einbauverbot. "Die Verwendung von Schneeketten ist nicht
# möglich" verbietet das Zubehör, nicht das Rad — und steht auf 20.356 Zeilen.
# "Nicht zulässig an Fahrzeugausführungen mit ..." verbietet dagegen den Einbau.
# Ein Einbauverbot liegt vor, wenn das Verbot an der Fahrzeugausführung hängt;
# dafür steht die Kategorie, die das Gutachten der Auflage selbst gibt.
FITMENT_PROHIBITION = re.compile(
    r"^(wheel|wheel_restriction|drivetrain|restriction|exclusion|prohibition|"
    r"body_style|chassis|vehicle|vehicle_.*|compatibility|.*incompatibility|"
    r"brake|brakes|brake_.*|.*_exclusion)$", re.I)


# Ein Anzugsmoment für Radbefestigungen liegt bei Pkw und leichten Nutzfahrzeugen
# zwischen 60 und 250 Nm. Darunter kann es nicht stehen: eine Radschraube M12
# oder M14 mit 5 Nm ist handfest, das Rad löst sich. Gemessen: 14 Dokumente
# trugen 1 … 23 Nm, weil die Zahl aus der Spalte RECHTS vom Moment stammte —
# aus „110 Nm für Typ : B5" wurde die 5, aus „120 Nm für Typ : AS23" die 23.
# Die richtigen Werte stehen im Dokument und liegen bei 108 bis 140 Nm.
# Ein falsches Moment auf einem Auftragsblatt ist gefährlicher als gar keines,
# deshalb wird ein unplausibler Wert nicht ausgeliefert, sondern verschwiegen.
TORQUE_MIN_NM, TORQUE_MAX_NM = 60, 250
torque_verworfen = []


def plausibles_moment(nm, quelle=""):
    """Gibt das Moment zurück, oder None, wenn es nicht stimmen kann."""
    if nm is None:
        return None
    if TORQUE_MIN_NM <= nm <= TORQUE_MAX_NM:
        return nm
    torque_verworfen.append((quelle, nm))
    return None


class Pool:
    """Zeilen wiederholen sich stark: dieselbe Codeliste, dieselbe Bezeichnung,
    dieselbe Reifengröße tausendfach. Einmal ablegen, dann nur noch Indizes."""
    def __init__(self): self.ix, self.items = {}, []
    def add(self, v):
        key = json.dumps(v, ensure_ascii=False, separators=(",", ":"))
        if key not in self.ix:
            self.ix[key] = len(self.items); self.items.append(v)
        return self.ix[key]


def build(con):
    # ---------------------------------------------------------------- Dokumente
    docs, doc_ix = [], {}
    for row in con.execute("""
            SELECT d.id, a.brand, a.wheel_maker, a.folder, d.source_file,
                   d.format_family, d.code_namespace, d.annex_number, d.wheel_type,
                   d.approval_type, d.approval_number, d.gutachten_number,
                   d.document_date, d.rim_size, d.rim_width_in, d.rim_diameter_in,
                   d.offset_et, d.bolt_pattern, d.torque_nm, d.fastener_text,
                   d.pages_total, d.kba_p_registration
            FROM document d JOIN archive a ON a.id = d.archive_id
            WHERE d.status = 'ok'
            ORDER BY a.folder, d.source_file"""):
        (did, brand, maker, folder, src, fam, ns, annex, wheel, atype, ano, gut,
         date, size, w_in, d_in, et, lk, torque, fast, pages, kbap) = row
        doc_ix[did] = len(docs)
        docs.append({
            "i": len(docs), "brand": brand, "maker": maker, "arch": folder,
            "file": src, "fam": fam or "UNKNOWN", "ns": ns or "UNKNOWN",
            "role": "", "annex": annex or "", "wheel": wheel or "",
            "atype": atype or "", "ano": ano or "", "gut": gut or "",
            "date": date or "", "size": size or "", "w": w_in, "d": d_in,
            "et": et, "lk": lk or "", "torque": plausibles_moment(torque, src),
            "fast": fast or "", "tq": [], "vars": [], "makes": [],
            "pages": pages,
            # Registriernummer der Benennungsstelle. Sie stand bis jetzt gar
            # nicht im Datensatz — die Korrektur von 230 abgeschnittenen Werten
            # („00126-" statt „00126-00") wäre in der Datenbank versauert.
            "kbap": kbap or "",
        })

    for did, nm, types, cond in con.execute(
            "SELECT document_id, torque_nm, vehicle_types, condition "
            "FROM document_torque ORDER BY document_id, seq"):
        if did in doc_ix:
            nm = plausibles_moment(nm, docs[doc_ix[did]]["file"])
            if nm is None:
                continue
            docs[doc_ix[did]]["tq"].append(
                {"nm": nm, "ty": json.loads(types or "[]"), "c": cond or ""})

    # ACHTUNG: diese Aufzählung IST die Ausgabe. Lochkreis, Einpresstiefe und
    # Gültigkeitsdatum je Ausführung hier zu vergessen, hiesse sie zu lesen,
    # in die Datenbank zu schreiben und dann wegzuwerfen (FALLSTRICKE 6.10).
    for did, code, name, ring, bore, load, circ, lkv, etv, abv in con.execute(
            "SELECT document_id, code, name, centring_ring, centre_bore_mm, "
            "wheel_load_kg, rolling_circumference_mm, bolt_pattern, offset_et, "
            "valid_from FROM wheel_variant ORDER BY document_id, seq"):
        if did in doc_ix:
            docs[doc_ix[did]]["vars"].append(
                {"code": code or "", "name": name or "", "ring": ring or "",
                 "bore": bore, "load": load, "circ": circ,
                 "lk": lkv or "", "et": etv, "ab": abv or ""})

    for did, canonical in con.execute("""
            SELECT dm.document_id, m.canonical FROM document_manufacturer dm
            JOIN make m ON m.id = dm.make_id ORDER BY dm.document_id, dm.seq"""):
        if did in doc_ix and canonical not in docs[doc_ix[did]]["makes"]:
            docs[doc_ix[did]]["makes"].append(canonical)

    # ---------------------------------------------------------------- Auflagen
    code_defn = {}
    for ns, code, text, cat, proh, mod in con.execute(
            "SELECT namespace, code, text, category, is_prohibition, "
            "requires_modification FROM code_definition"):
        code_defn[f"{ns}|{code}"] = (text, cat or "", bool(proh), bool(mod))

    # ---------------------------------------------------------------- Zeilen
    qual = collections.defaultdict(lambda: collections.defaultdict(list))
    for rid, kind, text in con.execute(
            "SELECT row_id, kind, text FROM row_qualifier ORDER BY row_id, kind, seq"):
        qual[rid][kind].append(text)

    codes_by_row = collections.defaultdict(list)
    for rid, code, scope in con.execute(
            "SELECT row_id, code, scope FROM row_code ORDER BY row_id, scope, code"):
        codes_by_row[rid].append((code, scope))

    rows = []
    for row in con.execute("""
            SELECT r.id, r.document_id, r.designation, r.chassis_types,
                   r.type_approvals, r.tire_size, r.tire_width, r.tire_ratio,
                   r.tire_diameter, r.load_index, r.power_kw_min, r.power_kw_max,
                   r.year_from, r.year_to, r.diff_condition, m.canonical, d.code_namespace
            FROM vehicle_row r
            JOIN document d ON d.id = r.document_id
            JOIN make m ON m.id = r.make_id
            WHERE r.make_confidence = 'certain' AND d.status = 'ok'
            ORDER BY r.document_id, r.seq"""):
        (rid, did, des, chassis, approvals, tyre, tw, tr, td, li, kw_lo, kw_hi,
         yf, yt, dc, make, ns) = row
        if did not in doc_ix: continue
        q = qual.get(rid, {})
        rows.append({
            "id": rid, "d": doc_ix[did], "mk": [make], "mo": des or "",
            "ch": json.loads(chassis or "[]")[:8],
            "ta": json.loads(approvals or "[]")[:4],
            "ty": tyre or "", "tw": tw, "tr": tr, "tdi": td, "li": li,
            "kw": [kw_lo, kw_hi],
            "yf": yf or "", "yt": yt or "",
            "c": [f"{ns}|{c}" for c, _s in codes_by_row.get(rid, [])],
            "q": (q.get("body", []) + q.get("note", []))[:10],
            "qx": q.get("excluded", [])[:10],
            "qo": q.get("exclusive", [])[:8],
            "qs": q.get("series", [])[:4],
            "dc": (dc or "")[:220],
            "ef": "", "et": "",
        })

    # ---------------------------------------------------------------- Codes
    used = collections.Counter()
    for r in rows: used.update(r["c"])
    codes_out = {}
    # sortiert, nicht als Menge: die Iterationsreihenfolge einer Menge hängt am
    # Hash-Salt des Prozesses, und dann unterscheidet sich die Datei bei jedem
    # Lauf, obwohl die Daten dieselben sind.
    for code in sorted(set(code_defn) | set(used)):
        txt, cat, proh, mod = code_defn.get(code, ("", "", False, False))
        ns, _, bare = code.partition("|")
        # Das Gutachten sagt selbst, ob eine Auflage ein Verbot ist und ob sie eine
        # Nacharbeit verlangt. Diese Angaben gehen der Texterkennung vor; die
        # Textregeln entscheiden nur noch dort, wo das Dokument nichts dazu sagt.
        guess = parse.classify(txt, cat) if (txt or cat) else "unknown"
        if   proh and (FITMENT_PROHIBITION.match(cat or "") or guess == "exclusion"):
            kind = "exclusion"
        elif mod:
            kind = "bodywork"
        else:
            kind = guess
        codes_out[code] = {
            "t": txt, "k": kind, "cat": cat, "ns": ns, "code": bare,
            "n": used.get(code, 0), "def": bool(txt),
        }

    # ---------------------------------------------------------------- Urteile
    # 0 ohne Auflagen · 1 Eintragung + Teile-/Reifenauflagen · 2 Nacharbeit
    # 3 ausführungsabhängiger Ausschluss · 4 Auflagen vorhanden, Wortlaut fehlt
    for r in rows:
        kset = {codes_out.get(c, {}).get("k", "unknown") for c in r["c"]}
        r["k"] = [k for k in parse.ORDER if k in kset]
        r["nd"] = sum(1 for c in r["c"] if codes_out.get(c, {}).get("def"))
        if   "exclusion" in kset:            r["v"] = 3
        elif "bodywork"  in kset:            r["v"] = 2
        elif kset - {"info", "unknown"}:     r["v"] = 1
        elif r["c"] and r["nd"] == 0:        r["v"] = 4; r["why"] = "undefined"
        elif "unknown" in kset:              r["v"] = 4; r["why"] = "undefined"
        else:                                r["v"] = 0

    doc_coded, doc_total = collections.Counter(), collections.Counter()
    for r in rows:
        doc_total[r["d"]] += 1
        if r["c"]: doc_coded[r["d"]] += 1
    for r in rows:
        if r["v"] == 0 and doc_coded[r["d"]] and \
                doc_coded[r["d"]] / doc_total[r["d"]] > CODE_DENSITY_TRUSTED_BLANK:
            r["v"] = 4; r["why"] = "blank"
        r.setdefault("why", "")

    # Eine Auflagenliste, die im Feld „Gilt für" steht, ist nicht dort hingeraten,
    # weil sie dort hingehört: beim Zerlegen der Tabelle ist die Auflagenspalte in
    # die Qualifier-Spalte gerutscht. Gemessen: 132 Zeilen in 4 Dokumenten tragen
    # 16 bis 17 Codes im falschen Feld, und 64 davon haben in der richtigen Spalte
    # GAR KEINE Auflage. 39 dieser Zeilen trugen trotzdem ein klares Urteil
    # („Eintragung", „Nacharbeit") — das Blatt behauptete also wenige oder keine
    # Auflagen, während das Gutachten siebzehn stellt.
    # Dasselbe Vorgehen wie beim Anzugsmoment: lieber nichts sagen als etwas
    # Falsches. Die Zeile bleibt sichtbar, damit die Werkstatt sieht, dass das Rad
    # für ihr Fahrzeug begutachtet ist — aber das Urteil wird zurückgenommen.
    AUFLAGENLISTE = re.compile(
        r"(?:\b[0-9]{1,3}[A-Z]{0,2}\b\s*;\s*){2,}\b[0-9]{1,3}[A-Z]{0,2}\b")
    verrutscht = collections.Counter()
    for r in rows:
        if any(AUFLAGENLISTE.search(str(q or "")) for q in r.get("q", [])):
            r["v"] = 4
            r["why"] = "spalte"
            verrutscht[r["d"]] += 1
    if verrutscht:
        print(f"  {sum(verrutscht.values())} Zeilen mit verrutschter Auflagenspalte "
              f"in {len(verrutscht)} Dokumenten — Urteil zurückgenommen")

    # ---------------------------------------------------------------- Nacharbeit
    reworks = []
    # „m" ist der Marker der Quellzeile (xy / yy / xx / ·y) und entscheidet, wie
    # die beiden Masse zu lesen sind — siehe nacharbeit.py. Ohne ihn kann das
    # Blatt nicht wissen, ob a + b eine Breite ist oder a bis b eine Spanne.
    # Zeilen ohne Marker stammen noch aus der Rohauswertung.
    for did, code, op, f_mm, t_mm, wb, axle, variant, ns, mk, a_mm, b_mm in con.execute("""
            SELECT p.document_id, p.code, p.operation, p.from_mm, p.to_mm,
                   p.widen_by_mm, p.axle, p.variant, d.code_namespace,
                   p.marker, p.mass_a_mm, p.mass_b_mm
            FROM rework_profile p JOIN document d ON d.id = p.document_id
            WHERE p.code IS NOT NULL AND d.status = 'ok'
            ORDER BY p.document_id, p.seq"""):
        if did not in doc_ix: continue
        reworks.append({"d": doc_ix[did], "c": f"{ns}|{code}", "op": op or "",
                        "f": a_mm if mk else f_mm, "t": b_mm if mk else t_mm,
                        "wb": wb, "ax": axle or "", "m": mk or "",
                        "vv": (variant or "")[:140]})

    # ---------------------------------------------------------------- Kennzahlen
    def pct(a, b): return round(100.0 * a / b, 1) if b else 0.0
    n = len(rows)
    vc = collections.Counter(r["v"] for r in rows)
    kc = collections.Counter()
    for r in rows:
        for k in r["k"]: kc[k] += 1
    mk = collections.Counter(r["mk"][0] for r in rows)
    wheels = collections.Counter(d["wheel"] for d in docs if d["wheel"])
    diam = collections.Counter(int(d["d"]) for d in docs if d["d"])

    # Abdeckung wird in RADMODELLEN gezählt, nicht in Dateien.
    # Eine Datei ist eine Anlage, und ein Gutachten zerfällt in eine Anlage je
    # Fahrzeughersteller: die 75 AEZ-Dateien sind ein einziges Rad (AMO1). Das
    # frühere Feld "complete" verglich Dateien mit Dateien und meldete darum
    # "vollständig" für genau ein Radmodell. Es gibt es nicht mehr — wie viele
    # Modelle eine Radmarke insgesamt führt, wissen wir nicht, und was man nicht
    # weiß, wird nicht als Prozentsatz behauptet.
    coverage = []
    for (folder, brand, pdfs, n_docs, docs_ok, models, types, gut,
         r_total, r_certain) in con.execute(
            "SELECT folder, brand, pdf_count, documents, documents_ok, wheel_models, "
            "wheel_types, gutachten, rows_total, rows_certain FROM v_coverage "
            "ORDER BY folder"):
        coverage.append({
            "arch": folder, "brand": brand, "pdfs": pdfs,
            "total": n_docs or 0, "used": docs_ok or 0,
            "models": models or 0, "types": types or 0, "gutachten": gut or 0,
            "rows": r_certain or 0,
            "rows_open": (r_total or 0) - (r_certain or 0),
        })

    by_method = dict(con.execute(
        "SELECT make_method, COUNT(*) FROM vehicle_row GROUP BY make_method"))
    open_rows = con.execute("SELECT COUNT(*) FROM vehicle_row "
                            "WHERE make_confidence <> 'certain'").fetchone()[0]
    open_docs = con.execute(
        "SELECT COUNT(*) FROM v_document_needs_reextraction").fetchone()[0]

    summary = {
        "docs": len(docs), "rows": n,
        "unattributed": open_rows,
        "open_documents": open_docs,
        "methods": by_method,
        "codes": len(codes_out), "reworks": len(reworks),
        "defined": sum(1 for v in codes_out.values() if v["def"]),
        "wheels": len(wheels),
        "wheel_models": con.execute(
            "SELECT COUNT(DISTINCT wheel_model) FROM document "
            "WHERE status='ok' AND wheel_model IS NOT NULL").fetchone()[0],
        "makes": len(mk),
        "verdicts": {str(k): vc.get(k, 0) for k in (0, 1, 2, 3, 4)},
        "verdict_pct": {str(k): pct(vc.get(k, 0), n) for k in (0, 1, 2, 3, 4)},
        "kinds": dict(kc), "kind_pct": {k: pct(v, n) for k, v in kc.items()},
        "top_makes": mk.most_common(50),
        "wheel_list": wheels.most_common(),
        "brand_rows": dict(collections.Counter(docs[r["d"]]["brand"] for r in rows)),
        "brand_docs": dict(collections.Counter(d["brand"] for d in docs)),
        "families": dict(collections.Counter(d["fam"] for d in docs)),
        "diameters": dict(sorted(diam.items())),
        "coverage": coverage,
        "labels": parse.LABEL, "order": parse.ORDER,
        # Ein gedrucktes Blatt überlebt den Datenstand, aus dem es stammt. Als
        # heute 14 Gutachten ein unmögliches Anzugsmoment zeigten, liess sich an
        # keinem Ausdruck ablesen, ob er davor oder danach entstand. Darum trägt
        # jedes Blatt den Datenstand und eine Prüfsumme über den Bestand. Beides
        # ist aus den Daten abgeleitet, nicht aus der Uhr — sonst wäre der Build
        # nicht mehr reproduzierbar und zwei Läufe ergäben verschiedene Dateien.
        "datenstand": (con.execute(
            "SELECT MAX(substr(COALESCE(analysed_at, loaded_at), 1, 10)) "
            "FROM document WHERE status = 'ok'").fetchone()[0] or ""),
    }

    # ---------------------------------------------------------------- verdichten
    P_codes, P_str, P_list = Pool(), Pool(), Pool()
    s = lambda v: P_str.add(v) if v else -1
    L = lambda v: P_list.add(v) if v else -1
    crows = []
    for r in rows:
        o = {"d": r["d"], "v": r["v"],
             "c": P_codes.add(r["c"]) if r["c"] else -1,
             "k": L(r["k"]), "mk": L(r["mk"]), "mo": s(r["mo"]),
             "ch": L(r["ch"]), "ta": L(r["ta"]), "ty": s(r["ty"]),
             "nd": r["nd"], "why": s(r["why"])}
        for k in ("tw", "tr", "tdi", "li"):
            if r[k] is not None: o[k] = r[k]
        if r["kw"][0] is not None or r["kw"][1] is not None: o["kw"] = r["kw"]
        for k in ("yf", "yt", "dc", "ef", "et"):
            if r[k]: o[k] = s(r[k])
        for k in ("q", "qx", "qo", "qs"):
            if r[k]: o[k] = L(r[k])
        crows.append({k: v for k, v in o.items() if v != -1})

    crew = []
    for k in reworks:
        o = {"d": k["d"], "c": k["c"]}
        for f in ("f", "t", "wb"):
            if k[f] is not None: o[f] = k[f]
        # ACHTUNG: diese Aufzählung ist die Ausgabe. Ein Feld der Abfrage
        # hinzuzufügen genügt NICHT — `m` fehlte hier und kam darum in
        # dataset.json gar nicht an, obwohl die Datenbank 4.182 Marker führte.
        # Wer hier ein Feld ergänzt, prüft es danach IM dataset.json nach.
        for f in ("op", "ax", "vv", "m"):
            if k[f]: o[f] = s(k[f])
        crew.append(o)

    # ---------------------------------------------------------------- Hinweise
    # Die allgemeinen Hinweise stehen in einem eigenen Beiblatt und gelten für
    # jede Anlage desselben Bündels — sie gehören deshalb auf jedes Blatt dieses
    # Gutachtens, nicht nur auf das Beiblatt, das niemand aufschlägt. Der Text ist
    # über alle ALCAR-Marken wortgleich, also einmal ablegen und referenzieren.
    hinweise, h_ix = [], {}
    notiz_je_bundle = {}
    for doc_id, bundle, archive_id, heading, text in con.execute("""
            SELECT d.id, d.bundle_key, d.archive_id, n.heading, n.text
            FROM general_note n JOIN document d ON d.id = n.document_id
            ORDER BY d.id, n.seq"""):
        schluessel = bundle or f"archiv:{archive_id}"
        notiz_je_bundle.setdefault(schluessel, []).append(
            {"h": heading or "", "t": text})
    regel_je_bundle = {}
    for bundle, archive_id, sym, speed, pct, note in con.execute("""
            SELECT d.bundle_key, d.archive_id, r.symbol, r.speed_kmh,
                   r.max_load_percent, r.note
            FROM load_capacity_rule r JOIN document d ON d.id = r.document_id
            ORDER BY d.id, r.symbol, r.seq"""):
        schluessel = bundle or f"archiv:{archive_id}"
        g = regel_je_bundle.setdefault(schluessel, {})
        g.setdefault(sym, {"sym": sym, "n": note or "", "p": []})["p"].append(
            [speed, pct])

    def hinweis_index(bundle, archive_id):
        """Index des Hinweisblocks für dieses Dokument, oder -1."""
        for k in (bundle, f"archiv:{archive_id}"):
            if k and k in notiz_je_bundle:
                paket = {"abschnitte": notiz_je_bundle[k],
                         "traglast": list(regel_je_bundle.get(k, {}).values())}
                key = json.dumps(paket, ensure_ascii=False, sort_keys=True)
                if key not in h_ix:
                    h_ix[key] = len(hinweise); hinweise.append(paket)
                return h_ix[key]
        return -1

    for d_id, bundle, archive_id in con.execute(
            "SELECT id, bundle_key, archive_id FROM document WHERE status='ok'"):
        if d_id in doc_ix:
            i = hinweis_index(bundle, archive_id)
            if i >= 0: docs[doc_ix[d_id]]["hw"] = i

    # ------------------------------------------------------------- Beiblätter
    # Die Nacharbeitsauflagen verweisen im Wortlaut auf „den beigefügten Anhang /
    # das Hinweisblatt ‚Nacharbeitsprofile Fahrzeug'". Das Blatt konnte diesen
    # Satz bisher nur wiederholen. Mit den Köpfen aus annex_sheet nennt es das
    # gemeinte Blatt beim Namen: Titel, Gutachten, Radtyp, Stand — und die
    # Auflagennummern, für die die Skizze gilt.
    #
    # Die Zeichnung selbst geht nicht mit. Sie gehört der Prüfstelle; wir geben
    # die Fundstelle, nicht das Original. Was hier steht, ist eine Anschrift.
    #
    # Zuordnung wie bei den Hinweisen über das Bündel, ersatzweise über das
    # Archiv: ein ganzes Archiv (DOTZ OBIS, 97 Dateien) trägt gar keinen
    # bundle_key, und ohne den Rückfall bliebe es ohne Beiblatt.
    beiblatt_je_bundle = {}
    for src, kind, title, gut, wtyp, stand, codes, bundle, archive_id in con.execute("""
            SELECT a.source_file, a.kind, a.title, a.gutachten, a.wheel_type,
                   a.stand, a.codes, d.bundle_key, d.archive_id
            FROM annex_sheet a LEFT JOIN document d ON d.id = a.document_id
            ORDER BY a.kind, a.source_file"""):
        eintrag = {"art": kind}
        for feld, wert in (("t", title), ("g", gut), ("r", wtyp), ("st", stand)):
            if wert: eintrag[feld] = s(wert)
        if codes:
            try: eintrag["c"] = json.loads(codes)
            except ValueError: pass
        posten = [{"b": s(lbl), "u": s(ref or ""), "d": s(dat or "")}
                  for lbl, ref, dat in con.execute(
                      "SELECT label, reference, item_date FROM annex_item "
                      "WHERE source_file = ? ORDER BY seq", (src,))]
        if posten: eintrag["p"] = posten
        schluessel = bundle or f"archiv:{archive_id}"
        beiblatt_je_bundle.setdefault(schluessel, []).append(eintrag)

    beiblaetter, b_ix = [], {}
    for d_id, bundle, archive_id in con.execute(
            "SELECT id, bundle_key, archive_id FROM document WHERE status='ok'"):
        if d_id not in doc_ix: continue
        # Beide Schlüssel sammeln, nicht beim ersten abbrechen. Innerhalb eines
        # Bündels trägt nicht jedes Beiblatt einen bundle_key: der Vordruck der
        # Anbauabnahme nennt gar kein Gutachten, hängt also nur am Archiv. Wer
        # nach dem Bündeltreffer aufhört, verliert ihn.
        gesammelt, gesehen = [], set()
        for k in (bundle, f"archiv:{archive_id}"):
            for eintrag in (beiblatt_je_bundle.get(k) or []):
                kennung = json.dumps(eintrag, ensure_ascii=False, sort_keys=True)
                if kennung in gesehen: continue
                gesehen.add(kennung); gesammelt.append(eintrag)
        if not gesammelt: continue
        gesammelt.sort(key=lambda e: (e["art"], e.get("t", -1)))
        key = json.dumps(gesammelt, ensure_ascii=False, sort_keys=True)
        if key not in b_ix:
            b_ix[key] = len(beiblaetter); beiblaetter.append(gesammelt)
        docs[doc_ix[d_id]]["bb"] = b_ix[key]

    uebersprungen = con.execute(
        "SELECT COUNT(*) FROM document WHERE status = 'skipped'").fetchone()[0]
    gelesen = con.execute("SELECT COUNT(*) FROM annex_sheet").fetchone()[0]
    summary["annexes"] = {"total": uebersprungen, "read": gelesen}

    # ---------------------------------------------------------------- Feld K
    # Der Suchindex für die Genehmigungsnummer aus der Zulassungsbescheinigung.
    # Grundnummer -> die Fahrzeuge, die darunter laufen, als [Marke, Bezeichnung].
    # Nur Zeilen mit belegtem Hersteller, denn nur die stehen auch im Markenindex.
    # Sortiert ausgegeben, damit die Datei bei gleichen Daten gleich bleibt.
    appr = collections.defaultdict(set)
    for base, make, des in con.execute("""
            SELECT DISTINCT ra.base, m.canonical, r.designation
            FROM row_approval ra
            JOIN vehicle_row r ON r.id = ra.row_id
            JOIN document d    ON d.id = r.document_id
            JOIN make m        ON m.id = r.make_id
            WHERE ra.base IS NOT NULL AND r.make_confidence = 'certain'
              AND d.status = 'ok' AND r.designation IS NOT NULL"""):
        appr[base].add((make, des))
    appr_out = {b: sorted([m, d] for m, d in v) for b, v in sorted(appr.items())}
    summary["approvals"] = len(appr_out)

    return {"summary": summary, "reworks": crew, "codes": codes_out, "docs": docs,
            "pool": {"codes": P_codes.items, "str": P_str.items, "list": P_list.items},
            "rows": crows, "appr": appr_out, "hinweise": hinweise,
            "beiblatt": beiblaetter}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--db", default=DB)
    ap.add_argument("--out", default=OUT)
    args = ap.parse_args()
    con = sqlite3.connect(args.db)
    payload = build(con)
    # Die Prüfsumme steht über allem ausser sich selbst: erst serialisieren,
    # dann stempeln, dann schreiben. Gleiche Daten ergeben gleiche Summe.
    roh = json.dumps(payload, ensure_ascii=False, separators=(",", ":"),
                     sort_keys=True).encode("utf-8")
    payload["summary"]["pruefsumme"] = hashlib.sha256(roh).hexdigest()[:8]
    os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
    with open(args.out, "w", encoding="utf-8") as fh:
        json.dump(payload, fh, ensure_ascii=False, separators=(",", ":"))
    s = payload["summary"]
    print(f"  {s['docs']} Dokumente · {s['rows']:,} belegte Fahrzeugzeilen · "
          f"{s['makes']} Marken · {s['codes']} Codes ({s['defined']} mit Wortlaut) · "
          f"{s['reworks']} Nacharbeitsprofile".replace(",", "."))
    print(f"  {s['unattributed']} Zeilen ohne Beleg in {s['open_documents']} "
          f"Dokumenten — nicht im Index")
    if torque_verworfen:
        dateien = sorted({q for q, _ in torque_verworfen})
        werte = sorted({nm for _, nm in torque_verworfen})
        print(f"  {len(torque_verworfen)} unplausible Anzugsmomente verworfen "
              f"({', '.join(str(w) + ' Nm' for w in werte)}) "
              f"in {len(dateien)} Dokumenten — das Blatt zeigt dort keinen Wert")
        for q in dateien:
            print(f"      {q}")
    print(f"  {os.path.getsize(args.out):,} Bytes -> {args.out}".replace(",", "."))
    con.close()

if __name__ == "__main__":
    main()
