import json, collections, os
SRC="/mnt/user-data/uploads/gutachten"
d=json.load(open(os.path.join(SRC,"006_oxigin","analysis.json"),encoding="utf-8"))
shapes=collections.Counter()
def rowpaths(o, path="", out=None, depth=0):
    if out is None: out=[]
    if depth>6: return out
    if isinstance(o,dict):
        for k,v in o.items():
            if isinstance(v,list) and v and isinstance(v[0],dict) and (
               'sales_designation' in v[0] or 'vehicle_model' in v[0] or 'vehicle_name' in v[0]):
                out.append((path+"/"+k, len(v)))
            else: rowpaths(v, path+"/"+k, out, depth+1)
    elif isinstance(o,list):
        for i,v in enumerate(o[:3]): rowpaths(v, path+"[]", out, depth+1)
    return out
for r in d[:12]:
    ps=rowpaths(r)
    print(r["source_file"][:44], "| chunked", bool(r.get("_chunked")), "|", ps)
