"""Names of the states (triads and pairs) for the Russian pi-7 engine.
P: Pāli stem -> Russian in the masculine nominative, with its commas. Checked against the locked termbase by check_cats()."""
import re,sys
from rumorph import Miss,adj,phrase,isadj,learn,NAG
CL='\x01'                                   # a comma that closes a phrase; dropped before another mark
P={k:v for ks,v in {
 'kusal':'благой','akusal':'неблагой','abyākat':'этически неопределённый',
 'kusalākusal':'благой или неблагой','vipāk':'являющийся результатом действий','vipākadhammadhamm':'способный приносить результаты','nevavipākanavipākadhammadhamm':'не являющийся результатом действий и не способный приносить результаты',
 'vipākābyākat':'этически неопределённый, являющийся результатом действий','kiriyābyākat':'этически неопределённый функциональный','kiriy':'функциональный',
 'upādinnupādāniy':'охваченный цеплянием и служащий его объектом','anupādinnupādāniy':'не охваченный цеплянием, но служащий его объектом','anupādinnaanupādāniy':'не охваченный цеплянием и не служащий его объектом',
 'saṃkiliṭṭhasaṃkilesik':'омрачённый и подверженный омрачению','asaṃkiliṭṭhasaṃkilesik':'неомрачённый, но подверженный омрачению','asaṃkiliṭṭhaasaṃkilesik':'неомрачённый и не подверженный омрачению',
 'savitakkasavicār':'с направленной мыслью и удержанием мысли','avitakkavicāramatt':'без направленной мысли, только с удержанием мысли'+CL,'avitakkaavicār':'без направленной мысли и без удержания мысли',
 'pītisahagat':'сопровождаемый восторгом','sukhasahagat':'сопровождаемый счастьем','upekkhāsahagat':'сопровождаемый невозмутимостью',
 'vicikicchāsahagat':'сопровождаемый колебанием','uddhaccasahagat':'сопровождаемый беспокойством',
 'sahetuk':'имеющий корни','ahetuk':'не имеющий корней','hetusampayutt hetusampayuttak':'связанный с корнями','hetuvippayutt':'не связанный с корнями',
 'sanidassan':'видимый','anidassan':'невидимый','sappaṭigh':'способный к соударению','appaṭigh':'не способный к соударению',
 'sanidassanasappaṭigh':'видимый и способный к соударению','anidassanasappaṭigh':'невидимый, но способный к соударению','anidassanaappaṭigh':'невидимый и не способный к соударению',
 'sāsav':'подверженный влечениям','anāsav':'свободный от влечений','saraṇ':'сопряжённый с борьбой','araṇ':'свободный от борьбы',
 'sauttar':'имеющий над собой высшее','anuttar':'не имеющий над собой высшего','niyat':'предопределённый','aniyat':'непредопределённый','micchattaniyat':'предопределённо ведущий к ложному',
 'sekkh':'относящийся к обучающимся','purim':'предыдущий','pacchim':'последующий','arūp':'нематериальный','rūp':'материальный',
 'cittasamuṭṭhān':'порождённый умом','kaṭatt':'порождённый совершёнными действиями','āhārasamuṭṭhān':'порождённый питанием','utusamuṭṭhān':'порождённый температурой','bāhir':'относящийся к внешнему',
 'sampayutt sampayuttak':'связанный','taṃsampayuttak':'связанный с ним','taṃsamuṭṭhān':'порождённый ими',
 'chandasampayuttak':'связанный с желанием','vīriyasampayuttak':'связанный с усердием','cittasampayuttak':'связанный с умом','vīmaṃsasampayuttak':'связанный с исследованием','jhānasampayuttak':'связанный с медитативным погружением','maggasampayuttak':'связанный с путём',
 'samanantaraniruddh':'только что прекратившийся','samanantaravigat':'только что исчезнувший','paṭuppann':'настоящий','uppann':'возникший','anuppann':'невозникший','pacchājāt':'возникший позже','purejāt':'возникший раньше',
 'pahīn':'устранённый','vikkhambhit':'подавленный','samudāciṇṇ':'привычный','kāyik':'телесный','dibb':'божественный','duṭṭh':'злой','pariyiṭṭhimūlak':'коренящийся в поисках','kabaḷīkār':'съедаемый',
 'paṭham':'первый','dutiy':'второй','tatiy':'третий','catutth':'четвёртый','imass':'этот','sabb':'весь','pisuṇ':'сеющий раздор','pharus':'грубый',
 'sahetukā':'имеющий корни',
 'acetasik':'не сопутствующий уму','cetasik':'сопутствующий уму','aganthaniy':'не подверженный узам','ganthaniy':'подверженный узам','ajjhatt':'внутренний','bahiddh':'внешний','ajjhattik':'относящийся к внутреннему','ajjhattārammaṇ':'с внутренним объектом','bahiddhārammaṇ':'с внешним объектом',
 'aniyyānik':'не ведущий к освобождению','niyyānik':'ведущий к освобождению','anupādinn':'не охваченный цеплянием','upādinn':'охваченный цеплянием','anupādāniy':'не служащий объектом цепляния','upādāniy':'служащий объектом цепляния',
 'anāgat':'будущий','atīt':'прошлый','paccuppann':'настоящий','anāgatārammaṇ':'с будущим объектом','atītārammaṇ':'с прошлым объектом','paccuppannārammaṇ':'с настоящим объектом','anārammaṇ':'не имеющий объекта','sārammaṇ':'имеющий объект',
 'anīvaraṇiy':'не подверженный помехам','nīvaraṇiy':'подверженный помехам','apacayagām':'ведущий к убыванию','ācayagām':'ведущий к накоплению','nevācayagāmināpacayagām':'не ведущий ни к накоплению, ни к убыванию',
 'apariyāpann':'не принадлежащий к кругам существования','pariyāpann':'принадлежащий к кругам существования','aparāmaṭṭh':'не затронутый искажениями','parāmaṭṭh':'затронутый искажениями','appaccay':'не имеющий условий','sappaccay':'имеющий условия',
 'appamāṇ':'безмерный','paritt':'ограниченный','mahaggat':'возвышенный','appamāṇārammaṇ':'с безмерным объектом','parittārammaṇ':'с ограниченным объектом','mahaggatārammaṇ':'с возвышенным объектом',
 'appītik':'без восторга','sappītik':'с восторгом','avicār':'без удержания мысли','savicār':'с удержанием мысли','avitakk':'без направленной мысли','savitakk':'с направленной мыслью',
 'arūpāvacar':'относящийся к миру без форм','rūpāvacar':'относящийся к миру форм','kāmāvacar':'относящийся к миру чувственных желаний','asaññojaniy':'не подверженный оковам','saññojaniy':'подверженный оковам','asaṃkilesik':'не подверженный омрачению','saṃkilesik':'подверженный омрачению','asaṃkiliṭṭh':'неомрачённый','saṃkiliṭṭh':'омрачённый',
 'asaṅkhat':'необусловленный','saṅkhat':'обусловленный','asekkh':'относящийся к завершившим обучение','nevasekkhanāsekkh':'не относящийся ни к обучающимся, ни к завершившим обучение',
 'cittasahabh':'сосуществующий с умом','cittasampayutt':'связанный с умом','cittavippayutt':'не связанный с умом','cittasaṃsaṭṭh':'соединённый с умом','cittavisaṃsaṭṭh':'не соединённый с умом','cittānuparivatt':'следующий за умом',
 'cittasaṃsaṭṭhasamuṭṭhān':'соединённый с умом и порождённый им','cittasaṃsaṭṭhasamuṭṭhānasahabh':'соединённый с умом, порождённый им и сосуществующий с ним','cittasaṃsaṭṭhasamuṭṭhānānuparivatt':'соединённый с умом, порождённый им и следующий за ним',
 'ganthasampayutt':'связанный с узами','ganthavippayutt':'не связанный с узами','āsavasampayutt':'связанный с влечениями','āsavavippayutt':'не связанный с влечениями','saññojanasampayutt':'связанный с оковами','saññojanavippayutt':'не связанный с оковами','kilesasampayutt':'связанный с омрачениями','kilesavippayutt':'не связанный с омрачениями',
 'nīvaraṇasampayutt':'связанный с помехами','nīvaraṇavippayutt':'не связанный с помехами','parāmāsasampayutt':'связанный с искажениями','parāmāsavippayutt':'не связанный с искажениями','upādānasampayutt':'связанный с цепляниями','upādānavippayutt':'не связанный с цепляниями',
 'ganthavippayuttaganthaniy':'не связанный с узами, но подверженный узам',
 'hīn':'низший','majjhim':'средний','paṇīt':'высший','lokiy':'мирской','lokuttar':'надмирский','maggahetuk':'имеющий корнем путь','maggādhipat':'находящийся под главенством пути','maggārammaṇ':'имеющий объектом путь','sammattaniyat':'предопределённо ведущий к правильному',
 'lobhasahagat':'сопровождаемый жадностью','vippayutt vippayuttak':'несвязанный','sahajāt':'совозникший','nānākkhaṇik':'относящийся к другому моменту','diṭṭhigatavippayutt':'не связанный с приверженностью воззрениям',
 'uppād':'которому предстоит возникнуть'+CL,
 }.items() for k in ks.split()}
NC={'hetu':'корень','āsav':'влечение','kiles':'омрачение','nīvaraṇ':'помеха','parāmās':'искажение','ogh':'поток','yog':'ярмо','upādān':'цепляние','ganth':'узы','saññojan':'оковы','citt':'ум'}   # nouns that are also names of states
_I={v:k for k,v in NAG.items()}
_I.update({'узы':'узами','оковы':'оковами','ум':'умом'})
NCT={k:'являющийся '+_I[v] for k,v in NC.items()}
NEGX={'uppād':'которому не предстоит возникнуть'+CL,'bāhir':'не относящийся к внешнему','ajjhattik':'не относящийся к внутреннему','arūpāvacar':'не относящийся к миру без форм','rūpāvacar':'не относящийся к миру форм','kāmāvacar':'не относящийся к миру чувственных желаний'}
learn({w.strip(',') for t in list(P.values()) for w in t.replace(CL,'').split() if isadj(w.strip(','))})
FEEL={'sukhāya':'связанный с приятным чувством','dukkhāya':'связанный с болезненным чувством','adukkhamasukhāya':'связанный с ни болезненным, ни приятным чувством'}
PRE={'благой или неблагой','этически неопределённый','этически неопределённый функциональный','только что прекратившийся','только что исчезнувший','связанный с ним','порождённый ими'}
def kind(t):
    if t.startswith(('с ','без ')): return 'prep'
    if t in PRE or ' ' not in t: return 'pre'
    return 'post'
def _unused(): pass
def ins(t):
    """masculine instrumental, for «не являющийся …»"""
    return phrase(t,'I')
def neg(t):
    if t.startswith('являющийся '): return 'не '+t
    if kind(t)=='prep': return 'не являющийся явлением '+t
    return 'не являющийся '+ins(t)
def dbl(t):
    """t: a negated name -> not one of those"""
    return 'не относящийся к «'+phrase(t.rstrip(CL),'D','p')+'»'
ENDS=['assa','ānañca','ānaṃ','ena','āya','ussa','ūnaṃ','unaṃ','issa','īnaṃ','ino','iyā','uyā','āni','ehi','esu','aṃ','uṃ','iṃ','o','ā','e','ū','ī','u','i','a']
def clit(w):
    """strip ca, eva, pi: (word, has ca)"""
    if w=='pañca': return w,False
    for a in('ñceva','ñca'):
        if w.endswith(a): return w[:-len(a)]+'ṃ',True
    return w,False
def stems(w):
    for e in ENDS:
        if w.endswith(e) and len(w)>len(e)+1: yield w[:-len(e)]
def base(s):
    """name of the stem s, None if unknown"""
    if s in P: return P[s]
    if s.endswith('yuttak') and s[:-2] in P: return P[s[:-2]]
    if s in NCT: return NCT[s]
INDECL={'upādā':'производный','noupādā':'непроизводный','bahiddhā':'внешний'}
INDECL.update({'naupādā':'не являющийся производным','nanoupādā':'не являющийся непроизводным','nabahiddhā':'не являющийся внешним'})
from tbase import TB as _TB
def cat(w):
    """Pāli adjective (without ca) -> Russian name in the masculine nominative, or None"""
    if w in INDECL: return INDECL[w]
    if w.endswith('iyā') and w!='iyā' and cat(w[:-1]+'aṃ'): return cat(w[:-1]+'aṃ')          # upādāniyā: plural, not the feminine of upādāna
    if w in('hetu','hetū','hetuṃ','hetussa','hetūnaṃ'): return NCT['hetu']
    if re.fullmatch('na(hetu|hetū|hetuṃ|hetussa|hetūnaṃ)',w): return neg(NCT['hetu'])
    if re.fullmatch('nana(hetu|hetū|hetuṃ|hetussa|hetūnaṃ)',w): return dbl(neg(NCT['hetu']))
    for s in stems(w):
        if s in NCT: return NCT[s]
        b=base(s)
        if b: return b
        if s.startswith('naneva') and s[2:] in P: return dbl(P[s[2:]])
        for p in('nano','nana'):
            if s.startswith(p) and base(s[4:]): return dbl(neg(base(s[4:])))
        for p in('na','no'):
            if s.startswith(p) and base(s[2:]): return NEGX.get(s[2:]) or neg(base(s[2:]))
        m=re.fullmatch('(nahetu)(sahetuk|ahetuk)',s)
        if m: return 'не являющийся корнем и '+P[m[2]]
        if s.endswith('sahagat'):
            for e in('aṃ','o','ā'):
                if s+e in _TB: return _TB[s+e][0]
def isnc(w): return any(s in NC for s in stems(w)) or w in('hetu','hetū','hetuṃ','hetussa','hetūnaṃ')
AGENT={'dassanena':'видением истины','bhāvanāya':'развитием ума'}
def pahatabba(ws):
    """dassanena pahātabba(hetuka) … at the head of ws -> (Russian, words used, last word) or None"""
    m=re.fullmatch('(na|nana)?(dassanena|bhāvanāya)',ws[0])
    if m and len(ws)>1 and ws[1].startswith('pahātabb'):
        h='hetuk' in ws[1]; a=AGENT[m[2]]; no=bool(m[1])
        t=((f'не имеющий корней, устраняемых {a}' if no else f'имеющий корни, устраняемые {a}') if h else f'{"не " if no else ""}устраняемый {a}')
        if m[1]=='nana': t=dbl(t)
        return t,2,ws[1]
    if ws[0] in('nevadassanena','nanevadassanena') and ws[1:2]==['nabhāvanāya'] and len(ws)>2 and ws[2].startswith('pahātabb'):
        h='hetuk' in ws[2]; a='ни видением истины, ни развитием ума'
        t='не имеющий корней, устраняемых видением истины или развитием ума' if h else f'не устраняемый {a}'
        if ws[0][:3]=='nan': t=dbl(t)
        return t,3,ws[2]
    m=re.fullmatch('(na|nana)?kenaci',ws[0])
    if m and len(ws)>1 and ws[1].startswith('naviññeyy'):
        t='не познаваемый тем или иным видом сознания'
        return {None:t,'na':dbl(t),'nana':neg(dbl(t))}[m[1]],2,ws[1]
    if m and len(ws)>1 and ws[1].startswith('viññeyy'):
        t='познаваемый тем или иным видом сознания'
        return {None:t,'na':'не '+t,'nana':dbl('не '+t)}[m[1]],2,ws[1]
    m=re.fullmatch('(na|nana)?(sukhāya|dukkhāya|adukkhamasukhāya)',ws[0])
    if m and ws[1:2]==['vedanāya'] and len(ws)>2 and ws[2].startswith('sampayutt'): t=FEEL[m[2]]
    if m and ws[1:2]==['vedanāya'] and len(ws)>2 and ws[2].startswith('sampayutt'): return {None:t,'na':dbl(t) if m[2][0]=='a' else 'не '+t,'nana':dbl('не '+t)}[m[1]],3,ws[2]
def plain(t): return re.sub('[,«»\x01]','',t)
def check_cats(tb):
    """names that differ from the termbase"""
    bad=[]
    for k,v in tb.items():
        w,_=clit(k); t=cat(w)
        if t and not isnc(w) and plain(t) not in [plain(x) for x in v]: bad.append((k,plain(t),v))
    return bad
