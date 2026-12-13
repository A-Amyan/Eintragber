"""Persist visually reviewed punctuation and image marks remaining in the source census."""
from collections import Counter
from contextlib import closing
from hashlib import sha256
from io import BytesIO
import json
import sqlite3

from PIL import Image

from verify_source_census import DB, REPORT, SCHEMA, open_catalog, stats

READINGS = json.loads(r'''[["020d1c62759f55ef06f69c35767e37363f1bcaa20dedeebdb469643e19f55d92",1,11,".","letter_fragment",null,3],["020d1c62759f55ef06f69c35767e37363f1bcaa20dedeebdb469643e19f55d92",1,113,"..","printed_punctuation","..",null],["020d1c62759f55ef06f69c35767e37363f1bcaa20dedeebdb469643e19f55d92",1,121,"..","printed_punctuation","..",null],["020d1c62759f55ef06f69c35767e37363f1bcaa20dedeebdb469643e19f55d92",8,11,".","letter_fragment",null,3],["020d1c62759f55ef06f69c35767e37363f1bcaa20dedeebdb469643e19f55d92",14,211,"-","printed_punctuation","..",null],["020d1c62759f55ef06f69c35767e37363f1bcaa20dedeebdb469643e19f55d92",15,11,".","letter_fragment",null,3],["020d1c62759f55ef06f69c35767e37363f1bcaa20dedeebdb469643e19f55d92",16,11,".","letter_fragment",null,3],["020d1c62759f55ef06f69c35767e37363f1bcaa20dedeebdb469643e19f55d92",17,11,".","letter_fragment",null,3],["020d1c62759f55ef06f69c35767e37363f1bcaa20dedeebdb469643e19f55d92",18,11,".","letter_fragment",null,3],["020d1c62759f55ef06f69c35767e37363f1bcaa20dedeebdb469643e19f55d92",18,12,"|","letter_fragment",null,3],["020d1c62759f55ef06f69c35767e37363f1bcaa20dedeebdb469643e19f55d92",19,11,".","letter_fragment",null,3],["020d1c62759f55ef06f69c35767e37363f1bcaa20dedeebdb469643e19f55d92",19,12,"|","letter_fragment",null,3],["020d1c62759f55ef06f69c35767e37363f1bcaa20dedeebdb469643e19f55d92",19,208,",","printed_punctuation",",",null],["020d1c62759f55ef06f69c35767e37363f1bcaa20dedeebdb469643e19f55d92",20,11,".","letter_fragment",null,3],["020d1c62759f55ef06f69c35767e37363f1bcaa20dedeebdb469643e19f55d92",20,12,"|","letter_fragment",null,3],["020d1c62759f55ef06f69c35767e37363f1bcaa20dedeebdb469643e19f55d92",21,11,".","letter_fragment",null,3],["020d1c62759f55ef06f69c35767e37363f1bcaa20dedeebdb469643e19f55d92",22,11,".","letter_fragment",null,3],["020d1c62759f55ef06f69c35767e37363f1bcaa20dedeebdb469643e19f55d92",23,11,".","letter_fragment",null,3],["020d1c62759f55ef06f69c35767e37363f1bcaa20dedeebdb469643e19f55d92",24,11,".","letter_fragment",null,3],["020d1c62759f55ef06f69c35767e37363f1bcaa20dedeebdb469643e19f55d92",24,12,"|","letter_fragment",null,3],["020d1c62759f55ef06f69c35767e37363f1bcaa20dedeebdb469643e19f55d92",25,11,".","letter_fragment",null,3],["020d1c62759f55ef06f69c35767e37363f1bcaa20dedeebdb469643e19f55d92",26,11,".","letter_fragment",null,3],["020d1c62759f55ef06f69c35767e37363f1bcaa20dedeebdb469643e19f55d92",26,12,"|","letter_fragment",null,3],["020d1c62759f55ef06f69c35767e37363f1bcaa20dedeebdb469643e19f55d92",27,11,".","letter_fragment",null,3],["020d1c62759f55ef06f69c35767e37363f1bcaa20dedeebdb469643e19f55d92",27,12,"|","letter_fragment",null,3],["135a8ae767d8fb11450bd1898d64d21cfe0e706b7590488aed359f960d4fd8c0",5,209,".","printed_punctuation",".",null],["135a8ae767d8fb11450bd1898d64d21cfe0e706b7590488aed359f960d4fd8c0",5,247,".","printed_punctuation",".",null],["135a8ae767d8fb11450bd1898d64d21cfe0e706b7590488aed359f960d4fd8c0",5,285,".","printed_punctuation",".",null],["135a8ae767d8fb11450bd1898d64d21cfe0e706b7590488aed359f960d4fd8c0",5,323,".","printed_punctuation",".",null],["135a8ae767d8fb11450bd1898d64d21cfe0e706b7590488aed359f960d4fd8c0",5,361,".","printed_punctuation",".",null],["135a8ae767d8fb11450bd1898d64d21cfe0e706b7590488aed359f960d4fd8c0",5,399,".","printed_punctuation",".",null],["1881bb3c43dd10f8a079bc353c6fd62f8efa8c7f38c01212307fc1908a652b06",1,174,",","printed_punctuation",",",null],["1881bb3c43dd10f8a079bc353c6fd62f8efa8c7f38c01212307fc1908a652b06",4,35,",","printed_punctuation",",",null],["1881bb3c43dd10f8a079bc353c6fd62f8efa8c7f38c01212307fc1908a652b06",4,38,",","printed_punctuation",",",null],["2a62ba831b20c93e1c63e9ab28813987a91f8205a39b7dcafd1425061b5cbed4",3,141,"[|","table_boundary",null,null],["44226fbaba5048e53d35a81c19c26dadc6c1824657e4be8cc5a91c5f97a34f31",7,119,";","printed_punctuation",";",null],["484eeffce681eb5cd83dd6147110c20fdf1e3e03053e78dd3140e937495d9cac",4,141,"[|","table_boundary",null,null],["484eeffce681eb5cd83dd6147110c20fdf1e3e03053e78dd3140e937495d9cac",5,246,"[","table_boundary",null,null],["484eeffce681eb5cd83dd6147110c20fdf1e3e03053e78dd3140e937495d9cac",9,132,"[","table_boundary",null,null],["484eeffce681eb5cd83dd6147110c20fdf1e3e03053e78dd3140e937495d9cac",10,99,"[","table_boundary",null,null],["484eeffce681eb5cd83dd6147110c20fdf1e3e03053e78dd3140e937495d9cac",12,93,"[","table_boundary",null,null],["4c3245fc342ee1fb3c90c3ef1a6136680dd96c2903c0500a759ca973f8f7c818",5,92,",","printed_punctuation",",",null],["50460a04f551d814051457c0999712c29bbf7615a0738ed152fc6f207ad610b0",4,145,"[|","table_boundary",null,null],["50460a04f551d814051457c0999712c29bbf7615a0738ed152fc6f207ad610b0",9,70,"[","table_boundary",null,null],["539446bb4edb89f46d29d1c5f71ccf1d3cc72a0ef0c7a91006b40d709bab278e",5,49,",","printed_punctuation",",",null],["7cc4b405d20ec86a5a97fd47cc7402c11278a84d8ddda95b589d0dded92a2330",2,74,".","printed_punctuation",".",null],["7cc4b405d20ec86a5a97fd47cc7402c11278a84d8ddda95b589d0dded92a2330",3,54,"~~","table_boundary",null,null],["7cc4b405d20ec86a5a97fd47cc7402c11278a84d8ddda95b589d0dded92a2330",3,78,"~~","table_boundary",null,null],["7cc4b405d20ec86a5a97fd47cc7402c11278a84d8ddda95b589d0dded92a2330",3,109,"~~","table_boundary",null,null],["7cc4b405d20ec86a5a97fd47cc7402c11278a84d8ddda95b589d0dded92a2330",6,158,"..","printed_punctuation","..",null],["7cc4b405d20ec86a5a97fd47cc7402c11278a84d8ddda95b589d0dded92a2330",6,201,"..","printed_punctuation","..",null],["7cc4b405d20ec86a5a97fd47cc7402c11278a84d8ddda95b589d0dded92a2330",6,244,"..","printed_punctuation","..",null],["7cc4b405d20ec86a5a97fd47cc7402c11278a84d8ddda95b589d0dded92a2330",6,287,"..","printed_punctuation","..",null],["7cc4b405d20ec86a5a97fd47cc7402c11278a84d8ddda95b589d0dded92a2330",6,330,".","printed_punctuation",".",null],["7cc4b405d20ec86a5a97fd47cc7402c11278a84d8ddda95b589d0dded92a2330",6,369,".","printed_punctuation",".",null],["7cc4b405d20ec86a5a97fd47cc7402c11278a84d8ddda95b589d0dded92a2330",6,408,".","printed_punctuation",".",null],["7cc4b405d20ec86a5a97fd47cc7402c11278a84d8ddda95b589d0dded92a2330",7,45,".","printed_punctuation",".",null],["7cc4b405d20ec86a5a97fd47cc7402c11278a84d8ddda95b589d0dded92a2330",7,84,".","printed_punctuation",".",null],["7cc4b405d20ec86a5a97fd47cc7402c11278a84d8ddda95b589d0dded92a2330",8,257,">","diagram_markup",null,null],["7cc4b405d20ec86a5a97fd47cc7402c11278a84d8ddda95b589d0dded92a2330",8,270,">","diagram_markup",null,null],["7cc4b405d20ec86a5a97fd47cc7402c11278a84d8ddda95b589d0dded92a2330",8,374,")","diagram_markup",null,null],["7cc4b405d20ec86a5a97fd47cc7402c11278a84d8ddda95b589d0dded92a2330",9,114,">","diagram_markup",null,null],["7cc4b405d20ec86a5a97fd47cc7402c11278a84d8ddda95b589d0dded92a2330",9,184,".","printed_punctuation",".",null],["7cc4b405d20ec86a5a97fd47cc7402c11278a84d8ddda95b589d0dded92a2330",9,406,":","printed_punctuation",":",null],["7cc4b405d20ec86a5a97fd47cc7402c11278a84d8ddda95b589d0dded92a2330",9,426,"=","diagram_markup",null,null],["7cc4b405d20ec86a5a97fd47cc7402c11278a84d8ddda95b589d0dded92a2330",9,464,"+","diagram_markup",null,null],["9d08911112d62e75e633a868239d8a9c24b84392850c6dcf78289cba7c554d00",1,316,"|","logo_fragment",null,null],["a7212d35694d34c8d6cd7a385302a2bf5cd624e90da7d4f7e7fe9485e8cfa3a0",1,242,"|","logo_fragment",null,null],["d35d6c42b2d4e0f46366514bea545d970a11b846ebd7828a1bfe53cbb61963f7",4,357,"]","table_boundary",null,null],["d35d6c42b2d4e0f46366514bea545d970a11b846ebd7828a1bfe53cbb61963f7",9,132,"[","table_boundary",null,null],["e812427b018a44c33786ec3bac4e8aab7ce88dd5b355939ad83e13589537d072",4,149,"[|","table_boundary",null,null],["e812427b018a44c33786ec3bac4e8aab7ce88dd5b355939ad83e13589537d072",11,110,"[","table_boundary",null,null],["e812427b018a44c33786ec3bac4e8aab7ce88dd5b355939ad83e13589537d072",11,146,"[","table_boundary",null,null],["eee92d94953cb56219d2bdd38a705f0e201107a6e11f805cb26a5600474d2dae",2,455,"|","logo_fragment",null,null]]''')
REASONS = {
    "letter_fragment": "The crop isolates the dot or vertical portion of a letter in the printed report header. It has no standalone value.",
    "printed_punctuation": "The reviewed crop and cited native line agree on the printed punctuation. It remains attached to its source expression.",
    "diagram_markup": "The crop is part of a drawn arrow, circle, or chart line in the worked illustration. It supplies no separate text or measurement.",
    "table_boundary": "The crop is at a printed table division or adjacent gap. No standalone punctuation or numeric value is visible in that region.",
    "logo_fragment": "The crop belongs to a logo fragment. The OCR bar has no independent reading."
}
def line_anchor(db, doc, pg, box, number, value):
    x,y,u,v = box
    hits = []
    for row in db.execute("""SELECT id,bbox,lines,literal FROM inventory_item
                           WHERE document=? AND page=? AND kind='native_line'""",(doc,pg)):
        if number is not None and json.loads(row["lines"]) != [number]:
            continue
        if value is not None and value not in row["literal"]:
            continue
        a,b,c,d = json.loads(row["bbox"])
        if a<=u+1 and c>=x-1 and b-1<=(y+v)/2<=d+1:
            hits.append(row["id"])
    assert len(hits) == 1, (doc,pg,box,number,value,hits)
    return hits[0]


def save(db, source):
    assert len(READINGS) == 74
    for doc,pg,ordinal,ocr,role,literal,line in READINGS:
        key = doc,pg,ordinal
        row = db.execute("""SELECT w.raw,w.bbox,p.image_sha256 FROM raster_word w
            JOIN inventory_page p USING(document,page) JOIN source_census_ocr_mark m USING(document,page,ordinal)
            WHERE w.document=? AND w.page=? AND w.ordinal=? AND m.state='isolated_mark_role_unresolved'""",key).fetchone()
        assert row and row["raw"] == ocr, key
        pos = json.loads(row["bbox"])
        anchor = line_anchor(db,doc,pg,pos,line,literal) if line or literal else None
        p = source.execute("""SELECT png,width,height FROM page_image i JOIN page p
                    ON p.document=i.document AND p.number=i.page WHERE i.document=? AND i.page=?""",key[:2]).fetchone()
        assert sha256(p["png"]).hexdigest() == row["image_sha256"]
        with Image.open(BytesIO(p["png"])) as img:
            im = img.convert("RGB")
            sx,sy = im.width / p["width"], im.height / p["height"]
            x,y,u,v = pos
            box = [max(0,x-22),max(0,y-5),min(p["width"],u+28),min(p["height"],v+5)]
            crop = im.crop(tuple(int(a*f) for a,f in zip(box,(sx,sy,sx,sy))))
            digest = sha256(str(crop.size).encode()+crop.tobytes()).hexdigest()
        db.execute("INSERT OR IGNORE INTO source_census_ocr_visual_mark VALUES (?,?,?,?,?,?,?,?,?)",
                   (*key,anchor,literal,role,json.dumps(box),digest,REASONS[role]))


def main():
    with closing(open_catalog()) as source, closing(sqlite3.connect(DB)) as db:
        db.row_factory = sqlite3.Row
        db.execute("PRAGMA foreign_keys=ON")
        db.executescript(SCHEMA)
        with db:
            save(db,source)
            assert not db.execute("""SELECT 1 FROM comprehensive_ocr_inventory
                           WHERE state='isolated_mark_role_unresolved' LIMIT 1""").fetchone()
            report = stats(db,0)
            report["visually_reviewed_residual_marks"] = dict(Counter(r[4] for r in READINGS))
            report["ocr_in_existing_visual_regions"] = db.execute("""SELECT count(*) FROM comprehensive_ocr_inventory
                           WHERE state='visual_region_scope_only' AND source_item IS NOT NULL""").fetchone()[0]
    REPORT.write_text(json.dumps(report,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    print(json.dumps(report,ensure_ascii=False))


if __name__ == "__main__":
    main()


