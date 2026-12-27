"""does the first question of each Thai block name the same things as the first question of its Pali block?"""
import sys; sys.path.insert(0,'0-INBOX/temp/pipeline/th-6-cuts'); from recheck import *; from quest import *
P=pali('1-SOURCES/Text/pi-6.md'); T=rawpieces(TH+'.md'); K=[t[0] for t in TM]
for n,(i,e,b) in enumerate(T):
    p=' '.join(P[e[0]]); t=b.replace('↩️','')
    qp=re.search(r'^[^?]*\?',p); l=[x for x in t.split('\n') if x.strip()]
    if not qp or not l: continue
    x,y=tmask(qp[0][-160:],0)&KEY,tmask(l[0],1)&KEY
    if x and y and x!=y and ((x&~y) and (y&~x)): print(i,'|',qp[0][:110],'|',re.sub(r'\s+','',l[0])[:90])
