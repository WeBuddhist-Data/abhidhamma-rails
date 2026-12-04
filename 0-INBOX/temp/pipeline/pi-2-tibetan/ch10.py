"""Chapters 10-11: awakening factors and the path."""
from lex import table

X = {}
DET = "དབེན་པ་ལ་བརྟེན་པ། འདོད་ཆགས་དང་བྲལ་བ་ལ་བརྟེན་པ། འགོག་པ་ལ་བརྟེན་པ། རྣམ་པར་སྤོང་བར་འགྱུར་བ"
BJ = [("satisambojjhaṅg", "དྲན་པ"), ("dhammavicayasambojjhaṅg", "ཆོས་རབ་ཏུ་རྣམ་འབྱེད"), ("vīriyasambojjhaṅg", "བརྩོན་འགྲུས"),
      ("pītisambojjhaṅg", "དགའ་བ"), ("passaddhisambojjhaṅg", "ཤིན་སྦྱངས"), ("samādhisambojjhaṅg", "ཏིང་ངེ་འཛིན"),
      ("upekkhāsambojjhaṅg", "བཏང་སྙོམས")]
for p, b in BJ:
    n = b + "་ཡང་དག་བྱང་ཆུབ་ཀྱི་ཡན་ལག"
    X[f"tattha katamo {p}o"] = f"དེ་ལ་{n}་གང་ཞེ་ན"
    X[f"{p}aṃ bhāveti"] = f"{n}་བསྒོམ"
    X[f"idha bhikkhu {p}aṃ bhāveti vivekanissitaṃ virāganissitaṃ"] = f"འདི་ན་དགེ་སློང་{n}་དབེན་པ་ལ་བརྟེན་པ། འདོད་ཆགས་དང་བྲལ་བ་ལ་བརྟེན་པ"
    X[f"{p}aṃ bhāveti vivekanissitaṃ virāganissitaṃ nirodhanissitaṃ vossaggapariṇāmiṃ"] = f"{n}་{DET}་བསྒོམ"
    X[f"{p}o"] = n
    X[f"avasesā dhammā {p}asampayuttā"] = f"ཆོས་ལྷག་མ་རྣམས་ནི་{n}་དང་མཚུངས་པར་ལྡན་པའོ"
TAIL = "མངོན་པར་ཤེས་པ་དང་རྫོགས་པར་བྱང་ཆུབ་པ་དང་མྱ་ངན་ལས་འདས་པར་འགྱུར་རོ"
PAIRS = [("ajjhattaṃ dhammesu sati", "ནང་གི་ཆོས་རྣམས་ལ་དྲན་པ", 0), ("bahiddhā dhammesu sati", "ཕྱི་རོལ་གྱི་ཆོས་རྣམས་ལ་དྲན་པ", 0),
         ("ajjhattaṃ dhammesu pavicayo", "ནང་གི་ཆོས་རྣམས་ལ་རབ་ཏུ་རྣམ་འབྱེད", 1), ("bahiddhā dhammesu pavicayo", "ཕྱི་རོལ་གྱི་ཆོས་རྣམས་ལ་རབ་ཏུ་རྣམ་འབྱེད", 1),
         ("kāyikaṃ vīriyaṃ", "ལུས་ཀྱི་བརྩོན་འགྲུས", 2), ("cetasikaṃ vīriyaṃ", "སེམས་ཀྱི་བརྩོན་འགྲུས", 2),
         ("savitakkasavicārā pīti", "རྟོག་པ་དང་བཅས་ཤིང་དཔྱོད་པ་དང་བཅས་པའི་དགའ་བ", 3), ("avitakkaavicārā pīti", "རྟོག་པ་མེད་ཅིང་དཔྱོད་པ་མེད་པའི་དགའ་བ", 3),
         ("kāyapassaddhi", "ལུས་ཤིན་སྦྱངས", 4), ("cittapassaddhi", "སེམས་ཤིན་སྦྱངས", 4),
         ("savitakko savicāro samādhi", "རྟོག་པ་དང་བཅས་ཤིང་དཔྱོད་པ་དང་བཅས་པའི་ཏིང་ངེ་འཛིན", 5), ("avitakko avicāro samādhi", "རྟོག་པ་མེད་ཅིང་དཔྱོད་པ་མེད་པའི་ཏིང་ངེ་འཛིན", 5),
         ("ajjhattaṃ dhammesu upekkhā", "ནང་གི་ཆོས་རྣམས་ལ་བཏང་སྙོམས", 6), ("bahiddhā dhammesu upekkhā", "ཕྱི་རོལ་གྱི་ཆོས་རྣམས་ལ་བཏང་སྙོམས", 6)]
for p, b, i in PAIRS:
    n = BJ[i][1] + "་ཡང་དག་བྱང་ཆུབ་ཀྱི་ཡན་ལག"
    X[f"atthi {p}"] = f"{b}་ཡང་ཡོད"
    X[f"yadapi {p} tadapi {BJ[i][0]}o abhiññāya sambodhāya nibbānāya saṃvattati"] = f"{b}་གང་ཡིན་པ་དེ་ཡང་{n}་སྟེ། {TAIL}"
PATH = [("sammādiṭṭhi", "ཡང་དག་པའི་ལྟ་བ"), ("sammāsaṅkapp", "ཡང་དག་པའི་རྟོག་པ"), ("sammāvāc", "ཡང་དག་པའི་ངག"),
        ("sammākammant", "ཡང་དག་པའི་ལས་ཀྱི་མཐའ"), ("sammāājīv", "ཡང་དག་པའི་འཚོ་བ"), ("sammāvāyām", "ཡང་དག་པའི་རྩོལ་བ"),
        ("sammāsati", "ཡང་དག་པའི་དྲན་པ"), ("sammāsamādhi", "ཡང་དག་པའི་ཏིང་ངེ་འཛིན")]
ACC = ["sammādiṭṭhiṃ", "sammāsaṅkappaṃ", "sammāvācaṃ", "sammākammantaṃ", "sammāājīvaṃ", "sammāvāyāmaṃ", "sammāsatiṃ", "sammāsamādhiṃ"]
INS = ["sammādiṭṭhiyā", "sammāsaṅkappena", "sammāvācāya", "sammākammantena", "sammāājīvena", "sammāvāyāmena", "sammāsatiyā", "sammāsamādhinā"]
for (p, b), a, ins in zip(PATH, ACC, INS):
    X[f"{a} bhāveti"] = f"{b}་བསྒོམ"
    X[f"idha bhikkhu {a} bhāveti vivekanissitaṃ virāganissitaṃ nirodhanissitaṃ vossaggapariṇāmiṃ"] = f"འདི་ན་དགེ་སློང་{b}་{DET}་བསྒོམ"
    X[f"{a} bhāveti vivekanissitaṃ virāganissitaṃ nirodhanissitaṃ vossaggapariṇāmiṃ"] = f"{b}་{DET}་བསྒོམ"
    X[f"avasesā dhammā {ins} sampayuttā"] = f"ཆོས་ལྷག་མ་རྣམས་ནི་{b}་དང་མཚུངས་པར་ལྡན་པའོ"
X.update(table("""
nirodhanissitaṃ vossaggapariṇāmiṃ|འགོག་པ་ལ་བརྟེན་པ། རྣམ་པར་སྤོང་བར་འགྱུར་བ
satta bojjhaṅgā|བྱང་ཆུབ་ཀྱི་ཡན་ལག་བདུན་ནི
tattha katame satta bojjhaṅgā|དེ་ལ་བྱང་ཆུབ་ཀྱི་ཡན་ལག་བདུན་གང་ཞེ་ན
tasmiṃ samaye satta bojjhaṅgā honti|དེའི་ཚེ་བྱང་ཆུབ་ཀྱི་ཡན་ལག་བདུན་ཡོད་དེ
ime vuccanti satta bojjhaṅgā|འདི་དག་ནི་བྱང་ཆུབ་ཀྱི་ཡན་ལག་བདུན་ཞེས་བྱའོ
avasesā dhammā sattahi bojjhaṅgehi sampayuttā|ཆོས་ལྷག་མ་རྣམས་ནི་བྱང་ཆུབ་ཀྱི་ཡན་ལག་བདུན་དང་མཚུངས་པར་ལྡན་པའོ
idha bhikkhu satimā hoti paramena satinepakkena samannāgato|འདི་ན་དགེ་སློང་དྲན་པ་དང་ལྡན་ཞིང་མཆོག་ཏུ་གྱུར་པའི་དྲན་པའི་རྟོག་པ་འགྲུས་པ་དང་ལྡན་པ་ཡིན
cirakatampi cirabhāsitampi saritā hoti anussaritā|ཡུན་རིང་པོ་ནས་བྱས་པ་དང་ཡུན་རིང་པོ་ནས་སྨྲས་པ་ཡང་དྲན། རྗེས་སུ་དྲན་པར་བྱེད་པ་ཡིན
so tathā sato viharanto taṃ dhammaṃ paññāya pavicinati pavicarati parivīmaṃsamāpajjati|དེ་དེ་ལྟར་དྲན་པ་དང་ལྡན་པར་གནས་པ་ན་ཆོས་དེ་ཤེས་རབ་ཀྱིས་རབ་ཏུ་རྣམ་པར་འབྱེད། རབ་ཏུ་དཔྱོད། ཡོངས་སུ་དཔྱོད་པར་འགྱུར
tassa taṃ dhammaṃ paññāya pavicinato pavicarato parivīmaṃsamāpajjato āraddhaṃ hoti vīriyaṃ asallīnaṃ|དེས་ཆོས་དེ་ཤེས་རབ་ཀྱིས་རབ་ཏུ་རྣམ་པར་འབྱེད། རབ་ཏུ་དཔྱོད། ཡོངས་སུ་དཔྱོད་པ་ན་བརྩོན་འགྲུས་མི་ཞུམ་པ་རྩོམ་པར་འགྱུར
āraddhavīriyassa uppajjati pīti nirāmisā|བརྩོན་འགྲུས་བརྩམས་པ་ལ་ཟང་ཟིང་མེད་པའི་དགའ་བ་སྐྱེའོ
pītimanassa kāyopi passambhati|ཡིད་དགའ་བའི་ལུས་ཀྱང་ཤིན་ཏུ་སྦྱངས་པར་འགྱུར
cittampi passambhati|སེམས་ཀྱང་ཤིན་ཏུ་སྦྱངས་པར་འགྱུར
passaddhakāyassa sukhino cittaṃ samādhiyati|ལུས་ཤིན་ཏུ་སྦྱངས་ཤིང་བདེ་བའི་སེམས་མཉམ་པར་འཇོག་པར་འགྱུར
so tathā samāhitaṃ cittaṃ sādhukaṃ ajjhupekkhitā hoti|དེ་དེ་ལྟར་མཉམ་པར་བཞག་པའི་སེམས་ལ་ལེགས་པར་བཏང་སྙོམས་བྱེད་པ་ཡིན
yā pīti pāmojjaṃ āmodanā pamodanā hāso pahāso vitti odagyaṃ attamanatā cittassa pītisambojjhaṅgo|དགའ་བ། རབ་ཏུ་དགའ་བ། ཀུན་དགའ། རབ་དགའ། རངས་པ། རབ་ཏུ་རངས་པ། སིམ་པ། སྤྲོ་བ། སེམས་ཚིམ་པ་ཉིད་གང་ཡིན་པ་འདི་ནི་དགའ་བ་ཡང་དག་བྱང་ཆུབ་ཀྱི་ཡན་ལག་གོ
yā vedanākkhandhassa saññākkhandhassa saṅkhārakkhandhassa viññāṇakkhandhassa|ཚོར་བའི་ཕུང་པོ་དང་འདུ་ཤེས་ཀྱི་ཕུང་པོ་དང་འདུ་བྱེད་ཀྱི་ཕུང་པོ་དང་རྣམ་པར་ཤེས་པའི་ཕུང་པོའི་གང་ཡིན་པ
passaddhi paṭippassaddhi passambhanā paṭippassambhanā paṭippassambhitattaṃ passaddhisambojjhaṅgo|ཤིན་སྦྱངས། ཤིན་ཏུ་ཞི་བ། ཤིན་ཏུ་སྦྱོང་བ། ཀུན་ཏུ་ཞི་བར་བྱེད་པ། ཤིན་ཏུ་སྦྱངས་པ་ཉིད་འདི་ནི་ཤིན་སྦྱངས་ཡང་དག་བྱང་ཆུབ་ཀྱི་ཡན་ལག་གོ
yā upekkhā upekkhanā ajjhupekkhanā majjhattatā cittassa upekkhāsambojjhaṅgo|བཏང་སྙོམས། བཏང་སྙོམས་བྱེད་པ། ལྷག་པར་བཏང་སྙོམས་བྱེད་པ། སེམས་དབུས་སུ་གནས་པ་ཉིད་གང་ཡིན་པ་འདི་ནི་བཏང་སྙོམས་ཡང་དག་བྱང་ཆུབ་ཀྱི་ཡན་ལག་གོ
yā tasmiṃ samaye upekkhā upekkhanā ajjhupekkhanā majjhattatā cittassa upekkhāsambojjhaṅgo|དེའི་ཚེ་བཏང་སྙོམས། བཏང་སྙོམས་བྱེད་པ། ལྷག་པར་བཏང་སྙོམས་བྱེད་པ། སེམས་དབུས་སུ་གནས་པ་ཉིད་གང་ཡིན་པ་འདི་ནི་བཏང་སྙོམས་ཡང་དག་བྱང་ཆུབ་ཀྱི་ཡན་ལག་གོ
idha bhikkhu yasmiṃ samaye lokuttaraṃ jhānaṃ bhāveti niyyānikaṃ apacayagāmiṃ diṭṭhigatānaṃ|འདི་ན་དགེ་སློང་གང་གི་ཚེ་འཇིག་རྟེན་ལས་འདས་པའི་བསམ་གཏན་ངེས་པར་འབྱུང་བར་བྱེད་པ། འགྲིབ་པར་འགྲོ་བ། ལྟ་བར་གྱུར་པ་རྣམས
yo tasmiṃ samaye phasso hoti|དེའི་ཚེ་རེག་པ་གང་ཡིན་པ
tasseva lokuttarassa kusalassa jhānassa katattā|འཇིག་རྟེན་ལས་འདས་པའི་དགེ་བའི་བསམ་གཏན་དེ་ཉིད་བྱས་པ་དང་
bhāvitattā vipākaṃ vivicceva kāmehi|བསྒོམས་པའི་ཕྱིར་རྣམ་པར་སྨིན་པ་འདོད་པ་རྣམས་ལས་དབེན་པ་ཉིད
ariyo aṭṭhaṅgiko maggo|འཕགས་པའི་ལམ་ཡན་ལག་བརྒྱད་པ་ནི
tattha katamo aṭṭhaṅgiko maggo|དེ་ལ་ལམ་ཡན་ལག་བརྒྱད་པ་གང་ཞེ་ན
tattha katamo pañcaṅgiko maggo|དེ་ལ་ལམ་ཡན་ལག་ལྔ་པ་གང་ཞེ་ན
avasesā dhammā aṭṭhaṅgikena maggena sampayuttā|ཆོས་ལྷག་མ་རྣམས་ནི་ལམ་ཡན་ལག་བརྒྱད་པ་དང་མཚུངས་པར་ལྡན་པའོ
avasesā dhammā pañcaṅgikena maggena sampayuttā|ཆོས་ལྷག་མ་རྣམས་ནི་ལམ་ཡན་ལག་ལྔ་པ་དང་མཚུངས་པར་ལྡན་པའོ
idha bhikkhu vivicceva kāmehi vivicca akusalehi dhammehi savitakkaṃ savicāraṃ|འདི་ན་དགེ་སློང་འདོད་པ་རྣམས་ལས་དབེན་པ་ཉིད། མི་དགེ་བའི་ཆོས་རྣམས་ལས་དབེན་པ། རྟོག་པ་དང་བཅས་པ། དཔྱོད་པ་དང་བཅས་པ
ti tatiyaṃ jhānaṃ upasampajja viharati|ཞེས་གང་ལ་བརྗོད་པའི་བསམ་གཏན་གསུམ་པ་ཉེ་བར་བསྒྲུབས་ཏེ་གནས
chandaṃ janeti vāyamati vīriyaṃ ārabhati cittaṃ paggaṇhāti padahati|འདུན་པ་སྐྱེད། འབད། བརྩོན་འགྲུས་རྩོམ། སེམས་རབ་ཏུ་འཛིན། རབ་ཏུ་སྤོང
yo takko vitakko saṅkappo appanā byappanā cetaso abhiniropanā sammāsaṅkappo maggaṅgaṃ maggapariyāpannaṃ|རྟོག་གེ། རྣམ་པར་རྟོག་པ། ཀུན་ཏུ་རྟོག་པ། གཏོད་པ། རབ་ཏུ་གཏོད་པ། སེམས་མངོན་པར་འགོད་པ། ཡང་དག་པའི་རྟོག་པ། ལམ་གྱི་ཡན་ལག ལམ་དུ་གཏོགས་པ་གང་ཡིན་པ
yā micchāājīvā ārati virati paṭivirati veramaṇī akiriyā akaraṇaṃ anajjhāpatti velāanatikkamo|ལོག་པའི་འཚོ་བ་ལས་སྤོང་བ། རྣམ་པར་སྤོང་བ། སོ་སོར་སྤོང་བ། སྡོམ་པ། མི་བྱེད་པ། མི་འགྱིད་པ། མི་འདའ་བ། མཚམས་ལས་མི་འགོང་བ
idha bhikkhu yasmiṃ|འདི་ན་དགེ་སློང་གང་གི
samaye lokuttaraṃ jhānaṃ bhāveti niyyānikaṃ apacayagāmiṃ diṭṭhigatānaṃ pahānāya paṭhamāya bhūmiyā pattiyā vivicceva kāmehi|ཚེ་འཇིག་རྟེན་ལས་འདས་པའི་བསམ་གཏན་ངེས་པར་འབྱུང་བར་བྱེད་པ། འགྲིབ་པར་འགྲོ་བ། ལྟ་བར་གྱུར་པ་རྣམས་སྤང་བ་དང་ས་དང་པོ་ཐོབ་པའི་ཕྱིར་འདོད་པ་རྣམས་ལས་དབེན་པ་ཉིད
"""))
