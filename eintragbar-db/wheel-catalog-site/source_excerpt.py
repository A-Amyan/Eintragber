"""Show a signed evidence location on its source page."""
from base64 import b64encode
from hashlib import sha256
from hmac import compare_digest, new
import json
import math
from secrets import token_bytes
from struct import unpack

SECRET = token_bytes(32)


def signature(doc,page,lines,region):
    payload=json.dumps([doc,page,lines,region],separators=(',',':')).encode()
    return new(SECRET,payload,sha256).hexdigest()


def manufacturer_url(family):
    if family=='006_oxigin':
        return 'https://www.oxigin.de/Gutachten/'
    if family.startswith('009_'):
        return 'https://www.alcar.de/tuv-gutachten'
    return None


def marker(box,width,height,anchor):
    if not isinstance(box,list) or len(box)!=4:
        return ''
    if not all(isinstance(n,(int,float)) and math.isfinite(n) for n in box):
        return ''
    x,y,u,v=box
    if not -.5<=x<u<=width+.5 or not -.5<=y<v<=height+.5:
        return ''
    x,y=max(0,x),max(0,y)
    u,v=min(width,u),min(height,v)
    return (f'<span class="source-marker" id="{anchor}" aria-label="Markierte Fundstelle" '
            f'style="left:{x/width*100:.5f}%;top:{y/height*100:.5f}%;'
            f'width:{(u-x)/width*100:.5f}%;height:{(v-y)/height*100:.5f}%"></span>')


def source_excerpt(db,doc,page,args,esc,frame,route):
    ids=args.get('zeilen',[''])[0][:700]
    region=args.get('bereich',[''])[0][:160]
    token=args.get('nachweis',[''])[0]
    if not compare_digest(token,signature(doc,page,ids,region)):
        return None
    meta=db.execute("""SELECT d.name,d.family,p.width,p.height,i.png FROM web_document d
      JOIN page p ON p.document=d.id JOIN page_image i ON i.document=d.id AND i.page=p.number
      WHERE d.id=? AND p.number=?""",(doc,page)).fetchone()
    if not meta:
        return None
    marks=[]
    if region:
        try:
            box=list(map(float,region.split(',')))
        except ValueError:
            return None
        mark=marker(box,meta['width'],meta['height'],'seitenbereich')
        if mark:
            marks.append(mark)
    if not marks and ids:
        requested=dict.fromkeys(int(x) for x in ids.split(',') if x.isdecimal())
        for n in requested:
            row=db.execute('SELECT bbox FROM block WHERE document=? AND page=? AND seq=?',(doc,page,n)).fetchone()
            if row:
                mark=marker(json.loads(row['bbox']),meta['width'],meta['height'],f'line-{n}')
                if mark:
                    marks.append(mark)
    image=b64encode(meta['png']).decode('ascii')
    image_width,image_height=unpack('>II',meta['png'][16:24])
    unavailable='' if marks else '<p>Für diese Fundstelle sind keine verlässlichen Markierungskoordinaten hinterlegt.</p>'
    url=manufacturer_url(meta['family'])
    external=(f'<a href="{url}" rel="noopener noreferrer">Gutachten beim Hersteller suchen ↗</a>'
              if url else 'Herstellerlink für diese Quelle noch offen.')
    return frame('Quelle',f"""<p><a href="{route}">← Gutachten-Datenbank</a></p>
      <h1>{esc(meta['name'])}</h1><p>PDF-Seite {page} · {external}</p>{unavailable}
      <figure class="source-document" aria-label="PDF-Seite {page}">
        <img width="{image_width}" height="{image_height}" alt="Vollständige Seite {page} des Gutachtens" src="data:image/png;base64,{image}">
        {''.join(marks)}
      </figure>""")

