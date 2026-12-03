import json,sys,re
d=json.load(open('blocks.json',encoding='utf8'));B=d['blocks'];O=d['order']
pr=re.compile(sys.argv[1]); hr=re.compile(sys.argv[2]); key=sys.argv[3] if len(sys.argv)>3 else 'hi'
tp=th=0; bad=[]
for k in O:
  b=B[k]; p=len(pr.findall(b['pi'])); h=len(hr.findall(b[key])); tp+=p; th+=h
  if p!=h: bad.append('%s(%s:%d/%d)'%(k,b['file'].split('-')[0],p,h))
print('pali',tp,key,th,'mismatch blocks',len(bad)); print(' '.join(bad[:60]))
