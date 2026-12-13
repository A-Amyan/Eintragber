import argparse
from collections import Counter
from contextlib import closing
import importlib.util
import json
from pathlib import Path
import sys
import zlib

from . import VERSION
from . import rules
from .storage import connect, filehash, stable, add_fact


def load_reader(path):
    spec = importlib.util.spec_from_file_location('eintragbar_legacy_reader',path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def geometry(page):
    """All observed chars and drawing bboxes, losslessly compressed in SQL."""
    chars = [{'seq':i,'text':c.get('text',''),'bbox':[c['x0'],c['top'],c['x1'],c['bottom']]}
             for i,c in enumerate(page.chars)]
    visuals = [{'kind':kind,'bbox':[o['x0'],o['top'],o['x1'],o['bottom']]}
               for kind,objects in [('image',page.images),('line',page.lines),('rect',page.rects),('curve',page.curves)] for o in objects]
    return {'chars':chars,'visuals':visuals}


def page_blocks(chars):
    # Reuse the independent, explicitly heuristic geometric line grouper.
    sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'werkzeug'))
    from abdeckungsprobe import lines
    return lines([(c['seq'],c['text'],c['bbox']) for c in chars])


def process(db, path, reader=None, backend='pdfplumber'):
    import pdfplumber
    from pypdf import PdfReader
    h = filehash(path)
    run_version=VERSION+'-'+backend
    current = db.execute('SELECT status,version FROM document WHERE hash=?',(h,)).fetchone()
    if current and current['status']=='captured' and current['version']==run_version:
        return 'skipped'
    if current:
        raise ValueError('Vorhandenen Stand nicht überschreiben: neue DB für neue Version verwenden')
    try:
        with db:
            db.execute('INSERT INTO document(hash,path,version,status) VALUES(?,?,?,?)',
                       (h,str(path.resolve()),run_version,'processing'))
            layout_pdf = None if backend=='pdfium' else PdfReader(path)
            if backend=='pdfium':
                from .pdfium_source import Document
                opened=Document(path)
            else:
                opened=pdfplumber.open(path)
            all_layout, all_families = [], set()
            with opened as pdf:
                if layout_pdf is not None and len(pdf.pages)!=len(layout_pdf.pages):
                    raise ValueError('Seitenzahl widersprüchlich')
                if not pdf.pages:
                    raise ValueError('PDF ohne Seiten')
                for number,page in enumerate(pdf.pages,1):
                    observed = geometry(page)
                    layout = page.layout() if backend=='pdfium' else (layout_pdf.pages[number-1].extract_text(extraction_mode='layout') or '')
                    all_layout.append(layout)
                    families = rules.family(layout)
                    all_families.update(families)
                    blocks = page_blocks(observed['chars'])
                    members = [m for b in blocks for m in b['members']]
                    if sorted(members)!=list(range(len(observed['chars']))):
                        raise ValueError('Zeicheninventar nicht genau einmal zugeordnet')
                    status = 'uninterpreted' if any(c['text'].strip() for c in observed['chars']) else 'no_text_review_required'
                    db.execute('INSERT INTO page VALUES(?,?,?,?,?,?,?)',
                        (h,number,page.width,page.height,layout,
                         zlib.compress(json.dumps(observed,ensure_ascii=False).encode()),status))
                    kind = 'unknown'
                    ids = []
                    for seq,b in enumerate(blocks,1):
                        kind = rules.section(b['text'],kind)
                        bid = stable(h,number,seq,run_version)
                        ids.append(bid)
                        db.execute('INSERT INTO block VALUES(?,?,?,?,?,?,?,?,?)',
                            (bid,h,number,seq,kind,b['text'],json.dumps(b['bbox']),
                             zlib.compress(json.dumps(b['members']).encode()),'uninterpreted'))
                        for fact_kind,value,quote in rules.extract_line(b['text'],kind):
                            add_fact(db,h,fact_kind,value,quote,[bid],VERSION)
                    # All text remains open, including lines with lexical facts.
                    # Chunks retain the complete page text through ordered blocks.
                    chunk, chunk_ids = [], []
                    for bid,b in zip(ids,blocks):
                        if chunk and sum(len(t)+1 for t in chunk)+len(b['text'])>3000:
                            enqueue(db,h,number,chunk,chunk_ids)
                            chunk,chunk_ids=[],[]
                        chunk.append(b['text']); chunk_ids.append(bid)
                    if chunk:
                        enqueue(db,h,number,chunk,chunk_ids)
                    if observed['visuals']:
                        finding(db,h,'visual_review',{'page':number,'objects':len(observed['visuals'])})
                    if status=='no_text_review_required':
                        finding(db,h,'no_text',{'page':number})
                    if getattr(page,'annotations',0):
                        finding(db,h,'annotations_review',{'page':number,'count':page.annotations})
                    if getattr(page,'rotation',0):
                        finding(db,h,'rotation_review',{'page':number,'rotation':page.rotation})
                    page.close()
            if reader:
                # Full-document input retains page continuations. These rows have
                # document provenance only and remain unresolved spatial candidates.
                rows = reader.fahrzeugzeilen('\n\f\n'.join(all_layout))
                finding(db,h,'legacy_vehicle_candidates',{'count':len(rows),
                    'rows':rows,'engine':backend+'-layout','review_required':True})
            if not all_families:
                finding(db,h,'unresolved_family_or_role',{'message':'Keine positive Rollenzuordnung; nicht automatisch allgemeiner Teil.'})
            if filehash(path)!=h:
                raise ValueError('Quelldatei während Verarbeitung verändert')
            db.execute('UPDATE document SET status=?,pages=?,families=? WHERE hash=?',
                       ('captured',len(all_layout),json.dumps(sorted(all_families)),h))
        return 'captured'
    except Exception:
        # Transaction rollback leaves no partial document or approval behind.
        raise


def finding(db, doc, kind, detail):
    db.execute('INSERT OR IGNORE INTO finding VALUES(?,?,?,?)',
        (stable(doc,kind,detail),doc,kind,json.dumps(detail,ensure_ascii=False)))


def enqueue(db, doc, page, chunks, ids):
    payload={'project':'eintragbar','document':doc,'page':page,'blocks':ids,
        'text':'\n'.join(chunks),'scope':'unresolved','prompt_version':'1'}
    jid=stable(payload)
    db.execute('INSERT OR IGNORE INTO job(id,document,payload) VALUES(?,?,?)',
               (jid,doc,json.dumps(payload,ensure_ascii=False)))


def summary(db):
    def counts(table,column):
        return {str(r[0]):r[1] for r in db.execute(f'SELECT {column},count(*) FROM {table} GROUP BY {column}')}
    return {'documents':counts('document','status'),'pages':counts('page','status'),
        'blocks':counts('block','state'),'facts':counts('fact','kind'),
        'fact_states':counts('fact','state'),'jobs':counts('job','status'),
        'semantic_completeness':'not_established','release':'not_approved'}


def run(args):
    reader=load_reader(args.reader) if args.reader else None
    if args.inventory:
        p=args.inventory.resolve()
        with closing(__import__('sqlite3').connect(p.as_uri()+'?mode=ro',uri=True)) as inv:
            paths=[Path(r[0]) for r in inv.execute('SELECT min(path) FROM location GROUP BY hash ORDER BY hash')]
    else:
        paths=args.pdf
    if args.limit:
        paths=paths[:args.limit]
    args.out.mkdir(parents=True,exist_ok=True)
    log=args.out/'progress.jsonl'
    with closing(connect(args.db)) as db:
        with db:
            run_id=db.execute('INSERT INTO run(version,status) VALUES(?,?)',(VERSION,'running')).lastrowid
        errors=0
        for i,path in enumerate(paths,1):
            try:
                state=process(db,path,reader)
                event={'index':i,'total':len(paths),'file':path.name,'status':state}
            except Exception as e:
                errors+=1
                event={'index':i,'total':len(paths),'file':str(path),'status':'error','error':type(e).__name__+': '+str(e)[:300]}
            with log.open('a',encoding='utf-8') as f:
                f.write(json.dumps(event,ensure_ascii=False)+'\n')
            with db:
                db.execute('UPDATE run SET completed=?,errors=? WHERE id=?',(i,errors,run_id))
            if i%20==0 or i==len(paths):
                print(json.dumps(event,ensure_ascii=False),flush=True)
        result=summary(db)
        result.update({'run_id':run_id,'attempted':len(paths),'errors':errors,'version':VERSION})
        with db:
            db.execute('UPDATE run SET status=?,finished=CURRENT_TIMESTAMP WHERE id=?',
                       ('completed_with_errors' if errors else 'completed',run_id))
        (args.out/'summary.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
    return 1 if errors else 0


def main():
    p=argparse.ArgumentParser(description='Lokale, fortsetzbare Quellenpipeline; keine Veröffentlichung')
    p.add_argument('--db',type=Path,required=True)
    group=p.add_mutually_exclusive_group(required=True)
    group.add_argument('--inventory',type=Path)
    group.add_argument('--pdf',type=Path,action='append')
    p.add_argument('--reader',type=Path)
    p.add_argument('--limit',type=int)
    p.add_argument('--out',type=Path,required=True)
    args=p.parse_args()
    if args.limit is not None and args.limit<=0:
        p.error('--limit muss positiv sein')
    raise SystemExit(run(args))


if __name__=='__main__':
    main()
