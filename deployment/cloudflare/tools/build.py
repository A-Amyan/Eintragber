"""Export the reviewed wheel-only reference to a Cloudflare deployment snapshot.

Read-only source databases. No extraction, inferred values or production changes.
Run from the fixed project workspace; --source can locate an isolated reference.
"""
from pathlib import Path
import argparse, collections, hashlib, html, json, os, re, shutil, sqlite3, struct, sys, time
from urllib.parse import urlsplit, parse_qs

ROOT=Path(__file__).resolve().parents[1]
def write(path,value):
    path.parent.mkdir(parents=True,exist_ok=True)
    if isinstance(value,bytes): path.write_bytes(value)
    else: path.write_text(value,encoding="utf-8")
def js(path,value): write(path,json.dumps(value,ensure_ascii=False,separators=(",",":")))
def digest(path):
    h=hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda:f.read(1024*1024),b""):h.update(chunk)
    return h.hexdigest()
def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--source",type=Path,default=ROOT.parents[1])
    args=parser.parse_args()
    base=args.source/"eintragbar-db/wheel-catalog-site"
    sys.path.insert(0,str(base))
    import catalog,sample_workshop,source_excerpt,schema_alignment
    assert catalog.BASE.resolve()==base.resolve()
    # Persist a dedicated deployment signing key; never put it in static assets.
    keypath=ROOT/".operator/source-signing.key"
    if not keypath.exists():write(keypath,os.urandom(32).hex()+"\n")
    key=keypath.read_text().strip()
    source_excerpt.SECRET=bytes.fromhex(key)
    source_hashes={p.name:digest(p) for p in (catalog.DB,catalog.WORKSHEET_AUDIT)}
    renderer_hash=hashlib.sha256(b"".join(p.read_bytes() for p in sorted(base.glob("*.py")))).hexdigest()
    exporter_hash=digest(Path(__file__))
    prefix="wheels-"+hashlib.sha256(json.dumps([source_hashes,renderer_hash,exporter_hash,key],sort_keys=True).encode()).hexdigest()[:16]
    obj=ROOT/"private-r2"/prefix
    obj.mkdir(parents=True,exist_ok=True)
    previous={}
    previous_manifest={}
    if (ROOT/"data/statistics.json").exists() and (ROOT/"data/upload-manifest.json").exists():
        previous=json.loads((ROOT/"data/statistics.json").read_text(encoding="utf-8"))
        previous_manifest=json.loads((ROOT/"data/upload-manifest.json").read_text(encoding="utf-8"))
    cache_ok=previous.get("source_hashes")==source_hashes and previous.get("renderer_sha256")==renderer_hash
    cache_hashes={x["key"]:x["sha256"] for x in previous_manifest.get("objects",[])} if cache_ok else {}
    db=catalog.connect()
    rows=sample_workshop.prepare(db)
    assert len(rows)==2088 and len({r["doc"] for r in rows})<=54
    for row in rows:
        meta=db.execute("SELECT search,vehicle FROM web_application WHERE id=?",(row["id"],)).fetchone()
        row.update(search=meta["search"],vehicle=meta["vehicle"])
    documents=[dict(r) for r in db.execute("SELECT * FROM web_document ORDER BY id")]
    assert len(documents)==54
    bydoc={d["id"]:d for d in documents}
    def brand(d):
        f=d["family"]
        if "dotz" in f:return "DOTZ"
        if "dezent" in f:return "DEZENT"
        if "aez" in f:return "AEZ"
        if "stahlrad" in f:
            headers=" ".join(schema_alignment.decode(r[0],d["id"]) for r in db.execute(
              "SELECT raw FROM block WHERE document=? AND page=1 AND kind NOT LIKE 'ocr_%' ORDER BY seq",(d["id"],)))
            if re.search(r"Hersteller:\s*ALCAR WHEELS GmbH",headers,re.I):return "ALCAR WHEELS (Stahlrad)"
            if re.search(r"Hersteller:\s*KROMAG Metallindustrie GmbH",headers,re.I):return "KROMAG (Stahlrad)"
        return "OXIGIN / CARMANI" if "oxigin" in f else "Herstellerzuordnung offen"
    wheeltypes={}
    for d in documents:
        lines=[schema_alignment.decode(r[0],d["id"]) for r in db.execute(
          "SELECT raw FROM block WHERE document=? AND page=1 ORDER BY seq",(d["id"],))]
        candidates=[]
        for line in lines:
            m=re.search(r"(?:Radtyp|(?<=ANLAGE:)Typ)\s*:\s*(.+?)(?:\s+Radgröße|$)",line,re.I)
            if not m and "ANLAGE:" in line:m=re.search(r"\bTyp:\s*(.+)",line,re.I)
            if not m:m=re.search(r"Prüfgegenstand.*?\bTyp\s+(.+)",line,re.I)
            if m:candidates.append(" ".join(m[1].split()))
        wheeltypes[d["id"]]=next(iter(candidates),"")
        d["brand"]=brand(d);d["wheel_type"]=wheeltypes[d["id"]]
    allcodes=list(db.execute("SELECT namespace,code,literal,state FROM worksheet_audit.schema_condition"))
    codes={(r["namespace"],r["code"]) for r in allcodes}
    words={(r["namespace"],r["code"]) for r in allcodes if r["literal"].strip()}
    states=collections.Counter(r["state"] for r in allcodes)
    roles=dict(db.execute("SELECT role,count(*) FROM worksheet_audit.schema_document GROUP BY role"))
    profile_count=db.execute("SELECT count(*) FROM worksheet_audit.schema_profile_value").fetchone()[0]
    table_count=db.execute("SELECT count(*) FROM category_table").fetchone()[0]
    cell_count=db.execute("SELECT count(*) FROM category_cell").fetchone()[0]
    page_count=db.execute("SELECT count(*) FROM page").fetchone()[0]
    covered=[]
    for name in sorted({d["brand"] for d in documents}):
        docs=[d for d in documents if d["brand"]==name]
        ids={d["id"] for d in docs}
        sizes=set()
        for d in docs:
            for v, in db.execute("SELECT value FROM worksheet_audit.schema_document_dimension WHERE document=? AND kind='rim_dimensions'",(d["id"],)):
                v=json.loads(v);sizes.add((v.get("width_in"),v.get("diameter_in")))
        covered.append(dict(brand=name,application_rows=sum(r["doc"] in ids for r in rows),
          documents=len(docs),wheel_type_labels=len({d["wheel_type"] for d in docs if d["wheel_type"]}),
          wheel_sizes=len(sizes)))
    stats=dict(scope="54 reviewed wheel and tyre documents only",documents=54,pages=page_count,
      application_rows=len(rows),wheel_type_labels=len({d["wheel_type"] for d in documents if d["wheel_type"]}),
      condition_codes=len(codes),codes_with_some_literal=len(words),codes_without_literal=len(codes-words),
      condition_occurrences=len(allcodes),condition_states=states,rework_profiles=profile_count,
      tables=table_count,cells=cell_count,document_roles=roles,brands=covered,
      vehicle_makes=len({r["make"] for r in rows if r["make"]!=sample_workshop.UNKNOWN}),
      rows_without_proven_make=sum(r["make"]==sample_workshop.UNKNOWN for r in rows),
      definitions={
        "wheel_type_labels":"Distinct printed Radtyp/Typ labels, including size identifiers; no inferred commercial model merging.",
        "application_rows":"Physical application/source rows, including compound tyre rows. Not a count of approved configurations.",
        "condition_codes":"Distinct (namespace, code) across schema_condition. Same code in different report families is distinct.",
        "codes_with_some_literal":"At least one recorded literal per namespace/code; does not assert every application scope is resolved.",
        "rework_profiles":"Rows in reviewed schema_profile_value; not necessarily bound to every application.",
        "wheel_sizes":"Distinct documented rim width/diameter pairs per brand; excludes guessed dimensions.",
        "documents":"All 54 reviewed reports, application annexes and supporting parts.",
        "unknown_make":"Unknown make remains visible; not inferred from other sources."},
      source_queries={
        "condition_codes":"SELECT DISTINCT namespace,code FROM worksheet_audit.schema_condition",
        "rework_profiles":"SELECT * FROM worksheet_audit.schema_profile_value",
        "documents":"SELECT * FROM web_document",
        "application_rows":"sample_workshop.prepare(catalog.connect())",
        "tables":"SELECT count(*) FROM category_table",
        "cells":"SELECT count(*) FROM category_cell"},
      source_hashes=source_hashes,renderer_sha256=renderer_hash,exporter_sha256=exporter_hash,release_prefix=prefix,as_of="2026-12-13")
    js(ROOT/"data/selectors.json",rows)
    js(ROOT/"data/statistics.json",stats)
    js(ROOT/"public/statistics.json",stats)
    js(ROOT/"data/documents.json",documents)
    js(ROOT/".operator/worker-secrets.json",{"SOURCE_SIGNING_KEY":key})
    # Explicit public allowlist. Databases and PDFs never go in public/.
    for name in ("sample.css","sample.js","fonts.css"):
        shutil.copyfile(base/name,ROOT/"public"/name)
    shutil.copyfile(base/"style.css",ROOT/"public/style.css")
    shutil.copytree(base/"fonts",ROOT/"public/fonts",dirs_exist_ok=True)
    print(f"Prepared {len(rows)} rows; rendering worksheets under {prefix}",flush=True)
    sources=set();sheets=[]
    # Resume already rendered pages; the immutable prefix includes source and renderer hashes.
    for i,row in enumerate(rows):
        dest=obj/"sheets"/(row["id"]+".html")
        if not dest.exists() and cache_ok:
            cached_key=previous.get("release_prefix","")+"/sheets/"+row["id"]+".html"
            cached=ROOT/"private-r2"/cached_key
            if cached.is_file() and cache_hashes.get(cached_key)==digest(cached):
                candidate=cached.read_text(encoding="utf-8")
                first=next((html.unescape(h) for h in re.findall(r'href="([^"]+)"',candidate) if "/quelle/" in h),None)
                if first:
                    u=urlsplit(first);parts=u.path.split("/");q=parse_qs(u.query,keep_blank_values=True)
                    if q.get("nachweis",[""])[0]==source_excerpt.signature(parts[3],int(parts[4]),q.get("zeilen",[""])[0],q.get("bereich",[""])[0]):
                        write(dest,candidate)
        if dest.exists():article=dest.read_text(encoding="utf-8")
        else:
            full=catalog.detail(db,row["id"]).decode()
            article=full[full.index("<article"):full.index("</article>")+10]
            write(dest,article)
        assert '<article' in article and 'Quelle</a>' in article
        for href in re.findall(r'href="([^"]+)"',article):
            href=html.unescape(href)
            if "/quelle/" not in href:continue
            u=urlsplit(href);m=re.fullmatch(r"/gutachten-datenbank/quelle/([0-9a-f]{64})/(\d+)",u.path)
            if not m:raise ValueError(href)
            q=parse_qs(u.query,keep_blank_values=True)
            assert q["nachweis"][0]==source_excerpt.signature(m[1],int(m[2]),q["zeilen"][0],q["bereich"][0])
            sources.add((m[1],int(m[2])))
        sheets.append(dict(id=row["id"],bytes=dest.stat().st_size,sha256=digest(dest)))
        if (i+1)%100==0:print(f"Worksheets {i+1}/{len(rows)}",flush=True)
    # Export all 422 source pages, including supporting pages; only signed locations are served.
    pages=[]
    for p in db.execute("""SELECT p.document,p.number,p.width,p.height,i.png,i.image_sha256,
                         d.name,d.family FROM page p JOIN page_image i ON i.document=p.document AND i.page=p.number
                         JOIN web_document d ON d.id=p.document ORDER BY p.document,p.number"""):
        lines={}
        for r in db.execute("SELECT seq,bbox FROM block WHERE document=? AND page=? ORDER BY CASE WHEN kind LIKE 'ocr_%' THEN 1 ELSE 0 END",(p["document"],p["number"])):
            lines.setdefault(str(r["seq"]),json.loads(r["bbox"]))
        png=p["png"];iw,ih=struct.unpack(">II",png[16:24])
        stem=obj/"pages"/p["document"]/str(p["number"])
        write(stem.with_suffix(".png"),png)
        meta=dict(document=p["document"],page=p["number"],width=p["width"],height=p["height"],
                  image_width=iw,image_height=ih,name=p["name"],
                  manufacturer_url=source_excerpt.manufacturer_url(p["family"]),lines=lines)
        js(stem.with_suffix(".json"),meta)
        pages.append(dict(document=p["document"],page=p["number"],sha256=hashlib.sha256(png).hexdigest()))
    assert len(pages)==422 and sources<={(p["document"],p["page"]) for p in pages}
    js(ROOT/"data/source-pages.json",pages)
    # Offline SQL deployment projection with all reviewed Schema technical records.
    sqlpath=ROOT/"data/website-catalog.sqlite"
    if sqlpath.exists():sqlpath.unlink() # only this disposable derived export
    out=sqlite3.connect(sqlpath)
    out.execute("CREATE TABLE application(id TEXT PRIMARY KEY,document TEXT,page INTEGER,selector_json TEXT,worksheet_html TEXT)")
    for r in rows:out.execute("INSERT INTO application VALUES(?,?,?,?,?)",(r["id"],r["doc"],r["page"],json.dumps(r,ensure_ascii=False),(obj/"sheets"/(r["id"]+".html")).read_text(encoding="utf-8")))
    out.execute("CREATE TABLE document(id TEXT PRIMARY KEY,metadata_json TEXT)")
    out.executemany("INSERT INTO document VALUES(?,?)",[(d["id"],json.dumps(d,ensure_ascii=False)) for d in documents])
    out.execute("CREATE TABLE deployment_statistic(name TEXT PRIMARY KEY,value_json TEXT)")
    out.executemany("INSERT INTO deployment_statistic VALUES(?,?)",[(k,json.dumps(v,ensure_ascii=False)) for k,v in stats.items()])
    for table, in db.execute("SELECT name FROM worksheet_audit.sqlite_master WHERE type='table' AND name LIKE 'schema_%'"):
        cols=list(db.execute(f'PRAGMA worksheet_audit.table_info("{table}")'))
        out.execute('CREATE TABLE "'+table+'"('+','.join('"'+c["name"]+'" '+(c["type"] or "TEXT") for c in cols)+')')
        out.executemany('INSERT INTO "'+table+'" VALUES('+','.join('?' for c in cols)+')',db.execute('SELECT * FROM worksheet_audit."'+table+'"'))
    out.commit();assert out.execute("PRAGMA integrity_check").fetchone()[0]=="ok";out.close();db.close()
    # Both configs are generated, but only staging is the default.
    common=dict(name="eintragbar-wheels",main="src/worker.mjs",compatibility_date="2026-12-01",
       assets=dict(directory="./public",binding="ASSETS",run_worker_first=True,html_handling="none",not_found_handling="none"),
       r2_buckets=[dict(binding="EVIDENCE",bucket_name="eintragbar-wheel-evidence")],
       observability=dict(enabled=False),vars=dict(RELEASE_PREFIX=prefix,INDEXABLE="0",CANONICAL_HOST=""))
    staging=dict(common,workers_dev=True,preview_urls=False)
    prod=dict(common,workers_dev=False,preview_urls=False,
      routes=[dict(pattern="www.eintragbar.de",custom_domain=True),dict(pattern="eintragbar.de",custom_domain=True)],
      vars=dict(RELEASE_PREFIX=prefix,INDEXABLE="1",CANONICAL_HOST="www.eintragbar.de"))
    for filename,default in (("wrangler.json",staging),("wrangler.production.json",prod),("wrangler.staging.json",staging)):
        config_path=ROOT/filename
        config=json.loads(config_path.read_text(encoding="utf-8")) if config_path.is_file() else default
        config.setdefault("vars",{})["RELEASE_PREFIX"]=prefix
        js(config_path,config)
    manifest=[]
    for f in sorted(obj.rglob("*")):
        if f.is_file():manifest.append(dict(key=f.relative_to(ROOT/"private-r2").as_posix(),bytes=f.stat().st_size,sha256=digest(f)))
    report=dict(status="exported",release_prefix=prefix,source_hashes=source_hashes,
      worksheet_count=len(sheets),source_pages=len(pages),referenced_pages=len(sources),
      object_count=len(manifest),object_bytes=sum(x["bytes"] for x in manifest),
      pdf_files_exported=0,original_sqlite_public=False,objects=manifest)
    js(ROOT/"data/upload-manifest.json",report)
    js(ROOT/"data/build-report.json",{k:v for k,v in report.items() if k!="objects"})
    print(json.dumps({k:v for k,v in report.items() if k!="objects"},indent=2),flush=True)
if __name__=="__main__":main()
