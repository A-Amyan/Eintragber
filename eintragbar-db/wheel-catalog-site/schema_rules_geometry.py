"""Schema 06 native line/rect geometry; a point needs finite-length enclosing segments."""
from collections import defaultdict
from contextlib import closing
from pathlib import Path
import json,sqlite3,zlib
import schema_alignment as a
TOLERANCE=1.5

def segments(visuals,tolerance=TOLERANCE):
    raw=[]
    for i,v in enumerate(visuals):
        if v['kind'] not in ('line','rect'):continue
        x0,y0,x1,y1=v['bbox'];w=x1-x0;h=y1-y0
        if h<tolerance and w>3:raw.append(dict(axis='h',coordinate=(y0+y1)/2,lo=x0,hi=x1,objects=[i]))
        if w<tolerance and h>3:raw.append(dict(axis='v',coordinate=(x0+x1)/2,lo=y0,hi=y1,objects=[i]))
    bundled=[]
    for axis in ('h','v'):
        ordered=sorted((v for v in raw if v['axis']==axis),key=lambda v:(v['coordinate'],v['lo']))
        clusters=[]
        for v in ordered:
            if not clusters or v['coordinate']-clusters[-1][0]['coordinate']>=tolerance:clusters.append([])
            clusters[-1].append(v)
        for group in clusters:
            coordinate=sum(v['coordinate'] for v in group)/len(group)
            for v in sorted(group,key=lambda v:v['lo']):
                if bundled and bundled[-1]['axis']==axis and abs(bundled[-1]['coordinate']-coordinate)<1e-8 and v['lo']<=bundled[-1]['hi']+tolerance:
                    bundled[-1]['hi']=max(bundled[-1]['hi'],v['hi']);bundled[-1]['objects'].extend(v['objects'])
                else:bundled.append(dict(axis=axis,coordinate=coordinate,lo=v['lo'],hi=v['hi'],objects=list(v['objects'])))
    return bundled

def enclosing(lines,x,y):
    sides={'left':[],'right':[],'top':[],'bottom':[]}
    for v in lines:
        c=v['coordinate']
        if v['axis']=='v' and v['lo']-.01<=y<=v['hi']+.01:
            sides['left' if c<x else 'right'].append(v)
        elif v['axis']=='h' and v['lo']-.01<=x<=v['hi']+.01:
            sides['top' if c<y else 'bottom'].append(v)
    if any(not v for v in sides.values()):return None
    chosen={side:(max(v,key=lambda q:q['coordinate']) if side in ('left','top') else min(v,key=lambda q:q['coordinate'])) for side,v in sides.items()}
    return dict(bbox=[chosen[k]['coordinate'] for k in ('left','top','right','bottom')],sides=chosen)

def check_source(src):
    cache={};counts=defaultdict(int);findings=[]
    for cell in src.execute('SELECT * FROM table_cell_verification'):
        key=cell['document'],cell['page']
        if key not in cache:
            packed=src.execute('SELECT objects FROM page WHERE document=? AND number=?',key).fetchone()[0]
            cache[key]=segments(json.loads(zlib.decompress(packed))['visuals'])
        box=json.loads(cell['bbox']);cx=(box[0]+box[2])/2;cy=(box[1]+box[3])/2
        found=enclosing(cache[key],cx,cy)
        state='native_segments_match' if found and max(abs(a-b) for a,b in zip(found['bbox'],box))<=1.5 else 'native_segment_capture_difference' if found else 'native_enclosure_not_found'
        counts[state]+=1
        if state!='native_segments_match':
            findings.append(dict(cell_id=cell['cell_id'],document=key[0],page=key[1],stored_bbox=box,native_enclosure=found,state=state,lines=cell['lines'],literal=cell['raw']))
    return dict(counts=dict(counts),findings=findings,pages_checked=len(cache),tolerance_pt=TOLERANCE)

def validate_application_cells(src):
    cache={};checked=set();conflicts=[]
    for table in src.execute('SELECT * FROM category_table'):
        cells=a.cells(src,table);head,roles,family=a.classify(cells)
        if not family:continue
        tire_columns=[col for col,role in roles.items() if role=='tire']
        body=[c for c in cells if c['row_index']>head and c['col_index'] in tire_columns and a.parse_tire(c['raw'])]
        for tire in body:
            owned=[c for c in cells if c['row_index']==tire['row_index'] and roles.get(c['col_index'])]
            for c in owned:
                if c['id'] in checked:continue
                checked.add(c['id']);key=table['document'],table['page']
                if key not in cache:
                    packed=src.execute('SELECT objects FROM page WHERE document=? AND number=?',key).fetchone()[0]
                    cache[key]=segments(json.loads(zlib.decompress(packed))['visuals'])
                box=json.loads(c['bbox']);found=enclosing(cache[key],(box[0]+box[2])/2,(box[1]+box[3])/2)
                if not found or max(abs(x-y) for x,y in zip(box,found['bbox']))>1.5:
                    conflicts.append(dict(document=key[0],page=key[1],cell_id=c['id'],stored_bbox=box,native=found))
    return dict(application_cells=len(checked),conflicts=conflicts)

def fixtures():
    lines=segments([dict(kind='rect',bbox=b) for b in [[0,0,20,.72],[0,19.28,20,20],[0,0,.72,20],[19.28,0,20,20]]])
    assert enclosing(lines,10,10)
    other=segments([dict(kind='rect',bbox=b) for b in [[0,0,20,.72],[0,19.28,20,20],[0,30,.72,50],[19.28,30,20,50]]])
    assert enclosing(other,10,10) is None
    merged=segments([dict(kind='rect',bbox=b) for b in [[0,0,10,.72],[10,0,20,.72]]])
    assert len(merged)==1 and merged[0]['hi']==20
    return 3

def main():
    fixtures()
    with closing(sqlite3.connect(a.SOURCE.as_uri()+'?mode=ro',uri=True)) as src:
        src.row_factory=sqlite3.Row;result=check_source(src)
        result['application_gate']=validate_application_cells(src)
    (a.BASE/'schema-audit/native-geometry-result.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf8')
    print(a.j(dict(counts=result['counts'],pages=result['pages_checked'],fixtures=3,application_gate=result['application_gate'])))
if __name__=='__main__':main()

