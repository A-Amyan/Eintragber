import {test} from 'node:test';
import assert from 'node:assert/strict';
import {readFile} from 'node:fs/promises';
import path from 'node:path';
import worker,{selection,approvalKey,approvalMatches} from '../src/worker.mjs';
import {root,localEnv} from '../tools/local-preview.mjs';
const env=await localEnv();
const rows=JSON.parse(await readFile(path.join(root,'data/selectors.json'),'utf8'));
const call=(p,options)=>worker.fetch(new Request('https://staging.example'+p,options),env);
test('brand alone does not choose a worksheet',async()=>{
 const s=selection(new URLSearchParams({marke:'VW'}));assert.equal(s.selected,undefined);
 const r=await call('/?marke=VW');assert.equal(r.status,200);assert.ok(!(await r.text()).includes('<article class="sheet'));
});
test('all 2088 case deep links restore the four selector identities',()=>{
 for(const r of rows){
  const s=selection(new URLSearchParams({fall:r.id}));
  assert.equal(s.make,r.make);assert.equal(s.model,r.model);assert.equal(s.doc,r.doc);assert.equal(s.selected.id,r.id);
 }
});
test('field K matches equivalent punctuation, leading zeros and extension',()=>{
 const keys=['e:3:2007:46:27'];
 for(const q of ['e3*2007/46*0027*..','E03-2007-46-27-02','e3 2007 46 00027 99'])assert.ok(approvalMatches(q,keys));
 assert.equal(approvalKey('L765'),'national:L765');assert.equal(approvalMatches('e3*2007/46*0028*..',keys),false);
 assert.ok(selection(new URLSearchParams({k:'e3*2007/46*0027*..'})).available.length>0);
});
test('worksheet renders original value/torque/conditions/provenance and the new statistics',async()=>{
 const id='e00e9228dfbe0fc54c3c0af9440a3c076b80d9889870441382646997f2f06c73';
 assert.ok(rows.some(r=>r.id===id));const r=await call('/?fall='+id);assert.equal(r.status,200);
 const t=await r.text();assert.match(t,/ALFA GIULIETTA/);assert.match(t,/Anzugsmoment/);assert.match(t,/Auflagen/);assert.match(t,/>Quelle<\/a>/);
 assert.match(t,/Welche Räder ausgewertet sind/);assert.match(t,/2\.088/);assert.match(t,/702 Nacharbeitsprofile/);
});
test('signed full source page includes exact marker and manufacturer link; tampering rejected',async()=>{
 const row=rows.find(r=>r.make==='MERCEDES');
 const r=await call('/?fall='+row.id);const t=await r.text();
 const href=t.match(/href="([^"]*\/quelle\/[^"]+)"/)[1].replace(/&amp;/g,'&');
 const s=await call(href);assert.equal(s.status,200);const h=await s.text();
 assert.match(h,/Vollständige Seite/);assert.match(h,/source-marker/);assert.match(h,/data:image\/png;base64,/);assert.match(h,/beim Hersteller/);
 assert.equal(s.headers.get('X-Robots-Tag'),'noindex, nofollow');
 const u=new URL(href,'https://staging.example');u.searchParams.set('bereich','1,1,100,100');
 assert.equal((await call(u.pathname+u.search)).status,404);
 u.searchParams.delete('nachweis');assert.equal((await call(u.pathname+u.search)).status,404);
});
test('no full PDF, raw page image, database, secret, arbitrary object or other category route',async()=>{
 for(const p of ['/report.pdf','/eintragbar.db','/data/website-catalog.sqlite','/.operator/source-signing.key','/private-r2/a','/pages/a/1.png','/api/categories','/suspension','/data/selectors.json']){
  assert.equal((await call(p)).status,404,p);
 }
 assert.equal((await call('/',{method:'POST'})).status,405);
});
test('imprint, privacy, historical .html URLs and local fonts',async()=>{
 for(const p of ['/impressum','/datenschutz']){const r=await call(p);assert.equal(r.status,200);assert.match(await r.text(),/Ayman Amyan/);}
 assert.equal((await call('/impressum.html')).status,308);
 const p=await (await call('/datenschutz')).text();
 assert.match(p,/Cloudflare Workers/);assert.ok(!p.includes('es findet keine Übertragung an einen Server statt'));
 assert.equal((await call('/fonts/ibm-plex-sans-latin-400.woff2')).status,200);
});
test('catalog search, staging noindex and production apex canonical redirect',async()=>{
 const r=await call('/gutachten-datenbank?q=MAZDA');assert.equal(r.status,200);assert.match(await r.text(),/MAZDA/i);
 assert.match(await (await call('/robots.txt')).text(),/Disallow: \//);
 const prod={...env,INDEXABLE:'1',CANONICAL_HOST:'www.eintragbar.de'};
 const redirect=await worker.fetch(new Request('https://eintragbar.de/?fall='+rows[0].id),prod);
 assert.equal(redirect.status,308);assert.equal(new URL(redirect.headers.get('location')).hostname,'www.eintragbar.de');
 const http=await worker.fetch(new Request('http://www.eintragbar.de/?fall='+rows[0].id),prod);
 assert.equal(http.status,308);assert.equal(http.headers.get('location'),'https://www.eintragbar.de/?fall='+rows[0].id);

 const head=await call('/',{method:'HEAD'});assert.equal(head.status,200);assert.equal(await head.text(),'');
});
