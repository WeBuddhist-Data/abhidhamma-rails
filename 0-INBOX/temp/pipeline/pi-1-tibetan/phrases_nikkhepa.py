"""The summary chapter (1-3-0 onward)."""
from matika_terms import TERM
from phrases_lokuttara import table

HEADS = {"1-3-0": "བསྡུ་བའི་ལེའུ།", "1-3-1-0": "གསུམ་ཚན་བསྡུ་བ།", "1-3-2-0": "གཉིས་ཚན་བསྡུ་བ།",
         "1-3-3-0": "མདོ་སྡེའི་གཉིས་ཚན་བསྡུ་བ།"}

TERM = dict(TERM)
TERM.update(table("""
vipākadhammadhammā|རྣམ་པར་སྨིན་པའི་ཆོས་ཅན
nevavipākanavipākadhammadhammā|རྣམ་པར་སྨིན་པ་ཡང་མ་ཡིན་རྣམ་པར་སྨིན་པའི་ཆོས་ཅན་ཡང་མ་ཡིན་པ
dassanena pahātabbahetū|མཐོང་བས་སྤང་བར་བྱ་བའི་རྒྱུ་ཅན
bhāvanāya pahātabbahetū|བསྒོམ་པས་སྤང་བར་བྱ་བའི་རྒྱུ་ཅན
neva ācayagāmi na apacayagāmino|འཕེལ་བར་ཡང་མི་འགྲོ་འགྲིབ་པར་ཡང་མི་འགྲོ་བ
maggahetū|ལམ་གྱི་རྒྱུ་ཅན
na hetū sahetukā|རྒྱུ་མ་ཡིན་ལ་རྒྱུ་དང་བཅས་པ
na hetū ahetukā|རྒྱུ་མ་ཡིན་ལ་རྒྱུ་མེད་པ
kenaci viññeyyā kenaci na viññeyyā|འགའ་ཞིག་གིས་རྣམ་པར་ཤེས་པར་བྱ་ལ་འགའ་ཞིག་གིས་རྣམ་པར་ཤེས་པར་མི་བྱ་བ
"""))
for a, b in table("""
āsava|ཟག་པ
saṃyojana|ཀུན་ཏུ་སྦྱོར་བ
gantha|མདུད་པ
ogha|ཆུ་བོ
yoga|སྦྱོར་བ
nīvaraṇa|སྒྲིབ་པ
parāmāsa|ཡོངས་སུ་འཛིན་པ
upādāna|ཉེ་བར་ལེན་པ
kilesa|ཉོན་མོངས་པ
""").items():
    for k, v in list(TERM.items()):
        pass
for pali, bo in table("""
āsavavippayuttā sāsavā|ཟག་པ་དང་མི་ལྡན་ལ་ཟག་པ་དང་བཅས་པ
āsavavippayuttā anāsavā|ཟག་པ་དང་མི་ལྡན་ལ་ཟག་པ་མེད་པ
saṃyojanavippayuttā saṃyojaniyā|ཀུན་ཏུ་སྦྱོར་བ་དང་མི་ལྡན་ལ་ཀུན་ཏུ་སྦྱོར་བར་འགྱུར་བ
saṃyojanavippayuttā asaṃyojaniyā|ཀུན་ཏུ་སྦྱོར་བ་དང་མི་ལྡན་ལ་ཀུན་ཏུ་སྦྱོར་བར་མི་འགྱུར་བ
ganthavippayuttā ganthaniyā|མདུད་པ་དང་མི་ལྡན་ལ་མདུད་པར་འགྱུར་བ
ganthavippayuttā aganthaniyā|མདུད་པ་དང་མི་ལྡན་ལ་མདུད་པར་མི་འགྱུར་བ
oghavippayuttā oghaniyā|ཆུ་བོ་དང་མི་ལྡན་ལ་ཆུ་བོར་འགྱུར་བ
yogavippayuttā yoganiyā|སྦྱོར་བ་དང་མི་ལྡན་ལ་སྦྱོར་བར་འགྱུར་བ
nīvaraṇavippayuttā nīvaraṇiyā|སྒྲིབ་པ་དང་མི་ལྡན་ལ་སྒྲིབ་པར་འགྱུར་བ
nīvaraṇavippayuttā anīvaraṇiyā|སྒྲིབ་པ་དང་མི་ལྡན་ལ་སྒྲིབ་པར་མི་འགྱུར་བ
parāmāsavippayuttā parāmaṭṭhā|ཡོངས་སུ་འཛིན་པ་དང་མི་ལྡན་ལ་ཡོངས་སུ་བཟུང་བ
parāmāsavippayuttā aparāmaṭṭhā|ཡོངས་སུ་འཛིན་པ་དང་མི་ལྡན་ལ་ཡོངས་སུ་མ་བཟུང་བ
upādānavippayuttā upādāniyā|ཉེ་བར་ལེན་པ་དང་མི་ལྡན་ལ་ཉེ་བར་ལེན་པར་འགྱུར་བ
upādānavippayuttā anupādāniyā|ཉེ་བར་ལེན་པ་དང་མི་ལྡན་ལ་ཉེ་བར་ལེན་པར་མི་འགྱུར་བ
kilesavippayuttā saṃkilesikā|ཉོན་མོངས་པ་དང་མི་ལྡན་ལ་ཀུན་ནས་མནར་བར་འགྱུར་བ
kilesavippayuttā asaṃkilesikā|ཉོན་མོངས་པ་དང་མི་ལྡན་ལ་ཀུན་ནས་མནར་བར་མི་འགྱུར་བ
""").items():
    TERM[pali] = bo

X = {}
for pali, bo in TERM.items():
    X[f"katame dhammā {pali}"] = bo + ("འི" if bo.endswith("མ་ཡིན་པ") else "་ཡིན་པའི") + "་ཆོས་རྣམས་གང་ཞེ་ན"
    X[f"ime dhammā {pali}"] = f"ཆོས་འདི་དག་ནི་{bo}་ཡིན་ནོ"

# ---- named items: "which is X", "this is called X" ----
NAME = table("""
sakkāyadiṭṭhi|འཇིག་ཚོགས་ལ་ལྟ་བ
vicikicchā|ཐེ་ཚོམ
sīlabbataparāmāso|ཚུལ་ཁྲིམས་དང་བརྟུལ་ཞུགས་མཆོག་འཛིན
alobho|མ་ཆགས་པ
adoso|ཞེ་སྡང་མེད་པ
amoho|གཏི་མུག་མེད་པ
lobho|ཆགས་པ
doso|ཞེ་སྡང
moho|གཏི་མུག
kāmāsavo|འདོད་པའི་ཟག་པ
bhavāsavo|སྲིད་པའི་ཟག་པ
diṭṭhāsavo|ལྟ་བའི་ཟག་པ
avijjāsavo|མ་རིག་པའི་ཟག་པ
kāmarāgasaṃyojanaṃ|འདོད་ཆགས་ཀྱི་ཀུན་སྦྱོར
paṭighasaṃyojanaṃ|ཁོང་ཁྲོའི་ཀུན་སྦྱོར
mānasaṃyojanaṃ|ང་རྒྱལ་གྱི་ཀུན་སྦྱོར
diṭṭhisaṃyojanaṃ|ལྟ་བའི་ཀུན་སྦྱོར
vicikicchāsaṃyojanaṃ|ཐེ་ཚོམ་གྱི་ཀུན་སྦྱོར
sīlabbataparāmāsasaṃyojanaṃ|ཚུལ་ཁྲིམས་བརྟུལ་ཞུགས་མཆོག་འཛིན་གྱི་ཀུན་སྦྱོར
bhavarāgasaṃyojanaṃ|སྲིད་པའི་འདོད་ཆགས་ཀྱི་ཀུན་སྦྱོར
issāsaṃyojanaṃ|ཕྲག་དོག་གི་ཀུན་སྦྱོར
macchariyasaṃyojanaṃ|སེར་སྣའི་ཀུན་སྦྱོར
avijjāsaṃyojanaṃ|མ་རིག་པའི་ཀུན་སྦྱོར
""")
for k, v in NAME.items():
    X.setdefault(k, v)
    for w in ("katamo", "katamā", "katamaṃ"):
        X[f"tattha {w} {k}"] = f"དེ་ལ་{v}་གང་ཞེ་ན"
    for w in ("ayaṃ", "idaṃ"):
        X[f"{w} vuccati {k}"] = f"འདི་ནི་{v}་ཞེས་བྱའོ"

# ---- words that stand in unpunctuated synonym lists ----
SYN = table("""
diṭṭhi|ལྟ་བ
diṭṭhigataṃ|ལྟ་བར་གྱུར་པ
diṭṭhigahanaṃ|ལྟ་བའི་ཐིབས་པོ
diṭṭhikantāro|ལྟ་བའི་དགོན་པ
diṭṭhivisūkāyikaṃ|ལྟ་བའི་འཁྲུལ་འཁོར
diṭṭhivipphanditaṃ|ལྟ་བའི་རབ་གཡོ
diṭṭhisaṃyojanaṃ|ལྟ་བའི་ཀུན་སྦྱོར
gāho|འཛིན་པ
paṭiggāho|རབ་ཏུ་འཛིན་པ
abhiniveso|མངོན་པར་ཞེན་པ
parāmāso|མཆོག་འཛིན
kummaggo|ལམ་ངན
micchāpatho|ལོག་པའི་ལམ
micchattaṃ|ལོག་པ་ཉིད
titthāyatanaṃ|མུ་སྟེགས་ཀྱི་གནས
vipariyāsaggāho|ཕྱིན་ཅི་ལོག་ཏུ་འཛིན་པ
kaṅkhā|སོམ་ཉི
kaṅkhāyanā|སོམ་ཉི་བྱེད་པ
kaṅkhāyitattaṃ|སོམ་ཉིར་གྱུར་པ་ཉིད
vimati|ཡིད་གཉིས
vicikicchā|ཐེ་ཚོམ
dveḷhakaṃ|གཉིས་སུ་འཛིན་པ
dvedhāpatho|ལམ་གྱི་སུམ་མདོ
saṃsayo|དོགས་པ
anekaṃsaggāho|མཐའ་གཅིག་ཏུ་མི་འཛིན་པ
alubbhanā|མི་ཆགས་པ
alubbhitattaṃ|མ་ཆགས་པ་ཉིད
asārāgo|ཀུན་ཏུ་མ་ཆགས་པ
asārajjanā|ཀུན་ཏུ་མི་ཆགས་པ
adussanā|མི་སྡང་བ
adussitattaṃ|མ་སྡང་བ་ཉིད
metti|བྱམས་པ
mettāyanā|བྱམས་པར་བྱེད་པ
mettāyitattaṃ|བྱམས་པར་གྱུར་པ་ཉིད
anuddā|བརྩེ་བ
anuddāyanā|བརྩེ་བར་བྱེད་པ
anudāyitattaṃ|བརྩེ་བར་གྱུར་པ་ཉིད
hitesitā|ཕན་པ་འདོད་པ
anukampā|སྙིང་བརྩེ་བ
abyāpādo|གནོད་སེམས་མེད་པ
abyāpajjo|གནོད་པར་མི་སེམས་པ
kusalamūlaṃ|དགེ་བའི་རྩ་བ
paññā|ཤེས་རབ
pajānanā|རབ་ཏུ་ཤེས་པ
vicayo|རྣམ་པར་འབྱེད་པ
pavicayo|རབ་ཏུ་རྣམ་འབྱེད
dhammavicayo|ཆོས་རབ་ཏུ་རྣམ་འབྱེད
sallakkhaṇā|ཡང་དག་པར་མཚོན་པ
upalakkhaṇā|ཉེ་བར་མཚོན་པ
paccupalakkhaṇā|སོ་སོར་ཉེ་བར་མཚོན་པ
paṇḍiccaṃ|མཁས་པ་ཉིད
kosallaṃ|མཁས་པ
nepuññaṃ|བྱང་བ
vebhabyā|རྣམ་པར་འབྱེད་པ་ཉིད
rāgo|འདོད་ཆགས
sārāgo|ཀུན་ཏུ་ཆགས་པ
anunayo|རྗེས་སུ་ཆགས་པ
anurodho|རྗེས་སུ་འཐུན་པ
nandī|དགའ་བ
nandīrāgo|དགའ་བའི་འདོད་ཆགས
cittassa sārāgo|སེམས་ཀྱི་ཀུན་ཏུ་ཆགས་པ
icchā|འདོད་པ
mucchā|བརྒྱལ་བ
ajjhosānaṃ|ལྷག་པར་ཞེན་པ
gedho|བརྐམ་པ
paligedho|ཡོངས་སུ་བརྐམ་པ
saṅgo|ཆགས་ཞེན
paṅko|འདམ
ejā|བསྐྱོད་པ
māyā|སྒྱུ
janikā|སྐྱེད་མ
sañjananī|ཀུན་ཏུ་སྐྱེད་མ
sibbinī|འཚེམ་བྱེད
jālinī|དྲྭ་བ་ཅན
saritā|རྒྱུག་བྱེད
visattikā|ཁྱབ་ཅིང་ཆགས་པ
suttaṃ|སྲད་བུ
visaṭā|ཁྱབ་པ
āyūhinī|སོགས་བྱེད
dutiyā|གྲོགས་མོ
paṇidhi|སྨོན་པ
bhavanetti|སྲིད་པར་འདྲེན་པ
vanaṃ|ནགས
vanatho|ནགས་ཐིབས
santhavo|འདྲིས་པ
sineho|སྣུམ
apekkhā|ལྟོས་པ
paṭibandhu|གཉེན་འབྲེལ
āsā|རེ་བ
āsisanā|རེ་བར་བྱེད་པ
āsisitattaṃ|རེ་བར་གྱུར་པ་ཉིད
rūpāsā|གཟུགས་ལ་རེ་བ
saddāsā|སྒྲ་ལ་རེ་བ
gandhāsā|དྲི་ལ་རེ་བ
rasāsā|རོ་ལ་རེ་བ
phoṭṭhabbāsā|རེག་བྱ་ལ་རེ་བ
lābhāsā|རྙེད་པ་ལ་རེ་བ
dhanāsā|ནོར་ལ་རེ་བ
puttāsā|བུ་ལ་རེ་བ
jīvitāsā|སྲོག་ལ་རེ་བ
jappā|བརླབ་པ
pajappā|རབ་ཏུ་བརླབ་པ
abhijappā|མངོན་པར་བརླབ་པ
jappanā|བརླབ་པར་བྱེད་པ
jappitattaṃ|བརླབ་པར་གྱུར་པ་ཉིད
loluppaṃ|རྔམ་པ
loluppāyanā|རྔམ་པར་བྱེད་པ
loluppāyitattaṃ|རྔམ་པར་གྱུར་པ་ཉིད
pucchañjikatā|མཇུག་མ་གཡོབ་པ
sādhukamyatā|བཟང་པོ་འདོད་པ་ཉིད
adhammarāgo|ཆོས་མིན་འདོད་ཆགས
visamalobho|མི་མཉམ་པའི་ཆགས་པ
nikanti|ཆགས་འདོད
nikāmanā|ལྷག་པར་འདོད་པ
patthanā|དོན་དུ་གཉེར་བ
pihanā|རྣམ་པར་རྔམ་པ
sampatthanā|ཀུན་ཏུ་གཉེར་བ
kāmataṇhā|འདོད་པའི་སྲེད་པ
bhavataṇhā|སྲིད་པའི་སྲེད་པ
vibhavataṇhā|འཇིག་པའི་སྲེད་པ
rūpataṇhā|གཟུགས་ཀྱི་སྲེད་པ
arūpataṇhā|གཟུགས་མེད་ཀྱི་སྲེད་པ
nirodhataṇhā|འགོག་པའི་སྲེད་པ
saddataṇhā|སྒྲའི་སྲེད་པ
gandhataṇhā|དྲིའི་སྲེད་པ
rasataṇhā|རོའི་སྲེད་པ
phoṭṭhabbataṇhā|རེག་བྱའི་སྲེད་པ
dhammataṇhā|ཆོས་ཀྱི་སྲེད་པ
ogho|ཆུ་བོ
yogo|སྦྱོར་བ
gantho|མདུད་པ
upādānaṃ|ཉེ་བར་ལེན་པ
āvaraṇaṃ|བསྒྲིབས་པ
nīvaraṇaṃ|སྒྲིབ་པ
chādanaṃ|འགེབས་པ
bandhanaṃ|འཆིང་བ
upakkileso|ཉེ་བའི་ཉོན་མོངས
anusayo|བག་ལ་ཉལ
pariyuṭṭhānaṃ|ཀུན་ནས་ལྡང་བ
latā|འཁྲི་ཤིང
vevicchaṃ|འདོད་རྔམ
dukkhamūlaṃ|སྡུག་བསྔལ་གྱི་རྩ་བ
dukkhanidānaṃ|སྡུག་བསྔལ་གྱི་གཞི
dukkhappabhavo|སྡུག་བསྔལ་གྱི་འབྱུང་ཁུངས
mārapāso|བདུད་ཀྱི་ཞགས་པ
mārabaḷisaṃ|བདུད་ཀྱི་མཆིལ་པ
māravisayo|བདུད་ཀྱི་ཡུལ
taṇhānadī|སྲེད་པའི་ཆུ་ཀླུང
taṇhājālaṃ|སྲེད་པའི་དྲྭ་བ
taṇhāgaddulaṃ|སྲེད་པའི་སྒྲོགས་ཐག
taṇhāsamuddo|སྲེད་པའི་རྒྱ་མཚོ
abhijjhā|བརྣབ་སེམས
akusalamūlaṃ|མི་དགེ་བའི་རྩ་བ
āghāto|མནར་སེམས
paṭighāto|རྒོལ་བ
paṭighaṃ|ཁོང་ཁྲོ
paṭivirodho|འགལ་བ
kopo|ཁྲོ་བ
pakopo|རབ་ཏུ་ཁྲོ་བ
sampakopo|ཀུན་ཏུ་ཁྲོ་བ
doso|ཞེ་སྡང
padoso|རབ་ཏུ་སྡང་བ
sampadoso|ཀུན་ཏུ་སྡང་བ
cittassa byāpatti|སེམས་ཀྱི་གནོད་པ
manopadoso|ཡིད་ཀྱི་སྡང་བ
kodho|ཁྲོ་བ
kujjhanā|ཁྲོ་བར་བྱེད་པ
kujjhitattaṃ|ཁྲོ་བར་གྱུར་པ་ཉིད
dussanā|སྡང་བར་བྱེད་པ
dussitattaṃ|སྡང་བར་གྱུར་པ་ཉིད
byāpatti|གནོད་པ
byāpajjanā|གནོད་པར་བྱེད་པ
aññāṇaṃ|མི་ཤེས་པ
adassanaṃ|མ་མཐོང་བ
anabhisamayo|མངོན་པར་མ་རྟོགས་པ
ananubodho|རྗེས་སུ་མ་རྟོགས་པ
asambodho|ཡང་དག་པར་མ་རྟོགས་པ
appaṭivedho|སོ་སོར་མ་རྟོགས་པ
asaṃgāhanā|ཡང་དག་པར་མི་འཛིན་པ
apariyogāhanā|གཏིང་དཔོགས་པར་མི་བྱེད་པ
asamapekkhanā|མཉམ་པར་མི་རྟོག་པ
apaccavekkhaṇā|སོ་སོར་མི་རྟོག་པ
apaccakkhakammaṃ|མངོན་སུམ་དུ་མི་བྱེད་པ
dummejjhaṃ|བློ་ངན
bālyaṃ|བྱིས་པའི་རང་བཞིན
asampajaññaṃ|ཤེས་བཞིན་མེད་པ
moho|གཏི་མུག
pamoho|རབ་ཏུ་རྨོངས་པ
sammoho|ཀུན་ཏུ་རྨོངས་པ
avijjā|མ་རིག་པ
avijjogho|མ་རིག་པའི་ཆུ་བོ
avijjāyogo|མ་རིག་པའི་སྦྱོར་བ
kāmesu kāmacchando|འདོད་པ་རྣམས་ལ་འདོད་པའི་འདུན་པ
kāmarāgo|འདོད་པའི་འདོད་ཆགས
kāmanandī|འདོད་པའི་དགའ་བ
kāmasineho|འདོད་པའི་སྣུམ
kāmapariḷāho|འདོད་པའི་ཡོངས་གདུང
kāmamucchā|འདོད་པའི་བརྒྱལ་བ
kāmajjhosānaṃ|འདོད་པའི་ལྷག་ཞེན
bhavesu bhavachando|སྲིད་པ་རྣམས་ལ་སྲིད་པའི་འདུན་པ
bhavarāgo|སྲིད་པའི་འདོད་ཆགས
bhavanandī|སྲིད་པའི་དགའ་བ
bhavasineho|སྲིད་པའི་སྣུམ
bhavapariḷāho|སྲིད་པའི་ཡོངས་གདུང
bhavamucchā|སྲིད་པའི་བརྒྱལ་བ
bhavajjhosānaṃ|སྲིད་པའི་ལྷག་ཞེན
māno|ང་རྒྱལ
maññanā|རློམ་པ
maññitattaṃ|རློམ་པར་གྱུར་པ་ཉིད
unnati|ཁེངས་པ
unnamo|མཐོ་བ
dhajo|རྒྱལ་མཚན
sampaggāho|རབ་ཏུ་འཛིན་པ
ketukamyatā cittassa|སེམས་ཀྱི་རྒྱལ་མཚན་དུ་འདོད་པ
ketukamyatā|རྒྱལ་མཚན་དུ་འདོད་པ
cittassa|སེམས་ཀྱི
""")


def listing(c):
    words, out, i, lead = c.split(), [], 0, ""
    if c.startswith(("yo evarūpo ", "yā evarūpā ", "yaṃ evarūpaṃ ")):
        lead, i = "འདི་ལྟ་བུའི་", 2
    elif words[0] in ("yo", "yā", "yaṃ"):
        i = 1
    opened = i > 0
    while i < len(words):
        for n in (2, 1):
            key = " ".join(words[i:i + n])
            if i + n <= len(words) and key in SYN:
                out.append(SYN[key])
                i += n
                break
        else:
            return None
    if not out:
        return None
    return lead + "། ".join(out) + ("་གང་ཡིན་པ" if opened and not lead and len(out) > 1 else "")


def translate(c):
    return X.get(c) or listing(c)

# ---- the first part of the chapter ----
X.update(table("""
tīṇi kusalamūlāni|དགེ་བའི་རྩ་བ་གསུམ
taṃsampayutto vedanākkhandho|དེ་དང་མཚུངས་པར་ལྡན་པའི་ཚོར་བའི་ཕུང་པོ
taṃsampayutto saññākkhandho|དེ་དང་མཚུངས་པར་ལྡན་པའི་འདུ་ཤེས་ཀྱི་ཕུང་པོ
taṃsamuṭṭhānaṃ kāyakammaṃ|དེ་ལས་ཀུན་ཏུ་བྱུང་བའི་ལུས་ཀྱི་ལས
vacīkammaṃ|ངག་གི་ལས
manokammaṃ|ཡིད་ཀྱི་ལས
tīṇi akusalamūlāni|མི་དགེ་བའི་རྩ་བ་གསུམ
tadekaṭṭhā ca kilesā|དེ་དང་གནས་གཅིག་པའི་ཉོན་མོངས་པ་རྣམས་དང
kusalākusalānaṃ dhammānaṃ vipākā kāmāvacarā|དགེ་བ་དང་མི་དགེ་བའི་ཆོས་རྣམས་ཀྱི་རྣམ་པར་སྨིན་པ་འདོད་པ་ན་སྤྱོད་པ
rūpāvacarā|གཟུགས་ན་སྤྱོད་པ
arūpāvacarā|གཟུགས་མེད་པ་ན་སྤྱོད་པ
apariyāpannā|ཁོངས་སུ་མ་གཏོགས་པ
sukhabhūmiyaṃ kāmāvacare|བདེ་བའི་ས་འདོད་པ་ན་སྤྱོད་པ
rūpāvacare|གཟུགས་ན་སྤྱོད་པ
apariyāpanne|ཁོངས་སུ་མ་གཏོགས་པ
sukhaṃ vedanaṃ ṭhapetvā|བདེ་བའི་ཚོར་བ་བཞག་ནས
dukkhabhūmiyaṃ kāmāvacare|སྡུག་བསྔལ་གྱི་ས་འདོད་པ་ན་སྤྱོད་པ
dukkhaṃ vedanaṃ ṭhapetvā|སྡུག་བསྔལ་གྱི་ཚོར་བ་བཞག་ནས
adukkhamasukhabhūmiyaṃ kāmāvacare|སྡུག་བསྔལ་ཡང་མ་ཡིན་བདེ་བ་ཡང་མ་ཡིན་པའི་ས་འདོད་པ་ན་སྤྱོད་པ
arūpāvacare|གཟུགས་མེད་པ་ན་སྤྱོད་པ
adukkhamasukhaṃ vedanaṃ ṭhapetvā|སྡུག་བསྔལ་ཡང་མ་ཡིན་བདེ་བ་ཡང་མ་ཡིན་པའི་ཚོར་བ་བཞག་ནས
kusalākusalā dhammā kāmāvacarā|དགེ་བ་དང་མི་དགེ་བའི་ཆོས་འདོད་པ་ན་སྤྱོད་པ
sāsavā kusalākusalānaṃ dhammānaṃ vipākā kāmāvacarā|ཟག་པ་དང་བཅས་པའི་དགེ་བ་དང་མི་དགེ་བའི་ཆོས་རྣམས་ཀྱི་རྣམ་པར་སྨིན་པ་འདོད་པ་ན་སྤྱོད་པ
yañca rūpaṃ kammassa katattā|ལས་བྱས་པའི་ཕྱིར་བྱུང་བའི་གཟུགས་གང་ཡིན་པ
sāsavā kusalākusalā dhammā kāmāvacarā|ཟག་པ་དང་བཅས་པའི་དགེ་བ་དང་མི་དགེ་བའི་ཆོས་འདོད་པ་ན་སྤྱོད་པ
yañca rūpaṃ na kammassa katattā|ལས་བྱས་པའི་ཕྱིར་བྱུང་བ་མ་ཡིན་པའི་གཟུགས་གང་ཡིན་པ
apariyāpannā maggā ca|ཁོངས་སུ་མ་གཏོགས་པའི་ལམ་རྣམས་དང
maggaphalāni ca|ལམ་གྱི་འབྲས་བུ་རྣམས་དང
sāsavā kusalābyākatā dhammā kāmāvacarā|ཟག་པ་དང་བཅས་པའི་དགེ་བ་དང་ལུང་དུ་མ་བསྟན་པའི་ཆོས་འདོད་པ་ན་སྤྱོད་པ
rūpakkhandho|གཟུགས་ཀྱི་ཕུང་པོ
savitakkasavicārabhūmiyaṃ kāmāvacare|རྟོག་པ་དང་དཔྱོད་པ་དང་བཅས་པའི་ས་འདོད་པ་ན་སྤྱོད་པ
vitakkavicāre ṭhapetvā|རྟོག་པ་དང་དཔྱོད་པ་བཞག་ནས
avitakkavicāramattabhūmiyaṃ rūpāvacare|རྟོག་པ་མེད་ལ་དཔྱོད་པ་ཙམ་གྱི་ས་གཟུགས་ན་སྤྱོད་པ
vicāraṃ ṭhapetvā|དཔྱོད་པ་བཞག་ནས
avitakkaavicārabhūmiyaṃ kāmāvacare|རྟོག་པ་མེད་ཅིང་དཔྱོད་པ་མེད་པའི་ས་འདོད་པ་ན་སྤྱོད་པ
pītibhūmiyaṃ kāmāvacare|དགའ་བའི་ས་འདོད་པ་ན་སྤྱོད་པ
pītiṃ ṭhapetvā|དགའ་བ་བཞག་ནས
sukhaṃ ṭhapetvā|བདེ་བ་བཞག་ནས
upekkhābhūmiyaṃ kāmāvacare|བཏང་སྙོམས་ཀྱི་ས་འདོད་པ་ན་སྤྱོད་པ
upekkhaṃ ṭhapetvā|བཏང་སྙོམས་བཞག་ནས
tīṇi saṃyojanāni|ཀུན་ཏུ་སྦྱོར་བ་གསུམ
idha assutavā puthujjano ariyānaṃ adassāvī ariyadhammassa akovido ariyadhamme avinīto sappurisānaṃ|འདི་ན་མ་ཐོས་པའི་སོ་སོའི་སྐྱེ་བོ་འཕགས་པ་རྣམས་མ་མཐོང་བ། འཕགས་པའི་ཆོས་ལ་མི་མཁས་པ། འཕགས་པའི་ཆོས་ལ་མ་དུལ་བ། སྐྱེས་བུ་དམ་པ་རྣམས
adassāvī sappurisadhammassa akovido sappurisadhamme avinīto rūpaṃ attato samanupassati|མ་མཐོང་བ། སྐྱེས་བུ་དམ་པའི་ཆོས་ལ་མི་མཁས་པ། སྐྱེས་བུ་དམ་པའི་ཆོས་ལ་མ་དུལ་བས་གཟུགས་ལ་བདག་ཏུ་རྗེས་སུ་ལྟ
rūpavantaṃ vā attānaṃ|བདག་གཟུགས་དང་ལྡན་པའམ
attani vā rūpaṃ|བདག་ལ་གཟུགས་སམ
rūpasmiṃ vā attānaṃ|གཟུགས་ལ་བདག་ཏུ་ལྟ
vedanaṃ attato samanupassati|ཚོར་བ་ལ་བདག་ཏུ་རྗེས་སུ་ལྟ
vedanāvantaṃ vā attānaṃ|བདག་ཚོར་བ་དང་ལྡན་པའམ
attani vā vedanaṃ|བདག་ལ་ཚོར་བའམ
vedanāya vā attānaṃ|ཚོར་བ་ལ་བདག་ཏུ་ལྟ
saññaṃ attato samanupassati|འདུ་ཤེས་ལ་བདག་ཏུ་རྗེས་སུ་ལྟ
saññāvantaṃ vā attānaṃ|བདག་འདུ་ཤེས་དང་ལྡན་པའམ
attani vā saññaṃ|བདག་ལ་འདུ་ཤེས་སམ
saññāya vā attānaṃ|འདུ་ཤེས་ལ་བདག་ཏུ་ལྟ
saṅkhāre attato samanupassati|འདུ་བྱེད་རྣམས་ལ་བདག་ཏུ་རྗེས་སུ་ལྟ
saṅkhāravantaṃ vā attānaṃ|བདག་འདུ་བྱེད་དང་ལྡན་པའམ
attani vā saṅkhāre|བདག་ལ་འདུ་བྱེད་རྣམས་སམ
saṅkhāresu vā attānaṃ|འདུ་བྱེད་རྣམས་ལ་བདག་ཏུ་ལྟ
viññāṇaṃ attato samanupassati|རྣམ་པར་ཤེས་པ་ལ་བདག་ཏུ་རྗེས་སུ་ལྟ
viññāṇavantaṃ vā attānaṃ|བདག་རྣམ་པར་ཤེས་པ་དང་ལྡན་པའམ
attani vā viññāṇaṃ|བདག་ལ་རྣམ་པར་ཤེས་པའམ
viññāṇasmiṃ vā attānaṃ|རྣམ་པར་ཤེས་པ་ལ་བདག་ཏུ་ལྟ
satthari kaṅkhati vicikicchati|སྟོན་པ་ལ་སོམ་ཉི་ཟ་ཐེ་ཚོམ་བྱེད
dhamme kaṅkhati vicikicchati|ཆོས་ལ་སོམ་ཉི་ཟ་ཐེ་ཚོམ་བྱེད
saṅghe kaṅkhati vicikicchati|དགེ་འདུན་ལ་སོམ་ཉི་ཟ་ཐེ་ཚོམ་བྱེད
sikkhāya kaṅkhati vicikicchati|བསླབ་པ་ལ་སོམ་ཉི་ཟ་ཐེ་ཚོམ་བྱེད
pubbante kaṅkhati vicikicchati|སྔོན་གྱི་མཐའ་ལ་སོམ་ཉི་ཟ་ཐེ་ཚོམ་བྱེད
aparante kaṅkhati vicikicchati|ཕྱི་མའི་མཐའ་ལ་སོམ་ཉི་ཟ་ཐེ་ཚོམ་བྱེད
pubbantāparante kaṅkhati vicikicchati|སྔོན་དང་ཕྱི་མའི་མཐའ་ལ་སོམ་ཉི་ཟ་ཐེ་ཚོམ་བྱེད
idappaccayatā paṭiccasamuppannesu dhammesu kaṅkhati vicikicchati|རྐྱེན་ཉིད་འདི་དང་རྟེན་ཅིང་འབྲེལ་བར་བྱུང་བའི་ཆོས་རྣམས་ལ་སོམ་ཉི་ཟ་ཐེ་ཚོམ་བྱེད
ito bahiddhā samaṇabrāhmaṇānaṃ|འདི་ལས་ཕྱི་རོལ་གྱི་དགེ་སྦྱོང་དང་བྲམ་ཟེ་རྣམས་ཀྱི
sīlena suddhi|ཚུལ་ཁྲིམས་ཀྱིས་དག་པ
vatena suddhi|བརྟུལ་ཞུགས་ཀྱིས་དག་པ
sīlabbatena suddhī|ཚུལ་ཁྲིམས་དང་བརྟུལ་ཞུགས་ཀྱིས་དག་པ
ti yā evarūpā diṭṭhi|ཞེས་པའི་འདི་ལྟ་བུའི་ལྟ་བ
imāni tīṇi saṃyojanāni|འདི་དག་ནི་ཀུན་ཏུ་སྦྱོར་བ་གསུམ་མོ
taṃsamuṭṭhānaṃ kāyakammaṃ vacīkammaṃ manokammaṃ|དེ་ལས་ཀུན་ཏུ་བྱུང་བའི་ལུས་ཀྱི་ལས། ངག་གི་ལས། ཡིད་ཀྱི་ལས
avaseso lobho|ལྷག་མའི་ཆགས་པ
kusalābyākatā dhammā kāmāvacarā|དགེ་བ་དང་ལུང་དུ་མ་བསྟན་པའི་ཆོས་འདོད་པ་ན་སྤྱོད་པ
tadekaṭṭho lobho|དེ་དང་གནས་གཅིག་པའི་ཆགས་པ
te dhamme ṭhapetvā avasesā kusalākusalābyākatā dhammā kāmāvacarā|ཆོས་དེ་དག་བཞག་ནས་ལྷག་མའི་དགེ་བ་དང་མི་དགེ་བ་དང་ལུང་དུ་མ་བསྟན་པའི་ཆོས་འདོད་པ་ན་སྤྱོད་པ
cattāro maggā apariyāpannā|ཁོངས་སུ་མ་གཏོགས་པའི་ལམ་བཞི
heṭṭhimāni ca tīṇi sāmaññaphalāni|དགེ་སྦྱོང་གི་ཚུལ་གྱི་འབྲས་བུ་འོག་མ་གསུམ་དང
upariṭṭhimaṃ arahattaphalaṃ|གོང་མ་དགྲ་བཅོམ་པའི་འབྲས་བུ
te dhamme ṭhapetvā|ཆོས་དེ་དག་བཞག་ནས
avasesā kusalākusalābyākatā dhammā kāmāvacarā|ལྷག་མའི་དགེ་བ་དང་མི་དགེ་བ་དང་ལུང་དུ་མ་བསྟན་པའི་ཆོས་འདོད་པ་ན་སྤྱོད་པ
sabbeva kāmāvacarā kusalākusalābyākatā dhammā|འདོད་པ་ན་སྤྱོད་པའི་དགེ་བ་དང་མི་དགེ་བ་དང་ལུང་དུ་མ་བསྟན་པའི་ཆོས་ཐམས་ཅད
kusalābyākatā dhammā|དགེ་བ་དང་ལུང་དུ་མ་བསྟན་པའི་ཆོས
paritte dhamme ārabbha ye uppajjanti cittacetasikā dhammā|ཆུང་ངུའི་ཆོས་རྣམས་ལ་དམིགས་ནས་སྐྱེ་བའི་སེམས་དང་སེམས་ལས་བྱུང་བའི་ཆོས་གང་དག
mahaggate dhamme ārabbha ye uppajjanti cittacetasikā dhammā|རྒྱ་ཆེན་པོར་གྱུར་པའི་ཆོས་རྣམས་ལ་དམིགས་ནས་སྐྱེ་བའི་སེམས་དང་སེམས་ལས་བྱུང་བའི་ཆོས་གང་དག
appamāṇe dhamme ārabbha ye uppajjanti cittacetasikā dhammā|ཚད་མེད་པའི་ཆོས་རྣམས་ལ་དམིགས་ནས་སྐྱེ་བའི་སེམས་དང་སེམས་ལས་བྱུང་བའི་ཆོས་གང་དག
pañca kammāni ānantarikāni|མཚམས་མེད་པའི་ལས་ལྔ
yā ca micchādiṭṭhiniyatā|ལོག་པར་ལྟ་བ་ངེས་པ་གང་ཡིན་པ་དང
ariyamaggaṃ ārabbha ye uppajjanti cittacetasikā dhammā|འཕགས་པའི་ལམ་ལ་དམིགས་ནས་སྐྱེ་བའི་སེམས་དང་སེམས་ལས་བྱུང་བའི་ཆོས་གང་དག
ariyamaggasamaṅgissa maggaṅgāni ṭhapetvā|འཕགས་པའི་ལམ་དང་ལྡན་པའི་ལམ་གྱི་ཡན་ལག་རྣམས་བཞག་ནས
ariyamaggasamaṅgissa sammādiṭṭhi maggo ceva hetu ca|འཕགས་པའི་ལམ་དང་ལྡན་པའི་ཡང་དག་པའི་ལྟ་བ་ནི་ལམ་ཡང་ཡིན་རྒྱུ་ཡང་ཡིན
sammādiṭṭhiṃ ṭhapetvā|ཡང་དག་པའི་ལྟ་བ་བཞག་ནས
ariyamaggasamaṅgissa alobho|འཕགས་པའི་ལམ་དང་ལྡན་པའི་མ་ཆགས་པ
ariyamaggaṃ adhipatiṃ karitvā ye uppajjanti cittacetasikā dhammā|འཕགས་པའི་ལམ་བདག་པོར་བྱས་ནས་སྐྱེ་བའི་སེམས་དང་སེམས་ལས་བྱུང་བའི་ཆོས་གང་དག
ariyamaggasamaṅgissa vīmaṃsādhipateyyaṃ maggaṃ bhāvayantassa vīmaṃsaṃ ṭhapetvā|འཕགས་པའི་ལམ་དང་ལྡན་ཞིང་དཔྱོད་པའི་བདག་པོ་ཅན་གྱི་ལམ་སྒོམ་པའི་དཔྱོད་པ་བཞག་ནས
ye dhammā jātā bhūtā sañjātā nibbattā abhinibbattā pātubhūtā uppannā samuppannā uṭṭhitā|ཆོས་སྐྱེས་པ། གྱུར་པ། ཡང་དག་པར་སྐྱེས་པ། གྲུབ་པ། མངོན་པར་གྲུབ་པ། བྱུང་བ། འབྱུང་བ། ཡང་དག་པར་འབྱུང་བ། ལངས་པ་གང་དག
samuṭṭhitā uppannā uppannaṃsena saṅgahitā|ཡང་དག་པར་ལངས་པ། སྐྱེས་པ། སྐྱེས་པའི་ཆར་བསྡུས་པ
saṅkhārā|འདུ་བྱེད་རྣམས
ye dhammā ajātā abhūtā asañjātā anibbattā anabhinibbattā apātubhūtā anuppannā asamuppannā anuṭṭhitā|ཆོས་མ་སྐྱེས་པ། མ་གྱུར་པ། ཡང་དག་པར་མ་སྐྱེས་པ། མ་གྲུབ་པ། མངོན་པར་མ་གྲུབ་པ། མ་བྱུང་བ། མི་འབྱུང་བ། ཡང་དག་པར་མ་བྱུང་བ། མ་ལངས་པ་གང་དག
asamuṭṭhitā anuppannā anuppannaṃsena saṅgahitā|ཡང་དག་པར་མ་ལངས་པ། མ་སྐྱེས་པ། མ་སྐྱེས་པའི་ཆར་བསྡུས་པ
kusalākusalānaṃ dhammānaṃ avipakkavipākānaṃ vipākā kāmāvacarā|རྣམ་པར་སྨིན་པ་མ་སྨིན་པའི་དགེ་བ་དང་མི་དགེ་བའི་ཆོས་རྣམས་ཀྱི་རྣམ་པར་སྨིན་པ་འདོད་པ་ན་སྤྱོད་པ
yañca rūpaṃ kammassa katattā uppajjissati|ལས་བྱས་པའི་ཕྱིར་སྐྱེ་བར་འགྱུར་བའི་གཟུགས་གང་ཡིན་པ
ye dhammā atītā niruddhā vigatā vipariṇatā atthaṅgatā abbhatthaṅgatā uppajjitvā|ཆོས་འདས་པ། འགགས་པ། བྲལ་བ། རྣམ་པར་འགྱུར་བ། ནུབ་པ། རབ་ཏུ་ནུབ་པ། སྐྱེས་ནས
vigatā atītā atītaṃsena saṅgahitā|བྲལ་བ། འདས་པ། འདས་པའི་ཆར་བསྡུས་པ
asamuṭṭhitā anāgatā anāgataṃsena saṅgahitā|ཡང་དག་པར་མ་ལངས་པ། མ་འོངས་པ། མ་འོངས་པའི་ཆར་བསྡུས་པ
ye dhammā jātā bhūtā sañjātā nibbattā abhinibbattā pātubhūtā uppannā samuppannā uṭṭhitā samuṭṭhitā|ཆོས་སྐྱེས་པ། གྱུར་པ། ཡང་དག་པར་སྐྱེས་པ། གྲུབ་པ། མངོན་པར་གྲུབ་པ། བྱུང་བ། འབྱུང་བ། ཡང་དག་པར་འབྱུང་བ། ལངས་པ། ཡང་དག་པར་ལངས་པ་གང་དག
paccuppannā paccuppannaṃsena saṅgahitā|ད་ལྟར་བྱུང་བ། ད་ལྟར་བྱུང་བའི་ཆར་བསྡུས་པ
atīte dhamme ārabbha ye uppajjanti cittacetasikā dhammā|འདས་པའི་ཆོས་རྣམས་ལ་དམིགས་ནས་སྐྱེ་བའི་སེམས་དང་སེམས་ལས་བྱུང་བའི་ཆོས་གང་དག
anāgate dhamme ārabbha ye uppajjanti cittacetasikā dhammā|མ་འོངས་པའི་ཆོས་རྣམས་ལ་དམིགས་ནས་སྐྱེ་བའི་སེམས་དང་སེམས་ལས་བྱུང་བའི་ཆོས་གང་དག
paccuppanne dhamme ārabbha ye uppajjanti cittacetasikā dhammā|ད་ལྟར་བྱུང་བའི་ཆོས་རྣམས་ལ་དམིགས་ནས་སྐྱེ་བའི་སེམས་དང་སེམས་ལས་བྱུང་བའི་ཆོས་གང་དག
ye dhammā tesaṃ tesaṃ sattānaṃ ajjhattaṃ paccattaṃ niyatā pāṭipuggalikā upādiṇṇā|སེམས་ཅན་དེ་དང་དེ་དག་གི་ནང་དང་སོ་སོ་རང་ལ་ངེས་པ། གང་ཟག་སོ་སོའི། ཉེ་བར་བླངས་པའི་ཆོས་གང་དག
ye dhammā tesaṃ tesaṃ parasattānaṃ parapuggalānaṃ ajjhattaṃ paccattaṃ|སེམས་ཅན་གཞན་གང་ཟག་གཞན་དེ་དང་དེ་དག་གི་ནང་དང་སོ་སོ་རང་ལ་ཡོད་པའི་ཆོས་གང་དག
niyatā pāṭipuggalikā upādiṇṇā|ངེས་པ། གང་ཟག་སོ་སོའི། ཉེ་བར་བླངས་པ
tadubhayaṃ|དེ་གཉི་ག
ajjhatte dhamme ārabbha ye uppajjanti cittacetasikā dhammā|ནང་གི་ཆོས་རྣམས་ལ་དམིགས་ནས་སྐྱེ་བའི་སེམས་དང་སེམས་ལས་བྱུང་བའི་ཆོས་གང་དག
bahiddhā dhamme ārabbha ye uppajjanti cittacetasikā dhammā|ཕྱི་རོལ་གྱི་ཆོས་རྣམས་ལ་དམིགས་ནས་སྐྱེ་བའི་སེམས་དང་སེམས་ལས་བྱུང་བའི་ཆོས་གང་དག
ajjhattabahiddhā dhamme ārabbha|ཕྱི་ནང་གི་ཆོས་རྣམས་ལ་དམིགས་ནས
ye uppajjanti cittacetasikā dhammā|སྐྱེ་བའི་སེམས་དང་སེམས་ལས་བྱུང་བའི་ཆོས་གང་དག
yañca rūpaṃ anidassanaṃ appaṭighaṃ dhammāyatanapariyāpannaṃ|བསྟན་དུ་མེད་ཅིང་ཐོགས་པ་མེད་པ་ཆོས་ཀྱི་སྐྱེ་མཆེད་དུ་གཏོགས་པའི་གཟུགས་གང་ཡིན་པ
tayo kusalahetū|དགེ་བའི་རྒྱུ་གསུམ
tayo akusalahetū|མི་དགེ་བའི་རྒྱུ་གསུམ
tayo abyākatahetū|ལུང་དུ་མ་བསྟན་པའི་རྒྱུ་གསུམ
nava kāmāvacarahetū cha rūpāvacarahetū|འདོད་པ་ན་སྤྱོད་པའི་རྒྱུ་དགུ། གཟུགས་ན་སྤྱོད་པའི་རྒྱུ་དྲུག
cha arūpāvacarahetū|གཟུགས་མེད་པ་ན་སྤྱོད་པའི་རྒྱུ་དྲུག
cha apariyāpannahetū|ཁོངས་སུ་མ་གཏོགས་པའི་རྒྱུ་དྲུག
tattha katame tayo kusalahetū|དེ་ལ་དགེ་བའི་རྒྱུ་གསུམ་གང་ཞེ་ན
dukkhe ñāṇaṃ|སྡུག་བསྔལ་ཤེས་པ
dukkhasamudaye ñāṇaṃ|སྡུག་བསྔལ་ཀུན་འབྱུང་ཤེས་པ
dukkhanirodhe ñāṇaṃ|སྡུག་བསྔལ་འགོག་པ་ཤེས་པ
dukkhanirodhagāminiyā paṭipadāya ñāṇaṃ|སྡུག་བསྔལ་འགོག་པར་འགྲོ་བའི་ལམ་ཤེས་པ
pubbante ñāṇaṃ|སྔོན་གྱི་མཐའ་ཤེས་པ
aparante ñāṇaṃ|ཕྱི་མའི་མཐའ་ཤེས་པ
pubbantāparante ñāṇaṃ|སྔོན་དང་ཕྱི་མའི་མཐའ་ཤེས་པ
idappaccayatā paṭiccasamuppannesu dhammesu ñāṇaṃ|རྐྱེན་ཉིད་འདི་དང་རྟེན་ཅིང་འབྲེལ་བར་བྱུང་བའི་ཆོས་རྣམས་ཤེས་པ
ime tayo kusalahetū|འདི་དག་ནི་དགེ་བའི་རྒྱུ་གསུམ་མོ
tattha katame tayo akusalahetū|དེ་ལ་མི་དགེ་བའི་རྒྱུ་གསུམ་གང་ཞེ་ན
anatthaṃ me acarīti āghāto jāyati|བདག་ལ་གནོད་པ་བྱས་སོ་སྙམ་དུ་མནར་སེམས་སྐྱེ
anatthaṃ me caratīti āghāto jāyati|བདག་ལ་གནོད་པ་བྱེད་དོ་སྙམ་དུ་མནར་སེམས་སྐྱེ
anatthaṃ me carissatīti āghāto jāyati|བདག་ལ་གནོད་པ་བྱེད་པར་འགྱུར་རོ་སྙམ་དུ་མནར་སེམས་སྐྱེ
piyassa me manāpassa anatthaṃ acari|བདག་ལ་སྡུག་ཅིང་ཡིད་དུ་འོང་བ་ལ་གནོད་པ་བྱས
anatthaṃ carati|གནོད་པ་བྱེད
anatthaṃ carissatīti āghāto jāyati|གནོད་པ་བྱེད་པར་འགྱུར་རོ་སྙམ་དུ་མནར་སེམས་སྐྱེ
appiyassa me amanāpassa atthaṃ acari|བདག་ལ་མི་སྡུག་ཅིང་ཡིད་དུ་མི་འོང་བ་ལ་ཕན་པ་བྱས
atthaṃ carati|ཕན་པ་བྱེད
atthaṃ carissatīti āghāto jāyati|ཕན་པ་བྱེད་པར་འགྱུར་རོ་སྙམ་དུ་མནར་སེམས་སྐྱེ
aṭṭhāne vā pana āghāto jāyati|ཡང་ན་གནས་མ་ཡིན་པ་ལ་མནར་སེམས་སྐྱེ
dukkhe aññāṇaṃ|སྡུག་བསྔལ་མི་ཤེས་པ
dukkhasamudaye aññāṇaṃ|སྡུག་བསྔལ་ཀུན་འབྱུང་མི་ཤེས་པ
dukkhanirodhe aññāṇaṃ|སྡུག་བསྔལ་འགོག་པ་མི་ཤེས་པ
dukkhanirodhagāminiyā paṭipadāya aññāṇaṃ|སྡུག་བསྔལ་འགོག་པར་འགྲོ་བའི་ལམ་མི་ཤེས་པ
pubbante aññāṇaṃ|སྔོན་གྱི་མཐའ་མི་ཤེས་པ
aparante aññāṇaṃ|ཕྱི་མའི་མཐའ་མི་ཤེས་པ
pubbantāparante aññāṇaṃ|སྔོན་དང་ཕྱི་མའི་མཐའ་མི་ཤེས་པ
idappaccayatā paṭiccasamuppannesu dhammesu aññāṇaṃ|རྐྱེན་ཉིད་འདི་དང་རྟེན་ཅིང་འབྲེལ་བར་བྱུང་བའི་ཆོས་རྣམས་མི་ཤེས་པ
idappaccayatā paṭiccasamuppannesu dhammesu aññāṇaṃः|རྐྱེན་ཉིད་འདི་དང་རྟེན་ཅིང་འབྲེལ་བར་བྱུང་བའི་ཆོས་རྣམས་མི་ཤེས་པ
ime tayo akusalahetū|འདི་དག་ནི་མི་དགེ་བའི་རྒྱུ་གསུམ་མོ
tattha katame tayo abyākatahetū|དེ་ལ་ལུང་དུ་མ་བསྟན་པའི་རྒྱུ་གསུམ་གང་ཞེ་ན
kusalānaṃ vā dhammānaṃ vipākato kiriyābyākatesu vā dhammesu alobho adoso amoho|དགེ་བའི་ཆོས་རྣམས་ཀྱི་རྣམ་པར་སྨིན་པའམ་བྱ་བ་ལུང་དུ་མ་བསྟན་པའི་ཆོས་རྣམས་ལ་མ་ཆགས་པ། ཞེ་སྡང་མེད་པ། གཏི་མུག་མེད་པ
ime tayo abyākatahetū|འདི་དག་ནི་ལུང་དུ་མ་བསྟན་པའི་རྒྱུ་གསུམ་མོ
tattha katame nava kāmāvacarahetū|དེ་ལ་འདོད་པ་ན་སྤྱོད་པའི་རྒྱུ་དགུ་གང་ཞེ་ན
ime nava kāmāvacarahetū|འདི་དག་ནི་འདོད་པ་ན་སྤྱོད་པའི་རྒྱུ་དགུའོ
tattha katame cha rūpāvacarahetū|དེ་ལ་གཟུགས་ན་སྤྱོད་པའི་རྒྱུ་དྲུག་གང་ཞེ་ན
ime cha rūpāvacarahetū|འདི་དག་ནི་གཟུགས་ན་སྤྱོད་པའི་རྒྱུ་དྲུག་གོ
tattha katame cha arūpāvacarahetū|དེ་ལ་གཟུགས་མེད་པ་ན་སྤྱོད་པའི་རྒྱུ་དྲུག་གང་ཞེ་ན
ime cha arūpāvacarahetū|འདི་དག་ནི་གཟུགས་མེད་པ་ན་སྤྱོད་པའི་རྒྱུ་དྲུག་གོ
tattha katame cha apariyāpannahetū|དེ་ལ་ཁོངས་སུ་མ་གཏོགས་པའི་རྒྱུ་དྲུག་གང་ཞེ་ན
ime cha apariyāpannahetū|འདི་དག་ནི་ཁོངས་སུ་མ་གཏོགས་པའི་རྒྱུ་དྲུག་གོ
kusalānaṃ dhammānaṃ vipākato alobho adoso amoho|དགེ་བའི་ཆོས་རྣམས་ཀྱི་རྣམ་པར་སྨིན་པ་ལས་མ་ཆགས་པ། ཞེ་སྡང་མེད་པ། གཏི་མུག་མེད་པ
tehi dhammehi ye dhammā sahetukā vedanākkhandho|ཆོས་དེ་དག་གིས་རྒྱུ་དང་བཅས་པའི་ཆོས་གང་དག ཚོར་བའི་ཕུང་པོ
tehi dhammehi ye dhammā ahetukā vedanākkhandho|ཆོས་དེ་དག་གིས་རྒྱུ་མེད་པའི་ཆོས་གང་དག ཚོར་བའི་ཕུང་པོ
tehi dhammehi ye dhammā sampayuttā vedanākkhandho|ཆོས་དེ་དག་དང་མཚུངས་པར་ལྡན་པའི་ཆོས་གང་དག ཚོར་བའི་ཕུང་པོ
tehi dhammehi ye dhammā vippayuttā vedanākkhandho|ཆོས་དེ་དག་དང་མི་ལྡན་པའི་ཆོས་གང་དག ཚོར་བའི་ཕུང་པོ
lobho mohena hetu ceva sahetuko ca|ཆགས་པ་ནི་གཏི་མུག་གིས་རྒྱུ་ཡང་ཡིན་རྒྱུ་དང་བཅས་པ་ཡང་ཡིན
moho lobhena hetu ceva sahetuko ca|གཏི་མུག་ནི་ཆགས་པས་རྒྱུ་ཡང་ཡིན་རྒྱུ་དང་བཅས་པ་ཡང་ཡིན
doso mohena hetu ceva sahetuko ca|ཞེ་སྡང་ནི་གཏི་མུག་གིས་རྒྱུ་ཡང་ཡིན་རྒྱུ་དང་བཅས་པ་ཡང་ཡིན
moho dosena hetu ceva sahetuko ca|གཏི་མུག་ནི་ཞེ་སྡང་གིས་རྒྱུ་ཡང་ཡིན་རྒྱུ་དང་བཅས་པ་ཡང་ཡིན
te aññamaññaṃ hetū ceva sahetukā ca|དེ་དག་ཕན་ཚུན་རྒྱུ་ཡང་ཡིན་རྒྱུ་དང་བཅས་པ་ཡང་ཡིན
tehi dhammehi ye dhammā sahetukā te dhamme ṭhapetvā|ཆོས་དེ་དག་གིས་རྒྱུ་དང་བཅས་པའི་ཆོས་གང་དག ཆོས་དེ་དག་བཞག་ནས
lobho mohena hetu ceva hetusampayutto ca|ཆགས་པ་ནི་གཏི་མུག་གིས་རྒྱུ་ཡང་ཡིན་རྒྱུ་དང་མཚུངས་པར་ལྡན་པ་ཡང་ཡིན
moho lobhena hetu ceva hetusampayutto ca|གཏི་མུག་ནི་ཆགས་པས་རྒྱུ་ཡང་ཡིན་རྒྱུ་དང་མཚུངས་པར་ལྡན་པ་ཡང་ཡིན
doso mohena hetu ceva hetusampayutto ca|ཞེ་སྡང་ནི་གཏི་མུག་གིས་རྒྱུ་ཡང་ཡིན་རྒྱུ་དང་མཚུངས་པར་ལྡན་པ་ཡང་ཡིན
moho dosena hetu ceva hetusampayutto ca|གཏི་མུག་ནི་ཞེ་སྡང་གིས་རྒྱུ་ཡང་ཡིན་རྒྱུ་དང་མཚུངས་པར་ལྡན་པ་ཡང་ཡིན
te aññamaññaṃ hetū ceva hetusampayuttā ca|དེ་དག་ཕན་ཚུན་རྒྱུ་ཡང་ཡིན་རྒྱུ་དང་མཚུངས་པར་ལྡན་པ་ཡང་ཡིན
tehi dhammehi ye dhammā sampayuttā te dhamme ṭhapetvā|ཆོས་དེ་དག་དང་མཚུངས་པར་ལྡན་པའི་ཆོས་གང་དག ཆོས་དེ་དག་བཞག་ནས
tehi dhammehi ye dhammā na hetū sahetukā vedanākkhandho|ཆོས་དེ་དག་གིས་རྒྱུ་མ་ཡིན་ལ་རྒྱུ་དང་བཅས་པའི་ཆོས་གང་དག ཚོར་བའི་ཕུང་པོ
tehi dhammehi ye dhammā na hetū ahetukā vedanākkhandho|ཆོས་དེ་དག་གིས་རྒྱུ་མ་ཡིན་ལ་རྒྱུ་མེད་པའི་ཆོས་གང་དག ཚོར་བའི་ཕུང་པོ
pañcakkhandhā|ཕུང་པོ་ལྔ
asaṅkhatā dhātu|འདུས་མ་བྱས་ཀྱི་ཁམས
yeva te dhammā sappaccayā|རྐྱེན་དང་བཅས་པའི་ཆོས་གང་དག་ཡིན་པ
teva te dhammā saṅkhatā|དེ་དག་ཉིད་འདུས་བྱས་ཀྱི་ཆོས་སོ
yo eva so dhammo appaccayo|རྐྱེན་མེད་པའི་ཆོས་གང་ཡིན་པ
so eva so dhammo asaṅkhato|དེ་ཉིད་འདུས་མ་བྱས་ཀྱི་ཆོས་སོ
cattāro ca mahābhūtā catunnañca mahābhūtānaṃ upādāya rūpaṃ|འབྱུང་བ་ཆེན་པོ་བཞི་དང་འབྱུང་བ་ཆེན་པོ་བཞི་རྒྱུར་བྱས་པའི་གཟུགས
sāsavā kusalākusalābyākatā dhammā kāmāvacarā|ཟག་པ་དང་བཅས་པའི་དགེ་བ་དང་མི་དགེ་བ་དང་ལུང་དུ་མ་བསྟན་པའི་ཆོས་འདོད་པ་ན་སྤྱོད་པ
kenaci na viññeyyā|འགའ་ཞིག་གིས་རྣམ་པར་ཤེས་པར་མི་བྱ་བ
"""))
_SENSE = {"cakkhu": "མིག", "sota": "རྣ་བའི", "ghāna": "སྣའི", "jivhā": "ལྕེའི", "kāya": "ལུས་ཀྱི"}
_SENSE = {"cakkhu": "མིག་གི", "sota": "རྣ་བའི", "ghāna": "སྣའི", "jivhā": "ལྕེའི", "kāya": "ལུས་ཀྱི"}
for a, ga in _SENSE.items():
    know = f"{ga}་རྣམ་ཤེས་ཀྱིས་ཤེས་བྱ"
    X[f"ye te dhammā {a}viññeyyā"] = f"ཆོས་གང་དག་{know}་ཡིན་པ"
    X[f"na te dhammā {a}viññeyyā"] = f"ཆོས་དེ་དག་{know}་མ་ཡིན"
    X[f"ye vā pana te dhammā {a}viññeyyā"] = f"ཡང་ན་ཆོས་གང་དག་{know}་ཡིན་པ"
    for b, gb in _SENSE.items():
        X[f"ye vā pana te dhammā {a}viññeyyā na te dhammā {b}viññeyyā"] = (
            f"ཡང་ན་ཆོས་གང་དག་{know}་ཡིན་པའི་ཆོས་དེ་དག་{gb}་རྣམ་ཤེས་ཀྱིས་ཤེས་བྱ་མ་ཡིན")
X.update(table("""
cattāro āsavā|ཟག་པ་བཞི
sassato lokoti vā|འཇིག་རྟེན་རྟག་གོ་ཞེས་པའམ
asassato lokoti vā|འཇིག་རྟེན་མི་རྟག་གོ་ཞེས་པའམ
antavā lokoti vā|འཇིག་རྟེན་མཐའ་དང་ལྡན་ནོ་ཞེས་པའམ
anantavā lokoti vā|འཇིག་རྟེན་མཐའ་མེད་དོ་ཞེས་པའམ
taṃ jīvaṃ taṃ sarīranti vā|སྲོག་དེ་ཉིད་ལུས་དེ་ཉིད་དོ་ཞེས་པའམ
aññaṃ jīvaṃ aññaṃ sarīranti vā|སྲོག་ཀྱང་གཞན་ལུས་ཀྱང་གཞན་ནོ་ཞེས་པའམ
hoti tathāgato paraṃ maraṇāti vā|དེ་བཞིན་གཤེགས་པ་ཤི་བའི་འོག་ཏུ་ཡོད་དོ་ཞེས་པའམ
na hoti tathāgato paraṃ maraṇāti vā|དེ་བཞིན་གཤེགས་པ་ཤི་བའི་འོག་ཏུ་མེད་དོ་ཞེས་པའམ
hoti ca na ca hoti tathāgato paraṃ maraṇāti vā|དེ་བཞིན་གཤེགས་པ་ཤི་བའི་འོག་ཏུ་ཡོད་ཀྱང་ཡོད་མེད་ཀྱང་མེད་དོ་ཞེས་པའམ
neva hoti na na hoti tathāgato paraṃ maraṇāti vā|དེ་བཞིན་གཤེགས་པ་ཤི་བའི་འོག་ཏུ་ཡོད་པ་ཡང་མིན་མེད་པ་ཡང་མིན་ནོ་ཞེས་པའམ
sabbāpi micchādiṭṭhi diṭṭhāsavo|ལོག་པར་ལྟ་བ་ཐམས་ཅད་ཀྱང་ལྟ་བའི་ཟག་པའོ
apariyāpannā vedanākkhandho|ཁོངས་སུ་མ་གཏོགས་པའི་ཚོར་བའི་ཕུང་པོ
sabbañca rūpaṃ asaṅkhatā ca dhātu|གཟུགས་ཐམས་ཅད་དང་འདུས་མ་བྱས་ཀྱི་ཁམས
kusalākusalābyākatā dhammā kāmāvacarā|དགེ་བ་དང་མི་དགེ་བ་དང་ལུང་དུ་མ་བསྟན་པའི་ཆོས་འདོད་པ་ན་སྤྱོད་པ
apariyāpannā maggā ca maggaphalāni ca|ཁོངས་སུ་མ་གཏོགས་པའི་ལམ་རྣམས་དང་ལམ་གྱི་འབྲས་བུ་རྣམས
teyeva āsavā āsavā ceva sāsavā ca|ཟག་པ་དེ་དག་ཉིད་ཟག་པ་ཡང་ཡིན་ཟག་པ་དང་བཅས་པ་ཡང་ཡིན
tehi dhammehi ye dhammā sāsavā|ཆོས་དེ་དག་གིས་ཟག་པ་དང་བཅས་པའི་ཆོས་གང་དག
te dhamme ṭhapetvā avasesā sāsavā kusalākusalābyākatā dhammā|ཆོས་དེ་དག་བཞག་ནས་ལྷག་མའི་ཟག་པ་དང་བཅས་པའི་དགེ་བ་དང་མི་དགེ་བ་དང་ལུང་དུ་མ་བསྟན་པའི་ཆོས
kāmāvacarā|འདོད་པ་ན་སྤྱོད་པ
tehi dhammehi ye dhammā sampayuttā|ཆོས་དེ་དག་དང་མཚུངས་པར་ལྡན་པའི་ཆོས་གང་དག
te dhamme ṭhapetvā vedanākkhandho|ཆོས་དེ་དག་བཞག་ནས་ཚོར་བའི་ཕུང་པོ
tehi dhammehi ye dhammā vippayuttā sāsavā kusalākusalābyākatā dhammā kāmāvacarā|ཆོས་དེ་དག་དང་མི་ལྡན་པའི་ཆོས་གང་དག་ཟག་པ་དང་བཅས་པའི་དགེ་བ་དང་མི་དགེ་བ་དང་ལུང་དུ་མ་བསྟན་པ་འདོད་པ་ན་སྤྱོད་པ
nikkhepakaṇḍe paṭhamabhāṇavāro|བསྡུ་བའི་ལེའུའི་བམ་པོ་དང་པོའོ
dasa saṃyojanāni|ཀུན་ཏུ་སྦྱོར་བ་བཅུ
seyyohamasmīti māno|ང་མཆོག་གོ་སྙམ་པའི་ང་རྒྱལ
sadisohamasmīti māno|ང་མཉམ་མོ་སྙམ་པའི་ང་རྒྱལ
hīnohamasmīti māno|ང་དམན་ནོ་སྙམ་པའི་ང་རྒྱལ
"""))
_ASAVA = {"kām": "འདོད་པ", "bhav": "སྲིད་པ", "diṭṭh": "ལྟ་བ", "avijj": "མ་རིག་པ"}
_NOM = {"kām": "kāmāsavo", "bhav": "bhavāsavo", "diṭṭh": "diṭṭhāsavo", "avijj": "avijjāsavo"}
_INS = {"kām": "kāmāsavena", "bhav": "bhavāsavena", "diṭṭh": "diṭṭhāsavena", "avijj": "avijjāsavena"}
for a in _ASAVA:
    for b in _ASAVA:
        if a != b:
            X[f"{_NOM[a]} {_INS[b]} āsavo ceva āsavasampayutto ca"] = (
                f"{_ASAVA[a]}འི་ཟག་པ་ནི་{_ASAVA[b]}འི་ཟག་པས་ཟག་པ་ཡང་ཡིན་ཟག་པ་དང་མཚུངས་པར་ལྡན་པ་ཡང་ཡིན")

# ---- fetters, ties, hindrances, graspings and defilements joined in pairs ----
def _pairs(names, instr, forms, what):
    for a, av in names.items():
        for b, bv in instr.items():
            for form in forms:
                X[f"{a} {b} {form}"] = f"{av}་ནི་{bv}ས་{what}་ཡང་ཡིན་{what}་དང་མཚུངས་པར་ལྡན་པ་ཡང་ཡིན"


_SAN = {"kāmarāga": "འདོད་ཆགས་ཀྱི་ཀུན་སྦྱོར", "paṭigha": "ཁོང་ཁྲོའི་ཀུན་སྦྱོར", "māna": "ང་རྒྱལ་གྱི་ཀུན་སྦྱོར",
        "diṭṭhi": "ལྟ་བའི་ཀུན་སྦྱོར", "vicikicchā": "ཐེ་ཚོམ་གྱི་ཀུན་སྦྱོར", "sīlabbataparāmāsa": "ཚུལ་བརྟུལ་མཆོག་འཛིན་གྱི་ཀུན་སྦྱོར",
        "bhavarāga": "སྲིད་འདོད་ཀྱི་ཀུན་སྦྱོར", "issā": "ཕྲག་དོག་གི་ཀུན་སྦྱོར", "macchariya": "སེར་སྣའི་ཀུན་སྦྱོར", "avijjā": "མ་རིག་པའི་ཀུན་སྦྱོར"}
_pairs({k + "saṃyojanaṃ": v for k, v in _SAN.items()}, {k + "saṃyojanena": v + "་གྱི" for k, v in _SAN.items()},
       ["saṃyojanañceva saṃyojanasampayuttañca"], "ཀུན་སྦྱོར")
_NIV = {"kāmacchanda": "འདོད་འདུན་སྒྲིབ་པ", "byāpāda": "གནོད་སེམས་སྒྲིབ་པ", "thinamiddha": "རྨུགས་གཉིད་སྒྲིབ་པ",
        "uddhacca": "རྒོད་པའི་སྒྲིབ་པ", "kukkucca": "འགྱོད་པའི་སྒྲིབ་པ", "vicikicchā": "ཐེ་ཚོམ་སྒྲིབ་པ", "avijjā": "མ་རིག་སྒྲིབ་པ"}
_pairs({k + "nīvaraṇaṃ": v for k, v in _NIV.items()}, {k + "nīvaraṇena": v + "་འདི" for k, v in _NIV.items()},
       ["nīvaraṇañceva nīvaraṇasampayuttañca"], "སྒྲིབ་པ")
_GAN = {"abhijjhākāyagantho": "བརྣབ་སེམས་ལུས་ཀྱི་མདུད་པ", "sīlabbataparāmāso kāyagantho": "ཚུལ་བརྟུལ་མཆོག་འཛིན་ལུས་ཀྱི་མདུད་པ",
        "idaṃsaccābhiniveso kāyagantho": "འདི་ཁོ་ན་བདེན་ཞེས་མངོན་པར་ཞེན་པ་ལུས་ཀྱི་མདུད་པ"}
_pairs(_GAN, {"abhijjhākāyaganthena": "བརྣབ་སེམས་ལུས་མདུད་ཀྱི", "sīlabbataparāmāsena kāyaganthena": "ཚུལ་བརྟུལ་མཆོག་འཛིན་ལུས་མདུད་ཀྱི",
              "idaṃsaccābhinivesena kāyaganthena": "བདེན་ཞེན་ལུས་མདུད་ཀྱི"},
       ["gantho ceva ganthasampayutto ca"], "མདུད་པ")
_UP = {"kāmupādān": "འདོད་པའི་ཉེ་ལེན", "diṭṭhupādān": "ལྟ་བའི་ཉེ་ལེན", "sīlabbatupādān": "ཚུལ་བརྟུལ་གྱི་ཉེ་ལེན",
       "attavādupādān": "བདག་ཏུ་སྨྲ་བའི་ཉེ་ལེན"}
_pairs({k + "aṃ": v for k, v in _UP.items()}, {k + "ena": v + "་གྱི" for k, v in _UP.items()},
       ["upādānañceva upādānasampayuttañca"], "ཉེ་ལེན")
for k, v in _UP.items():
    X[f"{k}ena upādānañceva upādānasampayuttañca"] = f"{v}་གྱིས་ཉེ་ལེན་ཡང་ཡིན་ཉེ་ལེན་དང་མཚུངས་པར་ལྡན་པ་ཡང་ཡིན"

_KIL = {  # nominative, instrumental, Tibetan
    "lobho": ("lobhena", "ཆགས་པ"), "doso": ("dosena", "ཞེ་སྡང"), "moho": ("mohena", "གཏི་མུག"),
    "māno": ("mānena", "ང་རྒྱལ"), "diṭṭhi": ("diṭṭhiyā", "ལྟ་བ"), "vicikicchā": ("vicikicchāya", "ཐེ་ཚོམ"),
    "thinaṃ": ("thinena", "རྨུགས་པ"), "uddhaccaṃ": ("uddhaccena", "རྒོད་པ"),
    "ahirikaṃ": ("ahirikena", "ངོ་ཚ་མེད་པ"), "anottappaṃ": ("anottappena", "ཁྲེལ་མེད་པ")}
_pairs({k: v[1] for k, v in _KIL.items()}, {v[0]: v[1] + "་འདི" for v in _KIL.values()},
       ["kileso ceva kilesasampayutto ca", "kileso ceva kilesasampayuttā ca", "kileso ceva kilesasampayuttañca"], "ཉོན་མོངས")

# ---- planes ----
_PL = {"kāmāvacare": "འདོད་པ་ན་སྤྱོད་པ", "rūpāvacare": "གཟུགས་ན་སྤྱོད་པ", "arūpāvacare": "གཟུགས་མེད་པ་ན་སྤྱོད་པ",
       "apariyāpanne": "ཁོངས་སུ་མ་གཏོགས་པ"}
for pre, bo in [("savitakka", "རྟོག་པ་དང་བཅས་པའི་ས"), ("avitakka", "རྟོག་པ་མེད་པའི་ས"), ("savicāra", "དཔྱོད་པ་དང་བཅས་པའི་ས"),
                ("avicāra", "དཔྱོད་པ་མེད་པའི་ས"), ("sappītika", "དགའ་བ་དང་བཅས་པའི་ས"), ("appītika", "དགའ་བ་མེད་པའི་ས"),
                ("pīti", "དགའ་བའི་ས"), ("na pīti", "དགའ་བའི་མིན་པའི་ས"), ("sukha", "བདེ་བའི་ས"), ("na sukha", "བདེ་བའི་མིན་པའི་ས"),
                ("upekkhā", "བཏང་སྙོམས་ཀྱི་ས"), ("na upekkhā", "བཏང་སྙོམས་ཀྱི་མིན་པའི་ས")]:
    for places in (["kāmāvacare", "rūpāvacare", "apariyāpanne"], list(_PL)):
        X[f"{pre}bhūmiyaṃ " + " ".join(places)] = bo + "། " + "། ".join(_PL[p] for p in places)

SYN.update(table("""
issā|ཕྲག་དོག
issāyanā|ཕྲག་དོག་བྱེད་པ
issāyitattaṃ|ཕྲག་དོག་ཏུ་གྱུར་པ་ཉིད
usūyā|མི་བཟོད་པ
usūyanā|མི་བཟོད་པར་བྱེད་པ
usūyitattaṃ|མི་བཟོད་པར་གྱུར་པ་ཉིད
maccheraṃ|སེར་སྣ
maccharāyanā|སེར་སྣ་བྱེད་པ
maccharāyitattaṃ|སེར་སྣར་གྱུར་པ་ཉིད
vevicchaṃ|འདོད་རྔམ
kadariyaṃ|འཛུངས་པ
kaṭukañcukatā|འཁུམས་པ་ཉིད
aggahitattaṃ cittassa|སེམས་ཀྱི་དམ་འཛིན་ཉིད
patiṭṭhāho|གནས་འཛིན
akallatā|མི་རུང་བ
akammaññatā|ལས་སུ་མི་རུང་བ
olīyanā|ཞུམ་པ
sallīyanā|ཀུན་ཏུ་ཞུམ་པ
līnaṃ|ཞུམ་པ་ཉིད
līyanā|ཞུམ་པར་བྱེད་པ
līyitattaṃ|ཞུམ་པར་གྱུར་པ་ཉིད
thinaṃ|རྨུགས་པ
thiyanā|རྨུགས་པར་བྱེད་པ
thiyitattaṃ cittassa|སེམས་ཀྱི་རྨུགས་པར་གྱུར་པ་ཉིད
thiyitattaṃ|རྨུགས་པར་གྱུར་པ་ཉིད
onāho|གཡོགས་པ
pariyonāho|ཡོངས་སུ་གཡོགས་པ
antosamorodho|ནང་དུ་འགགས་པ
middhaṃ|གཉིད
soppaṃ|རྨི་བ
pacalāyikā|མགོ་འགུལ་བའི་གཉིད
supanā|ཉལ་བ
supitattaṃ|གཉིད་ལོག་པ་ཉིད
uddhaccaṃ|རྒོད་པ
avūpasamo|རབ་ཏུ་མ་ཞི་བ
cetaso vikkhepo|སེམས་ཀྱི་རྣམ་པར་གཡེང་བ
bhantattaṃ cittassa|སེམས་འཁྲུལ་པ་ཉིད
kukkuccaṃ|འགྱོད་པ
kukkuccāyanā|འགྱོད་པར་བྱེད་པ
kukkuccāyitattaṃ|འགྱོད་པར་གྱུར་པ་ཉིད
cetaso vippaṭisāro|སེམས་ཀྱི་ཡིད་ལ་གཅགས་པ
manovilekho|ཡིད་ལ་བརྐོས་པ
""")
)
for k, v in table("""
abhijjhā kāyagantho|བརྣབ་སེམས་ལུས་ཀྱི་མདུད་པ
byāpādo kāyagantho|གནོད་སེམས་ལུས་ཀྱི་མདུད་པ
sīlabbataparāmāso kāyagantho|ཚུལ་བརྟུལ་མཆོག་འཛིན་ལུས་ཀྱི་མདུད་པ
idaṃsaccābhiniveso kāyagantho|འདི་ཁོ་ན་བདེན་ཞེས་མངོན་པར་ཞེན་པ་ལུས་ཀྱི་མདུད་པ
kāmacchandanīvaraṇaṃ|འདོད་པ་ལ་འདུན་པའི་སྒྲིབ་པ
byāpādanīvaraṇaṃ|གནོད་སེམས་ཀྱི་སྒྲིབ་པ
thinamiddhanīvaraṇaṃ|རྨུགས་པ་དང་གཉིད་ཀྱི་སྒྲིབ་པ
uddhaccakukkuccanīvaraṇaṃ|རྒོད་འགྱོད་ཀྱི་སྒྲིབ་པ
vicikicchānīvaraṇaṃ|ཐེ་ཚོམ་གྱི་སྒྲིབ་པ
avijjānīvaraṇaṃ|མ་རིག་པའི་སྒྲིབ་པ
thinaṃ|རྨུགས་པ
middhaṃ|གཉིད
uddhaccaṃ|རྒོད་པ
kukkuccaṃ|འགྱོད་པ
diṭṭhiparāmāso|ལྟ་བའི་ཡོངས་འཛིན
kāmupādānaṃ|འདོད་པའི་ཉེ་བར་ལེན་པ
diṭṭhupādānaṃ|ལྟ་བའི་ཉེ་བར་ལེན་པ
sīlabbatupādānaṃ|ཚུལ་ཁྲིམས་བརྟུལ་ཞུགས་ཀྱི་ཉེ་བར་ལེན་པ
attavādupādānaṃ|བདག་ཏུ་སྨྲ་བའི་ཉེ་བར་ལེན་པ
māno|ང་རྒྱལ
diṭṭhi|ལྟ་བ
ahirikaṃ|ངོ་ཚ་མེད་པ
anottappaṃ|ཁྲེལ་མེད་པ
""").items():
    NAME[k] = v
    X.setdefault(k, v)
    for w in ("katamo", "katamā", "katamaṃ"):
        X[f"tattha {w} {k}"] = f"དེ་ལ་{v}་གང་ཞེ་ན"
    for w in ("ayaṃ", "idaṃ"):
        X[f"{w} vuccati {k}"] = f"འདི་ནི་{v}་ཞེས་བྱའོ"
X["tattha katamaṃ ahirikaṃ"] = X["tattha katamaṃ ahirikaṃ"] = "དེ་ལ་ངོ་ཚ་མེད་པ་གང་ཞེ་ན"
X["tattha katamo idaṃsaccābhiniveso kāyagantho"] = X["tattha katamo idaṃsaccābhiniveso kāyagantho"]
X["ayaṃ vuccati idaṃsaccābhiniveso kāyagantho"] = X["ayaṃ vuccati idaṃsaccābhiniveso kāyagantho"]

X.update(table("""
māravisayo taṇhānadī taṇhājālaṃ taṇhāgaddulaṃ taṇhāsamuddo abhijjhā lobho akusalamūlaṃ|བདུད་ཀྱི་ཡུལ། སྲེད་པའི་ཆུ་ཀླུང། སྲེད་པའི་དྲྭ་བ། སྲེད་པའི་སྒྲོགས་ཐག སྲེད་པའི་རྒྱ་མཚོ། བརྣབ་སེམས། ཆགས་པ། མི་དགེ་བའི་རྩ་བ
ṭhapetvā sīlabbataparāmāsasaṃyojanaṃ sabbāpi micchādiṭṭhi diṭṭhisaṃyojanaṃ|ཚུལ་བརྟུལ་མཆོག་འཛིན་གྱི་ཀུན་སྦྱོར་བཞག་ནས་ལོག་པར་ལྟ་བ་ཐམས་ཅད་ལྟ་བའི་ཀུན་སྦྱོར
idappaccayatā paṭiccasamuppannesu dhammesu kaṅkhati vicikicchatiः|རྐྱེན་ཉིད་འདི་དང་རྟེན་ཅིང་འབྲེལ་བར་བྱུང་བའི་ཆོས་རྣམས་ལ་སོམ་ཉི་ཟ་ཐེ་ཚོམ་བྱེད
ito bahiddhā samaṇabrāhmaṇānaṃ sīlena suddhi vatena suddhi sīlabbatena suddhīti|འདི་ལས་ཕྱི་རོལ་གྱི་དགེ་སྦྱོང་དང་བྲམ་ཟེ་རྣམས་ཀྱི་ཚུལ་ཁྲིམས་ཀྱིས་དག་པ། བརྟུལ་ཞུགས་ཀྱིས་དག་པ། ཚུལ་ཁྲིམས་དང་བརྟུལ་ཞུགས་ཀྱིས་དག་པ་ཞེས་པ
yā paralābhasakkāragarukāramānanavandanapūjanāsu|གཞན་གྱི་རྙེད་པ་དང་བཀུར་སྟི་དང་གུས་པ་དང་རི་མོ་དང་ཕྱག་དང་མཆོད་པ་རྣམས་ལ
pañca macchariyāni|སེར་སྣ་ལྔ
āvāsamacchariyaṃ|གནས་ལ་སེར་སྣ
kulamacchariyaṃ|ཁྱིམ་ལ་སེར་སྣ
lābhamacchariyaṃ|རྙེད་པ་ལ་སེར་སྣ
vaṇṇamacchariyaṃ|བསྔགས་པ་ལ་སེར་སྣ
dhammamacchariyaṃ|ཆོས་ལ་སེར་སྣ
dukkhanirodhagāminiyā paṭipadāya|སྡུག་བསྔལ་འགོག་པར་འགྲོ་བའི་ལམ་ལ
tāneva saṃyojanāni saṃyojanā ceva saṃyojaniyā ca|ཀུན་སྦྱོར་དེ་དག་ཉིད་ཀུན་སྦྱོར་ཡང་ཡིན་ཀུན་སྦྱོར་འགྱུར་བ་ཡང་ཡིན
tehi dhammehi ye dhammā saṃyojaniyā|ཆོས་དེ་དག་གིས་ཀུན་སྦྱོར་འགྱུར་བའི་ཆོས་གང་དག
te dhamme ṭhapetvā avasesā sāsavā kusalākusalābyākatā dhammā kāmāvacarā|ཆོས་དེ་དག་བཞག་ནས་ལྷག་མའི་ཟག་བཅས་ཀྱི་དགེ་བ་དང་མི་དགེ་བ་དང་ལུང་དུ་མ་བསྟན་པའི་ཆོས་འདོད་པ་ན་སྤྱོད་པ
cattāro ganthā|མདུད་པ་བཞི
idaṃ saccābhiniveso kāyagantho|འདི་ཁོ་ན་བདེན་ཞེས་མངོན་པར་ཞེན་པ་ལུས་ཀྱི་མདུད་པ
tattha katamo idaṃsaccābhiniveso kāyagantho|དེ་ལ་འདི་ཁོ་ན་བདེན་ཞེས་མངོན་པར་ཞེན་པ་ལུས་ཀྱི་མདུད་པ་གང་ཞེ་ན
anatthaṃ me acarī ti āghāto jāyati|བདག་ལ་གནོད་པ་བྱས་སོ་སྙམ་དུ་མནར་སེམས་སྐྱེ
ito bahiddhā samaṇabrāhmaṇānaṃ sīlena suddhi|འདི་ལས་ཕྱི་རོལ་གྱི་དགེ་སྦྱོང་དང་བྲམ་ཟེ་རྣམས་ཀྱི་ཚུལ་ཁྲིམས་ཀྱིས་དག་པ
sīlabbatena suddhītiः|ཚུལ་ཁྲིམས་དང་བརྟུལ་ཞུགས་ཀྱིས་དག་པ་ཞེས་པ
sassato loko|འཇིག་རྟེན་རྟག་གོ
idameva saccaṃ moghamaññanti vā|འདི་ཁོ་ན་བདེན་གྱི་གཞན་ནི་བརྫུན་ནོ་ཞེས་པའམ
asassato loko|འཇིག་རྟེན་མི་རྟག་གོ
antavā loko|འཇིག་རྟེན་མཐའ་དང་ལྡན་ནོ
anantavā loko|འཇིག་རྟེན་མཐའ་མེད་དོ
taṃ jīvaṃ taṃ sarīraṃ|སྲོག་དེ་ཉིད་ལུས་དེ་ཉིད་དོ
aññaṃ jīvaṃ aññaṃ sarīraṃ|སྲོག་ཀྱང་གཞན་ལུས་ཀྱང་གཞན་ནོ
hoti tathāgato paraṃ maraṇā|དེ་བཞིན་གཤེགས་པ་ཤི་བའི་འོག་ཏུ་ཡོད
na hoti tathāgato paraṃ maraṇā|དེ་བཞིན་གཤེགས་པ་ཤི་བའི་འོག་ཏུ་མེད
hoti ca na ca hoti tathāgato paraṃ maraṇā|དེ་བཞིན་གཤེགས་པ་ཤི་བའི་འོག་ཏུ་ཡོད་ཀྱང་ཡོད་མེད་ཀྱང་མེད
neva hoti na na hoti tathāgato paraṃ maraṇā|དེ་བཞིན་གཤེགས་པ་ཤི་བའི་འོག་ཏུ་ཡོད་པ་ཡང་མིན་མེད་པ་ཡང་མིན
idameva saccaṃ moghamaññanti vāः|འདི་ཁོ་ན་བདེན་གྱི་གཞན་ནི་བརྫུན་ནོ་ཞེས་པའམ
ṭhapetvā sīlabbataparāmāsaṃ kāyaganthaṃ sabbāpi micchādiṭṭhi idaṃsaccābhiniveso kāyagantho|ཚུལ་བརྟུལ་མཆོག་འཛིན་ལུས་ཀྱི་མདུད་པ་བཞག་ནས་ལོག་ལྟ་ཐམས་ཅད་འདི་བདེན་མངོན་ཞེན་ལུས་ཀྱི་མདུད་པའོ
teva ganthā ganthā ceva ganthaniyā ca|མདུད་པ་དེ་དག་ཉིད་མདུད་པ་ཡང་ཡིན་མདུད་པར་འགྱུར་བ་ཡང་ཡིན
tehi dhammehi ye dhammā ganthaniyā|ཆོས་དེ་དག་གིས་མདུད་པར་འགྱུར་བའི་ཆོས་གང་དག
te dhamme ṭhapetvā avasesā sāsavā kusalākusalābyākatā|ཆོས་དེ་དག་བཞག་ནས་ལྷག་མའི་ཟག་བཅས་ཀྱི་དགེ་བ་དང་མི་དགེ་བ་དང་ལུང་དུ་མ་བསྟན་པ
dhammā kāmāvacarā|ཆོས་འདོད་པ་ན་སྤྱོད་པ
cattāro oghā|ཆུ་བོ་བཞི
cattāro yogā|སྦྱོར་བ་བཞི
cha nīvaraṇā|སྒྲིབ་པ་དྲུག
atthi thinaṃ|རྨུགས་པ་ཡང་ཡོད
atthi middhaṃ|གཉིད་ཀྱང་ཡོད
yā cittassa akallatā akammaññatā olīyanā sallīyanā līnaṃ|སེམས་ཀྱི་མི་རུང་བ། ལས་སུ་མི་རུང་བ། ཞུམ་པ། ཀུན་ཏུ་ཞུམ་པ། ཞུམ་པ་ཉིད་གང་ཡིན་པ
yā kāyassa akallatā akammaññatā onāho pariyonāho antosamorodho middhaṃ soppaṃ pacalāyikā soppaṃ supanā|ལུས་ཀྱི་མི་རུང་བ། ལས་སུ་མི་རུང་བ། གཡོགས་པ། ཡོངས་སུ་གཡོགས་པ། ནང་དུ་འགགས་པ། གཉིད། རྨི་བ། མགོ་འགུལ་བའི་གཉིད། རྨི་བ། ཉལ་བ་གང་ཡིན་པ
iti idañca thinaṃ|དེ་ལྟར་འདི་ནི་རྨུགས་པ་དང
idañca middhaṃ|འདི་ནི་གཉིད་དེ
atthi uddhaccaṃ|རྒོད་པ་ཡང་ཡོད
atthi kukkuccaṃ|འགྱོད་པ་ཡང་ཡོད
yaṃ cittassa uddhaccaṃ avūpasamo cetaso vikkhepo bhantattaṃ cittassa|སེམས་ཀྱི་རྒོད་པ། རབ་ཏུ་མ་ཞི་བ། སེམས་ཀྱི་རྣམ་པར་གཡེང་བ། སེམས་འཁྲུལ་པ་ཉིད་གང་ཡིན་པ
akappiye kappiyasaññitā|མི་རུང་བ་ལ་རུང་བའི་འདུ་ཤེས
kappiye akappiyasaññitā|རུང་བ་ལ་མི་རུང་བའི་འདུ་ཤེས
avajje vajjasaññitā|ཁ་ན་མ་ཐོ་བ་མེད་པ་ལ་ཁ་ན་མ་ཐོ་བའི་འདུ་ཤེས
vajje avajjasaññitā|ཁ་ན་མ་ཐོ་བ་ལ་ཁ་ན་མ་ཐོ་བ་མེད་པའི་འདུ་ཤེས
iti idañca uddhaccaṃ|དེ་ལྟར་འདི་ནི་རྒོད་པ་དང
idañca kukkuccaṃ|འདི་ནི་འགྱོད་པ་སྟེ
tāneva nīvaraṇāni nīvaraṇā ceva nīvaraṇiyā ca|སྒྲིབ་པ་དེ་དག་ཉིད་སྒྲིབ་པ་ཡང་ཡིན་སྒྲིབ་པར་འགྱུར་བ་ཡང་ཡིན
tehi dhammehi ye dhammā nīvaraṇiyā|ཆོས་དེ་དག་གིས་སྒྲིབ་པར་འགྱུར་བའི་ཆོས་གང་དག
tehi dhammehi ye dhammā vippayuttā sāsavā kusalābyākatā dhammā kāmāvacarā|ཆོས་དེ་དག་དང་མི་ལྡན་པའི་ཆོས་གང་དག་ཟག་བཅས་ཀྱི་དགེ་བ་དང་ལུང་དུ་མ་བསྟན་པའི་ཆོས་འདོད་པ་ན་སྤྱོད་པ
tattha katamo diṭṭhiparāmāso|དེ་ལ་ལྟ་བའི་ཡོངས་འཛིན་གང་ཞེ་ན
neva hoti na na hoti tathāgato paraṃ maraṇāti vāः|དེ་བཞིན་གཤེགས་པ་ཤི་བའི་འོག་ཏུ་ཡོད་པ་ཡང་མིན་མེད་པ་ཡང་མིན་ནོ་ཞེས་པའམ
sabbāpi micchādiṭṭhi diṭṭhiparāmāso|ལོག་པར་ལྟ་བ་ཐམས་ཅད་ཀྱང་ལྟ་བའི་ཡོངས་འཛིན་ནོ
sveva parāmāso parāmāso ceva parāmaṭṭho ca|ཡོངས་འཛིན་དེ་ཉིད་ཡོངས་འཛིན་ཡང་ཡིན་ཡོངས་སུ་བཟུང་བ་ཡང་ཡིན
tehi dhammehi ye dhammā parāmaṭṭhā|ཆོས་དེ་དག་གིས་ཡོངས་སུ་བཟུང་བའི་ཆོས་གང་དག
rūpāvacarā arūpāvacarā|གཟུགས་ན་སྤྱོད་པ། གཟུགས་མེད་པ་ན་སྤྱོད་པ
cittañca|སེམས་ཀྱང་ངོ
cittaṃ na vattabbaṃ|སེམས་ནི་བརྗོད་པར་མི་བྱ
cittena sampayuttantipi|སེམས་དང་མཚུངས་པར་ལྡན་ཞེས་པའང
cittena vippayuttantipi|སེམས་དང་མི་ལྡན་ཞེས་པའང
cittena saṃsaṭṭhantipi|སེམས་དང་འགྲོགས་ཞེས་པའང
cittena visaṃsaṭṭhantipi|སེམས་དང་མི་འགྲོགས་ཞེས་པའང
yaṃ vā panaññampi atthi|ཡང་ན་གཞན་གང་ཡོད་པ
rūpaṃ cittajaṃ cittahetukaṃ cittasamuṭṭhānaṃ rūpāyatanaṃ saddāyatanaṃ gandhāyatanaṃ rasāyatanaṃ phoṭṭhabbāyatanaṃ ākāsadhātu|སེམས་ལས་སྐྱེས་པ་སེམས་ཀྱི་རྒྱུ་ཅན་སེམས་ལས་ཀུན་ཏུ་བྱུང་བའི་གཟུགས། གཟུགས་ཀྱི་སྐྱེ་མཆེད། སྒྲའི་སྐྱེ་མཆེད། དྲིའི་སྐྱེ་མཆེད། རོའི་སྐྱེ་མཆེད། རེག་བྱའི་སྐྱེ་མཆེད། ནམ་མཁའི་ཁམས
avasesañca rūpaṃ|ལྷག་མའི་གཟུགས་ཀྱང་ངོ
cattāri upādānāni|ཉེ་བར་ལེན་པ་བཞི
natthi dinnaṃ|སྦྱིན་པ་མེད
natthi yiṭṭhaṃ|མཆོད་སྦྱིན་མེད
natthi hutaṃ|སྦྱིན་སྲེག་མེད
natthi sukatadukkaṭānaṃ kammānaṃ phalaṃ vipāko|ལེགས་པར་བྱས་པ་དང་ཉེས་པར་བྱས་པའི་ལས་རྣམས་ཀྱི་འབྲས་བུ་རྣམ་པར་སྨིན་པ་མེད
natthi ayaṃ loko|འཇིག་རྟེན་འདི་མེད
natthi paro loko|འཇིག་རྟེན་ཕ་རོལ་མེད
natthi mātā|མ་མེད
natthi pitā|ཕ་མེད
natthi sattā opapātikā|རྫུས་ཏེ་སྐྱེ་བའི་སེམས་ཅན་མེད
natthi loke samaṇabrāhmaṇā sammaggatā sammāpaṭipannā|འཇིག་རྟེན་ན་ཡང་དག་པར་སོང་ཞིང་ཡང་དག་པར་ཞུགས་པའི་དགེ་སྦྱོང་དང་བྲམ་ཟེ་མེད
ye imañca lokaṃ parañca lokaṃ sayaṃ abhiññā sacchikatvā pavedentīti|གང་དག་འཇིག་རྟེན་འདི་དང་འཇིག་རྟེན་ཕ་རོལ་རང་གི་མངོན་པར་ཤེས་པས་མངོན་སུམ་དུ་བྱས་ནས་རབ་ཏུ་སྟོན་པ་ཞེས་པ
ṭhapetvā sīlabbatupādānañca attavādupādānañca sabbāpi micchādiṭṭhi diṭṭhupādānaṃ|ཚུལ་བརྟུལ་གྱི་ཉེ་ལེན་དང་བདག་ཏུ་སྨྲ་བའི་ཉེ་ལེན་བཞག་ནས་ལོག་ལྟ་ཐམས་ཅད་ལྟ་བའི་ཉེ་བར་ལེན་པའོ
sīlabbatena suddhīti|ཚུལ་ཁྲིམས་དང་བརྟུལ་ཞུགས་ཀྱིས་དག་པ་ཞེས་པ
sappurisānaṃ adassāvī sappurisadhammassa akovido sappurisadhamme avinīto rūpaṃ attato samanupassati|སྐྱེས་བུ་དམ་པ་རྣམས་མ་མཐོང་བ། སྐྱེས་བུ་དམ་པའི་ཆོས་ལ་མི་མཁས་པ། སྐྱེས་བུ་དམ་པའི་ཆོས་ལ་མ་དུལ་བས་གཟུགས་ལ་བདག་ཏུ་རྗེས་སུ་ལྟ
idha assutavā puthujjano ariyānaṃ adassāvī ariyadhammassa akovido ariyadhamme avinīto|འདི་ན་མ་ཐོས་པའི་སོ་སོའི་སྐྱེ་བོ་འཕགས་པ་རྣམས་མ་མཐོང་བ། འཕགས་པའི་ཆོས་ལ་མི་མཁས་པ། འཕགས་པའི་ཆོས་ལ་མ་དུལ་བ
vedanaṃ|ཚོར་བ
saññaṃ|འདུ་ཤེས
saṅkhāre|འདུ་བྱེད་རྣམས
attani vā viññāṇaṃ viññāṇasmiṃ vā attānaṃ|བདག་ལ་རྣམ་པར་ཤེས་པའམ་རྣམ་པར་ཤེས་པ་ལ་བདག་ཏུ་ལྟ
tāneva upādānāni upādānā ceva upādāniyā ca|ཉེ་ལེན་དེ་དག་ཉིད་ཉེ་ལེན་ཡང་ཡིན་ཉེ་བར་ལེན་པར་འགྱུར་བ་ཡང་ཡིན
tehi dhammehi ye dhammā upādāniyā|ཆོས་དེ་དག་གིས་ཉེ་བར་ལེན་པར་འགྱུར་བའི་ཆོས་གང་དག
nikkhepakaṇḍe dutiyabhāṇavāro|བསྡུ་བའི་ལེའུའི་བམ་པོ་གཉིས་པའོ
dasa kilesavatthūni|ཉོན་མོངས་པའི་གཞི་བཅུ
thinaṃ|རྨུགས་པ
ahirīkaṃ|ངོ་ཚ་མེད་པ
sabbāpi micchādiṭṭhi diṭṭhi|ལོག་པར་ལྟ་བ་ཐམས་ཅད་ཀྱང་ལྟ་བའོ
saṅghe kaṅkhati vicikicchati sikkhāya kaṅkhati vicikicchati|དགེ་འདུན་ལ་སོམ་ཉི་ཟ་ཐེ་ཚོམ་བྱེད། བསླབ་པ་ལ་སོམ་ཉི་ཟ་ཐེ་ཚོམ་བྱེད
yaṃ na hirīyati hiriyitabbena|ངོ་ཚ་བར་བྱ་བ་ལ་ངོ་མི་ཚ་བ་གང་ཡིན་པ
na hirīyati pāpakānaṃ akusalānaṃ dhammānaṃ samāpattiyā|སྡིག་པ་མི་དགེ་བའི་ཆོས་རྣམས་ལ་སྙོམས་པར་འཇུག་པ་ལ་ངོ་མི་ཚ་བ
tattha katamaṃ ahirikaṃ|དེ་ལ་ངོ་ཚ་མེད་པ་གང་ཞེ་ན
idaṃ vuccati ahirikaṃ|འདི་ནི་ངོ་ཚ་མེད་པ་ཞེས་བྱའོ
yaṃ na ottappati ottappitabbena|ཁྲེལ་བར་བྱ་བ་ལ་མི་ཁྲེལ་བ་གང་ཡིན་པ
na ottappati pāpakānaṃ akusalānaṃ dhammānaṃ samāpattiyā|སྡིག་པ་མི་དགེ་བའི་ཆོས་རྣམས་ལ་སྙོམས་པར་འཇུག་པ་ལ་མི་ཁྲེལ་བ
teva kilesā kilesā ceva saṃkilesikā ca|ཉོན་མོངས་པ་དེ་དག་ཉིད་ཉོན་མོངས་ཡང་ཡིན་ཀུན་ནས་མནར་བར་འགྱུར་བ་ཡང་ཡིན
tehi dhammehi ye dhammā saṃkilesikā|ཆོས་དེ་དག་གིས་ཀུན་ནས་མནར་བར་འགྱུར་བའི་ཆོས་གང་དག
teva kilesā kilesā ceva saṃkiliṭṭhā ca|ཉོན་མོངས་པ་དེ་དག་ཉིད་ཉོན་མོངས་ཡང་ཡིན་ཀུན་ནས་མནར་མ་ཡང་ཡིན
tehi dhammehi ye dhammā saṃkiliṭṭhā|ཆོས་དེ་དག་གིས་ཀུན་ནས་མནར་མའི་ཆོས་གང་དག
tehi dhammehi ye dhammā sampayuttā te dhamme ṭhapetvā vedanākkhandho|ཆོས་དེ་དག་དང་མཚུངས་པར་ལྡན་པའི་ཆོས་གང་དག ཆོས་དེ་དག་བཞག་ནས་ཚོར་བའི་ཕུང་པོ
avaseso lobho doso moho|ལྷག་མའི་ཆགས་པ། ཞེ་སྡང། གཏི་མུག
vacīkammaṃ manokammaṃ|ངག་གི་ལས། ཡིད་ཀྱི་ལས
tadekaṭṭho lobho doso moho|དེ་དང་གནས་གཅིག་པའི་ཆགས་པ། ཞེ་སྡང། གཏི་མུག
vitakkaṃ ṭhapetvā|རྟོག་པ་བཞག་ནས
vitakko ca|རྟོག་པ་ཡང་ངོ
vicāro ca|དཔྱོད་པ་ཡང་ངོ
pīti ca|དགའ་བ་ཡང་ངོ
sukhañca|བདེ་བ་ཡང་ངོ
upekkhā ca|བཏང་སྙོམས་ཀྱང་ངོ
heṭṭhato avicinirayaṃ pariyantaṃ karitvā|འོག་ཏུ་མནར་མེད་པའི་དམྱལ་བ་མཐར་བྱས་ནས
uparito paranimmitavasavattī deve anto karitvā|སྟེང་དུ་གཞན་འཕྲུལ་དབང་བྱེད་ཀྱི་ལྷ་རྣམས་ནང་དུ་བྱས་ནས
yaṃ etasmiṃ antare etthāvacarā ettha pariyāpannā khandhadhātu āyatanā|བར་འདི་ན་འདིར་སྤྱོད་ཅིང་འདིར་གཏོགས་པའི་ཕུང་པོ་ཁམས་སྐྱེ་མཆེད་གང་ཡིན་པ
rūpaṃ vedanā saññā saṅkhārā viññāṇaṃ|གཟུགས། ཚོར་བ། འདུ་ཤེས། འདུ་བྱེད་རྣམས། རྣམ་པར་ཤེས་པ
heṭṭhato brahmalokaṃ pariyantaṃ karitvā|འོག་ཏུ་ཚངས་པའི་འཇིག་རྟེན་མཐར་བྱས་ནས
uparito akaniṭṭhe deve anto karitvā|སྟེང་དུ་འོག་མིན་གྱི་ལྷ་རྣམས་ནང་དུ་བྱས་ནས
yaṃ etasmiṃ antare etthāvacarā|བར་འདི་ན་འདིར་སྤྱོད་པ་གང་ཡིན་པ
ettha pariyāpannā samāpannassa vā upapannassa vā diṭṭhadhammasukhavihārissa vā cittacetasikā dhammā|འདིར་གཏོགས་པའི་སྙོམས་པར་ཞུགས་པའམ་སྐྱེས་པའམ་མཐོང་བའི་ཆོས་ལ་བདེ་བར་གནས་པའི་སེམས་དང་སེམས་ལས་བྱུང་བའི་ཆོས
"""))

SYN.update(table("""
alobho|མ་ཆགས་པ
adoso|ཞེ་སྡང་མེད་པ
"""))
# pair clauses that are broken across lines
for names, instr, what, tail in [(_SAN, "saṃyojan", "ཀུན་སྦྱོར", "saṃyojan"), (_NIV, "nīvaraṇ", "སྒྲིབ་པ", "nīvaraṇ")]:
    for a, av in names.items():
        for b, bv in names.items():
            X[f"{a}{instr}aṃ {b}{instr}ena"] = f"{av}་ནི་{bv}་འདིས"
            X[f"{a}{instr}aṃ {b}{instr}ena {tail}añceva"] = f"{av}་ནི་{bv}་འདིས་{what}་ཡང་ཡིན"
    X[f"{tail}añceva {tail}asampayuttañca"] = f"{what}་ཡང་ཡིན་{what}་དང་མཚུངས་པར་ལྡན་པ་ཡང་ཡིན"
    X[f"{tail}asampayuttañca"] = f"{what}་དང་མཚུངས་པར་ལྡན་པ་ཡང་ཡིན"

_ITEM = table("""
nāmaṃ|མིང
rūpaṃ|གཟུགས
avijjā|མ་རིག་པ
bhavataṇhā|སྲིད་པའི་སྲེད་པ
bhavadiṭṭhi|སྲིད་པར་ལྟ་བ
vibhavadiṭṭhi|འཇིག་པར་ལྟ་བ
sassatadiṭṭhi|རྟག་པར་ལྟ་བ
ucchedadiṭṭhi|ཆད་པར་ལྟ་བ
antavā diṭṭhi|མཐའ་དང་ལྡན་པར་ལྟ་བ
anantavā diṭṭhi|མཐའ་མེད་པར་ལྟ་བ
pubbantānudiṭṭhi|སྔོན་མཐའི་རྗེས་སུ་ལྟ་བ
aparantānudiṭṭhi|ཕྱི་མཐའི་རྗེས་སུ་ལྟ་བ
hirī|ངོ་ཚ་ཤེས་པ
ottappaṃ|ཁྲེལ་ཡོད་པ
dovacassatā|ཁ་མི་བདེ་བ
pāpamittatā|སྡིག་གྲོགས་ཅན་ཉིད
sovacassatā|ཁ་བདེ་བ
kalyāṇamittatā|དགེ་བའི་བཤེས་གཉེན་ཅན་ཉིད
āpattikusalatā|ལྟུང་བ་ལ་མཁས་པ
āpattivuṭṭhānakusalatā|ལྟུང་བ་ལས་ལྡང་བ་ལ་མཁས་པ
samāpattikusalatā|སྙོམས་འཇུག་ལ་མཁས་པ
samāpattivuṭṭhānakusalatā|སྙོམས་འཇུག་ལས་ལྡང་བ་ལ་མཁས་པ
dhātukusalatā|ཁམས་ལ་མཁས་པ
manasikārakusalatā|ཡིད་ལ་བྱེད་པ་ལ་མཁས་པ
āyatanakusalatā|སྐྱེ་མཆེད་ལ་མཁས་པ
paṭiccasamuppādakusalatā|རྟེན་འབྲེལ་ལ་མཁས་པ
ṭhānakusalatā|གནས་ལ་མཁས་པ
aṭṭhānakusalatā|གནས་མ་ཡིན་པ་ལ་མཁས་པ
ajjavo|དྲང་པོ་ཉིད
maddavo|འཇམ་པ་ཉིད
khanti|བཟོད་པ
soraccaṃ|དེས་པ
sākhalyaṃ|ཚིག་འཇམ་པ
paṭisanthāro|སྣེ་ལེན
indriyesu aguttadvāratā|དབང་པོའི་སྒོ་མ་བསྲུངས་པ
""")
for k, v in _ITEM.items():
    X.setdefault(k, v)
    for w in ("katamo", "katamā", "katamaṃ"):
        X[f"tattha {w} {k}"] = f"དེ་ལ་{v}་གང་ཞེ་ན"
    for w in ("ayaṃ", "idaṃ"):
        X[f"{w} vuccati {k}"] = f"འདི་ནི་{v}་ཞེས་བྱའོ"

X.update(table("""
heṭṭhato ākāsānañcāyatanupage deve pariyantaṃ karitvā|འོག་ཏུ་ནམ་མཁའ་མཐའ་ཡས་སྐྱེ་མཆེད་དུ་ཉེ་བར་སོང་བའི་ལྷ་རྣམས་མཐར་བྱས་ནས
uparito nevasaññānāsaññāyatanupage deve anto karitvā|སྟེང་དུ་འདུ་ཤེས་མེད་འདུ་ཤེས་མེད་མིན་སྐྱེ་མཆེད་དུ་ཉེ་བར་སོང་བའི་ལྷ་རྣམས་ནང་དུ་བྱས་ནས
yaṃ etasmiṃ antare etthāvacarā ettha pariyāpannā samāpannassa vā|བར་འདི་ན་འདིར་སྤྱོད་ཅིང་འདིར་གཏོགས་པའི་སྙོམས་པར་ཞུགས་པའམ
upapannassa vā diṭṭhadhammasukhavihārissa vā cittacetasikā dhammā|སྐྱེས་པའམ་མཐོང་བའི་ཆོས་ལ་བདེ་བར་གནས་པའི་སེམས་དང་སེམས་ལས་བྱུང་བའི་ཆོས
maggā ca|ལམ་རྣམས་དང
yā ca micchādiṭṭhi niyatā|ལོག་པར་ལྟ་བ་ངེས་པ་གང་ཡིན་པ་དང
tīṇi akusalamūlāni lobho|མི་དགེ་བའི་རྩ་བ་གསུམ། ཆགས་པ
abhidhammadukaṃ|ཆོས་མངོན་པའི་གཉིས་ཚན་ནོ
vijjāya sampayuttakā dhammā|རིག་པ་དང་མཚུངས་པར་ལྡན་པའི་ཆོས་རྣམས
avijjāya sampayuttakā dhammā|མ་རིག་པ་དང་མཚུངས་པར་ལྡན་པའི་ཆོས་རྣམས
heṭṭhimesu tīsu ariyamaggesu paññā|འཕགས་པའི་ལམ་འོག་མ་གསུམ་གྱི་ཤེས་རབ
upariṭṭhime arahattamagge paññā|གོང་མ་དགྲ་བཅོམ་པའི་ལམ་གྱི་ཤེས་རབ
ahirīkañca anottappañca|ངོ་ཚ་མེད་པ་དང་ཁྲེལ་མེད་པ
sabbepi akusalā dhammā bālā|མི་དགེ་བའི་ཆོས་ཐམས་ཅད་ཀྱང་བྱིས་པའོ
hirī ca ottappañca|ངོ་ཚ་ཤེས་པ་དང་ཁྲེལ་ཡོད་པ
sabbepi kusalā dhammā paṇḍitā|དགེ་བའི་ཆོས་ཐམས་ཅད་ཀྱང་མཁས་པའོ
sabbepi akusalā dhammā kaṇhā|མི་དགེ་བའི་ཆོས་ཐམས་ཅད་ཀྱང་ནག་པོའོ
sabbepi kusalā dhammā sukkā|དགེ་བའི་ཆོས་ཐམས་ཅད་ཀྱང་དཀར་པོའོ
kāyaduccaritaṃ|ལུས་ཀྱི་ཉེས་སྤྱོད
vacīduccaritaṃ|ངག་གི་ཉེས་སྤྱོད
manoduccaritaṃ|ཡིད་ཀྱི་ཉེས་སྤྱོད
sabbepi akusalā dhammā tapanīyā|མི་དགེ་བའི་ཆོས་ཐམས་ཅད་ཀྱང་གདུང་བར་བྱེད་པའོ
kāyasucaritaṃ|ལུས་ཀྱི་ལེགས་སྤྱོད
vacīsucaritaṃ|ངག་གི་ལེགས་སྤྱོད
manosucaritaṃ|ཡིད་ཀྱི་ལེགས་སྤྱོད
sabbepi kusalā dhammā atapanīyā|དགེ་བའི་ཆོས་ཐམས་ཅད་ཀྱང་གདུང་བར་མི་བྱེད་པའོ
yā tesaṃ tesaṃ dhammānaṃ saṅkhā samaññā paññatti vohāro nāmaṃ nāmakammaṃ|ཆོས་དེ་དང་དེ་དག་གི་གྲངས། ཀུན་ཤེས། བཏགས་པ། ཐ་སྙད། མིང། མིང་འདོགས་པ
nāmadheyyaṃ nirutti byañjanaṃ abhilāpo|མིང་དུ་གདགས་པ། ངེས་ཚིག ཚིག་འབྲུ། བརྗོད་པ་གང་ཡིན་པ
sabbeva dhammā adhivacanapathā|ཆོས་ཐམས་ཅད་ནི་ཚིག་བླ་དྭགས་ཀྱི་ལམ་མོ
sabbeva dhammā niruttipathā|ཆོས་ཐམས་ཅད་ནི་ངེས་ཚིག་གི་ལམ་མོ
sabbeva dhammā paññattipathā|ཆོས་ཐམས་ཅད་ནི་བཏགས་པའི་ལམ་མོ
bhavissati attā ca loko cāti|བདག་དང་འཇིག་རྟེན་ཡོད་པར་འགྱུར་རོ་ཞེས་པ
na bhavissati attā ca loko cāti|བདག་དང་འཇིག་རྟེན་ཡོད་པར་མི་འགྱུར་རོ་ཞེས་པ
sassato attā ca loko cāti|བདག་དང་འཇིག་རྟེན་རྟག་གོ་ཞེས་པ
ucchijjissati attā ca loko cāti|བདག་དང་འཇིག་རྟེན་ཆད་པར་འགྱུར་རོ་ཞེས་པ
antavā attā ca loko cāti|བདག་དང་འཇིག་རྟེན་མཐའ་དང་ལྡན་ནོ་ཞེས་པ
anantavā attā ca loko cāti|བདག་དང་འཇིག་རྟེན་མཐའ་མེད་དོ་ཞེས་པ
pubbantaṃ ārabbha yā uppajjati diṭṭhi diṭṭhigataṃ|སྔོན་གྱི་མཐའ་ལ་བརྟེན་ནས་སྐྱེ་བའི་ལྟ་བ། ལྟ་བར་གྱུར་པ་གང་ཡིན་པ
aparantaṃ ārabbha yā uppajjati diṭṭhi diṭṭhigataṃ|ཕྱི་མའི་མཐའ་ལ་བརྟེན་ནས་སྐྱེ་བའི་ལྟ་བ། ལྟ་བར་གྱུར་པ་གང་ཡིན་པ
yaṃ hirīyati hiriyitabbena|ངོ་ཚ་བར་བྱ་བ་ལ་ངོ་ཚ་བ་གང་ཡིན་པ
yaṃ ottappati ottappitabbena|ཁྲེལ་བར་བྱ་བ་ལ་ཁྲེལ་བ་གང་ཡིན་པ
sahadhammike vuccamāne dovacassāyaṃ dovacassiyaṃ dovacassatā vippaṭikūlaggāhitā|ཆོས་དང་མཐུན་པར་བསྒོ་བའི་ཚེ་ཁ་མི་བདེ། ཁ་མི་བདེ་བ། ཁ་མི་བདེ་བ་ཉིད། ཕྱིན་ཅི་ལོག་ཏུ་འཛིན་པ་ཉིད
vipaccanīkasātatā anādariyaṃ anādaratā agāravatā appaṭissavatā|འགལ་བ་ལ་དགའ་བ། མ་གུས་པ། མ་གུས་པ་ཉིད། བཀུར་སྟི་མེད་པ། མི་ཉན་པ་ཉིད
ye te puggalā assaddhā dussīlā appassutā maccharino duppaññā|གང་ཟག་གང་དག་དད་པ་མེད། ཚུལ་འཆལ། ཐོས་པ་ཉུང། སེར་སྣ་ཅན། ཤེས་རབ་འཆལ་བ
yā tesaṃ sevanā nisevanā saṃsevanā bhajanā sambhajanā bhatti sambhatti taṃsampavaṅkatā|དེ་དག་བསྟེན་པ། ངེས་པར་བསྟེན་པ། ཀུན་ཏུ་བསྟེན་པ། འགྲོགས་པ། ཀུན་ཏུ་འགྲོགས་པ། འདྲིས་པ། ཀུན་ཏུ་འདྲིས་པ། དེར་གཞོལ་བ་ཉིད
sahadhammike vuccamāne sovacassāyaṃ sovacassiyaṃ sovacassatā appaṭikūlaggāhitā|ཆོས་དང་མཐུན་པར་བསྒོ་བའི་ཚེ་ཁ་བདེ། ཁ་བདེ་བ། ཁ་བདེ་བ་ཉིད། ཕྱིན་ཅི་མ་ལོག་པར་འཛིན་པ་ཉིད
avipaccanīkasātatā sagāravatā sādariyaṃ sādaratā sappaṭissavatā|འགལ་བ་ལ་མི་དགའ་བ། བཀུར་སྟི་དང་བཅས་པ་ཉིད། གུས་པ། གུས་པ་ཉིད། ཉན་པ་ཉིད
ye te puggalā saddhā sīlavanto bahussutā cāgavanto paññavanto|གང་ཟག་གང་དག་དད་པ་ཅན། ཚུལ་ཁྲིམས་དང་ལྡན། མང་དུ་ཐོས། གཏོང་བ་དང་ལྡན། ཤེས་རབ་དང་ལྡན་པ
pañcapi āpattikkhandhā āpattiyo|ལྟུང་བའི་ཕུང་པོ་ལྔ་ཡང་ལྟུང་བའོ
sattapi āpattikkhandhā āpattiyo|ལྟུང་བའི་ཕུང་པོ་བདུན་ཡང་ལྟུང་བའོ
yā tāsaṃ āpattīnaṃ āpattikusalatā paññā pajānanā|ལྟུང་བ་དེ་དག་གི་ལྟུང་བ་ལ་མཁས་པའི་ཤེས་རབ། རབ་ཏུ་ཤེས་པ་གང་ཡིན་པ
yā tāhi āpattīhi vuṭṭhānakusalatā paññā pajānanā|ལྟུང་བ་དེ་དག་ལས་ལྡང་བ་ལ་མཁས་པའི་ཤེས་རབ། རབ་ཏུ་ཤེས་པ་གང་ཡིན་པ
atthi savitakkasavicārā samāpatti|རྟོག་པ་དང་དཔྱོད་པ་དང་བཅས་པའི་སྙོམས་འཇུག་ཡོད
atthi avitakkavicāramattā samāpatti|རྟོག་པ་མེད་ལ་དཔྱོད་པ་ཙམ་གྱི་སྙོམས་འཇུག་ཡོད
atthi avitakkaavicārā samāpatti|རྟོག་པ་མེད་ཅིང་དཔྱོད་པ་མེད་པའི་སྙོམས་འཇུག་ཡོད
yā tāsaṃ samāpattīnaṃ samāpattikusalatā paññā pajānanā|སྙོམས་འཇུག་དེ་དག་གི་སྙོམས་འཇུག་ལ་མཁས་པའི་ཤེས་རབ། རབ་ཏུ་ཤེས་པ་གང་ཡིན་པ
yā tāhi samāpattīhi vuṭṭhānakusalatā paññā pajānanā|སྙོམས་འཇུག་དེ་དག་ལས་ལྡང་བ་ལ་མཁས་པའི་ཤེས་རབ། རབ་ཏུ་ཤེས་པ་གང་ཡིན་པ
aṭṭhārasa dhātuyo cakkhudhātu rūpadhātu cakkhuviññāṇadhātu|ཁམས་བཅོ་བརྒྱད་ནི་མིག་གི་ཁམས། གཟུགས་ཀྱི་ཁམས། མིག་གི་རྣམ་པར་ཤེས་པའི་ཁམས
sotadhātu saddadhātu sotaviññāṇadhātu|རྣ་བའི་ཁམས། སྒྲའི་ཁམས། རྣ་བའི་རྣམ་པར་ཤེས་པའི་ཁམས
ghānadhātu gandhadhātu ghānaviññāṇadhātu|སྣའི་ཁམས། དྲིའི་ཁམས། སྣའི་རྣམ་པར་ཤེས་པའི་ཁམས
jivhādhātu rasadhātu jivhāviññāṇadhātu|ལྕེའི་ཁམས། རོའི་ཁམས། ལྕེའི་རྣམ་པར་ཤེས་པའི་ཁམས
kāyadhātu phoṭṭhabbadhātu kāyaviññāṇadhātu|ལུས་ཀྱི་ཁམས། རེག་བྱའི་ཁམས། ལུས་ཀྱི་རྣམ་པར་ཤེས་པའི་ཁམས
yā tāsaṃ dhātūnaṃ dhātukusalatā paññā pajānanā|ཁམས་དེ་དག་གི་ཁམས་ལ་མཁས་པའི་ཤེས་རབ། རབ་ཏུ་ཤེས་པ་གང་ཡིན་པ
yā tāsaṃ dhātūnaṃ manasikārakusalatā paññā pajānanā|ཁམས་དེ་དག་ཡིད་ལ་བྱེད་པ་ལ་མཁས་པའི་ཤེས་རབ། རབ་ཏུ་ཤེས་པ་གང་ཡིན་པ
dvādasāyatanāni|སྐྱེ་མཆེད་བཅུ་གཉིས
yā tesaṃ āyatanānaṃ āyatanakusalatā paññā pajānanā|སྐྱེ་མཆེད་དེ་དག་གི་སྐྱེ་མཆེད་ལ་མཁས་པའི་ཤེས་རབ། རབ་ཏུ་ཤེས་པ་གང་ཡིན་པ
avijjāpaccayā saṅkhārā|མ་རིག་པའི་རྐྱེན་གྱིས་འདུ་བྱེད
saṅkhārapaccayā viññāṇaṃ|འདུ་བྱེད་ཀྱི་རྐྱེན་གྱིས་རྣམ་པར་ཤེས་པ
viññāṇapaccayā nāmarūpaṃ|རྣམ་པར་ཤེས་པའི་རྐྱེན་གྱིས་མིང་དང་གཟུགས
nāmarūpapaccayā saḷāyatanaṃ|མིང་དང་གཟུགས་ཀྱི་རྐྱེན་གྱིས་སྐྱེ་མཆེད་དྲུག
saḷāyatanapaccayā phasso|སྐྱེ་མཆེད་དྲུག་གི་རྐྱེན་གྱིས་རེག་པ
phassapaccayā vedanā|རེག་པའི་རྐྱེན་གྱིས་ཚོར་བ
vedanāpaccayā taṇhā|ཚོར་བའི་རྐྱེན་གྱིས་སྲེད་པ
taṇhāpaccayā upādānaṃ|སྲེད་པའི་རྐྱེན་གྱིས་ཉེ་བར་ལེན་པ
upādānapaccayā bhavo|ཉེ་བར་ལེན་པའི་རྐྱེན་གྱིས་སྲིད་པ
bhavapaccayā jāti|སྲིད་པའི་རྐྱེན་གྱིས་སྐྱེ་བ
jātipaccayā jarāmaraṇaṃ sokaparidevadukkhadomanassupāyāsā sambhavanti|སྐྱེ་བའི་རྐྱེན་གྱིས་རྒ་ཤི་དང་མྱ་ངན་དང་སྨྲེ་སྔགས་འདོན་པ་དང་སྡུག་བསྔལ་བ་དང་ཡིད་མི་བདེ་བ་དང་འཁྲུག་པ་རྣམས་འབྱུང
evametassa kevalassa dukkhakkhandhassa samudayo hotīti|དེ་ལྟར་སྡུག་བསྔལ་གྱི་ཕུང་པོ་འབའ་ཞིག་པོ་འདི་འབྱུང་བར་འགྱུར་རོ་ཞེས་པ
yā tattha paññā pajānanā|དེ་ལ་ཤེས་རབ། རབ་ཏུ་ཤེས་པ་གང་ཡིན་པ
ye ye dhammā yesaṃ yesaṃ dhammānaṃ hetū paccayā uppādāya taṃ taṃ ṭhānanti|ཆོས་གང་དང་གང་དག་ཆོས་གང་དང་གང་དག་སྐྱེ་བའི་རྒྱུ་དང་རྐྱེན་ཡིན་པ་དེ་དང་དེ་ནི་གནས་སོ་ཞེས་པ
ye ye dhammā yesaṃ yesaṃ dhammānaṃ na hetū na paccayā uppādāya taṃ taṃ aṭṭhānanti|ཆོས་གང་དང་གང་དག་ཆོས་གང་དང་གང་དག་སྐྱེ་བའི་རྒྱུ་མ་ཡིན་རྐྱེན་མ་ཡིན་པ་དེ་དང་དེ་ནི་གནས་མ་ཡིན་ནོ་ཞེས་པ
yā ajjavatā ajimhatā avaṅkatā akuṭilatā|དྲང་པོ་ཉིད། མི་གཡོ་བ་ཉིད། མི་འཁྱོག་པ་ཉིད། མི་གུག་པ་ཉིད་གང་ཡིན་པ
yā mudutā maddavatā akakkhaḷatā akathinatā nīcacittatā|མཉེན་པ། འཇམ་པ་ཉིད། མི་རྩུབ་པ་ཉིད། མི་མཁྲེགས་པ་ཉིད། སེམས་དམའ་བ་ཉིད་གང་ཡིན་པ
yā khanti khamanatā adhivāsanatā acaṇḍikkaṃ anasuropo attamanatā cittassa|བཟོད་པ། བཟོད་པ་ཉིད། ངང་གིས་ལེན་པ་ཉིད། མི་གཏུམ་པ། ཚིག་རྩུབ་མེད་པ། སེམས་དགའ་བ་ཉིད་གང་ཡིན་པ
yo kāyiko avītikkamo|ལུས་ཀྱི་མི་འདའ་བ་གང་ཡིན་པ
vācasiko avītikkamo|ངག་གི་མི་འདའ་བ
kāyikavācasiko avītikkamo|ལུས་དང་ངག་གི་མི་འདའ་བ
sabbopi sīlasaṃvaro soraccaṃ|ཚུལ་ཁྲིམས་ཀྱི་སྡོམ་པ་ཐམས་ཅད་ཀྱང་དེས་པའོ
yā sā vācā aṇḍakā kakkasā parakaṭukā parābhisajjanī kodhasāmantā asamādhisaṃvattanikā|ཚིག་གང་མདུད་པ་ཅན། རྩུབ་པ། གཞན་ལ་ཚ་བ། གཞན་ལ་ཟུག་པ། ཁྲོ་བ་དང་ཉེ་བ། ཏིང་ངེ་འཛིན་དུ་མི་འགྱུར་བ
tathārūpiṃ vācaṃ pahāya yā sā vācā neḷā kaṇṇasukhā pemanīyā hadayaṅgamā porī bahujanakantā bahujanamanāpā tathārūpiṃ vācaṃ bhāsitā hoti|དེ་ལྟ་བུའི་ཚིག་སྤངས་ནས་ཚིག་གང་སྐྱོན་མེད། རྣ་བར་སྙན། བརྩེ་བ་དང་ལྡན། སྙིང་དུ་འགྲོ་བ། གྲོང་ཁྱེར་པའི། སྐྱེ་བོ་མང་པོའི་ཡིད་དུ་འོང་བའི་ཚིག་དེ་ལྟ་བུ་སྨྲ་བར་བྱེད
yā tattha saṇhavācatā sakhilavācatā apharusavācatā|དེ་ལ་ཚིག་འཇམ་པ་ཉིད། ཚིག་མཉེན་པ་ཉིད། ཚིག་མི་རྩུབ་པ་ཉིད་གང་ཡིན་པ
dve paṭisanthārā|སྣེ་ལེན་གཉིས
āmisapaṭisanthāro ca dhammapaṭisanthāro ca|ཟང་ཟིང་གི་སྣེ་ལེན་དང་ཆོས་ཀྱི་སྣེ་ལེན
idhekacco paṭisanthārako hoti āmisapaṭisanthārena vā dhammapaṭisanthārena vā|འདི་ན་ཁ་ཅིག་ཟང་ཟིང་གི་སྣེ་ལེན་ནམ་ཆོས་ཀྱི་སྣེ་ལེན་གྱིས་སྣེ་ལེན་བྱེད་པར་འགྱུར
idhekacco cakkhunā rūpaṃ disvā nimittaggāhī hoti anubyañjanaggāhī|འདི་ན་ཁ་ཅིག་མིག་གིས་གཟུགས་མཐོང་ནས་མཚན་མར་འཛིན་ཅིང་མངོན་རྟགས་སུ་འཛིན་པར་འགྱུར
yatvādhikaraṇamenaṃ cakkhundriyaṃ asaṃvutaṃ viharantaṃ abhijjhādomanassā pāpakā akusalā dhammā anvāssaveyyuṃ|གཞི་གང་ལས་མིག་གི་དབང་པོ་མ་བསྡམས་པར་གནས་ན་བརྣབ་སེམས་དང་ཡིད་མི་བདེ་བའི་སྡིག་པ་མི་དགེ་བའི་ཆོས་རྣམས་རྗེས་སུ་འཛག་པར་འགྱུར་བ
tassa saṃvarāya na paṭipajjati|དེ་བསྡམ་པའི་ཕྱིར་མི་སྒྲུབ
na rakkhati cakkhundriyaṃ|མིག་གི་དབང་པོ་མི་བསྲུང
cakkhundriye na saṃvaraṃ āpajjati|མིག་གི་དབང་པོ་ལ་སྡོམ་པ་མི་འཐོབ
sotena saddaṃ sutvā|རྣ་བས་སྒྲ་ཐོས་ནས
ghānena gandhaṃ ghāyitvā|སྣས་དྲི་བསྣམས་ནས
jivhāya rasaṃ sāyitvā|ལྕེས་རོ་མྱངས་ནས
kāyena phoṭṭhabbaṃ phusitvā|ལུས་ཀྱིས་རེག་བྱ་ལ་རེག་ནས
manasā dhammaṃ viññāya nimittaggāhī hoti anubyañjanaggāhī|ཡིད་ཀྱིས་ཆོས་ཤེས་ནས་མཚན་མར་འཛིན་ཅིང་མངོན་རྟགས་སུ་འཛིན་པར་འགྱུར
yatvādhikaraṇamenaṃ manindriyaṃ asaṃvutaṃ viharantaṃ abhijjhādomanassā pāpakā akusalā dhammā anvāssaveyyuṃ|གཞི་གང་ལས་ཡིད་ཀྱི་དབང་པོ་མ་བསྡམས་པར་གནས་ན་བརྣབ་སེམས་དང་ཡིད་མི་བདེ་བའི་སྡིག་པ་མི་དགེ་བའི་ཆོས་རྣམས་རྗེས་སུ་འཛག་པར་འགྱུར་བ
na rakkhati manindriyaṃ|ཡིད་ཀྱི་དབང་པོ་མི་བསྲུང
manindriye na saṃvaraṃ āpajjati|ཡིད་ཀྱི་དབང་པོ་ལ་སྡོམ་པ་མི་འཐོབ
yā imesaṃ channaṃ indriyānaṃ agutti agopanā anārakkho asaṃvaro|དབང་པོ་དྲུག་པོ་འདི་དག་མ་སྦས་པ། མི་སྦེད་པ། མ་བསྲུངས་པ། མ་བསྡམས་པ་གང་ཡིན་པ
"""))

for k, v in table("""
bhojane amattaññutā|ཟས་ཀྱི་ཚོད་མི་ཤེས་པ
indriyesu guttadvāratā|དབང་པོའི་སྒོ་བསྲུངས་པ
bhojane mattaññutā|ཟས་ཀྱི་ཚོད་ཤེས་པ
muṭṭhasaccaṃ|བརྗེད་ངས་པ
asampajaññaṃ|ཤེས་བཞིན་མེད་པ
sati|དྲན་པ
sampajaññaṃ|ཤེས་བཞིན
paṭisaṅkhānabalaṃ|སོ་སོར་བརྟགས་པའི་སྟོབས
bhāvanābalaṃ|བསྒོམ་པའི་སྟོབས
samatho|ཞི་གནས
vipassanā|ལྷག་མཐོང
samathanimittaṃ|ཞི་གནས་ཀྱི་མཚན་མ
paggāhanimittaṃ|རབ་ཏུ་འཛིན་པའི་མཚན་མ
paggāho|རབ་ཏུ་འཛིན་པ
avikkhepo|མི་གཡེང་བ
sīlavipatti|ཚུལ་ཁྲིམས་ཉམས་པ
diṭṭhivipatti|ལྟ་བ་ཉམས་པ
sīlasampadā|ཚུལ་ཁྲིམས་ཕུན་སུམ་ཚོགས་པ
diṭṭhisampadā|ལྟ་བ་ཕུན་སུམ་ཚོགས་པ
sīlavisuddhi|ཚུལ་ཁྲིམས་རྣམ་པར་དག་པ
diṭṭhivisuddhi|ལྟ་བ་རྣམ་པར་དག་པ
""").items():
    X.setdefault(k, v)
    for w in ("katamo", "katamā", "katamaṃ"):
        X[f"tattha {w} {k}"] = f"དེ་ལ་{v}་གང་ཞེ་ན"
    for w in ("ayaṃ", "idaṃ"):
        X[f"{w} vuccati {k}"] = f"འདི་ནི་{v}་ཞེས་བྱའོ"

_STRIVE = "འདུན་པ་སྐྱེད། འབད། བརྩོན་འགྲུས་རྩོམ། སེམས་རབ་ཏུ་འཛིན། རབ་ཏུ་སྤོང"
X.update(table("""
idhekacco appaṭisaṅkhā ayoniso āhāraṃ āhāreti davāya madāya maṇḍanāya vibhūsanāya|འདི་ན་ཁ་ཅིག་སོ་སོར་མ་བརྟགས་པར་ཚུལ་བཞིན་མ་ཡིན་པར་རྩེ་བའི་ཕྱིར། རྒྱགས་པའི་ཕྱིར། བརྒྱན་པའི་ཕྱིར། མཛེས་པར་བྱ་བའི་ཕྱིར་ཟས་ཟ
yā tattha asantuṭṭhitā amattaññutā appaṭisaṅkhā bhojane|དེ་ལ་ཆོག་མི་ཤེས་པ། ཚོད་མི་ཤེས་པ། ཟས་ལ་སོ་སོར་མི་རྟོག་པ་གང་ཡིན་པ
idhekacco cakkhunā rūpaṃ disvā na nimittaggāhī hoti na anubyañjanaggāhī|འདི་ན་ཁ་ཅིག་མིག་གིས་གཟུགས་མཐོང་ནས་མཚན་མར་མི་འཛིན་མངོན་རྟགས་སུ་མི་འཛིན
tassa saṃvarāya paṭipajjati|དེ་བསྡམ་པའི་ཕྱིར་སྒྲུབ
rakkhati cakkhundriyaṃ|མིག་གི་དབང་པོ་བསྲུང
cakkhundriye saṃvaraṃ āpajjati|མིག་གི་དབང་པོ་ལ་སྡོམ་པ་འཐོབ
manasā dhammaṃ viññāya na nimittaggāhī hoti nānubyañjanaggāhī|ཡིད་ཀྱིས་ཆོས་ཤེས་ནས་མཚན་མར་མི་འཛིན་མངོན་རྟགས་སུ་མི་འཛིན
rakkhati manindriyaṃ|ཡིད་ཀྱི་དབང་པོ་བསྲུང
manindriye saṃvaraṃ āpajjati|ཡིད་ཀྱི་དབང་པོ་ལ་སྡོམ་པ་འཐོབ
yā imesaṃ channaṃ indriyānaṃ gutti gopanā ārakkho saṃvaro|དབང་པོ་དྲུག་པོ་འདི་དག་སྦས་པ། སྦེད་པ། བསྲུང་བ། སྡོམ་པ་གང་ཡིན་པ
idhekacco paṭisaṅkhā yoniso āhāraṃ āhāreti|འདི་ན་ཁ་ཅིག་སོ་སོར་བརྟགས་ནས་ཚུལ་བཞིན་དུ་ཟས་ཟ
neva davāya na madāya na maṇḍanāya na vibhūsanāya yāvadeva imassa kāyassa ṭhitiyā yāpanāya vihiṃsūparatiyā brahmacariyānuggahāya|རྩེ་བའི་ཕྱིར་མིན། རྒྱགས་པའི་ཕྱིར་མིན། བརྒྱན་པའི་ཕྱིར་མིན། མཛེས་པའི་ཕྱིར་མིན་གྱི་ལུས་འདི་གནས་པ་དང་འཚོ་བ་དང་གནོད་པ་ཞི་བ་དང་ཚངས་སྤྱོད་ལ་ཕན་འདོགས་པའི་ཕྱིར་ཁོ་ནའོ
iti purāṇañca vedanaṃ paṭihaṅkhāmi|དེ་ལྟར་ཚོར་བ་རྙིང་པའང་སེལ་བར་བྱ
navañca vedanaṃ na uppādessāmi|ཚོར་བ་གསར་པའང་མི་བསྐྱེད་པར་བྱ
yātrā ca me bhavissati anavajjatā ca phāsuvihāro cāti|བདག་འཚོ་བ་དང་ཁ་ན་མ་ཐོ་བ་མེད་པ་དང་བདེ་བར་གནས་པར་འགྱུར་རོ་སྙམ་པ
yā tattha santuṭṭhitā mattaññutā paṭisaṅkhā bhojane|དེ་ལ་ཆོག་ཤེས་པ། ཚོད་ཤེས་པ། ཟས་ལ་སོ་སོར་རྟོག་པ་གང་ཡིན་པ
yā asati ananussati appaṭissati asati|མི་དྲན་པ། རྗེས་སུ་མི་དྲན་པ། སོ་སོར་མི་དྲན་པ། དྲན་མེད་གང་ཡིན་པ
asaraṇatā adhāraṇatā pilāpanatā sammusanatā|མི་དྲན་པ་ཉིད། མི་འཛིན་པ་ཉིད། འཕྱོ་བ་ཉིད། བརྗེད་པ་ཉིད
yā sati anussati paṭissati sati saraṇatā dhāraṇatā apilāpanatā|དྲན་པ། རྗེས་སུ་དྲན་པ། སོ་སོར་དྲན་པ། དྲན་པ། དྲན་པ་ཉིད། འཛིན་པ་ཉིད། མི་འཕྱོ་བ་གང་ཡིན་པ
asammusanatā sati satindriyaṃ satibalaṃ sammāsati|མི་བརྗེད་པ་ཉིད། དྲན་པ། དྲན་པའི་དབང་པོ། དྲན་པའི་སྟོབས། ཡང་དག་པའི་དྲན་པ
yā kusalānaṃ dhammānaṃ āsevanā bhāvanā bahulīkammaṃ|དགེ་བའི་ཆོས་རྣམས་ཀུན་ཏུ་བསྟེན་པ། བསྒོམ་པ། མང་དུ་བྱ་བ་གང་ཡིན་པ
sattapi bojjhaṅgā bhāvanābalaṃ|བྱང་ཆུབ་ཀྱི་ཡན་ལག་བདུན་ཡང་བསྒོམ་པའི་སྟོབས་སོ
yā cittassa ṭhiti|སེམས་ཀྱི་གནས་པ་གང་ཡིན་པ
yo cetasiko vīriyārambho|སེམས་ཀྱི་བརྩོན་འགྲུས་རྩོམ་པ་གང་ཡིན་པ
yo kāyiko vītikkamo|ལུས་ཀྱི་འདའ་བ་གང་ཡིན་པ
vācasiko vītikkamo|ངག་གི་འདའ་བ
kāyikavācasiko vītikkamo|ལུས་དང་ངག་གི་འདའ་བ
sabbampi dussilyaṃ sīlavipatti|ཚུལ་འཆལ་ཐམས་ཅད་ཀྱང་ཚུལ་ཁྲིམས་ཉམས་པའོ
natthi loke samaṇabrāhmaṇā sammaggatā sammāpaṭipannā ye imañca lokaṃ parañca lokaṃ sayaṃ abhiññā sacchikatvā pavedentītiः|འཇིག་རྟེན་འདི་དང་ཕ་རོལ་རང་གི་མངོན་པར་ཤེས་པས་མངོན་སུམ་དུ་བྱས་ནས་སྟོན་པའི་ཡང་དག་པར་སོང་ཞིང་ཡང་དག་པར་ཞུགས་པའི་དགེ་སྦྱོང་དང་བྲམ་ཟེ་འཇིག་རྟེན་ན་མེད་ཅེས་པ
sabbāpi micchādiṭṭhi diṭṭhivipatti|ལོག་པར་ལྟ་བ་ཐམས་ཅད་ཀྱང་ལྟ་བ་ཉམས་པའོ
sabbopi sīlasaṃvaro sīlasampadā|ཚུལ་ཁྲིམས་ཀྱི་སྡོམ་པ་ཐམས་ཅད་ཀྱང་ཚུལ་ཁྲིམས་ཕུན་སུམ་ཚོགས་པའོ
atthi dinnaṃ|སྦྱིན་པ་ཡོད
atthi yiṭṭhaṃ|མཆོད་སྦྱིན་ཡོད
atthi hutaṃ|སྦྱིན་སྲེག་ཡོད
atthi sukatadukkaṭānaṃ kammānaṃ phalaṃ vipāko|ལེགས་པར་བྱས་པ་དང་ཉེས་པར་བྱས་པའི་ལས་རྣམས་ཀྱི་འབྲས་བུ་རྣམ་པར་སྨིན་པ་ཡོད
atthi ayaṃ loko|འཇིག་རྟེན་འདི་ཡོད
atthi paro loko|འཇིག་རྟེན་ཕ་རོལ་ཡོད
atthi mātā|མ་ཡོད
atthi pitā|ཕ་ཡོད
atthi sattā opapātikā|རྫུས་ཏེ་སྐྱེ་བའི་སེམས་ཅན་ཡོད
atthi loke samaṇabrāhmaṇā sammaggatā sammāpaṭipannā ye imañca lokaṃ parañca lokaṃ sayaṃ abhiññā sacchikatvā pavedentītiः|འཇིག་རྟེན་འདི་དང་ཕ་རོལ་རང་གི་མངོན་པར་ཤེས་པས་མངོན་སུམ་དུ་བྱས་ནས་སྟོན་པའི་ཡང་དག་པར་སོང་ཞིང་ཡང་དག་པར་ཞུགས་པའི་དགེ་སྦྱོང་དང་བྲམ་ཟེ་འཇིག་རྟེན་ན་ཡོད་ཅེས་པ
sabbāpi sammādiṭṭhi diṭṭhisampadā|ཡང་དག་པའི་ལྟ་བ་ཐམས་ཅད་ཀྱང་ལྟ་བ་ཕུན་སུམ་ཚོགས་པའོ
sabbopi sīlasaṃvaro sīlavisuddhi|ཚུལ་ཁྲིམས་ཀྱི་སྡོམ་པ་ཐམས་ཅད་ཀྱང་ཚུལ་ཁྲིམས་རྣམ་པར་དག་པའོ
kammassakatañāṇaṃ saccānulomikañāṇaṃ maggasamaṅgissa ñāṇaṃ phalasamaṅgissa ñāṇaṃ|ལས་རང་གིར་བྱས་པ་ཤེས་པ། བདེན་པ་དང་རྗེས་སུ་མཐུན་པའི་ཡེ་ཤེས། ལམ་དང་ལྡན་པའི་ཡེ་ཤེས། འབྲས་བུ་དང་ལྡན་པའི་ཡེ་ཤེས
diṭṭhivisuddhi kho panāti|ལྟ་བ་རྣམ་པར་དག་པ་ཞེས་པ
yathādiṭṭhissa ca padhānanti|ལྟ་བ་ཇི་ལྟ་བའི་རབ་ཏུ་བརྩོན་པ་ཞེས་པ
saṃvegoti|སྐྱོ་བ་ཞེས་པ
jātibhayaṃ jarābhayaṃ byādhibhayaṃ maraṇabhayaṃ|སྐྱེ་བའི་འཇིགས་པ། རྒ་བའི་འཇིགས་པ། ན་བའི་འཇིགས་པ། འཆི་བའི་འཇིགས་པ
saṃvejaniyaṃ ṭhānanti|སྐྱོ་བར་བྱ་བའི་གནས་ཞེས་པ
jāti jarā byādhi maraṇaṃ|སྐྱེ་བ། རྒ་བ། ན་བ། འཆི་བ
saṃviggassa ca yoniso padhānanti|སྐྱོ་བའི་ཚུལ་བཞིན་རབ་ཏུ་བརྩོན་པ་ཞེས་པ
idha bhikkhu anuppannānaṃ pāpakānaṃ akusalānaṃ|འདི་ན་དགེ་སློང་སྡིག་པ་མི་དགེ་བ་མ་སྐྱེས་པའི
dhammānaṃ anuppādāya chandaṃ janeti vāyamati vīriyaṃ ārabhati cittaṃ paggaṇhāti padahati|ཆོས་རྣམས་མི་བསྐྱེད་པའི་ཕྱིར་འདུན་པ་སྐྱེད། འབད། བརྩོན་འགྲུས་རྩོམ། སེམས་རབ་ཏུ་འཛིན། རབ་ཏུ་སྤོང
asantuṭṭhitā ca kusalesu dhammesūti|དགེ་བའི་ཆོས་རྣམས་ལ་ཆོག་མི་ཤེས་པ་ཞེས་པ
yā kusalānaṃ dhammānaṃ bhāvanāya asantuṭṭhassa bhiyyokamyatā|དགེ་བའི་ཆོས་རྣམས་བསྒོམ་པས་ཆོག་མི་ཤེས་པའི་སླར་ཡང་འདོད་པ་གང་ཡིན་པ
appaṭivānitā ca padhānasminti|རབ་ཏུ་བརྩོན་པ་ལས་ཕྱིར་མི་ལྡོག་པ་ཞེས་པ
yā kusalānaṃ dhammānaṃ bhāvanāya sakkaccakiriyatā sātaccakiriyatā|དགེ་བའི་ཆོས་རྣམས་བསྒོམ་པ་ལ་གུས་པར་བྱེད་པ། རྟག་ཏུ་བྱེད་པ
aṭṭhitakiriyatā anolīnavuttitā anikkhittachandatā anikkhittadhuratā āsevanā bhāvanā bahulīkammaṃ|རྒྱུན་མི་འཆད་པར་བྱེད་པ། མི་ཞུམ་པའི་འཇུག་པ། འདུན་པ་མི་གཏོང་བ། ཁུར་མི་འདོར་བ། ཀུན་ཏུ་བསྟེན་པ། བསྒོམ་པ། མང་དུ་བྱ་བ
vijjāti|རིག་པ་ཞེས་པ
tisso vijjā|རིག་པ་གསུམ
pubbenivāsānussati ñāṇaṃ vijjā|སྔོན་གནས་རྗེས་སུ་དྲན་པའི་ཡེ་ཤེས་ཀྱི་རིག་པ
sattānaṃ cutūpapāte ñāṇaṃ vijjā|སེམས་ཅན་རྣམས་འཆི་འཕོ་དང་སྐྱེ་བ་ཤེས་པའི་རིག་པ
āsavānaṃ khaye ñāṇaṃ vijjā|ཟག་པ་རྣམས་ཟད་པ་ཤེས་པའི་རིག་པ
vimuttīti|རྣམ་པར་གྲོལ་བ་ཞེས་པ
dve vimuttiyo|རྣམ་པར་གྲོལ་བ་གཉིས
cittassa adhimutti|སེམས་ཀྱི་མོས་པ
nibbānañca|མྱ་ངན་ལས་འདས་པ་ཡང་ངོ
khaye ñāṇanti|ཟད་པ་ཤེས་པ་ཞེས་པ
maggasamaṅgissa ñāṇaṃ|ལམ་དང་ལྡན་པའི་ཡེ་ཤེས
anuppāde ñāṇanti|མི་སྐྱེ་བ་ཤེས་པ་ཞེས་པ
phalasamaṅgissa ñāṇaṃ|འབྲས་བུ་དང་ལྡན་པའི་ཡེ་ཤེས
nikkhepakaṇḍaṃ niṭṭhitaṃ|བསྡུ་བའི་ལེའུ་རྫོགས་སོ
"""))
for _head, _bo in [("uppannānaṃ pāpakānaṃ akusalānaṃ dhammānaṃ pahānāya", "སྡིག་པ་མི་དགེ་བའི་ཆོས་སྐྱེས་པ་རྣམས་སྤང་བའི་ཕྱིར"),
                   ("anuppannānaṃ kusalānaṃ dhammānaṃ uppādāya", "དགེ་བའི་ཆོས་མ་སྐྱེས་པ་རྣམས་བསྐྱེད་པའི་ཕྱིར")]:
    X[f"{_head} chandaṃ janeti vāyamati vīriyaṃ ārabhati cittaṃ paggaṇhāti padahati"] = _bo + "་" + _STRIVE
X["uppannānaṃ kusalānaṃ dhammānaṃ ṭhitiyā asammosāya bhiyyobhāvāya vepullāya bhāvanāya"] = (
    "དགེ་བའི་ཆོས་སྐྱེས་པ་རྣམས་གནས་པ་དང་མི་བརྗེད་པ་དང་འཕེལ་བ་དང་རྒྱས་པ་དང་བསྒོམ་པ")
X["pāripūriyā chandaṃ janeti vāyamati vīriyaṃ ārabhati cittaṃ paggaṇhāti padahati"] = "ཡོངས་སུ་རྫོགས་པའི་ཕྱིར་" + _STRIVE
