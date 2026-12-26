"""Trial: where a Pāli piece starts a line, start the English piece at the same line; other cuts stay, or go to the
nearest clause end when they no longer fit between their neighbours. Only ↩️ marks move.
usage: linecuts.py <in.md> <out.md> <marked Pāli root.md> [--count | --blocks a,b,…]"""
import re,sys
fi,fo=sys.argv[1:3]; M='↩️'
ID=re.compile(r' \^((?:T|\d+)-[\w-]+)\s*$')
def units(f):
    d={}
    for p in open(f,encoding='utf-8').read().replace('\r\n','\n').split('\n\n'):
        m=ID.search(p)
        if m and M in p and not p.startswith('#'): d[m[1]]=p[:m.start()]
    return d
def plain(t):   # text without marks, cut offsets, line starts
    q=t.split(M); out='';cuts=[]
    for n,x in enumerate(q):
        x=x.strip(' ')
        if n:
            nl=x.startswith('\n') or out.endswith('\n'); x=x.lstrip('\n') if out.endswith('\n') else x
            if not nl: out+=' '
            cuts.append(len(out)+(1 if x.startswith('\n') else 0))
        out+=x
    return out,cuts,[0]+[m.end() for m in re.finditer('\n',out)]
def join(s,cuts):
    r='';last=0
    for c in cuts:
        a=s[last:c]; 
        r+=(a[:-1].rstrip(' ')+' '+M+'\n') if a.endswith('\n') else a.rstrip(' ')+' '+M+' '; last=c
    return r+s[last:]
R=units(sys.argv[3]); raw=open(fi,encoding='utf-8',newline='').read(); crlf='\r\n' in raw; P=raw.replace('\r\n','\n').split('\n\n')
pick=set(sys.argv[sys.argv.index('--blocks')+1].split(',')) if '--blocks' in sys.argv else None; bad=[]; done=[]
for z,p in enumerate(P):
    m=ID.search(p)
    if not m or M not in p or p.startswith('#') or m[1] not in R: continue
    i=m[1]; body=p[:m.start()]; k=re.match(r'(?:!\[\[.*?\]\]\n)*',body).end(); s,c,L=plain(body[k:]); rs,rc,rL=plain(R[i])
    if len(L)!=len(rL) or len(c)!=len(rc): continue
    want=[L[rL.index(x)] if x in rL else None for x in rc]
    if all(w is None or w==y for w,y in zip(want,c)): continue
    bad.append((i,sum(w is not None and w!=y for w,y in zip(want,c))))
    if "--count" in sys.argv or (pick is not None and i not in pick): continue
    n=list(want); 
    for j in range(len(n)):
        if n[j] is not None: continue
        lo=n[j-1] if j else 0; hi=next((w for w in want[j+1:] if w is not None),len(s)); free=sum(1 for w in want[j:] if w is None) if hi==len(s) else sum(1 for w in want[j:want.index(hi,j)] )
        ends=[e.end() for e in re.finditer(r'[,;.?!:…”)।] (?=\S)|\n',s) if lo+25<e.end()<hi-25]
        if lo<c[j]<hi and (c[j]-lo>25 and hi-c[j]>25*free): n[j]=c[j]; continue
        rlo=rc[j-1] if j else 0; rhi=next((rc[t] for t in range(j+1,len(rc)) if want[t] is not None),len(rs)); goal=lo+(hi-lo)*(rc[j]-rlo)/(rhi-rlo)
        words=[e.end() for e in re.finditer(r' ',s) if lo+15<e.end()<hi-15]; n[j]=min(ends or words,key=lambda e:abs(e-goal))
    assert n==sorted(set(n)),(i,n)
    new=join(s,n); f=lambda t:re.sub(r'\s+',' ',t.replace(M,' ')); assert f(new)==f(body[k:]) and new.count(M)==body.count(M),i
    P[z]=body[:k]+new+p[m.start():]; done.append((i,sum(a!=b for a,b in zip(n,c))))
print('blocks with a line start off its cut',len(bad),'cuts',sum(b for _,b in bad)); print('changed',done)
if '--count' not in sys.argv: t='\n\n'.join(P); open(fo,'w',encoding='utf-8',newline='').write(t.replace('\n','\r\n') if crlf else t)
