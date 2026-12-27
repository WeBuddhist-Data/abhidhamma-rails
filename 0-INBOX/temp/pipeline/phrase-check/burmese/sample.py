"""Read only: random sample of flagged cuts, spread over the phrases, and of cuts called fine, for reading by hand. usage: sample.py 5|6 n_flagged n_ok"""
import random; from check import *
b,n,k=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); random.seed(7); P,X,tot,fl,okl,seen,miss,nc=run(b)
lab=collections.defaultdict(list)
for r,v in fl.items():
    for i,j,d in v: lab[i,j].append((r,d))
by=collections.defaultdict(list)
for q,v in lab.items():
    for r,d in v: by[r].append(q)
pick=[]; rules=sorted(by,key=lambda r:len(by[r]))
while len(pick)<min(n,len(lab)):
    for r in rules:
        c=[q for q in by[r] if q not in pick]
        if c and len(pick)<n: pick.append(random.choice(c))
print('FLAGGED')
for m,(i,j) in enumerate(pick,1): print(m,'+'.join(r for r,_ in lab[i,j]),lab[i,j][0][1]); print(show(P,X,i,j,60))
ok=sorted({t[:2] for v in okl.values() for t in v}-set(lab)); print('FINE')
for i,j in random.sample(ok,k): print(show(P,X,i,j,45))
