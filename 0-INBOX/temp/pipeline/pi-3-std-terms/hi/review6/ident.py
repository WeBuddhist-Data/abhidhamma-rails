import json,re,collections
d=json.load(open('blocks.json',encoding='utf8'));B=d['blocks'];O=d['order']
def sp(s,rx): return [x.strip() for x in re.split(rx,s) if x.strip()]
def nh(s): s=re.sub(r'\[\^\w+\]','',s); s=re.sub(r' \((?:[ऀ-ॿ]+)\)','',s); return re.sub(r'\s+',' ',s).strip()
G=collections.defaultdict(collections.Counter); ex={}
pairs=skip=0
for k in O:
  for pl,hl in zip(B[k]['pi'].split('\n'),B[k]['hi'].split('\n')):
    ps=sp(pl,r'(?<=[?.;])\s+'); hs=sp(hl,r'(?<=[?।;])\s+')
    if len(ps)!=len(hs): skip+=1; continue
    for p,h in zip(ps,hs):
      if '…' in p or len(p)<25: continue
      p=re.sub(r'\[[^\]]*\]','',p).strip(); h=nh(re.sub(r'\[[^\]^]*\]','',h))
      G[p][h]+=1; ex.setdefault((p,h),k); pairs+=1
print('pairs',pairs,'lines skipped',skip)
n=0
for p,c in G.items():
  if len(c)>1:
    n+=1
    print('P:',p)
    for h,m in c.most_common(): print('  %d %s | %s'%(m,ex[(p,h)],h))
print('variant groups',n)
