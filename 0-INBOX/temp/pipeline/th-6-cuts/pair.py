"""pair.py a b ... : per block, first/last lines of the Pali and Thai (new main.md)"""
import re,sys
rd=lambda f:open(f,encoding='utf8').read().replace('\r\n','\n').replace(' ↩️','')
def bl(f):
    d={}
    for q in rd(f).split('\n---\n',1)[1].split('\n\n'):
        m=re.search(r' \^(6-[\d-]+)$',q)
        if m and q[0] not in '#!': d[m[1]]=q[:m.start()].split('\n')
    return d
P,T=bl('1-SOURCES/Text/pi-6.md'),bl('0-INBOX/temp/pipeline/th-6-cuts/main.md'); n=int(sys.argv[1])
s=lambda l:l if len(l)<150 else l[:85]+' … '+l[-55:]
for i in sys.argv[2:]:
    print('##',i)
    for k,L in (('P',P[i]),('T',T[i])): print(*('  '+k+' '+s(x) for x in (L if len(L)<=2*n else L[:n]+['...']+L[-n:])),sep='\n')
