"""Read only. check.py <5|6> [examples per rule] [seed]
Cuts of the Thai at a fixed Pāli phrase that do not stand at the Thai one.
Set A: blocks with as many pieces as the Pāli, from the main file. Set B: the other blocks, through the piece links of the subtitle copy.
Thai is compared with every space removed (the PDF has stray ones), and without paragraph numbers and speaker labels."""
import sys,collections,random; sys.path.insert(0,'0-INBOX/temp/pipeline/phrase-check/thai')
from thlib import *
def rawpieces(f):
    out=[]; emb=[]; t=rd(f); t=t[t.index('\n---',4)+4:]
    for p in t.split('\n\n'):
        if not p.strip() or p.lstrip().startswith('#'): continue
        emb+=EMB.findall(p); body=EMB.sub('',p).strip()
        if not body: continue
        m=ID.search(' '+body); out.append((m[1],emb,ID.sub('',body))); emb=[]
    return out
LAB=r'(\*\*.*?\*\*/)*(\[[๐-๙]+\]/?)*((สกวาที|ปรวาที|ส\.|ป\.)/?)?'
def nz(x): # spaces out, paragraph number and speaker label off the front
    x=re.sub(r'\[\^\w+\]','',x); x=re.sub(r'\n','/',x.strip()); x=re.sub(r'\s+','',x); return re.sub('^'+LAB,'',x)
YES='ถูกแล้ว'; NOT='ไม่(พึง|ควร)กล่าว(ว่า)?(อย่าง|ดัง)นั้น'; PE='(ฯลฯ|\\.|,)*'
RU={'5':[('Āmantā starts',None,r'Āmantā',None,YES),('Āmantā ends',r'Āmantā\.$',None,YES+PE+'$',None),
('Na hevaṃ vattabbe starts',None,r'Na hevaṃ',None,NOT),('Na hevaṃ vattabbe ends',r'[Nn]a hevaṃ vattabbe\.?\s?(…pe…\.?)?$',None,NOT+PE+'$',None),
('Ājānāhi starts',None,r'Ājānāhi',None,'ท่านจงรับรู้'),('Hañci starts',None,r'Hañci',None,'(ก็หรือ)?(หาก|ถ้า)'),
('tena vata re starts',None,r'tena vata re',None,'ด้วยเหตุนั้น'),('no ca vata re starts',None,r'no ca vata re',None,'ก็(ต้องไม่|ไม่ต้อง)'),
('vata re vattabbe – ends',r'vata re vattabbe –$',None,'ต้อง(ไม่)?กล่าว(ว่า)?$',None),
('Yaṃ tattha vadesi starts',None,r'Yaṃ tattha vadesi',None,'ที่ท่านกล่าว'),('Yaṃ tattha vadesi – ends',r'Yaṃ tattha vadesi –$',None,'ในปัญหานั้นว่า$',None),
('no ca vattabbe – ends',r'no ca vattabbe –$',None,'แต่ไม่พึงกล่าว(ว่า)?$',None),('micchā ends',r'micchā\.?$',None,'ผิด[,.]?$',None),
('No ce pana starts',None,r'No ce pana',None,'แต่ถ้า'),('Tena hi starts',None,r'Tena hi',None,'ถ้าอย่างนั้น'),
('vuttaṃ bhagavatā – ends',r'vuttaṃ bhagavatā –( /)?$',None,'ตรัส(ไว้)?ว่า$',None),
('Attheva suttantoti starts',None,r'(Attheva|atthe)',None,'(ดังนี้)?เป็น(พระ)?สูตร'),('suttantoti ends',r'suttantoti\?$',None,r'หรือ\??$',None),
('Nanu starts (after a full sentence)',None,r'Nanu','@END',None),
('question ends',r'\?$',None,'@Q',None),('other sentence ends',r'(?<!Āmantā)(?<!micchā)[^?…–]\.$',None,'@END',None)],
'6':[('Āmantā starts',None,r'Āmantā',None,YES),('Āmantā ends',r'Āmantā\.$',None,YES+PE+'$',None),
('Natthi starts',None,r'Natthi\.',None,'ไม่มี'),('Natthi ends',r'Natthi\.$',None,'ไม่มี'+PE+'$',None),
('No starts',None,r'No\.',None,'หามิได้'),('No ends',r'(^|[?/]\s*)No\.$',None,'หามิได้'+PE+'$',None),
('(Kha) starts',None,r'\(Kha\)','@KHA',None),('(Ka) starts',None,r'\(Ka\)','@KHA',None),
('question ends',r'\?$',None,'@Q',None),('no ca starts',None,r'no ca ',None,'แต่'),('"no ca …" sentence ends',r'(^|[\s/])no ca (?:(?!vattabb)[^.?/])*\.$',None,'@NOCA',None),('other sentence ends',r'(?<!Āmantā)(?<!Natthi)(?<! No)[^?…]\.$',None,'@END',None)]}[sys.argv[1]]
ANS='(ถูกแล้ว|ไม่มี(?=[./ฯ]|$)|หามิได้)'
def ended(raw,z): # Thai sentence end: the cut stands at a line end, or after ก็หาไม่ / . ? , / ฯลฯ / หรือ
    return raw.endswith('\n') or bool(re.search(r'(หาไม่|[.?,]|ฯลฯ|หรือ|เป็นไฉน|ดังนี้|จบ)$',z))
def load(n):
    P=pali(f'1-SOURCES/Text/pi-{n}.md'); d=f'1-SOURCES/Translations/Thai/th-{n}-thai_tipitaka'
    A=[];rest=[]
    for i,e,b in rawpieces(d+'.md'):
        p=[y for q in e for y in P[q]]; t=[]
        for x in b.split(M): t.append(x)
        raw=[(x.rstrip(' ')+('\n' if k+1<len(t) and re.match(r' *\n',t[k+1]) else '')) for k,x in enumerate(t)]
        (A.append((i,p,raw)) if len(p)==len(raw) else rest.append((i,e,p,raw)))
    # B: groups of copy pieces per Pāli piece
    SP={}
    for i,p in pali(f'1-SOURCES/Text/pi-{n}-subtitle.md').items(): SP[i]=p[0]
    C=collections.defaultdict(list); R={i for i,*_ in rest}
    for i,e,b in rawpieces(d+'-subtitle.md'):
        m=re.sub(r'[a-z]+$','',i); C[m if m in R else i].append((e,b))
    Bs=[];lost=[]
    for i,e,p,raw in rest:
        c=C.get(i,[])
        if [nz(x) for _,x in c]!=[nz(x) for x in raw]: lost.append((i,len(p),len(raw),len(c))); continue
        g=[]
        for (l,_),r in zip(c,raw):
            if g and g[-1][0][-1] in l: g[-1][0].extend(q for q in l if q not in g[-1][0]); g[-1][1].append(r)
            else: g.append((list(l),[r]))
        Bs.append((i,[' '.join(SP[x] for x in l) for l,_ in g],[''.join(r) for _,r in g],[l for l,_ in g],len(p)))
    return A,Bs,lost,rest
def judge(p,raw,j):
    """list of (rule, off?)"""
    a,b=nz(raw[j]),nz(raw[j+1]); o=[]
    for n,pl,pr,tl,tr in RU:
        if (pl and re.search(pl,p[j])) or (pr and re.match(pr,p[j+1])):
            if tl=='@END': ok=ended(raw[j],a) or a.endswith('ยังไม่ละแล้ว') or bool(re.match('(ที่ท่านกล่าว|(ดังนี้)?เป็น(พระ)?สูตร|แต่ถ้า|หรือว่า|(ก็หรือ)?หาก)',b))
            elif tl in('@Q','@KHA'): ok=(ended(raw[j],a) or b.startswith('หรือว่า')) and not re.match(ANS,b) if tl=='@KHA' else ended(raw[j],a) or bool(re.match('('+ANS+'|'+NOT+')',b))
            elif tl=='@NOCA': ok=bool(re.search('(หาไม่|มิได้|ไม่ใช่)[.]?$',a)) or (raw[j].endswith('\n') and not re.match(r'.{0,90}?หาไม่',b))
            else: ok=(tl and re.search(tl,a)) or (tr and re.match(tr,b))
            o.append((n,not ok))
    if any(n.startswith('"no ca') for n,_ in o): o=[x for x in o if not x[0].startswith('other')]
    return o
def sweep(S):
    t=collections.Counter(); b=collections.defaultdict(list); cuts=0
    for x in S:
        for j in range(len(x[1])-1):
            r=judge(x[1],x[2],j); cuts+=bool(r)
            for n,off in r:
                t[n]+=1
                if off: b[n].append((x[0],j))
    return t,b,cuts
def show(x,j,w=95):
    f=lambda s:s.replace('\n',' / ')
    return f"^{x[0]} piece {j}\n   P …{f(x[1][j])[-w:]} ‖ {f(x[1][j+1])[:w]}\n   T …{f(x[2][j]).strip()[-w:]} ‖ {f(x[2][j+1]).strip()[:w]}"
if __name__=='__main__':
    N=int(sys.argv[2]) if len(sys.argv)>2 else 0; random.seed(int(sys.argv[3]) if len(sys.argv)>3 else 1)
    A,Bs,lost,rest=load(sys.argv[1])
    print('A blocks',len(A),'cuts',sum(len(x[1])-1 for x in A),'| uneven blocks',len(rest),'their Pāli cuts',sum(len(x[2])-1 for x in rest),'compared through the copy',len(Bs),'cuts',sum(len(x[1])-1 for x in Bs),'not possible',len(lost),lost[:5])
    for nm,S in (('A',A),('B',Bs)):
        t,b,c=sweep(S); D={x[0]:x for x in S}; F={y for v in b.values() for y in v}
        print(f'\n=== {nm}: cuts at a phrase {c}, flagged {len(F)} in {len({i for i,_ in F})} blocks')
        for r in RU:
            n=r[0]; print(f'{n}: {len(b[n])} of {t[n]}')
            for i,j in random.sample(b[n],min(N,len(b[n]))): print(show(D[i],j))
