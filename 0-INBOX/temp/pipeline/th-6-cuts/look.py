import sys; sys.path.insert(0,'0-INBOX/temp/pipeline/th-6-cuts'); a=sys.argv[1:]
from recheck import *
from recheck import _rd
from quest import pq,tq,linetype,wrongterm
if a[0]=='left':
    for r in R:
        if r[3][0] and r[3][2]: print(r[3][1],show(r[0],r[1],70))
    print('=== counting')
    for k,e in dr.items():
        if k not in off: print(e[2:],show(e[0],e[1],90))
elif a[0]=='long':
    P={x[0]:x for x in final.S}
    old={}
    O=_rd(TH+'-subtitle.md'); nz2=lambda p:re.sub(r'\s','',ID.sub('',p))
    o={nz2(p) for p in O.split('\n\n')}
    for p in F[TH+'-subtitle.md'].split('\n\n'):
        if not p.startswith(('#','!','---')) and len(nz2(p))>260 and nz2(p) not in o: print(ID.search(p)[1],len(nz2(p)),re.sub(r'\s+',' ',p)[:140],'...',re.sub(r'\s+',' ',p)[-90:])
elif a[0]=='b':
    for x in final.S:
        if x[0] in a[1:]:
            print('##',x[0],len(x[1]))
            for j,(p,t) in enumerate(zip(x[1],x[2])): print(j,'P',p[:150]+(' … '+p[-40:] if len(p)>190 else p[150:]),'\n   T',re.sub(r'\s+',' ',t)[:170]+(' … '+re.sub(r'\s+',' ',t)[-60:] if len(t)>230 else re.sub(r'\s+',' ',t)[170:]))
elif a[0]=='quest':
    n=u=0; bad=collections.defaultdict(list)
    for x in final.S:
        o=''.join(x[2]); e=[];k=0
        for y in x[2]: k+=len(y); e.append(k)
        qp,qt=pq(x[1]),tq(o)
        if not qp[0] or len(x[1])<2: continue
        n+=1
        if len(qp[0])!=len(qt[0]): continue
        u+=1
        for j,c in enumerate(e[:-1]):
            q=len(o[:c].rstrip()); d=(sum(z<=j for z in qp[0])-sum(z<q for z in qt[0]),sum(z<=j for z in qp[1])-sum(z<=c for z in qt[1]))
            if d!=(0,0): bad[x[0]].append((j,d))
    print('blocks with questions',n,'same number',u,'cuts off',sum(map(len,bad.values())),'in',len(bad)); fl=set(off)|set(dr); w={i:[y for y in v if (i,y[0]) not in fl] for i,v in bad.items()}; w={i:v for i,v in w.items() if v}; print('not known yet',sum(map(len,w.values())),'in',len(w)); 
    D={x[0]:x for x in final.S}; random.seed(2)
    L=[(i,j,d) for i,v in w.items() for j,d in v]; print(collections.Counter(d for _,_,d in L))
    for i,j,d in random.sample(L,min(len(L),int(a[1]))): print(d,show(D[i],j,80))
elif a[0]=='line':
    L=[(x,j,linetype(x[1],x[2],j)) for x in final.S for j in range(len(x[1])-1)]; L=[q for q in L if q[2]]; print('line type off',len(L),'in',len({q[0][0] for q in L}))
    for x,j,k in L[:int(a[1])]: print(k,show(x,j,80))
elif a[0]=='moves':
    L=[l.split('\t') for l in (W/'moves.tsv').read_text(encoding='utf8').split('\n')]; L=[l for l in L if l[3]=='moved' and (len(a)<4 or l[2]==a[3])]; random.seed(int(a[1])); D={x[0]:x for x in final.S}
    for l in random.sample(L,int(a[2])): print(l[2],l[4],show(D[l[0]],int(l[1]),85))
elif a[0]=='opp':
    n=[]
    for x in final.S:
        for j in range(len(x[2])-1):
            t=nz(x[2][j])[-260:]; k=t.rfind('แต่')
            if k>=0 and not re.search('ไม่',t[k:]) and re.match(r'(?:(?!แต่).){0,95}?หาไม่',nz(x[2][j+1])): n.append((x,j))
    print('piece says the opposite',len(n))
    for x,j in n[:int(a[1])]: print(show(x,j,100))
elif a[0]=='term':
    c=collections.Counter(); S=final.S
    if len(a)>1: 
        F.clear(); A,Bs,_,_=load('6'); S=A+Bs
    for x in S:
        n=sum(wrongterm(p,t) for p,t in zip(x[1],x[2])); 
        if n: c[x[0]]=n
    print('pieces with other terms',sum(c.values()),'in',len(c),c.most_common(70))
