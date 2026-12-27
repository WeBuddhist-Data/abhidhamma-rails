"""Move the Burmese cuts to the place of the Pāli cut. Only ' ↩️' marks move. Writes trial/pi-N.md and trial/pi-N.json, never the text itself.
Cuts at a fixed phrase or a sentence end: the same phrase or sentence end. Cuts inside a sentence: word alignment (IBM model 1 trained on the book) and the kind of break.
usage: move.py 5|6"""
import json,math; import numpy as np; from check import *
MK=' ↩️'; CL=25; MASS={}; FN=re.compile(r'\[\^\w+\]')
class R:
    "one block: raw = text without marks, s = the same without footnote marks, up[k] = place of s[k] in raw; a cut place is the space or line end after the word"
    def __init__(b,raw):
        q=raw.split(MK); b.raw=''.join(q); fn=set(); [fn.update(range(*m.span())) for m in FN.finditer(b.raw)]
        b.up=[k for k in range(len(b.raw)) if k not in fn]; b.s=''.join(b.raw[k] for k in b.up); dn={k:n for n,k in enumerate(b.up)}; b.cut=[]; o=0
        for x in q[:-1]: o+=len(x); b.cut.append(dn[o])
        b.c=[0]
        for ch in b.s: b.c.append(b.c[-1]+(ch not in SK))
        b.ws=[m.start() for m in re.finditer(r'\s+(?=\S)',b.s) if m.start()]; b.at={}
        for w in b.ws: b.at.setdefault(b.c[w],w)
        b.toks=[(m.start(),m.end()) for m in re.finditer(r'\S+',b.s)]
def blocks(t):
    for z,p in enumerate(t.split('\n\n')):
        m=ID.search(p)
        if m and '↩️' in p and p[0]!='#': yield z,m[1],p[:m.start()],p[m.start():]
KEY={}
def key(w): # the word without quotes, footnote marks and case endings
    if w in KEY: return KEY[w]
    k=re.sub(r'\[\^\w+\]|[^\wက-႟]|[၊။]','',w.lower())
    if re.search('[က-႟]',k):
        while True:
            q=re.sub(r'(?:သည်|ကို|၏|၌|မှ|နှင့်|ဖြင့်|လည်း|ကား|တို့|ဟု|ဟူ၍|လည်းကောင်း|ဖြစ်စေ)$','',k)
            if q==k or len(q)<3: break
            k=q
    else:
        q=re.sub(r'(?:ssa|smiṃ|ena|āya|ānaṃ|ehi|esu|nti|[aiu]ṃ|[aāiīuūeo])$','',k); k=q if len(q)>3 else k
    KEY[w]=k; return k
def words(s,a,z): return [(m.start()+a,m.end()+a,key(m[0])) for m in re.finditer(r'[^\s…]+',s[a:z]) if key(m[0]) and m[0]!='pe']
def train(pairs,it=6):
    T=collections.defaultdict(lambda:1.0)
    for _ in range(it):
        C=collections.defaultdict(float); N=collections.defaultdict(float)
        for (P,Y),h in pairs.items():
            for y in Y:
                w=[T[p,y] for p in P]; t=sum(w)
                for p,v in zip(P,w): C[p,y]+=h*v/t; N[p]+=h*v/t
        T=collections.defaultdict(lambda:1e-6,{(p,y):v/N[p] for (p,y),v in C.items() if v/N[p]>1e-5})
    return T
def brk(s,e): # how good a break after s[:e] is, 0 best
    w=FN.sub('',s[:e]).rstrip(' "”’\''); l=w[-1:]; t=s[e:].lstrip(); g=w.split()[-1] if w.split() else ''
    if t[:1] in '–၊။…)' or re.search(r'\((?:က|ခ)\)$|^\(',g) and re.search(r'\((?:က|ခ)\)$',g): return 400
    if l in '။?!': return 0
    if l in '၊–…:;.,)': return 3
    if g in('တစ်ဖန်','အကယ်၍','အမှန်ပင်','ဤသို့','ထို့ကြောင့်','သို့သော်','သို့ဖြစ်လျှင်','အကြင်','ထို','ဤ','သို့မဟုတ်','ထိုအရာ၌','အလွန်','ပြန်လည်','မ'): return 90
    if re.match(r'(?:ဖြစ်|မဟုတ်|မဖြစ်|ရှိ|မရှိ|ပြု|မပြု)',t): return 90 # noun and its verb
    if re.search(r'(?:လျှင်|၍|ပြီး|အား|ဘဲ|စဉ်|အခါ|ကြောင့်|အတွက်)$',g): return 14
    if re.search(r'(?:၌|မှ|သည်|လည်း|နှင့်|ဖြင့်|သို့|ကား|ဖြစ်စေ|လည်းကောင်း|ဟု|ဟူ၍)$',g): return 22
    if re.search(r'(?:ကို|တွင်|ပင်)$',g): return 34
    if re.search(r'(?:၏|သော|သည့်|မည့်|ဆဲ|ရှိ)$',g): return 100
    return 75
def anchors(b,p,x):
    A={}; bad=[]
    def put(u,v,why):
        for a,z in zip(u,v):
            if A.setdefault(a,(z,why))[0]!=z: bad.append((a,A[a],z,why))
    def byline(u,v,end):
        la=[p.c[o] for o,_ in lines(p.s)]+[10**9]; lx=[x.c[o] for o,_ in lines(x.s)]+[10**9]
        if len(la)!=len(lx): return
        e=lambda w,l,k:[z for z in w if (l[k]<z<=l[k+1] if end else l[k]<=z<l[k+1])]
        for k in range(len(la)-1):
            a,z=e(u,la,k),e(v,lx,k)
            if len(a)==len(z): yield a,z
    la,lx=list(lines(p.s)),list(lines(x.s)); sent=[]
    if len(la)==len(lx):
        for (oa,a),(ox,y) in zip(la,lx):
            U=[oa+m.end() for m in PS.finditer(a)]
            V=[ox+m.end() for m in BS.finditer(y)]
            sent.append((oa,oa+len(a),ox,ox+len(y),U,V))
            put([p.c[oa]],[x.c[ox]],'line')
            if len(U)==len(V): put([p.c[u] for u in U],[x.c[v] for v in V],'sentence')
    for n,sd,pp,bp in A_[b]:
        u=[off(m,sd,p,pp) for m in re.finditer(pp,p.s)]; v=[off(m,sd,x,bp) for m in re.finditer(bp,x.s)]
        for a,z in ([(u,v)] if len(u)==len(v) else byline(u,v,sd=='e')): put(a,z,n)
    u=[p.c[m.end()] for m in PE.finditer(p.s)]; v=[x.c[m.end()] for m in ME.finditer(x.s)]
    for a,z in ([(u,v)] if len(u)==len(v) else byline(u,v,True)): put(a,z,'pe')
    return A,bad,sent
from check import A as A_
def spans(p,x,sent): # pairs of text spans that hold the same sentence (or the same line, or the block)
    if not sent: return [(0,len(p.s),0,len(x.s))]
    r=[]
    for oa,ea,ox,ex,U,V in sent:
        if len(U)!=len(V): r.append((oa,ea,ox,ex)); continue
        a,z=[oa]+U+[ea],[ox]+V+[ex]; r+=[(a[k],a[k+1],z[k],z[k+1]) for k in range(len(a)-1) if a[k+1]>a[k] or z[k+1]>z[k]]
    return r
CACHE={}
def order(T,P,Y): # S[i,k]: how well the sentence matches phrase by phrase, in order, if the first i Pāli words are the first k Burmese words; 0 best
    h=(tuple(q[2] for q in P),tuple(q[2] for q in Y))
    if h in CACHE: return CACHE[h]
    n,m=len(P),len(Y); M=np.array([[T.get((q,y),0) for y in h[1]] for q in h[0]]); lp=np.array([len(q) for q in h[0]],float); ly=np.array([len(q) for q in h[1]],float); ratio=ly.sum()/lp.sum()
    def run(M,lp,ly):
        F=np.full((n+1,m+1),-1e9); F[0,0]=0; cy=np.concatenate([[0],np.cumsum(ly)]); G={}
        for i in range(1,n+1):
            for w in range(1,min(i,6)+1):
                g=np.concatenate([[0],np.cumsum(np.log(M[i-w:i].sum(0)/w**.5+3e-4))]); want=ratio*lp[i-w:i].sum(); src=F[i-w]
                for v in range(0,min(m,16)+1):
                    d=np.abs(cy[v:]-cy[:m+1-v]-want)*.12+(6 if v==0 else 0)+.4*w
                    np.maximum(F[i,v:],src[:m+1-v]+g[v:]-g[:m+1-v]-d,out=F[i,v:])
        return F
    S=run(M,lp,ly)+run(M[::-1,::-1],lp[::-1],ly[::-1])[::-1,::-1]; CACHE[h]=S-S[1:-1].max() if n>1 else S-S.max(); return CACHE[h]
def solve(b,T,p,x):
    A,bad,sent=anchors(b,p,x); sp=spans(p,x,sent); C=[]; how=[]
    for j,pc in enumerate(p.cut):
        k=p.c[pc]
        if k in A and A[k][0] in x.at and x.at[A[k][0]]: C.append([(0.0,x.at[A[k][0]])]); how.append(A[k][1]); continue
        a,z,o,e=next(((a,z,o,e) for a,z,o,e in sp if a<pc<z),None) or next((q for q in sp if q[0]<=pc<=q[1]),sp[-1])
        P,Y=words(p.s,a,z),words(x.s,o,e); i=sum(q[0]<pc for q in P); S=order(T,P,Y)[i] if P and Y else [0]; S=S-max(S)
        def cost(w):
            k=sum(q[0]<w for q in Y); m=min(-3*S[k],150.0); edge=x.c[w]<=x.c[o] or x.c[w]>=x.c[e]; MASS[id(x),j,w]=m
            return m+brk(x.s,w)+(12 if edge else 0)
        cand=[w for w in x.ws if x.c[o]<=x.c[w]<=x.c[e]]; q=[(cost(w)-(8 if w==x.cut[j] else 0),w) for w in cand]
        if x.cut[j] not in cand: q.append((cost(x.cut[j])+300,x.cut[j]))
        C.append(q); how.append('inside')
    # best strictly rising row of places
    best=[{}]; first=True
    for j,q in enumerate(C):
        cur={}; prev=sorted(best[-1].items()) if j else [(0,(0.0,None))]
        for co,w in q:
            opt=min(((v[0]+(40 if 0<x.c[w]-x.c[pw]<6 else 0),pw) for pw,v in prev if x.c[pw]<x.c[w]),default=None)
            if opt and (w not in cur or opt[0]+co<cur[w][0]): cur[w]=(opt[0]+co,opt[1])
        if not cur: return None,how,bad
        best.append(cur)
    w=min(best[-1],key=lambda w:best[-1][w][0]); n=[w]
    for j in range(len(C)-1,0,-1): w=best[j+1][w][1]; n.append(w)
    return n[::-1],how,bad
if __name__=='__main__':
    b=sys.argv[1]; root=open(f'1-SOURCES/Text/pi-{b}.md',encoding='utf-8',newline='').read().replace('\r\n','\n'); file=open(T%b,encoding='utf-8',newline='').read(); src=file.replace('\r\n','\n'); crlf='\r' in file; assert '\r' not in src and (not crlf or src.replace('\n','\r\n')==file)
    # train on every line pair of the whole book
    D=lambda t:{ID.search(q)[1]:re.sub(r'!\[\[.*?\]\]\n','',ID.sub('',q)).replace(MK,'') for q in t.split('\n\n') if ID.search(q) and q[0]!='#'}
    dp,dx=D(root),D(src); pairs=collections.Counter()
    for i in dp:
        p,x=R(dp[i]),R(dx[i])
        for a,z,o,e in spans(p,x,anchors(b,p,x)[2]):
            P,Y=[w[2] for w in words(p.s,a,z)],[w[2] for w in words(x.s,o,e)]
            if P and Y and len(P)<400: pairs[tuple(P),tuple(Y)]+=1
    print('sentence pairs',len(pairs)); lex=train(pairs)
    pre=re.compile(r'(?:!\[\[.*?\]\]\n)*'); RP={i:R(pre.sub('',t,1)) for _,i,t,_ in blocks(root)}; Q=src.split('\n\n'); log=[]; fail=[]; conf=0; mv=0; ch=0; kind=collections.Counter(); rest=[]; keep=[]
    for z,i,t,tail in blocks(src):
        x=R(t); keep.append(x); p=RP[i]; assert len(x.cut)==len(p.cut),i
        n,how,bad=solve(b,lex,p,x); conf+=len(bad)
        if bad: log.append((i,'conflict',str(bad)[:200]))
        if n is None: fail.append(i); continue
        if n==x.cut: continue
        o=0; out=''
        for w in n: out+=x.raw[o:x.up[w]]+MK; o=x.up[w]
        new=out+x.raw[o:]; assert new.replace(MK,'')==x.raw and new.count(MK)==len(x.cut); Q[z]=new+tail; ch+=1
        for j,(u,v,h) in enumerate(zip(x.cut,n,how)):
            if u!=v: mv+=1; kind[h]+=1; log.append((i,j,h))
        for j,(v,h) in enumerate(zip(n,how)):
            if h=='inside': rest.append((round(MASS.get((id(x),j,v),999)),i,j,v!=x.cut[j],round(MASS.get((id(x),j,x.cut[j]),999))))
    new='\n\n'.join(Q); assert new.replace(MK,'')==src.replace(MK,'') and new.count(MK)==src.count(MK)
    d='0-INBOX/temp/pipeline/phrase-check/burmese/trial/'; open(d+f'pi-{b}.md','w',encoding='utf-8',newline='\r\n' if crlf else '\n').write(new); json.dump(log,open(d+f'pi-{b}.json','w',encoding='utf-8'),ensure_ascii=False)
    print('blocks changed',ch,'cuts moved',mv,'failed',fail,'anchor conflicts',conf); print(kind.most_common()); json.dump(sorted(rest,reverse=True),open(d+f'rest-{b}.json','w')); print('inside cuts',len(rest),'letters on the wrong side: over 60',sum(r[0]>60 for r in rest),'over 40',sum(r[0]>40 for r in rest),'over 25',sum(r[0]>25 for r in rest),'| before',sum(r[4]>60 for r in rest),sum(r[4]>40 for r in rest),sum(r[4]>25 for r in rest))
