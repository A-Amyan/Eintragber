"""Reconcile the source census with the latest text, table and visual reviews."""
from collections import Counter, defaultdict
from contextlib import closing
from hashlib import file_digest, sha256
import json
from pathlib import Path
import sqlite3
import zlib

import pypdfium2 as pdfium
from pypdfium2 import raw as pdfium_raw

from finalize_targeted_wheel_review import DB
from inventory_information import key

CATALOG = DB.with_name("wheel-catalog.sqlite")
REPORT = DB.with_name("source-census-verification.json")
SCHEMA = """
CREATE TABLE IF NOT EXISTS source_census_document(
 document TEXT PRIMARY KEY REFERENCES inventory_document, original_pdf_sha256 TEXT NOT NULL,
 embedded_pdf_sha256 TEXT NOT NULL, pages INTEGER NOT NULL, reason TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS source_census_page(
 document TEXT,page INTEGER,native_glyphs INTEGER NOT NULL,native_lines INTEGER NOT NULL,
 tables INTEGER NOT NULL,physical_cells INTEGER NOT NULL,grid_slots INTEGER NOT NULL,
 graphic_objects INTEGER NOT NULL,annotations INTEGER NOT NULL,ocr_words INTEGER NOT NULL,
 image_sha256 TEXT NOT NULL,reason TEXT NOT NULL,
 PRIMARY KEY(document,page),FOREIGN KEY(document,page) REFERENCES inventory_page
);
CREATE TABLE IF NOT EXISTS source_census_ocr_mark(
 document TEXT,page INTEGER,ordinal INTEGER,graphic_item INTEGER REFERENCES inventory_item,
 state TEXT NOT NULL,reason TEXT NOT NULL,
 PRIMARY KEY(document,page,ordinal), FOREIGN KEY(document,page,ordinal) REFERENCES raster_word
);
DROP VIEW IF EXISTS comprehensive_inventory;
CREATE VIEW comprehensive_inventory AS
 SELECT p.id,p.document,p.filename,p.page,p.lines,coalesce(fs.literal_bbox,p.bbox) AS bbox,p.image_sha256,
 p.kind,p.source_key,p.source_literal,
 coalesce(n.literal,p.verified_or_observed_value) AS recorded_literal,
 coalesce(b.value,p.structured_payload,p.source_payload) AS recorded_payload,
 coalesce(fs.field,n.role,c.role,f.role,r.role,b.scope,v.classification) AS field_or_role,
 coalesce(fs.condition_code,cl.code) AS condition_code,
 coalesce(fs.scope_kind,c.scope,f.scope,r.scope,b.scope) AS scope,
 coalesce(fs.anchor,f.header_item,b.prior_reading,b.representative,v.representative) AS scope_anchor,
 CASE WHEN n.state='bound' THEN 'reviewed_line_bound'
      WHEN n.state='open' THEN 'meaning_unresolved'
      WHEN s.state IN ('handwriting_unresolved','seal_read_handwriting_open') THEN 'visual_detail_unresolved'
      WHEN p.final_state IN ('scope_open','literal_decoded_scope_open') THEN 'scope_unresolved'
      ELSE p.final_state END AS state,
 coalesce(n.reason,p.final_reason) AS reason
 FROM full_component_evidence p
 LEFT JOIN native_line_followup n ON n.item=p.id LEFT JOIN native_line_final_scope fs ON fs.item=p.id
 LEFT JOIN scope_cell_role c ON c.item=p.id
 LEFT JOIN (SELECT item,group_concat(DISTINCT role) AS role,group_concat(DISTINCT scope) AS scope,
            CASE WHEN count(DISTINCT header_item)=1 THEN min(header_item) END AS header_item
            FROM field_binding GROUP BY item) f ON f.item=p.id
 LEFT JOIN (SELECT item,group_concat(DISTINCT role) AS role,group_concat(DISTINCT scope) AS scope
            FROM source_role_disposition GROUP BY item) r ON r.item=p.id
 LEFT JOIN full_illustration_binding b ON b.item=p.id
 LEFT JOIN graphic_visual_disposition v ON v.item=p.id LEFT JOIN full_seal_signature_reading s ON s.item=p.id
 LEFT JOIN full_native_clause_link cl ON cl.item=p.id;
CREATE VIEW IF NOT EXISTS comprehensive_item_evidence AS
 SELECT item,'field' AS evidence_type,role AS relation,header_item AS anchor,NULL AS external_key,literal AS value,scope FROM field_binding
 UNION ALL SELECT item,'scope',relation,evidence,NULL,NULL,NULL FROM item_scope_evidence
 UNION ALL SELECT item,'native_line',role,evidence,NULL,NULL,NULL FROM native_line_followup_anchor
 UNION ALL SELECT item,evidence_table,relation,NULL,evidence_key,NULL,NULL FROM inventory_relation
 UNION ALL SELECT item,'application_field',field,NULL,application,literal,method FROM full_application_field WHERE item IS NOT NULL
 UNION ALL SELECT item,'condition',role,NULL,application || ':' || code,NULL,field FROM full_condition_anchor WHERE item IS NOT NULL;
CREATE VIEW IF NOT EXISTS comprehensive_inventory_open AS
 SELECT * FROM comprehensive_inventory WHERE state IN ('meaning_unresolved','visual_detail_unresolved','scope_unresolved');
CREATE TABLE IF NOT EXISTS source_census_ocr_visual_mark(
 document TEXT,page INTEGER,ordinal INTEGER,source_item INTEGER REFERENCES inventory_item,
 literal TEXT,kind TEXT NOT NULL,evidence_bbox TEXT NOT NULL,crop_sha256 TEXT NOT NULL,reason TEXT NOT NULL,
 PRIMARY KEY(document,page,ordinal), FOREIGN KEY(document,page,ordinal) REFERENCES raster_word
);
DROP VIEW IF EXISTS comprehensive_ocr_inventory;
CREATE VIEW comprehensive_ocr_inventory AS
 SELECT w.document,i.filename,w.page,w.ordinal,w.native_lines AS lines,w.bbox AS raw_bbox,
 coalesce(vm.evidence_bbox,f.evidence_bbox,nd.review_bbox,im.review_bbox,w.bbox) AS evidence_bbox,p.image_sha256,
 w.raw AS ocr_literal,w.native_literal,
 CASE WHEN f.ordinal IS NOT NULL THEN f.confirmed_literal
      WHEN v.ordinal IS NOT NULL THEN v.observed_literal
      WHEN vm.ordinal IS NOT NULL THEN vm.literal
      WHEN m.ordinal IS NOT NULL THEN NULL
      WHEN a.state IN ('existing_visual_literal','native_crop_edge_agrees') THEN w.raw
      WHEN a.state='reviewed_image_region' THEN NULL
      WHEN w.state='native_geometry_agrees' THEN w.native_literal END AS recorded_literal,
 coalesce(vm.source_item,m.graphic_item,a.source_item) AS source_item,
 coalesce(vm.crop_sha256,f.crop_sha256,nd.crop_sha256,im.crop_sha256) AS crop_sha256,
 CASE WHEN f.ordinal IS NOT NULL THEN f.state
      WHEN v.ordinal IS NOT NULL THEN 'visually_confirmed_previous_pass'
      WHEN vm.ordinal IS NOT NULL THEN 'visual_mark_' || vm.kind
      WHEN m.ordinal IS NOT NULL THEN m.state
      WHEN a.state='reviewed_image_region' THEN 'visual_region_scope_only'
      WHEN a.ordinal IS NOT NULL THEN a.state
      WHEN w.state='native_geometry_agrees' THEN 'native_and_ocr_aligned'
      ELSE 'unresolved' END AS state,
 coalesce(f.reason,v.reason,vm.reason,m.reason,a.reason,
          CASE WHEN w.state='native_geometry_agrees' THEN 'Raster token agrees with the aligned native reading.'
          ELSE 'No reviewed evidence selects the reading.' END) AS reason
 FROM raster_word w JOIN inventory_document i USING(document) JOIN inventory_page p USING(document,page)
 LEFT JOIN raster_region_assessment a USING(document,page,ordinal)
 LEFT JOIN ocr_disagreement_followup f USING(document,page,ordinal)
 LEFT JOIN raster_visual_confirmation v USING(document,page,ordinal)
 LEFT JOIN raster_numeric_review_detail nd USING(document,page,ordinal)
 LEFT JOIN raster_image_only_review im USING(document,page,ordinal)
 LEFT JOIN source_census_ocr_mark m USING(document,page,ordinal)
 LEFT JOIN source_census_ocr_visual_mark vm USING(document,page,ordinal);
CREATE VIEW IF NOT EXISTS comprehensive_application_open AS
 SELECT w.application,w.document,d.filename,w.page,w.lines,w.bbox,i.field,
 coalesce(f.state,i.state) AS state,coalesce(f.reason,i.reason) AS reason,
 coalesce(f.note_de,w.workshop_note) AS workshop_note,i.source_candidates
 FROM inventory_application_issue i JOIN inventory_workshop w USING(application)
 JOIN inventory_document d USING(document)
 LEFT JOIN workshop_followup f USING(application,field)
 WHERE f.application IS NULL OR f.state='scope_open';
"""


def open_catalog():
    db = sqlite3.connect(CATALOG.as_uri() + "?mode=ro", uri=True)
    db.row_factory = sqlite3.Row
    return db


def data(rows, name):
    return {r[name]:r for r in rows}


def equal_geometry(left,right):
    return json.loads(left) == json.loads(right)


def verify_blocks(src, items, position, glyph_count):
    owners = []
    line_total = 0
    for r in src.execute("SELECT * FROM block WHERE document=? AND page=?",position):
        kind = "ocr_line" if r["kind"].startswith("ocr_") else "native_line"
        i = items[kind].pop(r["id"])
        assert json.loads(i["lines"]) == [r["seq"]] and i["literal"] == r["raw"], (position,r["seq"])
        if kind == "native_line":
            line_total += 1
            owners.extend(json.loads(zlib.decompress(r["members"])))
    assert not items["native_line"] and not items["ocr_line"]
    assert sorted(owners) == list(range(glyph_count)), position
    return line_total


def verify_tables(src, out, items, position):
    tables = data(src.execute("SELECT * FROM category_table WHERE document=? AND page=?",position), "id")
    seen = data(out.execute("SELECT * FROM inventory_table WHERE document=? AND page=?",position), "table_id")
    assert tables.keys() == seen.keys(), position
    for name,t in tables.items():
        assert equal_geometry(t["bbox"],seen[name]["bbox"])
    cells = list(src.execute("SELECT * FROM table_cell_verification WHERE document=? AND page=?",position))
    for c in cells:
        i = items["table_cell"].pop(c["cell_id"])
        assert equal_geometry(i["bbox"],c["bbox"]) and equal_geometry(i["lines"],c["lines"])
        assert i["literal"] == c["raw"]
    slots = list(src.execute("""SELECT v.* FROM table_slot_verification v JOIN category_table t ON t.id=v.table_id
                                WHERE t.document=? AND t.page=?""",position))
    for s in slots:
        i = items["table_slot"].pop(key(s["table_id"],s["row_index"],s["col_index"]))
        assert equal_geometry(i["bbox"],s["bbox"])
        assert json.loads(i["value"]) == s["state"]
    assert not items["table_cell"] and not items["table_slot"]
    assert not src.execute("SELECT 1 FROM table_unassigned_glyph WHERE document=? AND page=? LIMIT 1",position).fetchone()
    return len(tables),len(cells),len(slots)


def verify_graphics(src, items, position, visuals):
    regions = src.execute("SELECT * FROM visual_region WHERE document=? AND page=? ORDER BY seq",position).fetchall()
    assert len(regions) == len(visuals)
    thin = []
    for n,(v,r) in enumerate(zip(visuals,regions),1):
        assert r["seq"] == n and r["kind"] == v["kind"] and json.loads(r["bbox"]) == v["bbox"]
        i = items["visual_"+v["kind"]].pop(key(*position,n))
        assert json.loads(i["bbox"]) == v["bbox"], (position,n)
        if v["kind"] in ("rect","line"):
            x,y,u,w = v["bbox"]
            if min(u-x,w-y) <= 1:
                thin.append((i["id"],x,y,u,w))
    assert not any(items[k] for k in items if k.startswith("visual_"))
    return len(regions),thin


def covered_length(intervals, start, stop):
    covered = 0
    edge = start
    for a,b in sorted(intervals):
        if b > edge:
            covered += max(0,min(stop,b) - max(edge,a))
            edge = min(stop,b)
    return covered


def mark_evidence(out, position, strokes):
    for w in out.execute("""SELECT w.ordinal,w.raw,w.bbox FROM raster_word w JOIN raster_region_assessment a
       USING(document,page,ordinal) WHERE w.document=? AND w.page=? AND a.state='possible_layout_mark'""",position):
        x,y,u,v = json.loads(w["bbox"])
        matches = []
        vertical = defaultdict(list)
        for item,a,b,c,d in strokes:
            if w["raw"] == "|" and c-a <= 1 and d > y and b < v:
                mid = (a+c)/2
                if x-1.5 <= mid <= u+1.5:
                    vertical[round(mid,1)].append((item,b,d))
            if w["raw"] in ("_","__","—","-") and d-b <= 1 and c-a >= 1.5*(u-x):
                if y-1.5 <= (b+d)/2 <= v+1.5 and a <= x+1.5 and c >= u-1.5:
                    matches.append((abs((y+v-b-d)/2),item))
        for mid,group in vertical.items():
            if covered_length([(b,d) for _,b,d in group],y,v) >= .72*(v-y):
                evidence = max(group,key=lambda s:min(s[2],v)-max(s[1],y))
                matches.append((abs((x+u)/2-mid),evidence[0]))
        if matches:
            graphic = min(matches)[1]
            state = "ocr_stroke_explained"
            why = "The OCR bar follows a corroborating thin vector stroke or collinear segments across the word box. No native text is matched."
        else:
            graphic = None
            state = "isolated_mark_role_unresolved"
            why = "An OCR punctuation mark has no matching native glyph or uniquely corroborated stroke. The raw reading and crop position are retained."
        out.execute("INSERT INTO source_census_ocr_mark VALUES (?,?,?,?,?,?)",(*position,w["ordinal"],graphic,state,why))


def verify_originals(src,out):
    out.execute("DELETE FROM source_census_ocr_mark")
    out.execute("DELETE FROM source_census_page")
    out.execute("DELETE FROM source_census_document")
    docs = src.execute("SELECT d.hash,d.path,d.pages,p.pdf FROM document d JOIN source_pdf p ON p.document=d.hash ORDER BY d.hash")
    for doc,path,count,pdf_bytes in docs:
        with Path(path).open("rb") as stream:
            original = file_digest(stream,"sha256").hexdigest()
        stored = sha256(pdf_bytes).hexdigest()
        assert original == stored == doc
        with closing(pdfium.PdfDocument(path)) as pdf:
            assert len(pdf) == count
            out.execute("INSERT INTO source_census_document VALUES (?,?,?,?,?)",
                        (doc,original,stored,count,"Original file and embedded source PDF have identical SHA-256 and independently checked page counts."))
            pages = src.execute("SELECT * FROM page WHERE document=? ORDER BY number",(doc,)).fetchall()
            assert len(pages) == count
            for p in pages:
                position = doc,p["number"]
                page_data = json.loads(zlib.decompress(p["objects"]))
                manifest = out.execute("SELECT * FROM inventory_page WHERE document=? AND page=?",position).fetchone()
                with closing(pdf[p["number"]-1]) as original_page:
                    assert all(abs(a-b)<=1 for a,b in zip(original_page.get_size(),(p["width"],p["height"])))
                    annotations = pdfium_raw.FPDFPage_GetAnnotCount(original_page)
                assert annotations == manifest["annotation_count"]
                image = src.execute("SELECT * FROM page_image WHERE document=? AND page=?",position).fetchone()
                assert sha256(image["png"]).hexdigest() == image["image_sha256"] == manifest["image_sha256"]
                items = defaultdict(dict)
                for i in out.execute("SELECT * FROM inventory_item WHERE document=? AND page=?",position):
                    items[i["kind"]][i["source_key"]] = i
                glyphs = len(page_data["chars"])
                assert glyphs == manifest["native_glyphs"]
                native = verify_blocks(src,items,position,glyphs)
                tables,cells,slots = verify_tables(src,out,items,position)
                objects,strokes = verify_graphics(src,items,position,page_data["visuals"])
                assert annotations == len(items["pdf_annotation"])
                mark_evidence(out,position,strokes)
                words = out.execute("SELECT count(*) FROM raster_word WHERE document=? AND page=?",position).fetchone()[0]
                out.execute("INSERT INTO source_census_page VALUES (?,?,?,?,?,?,?,?,?,?,?,?)",
                            (*position,glyphs,native,tables,cells,slots,objects,annotations,words,image["image_sha256"],
                             "Every retained native glyph has one line owner. Exact table cells, grid slots and graphics agree with the retained extraction geometry."))


def link_condition_fields(out):
    linked = 0
    for r in out.execute("SELECT * FROM full_application_field WHERE item IS NULL").fetchall():
        assert r["method"] == "explicit_same_pdf_tire_condition"
        anchors = out.execute("""SELECT id,bbox,literal FROM inventory_item WHERE document=? AND page=?
                             AND kind='native_line' AND lines=?""",(r["document"],r["page"],r["lines"])).fetchall()
        matches = [a["id"] for a in anchors if equal_geometry(a["bbox"],r["bbox"])
                   and a["literal"].strip() == r["literal"].strip()]
        assert len(matches) == 1 and r["literal"].startswith("57F)")
        out.execute("UPDATE full_application_field SET item=? WHERE application=? AND field=?",
                    (matches[0],r["application"],r["field"]))
        linked += 1
    return linked


def stats(out, linked):
    assert out.execute("PRAGMA integrity_check").fetchone()[0] == "ok"
    assert not out.execute("PRAGMA foreign_key_check").fetchall()
    assert not out.execute("""SELECT 1 FROM inventory_token t JOIN inventory_item i ON i.id=t.item
       WHERE substr(i.literal,start_offset+1,end_offset-start_offset)<>t.literal LIMIT 1""").fetchone()
    assert out.execute("SELECT count(*) FROM comprehensive_inventory").fetchone()[0] == out.execute("SELECT count(*) FROM inventory_item").fetchone()[0]
    assert out.execute("SELECT count(*) FROM comprehensive_ocr_inventory").fetchone()[0] == out.execute("SELECT count(*) FROM raster_word").fetchone()[0]
    assert not out.execute("""SELECT 1 FROM comprehensive_inventory WHERE (bbox IS NULL AND lines='[]')
       OR reason IS NULL OR trim(reason)='' LIMIT 1""").fetchone()
    assert not out.execute("""SELECT 1 FROM comprehensive_ocr_inventory WHERE raw_bbox IS NULL
       OR reason IS NULL OR trim(reason)='' LIMIT 1""").fetchone()
    assert not out.execute("""SELECT 1 FROM comprehensive_ocr_inventory WHERE state IN ('unresolved','native_readers_disagree','image_only_candidate') LIMIT 1""").fetchone()
    page = dict(out.execute("""SELECT count(*) AS pages,sum(native_glyphs) AS native_glyphs,sum(native_lines) AS native_lines,
       sum(tables) AS tables,sum(physical_cells) AS physical_cells,sum(grid_slots) AS grid_slots,sum(graphic_objects) AS graphic_objects,
       sum(annotations) AS annotations,sum(ocr_words) AS ocr_words FROM source_census_page""").fetchone())
    assert page["pages"] == 422 and page["physical_cells"] == 24049
    return {
        "documents":out.execute("SELECT count(*) FROM source_census_document").fetchone()[0],
        "page_totals":page,
        "component_items":out.execute("SELECT count(*) FROM comprehensive_inventory").fetchone()[0],
        "open_component_details":dict(out.execute("SELECT state,count(*) FROM comprehensive_inventory_open GROUP BY state")),
        "ocr_observations":dict(out.execute("SELECT state,count(*) FROM comprehensive_ocr_inventory GROUP BY state")),
        "open_application_fields":dict(out.execute("SELECT field,count(*) FROM comprehensive_application_open GROUP BY field")),
        "native_token_observations":out.execute("SELECT count(*) FROM inventory_token").fetchone()[0],
        "reviewed_ocr_disagreements":out.execute("""SELECT count(*) FROM raster_region_assessment a
            JOIN comprehensive_ocr_inventory o USING(document,page,ordinal)
            WHERE a.state='native_readers_disagree' AND o.state<>'unresolved'""").fetchone()[0],
        "explicit_57F_fields_with_source_link":out.execute("""SELECT count(*) FROM full_application_field
            WHERE field='axle_condition_57F' AND item IS NOT NULL""").fetchone()[0],
        "integrity_check":"ok",
        "foreign_key_violations":0,
    }


def main():
    with closing(open_catalog()) as src,closing(sqlite3.connect(DB)) as out:
        out.row_factory = sqlite3.Row
        out.execute("PRAGMA foreign_keys=ON")
        out.execute("PRAGMA busy_timeout=5000")
        out.executescript(SCHEMA)
        with out:
            verify_originals(src,out)
            linked = link_condition_fields(out)
            report = stats(out,linked)
    REPORT.write_text(json.dumps(report,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    print(json.dumps(report,ensure_ascii=False))


if __name__ == "__main__":
    main()

















