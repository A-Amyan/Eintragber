"""Separate paragraph boundaries where source glyph geometry proves them."""
from collections import defaultdict
from contextlib import closing
import json
import re
import sqlite3
import zlib

import catalog
from build_comprehensive_inventory import DB,REPORT
from reconcile_information import j
from verify_comprehensive_conditions import norm

CODE=re.compile(r'(?<!\S)(?=[A-Z0-9]{0,2}\d)[A-Z0-9]{3}\)\s+(?=[A-ZÄÖÜ])')
FOOTER=re.compile(r'^(?:Benannt unter der Registriernummer|von der Benennungsstelle des Kraftfahrt)')
SCHEMA="""
CREATE TABLE IF NOT EXISTS full_condition_segment(
 application TEXT,field TEXT,code TEXT,source_candidate TEXT NOT NULL,
 literal TEXT NOT NULL,geometry TEXT NOT NULL,removed_margin_glyphs TEXT NOT NULL,reason TEXT NOT NULL,
 PRIMARY KEY(application,field,code),FOREIGN KEY(application,field,code)
 REFERENCES full_application_condition(application,field,code));
"""


def segments(src,out):
    pg={}
    raw={}
    native={(i['document'],i['page'],json.loads(i['lines'])[0]):i
       for i in out.execute("SELECT id,document,page,lines,source_key,literal FROM inventory_item WHERE kind='native_line'")}
    def read(doc,page,line):
        key=doc,page,line
        if key not in raw:
            k=doc,page
            if k not in pg:
                r=src.execute('SELECT width,objects FROM page WHERE document=? AND number=?',k).fetchone()
                pg[k]=(r['width'],{c['seq']:c for c in json.loads(zlib.decompress(r['objects']))['chars']})
            width,chars=pg[k]
            i=native[key]
            members=src.execute('SELECT members FROM block WHERE id=?',(i['source_key'],)).fetchone()[0]
            blocks=sorted((chars[n] for n in json.loads(zlib.decompress(members))),key=lambda g:(g['bbox'][0],g['seq']))
            slots=[(c,g) for g in blocks for c in g['text'] if not c.isspace()]
            literal=i['literal']
            if ''.join(x[0] for x in slots)!=''.join(literal.split()):
                raw[key]=None
                return None
            margin=[]
            kept=[]
            for c in literal:
                if c.isspace():
                    kept.append((c,None))
                else:
                    kept.append((c,False))
            p=0
            for n,(c,g) in enumerate(kept):
                if g is None:
                    continue
                _,actual=slots[p]
                p+=1
                if actual['bbox'][2]<27 or actual['bbox'][0]>width-27:
                    if not re.fullmatch(r'[\d§*./-]+',actual['text']):
                        raw[key]=None
                        return None
                    margin.append(actual)
                    kept[n]=('',None)
                else:
                    kept[n]=(c,actual)
            raw[key]=(i,kept,margin)
        return raw[key]

    query="""SELECT q.*,k.row_cell FROM full_condition_open q JOIN full_condition_check k USING(application,field,code)
         WHERE q.reason LIKE 'The candidate contains a second%' OR q.reason LIKE 'The candidate includes a margin%'"""
    items=out.execute(query).fetchall()
    for r in items:
        doc=r['row_document']
        e=json.loads(r['definition'])[0]
        if e.get('continuation'):
            continue
        selected=[]
        stopped=False
        removed=[]
        for ix,line in enumerate(e['lines']):
            source=read(doc,e['page'],line)
            if source is None:
                selected=[]
                break
            item,chars,margin=source
            chars=[pair for pair in chars if pair[0]]
            value=''.join(c for c,g in chars)
            match=list(CODE.finditer(value))
            if ix==0:
                first=next((m for m in match if m.start()==len(value)-len(value.lstrip()) and m.group().startswith(r['code']+')')),None)
                if first is None:
                    selected=[]
                    break
                match=[m for m in match if m!=first]
            if FOOTER.match(value.strip()):
                stopped=True
                break
            if match:
                m=match[0]
                first_g=chars[m.start()][1]
                # A new heading must start at the printed left condition margin.
                if not first_g or not 62<=first_g['bbox'][0]<=78:
                    selected=[]
                    break
                chars=chars[:m.start()]
                stopped=True
            body=[g for c,g in chars if g]
            if body:
                box=[min(g['bbox'][0] for g in body),min(g['bbox'][1] for g in body),
                     max(g['bbox'][2] for g in body),max(g['bbox'][3] for g in body)]
                selected.append({'item':item['id'],'line':line,'bbox':box,'literal':norm(''.join(c for c,g in chars))})
            removed.extend({'line':line,'seq':g['seq'],'literal':g['text'],'bbox':g['bbox']} for g in margin)
            if stopped:
                break
        text=norm(' '.join(k['literal'] for k in selected))
        if not text or not text.startswith(r['code']+')') or not text.endswith(('.','!','?')) or not (stopped or removed):
            continue
        if CODE.search(text[4:]) or FOOTER.search(text):
            continue
        why='Exact glyph alignment separates the printed condition from a following left-aligned code or from unrelated margin glyphs. The direct or shared row cell preserves the reference.'
        out.execute('INSERT INTO full_condition_segment VALUES(?,?,?,?,?,?,?,?)',
                    (r['application'],r['field'],r['code'],e['literal'],text,j(selected),j(removed),why))
        payload=[{'document':doc,'page':e['page'],'literal':text,'lines':[x['line'] for x in selected],
                  'regions':[x['bbox'] for x in selected],'source_items':[x['item'] for x in selected]}]
        out.execute("""UPDATE full_application_condition SET state='verified_physical_row_and_literal',definition=?,reason=?
                    WHERE application=? AND field=? AND code=?""",(j(payload),why,r['application'],r['field'],r['code']))
        out.execute("""UPDATE full_condition_check SET result='confirmed',method='geometric_paragraph_boundary_and_physical_row',
                     reason=?,definition_items=? WHERE application=? AND field=? AND code=?""",
                    (why,j([x['item'] for x in selected]),r['application'],r['field'],r['code']))


def main():
    with closing(catalog.connect()) as src,closing(sqlite3.connect(DB)) as out:
        out.row_factory=sqlite3.Row
        out.execute('PRAGMA foreign_keys=ON')
        out.executescript(SCHEMA)
        with out:
            segments(src,out)
            assert not out.execute('PRAGMA foreign_key_check').fetchall()
            assert out.execute('PRAGMA integrity_check').fetchone()[0]=='ok'
        report=json.loads(REPORT.read_text(encoding='utf-8'))
        report['application_conditions']=dict(out.execute('SELECT state,count(*) FROM full_application_condition GROUP BY state'))
        report['new_clause_checks']=dict(out.execute('SELECT result,count(*) FROM full_condition_check GROUP BY result'))
        report['unresolved_clause_reasons']=dict(out.execute("SELECT reason,count(*) FROM full_condition_check WHERE result='open' GROUP BY reason"))
        report['geometric_clause_segments']=out.execute('SELECT count(*) FROM full_condition_segment').fetchone()[0]
        REPORT.write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
        print(j(report))


if __name__=='__main__':
    main()


