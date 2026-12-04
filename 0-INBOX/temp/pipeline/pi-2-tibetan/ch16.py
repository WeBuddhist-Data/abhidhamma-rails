"""Chapter 16: analysis of knowledge."""
import re

from glossary import adj
from lex import table, SYN

HEADS = {}
for i, b in enumerate("གཅིག་ཚན གཉིས་ཚན གསུམ་ཚན བཞི་ཚན ལྔ་ཚན དྲུག་ཚན བདུན་ཚན བརྒྱད་ཚན དགུ་ཚན བཅུ་ཚན".split(), 1):
    HEADS[f"2-16-{i}-0"] = b + "་གྱི་མངོན་པ།"
    HEADS[f"2-16-11-{i}-0"] = b + "་གྱི་བསྟན་པ།"
HEADS["2-16-11-0"] = "མངོན་པ།"
DIGITS = str.maketrans("0123456789", "༠༡༢༣༤༥༦༧༨༩")


def gen(bo):
    if bo.endswith(("པ", "བ", "མོ", "པོ")):
        return bo + "འི"
    if bo.endswith(("ན", "ར", "ལ")):
        return bo + "་གྱི"
    if bo.endswith(("ག", "ང")):
        return bo + "་གི"
    if bo.endswith(("ད", "བ", "ས")):
        return bo + "་ཀྱི"
    return bo + "འི"


def pred(t):
    return adj(t) or adj(t.replace(" ", ""))


X = {}
NUM = {"ekavidhena": "རྣམ་པ་གཅིག", "duvidhena": "རྣམ་པ་གཉིས", "tividhena": "རྣམ་པ་གསུམ", "catubbidhena": "རྣམ་པ་བཞི", "pañcavidhena": "རྣམ་པ་ལྔ",
       "chabbidhena": "རྣམ་པ་དྲུག", "sattavidhena": "རྣམ་པ་བདུན", "aṭṭhavidhena": "རྣམ་པ་བརྒྱད", "navavidhena": "རྣམ་པ་དགུ", "dasavidhena": "རྣམ་པ་བཅུ"}
for p, b in NUM.items():
    X[f"{p} ñāṇavatthu"] = f"{b}་སྒོ་ནས་ཤེས་པའི་གཞི"
    X[f"evaṃ {p} ñāṇavatthu"] = f"དེ་ལྟར་{b}་སྒོ་ནས་ཤེས་པའི་གཞིའོ"
NOUN = dict(SYN)
for row in """
paññā|ཤེས་རབ
cintāmayā paññā|བསམས་པ་ལས་བྱུང་བའི་ཤེས་རབ
sutamayā paññā|ཐོས་པ་ལས་བྱུང་བའི་ཤེས་རབ
bhāvanāmayā paññā|བསྒོམས་པ་ལས་བྱུང་བའི་ཤེས་རབ
dānamayā paññā|སྦྱིན་པ་ལས་བྱུང་བའི་ཤེས་རབ
sīlamayā paññā|ཚུལ་ཁྲིམས་ལས་བྱུང་བའི་ཤེས་རབ
adhisīle paññā|ལྷག་པའི་ཚུལ་ཁྲིམས་ཀྱི་ཤེས་རབ
adhicitte paññā|ལྷག་པའི་སེམས་ཀྱི་ཤེས་རབ
adhipaññāya paññā|ལྷག་པའི་ཤེས་རབ་ཀྱི་ཤེས་རབ
āyakosallaṃ|འཕེལ་བ་ལ་མཁས་པ
apāyakosallaṃ|འགྲིབ་པ་ལ་མཁས་པ
upāyakosallaṃ|ཐབས་ལ་མཁས་པ
atthajāpikā paññā|དོན་སྐྱེད་པར་བྱེད་པའི་ཤེས་རབ
jāpitatthā paññā|དོན་བསྐྱེད་ཟིན་པའི་ཤེས་རབ
dukkhe ñāṇaṃ|སྡུག་བསྔལ་ཤེས་པ
dukkhasamudaye ñāṇaṃ|ཀུན་འབྱུང་ཤེས་པ
dukkhanirodhe ñāṇaṃ|འགོག་པ་ཤེས་པ
dukkhanirodhagāminiyā paṭipadāya ñāṇaṃ|འགོག་པར་འགྲོ་བའི་ལམ་ཤེས་པ
kāmāvacarā paññā|འདོད་པ་ན་སྤྱོད་པའི་ཤེས་རབ
rūpāvacarā paññā|གཟུགས་ན་སྤྱོད་པའི་ཤེས་རབ
arūpāvacarā paññā|གཟུགས་མེད་ན་སྤྱོད་པའི་ཤེས་རབ
apariyāpannā paññā|མ་གཏོགས་པའི་ཤེས་རབ
dhamme ñāṇaṃ|ཆོས་ཤེས་པ
anvaye ñāṇaṃ|རྗེས་སུ་ཤེས་པ
paricce ñāṇaṃ|ཕ་རོལ་གྱི་སེམས་ཤེས་པ
sammuti ñāṇaṃ|ཀུན་རྫོབ་ཤེས་པ
kāmāvacaraṃ|འདོད་པ་ན་སྤྱོད་པ
yāthāvakavatthuvibhāvanā paññā|ཇི་ལྟ་བའི་དངོས་པོ་གསལ་བར་བྱེད་པའི་ཤེས་རབ
""".strip().split("\n"):
    p, b = row.split("|")
    NOUN[p] = b


def term(t):
    t = t.strip()
    if t in NOUN:
        return NOUN[t]
    m = re.fullmatch(r"(.+) (paññā|ñāṇaṃ)", t)
    if m:
        a = pred(m[1])
        if a:
            return gen(a) + ("་ཤེས་རབ" if m[2] == "paññā" else "་ཤེས་པ")
    return None


PANCA = """uppannavatthukā uppannārammaṇā|གཞི་སྐྱེས་པ་དང་དམིགས་པ་སྐྱེས་པ་ཅན
purejātavatthukā purejātārammaṇā|གཞི་སྔོན་དུ་སྐྱེས་པ་དང་དམིགས་པ་སྔོན་དུ་སྐྱེས་པ་ཅན
ajjhattikavatthukā bāhirārammaṇā|གཞི་ནང་གི་དང་དམིགས་པ་ཕྱི་རོལ་པ་ཅན
asambhinnavatthukā asambhinnārammaṇā|གཞི་མ་ཞིག་པ་དང་དམིགས་པ་མ་ཞིག་པ་ཅན
nānāvatthukā nānārammaṇā|གཞི་ཐ་དད་པ་དང་དམིགས་པ་ཐ་དད་པ་ཅན
na aññamaññassa gocaravisayaṃ paccanubhonti|གཅིག་གིས་གཅིག་གི་སྤྱོད་ཡུལ་དང་ཡུལ་ཉམས་སུ་མི་མྱོང
na asamannāhārā uppajjanti|ཡིད་མ་གཏད་པར་མི་སྐྱེ
na amanasikārā uppajjanti|ཡིད་ལ་མ་བྱས་པར་མི་སྐྱེ
na abbokiṇṇā uppajjanti|བར་མ་ཆད་པར་མི་སྐྱེ
na apubbaṃ acarimaṃ uppajjanti|སྔ་ཕྱི་མེད་པར་མི་སྐྱེ
na aññamaññassa samanantarā uppajjanti|གཅིག་གི་དེ་མ་ཐག་ཏུ་གཅིག་མི་སྐྱེ
pañca viññāṇā anābhogā|རྣམ་པར་ཤེས་པ་ལྔ་ནི་རྟོག་པ་མེད་པའོ
pañcahi viññāṇehi na kañci dhammaṃ paṭivijānāti aññatra abhinipātamattā|རྣམ་པར་ཤེས་པ་ལྔས་བབས་པ་ཙམ་མ་གཏོགས་ཆོས་འགའ་ཡང་རྣམ་པར་མི་ཤེས
pañcannaṃ viññāṇānaṃ samanantarāpi na kañci dhammaṃ paṭivijānāti|རྣམ་པར་ཤེས་པ་ལྔའི་དེ་མ་ཐག་ཏུ་ཡང་ཆོས་འགའ་ཡང་རྣམ་པར་མི་ཤེས
na supati na paṭibujjhati na supinaṃ passati|གཉིད་མི་ལོག མི་སད། རྨི་ལམ་མི་མཐོང
supati na paṭibujjhati na supinaṃ passati|གཉིད་མི་ལོག མི་སད། རྨི་ལམ་མི་མཐོང
pañcannaṃ viññāṇānaṃ samanantarāpi na|རྣམ་པར་ཤེས་པ་ལྔའི་དེ་མ་ཐག་ཏུ་ཡང་མི
pañca viññāṇā na hetū|རྣམ་པར་ཤེས་པ་ལྔ་ནི་རྒྱུ་མ་ཡིན་པའོ"""
for row in PANCA.split("\n"):
    p, b = row.split("|")
    X[p] = b
for p, b in [("na kañci iriyāpathaṃ kappeti", "སྤྱོད་ལམ་འགའ་ཡང་མི་རྟོག"),
             ("na kāyakammaṃ na vacīkammaṃ paṭṭhapeti", "ལུས་ཀྱི་ལས་དང་ངག་གི་ལས་མི་རྩོམ"),
             ("na kusalākusalaṃ dhammaṃ samādiyati", "དགེ་བ་དང་མི་དགེ་བའི་ཆོས་ཡང་དག་པར་མི་ལེན"),
             ("na samāpajjati na vuṭṭhāti", "སྙོམས་པར་མི་འཇུག མི་ལྡང"),
             ("na cavati na uppajjati", "འཆི་འཕོ་བ་མིན། སྐྱེ་བའང་མིན"),
             ("na supati na paṭibujjhati na supinaṃ passati", "གཉིད་མི་ལོག མི་སད། རྨི་ལམ་མི་མཐོང")]:
    X[f"pañcahi viññāṇehi {p}"] = f"རྣམ་པར་ཤེས་པ་ལྔས་{b}"
    X[f"pañcannaṃ viññāṇānaṃ samanantarāpi {p}"] = f"རྣམ་པར་ཤེས་པ་ལྔའི་དེ་མ་ཐག་ཏུ་ཡང་{b}"


def _one(s):
    if s in X:
        return X[s]
    b = term(s)
    if b:
        return b
    for pat, fmt in [(r"tattha katamā (.+)", "དེ་ལ་{}་གང་ཞེ་ན"), (r"tattha katamaṃ (.+)", "དེ་ལ་{}་གང་ཞེ་ན"),
                     (r"tattha katamo (.+)", "དེ་ལ་{}་གང་ཞེ་ན"), (r"ayaṃ vuccati (.+)", "འདི་ནི་{}་ཞེས་བྱའོ"),
                     (r"idaṃ vuccati (.+)", "འདི་ནི་{}་ཞེས་བྱའོ")]:
        m = re.fullmatch(pat, s)
        if m:
            b = term(m[1])
            if b:
                return fmt.format(b)
    return None


def translate(s):
    m = re.fullmatch(r"\((\d+)\) (.+)", s)
    if m:
        b = _one(m[2])
        return f"({m[1].translate(DIGITS)}) {b}" if b else None
    return _one(s)

NOUN.update(dict(r.split("|") for r in """kammassakatañāṇaṃ|ལས་བདག་གིར་བྱ་བ་ཤེས་པ
saccānulomikaṃ ñāṇaṃ|བདེན་པ་དང་འཐུན་པའི་ཤེས་པ
pariye ñāṇaṃ|ཕ་རོལ་གྱི་སེམས་ཤེས་པ
sammutiñāṇaṃ|ཀུན་རྫོབ་ཤེས་པ
hānabhāginī paññā|ཉམས་པའི་ཆར་གཏོགས་པའི་ཤེས་རབ
ṭhitibhāginī paññā|གནས་པའི་ཆར་གཏོགས་པའི་ཤེས་རབ
visesabhāginī paññā|ཁྱད་པར་གྱི་ཆར་གཏོགས་པའི་ཤེས་རབ
nibbedhabhāginī paññā|ངེས་པར་འབྱེད་པའི་ཆར་གཏོགས་པའི་ཤེས་རབ
catasso paṭisambhidā|སོ་སོ་ཡང་དག་པར་རིག་པ་བཞི
catasso paṭipadā|ལམ་བཞི
cattāri ārammaṇāni|དམིགས་པ་བཞི
jarāmaraṇe ñāṇaṃ|རྒ་ཤི་ཤེས་པ
jarāmaraṇasamudaye ñāṇaṃ|རྒ་ཤིའི་ཀུན་འབྱུང་ཤེས་པ
jarāmaraṇanirodhe ñāṇaṃ|རྒ་ཤིའི་འགོག་པ་ཤེས་པ
jarāmaraṇanirodhagāminiyā paṭipadāya ñāṇaṃ|རྒ་ཤི་འགོག་པར་འགྲོ་བའི་ལམ་ཤེས་པ
jātiyā ñāṇaṃ|སྐྱེ་བ་ཤེས་པ
saṅkhāresu ñāṇaṃ|འདུ་བྱེད་ཤེས་པ
saṅkhārasamudaye ñāṇaṃ|འདུ་བྱེད་ཀྱི་ཀུན་འབྱུང་ཤེས་པ
saṅkhāranirodhe ñāṇaṃ|འདུ་བྱེད་ཀྱི་འགོག་པ་ཤེས་པ
saṅkhāranirodhagāminiyā paṭipadāya ñāṇaṃ|འདུ་བྱེད་འགོག་པར་འགྲོ་བའི་ལམ་ཤེས་པ""".split("\n")))
for p, b in [("nibbidāya", "སྐྱོ་བ"), ("paṭivedhāya", "རྟོགས་པ")]:
    pass
X.update(table("""
atthi paññā ācayāya no apacayāya|འཕེལ་བའི་ཕྱིར་ཡིན་ལ་འགྲིབ་པའི་ཕྱིར་མིན་པའི་ཤེས་རབ་ཀྱང་ཡོད
atthi paññā apacayāya no ācayāya|འགྲིབ་པའི་ཕྱིར་ཡིན་ལ་འཕེལ་བའི་ཕྱིར་མིན་པའི་ཤེས་རབ་ཀྱང་ཡོད
atthi paññā ācayāya ceva apacayāya ca|འཕེལ་བའི་ཕྱིར་ཡང་ཡིན་ལ་འགྲིབ་པའི་ཕྱིར་ཡང་ཡིན་པའི་ཤེས་རབ་ཀྱང་ཡོད
atthi paññā nevācayāya no apacayāya|འཕེལ་བའི་ཕྱིར་ཡང་མིན་འགྲིབ་པའི་ཕྱིར་ཡང་མིན་པའི་ཤེས་རབ་ཀྱང་ཡོད
atthi paññā nibbidāya no paṭivedhāya|སྐྱོ་བའི་ཕྱིར་ཡིན་ལ་རྟོགས་པའི་ཕྱིར་མིན་པའི་ཤེས་རབ་ཀྱང་ཡོད
atthi paññā paṭivedhāya no nibbidāya|རྟོགས་པའི་ཕྱིར་ཡིན་ལ་སྐྱོ་བའི་ཕྱིར་མིན་པའི་ཤེས་རབ་ཀྱང་ཡོད
atthi paññā nibbidāya ceva paṭivedhāya ca|སྐྱོ་བའི་ཕྱིར་ཡང་ཡིན་ལ་རྟོགས་པའི་ཕྱིར་ཡང་ཡིན་པའི་ཤེས་རབ་ཀྱང་ཡོད
atthi paññā neva nibbidāya no paṭivedhāya|སྐྱོ་བའི་ཕྱིར་ཡང་མིན་རྟོགས་པའི་ཕྱིར་ཡང་མིན་པའི་ཤེས་རབ་ཀྱང་ཡོད
(1) pañcaṅgiko sammāsamādhi|(༡) ཡན་ལག་ལྔ་པའི་ཡང་དག་པའི་ཏིང་ངེ་འཛིན
(2) pañcañāṇiko sammāsamādhi|(༢) ཤེས་པ་ལྔ་པའི་ཡང་དག་པའི་ཏིང་ངེ་འཛིན
(1) chasu abhiññāsu paññā|(༡) མངོན་པར་ཤེས་པ་དྲུག་ལ་ཤེས་རབ
(1) sattasattati ñāṇavatthūni|(༡) ཤེས་པའི་གཞི་བདུན་ཅུ་རྩ་བདུན
(1) catūsu maggesu|(༡) ལམ་བཞི
catūsu phalesu paññā|འབྲས་བུ་བཞི་ལ་ཤེས་རབ
(1) navasu anupubbavihārasamāpattīsu paññā|(༡) མཐར་གྱིས་གནས་པའི་སྙོམས་འཇུག་དགུ་ལ་ཤེས་རབ
dasa tathāgatassa tathāgatabalāni yehi balehi samannāgato tathāgato āsabhaṃ ṭhānaṃ paṭijānāti|དེ་བཞིན་གཤེགས་པའི་དེ་བཞིན་གཤེགས་པའི་སྟོབས་བཅུ་པོ་སྟོབས་གང་དང་ལྡན་པའི་དེ་བཞིན་གཤེགས་པ་ཁྱུ་མཆོག་གི་གནས་ཞལ་གྱིས་བཞེས
yehi balehi samannāgato tathāgato āsabhaṃ ṭhānaṃ paṭijānāti|སྟོབས་གང་དང་ལྡན་པའི་དེ་བཞིན་གཤེགས་པ་ཁྱུ་མཆོག་གི་གནས་ཞལ་གྱིས་བཞེས
parisāsu sīhanādaṃ nadati|འཁོར་རྣམས་སུ་སེང་གེའི་སྒྲ་སྒྲོགས
brahmacakkaṃ pavatteti|ཚངས་པའི་འཁོར་ལོ་བསྐོར
katamāni dasa|བཅུ་གང་ཞེ་ན
idampi tathāgatassa tathāgatabalaṃ hoti|འདི་ཡང་དེ་བཞིན་གཤེགས་པའི་དེ་བཞིན་གཤེགས་པའི་སྟོབས་ཡིན
yaṃ balaṃ āgamma tathāgato āsabhaṃ ṭhānaṃ paṭijānāti|སྟོབས་གང་ལ་བརྟེན་ནས་དེ་བཞིན་གཤེགས་པ་ཁྱུ་མཆོག་གི་གནས་ཞལ་གྱིས་བཞེས
imāni dasa tathāgatassa tathāgatabalāni|འདི་དག་ནི་དེ་བཞིན་གཤེགས་པའི་དེ་བཞིན་གཤེགས་པའི་སྟོབས་བཅུའོ
pañca viññāṇā na hetumeva|རྣམ་པར་ཤེས་པ་ལྔ་ནི་རྒྱུ་མ་ཡིན་པ་ཁོ་ན
arūpameva|གཟུགས་ཅན་མ་ཡིན་པ་ཁོ་ན
sārammaṇameva|དམིགས་པ་དང་བཅས་པ་ཁོ་ན
vipākameva|རྣམ་པར་སྨིན་པ་ཁོ་ན
upādinnupādāniyameva|ཉེ་བར་བླངས་ཤིང་ཉེ་བར་ལེན་པར་འགྱུར་བ་ཁོ་ན
nevācayagāmināpacayagāmimeva|འཕེལ་བར་འགྲོ་བའང་མིན་འགྲིབ་པར་འགྲོ་བའང་མིན་པ་ཁོ་ན
uppannaṃ manoviññāṇaviññeyyameva|སྐྱེས་པ་དང་ཡིད་ཀྱི་རྣམ་པར་ཤེས་པས་རྣམ་པར་ཤེས་པར་བྱ་བ་ཁོ་ན
pañca viññāṇā uppannavatthukā|རྣམ་པར་ཤེས་པ་ལྔ་ནི་གཞི་སྐྱེས་པ་ཅན
uppannārammaṇāti uppannasmiṃ vatthusmiṃ uppanne ārammaṇe uppajjanti|དམིགས་པ་སྐྱེས་པ་ཅན་ཞེས་བྱ་བ་ནི་གཞི་སྐྱེས་པ་དང་དམིགས་པ་སྐྱེས་པ་ལ་སྐྱེའོ
purejātavatthukā|གཞི་སྔོན་དུ་སྐྱེས་པ་ཅན
purejātārammaṇāti purejātasmiṃ vatthusmiṃ purejāte ārammaṇe uppajjanti|དམིགས་པ་སྔོན་དུ་སྐྱེས་པ་ཅན་ཞེས་བྱ་བ་ནི་གཞི་སྔོན་དུ་སྐྱེས་པ་དང་དམིགས་པ་སྔོན་དུ་སྐྱེས་པ་ལ་སྐྱེའོ
ajjhattikavatthukā|གཞི་ནང་གི་ཅན
bāhirārammaṇāti pañcannaṃ viññāṇānaṃ vatthu ajjhattikā ārammaṇā bāhirā|དམིགས་པ་ཕྱི་རོལ་པ་ཅན་ཞེས་བྱ་བ་ནི་རྣམ་པར་ཤེས་པ་ལྔའི་གཞི་ནི་ནང་གི་ཡིན་ལ་དམིགས་པ་རྣམས་ཕྱི་རོལ་པའོ
asambhinnavatthukā|གཞི་མ་ཞིག་པ་ཅན
asambhinnārammaṇāti asambhinnasmiṃ vatthusmiṃ asambhinne ārammaṇe uppajjanti|དམིགས་པ་མ་ཞིག་པ་ཅན་ཞེས་བྱ་བ་ནི་གཞི་མ་ཞིག་པ་དང་དམིགས་པ་མ་ཞིག་པ་ལ་སྐྱེའོ
nānāvatthukā|གཞི་ཐ་དད་པ་ཅན
na asamannāhārā uppajjantīti samannāharantassa uppajjanti|ཡིད་མ་གཏད་པར་མི་སྐྱེ་ཞེས་བྱ་བ་ནི་ཡིད་གཏད་པ་ལ་སྐྱེའོ
na amanasikārā uppajjantīti manasikarontassa uppajjanti|ཡིད་ལ་མ་བྱས་པར་མི་སྐྱེ་ཞེས་བྱ་བ་ནི་ཡིད་ལ་བྱེད་པ་ལ་སྐྱེའོ
na abbokiṇṇā uppajjantīti na paṭipāṭiyā uppajjanti|བར་མ་ཆད་པར་མི་སྐྱེ་ཞེས་བྱ་བ་ནི་གོ་རིམ་གྱིས་མི་སྐྱེའོ
na apubbaṃ acarimaṃ uppajjantīti na ekakkhaṇe uppajjanti|སྔ་ཕྱི་མེད་པར་མི་སྐྱེ་ཞེས་བྱ་བ་ནི་སྐད་ཅིག་གཅིག་ལ་མི་སྐྱེའོ
pañca viññāṇā anābhogāti pañcannaṃ viññāṇānaṃ natthi āvaṭṭanā vā ābhogo vā samannāhāro vā manasikāro vā|རྣམ་པར་ཤེས་པ་ལྔ་རྟོག་པ་མེད་ཅེས་བྱ་བ་ནི་རྣམ་པར་ཤེས་པ་ལྔ་ལ་འཁོར་བའམ་རྟོག་པའམ་ཡིད་གཏོད་པའམ་ཡིད་ལ་བྱེད་པ་མེད་དོ
pañcahi viññāṇehi na kañci dhammaṃ paṭivijānātīti pañcahi viññāṇehi na kañci dhammaṃ paṭivijānāti|རྣམ་པར་ཤེས་པ་ལྔས་ཆོས་འགའ་ཡང་རྣམ་པར་མི་ཤེས་ཞེས་བྱ་བ་ནི་རྣམ་པར་ཤེས་པ་ལྔས་ཆོས་འགའ་ཡང་རྣམ་པར་མི་ཤེས་སོ
aññatra abhinipātamattāti aññatra āpātamattā|བབས་པ་ཙམ་མ་གཏོགས་ཞེས་བྱ་བ་ནི་སྣང་བ་ཙམ་མ་གཏོགས་པའོ
pañcannaṃ viññāṇānaṃ samanantarāpi na kañci dhammaṃ|རྣམ་པར་ཤེས་པ་ལྔའི་དེ་མ་ཐག་ཏུ་ཡང་ཆོས་འགའ་ཡང
"""))
# the ten powers
for n, (obj, bo) in enumerate([
        ("ṭhānañca ṭhānato aṭṭhānañca aṭṭhānato", "གནས་ཡིན་པ་ཡང་གནས་སུ་དང་གནས་མིན་པ་ཡང་གནས་མིན་དུ"),
        ("atītānāgatapaccuppannānaṃ kammasamādānānaṃ ṭhānaso hetuso vipākaṃ", "འདས་པ་དང་མ་འོངས་པ་དང་ད་ལྟར་བྱུང་བའི་ལས་ཡང་དག་པར་བླངས་པ་རྣམས་ཀྱི་རྣམ་སྨིན་གནས་དང་རྒྱུའི་སྒོ་ནས"),
        ("sabbatthagāminiṃ paṭipadaṃ", "ཐམས་ཅད་དུ་འགྲོ་བའི་ལམ"), ("anekadhātu nānādhātulokaṃ", "ཁམས་དུ་མ་དང་ཁམས་ཐ་དད་པའི་འཇིག་རྟེན"),
        ("sattānaṃ nānādhimuttikataṃ", "སེམས་ཅན་རྣམས་ཀྱི་མོས་པ་ཐ་དད་པ་ཉིད"),
        ("parasattānaṃ parapuggalānaṃ indriyaparopariyattaṃ", "སེམས་ཅན་གཞན་དང་གང་ཟག་གཞན་རྣམས་ཀྱི་དབང་པོ་མཆོག་དང་མཆོག་མིན"),
        ("jhānavimokkhasamādhisamāpattīnaṃ saṃkilesaṃ vodānaṃ vuṭṭhānaṃ", "བསམ་གཏན་དང་རྣམ་ཐར་དང་ཏིང་ངེ་འཛིན་དང་སྙོམས་འཇུག་རྣམས་ཀྱི་ཀུན་ཉོན་མོངས་དང་རྣམ་བྱང་དང་ལྡང་བ"),
        ("pubbenivāsānussatiṃ", "སྔོན་གྱི་གནས་རྗེས་སུ་དྲན་པ"), ("sattānaṃ cutūpapātaṃ", "སེམས་ཅན་རྣམས་ཀྱི་འཆི་འཕོ་བ་དང་སྐྱེ་བ"),
        ("āsavānaṃ khayaṃ", "ཟག་པ་རྣམས་ཟད་པ")], 1):
    num = str(n).translate(DIGITS)
    head = "(1) idha tathāgato" if n == 1 else f"({n}) puna caparaṃ tathāgato"
    hb = f"({num}) འདི་ན་དེ་བཞིན་གཤེགས་པས་" if n == 1 else f"({num}) གཞན་ཡང་དེ་བཞིན་གཤེགས་པས་"
    tail = "yathābhūtaṃ" if n == 1 else "yathābhūtaṃ pajānāti"
    X[f"{head} {obj} {tail}"] = f"{hb}{bo}་ཡང་དག་པ་ཇི་ལྟ་བ་བཞིན་དུ་" + ("" if n == 1 else "རབ་ཏུ་མཁྱེན")
    X[f"yampi tathāgato {obj} yathābhūtaṃ pajānāti"] = f"དེ་བཞིན་གཤེགས་པས་{bo}་ཡང་དག་པ་ཇི་ལྟ་བ་བཞིན་དུ་རབ་ཏུ་མཁྱེན་པ་གང་ཡིན་པ"
# the five consciousnesses
V = [("cakkhu", "མིག"), ("sota", "རྣ་བ"), ("ghāna", "སྣ"), ("jivhā", "ལྕེ"), ("kāya", "ལུས")]
for p, b in V:
    me = f"{b}་གི་རྣམ་པར་ཤེས་པ" if b in ("མིག",) else f"{b}འི་རྣམ་པར་ཤེས་པ"
    if p == "jivhā" or p == "ghāna":
        me = f"{b}འི་རྣམ་པར་ཤེས་པ"
    if p == "kāya":
        me = "ལུས་ཀྱི་རྣམ་པར་ཤེས་པ"
    if p == "cakkhu":
        me = "མིག་གི་རྣམ་པར་ཤེས་པ"
    X[f"aññaṃ {p}viññāṇassa vatthu ca ārammaṇañca"] = f"{me}འི་གཞི་དང་དམིགས་པ་ཡང་གཞན"
    for q, c in V:
        if p == q:
            continue
        you = {"cakkhu": "མིག་གི", "sota": "རྣ་བའི", "ghāna": "སྣའི", "jivhā": "ལྕེའི", "kāya": "ལུས་ཀྱི"}[q] + "་རྣམ་པར་ཤེས་པ"
        you = you.replace("འི་་", "འི་")
        X[f"na aññamaññassa gocaravisayaṃ paccanubhontīti {p}viññāṇassa gocaravisayaṃ {q}viññāṇaṃ na paccanubhoti"] = \
            f"གཅིག་གིས་གཅིག་གི་སྤྱོད་ཡུལ་དང་ཡུལ་ཉམས་སུ་མི་མྱོང་ཞེས་བྱ་བ་ནི་{me}འི་སྤྱོད་ཡུལ་དང་ཡུལ་{you}ས་ཉམས་སུ་མི་མྱོང་"
        X[f"{p}viññāṇassa gocaravisayaṃ {q}viññāṇaṃ na paccanubhoti"] = f"{me}འི་སྤྱོད་ཡུལ་དང་ཡུལ་{you}ས་ཉམས་སུ་མི་མྱོང"
        X[f"{p}viññāṇassa gocaravisayampi {q}viññāṇaṃ na paccanubhoti"] = f"{me}འི་སྤྱོད་ཡུལ་དང་ཡུལ་ཡང་{you}ས་ཉམས་སུ་མི་མྱོང"
        X[f"na aññamaññassa samanantarā uppajjantīti {p}viññāṇassa uppannasamanantarā {q}viññāṇaṃ na uppajjati"] = \
            f"གཅིག་གི་དེ་མ་ཐག་ཏུ་གཅིག་མི་སྐྱེ་ཞེས་བྱ་བ་ནི་{me}་སྐྱེས་མ་ཐག་ཏུ་{you}་མི་སྐྱེ"
        X[f"{p}viññāṇassa uppannasamanantarā {q}viññāṇaṃ na uppajjati"] = f"{me}་སྐྱེས་མ་ཐག་ཏུ་{you}་མི་སྐྱེ"
        X[f"{p}viññāṇassa uppannasamanantarāpi {q}viññāṇaṃ na uppajjati"] = f"{me}་སྐྱེས་མ་ཐག་ཏུ་ཡང་{you}་མི་སྐྱེ"

_base = _one


def _one(s):
    r = _base(s)
    if r:
        return r
    m = re.fullmatch(r"atthi (.+)", s)
    if m:
        b = pred(m[1]) or {"anuppādinnupādāniyā": "ཉེ་བར་མ་བླངས་ལ་ཉེ་བར་ལེན་པར་འགྱུར་བ", "anuppādinnaanupādāniyā": "ཉེ་བར་མ་བླངས་ཤིང་ཉེ་བར་ལེན་པར་མི་འགྱུར་བ",
                           "ajjhatā": "ནང་གི་ཡིན་པ"}.get(m[1])
        if b:
            return f"{b}་ཡང་ཡོད"
    m = re.fullmatch(r"(.+) paññā atthi vipākā", s)
    if m:
        a = pred(m[1])
        if a:
            return f"{gen(a)}་ཤེས་རབ་ལ་རྣམ་པར་སྨིན་པ་ཡང་ཡོད"
        if m[1] == "pītisahagatā paññā sukhasahagatā":
            return "དགའ་བ་དང་ལྡན་པའི་ཤེས་རབ་དང་བདེ་བ་དང་ལྡན་པའི་ཤེས་རབ་ལ་རྣམ་པར་སྨིན་པ་ཡང་ཡོད"
    m = re.fullmatch(r"(.+)vippayuttā (.+) paññā", s)
    if m:
        a = pred(m[1] + "vippayuttā" + m[2])
        if a:
            return gen(a) + "་ཤེས་རབ"
    return None


def translate(s):
    m = re.fullmatch(r"\((\d+(?:-\d+)?)\) (.+)", s)
    if m:
        b = _one(m[2])
        return f"({m[1].translate(DIGITS)}) {b}" if b else None
    return _one(s)

# plane lines: "<planes> paññā <X paññā>..."
QUAL = {"kusalābyākate": "དགེ་བ་དང་ལུང་དུ་མ་བསྟན་པ", "kusale": "དགེ་བ", "vipāke": "རྣམ་སྨིན", "kiriyābyākate": "བྱ་བ་ལུང་དུ་མ་བསྟན་པ"}
PLANE = {"catūsu maggesu": "ལམ་བཞི", "catūsu phalesu": "འབྲས་བུ་བཞི", "tīsu phalesu": "འབྲས་བུ་གསུམ", "upariṭṭhimā arahattaphale": "གོང་མའི་དགྲ་བཅོམ་འབྲས་བུ"}
for n, nb in [("tīsu", "ས་གསུམ"), ("catūsu", "ས་བཞི")]:
    for q, qb in QUAL.items():
        PLANE[f"{n} bhūmīsu {q}"] = f"{nb}་པའི་{qb}"
for v, vb in [("kāmāvacara", "འདོད་པ་ན་སྤྱོད་པའི་"), ("rūpāvacara", "གཟུགས་ན་སྤྱོད་པའི་"), ("arūpāvacara", "གཟུགས་མེད་ན་སྤྱོད་པའི་"),
              ("rūpāvacarārūpāvacara", "གཟུགས་དང་གཟུགས་མེད་ན་སྤྱོད་པའི་")]:
    for q in ("kusale", "kusalābyākate"):
        PLANE[v + q] = vb + QUAL[q]
JOINED = {"vitakkavicāra": "རྟོག་དཔྱོད", "vitakkavicāravippayuttā": "རྟོག་དཔྱོད"}
for p, b in [("vitakka", "རྟོག་པ"), ("vicāra", "དཔྱོད་པ"), ("pīti", "དགའ་བ"), ("sukha", "བདེ་བ"), ("upekkhā", "བཏང་སྙོམས"), ("vitakkavicāra", "རྟོག་པ་དང་དཔྱོད་པ")]:
    NOUN[f"{p}sampayuttā paññā"] = f"{b}་དང་མཚུངས་པར་ལྡན་པའི་ཤེས་རབ"
    NOUN[f"{p}vippayuttā paññā"] = f"{b}་དང་མི་ལྡན་པའི་ཤེས་རབ"
NOUN["vitakkavicāravippayuttā paññā"] = "རྟོག་པ་དང་དཔྱོད་པ་དང་མི་ལྡན་པའི་ཤེས་རབ"
NOUN["vitakkavippayuttā vicārasampayuttā paññā"] = "རྟོག་པ་དང་མི་ལྡན་ལ་དཔྱོད་པ་དང་མཚུངས་པར་ལྡན་པའི་ཤེས་རབ"


def _phrases(words):
    """Split '... paññā ... paññā' into rendered noun phrases."""
    out, cur = [], []
    for w in words:
        cur.append(w)
        if w == "paññā":
            b = term(" ".join(cur))
            if not b:
                return None
            out.append(b)
            cur = []
    return None if cur else out


def planes(s):
    places, rest = [], s
    while True:
        for k in sorted(PLANE, key=len, reverse=True):
            if rest.startswith(k + " "):
                places.append(PLANE[k])
                rest = rest[len(k) + 1:]
                break
        else:
            break
    if not places:
        return None
    pre = ""
    if rest.startswith("arahato "):
        return None
    if not rest.startswith("paññā "):
        return None
    rest = rest[len("paññā "):]
    tail = ""
    if rest.startswith("siyā "):
        t = {"siyā uppannā": "སྐྱེས་པ"}.get(rest)
        return None if not t else "དང་".join(p + "་" for p in places) + "ལ་ཤེས་རབ་ལ་ལ་" + t + "འོ"
    where = "་དང་".join(places) + "་ལ་ཤེས་རབ་ནི་"
    if rest.endswith("paññā"):
        names = _phrases(rest.split())
    else:
        names = None
    if names is None:
        a = {"ācayāya no apacayāya": "འཕེལ་བའི་ཕྱིར་ཡིན་ལ་འགྲིབ་པའི་ཕྱིར་མིན་པ", "apacayāya no ācayāya": "འགྲིབ་པའི་ཕྱིར་ཡིན་ལ་འཕེལ་བའི་ཕྱིར་མིན་པ",
             "ācayāya ceva apacayāya ca": "འཕེལ་བའི་ཕྱིར་ཡང་ཡིན་ལ་འགྲིབ་པའི་ཕྱིར་ཡང་ཡིན་པ", "dhamme ñāṇaṃ": "ཆོས་ཤེས་པ",
             "maggasamaṅgissa ñāṇaṃ": "ལམ་དང་ལྡན་པའི་ཤེས་པ", "phalasamaṅgissa ñāṇaṃ": "འབྲས་བུ་དང་ལྡན་པའི་ཤེས་པ"}.get(rest) or term(rest + " paññā") or pred(rest)
        return where + a + "འོ" if a else None
    return where + "་དང་".join(names) + "འོ"


_base2 = _one


def _one(s):
    r = _base2(s) or planes(s)
    if r:
        return r
    if s.endswith("paññā") and s.count("paññā") > 1:
        names = _phrases(s.split())
        if names:
            return "ནི་".join(["", ""]).join([]) or "་དང་".join(names)
    m = re.fullmatch(r"(.+?sampayuttā paññā|.+?vippayuttā paññā) (.+ paññā)", s)
    if m and term(m[1]) and term(m[2]):
        return f"{term(m[1])}་ནི་{term(m[2])}འོ"
    m = re.fullmatch(r"(.+) ārabbha yā uppajjati paññā pajānanā", s)
    if m and m[1] in ABOUT:
        return f"{ABOUT[m[1]]}་ལ་བརྟེན་ནས་ཤེས་རབ། རབ་ཏུ་ཤེས་པ་གང་སྐྱེ་བ"
    m = re.fullmatch(r"(.+) ārabbha", s)
    if m and m[1] in ABOUT:
        return f"{ABOUT[m[1]]}་ལ་བརྟེན་ནས"
    return None


ABOUT = {"paritte dhamme": "ཆུང་ངུའི་ཆོས་རྣམས", "mahaggate dhamme": "རྒྱ་ཆེན་པོར་གྱུར་པའི་ཆོས་རྣམས", "appamāṇe dhamme": "ཚད་མེད་པའི་ཆོས་རྣམས",
         "ariyamaggaṃ": "འཕགས་པའི་ལམ", "atīte dhamme": "འདས་པའི་ཆོས་རྣམས", "anāgate dhamme": "མ་འོངས་པའི་ཆོས་རྣམས",
         "paccuppanne dhamme": "ད་ལྟར་བྱུང་བའི་ཆོས་རྣམས", "ajjhatte dhamme": "ནང་གི་ཆོས་རྣམས", "bahiddhādhamme": "ཕྱི་རོལ་གྱི་ཆོས་རྣམས",
         "ajjhattabahiddhā dhamme": "ཕྱི་ནང་གི་ཆོས་རྣམས", "dānaṃ": "སྦྱིན་པ", "sīlaṃ": "ཚུལ་ཁྲིམས", "dukkhaṃ": "སྡུག་བསྔལ", "dukkhasamudayaṃ": "ཀུན་འབྱུང་",
         "dukkhanirodhaṃ": "འགོག་པ", "dukkhanirodhagāminiṃ paṭipadaṃ": "འགོག་པར་འགྲོ་བའི་ལམ"}
X.update(table("""
(2) sabbāva paññā kenaci viññeyyā|(༢) ཤེས་རབ་ཐམས་ཅད་ཀྱང་འགའ་ཞིག་གིས་རྣམ་པར་ཤེས་པར་བྱ་བའོ
(15) sabbāva paññā siyā atītā|(༡༥) ཤེས་རབ་ཐམས་ཅད་ཀྱང་ལ་ལ་འདས་པའོ
(17) sabbāva paññā siyā ajjhattā|(༡༧) ཤེས་རབ་ཐམས་ཅད་ཀྱང་ལ་ལ་ནང་གི་ཡིན
evaṃ yāthāvakavatthuvibhāvanā paññā|དེ་ལྟར་ཇི་ལྟ་བའི་དངོས་པོ་གསལ་བར་བྱེད་པའི་ཤེས་རབ་བོ
yogavihitesu vā kammāyatanesu yogavihitesu vā sippāyatanesu yogavihitesu vā|རྣལ་འབྱོར་གྱིས་བསྒྲུབས་པའི་ལས་ཀྱི་གནས་རྣམས་སམ། རྣལ་འབྱོར་གྱིས་བསྒྲུབས་པའི་བཟོའི་གནས་རྣམས་སམ། རྣལ་འབྱོར་གྱིས་བསྒྲུབས་པའི
yogavihitesu vā kammāyatanesu yogavihitesu vā|རྣལ་འབྱོར་གྱིས་བསྒྲུབས་པའི་ལས་ཀྱི་གནས་རྣམས་སམ། རྣལ་འབྱོར་གྱིས་བསྒྲུབས་པའི
sippāyatanesu yogavihitesu vā vijjāṭṭhānesu kammassakataṃ vā saccānulomikaṃ vā rūpaṃ aniccanti vā vedanā|བཟོའི་གནས་རྣམས་སམ། རྣལ་འབྱོར་གྱིས་བསྒྲུབས་པའི་རིག་པའི་གནས་རྣམས་ལ་ལས་བདག་གིར་བྱ་བའམ། བདེན་པ་དང་འཐུན་པའམ། གཟུགས་མི་རྟག་གོ་ཞེའམ། ཚོར་བ
vijjāṭṭhānesu kammassakataṃ vā saccānulomikaṃ vā rūpaṃ aniccanti vā vedanā|རིག་པའི་གནས་རྣམས་ལ་ལས་བདག་གིར་བྱ་བའམ། བདེན་པ་དང་འཐུན་པའམ། གཟུགས་མི་རྟག་གོ་ཞེའམ། ཚོར་བ
viññāṇaṃ aniccanti vā|རྣམ་པར་ཤེས་པ་མི་རྟག་གོ་ཞེའམ
yaṃ evarūpiṃ anulomikaṃ khantiṃ diṭṭhiṃ ruciṃ mudiṃ pekkhaṃ dhammanijjhānakkhantiṃ parato assutvā paṭilabhati|འདི་ལྟ་བུའི་རྗེས་སུ་འཐུན་པའི་བཟོད་པ། ལྟ་བ། འདོད་པ། བློ། རྟོག་པ། ཆོས་ལ་ངེས་པར་སེམས་པའི་བཟོད་པ་གཞན་ལས་མ་ཐོས་པར་ཐོབ་པ
yaṃ evarūpiṃ anulomikaṃ khantiṃ diṭṭhiṃ ruciṃ mudiṃ pekkhaṃ dhammanijjhānakkhantiṃ parato sutvā paṭilabhati|འདི་ལྟ་བུའི་རྗེས་སུ་འཐུན་པའི་བཟོད་པ། ལྟ་བ། འདོད་པ། བློ། རྟོག་པ། ཆོས་ལ་ངེས་པར་སེམས་པའི་བཟོད་པ་གཞན་ལས་ཐོས་ནས་ཐོབ་པ
sabbāpi samāpannassa paññā bhāvanāmayā paññā|སྙོམས་པར་ཞུགས་པའི་ཤེས་རབ་ཐམས་ཅད་ཀྱང་བསྒོམས་པ་ལས་བྱུང་བའི་ཤེས་རབ་བོ
dānaṃ ārabbha dānādhigaccha yā uppajjati paññā pajānanā|སྦྱིན་པ་ལ་བརྟེན་ཅིང་སྦྱིན་པའི་དབང་གིས་ཤེས་རབ། རབ་ཏུ་ཤེས་པ་གང་སྐྱེ་བ
sīlaṃ ārabbha sīlādhigaccha yā uppajjati paññā pajānanā|ཚུལ་ཁྲིམས་ལ་བརྟེན་ཅིང་ཚུལ་ཁྲིམས་ཀྱི་དབང་གིས་ཤེས་རབ། རབ་ཏུ་ཤེས་པ་གང་སྐྱེ་བ
pātimokkhasaṃvaraṃ saṃvarantassa yā uppajjati paññā pajānanā|སོ་སོར་ཐར་པའི་སྡོམ་པ་སྡོམ་པའི་ཤེས་རབ། རབ་ཏུ་ཤེས་པ་གང་སྐྱེ་བ
rūpāvacarārūpāvacarasamāpattiṃ|གཟུགས་དང་གཟུགས་མེད་ན་སྤྱོད་པའི་སྙོམས་འཇུག་ལ
samāpajjantassa yā uppajjati paññā pajānanā|སྙོམས་པར་འཇུག་པའི་ཤེས་རབ། རབ་ཏུ་ཤེས་པ་གང་སྐྱེ་བ
ime dhamme manasikaroto anuppannā ceva akusalā dhammā na uppajjanti|ཆོས་འདི་དག་ཡིད་ལ་བྱེད་པ་ལ་མ་སྐྱེས་པའི་མི་དགེ་བའི་ཆོས་རྣམས་ཀྱང་མི་སྐྱེ
uppannā ca akusalā dhammā pahīyanti|སྐྱེས་པའི་མི་དགེ་བའི་ཆོས་རྣམས་ཀྱང་སྤོང་བར་འགྱུར
ime vā panime dhamme manasikaroto anuppannā ceva kusalā dhammā uppajjanti|ཡང་ན་ཆོས་འདི་དག་ཡིད་ལ་བྱེད་པ་ལ་མ་སྐྱེས་པའི་དགེ་བའི་ཆོས་རྣམས་ཀྱང་སྐྱེ
uppannā ca kusalā dhammā bhiyyobhāvāya vepullāya bhāvanāya pāripūriyā saṃvattantī|སྐྱེས་པའི་དགེ་བའི་ཆོས་རྣམས་ཀྱང་འཕེལ་བ་དང་རྒྱས་པ་དང་བསྒོམ་པ་དང་ཡོངས་སུ་རྫོགས་པར་འགྱུར
ime dhamme manasikaroto anuppannā ceva kusalā dhammā na uppajjanti|ཆོས་འདི་དག་ཡིད་ལ་བྱེད་པ་ལ་མ་སྐྱེས་པའི་དགེ་བའི་ཆོས་རྣམས་ཀྱང་མི་སྐྱེ
uppannā ca kusalā dhammā nirujjhanti|སྐྱེས་པའི་དགེ་བའི་ཆོས་རྣམས་ཀྱང་འགག
ime vā|ཡང་ན་འདི་དག
panime dhamme manasikaroto anuppannā ceva akusalā dhammā uppajjanti|ཆོས་འདི་དག་ཡིད་ལ་བྱེད་པ་ལ་མ་སྐྱེས་པའི་མི་དགེ་བའི་ཆོས་རྣམས་ཀྱང་སྐྱེ
uppannā ca akusalā dhammā bhiyyobhāvāya vepullāya saṃvattantī|སྐྱེས་པའི་མི་དགེ་བའི་ཆོས་རྣམས་ཀྱང་འཕེལ་བ་དང་རྒྱས་པར་འགྱུར
sabbāpi tatrupāyā paññā upāyakosallaṃ|དེའི་ཐབས་སུ་གྱུར་པའི་ཤེས་རབ་ཐམས་ཅད་ཀྱང་ཐབས་ལ་མཁས་པའོ
atthi loke samaṇabrāhmaṇā sammaggatā sammāpaṭipannā ye imañca lokaṃ parañca lokaṃ sayaṃ abhiññā sacchikatvā pavedentī|འཇིག་རྟེན་འདི་དང་འཇིག་རྟེན་ཕ་རོལ་རང་གིས་མངོན་པར་ཤེས་ཤིང་མངོན་སུམ་དུ་བྱས་ནས་རབ་ཏུ་སྟོན་པའི་ཡང་དག་པར་སོང་བ་ཡང་དག་པར་ཞུགས་པའི་དགེ་སྦྱོང་དང་བྲམ་ཟེ་རྣམས་འཇིག་རྟེན་ན་ཡོད
ṭhapetvā saccānulomikaṃ ñāṇaṃ|བདེན་པ་དང་འཐུན་པའི་ཤེས་པ་མ་གཏོགས་པའི
sabbāpi sāsavā kusalā paññā kammassakatañāṇaṃ|ཟག་པ་དང་བཅས་པའི་དགེ་བའི་ཤེས་རབ་ཐམས་ཅད་ཀྱང་ལས་བདག་གིར་བྱ་བ་ཤེས་པའོ
rūpaṃ anicca|གཟུགས་མི་རྟག
nti vā vedanā|གོ་ཞེའམ་ཚོར་བ
viññāṇaṃ anicca|རྣམ་པར་ཤེས་པ་མི་རྟག
nti vā yā evarūpī anulomikā khanti diṭṭhi ruci mudi pekkhā dhammanijjhānakkhanti|གོ་ཞེའམ་འདི་ལྟ་བུའི་རྗེས་སུ་འཐུན་པའི་བཟོད་པ། ལྟ་བ། འདོད་པ། བློ། རྟོག་པ། ཆོས་ལ་ངེས་པར་སེམས་པའི་བཟོད་པ་གང་ཡིན་པ
maggasamaṅgissa ñāṇaṃ dukkhepetaṃ ñāṇaṃ|ལམ་དང་ལྡན་པའི་ཤེས་པ་འདི་ནི་སྡུག་བསྔལ་ཤེས་པའང་ཡིན
dukkhasamudayepetaṃ ñāṇaṃ|འདི་ནི་ཀུན་འབྱུང་ཤེས་པའང་ཡིན
dukkhanirodhepetaṃ ñāṇaṃ|འདི་ནི་འགོག་པ་ཤེས་པའང་ཡིན
dukkhanirodhagāminiyā paṭipadāyapetaṃ ñāṇaṃ|འདི་ནི་འགོག་པར་འགྲོ་བའི་ལམ་ཤེས་པའང་ཡིན
so iminā dhammena ñātena diṭṭhena pattena viditena pariyogāḷhena atītānāgatena nayaṃ neti|དེས་ཤེས་པ། མཐོང་བ། ཐོབ་པ། རིག་པ། གཏིང་དཔོགས་པའི་ཆོས་འདིས་འདས་པ་དང་མ་འོངས་པ་ལ་ཚུལ་འདྲེན
imaññeva te dukkhaṃ abbhaññaṃsu|དེ་དག་གིས་སྡུག་བསྔལ་འདི་ཉིད་མངོན་པར་ཤེས
imaññeva te dukkhaṃ abhijānissanti|དེ་དག་གིས་སྡུག་བསྔལ་འདི་ཉིད་མངོན་པར་ཤེས་པར་འགྱུར
idha bhikkhu parasattānaṃ parapuggalānaṃ cetasā ceto paricca pajānāti|འདི་ན་དགེ་སློང་སེམས་ཅན་གཞན་དང་གང་ཟག་གཞན་རྣམས་ཀྱི་སེམས་སེམས་ཀྱིས་ཡོངས་སུ་བཅད་ནས་རབ་ཏུ་ཤེས
ṭhapetvā dhamme ñāṇaṃ anvaye ñāṇaṃ pariye ñāṇaṃ|ཆོས་ཤེས་པ་དང་རྗེས་སུ་ཤེས་པ་དང་ཕ་རོལ་གྱི་སེམས་ཤེས་པ་མ་གཏོགས་པ
avasesā paññā sammutiñāṇaṃ|ཤེས་རབ་ལྷག་མ་ནི་ཀུན་རྫོབ་ཤེས་པའོ
avasesā paññā neva ācayāya no apacayāya|ཤེས་རབ་ལྷག་མ་ནི་འཕེལ་བའི་ཕྱིར་ཡང་མིན་འགྲིབ་པའི་ཕྱིར་ཡང་མིན་པའོ
catūsu maggesu paññā apacayāya no|ལམ་བཞི་ལ་ཤེས་རབ་ནི་འགྲིབ་པའི་ཕྱིར་ཡིན་ལ
ācayāya|འཕེལ་བའི་ཕྱིར་མིན
yāya paññāya kāmesu vītarāgo hoti|ཤེས་རབ་གང་གིས་འདོད་པ་རྣམས་ལ་འདོད་ཆགས་དང་བྲལ་བར་འགྱུར་ལ
na ca abhiññāyo paṭivijjhati na ca saccāni|མངོན་པར་ཤེས་པ་རྣམས་ཀྱང་མི་རྟོགས། བདེན་པ་རྣམས་ཀྱང་མི་རྟོགས་པའི
paññā nibbidāya no paṭivedhāya|ཤེས་རབ་དེ་ནི་སྐྱོ་བའི་ཕྱིར་ཡིན་ལ་རྟོགས་པའི་ཕྱིར་མིན
sveva paññāya kāmesu vītarāgo samāno abhiññāyo paṭivijjhati na ca saccāni|དེ་ཉིད་ཤེས་རབ་ཀྱིས་འདོད་པ་རྣམས་ལ་འདོད་ཆགས་དང་བྲལ་བར་གྱུར་ནས་མངོན་པར་ཤེས་པ་རྣམས་རྟོགས་ཀྱི་བདེན་པ་རྣམས་མི་རྟོགས་པའི
paññā paṭivedhāya no nibbidāya|ཤེས་རབ་དེ་ནི་རྟོགས་པའི་ཕྱིར་ཡིན་ལ་སྐྱོ་བའི་ཕྱིར་མིན
"""))
for p, b in [("dukkha", "སྡུག་བསྔལ་"), ("dukkhasamudaya", "ཀུན་འབྱུང་"), ("dukkhanirodha", "འགོག་པ་")]:
    X.setdefault(f"{p}ṃ abbhaññaṃsu", b + "མངོན་པར་ཤེས")
    X.setdefault(f"{p}ṃ abhijānissanti", b + "མངོན་པར་ཤེས་པར་འགྱུར")
    X.setdefault(f"imaññeva te {p}ṃ abbhaññaṃsu", "དེ་དག་གིས་" + b + "འདི་ཉིད་མངོན་པར་ཤེས")
    X.setdefault(f"imaññeva te {p}ṃ abhijānissanti", "དེ་དག་གིས་" + b + "འདི་ཉིད་མངོན་པར་ཤེས་པར་འགྱུར")
X["dukkhanirodhagāminiṃ paṭipadaṃ abbhaññaṃsu"] = "འགོག་པར་འགྲོ་བའི་ལམ་མངོན་པར་ཤེས"
X["dukkhanirodhagāminiṃ paṭipadaṃ abhijānissanti"] = "འགོག་པར་འགྲོ་བའི་ལམ་མངོན་པར་ཤེས་པར་འགྱུར"
X["imaññeva te dukkhanirodhagāminiṃ paṭipadaṃ abbhaññaṃsu"] = "དེ་དག་གིས་འགོག་པར་འགྲོ་བའི་ལམ་འདི་ཉིད་མངོན་པར་ཤེས"
X["imaññeva te dukkhanirodhagāminiṃ paṭipadaṃ abhijānissantī"] = "དེ་དག་གིས་འགོག་པར་འགྲོ་བའི་ལམ་འདི་ཉིད་མངོན་པར་ཤེས་པར་འགྱུར"
X["ye hi keci atītamaddhānaṃ samaṇā vā brāhmaṇā vā dukkhaṃ abbhaññaṃsu"] = "འདས་པའི་དུས་ན་དགེ་སྦྱོང་ངམ་བྲམ་ཟེ་གང་དག་སྡུག་བསྔལ་མངོན་པར་ཤེས"
X["ye hi keci anāgatamaddhānaṃ samaṇā vā brāhmaṇā vā dukkhaṃ abhijānissanti"] = "མ་འོངས་པའི་དུས་ན་དགེ་སྦྱོང་ངམ་བྲམ་ཟེ་གང་དག་སྡུག་བསྔལ་མངོན་པར་ཤེས་པར་འགྱུར"

NOUN["ācayagāminī paññā"] = "འཕེལ་བར་འགྲོ་བའི་ཤེས་རབ"
NOUN["apacayagāminī paññā"] = "འགྲིབ་པར་འགྲོ་བའི་ཤེས་རབ"
NOUN["nevācayagāmināpacayagāminī paññā"] = "འཕེལ་བར་འགྲོ་བའང་མིན་འགྲིབ་པར་འགྲོ་བའང་མིན་པའི་ཤེས་རབ"
_term0 = term


def term(t):
    r = _term0(t)
    if r:
        return r
    m = re.fullmatch(r"(.+)vippayuttā (.+) paññā", t.strip())
    if m:
        a = pred(m[1] + "vippayutta" + m[2])
        if a:
            return gen(a) + "་ཤེས་རབ"
    return None


for n in (22, 34, 42, 54, 66):
    X[f"({n}) atthi ācayagāminī"] = f"({str(n).translate(DIGITS)}) འཕེལ་བར་འགྲོ་བ་ཡང་ཡོད"
X["(1) pañcaṅgiko sammāsamādhi (2) pañcañāṇiko sammāsamādhi"] = "(༡) ཡན་ལག་ལྔ་པའི་ཡང་དག་པའི་ཏིང་ངེ་འཛིན། (༢) ཤེས་པ་ལྔ་པའི་ཡང་དག་པའི་ཏིང་ངེ་འཛིན"
X["nānārammaṇāti aññaṃ cakkhuviññāṇassa vatthu ca ārammaṇañca"] = "དམིགས་པ་ཐ་དད་པ་ཅན་ཞེས་བྱ་བ་ནི་མིག་གི་རྣམ་པར་ཤེས་པའི་གཞི་དང་དམིགས་པ་ཡང་གཞན"
ACTS = [("kañci iriyāpathaṃ kappeti", "སྤྱོད་ལམ་འགའ་ཡང་མི་རྟོག", "kappetīti"),
        ("kāyakammaṃ na vacīkammaṃ paṭṭhapeti", "ལུས་ཀྱི་ལས་དང་ངག་གི་ལས་མི་རྩོམ", "paṭṭhapetīti"),
        ("kusalākusalaṃ dhammaṃ samādiyati", "དགེ་བ་དང་མི་དགེ་བའི་ཆོས་ཡང་དག་པར་མི་ལེན", "samādiyatīti"),
        ("samāpajjati na vuṭṭhāti", "སྙོམས་པར་མི་འཇུག མི་ལྡང", "vuṭṭhātīti"),
        ("cavati na uppajjati", "འཆི་འཕོ་བ་མིན། སྐྱེ་བའང་མིན", "uppajjatīti"),
        ("supati na paṭibujjhati na supinaṃ passati", "གཉིད་མི་ལོག མི་སད། རྨི་ལམ་མི་མཐོང", "passatīti"),
        ("kañci dhammaṃ paṭivijānāti", "ཆོས་འགའ་ཡང་རྣམ་པར་མི་ཤེས", "paṭivijānātīti")]
F = "རྣམ་པར་ཤེས་པ་ལྔས་"
A = "རྣམ་པར་ཤེས་པ་ལྔའི་དེ་མ་ཐག་"
M = "རྣམ་པར་ཤེས་པ་ལྔའི་དེ་མ་ཐག་པའི་ཡིད་ཀྱི་ཁམས་ཀྱིས་ཀྱང་"
for tail, b, quoted in ACTS:
    q = tail.rsplit(" ", 1)[0] + " " + quoted
    X[f"pañcahi viññāṇehi na {q} pañcahi viññāṇehi na {tail}"] = f"{F}{b}་ཞེས་བྱ་བ་ནི་{F}{b}"
    X[f"pañcannaṃ viññāṇānaṃ samanantarāpi na {q} pañcannaṃ"] = f"{A}ཏུ་ཡང་{b}་ཞེས་བྱ་བ་ནི་རྣམ་པར་ཤེས་པ་ལྔའི"
    X[f"viññāṇānaṃ samanantarā manodhātuyāpi na {tail}"] = f"{M}{b}"
    X[f"pañcannaṃ viññāṇānaṃ samanantarāpi na {q} pañcannaṃ viññāṇānaṃ samanantarā manodhātuyāpi na {tail}"] = f"{A}ཏུ་ཡང་{b}་ཞེས་བྱ་བ་ནི་{M}{b}"
    X[f"pañcannaṃ viññāṇānaṃ samanantarāpi na {q} pañcannaṃ viññāṇānaṃ samanantarā manodhātuyāpi na"] = f"{A}ཏུ་ཡང་{b}་ཞེས་བྱ་བ་ནི་{M}"
    X[f"{q} pañcannaṃ viññāṇānaṃ samanantarā manodhātuyāpi na {tail}"] = f"{b}་ཞེས་བྱ་བ་ནི་{M}{b}"
    X[tail] = b
X["kusalākusalaṃ dhammaṃ samādiyati"] = "དགེ་བ་དང་མི་དགེ་བའི་ཆོས་ཡང་དག་པར་མི་ལེན"
X["samāpajjati na vuṭṭhāti"] = "སྙོམས་པར་མི་འཇུག མི་ལྡང"
X["paṭivijānātīti pañcannaṃ viññāṇānaṃ samanantarā manodhātuyāpi na kañci dhammaṃ paṭivijānāti"] = "རྣམ་པར་མི་ཤེས་ཞེས་བྱ་བ་ནི་" + M + "ཆོས་འགའ་ཡང་རྣམ་པར་མི་ཤེས"
X["gamanaṃ vā ṭhānaṃ vā nisajjaṃ vā seyyaṃ vā"] = "འགྲོ་བའམ། འགྲེང་བའམ། འདུག་པའམ། ཉལ་བའོ"
