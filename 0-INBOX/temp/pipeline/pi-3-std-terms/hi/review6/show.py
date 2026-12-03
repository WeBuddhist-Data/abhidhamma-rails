import json,sys
d=json.load(open('blocks.json',encoding='utf8'));B=d['blocks'];O=d['order']
args=sys.argv[1:]; nobk='-n' in args; args=[a for a in args if a!='-n']
ids=[]
for a in args:
  if ':' in a:
    s,e=a.split(':'); i=O.index(s); j=O.index(e); ids+=O[i:j+1]
  elif a.endswith('.md'): ids+=[k for k in O if B[k]['file']==a]
  else: ids.append(a)
for k in ids:
  b=B[k]; print('==',k,b['file'],'L%d'%b['hi_ln']); print('P:',b['pi'])
  if not nobk and b['bk']!=b['hi']: print('B:',b['bk'])
  print('H:',b['hi'])
