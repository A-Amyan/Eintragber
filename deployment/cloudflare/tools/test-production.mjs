// Compare every cloud worksheet with its immutable local publication HTML.
import {readFile,writeFile} from 'node:fs/promises';import path from 'node:path';import {fileURLToPath} from 'node:url';import {createHash} from 'node:crypto';
const root=path.resolve(fileURLToPath(new URL('..',import.meta.url)));
const base=new URL(process.argv[2]||'');
if(base.protocol!=='https:'||base.hostname!=='www.eintragbar.de')throw new Error('Use the authorized production domain');
const manifest=JSON.parse(await readFile(path.join(root,'data/upload-manifest.json'),'utf8'));
const rows=JSON.parse(await readFile(path.join(root,'data/selectors.json'),'utf8'));
let cursor=0,passed=0,bytes=0;const failures=[];const pageLinks=new Map();const checks=[];
const assert=(condition,name)=>{if(!condition)throw new Error(name);};
async function get(p){
 let last;
 for(let i=0;i<3;i++){try{const r=await fetch(new URL(p,base),{redirect:'manual',signal:AbortSignal.timeout(45000)});if(r.status===429||r.status>=500)throw new Error('HTTP '+r.status);return r;}catch(e){last=e;if(i<2)await new Promise(r=>setTimeout(r,600*(i+1)));}}
 throw last;
}
async function scan(){
 while(cursor<rows.length){
  const row=rows[cursor++];
  try{
   const r=await get('/?fall='+row.id);assert(r.status===200,'worksheet HTTP '+r.status);
   const html=await r.text();bytes+=Buffer.byteLength(html);
   const start=html.indexOf('<article'),end=html.indexOf('</article>',start);
   assert(start>=0&&end>start,'missing worksheet article');
   const article=html.slice(start,end+10);
   const original=await readFile(path.join(root,'private-r2',manifest.release_prefix,'sheets',row.id+'.html'),'utf8');
   assert(article===original,'worksheet differs from exported literal and evidence');
   assert(html.includes('value="'+row.doc+'" selected'),'wheel selection not restored');
   assert(html.includes('value="'+row.id+'" selected'),'tyre selection not restored');
   assert(!r.headers.get('x-robots-tag')?.includes('noindex'),'production worksheet indexing policy');
   for(const [,raw] of article.matchAll(/href="([^"]*\/quelle\/[^"]+)"/g)){
    const href=raw.replace(/&amp;/g,'&');const url=new URL(href,base);
    if(!pageLinks.has(url.pathname))pageLinks.set(url.pathname,href);
   }
   passed++;if(passed%100===0)console.log('Cloud worksheets matched '+passed+'/'+rows.length);
  }catch(e){failures.push({id:row.id,error:String(e.message)});}
 }
}
await Promise.all(Array.from({length:6},scan));
for(const [p,term] of [['/','Das Auftragsblatt'],['/?k=e3*2007%2F46*0027*..','4 Quellzeilen gefunden'],['/impressum','Ayman Amyan'],['/datenschutz','Cloudflare Workers'],['/gutachten-datenbank?q=MAZDA','MAZDA'],['/statistics.json','702']]){
 try{const r=await get(p);const t=await r.text();assert(r.status===200&&t.includes(term),'page/search check');checks.push({path:p,status:'passed'});}catch(e){failures.push({path:p,error:e.message});}
}
for(const p of ['/report.pdf','/eintragbar.db','/data/website-catalog.sqlite','/.operator/source-signing.key','/private-r2/a','/pages/a/1.png','/api/categories','/data/selectors.json']){
 const r=await get(p);if(r.status!==404)failures.push({path:p,error:'must return 404, got '+r.status});
}
const sources=[...pageLinks.values()];let scursor=0,sourcePassed=0;
async function sourceScan(){
 while(scursor<sources.length){
  const href=sources[scursor++];
  try{
   const r=await get(href);const h=await r.text();
   assert(r.status===200&&h.includes('Vollständige Seite')&&h.includes('data:image/png;base64,')&&h.includes('source-marker'),'source page render/marker');
   assert(r.headers.get('x-robots-tag')?.includes('noindex'),'source indexing');
   sourcePassed++;if(sourcePassed%50===0)console.log('Cloud source pages checked '+sourcePassed+'/'+sources.length);
  }catch(e){failures.push({path:new URL(href,base).pathname,error:e.message});}
 }
}
await Promise.all(Array.from({length:4},sourceScan));
if(sources.length){
 const u=new URL(sources[0],base);u.searchParams.set('nachweis','0'.repeat(64));
 const r=await get(u.pathname+u.search);if(r.status!==404)failures.push({test:'source signature tampering',status:r.status});
}
const result={status:failures.length?'failed':'passed',base:base.origin,release_prefix:manifest.release_prefix,
 expected_worksheets:rows.length,worksheets_matched:passed,worksheet_response_bytes:bytes,
 source_pages_checked:sourcePassed,source_page_targets:sources.length,checks,failures,checked_at:new Date().toISOString(),
 production_changed:true,domain_binding:'www.eintragbar.de -> spring-moon-e9e0'};
await writeFile(path.join(root,'docs/cloud-production-validation.json'),JSON.stringify(result,null,2));
console.log(JSON.stringify({...result,failures:failures.slice(0,8)},null,2));if(failures.length)process.exitCode=1;
