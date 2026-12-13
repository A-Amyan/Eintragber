import json, collections, sys, os
SRC="/mnt/user-data/uploads/gutachten"
for arch in sorted(os.listdir(SRC)):
    p=os.path.join(SRC,arch,"analysis.json")
    d=json.load(open(p,encoding="utf-8"))
    print("="*70); print(arch, "| top-level:", type(d).__name__,
          list(d.keys())[:8] if isinstance(d,dict) else len(d))
    recs = d if isinstance(d,list) else (d.get("results") or d.get("documents") or d.get("analyses") or [])
    if isinstance(recs,dict): recs=list(recs.values())
    print("records:", len(recs))
    keys=collections.Counter()
    for r in recs:
        if isinstance(r,dict): keys.update(r.keys())
    print("record keys:", dict(keys.most_common(14)))
