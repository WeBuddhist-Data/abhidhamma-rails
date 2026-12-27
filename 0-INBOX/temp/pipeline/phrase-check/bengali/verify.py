import sys,subprocess; sys.path.insert(0,'0-INBOX/temp/pipeline/phrase-check/bengali')
from move import *
import unicodedata
w=lambda x:sum(1 for ch in re.sub(r'\[\^\w+\]','',x) if not unicodedata.combining(ch) and unicodedata.category(ch) not in('Mn','Mc','Cf') and not ch.isspace())
for n in (5,6):
    f=T%n; a=subprocess.run(['git','show','HEAD:'+f],capture_output=True).stdout.replace(b'\r\n',b'\n'); raw=open(f,'rb').read(); assert raw.count(b'\n')==raw.count(b'\r\n'); b=raw.replace(b'\r\n',b'\n'); m=MK.encode()
    print(n,'same without marks',a.replace(m,b'')==b.replace(m,b''),'marks',a.count(m),b.count(m),'CRLF',a.count(b'\r\n')==b.count(b'\r\n'))
    A=a.decode().replace('\r\n','\n').split('\n\n'); Bn=b.decode().replace('\r\n','\n').split('\n\n'); R={}
    for p in open(PI%n,encoding='utf-8').read().split('\n\n'):
        q=IDL.search(p)
        if q and M in p and p[0]!='#': R[q[1]]=p.count(M)
    ch=mv=0; mism=[]; tiny=[]; odd=[]; la=[]; lb=[]
    for x,y in zip(A,Bn):
        q=IDL.search(y)
        if not q or M not in y: assert x==y or M in x; continue
        if y.count(M)!=R.get(q[1]): mism.append(q[1])
        if x==y: continue
        ch+=1; s,c=off(body(y)[1]); _,o=off(body(x)[1]); mv+=sum(u!=v for u,v in zip(c,o))
        pcs=[s[i:j] for i,j in zip([0]+c,c+[len(s)])]; old=[s[i:j] for i,j in zip([0]+o,o+[len(s)])]
        la+=[(w(z)) for z in old]; lb+=[(w(z),q[1]) for z in pcs]
        tiny+=[(q[1],z.strip()) for z in pcs if w(z)<=4]; tail=[(q[1],s[t-10:t+8]) for t in c if re.match(r'\s*[,;:।?!…”’)\]]',s[t:]) or re.match(r'\s*\[\^',s[t:])]; odd+=tail
    print('  blocks changed',ch,'cuts moved',mv,'counts unlike the Pali',mism,'tiny',tiny,'before a mark/footnote',odd[:5]); print('  longest pieces before',sorted(la)[-6:],'after',sorted(lb)[-6:])
