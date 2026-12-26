"""Where a Pāli cut stands right after a sentence end, «–» or «…pe…», put the translation's cut after the same-numbered mark of the same line (only if both lines have the same number of that mark). Only ↩️ marks move.
usage: markcuts.py <in.md> <out.md> <marked Pāli root.md>"""
import re,sys; M='↩️'; ID=re.compile(r' \^((?:T|\d+)-[\w-]+)\s*$'); fi,fo,fr=sys.argv[1:4]
def lines(t):   # [(plain line, [cut offsets in it])], a cut at a line start is offset 0
    out=[]
    for l in t.split('\n'):
        s='';c=[]
        for n,x in enumerate(l.split(M)):
            if n: s=s.rstrip(' ')+(' ' if s.strip() else ''); c.append(len(s)); x=x.lstrip(' ')
            s+=x
        out.append([s,c])
    for a,b in zip(out,out[1:]):   # a mark at the end of a line cuts at the next line's start
        if a[1] and a[1][-1]>=len(a[0]): a[1].pop(); b[1].insert(0,0); a[0]=a[0].rstrip(' ')
    return out
def join(L):
    r=[]
    for k,(s,c) in enumerate(L):
        if k and c and c[0]==0: r[-1]+=' '+M; c=c[1:]
        o='';p=0
        for x in c: o+=s[p:x].rstrip(' ')+' '+M+' '; p=x
        r.append(o+s[p:])
    return '\n'.join(r)
MK=[(r'[.?](?=[)»”]*(?: |$))',r'[.?](?=[)»”]*(?: |$))'),(r' –',r' –'),(r'…pe…|…',r'…')]
R={ID.search(p)[1]:re.sub(r'!\[\[.*?\]\]\n','',ID.sub('',p)) for p in open(fr,encoding='utf8').read().split('\n\n') if ID.search(p) and M in p and p[0]!='#'}
raw=open(fi,encoding='utf8',newline='').read(); P=raw.replace('\r\n','\n').split('\n\n'); moved=0; bl=0; skip=0
for z,p in enumerate(P):
    m=ID.search(p)
    if not m or M not in p or p[0]=='#' or m[1] not in R: continue
    body=p[:m.start()]; k=re.match(r'(?:!\[\[.*?\]\]\n)*',body).end(); X=lines(body[k:]); Y=lines(R[m[1]])
    if len(X)!=len(Y) or join(X)!=body[k:]: skip+=join(X)!=body[k:]; continue
    ch=0
    for x,y in zip(X,Y):
        if len(x[1])!=len(y[1]) or not x[1]: continue
        n=list(x[1]); fix=[False]*len(n)
        for a,b in MK:
            pa=[g.end() for g in re.finditer(a,y[0])]; pb=[g.end() for g in re.finditer(b,x[0])]
            if len(pa)!=len(pb): continue
            for j,c in enumerate(y[1]):
                if c==0 or fix[j]: continue
                h=[i for i,e in enumerate(pa) if re.fullmatch(r'[.)»” ]*',y[0][e:c]) and e<=c]
                if h: 
                    g=re.match(r'[.,;)»”]*(?: |$)',x[0][pb[h[-1]]:])
                    if g: n[j]=pb[h[-1]]+g.end(); fix[j]=True
        if n!=x[1] and n==sorted(set(n)) and n[-1]<len(x[0]) and all(b-a>3 for a,b in zip([0]+[q for q in n if q],[q for q in n if q])): ch+=sum(a!=b for a,b in zip(n,x[1])); x[1]=n
    if ch:
        new=join(X); f=lambda t:re.sub(r'\s+',' ',t.replace(M,' ')); assert f(new)==f(body[k:]) and new.count(M)==body.count(M); P[z]=body[:k]+new+p[m.start():]; moved+=ch; bl+=1
t='\n\n'.join(P); open(fo,'w',encoding='utf8',newline='').write(t.replace('\n','\r\n') if '\r\n' in raw else t); print('blocks',bl,'cuts moved',moved,'| not read back the same, left',skip)
