import json,re
d=json.load(open('blocks.json',encoding='utf8'));B=d['blocks'];O=d['order']
bad=0;tot=0
for k in O:
  for pl,hl in zip(B[k]['pi'].split('\n'),B[k]['hi'].split('\n')):
    ps=[x for x in re.split(r'(?<=[?.;])\s+',pl) if x.strip()]; hs=[x for x in re.split(r'(?<=[?।;])\s+',hl) if x.strip()]
    if len(ps)!=len(hs): continue
    for p,h in zip(ps,hs):
      m=re.search(r'(saṅgahit|sampayutt|vippayutt)(o|aṃ|āni|ā)(?:ti)?[?.;]?$',p.strip())
      if not m: continue
      e=m.group(2); hv=re.search(r'(है|हैं)[?।;]?$',h.strip())
      if not hv: continue
      tot+=1
      if (e in('o','aṃ') and hv.group(1)=='हैं') or (e=='āni' and hv.group(1)=='है'):
        bad+=1; print(k,e,hv.group(1),'|',p[:80],'|',h[:90])
print('checked',tot,'bad',bad)
