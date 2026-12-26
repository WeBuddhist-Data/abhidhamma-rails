"""For every stretch of Thai: does its new Pali block fit better than the old one? BOOK=6|7 python judge.py [n]"""
import json,re,sys,math,collections; from lib import *; from sent import fp,ft,clean
P={i:t for i,t in blocks(PALI).items() if not t.startswith('#')}; pt={i:clean(re.sub(r' ?↩️','',strip(t))) for i,t in P.items()}; ids=list(P); ix={i:k for k,i in enumerate(ids)}
old=collections.OrderedDict((i,q) for i,q in blocks(TH).items() if not q.startswith('#')); L=th_links()
new=json.loads((OUT/'blocks.json').read_text(encoding='utf8'))
A=[]; 
for i,q in old.items(): A+=[(c,i) for c in re.sub(r'\s|↩️','',strip(q))]
B=[]; T=''
for b in new:
    for x in b['pieces']:
        T+=x[0]+'\n'; B+=[(c,b['id']) for c in re.sub(r'\s','',x[0])]
assert [a[0] for a in A]==[b[0] for b in B]
# back to text with spaces
chars=[k for k,c in enumerate(T) if not c.isspace()]; runs=[]
for k in range(len(A)):
    key=(A[k][1],B[k][1])
    if runs and runs[-1][0]==key: runs[-1][2]=chars[k]+1
    else: runs.append([key,chars[k],chars[k]+1])
from simil import Sim,T_
S=Sim(P,blocks(PSUB))
bad=[]; mv=0; tot=0
for (o,n),a,b in runs:
    t=T[a:b]; w=len(re.sub(r'\s','',t))
    ol=L[o]; 
    if n in ol: continue
    f=S.vec(T_(re.sub(r'\[[๐-๙]+\]','',t))); so=max(S(f,x) for x in ol if x in P); sn=S(f,n); mv+=1; tot+=w
    if w<1 or re.fullmatch(r'[\s*]*[^\[\]"๐-๙]{4,150}(ทุกะ|ติกะ|วาร|นัย)[\s*]*',t): continue
    bad.append((round(sn-so,2),w,o,ol if len(ol)<4 else [ol[0],'..',ol[-1]],n,round(so,2),round(sn,2),t.replace('\n',' / ')[:110]))
print('stretches moved',mv,'letters',tot,'| new block fits better',sum(b[0]>.02 for b in bad),'about the same',sum(-.02<=b[0]<=.02 for b in bad),'old fits better',sum(b[0]<-.02 for b in bad),'letters',sum(b[1] for b in bad if b[0]<-.02))
json.dump(sorted(bad,key=lambda b:b[0]*b[1]),open(OUT/'judge.json','w',encoding='utf8'),ensure_ascii=False,indent=0)
print("clearly (>.1) worse",sum(b[0]<-.1 for b in bad),sum(b[1] for b in bad if b[0]<-.1))
for b in sorted(bad,key=lambda b:b[0]*b[1])[:int(sys.argv[1])]: print(b)
