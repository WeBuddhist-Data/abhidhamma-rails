import json,difflib,collections,re,sys
d=json.load(open('blocks.json',encoding='utf8'));B=d['blocks'];O=d['order']
C=collections.Counter(); ex={}
for k in O:
  a=B[k]['bk'].split(); b=B[k]['hi'].split()
  sm=difflib.SequenceMatcher(None,a,b,autojunk=False)
  for op,i1,i2,j1,j2 in sm.get_opcodes():
    if op=='equal': continue
    key=(' '.join(a[i1:i2]),' '.join(b[j1:j2]))
    C[key]+=1; ex.setdefault(key,k)
with open('wdiff.tsv','w',encoding='utf8') as f:
  for (x,y),n in C.most_common(): f.write('%d\t%s\t%s\t%s\n'%(n,ex[(x,y)],x,y))
print(len(C), sum(C.values()))
