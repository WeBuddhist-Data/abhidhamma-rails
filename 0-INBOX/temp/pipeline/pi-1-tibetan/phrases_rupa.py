"""The form chapter's summary and matika (1-2-0 to 1-2-2): generated from its patterns."""

from phrases_lokuttara import table

X = {}
YES = "ཡོད"


def neg(positive, negative=None):
    return positive, negative or positive + "་མ་ཡིན་པ"


# predicates of matter: Pali stem -> (is, is not)
PRED = {
    "upādā": neg("རྒྱུར་བྱས་པ"),
    "upādiṇṇaṃ": ("ཉེ་བར་བླངས་པ", "ཉེ་བར་མ་བླངས་པ"),
    "upādiṇṇupādāniyaṃ": ("ཉེ་བར་བླངས་ཤིང་ཉེ་བར་ལེན་པར་འགྱུར་བ", "ཉེ་བར་མ་བླངས་ལ་ཉེ་བར་ལེན་པར་འགྱུར་བ"),
    "sanidassanaṃ": ("བསྟན་དུ་ཡོད་པ", "བསྟན་དུ་མེད་པ"),
    "sappaṭighaṃ": ("ཐོགས་པ་དང་བཅས་པ", "ཐོགས་པ་མེད་པ"),
}
for name, bo in table("""
indriyaṃ|དབང་པོ
mahābhūtaṃ|འབྱུང་བ་ཆེན་པོ
viññatti|རྣམ་པར་རིག་བྱེད
cittasamuṭṭhānaṃ|སེམས་ལས་ཀུན་ཏུ་བྱུང་བ
cittasahabhu|སེམས་དང་ལྷན་ཅིག་སྐྱེ་བ
cittānuparivatti|སེམས་ཀྱི་རྗེས་སུ་འཇུག་པ
cakkhāyatanaṃ|མིག་གི་སྐྱེ་མཆེད
sotāyatanaṃ|རྣ་བའི་སྐྱེ་མཆེད
ghānāyatanaṃ|སྣའི་སྐྱེ་མཆེད
jivhāyatanaṃ|ལྕེའི་སྐྱེ་མཆེད
kāyāyatanaṃ|ལུས་ཀྱི་སྐྱེ་མཆེད
rūpāyatanaṃ|གཟུགས་ཀྱི་སྐྱེ་མཆེད
saddāyatanaṃ|སྒྲའི་སྐྱེ་མཆེད
gandhāyatanaṃ|དྲིའི་སྐྱེ་མཆེད
rasāyatanaṃ|རོའི་སྐྱེ་མཆེད
phoṭṭhabbāyatanaṃ|རེག་བྱའི་སྐྱེ་མཆེད
cakkhudhātu|མིག་གི་ཁམས
sotadhātu|རྣ་བའི་ཁམས
ghānadhātu|སྣའི་ཁམས
jivhādhātu|ལྕེའི་ཁམས
kāyadhātu|ལུས་ཀྱི་ཁམས
rūpadhātu|གཟུགས་ཀྱི་ཁམས
saddadhātu|སྒྲའི་ཁམས
gandhadhātu|དྲིའི་ཁམས
rasadhātu|རོའི་ཁམས
phoṭṭhabbadhātu|རེག་བྱའི་ཁམས
cakkhundriyaṃ|མིག་གི་དབང་པོ
sotindriyaṃ|རྣ་བའི་དབང་པོ
ghānindriyaṃ|སྣའི་དབང་པོ
jivhindriyaṃ|ལྕེའི་དབང་པོ
kāyindriyaṃ|ལུས་ཀྱི་དབང་པོ
itthindriyaṃ|མོའི་དབང་པོ
purisindriyaṃ|ཕོའི་དབང་པོ
jīvitindriyaṃ|སྲོག་གི་དབང་པོ
kāyaviññatti|ལུས་ཀྱི་རྣམ་པར་རིག་བྱེད
vacīviññatti|ངག་གི་རྣམ་པར་རིག་བྱེད
ākāsadhātu|ནམ་མཁའི་ཁམས
āpodhātu|ཆུའི་ཁམས
kabaḷīkāro āhāro|ཁམ་གྱི་ཟས
""").items():
    PRED[name] = neg(bo)
for name, bo in table("""
lahutā|གཟུགས་ཀྱི་ཡང་བ
mudutā|གཟུགས་ཀྱི་མཉེན་པ
kammaññatā|གཟུགས་ཀྱི་ལས་སུ་རུང་བ
upacayo|གཟུགས་ཀྱི་བསགས་པ
santati|གཟུགས་ཀྱི་རྒྱུན
jaratā|གཟུགས་ཀྱི་རྒ་བ
aniccatā|གཟུགས་ཀྱི་མི་རྟག་པ
""").items():
    PRED[f"rūpassa {name}"] = neg(bo)

# what matter is, or is not, a base or an object of
for pali, bo in [("cakkhu", "མིག་གི"), ("sota", "རྣ་བའི"), ("ghāna", "སྣའི"), ("jivhā", "ལྕེའི"), ("kāya", "ལུས་ཀྱི")]:
    for what, w in [(f"{pali}samphassassa", f"{bo}་འདུས་ཏེ་རེག་པའི"),
                    (f"{pali}viññāṇassa", f"{bo}་རྣམ་པར་ཤེས་པའི")]:
        PRED[f"{what} vatthu"] = (w + "་རྟེན", w + "་རྟེན་མ་ཡིན་པ")
        PRED[f"{what} ārammaṇaṃ"] = (w + "་དམིགས་པ", w + "་དམིགས་པ་མ་ཡིན་པ")
        X[what] = w.removesuffix("འི").removesuffix("་གི")
        X[what + " vatthu"] = w + "་རྟེན"
        X[what + " ārammaṇaṃ"] = w + "་དམིགས་པ"

for pali, (yes, no) in PRED.items():
    for neg_pali in ({"anidassanaṃ"} if pali == "sanidassanaṃ" else {"appaṭighaṃ"} if pali == "sappaṭighaṃ"
                     else {"anupādiṇṇaṃ"} if pali == "upādiṇṇaṃ"
                     else {"anupādiṇṇupādāniyaṃ"} if pali == "upādiṇṇupādāniyaṃ" else set()):
        X[f"atthi rūpaṃ {neg_pali}"] = f"གཟུགས་{no}་{YES}"
        X[f"atthi {neg_pali}"] = f"{no}་ཡང་{YES}"
        X[f"yaṃ taṃ rūpaṃ {neg_pali}"] = f"གཟུགས་{no}་གང་ཡིན་པ"
        X[f"taṃ {neg_pali}"] = f"དེ་ནི་{no}འོ" if no.endswith("བ") else f"དེ་ནི་{no}་ཡིན"
    X[f"atthi rūpaṃ {pali}"] = f"གཟུགས་{yes}་{YES}"
    X[f"taṃ atthi {pali}"] = f"དེ་ལ་{yes}་ཡང་{YES}"
    X[f"atthi {pali}"] = f"{yes}་ཡང་{YES}"
    X[f"yaṃ taṃ rūpaṃ {pali}"] = f"གཟུགས་{yes}་གང་ཡིན་པ"
    X[f"taṃ {pali}"] = f"དེ་ནི་{yes}་ཡིན"
    X.setdefault(pali, yes)
    # negations: "na X", "rūpaṃ na X", and the "rūpassa na X" / "...ssa na vatthu" word orders
    forms = [f"na {pali}"]
    if pali.startswith("rūpassa "):
        forms.append("rūpassa na " + pali.split(" ", 1)[1])
    if pali.endswith(" vatthu"):
        forms.append(pali.replace(" vatthu", " na vatthu"))
    if pali.endswith(" ārammaṇaṃ"):
        forms.append(pali.replace(" ārammaṇaṃ", " nārammaṇaṃ"))
    for form in forms:
        X[f"atthi rūpaṃ {form}"] = f"གཟུགས་{no}་{YES}"
        X[f"atthi {form}"] = f"{no}་ཡང་{YES}"
        X[f"yaṃ taṃ rūpaṃ {form}"] = f"གཟུགས་{no}་གང་ཡིན་པ"
        X[f"taṃ {form}"] = f"དེ་ནི་{no}་ཡིན"
        X[form] = no
# "rūpaṃ rūpassa na X" inside "atthi rūpaṃ ..."
for pali, (yes, no) in list(PRED.items()):
    if pali.startswith("rūpassa "):
        X[f"atthi rūpaṃ {pali}"] = f"{yes}འི་གཟུགས་{YES}" if False else f"{yes}་{YES}"

FEEL = {"vedanāya": "ཚོར་བ", "saññāya": "འདུ་ཤེས", "cetanāya": "སེམས་པ"}
for pali, bo in [("cakkhu", "མིག་གི"), ("kāya", "ལུས་ཀྱི")]:
    full = f"{bo}་འདུས་ཏེ་རེག་པ་ལས་སྐྱེས་པའི་ཚོར་བའི"
    X[f"atthi rūpaṃ {pali}samphassajāya vedanāya"] = f"གཟུགས་{full}་{YES}"
    X[f"taṃ {pali}samphassajāya vedanāya"] = f"དེ་ནི་{full}"
X["saññāya"] = "འདུ་ཤེས་ཀྱི"
X["cetanāya"] = "སེམས་པའི"

# the opening list and the single-fold description
X.update(table("""
kusalākusalānaṃ dhammānaṃ vipākā kāmāvacarā rūpāvacarā arūpāvacarā|དགེ་བ་དང་མི་དགེ་བའི་ཆོས་རྣམས་ཀྱི་རྣམ་པར་སྨིན་པ་འདོད་པ་ན་སྤྱོད་པ། གཟུགས་ན་སྤྱོད་པ། གཟུགས་མེད་པ་ན་སྤྱོད་པ
apariyāpannā vedanākkhandho saññākkhandho saṅkhārakkhandho viññāṇakkhandho|ཁོངས་སུ་མ་གཏོགས་པའི་ཚོར་བའི་ཕུང་པོ། འདུ་ཤེས་ཀྱི་ཕུང་པོ། འདུ་བྱེད་ཀྱི་ཕུང་པོ། རྣམ་པར་ཤེས་པའི་ཕུང་པོ
ye ca dhammā kiriyā neva kusalā nākusalā na ca kammavipākā|ཆོས་བྱ་བ་དགེ་བ་ཡང་མ་ཡིན་མི་དགེ་བ་ཡང་མ་ཡིན་ལས་ཀྱི་རྣམ་པར་སྨིན་པ་ཡང་མ་ཡིན་པ་གང་དག
sabbañca rūpaṃ|གཟུགས་ཐམས་ཅད་དང
asaṅkhatā ca dhātu|འདུས་མ་བྱས་ཀྱི་ཁམས
tattha katamaṃ sabbaṃ rūpaṃ|དེ་ལ་གཟུགས་ཐམས་ཅད་གང་ཞེ་ན
cattāro ca mahābhūtā|འབྱུང་བ་ཆེན་པོ་བཞི་དང
catunnañca mahābhūtānaṃ upādāya rūpaṃ|འབྱུང་བ་ཆེན་པོ་བཞི་རྒྱུར་བྱས་པའི་གཟུགས
idaṃ vuccati sabbaṃ rūpaṃ|འདི་ནི་གཟུགས་ཐམས་ཅད་ཅེས་བྱའོ
sabbaṃ rūpaṃ na hetu|གཟུགས་ཐམས་ཅད་རྒྱུ་མ་ཡིན་པ
ahetukaṃ|རྒྱུ་མེད་པ
hetuvippayuttaṃ|རྒྱུ་དང་མི་ལྡན་པ
sappaccayaṃ|རྐྱེན་དང་བཅས་པ
saṅkhataṃ|འདུས་བྱས
rūpaṃ|གཟུགས
lokiyaṃ|འཇིག་རྟེན་པ
sāsavaṃ|ཟག་པ་དང་བཅས་པ
saṃyojaniyaṃ|ཀུན་ཏུ་སྦྱོར་བར་འགྱུར་བ
ganthaniyaṃ|མདུད་པར་འགྱུར་བ
oghaniyaṃ|ཆུ་བོར་འགྱུར་བ
yoganiyaṃ|སྦྱོར་བར་འགྱུར་བ
nīvaraṇiyaṃ|སྒྲིབ་པར་འགྱུར་བ
parāmaṭṭhaṃ|ཡོངས་སུ་བཟུང་བ
upādāniyaṃ|ཉེ་བར་ལེན་པར་འགྱུར་བ
saṃkilesikaṃ|ཀུན་ནས་མནར་བར་འགྱུར་བ
abyākataṃ|ལུང་དུ་མ་བསྟན་པ
anārammaṇaṃ|དམིགས་པ་མེད་པ
acetasikaṃ|སེམས་ལས་བྱུང་བ་མ་ཡིན་པ
cittavippayuttaṃ|སེམས་དང་མི་ལྡན་པ
nevavipākanavipākadhammadhammaṃ|རྣམ་པར་སྨིན་པ་ཡང་མ་ཡིན་རྣམ་པར་སྨིན་པའི་ཆོས་ཅན་ཡང་མ་ཡིན་པ
asaṃkiliṭṭhasaṃkilesikaṃ|ཀུན་ནས་མནར་མ་མ་ཡིན་ལ་ཀུན་ནས་མནར་བར་འགྱུར་བ
na savitakkasavicāraṃ|རྟོག་པ་དང་དཔྱོད་པ་དང་བཅས་པ་མ་ཡིན་པ
na avitakkavicāramattaṃ|རྟོག་པ་མེད་ལ་དཔྱོད་པ་ཙམ་མ་ཡིན་པ
avitakkaavicāraṃ|རྟོག་པ་མེད་ཅིང་དཔྱོད་པ་མེད་པ
na pītisahagataṃ|དགའ་བ་དང་ལྷན་ཅིག་འབྱུང་བ་མ་ཡིན་པ
na sukhasahagataṃ|བདེ་བ་དང་ལྷན་ཅིག་འབྱུང་བ་མ་ཡིན་པ
na upekkhāsahagataṃ|བཏང་སྙོམས་དང་ལྷན་ཅིག་འབྱུང་བ་མ་ཡིན་པ
neva dassanena na bhāvanāya pahātabbaṃ|མཐོང་བས་ཀྱང་མ་ཡིན་བསྒོམ་པས་ཀྱང་སྤང་བར་མི་བྱ་བ
neva dassanena na bhāvanāya pahātabbahetukaṃ|མཐོང་བས་ཀྱང་མ་ཡིན་བསྒོམ་པས་ཀྱང་སྤང་བར་མི་བྱ་བའི་རྒྱུ་ཅན
neva ācayagāmi na apacayagāmi|འཕེལ་བར་ཡང་མི་འགྲོ་འགྲིབ་པར་ཡང་མི་འགྲོ་བ
nevasekkhanāsekkhaṃ|སློབ་པ་ཡང་མ་ཡིན་མི་སློབ་པ་ཡང་མ་ཡིན་པ
kāmāvacaraṃ|འདོད་པ་ན་སྤྱོད་པ
na rūpāvacaraṃ|གཟུགས་ན་སྤྱོད་པ་མ་ཡིན་པ
na arūpāvacaraṃ|གཟུགས་མེད་པ་ན་སྤྱོད་པ་མ་ཡིན་པ
pariyāpannaṃ|ཁོངས་སུ་གཏོགས་པ
no apariyāpannaṃ|ཁོངས་སུ་མ་གཏོགས་པ་མ་ཡིན་པ
aniyataṃ|མ་ངེས་པ
aniyyānikaṃ|ངེས་པར་འབྱུང་བར་མི་བྱེད་པ
uppannaṃ|སྐྱེས་པ
chahi viññāṇehi viññeyyaṃ|རྣམ་པར་ཤེས་པ་དྲུག་གིས་ཤེས་པར་བྱ་བ
aniccaṃ|མི་རྟག་པ
jarābhibhūtaṃ|རྒ་བས་ཟིལ་གྱིས་མནན་པ
mātikā|མངོན་པ
yañca rūpaṃ upādā|རྒྱུར་བྱས་པའི་གཟུགས་གང་ཡིན་པ
yañca rūpaṃ na indriyaṃ|དབང་པོ་མ་ཡིན་པའི་གཟུགས་གང་ཡིན་པ
yañca rūpaṃ anidassanaappaṭighaṃ dhammāyatanapariyāpannaṃ|བསྟན་དུ་མེད་ཅིང་ཐོགས་པ་མེད་པ་ཆོས་ཀྱི་སྐྱེ་མཆེད་དུ་གཏོགས་པའི་གཟུགས་གང་ཡིན་པ
na indriyaṃ rūpaṃ atthi sappaṭighaṃ|དབང་པོ་མ་ཡིན་པའི་གཟུགས་ཐོགས་པ་དང་བཅས་པ་ཡང་ཡོད
taṃ atthi sappaṭighaṃ atthi appaṭighaṃ|དེ་ལ་ཐོགས་པ་དང་བཅས་པ་ཡང་ཡོད་ཐོགས་པ་མེད་པ་ཡང་ཡོད
diṭṭhaṃ sutaṃ mutaṃ viññātaṃ rūpaṃ|མཐོང་བ་དང་ཐོས་པ་དང་བྱེ་བྲག་ཕྱེད་པ་དང་རྣམ་པར་ཤེས་པའི་གཟུགས
jivhindriyaṃ kāyindriyaṃ|ལྕེའི་དབང་པོ། ལུས་ཀྱི་དབང་པོ
pathavīdhātu|སའི་ཁམས
tejodhātu|མེའི་ཁམས
vāyodhātu|རླུང་གི་ཁམས
atthi sukhasamphassaṃ|བདེ་བའི་རེག་བྱ་ཡང་ཡོད
atthi dukkhasamphassaṃ|སྡུག་བསྔལ་གྱི་རེག་བྱ་ཡང་ཡོད
cakkhuviññeyyaṃ rūpaṃ|མིག་གི་རྣམ་ཤེས་ཀྱིས་ཤེས་བྱའི་གཟུགས
sotaviññeyyaṃ rūpaṃ|རྣ་བའི་རྣམ་ཤེས་ཀྱིས་ཤེས་བྱའི་གཟུགས
ghānaviññeyyaṃ rūpaṃ|སྣའི་རྣམ་ཤེས་ཀྱིས་ཤེས་བྱའི་གཟུགས
jivhāviññeyyaṃ rūpaṃ|ལྕེའི་རྣམ་ཤེས་ཀྱིས་ཤེས་བྱའི་གཟུགས
kāyaviññeyyaṃ rūpaṃ|ལུས་ཀྱི་རྣམ་ཤེས་ཀྱིས་ཤེས་བྱའི་གཟུགས
manoviññeyyaṃ rūpaṃ|ཡིད་ཀྱི་རྣམ་ཤེས་ཀྱིས་ཤེས་བྱའི་གཟུགས
manodhātuviññeyyaṃ rūpaṃ|ཡིད་ཀྱི་ཁམས་ཀྱིས་ཤེས་བྱའི་གཟུགས
manoviññāṇadhātuviññeyyaṃ rūpaṃ|ཡིད་ཀྱི་རྣམ་ཤེས་ཁམས་ཀྱིས་ཤེས་བྱའི་གཟུགས
ekakaṃ|གཅིག་ཚན་ནོ
dukaṃ|གཉིས་ཚན་ནོ
tikaṃ|གསུམ་ཚན་ནོ
catukkaṃ|བཞི་ཚན་ནོ
pañcakaṃ|ལྔ་ཚན་ནོ
chakkaṃ|དྲུག་ཚན་ནོ
sattakaṃ|བདུན་ཚན་ནོ
aṭṭhakaṃ|བརྒྱད་ཚན་ནོ
navakaṃ|དགུ་ཚན་ནོ
dasakaṃ|བཅུ་ཚན་ནོ
ekādasakaṃ|བཅུ་གཅིག་ཚན་ནོ
"""))

HEADS = {"1-2-0": "གཟུགས་ཀྱི་ལེའུ།", "1-2-1-0": "མདོར་བསྟན།", "1-2-2-0": "མངོན་པ།"}
numbers = ["གཅིག", "གཉིས", "གསུམ", "བཞི", "ལྔ", "དྲུག", "བདུན", "བརྒྱད", "དགུ", "བཅུ", "བཅུ་གཅིག"]
for n, pali in enumerate(["eka", "du", "ti", "catub", "pañca", "cha", "satta", "aṭṭha", "nava", "dasa", "ekādasa"]):
    number = numbers[n]
    key = {"catub": "catubbidhena"}.get(pali, pali + "vidhena")
    X[f"evaṃ {key} rūpasaṅgaho"] = f"དེ་ལྟར་རྣམ་པ་{number}་གི་སྒོ་ནས་གཟུགས་བསྡུས་པའོ"
    X[f"{key} rūpasaṅgaho"] = f"རྣམ་པ་{number}་གི་སྒོ་ནས་གཟུགས་བསྡུས་པ"
    HEADS[f"1-2-2-{n + 1}-0"] = f"{number}་ཚན།"

# the internal / external divisions and the remaining word orders
for pali, bo in [("ajjhattikaṃ", "ནང་གི"), ("bāhiraṃ", "ཕྱི་རོལ་གྱི")]:
    X[f"atthi rūpaṃ {pali}"] = f"{bo}་གཟུགས་ཡོད"
    X[f"yaṃ taṃ rūpaṃ {pali}"] = f"{bo}་གཟུགས་གང་ཡིན་པ"
for pali, bo in [("oḷārikaṃ", "རགས་པ"), ("sukhumaṃ", "ཕྲ་བ"), ("dūre", "རིང་བ"), ("santike", "ཉེ་བ")]:
    X[f"atthi rūpaṃ {pali}"] = f"གཟུགས་{bo}་ཡོད"
    X[f"atthi {pali}"] = f"{bo}་ཡང་ཡོད"
    X[f"taṃ atthi {pali}"] = f"དེ་ལ་{bo}་ཡང་ཡོད"
    X[f"taṃ {pali}"] = f"དེ་ནི་{bo}་ཡིན"
X["atthi rūpaṃ no upādā"] = "གཟུགས་རྒྱུར་བྱས་པ་མ་ཡིན་པ་ཡོད"
X["atthi no upādā"] = "རྒྱུར་བྱས་པ་མ་ཡིན་པ་ཡང་ཡོད"
X["yaṃ taṃ rūpaṃ no upādā"] = "གཟུགས་རྒྱུར་བྱས་པ་མ་ཡིན་པ་གང་ཡིན་པ"
X["taṃ atthi upādā"] = "དེ་ལ་རྒྱུར་བྱས་པ་ཡང་ཡོད"
X["atthi rūpaṃ sotasamphassassa"] = "གཟུགས་རྣ་བའི་འདུས་ཏེ་རེག་པའི"
X["taṃ sotasamphassassa"] = "དེ་ནི་རྣ་བའི་འདུས་ཏེ་རེག་པའི"
X["chabbidhena rūpasaṅgaho"] = "རྣམ་པ་དྲུག་གི་སྒོ་ནས་གཟུགས་བསྡུས་པ"
X["evaṃ chabbidhena rūpasaṅgaho"] = "དེ་ལྟར་རྣམ་པ་དྲུག་གི་སྒོ་ནས་གཟུགས་བསྡུས་པའོ"
