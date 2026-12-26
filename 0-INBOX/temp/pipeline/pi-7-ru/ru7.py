"""Russian sentence engine for pi-7 (Paṭṭhāna). Words: the locked termbase and cats.py; patterns: short-forms.md (B1 to B9, approved 2026-12-24).
A word, remark or heading that is not known raises Miss: nothing is guessed.
A line is cut at its marks; each piece is read into noun phrases, conditions and verbs, and put in Russian order."""
import re,post7,sys,pathlib
sys.dont_write_bytecode=True; sys.path.insert(0,str(pathlib.Path(__file__).resolve().parent))
from rumorph import *; from rumorph import Miss; from cats import *; from tbase import TB,N
# ---------------------------------------------------------------- conditions: genitive (условие …, без …), prepositional (при …)
C={'hetu':('корня','корне'),'ārammaṇa':('объекта','объекте'),'adhipati':('преобладания','преобладании'),'anantara':('непосредственного предшествования','непосредственном предшествовании'),
 'samanantara':('непосредственной смежности','непосредственной смежности'),'sahajāta':('совозникновения','совозникновении'),'aññamañña':('взаимности','взаимности'),'nissaya':('опоры','опоре'),'upanissaya':('сильной опоры','сильной опоре'),
 'purejāta':('предшествующего возникновения','предшествующем возникновении'),'pacchājāta':('последующего возникновения','последующем возникновении'),'āsevana':('повторения','повторении'),'kamma':('действия','действии'),'vipāka':('результата','результате'),
 'āhāra':('питания','питании'),'indriya':('способности','способности'),'jhāna':('медитативного погружения','медитативном погружении'),'magga':('пути','пути'),'sampayutta':('связанности','связанности'),'vippayutta':('несвязанности','несвязанности'),
 'atthi':('наличия','наличии'),'natthi':('отсутствия','отсутствии'),'vigata':('исчезновения','исчезновении'),'avigata':('неисчезновения','неисчезновении')}
LOC={(x+'yā' if x[-1] in 'iu' else x[:-1]+'e'):x for x in C}
def cond(w):
    if '-' in w and w.endswith('paccayā'):
        o=names(w[:-7])
        if o and len(o)>1 and len({n for _,n in o})==1:
            t=[C[c][0] for c,_ in o]; return ('без условий ' if o[0][1] else 'в силу условий ')+', '.join(t[:-1])+' и '+t[-1]
    m=re.fullmatch(r'(\w+?)paccayā',w)
    if m and m[1] in C: return 'в силу условия '+C[m[1]][0]
    if m and m[1][:2] in('na','no') and m[1][2:] in C: return 'без условия '+C[m[1][2:]][0]
def ena(w):
    m=re.fullmatch(r'(\w+?)paccayena',w)
    if m and m[1] in C: return 'условием по типу '+C[m[1]][0]
    if m and m[1][:2] in('na','no') and m[1][2:] in C: return 'условием не по типу '+C[m[1][2:]][0]
def loc(w):
    if w in LOC: return 'при '+C[LOC[w]][1]
    if w[:2] in('na','no') and w[2:] in LOC: return 'без '+C[LOC[w[2:]]][0]
NUMW={}
for k,ws in {1:'ekaṃ eko ekā ekassa',2:'dve dvinnaṃ dvīsu',3:'tīṇi tayo tisso tiṇṇannaṃ tīsu',4:'cattāri cattāro catasso catunnaṃ',5:'pañca pañcannaṃ',6:'cha channaṃ',7:'satta sattannaṃ',8:'aṭṭha aṭṭhannaṃ',9:'nava navannaṃ',10:'dasa'}.items():
    for w in ws.split(): NUMW[w]=k
COUNT={1:'один',2:'два',3:'три',4:'четыре',5:'пять',6:'шесть',7:'семь',8:'восемь',9:'девять',10:'десять'}
_t={'ek':'один','bā':'два','dvā':'два','te':'три','catu':'четыре','pañca':'пять','cha':'шесть','satta':'семь','aṭṭha':'восемь'}
BIG={'ekādasa':'одиннадцать','dvādasa':'двенадцать','bārasa':'двенадцать','terasa':'тринадцать','cuddasa':'четырнадцать','pannarasa':'пятнадцать','soḷasa':'шестнадцать','sattarasa':'семнадцать','sattārasa':'семнадцать','aṭṭhārasa':'восемнадцать','ekūnavīsa':'девятнадцать','ekūnavīsati':'девятнадцать',
 'vīsa':'двадцать','vīsati':'двадцать','ekūnatiṃsa':'двадцать девять','tiṃsa':'тридцать','ekūnapaññāsa':'сорок девять','aṭṭhacattālīsa':'сорок восемь','tettiṃsa':'тридцать три','catuttiṃsa':'тридцать четыре','chattiṃsa':'тридцать шесть','bāttiṃsa':'тридцать два','dvattiṃsa':'тридцать два','chabbīsa':'двадцать шесть','chabbīsati':'двадцать шесть','tīṇiyeva':'три'}
for _p,_n in _t.items():
    _p={'ek':'eka'}.get(_p,_p)
    for _e in('vīsa','vīsati'): BIG.setdefault(_p+_e,'двадцать '+_n)
    BIG.setdefault(_p+'tiṃsa','тридцать '+_n)
def count(w): return COUNT.get(NUMW.get(w)) or BIG.get(w)
# ---------------------------------------------------------------- nouns: stem -> (adjectives, head noun, fixed tail, participles after it)
def cm(w):
    """a feminine or neuter adjective -> masculine nominative"""
    r=w.endswith('ся'); b=w[:-2] if r else w; s=b[:-2]
    if b[-2:] in('ая','яя','ое','ее'):
        for y in('ый','ий','ой'):
            x=s+y
            if (x in OY)==(y=='ой') and (y=='ой' or (y=='ий')==(s[-1] in 'гкхжшчщ' or b[-2:] in('яя','ее'))): return x+('ся' if r else '')
    return w
def nounphrase(t):
    """«материальная жизненная способность», «действие убийства матери»: cut into adjectives, head, tail"""
    ws=t.split(' '); i=0; ad=[]
    while i<len(ws) and not isnoun(ws[i]): ad.append(cm(ws[i])); i+=1
    if i==len(ws) or not all(isadj(x) for x in ad): return None
    if i+1<len(ws) and re.search('(ющ|ящ|ащ|вш|нн|ем|им)(ий|ая|ее|ый|ое)(ся)?$',ws[i+1]): return ad,ws[i],'',[' '.join([cm(ws[i+1])]+ws[i+2:])]
    return ad,ws[i],' '.join(ws[i+1:]),[]
NOUN={}
for l in '''dhamm|явление
khandh|совокупность
vatth|телесная основа
mahābhūt|великий элемент
citt|ум
gotrabh|смена рода
suciṇṇ|доброе дело||совершённый прежде
cetopariyañāṇ|знание||проникающий в умы
phalasamāpatt|медитативное достижение|плода
yathākammūpagañāṇ|знание|о том, как существа следуют своим действиям\x01
vipākamanodhāt|элемент|ума|являющийся результатом действий
vipākamanoviññāṇadhāt|элемент|умственного сознания|являющийся результатом действий
nevasaññānāsaññāyatan|сфера|ни восприятия, ни невосприятия
nevasaññānāsaññāyatanakusal|благая сфера|ни восприятия, ни невосприятия
nevasaññānāsaññāyatanakiriy|функциональная сфера|ни восприятия, ни невосприятия
nevasaññānāsaññāyatanavipāk|результат|действий сферы ни восприятия, ни невосприятия
ākiñcaññāyatanakusal|благая сфера|отсутствия чего-либо
viññāṇañcāyatanakusal|благая сфера|бесконечного сознания
maggaṅg|фактор|пути
hetu|корень
vipāk|результат|действий
kiriy|функциональное
utu|климат
pāṇātipāt|убийство|живых существ
kāmesumicchācār|неправильное сексуальное поведение
musāvād|лживая речь
pisuṇavāc|речь||сеющий раздор
pharusavāc|грубая речь
samphappalāp|пустая болтовня
byāpād|недоброжелательность
abhijjh|алчность
micchādiṭṭh|ложное воззрение
niyatamicchādiṭṭh|предопределённое ложное воззрение
alobh|отсутствие|жадности
ados|отсутствие|злобы
amoh|отсутствие|заблуждения
kāmāsav|влечение|чувственного желания
bhavāsav|влечение|к существованию
diṭṭhāsav|влечение|воззрений
avijjāsav|влечение|неведения
dibbacakkh|божественный глаз
dibbasotadhāt|божественный элемент|уха
sotadhāt|элемент|уха
cakkhuviññāṇadhāt|элемент|зрительного сознания
sotaviññāṇadhāt|элемент|слухового сознания
ghānaviññāṇadhāt|элемент|обонятельного сознания
ghāṇaviññāṇadhāt|элемент|обонятельного сознания
jivhāviññāṇadhāt|элемент|вкусового сознания
kāyaviññāṇadhāt|элемент|осязательного сознания
manoviññāṇadhāt|элемент|умственного сознания
manodhāt|элемент|ума
ghānindriy|способность|носа
jivhindriy|способность|языка
sotindriy|способность|уха
jivhāyatan|сфера|языка
nāmarūp|умственное и материальная форма
viññāṇ|вид|сознания
arah|архат
sekkh|обучающийся
kusalādhipati|благое преобладание
chandādhipati|преобладание|желания
vīriyādhipati|преобладание|усердия
vīmaṃsādhipati|преобладание|исследования
maggaṅg|фактор|пути
jhānaṅg|фактор|медитативного погружения
kaṭattārūp|материальная форма||порождённый совершёнными действиями
upādārūp|производная материальная форма
rūpajīvitindriy|материальная жизненная способность
patthan|чаяние
saṅkhār|формирующий фактор
pañh|вопрос
kiriyasamāpatt|функциональное медитативное достижение
sīl|нравственность
sut|учёность
adinnādān|взятие|того, что не дано\x01
kammaṃ|действие
kāmacchandanīvaraṇ|помеха|чувственного желания
upekkhindriy|способность|невозмутимости
sīlabbatupādān|цепляние|за обряды и обеты
sīlabbataparāmāsakāyaganth|узы|приверженности обрядам и обетам
idaṃsaccābhinivesakāyaganth|узы|догматической убеждённости «только это истина»
chandarāg|страстное желание
sukhindriy|способность|приятного
dukkhindriy|способность|боли
issāsaññojan|оковы|зависти
macchariyasaññojan|оковы|скупости
bhavarāgasaññojan|оковы|страсти к существованию
sīlabbataparāmāsasaññojan|оковы|приверженности обрядам и обетам
dukkhānupassan|созерцание|страдания
anattānupassan|созерцание|не-самости
kukkuccanīvaraṇ|помеха|угрызений
paṭighasaññojan|оковы|неприязни
kabaḷīkārāhār|пища||съедаемый
sukhavedan|приятное чувство
sotasampad|совершенство|уха
kāyasampad|совершенство|тела
jivhāsampad|совершенство|языка
diṭṭhigatavippayuttalobh|жадность||не связанный с приверженностью воззрениям
dutiyajhānavicār|удержание|мысли во втором медитативном погружении
ākiñcaññāyatanakiriy|функциональная сфера|отсутствия чего-либо
aniyatamicchādiṭṭh|непредопределённое ложное воззрение
ākāsānañcāyatanakiriy|функциональная сфера|бесконечного пространства'''.split('\n'):
    a=l.split('|'); h=a[1].split(' ')
    if a[0] in('nāmarūp','kiriy'): continue
    x=nounphrase(a[1]) or sys.exit('noun '+l); NOUN[a[0]]=(x[0],x[1],(x[2]+' '+(a[2] if len(a)>2 else '')).strip(),[a[3]] if len(a)>3 else [])
NOUN['abhijjhākāyaganth']=(['телесный'],'узы','алчности',[])
for _k in('sīlabbataparāmāsakāyaganth','idaṃsaccābhinivesakāyaganth'): NOUN[_k][0].append('телесный')
NOUN['kāyaganth']=(['телесный'],'узы','',[])
FIXN={'pañcaviññāṇaṃ':'пять видов сознания|пяти видов сознания|пяти видам сознания|пять видов сознания|пятью видами сознания|пяти видах сознания'}
for _k,_t in(('viññāṇañcāyatan','бесконечного сознания'),('nevasaññānāsaññāyatan','ни восприятия, ни невосприятия')): NOUN[_k+'avipāk']=([],'сфера',_t,['являющийся результатом действий'])
NOUN['vipākābyākatakiriyābyākatādhipat']=(['этически неопределённый'],'преобладание','',['являющийся результатом действий или функциональный'])
for _k,_t in(('viññāṇañcāyatan','бесконечного сознания'),('nevasaññānāsaññāyatan','ни восприятия, ни невосприятия')): NOUN[_k+'avipākakiriy']=([],'сфера',_t,['являющийся результатом действий и функциональный'])
SING={'rūp','kaṭattārūp','upādārūp','rūpe','sadd','gandh','ras','phoṭṭhabb'}                             # plural in Pāli, one word in the termbase: материальная форма
def lookup(w,after=False):
    """(stem, noun entry) of a Pāli noun"""
    if w in('āhārā','āhārānaṃ'): return 'āhār',([],'вид','питания',[])
    for s in stems(w):
        if s in NOUN: return s,NOUN[s]
    if re.fullmatch('rūp(aṃ|ānaṃ)',w): return 'rūp',(['материальный'],'форма','',[])
    if re.fullmatch('het(u|ū|uṃ|ussa|ūnaṃ)',w): return 'hetu',NOUN['hetu']
    for s in stems(w):
        if s in NC: return s,([],NC[s],'',[])
    if w=='rūpe': return 'rūpe',(['видимый'],'форма','',[])
    if w in NOUN: return w,NOUN[w]
    for v in TB.get(w,[]):
        x=nounphrase(v)
        if x: return next(stems(w),w),x
    for s in stems(w):
        if s.endswith('paccavekkhaṇ') and len(s)>13:
            x=lookup(s[:-12]+('' if s[:-12].endswith('ā') else 'ṃ'))
            if x: return s,([],'рассмотрение',NP([],x[1]).render('G'),[])
        if s.endswith('ādhipat') and cat(s[:-7]+'aṃ'): k_=cat(s[:-7]+'aṃ'); return s,(([k_],'преобладание','',[]) if kind(k_)=='pre' else ([],'преобладание','',[k_]))
        for e in ENDS:
            for v in TB.get(s+e,[]):
                x=nounphrase(v)
                if x: return s,x
PLUR=re.compile(r'(ā|e|ānaṃ|ūnaṃ|īnaṃ|ehi|esu|āni|ū)$')
FEMSG=re.compile(r'^(?:\w*dhātu|\w*(?:saddh|upekkh|paññ|patthan|cetan|āvajjan|jivh|vicikicch|vedan|vāc|tadārammaṇat|abhijjh|vipassan|abhiññ|paccavekkhaṇ|nupassan|sampad)ā|ekā)$')
def plural(w):
    if re.search('(pītiyā|dhātuyā|samāpattiyā|diṭṭhiyā|vācāya)$',w) or ANSTEM.match(w): return False
    return bool(PLUR.search(w)) and not FEMSG.match(w)
class NP:
    def __init__(s,cats,noun,num=None,n='s',stem='',lead=''):
        s.cats=list(cats); s.noun=noun; s.num=num; s.n=n; s.stem=stem; s.tail=''; s.fixed=None; s.lead=lead
        if noun and noun[1] in PLONLY: s.n='p'
        if num: s.n='s' if num==1 else 'p'
    @property
    def g(s): return gender(s.noun[1]) if s.noun else 'n'
    def pron(s,c):
        k='p' if s.n=='p' else s.g
        return {'A':dict(m='его',n='его',f='её',p='их'),'I':dict(m='им',n='им',f='ею',p='ими'),'D':dict(m='ему',n='ему',f='ей',p='им')}[c][k]
    def render(s,c):
        if s.fixed: return s.fixed['NGDAIP'.index(c)]
        g=s.g; n=s.n; an=bool(s.noun and s.noun[1] in ANIM)
        pre=[t for t in s.cats if kind(t)=='pre']; prep=[t for t in s.cats if kind(t)=='prep']; post=[t for t in s.cats if kind(t)=='post']
        ad,h,tail,pt=s.noun if s.noun else ([],None,'',[])
        for x in list(pre):                                       # «этически неопределённый» before other adjectives
            pass
        ca,cn,cnum=c,n,n; pc=c
        nm=''
        if s.num:
            nm=number(s.num,c,g,an)+' '
            if s.num>1 and c in 'NA' and not(an and c=='A'):
                ca,cn=('N','p') if s.num<5 and g=='f' else ('G','p')       # две благие совокупности, два благих элемента
                cnoun=('G','s') if s.num<5 else ('G','p')
            else: cnoun=(c,n)
        else: cnoun=(c,n)
        A=lambda t: phrase(t,ca,cn,g,an)
        pre.sort(key=lambda t: t not in('устранённый','подавленный'))
        front=[A(t) for t in pre+ad]
        if 'предыдущий' in pre or 'последующий' in pre:
            if s.lead: front=[phrase('каждый',ca,cn,g,an)]+front
        out=nm+(' '.join(front)+' ' if front else '')+(noun(h,*cnoun) if h else '')
        out=out.rstrip()+(' '+tail if tail else '')+(' '+' '.join(prep) if prep else '')
        ps=[phrase(t,pc if not(s.num and s.num>1 and c in 'NA') else 'N',n,g,an) for t in pt+post]
        if ps:
            j=', ' if any(' или ' in x.replace('тем или иным','') or ' и ' in x for x in ps) and len(ps)==2 or len(ps)>2 else ' и '
            out+=', '+(', '.join(ps[:-1])+j+ps[-1] if len(ps)>1 else ps[0])+CL
        if getattr(s,'alt',None): out+=', '+(' и ' if all(len(a)==1 for a in s.alt) else ', а также ').join(' и '.join(phrase(t,c,'s','f') for t in a) for a in s.alt)+CL
        if getattr(s,'kay',None): out=out.rstrip(CL)+', как '+' и '.join(phrase(t,c,'s',g) for t in s.kay[0]).rstrip(CL)+', так и '+' и '.join(phrase(t,c,'s',g) for t in s.kay[1]).rstrip(CL)+CL
        return (out+(' '+s.tail if s.tail else '')).strip()
def fixed(*f): 
    x=NP([],None); x.fixed=f; return x
THIS=lambda: fixed('это','этого','этому','это','этим','этом')
def neutral(cats):
    """an adjective used as a noun: kusalaṃ -> благое"""
    if all(kind(t)=='pre' for t in cats): 
        x=NP(cats,None); return x
    return NP(cats,NOUN['dhamm'])
def join(xs,c,lone=None):
    r=[x.render(c) for x in xs]
    return r[0] if len(r)==1 else ', '.join(r[:-1])+' и '+r[-1]
# ---------------------------------------------------------------- reading a run of nouns and adjectives of one case
ALT=[({'этически неопределённый, являющийся результатом действий','этически неопределённый функциональный'},['этически неопределённый','являющийся результатом действий или функциональный']),
 ({'сопровождаемый колебанием','сопровождаемый беспокойством'},['сопровождаемый колебанием или беспокойством']),
 ({'неблагой','этически неопределённый'},['неблагой или этически неопределённый']),({'благой','этически неопределённый'},['благой или этически неопределённый'])]
PRE.add('неблагой или этически неопределённый'); PRE.add('благой или этически неопределённый')
PRE.add('непосредственно предшествующий')
def tidy(cs):
    cs=list(cs)
    for i in range(len(cs)-1):
        for s,r in ALT:
            if {cs[i],cs[i+1]}==s: cs[i:i+2]=r; return tidy(cs)
    out=[]
    for t in cs:
        if t=='этически неопределённый, являющийся результатом действий': out+=['этически неопределённый','являющийся результатом действий']
        else: out.append(t)
    return out
ISCAT=lambda w: cat(clit(w)[0]) is not None
def dh_ahead(r):
    """only names of states up to the noun dhamma?"""
    i=0
    while i<len(r):
        w=r[i]
        if w.startswith('dhamm') or 'dhammadhamm' in w: return True
        q=pahatabba(r[i:])
        if q: i+=q[1]; continue
        if w in('ca','ceva','na','no') or ISCAT(w): i+=1; continue
        return False
    return False
def nps(ws):
    """words of one case -> list of NP"""
    out=[]; groups=[]; cur=[]; num=None; i=0; paired=False; lead=False; last=None; n=len(ws)
    last_plain=True
    def close(noun,stem,w):
        nonlocal groups,cur,num,paired,lead
        pl=plural(w) and stem not in SING
        gs=groups+([cur] if cur else [])
        if not gs: gs=[[]]
        if len(gs)>1 and pl and num is None and stem=='dhamm': pl=False               # kusalo ca abyākato ca dhammā: one state each
        if groups and cur and last_plain and stem!='dhamm': gs=[x+cur for x in groups]      # upādā ca noupādā ca cittasamuṭṭhānaṃ rūpaṃ
        if len(gs)>1 and stem!='dhamm' and all(re.search('восторгом|счастьем|объектом путь|корнем путь|главенством пути|тем или иным видом',' '.join(x)) for x in gs): gs=[sum(gs,[])]   # one thing with both marks
        if stem.startswith('kāyaviññāṇ'): gs=[[t.replace('сопровождаемый счастьем','сопровождаемый приятным') for t in g] for g in gs]
        if stem=='kāy' and len(gs)==2 and not pl:
            a_,b_=[tidy(g) for g in gs]; co=[t for t in a_ if t not in b_ and t in('этот','возникший раньше')]; y=NP(co,noun,None,'s',stem); y.kay=(a_[len(co):] if a_[:len(co)]==co else [t for t in a_ if t not in co],b_); out.append(y); groups=[]; cur=[]; num=None; paired=False; lead=False; return
        for k,g in enumerate(gs): out.append(NP(tidy(g),noun,num if k==0 or len(gs)==1 else num,'p' if pl else 's',stem,lead))
        groups=[]; cur=[]; num=None; paired=False; lead=False
    while i<n:
        w=ws[i]
        if w=='ca':
            if cur: groups.append(cur); cur=[]; paired=False
            i+=1; continue
        q=pahatabba(ws[i:])
        if q:
            cur.append(q[0]); i+=q[1]
            if 'ādhipati' in q[2]: close(([],'преобладание','',[]),'adhipati',q[2]); last=q[2]; continue
            if clit(q[2])[1]: groups.append(cur); cur=[]
            last=q[2]; continue
        x,ca=clit(w)
        if x in NUMW: num=NUMW[x]; i+=1; continue
        if x=='cittacetasikā' or x=='cittacetasikānaṃ':
            f=['ум и явления, сопутствующие уму','ума и явлений, сопутствующих уму','уму и явлениям, сопутствующим уму','ум и явления, сопутствующие уму','умом и явлениями, сопутствующими уму','уме и явлениях, сопутствующих уму']
            pr=[phrase(t,'NGDAIP'[k],'p') for k in range(6) for t in cur] if cur else ['']*6
            e=fixed(*[(p+' '+y).strip()+CL for p,y in zip(pr,f)]); e.n='p'; out.append(e); cur=[]; i+=1
            if i<n and ws[i].startswith('dhamm'): i+=1
            continue
        rest=ws[i+1:]
        if w.endswith('ñceva') or rest[:1]==['ceva']:               # X ceva Y ca ; X ceva na ca Y
            j=i+1 if w.endswith('ñceva') else i+2; no=ws[j] in('na','no') and ws[j+1]=='ca'
            if no: j+=2
            y,yca=clit(ws[j]); a,b=cat(x),cat(y)
            if not a or not b: raise Miss('pair '+' '.join(ws[i:j+1]))
            if paired: groups.append(cur); cur=[]
            if no: cur.append(a+', но не '+b if ' или ' not in a else a)
            else: cur.append(a+' и '+b)
            j+=1
            if not no and not yca and ws[j:j+1]==['ca']: j+=1
            elif not no and not yca: i=j; last=y; continue
            elif no and yca: groups.append(cur); cur=[]
            paired=bool(cur); i=j; last=y; continue
        if x in FIXN: y=fixed(*FIXN[x].split('|')); y.n='p'; out.append(y); i+=1; continue
        t=cat(x); more=any(y!='ca' for y in rest); nc=isnc(x)
        if x in('kusalākusalaṃ','kiriyaṃ') and (ca and re.match('(pīti|upekkhā|sukhañca)$',rest[0] if rest else '') or not rest and groups and not cur):      # a thing of its own beside the joy; or one thing with both marks
            out.append(neutral(tidy([t]+sum(groups,[])+cur))); groups=[]; cur=[]; i+=1; last=x; continue
        if x.startswith('rūp') and re.fullmatch('rūp(aṃ|ānaṃ|e)',x): t=None
        if x in('vipāko','vipākassa','vipākaṃ') and not more: t=None
        if t and nc and not dh_ahead(rest) and not(rest and re.fullmatch(r'hetū|hetu|adhipati|\w*aṅgā(ni)?',rest[0]) and x!='hetū'): t=None
        if t and not more and out and not cur and not groups and not nc and not ca and ws[i-1]!='ca' and rest!=['ca']:      # khandhā arūpino
            out[-1].cats=tidy(out[-1].cats+[t]); i+=1; continue
        if t:
            if x==clit(ws[i-1])[0] and i: lead=True; i+=1; continue      # purimā purimā
            if t=='порождённый совершёнными действиями' and x!='kaṭattā': pass
            if 'dhammadhamm' in x and not any(y.startswith('dhamm') for y in rest) and (ca or not(re.match('khandh|adhipat|cetan|het|hetū|rūp|citt|indriy|āhār|jhānaṅg|maggaṅg',next((y for y in rest if y not in NUMW),'')))):
                cur.append(t); close(NOUN['dhamm'],'dhamm',x)
                if rest[:1]==['ca']: i+=1
                i+=1; continue
            cur.append(t)
            if ca: groups.append(cur); cur=[]
            i+=1; last=x; continue
        e=lookup(x)
        if not e: raise Miss(f'word «{x}»')
        close(e[1],e[0],x); i+=1
        if ws[i:i+1]==['ca']: i+=1
    if cur or groups:
        for g in groups+([cur] if cur else []):
            y=neutral(tidy(g)); y.num=num; out.append(y)
            if plural(last or '') and y.noun: y.n='p'
    elif num: 
        y=NP([],None); y.fixed=[number(num,c,'m') for c in CASES]; y.n='p'; out.append(y)
    # upādārūpaṃ says what the matter before it is
    if len(out)>1 and out[-1].stem=='upādārūp' and any(x.stem in('rūp','kaṭattārūp') for x in out[:-1]):
        k=len(out)-1
        while k and out[k-1].stem in('rūp','kaṭattārūp') and not out[k-1].num: k-=1
        g=out[k:-1]; u=out[-1]; out[k:]=[u]; ks=lambda x: list(x.noun[3])+list(x.cats)
        if g and not u.cats: u.alt=[ks(x) for x in g]
    return out
# ---------------------------------------------------------------- case of a Pāli word: G (genitive, dative) or D (any other)
ANSTEM=re.compile(r'^(mānaṃ|ghānaṃ|nibbānaṃ|vodānaṃ|(?:na|nana)?hīnaṃ|\w*jhānaṃ|\w*samuṭṭhānaṃ|vuṭṭhānaṃ|\w*dānaṃ|\w*ṭṭhānaṃ)$')
GEND=re.compile(r'(^\w*cayagāmiyā|assa|ānaṃ|ussa|ūnaṃ|issa|īnaṃ|āya|(?:samāpatt|diṭṭh|^pīt)iyā|dhātuyā|^tiṇṇannaṃ|^dvinnaṃ|^(?:cat|cha|pañc|satt|aṭṭh|nav)\w*nnaṃ|arahato)$')
def case(w):
    w,_=clit(w)
    if w in INDECL or w in('ca','vā','ceva','na','no','kaṭattā') or w in('ekaṃ','nava','cha','satta','pañca','cattāro','tayo','dve') and False: return None
    if ANSTEM.match(w): return 'D'
    if GEND.search(w): return 'G'
    if w.endswith('ena'): return 'I'
    return 'D'
def runs(ws):
    """cut at every change of case -> [(words, case)]"""
    out=[]; i=0
    while i<len(ws):
        q=pahatabba(ws[i:])
        if q: grp=ws[i:i+q[1]]; c=case(q[2]); i+=q[1]
        else: grp=[ws[i]]; c=case(ws[i]); i+=1
        if c is None and out and (grp[0] not in INDECL or out[-1][1] is None) and grp[0]!='kaṭattā': out[-1][0].extend(grp); continue
        if c is None: out.append([list(grp),None]); continue
        if out and out[-1][1] is None:
            out[-1][0].extend(grp); out[-1][1]=c
            if len(out)>1 and out[-2][1]==c and out[-1][0][0] in INDECL: y=out.pop(); out[-1][0].extend(y[0])
            continue
        if out and out[-1][1]==c: out[-1][0].extend(grp)
        else: out.append([list(grp),c])
    # X ceva na ca hetussa : the words between keep the case of the name before them
    return [(a,b or 'D') for a,b in out]
# ---------------------------------------------------------------- governing words
REL={'paṭicca':('в зависимости от','G',''),'patthayamāno':('стремясь к','D',CL),'ārabbha':('с','I',' в качестве объекта'),'upanissāya':('на основе','G',' как сильной опоры'),'upanissaya':('на основе','G',' как сильной опоры'),'nissāya':('опираясь на','A',CL),
 'paccayā':('PART','I',CL),'garuṃ_katvā':('сделав','A',None)}
PARTS={'sahajāt':('совозникший','с','I'),'saṃsaṭṭh':('соединённый','с','I'),'sampayutt':('связанный','с','I')}
def rel_after(w): 
    m=re.fullmatch('(sahajāt|saṃsaṭṭh|sampayutt)(o|ā|aṃ)',w); return m and m[1]
VERB={k:v.split('|') for k,v in {'paccavekkhati':'рассматривает|A','paccavekkhanti':'рассматривают|A','assādeti':'наслаждается|I','jānāti':'знает|A','jānanti':'знают|A','uppādeti':'порождает|A','uppādenti':'порождают|A',
 'samādiyati':'берёт на себя|A','karoti':'соблюдает|A','jappeti':'взращивает|A','gaṇhāti':'принимает|A','paccanubhoti':'испытывает|A','assādenti':'наслаждаются|I','abhinandati':'радуется|D','abhinandanti':'радуются|D','samāpajjanti':'входят в|A','passati':'видит|A','passanti':'видят|A','suṇāti':'слышит|A','suṇanti':'слышат|A','vipassati':'рассматривает с прозрением|A','vippassati':'рассматривает с прозрением|A','vipassanti':'рассматривают с прозрением|A'}.items()}
WHO={'paro':('другой человек','s'),'arahā':('архат','s'),'sekkhā':('обучающиеся','p'),'puthujjanā':('обычные люди','p'),'ariyā':('благородные','p')}
IDIOM=[(k.split(' '),v,t) for k,v,t in [            # t: V sg verb of a person, W pl, g gerund, a adverbial
 ('dānaṃ datvā sīlaṃ samādiyitvā uposathakammaṃ katvā','совершив даяние, приняв нравственные обеты и соблюдя обеты дня упосатхи','g'),
 ('sīlaṃ samādiyitvā','приняв нравственные обеты','g'),('uposathakammaṃ katvā','соблюдя обеты дня упосатхи','g'),
 ('dānaṃ datvā','совершив даяние','g'),('dānaṃ deti','совершает даяние','V'),('sekkhā vā puthujjanā vā','обучающиеся или обычные люди','P'),
 ('nirodhā vuṭṭhahantassa','у выходящего из прекращения','a'),('paṭisandhikkhaṇe','в момент перерождения','a'),('ahetukapaṭisandhikkhaṇe','в момент перерождения без корней','a'),('okkantikkhaṇe','в момент зачатия','a'),('arūpe','в мире без форм','a'),
 ('asaññasattānaṃ','у существ без восприятия','a'),('kiñci kāle','в какое-то время','t'),('cetopariyañāṇena','знанием, проникающим в умы'+CL,'a'),
 ('dibbena cakkhunā','божественным глазом','a'),('dibbāya sotadhātuyā','божественным элементом уха','a'),
 ('kusalākusale niruddhe','когда благое или неблагое прекратилось'+CL,'a'),('gaṇitakena','по подсчёту','a'),('kusale niruddhe','когда благое прекратилось'+CL,'a'),('akusale niruddhe','когда неблагое прекратилось'+CL,'a'),('jhāne parihīne','когда медитативное погружение утрачено'+CL,'a'),('vippaṭisārissa','у испытывающего сожаление','a'),
 ('vipāko tadārammaṇatā uppajjati','возникает результат действий как сохранение того же объекта','x'),
 ('attānaṃ ātāpeti paritāpeti','изнуряет и терзает себя','V'),
 ('pāṇaṃ hanati','убивает живых существ','V'),('adinnaṃ ādiyati','берёт то, что не дано'+CL,'V'),('musā bhaṇati','говорит ложь','V'),('pisuṇaṃ bhaṇati','говорит сеющее раздор','V'),('pharusaṃ bhaṇati','говорит грубое','V'),('samphaṃ palapati','болтает попусту','V'),
 ('sandhiṃ chindati','взламывает дома','V'),('nillopaṃ harati','уносит награбленное','V'),('ekāgārikaṃ karoti','нападает на одинокие дома','V'),('paripanthe tiṭṭhati','устраивает засады на дорогах','V'),('paradāraṃ gacchati','ходит к чужим жёнам','V'),
 ('gāmaghātaṃ karoti','разоряет деревни','V'),('nigamaghātaṃ karoti','разоряет города','V'),('mātaraṃ jīvitā voropeti','лишает жизни мать','V'),('pitaraṃ jīvitā voropeti','лишает жизни отца','V'),('arahantaṃ jīvitā voropeti','лишает жизни архата','V'),
 ('duṭṭhena cittena tathāgatassa lohitaṃ uppādeti','со злым умыслом проливает кровь Татхагаты','V'),('saṅghaṃ bhindati','раскалывает Общину','V'),
 ('pāṇaṃ hantvā','убив живых существ','g'),('adinnaṃ ādiyitvā','взяв то, что не дано'+CL,'g'),('musā bhaṇitvā','сказав ложь','g'),('pisuṇaṃ bhaṇitvā','сказав сеющее раздор','g'),('pharusaṃ bhaṇitvā','сказав грубое','g'),('samphaṃ palapitvā','поболтав попусту','g'),
 ('sandhiṃ chinditvā','взломав дома','g'),('nillopaṃ haritvā','унеся награбленное','g'),('ekāgārikaṃ karitvā','напав на одинокие дома','g'),('paripanthe ṭhatvā','устроив засады на дорогах','g'),('paradāraṃ gantvā','ходив к чужим жёнам','g'),
 ('gāmaghātaṃ karitvā','разорив деревни','g'),('nigamaghātaṃ karitvā','разорив города','g'),('mātaraṃ jīvitā voropetvā','лишив жизни мать','g'),('pitaraṃ jīvitā voropetvā','лишив жизни отца','g'),('arahantaṃ jīvitā voropetvā','лишив жизни архата','g'),
 ('duṭṭhena cittena tathāgatassa lohitaṃ uppādetvā','со злым умыслом пролив кровь Татхагаты','g'),('saṅghaṃ bhinditvā','расколов Общину','g'),
 ('tassa paṭighātatthāya','чтобы противостоять этому'+CL,'a'),('uppannaṃ samāpajjati','входит в возникшее','V'),('uppannaṃ samāpajjanti','входят в возникшее','W'),
 ('phalasamāpattiṃ samāpajjati','входит в медитативное достижение плода','V')]]
ASPECT=' как непостоянное, как страдание, как не-самость'
class State:
    """what the sentence has said so far"""
    def __init__(s): s.opened=False; s.vb=None; s.one=False; s.accg=None; s.run=False; s.subj=None; s.obj=None; s.look=None; s.prefixed=False; s.names=0; s.q=False; s.who=None
VNOM={'s':'возникает','p':'возникают'}
def verbnum(xs): return 'p' if len(xs)>1 or xs[0].n=='p' else 's'
def govern(rel,xs,st,first=True,last=True,subj=None):
    pre,c,post=REL[rel]
    r=joinfor(xs,c,rel) if rel in('paṭicca','paccayā','nissāya') else join(xs,c)
    if rel=='garuṃ_katvā' and first: pre='\x02'+pre
    if pre=='PART':
        g,n=('m','p') if not subj else ('m','p') if len(subj)>1 or subj[0].n=='p' else (subj[0].g,'s')
        pre=phrase('обусловленный','N',n,g)
    if rel=='garuṃ_katvā':
        z=xs[-1]; k=st.names>1 and not first or len(xs)>1 or z.n=='p'; post=' '+adj('главный','I','p' if k else 's',z.g)+CL
    if rel in('upanissāya','upanissaya'): post=(CL if not r.endswith(CL) and False else '')+' как сильной опоры'
    return (pre+' ' if first else '')+r+(post if last else '')
def mind(ws):
    """…cittasamaṅgissa: the mind the person has, in the instrumental"""
    z=ws[-1][:-len('samaṅgissa')]; noun_='явление'
    if z.endswith('citta') and z!='nocitta': z=z[:-5]; noun_='ум'
    a=[]
    if z.endswith('dhammadhamma'): return 'умом'+CL+' '+phrase(cat(z+'ṃ'),'I')
    if z:
        if z in('hetu','nahetu'): a=[z]
        elif z in INDECL or cat(z+'ṃ') or pahatabba(ws[:-1]+[z+'ṃ']): a=[z if z in INDECL else z+'ṃ']
        else:
            for i in range(3,len(z)-2):
                p,q=z[:i],z[i:]
                f=lambda s: s if s in INDECL else s+'ṃ'
                if cat(f(p)) and cat(f(q)): a=[f(p),f(q)]; break
            else: raise Miss('mind of '+' '.join(ws))
    xs=nps(ws[:-1]+a+['cittaṃ' if noun_=='ум' else 'dhamme'])
    if len(xs)!=1: raise Miss('mind of '+' '.join(ws))
    return xs[0].render('I').rstrip(CL)
def withmind(ws):
    """sukhasahagatena cittena -> с умом, сопровождаемым счастьем,"""
    xs=nps(ws)
    if len(xs)==1 and all(kind(t)=='prep' for t in xs[0].cats) and xs[0].cats: return '\x02имея '+xs[0].render('A')+CL
    return 'с '+join(xs,'I')+CL
def objects(ws):
    """accusative words of a verb -> [NP]"""
    if ws==['taṃ']: return [THIS()]
    if ws[:2]==['pubbe','suciṇṇāni']: return nps(ws[1:])
    if ws[:1]==['pubbe']: return nps(ws[1:])
    ps=runs(ws)
    if ws[-1]=='cittaṃ' and len(ws)>1 and ws[-2].endswith('samaṅgissa'):
        y=NP([],NOUN['citt']); y.tail='человека, обладающего '+mind(ws[:-1])+CL; return [y]
    if len(ps)!=1 or ps[0][1]!='D': raise Miss('object '+' '.join(ws))
    return nps(ws)
def subjects(ws,st):
    """nominative and genitive runs -> (subject NPs, NPs after для, adverb)"""
    s=[]; d=[]; adv=''
    ps=runs(ws); i=0
    while i<len(ps):
        a,c=ps[i]
        if a in(['sekkhānaṃ'],['arahato'],['ariyānaṃ']): adv=' у '+{'s':'обучающихся','a':'архата','i':'благородных'}[a[0][0] if a[0]!='ariyānaṃ' else 'i']; i+=1; continue
        if a[0]=='sekkhānaṃ' and len(a)>1: adv=' у обучающихся'; a=a[1:]
        if a[0]=='ariyānaṃ' and len(a)>1: adv=' у благородных'; a=a[1:]
        if a[0]=='arahato' and len(a)>1: adv=' у архата'; a=a[1:]
        if c=='G' and i+1<len(ps) and ps[i+1][0][0] in('parikammaṃ','parikammañca'):
            y=NP([],NOUN.get('parikamm') or (['x'],'x','',[]))
            y=NP([],([],'подготовка','к '+join(nps(a),'D'),[])); s.append(y); rest=ps[i+1][0][1:]
            if rest==['tasseva']: d.append(fixed(*[('неё самой' if nps(a)[-1].g=='f' else 'него самого')]*6))
            elif rest and ps[i+1][0][0]=='parikammañca': s+=nps(rest)
            elif rest: raise Miss('after parikammaṃ')
            i+=2; continue
        if c=='G':
            kes=a[-1]=='kesañci'
            d+=nps([x for x in a if x!='kesañci'])
        elif a[-1]=='kesañci': st.kes=True; b=[x for x in a if x!='kesañci']; s+=nps(b) if b else []
        elif c=='D':
            if a[0]=='taṃ' and len(a)>1: x=nps(a[1:]); x[0].cats.insert(0,'этот'); s+=x
            else: s+=nps(a)
        else: raise Miss('case '+' '.join(a))
        i+=1
    return s,d,adv
WHOLE={}; REM={}; HEADS={}; LINES={}
COMBO=re.compile(r'((?:\w+ ?-)*\w+(?:nti|īti))( .+)?')
_HA=[('hetādhipati',['hetu','adhipati']),('ārammaṇādhipati',['ārammaṇa','adhipati']),('āhārādhipati',['āhāra','adhipati']),('indriyādhipati',['indriya','adhipati']),('maggādhipati',['magga','adhipati']),('vippayuttādhipati',['vippayutta','adhipati']),('avigatādhipati',['avigata','adhipati']),('ārammaṇūpanissaya',['ārammaṇa','upanissaya'])]
def names(s):
    """hetu-sahajāta-…, also glued: the conditions as [(name, negated)]"""
    o=[]
    for y in re.split(' ?- ?',s):
        y=y.replace('vipākaṃ','vipāka').replace('sahajātaṃ','sahajāta').replace('vippayuttaṃ','vippayutta')
        while y:
            for a,b in _HA:
                if y.startswith(a): o+=[(z,False) for z in b]; y=y[len(a):]; break
            else:
                for p in('','na','no'):
                    c=next((c for c in sorted(C,key=len,reverse=True) if y.startswith(p+c)),None)
                    if c and not(p=='na' and y.startswith('natthi')): break
                else: return None
                if not c: return None
                o.append((c,bool(p))); y=y[len(p+c):]
    return o
def combo(p):
    """hetu-sahajāta-…-avigatanti satta -> при корне, совозникновении … и неисчезновении семь"""
    m=COMBO.fullmatch(p)
    if not m: return None
    o=names(re.sub('(nti|īti)$',lambda k:'i' if k[1]=='īti' else '',m[1]).lstrip('-'))
    if not o or len(o)<2: return None
    t=[C[c][0 if no else 1] for c,no in o]
    if len({no for _,no in o})>1: return None
    r=('без ' if o[0][1] else 'при ')+', '.join(t[:-1])+' и '+t[-1]
    return r+(' '+piece(m[2][1:],State()) if m[2] else '')
def label(x):
    """a name of a row or section standing alone, in the nominative"""
    import heads_ru
    m=re.fullmatch(r'(na|no)?(\w+?)mūlakaṃ',x)
    if x.endswith('mūlakaṃ') and x[:-7] in C: return 'ряд на основе '+C[x[:-7]][0]
    if m and m[2] in C: return 'ряд на основе отсутствия условия '+C[m[2]][0]
    if x in heads_ru.T: return heads_ru.T[x]
    if not re.search('(ttikaṃ|dukaṃ|gocchakaṃ|vāro|paṭṭhānaṃ|gaṇanā|vibhaṅgo|bhāgo|ghaṭanā|sabhāgaṃ|padaṃ)$',x): return None
    r=heads_ru.head1(x,False)
    if r: return r
    m=re.fullmatch(r'(\w+?(?:duka|ttika|gocchaka))(\w+)',x)
    return m and heads_ru.head1(m[1]+'-'+m[2],False)
def fin(p):
    """X niṭṭhitaṃ -> X завершена"""
    m=re.fullmatch(r'(.+?)( niṭṭhit(?:aṃ|o|ā))?',p); r=label(m[1])
    if not r or not m[2]: return r
    w=r.split(' ')[0]; e='ы' if w in('малые','большие','заключительные','отношения','две','шесть') else 'а' if w[-1] in 'ая' or w=='часть' or w[-2:]=='ая' or 'часть' in r.split(' ')[:2] else 'о' if w[-1] in 'её' else ''
    return r+(',' if re.search(', устраняемые [^,]+$',r) else '')+(' завершен'+e if e else ' завершён')
def piece(p,st,after=''):
    """Pāli piece without marks -> Russian; after: the mark that follows"""
    if p in WHOLE: return WHOLE[p]
    ws=p.replace('garuṃ katvā','garuṃ_katvā').split(' ')
    if len(ws)==1 and count(ws[0]): return count(ws[0])
    # hetupaccayā … ārammaṇe tīṇi
    k=0
    while k<len(ws) and cond(ws[k]): k+=1
    if k==len(ws): return ', '.join(cond(w) for w in ws)
    r=ws[k:]
    if k and len(r)==1 and count(r[0]): return ', '.join(cond(w) for w in ws[:k])+' '+count(r[0])
    if len(r)>2 and len(r)%2==0 and all(loc(r[j]) and count(r[j+1]) for j in range(0,len(r),2)): return (', '.join(cond(w) for w in ws[:k])+' ' if k else '')+', '.join(loc(r[j])+' '+count(r[j+1]) for j in range(0,len(r),2))
    if len(r)==2 and loc(r[0]) and count(r[1]): return (', '.join(cond(w) for w in ws[:k])+' ' if k else '')+loc(r[0])+' '+count(r[1])
    if ws[0]=='gaṇitakena' and len(ws)>1: return 'по подсчёту '+piece(' '.join(ws[1:]),st,after)
    n=count(r[-1]) if r else None; ls=r[:-1] if n else r
    if n and ls[-1:] and ls[-1] in('sabbattha','sabbe') and len(ls)>1: n='везде '+n; ls=ls[:-1]
    if ls and all(loc(w) for w in ls) and not(len(ls)==1 and not n and ls[0] in('purejāte','pacchājāte','sahajāte','vipāke','sampayutte','vippayutte') and False):
        no=[loc(w).startswith('без') for w in ls]
        if all(no) or not any(no):
            z=[loc(w) for w in ls]; z=z[:1]+[re.sub('^(без|при) ','',y) for y in z[1:]]
        else: z=[loc(w) for w in ls]
        return (', '.join(cond(w) for w in ws[:k])+' ' if k else '')+(z[0] if len(z)==1 else ', '.join(z[:-1])+' и '+z[-1])+(' '+n if n else '')
    c=combo(p)
    if c: return c
    f=fin(p)
    if f: return f
    if len(ws)==1 and re.fullmatch(r'\w+paccayo(ti)?',ws[0]):
        c=re.sub('paccayo(ti)?$','',ws[0])
        if c in C: return 'условие '+C[c][0]
    out=[]; buf=[]; i=0; ob=None; sbj=None; relp=None
    if p.split(' ')[0]=='na' and ena(ws[1]) and ws[2:]==['paccayo']: st.opened=False; return ('не являются ' if getattr(st,'pl',False) else 'не является ')+ena(ws[1])
    def person(num,w=''):
        """the one who acts, named once in a sentence"""
        if num=='s' and st.subj!='s' : st.subj='s'; out.append(st.who or 'человек')
        elif num=='p' and st.subj!='p': st.subj='p'               # рассматривают: nobody is named
    pend=None                                                     # (relation, NPs) waiting for its subject
    def flush_rel(subj=None):
        nonlocal pend
        if pend:
            rel,xs=pend; first=not st.prefixed or rel in('paṭicca','paccayā','nissāya') and xs[0].stem=='mahābhūt'
            out.append(govern(rel,xs,st,first,True,subj)); st.prefixed=False; st.names=0; pend=None
    while i<len(ws):
        w=ws[i]; hit=None
        for ks,b,t in IDIOM:
            if ws[i:i+len(ks)]==ks and not(ks[0]=='vipāko' and buf) and not(ks[0]=='dibbāya' and ws[i+2:i+3]!=['saddaṃ']): hit=(ks,b,t); break
        if hit and hit[0][0]=='jhāne' and buf:
            x_=nps(buf+['jhānaṃ']); buf=[]; i+=2; out.append('когда '+join(x_,'N').rstrip(CL)+(CL if x_[0].cats else '')+' утрачено'+CL); continue
        if hit and not(hit[2]=='a' and w=='vippaṭisārissa' and False):
            ks,b,t=hit; i+=len(ks)
            if buf and t in 'gV' and all(c=='I' for _,c in runs(buf)): out.append(withmind(buf)); buf=[]
            if buf and t!='t':
                s,d,adv=subjects(buf,st); 
                if d: raise Miss('before idiom '+p)
                out.append(join(s,'N')); buf=[]
            if t=='V' or t=='W': person('s' if t=='V' else 'p'); out.append(b+(',' if i<len(ws) else ''))
            elif t=='g': out.append('\x02'+b+CL)
            elif t=='P': st.subj='p'; st.who=None; out.append(b)
            elif t=='t': st.time=b
            else: out.append(b)
            continue
        if w in WHO and not(w=='sekkhā' and ws[i+1:i+2] and ws[i+1] in('vā','khandhā','cetanā','hetū','adhipati','dhammā')):
            if buf: raise Miss('before who '+p)
            out.append(WHO[w][0]); st.subj=WHO[w][1]; st.who=WHO[w][0] if w in('arahā','paro') else None; i+=1; continue
        if w=='vuṭṭhahitvā':
            xs=nps(buf)
            for x in xs: x.n='s'
            out.append('\x02выйдя из '+join(xs,'G')+CL); buf=[]; i+=1; continue
        if w=='upanissaya' and buf and case(buf[-1])=='G': pass
        elif w in('patthayamāno','upanissāya','upanissaya','ārabbha','paṭicca','nissāya','paccayā','garuṃ_katvā'):
            if not buf:
                if not st.prefixed and w!='ārabbha': raise Miss('nothing before '+w)
                out.append({'garuṃ_katvā':'главными'+CL,'ārabbha':'в качестве объекта' if st.prefixed else 'с этим в качестве объекта','nissāya':'','paṭicca':'','paccayā':''}.get(w) or (REL[w][2] or '').strip()); st.prefixed=False; st.names=0; i+=1; continue
            I=None
            q=runs(buf)
            if len(q)==2 and q[1][1]=='I' and w=='garuṃ_katvā':       # khandhe … cittena garuṃ katvā
                I='с '+join(nps(q[1][0]),'I'); buf=q[0][0]
            elif len(q)==2 and q[0][1]=='I' and w=='garuṃ_katvā':
                I='с '+join(nps(q[0][0]),'I'); buf=q[1][0]
            xs=objects(buf); buf=[]
            st.names+=1; st.obj=xs
            if I: out.append(((st.who or 'человек')+' ' if st.subj!='s' else '')+I+CL); st.subj='s' 
            if w=='garuṃ_katvā' and any(v in('uppajjati','uppajjanti') for v in ws[i+1:]):
                k=xs[-1]; out.append('когда '+join(xs,'A')+' делают '+adj('главный','I','p' if len(xs)>1 or k.n=='p' else 's',k.g)+CL); i+=1; continue
            pend=(w,xs); i+=1
            if w in('patthayamāno','upanissāya','upanissaya','garuṃ_katvā','ārabbha'): flush_rel()
            continue
        x=rel_after(w)
        bl=clit([b for b in buf if b!='ca'][-1])[0] if any(b!='ca' for b in buf) else ''
        if x and x!='sampayutt' and buf and i+1==len(ws) and case(bl)=='D' and bl.endswith(('ṃ','e')) and lookup(bl):
            a,pr,c=PARTS[x]; n,g=('p','m') if w.endswith('ā') else ('s','f' if w.endswith('aṃ') else 'n')
            out.append(phrase(a,'N',n,g)+' '+pr+' '+join(nps(buf),c)+CL); buf=[]; i+=1; continue
        if x and buf and i+1<len(ws) and case(bl)=='D' and bl.endswith(('ṃ','e')) and lookup(bl) and (not cat(bl) or isnc(bl)):
            pend=(x,nps(buf)); buf=[]; i+=1; continue
        if w in('uppajjati','uppajjanti','uppajjeyya','uppajjeyyuṃ'):
            i+=1; cs=[]
            while i<len(ws) and cond(ws[i]): cs.append(cond(ws[i])); i+=1
            same=buf[-1:]==['tadārammaṇatā']
            if same: buf=buf[:-1]
            s,d,adv=subjects(buf,st) if buf else ([],[],''); buf=[]
            if d: raise Miss('genitive before uppajjati '+p)
            v='может возникнуть' if w=='uppajjeyya' else 'могут возникнуть' if w=='uppajjeyyuṃ' else VNOM[verbnum(s)] if s else VNOM['s' if w[-3:]=='ati' else 'p']
            if s: v={'может возникнуть':('может' if verbnum(s)=='s' else 'могут')+' возникнуть'}.get(v,v) if 'мо' in v and w=='uppajjeyya' else v
            sx=''
            if pend and pend[0] in PARTS:
                a,pr,c=PARTS[pend[0]]; one=len(s)==1
                sx=join(s,'N').rstrip(CL)+', '+phrase(a,'N',verbnum(s),s[0].g if one else 'm')+' '+pr+' '+join(pend[1],c)+CL; pend=None
            else:
                flush_rel(s)
                sx=join(s,'N') if s else ''
            if same: sx=sx+' как сохранение того же объекта'
            out.append((v+' '+sx).strip()+((' '+', '.join(cs)) if cs else '')); continue
        if cond(w): 
            cs=[]
            while i<len(ws) and cond(ws[i]): cs.append(cond(ws[i])); i+=1
            if pend and not buf and len(cs)>=1: flush_rel(); out.append(', '.join(cs)); continue
            if not buf: raise Miss('condition after '+p)
            k=len(buf)
            if 'rūpaṃ' in buf[:-1] or 'upādārūpaṃ' in buf[:-1] or 'kaṭattārūpaṃ' in buf[:-1]: k=max(j for j,z in enumerate(buf[:-1]) if z in('rūpaṃ','upādārūpaṃ','kaṭattārūpaṃ'))+1
            else:
                while k and (buf[k-1]=='ca' and k>1 and buf[k-2].endswith(('ṃ','e')) or buf[k-1]!='ca' and clit(buf[k-1])[0].endswith(('ṃ','e'))): k-=1
            ob_=nps(buf[k:]) if k<len(buf) else None
            if not ob_ or len(cs)!=1: raise Miss('condition after '+p)
            m_=re.fullmatch(r'(\w+?)paccayā',ws[i-1])[1]
            if m_ not in C: raise Miss('condition after '+p)
            if pend:
                if not k: raise Miss('condition after '+p)
                flush_rel(nps(buf[:k])); out.append(VNOM[verbnum(nps(buf[:k]))])
            out.append((join(nps(buf[:k]),'N') if k else 'это')+' в силу '+join(ob_,'G').rstrip(CL)+' как услови'+('я' if len(ob_)==1 and ob_[0].n=='s' else 'й')+' '+C[m_][0]); buf=[]; continue
        no=w=='na' and i+1<len(ws) and ena(ws[i+1])
        if ena(w) or no or w=='upanissaya' :
            if no: i+=1
            e=ena(ws[i]); i+=1
            e=e or 'условием по типу сильной опоры'
            if ws[i:i+1]==['paccayo']: i+=1; done=True
            else: done=False
            rec=''
            if buf[-1:]==['aññamaññaṃ']: rec='друг для друга'; buf=buf[:-1]
            if buf==['nāmarūpaṃ']: s,d,adv=[fixed(*['умственное и материальная форма']*6)],[],''; s[0].n='p'; buf=[]
            else: s,d,adv=subjects(buf,st) if buf else ([],[],''); buf=[]
            out.append(copula(s,d,adv,st,rec,no)+e); st.opened=False if done else False
            continue
        if w in VERB or w in('aniccato','aniccatope'):
            asp=''; md=''
            if 'cittena' in buf and len(buf)>buf.index('cittena') and w in('aniccato','aniccatope'):
                e_=buf.index('cittena'); b_=e_
                while b_ and (buf[b_-1]=='ca' and b_>1 and case(buf[b_-2])=='I' or case(buf[b_-1])=='I' or buf[b_-1]=='vedanāya' or buf[b_-1] in FEEL): b_-=1
                md=withmind(buf[b_:e_+1]); buf=buf[:b_]+buf[e_+1:]; out.append(md)
            if w=='aniccatope': asp=' как непостоянное…'; i+=1; w=ws[i]
            if w=='aniccato':
                if ws[i:i+3]!=['aniccato','dukkhato','anattato']:
                    asp=' как непостоянное'; i+=1
                else: asp=ASPECT; i+=3
                if i==len(ws): 
                    if not buf: st.prefixed=False; out.append(asp.strip()); continue
                    xs=objects(buf); st.obj=xs; buf=[]; out.append(join(xs,'A')+asp); st.prefixed=False; continue
                w=ws[i]
                if w not in VERB: raise Miss('after aniccato '+p)
            v,c=VERB[w]; i+=1; pl=w.endswith('nti')
            q=runs(buf) if buf else []
            if len(q)>1 and any(c_=='I' for _,c_ in q) or len(q)==1 and q[0][1]=='I':
                k_=[a_ for a_,c_ in q if c_=='I']; buf=[z for a_,c_ in q if c_!='I' for z in a_]
                out.append(withmind(k_[0]))
            xs=[NP([],(['видимый'],'форма','',[]),stem='rūpe')] if w.startswith('pass') and buf==['rūpaṃ'] else objects(buf) if buf else None; buf=[]
            lst=st.prefixed=='obj' and bool(xs)
            if lst: out.append(join(xs,c)); st.prefixed=False
            person('p' if pl else 's')
            if lst and w in('assādeti','assādenti'): i+=1; out.append(v+' и '+('радуются' if pl else 'радуется')+' им'); st.obj=xs+xs
            elif lst: out.append(v+asp); st.obj=xs+xs
            elif w in('assādeti','assādenti') and ws[i:i+1] in(['abhinandati'],['abhinandanti']):
                i+=1; rad=' и '+('радуются' if pl else 'радуется')+' '
                if xs: out.append(('' if not st.prefixed else '')+v+' '+join(xs,'I')+rad+(xs[0].render('D') if xs[0].fixed else xs[0].pron('D') if len(xs)==1 else 'им'))
                else:
                    k=st.obj; pr=lambda c: ({'I':'этим','D':'этому'}[c] if not k else {'I':'ими','D':'им'}[c] if st.names>1 or len(k)>1 else k[0].render(c) if k[0].fixed else k[0].pron(c))
                    out.append(v+' '+pr('I')+rad+pr('D'))
            elif st.prefixed=='obj': out.append(v+(' '+join(xs,c) if xs and False else '')+asp); st.prefixed=False
            elif xs: out.append(v+' '+join(xs,c)+asp)
            else:
                k=st.obj
                if not k: k=[THIS()]
                if w.startswith('vipass') and st.dots: out.append(v+asp+(',' if i<len(ws) else '')); st.names=0; continue          # aniccato … vipassati
                out.append(v+' '+(k[0].render(c) if len(k)==1 and k[0].fixed else {'A':'их','I':'ими','D':'им'}[c] if len(k)>1 else k[0].pron(c))+asp)
            if xs and not lst: st.obj=xs
            st.names=0
            if i<len(ws): out[-1]+=','
            continue
        buf.append(w); i+=1
    if buf and buf[-1].endswith('samaṅgissa') and not pend: out.append('ум человека, обладающего '+mind(buf)+CL); buf=[]
    if buf and 'cittena' in buf and buf[-1]!='cittena' and not pend:
        e_=buf.index('cittena'); out.append(withmind(buf[:e_+1])); buf=buf[e_+1:]; out.append(join(objects(buf),'A')); buf=[]
    if buf==['rūpaṃ'] and out and out[-1]=='божественным глазом': out.append('видимую форму'); buf=[]
    if buf and not pend and st.accg and ACCU.search(' '.join(buf)) and all(b!='ca' or k for k,b in enumerate(buf)) and acc(' '.join(buf)) and not st.look and not st.prefixed and not any(x_ and not re.search('момент|существ|мире|«',x_) for x_ in out):
        out.append(under(st.accg,nps(buf),buf,st.run)); buf=[]
    if buf:
        buf_=buf; s,d,adv=subjects(buf,st)
        if pend and len(s)==1 and s[0].fixed and buf[-1] in NUMW: flush_rel(); out.append(count(buf[-1])); s=[]
        if not s and not d: pass
        elif pend:
            if d or not s: raise Miss('subject after relation '+p)
            if pend[0] in PARTS:
                a,pr,c=PARTS[pend[0]]; one=len(s)==1
                t=VNOM[verbnum(s)]+' '+join(s,'N').rstrip(CL)+', '+phrase(a,'N',verbnum(s),s[0].g if one else 'm')+' '+pr+' '+join(pend[1],c)+CL; pend=None
            else: flush_rel(s); t=VNOM[verbnum(s)]+' '+join(s,'N')
            out.append(t)
        elif d or st.look=='D':
            out.append(copula(s,d,adv,st,'',False).rstrip())
        elif st.look and s:
            c=st.look; out.append(join(s,c)); 
        elif out and out[-1].endswith('в качестве объекта'): out.append(VNOM[verbnum(s)]+' '+join(s,'N'))
        else:
            out.append(join(s,'N')); st.obj=s; st.names+=len(s); st.one=st.names==1 and s[0].n=='s'
            if ' '.join(buf_)=='dve khandhā' or 'tadārammaṇatā' in buf_: st.names=0
    elif pend: flush_rel()
    t=' '.join(x for x in out if x)
    return t
ACCU=re.compile(r'(?:^|\s)(\w*dhammaṃ|\w*dhammadhammañca|dhammadhammaṃ|\w*khandhaṃ|khandhe|mahābhūte|(?:ekaṃ|mahā) ?\w*mahābhūtaṃ|ekaṃ mahābhūtaṃ|vatthuṃ|\w*(?:khandh|vicār|vitakk|vatthu|dhamm|moh|citt)(?:a|u)?ñca)$')
def under(g,xs,ws,cont=False):
    """what stands under a relation whose word is cut off: dhammaṃ…pe…"""
    one=re.search('dhamm(aṃ|añca)$',ws[-1]) is not None
    a={'paṭicca':'в зависимости от ','paccayā':'обусловленн','nissāya':'опираясь на ','saṃsaṭṭh':'соединённ','sahajāt':'совозникш','sampayutt':'связанн'}
    k=next(k for k in a if g.startswith(k)); c={'paṭicca':'G','nissāya':'A'}.get(k,'I')
    p='' if cont else a[k] if a[k].endswith(' ') else a[k]+(('ее ' if k=='sahajāt' else 'ое ') if one else ('ие ' if k=='sahajāt' else 'ые '))+('' if k=='paccayā' else 'с ')
    return p+joinfor(xs,c,k)
def joinfor(xs,c,rel=''):
    """after «с направленной мыслью и удержанием мысли» a bare «и» would add to the thinking"""
    if rel=='для' and len(xs)>3 and len(xs)%2==0 and len({x.stem for x in xs[1::2]})==1 and re.match('vitakk|vicār|pīt|upekkh|sukh',xs[1].stem): return ', для '.join(join(xs[k:k+2],c) if not any(kind(t)=='prep' for t in xs[k].cats) else xs[k].render(c).rstrip(CL)+' и для '+xs[k+1].render(c) for k in range(0,len(xs),2))
    if len(xs)>1 and any(kind(t)=='prep' and t!='с восторгом' for t in xs[-2].cats):
        r=[x.render(c) for x in xs]
        if r[-2].endswith(CL): return join(xs,c)
        w={'paṭicca':' и от ','для':' и для '}.get(rel,', а также ')
        return ', '.join(r[:-1])+w+r[-1]
    return join(xs,c)
SEC=[None]; SENSE=set('cakkhuṃ sotaṃ ghānaṃ jivhaṃ kāyaṃ rūpe sadde gandhe rase phoṭṭhabbe phoṭṭhabbaṃ vatthuṃ'.split())
def copula(s,d,adv,st,rec,no):
    """SUBJECT является для D …"""
    if s and len(s)==1 and s[0].stem.startswith('rūpāyatan'): st.names=0
    is_='' ; pl=bool(s) and (verbnum(s)=='p' or st.names>0)
    tm=getattr(st,'time',None); st.time=None
    if s: st.pl=pl
    elif no or tm: pl=getattr(st,'pl',False)
    kes=getattr(st,'kes',False); st.kes=False
    r=join(s,'N')+adv+' ' if s else ''
    if d and not s and not st.opened and st.names>0: pl=not(st.names==1 and st.one); is_='являются ' if pl else 'является '; st.names=0
    elif s and not st.opened: is_=('не ' if no else '')+('являются ' if pl else 'является ')
    elif not s and not st.opened: is_=('не ' if no else '')+('являются ' if pl else 'является ') if tm or no or d and not st.dots else ''
    dd=('для '+('некоторых из ' if kes else '')+joinfor(d,'G','для')+' ') if d else ''
    if d and not s and st.opened: dd=dd[4:]
    if not s and d and is_ and not(pl and not no) and not st.one: is_,dd=dd,is_                                # для … является
    if s: st.names=0
    if len(s)==1 and s[0].stem=='nibbān' and s[0].n=='s' and is_=='являются ': is_='является '; st.pl=False
    if d or s: st.opened=True
    return r+((tm+' ') if tm and s else '')+(is_ if s else '')+(rec+' ' if rec else '')+(dd if s else (is_+(tm+' ' if tm else '')+dd if d else (tm+' ' if tm else '')+is_))
# ---------------------------------------------------------------- lines
TOK=re.compile(r'(?P<par>\([^()]*\))|(?P<pe> ?…[Pp]e…)|(?P<dots> ?…)|(?P<stop>\.)|(?P<semi>;)|(?P<comma>,)|(?P<dash>–)|(?P<var>[\ue000-\ue0ff])|(?P<text>[^().…;,–\ue000-\ue0ff]+)')
def variant(s):
    if s in ODD: return ODD[s]
    m=re.fullmatch(r'\{(.+?) \(([^()]+)\)\}',s)
    if not m: raise Miss('variant '+s)
    ed=', '.join(x.strip()[0].upper()+x.strip()[1:]+'.' for x in m[2].split('.') if x.strip()) if m[2][-1:]=='.' else m[2]
    ed={'sabbattha':'во всех изданиях'}.get(ed,ed)
    return f'[вариант {VARK.get(m[1],"чтения")} ({ed}): {m[1]}]'
VARK={}; ODD={'{nevasekhānāsekho (sī.), nevasekkhānāsekkho (syā. ka.)}':'[вариант чтения (Sī.): nevasekhānāsekho; (Syā., Ka.): nevasekkhānāsekkho]'}                                         # filled by lines7.py: a remark inside a variant note
def low(s): return s[:1].lower()+s[1:]
def up(s):
    m=re.search('[А-Яа-яЁё]',s); return s if not m else s[:m.start()]+s[m.start()].upper()+s[m.start()+1:]
def paren(s):
    import rem_post
    r=paren0(s); return r if re.fullmatch(r'\(\d+\.?\)',s) else '('+rem_post.post(s[1:-1].strip(),r[1:-1])+')'
def paren0(s):
    x=s[1:-1].strip()
    if re.fullmatch(r'\d+\.?',x): return s
    for y in(x,low(x)):
        if y in REM: r=REM[y]; return '('+(up(r) if x[0].isupper() else r)+')'
    import rem_ru; return rem_ru.paren(s)
import slips
STRAY=[('assādeti, abhinandati','assādeti abhinandati'),('assādenti, abhinandanti','assādenti abhinandanti'),('cakkhuviññāṇassa purejāta…pe…','cakkhuviññāṇassa purejātapaccayena paccayo…pe…'),('Vatthu anupādinnupādāniyaṃ khandhānaṃ','Vatthu anupādinnupādāniyānaṃ khandhānaṃ'),(' vicāro ca paṭisandhikkhaṇe',' vicāro ca, paṭisandhikkhaṇe'),(' ca, vatthuṃ vippayuttapaccayā',' ca vatthuṃ vippayuttapaccayā'),('maggaṃ…pe… samāpattiṃ…pe… savitakkasavicāraṃ sīlaṃ','maggaṃ…pe… samāpattiṃ uppādeti…pe… savitakkasavicāraṃ sīlaṃ'),('Sīlaṃ…pe… uposathakammaṃ…pe…','Sīlaṃ samādiyati…pe… uposathakammaṃ karoti…pe…'),('tayo khandhā; cittasamuṭṭhānañca rūpaṃ','tayo khandhā cittasamuṭṭhānañca rūpaṃ'),('paccayo – purejātaṃ cakkhuṃ assādeti','paccayo – purejātaṃ, cakkhuṃ assādeti'),('samāpattiṃ…pe… pāṇaṃ hanati','samāpattiṃ uppādeti…pe… pāṇaṃ hanati'),('āhāra…pe… indriya… jhāna… magga… sampayutta… vippayutta… atthi… natthi… vigata… avigatapaccayā','āhārapaccayā…pe… indriyapaccayā… jhānapaccayā… maggapaccayā… sampayuttapaccayā… vippayuttapaccayā… atthipaccayā… natthipaccayā… vigatapaccayā… avigatapaccayā'),('pacchimānaṃ pacchimānaṃ pītisahagatānañca sukhasahagatānañca āsevanapaccayena','pacchimānaṃ pacchimānaṃ pītisahagatānañca sukhasahagatānañca khandhānaṃ āsevanapaccayena'),('satta pañhā jhānapaccayena','satta pañhā, jhānapaccayena'),('kabaḷīkāro… satta','kabaḷīkāro āhāro… satta'),(' ahetukā nevācayagāmināpacayagāmī…pe…',' ahetukā nevācayagāmināpacayagāmī khandhā…pe…'),('patthanā, kāyikassa','patthanā kāyikassa'),('utusamuṭṭhāna… ekaṃ','utusamuṭṭhānaṃ… ekaṃ'),('avitakkavicāramattassa maggassa phalassa vitakkassa','avitakkavicāramattassa maggassa avitakkavicāramattassa phalassa vitakkassa'),('phalassa, adhipatipaccayena','phalassa adhipatipaccayena'),('anāgataṃsañāṇassa, ārammaṇapaccayena','anāgataṃsañāṇassa ārammaṇapaccayena'),('ahetukavipākābyākatā kiriyābyākatā','ahetukā vipākābyākatā kiriyābyākatā'),('ahetukaparāmāsavippayuttā','ahetukā parāmāsavippayuttā'),('nanevāsekkh','nanevasekkh'),('sīlabbataparāmāsaṃ kāyaganthaṃ','sīlabbataparāmāsakāyaganthaṃ'),('sīlabbataparāmāso kāyagantho','sīlabbataparāmāsakāyagantho'),('idaṃsaccābhinivesaṃ kāyaganthaṃ','idaṃsaccābhinivesakāyaganthaṃ'),('idaṃsaccābhiniveso kāyagantho','idaṃsaccābhinivesakāyagantho'),('garuṃ…pe…','garuṃ katvā…pe…'),('nibbānaṃ paṭicca','nibbānaṃ paṭicca'),('vattanti, taṃ rūpaṃ ','vattanti, ')]+slips.STRAY
_AB={'musā':'bhaṇati','pisuṇaṃ':'bhaṇati','pharusaṃ':'bhaṇati','samphaṃ':'palapati','sandhiṃ':'chindati','nillopaṃ':'harati','ekāgārikaṃ':'karoti','paripanthe':'tiṭṭhati','paradāraṃ':'gacchati','gāmaghātaṃ':'karoti','adinnaṃ':'ādiyati'}
FIX=[(r'\b('+'|'.join(_AB)+r')(?=…pe…)',lambda m:m[1]+' '+_AB[m[1]]),(r'\b(attha|dhamma|nirutti|paṭibhāna)paṭisambhid',r'\1ppaṭisambhid'),(r'(aniccato)…pe… (?=vipassan?ti)',r'\1pe '),(r'dānaṃ datvā sīlaṃ…pe… uposathakammaṃ…pe…','dānaṃ datvā sīlaṃ samādiyitvā…pe… uposathakammaṃ katvā…pe…'),(r'(?i)(dānaṃ datvā,? sīlaṃ)…pe… ',r'\1 samādiyitvā…pe… '),(r'(?i)(dānaṃ deti, sīlaṃ)…pe… ',r'\1 samādiyati…pe… '),(r'(samādiyati(?:…pe…|,) uposathakammaṃ)(?=…)',r'\1 karoti'),(r'phoṭṭhabbasampadaṃ…patthayamāno','phoṭṭhabbasampadaṃ patthayamāno'),(r'paccayena paccaya\b','paccayena paccayo'),(r'dutiye jhāne vicār',r'dutiyajhānavicār'),(r'Sekkhā phalasamāpattiyā kāyikassa','Sekkhā phalasamāpatti kāyikassa'),(r'paññāya kāyikassa…pe… ','paññāya, kāyikassa sukhassa…pe… '),(r'vedanāya sampayuttādhipati','vedanāya sampayuttā adhipati'),(r'(viññāṇañc|nevasaññānāsaññ)āyatanavipākassa ca,? kiriyassa ca',r'\1āyatanavipākassa ca \1āyatanakiriyassa ca'),(r'dānaṃ datvā, sīlaṃ samādiyitvā, uposathakammaṃ katvā,? ','dānaṃ datvā sīlaṃ samādiyitvā uposathakammaṃ katvā '),(r'uposathakammaṃ katvā, taṃ','uposathakammaṃ katvā taṃ'),(r'(vipākābyākat\w+), (kiriyābyākat)',r'\1 \2'),(r'(āyatanavipākassa ca), (kiriyassa ca)',r'\1 \2'),
 (r'pubbenivāsānussatiñāṇassa yathākammūpagañāṇassa, ','pubbenivāsānussatiñāṇassa, yathākammūpagañāṇassa, ')]
FIX=[(re.compile(N(a)),b) for a,b in FIX]+[(re.compile(N(a)),b) for a,b in slips.SLIP]
def is_noun_only(s):
    ws=s.replace('garuṃ katvā','garuṃ_katvā').split(' ')
    return not any(w in REL or w in VERB or w in WHO or cond(w) or ena(w) or loc(w) and len(ws)==2 or w in('uppajjati','uppajjanti','vuṭṭhahitvā','paccayo','aniccato','aniccatope') or rel_after(w) and i for i,w in enumerate(ws)) and not any(' '.join(k) in s for k,_,t in IDIOM if t in 'VWgPax')
def acc(s):
    """can the noun phrase be accusative?"""
    ws=[clit(w)[0] for w in s.split(' ') if w not in('ca',)]
    return all(case(w)=='D' for w in ws if not re.fullmatch('(na|nana|neva|naneva)?(sukhāya|dukkhāya|adukkhamasukhāya|vedanāya|dassanena|bhāvanāya|kenaci|bahiddhā)',w)) and not ws[-1].endswith(('o','ā'))
VPOS={'kabaḷīkāro':'съедаемая','kiñci kāle':'в какое-то время','pahīne kilese':'устранённые омрачения','vikkhambhite kilese':'подавленные омрачения','ācayagāmī':'ведущее к накоплению','nevasekkhanāsekkho':'завершившим обучение','ākāsānañcāyatanaṃ':'Сфера бесконечного пространства(?= является)','thinamiddhanīvaraṇaṃ':'помеха вялости и сонливости','thinaṃ':'вялость','nakusalaṃ':'не являющегося благим'}                                # a variant inside a noun phrase: the Russian word it stands after
def line(l):
    for a,b in STRAY: l=l.replace(a,b)
    for a,b in FIX: l=a.sub(b,l)
    if 'pahātabbahetuk' in l: l=l.replace('arūpe bhāvanāya…','arūpe bhāvanāya pahātabbahetukaṃ ekaṃ khandhaṃ…')
    if re.search('(cakkhu|vaṇṇa)sampadaṃ patthayamāno',l): l=re.sub('sampadaṃ ?(?=…)','sampadaṃq',l)
    vs=[]
    def hide(m): vs.append(variant(m[0])); return chr(0xe000+len(vs)-1)
    l=re.sub(r'\{[^{}]*\}',hide,l)
    vp=[]
    for w,x in VPOS.items():
        m=re.search(r'(?i)\b'+w+' ?([\ue000-\ue0ff])',l)
        if m: l=l.replace(m[0],m[0][:len(w)]); vp.append((m[1],x))
    l=re.sub(r'(dhammassa) (?=(?:sahajāta|purejāta|pacchājāta|āhāra|indriya)ṃ(?: |,|…|\.|;|$))','\\1\ue0fe ',l)
    r=LINES.get(l) or run(l)
    for v,x in vp: r=re.sub('(?i)'+x,lambda m:m[0]+' '+v,r,count=1)
    r=finish(r)
    for i,v in enumerate(vs): r=r.replace(chr(0xe000+i),v)
    r=r.replace(' \ue0fe',' условием:').replace('\ue0fe',' условием:')
    return N(r)
def finish(r):
    r=re.sub(CL+'?@UPA@',CL+' как производная материальная форма',r); r=r.replace(' @UPA@',' как производная материальная форма')
    r=re.sub('(?<=[а-яё]) \x02',', ',r).replace('\x02',''); r=re.sub(CL+'+',CL,r); r=re.sub(CL+r'(?=»)','',r)
    r=re.sub(CL+r'(?=\s*(?:[,.;…?!)(\]\ue000-\ue0fd]|$))','',r); r=r.replace(CL,',')
    r=r.replace('элемента ума, элемента умственного сознания и связанных с ним ','элемента ума, элемента умственного сознания и связанных с ними ')
    r=re.sub(r',(?=…[^,]*$|… |\))','',r) if re.search(r',(… |\))',r) else r
    r=re.sub(r'(?i)(в момент перерождения(?: без корней)?|у существ без восприятия|в мире без форм)(?= обусловленн)',r'\1,',r)
    r=re.sub(r'(?i)(другой человек|архат|благородные|обучающиеся|обычные люди) (?=сделав |выйдя )',r'\1, ',r)
    r=re.sub('жадностью не связанн[а-я]+ с','жадностью, не связанной с',r)
    r=re.sub(r'(сопровождаем\w+) унынием, сопровождаем\w+ колебанием',r'\1 унынием, колебанием',r)
    r=r.replace('съедаемое питание','съедаемую пищу').replace('съедаемого питания','съедаемой пищи').replace('жилище, являются','жилище являются').replace(', очищения, пути, плода, условием',', очищения, пути, плода условием')
    r=re.sub(r'(?<=[а-яё)]\. )[а-яё]',lambda m:m[0].upper(),r)
    r=re.sub(r'(условием по типу [а-я ]+?) совозникшее, (?=предшествующее|последующее)',r'\1: совозникновение, ',r)
    r=re.sub(r'((?:человек )?)(рассматрива\w+ с прозрением) ?([^,.;…]*?) ?как непостоянное……',lambda m:(m[3]+' ' if m[3] else '')+'как непостоянное… '+m[1]+m[2]+'…',r)
    r=r.replace('……','…').replace('….','…')                                       # as in the earlier Russian books
    r=re.sub(r'\bк (?=втор)','ко ',r); r=re.sub(r'\b([Сс]) (?=злоб)',r'\1о ',r)
    r=re.sub(r'предшествующее возникновение, (?=человек наслаждается глазом)','предшествующее возникновение: ',r)
    r=re.sub(r', чтобы противостоять этому, человек ',', человек, чтобы противостоять этому, ',r)
    r=r.replace('привычные омрачения','привычные прежде омрачения')
    r=re.sub(r'(?<=[а-яё]), (обращения ума|очищения|плода|умения различать возможное и невозможное|медитативного достижения плода|производной материальной формы) (?=условием по типу)',r' и \1 ',r); r=re.sub(r'(знания, проникающего в умы|как существа следуют своим действиям|порождённой совершёнными действиями|порождённой умом) и (обращения ума|производной материальной формы) (?=условием)',r'\1, и \2 ',r)
    r=re.sub(r'((?:с умом[^;.…–]*?, )?)(совершив даяние, приняв нравственные обеты и соблюдя обеты дня упосатхи), у испытывающего сожаление возникает уныние',r'если человек, \1\2, испытывает сожаление, у него возникает уныние',r)
    r=re.sub(r'(сопровождаем\w+ восторгом), (сопровождаем\w+ счастьем)(?=[,;.…]| возник)',r'\1 и \2',r)
    r=re.sub(r' и (знания [^,.;…]{3,60}?)(?=(?:,| и) обращения ума)',r', \1',r); r=re.sub(r' и (телесного приятного, телесной боли и )',r', \1',r)
    r=re.sub(r'(?i)(в момент перерождения(?: без корней)?|у существ без восприятия|в мире без форм) (?=опираясь)',r'\1, ',r)
    r=r.replace('говорит сеющее раздор','говорит слова, сеющие раздор').replace('говорит грубое','говорит грубые слова').replace('сказав сеющее раздор','сказав слова, сеющие раздор').replace('сказав грубое','сказав грубые слова')
    r=r.replace(',, ',', ')
    return re.sub(' +([,.;…?])',r'\1',r).replace('  ',' ')
def lineg_i(g): return False
def run(l):
    toks=[(m.lastgroup,m[0]) for m in TOK.finditer(l)]
    if ''.join(t for _,t in toks)!=l: raise Miss('marks '+l[:80])
    tk=[]
    for k_,(g,t) in enumerate(toks):                              # arahā utuṃ… bhojanaṃ… senāsanaṃ upanissāya: the one who acts stands apart from the list
        m=re.fullmatch(r'( ?)(paro|arahā|puthujjanā|ariyā|sekkhā) (.+?)( ?)',t,re.I) if g=='text' and toks[k_+1:k_+2] and toks[k_+1][0] in('pe','dots') else None
        m=m or (re.fullmatch(r'( ?)(sekkhā vā puthujjanā vā) (.+?)( ?)',t,re.I) if g=='text' and toks[k_+1:k_+2] and toks[k_+1][0] in('pe','dots') else None)
        if m and is_noun_only(m[3]) and acc(m[3]) and not m[3].startswith('hetū'): tk+=[('text',m[1]+m[2]+' '),('text',m[3]+m[4])]
        else: tk.append((g,t))
    toks=tk
    clean=not re.search('paccayena|vipassan?ti|assāden?ti|uppāden?ti|upanissāya|garuṃ',l); LG=[None]; runnm=False
    m_=re.search(r'dhammaṃ (paṭicca|paccayā|nissāya|saṃsaṭṭho|sahajāto|sampayutto) ',l)
    if m_: SEC[0]=m_[1]
    elif 'paccayena paccayo' in l: SEC[0]=None
    out=''; st=State(); st.dots=False; q=False; k=0; gov=None; rel=None
    while k<len(toks):
        g,t=toks[k]
        if g=='text':
            s=t.strip()
            if not s: out+=t; k+=1; continue
            cap=s[0].isupper(); s=low(s)
            if s.startswith('siyā '): q=True; s=s[5:]
            aft=toks[k+1][0] if k+1<len(toks) else ''
            st.look=None; st.dots=bool(k and toks[k-1][0] in('dots','pe'))
            pre=''
            NM={'bāhiraṃ':'относящийся к внешнему','āhārasamuṭṭhānaṃ':'порождённый питанием','utusamuṭṭhānaṃ':'порождённый температурой'}
            lineg=gov or LG[0] or SEC[0]; st.accg=None if rel=='D' or not clean else lineg; st.run=bool(runnm) and not s.startswith('asaññasattānaṃ'); runnm_=runnm; runnm=s in NM
            if rel!='D' and s in NM and lineg and lineg!='paṭicca':
                b=(''if runnm_ else {'pac':'обусловленные ','nis':'опираясь на ','sah':'совозникшие с ','saṃ':'соединённые с ','sam':'связанные с '}[lineg[:3]])+(NM[s] if lineg=='nissāya' else phrase(NM[s],'I'))
            elif rel=='D' and s in NM: b=NM[s]                       # … eko khandho … ekaṃ mahābhūtaṃ … bāhiraṃ … paccayena paccayo
            elif s=='pañcaviññāṇasahagataṃ' and aft in('pe','dots'): b='в зависимости от сопровождаемого пятью видами сознания'
            elif s not in WHOLE and is_noun_only(s) and not count(s):
                # what governs this name? the next piece that is more than a name says it
                j=k+1; hop=False
                while j+1<len(toks) and toks[j][0] in('pe','dots','comma') and toks[j+1][0]=='text':
                    z=low(toks[j+1][1].strip())
                    if is_noun_only(z): 
                        if any(case(w)=='G' for w in z.split(' ')) and not acc(z): break
                        j+=2; continue
                    zs=z.replace('garuṃ katvā','garuṃ_katvā').split(' ')
                    n=next((n for n,w in enumerate(zs) if w in REL or w in VERB or w in('aniccato','aniccatope') or ena(w) or w in('uppajjati','uppajjanti') or w in WHO or rel_after(w)),None)
                    if n and ('katvā' in zs[:n] or 'datvā' in zs[:n]): n=None           # uposathakammaṃ katvā taṃ garuṃ katvā: the names before go with the giving
                    if n is not None and (n or zs[0] in REL or zs[0] in('aniccato','aniccatope')) and acc(s) and (not n or acc(' '.join(zs[:n]))) and not zs[0] in('paṭisandhikkhaṇe','asaññasattānaṃ','taṃ') or n is not None and n and acc(s) and zs[0]=='asaññasattānaṃ':
                        w=zs[n]
                        if w in REL and w!='paccayā': st.look=REL[w][1]; hop=('R',w)
                        elif w=='paccayā': st.look='I'; hop=('R',w)
                        elif w in('assādeti','assādenti'): st.look='I'; hop=('V',w)
                        elif w in VERB or w in('aniccato','aniccatope'): st.look='A'; hop=('V',w)
                    break
                if gov and re.fullmatch('dve khandhe( ca)?|dve mahābhūte' if st.look else '\\w+ khandhe( ca)?|dve mahābhūte',s) and toks[k+1:k+2] and toks[k+1][0]=='pe': st.look=REL[gov][1] if gov in REL else 'I'; hop=('R',gov) if gov in REL else ('P','соединённые с ' if gov.startswith('saṃ') else 'совозникшие с '); st.once=True
                if re.fullmatch('(?:\\w+ )?upādārūpaṃ',s) and k>1 and toks[k-1][0] in('pe','dots') and gov and toks[k+1:k+2] and toks[k+1][0]=='comma' and toks[k+2:k+3] and re.match(' ?(vatthuṃ|cakkhāyatanaṃ) ',toks[k+2][1]): hop=False; st.look=None; st.prefixed=False
                if gov and k>1 and toks[k-1][0]=='comma' and re.fullmatch('(?:\\w+ )?(kaṭattārūpaṃ|upādārūpaṃ)',s) and toks[k-2][1].strip().endswith('rūpaṃ') and toks[k+1:k+2] and toks[k+1][0]=='comma': hop=False; st.look=None; st.prefixed=False          # … rūpaṃ, kaṭattārūpaṃ, upādārūpaṃ, vatthuṃ paccayā: things that arise
                if not hop and st.vb and all(z in SENSE for z in s.split(' ')) and aft in('pe','dots'): st.look=st.vb
                if hop:
                    if hop[0]=='R' and not st.prefixed:
                        pr=REL[hop[1]][0] if hop[1] in REL else ''
                        pre=('обусловленные ' if pr=='PART' else pr+' ' if pr else ''); st.prefixed=True
                    elif hop[0]=='V': st.prefixed='obj'
                    elif hop[0]=='P': pre=hop[1]
                    b=pre+piece(s,st,aft)
                    if hop[0]=='R': st.names+=0
                    if getattr(st,'once',False): st.prefixed=False; st.once=False; st.names=0
                    if toks[k+3:k+4] and low(toks[k+2][1].strip()).startswith('asaññasattānaṃ'): st.prefixed=False
                else: b=piece(s,st,aft)
            else:
                b=piece(s,st,aft)
            if rel=='D' and s in('dve khandhe','dve khandhe ca'): b='две совокупности'          # a slip for khandhā
            if not st.vb: st.vb='A' if re.search('aniccat|vipassan?ti',s) else 'I' if re.search('assāden?ti',s) else None
            rel='D' if re.search(r'paccayena( |$)',s) else 'R' if re.search(r'(^| )(paṭicca|paccayā|\w*saṃsaṭṭh\w*|uppajjati)( |$)',s) else rel
            for w in s.split(' '):
                if w in('paṭicca','paccayā','nissāya') or rel_after(w) in('saṃsaṭṭh','sahajāt') and w.endswith(('o','ā')): gov=w; LG[0]=w
            if cap: b=up(b)
            out+=(' ' if t.startswith(' ') else '')+b+(' ' if t.endswith(' ') else '')
        elif g=='stop':
            out+='?' if q else '.'; q=False
            n=State(); n.dots=False; n.obj=st.obj; n.who=st.who; n.subj='p' if st.subj=='p' else None; st=n; gov=None
        elif g=='semi': out+=';'; st.opened=False; st.names=0
        elif g=='dash': out+='–'; o=st.obj; sb=None; st=State(); st.dots=False
        elif g=='pe': out+='…'
        elif g=='par': out+=paren(t)
        elif g=='dots': out+='…'
        elif g=='var': out+=t
        else: out+=','
        k+=1
    return out
IDR=re.compile(r' (\^[\w-]+)\s*$')
def head(h):
    m=re.fullmatch(r'(#+) (.+)',h); x=m[2]
    if x in HEADS: return m[1]+' '+HEADS[x]
    import heads_ru; r=heads_ru.head(x)
    if not r: raise Miss(f'heading «{x}»')
    return m[1]+' '+r
def text(s,miss=None):
    out=[]
    for l in N(s).replace('\r','').split('\n'):
        if not l.strip(): out.append(''); continue
        m=IDR.search(l); b=l[:m.start()] if m else l; i=' '+m[1] if m else ''
        try:
            try: r=post7.head(head(b)) if b.startswith('#') else post7.post(line(post7.pre(b)))
            except (IndexError,TypeError,KeyError,AttributeError) as e:
                import traceback; raise Miss('not understood: '+repr(e)+traceback.format_exc().split('\n')[-3])
        except Miss as e:
            if miss is None: raise Miss(f'{e} ||| {l[:200]}')
            miss.append((i.strip(),str(e),b[:160])); r='⟦'+b+'⟧'
        out.append(r+i)
    return '\n'.join(out)
