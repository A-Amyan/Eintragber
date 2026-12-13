import json, os, collections
SRC="/mnt/user-data/uploads/gutachten"
# Harvest every (designation -> manufacturer) pair the DOCUMENTS state outright,
# from any table that has both columns.
pairs = collections.Counter()
desig_needing = collections.Counter()   # designations on rows with no manufacturer
def walk(o, out):
    if isinstance(o, dict):
        mfr = o.get("manufacturer") or o.get("vehicle_manufacturer")
        des = (o.get("vehicle_designation") or o.get("sales_designation") or
               o.get("vehicle_model") or o.get("vehicle_name"))
        if isinstance(mfr, str) and isinstance(des, str) and mfr.strip() and des.strip():
            out.append((des.strip(), mfr.strip()))
        for v in o.values(): walk(v, out)
    elif isinstance(o, list):
        for v in o: walk(v, out)
    return out
for arch in sorted(os.listdir(SRC)):
    d=json.load(open(os.path.join(SRC,arch,"analysis.json"),encoding="utf-8"))
    for rec in d:
        for des,mfr in walk(rec, []): pairs[(des,mfr)] += 1
        # rows without any manufacturer
        c = rec.get("content") or {}
        for bucket in [c.get("vehicle_rows")] + [ch.get("rows") for ch in (rec.get("table_chunks") or []) if isinstance(ch,dict)]:
            for row in (bucket or []):
                if not isinstance(row,dict): continue
                if row.get("vehicle_manufacturer") or row.get("manufacturer"): continue
                des = row.get("sales_designation") or row.get("vehicle_model") or ""
                if des.strip(): desig_needing[des.strip()] += 1
dic = collections.defaultdict(collections.Counter)
for (des,mfr),n in pairs.items(): dic[des][mfr]+=n
print("explizite (Bezeichnung -> Hersteller)-Paare im Dokumenttext:", len(pairs))
print("distinkte Bezeichnungen mit Hersteller:", len(dic))
print("Zeilen ohne Hersteller:", sum(desig_needing.values()), "in", len(desig_needing), "Bezeichnungen")
hit = sum(n for des,n in desig_needing.items() if des in dic)
hitd= sum(1 for des in desig_needing if des in dic)
print("davon direkt auflösbar:", hit, f"({hit*100//max(1,sum(desig_needing.values()))}%)", "|", hitd, "Bezeichnungen")
amb = {d:c for d,c in dic.items() if len(c)>1}
print("Bezeichnungen mit widersprüchlichen Herstellern:", len(amb))
for d,c in list(amb.items())[:8]: print("   ", d[:40], dict(c))
print("\nBeispiele nicht auflösbar:")
for des,n in collections.Counter({d:c for d,c in desig_needing.items() if d not in dic}).most_common(15):
    print(f"   {n:5d}  {des[:60]}")
