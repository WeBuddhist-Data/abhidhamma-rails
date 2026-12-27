import sys,collections; sys.path.insert(0,'0-INBOX/temp/pipeline/phrase-check/thai')
from thlib import *
n,k=sys.argv[1],int(sys.argv[2])
R={'5':[('start','Āmantā'),('start','Na hevaṃ'),('start','Ājānāhi'),('start','Hañci'),('start','No ce pana'),('start','tena vata re'),('start','no ca vata re'),('end','vata re vattabbe –$'),('start','Yaṃ tattha vadesi'),('end','Yaṃ tattha vadesi –$'),('start','no ca vattabbe'),('end','no ca vattabbe –$'),('end','micchā\\.?$'),('start','Tena hi'),('end','bhagavatā –( /)?$'),('start','Nanu'),('start','(Attheva|atthe)'),('end','suttantoti\\?$')],
'6':[('start','Āmantā'),('start','Natthi'),('start','No\\.'),('start','\\(Kha\\)'),('start','\\(Ka\\)'),('start','no ca '),('end','Āmantā\\.$')]}[n]
P=pali(f'1-SOURCES/Text/pi-{n}.md'); T=thai(f'1-SOURCES/Translations/Thai/th-{n}-thai_tipitaka.md')
c=collections.defaultdict(collections.Counter)
for i,e,t in T:
    p=[y for q in e for y in P[q]]
    if len(p)!=len(t): continue
    for j in range(len(p)-1):
        for s,r in R:
            if s=='start' and re.match(r,p[j+1]): c[s,r][re.sub(r'\[[๐-๙]+\]\s*','',t[j+1])[:22]]+=1
            if s=='end' and re.search(r,p[j]): c[s,r][t[j][-24:]]+=1
for x in R: print(x,sum(c[x].values())); [print('    ',m,repr(s)) for s,m in c[x].most_common(k)]
