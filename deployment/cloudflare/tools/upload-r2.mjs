// Deliberate remote operation: run only when the operator decides to upload to R2.
import {S3Client,PutObjectCommand,HeadObjectCommand} from '@aws-sdk/client-s3';
import {readFile,writeFile} from 'node:fs/promises';
import {createHash} from 'node:crypto';
import path from 'node:path';
import {fileURLToPath} from 'node:url';
const root=path.resolve(fileURLToPath(new URL('..',import.meta.url)));
const required=['CLOUDFLARE_ACCOUNT_ID','R2_ACCESS_KEY_ID','R2_SECRET_ACCESS_KEY'];
for(const name of required)if(!process.env[name])throw new Error('Missing environment variable: '+name);
if(!/^[a-f0-9]{32}$/i.test(process.env.CLOUDFLARE_ACCOUNT_ID))throw new Error('Invalid Cloudflare account ID');
const config=JSON.parse(await readFile(path.join(root,'wrangler.json'),'utf8'));
const manifest=JSON.parse(await readFile(path.join(root,'data/upload-manifest.json'),'utf8'));
const bucket=process.env.R2_BUCKET||config.r2_buckets[0].bucket_name;
const client=new S3Client({
 region:'auto',endpoint:'https://'+process.env.CLOUDFLARE_ACCOUNT_ID+'.r2.cloudflarestorage.com',
 credentials:{accessKeyId:process.env.R2_ACCESS_KEY_ID,secretAccessKey:process.env.R2_SECRET_ACCESS_KEY},
 requestChecksumCalculation:'WHEN_REQUIRED',responseChecksumValidation:'WHEN_REQUIRED'
});
let cursor=0,uploaded=0,reused=0;
const errors=[];
async function run(){
 while(cursor<manifest.objects.length){
  const item=manifest.objects[cursor++];
  try{
   if(!item.key.startsWith(manifest.release_prefix+'/')||item.key.includes('..'))throw new Error('Invalid object key');
   const body=await readFile(path.join(root,'private-r2',item.key));
   if(createHash('sha256').update(body).digest('hex')!==item.sha256)throw new Error('Local checksum mismatch: '+item.key);
   let exists=false;
   try{const h=await client.send(new HeadObjectCommand({Bucket:bucket,Key:item.key}));exists=h.ContentLength===item.bytes&&h.Metadata?.sha256===item.sha256;}
   catch(e){if(![403,404].includes(e.$metadata?.httpStatusCode))throw e;}
   if(exists)reused++;
   else{
    await client.send(new PutObjectCommand({Bucket:bucket,Key:item.key,Body:body,
      ContentType:item.key.endsWith('.png')?'image/png':item.key.endsWith('.html')?'text/html; charset=utf-8':'application/json',
      Metadata:{sha256:item.sha256},CacheControl:'private, no-store'}));
    const h=await client.send(new HeadObjectCommand({Bucket:bucket,Key:item.key}));
    if(h.ContentLength!==item.bytes||h.Metadata?.sha256!==item.sha256)throw new Error('Remote metadata verification failed: '+item.key);
    uploaded++;
   }
   if((uploaded+reused)%100===0)console.log('Verified objects:',uploaded+reused,'/',manifest.objects.length);
  }catch(e){errors.push({key:item.key,error:e.name||'UploadError'});}
 }
}
await Promise.all(Array.from({length:6},run));
const report={bucket,release_prefix:manifest.release_prefix,uploaded,reused,errors,verified_by:'locally hashed upload plus remote HEAD size and sha256 metadata',at:new Date().toISOString()};
await writeFile(path.join(root,'.operator/upload-receipt.json'),JSON.stringify(report,null,2));
console.log(JSON.stringify({uploaded,reused,failures:errors.length}));
if(errors.length)process.exitCode=1;
