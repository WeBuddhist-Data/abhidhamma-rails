"""Chapter 15: analytical knowledges."""
from lex import table

ROUND = ["བསྡུས་པའི", "བདེན་པའི", "རྒྱུའི", "ཆོས་ཀྱི", "རྟེན་ཅིང་འབྲེལ་འབྱུང་གི", "ལུང་གི", "དགེ་བའི", "མི་དགེ་བའི", "རྣམ་སྨིན་གྱི", "བྱ་བའི"]
HEADS = {}
for i, b in enumerate(ROUND):
    HEADS[f"2-15-1-{i+1}-0" if i < 6 else f"2-15-2-{i-5}-0"] = b + "་སྐབས།"
X = {}
for p, b in zip(["saṅgahavāro", "saccavāro", "hetuvāro", "dhammavāro", "paṭiccasamuppādavāro", "pariyattivāro"], ROUND):
    X[f"ayaṃ {p}"] = f"འདི་ནི་{b}་སྐབས་སོ"
ART = "དོན་སོ་སོ་ཡང་དག་པར་རིག་པ"
DHA = "ཆོས་སོ་སོ་ཡང་དག་པར་རིག་པ"
NIR = "ངེས་པའི་ཚིག་སོ་སོ་ཡང་དག་པར་རིག་པ"
PAT = "སྤོབས་པ་སོ་སོ་ཡང་དག་པར་རིག་པ"
for p, b in [("jarāmaraṇ", "རྒ་ཤི"), ("saṅkhār", "འདུ་བྱེད")]:
    pass
for p, b in [("jātiyā", "སྐྱེ་བ"), ("bhave", "སྲིད་པ"), ("upādāne", "ལེན་པ"), ("taṇhāya", "སྲེད་པ"), ("vedanāya", "ཚོར་བ"), ("phasse", "རེག་པ"),
             ("saḷāyatane", "སྐྱེ་མཆེད་དྲུག"), ("nāmarūpe", "མིང་གཟུགས"), ("viññāṇe", "རྣམ་ཤེས")]:
    X[f"{p} ñāṇaṃ"] = f"{b}་ཤེས་པ་དང"
for loc, sam, nirodh, nom, b in [("jarāmaraṇe", "jarāmaraṇasamudaye", "jarāmaraṇanirodhe", "jarāmaraṇanirodhagāminiyā", "རྒ་ཤི"),
                                 ("saṅkhāresu", "saṅkhārasamudaye", "saṅkhāranirodhe", "saṅkhāranirodhagāminiyā", "འདུ་བྱེད"),
                                 ("dukkhe", "dukkhasamudaye", "dukkhanirodhe", "dukkhanirodhagāminiyā", "སྡུག་བསྔལ")]:
    X[f"{loc} ñāṇaṃ atthapaṭisambhidā"] = f"{b}་ཤེས་པ་ནི་{ART}འོ"
    X[f"{sam} ñāṇaṃ dhammapaṭisambhidā"] = f"{b}་ཀུན་འབྱུང་ཤེས་པ་ནི་{DHA}འོ"
    X[f"{nirodh} ñāṇaṃ atthapaṭisambhidā"] = f"{b}་འགོག་པ་ཤེས་པ་ནི་{ART}འོ"
    X[f"{nom} paṭipadāya ñāṇaṃ dhammapaṭisambhidā"] = f"{b}་འགོག་པར་འགྲོ་བའི་ལམ་ཤེས་པ་ནི་{DHA}འོ"
VIP = "གང་གི་ཚེ་"
X.update(table(f"""
catasso paṭisambhidā|སོ་སོ་ཡང་དག་པར་རིག་པ་བཞི་ནི
atthe ñāṇaṃ atthapaṭisambhidā|དོན་ཤེས་པ་ནི་{ART}འོ
dhamme ñāṇaṃ dhammapaṭisambhidā|ཆོས་ཤེས་པ་ནི་{DHA}འོ
tatra dhammaniruttābhilāpe ñāṇaṃ niruttipaṭisambhidā|དེ་ལ་ཆོས་ཀྱི་ངེས་པའི་ཚིག་བརྗོད་པ་ཤེས་པ་ནི་{NIR}འོ
ñāṇesu ñāṇaṃ paṭibhānapaṭisambhidā|ཤེས་པ་རྣམས་ཤེས་པ་ནི་{PAT}འོ
dhammapaṭisambhidā niruttipaṭisambhidā|{DHA}་དང་{NIR}
hetumhi ñāṇaṃ dhammapaṭisambhidā|རྒྱུ་ཤེས་པ་ནི་{DHA}འོ
hetuphale ñāṇaṃ atthapaṭisambhidā|རྒྱུའི་འབྲས་བུ་ཤེས་པ་ནི་{ART}འོ
ye dhammā jātā bhūtā sañjātā nibbattā abhinibbattā pātubhūtā|ཆོས་གང་དག་སྐྱེས། འབྱུང་། ཡང་དག་པར་སྐྱེས། གྲུབ། མངོན་པར་གྲུབ། བྱུང་བར་གྱུར་པ
imesu dhammesu ñāṇaṃ atthapaṭisambhidā|ཆོས་འདི་དག་ཤེས་པ་ནི་{ART}འོ
yamhā dhammā te dhammā jātā bhūtā sañjātā nibbattā abhinibbattā pātubhūtā|ཆོས་གང་ལས་ཆོས་དེ་དག་སྐྱེས། འབྱུང་། ཡང་དག་པར་སྐྱེས། གྲུབ། མངོན་པར་གྲུབ། བྱུང་བར་གྱུར་པ
tesu dhammesu ñāṇaṃ dhammapaṭisambhidā|ཆོས་དེ་དག་ཤེས་པ་ནི་{DHA}འོ
tattha katamā dhammapaṭisambhidā|དེ་ལ་{DHA}་གང་ཞེ་ན
idha bhikkhu dhammaṃ jānāti|འདི་ན་དགེ་སློང་ཆོས་ཤེས་ཏེ
suttaṃ geyyaṃ veyyākaraṇaṃ gāthaṃ udānaṃ itivuttakaṃ jātakaṃ abbhutadhammaṃ vedallaṃ|མདོའི་སྡེ། དབྱངས་ཀྱིས་བསྙད་པའི་སྡེ། ལུང་བསྟན་པའི་སྡེ། ཚིགས་སུ་བཅད་པའི་སྡེ། ཆེད་དུ་བརྗོད་པའི་སྡེ། འདི་སྐད་བརྗོད་པའི་སྡེ། སྐྱེས་པ་རབས་ཀྱི་སྡེ། རྨད་དུ་བྱུང་བའི་སྡེ། རྣམ་པར་འཐག་པའི་སྡེ
so tassa tasseva bhāsitassa atthaṃ jānāti|དེས་གསུངས་པ་དེ་དང་དེའི་དོན་ཤེས་ཏེ
ayaṃ imassa bhāsitassa attho|འདི་ནི་གསུངས་པ་འདིའི་དོན་ཏོ
imesu dhammesu ñāṇaṃ dhammapaṭisambhidā|ཆོས་འདི་དག་ཤེས་པ་ནི་{DHA}འོ
tesaṃ vipāke ñāṇaṃ atthapaṭisambhidā|དེ་དག་གི་རྣམ་སྨིན་ཤེས་པ་ནི་{ART}འོ
yāya niruttiyā tesaṃ dhammānaṃ paññatti hoti|ངེས་པའི་ཚིག་གང་གིས་ཆོས་དེ་དག་གདགས་པར་འགྱུར་བ
yena ñāṇena tāni ñāṇāni jānāti|ཤེས་པ་གང་གིས་ཤེས་པ་དེ་དག་ཤེས་པ
imāni ñāṇāni idamatthajotakānī|ཤེས་པ་འདི་དག་གིས་དོན་འདི་གསལ་བར་བྱེད་པའོ
yāya niruttiyā tesaṃ dhammānaṃ paññatti hoti tatra dhammaniruttābhilāpe ñāṇaṃ niruttipaṭisambhidā|ངེས་པའི་ཚིག་གང་གིས་ཆོས་དེ་དག་གདགས་པར་འགྱུར་བ་དེའི་ཆོས་ཀྱི་ངེས་པའི་ཚིག་བརྗོད་པ་ཤེས་པ་ནི་{NIR}འོ
upekkhāsahagataṃ diṭṭhigatasampayuttaṃ|བཏང་སྙོམས་དང་ལྡན་པ་ལྟ་བར་གྱུར་པ་དང་མཚུངས་པར་ལྡན་པ
upekkhāsahagataṃ diṭṭhigatasampayuttaṃ sasaṅkhārena|བཏང་སྙོམས་དང་ལྡན་པ་ལྟ་བར་གྱུར་པ་དང་མཚུངས་པར་ལྡན་པ་འདུ་བྱེད་དང་བཅས་པས
upekkhāsahagataṃ vicikicchāsampayuttaṃ|བཏང་སྙོམས་དང་ལྡན་པ་ཐེ་ཚོམ་དང་མཚུངས་པར་ལྡན་པ
upekkhāsahagataṃ uddhaccasampayuttaṃ rūpārammaṇaṃ vā|བཏང་སྙོམས་དང་ལྡན་པ་རྒོད་པ་དང་མཚུངས་པར་ལྡན་པ་གཟུགས་ལ་དམིགས་པའམ
yasmiṃ samaye kāmāvacarassa kusalassa kammassa katattā upacitattā vipākaṃ cakkhuviññāṇaṃ uppannaṃ|{VIP}འདོད་པ་ན་སྤྱོད་པའི་དགེ་བའི་ལས་བྱས་པ་དང་བསགས་པའི་ཕྱིར་རྣམ་པར་སྨིན་པ་མིག་གི་རྣམ་པར་ཤེས་པ་སྐྱེས་པ
yasmiṃ samaye|གང་གི་ཚེ
kāmāvacarassa kusalassa kammassa katattā upacitattā vipākaṃ sotaviññāṇaṃ uppannaṃ hoti upekkhāsahagataṃ saddārammaṇaṃ|འདོད་པ་ན་སྤྱོད་པའི་དགེ་བའི་ལས་བྱས་པ་དང་བསགས་པའི་ཕྱིར་རྣམ་པར་སྨིན་པ་རྣ་བའི་རྣམ་པར་ཤེས་པ་བཏང་སྙོམས་དང་ལྡན་པ་སྒྲ་ལ་དམིགས་པ་སྐྱེས་པ
yasmiṃ samaye kāmāvacarassa kusalassa kammassa katattā upacitattā vipākā manodhātu uppannā hoti upekkhāsahagatā rūpārammaṇā vā|{VIP}འདོད་པ་ན་སྤྱོད་པའི་དགེ་བའི་ལས་བྱས་པ་དང་བསགས་པའི་ཕྱིར་རྣམ་པར་སྨིན་པ་ཡིད་ཀྱི་ཁམས་བཏང་སྙོམས་དང་ལྡན་པ་གཟུགས་ལ་དམིགས་པའམ་སྐྱེས་པ
yasmiṃ samaye kāmāvacarassa kusalassa kammassa katattā upacitattā vipākā manoviññāṇadhātu uppannā hoti somanassasahagatā rūpārammaṇā|{VIP}འདོད་པ་ན་སྤྱོད་པའི་དགེ་བའི་ལས་བྱས་པ་དང་བསགས་པའི་ཕྱིར་རྣམ་པར་སྨིན་པ་ཡིད་ཀྱི་རྣམ་པར་ཤེས་པའི་ཁམས་ཡིད་བདེ་དང་ལྡན་པ་གཟུགས་ལ་དམིགས་པ་སྐྱེས་པ
yasmiṃ samaye kāmāvacarassa kusalassa kammassa katattā upacitattā vipākā manoviññāṇadhātu uppannā hoti upekkhāsahagatā rūpārammaṇā|{VIP}འདོད་པ་ན་སྤྱོད་པའི་དགེ་བའི་ལས་བྱས་པ་དང་བསགས་པའི་ཕྱིར་རྣམ་པར་སྨིན་པ་ཡིད་ཀྱི་རྣམ་པར་ཤེས་པའི་ཁམས་བཏང་སྙོམས་དང་ལྡན་པ་གཟུགས་ལ་དམིགས་པ་སྐྱེས་པ
hoti somanassasahagatā ñāṇasampayuttā|ཡིད་བདེ་དང་ལྡན་པ་ཤེས་པ་དང་མཚུངས་པར་ལྡན་པ་སྐྱེས་པ
tasseva lokuttarassa kusalassa kammassa katattā bhāvitattā vipākaṃ vivicceva kāmehi|འཇིག་རྟེན་ལས་འདས་པའི་དགེ་བའི་ལས་དེ་ཉིད་བྱས་པ་དང་བསྒོམས་པའི་ཕྱིར་རྣམ་པར་སྨིན་པ་འདོད་པ་རྣམས་ལས་དབེན་པ་ཉིད
yasmiṃ samaye akusalassa kammassa katattā upacitattā vipākaṃ cakkhuviññāṇaṃ uppannaṃ hoti upekkhāsahagataṃ rūpārammaṇaṃ|{VIP}མི་དགེ་བའི་ལས་བྱས་པ་དང་བསགས་པའི་ཕྱིར་རྣམ་པར་སྨིན་པ་མིག་གི་རྣམ་པར་ཤེས་པ་བཏང་སྙོམས་དང་ལྡན་པ་གཟུགས་ལ་དམིགས་པ་སྐྱེས་པ
yasmiṃ samaye akusalassa kammassa katattā upacitattā vipākā manodhātu uppannā hoti upekkhāsahagatā rūpārammaṇā vā|{VIP}མི་དགེ་བའི་ལས་བྱས་པ་དང་བསགས་པའི་ཕྱིར་རྣམ་པར་སྨིན་པ་ཡིད་ཀྱི་ཁམས་བཏང་སྙོམས་དང་ལྡན་པ་གཟུགས་ལ་དམིགས་པའམ་སྐྱེས་པ
yasmiṃ samaye manodhātu uppannā hoti kiriyā neva kusalā nākusalā na ca kammavipākā upekkhāsahagatā rūpārammaṇā vā|{VIP}ཡིད་ཀྱི་ཁམས་བྱ་བ། དགེ་བའང་མིན་མི་དགེ་བའང་མིན་ལས་ཀྱི་རྣམ་སྨིན་ཡང་མིན་པ། བཏང་སྙོམས་དང་ལྡན་པ་གཟུགས་ལ་དམིགས་པའམ་སྐྱེས་པ
yasmiṃ samaye manoviññāṇadhātu uppannā hoti kiriyā neva kusalā nākusalā na ca kammavipākā somanassasahagatā rūpārammaṇā vā|{VIP}ཡིད་ཀྱི་རྣམ་པར་ཤེས་པའི་ཁམས་བྱ་བ། དགེ་བའང་མིན་མི་དགེ་བའང་མིན་ལས་ཀྱི་རྣམ་སྨིན་ཡང་མིན་པ། ཡིད་བདེ་དང་ལྡན་པ་གཟུགས་ལ་དམིགས་པའམ་སྐྱེས་པ
yasmiṃ samaye manoviññāṇadhātu uppannā hoti kiriyā neva kusalā nākusalā na ca kammavipākā somanassasahagatā ñāṇasampayuttā|{VIP}ཡིད་ཀྱི་རྣམ་པར་ཤེས་པའི་ཁམས་བྱ་བ། དགེ་བའང་མིན་མི་དགེ་བའང་མིན་ལས་ཀྱི་རྣམ་སྨིན་ཡང་མིན་པ། ཡིད་བདེ་དང་ལྡན་པ་ཤེས་པ་དང་མཚུངས་པར་ལྡན་པ་སྐྱེས་པ
rūpāvacaraṃ jhānaṃ bhāveti|གཟུགས་ན་སྤྱོད་པའི་བསམ་གཏན་བསྒོམ
arūpāvacaraṃ jhānaṃ bhāveti kiriyaṃ neva kusalaṃ nākusalaṃ na ca kammavipākaṃ diṭṭhadhammasukhavihāraṃ|གཟུགས་མེད་ན་སྤྱོད་པའི་བསམ་གཏན་བྱ་བ། དགེ་བའང་མིན་མི་དགེ་བའང་མིན་ལས་ཀྱི་རྣམ་སྨིན་ཡང་མིན་པ། མཐོང་བའི་ཆོས་ལ་བདེ་བར་གནས་པ་བསྒོམ
catutthaṃ jhānaṃ upasampajja|བསམ་གཏན་བཞི་པ་ཉེ་བར་བསྒྲུབས་ཏེ
kāmāvacarakusalato catūsu ñāṇasampayuttesu cittuppādesu|འདོད་པ་ན་སྤྱོད་པའི་དགེ་བ་ལས་ཤེས་པ་དང་མཚུངས་པར་ལྡན་པའི་སེམས་བསྐྱེད་པ་བཞི་དང
kiriyato catūsu ñāṇasampayuttesu cittuppādesu uppajjanti|བྱ་བ་ལས་ཤེས་པ་དང་མཚུངས་པར་ལྡན་པའི་སེམས་བསྐྱེད་པ་བཞི་ལ་སྐྱེའོ
atthapaṭisambhidā etesu ceva uppajjati|{ART}་འདི་དག་ལ་ཡང་སྐྱེ་ཞིང་
catūsu maggesu catūsu phalesu ca uppajjati|ལམ་བཞི་དང་འབྲས་བུ་བཞི་ལ་ཡང་སྐྱེའོ
atthapaṭisambhidā siyā ācayagāminī|{ART}་ནི་ལ་ལ་འཕེལ་བར་འགྲོ་བ
"""))
