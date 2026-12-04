"""Chapter 5, Indriyavibhanga."""
from lex import SYN, table, reader

X = table("""
bāvīsatindriyāni|དབང་པོ་ཉི་ཤུ་རྩ་གཉིས་ནི
yaṃ itthiyā itthiliṅgaṃ itthinimittaṃ itthikuttaṃ itthākappo itthattaṃ itthibhāvo|བུད་མེད་ཀྱི་བུད་མེད་ཀྱི་རྟགས། བུད་མེད་ཀྱི་མཚན་མ། བུད་མེད་ཀྱི་བྱ་བྱེད། བུད་མེད་ཀྱི་ཆ་བྱད། བུད་མེད་ཉིད། བུད་མེད་ཀྱི་ངོ་བོ་གང་ཡིན་པ
yaṃ purisassa purisaliṅgaṃ purisanimittaṃ purisakuttaṃ purisākappo purisattaṃ purisabhāvo|སྐྱེས་པའི་སྐྱེས་པའི་རྟགས། སྐྱེས་པའི་མཚན་མ། སྐྱེས་པའི་བྱ་བྱེད། སྐྱེས་པའི་ཆ་བྱད། སྐྱེས་པ་ཉིད། སྐྱེས་པའི་ངོ་བོ་གང་ཡིན་པ
jīvitindriyaṃ duvidhena|སྲོག་གི་དབང་པོ་ནི་རྣམ་པ་གཉིས་ཏེ
atthi rūpajīvitindriyaṃ|གཟུགས་ཀྱི་སྲོག་གི་དབང་པོ་ཡང་ཡོད
atthi arūpajīvitindriyaṃ|གཟུགས་མེད་ཀྱི་སྲོག་གི་དབང་པོ་ཡང་ཡོད
tattha katamaṃ rūpajīvitindriyaṃ|དེ་ལ་གཟུགས་ཀྱི་སྲོག་གི་དབང་པོ་གང་ཞེ་ན
rūpajīvitindriyaṃ|གཟུགས་ཀྱི་སྲོག་གི་དབང་པོ
tattha katamaṃ arūpajīvitindriyaṃ|དེ་ལ་གཟུགས་མེད་ཀྱི་སྲོག་གི་དབང་པོ་གང་ཞེ་ན
yo tesaṃ arūpīnaṃ dhammānaṃ āyu ṭhiti yapanā yāpanā iriyanā vattanā pālanā jīvitaṃ jīvitindriyaṃ|གཟུགས་མེད་པའི་ཆོས་དེ་དག་གི་ཚེ། གནས་པ། འཚོ་བ། འཚོ་བར་བྱེད་པ། འཇུག་པ། རྒྱུན་འཇུག་པ། སྐྱོང་བ། གསོན་པ། སྲོག་གི་དབང་པོ་གང་ཡིན་པ
arūpajīvatindriyaṃ|གཟུགས་མེད་ཀྱི་སྲོག་གི་དབང་པོ
yaṃ cetasikaṃ asātaṃ cetasikaṃ dukkhaṃ cetosamphassajaṃ asātaṃ|སེམས་ཀྱི་མི་སིམ་པ། སེམས་ཀྱི་སྡུག་བསྔལ། སེམས་ཀྱི་འདུས་ཏེ་རེག་པ་ལས་སྐྱེས་པའི་མི་སིམ་པ
yā tesaṃ dhammānaṃ anaññātānaṃ adiṭṭhānaṃ appattānaṃ aviditānaṃ asacchikatānaṃ sacchikiriyāya paññā pajānanā|མ་ཤེས་པ། མ་མཐོང་བ། མ་ཐོབ་པ། མ་རིག་པ། མངོན་སུམ་དུ་མ་བྱས་པའི་ཆོས་དེ་དག་མངོན་སུམ་དུ་བྱ་བའི་ཕྱིར་ཤེས་རབ། རབ་ཏུ་ཤེས་པ
yā tesaṃ dhammānaṃ ñātānaṃ diṭṭhānaṃ pattānaṃ viditānaṃ sacchikatānaṃ sacchikiriyāya paññā pajānanā|ཤེས་པ། མཐོང་བ། ཐོབ་པ། རིག་པ། མངོན་སུམ་དུ་བྱས་པའི་ཆོས་དེ་དག་མངོན་སུམ་དུ་བྱ་བའི་ཕྱིར་ཤེས་རབ། རབ་ཏུ་ཤེས་པ
yā tesaṃ dhammānaṃ aññātāvīnaṃ diṭṭhānaṃ pattānaṃ viditānaṃ sacchikatānaṃ|ཀུན་ཤེས་པ་དང་ལྡན་པ། མཐོང་བ། ཐོབ་པ། རིག་པ། མངོན་སུམ་དུ་བྱས་པའི་ཆོས་དེ་དག
sacchikiriyāya paññā pajānanā|མངོན་སུམ་དུ་བྱ་བའི་ཕྱིར་ཤེས་རབ། རབ་ཏུ་ཤེས་པ
idaṃ vuccati aññindriyaṃ|འདི་ནི་ཀུན་ཤེས་པའི་དབང་པོ་ཞེས་བྱའོ
domanassindriyaṃ siyā parittārammaṇaṃ siyā mahaggatārammaṇaṃ|ཡིད་མི་བདེ་བའི་དབང་པོ་ནི་ལ་ལ་ཆུང་ངུ་ལ་དམིགས་པ་ཡིན། ལ་ལ་རྒྱ་ཆེན་པོར་གྱུར་པ་ལ་དམིགས་པ་ཡིན
""")
IND = [("cakkhundriyaṃ", "མིག་གི"), ("sotindriyaṃ", "རྣ་བའི"), ("manindriyaṃ", "ཡིད་ཀྱི"), ("itthindriyaṃ", "མོའི"),
       ("purisindriyaṃ", "ཕོའི"), ("jīvitindriyaṃ", "སྲོག་གི"), ("sukhindriyaṃ", "བདེ་བའི"), ("dukkhindriyaṃ", "སྡུག་བསྔལ་གྱི"),
       ("somanassindriyaṃ", "ཡིད་བདེ་བའི"), ("domanassindriyaṃ", "ཡིད་མི་བདེ་བའི"), ("upekkhindriyaṃ", "བཏང་སྙོམས་ཀྱི"),
       ("saddhindriyaṃ", "དད་པའི"), ("vīriyindriyaṃ", "བརྩོན་འགྲུས་ཀྱི"), ("satindriyaṃ", "དྲན་པའི"),
       ("samādhindriyaṃ", "ཏིང་ངེ་འཛིན་གྱི"), ("paññindriyaṃ", "ཤེས་རབ་ཀྱི"),
       ("anaññātaññassāmītindriyaṃ", "མ་ཤེས་པ་ཤེས་པར་བྱའོ་སྙམ་པའི"), ("aññindriyaṃ", "ཀུན་ཤེས་པའི"),
       ("aññātāvindriyaṃ", "ཀུན་ཤེས་པ་དང་ལྡན་པའི")]
for p, g in IND:
    X["tattha katamaṃ " + p] = f"དེ་ལ་{g}་དབང་པོ་གང་ཞེ་ན"
NUM = ["ekavidhena", "duvidhena", "tividhena", "catubbidhena", "pañcavidhena", "chabbidhena", "sattavidhena",
       "aṭṭhavidhena", "navavidhena", "dasavidhena", "bahuvidhena"]
OF = ["རྣམ་པ་གཅིག་གི", "རྣམ་པ་གཉིས་ཀྱི", "རྣམ་པ་གསུམ་གྱི", "རྣམ་པ་བཞིའི", "རྣམ་པ་ལྔའི", "རྣམ་པ་དྲུག་གི", "རྣམ་པ་བདུན་གྱི",
      "རྣམ་པ་བརྒྱད་ཀྱི", "རྣམ་པ་དགུའི", "རྣམ་པ་བཅུའི", "རྣམ་པ་དུ་མའི"]
for n, o in zip(NUM, OF):
    X[f"{n} manindriyaṃ"] = f"{o}་སྒོ་ནས་ཡིད་ཀྱི་དབང་པོ་ནི"
    X[f"evaṃ {n} manindriyaṃ"] = f"དེ་ལྟར་{o}་སྒོ་ནས་ཡིད་ཀྱི་དབང་པོའོ"
LEX = dict(SYN)
LEX.update(table("""
yā saddhā|དད་པ་གང་
saddahanā|ཡིད་ཆེས་པ
okappanā|རྣམ་པར་ཡིད་ཆེས་པ
abhippasādo|མངོན་པར་དང་བ
yo cetasiko vīriyārambho|སེམས་ཀྱི་བརྩོན་འགྲུས་རྩོམ་པ་གང་
nikkamo|ངེས་པར་འབྱུང་བ
parakkamo|པ་རོལ་གནོན་པ
uyyāmo|འབད་པ
vāyāmo|རྩོལ་བ
ussāho|སྤྲོ་བ
ussoḷhī|ལྷག་པར་སྤྲོ་བ
thāmo|མཐུ་སྟོབས
ṭhiti|གནས་པ
asithilaparakkamatā|ལྷོད་པ་མེད་པའི་བརྩོན་པ་ཉིད
anikkhittachandatā|འདུན་པ་མི་གཏོང་བ་ཉིད
yā sati|དྲན་པ་གང་
anussati|རྗེས་སུ་དྲན་པ
paṭissati|སོ་སོར་དྲན་པ
sati|དྲན་པ
saraṇatā|དྲན་པ་ཉིད
dhāraṇatā|འཛིན་པ་ཉིད
apilāpanatā|མི་འཕྱོ་བ་ཉིད
asammussanatā|མི་བརྗེད་པ་ཉིད
satindriyaṃ|དྲན་པའི་དབང་པོ
satibalaṃ|དྲན་པའི་སྟོབས
sammāsati|ཡང་དག་པའི་དྲན་པ
yā cittassa ṭhiti|སེམས་ཀྱི་གནས་པ་གང་
saṇṭhiti|ཡང་དག་པར་གནས་པ
avaṭṭhiti|ངེས་པར་གནས་པ
avisāhāro|མི་འཕྲོ་བ
avikkhepo|རྣམ་པར་མི་གཡེང་བ
avisāhaṭamānasatā|ཡིད་མི་འཕྲོ་བ་ཉིད
"""))
_read = reader(LEX)


def translate(s):
    return _read(s)
