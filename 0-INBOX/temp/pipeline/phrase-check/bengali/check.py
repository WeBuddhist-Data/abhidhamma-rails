"""Read only. Test A: fixed phrases at the cut. Test B: phrase tokens per piece (same token sequence split at the cut?).
usage: check.py <5|6> [examples per rule]"""
from base import *
Q='[“‘"”’(]*'; E='[”’"]*'
NA='এমন কথা বলা উচিত নয়'; YES='হ্যাঁ'
R5=[('Āmantā starts',None,r'Āmantā',None,YES),('Āmantā ends',r'Āmantā\.$',None,YES+'।$',None),
('Na hevaṃ vattabbe starts',None,r'(?i)Na hevaṃ',None,NA),('Na hevaṃ vattabbe ends',r'(?i)Na hevaṃ vattabbe\.?( ?…pe…\.?)?$',None,NA+r'।?( ?…পে…।?)?$',None),
('Ājānāhi starts',None,r'Ājānāhi',None,r'(পাল্টা )?খণ্ডন মেনে নাও'),('Ājānāhi ends',r'Ājānāhi \w+\.$',None,r'খণ্ডন মেনে নাও।$',None),
('Hañci starts',None,r'Hañci',None,r'(আর )?(যদি|তুমি যদি)'),
('tena vata re vattabbe starts',None,r'tena vata re',None,r'তাহলে তো নিশ্চয়ই'),('no ca vata re vattabbe starts',None,r'no ca vata re',None,r'তাহলে তো নিশ্চয়ই'),
('vata re vattabbe – ends',r'vata re vattabbe –$',None,r'(বলা উচিত( নয়)?) –$',None),
('Yaṃ tattha vadesi starts',None,r'Yaṃ tattha',None,r'এ বিষয়ে তুমি'),('Yaṃ tattha vadesi – ends',r'vadesi –$',None,r'তুমি যা বলছ –$',None),
('no ca vattabbe starts',None,r'no ca vattabbe',None,r'কিন্তু বলা উচিত নয়'),('no ca vattabbe – ends',r'no ca vattabbe –$',None,r'বলা উচিত নয় –$',None),
('micchā ends',r'\bmicchā\.$',None,r'মিথ্যা”?।?$',None),('No ce pana starts',None,r'No ce pana',None,r'আর যদি'),
('Tena hi starts',None,r'Tena hi',None,r'তাহলে'),('vuttaṃ bhagavatā – ends',r'vuttaṃ bhagavatā –( /)?$',None,r'(বলেননি|বলেছেন|বলে থাকেন|বলা হয়েছে|বলেছিলেন)[^।?]{0,12}[–,?]( /)?$',None),
('Attheva suttantoti starts',None,r'(?i)attheva suttantoti',None,r'সত্যিই কি এমন সূত্র'),('Attheva suttantoti ends',r'(?i)attheva suttantoti\?$',None,r'সূত্র আছে\?$',None),
('Nanu starts',None,r'Nanu',None,None),
('question ends',r'\?$',None,r'\?$',None),('sentence ends',r'[^?…]\.'+E+'$',None,r'([।!]'+E+r'|[”’]\?|\?”)$',None)]  # a quotation inside "did he not say …" closes with ”?
R6=[('Āmantā starts',None,r'Āmantā',None,YES),('Āmantā ends',r'Āmantā\.$',None,YES+'।$',None),
('Natthi starts',None,r'Natthi\.',None,r'এমন ক্ষেত্র নেই'),('Natthi ends',r'Natthi\.$',None,r'এমন ক্ষেত্র নেই।$',None),
('No starts',None,r'No\.',None,r'না।'),('No ends',r'(?<!\S)No\.$',None,r'(?<!\S)না।$',None),
('(Ka) starts',None,r'\(Ka\)',None,r'\(ক\)'),('(Kha) starts',None,r'\(Kha\)',None,r'\(খ\)'),
('no ca starts',None,r'no ca ',None,r'কিন্তু'),('question ends',r'\?$',None,r'\?$',None),('sentence ends',r'[^?…]\.$',None,r'।$',None)]
def flags(X,P,R):
    t=collections.Counter(); b=collections.defaultdict(list)
    for i in P:
        for j in range(len(P[i])-1):
            for n,pl,pr,el,er in R:
                if not(el or er): continue
                if (pl and re.search(pl,P[i][j])) or (pr and re.match(pr,P[i][j+1])):
                    t[n]+=1
                    if not((el and re.search(el,X[i][j])) or (er and re.match(Q+er,X[i][j+1]))): b[n].append((i,j))
    return t,b
# Test B: tokens that keep their order in Bengali
T5=[(r'\bĀmantā\b',YES),(r'(?i)\bna hevaṃ vattabbe',NA),(r'Ājānāhi','খণ্ডন মেনে নাও'),(r'(?i)vata re vattabbe',r'তাহলে তো নিশ্চয়ই এ কথাও? বলা উচিত'),
(r'(?i)yaṃ tattha vadesi','এ বিষয়ে তুমি যা বলছ'),(r'(?i)no ca vattabbe','কিন্তু বলা উচিত নয়'),(r'\?',r'\?'),(r'…pe…','…পে…')]
T6=[(r'\bĀmantā\b',YES),(r'\bNatthi\.','এমন ক্ষেত্র নেই'),(r'\(Ka\)',r'\(ক\)'),(r'\(Kha\)',r'\(খ\)'),(r'(?i)\bno ca (?=t|yes|yas)',r'কিন্তু (?=ত|স|য)'),(r'\?',r'\?'),(r'(?<!…)\.(?!…)',r'(?<!…)।'),(r'…pe…','…পে…')]
def pieces(X,P,T):
    """cuts where the running count of a token differs, only for tokens whose whole-block count agrees"""
    out=collections.defaultdict(list); skip=0
    for i in P:
        for a,b in T:
            cp=[len(re.findall(a,x)) for x in P[i]]; cx=[len(re.findall(b,x)) for x in X[i]]
            if sum(cp)!=sum(cx): skip+=1; continue
            s=u=0
            for j in range(len(cp)-1):
                s+=cp[j]; u+=cx[j]
                if s!=u: out[(i,j)].append((a,u-s))
    return out,skip
def inside(X,P):
    """Test C: Pali cut inside a sentence, Bengali cut at a sentence end; and lists: running count of '…' differs"""
    c=[];l=[]
    for i in P:
        same=sum(x.count('…') for x in P[i])==sum(x.count('…') for x in X[i]); s=u=0
        for j in range(len(P[i])-1):
            p,x=P[i][j],X[i][j]; s+=p.count('…'); u+=x.count('…')
            if not re.search(r'[.?!…]["’”\')]*(ti\.?)?$',p) and re.search(r'[।?!][”’"]*$',x): c.append((i,j))
            elif same and s!=u: l.append((i,j))
    return c,l
if __name__=='__main__':
    n=int(sys.argv[1]); N=int(sys.argv[2]) if len(sys.argv)>2 else 0
    X,P,_=load(n); t,b=flags(X,P,R5 if n==5 else R6)
    def show(i,j,w=75): print(f'    ^{i} {j} P …{P[i][j][-w:]} ‖ {P[i][j+1][:w]}\n        B …{X[i][j][-w-15:]} ‖ {X[i][j+1][:w+15]}')
    for k in t:
        print(f'{k}: {len(b[k])} of {t[k]}')
        for i,j in b[k][::max(1,len(b[k])//max(N,1))][:N]: show(i,j)
    A={c for v in b.values() for c in v}; o,skip=pieces(X,P,T5 if n==5 else T6)
    print('test A cuts',len(A),'blocks',len({i for i,_ in A})); print('test B cuts',len(o),'blocks',len({i for i,_ in o}),'token/blocks skipped',skip)
    print('both',len(A&set(o)),'only A',len(A-set(o)),'only B',len(set(o)-A),'union',len(A|set(o)))
    B_=sorted(set(o)-A); print('-- only B')
    for c in B_[::max(1,len(B_)//max(N*4,1))][:N*4]: print(o[c]); show(*c)
