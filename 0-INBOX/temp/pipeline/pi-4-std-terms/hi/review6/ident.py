import sys,re,collections;sys.path.insert(0,'.');import blk
def normp(s):
    s=re.sub(r'\[[^\]]*\]','',s); s=re.sub(r'\s+',' ',s).strip(); return s
def normh(s):
    s=re.sub(r'\[\^\d+\]','',s); s=re.sub(r'\[[^\]]*\]','',s); s=re.sub(r' \([^)]*\)','',s); s=re.sub(r'\s+',' ',s).strip(); return s
P={i:t for f,i,t in blk.load('pi')}; H={i:t for f,i,t in blk.load('hi')}
# sentence split
def sp(s,lang):
    return [x.strip() for x in re.split(r'(?<=[.?;])\s+' if lang=='pi' else r'(?<=[।?;])\s+',s) if x.strip()]
groups=collections.defaultdict(set)
n=0;bad=0
for i in P:
    pl=P[i].split('\n'); hl=H[i].split('\n')
    if len(pl)!=len(hl): continue
    for a,b in zip(pl,hl):
        ps=sp(normp(a),'pi'); hs=sp(normh(b),'hi')
        if len(ps)!=len(hs): continue
        for x,y in zip(ps,hs): groups[x.lower()].add((y,i))
for k,v in groups.items():
    hs=set(y for y,_ in v)
    if len(set(i for _,i in v))>1 or len(v)>1:
        n+=1
        if len(hs)>1:
            bad+=1; print('PI:',k[:150]); [print('   ',i,y[:200]) for y,i in sorted(v,key=lambda z:z[1])][:4]
print('repeated pali sentences',n,'with variants',bad,file=sys.stderr)
