"""Words, phrases, clauses and headings for the supramundane chapter (1-1-5)."""


def table(rows):
    return dict(row.split("|") for row in rows.strip().split("\n"))


FACTOR = "ལམ་གྱི་ཡན་ལག"

# single terms (also used inside synonym lists)
W = table("""
maggaṅgaṃ|ལམ་གྱི་ཡན་ལག
maggapariyāpannaṃ|ལམ་དུ་གཏོགས་པ
pītisambojjhaṅgo|དགའ་བ་ཡང་དག་བྱང་ཆུབ་ཀྱི་ཡན་ལག
samādhisambojjhaṅgo|ཏིང་ངེ་འཛིན་ཡང་དག་བྱང་ཆུབ་ཀྱི་ཡན་ལག
vīriyasambojjhaṅgo|བརྩོན་འགྲུས་ཡང་དག་བྱང་ཆུབ་ཀྱི་ཡན་ལག
satisambojjhaṅgo|དྲན་པ་ཡང་དག་བྱང་ཆུབ་ཀྱི་ཡན་ལག
dhammavicayasambojjhaṅgo|ཆོས་རབ་ཏུ་རྣམ་འབྱེད་ཡང་དག་བྱང་ཆུབ་ཀྱི་ཡན་ལག
passaddhisambojjhaṅgo|ཤིན་ཏུ་སྦྱངས་པ་ཡང་དག་བྱང་ཆུབ་ཀྱི་ཡན་ལག
cetaso|སེམས་ཀྱི
abhiniropanā|མངོན་པར་འཇོག་པ
attamanatā cittassa|སེམས་ཡིད་རངས་པ་ཉིད
anaññātaññassāmītindriyaṃ|མ་ཤེས་པ་ཀུན་ཤེས་པར་བྱེད་པའི་དབང་པོ
aññindriyaṃ|ཀུན་ཤེས་པའི་དབང་པོ
sammāvācā|ཡང་དག་པའི་ངག
sammākammanto|ཡང་དག་པའི་ལས་ཀྱི་མཐའ
sammāājīvo|ཡང་དག་པའི་འཚོ་བ
navindriyāni|དབང་པོ་དགུ
aṭṭhaṅgiko maggo|ཡན་ལག་བརྒྱད་པའི་ལམ
anajjhāpatti|ཉེས་པ་མི་འབྱུང་བ
velāanatikkamo|མཚམས་ལས་མི་འདའ་བ
setughāto|ཟམ་པ་བཅོམ་པ
""")

OPEN = "དུས་གང་གི་ཚེ་འཇིག་རྟེན་ལས་འདས་པའི་"
P = table("""
yasmiṃ samaye lokuttaraṃ jhānaṃ bhāveti|དུས་གང་གི་ཚེ་འཇིག་རྟེན་ལས་འདས་པའི་བསམ་གཏན་བསྒོམ་པར་བྱེད་དེ
yasmiṃ samaye lokuttaraṃ maggaṃ bhāveti|དུས་གང་གི་ཚེ་འཇིག་རྟེན་ལས་འདས་པའི་ལམ་བསྒོམ་པར་བྱེད་དེ
niyyānikaṃ|ངེས་པར་འབྱུང་བར་བྱེད་པ
apacayagāmiṃ|འགྲིབ་པར་འགྲོ་བ
diṭṭhigatānaṃ|ལྟ་བར་གྱུར་པ་རྣམས
pahānāya|སྤང་བའི་ཕྱིར
diṭṭhigatānaṃ pahānāya|ལྟ་བར་གྱུར་པ་རྣམས་སྤང་བའི་ཕྱིར
kāmarāgabyāpādānaṃ|འདོད་ཆགས་དང་གནོད་སེམས་རྣམས
tanubhāvāya|སྲབ་པར་བྱ་བའི་ཕྱིར
anavasesappahānāya|མ་ལུས་པར་སྤང་བའི་ཕྱིར
rūparāgaarūparāgamānauddhaccaavijjāya|གཟུགས་ཀྱི་འདོད་ཆགས་དང་གཟུགས་མེད་ཀྱི་འདོད་ཆགས་དང་ང་རྒྱལ་དང་རྒོད་པ་དང་མ་རིག་པ
paṭhamāya|དང་པོ
bhūmiyā pattiyā|ས་ཐོབ་པའི་ཕྱིར
paṭhamāya bhūmiyā pattiyā|ས་དང་པོ་ཐོབ་པའི་ཕྱིར
dutiyāya|ས་གཉིས་པ་ཐོབ་པའི་ཕྱིར
tatiyāya|ས་གསུམ་པ་ཐོབ་པའི་ཕྱིར
catutthāya bhūmiyā pattiyā|ས་བཞི་པ་ཐོབ་པའི་ཕྱིར
suññataṃ|སྟོང་པ་ཉིད
appaṇihitaṃ|སྨོན་པ་མེད་པ
lokuttaraṃ cittaṃ|འཇིག་རྟེན་ལས་འདས་པའི་སེམས
suddhikapaṭipadā|ལམ་འབའ་ཞིག་པའོ
suññatamūlakapaṭipadā|སྟོང་པ་ཉིད་ཀྱི་རྩ་བ་ཅན་གྱི་ལམ་མོ
appaṇihitamūlakapaṭipadā|སྨོན་པ་མེད་པའི་རྩ་བ་ཅན་གྱི་ལམ་མོ
vīsati mahānayā|ཚུལ་ཆེན་པོ་ཉི་ཤུའོ
adhipati|བདག་པོའོ
paṭhamo maggo|ལམ་དང་པོའོ
dutiyo maggo|ལམ་གཉིས་པའོ
tatiyo maggo|ལམ་གསུམ་པའོ
catuttho maggo|ལམ་བཞི་པའོ
""")

for pali, bo in table("""
maggaṃ|ལམ
satipaṭṭhānaṃ|དྲན་པ་ཉེ་བར་གཞག་པ
sammappadhānaṃ|ཡང་དག་པའི་སྤོང་བ
iddhipādaṃ|རྫུ་འཕྲུལ་གྱི་རྐང་པ
indriyaṃ|དབང་པོ
balaṃ|སྟོབས
bojjhaṅgaṃ|བྱང་ཆུབ་ཀྱི་ཡན་ལག
saccaṃ|བདེན་པ
samathaṃ|ཞི་གནས
dhammaṃ|ཆོས
khandhaṃ|ཕུང་པོ
āyatanaṃ|སྐྱེ་མཆེད
dhātuṃ|ཁམས
āhāraṃ|ཟས
phassaṃ|རེག་པ
vedanaṃ|ཚོར་བ
saññaṃ|འདུ་ཤེས
cetanaṃ|སེམས་པ
cittaṃ|སེམས
""").items():
    P[f"lokuttaraṃ {pali} bhāveti"] = f"འཇིག་རྟེན་ལས་འདས་པའི་{bo}་བསྒོམ་པར་བྱེད་པ"

NOW = "དེའི་ཚེ་གང་"
REFRAIN = "སྤོང་བ། བྲལ་བ། སོ་སོར་བྲལ་བ། ཉེ་བར་ཞི་བ། མི་བྱེད་པ། མི་བྱ་བ"
TAIL = "ཉེས་པ་མི་འབྱུང་བ། མཚམས་ལས་མི་འདའ་བ། ཟམ་པ་བཅོམ་པ།"
KNOWING = ("ཤེས་རབ། རབ་ཏུ་ཤེས་པ། རྣམ་པར་འབྱེད་པ། རབ་ཏུ་རྣམ་པར་འབྱེད་པ། ཆོས་རབ་ཏུ་རྣམ་པར་འབྱེད་པ། "
           "མཚན་ཉིད་རྟོགས་པ། ཉེ་བར་མཚོན་པ། སོ་སོར་ཉེ་བར་མཚོན་པ། མཁས་པ་ཉིད། མཁས་པ། ཞིབ་མོར་མཁས་པ")

X = {
    "yā tesaṃ dhammānaṃ anaññātānaṃ adiṭṭhānaṃ appattānaṃ aviditānaṃ asacchikatānaṃ":
        "མ་ཤེས་པ། མ་མཐོང་བ། མ་ཐོབ་པ། མ་རིག་པ། མངོན་སུམ་དུ་མ་བྱས་པའི་ཆོས་དེ་དག",
    "sacchikiriyāya paññā pajānanā vicayo pavicayo dhammavicayo sallakkhaṇā upalakkhaṇā paccupalakkhaṇā paṇḍiccaṃ kosallaṃ nepuññaṃ":
        "མངོན་སུམ་དུ་བྱ་བའི་ཕྱིར། " + KNOWING,
    "yā tesaṃ dhammānaṃ ñātānaṃ diṭṭhānaṃ pattānaṃ viditānaṃ sacchikatānaṃ sacchikiriyāya paññā":
        "ཤེས་པ། མཐོང་བ། ཐོབ་པ། རིག་པ། མངོན་སུམ་དུ་བྱས་པའི་ཆོས་དེ་དག་མངོན་སུམ་དུ་བྱ་བའི་ཕྱིར་ཤེས་རབ་གང་ཡིན་པ",
    "yā tasmiṃ samaye catūhi vacīduccaritehi ārati virati paṭivirati veramaṇī akiriyā akaraṇaṃ":
        NOW + "ངག་གི་ཉེས་སྤྱད་བཞི་ལས་" + REFRAIN,
    "yā tasmiṃ samaye tīhi kāyaduccaritehi ārati virati paṭivirati veramaṇī akiriyā akaraṇaṃ":
        NOW + "ལུས་ཀྱི་ཉེས་སྤྱད་གསུམ་ལས་" + REFRAIN,
    "yā tasmiṃ samaye micchāājīvā ārati virati paṭivirati veramaṇī akiriyā akaraṇaṃ anajjhāpatti":
        NOW + "ལོག་པའི་འཚོ་བ་ལས་" + REFRAIN + "། ཉེས་པ་མི་འབྱུང་བ",
}

STAY = NOW + "སེམས་ཀྱི་གནས་པ། ཡང་དག་པར་གནས་པ། བརྟན་པར་གནས་པ"
X.update({
    "yā tasmiṃ samaye cittassa ṭhiti saṇṭhiti avaṭṭhiti": STAY,
    "yā tasmiṃ samaye cittassa ṭhiti saṇṭhiti avaṭṭhiti avisāhāro avikkhepo avisāhaṭamānasatā samatho":
        STAY + "། མི་འཕྲོ་བ། མི་གཡེང་བ། ཡིད་མི་འཕྲོ་བ་ཉིད། ཞི་གནས",
    "yā tasmiṃ samaye viññāṇakkhandhassa passaddhi paṭipassaddhi passambhanā":
        NOW + "རྣམ་པར་ཤེས་པའི་ཕུང་པོའི་ཤིན་ཏུ་སྦྱངས་པ། རབ་ཏུ་ཤིན་སྦྱངས། རབ་ཏུ་ཞི་བར་བྱེད་པ",
})
P.update(table("""
yasmiṃ samaye lokuttaraṃ jhānaṃ bhāveti niyyānikaṃ apacayagāmiṃ diṭṭhigatānaṃ pahānāya paṭhamāya bhūmiyā|དུས་གང་གི་ཚེ་འཇིག་རྟེན་ལས་འདས་པའི་བསམ་གཏན་ངེས་པར་འབྱུང་བར་བྱེད་པ་འགྲིབ་པར་འགྲོ་བ་བསྒོམ་པར་བྱེད་དེ། ལྟ་བར་གྱུར་པ་རྣམས་སྤང་བའི་ཕྱིར། ས་དང་པོ
pattiyā|ཐོབ་པའི་ཕྱིར
"""))

HEADS = {
    "1-1-5-0": "འཇིག་རྟེན་ལས་འདས་པའི་དགེ་བ།",
    "1-1-5-1-0": "ལམ་འབའ་ཞིག་པ།",
    "1-1-5-2-0": "སྟོང་པ་ཉིད།",
    "1-1-5-3-0": "སྟོང་པ་ཉིད་ཀྱི་རྩ་བ་ཅན་གྱི་ལམ།",
    "1-1-5-4-0": "སྨོན་པ་མེད་པ།",
    "1-1-5-5-0": "སྨོན་པ་མེད་པའི་རྩ་བ་ཅན་གྱི་ལམ།",
    "1-1-5-6-0": "ཚུལ་ཆེན་པོ་ཉི་ཤུ།",
    "1-1-5-7-0": "བདག་པོ།",
}
