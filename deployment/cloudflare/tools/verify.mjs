import {readFile,readdir,stat,writeFile} from 'node:fs/promises';
import {createHash} from 'node:crypto';
import path from 'node:path';
import {fileURLToPath} from 'node:url';
import {validSourceSignature} from '../src/worker.mjs';
const root=path.resolve(fileURLToPath(new URL('..',import.meta.url)));
const manifest=JSON.parse(await readFile(path.join(root,'data/upload-manifest.json'),'utf8'));
const secrets=JSON.parse(await readFile(path.join(root,'.operator/worker-secrets.json'),'utf8'));
const pageSet=new Set(JSON.parse(await readFile(path.join(root,'data/source-pages.json'),'utf8')).map(p=>p.document+'/'+p.page));
let sheets=0,bytes=0,links=0;const locations=new Map();
for(const item of manifest.objects){
 const b=await readFile(path.join(root,'private-r2',item.key));
 if(b.length!==item.bytes||createHash('sha256').update(b).digest('hex')!==item.sha256)throw new Error('Checksum mismatch: '+item.key);
 bytes+=b.length;
 if(item.key.endsWith('.html')){
  sheets++;const text=b.toString('utf8');
  if(!text.startsWith('<article')||!text.endsWith('</article>'))throw new Error('Incomplete worksheet');
  for(const [,raw] of text.matchAll(/href="([^"]*\/quelle\/[^"]+)"/g)){
   const href=raw.replace(/&amp;/g,'&');locations.set(href,1);links++;
  }
 }
}
let checked=0;
for(const href of locations.keys()){
 const u=new URL(href,'https://www.eintragbar.de');const parts=u.pathname.split('/');
 const doc=parts[3],page=Number(parts[4]),q=u.searchParams;
 if(!pageSet.has(doc+'/'+page))throw new Error('Source page not exported');
 if(!await validSourceSignature(doc,page,q.get('zeilen')||'',q.get('bereich')||'',q.get('nachweis')||'',secrets.SOURCE_SIGNING_KEY))throw new Error('Invalid signature');
 const meta=JSON.parse(await readFile(path.join(root,'private-r2',manifest.release_prefix,'pages',doc,page+'.json'),'utf8'));
 const region=q.get('bereich');
 if(region){
  const b=region.split(',').map(Number);
  if(b.length!==4||!b.every(Number.isFinite)||b[0]<-.5||b[1]<-.5||b[2]>meta.width+.5||b[3]>meta.height+.5||b[0]>=b[2]||b[1]>=b[3])throw new Error('Invalid source box '+href);
 }else if(q.get('zeilen')&&!q.get('zeilen').split(',').some(n=>meta.lines[n]))throw new Error('No matching source lines');
 checked++;
}
async function publicFiles(dir){
 const found=[];
 for(const d of await readdir(dir,{withFileTypes:true})){
  const p=path.join(dir,d.name);
  if(d.isDirectory())found.push(...await publicFiles(p));else found.push(p);
 }
 return found;
}
const publicList=await publicFiles(path.join(root,'public'));
if(publicList.some(p=>/\.(sqlite|db|pdf|key|env)$/i.test(p)))throw new Error('Private data in public assets');
const maxAsset=Math.max(...await Promise.all(publicList.map(async p=>(await stat(p)).size)));
const report={status:'passed',sheets,objects:manifest.objects.length,bytes,source_links:links,
 unique_source_locations:checked,source_pages:pageSet.size,public_assets:publicList.length,
 largest_public_asset_bytes:maxAsset,pdf_public:false,database_public:false,
 cloud_resources_created:false,dns_changed:false,checked_at:new Date().toISOString()};
await writeFile(path.join(root,'docs/export-validation.json'),JSON.stringify(report,null,2));
console.log(JSON.stringify(report,null,2));
