import sys,re,collections
sys.path.insert(0,r'D:\Work\OpenPecha\abhidhamma-rails\0-INBOX\temp\pipeline\pi-7-vi-ai\review')
import r11_parse as R
from r11_stat import CH
chs=CH if len(sys.argv)<3 else [x for x in CH if x[:4] in sys.argv[2].split(',')]
R.run(CH)
half=re.compile(r'^(.+?)(?: dhamm(?:aṃ|e))? (paṭicca|paccayā)$')
rest={}
extra=collections.defaultdict(lambda: collections.defaultdict(list))
for (a,b),l in R.resid.items():
    m=half.match(a); n=re.match(r'^Tùy thuộc vào (.+)$',b,re.I) if m and m.group(2)=='paṭicca' else (re.match(r'^Lấy (.+) làm điều kiện$',b,re.I) if m else None)
    if m and n and ('dhamm' in a):
        x=R.splitp(m.group(1)); y=R.splitv(n.group(1))
        if len(x)==len(y):
            for p,q in zip(x,y): extra[p][q]+=l
            continue
    rest[(a,b)]=l
if sys.argv[1]=='rest':
    sel=set(c[:4] for c in chs)
    for (a,b),l in rest.items():
        if any(z[:4] in sel for z in l): print(l[0],len(l),'|',a,'=>',b)
else:
    allc=collections.defaultdict(lambda: collections.defaultdict(list))
    for d in (R.cats,extra):
        for k in d:
            for v,l in d[k].items(): allc[k][v]+=l
    # single dictionary: keys w/o internal comma in V
    single=collections.defaultdict(set)
    for k in allc:
        for v in allc[k]:
            if ', ' not in v: single[k].add(v)
    def deco(k):
        t=k.split(' '); out=[]; i=0
        while i<len(t):
            for j in range(len(t),i,-1):
                s=' '.join(t[i:j])
                if s in single and not (i==0 and j==len(t)): out.append(s); i=j; break
            else: return None
        return out
    for k in sorted(allc):
        for v,l in allc[k].items():
            if ', ' in v:
                d=deco(k)
                if d is None: print('NODECO',k,'=>',v,l[:2]); continue
                ok=False
                parts=v
                # greedy consume
                def rec(i,s):
                    if i==len(d): return s==''
                    for r in single[d[i]]:
                        if s==r and i==len(d)-1: return True
                        if s.startswith(r+', ') and rec(i+1,s[len(r)+2:]): return True
                    return False
                if not rec(0,v): print('MISM',k,d,'=>',v,l[:2])
    print('--- singles with >1 rendering')
    for k in sorted(single):
        if len(single[k])>1: print(k,single[k])
    print('--- new singles only in half frames')
    for k in sorted(extra):
        if k not in R.cats:
            for v in extra[k]:
                if ', ' not in v: print(k,'=>',v)
