"""Read only: at the moved pi-7 cuts that now stand at a line break, where is the same line break in each translation?"""
import re,collections,glob
def blocks(f):
    d={}
    for p in open(f,encoding='utf-8').read().replace('\r\n','\n').split('\n\n'):
        m=re.search(r' \^(7-[\w-]+)\s*$',p)
        if m and not p.startswith('#'): d[m[1]]=re.sub(r'!\[\[.*?\]\]\n?','',p[:m.start()]).strip()
    return d
def info(t):  # line breaks: (piece index, stands at a cut)
    q=t.split('↩️'); r=[]
    for n,x in enumerate(q):
        y=x.strip(' ')
        for m in re.finditer('\n',y): r.append((n,m.start()==0,m.end()==len(y)))
    return q,r
R=blocks('1-SOURCES/Text/pi-7.md'); B=blocks('0-INBOX/temp/pipeline/pi-7-subtitle/before/pi-7.md'); C=[]
for i in R:
    if R[i]==B[i]: continue
    q,r=info(R[i]); q0,_=info(B[i])
    for j,(n,at,_) in enumerate(r):
        if at and q0[n].strip()!=q[n].strip() and len(q0[n-1].strip())>len(q[n-1].strip()): C.append((i,j,n,len(r)))
print('moved cuts at a line break',len(C))
for l in 'bengali burmese english hindi marathi'.split():
    D=blocks(glob.glob(f'3-TRANSFORMATIONS/Translations/*/pi-7-{l}-plain.md')[0]); c=collections.Counter()
    for i,j,n,N in C:
        _,r=info(D[i])
        if len(r)!=N: c['other number of lines']+=1; continue
        a,at,en=r[j]; c['at the cut' if (a==n and at) or (a==n-1 and en) else 'inside the piece before' if a==n-1 else 'elsewhere']+=1
    print(l,dict(c))
