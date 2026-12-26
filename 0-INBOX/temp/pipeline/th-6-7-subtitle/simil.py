"""Thai sentence against the sentences of a Pali block: best cosine over 1 to 3 subtitle pieces in a row, with the 24 condition names"""
import re,math,collections,functools
from sent import fp,ft,clean
from lib import BOOK,strip
PC=dict(hetu='hetu',aram='ārammaṇa',adhi='adhipati',sama='samanantara',anan='anantara',saha='sahajāta',anna='aññamañña',upan='upanissaya',niss='nissaya',pure='purejāta',pacc='pacchājāta',asev='āsevana',kamm='kamma',vipa='vipāka',ahar='āhāra',indr='indriya',jhan='jhāna',magg='magga',samp='sampayutta',vipp='vippayutta',natt='natthi',atth='atthi',avig='avigata',viga='vigata')
TC=dict(hetu='เหตุ',aram='อารัมมณ',adhi='อธิปติ',sama='สมนันตร',anan='อนันตร',saha='สหชาต',anna='อัญญมัญญ',upan='อุปนิสสย',niss='นิสสย',pure='ปุเรชาต',pacc='ปัจฉาชาต',asev='อาเสวน',kamm='กัมม',vipa='วิปาก',ahar='อาหาร',indr='อินทริย',jhan='ฌาน',magg='มัคค',samp='สัมปยุตต',vipp='วิปปยุตต',natt='นัตถิ',atth='อัตถิ',avig='อวิคต',viga='วิคต')
PR=re.compile(r'(?<!\w)(?:(na|no)(?='+'|'.join(PC.values())+r'))?('+'|'.join(sorted((v[:-1]+'[aāeoi]' if v[-1]=='a' else v for v in PC.values()),key=len,reverse=True))+r')(?=paccay|iyā\b|yā\b|\b|…)'); inv={v[:-1] if v[-1]=='a' else v:k for k,v in PC.items()}
TR=re.compile(r'(ไม่ใช่\s*(?:เพราะ)?\s*)?('+'|'.join(r'\s?'.join(v) if len(v)<0 else v for v in sorted(TC.values(),key=len,reverse=True))+r')(?=\s*ปัจจัย|\s*อนันตร|,|\s)'); tinv={v:k for k,v in TC.items()}
EX_P=[('#car',r'\wārammaṇ(?!apaccay|ādhip|ūpani|apure)'),('#chk',r'hetuk')]; EX_T=[('#car','[ก-ฮ]ารัมมณ(?!ปัจจัย|าธิป|ูป|ปุเร)'),('#chk','เหตุก')]
def P_(t):
    c=fp(t)
    if BOOK=='7':
        c.update({k:min(2,len(re.findall(p,t.lower()))) for k,p in EX_P if re.search(p,t.lower())})
        for n,w in PR.findall(t.lower()): c['#c'+('-' if n else '+')+inv[w if w in inv else w[:-1]]]+=1
    return c
def T_(t):
    c=ft(t)
    if BOOK=='7':
        c.update({k:min(2,len(re.findall(p,t))) for k,p in EX_T if re.search(p,t)})
        for n,w in TR.findall(t): c['#c'+('-' if n else '+')+tinv[w]]+=1
    return c
W=lambda g,c:(2.2 if g.startswith('#c') else 1)*min(c,4)
class Sim:
    def __init__(s,P,PS):  # P: id->text of blocks, PS: subtitle blocks id->text
        b_=lambda i:re.sub(r'(?<=\d)[a-z]+$','',i); s.g=collections.defaultdict(list)
        for i,t in PS.items():
            if not t.startswith('#'): s.g[b_(i)].append(P_(clean(strip(t))))
        df=collections.Counter(g for l in s.g.values() for g in sum(l,collections.Counter())); n=len(s.g); s.idf={g:math.log(1+n/c) for g,c in df.items()}; s.m={}
    def vec(s,c): 
        v={g:W(g,x)*s.idf[g] for g,x in c.items() if g in s.idf}; n=math.sqrt(sum(x*x for x in v.values())) or 1; return {g:x/n for g,x in v.items()}
    def blk(s,b):
        if b not in s.m:
            l=s.g[b]; o=[]
            for a in range(len(l)):
                c=collections.Counter()
                for z in l[a:a+3]: c=c+z; o.append(s.vec(c))
            s.m[b]=o
        return s.m[b]
    def __call__(s,v,b): return max((sum(x*u[g] for g,x in v.items() if g in u) for u in s.blk(b)),default=0)
