"""BOOK=5: moved pieces: does the wording fit the new Pali block better than the old? Independent of the sentence matcher (word shapes by block)."""
import json,re,collections; from lib import *; from sent import clean
from simil import Sim,T_
b_=lambda i:re.sub(r'(?<=\d)[a-z]+$','',i); P=blocks(PALI); PS=blocks(PSUB); S=Sim(P,PS); L=th_links()
al=[i for i in P if not P[i].startswith('#')]; pos={k:i for i,k in enumerate(al)}
J=json.loads((OUT/'blocks.json').read_text(encoding='utf8')); O=json.loads((OUT/'output.json').read_text(encoding='utf8'))['blocks']
n=lambda s:len(re.sub(r'\s','',s)); old=[]; 
for b in O: old+=[b['id']]*sum(n(p['text']) for p in b['pieces'])
k=0; R=[]
for b in J:
    for t,p in b['pieces']:
        w=n(t); was=collections.Counter(old[k:k+w]).most_common(1)[0][0]; k+=w; ln=L[was]
        if b['id'] in ln: continue
        v=S.vec(T_(re.sub(r'\*\*|\[[๐-๙]+\]','',t))); a=S(v,b['id']); o=max(S(v,x) for x in ln if x in pos); R.append((a-o,w,b['id'],was,p,t,round(a,2),round(o,2)))
if __name__=='__main__':
    print('moved pieces',len(R),'letters',sum(r[1] for r in R)); f=lambda q:(len(q),sum(r[1] for r in q))
    print('new fits better',f([r for r in R if r[0]>.03]),'the same',f([r for r in R if abs(r[0])<=.03]),'old fits better',f([r for r in R if r[0]<-.03]))
    bl=collections.defaultdict(list)
    for r in R: bl[(r[2],r[3])].append(r)
    q=sorted(((sum(r[0]*r[1] for r in v),k,v) for k,v in bl.items()),key=lambda x:x[0]); print('pairs of blocks',len(q),'where the old fits better as a whole',sum(x[0]<-3 for x in q))
    for s,k,v in q[:45]: print(round(s,1),'new',k[0],'old',k[1],'|',' ; '.join(f'{r[4]} {r[6]}/{r[7]} «{r[5][:60]}»'.replace('\n','/') for r in v[:3]))
