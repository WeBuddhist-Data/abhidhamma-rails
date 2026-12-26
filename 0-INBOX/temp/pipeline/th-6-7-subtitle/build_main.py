"""BOOK=6|7 python build_main.py -> parts-N/main.md (Thai main text with the block breaks at the Pali blocks) and parts-N/blocks.json"""
import json,re,sys,collections; from lib import *; from sent import skp,skt,gr
b_=lambda i:re.sub(r'(?<=\d)[a-z]+$','',i); D=json.loads((OUT/'output.json').read_text(encoding='utf8'))['blocks']; al=json.loads((OUT/'sent.json').read_text(encoding='utf8'))
P=blocks(PALI); ids=list(P); pos={k:i for i,k in enumerate(ids)}; T=blocks(TH); S=[i for i,t in blocks(PSUB).items() if not t.startswith('#')]; first={}
for i in S: first.setdefault(b_(i),i)
last={b_(i):i for i in S}
wid=lambda s:len(re.sub(r'[\u0e31\u0e34-\u0e3a\u0e47-\u0e4e]','',s))
GO=re.compile(r'(กับ|แต่|และ|หรือว่า|ซึ่ง|คือ|ที่|ใน|เพราะ|โดย|เป็น|แก่|ก็|จัก|ย่อม)')
def halves(t):
    """a piece that is too long for the screen: cut at line breaks, else at a space near the middle"""
    if wid(t)<=(150 if '\n' in t.strip() and BOOK not in '245' else 200): return [t]
    ok=lambda k:t[:k].count('**')%2==0 and wid(t[:k])>12 and wid(t[k:])>12
    c=[m.end() for m in re.finditer(r'\n+',t) if ok(m.end())]
    if not c and wid(t)>200: c=[m.end() for m in re.finditer(r'\s+',t) if GO.match(t,m.end()) and ok(m.end()) and wid(t[:m.end()])>50 and wid(t[m.end():])>50]
    if not c: return [t]
    k=min(c,key=lambda k:abs(wid(t[:k])-wid(t[k:])));  return halves(t[:k])+halves(t[k:]) if wid(t[:k])>12 and wid(t[k:])>12 else [t]
seq=[]; O={b['id']:b['pieces'] for b in D}
if BOOK in '245': from refine5 import refine
else: from refine import refine
for s in refine(T,O,P,S,blocks(PSUB)):
    if s[0]=='H': seq.append(s)
    else: seq+=[['p',s[1],h,s[3]] for h in halves(s[2])]
if BOOK=='2':  # a block whose text and Pali stay as they are keeps its present cuts and links
    from samecut import grp
    nz=lambda t:re.sub(r'\s|↩️','',t); OS=grp((Path(__file__).parent/'before'/(Path(TH).stem+'-subtitle.md')).read_bytes().decode('utf8').replace('\r\n','\n')); G=collections.OrderedDict()
    for k,s in enumerate(seq):
        if s[0]=='p': G.setdefault(b_(s[1]),[]).append(k)
    KEPT=[]
    for p_,ks in G.items():
        if p_ not in OS or p_ not in T or nz(''.join(seq[k][2] for k in ks))!=nz(strip(T[p_])) or any(b_(y)!=p_ for _,l in OS[p_] for y in l): continue
        raw_=re.split(r'↩️',strip(T[p_]).strip('\n')); q=[]
        for n,x in enumerate(raw_):
            if n: lead=re.match(r'\s*',x)[0]; q[-1]=q[-1].rstrip()+(lead or ' '); x=x[len(lead):]
            q.append(x)
        if [nz(x) for x in q]!=[nz(x) for x,_ in OS[p_]]: continue
        q[-1]=q[-1].rstrip()+'\n'
        for k in ks: seq[k]=None
        seq[ks[0]]=[['p',l[0] if l else None,x,p_] for x,(_,l) in zip(q,OS[p_])]
        for n,z in enumerate(seq[ks[0]]):
            if z[1] is None: z[1]=seq[ks[0]][n-1][1] if n else p_
        KEPT.append(p_)
    seq=[y for s in seq if s for y in (s if isinstance(s[0],list) else [s])]; (OUT/'kept.json').write_text(json.dumps(KEPT)); print('blocks that keep their cuts',len(KEPT))
if BOOK=='2':  # a changed block that keeps most of its text: the present pieces stay there, new cuts only in what was added
    nl=lambda t:len(re.sub(r'\s','',t)); OP=[]; q0=0; cur=[]; PX=[i for i,t in blocks(PSUB).items() if not t.startswith('#')]; ox={i:k for k,i in enumerate(PX)}
    for p in re.split(r'\n\n+',(Path(__file__).parent/'before'/(Path(TH).stem+'-subtitle.md')).read_bytes().decode('utf8').replace('\r\n','\n').partition('\n---\n')[2].strip('\n')):
        if p.startswith('![['): cur=re.findall(r'#\^([\w-]+)\]\]',p); continue
        if p.startswith('#'): cur=[]; continue
        z=nl(re.sub(r' \^[\w-]+$','',p)); OP.append((q0,q0+z,cur)); q0+=z; cur=[]
    G=collections.OrderedDict(); q=0; at_={}
    for k,s in enumerate(seq):
        if s[0]=='p': G.setdefault(b_(s[1]),[]).append(k); at_[k]=q; q+=nl(s[2])
    assert q==q0,(q,q0); HALF={}; WORSE=[]; PTX=blocks(PSUB); lpx=lambda i:len(re.sub(r'\W','',re.sub(r'\[\^\w+\]','',strip(PTX[i])))); BYB=collections.defaultdict(list)
    for i in PX: BYB[b_(i)].append(i)
    def misfit(z,p_):  # share of the letters that stand beside another Pali piece than their place in the block suggests
        ids_=BYB[p_]; P=sum(map(lpx,ids_)) or 1; tl=collections.Counter()
        for x in z: tl[x[1]]+=nl(x[2])
        T_=sum(tl.values()) or 1; return sum(abs(tl[i]/T_-lpx(i)/P) for i in ids_)/2
    for p_,ks in G.items():
        if p_ in KEPT: continue
        lo,hi=at_[ks[0]],at_[ks[-1]]+nl(seq[ks[-1]][2]); O_=[o for o in OP if lo<=o[0] and o[1]<=hi and o[2] and all(b_(y)==p_ for y in o[2])]
        cov=sum(o[1]-o[0] for o in O_)/(hi-lo)
        if cov<.6: continue
        txt=''.join(seq[k][2] for k in ks); pt=set(); link=[]
        for o in O_: pt|={o[0],o[1]}; link.append((o[0],o[1],o[2][0]))
        inside=lambda a:any(o[0]<=a<o[1] for o in O_)
        for k in ks:
            if not inside(at_[k]): pt.add(at_[k])
        pt=sorted((pt|{lo})-{hi}); ofs=[]; c=0; it=0; idx=[]
        for z,ch in enumerate(txt):
            if not ch.isspace():
                while it<len(pt) and lo+c==pt[it]: idx.append(z); it+=1
                c+=1
        idx=[0]+idx[1:]+[len(txt)]; new=[]
        for a,b,g in zip(idx,idx[1:],pt):
            l=next((o[2][0] for o in O_ if o[0]<=g<o[1]),None) or next(seq[k][1] for k in reversed(ks) if at_[k]<=g); new.append(['p',l,txt[a:b],p_])
        r=[ox[x[1]] for x in new]
        if r!=sorted(r):   # the added part must not go back or ahead
            m=[ox[o[2][0]] for o in O_]
            for n,x in enumerate(new):
                if not inside(pt[n]): lf=[ox[y[1]] for j,y in enumerate(new[:n])]; rt=[ox[y[1]] for j,y in enumerate(new) if j>n and inside(pt[j])]; v=ox[x[1]]; v=max(v,max(lf,default=0)); v=min(v,min(rt,default=v)); x[1]=PX[v]
            r=[ox[x[1]] for x in new]
            if r!=sorted(r): continue
        while len(new)>1 and nl(new[0][2])<5: new[1][2]=new[0][2]+new[1][2]; new.pop(0)
        was=[seq[k] for k in ks]; cn,co=misfit(new,p_),misfit(was,p_)
        if cn>=co or max(len(x[2]) for x in new)>450: WORSE.append((p_,round(co,2),round(cn,2))); continue
        for k in ks: seq[k]=None
        seq[ks[0]]=new; HALF[p_]=round(cov,2)
    PROP=[]; G2=collections.OrderedDict()
    for k,x in enumerate(seq):
        if x is None: continue
        G2.setdefault(b_((x[0] if isinstance(x[0],list) else x)[1]),[]).append(k) if isinstance(x[0],list) or x[0]=='p' else None
    fl=lambda ks:[y for k in ks for y in (seq[k] if isinstance(seq[k][0],list) else [seq[k]])]
    med=sorted(nl(''.join(y[2] for y in fl(ks)))/max(1,sum(map(lpx,BYB[p_]))) for p_,ks in G2.items()); med=med[len(med)//2]
    for p_,ks in G2.items():
        if p_ in KEPT or len(BYB[p_])<3: continue
        z=fl(ks); txt=''.join(y[2] for y in z); Pn=sum(map(lpx,BYB[p_])); ra=nl(txt)/Pn/med; mf=misfit(z,p_); el=txt.count('ฯลฯ')-sum(PTX[i].count('…pe…') for i in BYB[p_])
        if mf<.21 or p_ in ('2-220','2-295') or not .72<ra<1.4 or el>0: continue
        cp=[]; c=0   # places where a cut may stand: (letters before, index)
        for m in re.finditer(r'\s+',txt):
            c=nl(txt[:m.start()]); nx=txt[m.end():m.end()+12]
            if not nx or txt[:m.start()].count('**')%2: continue
            cp.append((c,m.end(),0 if re.match(r'เป็น(?!ปัจจัย|ไฉน)|[๑-๙]+\.|\S+ขันธ์|\S*เป็นไฉน|คือ|นี้เรียก',nx) or '\n' in m[0] else 40 if re.match(r'เป็นปัจจัย|เป็นไฉน|[๑-๙]',nx) else 12))
        Tn=nl(txt); cu=0; at=[0]; use=[0]
        for i in BYB[p_][:-1]:
            cu+=lpx(i); g=cu/Pn*Tn; q=min((v for v in cp if v[1]>use[-1]),key=lambda v:abs(v[0]-g)+v[2],default=None)
            if q is None or abs(q[0]-g)>45: at=None; break
            use.append(q[1])
        if not at: continue
        use.append(len(txt)); new=[['p',i,txt[a_:b__],p_] for i,a_,b__ in zip(BYB[p_],use,use[1:])]
        if misfit(new,p_)>=mf: continue
        for k in ks: seq[k]=None
        seq[ks[0]]=new; PROP.append((p_,round(mf,2),round(misfit(new,p_),2)))
    for x in fl(G2['2-41']):
        o='abcdefghijkl'.index(x[1][-1]); t=re.sub(r'\s','',x[2]); x[1]='2-41'+('a' if o<4 else 'b' if o<6 else 'l')
    print('lists placed by position',len(PROP),PROP); (OUT/'prop.json').write_text(json.dumps(PROP))
    seq=[y for s in seq if s for y in (s if isinstance(s[0],list) else [s])]; print('changed blocks that keep most of their pieces',len(HALF),'| new cuts fit better',len(WORSE),WORSE[:6]); (OUT/'half.json').write_text(json.dumps(HALF))
if BOOK=='2':  # changed blocks: no scrap of a line as a piece of its own
    ns=lambda t:len(re.sub(r'\s|\[[๐-๙]+\]','',t)); KH=set(KEPT); k=0; mg=0
    while k<len(seq)-1:
        x,y=seq[k],seq[k+1]
        if x[0]=='p' and y[0]=='p' and b_(x[1])==b_(y[1]) and b_(x[1]) not in KH and not x[2].endswith('\n'):
            if ns(x[2])<16 and wid(x[2]+y[2])<=190 or ('\n' not in x[2] and ns(y[2])<10 and wid(x[2]+y[2])<=190):
                y[2]=x[2]+y[2]
                if ns(x[2])>=16: y[1]=x[1]
                del seq[k]; mg+=1; k=max(0,k-1); continue
        k+=1
    print('scraps joined',mg)
    for k in range(len(seq)-1,0,-1):  # the source closes a bold title inside a word
        x,y=seq[k-1],seq[k]
        if x[0]=='p' and y[0]=='p' and re.match(r'[\u0e30-\u0e3a\u0e45]',y[2]) and not re.search(r'\s',x[2].strip()): y[2]=x[2]+y[2]; y[1]=x[1]; del seq[k-1]
# a word that the source breaks over two lines stays in one piece
for x,y in zip(seq,seq[1:]):
    if x[0]!='p' or y[0]!='p' or b_(x[1])!=b_(y[1]): continue
    m=re.match(r'[\u0e47-\u0e4e]+\s+',y[2])
    if m: x[2]+=m[0]; y[2]=y[2][m.end():]
    elif re.match(r'[\u0e30-\u0e3a\u0e45]',y[2]):
        e=x[2].rstrip(); k=max(e.rfind(' '),e.rfind('\n'))+1; assert 0<k and len(e)-k<30,(x,y); y[2]=x[2][k:]+y[2]; x[2]=x[2][:k]
# headings: into the gap between two Pali blocks
log=[]; used=set()
for k,s in enumerate(seq):
    if s[0]!='H': continue
    A=next((x for x in range(k-1,-1,-1) if seq[x][0]=='p'),None); B=next((x for x in range(k+1,len(seq)) if seq[x][0]=='p'),None)
    if A is None or B is None: continue
    a,b=b_(seq[A][1]),b_(seq[B][1])
    if a==b:
        h=pos.get(s[1],-1); nx=next((x for x in range(B,len(seq)) if seq[x][0]=='p' and b_(seq[x][1])!=a),None); pv=next((x for x in range(A,-1,-1) if seq[x][0]=='p' and b_(seq[x][1])!=a),None)
        na=sum(len(seq[x][2]) for x in range((pv or -1)+1,A+1) if seq[x][0]=='p'); nb=sum(len(seq[x][2]) for x in range(B,nx or len(seq)) if seq[x][0]=='p')
        before=h<pos[a] if h>=0 and abs(h-pos[a])<40 else na<nb   # the heading opens block a: what stands before it goes to the block before
        if before and pv is not None:
            for x in range(pv+1,A+1):
                if seq[x][0]=='p': seq[x][1]=last[b_(seq[pv][1])]
        elif nx is not None:
            for x in range(B,nx):
                if seq[x][0]=='p': seq[x][1]=first[b_(seq[nx][1])]
        log.append(('IN ONE',s[1],s[2],a,'text before' if before else 'text after',na,nb))
ps=[pos[b_(x[1])] for x in seq if x[0]=='p']; assert ps==sorted(ps),'order'
# heading ids: titles and places matched in order, no id twice
PH=[h for h in ids if P[h].startswith('#')]; TI={h:gr(skp(re.sub(r'^[\s\d.\-–()*]+','',strip(P[h]).lstrip('#* ')))) for h in PH}; pi_={h:n for n,h in enumerate(PH)}
H=[]; a=None
nx=[None]*len(seq); z=None
for k in range(len(seq)-1,-1,-1):
    nx[k]=z
    if seq[k][0]=='p': z=b_(seq[k][1])
import bisect; hp=[pos[h] for h in PH]
for k,s in enumerate(seq):
    if s[0]=='p': a=b_(s[1]); continue
    lo=pos[a] if a else -1; hi=pos[nx[k]] if nx[k] else len(ids); l=bisect.bisect_right(hp,lo); r=bisect.bisect_left(hp,hi)
    g=gr(skt(s[2].lstrip('# ').strip('*'))); C={}
    for n in set(range(max(0,l-40),min(len(PH),r+40)))|({pi_[s[1]]} if s[1] in pi_ else set()):
        q=TI[PH[n]]; sm=2*sum((g&q).values())/max(1,sum(g.values())+sum(q.values())); d=max(0,l-n,n-r+1)
        C[n]=3*sm+(1.2 if d==0 else -.25*min(d,8))+(.35 if PH[n]==s[1] else 0)-(.002*(n-l) if d==0 else 0)
    H.append((s,C,a,nx[k]))
prev=[(-1,0,None)]; bk=[]
for s,C,_,_ in H:
    cur=[]; j=0; best=(-1e9,None); pv=sorted(prev)
    for n in sorted(C):
        while j<len(pv) and pv[j][0]<n:
            if pv[j][1]>best[0]: best=(pv[j][1],pv[j][0])
            j+=1
        if best[0]>-1e8: cur.append((n,best[0]+C[n],best[1]))
    assert cur,s; bk.append({n:b for n,_,b in cur}); prev=cur
n=max(prev,key=lambda x:x[1])[0]; rs=[]
for m in range(len(H)-1,-1,-1): rs.append(n); n=bk[m][n]
for (s,C,a,b),n in zip(H,rs[::-1]):
    s.append(PH[n])
    if s[1] in ('7-1-1-1-4-0','7-1-1-1-4-1-0'): s[3]=s[1]; continue  # the Thai puts these titles before the questions part
    if BOOK in '24' and s[1] in pi_: s[3]=s[1]; continue   # these heading ids are right already
    if PH[n]!=s[1]: log.append(('ID',s[1],strip(P[s[1]]) if s[1] in P else '-',s[2],a,b,'->',PH[n],strip(P[PH[n]]),round(C[n],1)))
    elif C[n]<1: log.append(('WEAK',s[1],strip(P[s[1]]),s[2],a,b,round(C[n],1)))
# Pali blocks that share a matched sentence with a neighbour but got no piece of their own: stacked
have={b_(x[1]) for x in seq if x[0]=='p'}; stack=collections.defaultdict(list); where={}
for x in al:
    if x['p'] and x['t']:
        g=list(dict.fromkeys(u[2] for u in x['p'])); h=[q for q in g if q in have]
        for q in g:
            if q not in have and h: where[q]=min(h,key=lambda y:abs(pos[y]-pos[q]))
for q,h in sorted(where.items(),key=lambda x:pos[x[0]]): stack[h].append(q)
no=[i for i in ids if not P[i].startswith('#') and i not in have and i not in where]
ll=None; stack2=collections.defaultdict(list)
for i in ids:
    if P[i].startswith('#'): continue
    if i in have: ll=i
    elif BOOK=='2' and i in ('2-39','2-63','2-U69'): stack2[next(q for q in ids[pos[i]:] if q in have)].append(i)  # the paragraph after it covers it
    elif i in no: stack2[ll or next(q for q in ids if q in have)].append(i)
out=[]; B=collections.OrderedDict()
for s in seq:
    if s[0]=='H': out.append(('H',s))
    else:
        p=b_(s[1])
        if out and out[-1][0]=='B' and out[-1][1]==p: out[-1][2].append(s)
        else: assert p not in B,p; B[p]=1; out.append(('B',p,[s]))
paras=[]; J=[]
for o in out:
    if o[0]=='H': paras.append(o[1][2]+' ^'+(o[1][3] or 'NOID')); continue
    _,p,ss=o; txt=''
    for n,s in enumerate(ss):
        t=s[2]; e=t.rstrip(); w=t[len(e):]; txt+=e+(' ↩️'+(w if w else ' ') if n<len(ss)-1 else '')
    txt=re.sub(r'\n{2,}','\n',txt).strip()
    li=sorted(stack[p]+stack2[p]+[p],key=pos.get); paras+=['\n'.join(f'![[{PALI}#^{x}]]' for x in li),txt+' ^'+p]; J.append({'id':p,'pieces':[[s[2].strip(),s[1]] for s in ss]})
raw=rd(TH); fm=raw.partition('\n---\n')[0]+'\n---\n\n'; new=fm+'\n\n'.join(paras)+'\n'
(OUT/'main.md').write_bytes(new.replace('\n','\r\n').encode()); (OUT/'blocks.json').write_text(json.dumps(J,ensure_ascii=False,indent=0),encoding='utf8')
z=lambda t:re.sub(r'\s','',re.sub(r'(?m)^!\[\[.*$|↩️| \^[\w-]+$','',t.partition('\n---\n')[2]))
print('words and headings the same',z(new)==z(raw),'| blocks',len(J),'pieces',sum(len(b['pieces']) for b in J),'cuts',new.count('↩️'),'| stacked',len(where),'| Pāli blocks not in the Thai',len(no),no[:30],'| over 200 wide',sum(wid(p[0])>200 for b in J for p in b['pieces']))
mid=sum(1 for o in out if o[0]=='B' and not re.search(r'\n\s*$',seq[max(0,next(i for i,x in enumerate(seq) if x is o[2][0])-1)][2] if 0 else '\n')); 
c=0; pr=None
for s in seq:
    if s[0]=='p' and pr and pr[0]=='p' and b_(pr[1])!=b_(s[1]) and not pr[2].endswith('\n'): c+=1; log.append(('INLINE',pr[1],pr[2][-60:],'|',s[1],s[2][:60]))
    pr=s
print('block breaks inside a line',c); 
for l in log: print(l)
