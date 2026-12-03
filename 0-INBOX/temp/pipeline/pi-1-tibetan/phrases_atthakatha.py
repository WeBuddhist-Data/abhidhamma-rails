"""The commentary chapter (1-4-0 onward): the extraction of meanings."""
import re

from phrases_lokuttara import table
from phrases_nikkhepa import TERM

HEADS = {"1-4-0": "དོན་བཤད་པའི་ལེའུ།", "1-4-1-0": "གསུམ་ཚན་གྱི་དོན་བསྡུ་བ།", "1-4-2-0": "གཉིས་ཚན་གྱི་དོན་བསྡུ་བ།"}


def stem(s):
    return re.sub(r"(aṃ|o|ā|a|ī|i|e|ino|ū)$", "", " ".join(w.replace("hetu", "hetū") if w == "hetu" else w for w in s.split()))


BY = {}
for _k, _v in TERM.items():
    BY.setdefault(stem(_k), _v)


def term(s):
    return BY.get(stem(s))


def quoted(s):
    """'X-tipi' / 'X-ti': Pali term closed by the quotation particle."""
    m = re.fullmatch(r"(.+?)(tipi|ti)", s)
    if not m:
        return None
    body = m[1]
    body = body.removesuffix(" cā").removesuffix(" ca") if re.search(r" cā?$", body) else body
    bo = term(body) or term(re.sub(r"an$", "aṃ", body)) or term(re.sub(r"n$", "ṃ", body))
    if not bo and re.search(r" cā?$", m[1]):
        bo = term(m[1][: m[1].rfind(" ")] + " ca")
    bo = bo and bo + ("་ཡིན" if bo.endswith("་ཡང") else "")
    return bo and bo + ("་ཞེས་ཀྱང" if m[2] == "tipi" else "་ཞེས")


X = {}


def translate(c):
    if c in X:
        return X[c]
    q = quoted(c)
    if q:
        return q
    for pre, bo in [("ime dhammā na vattabbā ", "ཆོས་འདི་དག་ནི་"), ("ime dhammā siyā ", "ཆོས་འདི་དག་ནི་ཁ་ཅིག་"),
                    ("siyā na vattabbā ", "ཁ་ཅིག་ནི་"), ("siyā ", "ཁ་ཅིག་ནི་"), ("na vattabbā ", ""), ("na vattabbo ", "")]:
        if c.startswith(pre):
            rest = c[len(pre):]
            if "vattabbā " in pre:
                v = quoted(rest)
                if v:
                    return bo + v + "་བརྗོད་པར་མི་བྱ"
            else:
                v = term(rest) or term(rest.replace("pītisahagataṃ", "pītisahagatā"))
                if v:
                    return bo + v + ("་ཡིན" if bo else "")
    m = re.fullmatch(r"(.+?) dhammā na vattabbā", c)
    if m and term(m[1]):
        return f"{term(m[1])}་ཡིན་པའི་ཆོས་རྣམས་ནི་བརྗོད་པར་མི་བྱ"
    if term(c):
        return term(c)
    return None


# ---- sets of mind moments ----
K, A, V, KR = "དགེ་བ", "མི་དགེ་བ", "རྣམ་སྨིན", "བྱ་བ"
SKY = "སེམས་སྐྱེས་པ"
LOBHA = "ཆགས་པ་དང་ལྷན་ཅིག་པའི་" + SKY
WRONG = "ལྟ་བ་དང་མཚུངས་པར་ལྡན་པ"
NOWRONG = "ལྟ་བ་དང་མི་ལྡན་པ"
DOM = "ཡིད་མི་བདེ་བ་དང་ལྷན་ཅིག་པའི་" + SKY
VIC, UDD = "ཐེ་ཚོམ་དང་ལྷན་ཅིག་པ", "རྒོད་པ་དང་ལྷན་ཅིག་པ"
ARISE = "ལ་སྐྱེ"
FOUR = "ས་བཞིའི་"
THREE = "ས་གསུམ་གྱི་"
KV = "དགེ་བ་དང་རྣམ་སྨིན་དང་བྱ་བ་ལས"
KONLY = "དགེ་བ་དང་རྣམ་སྨིན་ལས"
X.update(table(f"""
catūsu bhūmīsu kusalaṃ|{FOUR}དགེ་བ
dvādasa akusalacittuppādā|མི་དགེ་བའི་{SKY}་བཅུ་གཉིས
dvādasākusalacittuppādā|མི་དགེ་བའི་{SKY}་བཅུ་གཉིས
catūsu bhūmīsu vipāko|{FOUR}{V}
tīsu bhūmīsu kiriyābyākataṃ|{THREE}{KR}་ལུང་དུ་མ་བསྟན་པ
tīsu bhūmīsu vipāko|{THREE}{V}
tīsu bhūmīsu kusalaṃ|{THREE}{K}
rūpañca|གཟུགས་ཀྱང་ངོ
catūsu bhūmīsu kusalaṃ akusalaṃ|{FOUR}{K}་དང་{A}
akusalaṃ|{A}
cattāri ca sāmaññaphalāni|དགེ་སྦྱོང་གི་འབྲས་བུ་བཞི་ཡང
kāmāvacaraṃ kusalaṃ|འདོད་པ་ན་སྤྱོད་པའི་{K}
kāmāvacarakusalato cattāro somanassasahagatacittuppādā|འདོད་སྤྱོད་{K}་ལས་ཡིད་བདེ་དང་ལྷན་ཅིག་པའི་{SKY}་བཞི
kāmāvacarakusalato cattāro upekkhāsahagatacittuppādā|འདོད་སྤྱོད་{K}་ལས་བཏང་སྙོམས་དང་ལྷན་ཅིག་པའི་{SKY}་བཞི
kāmāvacarakusalato cattāro ñāṇavippayuttacittuppādā|འདོད་སྤྱོད་{K}་ལས་ཡེ་ཤེས་དང་མི་ལྡན་པའི་{SKY}་བཞི
kāmāvacarakusalato cattāro ñāṇasampayuttacittuppādā|འདོད་སྤྱོད་{K}་ལས་ཡེ་ཤེས་དང་ལྡན་པའི་{SKY}་བཞི
kiriyato cattāro ñāṇavippayuttacittuppādā|{KR}་ལས་ཡེ་ཤེས་དང་མི་ལྡན་པའི་{SKY}་བཞི
kiriyato cattāro ñāṇasampayuttacittuppādā|{KR}་ལས་ཡེ་ཤེས་དང་ལྡན་པའི་{SKY}་བཞི
akusalato cattāro kāmāvacarakusalassa vipākato ca kiriyato ca pañca|{A}་ལས་བཞི། འདོད་སྤྱོད་{K}འི་{V}་དང་{KR}་ལས་ལྔ
akusalato cattāro|{A}་ལས་བཞི
akusalato cha|{A}་ལས་དྲུག
akusalato aṭṭha|{A}་ལས་བརྒྱད
kāmāvacarakusalassa vipākato pañca|འདོད་སྤྱོད་{K}འི་{V}་ལས་ལྔ
kāmāvacarakusalassa vipākato cha|འདོད་སྤྱོད་{K}འི་{V}་ལས་དྲུག
kāmāvacarakusalassa vipākato dasa|འདོད་སྤྱོད་{K}འི་{V}་ལས་བཅུ
kāmāvacarakusalassa vipākato dasa cittuppādā|འདོད་སྤྱོད་{K}འི་{V}་ལས་{SKY}་བཅུ
kāmāvacarakusalassa vipākato ekādasa|འདོད་སྤྱོད་{K}འི་{V}་ལས་བཅུ་གཅིག
kāmāvacarakusalassa vipākato ekādasa cittuppādā|འདོད་སྤྱོད་{K}འི་{V}་ལས་{SKY}་བཅུ་གཅིག
akusalassa vipākato eko|{A}འི་{V}་ལས་གཅིག
akusalassa vipākato dve|{A}འི་{V}་ལས་གཉིས
akusalassa vipākato cha|{A}འི་{V}་ལས་དྲུག
akusalassa vipākato satta|{A}འི་{V}་ལས་བདུན
akusalassa vipākato dve kiriyato ekādasa|{A}འི་{V}་ལས་གཉིས། {KR}་ལས་བཅུ་གཅིག
akusalassa vipākato manoviññāṇadhātu upekkhāsahagatā|{A}འི་{V}་ལས་བཏང་སྙོམས་དང་ལྷན་ཅིག་པའི་ཡིད་ཀྱི་རྣམ་ཤེས་ཁམས
kiriyato pañca|{KR}་ལས་ལྔ
kiriyato cha|{KR}་ལས་དྲུག
kiriyato ekādasa|{KR}་ལས་བཅུ་གཅིག
kiriyato cha cittuppādā|{KR}་ལས་{SKY}་དྲུག
kiriyato nava cittuppādā|{KR}་ལས་{SKY}་དགུ
kiriyato ca|{KR}་ལས་ཀྱང་ངོ
vipākato ca kiriyato ca|{V}་དང་{KR}་ལས་ཀྱང་ངོ
cattāro arūpāvacarā kusalato ca vipākato ca kiriyato ca|{KV}་གཟུགས་མེད་སྤྱོད་པ་བཞི
cattāro āruppā kusalato ca vipākato ca kiriyato ca|{KV}་གཟུགས་མེད་པ་བཞི
cattāro āruppā kusalato ca|{K}་ལས་གཟུགས་མེད་པ་བཞི
cattāro āruppā kusalato ca vipākato ca kiriyato ca lokuttaratikatikajjhānā kusalato ca vipākato ca|{KV}་གཟུགས་མེད་པ་བཞི། {KONLY}་འཇིག་རྟེན་ལས་འདས་པའི་གསུམ་གསུམ་པའི་བསམ་གཏན
etthuppannaṃ sukhaṃ vedanaṃ ṭhapetvā|འདིར་སྐྱེས་པའི་བདེ་བའི་ཚོར་བ་བཞག་ནས
etthuppannaṃ dukkhaṃ vedanaṃ ṭhapetvā|འདིར་སྐྱེས་པའི་སྡུག་བསྔལ་གྱི་ཚོར་བ་བཞག་ནས
etthuppannaṃ adukkhamasukhaṃ vedanaṃ ṭhapetvā|འདིར་སྐྱེས་པའི་སྡུག་བསྔལ་ཡང་མིན་བདེ་བ་ཡང་མིན་པའི་ཚོར་བ་བཞག་ནས
etthuppanne vitakkavicāre ṭhapetvā|འདིར་སྐྱེས་པའི་རྟོག་དཔྱོད་བཞག་ནས
etthuppannaṃ vitakkaṃ ṭhapetvā|འདིར་སྐྱེས་པའི་རྟོག་པ་བཞག་ནས
etthuppannaṃ vicāraṃ ṭhapetvā|འདིར་སྐྱེས་པའི་དཔྱོད་པ་བཞག་ནས
etthuppannaṃ pītiṃ ṭhapetvā|འདིར་སྐྱེས་པའི་དགའ་བ་བཞག་ནས
etthuppannaṃ sukhaṃ ṭhapetvā|འདིར་སྐྱེས་པའི་བདེ་བ་བཞག་ནས
etthuppannaṃ upekkhaṃ ṭhapetvā|འདིར་སྐྱེས་པའི་བཏང་སྙོམས་བཞག་ནས
etthuppannaṃ mohaṃ ṭhapetvā|འདིར་སྐྱེས་པའི་གཏི་མུག་བཞག་ནས
etthuppannaṃ lobhaṃ ṭhapetvā|འདིར་སྐྱེས་པའི་ཆགས་པ་བཞག་ནས
etthuppannaṃ paṭighaṃ ṭhapetvā|འདིར་སྐྱེས་པའི་ཁོང་ཁྲོ་བཞག་ནས
etthuppannaṃ parāmāsaṃ ṭhapetvā|འདིར་སྐྱེས་པའི་ཡོངས་འཛིན་བཞག་ནས
etthuppanne hetū ṭhapetvā|འདིར་སྐྱེས་པའི་རྒྱུ་རྣམས་བཞག་ནས
etthuppanne ganthe ṭhapetvā|འདིར་སྐྱེས་པའི་མདུད་པ་རྣམས་བཞག་ནས
etthuppanne upādāne ṭhapetvā|འདིར་སྐྱེས་པའི་ཉེ་ལེན་རྣམས་བཞག་ནས
dve domanassasahagatacittuppādā|ཡིད་མི་བདེ་བ་དང་ལྷན་ཅིག་པའི་{SKY}་གཉིས
dve domanassasahagatacittuppādā etthuppannaṃ mohaṃ ṭhapetvā|{DOM}་གཉིས་ལ་འདིར་སྐྱེས་པའི་གཏི་མུག་བཞག་ནས
dukkhasahagataṃ kāyaviññāṇaṃ|སྡུག་བསྔལ་དང་ལྷན་ཅིག་པའི་ལུས་ཀྱི་རྣམ་ཤེས
dukkhasahagatakāyaviññāṇaṃ|སྡུག་བསྔལ་དང་ལྷན་ཅིག་པའི་ལུས་ཀྱི་རྣམ་ཤེས
tisso ca vedanā|ཚོར་བ་གསུམ་ཡང
yā ca vedanā upekkhā|ཚོར་བ་བཏང་སྙོམས་གང་ཡིན་པ་དང
ya vedanāya sampayuttātipi|ཚོར་བ་དང་མཚུངས་པར་ལྡན་པ་ཞེས་ཀྱང
dukkhāya vedanāya sampayuttātipi|སྡུག་བསྔལ་བའི་ཚོར་བ་དང་མཚུངས་པར་ལྡན་པ་ཞེས་ཀྱང
dvepañcaviññāṇāni|རྣམ་ཤེས་ལྔ་ཚན་གཉིས
pīti ca|དགའ་བ་ཡང་ངོ
pīti na pītisahagatā|དགའ་བ་ནི་དགའ་བ་དང་ལྷན་ཅིག་འབྱུང་བ་མིན
sukhaṃ na sukhasahagataṃ|བདེ་བ་ནི་བདེ་བ་དང་ལྷན་ཅིག་འབྱུང་བ་མིན
rūpañca nibbānañca|གཟུགས་དང་མྱ་ངན་ལས་འདས་པ་ཡང
rūpañca nibbānañca anārammaṇā|གཟུགས་དང་མྱ་ངན་ལས་འདས་པ་ནི་དམིགས་པ་མེད་པའོ
pañcakanaye dutiye jhāne|ལྔ་ཚན་གྱི་ཚུལ་གྱི་བསམ་གཏན་གཉིས་པ་ལ
uppanno ca vicāro rūpañca nibbānañca|སྐྱེས་པའི་དཔྱོད་པ་དང་གཟུགས་དང་མྱ་ངན་ལས་འདས་པ་ཡང
vitakkasahajāto vicāro na vattabbo savitakkasavicārotipi|རྟོག་པ་དང་ལྷན་སྐྱེས་ཀྱི་དཔྱོད་པ་ནི་རྟོག་དཔྱོད་དང་བཅས་པ་ཞེས་ཀྱང་བརྗོད་པར་མི་བྱ
lokuttarapañcakanaye|འཇིག་རྟེན་ལས་འདས་པའི་ལྔ་ཚན་གྱི་ཚུལ་ལ
cattāro diṭṭhigatasampayuttacittuppādā|{WRONG}འི་{SKY}་བཞི
vicikicchāsahagato cittuppādo|{VIC}འི་{SKY}
uddhaccasahagato cittuppādo|{UDD}འི་{SKY}
uddhaccasahagato|{UDD}འི
cittuppādo|{SKY}
cattāro diṭṭhigatavippayuttā|{NOWRONG}་བཞི
lobhasahagatacittuppādā|{LOBHA}
cattāro diṭṭhigatavippayuttā lobhasahagatacittuppādā|{NOWRONG}འི་{LOBHA}་བཞི
cattāro diṭṭhigatavippayuttalobhasahagatacittuppādā|{NOWRONG}འི་{LOBHA}་བཞི
cattāro diṭṭhigatasampayuttalobhasahagatacittuppādā|{WRONG}འི་{LOBHA}་བཞི
aṭṭha lobhasahagatacittuppādā|{LOBHA}་བརྒྱད
aṭṭha lobhasahagatacittuppādā dve domanassasahagatacittuppādā|{LOBHA}་བརྒྱད། {DOM}་གཉིས
vicikicchāsahagato moho|{VIC}འི་གཏི་མུག
uddhaccasahagato moho|{UDD}འི་གཏི་མུག
sabbo kāmāvacarassa vipāko|འདོད་སྤྱོད་ཀྱི་{V}་ཐམས་ཅད
kāmāvacarakiriyābyākataṃ|འདོད་སྤྱོད་ཀྱི་{KR}་ལུང་དུ་མ་བསྟན་པ
kusalābyākatā|དགེ་བ་དང་ལུང་དུ་མ་བསྟན་པ
kiriyāmanodhātu|{KR}འི་ཡིད་ཀྱི་ཁམས
kiriyāhetukamanoviññāṇadhātu somanassasahagatā|ཡིད་བདེ་དང་ལྷན་ཅིག་པའི་{KR}་རྒྱུ་མེད་ཡིད་ཀྱི་རྣམ་ཤེས་ཁམས
kiriyāhetukamanoviññāṇadhātu upekkhāsahagatā|བཏང་སྙོམས་དང་ལྷན་ཅིག་པའི་{KR}་རྒྱུ་མེད་ཡིད་ཀྱི་རྣམ་ཤེས་ཁམས
viññāṇañcāyatanaṃ|རྣམ་ཤེས་མཐའ་ཡས་སྐྱེ་མཆེད
nevasaññānāsaññāyatanaṃ|འདུ་ཤེས་མེད་འདུ་ཤེས་མེད་མིན་སྐྱེ་མཆེད
ākāsānañcāyatanaṃ|ནམ་མཁའ་མཐའ་ཡས་སྐྱེ་མཆེད
ākiñcaññāyatanaṃ|ཅི་ཡང་མེད་པའི་སྐྱེ་མཆེད
sabbaṃ akusalaṃ|{A}་ཐམས་ཅད
catutthassa jhānassa vipāko|བསམ་གཏན་བཞི་པའི་{V}
nibbānaṃ na vattabbaṃ uppannantipi|མྱ་ངན་ལས་འདས་པ་ནི་སྐྱེས་པ་ཞེས་ཀྱང་བརྗོད་པར་མི་བྱ
nibbānaṃ ṭhapetvā sabbe dhammā siyā atītā|མྱ་ངན་ལས་འདས་པ་བཞག་ནས་ཆོས་ཐམས་ཅད་ཁ་ཅིག་འདས་པ
nibbānaṃ na vattabbaṃ atītantipi|མྱ་ངན་ལས་འདས་པ་ནི་འདས་པ་ཞེས་ཀྱང་བརྗོད་པར་མི་བྱ
niyogā anāgatārammaṇā natthi|ངེས་པར་མ་འོངས་པ་ལ་དམིགས་པ་མེད
tisso ca manodhātuyo|ཡིད་ཀྱི་ཁམས་གསུམ་ཡང
anindriyabaddharūpañca nibbānañca ṭhapetvā|དབང་པོ་དང་མ་འབྲེལ་བའི་གཟུགས་དང་མྱ་ངན་ལས་འདས་པ་བཞག་ནས
sabbe dhammā siyā ajjhattā|ཆོས་ཐམས་ཅད་ཁ་ཅིག་ནང
anindriyabaddharūpañca nibbānañca bahiddhā|དབང་པོ་དང་མ་འབྲེལ་བའི་གཟུགས་དང་མྱ་ངན་ལས་འདས་པ་ནི་ཕྱིའོ
cattāro maggā apariyāpannā cattāri ca sāmaññaphalāni|ཁོངས་སུ་མ་གཏོགས་པའི་ལམ་བཞི་དང་དགེ་སྦྱོང་གི་འབྲས་བུ་བཞི
rūpaṃ ṭhapetvā|གཟུགས་བཞག་ནས
ākiñcaññāyatanaṃ na vattabbaṃ ajjhattārammaṇantipi|ཅི་ཡང་མེད་པའི་སྐྱེ་མཆེད་ནི་ནང་ལ་དམིགས་པ་ཞེས་ཀྱང་བརྗོད་པར་མི་བྱ
alobho kusalahetu|མ་ཆགས་པ་དགེ་བའི་རྒྱུ
adoso kusalahetu|ཞེ་སྡང་མེད་པ་དགེ་བའི་རྒྱུ
amoho kusalahetu|གཏི་མུག་མེད་པ་དགེ་བའི་རྒྱུ
catūsu bhūmīsu kusalesu uppajjanti|{FOUR}དགེ་བ་རྣམས་ལ་སྐྱེ
catūsu bhūmīsu kusalesu uppajjati|{FOUR}དགེ་བ་རྣམས་ལ་སྐྱེ
kāmāvacarakusalato cattāro ñāṇavippayutte cittuppāde ṭhapetvā|འདོད་སྤྱོད་{K}་ལས་ཡེ་ཤེས་དང་མི་ལྡན་པའི་{SKY}་བཞི་བཞག་ནས
cattāro ñāṇavippayutte cittuppāde ṭhapetvā|ཡེ་ཤེས་དང་མི་ལྡན་པའི་{SKY}་བཞི་བཞག་ནས
lobho aṭṭhasu lobhasahagatesu cittuppādesu uppajjati|ཆགས་པ་ནི་{LOBHA}་བརྒྱད་{ARISE}
doso dvīsu domanassasahagatesu cittuppādesu uppajjati|ཞེ་སྡང་ནི་{DOM}་གཉིས་{ARISE}
moho sabbākusalesu uppajjati|གཏི་མུག་ནི་{A}་ཐམས་ཅད་{ARISE}
alobho vipākahetu adoso vipākahetu|མ་ཆགས་པ་{V}་གྱི་རྒྱུ། ཞེ་སྡང་མེད་པ་{V}་གྱི་རྒྱུ
amoho vipākahetu|གཏི་མུག་མེད་པ་{V}་གྱི་རྒྱུ
alobho kiriyahetu adoso kiriyahetu|མ་ཆགས་པ་{KR}འི་རྒྱུ། ཞེ་སྡང་མེད་པ་{KR}འི་རྒྱུ
amoho kiriyahetu|གཏི་མུག་མེད་པ་{KR}འི་རྒྱུ
kāmāvacarassa vipākato ahetuke cittuppāde ṭhapetvā|འདོད་སྤྱོད་ཀྱི་{V}་ལས་རྒྱུ་མེད་{SKY}་བཞག་ནས
catūsu bhūmīsu vipākesu uppajjanti|{FOUR}{V}་རྣམས་{ARISE}
catūsu bhūmīsu vipākesu uppajjati|{FOUR}{V}་རྣམས་{ARISE}
kāmāvacarakiriyato ahetuke cittuppāde ṭhapetvā|འདོད་སྤྱོད་ཀྱི་{KR}་ལས་རྒྱུ་མེད་{SKY}་བཞག་ནས
kāmāvacarakiriyato ahetuke cittuppāde|འདོད་སྤྱོད་ཀྱི་{KR}་ལས་རྒྱུ་མེད་{SKY}
tīsu bhūmīsu kiriyesu uppajjanti|{THREE}{KR}་རྣམས་{ARISE}
tīsu bhūmīsu kiriyesu uppajjati|{THREE}{KR}་རྣམས་{ARISE}
ṭhapetvā hetū|རྒྱུ་རྣམས་བཞག་ནས
vicikicchāsahagataṃ uddhaccasahagataṃ mohaṃ ṭhapetvā avasesaṃ akusalaṃ|{VIC}་དང་{UDD}འི་གཏི་མུག་བཞག་ནས་ལྷག་མའི་{A}
kāmāvacarassa vipākato ahetuke cittuppāde ṭhapetvā catūsu bhūmīsu vipāko|འདོད་སྤྱོད་ཀྱི་{V}་ལས་རྒྱུ་མེད་{SKY}་བཞག་ནས་{FOUR}{V}
kāmāvacarassa vipākato ahetuke cittuppāde ṭhapetvā catūsu|འདོད་སྤྱོད་ཀྱི་{V}་ལས་རྒྱུ་མེད་{SKY}་བཞག་ནས་ས་བཞིའི
bhūmīsu vipāko|ས་པའི་{V}
kāmāvacarakiriyato ahetuke cittuppāde ṭhapetvā tīsu bhūmīsu kiriyābyākataṃ|འདོད་སྤྱོད་ཀྱི་{KR}་ལས་རྒྱུ་མེད་{SKY}་བཞག་ནས་{THREE}{KR}་ལུང་དུ་མ་བསྟན་པ
ṭhapetvā tīsu bhūmīsu kiriyābyākataṃ|བཞག་ནས་{THREE}{KR}་ལུང་དུ་མ་བསྟན་པ
pañca ca ahetukamanoviññāṇadhātuyo|རྒྱུ་མེད་ཡིད་ཀྱི་རྣམ་ཤེས་ཁམས་ལྔ་ཡང
dvepañcaviññāṇāni tisso ca manodhātuyo pañca ca ahetukamanoviññāṇadhātuyo|རྣམ་ཤེས་ལྔ་ཚན་གཉིས། ཡིད་ཀྱི་ཁམས་གསུམ། རྒྱུ་མེད་ཡིད་ཀྱི་རྣམ་ཤེས་ཁམས་ལྔ
yattha dve tayo hetū ekato uppajjanti|གང་དུ་རྒྱུ་གཉིས་གསུམ་ལྷན་ཅིག་སྐྱེ་བ
nibbānaṃ|མྱ་ངན་ལས་འདས་པ
sabbe dhammā kenaci viññeyyā|ཆོས་ཐམས་ཅད་འགའ་ཞིག་གིས་རྣམ་པར་ཤེས་པར་བྱ
kāmāsavo aṭṭhasu lobhasahagatesu cittuppādesu uppajjati bhavāsavo catūsu diṭṭhigatavippayuttalobhasahagatesu cittuppādesu|འདོད་པའི་ཟག་པ་ནི་{LOBHA}་བརྒྱད་{ARISE}། སྲིད་པའི་ཟག་པ་ནི་{NOWRONG}འི་{LOBHA}་བཞི་ལ
uppajjati diṭṭhāsavo catūsu diṭṭhigatasampayuttesu cittuppādesu uppajjati|སྐྱེ། ལྟ་བའི་ཟག་པ་ནི་{WRONG}འི་{SKY}་བཞི་{ARISE}
avijjāsavo sabbākusalesu uppajjati|མ་རིག་པའི་ཟག་པ་ནི་{A}་ཐམས་ཅད་{ARISE}
ṭhapetvā āsave avasesaṃ akusalaṃ|ཟག་པ་རྣམས་བཞག་ནས་ལྷག་མའི་{A}
vicikicchāsahagataṃ uddhaccasahagataṃ mohaṃ ṭhapetvā|{VIC}་དང་{UDD}འི་གཏི་མུག་བཞག་ནས
avasesaṃ akusalaṃ|ལྷག་མའི་{A}
dvīsu domanassasahagatesu cittuppādesu uppanno moho|{DOM}་གཉིས་ལ་སྐྱེས་པའི་གཏི་མུག
teva āsavā āsavā ceva sāsavā ca|ཟག་པ་དེ་དག་ཉིད་ཟག་པ་ཡང་ཡིན་ཟག་པ་དང་བཅས་པ་ཡང་ཡིན
ṭhapetvā āsave|ཟག་པ་རྣམས་བཞག་ནས
yattha dve tayo āsavā ekato uppajjanti|གང་དུ་ཟག་པ་གཉིས་གསུམ་ལྷན་ཅིག་སྐྱེ་བ
kāmarāgasaṃyojanaṃ aṭṭhasu lobhasahagatesu cittuppādesu uppajjati|འདོད་ཆགས་ཀྱི་ཀུན་སྦྱོར་ནི་{LOBHA}་བརྒྱད་{ARISE}
paṭighasaṃyojanaṃ dvīsu domanassasahagatesu cittuppādesu uppajjati|ཁོང་ཁྲོའི་ཀུན་སྦྱོར་ནི་{DOM}་གཉིས་{ARISE}
mānasaṃyojanaṃ catūsu diṭṭhigatavippayuttalobhasahagatesu cittuppādesu uppajjati|ང་རྒྱལ་གྱི་ཀུན་སྦྱོར་ནི་{NOWRONG}འི་{LOBHA}་བཞི་{ARISE}
diṭṭhisaṃyojanaṃ catūsu|ལྟ་བའི་ཀུན་སྦྱོར་ནི་བཞི་པོ
diṭṭhigatasampayuttesu cittuppādesu uppajjati|{WRONG}འི་{SKY}་{ARISE}
vicikicchāsaṃyojanaṃ vicikicchāsahagatesu cittuppādesu uppajjati|ཐེ་ཚོམ་གྱི་ཀུན་སྦྱོར་ནི་{VIC}འི་{SKY}་{ARISE}
sīlabbataparāmāsasaṃyojanaṃ catūsu diṭṭhigatasampayuttesu cittuppādesu uppajjati|ཚུལ་བརྟུལ་མཆོག་འཛིན་གྱི་ཀུན་སྦྱོར་ནི་{WRONG}འི་{SKY}་བཞི་{ARISE}
bhavarāgasaṃyojanaṃ catūsu diṭṭhigatavippayuttalobhasahagatesu cittuppādesu uppajjati|སྲིད་འདོད་ཀྱི་ཀུན་སྦྱོར་ནི་{NOWRONG}འི་{LOBHA}་བཞི་{ARISE}
issāsaṃyojanañca macchariyasaṃyojanañca dvīsu domanassasahagatesu cittuppādesu uppajjanti|ཕྲག་དོག་དང་སེར་སྣའི་ཀུན་སྦྱོར་ནི་{DOM}་གཉིས་{ARISE}
avijjāsaṃyojanaṃ sabbākusalesu uppajjati|མ་རིག་པའི་ཀུན་སྦྱོར་ནི་{A}་ཐམས་ཅད་{ARISE}
ṭhapetvā saṃyojane avasesaṃ akusalaṃ|ཀུན་སྦྱོར་རྣམས་བཞག་ནས་ལྷག་མའི་{A}
uddhaccasahagataṃ mohaṃ ṭhapetvā avasesaṃ akusalaṃ|{UDD}འི་གཏི་མུག་བཞག་ནས་ལྷག་མའི་{A}
yattha dve tīṇi saṃyojanāni ekato uppajjanti|གང་དུ་ཀུན་སྦྱོར་གཉིས་གསུམ་ལྷན་ཅིག་སྐྱེ་བ
ṭhapetvā saṃyojane|ཀུན་སྦྱོར་རྣམས་བཞག་ནས
abhijjhākāyagantho|བརྣབ་སེམས་ལུས་ཀྱི་མདུད་པ
abhijjhākāyagantho aṭṭhasu lobhasahagatesu cittuppādesu uppajjati|བརྣབ་སེམས་ལུས་ཀྱི་མདུད་པ་ནི་{LOBHA}་བརྒྱད་{ARISE}
byāpādo kāyagantho dvīsu domanassasahagatesu cittuppādesu uppajjati|གནོད་སེམས་ལུས་ཀྱི་མདུད་པ་ནི་{DOM}་གཉིས་{ARISE}
sīlabbataparāmāso kāyagantho ca|ཚུལ་བརྟུལ་མཆོག་འཛིན་ལུས་ཀྱི་མདུད་པ་དང
idaṃsaccābhiniveso kāyagantho ca catūsu diṭṭhigatasampayuttesu cittuppādesu uppajjanti|འདི་བདེན་མངོན་ཞེན་ལུས་ཀྱི་མདུད་པ་ཡང་{WRONG}འི་{SKY}་བཞི་{ARISE}
ṭhapetvā ganthe|མདུད་པ་རྣམས་བཞག་ནས
catūsu diṭṭhigatavippayuttalobhasahagatesu cittuppādesu uppanno lobho|{NOWRONG}འི་{LOBHA}་བཞི་ལ་སྐྱེས་པའི་ཆགས་པ
dvīsu domanassasahagatesu cittuppādesu uppannaṃ paṭighaṃ|{DOM}་གཉིས་ལ་སྐྱེས་པའི་ཁོང་ཁྲོ
ṭhapetvā ganthe avasesaṃ akusalaṃ|མདུད་པ་རྣམས་བཞག་ནས་ལྷག་མའི་{A}
yattha diṭṭhi ca lobho ca ekato uppajjanti|གང་དུ་ལྟ་བ་དང་ཆགས་པ་ལྷན་ཅིག་སྐྱེ་བ
kāmacchandanīvaraṇaṃ aṭṭhasu lobhasahagatesu cittuppādesu uppajjati|འདོད་འདུན་སྒྲིབ་པ་ནི་{LOBHA}་བརྒྱད་{ARISE}
byāpādanīvaraṇaṃ dvīsu domanassasahagatesu cittuppādesu uppajjati|གནོད་སེམས་སྒྲིབ་པ་ནི་{DOM}་གཉིས་{ARISE}
thinamiddhanīvaraṇaṃ sasaṅkhārikesu akusalesu uppajjati|རྨུགས་གཉིད་སྒྲིབ་པ་ནི་འདུ་བྱེད་དང་བཅས་པའི་{A}་རྣམས་{ARISE}
uddhaccanīvaraṇaṃ uddhaccasahagatesu cittuppādesu uppajjati|རྒོད་པའི་སྒྲིབ་པ་ནི་{UDD}འི་{SKY}་{ARISE}
kukkuccanīvaraṇaṃ dvīsu domanassasahagatesu cittuppādesu uppajjati|འགྱོད་པའི་སྒྲིབ་པ་ནི་{DOM}་གཉིས་{ARISE}
vicikicchānīvaraṇaṃ vicikicchāsahagatesu cittuppādesu uppajjati|ཐེ་ཚོམ་སྒྲིབ་པ་ནི་{VIC}འི་{SKY}་{ARISE}
avijjānīvaraṇaṃ sabbākusalesu uppajjati|མ་རིག་སྒྲིབ་པ་ནི་{A}་ཐམས་ཅད་{ARISE}
ṭhapetvā nīvaraṇe avasesaṃ akusalaṃ|སྒྲིབ་པ་རྣམས་བཞག་ནས་ལྷག་མའི་{A}
ṭhapetvā nīvaraṇe|སྒྲིབ་པ་རྣམས་བཞག་ནས
yattha dve tīṇi nīvaraṇāni ekato uppajjanti|གང་དུ་སྒྲིབ་པ་གཉིས་གསུམ་ལྷན་ཅིག་སྐྱེ་བ
ime dhammā nīvaraṇasampayuttā ceva no ca|ཆོས་འདི་དག་ནི་སྒྲིབ་པ་དང་མཚུངས་པར་ལྡན་པ་ཡང་ཡིན
nīvaraṇā|སྒྲིབ་པ་མ་ཡིན་པའོ
diṭṭhiparāmāso catūsu diṭṭhigatasampayuttesu cittuppādesu uppajjati|ལྟ་བའི་ཡོངས་འཛིན་ནི་{WRONG}འི་{SKY}་བཞི་{ARISE}
ṭhapetvā parāmāsaṃ avasesaṃ akusalaṃ|ཡོངས་འཛིན་བཞག་ནས་ལྷག་མའི་{A}
cattāri ca sāmaññaphalāni nibbānañca|དགེ་སྦྱོང་གི་འབྲས་བུ་བཞི་དང་མྱ་ངན་ལས་འདས་པ་ཡང
parāmāso na vattabbo|ཡོངས་འཛིན་ནི་བརྗོད་པར་མི་བྱ
so eva parāmāso parāmāso ceva parāmaṭṭho ca|ཡོངས་འཛིན་དེ་ཉིད་ཡོངས་འཛིན་ཡང་ཡིན་ཡོངས་སུ་བཟུང་བ་ཡང་ཡིན
parāmāsā ca parāmāsasampayuttā ca dhammā na vattabbā|ཡོངས་འཛིན་དང་དེ་དང་མཚུངས་ལྡན་གྱི་ཆོས་རྣམས་ནི་བརྗོད་པར་མི་བྱ
yaṃ vā panaññampi atthi rūpaṃ cittajaṃ cittahetukaṃ cittasamuṭṭhānaṃ|ཡང་ན་སེམས་ལས་སྐྱེས་པ་སེམས་ཀྱི་རྒྱུ་ཅན་སེམས་ལས་ཀུན་ཏུ་བྱུང་བའི་གཟུགས་གཞན་གང་ཡོད་པ
kāmupādānaṃ aṭṭhasu lobhasahagatesu cittuppādesu uppajjati|འདོད་པའི་ཉེ་ལེན་ནི་{LOBHA}་བརྒྱད་{ARISE}
diṭṭhupādānañca sīlabbatupādānañca attavādupādānañca catūsu diṭṭhigatasampayuttesu cittuppādesu uppajjanti|ལྟ་བ་དང་ཚུལ་བརྟུལ་དང་བདག་ཏུ་སྨྲ་བའི་ཉེ་ལེན་ནི་{WRONG}འི་{SKY}་བཞི་{ARISE}
ṭhapetvā upādāne avasesaṃ akusalaṃ|ཉེ་ལེན་རྣམས་བཞག་ནས་ལྷག་མའི་{A}
māno catūsu diṭṭhigatavippayuttalobhasahagatesu cittuppādesu uppajjati|ང་རྒྱལ་ནི་{NOWRONG}འི་{LOBHA}་བཞི་{ARISE}
diṭṭhi catūsu diṭṭhigatasampayuttesu cittuppādesu uppajjati|ལྟ་བ་ནི་{WRONG}འི་{SKY}་བཞི་{ARISE}
vicikicchā vicikicchāsahagatesu cittuppādesu uppajjati|ཐེ་ཚོམ་ནི་{VIC}འི་{SKY}་{ARISE}
thinaṃ sasaṅkhārikesu akusalesu uppajjati|རྨུགས་པ་ནི་འདུ་བྱེད་དང་བཅས་པའི་{A}་རྣམས་{ARISE}
uddhaccañca ahirikañca anottappañca sabbākusalesu uppajjanti|རྒོད་པ་དང་ངོ་ཚ་མེད་པ་དང་ཁྲེལ་མེད་པ་ནི་{A}་ཐམས་ཅད་{ARISE}
ṭhapetvā kilese avasesaṃ akusalaṃ|ཉོན་མོངས་རྣམས་བཞག་ནས་ལྷག་མའི་{A}
tīsu bhūmīsu kiriyābyākataṃ sabbañca rūpaṃ|{THREE}{KR}་ལུང་དུ་མ་བསྟན་པ་དང་གཟུགས་ཐམས་ཅད
yattha dve tayo kilesā ekato uppajjanti|གང་དུ་ཉོན་མོངས་གཉིས་གསུམ་ལྷན་ཅིག་སྐྱེ་བ
lokuttaradukadukajjhānā kusalato ca vipākato ca pīti ca|{KONLY}་འཇིག་རྟེན་ལས་འདས་པའི་གཉིས་གཉིས་པའི་བསམ་གཏན་དང་དགའ་བ་ཡང
atthuddhāro niṭṭhito|དོན་བསྡུ་བ་རྫོགས་སོ
dhammasaṅgaṇīpakaraṇaṃ niṭṭhitaṃ|ཆོས་ཡང་དག་པར་བསྡུས་པའི་རབ་ཏུ་བྱེད་པ་རྫོགས་སོ
"""))

# ---- groups of jhanas ----
_ORD = {"paṭhamaṃ": "དང་པོ", "dutiyaṃ": "གཉིས་པ", "catutthaṃ": "བཞི་པ"}
_SPHERE = {"rūpāvacara": "གཟུགས་སྤྱོད་ཀྱི", "lokuttara": "འཇིག་རྟེན་ལས་འདས་པའི"}
_GROUP = {"tikacatukka": "གསུམ་པ་དང་བཞི་པའི", "tikatika": "གསུམ་གསུམ་པའི", "dukatika": "གཉིས་པ་དང་གསུམ་པའི",
          "ekakaduka": "གཅིག་པ་དང་གཉིས་པའི", "dukaduka": "གཉིས་གཉིས་པའི", "catukkapañcaka": "བཞི་པ་དང་ལྔ་པའི"}
for _s, _sv in _SPHERE.items():
    for _tail, _tv in [(" kusalato ca vipākato ca kiriyato ca", KV), (" kusalato ca vipākato ca", KONLY),
                       (" kusalato ca kiriyato ca", "དགེ་བ་དང་བྱ་བ་ལས"), (" kusalato ca", "དགེ་བ་ལས")]:
        for _g, _gv in _GROUP.items():
            X[f"{_s}{_g}jjhānā{_tail}"] = f"{_tv}་{_sv}་{_gv}་བསམ་གཏན"
        for _o, _ov in _ORD.items():
            X[f"{_s}ṃ {_o} jhānaṃ{_tail}"] = f"{_tv}་{_sv}་བསམ་གཏན་{_ov}"
            X[f"{_o} jhānaṃ{_tail}"] = f"{_tv}་བསམ་གཏན་{_ov}"
        X[f"{_s}catutthaṃ jhānaṃ{_tail}"] = f"{_tv}་{_sv}་བསམ་གཏན་བཞི་པ"
    X[f"{_s}pañcakanaye dutiyaṃ jhānaṃ kusalato ca vipākato ca kiriyato ca"] = f"{KV}་{_sv}་ལྔ་ཚན་ཚུལ་གྱི་བསམ་གཏན་གཉིས་པ"

X.update(table("""
siyā na vattabbaṃ pītisahagatanti|ཁ་ཅིག་ནི་དགའ་བ་དང་ལྷན་ཅིག་འབྱུང་བ་ཞེས་བརྗོད་པར་མི་བྱ
ime dhammā siyā dassanena pahātabbā siyā bhāvanāya pahātabbā|ཆོས་འདི་དག་ནི་ཁ་ཅིག་མཐོང་བས་སྤང་བར་བྱ་བ། ཁ་ཅིག་བསྒོམ་པས་སྤང་བར་བྱ་བ་ཡིན
na appamāṇārammaṇā|ཚད་མེད་པ་ལ་དམིགས་པ་མིན
na maggahetukā|ལམ་གྱི་རྒྱུ་ཅན་མིན
cattāro ariyamaggā na maggārammaṇā|འཕགས་པའི་ལམ་བཞི་ནི་ལམ་ལ་དམིགས་པ་མིན
na maggādhipatino|ལམ་གྱི་བདག་པོ་ཅན་མིན
ime dhammā siyā niyatā siyā aniyatā|ཆོས་འདི་དག་ནི་ཁ་ཅིག་ངེས་པ། ཁ་ཅིག་མ་ངེས་པ་ཡིན
"""))
