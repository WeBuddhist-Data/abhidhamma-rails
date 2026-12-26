"""Read only: at the 86 moved «(Kha) … vā | pana» cuts, where does each pi-6 translation have that question?"""
import re,collections
def blocks(f):
    d={}
    for p in open(f,encoding='utf-8').read().replace('\r\n','\n').split('\n\n'):
        m=re.search(r' \^(6-[\w-]+)\s*$',p)
        if m and not p.startswith('#'): d[m[1]]=[re.sub(r'\[\^\w+\]','',x).strip() for x in re.sub(r'!\[\[.*?\]\]\n?','',p[:m.start()]).split('↩️')]
    return d
R=blocks('1-SOURCES/Text/pi-6.md'); B=blocks('0-INBOX/temp/pipeline/pi-6-subtitle/before/pi-6.md'); T='3-TRANSFORMATIONS/Translations/'
C=[(i,k) for i in R for k,(x,y) in enumerate(zip(R[i],B[i])) if k+1<len(R[i]) and x!=y and y.endswith(' vā') and B[i][k+1].startswith('pana')]
lab=[(i,k) for i,k in C if R[i][k+1].startswith('(Kha)')]; print('cuts',len(C),'with a (Kha) label',len(lab))
F={'english':('en-Contemporary-English','b'),'russian':('ru-Contemporary-Russian','бb'),'hindi':('hi-Contemporary-Hindi','ख'),'marathi':('mr-Contemporary-Marathi','ख'),'burmese':('my-Contemporary-Burmese','ခ'),'vietnamese':('vi-Contemporary-Vietnamese','b'),'bengali':('bn-Contemporary-Bengali','খ')}
for l,(d,ch) in F.items():
    D=blocks(f'{T}{d}-Abhidhamma/pi-6-{l}-plain.md'); c=collections.Counter(); ex=[]
    for i,k in lab:
        j=sum(p.count('(Kha)') for p in R[i][:k+1]); p=[(n,m.start()) for n,x in enumerate(D[i]) for m in re.finditer(r'\(['+ch+r']\)',x)]
        if j>=len(p): c['label not found']+=1; continue
        n,o=p[j]
        g='starts the next piece' if (n,o)==(k+1,0) else 'inside the piece before' if n==k else f'elsewhere ({n-k:+d})'; c[g]+=1
        if n==k and len(ex)<1: ex.append((i,len(D[i][n][:o]),len(D[i][n][o:]),len(D[i][k+1])))
    print(l,dict(c),'e.g. (block, before, question, next piece)',ex)
i='6-3-18'; k=next(k for j,k in lab if j==i)
E=blocks(T+'en-Contemporary-English-Abhidhamma/pi-6-english-plain.md')
for n in range(max(0,k-1),k+3): print(n,'PI',R[i][n].replace('\n',' / ') if n<len(R[i]) else '','\n   EN',E[i][n].replace('\n',' / ') if n<len(E[i]) else '')
