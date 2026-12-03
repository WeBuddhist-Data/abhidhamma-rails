import re, json, os
R='/Users/lobsangtseten/Desktop/Abhidhamma-rails/abhidhamma-rails/'
D={'hi':R+'AI_translation/hindi/pi-3-hindi-plain-rails_split_chapters/',
   'bk':R+'0-INBOX/temp/pipeline/pi-3-std-terms/backup-hi-text/pi-3-hindi-plain-rails_split_chapters/',
   'pi':R+'AI_translation/pali/pi-3_split_chapters/'}
FILES=['preamble.md']+sorted([f for f in os.listdir(D['hi']) if f[0].isdigit()],key=lambda f:int(f.split('-')[0]))
idre=re.compile(r'\s\^([\w-]+)\s*$')
out={'order':[],'blocks':{},'fn':{}}
for f in FILES:
  for k,d in D.items():
    lines=open(d+f,encoding='utf8').read().split('\n'); pend=[]; start=None
    for i,l in enumerate(lines):
      m=re.match(r'^\[\^(\w+)\]:\s*(.*)',l)
      if m:
        out['fn'].setdefault(k,{}).setdefault(f,{})[m.group(1)]=m.group(2); continue
      if not l.strip() or l.strip()=='---': continue
      m=idre.search(l)
      if not m:
        if start is None: start=i+1
        pend.append(l); continue
      bid=m.group(1)
      b=out['blocks'].setdefault(bid,{'file':f})
      if k=='hi': out['order'].append(bid)
      b[k]='\n'.join(pend+[l[:m.start()]]); b[k+'_ln']=start or i+1; pend=[]; start=None
    if pend: print('dangling',k,f,len(pend))
json.dump(out,open('blocks.json','w',encoding='utf8'),ensure_ascii=False)
B=out['blocks']
print(len(out['order']), sum(1 for b in B.values() if b['pi'].count('\n')!=b['hi'].count('\n') or b['bk'].count('\n')!=b['hi'].count('\n')))
