"""Own check of parts-N/main.md against the present Thai file and the Pali. BOOK=6|7"""
import re,json,sys; from collections import Counter; from lib import *
raw=(OUT/'main.md').read_bytes(); assert raw.count(b'\n')==raw.count(b'\r\n'),'not CRLF'; N=raw.decode('utf8').replace('\r\n','\n'); O=rd(TH)
f=lambda s:s.partition('\n---\n'); print('header same',f(N)[0]==f(O)[0])
def words(s): return re.sub(r'\s|↩️','',re.sub(r' \^[\w-]+(?=\n|$)','',re.sub(r'!\[\[[^\]]*\]\]','',f(s)[2])))
print('letters same',words(N)==words(O),len(words(N)))
b=blocks(OUT/'main.md') if False else None
P=blocks(PALI); pids=[i for i in P if not P[i].startswith('#')]; ph=[i for i in P if P[i].startswith('#')]
body=f(N)[2]; links=re.findall(r'!\[\[([^\]#]+)#\^([\w-]+)\]\]',body); print('link target',{a for a,_ in links})
l=[x for _,x in links]; print('every Pali block linked once',Counter(l)==Counter(pids),'in order',l==pids)
ids=re.findall(r' \^([\w-]+)(?=\n|$)',body); print('ids',len(ids),'twice',[k for k,v in Counter(ids).items() if v>1][:5])
H=re.findall(r'^#+ .* \^([\w-]+)$',body,re.M); print('headings',len(H),'not in Pali',[h for h in H if h not in ph][:5],'out of order',sum(ph.index(a)>=ph.index(b) for a,b in zip(H,H[1:]) if a in ph and b in ph))
paras=[p for p in re.split(r'\n\n+',body.strip('\n')) if p.strip()]; bad=[]; w=lambda s:len(re.sub(r'[\s\u0e31\u0e34-\u0e3a\u0e47-\u0e4e]','',s)); L=[]; cur=[]; st=Counter(); inb=0; n=0
for p in paras:
    if all(x.startswith('![[') for x in p.split('\n')): cur+=re.findall(r'\^([\w-]+)\]\]',p); continue
    m=re.search(r' \^([\w-]+)$',p); assert m,p[:80]
    if p.startswith('#'): assert not cur; continue
    n+=1
    if m[1] not in cur: bad.append((m[1],cur))
    st[len(cur)]+=1; cur=[]; t=p[:m.start()]
    if t!=t.strip() or '↩️' in (t[:3],t[-3:]): bad.append((m[1],'edge'))
    q=t.split(' ↩️'); a=0
    for z,x in enumerate(q):
        L.append((w(x),m[1],x.strip()[:60])); a+=len(x)
        if z<len(q)-1 and ''.join(q[:z+1]).count('**')%2: inb+=1
print('blocks',n,'id not among its links',bad[:5],len(bad),'links per block',dict(st)); print('cuts inside bold',inb)
L.sort(); print('pieces',len(L),'under 4 letters',sum(x[0]<4 for x in L),[x for x in L if x[0]<4][:8],'over 200',[x[:2] for x in L if x[0]>200])
cut=[re.sub(r'\s+',' ',N[m.start()-15:m.end()+15]) for m in re.finditer(r'[ก-ฮ]\s*↩️\s*[\u0e30-\u0e3a\u0e45-\u0e4e]',N)]; print('cut inside a syllable',len(cut),cut[:3])
