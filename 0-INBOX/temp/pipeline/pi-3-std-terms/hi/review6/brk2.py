import json,re,csv
d=json.load(open('blocks.json',encoding='utf8'));B=d['blocks'];O=d['order']
rows=list(csv.DictReader(open('../../brackets.tsv',encoding='utf8'),delimiter='\t'))
def pstem(p):
  p=p.lower(); return p[:-1] if p[-1] in 'aāiīuū' else p
files=[]; [files.append(B[k]['file']) for k in O if B[k]['file'] not in files]
for r in rows:
  br=r['bracket_hi']; inner=br[br.find('(')+1:br.rfind(')')]
  ps=pstem(r['pali']); rx=re.compile(r'(?<![a-zāīūṃṅñṭḍṇḷ])'+re.escape(ps)+r'[a-zāīūṃṅñṭḍṇḷ]{0,5}(?![a-zāīūṃṅñṭḍṇḷ])')
  for f in files:
    ks=[k for k in O if B[k]['file']==f and not B[k]['hi'].startswith('#')]
    first=next((k for k in ks if rx.search(B[k]['pi'].lower())),None)
    brs=[k for k in ks if '('+inner+')' in B[k]['hi']]
    if first and (not brs or brs[0]!=first):
      print(f[:2],br,'bare-first=',first,'br=',brs[:2])
    for k in brs:
      if not rx.search(B[k]['pi'].lower()): print(f[:2],br,'BR-NOT-BARE',k)
