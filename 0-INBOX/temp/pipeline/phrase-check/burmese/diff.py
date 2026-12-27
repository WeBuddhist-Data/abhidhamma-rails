"""Read only: cuts whose place differs between trial/prev-N.md and trial/pi-N.md. usage: diff.py 5|6 max"""
import sys,random; from check import *
b=sys.argv[1]; d='0-INBOX/temp/pipeline/phrase-check/burmese/trial/'; P,U,V=B(f'1-SOURCES/Text/pi-{b}.md'),B(d+f'prev-{b}.md'),B(d+f'pi-{b}.md'); L=[]
pos=lambda p:[len(re.sub(r'\s','',''.join(p[:k+1]))) for k in range(len(p)-1)]
for i in P:
    if i in U and U[i].p!=V[i].p: L+=[(i,j) for j,(a,c) in enumerate(zip(pos(U[i].p),pos(V[i].p))) if a!=c]
print(b,'differ',len(L)); random.seed(3); sh=lambda p,j,n:p[j][-n:].replace('\n',' / ')+' ‖ '+p[j+1][:n].replace('\n',' / ')
for i,j in sorted(random.sample(L,min(len(L),int(sys.argv[2])))): print(f'^{i} {j+1}\n P {sh(P[i].p,j,55)}\n - {sh(U[i].p,j,55)}\n + {sh(V[i].p,j,55)}')
