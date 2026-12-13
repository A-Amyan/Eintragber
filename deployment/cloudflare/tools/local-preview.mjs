// Local adapter executes the same Worker fetch handler without any cloud resources.
import {createServer} from 'node:http';
import {readFile} from 'node:fs/promises';
import {fileURLToPath} from 'node:url';
import path from 'node:path';
import worker from '../src/worker.mjs';
export const root=path.resolve(fileURLToPath(new URL('..',import.meta.url)));
const mime=p=>p.endsWith('.html')?'text/html; charset=utf-8':p.endsWith('.css')?'text/css; charset=utf-8':p.endsWith('.js')?'application/javascript':p.endsWith('.woff2')?'font/woff2':p.endsWith('.xml')?'application/xml; charset=utf-8':'application/json; charset=utf-8';
export async function localEnv(){
 const config=JSON.parse(await readFile(path.join(root,'wrangler.json'),'utf8'));
 const secrets=JSON.parse(await readFile(path.join(root,'.operator/worker-secrets.json'),'utf8'));
 return {...config.vars,...secrets,
  ASSETS:{async fetch(req){
   const pathname=decodeURIComponent(new URL(req.url).pathname);
   const p=path.resolve(root,'public','.'+pathname);
   if(!p.startsWith(path.join(root,'public')+path.sep))return new Response('Not found',{status:404});
   try{return new Response(await readFile(p),{headers:{'Content-Type':mime(p)}});}catch{return new Response('Not found',{status:404});}
  }},
  EVIDENCE:{async get(key){
   const p=path.resolve(root,'private-r2',key);
   if(!p.startsWith(path.join(root,'private-r2')+path.sep))return null;
   try{const b=await readFile(p);return {text:async()=>b.toString('utf8'),json:async()=>JSON.parse(b),arrayBuffer:async()=>b.buffer.slice(b.byteOffset,b.byteOffset+b.byteLength)};}catch{return null;}
  }}
 };
}
export async function start(port=8796){
 const env=await localEnv();
 const server=createServer(async(req,res)=>{
  try{
   if(!['127.0.0.1:'+server.address().port,'localhost:'+server.address().port].includes(req.headers.host)){res.writeHead(400);res.end('Invalid Host');return;}
   const response=await worker.fetch(new Request('http://'+req.headers.host+req.url,{method:req.method}),env);
   res.writeHead(response.status,Object.fromEntries(response.headers));res.end(Buffer.from(await response.arrayBuffer()));
  }catch{res.writeHead(500);res.end('Local preview unavailable');}
 });
 await new Promise(resolve=>server.listen(port,'127.0.0.1',resolve));console.log('http://127.0.0.1:'+server.address().port+'/');return server;
}
if(process.argv[1]&&path.resolve(process.argv[1])===fileURLToPath(import.meta.url))await start(Number(process.argv[2]||8796));
