"""Chapters 7-9: foundations of mindfulness, right strivings, bases of power."""
import re

from lex import SYN, table, reader
from glossary import adj

HEADS = {"2-7-1-1-0": "ལུས་ཀྱི་རྗེས་སུ་ལྟ་བའི་བསྟན་པ།", "2-7-1-2-0": "ཚོར་བའི་རྗེས་སུ་ལྟ་བའི་བསྟན་པ།",
         "2-7-1-3-0": "སེམས་ཀྱི་རྗེས་སུ་ལྟ་བའི་བསྟན་པ།", "2-7-1-4-0": "ཆོས་ཀྱི་རྗེས་སུ་ལྟ་བའི་བསྟན་པ།"}
for n, name in enumerate(["འདུན་པའི", "བརྩོན་འགྲུས་ཀྱི", "སེམས་ཀྱི", "དཔྱོད་པའི"], 1):
    HEADS[f"2-9-1-{n}-0"] = HEADS[f"2-9-2-{n}-0"] = name + "་རྫུ་འཕྲུལ་གྱི་རྐང་པ།"

X = {}
ARDENT = "བརྩོན་པ་དང་ཤེས་བཞིན་དང་དྲན་པ་དང་ལྡན་པ"
SUBDUE = "འཇིག་རྟེན་གྱི་བརྣབ་སེམས་དང་ཡིད་མི་བདེ་བ་བཏུལ་ཏེ"
FOUR = [("kāye kāyānupassī", "ལུས་ལ་ལུས་ཀྱི་རྗེས་སུ་ལྟ་ཞིང་"), ("vedanāsu vedanānupassī", "ཚོར་བ་རྣམས་ལ་ཚོར་བའི་རྗེས་སུ་ལྟ་ཞིང་"),
        ("citte cittānupassī", "སེམས་ལ་སེམས་ཀྱི་རྗེས་སུ་ལྟ་ཞིང་"), ("dhammesu dhammānupassī", "ཆོས་རྣམས་ལ་ཆོས་ཀྱི་རྗེས་སུ་ལྟ་ཞིང་")]
SIDE = [("", ""), ("ajjhattaṃ ", "ནང་གི་"), ("bahiddhā ", "ཕྱི་རོལ་གྱི་"), ("ajjhattabahiddhā ", "ཕྱི་ནང་གི་")]
for p, b in FOUR:
    X[p] = b.rstrip("་")
    for sp, sb in SIDE:
        full, bo = sp + p, sb + b
        X[f"{full} viharati"] = bo + "གནས"
        X[f"{full} viharati ātāpī sampajāno satimā vineyya loke abhijjhādomanassaṃ"] = f"{SUBDUE}་{bo}{ARDENT}་གནས"
        X[f"idha bhikkhu {full} viharati"] = "འདི་ན་དགེ་སློང་" + bo + "གནས"
        X[f"idha bhikkhu {full} viharati ātāpī sampajāno satimā"] = f"འདི་ན་དགེ་སློང་{bo}{ARDENT}་གནས"
        X[f"idha bhikkhu {full} viharati ātāpī sampajāno satimā vineyya loke abhijjhādomanassaṃ"] = f"འདི་ན་དགེ་སློང་{SUBDUE}་{bo}{ARDENT}་གནས"
        X[f"{full} viharati ātāpī sampajāno satimā"] = f"{bo}{ARDENT}་གནས"
        X[f"kathañca bhikkhu {full} viharati"] = f"དགེ་སློང་ཇི་ལྟར་{bo}གནས་ཤེ་ན"
        X[f"evaṃ bhikkhu {full} viharati ātāpī sampajāno satimā vineyya loke abhijjhādomanassaṃ"] = f"དེ་ལྟར་དགེ་སློང་{SUBDUE}་{bo}{ARDENT}་གནས་སོ"
# split lines
X.update(table("""
cattāro satipaṭṭhānā|དྲན་པ་ཉེ་བར་གཞག་པ་བཞི་ནི
idha bhikkhu ajjhattaṃ kāye kāyānupassī viharati bahiddhā kāye kāyānupassī viharati|འདི་ན་དགེ་སློང་ནང་གི་ལུས་ལ་ལུས་ཀྱི་རྗེས་སུ་ལྟ་ཞིང་གནས། ཕྱི་རོལ་གྱི་ལུས་ལ་ལུས་ཀྱི་རྗེས་སུ་ལྟ་ཞིང་གནས
ajjhattabahiddhā kāye kāyānupassī viharati ātāpī sampajāno satimā vineyya loke abhijjhādomanassaṃ|འཇིག་རྟེན་གྱི་བརྣབ་སེམས་དང་ཡིད་མི་བདེ་བ་བཏུལ་ཏེ་ཕྱི་ནང་གི་ལུས་ལ་ལུས་ཀྱི་རྗེས་སུ་ལྟ་ཞིང་བརྩོན་པ་དང་ཤེས་བཞིན་དང་དྲན་པ་དང་ལྡན་པར་གནས
ajjhattaṃ vedanāsu vedanānupassī viharati bahiddhā vedanāsu vedanānupassī viharati ajjhattabahiddhā vedanāsu vedanānupassī viharati|ནང་གི་ཚོར་བ་རྣམས་དང་ཕྱི་རོལ་གྱི་ཚོར་བ་རྣམས་དང་ཕྱི་ནང་གི་ཚོར་བ་རྣམས་ལ་ཚོར་བའི་རྗེས་སུ་ལྟ་ཞིང་གནས
ātāpī sampajāno satimā vineyya loke abhijjhādomanassaṃ|འཇིག་རྟེན་གྱི་བརྣབ་སེམས་དང་ཡིད་མི་བདེ་བ་བཏུལ་ཏེ་བརྩོན་པ་དང་ཤེས་བཞིན་དང་དྲན་པ་དང་ལྡན་པ
ajjhattaṃ citte cittānupassī viharati bahiddhā citte cittānupassī viharati|ནང་གི་སེམས་དང་ཕྱི་རོལ་གྱི་སེམས་ལ་སེམས་ཀྱི་རྗེས་སུ་ལྟ་ཞིང་གནས
ajjhattaṃ dhammesu dhammānupassī viharati bahiddhā dhammesu dhammānupassī viharati ajjhattabahiddhā|ནང་གི་ཆོས་རྣམས་དང་ཕྱི་རོལ་གྱི་ཆོས་རྣམས་ལ་ཆོས་ཀྱི་རྗེས་སུ་ལྟ་ཞིང་གནས། ཕྱི་ནང་གི
dhammesu dhammānupassī viharati ātāpī sampajāno satimā vineyya loke abhijjhādomanassaṃ|འཇིག་རྟེན་གྱི་བརྣབ་སེམས་དང་ཡིད་མི་བདེ་བ་བཏུལ་ཏེ་ཆོས་རྣམས་ལ་ཆོས་ཀྱི་རྗེས་སུ་ལྟ་ཞིང་བརྩོན་པ་དང་ཤེས་བཞིན་དང་དྲན་པ་དང་ལྡན་པར་གནས
idha bhikkhu ajjhattaṃ kāyaṃ uddhaṃ|འདི་ན་དགེ་སློང་ནང་གི་ལུས་འདི་སྟེང་དུ
pādatalā adho kesamatthakā tacapariyantaṃ pūraṃ nānappakārassa asucino paccavekkhati|རྐང་མཐིལ་ནས་ཡར་དང་སྐྲའི་རྩེ་ནས་མར། པགས་པས་མཐའ་བསྐོར་བ། མི་གཙང་བའི་རྫས་སྣ་ཚོགས་ཀྱིས་གང་བར་སོ་སོར་རྟོག་སྟེ
idha bhikkhu bahiddhā kāyaṃ uddhaṃ pādatalā adho kesamatthakā tacapariyantaṃ pūraṃ nānappakārassa asucino paccavekkhati|འདི་ན་དགེ་སློང་ཕྱི་རོལ་གྱི་ལུས་རྐང་མཐིལ་ནས་ཡར་དང་སྐྲའི་རྩེ་ནས་མར། པགས་པས་མཐའ་བསྐོར་བ། མི་གཙང་བའི་རྫས་སྣ་ཚོགས་ཀྱིས་གང་བར་སོ་སོར་རྟོག་གོ
idha bhikkhu ajjhattabahiddhā kāyaṃ uddhaṃ pādatalā adho kesamatthakā tacapariyantaṃ pūraṃ nānappakārassa asucino paccavekkhati|འདི་ན་དགེ་སློང་ཕྱི་ནང་གི་ལུས་རྐང་མཐིལ་ནས་ཡར་དང་སྐྲའི་རྩེ་ནས་མར། པགས་པས་མཐའ་བསྐོར་བ། མི་གཙང་བའི་རྫས་སྣ་ཚོགས་ཀྱིས་གང་བར་སོ་སོར་རྟོག་གོ
atthi imasmiṃ kāye kesā lomā nakhā dantā taco maṃsaṃ nhāru aṭṭhi aṭṭhimiñjaṃ vakkaṃ hadayaṃ yakanaṃ kilomakaṃ pihakaṃ papphāsaṃ antaṃ|ལུས་འདི་ལ་སྐྲ། སྤུ། སེན་མོ། སོ། པགས་པ། ཤ རྒྱུས་པ། རུས་པ། རྐང་། མཁལ་མ། སྙིང་། མཆིན་པ། གློ་སྐྲན་སྐྱི་མོ། མཆེར་པ། གློ་བ། རྒྱུ་མ
atthissa kāye kesā lomā nakhā dantā taco maṃsaṃ nhāru aṭṭhi aṭṭhimiñjaṃ vakkaṃ hadayaṃ yakanaṃ kilomakaṃ pihakaṃ papphāsaṃ antaṃ|དེའི་ལུས་ལ་སྐྲ། སྤུ། སེན་མོ། སོ། པགས་པ། ཤ རྒྱུས་པ། རུས་པ། རྐང་། མཁལ་མ། སྙིང་། མཆིན་པ། གློ་སྐྲན་སྐྱི་མོ། མཆེར་པ། གློ་བ། རྒྱུ་མ
antaguṇaṃ udariyaṃ karīsaṃ pittaṃ semhaṃ pubbo lohitaṃ sedo medo assu vasā kheḷo siṅghāṇikā lasikā mutta|རྒྱུ་ཕྲན། ཕོ་བའི་ཟས། ཕྱི་ས། མཁྲིས་པ། བད་ཀན། རྣག ཁྲག རྔུལ། ཚིལ། མཆི་མ། ཞག མཆིལ་མ། སྣབས། ཚིགས་ཆུ། གཅིན་ཡོད་དོ
so taṃ nimittaṃ āsevati bhāveti bahulīkaroti svāvatthitaṃ vavatthapeti|དེས་མཚན་མ་དེ་བསྟེན། བསྒོམ། མང་དུ་བྱེད། ལེགས་པར་ངེས་པར་བྱས་ཏེ་འཇོག
so taṃ nimittaṃ āsevitvā bhāvetvā bahulīkaritvā svāvatthitaṃ|དེས་མཚན་མ་དེ་བསྟེན། བསྒོམས། མང་དུ་བྱས། ལེགས་པར
vavatthapetvā bahiddhā kāye cittaṃ upasaṃharati|ངེས་པར་བཞག་ནས་ཕྱི་རོལ་གྱི་ལུས་ལ་སེམས་ཉེ་བར་གཏོད
vavatthapetvā ajjhattabahiddhā kāye cittaṃ upasaṃharati|ངེས་པར་བཞག་ནས་ཕྱི་ནང་གི་ལུས་ལ་སེམས་ཉེ་བར་གཏོད
anupassīti|རྗེས་སུ་ལྟ་བ་ཞེས་བྱ་བ་ནི
tattha katamā anupassanā|དེ་ལ་རྗེས་སུ་ལྟ་བ་གང་ཞེ་ན
anupassanā|རྗེས་སུ་ལྟ་བ
ayaṃ vuccati anupassanā|འདི་ནི་རྗེས་སུ་ལྟ་བ་ཞེས་བྱའོ
imāya anupassanāya upeto hoti samupeto upāgato samupāgato upapanno sampanno samannāgato|རྗེས་སུ་ལྟ་བ་འདིས་ཉེ་བར་ལྡན། ཡང་དག་པར་ལྡན། ཉེ་བར་འོངས། ཡང་དག་པར་འོངས། ཐོབ། ཕུན་སུམ་ཚོགས། ལྡན་པར་གྱུར་པས
anupassī|རྗེས་སུ་ལྟ་བ་ཞེས་བྱའོ
viharatīti|གནས་པ་ཞེས་བྱ་བ་ནི
iriyati vattati pāleti yapeti yāpeti carati viharati|འཇུག རྒྱུན་འཇུག སྐྱོང་། འཚོ། འཚོ་བར་བྱེད། སྤྱོད། གནས་པས
viharatī|གནས་པ་ཞེས་བྱའོ
ātāpīti|བརྩོན་པ་དང་ལྡན་པ་ཞེས་བྱ་བ་ནི
tattha katamo ātāpo|དེ་ལ་བརྩོན་པ་གང་ཞེ་ན
ātāpo|བརྩོན་པ
iminā ātāpena upeto hoti samupeto upāgato samupāgato upapanno sampanno samannāgato|བརྩོན་པ་འདིས་ཉེ་བར་ལྡན། ཡང་དག་པར་ལྡན། ཉེ་བར་འོངས། ཡང་དག་པར་འོངས། ཐོབ། ཕུན་སུམ་ཚོགས། ལྡན་པར་གྱུར་པས
iminā ātāpena upeto hoti|བརྩོན་པ་འདིས་ཉེ་བར་ལྡན
ātāpī|བརྩོན་པ་དང་ལྡན་པ་ཞེས་བྱའོ
sampajānoti|ཤེས་བཞིན་དང་ལྡན་པ་ཞེས་བྱ་བ་ནི
iminā sampajaññena upeto hoti samupeto upāgato samupāgato upapanno sampanno samannāgato|ཤེས་བཞིན་འདིས་ཉེ་བར་ལྡན། ཡང་དག་པར་ལྡན། ཉེ་བར་འོངས། ཡང་དག་པར་འོངས། ཐོབ། ཕུན་སུམ་ཚོགས། ལྡན་པར་གྱུར་པས
iminā sampajaññena upeto hoti|ཤེས་བཞིན་འདིས་ཉེ་བར་ལྡན
sampajāno|ཤེས་བཞིན་དང་ལྡན་པ་ཞེས་བྱའོ
satimāti|དྲན་པ་དང་ལྡན་པ་ཞེས་བྱ་བ་ནི
imāya satiyā upeto hoti samupeto upāgato samupāgato upapanno sampanno samannāgato|དྲན་པ་འདིས་ཉེ་བར་ལྡན། ཡང་དག་པར་ལྡན། ཉེ་བར་འོངས། ཡང་དག་པར་འོངས། ཐོབ། ཕུན་སུམ་ཚོགས། ལྡན་པར་གྱུར་པས
imāya satiyā upeto hoti|དྲན་པ་འདིས་ཉེ་བར་ལྡན
satimā|དྲན་པ་དང་ལྡན་པ་ཞེས་བྱའོ
vineyya loke abhijjhādomanassanti|འཇིག་རྟེན་གྱི་བརྣབ་སེམས་དང་ཡིད་མི་བདེ་བ་བཏུལ་ཏེ་ཞེས་བྱ་བ་ནི
tattha katamo loko|དེ་ལ་འཇིག་རྟེན་གང་ཞེ་ན
sveva kāyo loko|ལུས་དེ་ཉིད་འཇིག་རྟེན་ཡིན
sāyeva vedanā loko|ཚོར་བ་དེ་ཉིད་འཇིག་རྟེན་ཡིན
taṃyeva cittaṃ loko|སེམས་དེ་ཉིད་འཇིག་རྟེན་ཡིན
teva dhammā loko|ཆོས་དེ་དག་ཉིད་འཇིག་རྟེན་ཡིན
pañcapi upādānakkhandhā loko|ཉེ་བར་ལེན་པའི་ཕུང་པོ་ལྔ་ཡང་འཇིག་རྟེན་ཡིན
loko|འཇིག་རྟེན
tattha katamā abhijjhā|དེ་ལ་བརྣབ་སེམས་གང་ཞེ་ན
iti ayañca abhijjhā idañca domanassaṃ imamhi loke vinītā honti paṭivinītā santā samitā vūpasantā atthaṅgatā|དེ་ལྟར་བརྣབ་སེམས་འདི་དང་ཡིད་མི་བདེ་བ་འདི་འཇིག་རྟེན་འདིར་བཏུལ་བ། སོ་སོར་བཏུལ་བ། ཞི་བ། ཉེ་བར་ཞི་བ། རྣམ་པར་ཞི་བ། ནུབ་པ
iti ayañca abhijjhā idañca domanassaṃ imamhi loke vinītā honti paṭivinītā|དེ་ལྟར་བརྣབ་སེམས་འདི་དང་ཡིད་མི་བདེ་བ་འདི་འཇིག་རྟེན་འདིར་བཏུལ་བ། སོ་སོར་བཏུལ་བ
santā samitā vūpasantā atthaṅgatā abbhatthaṅgatā appitā byappitā sositā visositā byantīkatā|ཞི་བ། ཉེ་བར་ཞི་བ། རྣམ་པར་ཞི་བ། ནུབ་པ། རབ་ཏུ་ནུབ་པ། བཅོམ་པ། རྣམ་པར་བཅོམ་པ། བསྐམས་པ། རྣམ་པར་བསྐམས་པ། མཐར་བྱས་པ
abbhatthaṅgatā appitā byappitā sositā visositā byantīkatā|རབ་ཏུ་ནུབ་པ། བཅོམ་པ། རྣམ་པར་བཅོམ་པ། བསྐམས་པ། རྣམ་པར་བསྐམས་པ། མཐར་བྱས་པ་ཡིན་པས
vineyya loke abhijjhādomanassa|འཇིག་རྟེན་གྱི་བརྣབ་སེམས་དང་ཡིད་མི་བདེ་བ་བཏུལ་ཏེ་ཞེས་བྱའོ
kāyānupassanāniddeso|ལུས་ཀྱི་རྗེས་སུ་ལྟ་བའི་བསྟན་པའོ
vedanānupassanāniddeso|ཚོར་བའི་རྗེས་སུ་ལྟ་བའི་བསྟན་པའོ
cittānupassanāniddeso|སེམས་ཀྱི་རྗེས་སུ་ལྟ་བའི་བསྟན་པའོ
dhammānupassanāniddeso|ཆོས་ཀྱི་རྗེས་སུ་ལྟ་བའི་བསྟན་པའོ
satipaṭṭhānaṃ|དྲན་པ་ཉེ་བར་གཞག་པ
tattha katamaṃ satipaṭṭhānaṃ|དེ་ལ་དྲན་པ་ཉེ་བར་གཞག་པ་གང་ཞེ་ན
idaṃ vuccati satipaṭṭhānaṃ|འདི་ནི་དྲན་པ་ཉེ་བར་གཞག་པ་ཞེས་བྱའོ
avasesā dhammā satipaṭṭhānasampayuttā|ཆོས་ལྷག་མ་རྣམས་ནི་དྲན་པ་ཉེ་བར་གཞག་པ་དང་མཚུངས་པར་ལྡན་པའོ
siyā vipākā siyā vipākadhammadhammā|ལ་ལ་རྣམ་པར་སྨིན་པ་ཡིན། ལ་ལ་རྣམ་པར་སྨིན་པའི་ཆོས་ཅན་ཡིན
"""))
# feelings
FE = [("sukhaṃ", "བདེ་བའི"), ("dukkhaṃ", "སྡུག་བསྔལ་བའི"), ("adukkhamasukhaṃ", "སྡུག་མིན་བདེ་མིན་གྱི")]
NOM = {"sukhaṃ": "sukhā", "dukkhaṃ": "dukkhā", "adukkhamasukhaṃ": "adukkhamasukhā"}
for kp, kb in [("", ""), ("sāmisaṃ ", "ཟང་ཟིང་དང་བཅས་པའི་"), ("nirāmisaṃ ", "ཟང་ཟིང་མེད་པའི་")]:
    for fp, fb in FE:
        o = kb + fb + "་ཚོར་བ"
        va = kp + "vā " if kp else ""
        X[f"idha bhikkhu {va}{fp} vedanaṃ vedayamāno"] = f"འདི་ན་དགེ་སློང་{o}་མྱོང་ན"
        X[f"{va}{fp} vedanaṃ vedayamāno"] = f"{o}་མྱོང་ན"
        X[f"{kp}{fp} vedanaṃ vedayāmī"] = f"བདག་{o}་མྱོང་ངོ"
        X[f"idha bhikkhu {va}{fp} vedanaṃ vedayamānaṃ"] = f"འདི་ན་དགེ་སློང་{o}་མྱོང་བའི་གཞན་ལ"
        X[f"{va}{fp} vedanaṃ vedayamānaṃ"] = f"{o}་མྱོང་བའི་གཞན་ལ"
        X[f"{kp}{fp} vedanaṃ vedayatī"] = f"འདིས་{o}་མྱོང་ངོ"
        X[f"{va}{fp} vedanaṃ"] = o
        X[f"idha bhikkhu {va}{fp} vedanaṃ"] = f"འདི་ན་དགེ་སློང་{o}"
        if kp:
            X[f"{kp.replace('aṃ ', 'ā ')}{NOM[fp]} vedanā"] = o
X["sāmisaṃ"] = "ཟང་ཟིང་དང་བཅས་པ"
X["nirāmisaṃ"] = "ཟང་ཟིང་མེད་པ"
X["ti pajānāti"] = "ཞེས་རབ་ཏུ་ཤེས"
X["nti pajānāti"] = "ཞེས་རབ་ཏུ་ཤེས"
X["pajānāti"] = "རབ་ཏུ་ཤེས"
# states of mind
MIND = [("sarāgaṃ", "འདོད་ཆགས་དང་བཅས་པ"), ("vītarāgaṃ", "འདོད་ཆགས་དང་བྲལ་བ"), ("sadosaṃ", "ཞེ་སྡང་དང་བཅས་པ"),
        ("vītadosaṃ", "ཞེ་སྡང་དང་བྲལ་བ"), ("samohaṃ", "གཏི་མུག་དང་བཅས་པ"), ("vītamohaṃ", "གཏི་མུག་དང་བྲལ་བ"),
        ("saṃkhittaṃ", "བསྡུས་པ"), ("vikkhittaṃ", "རྣམ་པར་གཡེངས་པ"), ("mahaggataṃ", "རྒྱ་ཆེན་པོར་གྱུར་པ"),
        ("amahaggataṃ", "རྒྱ་ཆེན་པོར་མ་གྱུར་པ"), ("sauttaraṃ", "གོང་ན་ཡོད་པ"), ("anuttaraṃ", "བླ་ན་མེད་པ"),
        ("samāhitaṃ", "མཉམ་པར་གཞག་པ"), ("asamāhitaṃ", "མཉམ་པར་མ་གཞག་པ"), ("vimuttaṃ", "རྣམ་པར་གྲོལ་བ"),
        ("avimuttaṃ", "རྣམ་པར་མ་གྲོལ་བ")]
for p, b in MIND:
    s = b + "འི་སེམས"
    X[f"idha bhikkhu {p} vā cittaṃ"] = f"འདི་ན་དགེ་སློང་{s}"
    X[f"{p} vā cittaṃ"] = s
    X[f"{p} me citta"] = "བདག་གི་སེམས་" + b + "འོ"
    X[f"idha bhikkhu {p} vāssa cittaṃ"] = f"འདི་ན་དགེ་སློང་གཞན་གྱི་{s}"
    X[f"{p} vāssa cittaṃ"] = "དེའི་" + s
    X[f"{p[:-1]}massa citta"] = "དེའི་སེམས་" + b + "འོ"
    X[f"{p} citta"] = "སེམས་" + b + "འོ"
X["vītadosaṃ vā"] = "ཡང་ན་ཞེ་སྡང་དང་བྲལ་བ"
# hindrances and awakening factors
DH = [("kāmacchand", "འདོད་པའི་འདུན་པ", "assa"), ("byāpād", "གནོད་སེམས", "assa"), ("thinamiddh", "རྨུགས་པ་དང་གཉིད", "assa"),
      ("uddhaccakukkucc", "རྒོད་པ་དང་འགྱོད་པ", "assa"), ("vicikicch", "ཐེ་ཚོམ", "āya")]
BJ = [("satisambojjhaṅg", "དྲན་པ"), ("dhammavicayasambojjhaṅg", "ཆོས་རབ་ཏུ་རྣམ་འབྱེད"), ("vīriyasambojjhaṅg", "བརྩོན་འགྲུས"),
      ("pītisambojjhaṅg", "དགའ་བ"), ("passaddhisambojjhaṅg", "ཤིན་སྦྱངས"), ("samādhisambojjhaṅg", "ཏིང་ངེ་འཛིན"),
      ("upekkhāsambojjhaṅg", "བཏང་སྙོམས")]
BJ = [(p, b + "་ཡང་དག་བྱང་ཆུབ་ཀྱི་ཡན་ལག", "assa") for p, b in BJ]
for p, b, gen in DH + BJ:
    acc = p + ("aṃ")
    nom = p + ("ā" if gen == "āya" else "o")
    if p in ("thinamiddh", "uddhaccakukkucc"):
        nom = p + "aṃ"
    g = p + gen
    pahin = "pahīnāya" if gen == "āya" else "pahīnassa"
    anup = "anuppannāya" if gen == "āya" else "anuppannassa"
    upp = "uppannāya" if gen == "āya" else "uppannassa"
    X[f"idha bhikkhu santaṃ vā ajjhattaṃ {acc}"] = f"འདི་ན་དགེ་སློང་ནང་ན་{b}་ཡོད་ན་ཡང་"
    X[f"santaṃ vā ajjhattaṃ {acc}"] = f"ནང་ན་{b}་ཡོད་ན་ཡང་"
    X[f"asantaṃ vā ajjhattaṃ {acc}"] = f"ནང་ན་{b}་མེད་ན་ཡང་"
    X[f"idha bhikkhu santaṃ vāssa {acc}"] = f"འདི་ན་དགེ་སློང་གཞན་ལ་{b}་ཡོད་ན་ཡང་"
    X[f"santaṃ vāssa {acc}"] = f"དེ་ལ་{b}་ཡོད་ན་ཡང་"
    X[f"asantaṃ vāssa {acc}"] = f"དེ་ལ་{b}་མེད་ན་ཡང་"
    X[f"idha bhikkhu santaṃ vā {acc}"] = f"འདི་ན་དགེ་སློང་{b}་ཡོད་ན་ཡང་"
    X[f"santaṃ vā {acc}"] = f"{b}་ཡོད་ན་ཡང་"
    X[f"asantaṃ vā {acc}"] = f"{b}་མེད་ན་ཡང་"
    X[f"atthi me ajjhattaṃ {nom}"] = f"བདག་གི་ནང་ན་{b}་ཡོད"
    X[f"natthi me ajjhattaṃ {nom}"] = f"བདག་གི་ནང་ན་{b}་མེད"
    X[f"atthissa {nom}"] = f"དེ་ལ་{b}་ཡོད"
    X[f"natthissa {nom}"] = f"དེ་ལ་{b}་མེད"
    X[f"atthi {nom}"] = f"{b}་ཡོད"
    X[f"natthi {nom}"] = f"{b}་མེད"
    X[f"yathā ca {anup} {g} uppādo hoti tañca pajānāti"] = f"{b}་མ་སྐྱེས་པ་ཇི་ལྟར་སྐྱེ་བ་དེ་ཡང་རབ་ཏུ་ཤེས"
    X[f"yathā ca {anup} {g} uppādo hoti tañca"] = f"{b}་མ་སྐྱེས་པ་ཇི་ལྟར་སྐྱེ་བ་དེ་ཡང་"
    X[f"yathā ca {anup} {g} uppādo"] = f"{b}་མ་སྐྱེས་པ་ཇི་ལྟར་སྐྱེ་བ"
    X[f"yathā ca {upp} {g} pahānaṃ hoti tañca pajānāti"] = f"{b}་སྐྱེས་པ་ཇི་ལྟར་སྤོང་བ་དེ་ཡང་རབ་ཏུ་ཤེས"
    X[f"yathā ca {pahin} {g} āyatiṃ anuppādo hoti tañca pajānāti"] = f"{b}་སྤངས་པ་ཕྱིས་ཇི་ལྟར་མི་སྐྱེ་བ་དེ་ཡང་རབ་ཏུ་ཤེས"
    X[f"{pahin} {g} āyatiṃ anuppādo hoti tañca pajānāti"] = f"{b}་སྤངས་པ་ཕྱིས་ཇི་ལྟར་མི་སྐྱེ་བ་དེ་ཡང་རབ་ཏུ་ཤེས"
    X[f"{pahin} {g} āyatiṃ anuppādo hoti tañca pajānāti"] = X[f"{pahin} {g} āyatiṃ anuppādo hoti tañca pajānāti"]
    X[f"yathā ca uppannassa {g} bhāvanāya pāripūrī hoti tañca pajānāti"] = f"{b}་སྐྱེས་པ་ཇི་ལྟར་བསྒོམས་ཏེ་ཡོངས་སུ་རྫོགས་པ་དེ་ཡང་རབ་ཏུ་ཤེས"
    X[f"yathā ca uppannassa {g} bhāvanāya"] = f"{b}་སྐྱེས་པ་ཇི་ལྟར་བསྒོམས་ཏེ"
X.update(table("""
yathā ca|ཇི་ལྟར་ཡང་
pajānāti|རབ་ཏུ་ཤེས
atthi me ajjhattaṃ|བདག་གི་ནང་ན་ཡོད
kāmacchando|འདོད་པའི་འདུན་པ
asantaṃ vā|ཡང་ན་མེད་ན
ajjhattaṃ vicikicchaṃ|ནང་ན་ཐེ་ཚོམ
pahīnassa kāmacchandassa āyatiṃ anuppādo hoti tañca pajānāti|སྤངས་པའི་འདོད་པའི་འདུན་པ་ཕྱིས་ཇི་ལྟར་མི་སྐྱེ་བ་དེ་ཡང་རབ་ཏུ་ཤེས
hoti tañca pajānāti|འགྱུར་བ་དེ་ཡང་རབ་ཏུ་ཤེས
pāripūrī hoti tañca pajānāti|ཡོངས་སུ་རྫོགས་པར་འགྱུར་བ་དེ་ཡང་རབ་ཏུ་ཤེས
iddhi|རྫུ་འཕྲུལ
"""))
for p, b in [("vedanāsu", "ཚོར་བ་རྣམས"), ("citte", "སེམས"), ("dhammesu", "ཆོས་རྣམས"), ("kāye", "ལུས")]:
    for sp, sb in [("bahiddhā", "ཕྱི་རོལ་གྱི་"), ("ajjhattabahiddhā", "ཕྱི་ནང་གི་")]:
        X[f"so taṃ nimittaṃ āsevitvā bhāvetvā bahulīkaritvā svāvatthitaṃ vavatthapetvā {sp} {p} cittaṃ upasaṃharati"] = \
            f"དེས་མཚན་མ་དེ་བསྟེན། བསྒོམས། མང་དུ་བྱས། ལེགས་པར་ངེས་པར་བཞག་ནས་{sb}{b}་ལ་སེམས་ཉེ་བར་གཏོད"

# jhana-with-contemplation lines
for p, b in FOUR:
    for emp, eb in [("", ""), ("suññataṃ ", "སྟོང་པ་ཉིད་ཀྱི་")]:
        X[f"paṭhamaṃ jhānaṃ upasampajja viharati dukkhapaṭipadaṃ dandhābhiññaṃ {emp}{p}"] = \
            f"ལམ་དཀའ་བ་དང་མངོན་པར་ཤེས་པ་དལ་བའི་{eb}བསམ་གཏན་དང་པོ་ཉེ་བར་བསྒྲུབས་ཏེ་གནས་པ་ན་{b}གནས"

# right strivings
GROUP = [("anuppannānaṃ pāpakānaṃ akusalānaṃ dhammānaṃ anuppādāya", "མ་སྐྱེས་པའི་སྡིག་པ་མི་དགེ་བའི་ཆོས་རྣམས་མི་སྐྱེད་པའི་ཕྱིར",
          "anuppannā pāpakā akusalā dhammā", "མ་སྐྱེས་པའི་སྡིག་པ་མི་དགེ་བའི་ཆོས་རྣམས"),
         ("uppannānaṃ pāpakānaṃ akusalānaṃ dhammānaṃ pahānāya", "སྐྱེས་པའི་སྡིག་པ་མི་དགེ་བའི་ཆོས་རྣམས་སྤང་བའི་ཕྱིར",
          "uppannā pāpakā akusalā dhammā", "སྐྱེས་པའི་སྡིག་པ་མི་དགེ་བའི་ཆོས་རྣམས"),
         ("anuppannānaṃ kusalānaṃ dhammānaṃ uppādāya", "མ་སྐྱེས་པའི་དགེ་བའི་ཆོས་རྣམས་བསྐྱེད་པའི་ཕྱིར",
          "anuppannā kusalā dhammā", "མ་སྐྱེས་པའི་དགེ་བའི་ཆོས་རྣམས"),
         ("uppannānaṃ kusalānaṃ dhammānaṃ ṭhitiyā asammosāya bhiyyobhāvāya vepullāya bhāvanāya pāripūriyā",
          "སྐྱེས་པའི་དགེ་བའི་ཆོས་རྣམས་གནས་པ་དང་མི་བརྗེད་པ་དང་འཕེལ་བ་དང་རྒྱས་པ་དང་བསྒོམ་པ་དང་ཡོངས་སུ་རྫོགས་པའི་ཕྱིར",
          "uppannā kusalā dhammā", "སྐྱེས་པའི་དགེ་བའི་ཆོས་རྣམས")]
DO = "འདུན་པ་སྐྱེད། འབད། བརྩོན་འགྲུས་རྩོམ། སེམས་རབ་ཏུ་འཛིན། རབ་ཏུ་སྤོང"
V = "chandaṃ janeti vāyamati vīriyaṃ ārabhati cittaṃ paggaṇhāti padahati"
for p, b, nom, nb in GROUP:
    for pre, pb in [("", ""), ("idha bhikkhu ", "འདི་ན་དགེ་སློང་"), ("so ", "དེས་"), ("iti imesaṃ ", "དེ་ལྟར་"), ("tasmiṃ samaye ", "དེའི་ཚེ་"),
                    ("kathañca bhikkhu ", "དགེ་སློང་ཇི་ལྟར་")]:
        end = "་པར་བྱེད་ཅེ་ན" if pre.startswith("kathañca") else ""
        X[f"{pre}{p} {V}"] = f"{pb}{b}་{DO}" + ("་ཅེས་པ་ཇི་ལྟ་བུ་ཞེ་ན" if end else "")
        for cut in range(1, 7):
            words = V.split()[:cut + 1]
            parts = DO.split("། ")
            n = {2: 1, 3: 2, 5: 3, 7: 4}.get(len(words))
            if n:
                X[f"{pre}{p} {' '.join(words)}"] = f"{pb}{b}་" + "། ".join(parts[:n])
        X[f"{pre}{p}"] = pb + b
    X[nom] = nb
    X["tattha katame " + nom] = f"དེ་ལ་{nb}་གང་ཞེ་ན"
X["uppannānaṃ kusalānaṃ dhammānaṃ ṭhitiyā asammosāya"] = "སྐྱེས་པའི་དགེ་བའི་ཆོས་རྣམས་གནས་པ་དང་མི་བརྗེད་པ"
X["tasmiṃ samaye uppannānaṃ kusalānaṃ dhammānaṃ ṭhitiyā asammosāya"] = "དེའི་ཚེ་སྐྱེས་པའི་དགེ་བའི་ཆོས་རྣམས་གནས་པ་དང་མི་བརྗེད་པ"
X["bhiyyobhāvāya vepullāya bhāvanāya pāripūriyā chandaṃ janeti vāyamati vīriyaṃ ārabhati cittaṃ paggaṇhāti padahati"] = "འཕེལ་བ་དང་རྒྱས་པ་དང་བསྒོམ་པ་དང་ཡོངས་སུ་རྫོགས་པའི་ཕྱིར་" + DO
X["vepullāya bhāvanāya pāripūriyā chandaṃ janeti vāyamati vīriyaṃ ārabhati cittaṃ paggaṇhāti padahati"] = "རྒྱས་པ་དང་བསྒོམ་པ་དང་ཡོངས་སུ་རྫོགས་པའི་ཕྱིར་" + DO
X.update(table("""
cattāro sammappadhānā|ཡང་དག་པའི་སྤོང་བ་བཞི་ནི
vīriyaṃ ārabhati cittaṃ paggaṇhāti padahati|བརྩོན་འགྲུས་རྩོམ། སེམས་རབ་ཏུ་འཛིན། རབ་ཏུ་སྤོང
cittaṃ paggaṇhāti padahati|སེམས་རབ་ཏུ་འཛིན། རབ་ཏུ་སྤོང
paggaṇhāti padahati|རབ་ཏུ་འཛིན། རབ་ཏུ་སྤོང
ārabhati cittaṃ paggaṇhāti padahati|རྩོམ། སེམས་རབ་ཏུ་འཛིན། རབ་ཏུ་སྤོང
janeti vāyamati vīriyaṃ ārabhati cittaṃ paggaṇhāti padahati|སྐྱེད། འབད། བརྩོན་འགྲུས་རྩོམ། སེམས་རབ་ཏུ་འཛིན། རབ་ཏུ་སྤོང
chandaṃ janetīti|འདུན་པ་སྐྱེད་ཅེས་བྱ་བ་ནི
tattha katamo chando|དེ་ལ་འདུན་པ་གང་ཞེ་ན
yo chando chandikatā kattukamyatā kusalo dhammacchando|འདུན་པ། འདུན་པ་བྱེད་པ། བྱེད་འདོད་པ་ཉིད། དགེ་བའི་ཆོས་ལ་འདུན་པ་གང་ཡིན་པ
chando chandikatā kattukamyatā kusalo dhammacchando|འདུན་པ། འདུན་པ་བྱེད་པ། བྱེད་འདོད་པ་ཉིད། དགེ་བའི་ཆོས་ལ་འདུན་པ
chando|འདུན་པ
imaṃ chandaṃ janeti sañjaneti uṭṭhapeti samuṭṭhapeti nibbatteti abhinibbatteti|འདུན་པ་འདི་སྐྱེད། ཡང་དག་པར་སྐྱེད། སློང་། ཀུན་ནས་སློང་། འགྲུབ་པར་བྱེད། མངོན་པར་འགྲུབ་པར་བྱེད་པས
chandaṃ janetī|འདུན་པ་སྐྱེད་ཅེས་བྱའོ
vāyamatīti|འབད་ཅེས་བྱ་བ་ནི
tattha katamo vāyāmo|དེ་ལ་རྩོལ་བ་གང་ཞེ་ན
iminā vāyāmena upeto hoti samupeto upāgato samupāgato upapanno sampanno samannāgato|རྩོལ་བ་འདིས་ཉེ་བར་ལྡན། ཡང་དག་པར་ལྡན། ཉེ་བར་འོངས། ཡང་དག་པར་འོངས། ཐོབ། ཕུན་སུམ་ཚོགས། ལྡན་པར་གྱུར་པས
iminā vāyāmena upeto hoti|རྩོལ་བ་འདིས་ཉེ་བར་ལྡན
vāyamatī|འབད་ཅེས་བྱའོ
vīriyaṃ ārabhatīti|བརྩོན་འགྲུས་རྩོམ་ཞེས་བྱ་བ་ནི
tattha katamaṃ vīriyaṃ|དེ་ལ་བརྩོན་འགྲུས་གང་ཞེ་ན
imaṃ vīriyaṃ ārabhati samārabhati āsevati bhāveti bahulīkaroti|བརྩོན་འགྲུས་འདི་རྩོམ། ཡང་དག་པར་རྩོམ། བསྟེན། བསྒོམ། མང་དུ་བྱེད་པས
vīriyaṃ ārabhatī|བརྩོན་འགྲུས་རྩོམ་ཞེས་བྱའོ
cittaṃ paggaṇhātīti|སེམས་རབ་ཏུ་འཛིན་ཅེས་བྱ་བ་ནི
tattha katamaṃ cittaṃ|དེ་ལ་སེམས་གང་ཞེ་ན
imaṃ cittaṃ paggaṇhāti sampaggaṇhāti upatthambheti paccupatthambheti|སེམས་འདི་རབ་ཏུ་འཛིན། ཡང་དག་པར་འཛིན། རྟོན། སོ་སོར་རྟོན་པར་བྱེད་པས
cittaṃ paggaṇhātī|སེམས་རབ་ཏུ་འཛིན་ཅེས་བྱའོ
padahatīti|རབ་ཏུ་སྤོང་ཞེས་བྱ་བ་ནི
tattha katamaṃ padhānaṃ|དེ་ལ་སྤོང་བ་གང་ཞེ་ན
padhānaṃ|སྤོང་བ
iminā padhānena upeto hoti|སྤོང་བ་འདིས་ཉེ་བར་ལྡན
samannāgato|ལྡན་པར་གྱུར་པས
padahatī|རབ་ཏུ་སྤོང་ཞེས་བྱའོ
ṭhitiyāti|གནས་པའི་ཕྱིར་ཞེས་བྱ་བ་ནི
yā ṭhiti so asammoso|གནས་པ་གང་ཡིན་པ་དེ་ནི་མི་བརྗེད་པའོ
yo asammoso so bhiyyobhāvo|མི་བརྗེད་པ་གང་ཡིན་པ་དེ་ནི་འཕེལ་བའོ
yo bhiyyobhāvo taṃ vepullaṃ|འཕེལ་བ་གང་ཡིན་པ་དེ་ནི་རྒྱས་པའོ
yaṃ vepullaṃ sā bhāvanā|རྒྱས་པ་གང་ཡིན་པ་དེ་ནི་བསྒོམ་པའོ
yā bhāvanā sā pāripūrī|བསྒོམ་པ་གང་ཡིན་པ་དེ་ནི་ཡོངས་སུ་རྫོགས་པའོ
tattha katamaṃ sammappadhānaṃ|དེ་ལ་ཡང་དག་པའི་སྤོང་བ་གང་ཞེ་ན
sammappadhānaṃ|ཡང་དག་པའི་སྤོང་བ
avasesā dhammā sammappadhānasampayuttā|ཆོས་ལྷག་མ་རྣམས་ནི་ཡང་དག་པའི་སྤོང་བ་དང་མཚུངས་པར་ལྡན་པའོ
yo tasmiṃ samaye cetasiko vīriyārambho|དེའི་ཚེ་སེམས་ཀྱི་བརྩོན་འགྲུས་རྩོམ་པ་གང་ཡིན་པ
yo tasmiṃ samaye|དེའི་ཚེ་གང་ཡིན་པ
idha bhikkhu yasmiṃ samaye lokuttaraṃ jhānaṃ bhāveti niyyānikaṃ apacayagāmiṃ diṭṭhigatānaṃ pahānāya paṭhamāya bhūmiyā|འདི་ན་དགེ་སློང་གང་གི་ཚེ་འཇིག་རྟེན་ལས་འདས་པའི་བསམ་གཏན་ངེས་པར་འབྱུང་བར་བྱེད་པ། འགྲིབ་པར་འགྲོ་བ། ལྟ་བར་གྱུར་པ་རྣམས་སྤང་བ་དང་ས་དང་པོ
idha bhikkhu yasmiṃ samaye lokuttaraṃ jhānaṃ bhāveti niyyānikaṃ apacayagāmiṃ diṭṭhigatānaṃ pahānāya|འདི་ན་དགེ་སློང་གང་གི་ཚེ་འཇིག་རྟེན་ལས་འདས་པའི་བསམ་གཏན་ངེས་པར་འབྱུང་བར་བྱེད་པ། འགྲིབ་པར་འགྲོ་བ། ལྟ་བར་གྱུར་པ་རྣམས་སྤང་བའི་ཕྱིར
idha bhikkhu yasmiṃ samaye lokuttaraṃ jhānaṃ bhāveti niyyānikaṃ|འདི་ན་དགེ་སློང་གང་གི་ཚེ་འཇིག་རྟེན་ལས་འདས་པའི་བསམ་གཏན་ངེས་པར་འབྱུང་བར་བྱེད་པ
cattāro iddhipādā|རྫུ་འཕྲུལ་གྱི་རྐང་པ་བཞི་ནི
padhānasaṅkhārā|སྤོང་བའི་འདུ་བྱེད་རྣམས
ime ca padhānasaṅkhārā|སྤོང་བའི་འདུ་བྱེད་འདི་དག་དང་
tattha katamo samādhi|དེ་ལ་ཏིང་ངེ་འཛིན་གང་ཞེ་ན
samādhi|ཏིང་ངེ་འཛིན
tattha katamo padhānasaṅkhāro|དེ་ལ་སྤོང་བའི་འདུ་བྱེད་གང་ཞེ་ན
padhānasaṅkhāro|སྤོང་བའི་འདུ་བྱེད
iminā ca samādhinā|ཏིང་ངེ་འཛིན་འདི་དང་
iminā ca padhānasaṅkhārena upeto hoti samupeto upāgato|སྤོང་བའི་འདུ་བྱེད་འདིས་ཉེ་བར་ལྡན། ཡང་དག་པར་ལྡན། ཉེ་བར་འོངས
iminā ca padhānasaṅkhārena upeto hoti|སྤོང་བའི་འདུ་བྱེད་འདིས་ཉེ་བར་ལྡན
samupāgato upapanno sampanno samannāgato|ཡང་དག་པར་འོངས། ཐོབ། ཕུན་སུམ་ཚོགས། ལྡན་པར་གྱུར་པས
iddhīti|རྫུ་འཕྲུལ་ཞེས་བྱ་བ་ནི
yā tesaṃ dhammānaṃ iddhi samiddhi ijjhanā samijjhanā lābho paṭilābho patti sampatti phusanā sacchikiriyā upasampadā|ཆོས་དེ་དག་གི་འགྲུབ་པ། ཡང་དག་པར་འགྲུབ་པ། འགྲུབ་པར་འགྱུར་བ། ཡང་དག་པར་འགྲུབ་པར་འགྱུར་བ། རྙེད་པ། སོ་སོར་རྙེད་པ། ཐོབ་པ། ཡང་དག་པར་ཐོབ་པ། རེག་པ། མངོན་སུམ་དུ་བྱ་བ། བསྒྲུབ་པ་གང་ཡིན་པ
iddhipādo|རྫུ་འཕྲུལ་གྱི་རྐང་པ
iddhipādoti|རྫུ་འཕྲུལ་གྱི་རྐང་པ་ཞེས་བྱ་བ་ནི
tathābhūtassa vedanākkhandho|དེ་ལྟར་གྱུར་པའི་ཚོར་བའི་ཕུང་པོ
tathābhūtassa phasso|དེ་ལྟར་གྱུར་པའི་རེག་པ
tathābhūtasa phasso|དེ་ལྟར་གྱུར་པའི་རེག་པ
iddhipādaṃ bhāvetī|རྫུ་འཕྲུལ་གྱི་རྐང་པ་བསྒོམ་ཞེས་བྱའོ
iddhipādaṃ bhāvetīti|རྫུ་འཕྲུལ་གྱི་རྐང་པ་བསྒོམ་ཞེས་བྱ་བ་ནི
te dhamme āsevati bhāveti bahulīkaroti|ཆོས་དེ་དག་བསྟེན། བསྒོམ། མང་དུ་བྱེད་པས
tattha katamā vīmaṃsā|དེ་ལ་དཔྱོད་པ་གང་ཞེ་ན
vīmaṃsā|དཔྱོད་པ
viññāṇakhandho|རྣམ་པར་ཤེས་པའི་ཕུང་པོ
chandiddhipādo|འདུན་པའི་རྫུ་འཕྲུལ་གྱི་རྐང་པ
vīriyiddhipādo|བརྩོན་འགྲུས་ཀྱི་རྫུ་འཕྲུལ་གྱི་རྐང་པ
sammāvāyāmo vīriyasambojjhaṅgo maggaṅgaṃ maggariyāpannaṃ|ཡང་དག་པའི་རྩོལ་བ། བརྩོན་འགྲུས་ཡང་དག་བྱང་ཆུབ་ཀྱི་ཡན་ལག ལམ་གྱི་ཡན་ལག ལམ་དུ་གཏོགས་པ
cittiddhipādo na vattabbo cittena sampayuttotipi|སེམས་ཀྱི་རྫུ་འཕྲུལ་གྱི་རྐང་པ་ནི་སེམས་དང་མཚུངས་པར་ལྡན་པ་ཞེས་ཀྱང་བརྗོད་པར་མི་བྱ
cittiddhipādo na vattabbo cittena saṃsaṭṭhotipi|སེམས་ཀྱི་རྫུ་འཕྲུལ་གྱི་རྐང་པ་ནི་སེམས་དང་འགྲོགས་པ་ཞེས་ཀྱང་བརྗོད་པར་མི་བྱ
"""))
for p, b, act in [("chanda", "འདུན་པ", "chandaṃ"), ("vīriya", "བརྩོན་འགྲུས", "vīriyaṃ"), ("citta", "སེམས", "cittaṃ"),
                  ("vīmaṃsā", "དཔྱོད་པ", "vīmaṃsaṃ")]:
    conc = f"{b}་ཀྱི་ཏིང་ངེ་འཛིན" if p in ("citta",) else {"chanda": "འདུན་པའི་ཏིང་ངེ་འཛིན", "vīriya": "བརྩོན་འགྲུས་ཀྱི་ཏིང་ངེ་འཛིན", "vīmaṃsā": "དཔྱོད་པའི་ཏིང་ངེ་འཛིན"}[p]
    comp = f"{conc}་དང་སྤོང་བའི་འདུ་བྱེད་དང་ལྡན་པ"
    base = f"{p}samādhipadhānasaṅkhārasamannāgat"
    X[f"{p}samādhi"] = conc
    X[base + "o"] = comp
    X[f"idha bhikkhu {base}aṃ iddhipādaṃ bhāveti"] = f"འདི་ན་དགེ་སློང་{comp}འི་རྫུ་འཕྲུལ་གྱི་རྐང་པ་བསྒོམ"
    X[f"{base}aṃ iddhipādaṃ bhāveti"] = f"{comp}འི་རྫུ་འཕྲུལ་གྱི་རྐང་པ་བསྒོམ"
    X[f"kathañca bhikkhu {base}aṃ iddhipādaṃ bhāveti"] = f"དགེ་སློང་ཇི་ལྟར་{comp}འི་རྫུ་འཕྲུལ་གྱི་རྐང་པ་བསྒོམ་ཞེ་ན"
    X[f"tasmiṃ samaye {base}aṃ iddhipādaṃ bhāveti"] = f"དེའི་ཚེ་{comp}འི་རྫུ་འཕྲུལ་གྱི་རྐང་པ་བསྒོམ"
    X[f"{act} ce bhikkhu adhipatiṃ karitvā labhati samādhiṃ"] = f"གལ་ཏེ་དགེ་སློང་{b}་བདག་པོར་བྱས་ཏེ་ཏིང་ངེ་འཛིན་ཐོབ"
    X[f"{act} ce bhikkhu adhipatiṃ karitvā labhati samādhiṃ labhati cittassekaggataṃ"] = f"གལ་ཏེ་དགེ་སློང་{b}་བདག་པོར་བྱས་ཏེ་ཏིང་ངེ་འཛིན་ཐོབ། སེམས་རྩེ་གཅིག་པ་ཐོབ་ན"
    X[f"iti ayañca {p}samādhi"] = f"དེ་ལྟར་{conc}་འདི་དང་"
    ca = {"chanda": "chandena", "vīriya": "vīriyena", "citta": "cittena", "vīmaṃsā": "vīmaṃsāya"}[p]
    pron = "imāya" if p == "vīmaṃsā" else "iminā"
    X[f"iti {pron} ca {ca}"] = f"དེ་ལྟར་{b}་འདི་དང་"
    for v in ("abhisaññahitvā", "abhisaññūhitvā"):
        X[f"tadekajjhaṃ {v} abhisaṅkhipitvā {p}samādhipadhānasaṅkhārotveva saṅkhyaṃ gacchati"] = f"དེ་དག་གཅིག་ཏུ་བསྡུས་ཤིང་མདོར་བསྡུས་ནས་{conc}་དང་སྤོང་བའི་འདུ་བྱེད་ཅེས་བྱ་བའི་གྲངས་སུ་འགྲོའོ"
X["labhati cittassekaggataṃ"] = "སེམས་རྩེ་གཅིག་པ་ཐོབ་ན"
for p, b in [("chandiddhipād", "འདུན་པའི"), ("vīriyiddhipād", "བརྩོན་འགྲུས་ཀྱི"), ("cittiddhipād", "སེམས་ཀྱི"), ("vīmaṃsiddhipād", "དཔྱོད་པའི")]:
    n = b + "་རྫུ་འཕྲུལ་གྱི་རྐང་པ"
    X[f"tattha katamo {p}o"] = f"དེ་ལ་{n}་གང་ཞེ་ན"
    X[f"avasesā dhammā {p}asampayuttā"] = f"ཆོས་ལྷག་མ་རྣམས་ནི་{n}་དང་མཚུངས་པར་ལྡན་པའོ"
# strivings clauses split mid-formula
_full = "chandaṃ janeti vāyamati vīriyaṃ ārabhati cittaṃ paggaṇhāti padahati"
for p, b, nom, nb in GROUP:
    for pre, pb in [("", ""), ("kathañca bhikkhu ", "དགེ་སློང་ཇི་ལྟར་"), ("tasmiṃ samaye ", "དེའི་ཚེ་"), ("iti imesaṃ ", "དེ་ལྟར་")]:
        ws = (p + " " + _full).split()
        for n in range(1, len(ws) + 1):
            part = " ".join(ws[:n])
            k = n - len(p.split())
            done = {2: 1, 3: 2, 5: 3, 6: 3, 7: 4, 8: 5}.get(k)
            if done:
                X.setdefault(pre + part, f"{pb}{b}་" + "། ".join(DO.split("། ")[:done]))
X["vāyamati vīriyaṃ ārabhati cittaṃ paggaṇhāti padahati"] = "འབད། བརྩོན་འགྲུས་རྩོམ། སེམས་རབ་ཏུ་འཛིན། རབ་ཏུ་སྤོང"
X["tasmiṃ samaye anuppannānaṃ"] = "དེའི་ཚེ་མ་སྐྱེས་པའི"
X["pāpakānaṃ akusalānaṃ dhammānaṃ anuppādāya " + _full] = "སྡིག་པ་མི་དགེ་བའི་ཆོས་རྣམས་མི་སྐྱེད་པའི་ཕྱིར་" + DO
X["uppannānaṃ kusalānaṃ dhammānaṃ ṭhitiyā asammosāya bhiyyobhāvāya"] = "སྐྱེས་པའི་དགེ་བའི་ཆོས་རྣམས་གནས་པ་དང་མི་བརྗེད་པ་དང་འཕེལ་བའི་ཕྱིར"
X["iti imesaṃ uppannānaṃ kusalānaṃ dhammānaṃ ṭhitiyā asammosāya bhiyyobhāvāya"] = "དེ་ལྟར་སྐྱེས་པའི་དགེ་བའི་ཆོས་འདི་དག་གནས་པ་དང་མི་བརྗེད་པ་དང་འཕེལ་བའི་ཕྱིར"
_g = "uppannānaṃ kusalānaṃ dhammānaṃ ṭhitiyā asammosāya bhiyyobhāvāya vepullāya bhāvanāya pāripūriyā "
_gb = "སྐྱེས་པའི་དགེ་བའི་ཆོས་རྣམས་གནས་པ་དང་མི་བརྗེད་པ་དང་འཕེལ་བ་དང་རྒྱས་པ་དང་བསྒོམ་པ་དང་ཡོངས་སུ་རྫོགས་པའི་ཕྱིར་"
_ws = _full.split()
for n in range(1, len(_ws) + 1):
    done = {1: 1, 2: 1, 3: 2, 4: 2, 5: 3, 6: 3, 7: 4, 8: 5}[n]
    for pre, pb in [("", ""), ("kathañca bhikkhu ", "དགེ་སློང་ཇི་ལྟར་")]:
        X.setdefault(pre + _g + " ".join(_ws[:n]), pb + _gb + "། ".join(DO.split("། ")[:done]))
_read = reader(dict(SYN, **{"samatho": "ཞི་གནས", "samādhindriyaṃ": "ཏིང་ངེ་འཛིན་གྱི་དབང་པོ", "samādhibalaṃ": "ཏིང་ངེ་འཛིན་གྱི་སྟོབས",
                            "sammāsamādhi": "ཡང་དག་པའི་ཏིང་ངེ་འཛིན", "yā cittassa ṭhiti": "སེམས་ཀྱི་གནས་པ་གང་", "saṇṭhiti": "ཡང་དག་པར་གནས་པ",
                            "avaṭṭhiti": "ངེས་པར་གནས་པ", "avisāhāro": "མི་འཕྲོ་བ", "avikkhepo": "རྣམ་པར་མི་གཡེང་བ",
                            "avisāhaṭamānasatā": "ཡིད་མི་འཕྲོ་བ་ཉིད"}))


def translate(s):
    return _read(s)
