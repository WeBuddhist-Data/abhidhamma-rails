import json,re,csv
d=json.load(open('blocks.json',encoding='utf8'));B=d['blocks'];O=d['order']
rows=list(csv.DictReader(open('../../brackets.tsv',encoding='utf8'),delimiter='\t'))
def pstem(p):
  p=p.lower(); return p[:-1] if p[-1] in 'aāiīuū' else p
files=[]; [files.append(B[k]['file']) for k in O if B[k]['file'] not in files]
out=[]
for r in rows:
  t=r['term_hi']; br=r['bracket_hi']; inner=br[br.find('(')+1:br.rfind(')')] if '(' in br else None
  if not inner: continue
  ps=pstem(r['pali'])
  for f in files:
    ks=[k for k in O if B[k]['file']==f]
    first=None
    for k in ks:
      h=B[k]['hi']
      if h.startswith('#'): continue
      if re.search(r'(?<![ऀ-ॿ])'+re.escape(t),h) or ('('+inner+')') in h:
        first=k;break
    brs=[k for k in ks if '('+inner+')' in B[k]['hi']]
    for k in brs:
      if ps not in B[k]['pi'].lower(): out.append('NOPALI %s %s %s'%(f[:2],k,br))
      if B[k]['hi'].count('('+inner+')')>1: out.append('DOUBLE %s %s %s'%(f[:2],k,br))
    if len(brs)>1: out.append('MULTI %s %s %s'%(f[:2],br,brs))
    if first and (not brs or brs[0]!=first):
      out.append('FIRST %s %s first=%s br=%s pali_has=%s'%(f[:2],br,first,brs[:1],ps in B[first]['pi'].lower()))
print('\n'.join(out))
