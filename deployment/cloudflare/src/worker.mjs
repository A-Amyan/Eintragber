import rows from '../data/selectors.json' with {type:'json'};
import stats from '../data/statistics.json' with {type:'json'};

const ROUTE='/gutachten-datenbank';
const esc=value=>String(value??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#x27;'}[c]));
const number=n=>Number(n).toLocaleString('de-DE');
export function approvalKey(value){
  const v=String(value??'').trim();
  if(/^[a-z]\s*\d{3}$/i.test(v.replace(/\s+/g,'')))return 'national:'+v.replace(/\s+/g,'').toUpperCase();
  const parts=v.toLowerCase().match(/[a-z]+|\d+/g)||[];
  if(parts.length<5||parts[0]!=='e')return '';
  return parts.map(x=>/^\d+$/.test(x)?String(Number(x)):x).join(':');
}
export function approvalMatches(value,keys){
  const base=approvalKey(value);
  return !!base&&keys.some(key=>base===key||base.startsWith(key+':'));
}
export function selection(query){
  const arg=k=>(query.get(k)||'').slice(0,180);
  const search=arg('k');let [make,model,doc,caseId]=['marke','modell','rad','fall'].map(arg);
  if(caseId&&!make&&!model&&!doc){
    const direct=rows.find(r=>r.id===caseId);
    if(direct)({make,model,doc}=direct);
  }
  const available=search?rows.filter(r=>approvalMatches(search,r.keys)):rows;
  if(search&&!make){const values=[...new Set(available.map(r=>r.make))];if(values.length===1)make=values[0];}
  const makes=available.filter(r=>r.make===make);
  if(search&&!model){const values=[...new Set(makes.map(r=>r.model))];if(values.length===1)model=values[0];}
  const models=makes.filter(r=>r.model===model);
  const tyres=models.filter(r=>r.doc===doc);
  return {search,make,model,doc,caseId,available,makes,models,tyres,selected:tyres.find(r=>r.id===caseId)};
}
function options(items,key,selected,label){
  const counts=new Map();
  for(const r of items)counts.set(r[key],(counts.get(r[key])||0)+1);
  return '<option value="">'+esc(label)+'</option>'+[...counts].sort((a,b)=>a[0].toLowerCase().localeCompare(b[0].toLowerCase(),'de')).map(([value,n])=>{
    const row=items.find(r=>r[key]===value);
    const text=key==='doc'?row.wheel+' · '+row.name:key==='id'?row.tire+' · PDF S. '+row.page:value+' ('+n+')';
    return '<option value="'+esc(value)+'"'+(selected===value?' selected':'')+'>'+esc(text)+'</option>';
  }).join('');
}
function footer(){
  return '<footer class="wrap site-footer"><span>© Eintragbar</span><nav aria-label="Rechtliches"><a href="/impressum">Impressum</a> <a href="/datenschutz">Datenschutz</a></nav><p>Der deutsche Wortlaut ist zitiert, nicht übersetzt. Einordnung und Werkstatthinweise ersetzen weder das Originalgutachten noch die Prüfung am Fahrzeug.</p><p>Originalgutachten sind beim jeweiligen Hersteller erhältlich. Hier werden Quellenstellen mit Markierung angezeigt; vollständige PDF-Dateien werden nicht zum Download angeboten.</p></footer>';
}
function document(title,body,{sample=false,source=false}={}){
  return '<!doctype html><html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>'+esc(title)+' · Eintragbar</title><link rel="stylesheet" href="/style.css"><link rel="stylesheet" href="/fonts.css"><link rel="stylesheet" href="/sample.css"><link rel="stylesheet" href="/deployment.css">'+(sample?'<script defer src="/sample.js"></script>':'')+'</head><body><header><div class="wrap topbar"><a href="/" class="brand">eintragbar.</a><span>Für Werkstätten · Quellenprüfung</span></div></header><main class="wrap '+(source?'catalog':sample?'sample':'legal')+'">'+body+'</main>'+footer()+'</body></html>';
}
function statistics(){
  return '<section class="coverage" aria-labelledby="coverage-title"><h2 id="coverage-title">Welche Räder ausgewertet sind</h2><p>Diese Veröffentlichung enthält ausschließlich die geprüfte Stichprobe aus 54 Dokumenten. Gezählt werden gedruckte Radtyp-Bezeichnungen; Größenkennungen bleiben erhalten. Quellzeilen können mehrere Reifen enthalten und sind keine Anzahl freigegebener Kombinationen.</p><div class="coverage-grid">'+stats.brands.map(b=>'<article><h3>'+esc(b.brand)+'</h3><strong>'+number(b.application_rows)+' Quellzeilen</strong><p>'+number(b.wheel_type_labels)+' Radtyp-Bezeichnungen · '+number(b.wheel_sizes)+' Felgengrößen · '+number(b.documents)+' Dokumente</p></article>').join('')+'</div><dl class="stats-grid">'+[
    ['Dokumente',stats.documents],['PDF-Seiten',stats.pages],['Quellzeilen',stats.application_rows],['Radtyp-Bezeichnungen',stats.wheel_type_labels],['Auflagen-Codes mit Namensraum',stats.condition_codes],['Codes mit mindestens einem Wortlaut',stats.codes_with_some_literal],['Codes ohne hinterlegten Wortlaut',stats.codes_without_literal],['Nacharbeitsprofile',stats.rework_profiles],['Erfasste Tabellen',stats.tables],['Tabellenzellen',stats.cells],['Fahrzeugmarken belegt',stats.vehicle_makes],['Zeilen ohne belegte Marke',stats.rows_without_proven_make]
  ].map(([label,n])=>'<div><dt>'+esc(label)+'</dt><dd>'+number(n)+'</dd></div>').join('')+'</dl><p class="hint">Stand: '+stats.as_of+'. Codes werden als Paar aus Namensraum und Code gezählt. Ein hinterlegter Wortlaut bestätigt nicht automatisch den Geltungsbereich in jeder Anwendung. Nacharbeitsprofile sind dokumentierte Tabellenzeilen; die Zuordnung zur gewählten Anwendung steht im Auftragsblatt.</p><p class="hint">Offene Lesarten, Achszuordnungen und Anzugsmomente bleiben am jeweiligen Datensatz sichtbar. Keine automatische Abnahme oder pauschale Vollständigkeitszusage. <a href="/statistics.json">Zahlen und Definitionen</a></p></section>';
}
export async function renderHome(query,env){
  const s=selection(query);
  let detail='<p class="none">Bitte Fahrzeugmarke, Verkaufsbezeichnung, Rad und Reifen auswählen.</p>';
  if(s.selected){
    const obj=await env.EVIDENCE.get(env.RELEASE_PREFIX+'/sheets/'+s.selected.id+'.html');
    if(!obj)throw new Error('Missing worksheet');
    detail=await obj.text();
  }
  const fields=[
    ['marke','Fahrzeugmarke',options(s.available,'make',s.make,'Marke wählen')],
    ['modell','Verkaufsbezeichnung',options(s.makes,'model',s.model,'Bezeichnung wählen')],
    ['rad','Rad',options(s.models,'doc',s.doc,'Rad wählen')],
    ['fall','Reifen',options(s.tyres,'id',s.caseId,'Reifen wählen')]
  ];
  let status='';
  if(s.search)status=s.available.length?'<p class="hint" role="status"><strong>'+s.available.length+' Quellzeilen gefunden'+(s.make?' · '+esc(s.make):'')+'</strong>. Bitte die verbleibenden Listen auswählen.</p>':'<p class="status" role="status">Kein Treffer für diese Grundnummer in den 54 Dokumenten. Nummer prüfen oder die Suche zurücksetzen.</p>';
  const content='<p class="eyebrow">GEPRÜFTE STICHPROBE · RAD UND REIFEN</p><p class="intro-text">'+number(stats.wheel_type_labels)+' Radtyp-Bezeichnungen · '+stats.documents+' Dokumente · '+number(stats.condition_codes)+' Auflagen-Codes · '+number(stats.rework_profiles)+' Nacharbeitsprofile</p><h1>Das Auftragsblatt, das dem Gutachten beiliegen sollte.</h1><p class="intro-text">Genehmigungsnummer aus dem Fahrzeugschein eintippen oder Fahrzeug und Rad wählen. Das Auftragsblatt zeigt die extrahierten Rad- und Reifenangaben, Befestigungsteile, Anzugsmomente, Auflagen und Hinweise mit ihren Quellenstellen.</p><div class="picker"><form action="/" method="get" class="kform"><label for="k">Genehmigungsnummer — Feld K der Zulassungsbescheinigung</label><div class="kline"><input id="k" name="k" value="'+esc(s.search)+'" placeholder="e1*2007/46*1783*00"><button class="button">Fahrzeug suchen</button></div><p class="hint">Die Grundnummer dient der Suche. Nachträge und Grenzen stehen im Auftragsblatt. <a href="/">Suche zurücksetzen</a></p>'+status+'</form><form id="selectors" action="/" method="get"><input type="hidden" name="k" value="'+esc(s.search)+'"><div class="sample-filters">'+fields.map(([name,title,opts])=>'<label>'+title+'<select id="'+name+'" name="'+name+'">'+opts+'</select></label>').join('')+'</div><noscript><button class="button">Auswahl anwenden</button></noscript></form></div><p class="hint">54 Gutachten und Anlagen · 422 PDF-Seiten · '+number(rows.length)+' Quellzeilen. Offene Achsangaben und fehlende Fahrzeugbezeichnungen bleiben sichtbar. <a href="'+ROUTE+'">Alle Quellzeilen durchsuchen</a></p><div class="sample-sheet">'+detail+'</div>'+statistics();
  return document('Auftragsblatt für Rad und Reifen',content,{sample:true});
}
function listing(query){
  const q=(query.get('q')||'').slice(0,180).trim();
  const tyre=(query.get('reifen')||'').slice(0,24).replace(/\s/g,'').toUpperCase();
  const doc=(query.get('dokument')||'').slice(0,64);
  const matches=rows.filter(r=>(!doc||r.doc===doc)&&q.toLowerCase().split(/\s+/).every(w=>r.search.includes(w))&&(!tyre||r.tire.replace(/\s/g,'').toUpperCase().includes(tyre)));
  const totalPages=Math.max(1,Math.ceil(matches.length/40));
  const page=Math.min(totalPages,Math.max(1,Number.parseInt(query.get('seite')||'1',10)||1));
  const docs=[...new Map(rows.map(r=>[r.doc,r])).values()].sort((a,b)=>a.name.localeCompare(b.name));
  const nav=[[-1,'Zurück'],[1,'Weiter']].filter(([d])=>page+d>0&&page+d<=totalPages).map(([d,label])=>{
    const p=new URLSearchParams({q,reifen:tyre,dokument:doc,seite:page+d});
    return '<a class="button ghost" href="'+ROUTE+'?'+esc(p)+'">'+label+'</a>';
  }).join(' ');
  return document('Gutachten-Datenbank','<h1>Gutachten-Datenbank</h1><p>54 Dokumente · 422 PDF-Seiten · '+number(rows.length)+' Quellzeilen</p><form class="catalog-search" action="'+ROUTE+'"><label>Fahrzeug, Feld K oder Rad<input name="q" value="'+esc(q)+'"></label><label>Reifengröße<input name="reifen" value="'+esc(tyre)+'"></label><label>Dokument<select name="dokument"><option value="">Alle</option>'+docs.map(r=>'<option value="'+r.doc+'"'+(r.doc===doc?' selected':'')+'>'+esc(r.name)+'</option>').join('')+'</select></label><button class="button">Suchen</button></form><p>'+matches.length+' Treffer · Seite '+page+'</p><div class="table-wrap"><table><thead><tr><th>Fahrzeug laut Quelle</th><th>Reifen</th><th>Dokument</th></tr></thead><tbody>'+matches.slice((page-1)*40,page*40).map(r=>'<tr><td><a href="/?fall='+r.id+'">'+esc(r.vehicle||r.model)+'</a></td><td>'+esc(r.tire)+'</td><td>'+esc(r.name)+' · S. '+r.page+'</td></tr>').join('')+'</tbody></table></div><p>'+nav+'</p>');
}
function marker(box,width,height,anchor){
  if(!Array.isArray(box)||box.length!==4||!box.every(Number.isFinite))return '';
  let [x,y,u,v]=box;
  if(!(-.5<=x&&x<u&&u<=width+.5&&-.5<=y&&y<v&&v<=height+.5))return '';
  x=Math.max(0,x);y=Math.max(0,y);u=Math.min(width,u);v=Math.min(height,v);
  return '<span class="source-marker" id="'+anchor+'" aria-label="Markierte Fundstelle" style="left:'+(100*x/width).toFixed(5)+'%;top:'+(100*y/height).toFixed(5)+'%;width:'+(100*(u-x)/width).toFixed(5)+'%;height:'+(100*(v-y)/height).toFixed(5)+'%"></span>';
}
export async function validSourceSignature(doc,page,lines,region,token,secret){
  if(!secret||!/^[a-f0-9]{64}$/.test(secret)||!/^[a-f0-9]{64}$/.test(token))return false;
  const bytes=Uint8Array.from(secret.match(/../g),h=>Number.parseInt(h,16));
  const key=await crypto.subtle.importKey('raw',bytes,{name:'HMAC',hash:'SHA-256'},false,['verify']);
  return crypto.subtle.verify('HMAC',key,Uint8Array.from(token.match(/../g),h=>Number.parseInt(h,16)),new TextEncoder().encode(JSON.stringify([doc,page,lines,region])));
}
export async function renderSource(doc,page,query,env){
  const lines=query.get('zeilen')||'',region=query.get('bereich')||'',token=query.get('nachweis')||'';
  if(lines.length>700||region.length>160||!await validSourceSignature(doc,page,lines,region,token,env.SOURCE_SIGNING_KEY))return null;
  const stem=env.RELEASE_PREFIX+'/pages/'+doc+'/'+page;
  const obj=await env.EVIDENCE.get(stem+'.json');
  if(!obj)return null;
  const meta=await obj.json();
  let marks=[];
  if(region){
    const box=region.split(',').map(Number);
    const m=marker(box,meta.width,meta.height,'seitenbereich');if(m)marks.push(m);
  }
  if(!marks.length&&lines)for(const n of new Set(lines.split(',').filter(x=>/^\d+$/.test(x)))){
    const m=marker(meta.lines[n],meta.width,meta.height,'line-'+n);if(m)marks.push(m);
  }
  const image=await env.EVIDENCE.get(stem+'.png');
  if(!image)return null;
  const bytes=new Uint8Array(await image.arrayBuffer());let binary='';
  for(let n=0;n<bytes.length;n+=32768)binary+=String.fromCharCode(...bytes.subarray(n,n+32768));
  const external=meta.manufacturer_url?'<a href="'+esc(meta.manufacturer_url)+'" rel="noopener noreferrer">Gutachten beim Hersteller suchen ↗</a>':'Herstellerlink für diese Quelle noch offen.';
  return document('Quelle','<p><a href="'+ROUTE+'">← Gutachten-Datenbank</a></p><h1>'+esc(meta.name)+'</h1><p>PDF-Seite '+page+' · '+external+'</p>'+(marks.length?'':'<p>Für diese Fundstelle sind keine verlässlichen Markierungskoordinaten hinterlegt.</p>')+'<figure class="source-document" aria-label="PDF-Seite '+page+'"><img width="'+meta.image_width+'" height="'+meta.image_height+'" alt="Vollständige Seite '+page+' des Gutachtens" src="data:image/png;base64,'+btoa(binary)+'">'+marks.join('')+'</figure>',{source:true});
}
function secure(response,env,{source=false}={}){
  const h=new Headers(response.headers);
  h.set('X-Content-Type-Options','nosniff');h.set('Referrer-Policy','no-referrer');
  h.set('Content-Security-Policy',"default-src 'self'; style-src 'self' 'unsafe-inline'; img-src 'self' data:; script-src 'self'; object-src 'none'; base-uri 'none'; frame-ancestors 'none'; form-action 'self'");
  h.set('Permissions-Policy','camera=(), microphone=(), geolocation=()');
  h.set('Strict-Transport-Security','max-age=31536000');
  if(source||env.INDEXABLE!=='1')h.set('X-Robots-Tag','noindex, nofollow');
  return new Response(response.body,{status:response.status,headers:h});
}
const htmlResponse=html=>new Response(html,{headers:{'Content-Type':'text/html; charset=utf-8','Cache-Control':'private, no-store'}});
const notFound=()=>new Response('Nicht gefunden',{status:404,headers:{'Content-Type':'text/plain; charset=utf-8','Cache-Control':'no-store'}});
export default {
  async fetch(request,env){
    const url=new URL(request.url);let response;let source=false;
    try{
      if(!['GET','HEAD'].includes(request.method))response=new Response('Method not allowed',{status:405,headers:{Allow:'GET, HEAD'}});
      else if(env.CANONICAL_HOST&&(url.hostname==='eintragbar.de'||url.protocol==='http:')){
        url.hostname=env.CANONICAL_HOST;url.protocol='https:';response=Response.redirect(url.toString(),308);
      }else if(['/impressum.html','/datenschutz.html'].includes(url.pathname)){
        url.pathname=url.pathname.replace('.html','');response=Response.redirect(url.toString(),308);
      }else if(url.pathname==='/'||url.pathname==='/index.html'){
        // Support existing hash deep links through a small, same-origin upgrade script.
        response=htmlResponse(await renderHome(url.searchParams,env));
      }else if(url.pathname===ROUTE||url.pathname===ROUTE+'/')response=htmlResponse(listing(url.searchParams));
      else if(/^\/gutachten-datenbank\/fall\/[a-f0-9]{64}$/.test(url.pathname)){
        url.search='?fall='+url.pathname.split('/').pop();url.pathname='/';response=Response.redirect(url.toString(),302);
      }else if(/^\/gutachten-datenbank\/quelle\/[a-f0-9]{64}\/[1-9]\d{0,3}$/.test(url.pathname)){
        source=true;
        const parts=url.pathname.split('/');const html=await renderSource(parts[3],Number(parts[4]),url.searchParams,env);
        response=html?htmlResponse(html):notFound();
      }else if(['/impressum','/datenschutz'].includes(url.pathname)){
        const asset=new URL(url);asset.pathname+='.html';
        response=await env.ASSETS.fetch(new Request(asset,{method:'GET'}));
      }else if(url.pathname==='/robots.txt'){
        response=new Response(env.INDEXABLE==='1'?'User-agent: *\nAllow: /\nDisallow: /gutachten-datenbank/quelle/\nSitemap: https://www.eintragbar.de/sitemap.xml\n':'User-agent: *\nDisallow: /\n',{headers:{'Content-Type':'text/plain; charset=utf-8'}});
      }else if(/^\/(?:style\.css|sample\.css|fonts\.css|sample\.js|deployment\.css|statistics\.json|sitemap\.xml)$/.test(url.pathname)||/^\/fonts\/(?:[a-z0-9-]+\.woff2|LICENSE\.txt)$/.test(url.pathname)){
        response=await env.ASSETS.fetch(request);
      }else response=notFound();
    }catch(error){
      response=new Response('Die Daten sind vorübergehend nicht verfügbar. Bitte später erneut versuchen.',{status:503,headers:{'Content-Type':'text/plain; charset=utf-8','Cache-Control':'no-store'}});
    }
    const secured=secure(response,env,{source});
    return request.method==='HEAD'?new Response(null,{status:secured.status,headers:secured.headers}):secured;
  }
};
