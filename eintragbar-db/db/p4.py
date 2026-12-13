import json, os
SRC="/mnt/user-data/uploads/gutachten"
d=json.load(open(os.path.join(SRC,"006_oxigin","analysis.json"),encoding="utf-8"))
r=d[0]
rows=r["content"]["vehicle_rows"]
print("FILE", r["source_file"], "| annex_mfr", repr(r.get("annex_manufacturer")))
print("content keys:", list(r["content"].keys()))
print("doc-level vehicle_manufacturer:", repr(r["content"].get("vehicle_manufacturer"))[:200])
print("row keys:", list(rows[0].keys()))
print()
for row in rows[:22]:
    print("  mfr=%-22r model=%-30r" % (row.get("vehicle_manufacturer"),
          str(row.get("sales_designation"))[:28]))
