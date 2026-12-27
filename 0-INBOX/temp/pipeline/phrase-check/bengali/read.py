from check import *
def show(X,P,i,j,w=100): print(f'^{i} {j}\n  P …{P[i][j][-w:]} ‖ {P[i][j+1][:w]}\n  B …{X[i][j][-w-20:]} ‖ {X[i][j+1][:w+20]}')
n=int(sys.argv[1]); what=sys.argv[2]; k=int(sys.argv[3]); X,P,_=load(n); R=R5 if n==5 else R6
t,b=flags(X,P,R); A={c for v in b.values() for c in v}; o,_s=pieces(X,P,T5 if n==5 else T6); F=A|set(o)
C,L=inside(X,P); C=set(C)-F; L=set(L)-F-C
cov={(i,j) for i in P for j in range(len(P[i])-1) if any((el or er) and ((pl and re.search(pl,P[i][j])) or (pr and re.match(pr,P[i][j+1]))) for _n,pl,pr,el,er in R)}
allc={(i,j) for i in P for j in range(len(P[i])-1)}
S={'sent':set(b['sentence ends']),'noca':set(b['no ca starts']),'onlyB':set(o)-A,'fine':cov-F,'unc':allc-cov-F-C-L,'C':C,'L':L}[what]
key=lambda c:([int(x) if x.isdigit() else 0 for x in re.split(r'\D+',c[0])],c[1]); S=sorted(S,key=key); print(what,len(S),'blocks',len({c[0] for c in S}))
random.seed(7)
for c in (S if len(S)<=k else sorted(random.sample(S,k),key=key)): show(X,P,*c)
