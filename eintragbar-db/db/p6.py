import json, os, re, collections
SRC="/mnt/user-data/uploads/gutachten"
# An "anchor" is a row whose designation literally starts with a manufacturer name
# that the document's own manufacturer list also contains. No guessing: the brand
# string must be present in both places.
def norm(s): return re.sub(r"[^a-z0-9]+","", (s or "").lower())
stat = collections.Counter(); perdoc=[]
for arch in sorted(os.listdir(SRC)):
    d=json.load(open(os.path.join(SRC,arch,"analysis.json"),encoding="utf-8"))
    for rec in d:
        c = rec.get("content") or {}
        mlist = c.get("vehicle_manufacturer") or rec.get("annex_manufacturer") or ""
        if isinstance(mlist, list): mlist = ", ".join(mlist)
        makes = [m.strip() for m in re.split(r"[,;/]", mlist) if m.strip()]
        rows=[]
        for bucket in [c.get("vehicle_rows")] + [ch.get("rows") for ch in (rec.get("table_chunks") or []) if isinstance(ch,dict)]:
            rows += [r for r in (bucket or []) if isinstance(r,dict)]
        if not rows: continue
        own = sum(1 for r in rows if r.get("vehicle_manufacturer") or r.get("manufacturer"))
        anchored = 0
        for r in rows:
            des = norm(r.get("sales_designation") or r.get("vehicle_model") or r.get("vehicle_name"))
            if any(des.startswith(norm(m)) for m in makes if len(norm(m))>2): anchored += 1
        stat["rows"] += len(rows); stat["own"] += own; stat["anchored"] += anchored
        stat["single_make_doc_rows"] += len(rows) if len({norm(m) for m in makes})==1 else 0
        perdoc.append((rec["source_file"], len(rows), own, anchored, len(makes)))
print("Zeilen gesamt          ", stat["rows"])
print("mit eigenem Hersteller ", stat["own"], f"({stat['own']*100//stat['rows']}%)")
print("Anker in der Bezeichnung", stat["anchored"], f"({stat['anchored']*100//stat['rows']}%)")
print("in Dokumenten mit genau EINEM Hersteller:", stat["single_make_doc_rows"],
      f"({stat['single_make_doc_rows']*100//stat['rows']}%)")
cov = sum(n for f,n,o,a,m in perdoc if o==n or m==1)
print("Dokumente vollständig bestimmt (jede Zeile hat Hersteller ODER Doku hat nur einen):",
      sum(1 for f,n,o,a,m in perdoc if o==n or m==1), "von", len(perdoc), "->", cov, "Zeilen")
print("\nschlimmste Fälle (viele Zeilen, viele Hersteller, keine eigenen):")
for f,n,o,a,m in sorted(perdoc, key=lambda x:-(x[1] if x[2]==0 and x[4]>1 else 0))[:12]:
    print(f"   {n:5d} Zeilen, {m:2d} Hersteller, {o:5d} eigene, {a:5d} Anker  {f[:42]}")
