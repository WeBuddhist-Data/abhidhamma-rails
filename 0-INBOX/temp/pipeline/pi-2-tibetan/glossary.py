"""Shared vocabulary: matika predicates in any gender and number."""
import pathlib
import re

HERE = pathlib.Path(__file__).resolve().parent
P = {}


def stem(word):
    w = word.replace("ṇṇ", "nn")
    for end in ("ino", "uno", "aṃ", "iṃ", "uṃ"):
        if w.endswith(end):
            return w[: -len(end)]
    if len(w) > 2 and w[-1] in "oāūīiuea":
        return w[:-1]
    return w


def key(phrase):
    words = phrase.lower().replace("ñceva", " ceva").replace("ñcā", " ca").replace("ñca", " ca").replace("cā", "ca").split()
    # particles keep their form
    return " ".join(w if w in ("na", "no", "ca", "ceva", "neva", "kenaci", "dassanena", "bhāvanāya", "vedanāya") else stem(w) for w in words)


def add(rows):
    for row in rows.strip().split("\n"):
        pali, bo = row.split("|", 1)
        for p in pali.split(";"):
            P[key(p.strip())] = bo.strip()


add((HERE / "matika.txt").read_text(encoding="utf-8"))
add("""
vipāko|རྣམ་པར་སྨིན་པ
vipākadhammadhammo|རྣམ་པར་སྨིན་པའི་ཆོས་ཅན
nevavipākanavipākadhammadhammo|རྣམ་པར་སྨིན་པ་ཡང་མ་ཡིན་རྣམ་པར་སྨིན་པའི་ཆོས་ཅན་ཡང་མ་ཡིན་པ
upādinnupādāniyo|ཉེ་བར་བླངས་ཤིང་ཉེ་བར་ལེན་པར་འགྱུར་བ
anupādinnupādāniyo|ཉེ་བར་མ་བླངས་ལ་ཉེ་བར་ལེན་པར་འགྱུར་བ
anupādinnaanupādāniyo|ཉེ་བར་མ་བླངས་ཤིང་ཉེ་བར་ལེན་པར་མི་འགྱུར་བ
neva dassanena na bhāvanāya pahātabbo|མཐོང་བས་ཀྱང་མ་ཡིན་བསྒོམ་པས་ཀྱང་སྤང་བར་མི་བྱ་བ
neva dassanena na bhāvanāya pahātabbahetuko|མཐོང་བས་ཀྱང་མ་ཡིན་བསྒོམ་པས་ཀྱང་སྤང་བར་མི་བྱ་བའི་རྒྱུ་ཅན
appamāṇo|ཚད་མེད་པ
uppādī|སྐྱེ་བར་འགྱུར་བ
maggādhipati|ལམ་གྱི་བདག་པོ་ཅན
na hetu sahetuko;na hetusahetuko|རྒྱུ་མ་ཡིན་ལ་རྒྱུ་དང་བཅས་པ
na hetu ahetuko;na hetuahetuko|རྒྱུ་མ་ཡིན་ལ་རྒྱུ་མེད་པ
na hetu;na hetuṃ|རྒྱུ་མ་ཡིན་པ
hetu ceva sahetuko ca|རྒྱུ་ཡང་ཡིན་ལ་རྒྱུ་དང་བཅས་པ་ཡང་ཡིན་པ
sahetuko ceva na ca hetu|རྒྱུ་དང་བཅས་པ་ཡང་ཡིན་ལ་རྒྱུ་མ་ཡིན་པ་ཡང་ཡིན་པ
hetu ceva hetusampayutto ca|རྒྱུ་ཡང་ཡིན་ལ་རྒྱུ་དང་མཚུངས་པར་ལྡན་པ་ཡང་ཡིན་པ
hetusampayutto ceva na ca hetu|རྒྱུ་དང་མཚུངས་པར་ལྡན་པ་ཡང་ཡིན་ལ་རྒྱུ་མ་ཡིན་པ་ཡང་ཡིན་པ
āsavippayuttaanāsavo;āsavavippayuttaanāsavo|ཟག་པ་དང་མི་ལྡན་ལ་ཟག་པ་མེད་པ
āsavavippayuttasāsavo|ཟག་པ་དང་མི་ལྡན་ལ་ཟག་པ་དང་བཅས་པ
saṃyojanavippayuttasaṃyojaniyo|ཀུན་ཏུ་སྦྱོར་བ་དང་མི་ལྡན་ལ་ཀུན་ཏུ་སྦྱོར་བར་འགྱུར་བ
saṃyojanavippayuttaasaṃyojaniyo|ཀུན་ཏུ་སྦྱོར་བ་དང་མི་ལྡན་ལ་ཀུན་ཏུ་སྦྱོར་བར་མི་འགྱུར་བ
ganthavippayuttaganthaniyo|མདུད་པ་དང་མི་ལྡན་ལ་མདུད་པར་འགྱུར་བ
ganthavippayuttaaganthaniyo|མདུད་པ་དང་མི་ལྡན་ལ་མདུད་པར་མི་འགྱུར་བ
oghavippayuttaoghaniyo|ཆུ་བོ་དང་མི་ལྡན་ལ་ཆུ་བོར་འགྱུར་བ
oghavippayuttaanoghaniyo|ཆུ་བོ་དང་མི་ལྡན་ལ་ཆུ་བོར་མི་འགྱུར་བ
yogavippayuttayoganiyo|སྦྱོར་བ་དང་མི་ལྡན་ལ་སྦྱོར་བར་འགྱུར་བ
yogavippayuttaayoganiyo|སྦྱོར་བ་དང་མི་ལྡན་ལ་སྦྱོར་བར་མི་འགྱུར་བ
nīvaraṇavippayuttanīvaraṇiyo|སྒྲིབ་པ་དང་མི་ལྡན་ལ་སྒྲིབ་པར་འགྱུར་བ
nīvaraṇavippayuttaanīvaraṇiyo|སྒྲིབ་པ་དང་མི་ལྡན་ལ་སྒྲིབ་པར་མི་འགྱུར་བ
parāmāsavippayuttaparāmaṭṭho|ཡོངས་སུ་འཛིན་པ་དང་མི་ལྡན་ལ་ཡོངས་སུ་བཟུང་བ
parāmāsavippayuttaaparāmaṭṭho|ཡོངས་སུ་འཛིན་པ་དང་མི་ལྡན་ལ་ཡོངས་སུ་མ་བཟུང་བ
upādānavippayuttaupādāniyo|ཉེ་བར་ལེན་པ་དང་མི་ལྡན་ལ་ཉེ་བར་ལེན་པར་འགྱུར་བ
upādānavippayuttaanupādāniyo|ཉེ་བར་ལེན་པ་དང་མི་ལྡན་ལ་ཉེ་བར་ལེན་པར་མི་འགྱུར་བ
kilesavippayuttasaṃkilesiko|ཉོན་མོངས་པ་དང་མི་ལྡན་ལ་ཀུན་ནས་མནར་བར་འགྱུར་བ
kilesavippayuttaasaṃkilesiko|ཉོན་མོངས་པ་དང་མི་ལྡན་ལ་ཀུན་ནས་མནར་བར་མི་འགྱུར་བ
niyato|ངེས་པ
niyyāniko|ངེས་པར་འབྱུང་བར་བྱེད་པ
sappaccayaṃ|རྐྱེན་དང་བཅས་པ
parāmaṭṭhaṃ|ཡོངས་སུ་བཟུང་བ
lokiyaṃ|འཇིག་རྟེན་པ
nevavipākanavipākadhammadhammaṃ|རྣམ་པར་སྨིན་པ་ཡང་མ་ཡིན་རྣམ་པར་སྨིན་པའི་ཆོས་ཅན་ཡང་མ་ཡིན་པ
asaṃkiliṭṭhasaṃkilesikaṃ|ཀུན་ནས་མནར་མ་མ་ཡིན་ལ་ཀུན་ནས་མནར་བར་འགྱུར་བ
na savitakkasavicāraṃ|རྟོག་པ་དང་བཅས་ཤིང་དཔྱོད་པ་དང་བཅས་པ་མ་ཡིན་པ
na avitakkavicāramattaṃ|རྟོག་པ་མེད་ལ་དཔྱོད་པ་ཙམ་དུ་ཟད་པ་མ་ཡིན་པ
avitakkaavicāraṃ|རྟོག་པ་མེད་ཅིང་དཔྱོད་པ་མེད་པ
neva dassanena na bhāvanāya pahātabbaṃ|མཐོང་བས་ཀྱང་མ་ཡིན་བསྒོམ་པས་ཀྱང་སྤང་བར་མི་བྱ་བ
nevācayagāmināpacayagāmī|འཕེལ་བར་ཡང་མི་འགྲོ་འགྲིབ་པར་ཡང་མི་འགྲོ་བ
nevasekkhanāsekkhaṃ|སློབ་པ་ཡང་མ་ཡིན་མི་སློབ་པ་ཡང་མ་ཡིན་པ
parittaṃ|ཆུང་ངུ
no apariyāpannaṃ|ཁོངས་སུ་མ་གཏོགས་པ་མ་ཡིན་པ
aniyyānikaṃ|ངེས་པར་འབྱུང་བར་མི་བྱེད་པ
anārammaṇaṃ|དམིགས་པ་མེད་པ
acetasikaṃ|སེམས་ལས་བྱུང་བ་མ་ཡིན་པ
upādāniyaṃ|ཉེ་བར་ལེན་པར་འགྱུར་བ
pariyāpannaṃ|ཁོངས་སུ་གཏོགས་པ
chahi viññāṇehi viññeyyaṃ|རྣམ་པར་ཤེས་པ་དྲུག་གིས་རྣམ་པར་ཤེས་པར་བྱ་བ
aniccaṃ|མི་རྟག་པ
jarābhibhūtaṃ|རྒ་བས་ཟིལ་གྱིས་མནན་པ
upādinnaṃ|ཉེ་བར་བླངས་པ
anupādinnaṃ|ཉེ་བར་མ་བླངས་པ
indriyaṃ|དབང་པོ
na indriyaṃ|དབང་པོ་མ་ཡིན་པ
mahābhūtaṃ|འབྱུང་བ་ཆེན་པོ
na mahābhūtaṃ|འབྱུང་བ་ཆེན་པོ་མ་ཡིན་པ
viññatti|རྣམ་པར་རིག་བྱེད
na viññatti|རྣམ་པར་རིག་བྱེད་མ་ཡིན་པ
cittasamuṭṭhānaṃ|སེམས་ལས་ཀུན་ཏུ་བྱུང་བ
na cittasamuṭṭhānaṃ|སེམས་ལས་ཀུན་ཏུ་བྱུང་བ་མ་ཡིན་པ
cittasahabhu|སེམས་དང་ལྷན་ཅིག་སྐྱེ་བ
na cittasahabhu|སེམས་དང་ལྷན་ཅིག་སྐྱེ་བ་མ་ཡིན་པ
cittānuparivatti|སེམས་ཀྱི་རྗེས་སུ་འཇུག་པ
na cittānuparivatti|སེམས་ཀྱི་རྗེས་སུ་འཇུག་པ་མ་ཡིན་པ
ajjhattikaṃ|ནང
bāhiraṃ|ཕྱི
oḷārikaṃ|རགས་པ
sukhumaṃ|ཕྲ་བ
dūre|རིང་བ
santike|ཉེ་བ
kabaḷīkāro āhāro|ཁམ་གྱི་ཟས
na kabaḷīkāro āhāro|ཁམ་གྱི་ཟས་མ་ཡིན་པ
hīno|དམན་པ
paṇīto|གྱ་ནོམ་པ
diṭṭhaṃ|མཐོང་བ
sutaṃ|ཐོས་པ
mutaṃ|བྱེ་བྲག་ཕྱེད་པ
viññātaṃ rūpaṃ|རྣམ་པར་ཤེས་པའི་གཟུགས
pathavīdhātu|སའི་ཁམས
āpodhātu|ཆུའི་ཁམས
tejodhātu|མེའི་ཁམས
vāyodhātu|རླུང་གི་ཁམས
yañca rūpaṃ upādā|རྒྱུར་བྱས་པའི་གཟུགས་གང་ཡིན་པ
cakkhuviññeyyaṃ rūpaṃ|མིག་གི་རྣམ་པར་ཤེས་པས་རྣམ་པར་ཤེས་པར་བྱ་བའི་གཟུགས
sotaviññeyyaṃ rūpaṃ|རྣ་བའི་རྣམ་པར་ཤེས་པས་རྣམ་པར་ཤེས་པར་བྱ་བའི་གཟུགས
ghānaviññeyyaṃ rūpaṃ|སྣའི་རྣམ་པར་ཤེས་པས་རྣམ་པར་ཤེས་པར་བྱ་བའི་གཟུགས
jivhāviññeyyaṃ rūpaṃ|ལྕེའི་རྣམ་པར་ཤེས་པས་རྣམ་པར་ཤེས་པར་བྱ་བའི་གཟུགས
kāyaviññeyyaṃ rūpaṃ|ལུས་ཀྱི་རྣམ་པར་ཤེས་པས་རྣམ་པར་ཤེས་པར་བྱ་བའི་གཟུགས
manoviññeyyaṃ rūpaṃ|ཡིད་ཀྱི་རྣམ་པར་ཤེས་པས་རྣམ་པར་ཤེས་པར་བྱ་བའི་གཟུགས
manodhātuviññeyyaṃ rūpaṃ|ཡིད་ཀྱི་ཁམས་ཀྱིས་རྣམ་པར་ཤེས་པར་བྱ་བའི་གཟུགས
manoviññāṇadhātuviññeyyaṃ rūpaṃ|ཡིད་ཀྱི་རྣམ་པར་ཤེས་པའི་ཁམས་ཀྱིས་རྣམ་པར་ཤེས་པར་བྱ་བའི་གཟུགས
sukhasamphassaṃ|རེག་ན་བདེ་བ
dukkhasamphassaṃ|རེག་ན་སྡུག་བསྔལ་བ
cakkhundriyaṃ|མིག་གི་དབང་པོ
sotindriyaṃ|རྣ་བའི་དབང་པོ
ghānindriyaṃ|སྣའི་དབང་པོ
jivhindriyaṃ|ལྕེའི་དབང་པོ
kāyindriyaṃ|ལུས་ཀྱི་དབང་པོ
itthindriyaṃ|མོའི་དབང་པོ
purisindriyaṃ|ཕོའི་དབང་པོ
jīvitindriyaṃ|སྲོག་གི་དབང་པོ
yañca rūpaṃ na indriyaṃ|དབང་པོ་མ་ཡིན་པའི་གཟུགས་གང་ཡིན་པ
na indriyaṃ rūpaṃ|དབང་པོ་མ་ཡིན་པའི་གཟུགས
sotāyatanaṃ|རྣ་བའི་སྐྱེ་མཆེད
ghānāyatanaṃ|སྣའི་སྐྱེ་མཆེད
jivhāyatanaṃ|ལྕེའི་སྐྱེ་མཆེད
kāyāyatanaṃ|ལུས་ཀྱི་སྐྱེ་མཆེད
cakkhāyatanaṃ|མིག་གི་སྐྱེ་མཆེད
rūpāyatanaṃ|གཟུགས་ཀྱི་སྐྱེ་མཆེད
saddāyatanaṃ|སྒྲའི་སྐྱེ་མཆེད
gandhāyatanaṃ|དྲིའི་སྐྱེ་མཆེད
rasāyatanaṃ|རོའི་སྐྱེ་མཆེད
phoṭṭhabbāyatanaṃ|རེག་བྱའི་སྐྱེ་མཆེད
yañca rūpaṃ anidassanaappaṭighaṃ dhammāyatanapariyāpannaṃ|ཆོས་ཀྱི་སྐྱེ་མཆེད་དུ་གཏོགས་པའི་བསྟན་དུ་མེད་ཅིང་ཐོགས་པ་མེད་པའི་གཟུགས་གང་ཡིན་པ
phassasampayutto|རེག་པ་དང་མཚུངས་པར་ལྡན་པ
cittasampayutto|སེམས་དང་མཚུངས་པར་ལྡན་པ
sahetuko|རྒྱུ་དང་བཅས་པ
ahetuko|རྒྱུ་མེད་པ
sukhindriyaṃ|བདེ་བའི་དབང་པོ
dukkhindriyaṃ|སྡུག་བསྔལ་གྱི་དབང་པོ
somanassindriyaṃ|ཡིད་བདེ་བའི་དབང་པོ
domanassindriyaṃ|ཡིད་མི་བདེ་བའི་དབང་པོ
upekkhindriyaṃ|བཏང་སྙོམས་ཀྱི་དབང་པོ
sukhindriyasampayutto|བདེ་བའི་དབང་པོ་དང་མཚུངས་པར་ལྡན་པ
dukkhindriyasampayutto|སྡུག་བསྔལ་གྱི་དབང་པོ་དང་མཚུངས་པར་ལྡན་པ
somanassindriyasampayutto|ཡིད་བདེ་བའི་དབང་པོ་དང་མཚུངས་པར་ལྡན་པ
domanassindriyasampayutto|ཡིད་མི་བདེ་བའི་དབང་པོ་དང་མཚུངས་པར་ལྡན་པ
upekkhindriyasampayutto|བཏང་སྙོམས་ཀྱི་དབང་པོ་དང་མཚུངས་པར་ལྡན་པ
sukhā;sukho|བདེ་བ
dukkhā;dukkho|སྡུག་བསྔལ་བ
sukhasahagato|བདེ་བ་དང་ལྷན་ཅིག་འབྱུང་བ
dukkhasahagato|སྡུག་བསྔལ་དང་ལྷན་ཅིག་འབྱུང་བ
upekkhāsahagato|བཏང་སྙོམས་དང་ལྷན་ཅིག་འབྱུང་བ
pītisahagato|དགའ་བ་དང་ལྷན་ཅིག་འབྱུང་བ
na sukhasahagato|བདེ་བ་དང་ལྷན་ཅིག་མི་འབྱུང་བ
na upekkhāsahagato|བཏང་སྙོམས་དང་ལྷན་ཅིག་མི་འབྱུང་བ
na pītisahagato|དགའ་བ་དང་ལྷན་ཅིག་མི་འབྱུང་བ
manodhātu|ཡིད་ཀྱི་ཁམས
manoviññāṇadhātu|ཡིད་ཀྱི་རྣམ་པར་ཤེས་པའི་ཁམས
""")


def adj(phrase):
    """Tibetan for a predicate in any gender/number, or None."""
    k = " ".join("ca" if w == "cā" else w for w in phrase.strip().split())
    bo = P.get(key(k))
    if bo and bo.endswith("་ཡང"):
        bo += "་ཡིན་པ"
    return bo


# '-ñceva' forms of the neuter heads
for head, bo, can, can_bo in [("saṃyojana", "ཀུན་ཏུ་སྦྱོར་བ", "saṃyojaniyo", "ཀུན་ཏུ་སྦྱོར་བར་འགྱུར་བ"),
                              ("nīvaraṇa", "སྒྲིབ་པ", "nīvaraṇiyo", "སྒྲིབ་པར་འགྱུར་བ"),
                              ("upādāna", "ཉེ་བར་ལེན་པ", "upādāniyo", "ཉེ་བར་ལེན་པར་འགྱུར་བ")]:
    add(f"{head}ñceva {can} ca|{bo}་ཡང་ཡིན་ལ་{can_bo}་ཡང་ཡིན་པ\n"
        f"{head}ñceva {head}sampayutto ca|{bo}་ཡང་ཡིན་ལ་{bo}་དང་མཚུངས་པར་ལྡན་པ་ཡང་ཡིན་པ")


add("""
upādāniya ceva upādānasampayutto ca|ཉེ་བར་ལེན་པར་འགྱུར་བ་ཡང་ཡིན་ལ་ཉེ་བར་ལེན་པ་དང་མཚུངས་པར་ལྡན་པ་ཡང་ཡིན་པ
saṃyojana ceva saṃyojaniya|ཀུན་ཏུ་སྦྱོར་བ་ཡང་ཡིན་ལ་ཀུན་ཏུ་སྦྱོར་བར་འགྱུར་བ་ཡང་ཡིན་པ
kilesasampayuttā ceva no ca na kilesā|ཉོན་མོངས་པ་དང་མཚུངས་པར་ལྡན་པ་ཡང་ཡིན་ལ་ཉོན་མོངས་པ་མ་ཡིན་པ་ཡང་ཡིན་པ
upādānasampayuttaupādāniyā|ཉེ་བར་ལེན་པ་དང་མཚུངས་པར་ལྡན་ལ་ཉེ་བར་ལེན་པར་འགྱུར་བ
na hetūahetukā;na hetusahetukaṃ|རྒྱུ་མ་ཡིན་ལ་རྒྱུ་མེད་པ
sanidassanasappaṭighaṃ|བསྟན་དུ་ཡོད་ཅིང་ཐོགས་པ་དང་བཅས་པ
arūpaṃ|གཟུགས་ཅན་མ་ཡིན་པ
cetasikaṃ|སེམས་ལས་བྱུང་བ
""")
add("na hetusahetukaṃ|རྒྱུ་མ་ཡིན་ལ་རྒྱུ་དང་བཅས་པ")


add("""
nevavipākanavipākadhammadhammā;nevavipākanavipākadhammadhammo|རྣམ་པར་སྨིན་པ་ཡང་མ་ཡིན་རྣམ་པར་སྨིན་པའི་ཆོས་ཅན་ཡང་མ་ཡིན་པ
uppādinī|སྐྱེ་བར་འགྱུར་བ
cittānuparivattī|སེམས་ཀྱི་རྗེས་སུ་འཇུག་པ
parāmāsā ceva parāmaṭṭhā cāti parāmaṭṭhā ceva no ca parāmāsā|ཡོངས་སུ་འཛིན་པ་ཡང་ཡིན་ལ་ཡོངས་སུ་བཟུང་བ་ཡང་ཡིན་པ་དང་། ཡོངས་སུ་བཟུང་བ་ཡང་ཡིན་ལ་ཡོངས་སུ་འཛིན་པ་མ་ཡིན་པ་ཡང་ཡིན་པ
""")
