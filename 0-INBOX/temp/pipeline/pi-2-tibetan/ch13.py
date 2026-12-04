"""Chapters 13-14: immeasurables and training precepts."""
from lex import table

HEADS = {"2-13-1-1-0": "བྱམས་པ།", "2-13-1-2-0": "སྙིང་རྗེ།", "2-13-1-3-0": "དགའ་བ།", "2-13-1-4-0": "བཏང་སྙོམས།"}
X = {}
FOURB = [("mett", "བྱམས་པ"), ("karuṇ", "སྙིང་རྗེ"), ("mudit", "དགའ་བ"), ("upekkh", "བཏང་སྙོམས")]
DIR = "ཕྱོགས་གཅིག་ཏུ་ཁྱབ་པར་བྱས་ཏེ་གནས"
SAME = "དེ་བཞིན་དུ་ཕྱོགས་གཉིས་པ་དང་། དེ་བཞིན་དུ་གསུམ་པ་དང་། དེ་བཞིན་དུ་བཞི་པ"
ALL = "དེ་ལྟར་སྟེང་དང་འོག་དང་ཐད་ཀ་དང་ཀུན་ཏུ་ཐམས་ཅད་བདག་ཉིད་དུ་འཇིག་རྟེན་མཐའ་དག་ལ་"
WIDE = "ཡངས་པ། རྒྱ་ཆེན་པོར་གྱུར་པ། ཚད་མེད་པ། འཁོན་མེད་པ། གནོད་སེམས་མེད་པའི་སེམས་ཀྱིས་ཁྱབ་པར་བྱས་ཏེ་གནས"
for p, b in FOURB:
    st = p + "ā"
    with_ = f"{b}་དང་ལྡན་པའི་སེམས་ཀྱིས"
    X[f"{st}sahagatena cetasā ekaṃ disaṃ pharitvā viharati"] = f"{with_}་{DIR}"
    X[f"idha bhikkhu {st}sahagatena cetasā ekaṃ disaṃ pharitvā viharati"] = f"འདི་ན་དགེ་སློང་{with_}་{DIR}"
    X[f"kathañca bhikkhu {st}sahagatena cetasā ekaṃ disaṃ pharitvā viharati"] = f"དགེ་སློང་ཇི་ལྟར་{with_}་{DIR}་ཤེ་ན"
    X[f"{st}sahagatena cetasā ekaṃ disaṃ pharitvā viharati tathā dutiyaṃ tathā tatiyaṃ tathā catutthaṃ"] = f"{with_}་{DIR}། {SAME}"
    X[f"idha bhikkhu {st}sahagatena cetasā ekaṃ disaṃ pharitvā viharati tathā dutiyaṃ tathā tatiyaṃ tathā catutthaṃ"] = f"འདི་ན་དགེ་སློང་{with_}་{DIR}། {SAME}"
    base = "iti uddhamadho tiriyaṃ sabbadhi sabbattatāya sabbāvantaṃ lokaṃ "
    X[f"{base}{st}sahagatena cetasā vipulena mahaggatena appamāṇena averena abyāpajjena pharitvā viharati"] = f"{ALL}{b}་དང་ལྡན་པ། {WIDE}"
    X[f"{base}{st}sahagatena cetasā vipulena mahaggatena appamāṇena averena"] = f"{ALL}{b}་དང་ལྡན་པ། ཡངས་པ། རྒྱ་ཆེན་པོར་གྱུར་པ། ཚད་མེད་པ། འཁོན་མེད་པའི་སེམས་ཀྱིས"
    X[f"{base}{st}sahagatena cetasā vipulena mahaggatena"] = f"{ALL}{b}་དང་ལྡན་པ། ཡངས་པ། རྒྱ་ཆེན་པོར་གྱུར་པའི་སེམས་ཀྱིས"
    X[f"{base}{st}sahagatena"] = f"{ALL}{b}་དང་ལྡན་པའི"
    X[f"{st}sahagatena cetasā vipulena mahaggatena appamāṇena averena abyāpajjena pharitvā viharati"] = f"{b}་དང་ལྡན་པ། {WIDE}"
    X[f"lokaṃ {st}sahagatena cetasā vipulena mahaggatena appamāṇena averena abyāpajjena pharitvā viharati"] = f"འཇིག་རྟེན་ལ་{b}་དང་ལྡན་པ། {WIDE}"
    X[f"sabbattatāya sabbāvantaṃ lokaṃ {st}sahagatena cetasā vipulena mahaggatena appamāṇena averena abyāpajjena pharitvā viharati"] = f"བདག་ཉིད་དུ་འཇིག་རྟེན་མཐའ་དག་ལ་{b}་དང་ལྡན་པ། {WIDE}"
    X[f"{st}sahagatena cetasā"] = f"{b}་དང་ལྡན་པའི་སེམས་ཀྱིས"
    X[f"tattha katamā {st}"] = f"དེ་ལ་{b}་གང་ཞེ་ན"
    X[f"ti tattha katamā {st}"] = f"ཞེས་བྱ་བ་ལ་དེ་ལ་{b}་གང་ཞེ་ན"
    X[st] = b
    X[f"idaṃ cittaṃ imāya {st}ya sahagataṃ hoti sahajātaṃ saṃsaṭṭhaṃ sampayuttaṃ"] = f"སེམས་འདི་{b}་འདི་དང་ལྡན། ལྷན་ཅིག་སྐྱེས། འགྲོགས། མཚུངས་པར་ལྡན་པ་ཡིན"
    X[f"evameva sabbe satte {st}ya pharati"] = f"དེ་བཞིན་དུ་སེམས་ཅན་ཐམས་ཅད་ལ་{b}ས་ཁྱབ་པར་བྱེད"
    X[f"avasesā dhammā {st}ya sampayuttā"] = f"ཆོས་ལྷག་མ་རྣམས་ནི་{b}་དང་མཚུངས་པར་ལྡན་པའོ"
X.update(table("""
catasso appamaññāyo|ཚད་མེད་པ་བཞི་ནི
tathā dutiyaṃ|དེ་བཞིན་དུ་གཉིས་པ
tathā tatiyaṃ|དེ་བཞིན་དུ་གསུམ་པ
tathā catutthaṃ|དེ་བཞིན་དུ་བཞི་པ
abyāpajjena pharitvā viharati|གནོད་སེམས་མེད་པའི་སེམས་ཀྱིས་ཁྱབ་པར་བྱས་ཏེ་གནས
appamāṇena averena abyāpajjena pharitvā viharati|ཚད་མེད་པ། འཁོན་མེད་པ། གནོད་སེམས་མེད་པའི་སེམས་ཀྱིས་ཁྱབ་པར་བྱས་ཏེ་གནས
iti uddhamadho tiriyaṃ sabbadhi sabbattatāya sabbāvantaṃ|དེ་ལྟར་སྟེང་དང་འོག་དང་ཐད་ཀ་དང་ཀུན་ཏུ་ཐམས་ཅད་བདག་ཉིད་དུ་མཐའ་དག
iti uddhamadho tiriyaṃ sabbadhi|དེ་ལྟར་སྟེང་དང་འོག་དང་ཐད་ཀ་དང་ཀུན་ཏུ
seyyathāpi nāma ekaṃ puggalaṃ piyaṃ manāpaṃ disvā mettāyeyya|དཔེར་ན་སྡུག་ཅིང་ཡིད་དུ་འོང་བའི་གང་ཟག་གཅིག་མཐོང་ནས་བྱམས་པར་བྱེད་པ
seyyathāpi nāma ekaṃ puggalaṃ duggataṃ durūpetaṃ disvā karuṇāyeyya|དཔེར་ན་ངན་འགྲོར་གྱུར་ཅིང་ཉམ་ཐག་པའི་གང་ཟག་གཅིག་མཐོང་ནས་སྙིང་རྗེ་བྱེད་པ
seyyathāpi nāma ekaṃ puggalaṃ piyaṃ manāpaṃ disvā mudito assa|དཔེར་ན་སྡུག་ཅིང་ཡིད་དུ་འོང་བའི་གང་ཟག་གཅིག་མཐོང་ནས་དགའ་བར་འགྱུར་བ
seyyathāpi nāma ekaṃ puggalaṃ neva manāpaṃ na amanāpaṃ disvā upekkhako assa|དཔེར་ན་ཡིད་དུ་འོང་བའང་མིན་ཡིད་དུ་མི་འོང་བའང་མིན་པའི་གང་ཟག་གཅིག་མཐོང་ནས་བཏང་སྙོམས་སུ་འགྱུར་བ
yaṃ cittaṃ mano mānasaṃ hadayaṃ paṇḍaraṃ mano|སེམས། ཡིད། ཡིད་ཀྱི་རྣམ་པ། སྙིང་། དཀར་བ། ཡིད་གང་ཡིན་པ
yā sattesu muditā muditāyanā muditāyitattaṃ muditācetovimutti|སེམས་ཅན་རྣམས་ལ་དགའ་བ། དགའ་བར་བྱེད་པ། དགའ་བར་གྱུར་པ་ཉིད། དགའ་བས་སེམས་རྣམ་པར་གྲོལ་བ་གང་ཡིན་པ
yā sattesu upekkhā upekkhāyanā upekkhāyitattaṃ upekkhācetovimutti|སེམས་ཅན་རྣམས་ལ་བཏང་སྙོམས། བཏང་སྙོམས་བྱེད་པ། བཏང་སྙོམས་སུ་གྱུར་པ་ཉིད། བཏང་སྙོམས་ཀྱིས་སེམས་རྣམ་པར་གྲོལ་བ་གང་ཡིན་པ
yā tasmiṃ samaye metti mettāyanā mettāyitattaṃ mettācetovimutti|དེའི་ཚེ་བྱམས་པ། བྱམས་པར་བྱེད་པ། བྱམས་པར་གྱུར་པ་ཉིད། བྱམས་པས་སེམས་རྣམ་པར་གྲོལ་བ་གང་ཡིན་པ
yā tasmiṃ samaye karuṇā karuṇāyanā karuṇāyitattaṃ karuṇācetovimutti|དེའི་ཚེ་སྙིང་རྗེ། སྙིང་རྗེ་བྱེད་པ། སྙིང་རྗེར་གྱུར་པ་ཉིད། སྙིང་རྗེས་སེམས་རྣམ་པར་གྲོལ་བ་གང་ཡིན་པ
yā tasmiṃ samaye muditā muditāyanā muditāyitattaṃ muditācetovimutti|དེའི་ཚེ་དགའ་བ། དགའ་བར་བྱེད་པ། དགའ་བར་གྱུར་པ་ཉིད། དགའ་བས་སེམས་རྣམ་པར་གྲོལ་བ་གང་ཡིན་པ
yā tasmiṃ samaye muditā muditāyatanā muditāyitattaṃ muditācetovimutti|དེའི་ཚེ་དགའ་བ། དགའ་བར་བྱེད་པ། དགའ་བར་གྱུར་པ་ཉིད། དགའ་བས་སེམས་རྣམ་པར་གྲོལ་བ་གང་ཡིན་པ
yā tasmiṃ samaye upekkhā upekkhāyanā upekkhāyitattaṃ upekkhācetovimutti|དེའི་ཚེ་བཏང་སྙོམས། བཏང་སྙོམས་བྱེད་པ། བཏང་སྙོམས་སུ་གྱུར་པ་ཉིད། བཏང་སྙོམས་ཀྱིས་སེམས་རྣམ་པར་གྲོལ་བ་གང་ཡིན་པ
yā tasmiṃ samaye upekkhā upekkhāyanā|དེའི་ཚེ་བཏང་སྙོམས། བཏང་སྙོམས་བྱེད་པ
upekkhāyitattaṃ upekkhācetovimutti|བཏང་སྙོམས་སུ་གྱུར་པ་ཉིད། བཏང་སྙོམས་ཀྱིས་སེམས་རྣམ་པར་གྲོལ་བ་གང་ཡིན་པ
ekaṃ disa|ཕྱོགས་གཅིག་ཅེས་བྱ་བ
nti puratthimaṃ vā disaṃ pacchimaṃ vā disaṃ uttaraṃ vā disaṃ dakkhiṇaṃ vā disaṃ uddhaṃ vā adho vā tiriyaṃ vā vidisaṃ vā|ནི་ཤར་ཕྱོགས་སམ། ནུབ་ཕྱོགས་སམ། བྱང་ཕྱོགས་སམ། ལྷོ་ཕྱོགས་སམ། སྟེང་ངམ། འོག་གམ། ཐད་ཀའམ། ཕྱོགས་མཚམས་སོ
pharitvā|ཁྱབ་པར་བྱས་ཏེ
ti pharitvā adhimuccitvā|ཞེས་བྱ་བ་ནི་ཁྱབ་པར་བྱས་ཤིང་མོས་པར་བྱས་ཏེ
tathā dutiya|དེ་བཞིན་དུ་གཉིས་པ་ཞེས་བྱ་བ
nti yatheva ekaṃ disaṃ tathā dutiyaṃ disaṃ tathā tatiyaṃ disaṃ|ནི་ཕྱོགས་གཅིག་པོ་ཇི་ལྟ་བ་དེ་བཞིན་དུ་ཕྱོགས་གཉིས་པ་དང་དེ་བཞིན་དུ་ཕྱོགས་གསུམ་པ
tathā catutthaṃ disaṃ tathā uddhaṃ tathā adho tathā tiriyaṃ tathā vidisaṃ|དེ་བཞིན་དུ་ཕྱོགས་བཞི་པ། དེ་བཞིན་དུ་སྟེང་། དེ་བཞིན་དུ་འོག དེ་བཞིན་དུ་ཐད་ཀ དེ་བཞིན་དུ་ཕྱོགས་མཚམས་སོ
sabbadhi sabbattatāya sabbāvantaṃ loka|ཀུན་ཏུ་ཐམས་ཅད་བདག་ཉིད་དུ་འཇིག་རྟེན་མཐའ་དག་ཅེས་བྱ་བ
nti sabbena sabbaṃ sabbathā sabbaṃ asesaṃ nissesaṃ|ནི་ཐམས་ཅད་ཀྱིས་ཐམས་ཅད། རྣམ་པ་ཐམས་ཅད་དུ་ཐམས་ཅད། ལྷག་མ་མེད་པ། མ་ལུས་པའོ
pariyādāyavacanametaṃ|འདི་ནི་མ་ལུས་པར་བརྗོད་པའི་ཚིག་གོ
vipulenā|ཡངས་པས
ti yaṃ vipulaṃ taṃ mahaggataṃ|ཞེས་བྱ་བ་ནི་ཡངས་པ་གང་ཡིན་པ་དེ་རྒྱ་ཆེན་པོར་གྱུར་པའོ
yaṃ mahaggataṃ taṃ appamāṇaṃ|རྒྱ་ཆེན་པོར་གྱུར་པ་གང་ཡིན་པ་དེ་ཚད་མེད་པའོ
yaṃ appamāṇaṃ so avero|ཚད་མེད་པ་གང་ཡིན་པ་དེ་འཁོན་མེད་པའོ
yo avero so abyāpajjo|འཁོན་མེད་པ་གང་ཡིན་པ་དེ་གནོད་སེམས་མེད་པའོ
idha bhikkhu yasmiṃ samaye rūpūpapattiyā maggaṃ bhāveti vivicceva kāmehi vivicca akusalehi dhammehi avitakkaṃ vicāramattaṃ vivekajaṃ|འདི་ན་དགེ་སློང་གང་གི་ཚེ་གཟུགས་སུ་སྐྱེ་བའི་ལམ་སྒོམ་པ་ན་འདོད་པ་རྣམས་ལས་དབེན་པ་ཉིད། མི་དགེ་བའི་ཆོས་རྣམས་ལས་དབེན་པ། རྟོག་པ་མེད་ཅིང་དཔྱོད་པ་ཙམ། དབེན་པ་ལས་སྐྱེས་པ
idha bhikkhu yasmiṃ samaye rūpūpapattiyā|འདི་ན་དགེ་སློང་གང་གི་ཚེ་གཟུགས་སུ་སྐྱེ་བའི
maggaṃ bhāveti vitakkavicārānaṃ vūpasamā|ལམ་སྒོམ་པ་ན་རྟོག་པ་དང་དཔྱོད་པ་ཉེ་བར་ཞི་བའི་ཕྱིར
pahānā dukkhassa ca pahānā|སྤངས་པའི་ཕྱིར་དང་སྡུག་བསྔལ་ཡང་སྤངས་པའི་ཕྱིར
idha bhikkhu yasmiṃ samaye rūpāvacaraṃ jhānaṃ bhāveti kiriyaṃ|འདི་ན་དགེ་སློང་གང་གི་ཚེ་གཟུགས་ན་སྤྱོད་པའི་བསམ་གཏན་བྱ་བ
neva kusalaṃ nākusalaṃ na ca kammavipākaṃ diṭṭhadhammasukhavihāraṃ sukhassa ca pahānā dukkhassa ca pahānā|དགེ་བའང་མིན་མི་དགེ་བའང་མིན་ལས་ཀྱི་རྣམ་སྨིན་ཡང་མིན་པ། མཐོང་བའི་ཆོས་ལ་བདེ་བར་གནས་པ་བསྒོམ་པ་ན་བདེ་བའང་སྤངས་པ་དང་སྡུག་བསྔལ་ཡང་སྤངས་པའི་ཕྱིར
sabbattatāya sabbāvantaṃ lokaṃ mettāsahagatena|བདག་ཉིད་དུ་འཇིག་རྟེན་མཐའ་དག་ལ་བྱམས་པ་དང་ལྡན་པའི
pañca sikkhāpadāni|བསླབ་པའི་གཞི་ལྔ་ནི
yā tasmiṃ samaye cetanā sañcetanā sañcetayitattaṃ|དེའི་ཚེ་སེམས་པ། ཀུན་ཏུ་སེམས་པ། བསམས་པ་ཉིད་གང་ཡིན་པ
avasesā dhammā veramaṇiyā sampayuttā|ཆོས་ལྷག་མ་རྣམས་ནི་སྤོང་བ་དང་མཚུངས་པར་ལྡན་པའོ
avasesā dhammā cetanāya sampayuttā|ཆོས་ལྷག་མ་རྣམས་ནི་སེམས་པ་དང་མཚུངས་པར་ལྡན་པའོ
katame dhammā sikkhā|ཆོས་གང་དག་བསླབ་པ་ཞེ་ན
ime dhammā sikkhā|ཆོས་འདི་དག་ནི་བསླབ་པའོ
arūpūpapattiyā maggaṃ bhāveti|གཟུགས་མེད་དུ་སྐྱེ་བའི་ལམ་སྒོམ
lokuttaraṃ jhānaṃ bhāveti niyyānikaṃ apacayagāmiṃ diṭṭhigatānaṃ pahānāya paṭhamāya bhūmiyā pattiyā vivicceva kāmehi|འཇིག་རྟེན་ལས་འདས་པའི་བསམ་གཏན་ངེས་པར་འབྱུང་བར་བྱེད་པ། འགྲིབ་པར་འགྲོ་བ། ལྟ་བར་གྱུར་པ་རྣམས་སྤང་བ་དང་ས་དང་པོ་ཐོབ་པའི་ཕྱིར་སྒོམ་པ་ན་འདོད་པ་རྣམས་ལས་དབེན་པ་ཉིད
na hetu sahetūkā|རྒྱུ་མ་ཡིན་རྒྱུ་དང་བཅས་པ
"""))
RULE = [("pāṇātipātā", "སྲོག་གཅོད་པ"), ("adinnādānā", "མ་བྱིན་པར་ལེན་པ"), ("kāmesumicchācārā", "འདོད་པ་ལ་ལོག་པར་གཡེམ་པ"),
        ("musāvādā", "རྫུན་དུ་སྨྲ་བ"), ("surāmerayamajjapamādaṭṭhānā", "ཆང་དང་བཅོས་པའི་བཏུང་བས་རབ་ཏུ་མྱོས་ཤིང་བག་མེད་པའི་གནས")]
DET = "ལས་སྤོང་བ། རྣམ་པར་སྤོང་བ། སོ་སོར་སྤོང་བ། སྡོམ་པ། མི་བྱེད་པ། མི་འགྱིད་པ། མི་འདའ་བ། མཚམས་ལས་མི་འགོང་བ"
MOODS = [("somanassasahagataṃ ñāṇasampayuttaṃ", "ཡིད་བདེ་དང་ལྡན་པ་ཤེས་པ་དང་མཚུངས་པར་ལྡན་པ"),
         ("somanassasahagataṃ ñāṇasampayuttaṃ sasaṅkhārena", "ཡིད་བདེ་དང་ལྡན་པ་ཤེས་པ་དང་མཚུངས་པར་ལྡན་པ། འདུ་བྱེད་དང་བཅས་པས"),
         ("upekkhāsahagataṃ ñāṇavippayuttaṃ sasaṅkhārena", "བཏང་སྙོམས་དང་ལྡན་པ་ཤེས་པ་དང་མི་ལྡན་པ། འདུ་བྱེད་དང་བཅས་པས"),
         ("ñāṇavippayuttaṃ sasaṅkhārena", "ཤེས་པ་དང་མི་ལྡན་པ། འདུ་བྱེད་དང་བཅས་པས"), ("majjhimaṃ paṇītaṃ", "འབྲིང་དང་གྱ་ནོམ་པ"),
         ("paṇītaṃ", "གྱ་ནོམ་པ")]
for p, b in RULE:
    n = b + "་སྤོང་བའི་བསླབ་པའི་གཞི"
    X[f"{p} veramaṇī sikkhāpadaṃ"] = n
    X[f"tattha katamaṃ {p} veramaṇī sikkhāpadaṃ"] = f"དེ་ལ་{n}་གང་ཞེ་ན"
    X[f"{p} viramantassa"] = f"{b}་ལས་སྤོང་བའི"
    X[f"{p} viramantassa phasso"] = f"{b}་ལས་སྤོང་བའི་རེག་པ"
    X[f"yā tasmiṃ samaye {p} ārati virati paṭivirati veramaṇī akiriyā akaraṇaṃ anajjhāpatti velāanatikkamo setughāto"] = f"དེའི་ཚེ་{b}་{DET}། ཟམ་པ་བཅོམ་པ་གང་ཡིན་པ"
    X[f"yā tasmiṃ samaye {p} ārati virati paṭivirati veramaṇī"] = f"དེའི་ཚེ་{b}་ལས་སྤོང་བ། རྣམ་པར་སྤོང་བ། སོ་སོར་སྤོང་བ། སྡོམ་པ"
    X[f"yā tasmiṃ samaye {p} ārati virati paṭivirati"] = f"དེའི་ཚེ་{b}་ལས་སྤོང་བ། རྣམ་པར་སྤོང་བ། སོ་སོར་སྤོང་བ"
    X[f"{p} ārati virati paṭivirati veramaṇī akiriyā akaraṇaṃ anajjhāpatti velāanatikkamo setughāto"] = f"{b}་{DET}། ཟམ་པ་བཅོམ་པ"
    for m, mb in MOODS:
        X[f"{m} {p} viramantassa"] = f"{mb}་{b}་ལས་སྤོང་བའི"
        pre = "yasmiṃ samaye kāmāvacaraṃ kusalaṃ cittaṃ uppannaṃ hoti "
        X[f"{pre}{m} {p} viramantassa"] = f"གང་གི་ཚེ་འདོད་པ་ན་སྤྱོད་པའི་དགེ་བའི་སེམས་{mb}་སྐྱེས་པ་ན་{b}་ལས་སྤོང་བའི"
        X[f"hoti {m} {p} viramantassa"] = f"{mb}་སྐྱེས་པ་ན་{b}་ལས་སྤོང་བའི"
        X[f"uppannaṃ hoti {m} {p} viramantassa"] = f"{mb}་སྐྱེས་པ་ན་{b}་ལས་སྤོང་བའི"
        X[f"cittaṃ uppannaṃ hoti {m} {p} viramantassa"] = f"སེམས་{mb}་སྐྱེས་པ་ན་{b}་ལས་སྤོང་བའི"
        X[f"{pre}{m} {p}"] = f"གང་གི་ཚེ་འདོད་པ་ན་སྤྱོད་པའི་དགེ་བའི་སེམས་{mb}་སྐྱེས་པ་ན་{b}་ལས"
X.update(table("""
yasmiṃ samaye kāmāvacaraṃ kusalaṃ|གང་གི་ཚེ་འདོད་པ་ན་སྤྱོད་པའི་དགེ་བའི
cittaṃ uppannaṃ hoti somanassasahagataṃ ñāṇasampayuttaṃ pāṇātipātā viramantassa|སེམས་ཡིད་བདེ་དང་ལྡན་པ་ཤེས་པ་དང་མཚུངས་པར་ལྡན་པ་སྐྱེས་པ་ན་སྲོག་གཅོད་པ་ལས་སྤོང་བའི
yasmiṃ samaye kāmāvacaraṃ kusalaṃ cittaṃ uppannaṃ|གང་གི་ཚེ་འདོད་པ་ན་སྤྱོད་པའི་དགེ་བའི་སེམས་སྐྱེས་པ
yasmiṃ samaye kāmāvacaraṃ kusalaṃ cittaṃ|གང་གི་ཚེ་འདོད་པ་ན་སྤྱོད་པའི་དགེ་བའི་སེམས
viramantassa|སྤོང་བའི
yasmiṃ samaye kāmāvacare kusalaṃ cittaṃ uppannaṃ hoti somanassasahagataṃ ñāṇasampayuttaṃ sasaṅkhārena|གང་གི་ཚེ་འདོད་པ་ན་སྤྱོད་པའི་དགེ་བའི་སེམས་ཡིད་བདེ་དང་ལྡན་པ་ཤེས་པ་དང་མཚུངས་པར་ལྡན་པ། འདུ་བྱེད་དང་བཅས་པས་སྐྱེས་པ
"""))
X["cetasā vipulena mahaggatena appamāṇena averena abyāpajjena pharitvā viharati"] = "སེམས་ཡངས་པ། རྒྱ་ཆེན་པོར་གྱུར་པ། ཚད་མེད་པ། འཁོན་མེད་པ། གནོད་སེམས་མེད་པས་ཁྱབ་པར་བྱས་ཏེ་གནས"
X["yā tasmiṃ samaye"] = "དེའི་ཚེ་གང་ཡིན་པ"
