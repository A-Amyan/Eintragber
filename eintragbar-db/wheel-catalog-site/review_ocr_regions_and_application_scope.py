"""Persist visual OCR decisions and separate type-level scope from row-wide fitment."""
from collections import Counter, defaultdict
from contextlib import closing
from hashlib import file_digest, sha256
from io import BytesIO
import json
from pathlib import Path
import re
import sqlite3

from PIL import Image

from verify_source_census import DB, REPORT, open_catalog

MANIFEST = DB.with_name("visual-region-ocr-601-decisions.jsonl")
SUMMARY = DB.with_name("ocr-regions-and-application-scope-review.json")
SCHEMA = """
CREATE TABLE IF NOT EXISTS ocr_visual_region_review(
 document TEXT,page INTEGER,ordinal INTEGER,source_item INTEGER NOT NULL REFERENCES inventory_item,
 representative_document TEXT NOT NULL,representative_page INTEGER NOT NULL,representative_ordinal INTEGER NOT NULL,
 crop_sha256 TEXT NOT NULL,source_image_sha256 TEXT NOT NULL,visible_literal TEXT,kind TEXT NOT NULL,
 reason TEXT NOT NULL,evidence_bbox TEXT NOT NULL,region_value TEXT,
 PRIMARY KEY(document,page,ordinal),FOREIGN KEY(document,page,ordinal) REFERENCES raster_word,
 FOREIGN KEY(representative_document,representative_page,representative_ordinal) REFERENCES raster_word
);
CREATE TABLE IF NOT EXISTS application_scope_recheck(
 application TEXT REFERENCES inventory_workshop,field TEXT,document TEXT,page INTEGER,lines TEXT NOT NULL,bbox TEXT NOT NULL,
 state TEXT NOT NULL,reason TEXT NOT NULL,note_de TEXT NOT NULL,verified_scope TEXT NOT NULL,
 PRIMARY KEY(application,field), FOREIGN KEY(document,page) REFERENCES inventory_page
);
CREATE TABLE IF NOT EXISTS application_scope_reference(
 application TEXT,field TEXT,role TEXT NOT NULL,document TEXT,page INTEGER,lines TEXT NOT NULL,bbox TEXT NOT NULL,
 literal TEXT NOT NULL,condition_code TEXT,
 PRIMARY KEY(application,field,role,document,page,lines),
 FOREIGN KEY(application,field) REFERENCES application_scope_recheck,
 FOREIGN KEY(document,page) REFERENCES inventory_page
);
CREATE TABLE IF NOT EXISTS application_type_torque(
 application TEXT REFERENCES inventory_workshop,vehicle_type TEXT,torque_nm INTEGER,
 document TEXT,page INTEGER,lines TEXT NOT NULL,bbox TEXT NOT NULL,
 hardware_literal TEXT NOT NULL,state TEXT NOT NULL,reason TEXT NOT NULL,
 PRIMARY KEY(application,vehicle_type,torque_nm), FOREIGN KEY(document,page) REFERENCES inventory_page
);
CREATE VIEW IF NOT EXISTS application_scope_recheck_open AS
 SELECT a.*,d.filename FROM application_scope_recheck a JOIN inventory_document d USING(document)
 WHERE a.state<>'row_wide_value_bound';
"""

OCR_INPUT = """
SELECT w.document,w.page,w.ordinal,w.raw,w.bbox,p.image_sha256,i.id AS source_item,
       coalesce(g.representative,i.id) AS representative,p0.recorded_literal,p0.recorded_payload
FROM raster_word w JOIN raster_region_assessment a USING(document,page,ordinal)
JOIN inventory_item i ON i.id=a.source_item JOIN inventory_page p USING(document,page)
LEFT JOIN inventory_visual_group g ON g.item=i.id
LEFT JOIN comprehensive_inventory p0 ON p0.id=i.id
WHERE a.state='reviewed_image_region' ORDER BY w.document,w.page,w.ordinal
"""

READ_REASON = {
 "logo_text": "Printed logo lettering is visible in the source crop. It identifies branding, not an application field.",
 "logo_fragment": "The crop isolates incomplete logo letters or a logo stroke. The surrounding logo remains cited; this OCR token has no standalone reading.",
 "diagram_label": "The label is legible in the diagram. Its scope is the source illustration and its coordinate convention.",
 "diagram_annotation_fragment": "The OCR window clips an angular annotation in the wheel-coverage drawing. The full illustration is cited; no standalone angle is inferred from this fragment.",
 "diagram_stroke": "The crop shows a line, arc, tick, or arrow from the drawing. The OCR characters do not represent a printed field.",
 "handwriting_unreadable": "The crop contains ink from a handwritten signature. The source does not establish a reliable reading of this fragment.",
 "handwriting_partial": "The handwritten opening resembles Th. in the source image. The remainder and signer identity are unresolved.",
}

# Section anchors checked against the original PDF. A multiline type list uses
# every printed continuation before the next torque entry.
TORQUE = {
 "0e35494a": (4,[37,38],[(110,39,39),(120,40,40)]),
 "a372fabb": (1,[40,43],[(110,45,46),(120,47,47),(126,48,48),(130,49,49),(133,50,50),(135,51,51),(140,52,52)]),
 "bd836484": (1,[49,50],[(110,52,53),(120,54,54),(126,55,55),(130,56,56),(135,57,57),(140,58,58)]),
}
OEM = {"0c23de1a":(2,[55,56,57]),"265e772e":(2,[8,9,10])}


def pack(value):
    return json.dumps(value, ensure_ascii=False, separators=(",",":"))


def check_original(src, document):
    path = Path(src.execute("SELECT path FROM document WHERE hash=?",(document,)).fetchone()[0])
    with path.open("rb") as stream:
        assert file_digest(stream,"sha256").hexdigest() == document, path


def review_ocr(src, out, checked):
    decisions = {}
    for line in MANIFEST.read_text(encoding="utf-8-sig").splitlines():
        if line.strip():
            representative,h,raw,n,doc,p,ordinal,kind,literal = json.loads(line)
            decisions[(representative,raw,h)] = (n,doc,p,ordinal,kind,literal)
    assert len(decisions) == 140
    counts = Counter()
    position = None
    for row in out.execute(OCR_INPUT).fetchall():
        k = row["document"],row["page"]
        if row["document"] not in checked:
            check_original(src,row["document"])
            checked.add(row["document"])
        if position != k:
            p = src.execute("""SELECT png,width,height,image_sha256 FROM page_image i JOIN page p
                ON p.document=i.document AND p.number=i.page WHERE i.document=? AND i.page=?""",k).fetchone()
            assert sha256(p["png"]).hexdigest() == p["image_sha256"] == row["image_sha256"]
            im = Image.open(BytesIO(p["png"])).convert("RGB")
            w,h = p["width"],p["height"]
            position = k
        x,y,u,v = json.loads(row["bbox"])
        box = [max(0,x-4),max(0,y-3),min(w,u+4),min(h,v+3)]
        cr = im.crop(tuple(int(a*f) for a,f in zip(box,(im.width/w,im.height/h,im.width/w,im.height/h))))
        digest = sha256(str(cr.size).encode()+cr.tobytes()).hexdigest()
        identity = row["representative"],row["raw"],digest
        n,doc,p,ordinal,kind,value = decisions[identity]
        counts[identity] += 1
        reason = READ_REASON[kind]
        if n>1:
            reason += " The crop has identical pixel bytes to the visually read representative."
        context = row["recorded_literal"] or row["recorded_payload"]
        out.execute("""INSERT OR REPLACE INTO ocr_visual_region_review VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?)""",
                    (*k,row["ordinal"],row["source_item"],doc,p,ordinal,digest,row["image_sha256"],
                     value,kind,reason,pack(box),context))
        out.execute("INSERT OR REPLACE INTO source_census_ocr_visual_mark VALUES (?,?,?,?,?,?,?,?,?)",
                    (*k,row["ordinal"],row["source_item"],value,kind,pack(box),digest,reason))
    assert len(counts) == 140 and sum(counts.values()) == 601
    assert all(n == decisions[k][0] for k,n in counts.items())


def source_lines(db,doc,page,lines):
    rows = []
    for line in lines:
        r = db.execute("""SELECT id,literal,bbox FROM inventory_item WHERE kind='native_line'
                          AND document=? AND page=? AND lines=?""",(doc,page,pack([line]))).fetchone()
        assert r and r["bbox"], (doc,page,line)
        rows.append(r)
    return rows


def add_ref(db, row, role, doc, page, lines, bbox, text, code=None):
    assert lines not in (None,"[]") or bbox not in (None,"[]")
    db.execute("INSERT OR IGNORE INTO application_scope_reference VALUES (?,?,?,?,?,?,?,?,?)",
               (row["application"],row["field"],role,doc,page,lines or "[]",bbox or "[]",text,code))


def save_scope(db,row,state,reason,note,detail):
    db.execute("INSERT OR REPLACE INTO application_scope_recheck VALUES (?,?,?,?,?,?,?,?,?,?)",
               (row["application"],row["field"],row["document"],row["page"],row["lines"],row["bbox"],
                state,reason,note,pack(detail)))
    add_ref(db,row,"application_region",row["document"],row["page"],row["lines"],row["bbox"],"Application row or tire cell")
    for r in db.execute("""SELECT * FROM full_application_field WHERE application=? AND field IN
                 ('vehicle_type','type_approval','tire','tire_with_conditions','row_conditions','tire_conditions')""",
                 (row["application"],)):
        add_ref(db,row,"printed_"+r["field"],r["document"],r["page"],r["lines"],r["bbox"],r["literal"])


def review_axle(src,db,row,app):
    key = app["table_id"],app["row_index"]
    review = src.execute("SELECT * FROM axle_review_result WHERE table_id=? AND row_index=?",key).fetchone()
    assert review and review["mounting_axle"] is None
    refs = src.execute("""SELECT s.*,r.relation FROM axle_row_source r JOIN axle_review_source s ON s.id=r.source_id
                         WHERE r.table_id=? AND r.row_index=?""",key).fetchall()
    brakes = [r for r in refs if r["kind"]=="brake_dependent_axle_exclusion"]
    mixed = [r for r in refs if r["kind"] in ("awd_equal_rolling_circumference","awd_mixed_sizes_prohibited")]
    pairs = db.execute("SELECT * FROM axle_pair_followup WHERE application=?",(row["application"],)).fetchall()
    note = review["workshop_note"]
    if brakes:
        state = "vehicle_brake_exclusion_axis_open"
        reason = ("The printed clause excludes vehicle variants with the stated brakes. The axle named in it "
                  "locates those brakes. It does not establish an alternative wheel mounting axle.")
        note = ("Bremsausführung am Fahrzeug anhand der zitierten Auflage prüfen. Bei Übereinstimmung ist die "
                "betroffene Fahrzeugausführung ausgeschlossen. Die Montageachse bleibt ungeklärt.")
    elif mixed:
        state = "awd_mixed_tire_rule_axis_open"
        reason = ("The AWD rule limits mixed sizes or requires equal rolling circumference. "
                  "It gives no mounting position for the tire in this row.")
    elif pairs:
        state = "paired_table_size_absent_axis_open"
        reason = "The linked front/rear comparison lacks the exact application tire size in either column."
    else:
        state = "axis_not_specified"
        reason = ("The cited application region and available report/annex scope contain no binding front or rear "
                  "designation for this tire. Axle mentions for other components do not determine mounting position.")
    detail = {"brake_conditions":[{"code":r["code"],"brake_location":r["axle"]} for r in brakes],
              "mixed_tire_codes":sorted({r["code"] for r in mixed}),"checked_pair_references":len(pairs)}
    save_scope(db,row,state,reason,note,detail)
    for r in refs:
        add_ref(db,row,r["relation"],r["document"],r["page"],r["lines"],r["bboxes"],r["literal"],r["code"])
    for p in pairs:
        a = db.execute("SELECT lines,bbox,literal FROM inventory_item WHERE id=?",(p["pair_item"],)).fetchone()
        add_ref(db,row,"conditional_pair_size_absent",p["document"],p["page"],a["lines"],a["bbox"],a["literal"],p["code"])


def review_torque(db,row):
    doc = row["document"]
    prefix = doc[:8]
    if prefix in OEM:
        pg,lines = OEM[prefix]
        refs = source_lines(db,doc,pg,lines)
        assert refs[0]["literal"].strip().startswith("33)")
        note = ("Serienmäßige Befestigungsteile und Zubehör gemäß Auflage 33 verwenden. "
                "Anzugsmoment für die konkrete Fahrzeugausführung nach Herstellervorgabe ermitteln.")
        save_scope(db,row,"manufacturer_torque_required",
                   "The report requires original hardware and accessories. It supplies no numerical torque for this row.",
                   note,{"condition":"33","torque_nm":None})
        add_ref(db,row,"original_hardware_instruction",doc,pg,pack(lines),
                pack([json.loads(r["bbox"]) for r in refs])," ".join(r["literal"].strip() for r in refs),"33")
        return
    pg,hardware_lines,entries = TORQUE[prefix]
    hardware = source_lines(db,doc,pg,hardware_lines)
    hardware_text = " ".join(re.sub(r"^22\s+","",r["literal"].strip()) for r in hardware)
    field = db.execute("""SELECT literal FROM full_application_field WHERE application=? AND field='vehicle_type'""",
                       (row["application"],)).fetchone()
    types = {t.strip() for t in field["literal"].splitlines() if t.strip()}
    found = defaultdict(list)
    for nm,first,last in entries:
        ns = list(range(first,last+1))
        rr = source_lines(db,doc,pg,ns)
        text = " ".join(r["literal"].strip() for r in rr)
        match = re.search(r"(\d+)\s+Nm\s+für Typ\s*:\s*(.+)",text)
        assert match and int(match[1]) == nm, text
        printed = {t.strip() for t in match[2].split(";")}
        for typ in sorted(printed & types):
            found[typ].append((nm,ns,rr,text))
    assert set(found) == types, (prefix,types,found)
    values = {t:sorted({v[0] for v in arr}) for t,arr in found.items()}
    unique = {t:n[0] for t,n in values.items() if len(n)==1}
    overlap = {t:n for t,n in values.items() if len(n)>1}
    assert overlap
    state = "type_specific_values_row_open" if unique else "conflicting_printed_type_values"
    reason = ("Exact type tokens were compared against every relevant printed torque entry. "
              "One value applies only to each uniquely selected type. Overlapping selectors have no printed discriminator."
              if unique else "The same exact printed vehicle type selects different torque values, with no source qualifier to distinguish them.")
    parts = ["Anzugsmoment nur für den exakt passenden Fahrzeugtyp und die Befestigungsmittel übernehmen."]
    if unique:
        parts.append("Eindeutig: " + ", ".join(f"{t} {n} Nm" for t,n in sorted(unique.items())) + ".")
    parts.append("Mehrdeutig: " + ", ".join(f"{t} {' / '.join(map(str,n))} Nm" for t,n in sorted(overlap.items()))
                 + ". Vor Montage klären.")
    save_scope(db,row,state,reason," ".join(parts),{"unique_values_by_type":unique,"conflicting_values_by_type":overlap})
    add_ref(db,row,"torque_hardware_scope",doc,pg,pack(hardware_lines),
            pack([json.loads(r["bbox"]) for r in hardware]),hardware_text)
    for typ,arr in sorted(found.items()):
        for nm,ns,rr,text in arr:
            bbox = pack([json.loads(r["bbox"]) for r in rr])
            choice = "unique_for_exact_type" if typ in unique else "conflicting_for_exact_type"
            db.execute("""INSERT OR REPLACE INTO application_type_torque VALUES (?,?,?,?,?,?,?,?,?,?)""",
                       (row["application"],typ,nm,doc,pg,pack(ns),bbox,hardware_text,choice,
                        "Printed source selector matches the exact vehicle type. Scope is this report and its stated hardware."))
            add_ref(db,row,"torque_selector",doc,pg,pack(ns),bbox,text)


def review_applications(src,db,checked):
    apps = {r["id"]:r for r in src.execute("SELECT * FROM web_application")}
    counts = Counter()
    for row in db.execute("SELECT * FROM comprehensive_application_open ORDER BY document,page,application").fetchall():
        field = row["field"]
        counts[field] += 1
        if row["document"] not in checked:
            check_original(src,row["document"])
            checked.add(row["document"])
        app = apps[row["application"]]
        assert app["document"] == row["document"]
        if field=="mounting_axle":
            review_axle(src,db,row,app)
        else:
            assert field=="mounting_torque"
            review_torque(db,row)
    assert counts == {"mounting_axle":1515,"mounting_torque":145}


def main():
    with closing(open_catalog()) as src, closing(sqlite3.connect(DB)) as db:
        db.row_factory = sqlite3.Row
        db.execute("PRAGMA foreign_keys=ON")
        db.executescript(SCHEMA)
        checked = set()
        with db:
            review_ocr(src,db,checked)
            review_applications(src,db,checked)
            assert db.execute("SELECT count(*) FROM ocr_visual_region_review").fetchone()[0] == 601
            assert not db.execute("SELECT 1 FROM comprehensive_ocr_inventory WHERE state='visual_region_scope_only' LIMIT 1").fetchone()
            assert not db.execute("PRAGMA foreign_key_check").fetchall()
            assert db.execute("PRAGMA integrity_check").fetchone()[0]=="ok"
            ocr_states = dict(db.execute("SELECT state,count(*) FROM comprehensive_ocr_inventory GROUP BY state"))
            result = {
              "visually_reviewed":dict(db.execute("SELECT kind,count(*) FROM ocr_visual_region_review GROUP BY kind")),
              "application_scope": [dict(r) for r in db.execute("SELECT field,state,count(*) AS records FROM application_scope_recheck GROUP BY field,state")],
              "unique_type_torque_cases":db.execute("SELECT count(*) FROM application_type_torque WHERE state='unique_for_exact_type'").fetchone()[0],
              "application_evidence_links":db.execute("SELECT count(*) FROM application_scope_reference").fetchone()[0],
              "original_pdfs_rehashed":len(checked),
              "integrity_check":"ok","foreign_key_violations":0,
            }
    SUMMARY.write_text(json.dumps(result,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    previous = json.loads(REPORT.read_text(encoding="utf-8"))
    previous["ocr_observations"] = ocr_states
    previous["visual_region_followup"] = result
    REPORT.write_text(json.dumps(previous,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    print(pack(result))


if __name__=="__main__":
    main()




