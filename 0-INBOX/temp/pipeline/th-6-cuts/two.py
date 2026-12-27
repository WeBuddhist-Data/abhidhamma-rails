import sys,re; ids=sys.argv[1:]; sys.path.insert(0,'0-INBOX/temp/pipeline/phrase-check/thai'); sys.argv=['x','6']
from check import *
P=pali('1-SOURCES/Text/pi-6.md'); T={i:(e,b) for i,e,b in rawpieces('1-SOURCES/Translations/Thai/th-6-thai_tipitaka.md')}; O=list(T)
s=lambda x:x if len(x)<190 else x[:95]+' … '+x[-90:]
for q in ids:
    k=O.index(q)
    print('######',q)
    for i in O[k-1:k+1]:
        print('--',i); [print('   P',s(l)) for l in ' | '.join(P[i]).split(' / ')]; [print('   T',s(l)) for l in T[i][1].replace(' ↩️','|').split('\n')]
