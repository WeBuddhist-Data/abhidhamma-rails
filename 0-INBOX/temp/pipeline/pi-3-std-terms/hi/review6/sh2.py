import json,sys
d=json.load(open('blocks.json',encoding='utf8'));B=d['blocks'];O=d['order']
a,b=sys.argv[1],sys.argv[2]; n=int(sys.argv[3]) if len(sys.argv)>3 else 350
for k in O[O.index(a):O.index(b)+1]:
  x=B[k]
  def c(s): return s if len(s)<=2*n else s[:n]+' [...] '+s[-n:]
  print('==',k); print('P:',c(x['pi'])); print('H:',c(x['hi']))
