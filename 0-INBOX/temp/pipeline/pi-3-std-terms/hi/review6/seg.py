import json,re,collections
d=json.load(open('blocks.json',encoding='utf8'));B=d['blocks'];O=d['order']
def nh(s): s=re.sub(r'\[\^\w+\]','',s); s=re.sub(r'\[[^\]]*\]','',s); s=re.sub(r' \((?:[ऀ-ॿ]+)\)','',s); return re.sub(r'\s+',' ',s).strip()
G=collections.defaultdict(collections.Counter); ex={}
for k in O:
  for pl,hl in zip(B[k]['pi'].split('\n'),B[k]['hi'].split('\n')):
    ps=[x.strip() for x in re.split(r'…(?:pe…)?',pl)]; hs=[x.strip() for x in re.split(r'…(?:पे०…)?',hl)]
    if len(ps)!=len(hs): continue
    for p,h in zip(ps,hs):
      m=re.match(r'^(.*?) ye dhammā$',p)
      if not m: continue
      key=re.sub(r'\[[^\]]*\]','',m.group(1)).strip().lower()
      hh=nh(h); hh=re.sub(r'^जो धम्म ','',hh); hh=re.sub(r' (?:से|के साथ)$','',hh)
      G[key][hh]+=1; ex.setdefault((key,hh),k)
n=0
for p,c in sorted(G.items()):
  if len(c)>1:
    n+=1; print('P:',p)
    for h,m in c.most_common(): print('  %d %s | %s'%(m,ex[(p,h)],h))
print('groups',len(G),'variant',n)
