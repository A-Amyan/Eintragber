// Local-only bridge: Wrangler's authenticated remote R2 binding, no public ingest route.
import manifest from '../data/upload-manifest.json' with {type:'json'};
const allowed=new Map(manifest.objects.map(x=>[x.key,x]));
const reply=(data,status=200)=>Response.json(data,{status,headers:{'Cache-Control':'no-store','X-Content-Type-Options':'nosniff'}});
export default {async fetch(request,env){
 const u=new URL(request.url);
 if(!['127.0.0.1','localhost'].includes(u.hostname))return reply({error:'Local only'},403);
 if(!env.UPLOAD_LOCAL_KEY||request.headers.get('Authorization')!=='Bearer '+env.UPLOAD_LOCAL_KEY)return reply({error:'Unauthorized'},401);
 if(Date.now()>Number(env.UPLOAD_EXPIRES_AT))return reply({error:'Session expired'},410);
 if(!['POST','PUT'].includes(request.method))return reply({error:'Method not allowed'},405);
 let key;
 try{key=decodeURIComponent(u.pathname.slice(1));}catch{return reply({error:'Invalid key'},400);}
 const expected=allowed.get(key);if(!expected)return reply({error:'Unknown object'},404);
 if(request.method==='POST'){
  const obj=await env.EVIDENCE.get(key);
  if(!obj)return reply({error:'Missing'},404);
  const bytes=await obj.arrayBuffer();
  const hash=Array.from(new Uint8Array(await crypto.subtle.digest('SHA-256',bytes))).map(x=>x.toString(16).padStart(2,'0')).join('');
  return reply({key,bytes:bytes.byteLength,sha256:hash,verified:bytes.byteLength===expected.bytes&&hash===expected.sha256});
 }
 const body=await request.arrayBuffer();
 if(body.byteLength!==expected.bytes)return reply({error:'Wrong length'},400);
 const hash=Array.from(new Uint8Array(await crypto.subtle.digest('SHA-256',body))).map(x=>x.toString(16).padStart(2,'0')).join('');
 if(hash!==expected.sha256)return reply({error:'Wrong hash'},400);
 const prior=await env.EVIDENCE.head(key);
 if(prior?.size===expected.bytes&&prior?.customMetadata?.sha256===hash)return reply({key,bytes:prior.size,sha256:hash,reused:true});
 await env.EVIDENCE.put(key,body,{sha256:hash,httpMetadata:{contentType:key.endsWith('.html')?'text/html; charset=utf-8':key.endsWith('.png')?'image/png':'application/json',cacheControl:'private, no-store'},customMetadata:{sha256:hash}});
 const stored=await env.EVIDENCE.head(key);
 if(stored?.size!==expected.bytes||stored?.customMetadata?.sha256!==hash)return reply({error:'Remote verification failed'},502);
 return reply({key,bytes:stored.size,sha256:hash,reused:false});
}};
