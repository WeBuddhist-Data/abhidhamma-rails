import json,re,csv
d=json.load(open('blocks.json',encoding='utf8'));B=d['blocks'];O=d['order']
rows=list(csv.DictReader(open('../../brackets.tsv',encoding='utf8'),delimiter='\t'))
def pstem(p):
  p=p.lower(); return p[:-1] if p[-1] in 'aāiīuū' else p
files=[]; [files.append(B[k]['file']) for k in O if B[k]['file'] not in files]
DV='ऀ-ॿ'
for r in rows:
  t=r['term_hi'];br=r['bracket_hi']; inner=br[br.find('(')+1:br.rfind(')')]
  ps=pstem(r['pali'])
  rx=re.compile(r'(?<![-'+DV+'])'+re.escape(t)+r'(?![-क-हक़-य़])')
  for f in files:
    ks=[k for k in O if B[k]['file']==f and not B[k]['hi'].startswith('#')]
    first=next((k for k in ks if rx.search(B[k]['hi'].replace(br,t))),None)
    brs=[k for k in ks if '('+inner+')' in B[k]['hi']]
    if first and (not brs or brs[0]!=first):
      print(f[:2],br,'first=',first,'br=',brs[:2],'pali_has=',ps in B[first]['pi'].lower())
