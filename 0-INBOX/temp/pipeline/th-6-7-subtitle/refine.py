"""refine(T, O, P, PS): whole Thai sentences to the Pali block they fit best, in order -> [('H',id,title)] / ['p', pali piece, text, old block]"""
import math,re,collections
from sent import fp,ft,clean
from lib import BOOK,strip,th_links
b_=lambda i:re.sub(r'(?<=\d)[a-z]+$','',i)
FORCE=[('7-U1','๒','7-U1'),('7-U1','๑','7-U1')] if BOOK=='7' else []  # the list of the 24 conditions
CUT=re.compile(r'\n+|(?<=[?])\s+|(?<=หรือ)\s+(?!ว่า|\?|ฯล)(?=[ก-ฮเแโใไ\[])|(?<=\S)\s+(?=\[[๐-๙]+\])|(?<=\S)\s+(?=หรือว่า)' if BOOK=='6' else r'\n+|(?<=[?.])\s+|(?<=\S)\s+(?=\[[๐-๙]+\])')
from simil import Sim,T_,P_ as T0
def refine(T,O,P,PS,PT):
    ids=[i for i in P if not P[i].startswith('#')]; pos={k:i for i,k in enumerate(ids)}; S=Sim(P,PT)
    L=th_links(); T=dict(T); O={k:list(v) for k,v in O.items()}; pl=None; joined=0; tx=lambda q:re.sub(r' ?↩️','',strip(q)).strip('\n')
    for i in list(T):   # the old block breaks cut some words in two: such blocks are one text again
        if T[i].startswith('#'): pl=None; continue
        t=tx(T[i]); x=tx(T[pl]) if pl else ''
        m=re.match(r'[\u0e30-\u0e3a\u0e45-\u0e4e]|ปัจจัย|ฯ(?!ล)|ชาตปัจจัย|วนปัจจัย|ยายตนะ|ยตนะ|กับ ',t)
        if pl and m and not re.search(r'([๐-๙.?]|จบ|หรือ|ฯลฯ)\W*$',x):
            T[pl]=x+(' ' if m[0]=='กับ ' else '')+t+' ^'+pl; O[pl]+=O[i]; L[pl]=L[pl]+L[i]; del T[i]; joined+=1
        else: pl=i
    print('blocks joined over a split word or phrase',joined); U=[]; rows=[]; new=set()
    for i,q in T.items():
        if q.startswith('#'): rows.append(('H',i,strip(q))); new.add(len(U)); continue
        t=re.sub(r' ?↩️','',strip(q)).strip('\n'); k=0; pr=[]; n=len(O[i])
        for z,p in enumerate(O[i]):
            need=len(re.sub(r'\s','',p['text'])); a=k; c=0
            while c<need: c+=not t[k].isspace(); k+=1
            while k<len(t) and t[k].isspace(): k+=1
            if z==n-1: k=len(t)
            pr.append((a,k,p['pali'][0]))
        cs=[0]
        for m in CUT.finditer(t):
            e=m.end(); seg=t[cs[-1]:e]
            if t[:e].count('**')%2==0 and re.search(r'[ก-ฮ]',re.sub(r'\[[๐-๙]+\]|\*\*','',seg)) and t[e:].strip(): cs.append(e)
        cs.append(len(t)); us=[]
        for a,b in zip(cs,cs[1:]):
            w=collections.Counter()
            for x,y,p in pr:
                o=min(b,y)-max(a,x)
                if o>0: w[b_(p)]+=len(re.sub(r'\s','',t[max(a,x):min(b,y)]))
            cur=pos[w.most_common(1)[0][0]]; u=[i,a,b,cur,[pos[x] for x in L[i] if x in pos],t[a:b],a==0 or t[a-1]=='\n']; us.append(len(U)); U.append(u)
        rows.append(('B',i,t,pr,us))
    # Viterbi over (unit, block)
    import os; LATE=pos.get('7-55-1',10**9); print('late from',LATE); SK=float(os.environ.get('SK','10')); pr_=float(os.environ.get('PRI','.06')); pk=float(os.environ.get('PRK','2'))
    HD=collections.defaultdict(list); l=[]
    for i in P:
        if P[i].startswith('#'): l.append(S.vec(T0(strip(P[i]).lstrip('#* ').strip('*'))))
        else: HD[pos[i]]=l; l=[]
    tit=[not re.search(r'เหมือน|จบ',u[5]) and bool(re.fullmatch(r'\s*\**\s*[^\[\]"๐-๙]{4,110}(ทุกะ|ติกะ|วาร|นัย|ทุกาทิ|ติกาทิ)\s*\**\s*',u[5])) for u in U]
    def start(n):  # what it costs to begin a new block at this sentence
        s=U[n][5].lstrip('* '); 
        if n and tit[n-1]: return 60
        if tit[n] and n+1 in new: return 14  # a title before a heading ends the text before it
        if re.search(r'จบ[\s*.]*$',s) and len(s)<120: return 14
        if re.match(r'[๐-๙\s]*\[[๐-๙]+\]',s) or tit[n]: return 0
        if BOOK=='7' and re.match(r'["”“]|ฯลฯ',s): return 12
        if BOOK=='7' and re.match(r'ในปัจจัย|ใน\S*ปัจจัย',s): return 6
        if BOOK=='6' and re.match(r'หรือว่า|ถูกแล้ว|ไม่มี|หามิได้',s): return 9
        if BOOK=='6' and not U[n][6]: return 9
        return 2.5
    from sent import CU
    first={x:re.sub(r'^[\W\d]+','',re.sub(r' ?↩️','',strip(P[i])))[:75] for i,x in pos.items()}
    pc={x:bool(CU.search(t) or re.search(r'paccay\S+ (na)?\w+(yā|e) \w+',t)) and not re.search(r'dhamm|khandh',t) for x,t in first.items()}
    tc=[bool(re.match(r'[\s*]*(\[[๐-๙]+\])?\s*ใน\s*\S*ปัจจัย',u[5])) for u in U]
    def kind(n,x):
        if BOOK=='6' or tit[n]: return 0
        return 10 if tc[n] and not pc[x] else 5 if not tc[n] and pc[x] else 0
    HAND={}; on=None   # paragraphs set by hand: from [n], with the titles right before it, up to the next [m]
    def spec(pre,tab): return {(pre,str(n).translate(str.maketrans('0123456789','๐๑๒๓๔๕๖๗๘๙'))):v for v,ns in tab.items() for n in ns}
    H=dict()
    if BOOK=='6': H.update(spec('6-3-',{'6-3-7':[285],'6-3-9':[287]})); H.update(spec('6-10-',{'6-10-1':[379],'6-10-2':[380]}))
    else:
        H.update(spec('7-71-',{'7-71-37':[282,283],'7-71-38':[284,285],'7-71-39':[286,287],'7-71-40':[288],'7-71-41':[289],'7-71-42':[290,291],'7-71-43':[292,293],'7-71-44':[294],
          '7-71-106':[490],'7-71-107':[491,492],'7-71-108':[493,494],'7-71-109':[495,496],'7-71-110':[497],'7-71-111':[498,499],'7-71-112':[500,501],'7-71-113':[502,503],'7-71-114':[504,505],'7-71-115':[506,507],'7-71-116':[508],'7-71-117':[509,510],'7-71-118':[511,512],'7-71-119':[513,514],'7-71-120':[515,516],'7-71-121':[517]}))
        H.update(spec('7-59-',{'7-59-24':[227],'7-59-25':[228],'7-59-26':[229],'7-59-27':[230],'7-59-28':[231]})); H.update(spec('7-65-',{'7-65-93':[329]})); H.update(spec('7-7-',{'7-7-56':[113]}))
    used=set()
    for n,u in enumerate(U):
        m=re.search(r'\[([๐-๙]+)\]',u[5])
        if n in new or u[5].startswith('แม้นิสสยวาร'): on=None
        if m:
            k=next((k for k in H if u[0].startswith(k[0]) and k[1]==m[1] and k not in used),None); on=H.get(k)
            if k: used.add(k)
            q=n-1
            while on and q>=0 and (tit[q] or re.fullmatch(r'\s*จิตตสังสัฏฐสมุฏฐา?\s*',U[q][5])) and q+1 not in new: HAND[q]=pos[on]; q-=1
        if on: HAND[n]=pos[on]
    print('hand-set paragraphs',len(used),'not found',[k for k in H if k not in used])
    for n in HAND:   # a title before the next paragraph that is not set by hand goes with that paragraph
        if tit[n] and n+1 in range(len(U)) and n+1 not in HAND: HAND[n]=None
    HAND={n:x for n,x in HAND.items() if x is not None}
    prev={}; back=[]; had={u[3] for u in U}
    for n,(i,a,b,cur,old,s,_) in enumerate(U):
        f=S.vec(T_(re.sub(r'\*\*|\[[๐-๙]+\]','',s))); w=min(len(re.sub(r'\s','',s)),200)
        C={x for x in range(cur-2,cur+3)}|{y for o in old if abs(o-cur)<=12 for y in range(o-1,o+2)}|(set(range(cur-7,cur+8)) if cur>=LATE else set())
        near=[U[m][3] for m in (n-1,n+1) if 0<=m<len(U)]; C|={x for x in near if abs(x-cur)<=12}
        for z in FORCE:
            if i==z[0] and s.startswith(z[1]) and s[1]!='[': C={pos[z[2]]}
        if n in HAND: C={HAND[n]}
        C=sorted(x for x in C if 0<=x<len(ids)); sc={x:(w*S(f,ids[x]) if not tit[n] else 0)+(min(w,60)*max((sum(q*h.get(g,0) for g,q in f.items()) for h in HD[x]),default=0) if tit[n] and n+1 not in new else 0)+((pr_*w+pk if cur<LATE else .02*w+.5) if x==cur else 0)+(.02*w if x in old else 0)-1.2*min(abs(x-cur),4)*(x!=cur) for x in C}
        now={}; bk={}; ns=start(n)
        if not prev: now={x:v for x,v in sc.items()}; bk={x:None for x in sc}
        else:
            for x,v in sc.items():
                best=None
                for y,pv in prev.items():
                    if y<x or y==x and n not in new:
                        z=pv-sum(SK if k in had else .3 for k in range(max(y+1,x-8),x))-(ns+kind(n,x) if y<x and n not in new else 0)
                        if best is None or z>best[0]: best=(z,y)
                if best: now[x]=best[0]+v; bk[x]=best[1]
        assert now,(n,U[n][:4]); m=max(now.values()); prev={x:v for x,v in now.items() if v>m-400}; back.append(bk)
    x=max(prev,key=prev.get); res=[0]*len(U)
    for n in range(len(U)-1,-1,-1): res[n]=x; x=back[n][x]
    sub=collections.defaultdict(list)
    for p in PS: sub[b_(p)].append(p)
    ch=sum(res[n]!=U[n][3] for n in range(len(U))); globals().__setitem__('SC',None); print('sentences',len(U),'placed in another block than the matcher had',ch)
    seq=[]
    for r in rows:
        if r[0]=='H': seq.append(['H',r[1],r[2]]); continue
        _,i,t,pr,us=r
        for x,y,p in pr:
            for n in us:
                a,b=max(x,U[n][1]),min(y,U[n][2])
                if a>=b: continue
                blk=ids[res[n]]; keep=p if b_(p)==blk else None
                if seq and seq[-1][0]=='p' and seq[-1][3]==i and seq[-1][4]==blk and seq[-1][5]==(x,y): seq[-1][2]+=t[a:b]
                else: seq.append(['p',keep,t[a:b],i,blk,(x,y)])
        if seq[-1][0]=='p' and not seq[-1][2].endswith('\n'): seq[-1][2]+='\n'
    # pieces without a Pali piece: spread over the free Pali pieces of their block, by length
    n=0; wid=lambda s:len(re.sub(r'\s','',s))
    while n<len(seq):
        if seq[n][0]=='H' or seq[n][1]: n+=1; continue
        m=n
        while m<len(seq) and (seq[m][0]=='H' or not seq[m][1] and seq[m][4]==seq[n][4]): m+=1
        run=[k for k in range(n,m) if seq[k][0]=='p']; blk=seq[n][4]; S=sub[blk]
        lo=next((seq[k][1] for k in range(n-1,-1,-1) if seq[k][0]=='p'),None); hi=next((seq[k][1] for k in range(m,len(seq)) if seq[k][0]=='p'),None)
        a=S.index(lo) if lo in S else 0; b=S.index(hi) if hi in S else len(S)-1; free=S[a+(lo in S and a<b):b+1-(hi in S and b>a)] or [S[a]]
        tot=sum(wid(seq[k][2]) for k in run) or 1; c=0
        for k in run: h=wid(seq[k][2]); seq[k][1]=free[min(len(free)-1,int((c+h/2)/tot*len(free)))]; c+=h
        n=m
    # tiny pieces join their neighbour of the same block
    out=[]
    for s in seq:
        s=s[:5]
        if s[0]=='p' and out and out[-1][0]=='p' and out[-1][4]==s[4] and out[-1][3]==s[3] and (out[-1][1]==s[1] or min(wid(s[2]),wid(out[-1][2]))<6 or re.fullmatch(r'\s*(\[[๐-๙]+\]\s*)',out[-1][2])) and wid(out[-1][2])+wid(s[2])<190 and (min(wid(s[2]),wid(out[-1][2]))<14) and not re.match(r'(ถูกแล้ว|ไม่มี)',s[2]) and not re.match(r'(ถูกแล้ว|ไม่มี)\s*$',out[-1][2]): out[-1][2]+=s[2]
        else: out.append(s)
    return [s if s[0]=='H' else s[:4] for s in out]
