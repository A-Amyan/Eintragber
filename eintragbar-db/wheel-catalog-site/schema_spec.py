"""Safe Schema loading and complete source-node inventory (including comment contracts)."""
from pathlib import Path
from hashlib import sha256
import sys,json
BASE=Path(__file__).resolve().parent
SPEC=BASE.parents[1]/'Schema'
sys.path.insert(0,str(BASE/'schema-audit/vendor'))
import yaml

def load_specs():
    result={}
    for p in sorted(SPEC.glob('*.yaml')):
        data=p.read_bytes();root=yaml.compose(data.decode('utf-8-sig'),Loader=yaml.SafeLoader)
        def check(node):
            if isinstance(node,yaml.MappingNode):
                seen=set()
                for k,v in node.value:
                    key=(k.tag,k.value)
                    if key in seen:raise ValueError(f'Duplicate Schema key {p.name}:{k.start_mark.line+1}')
                    seen.add(key);check(v)
            elif isinstance(node,yaml.SequenceNode):
                for v in node.value:check(v)
        check(root)
        result[p.name]=dict(sha256=sha256(data).hexdigest(),data=yaml.safe_load(data.decode('utf-8-sig')),node=root,raw=data)
    assert len(result)==6
    return result

def all_items(specs):
    rows=[]
    for file,entry in specs.items():
        text=entry['raw'].decode('utf-8-sig');source_lines=text.splitlines()
        def walk(node,path,section):
            if isinstance(node,yaml.MappingNode):
                for k,v in node.value:walk(v,path+[k.value],section or k.value)
            elif isinstance(node,yaml.SequenceNode):
                if not node.value:leaf(node,path,section,'empty_sequence')
                for i,v in enumerate(node.value):walk(v,path+[i],section)
            else:leaf(node,path,section,'scalar')
        def leaf(node,path,section,kind):
            pointer='/'+ '/'.join(str(x).replace('~','~0').replace('/','~1') for x in path)
            first=node.start_mark.line+1;last=node.end_mark.line+(1 if node.end_mark.column else 0)
            last=max(first,last)
            key=sha256((file+pointer).encode()).hexdigest()
            rows.append(dict(id=key,file=file,path=path,pointer=pointer,section=section,kind=kind,
                             first=first,last=last,text=node.value if kind=='scalar' else '[]',
                             yaml_tag=node.tag,raw='\n'.join(source_lines[first-1:last])))
        walk(entry['node'],[],None)
        # Every consecutive comment block is retained. Editorial separators remain context records.
        first=None;comment=[]
        def flush(last):
            nonlocal first,comment
            if first is None:return
            value='\n'.join(comment)
            pointer=f'/@comment/{first}'
            rows.append(dict(id=sha256((file+pointer).encode()).hexdigest(),file=file,path=['@comment',first],
                             pointer=pointer,section='@comment',kind='comment',first=first,last=last,
                             text=value,yaml_tag='comment',raw='\n'.join(source_lines[first-1:last])))
            first=None;comment=[]
        for n,line in enumerate(source_lines,1):
            if line.lstrip().startswith('#'):
                if first is None:first=n
                comment.append(line.lstrip()[1:].strip())
            else:flush(n-1)
        flush(len(source_lines))
        for n,line in enumerate(source_lines,1):
            if line.lstrip().startswith('#'):continue
            single=double=False;escaped=False
            for pos,char in enumerate(line):
                if escaped:escaped=False;continue
                if char==chr(92) and double:escaped=True;continue
                if char=="'" and not double:single=not single
                elif char=='"' and not single:double=not double
                elif char=='#' and not single and not double and (pos==0 or line[pos-1].isspace()):
                    pointer=f'/@inline_comment/{n}'
                    rows.append(dict(id=sha256((file+pointer).encode()).hexdigest(),file=file,
                      path=['@inline_comment',n],pointer=pointer,section='@comment',kind='inline_comment',
                      first=n,last=n,text=line[pos+1:].strip(),yaml_tag='comment',raw=line))
                    break
    return rows

