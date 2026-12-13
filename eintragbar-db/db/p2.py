import json, collections, os
SRC="/mnt/user-data/uploads/gutachten"
d=json.load(open(os.path.join(SRC,"006_oxigin","analysis.json"),encoding="utf-8"))
# find a chunked record with many rows
for r in d:
    if not r.get("_chunked"): continue
    ch=r.get("table_chunks") or []
    n=sum(len(c.get("rows") or c.get("vehicle_rows") or []) for c in ch if isinstance(c,dict))
    if n>30:
        print("FILE:", r["source_file"], "| family", r.get("format_family"),
              "| annex_mfr", r.get("annex_manufacturer"))
        print("record keys:", list(r.keys()))
        print("header:", json.dumps(r.get("header"), ensure_ascii=False)[:600])
        print("chunks:", len(ch), "| chunk keys:", [list(c.keys()) for c in ch[:2]])
        rows=[]
        for c in ch:
            for k in ("rows","vehicle_rows"):
                rows += (c.get(k) or [])
        print("rows:", len(rows))
        for row in rows[:18]:
            print("  mfr=%-28r model=%-34r ta=%s" % (
                row.get("vehicle_manufacturer"),
                (row.get("sales_designation") or row.get("vehicle_model") or "")[:32],
                (row.get("type_approvals") or [None])[0]))
        break
