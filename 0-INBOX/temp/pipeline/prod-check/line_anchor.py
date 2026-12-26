"""Read only: in each line, do the dash «–», the sentence ends and «pe / …» stand in the same subtitle piece as in the Pāli? Counts only lines where both sides have the same number of the mark.
usage: line_anchor.py <translation.md> <marked Pāli root.md> [samples]"""
import re,sys,collections,random; M='↩️'; ID=re.compile(r' \^((?:T|\d+)-[\w-]+)\s*$'); random.seed(3)
def B(f): return {ID.search(p)[1]:re.sub(r'!\[\[.*?\]\]\n','',ID.sub('',p)) for p in open(f,encoding='utf8').read().split('\n\n') if ID.search(p) and M in p and p[0]!='#'}
def anchors(t,rx):   # per line: piece number (within the block) each mark is in, taken just before the mark's end
    out=[];n=0
    for l in t.split('\n'):
        L=[]
        for part in re.split('('+M+')',l):
            if part==M: n+=1
            else: L+= [n]*len(re.findall(rx,part))
        out.append(L)
    return out
X,R=B(sys.argv[1]),B(sys.argv[2]); N=int(sys.argv[3]) if len(sys.argv)>3 else 0
for name,rp,rt in (('dash','–','–'),('sentence end',r'[.?](?=\s|$)',r'[.?။।](?=[\s»”)]|$)'),('elision',r'…pe…|…',r'…')):
    tot=off=0; bad=collections.OrderedDict()
    for i in X:
        if i not in R or X[i].count(M)!=R[i].count(M): continue
        a,b=anchors(R[i],rp),anchors(X[i],rt)
        if len(a)!=len(b): continue
        for x,y in zip(a,b):
            if len(x)==len(y):
                for p,q in zip(x,y):
                    tot+=1
                    if p!=q: off+=1; bad.setdefault(i,[]).append(q-p)
    print(f'{name}: compared {tot}, in another piece {off} ({off/max(tot,1):.1%}) in {len(bad)} blocks',list(bad.items())[:6] if not N else random.sample(list(bad.items()),min(N,len(bad))))
