import json,re
d=json.load(open('blocks.json',encoding='utf8'));B=d['blocks'];O=d['order'];F=d['fn']['hi']
T={'अव्याकृत':'अव्याकृत','हेतु':'हेतु','ग्रन्थ':'ग्रन्थ','योग':'योग','परामर्श':'परामर्श','शैक्ष':'शैक्ष','काम':'काम','संग्रह':'संग्रह|संगृहीत|असंग्रह|असंगृहीत'}
files=[]; [files.append(B[k]['file']) for k in O if B[k]['file'] not in files]
for f in files:
  ks=[k for k in O if B[k]['file']==f and not B[k]['hi'].startswith('#')]
  for t,pat in T.items():
    rx=re.compile(r'(?<![ऀ-ॿ])(?:'+pat+r')(?![क-ह])')
    occ=[k for k in ks if rx.search(B[k]['hi'])]
    marks=[]
    for k in ks:
      for m in re.finditer(r'\[\^(\w+)\]',B[k]['hi']):
        if F[f][m.group(1)].startswith('यहाँ “'+t) or F[f][m.group(1)].startswith(t+':'): marks.append(k)
    if occ and (not marks or marks[0]!=occ[0]): print(f[:2],t,'first=',occ[0],'marks=',marks,'n_occ_blocks=',len(occ))
