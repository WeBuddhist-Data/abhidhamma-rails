"""Fill bo-1-subtitle.md from Claude's own clause translations (no API, no key).

The Pali of book 1 repeats heavily. Each block is cut at its punctuation into
clauses; each clause is translated once below; a block is written only when every
one of its clauses is known. Blocks already in the output are never changed.

    python fill_manual.py            write
    python fill_manual.py --check    report only
"""

import re
import sys

import phrases_jhana as j
import phrases_abyakata as ab
import phrases_akusala as ak
import phrases_lokuttara as lk
import phrases_rupa as rp
import phrases_vibhatti as vb
import phrases_nikkhepa as nk
import phrases_atthakatha as at
import translate as t

SPLIT = re.compile(r"(…pe…|…|[,.;?\n–‘’“”])")

# ---- single words and fixed phrases (lower-cased Pali)
W = {}
for row in """
phasso|རེག་པ
vedanā|ཚོར་བ
saññā|འདུ་ཤེས
cetanā|སེམས་པ
cittaṃ|སེམས
vitakko|རྟོག་པ
vicāro|དཔྱོད་པ
pīti|དགའ་བ
sukhaṃ|བདེ་བ
cittassekaggatā|སེམས་རྩེ་གཅིག་པ
saddhindriyaṃ|དད་པའི་དབང་པོ
vīriyindriyaṃ|བརྩོན་འགྲུས་ཀྱི་དབང་པོ
satindriyaṃ|དྲན་པའི་དབང་པོ
samādhindriyaṃ|ཏིང་ངེ་འཛིན་གྱི་དབང་པོ
paññindriyaṃ|ཤེས་རབ་ཀྱི་དབང་པོ
manindriyaṃ|ཡིད་ཀྱི་དབང་པོ
somanassindriyaṃ|ཡིད་བདེ་བའི་དབང་པོ
upekkhindriyaṃ|བཏང་སྙོམས་ཀྱི་དབང་པོ
jīvitindriyaṃ|སྲོག་གི་དབང་པོ
sammādiṭṭhi|ཡང་དག་པའི་ལྟ་བ
sammāsaṅkappo|ཡང་དག་པའི་རྟོག་པ
sammāvāyāmo|ཡང་དག་པའི་རྩོལ་བ
sammāsati|ཡང་དག་པའི་དྲན་པ
sammāsamādhi|ཡང་དག་པའི་ཏིང་ངེ་འཛིན
saddhābalaṃ|དད་པའི་སྟོབས
vīriyabalaṃ|བརྩོན་འགྲུས་ཀྱི་སྟོབས
satibalaṃ|དྲན་པའི་སྟོབས
samādhibalaṃ|ཏིང་ངེ་འཛིན་གྱི་སྟོབས
paññābalaṃ|ཤེས་རབ་ཀྱི་སྟོབས
hiribalaṃ|ངོ་ཚ་ཤེས་པའི་སྟོབས
ottappabalaṃ|ཁྲེལ་ཡོད་པའི་སྟོབས
alobho|མ་ཆགས་པ
adoso|ཞེ་སྡང་མེད་པ
amoho|གཏི་མུག་མེད་པ
anabhijjhā|བརྣབ་སེམས་མེད་པ
abyāpādo|གནོད་སེམས་མེད་པ
hirī|ངོ་ཚ་ཤེས་པ
ottappaṃ|ཁྲེལ་ཡོད་པ
kāyapassaddhi|ལུས་ཤིན་ཏུ་སྦྱངས་པ
cittapassaddhi|སེམས་ཤིན་ཏུ་སྦྱངས་པ
kāyalahutā|ལུས་ཡང་བ
cittalahutā|སེམས་ཡང་བ
kāyamudutā|ལུས་མཉེན་པ
cittamudutā|སེམས་མཉེན་པ
kāyakammaññatā|ལུས་ལས་སུ་རུང་བ
cittakammaññatā|སེམས་ལས་སུ་རུང་བ
kāyapāguññatā|ལུས་གོམས་པ
cittapāguññatā|སེམས་གོམས་པ
kāyujukatā|ལུས་དྲང་པོ་ཉིད
cittujukatā|སེམས་དྲང་པོ་ཉིད
sati|དྲན་པ
sampajaññaṃ|ཤེས་བཞིན
samatho|ཞི་གནས
vipassanā|ལྷག་མཐོང
paggāho|རབ་ཏུ་འཛིན་པ
avikkhepo|མི་གཡེང་བ
upekkhā|བཏང་སྙོམས
vedanākkhandho|ཚོར་བའི་ཕུང་པོ
saññākkhandho|འདུ་ཤེས་ཀྱི་ཕུང་པོ
saṅkhārakkhandho|འདུ་བྱེད་ཀྱི་ཕུང་པོ
viññāṇakkhandho|རྣམ་པར་ཤེས་པའི་ཕུང་པོ
manāyatanaṃ|ཡིད་ཀྱི་སྐྱེ་མཆེད
dhammāyatanaṃ|ཆོས་ཀྱི་སྐྱེ་མཆེད
manoviññāṇadhātu|ཡིད་ཀྱི་རྣམ་པར་ཤེས་པའི་ཁམས
dhammadhātu|ཆོས་ཀྱི་ཁམས
phassāhāro|རེག་པའི་ཟས
manosañcetanāhāro|ཡིད་ལ་སེམས་པའི་ཟས
viññāṇāhāro|རྣམ་པར་ཤེས་པའི་ཟས
dhammā|ཆོས་རྣམས
khandhā|ཕུང་པོ་རྣམས
āyatanāni|སྐྱེ་མཆེད་རྣམས
dhātuyo|ཁམས་རྣམས
āhārā|ཟས་རྣམས
indriyāni|དབང་པོ་རྣམས
jhānaṃ|བསམ་གཏན
maggo|ལམ
balāni|སྟོབས་རྣམས
hetū|རྒྱུ་རྣམས
cattāro khandhā|ཕུང་པོ་བཞི
dvāyatanāni|སྐྱེ་མཆེད་གཉིས
dve dhātuyo|ཁམས་གཉིས
tayo āhārā|ཟས་གསུམ
aṭṭhindriyāni|དབང་པོ་བརྒྱད
sattindriyāni|དབང་པོ་བདུན
pañcaṅgikaṃ jhānaṃ|ཡན་ལག་ལྔ་པའི་བསམ་གཏན
caturaṅgikaṃ jhānaṃ|ཡན་ལག་བཞི་པའི་བསམ་གཏན
pañcaṅgiko maggo|ཡན་ལག་ལྔ་པའི་ལམ
caturaṅgiko maggo|ཡན་ལག་བཞི་པའི་ལམ
satta balāni|སྟོབས་བདུན
cha balāni|སྟོབས་དྲུག
tayo hetū|རྒྱུ་གསུམ
dve hetū|རྒྱུ་གཉིས
eko phasso|རེག་པ་གཅིག
ekā vedanā|ཚོར་བ་གཅིག
ekā saññā|འདུ་ཤེས་གཅིག
ekā cetanā|སེམས་པ་གཅིག
ekaṃ cittaṃ|སེམས་གཅིག
eko vedanākkhandho|ཚོར་བའི་ཕུང་པོ་གཅིག
eko saññākkhandho|འདུ་ཤེས་ཀྱི་ཕུང་པོ་གཅིག
eko saṅkhārakkhandho|འདུ་བྱེད་ཀྱི་ཕུང་པོ་གཅིག
eko viññāṇakkhandho|རྣམ་པར་ཤེས་པའི་ཕུང་པོ་གཅིག
ekaṃ manāyatanaṃ|ཡིད་ཀྱི་སྐྱེ་མཆེད་གཅིག
ekaṃ manindriyaṃ|ཡིད་ཀྱི་དབང་པོ་གཅིག
ekā manoviññāṇadhātu|ཡིད་ཀྱི་རྣམ་པར་ཤེས་པའི་ཁམས་གཅིག
ekaṃ dhammāyatanaṃ|ཆོས་ཀྱི་སྐྱེ་མཆེད་གཅིག
ekā dhammadhātu|ཆོས་ཀྱི་ཁམས་གཅིག
phusanā|རེག་བྱེད
saṃphusanā|ཡང་དག་པར་རེག་པ
saṃphusitattaṃ|ཡང་དག་པར་རེག་པ་ཉིད
sañjānanā|ཀུན་ཤེས་པ
sañjānitattaṃ|ཀུན་ཤེས་པ་ཉིད
sañcetanā|ཀུན་ཏུ་སེམས་པ
cetayitattaṃ|སེམས་པར་གྱུར་པ་ཉིད
mano|ཡིད
mānasaṃ|ཡིད་ཀྱི་རང་བཞིན
hadayaṃ|སྙིང་པོ
paṇḍaraṃ|དཀར་བ
viññāṇaṃ|རྣམ་པར་ཤེས་པ
tajjāmanoviññāṇadhātu|དེ་ལས་སྐྱེས་པའི་ཡིད་ཀྱི་རྣམ་པར་ཤེས་པའི་ཁམས
takko|རྟོག་གེ
saṅkappo|ཀུན་ཏུ་རྟོག་པ
appanā|གཏོད་པ
byappanā|རབ་ཏུ་གཏོད་པ
cetaso abhiniropanā|སེམས་མངོན་པར་འཇོག་པ
cāro|རྒྱུ་བ
anuvicāro|རྗེས་སུ་དཔྱོད་པ
upavicāro|ཉེ་བར་དཔྱོད་པ
cittassa anusandhānatā|སེམས་རྗེས་སུ་སྦྱོར་བ་ཉིད
anupekkhanatā|རྗེས་སུ་རྟོག་པ་ཉིད
pāmojjaṃ|རབ་ཏུ་དགའ་བ
āmodanā|མགུ་བ
pamodanā|རབ་ཏུ་མགུ་བ
hāso|སྤྲོ་བ
pahāso|རབ་ཏུ་སྤྲོ་བ
vitti|ཚིམ་པ
odagyaṃ|སེམས་འཕགས་པ
attamanatā cittassa|སེམས་ཡིད་རངས་པ་ཉིད
attamanatā|ཡིད་རངས་པ་ཉིད
ṭhiti|གནས་པ
saṇṭhiti|ཡང་དག་པར་གནས་པ
avaṭṭhiti|བརྟན་པར་གནས་པ
avisāhāro|མི་འཕྲོ་བ
avisāhaṭamānasatā|ཡིད་མི་འཕྲོ་བ་ཉིད
saddhā|དད་པ
saddahanā|ཡིད་ཆེས་པ
okappanā|ངེས་པར་མོས་པ
abhippasādo|མངོན་པར་དང་བ
vīriyaṃ|བརྩོན་འགྲུས
nikkamo|ངེས་པར་འབྱུང་བའི་རྩོལ་བ
parakkamo|པ་རོལ་གནོན་པ
uyyāmo|འབད་པ
vāyāmo|རྩོལ་བ
ussāho|སྤྲོ་བ
ussoḷhī|ལྷག་པར་སྤྲོ་བ
thāmo|མཐུ
dhiti|བརྟན་པ
asithilaparakkamatā|རྩོལ་བ་ལྷོད་པ་མེད་པ་ཉིད
anikkhittachandatā|འདུན་པ་མི་འདོར་བ་ཉིད
anikkhittadhuratā|ཁུར་མི་འདོར་བ་ཉིད
dhurasampaggāho|ཁུར་རབ་ཏུ་འཛིན་པ
anussati|རྗེས་སུ་དྲན་པ
paṭissati|སོ་སོར་དྲན་པ
saraṇatā|དྲན་བྱེད་ཉིད
dhāraṇatā|འཛིན་པ་ཉིད
apilāpanatā|མི་འཕྱོ་བ་ཉིད
asammussanatā|མི་བརྗེད་པ་ཉིད
paññā|ཤེས་རབ
pajānanā|རབ་ཏུ་ཤེས་པ
vicayo|རྣམ་པར་འབྱེད་པ
pavicayo|རབ་ཏུ་རྣམ་པར་འབྱེད་པ
dhammavicayo|ཆོས་རབ་ཏུ་རྣམ་པར་འབྱེད་པ
sallakkhaṇā|མཚན་ཉིད་རྟོགས་པ
upalakkhaṇā|ཉེ་བར་མཚོན་པ
paccupalakkhaṇā|སོ་སོར་ཉེ་བར་མཚོན་པ
paṇḍiccaṃ|མཁས་པ་ཉིད
kosallaṃ|མཁས་པ
nepuññaṃ|ཞིབ་མོར་མཁས་པ
vebhabyā|རྣམ་པར་འབྱེད་མཁས
cintā|སེམས་གཞོལ་བ
upaparikkhā|ཉེ་བར་བརྟག་པ
bhūrī|ས་ལྟར་རྒྱ་ཆེ་བ
medhā|ཡིད་གཞུངས
pariṇāyikā|འདྲེན་པར་བྱེད་པ
patodo|ལྕག
paññāsatthaṃ|ཤེས་རབ་ཀྱི་མཚོན་ཆ
paññāpāsādo|ཤེས་རབ་ཀྱི་ཁང་བཟང
paññāāloko|ཤེས་རབ་ཀྱི་སྣང་བ
paññāobhāso|ཤེས་རབ་ཀྱི་འོད
paññāpajjoto|ཤེས་རབ་ཀྱི་སྒྲོན་མེ
paññāratanaṃ|ཤེས་རབ་རིན་པོ་ཆེ
āyu|ཚེ
yapanā|འཚོ་བ
yāpanā|འཚོ་བར་བྱེད་པ
iriyanā|སྤྱོད་པ
vattanā|འཇུག་པ
pālanā|སྐྱོང་བ
jīvitaṃ|སྲོག
alubbhanā|ཆགས་པར་མི་བྱེད་པ
alubbhitattaṃ|མ་ཆགས་པ་ཉིད
asārāgo|ཀུན་ཏུ་མ་ཆགས་པ
asārajjanā|ཀུན་ཏུ་ཆགས་པར་མི་བྱེད་པ
asārajjitattaṃ|ཀུན་ཏུ་མ་ཆགས་པ་ཉིད
alobho kusalamūlaṃ|མ་ཆགས་པ་དགེ་བའི་རྩ་བ
adussanā|སྡང་བར་མི་བྱེད་པ
adussitattaṃ|མི་སྡང་བ་ཉིད
abyāpajjo|གནོད་པ་མེད་པ
adoso kusalamūlaṃ|ཞེ་སྡང་མེད་པ་དགེ་བའི་རྩ་བ
amoho kusalamūlaṃ|གཏི་མུག་མེད་པ་དགེ་བའི་རྩ་བ
passaddhi|ཤིན་ཏུ་སྦྱངས་པ
paṭipassaddhi|རབ་ཏུ་ཤིན་སྦྱངས
passambhanā|རབ་ཏུ་ཞི་བར་བྱེད་པ
paṭipassambhanā|སོ་སོར་རབ་ཏུ་ཞི་བར་བྱེད་པ
paṭipassambhitattaṃ|སོ་སོར་རབ་ཏུ་ཞི་བ་ཉིད
lahutā|ཡང་བ
lahupariṇāmatā|མྱུར་དུ་འགྱུར་བ་ཉིད
adandhanatā|མི་བུལ་བ་ཉིད
avitthanatā|མི་རེངས་པ་ཉིད
mudutā|མཉེན་པ
maddavatā|འཇམ་པ་ཉིད
akakkhaḷatā|མི་རྩུབ་པ་ཉིད
akathinatā|མི་སྲ་བ་ཉིད
kammaññatā|ལས་སུ་རུང་བ
kammaññattaṃ|ལས་སུ་རུང་བ་ཉིད
kammaññabhāvo|ལས་སུ་རུང་བའི་དངོས་པོ
paguṇatā|གོམས་པ
paguṇattaṃ|གོམས་པ་ཉིད
paguṇabhāvo|གོམས་པའི་དངོས་པོ
ujutā|དྲང་བ
ujukatā|དྲང་པོ་ཉིད
ajimhatā|མི་ཡོ་བ་ཉིད
avaṅkatā|མི་གུག་པ་ཉིད
akuṭilatā|མི་འཁྱོག་པ་ཉིད
""".strip().split("\n"):
    k, v = row.split("|")
    W[k] = v

# one-off words that are forms of the same names
W["vedanākkhandhassa"] = "ཚོར་བའི་ཕུང་པོ"
W["saññākkhandhassa"] = "འདུ་ཤེས་ཀྱི་ཕུང་པོ"
W["saṅkhārakkhandhassa"] = "འདུ་བྱེད་ཀྱི་ཕུང་པོ"

DEM = r"(?:ayaṃ|idaṃ|ime|imā|imāni)"
ASK = r"(?:katamo|katamā|katamaṃ|katame|katamāni)"
NOW = "དེའི་ཚེ་"


def words(s):
    """Split a run of Pali terms into known words, longest phrase first."""
    parts, out, i = s.split(), [], 0
    while i < len(parts):
        for j in range(len(parts), i, -1):
            key = " ".join(parts[i:j])
            if key in W:
                out.append(W[key])
                i = j
                break
        else:
            return None
    return out


def shad(s):
    if s.endswith("…") or s.endswith("།"):
        return s
    if s.endswith("ག"):
        return s
    if s.endswith("ང"):
        return s + "་།"
    return s + "།"


def series(items):
    return " ".join([shad(x + "་དང་" if not x.endswith("་") else x) for x in items[:-1]] + [items[-1]])


def frame(c):
    s = c.lower()
    m = re.fullmatch(rf"{ASK} tasmiṃ samaye (.+?) (?:hoti|honti)", s)
    if m and m[1] in W:
        return f"{NOW}{W[m[1]]}་གང་ཞེ་ན"
    m = re.fullmatch(rf"{DEM} tasmiṃ samaye (.+?) (?:hoti|honti)", s)
    if m and m[1] in W:
        return f"འདི་ནི་{NOW}{W[m[1]]}་ཡིན་ནོ"
    m = re.fullmatch(r"(tasmiṃ samaye )?(.+?) (?:hoti|honti)", s)
    if m and m[2] in W:
        return f"{NOW if m[1] else ''}{W[m[2]]}་ཡོད"
    w = words(s)
    return series(w) if w else None


# ---- clauses that need their own wording
G = "དགེ་བ"
MIND = "འདོད་པ་ན་སྤྱོད་པའི་དགེ་བའི་སེམས་"
WHEN = "དུས་གང་གི་ཚེ་" + MIND
JOY, EVEN = "ཡིད་བདེ་བ་དང་ལྷན་ཅིག་པ་", "བཏང་སྙོམས་དང་ལྷན་ཅིག་པ་"
KNOW, NOKNOW = "ཡེ་ཤེས་དང་ལྡན་པ་", "ཡེ་ཤེས་དང་མི་ལྡན་པ་"
FORM = "གཟུགས་ལ་དམིགས་པའམ"
BORN = "དེ་ལས་སྐྱེས་པའི་ཡིད་ཀྱི་རྣམ་པར་ཤེས་པའི་ཁམས་ཀྱི་འདུས་ཏེ་རེག་པ་ལས་སྐྱེས་པའི་"
TOUCH = "སེམས་ཀྱི་འདུས་ཏེ་རེག་པ་ལས་སྐྱེས་པའི་"
WHICH = NOW + "གང་"
SHAME = "སྡིག་པ་མི་དགེ་བའི་ཆོས་རྣམས་ལ་སྙོམས་པར་འཇུག་པ་ལ་"
ASIDE = "བཞག་ནས"
OTHERS = "གཞན་ཡང་དེའི་ཚེ་རྟེན་ཅིང་འབྲེལ་བར་འབྱུང་བའི་གཟུགས་ཅན་མ་ཡིན་པའི་ཆོས་གང་དག་ཡོད་པ"
NEITHER = "སེམས་ཀྱི་སིམ་པ་ཡང་མ་ཡིན་མི་སིམ་པ་ཡང་མ་ཡིན་པ"
FELT = "སྡུག་བསྔལ་ཡང་མ་ཡིན་བདེ་བ་ཡང་མ་ཡིན་པར་མྱོང་བ། " + TOUCH + "སྡུག་བསྔལ་ཡང་མ་ཡིན་བདེ་བ་ཡང་མ་ཡིན་པའི་ཚོར་བ"
PLEASE = "སིམ་པ་བདེ་བར་མྱོང་བ། " + TOUCH + "སིམ་པ་བདེ་བའི་ཚོར་བ"


def mind(feel, link, prompted="", tail=""):
    return WHEN + feel + link + prompted + tail


P = "སེམས་འདུ་བྱེད་དང་བཅས་པ་"
X = {
    "katame dhammā kusalā": "དགེ་བའི་ཆོས་རྣམས་གང་ཞེ་ན",
    "ime dhammā kusalā": "ཆོས་འདི་དག་ནི་དགེ་བའོ",
    "yasmiṃ samaye kāmāvacaraṃ kusalaṃ cittaṃ uppannaṃ hoti somanassasahagataṃ ñāṇasampayuttaṃ rūpārammaṇaṃ vā": mind(JOY, KNOW, tail="སྐྱེས་པར་གྱུར་པ། " + FORM),
    "saddārammaṇaṃ vā gandhārammaṇaṃ vā rasārammaṇaṃ vā phoṭṭhabbārammaṇaṃ vā dhammārammaṇaṃ vā yaṃ yaṃ vā panārabbha": "སྒྲ་ལ་དམིགས་པའམ། དྲི་ལ་དམིགས་པའམ། རོ་ལ་དམིགས་པའམ། རེག་བྱ་ལ་དམིགས་པའམ། ཆོས་ལ་དམིགས་པའམ། ཡང་ན་གང་དང་གང་ལ་བརྟེན་ཏེ་སྐྱེས་པ",
    "dhammārammaṇaṃ vā yaṃ yaṃ vā panārabbha": "ཆོས་ལ་དམིགས་པའམ། ཡང་ན་གང་དང་གང་ལ་བརྟེན་ཏེ་སྐྱེས་པ",
    "ye vā pana tasmiṃ samaye aññepi atthi paṭiccasamuppannā arūpino dhammā": OTHERS,
    "yaṃ tasmiṃ samaye tajjāmanoviññāṇadhātusamphassajaṃ cetasikaṃ sātaṃ cetasikaṃ sukhaṃ": WHICH + BORN + "སེམས་ཀྱི་སིམ་པ། སེམས་ཀྱི་བདེ་བ",
    "cetosamphassajaṃ sātaṃ sukhaṃ vedayitaṃ cetosamphassajā sātā sukhā vedanā": TOUCH + PLEASE.split("། ", 1)[0] + "། " + TOUCH + "སིམ་པ་བདེ་བའི་ཚོར་བ",
    "yā tasmiṃ samaye tajjāmanoviññāṇadhātusamphassajā": WHICH + BORN.rstrip("་"),
    "yo tasmiṃ samaye phasso phusanā saṃphusanā saṃphusitattaṃ": WHICH + "རེག་པ། རེག་བྱེད། ཡང་དག་པར་རེག་པ། ཡང་དག་པར་རེག་པ་ཉིད",
    "yaṃ tasmiṃ samaye cetasikaṃ sātaṃ cetasikaṃ sukhaṃ cetosamphassajaṃ": WHICH + "སེམས་ཀྱི་སིམ་པ། སེམས་ཀྱི་བདེ་བ། " + TOUCH.rstrip("་"),
    "sātaṃ sukhaṃ vedayitaṃ cetosamphassajā sātā sukhā vedanā": PLEASE,
    "yo tesaṃ arūpīnaṃ dhammānaṃ āyu ṭhiti yapanā yāpanā": "གཟུགས་ཅན་མ་ཡིན་པའི་ཆོས་དེ་དག་གི་ཚེ། གནས་པ། འཚོ་བ། འཚོ་བར་བྱེད་པ་གང་ཡིན་པ",
    "yo tesaṃ arūpīnaṃ dhammānaṃ āyu ṭhiti yapanā yāpanā iriyanā vattanā pālanā": "གཟུགས་ཅན་མ་ཡིན་པའི་ཆོས་དེ་དག་གི་ཚེ། གནས་པ། འཚོ་བ། འཚོ་བར་བྱེད་པ། སྤྱོད་པ། འཇུག་པ། སྐྱོང་བ་གང་ཡིན་པ",
    "yaṃ tasmiṃ samaye hirīyati hiriyitabbena hirīyati": WHICH + "ངོ་ཚ་བར་བྱ་བ་ལ་ངོ་ཚ་བ",
    "pāpakānaṃ akusalānaṃ dhammānaṃ samāpattiyā": SHAME + "ངོ་ཚ་བ",
    "yaṃ tasmiṃ samaye ottappati ottappitabbena": WHICH + "ཁྲེལ་བར་བྱ་བ་ལ་ཁྲེལ་བ",
    "ottappati pāpakānaṃ akusalānaṃ dhammānaṃ samāpattiyā": SHAME + "ཁྲེལ་བ",
    "yaṃ tasmiṃ samaye ottappati ottappitabbena ottappati pāpakānaṃ": WHICH + "ཁྲེལ་བར་བྱ་བ་ལ་ཁྲེལ་བ། སྡིག་པ",
    "akusalānaṃ dhammānaṃ samāpattiyā": "མི་དགེ་བའི་ཆོས་རྣམས་ལ་སྙོམས་པར་འཇུག་པ་ལ་ཁྲེལ་བ",
    "padabhājanīyaṃ": "ཚིག་རྣམ་པར་འབྱེད་པའོ",
    "paṭhamabhāṇavāro": "ཁ་ཏོན་གྱི་སྐབས་དང་པོའོ",
    "dutiyabhāṇavāro": "ཁ་ཏོན་གྱི་སྐབས་གཉིས་པའོ",
    "tasmiṃ kho pana samaye cattāro khandhā honti": "ཡང་དེའི་ཚེ་ཕུང་པོ་བཞི་ཡོད",
    "tasmiṃ kho pana samaye dhammā honti": "ཡང་དེའི་ཚེ་ཆོས་རྣམས་ཡོད",
    "ṭhapetvā vedanākkhandhaṃ": "ཚོར་བའི་ཕུང་པོ་" + ASIDE,
    "ṭhapetvā saññākkhandhaṃ": "འདུ་ཤེས་ཀྱི་ཕུང་པོ་" + ASIDE,
    "ṭhapetvā viññāṇakkhandhaṃ": "རྣམ་པར་ཤེས་པའི་ཕུང་པོ་" + ASIDE,
    "paṭhamaṃ cittaṃ": "སེམས་དང་པོའོ",
    "dutiyaṃ cittaṃ": "སེམས་གཉིས་པའོ",
    "tatiyaṃ cittaṃ": "སེམས་གསུམ་པའོ",
    "catutthaṃ cittaṃ": "སེམས་བཞི་པའོ",
    "pañcamaṃ cittaṃ": "སེམས་ལྔ་པའོ",
    "chaṭṭhaṃ cittaṃ": "སེམས་དྲུག་པའོ",
    "sattamaṃ cittaṃ": "སེམས་བདུན་པའོ",
    "aṭṭhamaṃ cittaṃ": "སེམས་བརྒྱད་པའོ",
    "aṭṭha kāmāvacaramahākusalacittāni": "འདོད་པ་ན་སྤྱོད་པའི་དགེ་བའི་སེམས་ཆེན་པོ་བརྒྱད་དོ",
    "yasmiṃ samaye kāmāvacaraṃ kusalaṃ cittaṃ uppannaṃ hoti somanassasahagataṃ": mind(JOY, ""),
    "ñāṇasampayuttaṃ sasaṅkhārena rūpārammaṇaṃ vā": KNOW + P + "སྐྱེས་པར་གྱུར་པ། " + FORM,
    "yasmiṃ samaye kāmāvacaraṃ kusalaṃ cittaṃ uppannaṃ hoti somanassasahagataṃ ñāṇavippayuttaṃ rūpārammaṇaṃ vā": mind(JOY, NOKNOW, tail="སྐྱེས་པར་གྱུར་པ། " + FORM),
    "ñāṇavippayuttaṃ sasaṅkhārena rūpārammaṇaṃ vā": NOKNOW + P + "སྐྱེས་པར་གྱུར་པ། " + FORM,
    "yasmiṃ samaye kāmāvacaraṃ kusalaṃ cittaṃ uppannaṃ hoti upekkhāsahagataṃ ñāṇasampayuttaṃ rūpārammaṇaṃ vā": mind(EVEN, KNOW, tail="སྐྱེས་པར་གྱུར་པ། " + FORM),
    "yasmiṃ samaye kāmāvacaraṃ kusalaṃ cittaṃ uppannaṃ hoti upekkhāsahagataṃ": mind(EVEN, ""),
    "yasmiṃ samaye kāmāvacaraṃ kusalaṃ cittaṃ uppannaṃ hoti upekkhāsahagataṃ ñāṇavippayuttaṃ rūpārammaṇaṃ vā": mind(EVEN, NOKNOW, tail="སྐྱེས་པར་གྱུར་པ། " + FORM),
    "yasmiṃ samaye kāmāvacaraṃ kusalaṃ cittaṃ uppannaṃ hoti upekkhāsahagataṃ ñāṇavippayuttaṃ": mind(EVEN, NOKNOW.rstrip("་")),
    "sasaṅkhārena rūpārammaṇaṃ vā": "འདུ་བྱེད་དང་བཅས་པར་སྐྱེས་པར་གྱུར་པ། " + FORM,
    "yaṃ tasmiṃ samaye tajjāmanoviññāṇadhātusamphassajaṃ cetasikaṃ neva sātaṃ nāsātaṃ cetosamphassajaṃ": WHICH + BORN + NEITHER + "། " + TOUCH.rstrip("་"),
    "adukkhamasukhaṃ vedayitaṃ cetosamphassajā adukkhamasukhā vedanā": FELT,
    "yaṃ tasmiṃ samaye cetasikaṃ neva sātaṃ nāsātaṃ cetosamphassajaṃ": WHICH + NEITHER + "། " + TOUCH.rstrip("་"),
}

STAY = "སེམས་ཀྱི་གནས་པ། ཡང་དག་པར་གནས་པ། བརྟན་པར་གནས་པ། མི་འཕྲོ་བ། མི་གཡེང་བ"
MINDAG = "རྣམ་པར་ཤེས་པའི་ཕུང་པོའི་"
X.update({
    "yā tasmiṃ samaye cittassa ṭhiti saṇṭhiti avaṭṭhiti avisāhāro avikkhepo": WHICH + STAY,
    "yā tasmiṃ samaye cittassa ṭhiti saṇṭhiti avaṭṭhiti avisāhāro avikkhepo avisāhaṭamānasatā": WHICH + STAY + "། ཡིད་མི་འཕྲོ་བ་ཉིད",
    "yā tasmiṃ samaye viññāṇakkhandhassa passaddhi paṭipassaddhi": WHICH + MINDAG + "ཤིན་ཏུ་སྦྱངས་པ། རབ་ཏུ་ཤིན་སྦྱངས",
    "yā tasmiṃ samaye viññāṇakkhandhassa lahutā": WHICH + MINDAG + "ཡང་བ",
    "yā tasmiṃ samaye viññāṇakkhandhassa": WHICH + MINDAG.rstrip("་"),
    "ṭhapetvā saññākkhandhaṃ": "འདུ་ཤེས་ཀྱི་ཕུང་པོ་" + ASIDE,
    "koṭṭhāsavāro": "ཆ་ཤས་ཀྱི་སྐབས་སོ",
    "suññatavāro": "སྟོང་པ་ཉིད་ཀྱི་སྐབས་སོ",
    "cittakammaññatā hoti kāyapāguññatā hoti": "སེམས་ལས་སུ་རུང་བ་ཡོད། ལུས་གོམས་པ་ཡོད",
})
X["ṭhapetvā saññākkhandhaṃ ṭhapetvā viññāṇakkhandhaṃ"] = (
    X["ṭhapetvā saññākkhandhaṃ"] + "། " + X["ṭhapetvā viññāṇakkhandhaṃ"])

HEADS = {
    "1-1-0": "སེམས་སྐྱེ་བའི་ལེའུ།",
    "1-1-1-0": "འདོད་པ་ན་སྤྱོད་པའི་དགེ་བ།",
    "1-1-1-1-0": "ཚིག་རྣམ་པར་འབྱེད་པ།",
    "1-1-1-2-0": "ཆ་ཤས་ཀྱི་སྐབས།",
    "1-1-1-3-0": "སྟོང་པ་ཉིད་ཀྱི་སྐབས།",
}


W.update(lk.W)
W.update(ak.W)
X.update(ak.X)
HEADS.update(ak.HEADS)
W.update(ab.W)
j.P.update(ab.P)
X.update(ab.X)
HEADS.update(ab.HEADS)
for _k, _v in rp.X.items():
    X.setdefault(_k, _v)
HEADS.update(rp.HEADS)
j.P.update(lk.P)
X.update(lk.X)
HEADS.update(lk.HEADS)

HEADS.update(vb.HEADS)
for _k, _v in nk.X.items():
    X.setdefault(_k, _v)
HEADS.update(nk.HEADS)
HEADS.update(at.HEADS)


def clause(c):
    s = c.lower()
    if s in X:
        return X[s]
    known = vb.translate(s) or nk.translate(s) or at.translate(s)
    if known:
        return known
    # "yo/yā/yaṃ tasmiṃ samaye <terms>" opens a definition
    m = re.fullmatch(r"(?:yo|yā|yaṃ) tasmiṃ samaye (?:cetasiko )?(.+)", s)
    if m:
        head = "སེམས་ཀྱི་བརྩོན་འགྲུས་རྩོམ་པ། " if " cetasiko " in s else ""
        rest = m[1].replace("vīriyārambho ", "") if head else m[1]
        w = words(rest)
        return WHICH + head + series(w) if w else None
    # "<terms> ṭhapetvā vedanākkhandhaṃ ..." closes the list of formations
    m = re.fullmatch(r"(ye vā pana .+? dhammā) ṭhapetvā (.+)", s)
    if m:
        asides, dangling = [], m[2].endswith(" ṭhapetvā")
        for noun in re.sub(r" ṭhapetvā$", "", m[2]).split(" ṭhapetvā "):
            if "ṭhapetvā " + noun not in X:
                return None
            asides.append(X["ṭhapetvā " + noun])
        # a trailing "ṭhapetvā" governs a noun in the next piece, where Tibetan says it
        return " ".join(shad(x) for x in [OTHERS] + asides).rstrip("།") if asides or dangling else None
    m = re.fullmatch(r"(\w+) ṭhapetvā (\w+)", s)
    if m and "ṭhapetvā " + m[2] in X:
        first = {"saññākkhandhaṃ": "འདུ་ཤེས་ཀྱི་ཕུང་པོ་" + ASIDE}.get(m[1])
        return first and shad(first) + " " + X["ṭhapetvā " + m[2]]
    known = frame(c)
    if known:
        return known
    parts = j.phrased(c)
    return " ".join([shad(x) for x in parts[:-1]] + parts[-1:]) if parts else None


def block(pali):
    pieces = SPLIT.split(pali)
    out = ""
    for n, piece in enumerate(pieces):
        if n % 2:  # separator
            if piece == "\n":
                out = out.rstrip(" ") + "\n"
            elif piece in ("…pe…", "…"):
                out = out.rstrip(" ") + "… "
            elif piece in ",.;?":
                if out and not out.endswith(("\n", " ")):
                    out = shad(out) + " "
            elif piece == "–":  # Tibetan closes the list with a shad, not a dash
                if out and not out.endswith(("\n", " ")):
                    out = shad(out) + " "
            else:
                out += piece
        elif piece.strip():
            bo = clause(piece.strip())
            if bo is None:
                return None
            out += bo
    out = "\n".join(line.strip() for line in out.split("\n"))
    # a block that ends mid-sentence in Pali still closes with a shad
    return "\n".join(shad(line) if line else line for line in out.split("\n"))


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    HEADS.update(j.HEADS)
    items = t.parse(t.SOURCE.read_text(encoding="utf-8-sig"))
    done = t.load_done(items)
    before = len(done)
    ids = [i[0] for i in items]
    start, end = ids.index("1-1-0"), len(ids)
    rejected, missing = [], []
    for n, (block_id, marks, pali) in enumerate(items):
        if block_id in done:
            continue
        if marks:
            bo = HEADS.get(block_id)
        else:
            bo = block(pali)
        why = bo and not marks and t.problem_with((block_id, marks, pali), bo)
        if bo and not why:
            done[block_id] = bo
        elif why:
            rejected.append((block_id, why))
        elif start <= n < end:
            missing.append((block_id, [c.strip() for c in SPLIT.split(pali)[::2]
                                       if c.strip() and clause(c.strip()) is None]))
    inside = sum(1 for i in ids[start:end] if i in done)
    print(f"{before} -> {len(done)} blocks; in range: {inside} of {end - start}; "
          f"{len(rejected)} rejected, {len(missing)} missing in chapter")
    for row in rejected[:20] + missing[:60]:
        print(" ", *row)
    if "--check" in sys.argv:
        return
    t.render(items, done, "gemini")
    text = t.OUTPUT.read_text(encoding="utf-8")
    text = re.sub(
        r'source_description: ".*"',
        'source_description: "AI draft translation from the Pali by Claude, not human-reviewed. '
        'Matika written directly; later blocks assembled clause by clause with '
        '0-INBOX/temp/pipeline/pi-1-tibetan/fill_manual.py."',
        text, count=1,
    )
    t.OUTPUT.write_text(text, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
