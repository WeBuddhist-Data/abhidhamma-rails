"""Read only: Pāli cuts at a fixed phrase or sentence end against the place of the same cut in the Burmese.
The n-th time a phrase stands in a block is compared with the n-th time its Burmese stands there; sentence ends are compared by line and sentence number.
usage: check.py 5|6 [examples per rule] [ok]"""
import re,sys,collections; sys.path[:0]=['0-INBOX/temp/pipeline/prod-check','0-INBOX/temp/pipeline/phrase-check/burmese']
from phrases import rd; from variants import T,ID
SK=' \n"\'‘’“”'
class S:
    def __init__(s,raw):
        s.raw=raw; s.cuts=[]; out=''
        for k,p in enumerate(re.split(r' *↩️ *',raw)): # one space back where the mark stood, none at a line end
            if k: s.cuts.append(len(out)); out+='' if p[:1]=='\n' or out[-1:]=='\n' else ' '
            out+=p
        s.t=out; s.c=[0]
        for ch in out: s.c.append(s.c[-1]+(ch not in SK))
        s.cc=[s.c[o] for o in s.cuts]; s.p=[x.strip().replace('\n',' / ') for x in raw.split('↩️')]
def B(f): return {ID.search(p)[1]:S(re.sub(r'\[\^\w+\]','',re.sub(r'!\[\[.*?\]\]\n','',ID.sub('',p))).strip()) for p in rd(f).split('\n\n') if ID.search(p) and '↩️' in p and p[0]!='#'}
AM='ဟုတ်ပါသည်'; NH='ဤသို့ မဆိုသင့်ပါ'
A={'5':[('Āmantā starts','s',r'Āmantā',AM),('Āmantā ends','e',r'Āmantā\.',AM+'။'),
('Na hevaṃ vattabbe starts','s',r'Na hevaṃ vattabbe',NH),('Na hevaṃ vattabbe ends','e',r'Na hevaṃ vattabbe\.?(?:…pe…)?\.?',NH+'…?။?'),
('Ājānāhi niggahaṃ / paṭikammaṃ starts','s',r'Ājānāhi',r'(?:ပြန်လှန် )?ချေပချက်ကို လက်ခံလော့'),
('Hañci starts','s',r'[Hh]añci',r'(?:သို့မဟုတ် )?(?<!တစ်ဖန် )အကယ်၍'),('No ce pana starts','s',r'No ce pana',r'တစ်ဖန် အကယ်၍'),
('tena vata re vattabbe starts','s',r'tena vata re vattabbe',r'ထို့ကြောင့် အမှန်ပင် ဤသို့ ဆိုသင့်သည်'),('tena vata re vattabbe – ends','e',r'tena vata re vattabbe –',r'ထို့ကြောင့် အမှန်ပင် ဤသို့ ဆိုသင့်သည် –'),
('no ca vata re vattabbe starts','s',r'no ca vata re vattabbe',r'အမှန်ပင် ဤသို့လည်း မဆိုသင့်'),('no ca vata re vattabbe – ends','e',r'no ca vata re vattabbe –',r'အမှန်ပင် ဤသို့လည်း မဆိုသင့် –'),
('Yaṃ tattha vadesi starts','s',r'Yaṃ tattha vadesi',r'ထိုအရာ၌ သင်ပြောသော စကား'),('Yaṃ tattha vadesi – ends','e',r'Yaṃ tattha vadesi –',r'ထိုအရာ၌ သင်ပြောသော စကား –'),
('vattabbe kho – ends','e',r'[Vv]attabbe kho –?',r'(?<!အမှန်ပင် )ဤသို့ ဆိုသင့်သည် ?–?'),
('no ca vattabbe starts','s',r'no ca vattabbe',r'ဤသို့ကား မဆိုသင့်'),('no ca vattabbe – ends','e',r'no ca vattabbe –',r'ဤသို့ကား မဆိုသင့် –'),
('No ce pana vattabbe – ends','e',r'No ce pana vattabbe –',r'တစ်ဖန် အကယ်၍ ဤသို့ မဆိုသင့်လျှင် –'),
('Tena hi starts','s',r'\bTena hi\b',r'သို့ဖြစ်(?:လျှင်|၍)'),
('vuttaṃ bhagavatā – ends','e',r'vuttaṃ bhagavatā –',r'မြတ်စွာဘုရား ဤသို့ ဟော[^–]*?–'),
('Attheva suttantoti starts','s',r'Attheva suttant',r'ထိုသို့သော သုတ္တန် အမှန်ပင်'),
('micchā ends','e',r'micchā(?=[.…"])(?:…pe…)?\.?',r'(?:ဟူသည် မှားသည်|သင်၏ အမှား ဖြစ်သည်)[။…]?')],
'6':[('Āmantā starts','s',r'Āmantā',AM),('Āmantā ends','e',r'Āmantā\.',AM+r' ?…?။'),('Natthi starts','s',r'\bNatthi\.',r'(?<=[။ \n])မရှိပါ'),('No starts','s',r'\bNo\.',r'(?<=[။ \n])မဟုတ်ပါ'),
('Natthi ends','e',r'\bNatthi\.',r'(?<=[။ \n])မရှိပါ ?…?။'),('No ends','e',r'\bNo\.',r'(?<=[။ \n])မဟုတ်ပါ။'),('(Ka) / (Kha) starts','s',r'\((?:Ka|Kha)\)',r'\((?:က|ခ)\)'),('no ca starts','s',r', no ca ',r'၊ သို့သော်')]}
PE=re.compile(r'…pe…[.,]?'); ME=re.compile(r'…[။၊]?')
def lines(t):
    o=0
    for l in t.split('\n'): yield o,l; o+=len(l)+1
PS=re.compile(r'[?.!](?:["\'’”]+(?:ti)?)?(?=\s|$)'); BS=re.compile(r'(?:[။?](?:["\'’”]+)?(?=\s|$)|…$)')
def off(m,side,s,pat): # compact place of the phrase start (after a leading comma) or end
    if side=='e': return s.c[m.end()]
    return s.c[m.start()+(1 if m[0][0] in ',၊' else 0)]
def run(b):
    P,X=B(f'1-SOURCES/Text/pi-{b}.md'),B(T%b); tot=collections.Counter(); fl=collections.defaultdict(list); okl=collections.defaultdict(list); seen=set(); miss=collections.Counter(); ncut=0
    for i,p in P.items():
        x=X[i]; ncut+=len(p.cc); assert len(p.cc)==len(x.cc),i
        def cmp(n,want,got):
            for a,z in zip(want,got):
                for j in [j for j,c in enumerate(p.cc) if c==a]:
                    tot[n]+=1; seen.add((i,j)); (okl if x.cc[j]==z else fl)[n].append((i,j,x.cc[j]-z))
        def byline(n,u,v): # counts differ in the block: compare the lines whose counts agree
            la,lx=[s.c[o] for s in (p,) for o,_ in lines(s.t)]+[10**9],[x.c[o] for o,_ in lines(x.t)]+[10**9]
            if len(la)!=len(lx): miss[n]+=sum(c in u for c in p.cc); return
            for k in range(len(la)-1):
                e=lambda w,l:[z for z in w if (l[k]<z<=l[k+1] if n.endswith('ends') else l[k]<=z<l[k+1])]
                a,z=e(u,la),e(v,lx)
                if len(a)==len(z): cmp(n,a,z)
                else: miss[n]+=sum(c in a for c in p.cc)
        for n,sd,pp,bp in A[b]:
            u=[off(m,sd,p,pp) for m in re.finditer(pp,p.t)]; v=[off(m,sd,x,bp) for m in re.finditer(bp,x.t)]
            if len(u)==len(v): cmp(n,u,v); continue
            byline(n,u,v)
        la,lx=list(lines(p.t)),list(lines(x.t))
        if len(la)==len(lx):
            for (oa,a),(ox,y) in zip(la,lx):
                U=[(p.c[oa+m.end()],m[0][0]=='?') for m in PS.finditer(a)]; V=[x.c[ox+m.end()] for m in BS.finditer(y)]
                if len(U)!=len(V): miss['sentence ends']+=sum(c in [u for u,_ in U] for c in p.cc); continue
                for q,n in ((True,'question ends'),(False,'other sentence ends')):
                    cmp(n,[u for u,f in U if f==q],[v for v,(u,f) in zip(V,U) if f==q])
        u=[p.c[m.end()] for m in PE.finditer(p.t)]; v=[x.c[m.end()] for m in ME.finditer(x.t)]
        if len(u)==len(v): cmp('…pe… ends',u,v)
        else: byline('…pe… ends',u,v)
    return P,X,tot,fl,okl,seen,miss,ncut
def show(P,X,i,j,w=75): return f'^{i} cut {j+1}\n   P …{P[i].p[j][-w:]} ‖ {P[i].p[j+1][:w]}\n   B …{X[i].p[j][-w-25:]} ‖ {X[i].p[j+1][:w+25]}'
if __name__=='__main__':
    b=sys.argv[1]; N=int(sys.argv[2]) if len(sys.argv)>2 else 0; P,X,tot,fl,okl,seen,miss,ncut=run(b)
    U={t[:2] for v in fl.values() for t in v}
    print(f'pi-{b}: cuts {ncut}, checked {len(seen)}, off {len(U)} in {len({i for i,_ in U})} blocks of {len(P)}')
    for n in tot: print(f'  {n}: {len(fl[n])} of {tot[n]}' + (f' (not comparable {miss[n]})' if miss[n] else ''))
    print('  not comparable',dict(miss))
    src=okl if 'ok' in sys.argv else fl
    for n in tot:
        if N and src[n]:
            print('=====',n)
            for i,j,d in src[n][::max(1,len(src[n])//N)][:N]: print(show(P,X,i,j),'\n   shift',d)
