"""show.py <book> <id> [id..]: Pāli and Thai pieces side by side"""
import sys; sys.path.insert(0,'0-INBOX/temp/pipeline/phrase-check/thai')
from thlib import *
n=sys.argv[1]; P=pali(f'1-SOURCES/Text/pi-{n}.md'); T={x[0]:x for x in thai(f'1-SOURCES/Translations/Thai/th-{n}-thai_tipitaka.md')}
for i in sys.argv[2:]:
    p=[y for k in T[i][1] for y in P[k]]; t=T[i][2]; print('##',i,len(p),len(t))
    for j in range(max(len(p),len(t))): print(j,'P',p[j] if j<len(p) else '-','\n   T',t[j] if j<len(t) else '-')
