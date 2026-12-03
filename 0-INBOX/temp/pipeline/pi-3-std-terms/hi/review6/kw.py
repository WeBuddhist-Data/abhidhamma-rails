import json,sys,re
d=json.load(open('blocks.json',encoding='utf8'));B=d['blocks'];O=d['order']
r=re.compile(sys.argv[1]); key=sys.argv[2] if len(sys.argv)>2 else 'hi'; ctx=int(sys.argv[3]) if len(sys.argv)>3 else 25
n=0
for k in O:
  t=B[k][key]
  for m in r.finditer(t):
    n+=1
    if n<=40: print(k, B[k]['file'].split('-')[0], '…'+t[max(0,m.start()-ctx):m.end()+ctx]+'…')
print('TOTAL',n)
