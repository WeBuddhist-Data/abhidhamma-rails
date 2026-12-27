"""Read only: load a Thai source file and its Pāli root as piece lists, Thai blocks mapped by their transclusion lines."""
import re
M='↩️'; ID=re.compile(r' \^((?:T|\d+)-[\w-]+)\s*$'); EMB=re.compile(r'!\[\[[^\]#]*#\^([\w-]+)\]\]')
def rd(f): return open(f,encoding='utf-8',newline='').read().replace('\r\n','\n')
def cl(x): return re.sub(r'\[\^\w+\]','',x).strip().replace('\n',' / ')
def pali(f):
    d={}
    for p in rd(f).split('\n\n'):
        m=ID.search(p)
        if m and not p.startswith('#') and not p.startswith('---'): d[m[1]]=[cl(x) for x in EMB.sub('',ID.sub('',p)).split(M)]
    return d
def thai(f):
    """list of (block id, [covered pali ids], [pieces]); blocks without an id are kept with id None"""
    out=[]; emb=[]; t=rd(f); t=t[t.index('\n---',4)+4:]
    for p in t.split('\n\n'):
        if not p.strip() or p.lstrip().startswith('#') : continue
        e=EMB.findall(p); body=EMB.sub('',p).strip()
        emb+=e
        if not body: continue
        m=ID.search(' '+body); 
        out.append((m[1] if m else None,emb,[cl(x) for x in ID.sub('',body).split(M)])); emb=[]
    return out
