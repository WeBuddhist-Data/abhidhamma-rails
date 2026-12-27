"""Read only: moved 'inside' cuts, Pali / before / after. usage: moved.py 5|6 seed count [ids]"""
import json,sys,random; from check import *
b=sys.argv[1]; d='0-INBOX/temp/pipeline/phrase-check/burmese/trial/'
P,W,X=B(f'1-SOURCES/Text/pi-{b}.md'),B(T%b),B(d+f'pi-{b}.md')
L=[tuple(r) for r in json.load(open(d+f'pi-{b}.json')) if len(r)==3 and r[2]=='inside']
if len(sys.argv)>4: S=[r for r in L if r[0] in sys.argv[4].split(',')]
else: random.seed(int(sys.argv[2])); S=random.sample(L,int(sys.argv[3]))
def sh(p,j,n): return p[j][-n:].replace('\n',' / ')+' ‖ '+p[j+1][:n].replace('\n',' / ')
for i,j,_ in S:
    for k in (j,j-1):
        if 0<=k<len(P[i].p)-1 and W[i].p!=X[i].p: pass
    print(f'^{i} {j+1}\n P {sh(P[i].p,j,62)}\n - {sh(W[i].p,j,62)}\n + {sh(X[i].p,j,62)}')
