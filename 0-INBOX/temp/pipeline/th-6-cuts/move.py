"""move.py : Thai pi-6, put the subtitle cuts that stand off their Pali phrase at the right place. Reads the committed files (git HEAD), writes main.md, sub.md and moves.tsv in this folder only.
A cut only moves to a space or line end that the Thai already has. Words are never touched."""
import sys,subprocess,io,contextlib,json,pickle; PART=[int(x) for x in sys.argv[1:3]]; sys.argv=['x','6']; sys.path.insert(0,'0-INBOX/temp/pipeline/phrase-check/thai')
import thlib,check
from pathlib import Path
W=Path('0-INBOX/temp/pipeline/th-6-cuts'); TH='1-SOURCES/Translations/Thai/th-6-thai_tipitaka'
HEAD={f:subprocess.run(['git','show','c10651e7:'+f],capture_output=True).stdout.decode('utf8') for f in (TH+'.md',TH+'-subtitle.md')}
_rd=thlib.rd; check.rd=thlib.rd=lambda f:HEAD[f].replace('\r\n','\n') if f in HEAD else _rd(f)
import final
with contextlib.redirect_stdout(io.StringIO()): import drift
from check import *
sys.path.insert(0,str(W)); from quest import pq,tq,linetype,TM,tmask,wrongterm
MK=' ↩️'; SPB=[i for i in pali('1-SOURCES/Text/pi-6-subtitle.md')]; PX={i:k for k,i in enumerate(SPB)}; SP={i:p[0] for i,p in pali('1-SOURCES/Text/pi-6-subtitle.md').items()}
b_=lambda i:re.sub(r'(?<=\d)[a-z]+$','',i); BY=collections.defaultdict(list)
for i in SPB: BY[b_(i)].append(i)
ltr=lambda k:('' if k<26 else 'abcdefghijklmnopqrstuvwxyz'[k//26-1])+'abcdefghijklmnopqrstuvwxyz'[k%26]
nl=lambda s:len(re.sub(r'\s','',s))
raw={i:b for i,e,b in rawpieces(TH+'.md')}; copy=collections.defaultdict(list)
for i,e,b in rawpieces(TH+'-subtitle.md'): copy[b_(i) if b_(i) in raw else i].append(e)
def cuts(b):
    """text without markers, and the places of the cuts in it"""
    o='';c=[]
    for k,x in enumerate(b.split(MK)):
        if k: c.append(len(o))
        o+=x
    return o,c
OFF=collections.defaultdict(set)
for x,j,F,v in final.rows:
    if v[0]: OFF[x[0]].add(j)
DR=set()
for a in drift.ex:
    for e in drift.ex[a]:
        if e[1] not in OFF[e[0][0]]: OFF[e[0][0]].add(e[1]); DR.add(e[0][0])
LT=collections.Counter(x[0] for x in final.S for j in range(len(x[1])-1) if linetype(x[1],x[2],j))
WT={x[0] for x in final.S if sum(wrongterm(a,b) for a,b in zip(x[1],x[2]))>1}
OUT=(set(final.OUT)|set(LT)|WT|{'6-10-275'})-{'6-10-354','6-10-357','6-10-358','6-10-363','6-10-366'}
NM='(จักขุ|จักขา|โสตา|โสติ|โสตว|ฆานา|ฆานิ|ชิวห|กายิน|กายา|กายสัง|อิตถิน|ปุริสิน|ชีวิติน|สุขิน|ทุกขิน|โสมนัสสิน|โทมนัสสิน|อุเปกขิน|สัทธิน|วิริยิน|สตินทรีย์|สมาธิน|ปัญญิน|มนิน|มนายตน|ธัมมา|รูปาย|รูปขัน|เวทนาขัน|สัญญาขัน|สังขารขัน|วิญญาณขัน|กามราคา|ปฏิฆา|มานานุ|ทิฏฐานุ|วิจิกิจ|ภวราคา|อวิชชา|วจีสัง|จิตตสัง|ทุกขสัจ|สมุทย|มัคคสัจ|นิโรธสัจ|กุศลธรรม|อกุศลธรรม|อัพยากต)'
GO=re.compile(r'(พระอรหันต์|พระอนาคามี|กับ|แต่|และ|หรือว่า|ซึ่ง|คือ|ที่(กำลัง|ใด|เหลือ|เป็น|มี|นี้)|ใน|เพราะ|เป็น|แก่|สัตว์|บุคคล|\[|'+NM+')')
SUB=[('Araha(ā|nto)','พระอรหันต์'),('Arahā','พระอรหันต์'),('Anāgām','(พระอนาคามี|บุคคล)'),('(Sveva|Aggamagga|Anāgāmimagga|Dv|Te|Ta|Ti|Cat|Avases|Aṭṭham|Puth|Ito)','(บุคคล(?!เหล่านั้นนั่น)|เว้น|ปุถุชน|ยกเว้น)')]
def sentence(p1,A,B):  # a new Thai sentence without punctuation before it: the same subject, or a new statement after the list of places
    a,b=re.sub(r'\s','',A[-60:]),re.sub(r'\s','',B[:60]); q=re.split(r'(?<=[.;?])\s',p1)[0]
    return any(re.match(x,p1) and re.match(y,b) for x,y in SUB) and bool(re.search('(นั้น|นุสัย|ธรรม|ทั้งปวง|ไม่ได้|ละแล้ว|รู้)$',a)) or a.endswith('อปริยาปันนธรรม') and bool(re.match(NM+'|บุคคล|พระ',b)) and not re.match('และ',b) or bool(re.search('(ยังไม่ละแล้ว|ในที่ทั้งปวง)$',a)) and bool(re.match(NM,b))
BADEND=re.compile(r'(แก่|แห่ง|ของ|ซึ่ง|ใน|และ|คือ|ที่|แล้ว(?=แก่)|เกิดขึ้น(?=แล้ว)|ก็|ไม่|ภูมิ|หรือว่า|\])$')
AN=drift.AN; import math
def cnt(t,lead='/'):
    y=lead+re.sub(r'\s+','',re.sub(r'\n','/',t.replace(' \n','\n').strip()))+'/'; y=re.sub(r'/(\*\*.*?\*\*/)*(\[[๐-๙]+\]/?)*',lambda m:'/',y); return [len(re.findall(rt,y)) for _,_,rt in AN]
EM_=3   # what it costs to give a Pali piece no Thai of its own
def solve(p,o,now,off,free):
    """p: Pali texts of the units, o: Thai text, now: present cuts between units (None when free), off: numbers of the cuts that are off"""
    n=len(p)-1; anc=set(now or []); weak=set()
    for m in re.finditer(r'\s+',o):
        k=m.start(); a,b=o[:k],o[m.end():]
        if a.count('**')%2 or a.rstrip().endswith('หา') or not b or re.match('[\u0e30-\u0e3a\u0e45-\u0e4e]',b): continue
        bj=re.sub(r'\s+','',b[:30]); aj=re.sub(r'\s+','',a[-30:])
        if '\n' in m[0] or aj.endswith('ก็หาไม่') or re.match(r'(แต่|หรือว่า|\[[๐-๙])',bj): anc.add(k)
        elif free and GO.match(bj) and not BADEND.search(aj): anc.add(k)
        elif re.match(r'(เว้น|ยกเว้น|บุคคลที่เหลือ|อินทรีย์ที่เหลือ|ธรรมที่เหลือ|เรียกว่า)',bj): anc.add(k)
        elif re.search(r'(ถูกแล้ว|หามิได้|ไม่มี)[.]?$',aj) : anc.add(k)
        elif GO.match(bj) and not BADEND.search(aj): anc.add(k); weak.add(k)
    C=sorted(anc); cp=[[len(re.findall(rp,y)) for y in p] for _,rp,_ in AN]; T=cnt(o); use=[a for a in range(len(AN)) if sum(cp[a]) and sum(cp[a])==T[a]]
    L=[max(4,nl(re.sub(r'\(Kh?a\)','',x))) for x in p]; R=nl(o)/sum(L); INF=1e9; ct={};hn={};ln={};cum=[0]; q=0; v=[0]*len(AN); h=l_=0
    for c in C:
        s=o[q:c]; w=cnt(s); w=w if q==0 or '\n' in re.match(r'\s*',s)[0] else cnt(s,''); v=[x+y for x,y in zip(v,w)]; h+=len(re.findall('หาไม่',re.sub(r'\s','',s))); l_+=nl(s); q=c; ct[c]=v; hn[c]=h; ln[c]=l_
   
    for x in L: cum.append(cum[-1]+x)
    qp,qt=pq(p),tq(o); qok=len(qp[0])==len(qt[0])
    if free:
        ms={c:0 for c in C}; q=0; seg=[]
        for c in C+[len(o)]: seg.append(tmask(o[q:c],1)); q=c
        PM=[tmask(x,0) for x in p]; qs=set(); qe=set(); ks={}
        for m in re.finditer(r'(?m)^.*\S.*$',o):
            y=re.sub(r'\s','',m[0])
            if re.match(r'(\[[๐-๙]+\]|หรือว่า)',y) or re.search(r'หรือ[?]?$',y): qe.add(len(o[:m.end()].rstrip())); qs.add(len(o[:m.start()].rstrip())); ks[len(o[:m.start()].rstrip())]=y.startswith('หรือว่า')
        sq=[bool(re.match(r'\(Kh?a\)|[^.?/]*\?',x)) for x in p]; kh=[bool(re.match(r'\(Kha\)|Y\w+ vā pana',x)) for x in p]
    half={}
    for c in C:   # a "but …" whose "not so" comes only after the cut: the piece would say the opposite
        a_=re.sub(r'\s','',o[max(0,c-260):c]); b__=re.sub(r'\s','',o[c:c+160]); k=a_.rfind('แต่'); half[c]=5 if k>=0 and not re.search('หาไม่|ไม่',a_[k:]) and re.match(r'(?:(?!แต่).){0,95}?หาไม่',b__) else 0
    def cost(j,c):
        s=half[c]
        if not free:
            d=abs(ln[c]-ln[now[j]])
            if d>260: return INF
            for a in use: s+=8*abs(sum(cp[a][:j+1])-ct[c][a])
            if j not in off and c==now[j]: return s
            if c==now[j]: return s+6
            if abs(hn[c]-hn[now[j]])>1: return INF
        elif abs(ln[c]-cum[j+1]*R)>.3*nl(o)+200: return INF
        A=o[max(0,c-300):c]+('\n' if re.match(r' *\n',o[c:]) else ''); fl=min(1,sum(q for _,q in judge([p[j],p[j+1]],[A,o[c:c+300]],0)))
        if fl and re.search(r'[.;]$',p[j].rstrip(' /')) and sentence(p[j+1],A,o[c:].lstrip()) and half[c]==0: fl=0
        if not free: return s+(4 if j not in off else 0)+(1.5 if c in weak else 0)+6*fl+d/60
        for a in use: s+=4*abs(sum(cp[a][:j+1])-ct[c][a])
        if qok: s+=6*abs(sum(x<=j for x in qp[0])-sum(x<c for x in qt[0]))+6*abs(sum(x<=j for x in qp[1])-sum(x<=c for x in qt[1]))
        s+=6*(p[j].rstrip(' /').endswith('?')!=(c in qe))+6*(sq[j+1]!=(c in qs))
        if sq[j+1] and c in qs and re.match(r'\(Kh?a\)|Y\w+ vā pana',p[j+1]) and kh[j+1]!=ks[c]: s+=6
        return s+4*fl+abs(ln[c]-cum[j+1]*R)/120
    tot=nl(o); prev={-1:(0,None)}; bk=[]
    pos={-1:0,**ln}; num={c:k for k,c in enumerate(C)}; num[-1]=-1
    for j in range(n):
        cur={}
        for c in C:
            k=cost(j,c)
            if k>=INF: continue
            best=(INF,None); mk=0; z=num[c]
            for q in sorted(prev,reverse=True):
                if q>c or (q==c and not free): continue
                if q==c:
                    if prev[q][0]+k+EM_<best[0]: best=(prev[q][0]+k+EM_,q)
                    continue
                v=prev[q][0]; g=pos[c]-pos[q]
                if free:
                    while z>num[q]: mk|=seg[z]; z-=1
                if g<3: continue
                w=v+k
                if free: w+=1.5*abs(math.log((g+4)/(L[j]*R+4)))+1.5*bin(mk^PM[j]).count('1')
                if w<best[0]: best=(w,q)
            if best[1] is not None: cur[c]=best
        if not cur: return None
        bk.append(cur); prev=cur
    c=min((c for c in prev if tot-pos[c]>=3),key=lambda c:prev[c][0]+(1.5*abs(math.log((tot-pos[c]+4)/(L[n]*R+4)))+1.5*bin(tmask(o[c:],1)^PM[n]).count('1') if free else 0)); r=[c]
    for j in range(n-1,0,-1): c=bk[j][c][1]; r.append(c)
    return r[::-1]
def join(g,r,o):
    g2=[];r2=[];e=[0]+r+[len(o)]
    for n,(l,ks) in enumerate(g):
        if e[n]==e[n+1] and g2: g2[-1][0].extend(l); g2[-1][1].extend(ks)
        else:
            if g2: r2.append(e[n])
            g2.append((list(l),list(ks)))
    return g2,r2
def groups(i):
    g=[]
    for k,l in enumerate(copy[i]):
        if g and g[-1][0][-1] in l: g[-1][0].extend(q for q in l if q not in g[-1][0]); g[-1][1].append(k)
        else: g.append((list(l),[k]))
    return g

import time; NEW={}; LOG=[]; NO=[]   # block -> (text, cuts, links per piece)
wid=lambda t:len(re.sub(r'[\s\u0e31\u0e34-\u0e3a\u0e47-\u0e4e]','',t))
def halves(o,a,b,old=()):
    """places inside o[a:b] for a piece too wide for the screen: at a line break, an old cut, or a space before a new phrase, near the middle"""
    if wid(o[a:b])<=200: return []
    c=[]
    for m in re.finditer(r'\s+',o[a:b]):
        k=a+m.start(); aj=re.sub(r'\s','',o[max(a,k-30):k]); bj=re.sub(r'\s','',o[k:k+30])
        if wid(o[a:k])<40 or wid(o[a+m.end():b])<40 or o[:k].count('**')%2: continue
        r=0 if '\n' in m[0] or aj.endswith('ก็หาไม่') else 15 if k in old or bj.startswith(('แต่','หรือว่า')) else 40 if GO.match(bj) and not BADEND.search(aj) else None
        if r is not None: c.append((abs(wid(o[a:k])-wid(o[k:b]))/2+r,k))
    if not c: return []
    k=min(c)[1]; return halves(o,a,k,old)+[k]+halves(o,k,b,old)
def score(p,o,r):
    e=[0]+r+[len(o)]; t=[o[x:y]+('\n' if re.match(r' *\n',o[y:]) else '') for x,y in zip(e,e[1:])]; s=0
    for j in range(len(p)-1): s+=min(1,sum(q for _,q in judge(p,t,j)))+3*bool(linetype(p,t,j))
    cp=[[len(re.findall(rp,y)) for y in p] for _,rp,_ in AN]; ct=[cnt(y) for y in t]
    for a in range(len(AN)):
        q=[x[a] for x in ct]
        if sum(q)==sum(cp[a]): s+=2*sum(sum(q[:j+1])!=sum(cp[a][:j+1]) for j in range(len(p)-1))
    return s+sum(wrongterm(x,y) for x,y in zip(p,t))+.3*sum(bin(tmask(x,0)^tmask(y,1)).count('1') for x,y in zip(p,t))
FREE=[]
def block(i):
    o,c=cuts(raw[i]); assert len(copy[i])==len(c)+1,(i,len(copy[i]),len(c)); eq=i in final.SA; g=groups(i)
    if eq: g=[([x],[k]) for k,x in enumerate(y for q in EM[i] for y in BY[q])]
    p=[' '.join(SP[x] for x in l) for l,_ in g]; now=[c[k[-1]] for _,k in g[:-1]]; r=solve(p,o,now,OFF[i],False); free=False; s0=score(p,o,r) if r else 1e9
    if i in OUT or s0>=1:
        f=solve(p,o,None,set(),True)
        if f:
            g_,f_=join(g,f,o); s1=score([' '.join(SP[x] for x in l) for l,_ in g_],o,f_)+(EM_-1)*(len(g)-len(g_))
            if s1<s0-1: r=f_; g=g_; now=[c[k[-1]] for _,k in g[:-1]]; free=True; FREE.append((i,round(s0,1),round(s1,1),len(g)))
    if r is None: NO.append(i); return
    inner=[x for x in c if x not in now]; edge=[0]+r+[len(o)]; newc=list(r); link=[]; old=[0]+c+[len(o)]
    for n,(l,ks) in enumerate(g):
        a,b=edge[n],edge[n+1]; same=n<len(g) and (a==(now[n-1] if n else 0)) and (b==(now[n] if n<len(now) else len(o)))
        inn=[] if free else [x for x in inner if a<x<b and nl(o[a:x])>=12 and nl(o[x:b])>=12 and (n==0 or now[n-1]<x) and (n==len(g)-1 or x<now[n])]
        if not same:
            e=[a]+sorted(inn)+[b]; inn=inn+[k for s,t in zip(e,e[1:]) for k in halves(o,s,t,set(c))]
        newc+=inn; e=[a]+sorted(inn)+[b]; res=[]
        if free and len(l)>1:
            tl=[nl(SP[x]) for x in l]; W_=sum(tl); T_=nl(o[a:b])
            for s,t in zip(e,e[1:]):
                u,v=nl(o[a:s])/T_,nl(o[a:t])/T_; z=0; q=[]
                for x,y in zip(l,tl):
                    if min(v,(z+y)/W_)-max(u,z/W_)>.35*min(v-u,y/W_): q.append(x)
                    z+=y
                res.append(q)
            for k in range(len(res)):
                if not res[k]: res[k]=[res[k-1][-1]] if k else [l[0]]
        else:
            for s,t in zip(e,e[1:]):
                k=max(ks,key=lambda k:min(t,old[k+1])-max(s,old[k])); res.append(list(copy[i][k]) if not eq else list(l))
        for x in l:
            if not any(x in q for q in res):
                k=next((k for k,q in enumerate(res) if q and PX[q[0]]>PX[x]),len(res)); res[max(0,k-1)].append(x)
        for q in res: q.sort(key=PX.get)
        link+=res
    NEW[i]=(o,sorted(newc),link)
    for j,(a,b) in enumerate(zip(now,r)):
        if a!=b or j in OFF[i]: LOG.append((i,j,'off' if j in OFF[i] else 'shift','stays' if a==b else 'moved',nl(o[min(a,b):max(a,b)])*(1 if b>a else -1),re.sub(r'\s+',' ',o[max(0,a-30):a])+' ‖ '+re.sub(r'\s+',' ',o[a:a+30]).strip(),re.sub(r'\s+',' ',o[max(0,b-30):b])+' ‖ '+re.sub(r'\s+',' ',o[b:b+30]).strip()))
EM={i:list(e) for i,e,b in rawpieces(TH+'.md')}
MIS=['6-10-354','6-10-355','6-10-357','6-10-358','6-10-363','6-10-366']
# whole lines that stand in the neighbour block: (block, the block they belong to, how many letters of text / which line)
LAST=[('6-1-68','6-1-69'),('6-1-71','6-1-72'),('6-1-74','6-1-75'),('6-1-88','6-1-89'),('6-7-294','6-7-295'),('6-8-78','6-8-79'),('6-10-331','6-10-332'),('6-10-404','6-10-405'),('6-10-431','6-10-432')]
FIRST=[('6-1-91','6-1-90'),('6-8-71','6-8-70'),('6-8-100','6-8-99')]+[(f'6-10-{n}',f'6-10-{n-1}') for n in (8,9,13,17,18,20,22,24,30)]
txt={i:cuts(raw[i])[0] for i in raw}; AFRESH=[]
for x,y in LAST:
    h,_,l=txt[x].rstrip().rpartition('\n'); assert re.match(r'(\[[๐-๙]+\]|ธรรมเหล่า|จิตของบุคคล)',l.strip()),(x,l); txt[x]=h.rstrip(); txt[y]=l.strip()+'\n'+txt[y]; AFRESH+=[x,y]
for x,y in FIRST:
    l,_,h=txt[x].partition('\n'); assert h,(x,l); txt[y]=txt[y].rstrip()+'\n'+l.strip(); txt[x]=h.strip(); AFRESH+=[x,y]
for x,y,q in (('6-3-140','6-3-141','[๕๖๑]'),('6-6-81','6-6-82','[๑๑๒๐]'),('6-10-251','6-10-252','[๗๖๐]'),('6-10-272','6-10-273','[๘๒๐]')):
    k=txt[x].index(q); txt[y]=txt[x][k:].strip()+'\n'+txt[y]; txt[x]=txt[x][:k].rstrip(); AFRESH+=[x,y]
k=txt['6-1-94'].index('[๒๑]'); txt['6-1-96']=txt['6-1-95'].strip()+'\n'+txt['6-1-96']; txt['6-1-95']=txt['6-1-94'][k:].strip(); txt['6-1-94']=txt['6-1-94'][:k].rstrip(); AFRESH+=['6-1-94','6-1-95','6-1-96']   # [๒๑] is 95
k=txt['6-10-163'].index('อัญญาตาวี เรียกว่า'); txt['6-10-162']=txt['6-10-162'].rstrip()+'\n'+txt['6-10-163'][:k].strip(); txt['6-10-163']=txt['6-10-163'][k:]; AFRESH+=['6-10-162','6-10-163']
k=txt['6-10-293'].index('[๘๘๕]'); txt['6-10-292']+='\n'+txt['6-10-293'][:k].strip(); txt['6-10-293']=txt['6-10-293'][k:]; AFRESH+=['6-10-292','6-10-293']
txt['6-6-118']+='\n'+txt['6-6-119']; AFRESH.append('6-6-118')   # [๑๑๗๐] is the second question of 118; the Thai leaves out 119
t='\n'.join(txt[i] for i in MIS); k=t.index('[๑๐๗๗]'); txt['6-10-354'],txt['6-10-366']=t[:k].strip(),t[k:].strip(); AFRESH+=['6-10-354','6-10-366']   # the Thai leaves out 355 to 365
AFRESH=sorted(set(AFRESH)); LEAVE=set(AFRESH)|set(MIS)|{'6-6-119'}
def afresh(i):
    o=txt[i]; u=[x for x in BY[i]]
    if len(u)==1: r=[]; g=[([u[0]],[0])]
    else:
        r=solve([SP[x] for x in u],o,None,set(),True)
        if r is None: NO.append(i); r=[]; g=[(u,[0])]
        else: g,r=join([([x],[0]) for x in u],r,o)
    e=[0]+r+[len(o)]; nc=[];lk=[]
    for (x,_),a,b in zip(g,e,e[1:]): h=halves(o,a,b); nc+=[a]*(a>0)+h; lk+=[list(x)]*(len(h)+1)
    NEW[i]=(o,nc,lk); FREE.append((i,0,0,len(u)))

import spell
def spelled(i):
    """a block where the Thai writes out whole question pairs that the Pali has as ...pe...: place the rest without them, then show them with the Pali question that has the ...pe..."""
    o=txt[i]; u=list(BY[i])
    if not i.startswith('6-10-') or len(u)<2: return False
    f=spell.fit([SP[x] for x in u],o)
    if not f: return False
    P,T,r,main,tot,cs=f
    if any(c>=1 for c in cs[1:]) or cs[0]>2 or any('…' not in P[r[k]][3] for k in range(len(T)) if k!=main[r[k]]): return False
    b=[x[0] for x in T]+[len(o)]; b[0]=0; ex=[k for k in range(len(T)) if k!=main[r[k]]]
    if any(k>main[r[k]] for k in ex): return False
    o2='';mp=[]   # text without the extra pairs, and where they go back in
    for k in range(len(T)):
        if k in ex: mp.append((len(o2),o[b[k]:b[k+1]],P[r[k]][0]))
        else: o2+=o[b[k]:b[k+1]]
    q=solve([SP[x] for x in u],o2,None,set(),True)
    if q is None: return False
    g,q=join([([x],[0]) for x in u],q,o2); e=[0]+q+[len(o2)]; seg=[]
    for (x,_),a,c in zip(g,e,e[1:]):
        h=[a]+halves(o2,a,c)+[c]; seg+=[(s,t,list(x)) for s,t in zip(h,h[1:])]
    out=[]; ins=collections.defaultdict(list)
    for at,t,n in mp: ins[at].append((t,n))
    for s,t,x in seg:
        # an insert place stands after the line break, the cut before it
        cut=[at for at in sorted(ins) if s<=len(o2[:at].rstrip())<t]
        p0=s
        for at in cut:
            sp=''
            if o2[p0:at].strip(): out.append((o2[p0:at],x))
            else: sp=o2[p0:at]
            for tx,n in ins[at]:
                w=sp; sp=''
                for y in re.split(r'(?<=ก็หาไม่)(?= )|(?<=\n)',tx):
                    if y and w.strip() and wid(w+y)>130 and wid(y)>=25: out.append((w,[u[n]])); w=''
                    w+=y
                if w.strip(): out.append((w,[u[n]]))
            p0=at
        if o2[p0:t].strip(): out.append((o2[p0:t],x))
    if ''.join(t for t,_ in out)!=o: raise SystemExit((i,'text differs'))
    full=[];
    for t,x in out: full.append((t,x))
    c=[];k=0
    for t,_ in full[:-1]: k+=len(t); c.append(len(o[:k].rstrip()))
    e=[0]+c+[len(o)]; nc=[];lk=[]
    for (t,x),a,d in zip(full,e,e[1:]): h=halves(o,a,d); nc+=[a]*(a>0)+h; lk+=[x]*(len(h)+1)
    ix={x:n for n,x in enumerate(u)}
    if any(ix[a[-1]]>ix[d[0]] for a,d in zip(lk,lk[1:])): return False
    NEW[i]=(o,nc,lk); FREE.append((i,'spelled out',len(ex),len(u))); return True
JOB=sorted((i for i in set(OFF)|OUT|set(AFRESH) if (OFF[i] or i in OUT and i not in LEAVE) and i not in LEAVE or i in AFRESH),key=lambda i:(-len(txt[i])*(3 if i in OUT or i in AFRESH else 1),i))
if len(PART)==2:   # one of several workers: python move.py k n
    for i in JOB[PART[0]::PART[1]]: spelled(i) or (afresh if i in AFRESH else block)(i)
    pickle.dump((NEW,LOG,NO,FREE),open(W/f'part{PART[0]}.pkl','wb')); sys.exit()
ps=[subprocess.Popen([sys.executable,'-X','utf8','-B',__file__,str(k),'14']) for k in range(14)]; assert not any(q.wait() for q in ps)
for k in range(14):
    q=pickle.load(open(W/f'part{k}.pkl','rb')); NEW.update(q[0]); LOG+=q[1]; NO+=q[2]; FREE+=q[3]; (W/f'part{k}.pkl').unlink()
LOG.sort()

# --- blocks set by hand: whole (list of piece start, links), or single changes (move/drop/link by the start of the piece)
S_=lambda b,s:[b+x for x in s.split()]
HAND={
'6-3-138':[('[๕๕๗]','a'),('หรือว่า โสตายตนะ','a'),('[๕๕๘]','b'),('ซึ่งเป็นอสัญญสัตว์ ฯลฯ','c d e'),('ซึ่งเป็นอรูปสัตว์','f'),('ซึ่งเป็นอสัญญสัตว์ อรูปสัตว์','g h')],
'6-8-100':[('จิตใดไม่เกิดขึ้นแล้ว','a b'),('จิตเป็นอดีตไม่เกิดขึ้น','c'),('จิตเป็นปัจจุบัน','d')],
'6-6-57':[('[๑๐๘๕]','a'),('กายสังขารย่อมไม่เกิดขึ้นแก่สัตว์เหล่านั้นในภูมินั้น ผู้เข้าปฐม','b'),('ผู้เกิดในรูปาวจรภูมิ','c'),('กายสังขารย่อมไม่เกิดขึ้น และวจี','d'),('ผู้เข้าจตุตถฌาน','e f g h i j'),('[๑๐๘๖]','k'),('ใน อุปปาทขณะ','l'),('กายสังขารย่อมไม่เกิดขึ้น และจิตต','m'),('หรือว่า','n')],
'6-7-158':[('[๑๓๘๐]','a'),('บุคคลที่ ๘','b'),('บุคคลนั้นนั่นแหละ','c'),('หรือว่า','d e f')],
}
EDIT={
'6-8-113':[('drop','จักไม่ดับด้วยนั่นเทียว'),('drop','ไม่เคยดับแล้วด้วย'),('link','แต่จิตนั้นของบุคคลนั้น ไม่เคยดับแล้วก็หาไม่','f g')],
'6-3-166':[('drop','จักขายตนะของสัตว์นั้นย่อมดับไป.'),('link','หรือว่า ธัมมายตนะ','p q')],
'6-7-271':[('drop','ปฏิฆานุสัย และมานานุสัย อันบุคคลใด'),('move','พระอนาคามีละได้แล้ว','วิจิกิจฉานุสัย กามราคานุสัย และปฏิฆนุสัย'),('move','ยังละไม่ได้ วิจิกิจฉานุสัย พระอรหันต์','วิจิกิจฉานุสัย พระอรหันต์')],
'6-9-116':[('move','เคยดับแล้ว','หรือว่า อัพยากตธรรม')],
'6-10-435':[('move','ผู้นั้นย่อมกำหนดรู้จักขุนทรีย์','ถูกแล้ว')],
'6-7-285':[('move','ในกามธาตุ ปฏิฆานุสัย','ปฏิฆานุสัย ทิฏฐานุสัย'),('move','คือ ในทุกขเวทนา','กามราคานุสัย มานานุสัย และภวราคานุสัย')],
'6-7-328':[('move','ในกามธาตุ ปฏิฆานุสัย','อวิชชานุสัย ปฏิฆานุสัย ทิฏฐานุสัย'),('add','อวิชชานุสัย กามราคานุสัย มานานุสัย ทิฏฐานุสัย และวิจิกิจฉานุสัย อันบุคคลนั้น','x y'),('link','กามราคานุสัย และปฏิฆานุสัย ไม่พึงกล่าวว่า','w',1)],
'6-7-35':[('move','มานานุสัย และภวราคานุสัย ย่อมนอนเนื่อง','แต่กามราคานุสัย ปฏิฆานุสัย ทิฏฐานุสัย')],
'6-7-31':[('move','ในที่นั้น?','กามราคานุสัย และปฏิฆานุสัย ย่อมนอนเนื่องแก่บุคคลใด อวิชชานุสัย')],
'6-7-213':[('move','ถูกแล้ว.','ถูกแล้ว.')],
}
def hand(i):
    b=i
    if i in HAND:
        o=txt[i]; at=[];p=0
        for s,l in HAND[i]: p=o.index(s,p); at.append(p); p+=1
        assert at[0]==0,(i,at); seg=[[a,S_(b,l)] for a,(_,l) in zip(at,HAND[i])]
    else:
        if i in NEW: o,c,l=NEW[i]
        else: o,c=cuts(raw[i]); l=[list(e) for e in copy[i]]
        seg=[[a+len(o[a:])-len(o[a:].lstrip()),list(x)] for a,x in zip([0]+c,l)]
        for op in EDIT[i]:
            if op[0]=='add':
                a=o.index(op[1]); k=max(n for n,x in enumerate(seg) if x[0]<a); seg.insert(k+1,[a,S_(b,op[2])]); continue
            h=[n for n,x in enumerate(seg) if o[x[0]:].startswith(op[1])]
            if not h: raise SystemExit((i,op,'not found'))
            n=h[-1] if len(op)>3 else h[0]; e=seg[n-1][0] if n else 0
            if op[0]=='drop':
                x=seg.pop(n)
            elif op[0]=='link': seg[n][1]=S_(b,op[2])
            else:
                a=o.index(op[2],e+1); assert a<(seg[n+1][0] if n+1<len(seg) else len(o)),(i,op); seg[n][0]=a
    c=[len(o[:a].rstrip()) for a,_ in seg[1:]]; e=[0]+c+[len(o)]; nc=[];lk=[]
    for (_,x),a,d in zip(seg,e,e[1:]): h=halves(o,a,d); nc+=[a]*(a>0)+h; lk+=[x]*(len(h)+1)
    ix={x:n for n,x in enumerate(BY[i])}
    assert all(ix[a[-1]]<=ix[d[0]] for a,d in zip(lk,lk[1:])),(i,lk)
    miss=[x for x in BY[i] if not any(x in y for y in lk)]
    if miss: print('hand: no Thai linked',i,miss)
    NEW[i]=(o,nc,lk)
bad=0
for i in list(HAND)+list(EDIT):
    try: hand(i)
    except (AssertionError,ValueError,SystemExit) as e: bad=1; print('HAND',i,repr(e))
assert not bad

# --- last pass: a cut just before a short "... ก็หาไม่" goes behind it, so that no piece says the opposite
n_=0
for i in raw:
    if i in NEW: o,c,l=NEW[i]
    elif i in set(MIS)-{'6-10-354','6-10-366'}|{'6-6-119'}: continue
    else: o,c=cuts(raw[i]); l=[list(e) for e in copy[i]]
    c=list(c); ch=False
    for k in range(len(c)):
        p0=c[k-1] if k else 0; e=c[k+1] if k+1<len(c) else len(o); x=re.match(r'\s*((?:ใน|จาก|แก่)?[^\n]{0,45}?ก็\s?หาไม่)(?=\s)',o[c[k]:e])
        if not x or 'แต่' in x[1] or 'นุสัย' in x[1] or 'แต่' not in o[p0:c[k]] or 'หาไม่' in o[p0:c[k]][o[p0:c[k]].rfind('แต่'):]: continue
        q=c[k]+x.end()
        if nl(o[q:e])<8: continue
        c[k]=q; ch=True; n_+=1
    if ch: NEW[i]=(o,c,l)
print('behind the not-so',n_)
print('blocks a line out of step',len(LT),sum(LT.values()))
def body(i): 
    o,c,l=NEW[i]; e=[0]+c+[len(o)]; return MK.join(o[a:b] for a,b in zip(e,e[1:])),[o[a:b].strip() for a,b in zip(e,e[1:])],l
GONE=set(MIS)-{'6-10-354','6-10-366'}|{'6-6-119'}
def build():
    f=HEAD[TH+'.md'].replace('\r\n','\n'); fm,_,bd=f.partition('\n---\n'); ps=bd.strip('\n').split('\n\n'); out=[]
    for q in ps:
        m=ID.search(q); i=m[1] if m and not q.startswith(('#','![[')) else None
        if q.startswith('![[') and not m:
            l=EMB.findall(q)
            if '6-10-354' in l: q='\n'.join(f'![[1-SOURCES/Text/pi-6.md#^6-10-{n}]]' for n in range(354,366))
            elif '6-6-118' in l: q='![[1-SOURCES/Text/pi-6.md#^6-6-118]]\n![[1-SOURCES/Text/pi-6.md#^6-6-119]]'
            elif set(l)&{'6-6-119'}|set(l)&{f'6-10-{n}' for n in range(355,366)}: continue
        if i in GONE: continue
        if i in NEW: q=body(i)[0]+' ^'+i
        out.append(q)
    main=fm+'\n---\n\n'+'\n\n'.join(out)+'\n'
    s=HEAD[TH+'-subtitle.md'].replace('\r\n','\n'); fm,_,bd=s.partition('\n---\n'); ps=bd.strip('\n').split('\n\n'); out=[]; done=set(); emb=[]
    for q in ps:
        if q.startswith('#'): out.append(q); continue
        if all(z.startswith('![[') for z in q.split('\n')): emb=[q]; continue
        i=ID.search(q)[1]; m=b_(i) if b_(i) in raw else i
        if m in GONE: emb=[]; continue
        if m in NEW:
            if m not in done:
                done.add(m); _,sg,l=body(m); assert len(sg)==len(l)
                for k,(x,y) in enumerate(zip(sg,l)): out+=['\n'.join(f'![[1-SOURCES/Text/pi-6-subtitle.md#^{z}]]' for z in y),x+' ^'+(m if len(sg)==1 else m+ltr(k))]
        else: out+=emb+[q]
        emb=[]
    return main,fm+'\n---\n\n'+'\n\n'.join(out)+'\n'
main,sub=build(); (W/'main.md').write_bytes(main.replace('\n','\r\n').encode()); (W/'sub.md').write_bytes(sub.replace('\n','\r\n').encode())
(W/'moves.tsv').write_text('\n'.join('\t'.join(map(str,x)) for x in LOG),encoding='utf8')
print('placed afresh',len(FREE)); (W/'free.txt').write_text('\n'.join(map(str,sorted(FREE))))
print('blocks redone',len(NEW),'not solved',NO,collections.Counter((x[2],x[3]) for x in LOG))
