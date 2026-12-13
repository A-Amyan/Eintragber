import {readFile,writeFile} from 'node:fs/promises';
import {createHash} from 'node:crypto';
import path from 'node:path';import {fileURLToPath} from 'node:url';
const root=path.resolve(fileURLToPath(new URL('..',import.meta.url)));
const manifest=JSON.parse(await readFile(path.join(root,'data/upload-manifest.json'),'utf8'));
const secrets=JSON.parse(await readFile(path.join(root,'.operator/upload-session.json'),'utf8'));
const base='http://127.0.0.1:8797/';
const verify=process.argv.includes('--readback');
const limit=process.argv.includes('--one')?1:manifest.objects.length;
let cursor=0,passed=0,reused=0;const failures=[];
async function run(){
 while(cursor<limit){
  const item=manifest.objects[cursor++];
  try{
   const body=verify?null:await readFile(path.join(root,'private-r2',item.key));
   if(body&&createHash('sha256').update(body).digest('hex')!==item.sha256)throw new Error('Local checksum mismatch');
   let result;
   for(let attempt=0;attempt<4;attempt++){
    try{
     const r=await fetch(base+item.key,{method:verify?'POST':'PUT',headers:{Authorization:'Bearer '+secrets.UPLOAD_LOCAL_KEY},...(body?{body}:{})});
     if(!r.ok)throw new Error('HTTP '+r.status);
     result=await r.json();break;
    }catch(error){if(attempt===3)throw error;await new Promise(r=>setTimeout(r,500*(attempt+1)));}
   }
   if(result.sha256!==item.sha256||result.bytes!==item.bytes||(verify&&!result.verified))throw new Error('Remote data mismatch');
   passed++;if(result.reused)reused++;
   if(passed%100===0)console.log((verify?'Read back':'Uploaded')+' and verified '+passed+'/'+limit);
  }catch(e){failures.push({key:item.key,error:String(e.message).slice(0,200)});}
 }
}
await Promise.all(Array.from({length:6},run));
const report={method:verify?'full remote R2 GET and SHA-256 inside authenticated bridge':'local source SHA-256, R2 PUT checksum, remote HEAD metadata and length',
 scope:manifest.release_prefix,expected:limit,passed,reused,failures,at:new Date().toISOString()};
if(!process.argv.includes('--one'))await writeFile(path.join(root,'.operator',verify?'remote-readback.json':'upload-receipt.json'),JSON.stringify(report,null,2));
console.log(JSON.stringify({expected:limit,passed,reused,failures:failures.length}));
if(failures.length){console.log(JSON.stringify(failures.slice(0,5)));process.exitCode=1;}
