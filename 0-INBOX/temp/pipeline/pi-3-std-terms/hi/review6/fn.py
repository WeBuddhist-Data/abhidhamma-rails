import json,re
d=json.load(open('blocks.json',encoding='utf8'));B=d['blocks'];O=d['order'];F=d['fn']['hi']
seen={}
for k in O:
  b=B[k]
  for m in re.finditer(r'\[\^(\w+)\]',b['hi']):
    n=m.group(1); fdef=F.get(b['file'],{}).get(n)
    w=b['hi'][max(0,m.start()-30):m.start()]
    print(b['file'][:2],k,n,'…'+w.replace('\n',' / '),'| def:',(fdef or 'MISSING')[:25])
    seen.setdefault(b['file'],[]).append(n)
for f,defs in F.items():
  for n in defs:
    if n not in seen.get(f,[]): print('UNUSED def',f,n)
