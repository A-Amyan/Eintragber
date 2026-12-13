"""Wheel-only publication smoke checks. No cloud service or production domain changes."""
from pathlib import Path
from contextlib import closing
from hashlib import sha256
from http.server import ThreadingHTTPServer
from html.parser import HTMLParser
from threading import Thread
import ast,importlib,json,re,sqlite3,sys,tempfile,urllib.request,urllib.error,urllib.parse,zipfile
ROOT=Path(__file__).resolve().parents[1]
SITE=ROOT/'eintragbar-db/wheel-catalog-site'
sys.path.insert(0,str(SITE))
import catalog,sample_workshop
class Selects(HTMLParser):
    def __init__(self):super().__init__();self.name=None;self.selected={}
    def handle_starttag(self,tag,attrs):
        values=dict(attrs)
        if tag=='select':self.name=values.get('name')
        elif tag=='option'and self.name and'selected'in values:self.selected[self.name]=values.get('value','')
    def handle_endtag(self,tag):
        if tag=='select':self.name=None
def main():
    checks=[]
    def record(name,value):checks.append(dict(id=name,result='passed',details=value))
    pyfiles=[p for p in ROOT.rglob('*.py')if not any(x in ('.venv','.publication','ocr-runtime','__pycache__')for x in p.relative_to(ROOT).parts)]
    for p in pyfiles:ast.parse(p.read_text(encoding='utf-8-sig'))
    record('python_syntax',len(pyfiles))
    for module in ('catalog','sample_workshop','schema_alignment','schema_rules_runtime','schema_worksheet','wheel_http'):
        loaded=importlib.import_module(module)
        assert Path(loaded.__file__).resolve().is_relative_to(ROOT)
    assert 'demo'not in sys.modules and not(ROOT/'eintragbar-db/demo').exists()
    assert not(ROOT/'eintragbar-db/kategorien').exists()and not(ROOT/'eintragbar-db/suspension-local').exists()
    record('runtime_isolation','Wheel-only modules resolve inside the package; no mixed demo or component catalogues.')
    for name in ('extraktor.pipeline','extraktor.wheel_tables','extraktor.wheel_conditions','extraktor.wheel_ocr','extraktor.wheel_ocr_layout','extraktor.wheel_ocr_second','extraktor.wheel_literal_audit'):
        sys.path.insert(0,str(ROOT/'eintragbar-db'))
        importlib.import_module(name)
    record('wheel_observation_helpers_import',7)
    immutable=json.loads((ROOT/'data/immutable-inputs.json').read_text(encoding='utf8'))
    for entry in immutable['files']:
        h=sha256()
        with (ROOT/entry['path']).open('rb')as f:
            for chunk in iter(lambda:f.read(1024*1024),b''):h.update(chunk)
        assert h.hexdigest()==entry['sha256']
    record('immutable_inputs',len(immutable['files']))
    with closing(catalog.connect())as db:
        assert db.execute('SELECT count(*)FROM web_application').fetchone()[0]==2088
        assert db.execute('SELECT count(*)FROM web_document').fetchone()[0]==54
        assert db.execute('SELECT count(*)FROM page').fetchone()[0]==422
        assert {r[0]for r in db.execute('SELECT DISTINCT category FROM category_source')}=={'wheel_sample'}
        assert db.execute('SELECT count(*)FROM category_document').fetchone()[0]==0
        assert db.execute('SELECT count(*)FROM category_application').fetchone()[0]==0
        row=db.execute("SELECT application FROM worksheet_audit.schema_case WHERE make='CITROEN' AND model='C4 Aircross' ORDER BY application LIMIT 1").fetchone()
        if not row:row=db.execute('SELECT application FROM worksheet_audit.schema_case ORDER BY application LIMIT 1').fetchone()
        app=row[0]
        rows=sample_workshop.prepare(db)
        doc=db.execute('SELECT document FROM worksheet_audit.schema_case WHERE application=?',(app,)).fetchone()[0]
    record('wheel_dataset_scope',dict(documents=54,pages=422,applications=2088))
    server=ThreadingHTTPServer(('127.0.0.1',0),sample_workshop.Handler);server.rows=rows
    thread=Thread(target=server.serve_forever,daemon=True);thread.start()
    base='http://127.0.0.1:'+str(server.server_port)
    def get(path,expected=200,host=None):
        headers={}if host is None else{'Host':host}
        try:
            with urllib.request.urlopen(urllib.request.Request(base+path,headers=headers),timeout=30)as r:
                body=r.read();assert r.status==expected;return body.decode('utf8')
        except urllib.error.HTTPError as e:
            assert e.code==expected,(path,e.code,expected);return e.read().decode('utf8')
    try:
        index=get('/');assert 'Genehmigungsnummer'in index or'GENEHMIGUNGSNUMMER'in index
        national=get('/?k=L765');assert 'Kein Treffer'not in national and'MERCEDES'in national.upper()
        record('field_k_search','The documented national approval L765 returns source-backed Mercedes results.')
        sheet=get('/?fall='+app);assert app in sheet and'Quelle'in sheet and'Druckansicht öffnen'in sheet
        parser=Selects();parser.feed(sheet)
        assert len(parser.selected)>=4 and all(parser.selected.values()),parser.selected
        record('deep_link_restores_four_selectors',parser.selected)
        urls=re.findall(r'href="([^"]+/quelle/[^"]+)"',sheet)
        assert urls
        url=urls[0].replace('&amp;','&')
        source=get(url)
        assert 'source-marker'in source and'data:image/png;base64,'in source
        parsed=urllib.parse.urlsplit(url);args=urllib.parse.parse_qs(parsed.query)
        args.pop('nachweis',None)
        get(parsed.path+'?'+urllib.parse.urlencode({k:v[0]for k,v in args.items()}),404)
        record('signed_full_page_highlight','Signed source page works; removing the proof token returns 404.')
        for path in ['/api/catalog','/api/pilot/catalog','/api/project/catalog','/api/extracted/catalog','/api/sources/'+doc+'/pdf','/wheel-catalog.sqlite','/gutachten-datenbank/pdf/'+doc]:
            get(path,404)
        get('/',400,'untrusted.example')
        record('no_pdf_database_or_other_category_endpoints',7)
        for path in ['/style.css','/sample.css','/sample.js','/fonts.css']:assert get(path)
        record('static_assets',4)
    finally:

        server.shutdown();thread.join(timeout=10);server.server_close()
    sys.path.insert(0,str(ROOT/'tools'))
    import fetch_data
    for bad in ['../outside','/absolute','C:/outside','a\\..\\outside']:
        try:fetch_data.contained(bad)
        except ValueError:pass
        else:raise AssertionError('Unsafe release member accepted')
    with tempfile.TemporaryDirectory(prefix='eintragber-data-test-')as tmp:
        root=Path(tmp);archive=root/'asset.zip';payload=b'wheel-only-test'
        with zipfile.ZipFile(archive,'w')as z:z.writestr('data/test.bin',payload)
        members=[dict(path='data/test.bin',size=len(payload),sha256=sha256(payload).hexdigest())]
        assert fetch_data.restore(archive,members,root)==1
        assert fetch_data.restore(archive,members,root)==0
        (root/'data/test.bin').write_bytes(b'local-change')
        try:fetch_data.restore(archive,members,root)
        except ValueError:pass
        else:raise AssertionError('Modified data was overwritten')
    request=urllib.request.Request('https://api.github.com/assets/1',headers={'Authorization':'Bearer synthetic-test'})
    redirected=fetch_data.SafeRedirect().redirect_request(request,None,302,'found',{},'https://release-assets.githubusercontent.com/test')
    assert not redirected.has_header('Authorization')
    record('private_asset_restore_guards','Traversal refused; hashes verified; local changes preserved; auth stripped on cross-host redirect.')
    docs=[p for p in ROOT.rglob('*.md')if not any(x in ('.venv','.publication','ocr-runtime')for x in p.relative_to(ROOT).parts)]
    assert docs
    for p in docs:assert not re.search('[\u0600-\u06ff]',p.read_text(encoding='utf-8-sig')),str(p.relative_to(ROOT))
    record('english_documentation',len(docs))
    result=dict(status='passed',mode='isolated local package and ephemeral loopback HTTP',checks=checks,production_deployed=False)
    (ROOT/'docs/publication-validation.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf8')
    print(json.dumps(dict(status='passed',checks=len(checks),applications=2088,source_documents=54)))
if __name__=='__main__':main()


