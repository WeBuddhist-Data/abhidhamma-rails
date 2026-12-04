"""Chapter 2, Ayatanavibhanga."""
from lex import table, reader

HEADS = {"2-2-0": "སྐྱེ་མཆེད་རྣམ་པར་དབྱེ་བ།", "2-2-1-0": "མདོ་སྡེའི་རབ་དབྱེ།", "2-2-2-0": "ཆོས་མངོན་པའི་རབ་དབྱེ།",
         "2-2-3-0": "དྲི་བ་དྲིས་པ།", "2-2-3-1-0": "གསུམ་ཚན།", "2-2-3-2-0": "གཉིས་ཚན།"}
X = {"dvādasāyatanāni": "སྐྱེ་མཆེད་བཅུ་གཉིས་ནི", "āyatanavibhaṅgo niṭṭhito": "སྐྱེ་མཆེད་རྣམ་པར་དབྱེ་བ་རྫོགས་སོ"}

BASE = [("cakkhu", "མིག", "མིག་གི"), ("sota", "རྣ་བ", "རྣ་བའི"), ("ghāna", "སྣ", "སྣའི"), ("jivhā", "ལྕེ", "ལྕེའི"),
        ("kāya", "ལུས", "ལུས་ཀྱི"), ("mana", "ཡིད", "ཡིད་ཀྱི"), ("rūpa", "གཟུགས", "གཟུགས་ཀྱི"), ("sadda", "སྒྲ", "སྒྲའི"),
        ("gandha", "དྲི", "དྲིའི"), ("rasa", "རོ", "རོའི"), ("phoṭṭhabba", "རེག་བྱ", "རེག་བྱའི"), ("dhamma", "ཆོས", "ཆོས་ཀྱི")]
LEX = {}
NAMES = "cakkhāyatanaṃ sotāyatanaṃ ghānāyatanaṃ jivhāyatanaṃ kāyāyatanaṃ manāyatanaṃ rūpāyatanaṃ saddāyatanaṃ gandhāyatanaṃ rasāyatanaṃ phoṭṭhabbāyatanaṃ dhammāyatanaṃ".split()
for a, (p, n, g) in zip(NAMES, BASE):
    X[a] = g + "་སྐྱེ་མཆེད"
    X["tattha katamaṃ " + a] = f"དེ་ལ་{g}་སྐྱེ་མཆེད་གང་ཞེ་ན"
    X[("mano" if p == "mana" else p) + "viññāṇaṃ"] = g + "་རྣམ་པར་ཤེས་པ"
X.update(table("""
cakkhuṃ aniccaṃ dukkhaṃ anattā vipariṇāmadhammaṃ|མིག་ནི་མི་རྟག་པ། སྡུག་བསྔལ་བ། བདག་མེད་པ། རྣམ་པར་འགྱུར་བའི་ཆོས་ཅན་ནོ
sotaṃ aniccaṃ dukkhaṃ anattā vipariṇāmadhammaṃ|རྣ་བ་ནི་མི་རྟག་པ། སྡུག་བསྔལ་བ། བདག་མེད་པ། རྣམ་པར་འགྱུར་བའི་ཆོས་ཅན་ནོ
ghānaṃ aniccaṃ dukkhaṃ anattā vipariṇāmadhammaṃ|སྣ་ནི་མི་རྟག་པ། སྡུག་བསྔལ་བ། བདག་མེད་པ། རྣམ་པར་འགྱུར་བའི་ཆོས་ཅན་ནོ
jivhā aniccā dukkhā anattā vipariṇāmadhammā|ལྕེ་ནི་མི་རྟག་པ། སྡུག་བསྔལ་བ། བདག་མེད་པ། རྣམ་པར་འགྱུར་བའི་ཆོས་ཅན་ནོ
kāyo anicco dukkho anattā vipariṇāmadhammo|ལུས་ནི་མི་རྟག་པ། སྡུག་བསྔལ་བ། བདག་མེད་པ། རྣམ་པར་འགྱུར་བའི་ཆོས་ཅན་ནོ
mano anicco dukkho anattā vipariṇāmadhammo|ཡིད་ནི་མི་རྟག་པ། སྡུག་བསྔལ་བ། བདག་མེད་པ། རྣམ་པར་འགྱུར་བའི་ཆོས་ཅན་ནོ
rūpā aniccā dukkhā anattā vipariṇāmadhammā|གཟུགས་རྣམས་ནི་མི་རྟག་པ། སྡུག་བསྔལ་བ། བདག་མེད་པ། རྣམ་པར་འགྱུར་བའི་ཆོས་ཅན་ནོ
saddā aniccā dukkhā anattā vipariṇāmadhammā|སྒྲ་རྣམས་ནི་མི་རྟག་པ། སྡུག་བསྔལ་བ། བདག་མེད་པ། རྣམ་པར་འགྱུར་བའི་ཆོས་ཅན་ནོ
gandhā aniccā dukkhā anattā vipariṇāmadhammā|དྲི་རྣམས་ནི་མི་རྟག་པ། སྡུག་བསྔལ་བ། བདག་མེད་པ། རྣམ་པར་འགྱུར་བའི་ཆོས་ཅན་ནོ
rasā aniccā dukkhā anattā vipariṇāmadhammā|རོ་རྣམས་ནི་མི་རྟག་པ། སྡུག་བསྔལ་བ། བདག་མེད་པ། རྣམ་པར་འགྱུར་བའི་ཆོས་ཅན་ནོ
phoṭṭhabbā aniccā dukkhā anattā vipariṇāmadhammā|རེག་བྱ་རྣམས་ནི་མི་རྟག་པ། སྡུག་བསྔལ་བ། བདག་མེད་པ། རྣམ་པར་འགྱུར་བའི་ཆོས་ཅན་ནོ
dhammā aniccā dukkhā anattā vipariṇāmadhammā|ཆོས་རྣམས་ནི་མི་རྟག་པ། སྡུག་བསྔལ་བ། བདག་མེད་པ། རྣམ་པར་འགྱུར་བའི་ཆོས་ཅན་ནོ
idaṃ vuccati|འདི་ནི་ཞེས་བྱའོ
ayaṃ vuccati|འདི་ནི་ཞེས་བྱའོ
idaṃ vuccati rūpaṃ|འདི་ནི་གཟུགས་ཞེས་བྱའོ
anidassanaappaṭighaṃ dhammāyatanapariyāpannaṃ|ཆོས་ཀྱི་སྐྱེ་མཆེད་དུ་གཏོགས་པའི་བསྟན་དུ་མེད་ཅིང་ཐོགས་པ་མེད་པ
idaṃ vuccati dhammāyatanaṃ|འདི་ནི་ཆོས་ཀྱི་སྐྱེ་མཆེད་ཅེས་བྱའོ
tattha katamo vedanākkhandho|དེ་ལ་ཚོར་བའི་ཕུང་པོ་གང་ཞེ་ན
tattha katamo saññākkhandho|དེ་ལ་འདུ་ཤེས་ཀྱི་ཕུང་པོ་གང་ཞེ་ན
tattha katamo saṅkhārakkhandho|དེ་ལ་འདུ་བྱེད་ཀྱི་ཕུང་པོ་གང་ཞེ་ན
asaṅkhatā ca dhātu|འདུས་མ་བྱས་ཀྱི་ཁམས་སོ
tattha katamā asaṅkhatā dhātu|དེ་ལ་འདུས་མ་བྱས་ཀྱི་ཁམས་གང་ཞེ་ན
asaṅkhatā dhātu|འདུས་མ་བྱས་ཀྱི་ཁམས
rāgakkhayo|འདོད་ཆགས་ཟད་པ
dosakkhayo|ཞེ་སྡང་ཟད་པ
mohakkhayo|གཏི་མུག་ཟད་པ
tattha katamaṃ rūpaṃ anidassanaappaṭighaṃ dhammāyatanapariyāpannaṃ|དེ་ལ་ཆོས་ཀྱི་སྐྱེ་མཆེད་དུ་གཏོགས་པའི་བསྟན་དུ་མེད་ཅིང་ཐོགས་པ་མེད་པའི་གཟུགས་གང་ཞེ་ན
itthindriyaṃ purisindriyaṃ|མོའི་དབང་པོ། ཕོའི་དབང་པོ
"""))

# the five sense organs
for organ, n, g, rel, ins, obj, onom, v in [
        ("cakkhu", "མིག", "མིག་གི", "yaṃ cakkhu", "yena cakkhunā anidassanena sappaṭighena rūpaṃ sanidassanaṃ sappaṭighaṃ", "གཟུགས", "བསྟན་དུ་ཡོད་ཅིང་", ("passi vā passati vā passissati vā passe vā", "མཐོང")),
        ("sota", "རྣ་བ", "རྣ་བའི", "yaṃ sotaṃ", "yena sotena anidassanena sappaṭighena saddaṃ anidassanaṃ sappaṭighaṃ", "སྒྲ", "བསྟན་དུ་མེད་ཅིང་", ("suṇi vā suṇāti vā suṇissati vā suṇe vā", "ཐོས")),
        ("ghāna", "སྣ", "སྣའི", "yaṃ ghānaṃ", "yena ghānena anidassanena sappaṭighena gandhaṃ anidassanaṃ sappaṭighaṃ", "དྲི", "བསྟན་དུ་མེད་ཅིང་", ("ghāyi vā ghāyati vā ghāyissati vā ghāye vā", "སྣོམ")),
        ("jivhā", "ལྕེ", "ལྕེའི", "yā jivhā", "yāya jivhāya anidassanāya sappaṭighāya rasaṃ anidassanaṃ sappaṭighaṃ", "རོ", "བསྟན་དུ་མེད་ཅིང་", ("sāyi vā sāyati vā sāyissati vā sāye vā", "མྱོང")),
        ("kāya", "ལུས", "ལུས་ཀྱི", "yo kāyo", "yena kāyena anidassanena sappaṭighena phoṭṭhabbaṃ anidassanaṃ sappaṭighaṃ", "རེག་བྱ", "བསྟན་དུ་མེད་ཅིང་", ("phusi vā phusati vā phusissati vā phuse vā", "རེག"))]:
    pali_v, bv = v
    last = {"མཐོང": "ངམ", "ཐོས": "སམ", "སྣོམ": "མམ", "མྱོང": "ངམ", "རེག": "གམ"}[bv]
    verbs = f"{bv}་{last}། {bv}་བའམ། {bv}་བར་འགྱུར་རམ། {bv}་སྲིད་པའམ"
    verbs = {"མཐོང": "མཐོང་ངམ། མཐོང་བའམ། མཐོང་བར་འགྱུར་རམ། མཐོང་སྲིད་པ",
             "ཐོས": "ཐོས་སམ། ཐོས་པའམ། ཐོས་པར་འགྱུར་རམ། ཐོས་སྲིད་པ",
             "སྣོམ": "བསྣམས་སམ། སྣོམ་པའམ། སྣོམ་པར་འགྱུར་རམ། སྣོམ་སྲིད་པ",
             "མྱོང": "མྱངས་སམ། མྱོང་བའམ། མྱོང་བར་འགྱུར་རམ། མྱོང་སྲིད་པ",
             "རེག": "རེག་གམ། རེག་པའམ། རེག་པར་འགྱུར་རམ། རེག་སྲིད་པ"}[bv]
    X[f"{rel} catunnaṃ mahābhūtānaṃ upādāya pasādo attabhāvapariyāpanno anidassano sappaṭigho"] = f"{n}་གང་འབྱུང་བ་ཆེན་པོ་བཞི་རྒྱུར་བྱས་པའི་དང་བ། ལུས་ཀྱི་ངོ་བོར་གཏོགས་པ། བསྟན་དུ་མེད་ཅིང་ཐོགས་པ་དང་བཅས་པ"
    X[f"{ins} {pali_v}"] = f"བསྟན་དུ་མེད་ཅིང་ཐོགས་པ་དང་བཅས་པའི་{n}་གང་གིས་{onom}ཐོགས་པ་དང་བཅས་པའི་{obj}་{verbs}"
    X["pratī " + organ] = ""
    for suf, bo in [("mpetaṃ", n), ("āyatanampetaṃ", g + "་སྐྱེ་མཆེད"), ("dhātupesā", g + "་ཁམས"), ("ndriyampetaṃ", g + "་དབང་པོ")]:
        pass
LEX.update(table("""
cakkhumpetaṃ|འདི་ནི་མིག་ཀྱང་ཡིན
sotampetaṃ|འདི་ནི་རྣ་བ་ཡང་ཡིན
ghānampetaṃ|འདི་ནི་སྣ་ཡང་ཡིན
jivhāpesā|འདི་ནི་ལྕེ་ཡང་ཡིན
kāyopeso|འདི་ནི་ལུས་ཀྱང་ཡིན
cakkhāyatanampetaṃ|མིག་གི་སྐྱེ་མཆེད་ཀྱང་ཡིན
sotāyatanampetaṃ|རྣ་བའི་སྐྱེ་མཆེད་ཀྱང་ཡིན
ghānāyatanampetaṃ|སྣའི་སྐྱེ་མཆེད་ཀྱང་ཡིན
jivhāyatanampetaṃ|ལྕེའི་སྐྱེ་མཆེད་ཀྱང་ཡིན
kāyāyatanampetaṃ|ལུས་ཀྱི་སྐྱེ་མཆེད་ཀྱང་ཡིན
cakkhudhātupesā|མིག་གི་ཁམས་ཀྱང་ཡིན
sotadhātupesā|རྣ་བའི་ཁམས་ཀྱང་ཡིན
ghānadhātupesā|སྣའི་ཁམས་ཀྱང་ཡིན
jivhādhātupesā|ལྕེའི་ཁམས་ཀྱང་ཡིན
kāyadhātupesā|ལུས་ཀྱི་ཁམས་ཀྱང་ཡིན
cakkhundriyampetaṃ|མིག་གི་དབང་པོ་ཡང་ཡིན
sotindriyampetaṃ|རྣ་བའི་དབང་པོ་ཡང་ཡིན
ghānindriyampetaṃ|སྣའི་དབང་པོ་ཡང་ཡིན
jīvhindriyampetaṃ|ལྕེའི་དབང་པོ་ཡང་ཡིན
kāyindriyampetaṃ|ལུས་ཀྱི་དབང་པོ་ཡང་ཡིན
lokopeso|འཇིག་རྟེན་ཡང་ཡིན
dvārāpesā|སྒོ་ཡང་ཡིན
samuddopeso|རྒྱ་མཚོ་ཡང་ཡིན
paṇḍarampetaṃ|དཀར་བ་ཡང་ཡིན
khettampetaṃ|ཞིང་ཡང་ཡིན
vatthumpetaṃ|གཞི་ཡང་ཡིན
nettampetaṃ|འདྲེན་བྱེད་ཀྱང་ཡིན
nayanampetaṃ|འཁྲིད་བྱེད་ཀྱང་ཡིན
orimaṃ tīrampetaṃ|ཚུ་རོལ་གྱི་འགྲམ་ཡང་ཡིན
suñño gāmopeso|གྲོང་སྟོང་པ་ཡང་ཡིན
rūpampetaṃ|འདི་ནི་གཟུགས་ཀྱང་ཡིན
rūpāyatanampetaṃ|གཟུགས་ཀྱི་སྐྱེ་མཆེད་ཀྱང་ཡིན
rūpadhātupesā|གཟུགས་ཀྱི་ཁམས་ཀྱང་ཡིན
saddopeso|འདི་ནི་སྒྲ་ཡང་ཡིན
saddāyatanampetaṃ|སྒྲའི་སྐྱེ་མཆེད་ཀྱང་ཡིན
saddadhātupesā|སྒྲའི་ཁམས་ཀྱང་ཡིན
gandhopeso|འདི་ནི་དྲི་ཡང་ཡིན
gandhāyatanampetaṃ|དྲིའི་སྐྱེ་མཆེད་ཀྱང་ཡིན
gandhadhātupesā|དྲིའི་ཁམས་ཀྱང་ཡིན
rasopeso|འདི་ནི་རོ་ཡང་ཡིན
rasāyatanampetaṃ|རོའི་སྐྱེ་མཆེད་ཀྱང་ཡིན
rasadhātupesā|རོའི་ཁམས་ཀྱང་ཡིན
phoṭṭhabbopeso|འདི་ནི་རེག་བྱ་ཡང་ཡིན
phoṭṭhabbāyatanampetaṃ|རེག་བྱའི་སྐྱེ་མཆེད་ཀྱང་ཡིན
phoṭṭhabbadhātupesā|རེག་བྱའི་ཁམས་ཀྱང་ཡིན
nīlaṃ|སྔོན་པོ
pītakaṃ|སེར་པོ
lohitakaṃ|དམར་པོ
odātaṃ|དཀར་པོ
kāḷakaṃ|ནག་པོ
mañjiṭṭhakaṃ|བཙོད་ཀྱི་མདོག
hari|གསེར་མདོག
harivaṇṇaṃ|ལྗང་ཁུའི་མདོག
ambaṅkuravaṇṇaṃ|ཨ་མྲའི་མྱུ་གུའི་མདོག
dīghaṃ|རིང་པོ
rassaṃ|ཐུང་ངུ
aṇuṃ|ཕྲ་མོ
thūlaṃ|སྦོམ་པོ
vaṭṭaṃ|ཟླུམ་པོ
parimaṇḍalaṃ|ཀོར་མོ
caturassaṃ|གྲུ་བཞི
chaḷaṃsaṃ|ཟུར་དྲུག
aṭṭhaṃsaṃ|ཟུར་བརྒྱད
soḷasaṃsaṃ|ཟུར་བཅུ་དྲུག
ninnaṃ|དམའ་བ
thalaṃ|མཐོ་བ
chāyā|གྲིབ་མ
ātapo|ཉི་མའི་འོད
āloko|སྣང་བ
andhakāro|མུན་པ
abbhā|སྤྲིན
mahikā|ན་བུན
dhūmo|དུ་བ
rajo|རྡུལ
candamaṇḍalassa vaṇṇanibhā|ཟླ་བའི་དཀྱིལ་འཁོར་གྱི་མདོག་མདངས
sūriyamaṇḍalassa vaṇṇanibhā|ཉི་མའི་དཀྱིལ་འཁོར་གྱི་མདོག་མདངས
tārakarūpānaṃ vaṇṇanibhā|སྐར་མའི་གཟུགས་ཀྱི་མདོག་མདངས
ādāsamaṇḍalassa vaṇṇanibhā|མེ་ལོང་གི་དཀྱིལ་འཁོར་གྱི་མདོག་མདངས
maṇisaṅkhamuttaveḷuriyassa vaṇṇanibhā|ནོར་བུ་དང་དུང་དང་མུ་ཏིག་དང་བཻ་ཌཱུརྱའི་མདོག་མདངས
jātarūparajatassa vaṇṇanibhā|གསེར་དང་དངུལ་གྱི་མདོག་མདངས
bherisaddo|རྔ་བོ་ཆེའི་སྒྲ
mudiṅgasaddo|རྫ་རྔའི་སྒྲ
saṅkhasaddo|དུང་གི་སྒྲ
paṇavasaddo|རྔ་ཆུང་གི་སྒྲ
gītasaddo|གླུའི་སྒྲ
vāditasaddo|རོལ་མོའི་སྒྲ
sammasaddo|སིལ་སྙན་གྱི་སྒྲ
pāṇisaddo|ལག་པའི་སྒྲ
sattānaṃ nigghosasaddo|སེམས་ཅན་རྣམས་ཀྱི་འུར་སྒྲ
dhātūnaṃ sannighātasaddo|ཁམས་རྣམས་ཕན་ཚུན་བརྡབས་པའི་སྒྲ
vātasaddo|རླུང་གི་སྒྲ
udakasaddo|ཆུའི་སྒྲ
manussasaddo|མིའི་སྒྲ
amanussasaddo|མི་མ་ཡིན་པའི་སྒྲ
mūlagandho|རྩ་བའི་དྲི
sāragandho|སྙིང་པོའི་དྲི
tacagandho|ཤུན་པའི་དྲི
pattagandho|ལོ་མའི་དྲི
pupphagandho|མེ་ཏོག་གི་དྲི
phalagandho|འབྲས་བུའི་དྲི
āmagandho|རྗེན་པའི་དྲི
vissagandho|ཤ་དྲི
sugandho|དྲི་ཞིམ་པོ
duggandho|དྲི་ངན་པ
mūlaraso|རྩ་བའི་རོ
khandharaso|སྡོང་པོའི་རོ
tacaraso|ཤུན་པའི་རོ
pattaraso|ལོ་མའི་རོ
puppharaso|མེ་ཏོག་གི་རོ
phalaraso|འབྲས་བུའི་རོ
ambilaṃ|སྐྱུར་བ
madhuraṃ|མངར་བ
tittakaṃ|ཁ་བ
kaṭukaṃ|ཚ་བ
loṇikaṃ|ལན་ཚྭ་བ
khārikaṃ|ཐལ་ཚྭའི་རོ
lambikaṃ|སྐྱུར་ཁ་བ
kasāvo|བསྐ་བ
sādu|ཞིམ་པ
asādu|མི་ཞིམ་པ
pathavīdhātu|སའི་ཁམས
tejodhātu|མེའི་ཁམས
vāyodhātu|རླུང་གི་ཁམས
kakkhaḷaṃ|སྲ་བ
mudukaṃ|མཉེན་པ
saṇhaṃ|འཇམ་པ
pharusaṃ|རྩུབ་པ
sukhasamphassaṃ|རེག་ན་བདེ་བ
dukkhasamphassaṃ|རེག་ན་སྡུག་བསྔལ་བ
garukaṃ|ལྕི་བ
lahukaṃ|ཡང་བ
"""))
X.update(table("""
yaṃ rūpaṃ catunnaṃ mahābhūtānaṃ upādāya vaṇṇanibhā sanidassanaṃ sappaṭighaṃ nīlaṃ pītakaṃ lohitakaṃ odātaṃ|གཟུགས་གང་འབྱུང་བ་ཆེན་པོ་བཞི་རྒྱུར་བྱས་པའི་མདོག་མདངས། བསྟན་དུ་ཡོད་ཅིང་ཐོགས་པ་དང་བཅས་པ། སྔོན་པོ། སེར་པོ། དམར་པོ། དཀར་པོ
yaṃ vā panaññampi atthi rūpaṃ catunnaṃ mahābhūtānaṃ upādāya vaṇṇanibhā sanidassanaṃ sappaṭighaṃ|ཡང་ན་འབྱུང་བ་ཆེན་པོ་བཞི་རྒྱུར་བྱས་པའི་མདོག་མདངས། བསྟན་དུ་ཡོད་ཅིང་ཐོགས་པ་དང་བཅས་པའི་གཟུགས་གཞན་གང་ཡོད་པ
yaṃ rūpaṃ sanidassanaṃ sappaṭighaṃ cakkhunā anidassanena sappaṭighena passi vā passati vā|བསྟན་དུ་ཡོད་ཅིང་ཐོགས་པ་དང་བཅས་པའི་གཟུགས་གང་བསྟན་དུ་མེད་ཅིང་ཐོགས་པ་དང་བཅས་པའི་མིག་གིས་མཐོང་ངམ། མཐོང་བའམ
passissati vā passe vā|མཐོང་བར་འགྱུར་རམ། མཐོང་སྲིད་པ
yo saddo catunnaṃ mahābhūtānaṃ upādāya anidassano sappaṭigho bherisaddo mudiṅgasaddo saṅkhasaddo|སྒྲ་གང་འབྱུང་བ་ཆེན་པོ་བཞི་རྒྱུར་བྱས་པ། བསྟན་དུ་མེད་ཅིང་ཐོགས་པ་དང་བཅས་པ། རྔ་བོ་ཆེའི་སྒྲ། རྫ་རྔའི་སྒྲ། དུང་གི་སྒྲ
yo vā panaññopi atthi saddo catunnaṃ mahābhūtānaṃ upādāya anidassano sappaṭigho|ཡང་ན་འབྱུང་བ་ཆེན་པོ་བཞི་རྒྱུར་བྱས་པ། བསྟན་དུ་མེད་ཅིང་ཐོགས་པ་དང་བཅས་པའི་སྒྲ་གཞན་གང་ཡོད་པ
yaṃ saddaṃ anidassanaṃ sappaṭighaṃ sotena anidassanena sappaṭighena suṇi vā suṇāti vā suṇissati vā suṇe vā|བསྟན་དུ་མེད་ཅིང་ཐོགས་པ་དང་བཅས་པའི་སྒྲ་གང་བསྟན་དུ་མེད་ཅིང་ཐོགས་པ་དང་བཅས་པའི་རྣ་བས་ཐོས་སམ། ཐོས་པའམ། ཐོས་པར་འགྱུར་རམ། ཐོས་སྲིད་པ
yo gandho catunnaṃ mahābhūtānaṃ upādāya anidassano sappaṭigho mūlagandho|དྲི་གང་འབྱུང་བ་ཆེན་པོ་བཞི་རྒྱུར་བྱས་པ། བསྟན་དུ་མེད་ཅིང་ཐོགས་པ་དང་བཅས་པ། རྩ་བའི་དྲི
yo vā panaññopi atthi gandho catunnaṃ mahābhūtānaṃ upādāya anidassano sappaṭigho|ཡང་ན་འབྱུང་བ་ཆེན་པོ་བཞི་རྒྱུར་བྱས་པ། བསྟན་དུ་མེད་ཅིང་ཐོགས་པ་དང་བཅས་པའི་དྲི་གཞན་གང་ཡོད་པ
yaṃ gandhaṃ anidassanaṃ sappaṭighaṃ ghānena anidassanena sappaṭighena ghāyi vā ghāyati vā ghāyissati vā ghāye vā|བསྟན་དུ་མེད་ཅིང་ཐོགས་པ་དང་བཅས་པའི་དྲི་གང་བསྟན་དུ་མེད་ཅིང་ཐོགས་པ་དང་བཅས་པའི་སྣས་བསྣམས་སམ། སྣོམ་པའམ། སྣོམ་པར་འགྱུར་རམ། སྣོམ་སྲིད་པ
yo raso catunnaṃ mahābhūtānaṃ upādāya anidassano sappaṭigho mūlaraso khandharaso tacaraso|རོ་གང་འབྱུང་བ་ཆེན་པོ་བཞི་རྒྱུར་བྱས་པ། བསྟན་དུ་མེད་ཅིང་ཐོགས་པ་དང་བཅས་པ། རྩ་བའི་རོ། སྡོང་པོའི་རོ། ཤུན་པའི་རོ
yo vā panaññopi atthi raso catunnaṃ mahābhūtānaṃ upādāya anidassano sappaṭigho|ཡང་ན་འབྱུང་བ་ཆེན་པོ་བཞི་རྒྱུར་བྱས་པ། བསྟན་དུ་མེད་ཅིང་ཐོགས་པ་དང་བཅས་པའི་རོ་གཞན་གང་ཡོད་པ
yaṃ rasaṃ anidassanaṃ sappaṭighaṃ jivhāya anidassanāya|བསྟན་དུ་མེད་ཅིང་ཐོགས་པ་དང་བཅས་པའི་རོ་གང་བསྟན་དུ་མེད་ཅིང
sappaṭighāya sāyi vā sāyati vā sāyissati vā sāye vā|ཐོགས་པ་དང་བཅས་པའི་ལྕེས་མྱངས་སམ། མྱོང་བའམ། མྱོང་བར་འགྱུར་རམ། མྱོང་སྲིད་པ
yaṃ phoṭṭhabbaṃ anidassanaṃ sappaṭighaṃ kāyena anidassanena sappaṭighena phusi vā phusati vā|བསྟན་དུ་མེད་ཅིང་ཐོགས་པ་དང་བཅས་པའི་རེག་བྱ་གང་ལ་བསྟན་དུ་མེད་ཅིང་ཐོགས་པ་དང་བཅས་པའི་ལུས་ཀྱིས་རེག་གམ། རེག་པའམ
phusissati vā phuse vā|རེག་པར་འགྱུར་རམ། རེག་སྲིད་པ
"""))
_read = reader(LEX)


def translate(s):
    return _read(s)
