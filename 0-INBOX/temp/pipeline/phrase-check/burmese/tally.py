"""Read only: figures for the report, plus the cuts inside a Pāli sentence, by sentence number. usage: tally.py 5|6"""
import random; from check import *
b=sys.argv[1]; P,X,tot,fl,okl,seen,miss,nc=run(b); U={t[:2] for v in fl.values() for t in v}
print('cuts',nc,'checked',len(seen),'off',len(U),'blocks',len({i for i,_ in U}),'of',len(P))
for n in sorted(tot): print(f'  {n} | {tot[n]} | {len(fl[n])} | nc {miss[n]}')
ph={t[:2] for n in tot if n not in('other sentence ends','question ends','…pe… ends') for v in (fl[n],okl[n]) for t in v}
o=[(len({t[:2] for t in v['other sentence ends']}-ph)) for v in (fl,okl)]; print('  sentence ends at no other phrase: off',o[0],'fine',o[1])
late=early=0
for q in U:
    d=max((t[2] for v in fl.values() for t in v if t[:2]==q),key=abs); late+=d<0; early+=d>0
print('text shown late (cut too soon)',late,'text shown early (cut too late)',early)
if b=='6':
    n=collections.Counter()
    for i,j,d in fl['no ca starts']:
        x=X[i]; k=x.cc[j]; ends=[x.c[m.end()] for l,y in lines(x.t) for m in [*re.finditer(BS,x.t)]]; n['whole but-clause early' if d>0 and k in ends else 'part early' if d>0 else 'cut too soon']+=1
    print(n)
# inside a sentence
mid=[];same=0;nocmp=0
for i,p in P.items():
    x=X[i]; la,lx=list(lines(p.t)),list(lines(x.t))
    for j in range(len(p.cc)):
        if (i,j) in seen: continue
        if len(la)!=len(lx): nocmp+=1; continue
        l=max(k for k,(o,_) in enumerate(la) if p.c[o]<=p.cc[j]); U1=[p.c[la[l][0]+m.end()] for m in PS.finditer(la[l][1])]; V=[x.c[lx[l][0]+m.end()] for m in BS.finditer(lx[l][1])]
        if len(U1)!=len(V): nocmp+=1; continue
        s=sum(u<p.cc[j] for u in U1); lo=V[s-1] if s else x.c[lx[l][0]]; hi=V[s] if s<len(V) else x.c[lx[l][0]+len(lx[l][1])]
        k=x.cc[j]
        if lo<k<hi: same+=1
        else: mid.append((i,j,'at the sentence start' if k==lo else 'at the sentence end' if k==hi else 'in another sentence'))
print('inside a sentence: same sentence',same,'| not comparable',nocmp,'|',collections.Counter(t[2] for t in mid),'blocks',len({t[0] for t in mid}),'| blocks with any',len({t[0] for t in mid}|{i for i,_ in U}))
random.seed(3)
for i,j,w in random.sample(mid,min(14,len(mid))): print(w,show(P,X,i,j,70))
