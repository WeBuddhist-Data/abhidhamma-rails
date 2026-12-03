import json,sys
d=json.load(open('blocks.json',encoding='utf8'));B=d['blocks'];O=d['order']
a,b=sys.argv[1],sys.argv[2]; n=int(sys.argv[3])
for k in O[O.index(a):O.index(b)+1]:
  x=B[k]; p=x['pi']; h=x['hi']
  print('==',k,'| P…',p[-n:].replace('\n',' / ')); print('   H…',h[-int(n*1.3):].replace('\n',' / '))
