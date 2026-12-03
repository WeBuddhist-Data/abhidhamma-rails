import re,json
R='/Users/lobsangtseten/Desktop/Abhidhamma-rails/abhidhamma-rails/AI_translation/'
P=[l for l in open(R+'pali/pi-1_split_chapters/1-matika.md',encoding='utf8') if l.startswith('(')]
H=[l for l in open(R+'hindi/pi-1-hindi-plain-rails_split_chapters/1-matika.md',encoding='utf8') if l.startswith('(')]
print(len(P),len(H))
def np(s): s=re.sub(r'^\([^)]*\)\s*','',s); s=re.sub(r'\s*\^[\w-]+\s*$','',s); s=re.sub(r'\[[^\]]*\]','',s); return re.sub(r'[.\s]+$','',s).strip().lower()
def nh(s): s=re.sub(r'^\([^)]*\)\s*','',s); s=re.sub(r'\s*\^[\w-]+\s*$','',s); s=re.sub(r'\[\^\w+\]','',s); s=re.sub(r'\[[^\]]*\]','',s); s=re.sub(r'\s*\([^)]*\)','',s); return re.sub(r'[।.\s]+$','',s).strip()
M={}
for p,h in zip(P,H): M[np(p)]=nh(h)
d=json.load(open('blocks.json',encoding='utf8'));B=d['blocks'];O=d['order']
i=O.index('3-77'); j=O.index('3-170')
same=diff=nf=0
for k in O[i:j+1]:
  ps=[s.strip() for s in re.split(r'…(?:pe…)?',B[k]['pi'].split('\n')[0]) if s.strip()]
  hs=[s.strip() for s in re.split(r'…(?:पे०…)?',B[k]['hi'].split('\n')[0]) if s.strip()]
  if len(ps)!=len(hs): print('SEGCOUNT',k,len(ps),len(hs)); continue
  for p,h in zip(ps,hs):
    m=re.match(r'(.*?\bdhammā)\b',p)
    if not m: continue
    pt=re.sub(r'\[[^\]]*\]','',m.group(1)).strip().lower(); pt=re.sub(r'\s+',' ',pt)
    ht=re.sub(r'\[\^\w+\]','',h); ht=re.sub(r'\[[^\]]*\]','',ht); ht=re.sub(r'\s*\([^)]*\)','',ht)
    ht=re.split(r' धम्म\b',ht)[0]+' धम्म'
    ht=re.sub(r'\s+',' ',ht).strip()
    if pt not in M: nf+=1; print('NOTFOUND',k,pt,'|',ht); continue
    ref=M[pt]
    if ref.rstrip('।')==ht: same+=1
    else: diff+=1; print('DIFF',k,pt,'\n   pi1:',ref,'\n   pi3:',ht)
print('same',same,'diff',diff,'notfound',nf)
