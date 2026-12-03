"""Words, phrases, clauses and headings for the indeterminate chapters (1-1-7 to the end of 1-1)."""

from phrases_lokuttara import table

W = table("""
sukhindriyaṃ|བདེ་བའི་དབང་པོ
aññātāvindriyaṃ|ཀུན་ཤེས་པ་དང་ལྡན་པའི་དབང་པོ
tīṇindriyāni|དབང་པོ་གསུམ
ekā cakkhuviññāṇadhātu|མིག་གི་རྣམ་པར་ཤེས་པའི་ཁམས་གཅིག
ekā kāyaviññāṇadhātu|ལུས་ཀྱི་རྣམ་པར་ཤེས་པའི་ཁམས་གཅིག
ekā manodhātu|ཡིད་ཀྱི་ཁམས་གཅིག
manodhātu|ཡིད་ཀྱི་ཁམས
alobho abyākatamūlaṃ|མ་ཆགས་པ་ལུང་དུ་མ་བསྟན་པའི་རྩ་བ
adoso abyākatamūlaṃ|ཞེ་སྡང་མེད་པ་ལུང་དུ་མ་བསྟན་པའི་རྩ་བ
amoho abyākatamūlaṃ|གཏི་མུག་མེད་པ་ལུང་དུ་མ་བསྟན་པའི་རྩ་བ
""")

# sense consciousnesses and their elements
SENSE = {"cakkhu": "མིག", "sota": "རྣ་བ", "ghāna": "སྣ", "jivhā": "ལྕེ", "kāya": "ལུས"}
OBJECT = {"rūpārammaṇa": "གཟུགས", "saddārammaṇa": "སྒྲ", "gandhārammaṇa": "དྲི",
          "rasārammaṇa": "རོ", "phoṭṭhabbārammaṇa": "རེག་བྱ", "dhammārammaṇa": "ཆོས"}
for pali, bo in SENSE.items():
    W[f"{pali}viññāṇaṃ"] = f"{bo}འི་རྣམ་པར་ཤེས་པ" if bo.endswith("བ") and False else f"{bo}་གི་རྣམ་པར་ཤེས་པ"
    W[f"tajjā{pali}viññāṇadhātu"] = f"དེ་ལས་སྐྱེས་པའི་{bo}་གི་རྣམ་པར་ཤེས་པའི་ཁམས"
for key, particle in {"sota": "རྣ་བའི", "ghāna": "སྣའི", "jivhā": "ལྕེའི", "kāya": "ལུས་ཀྱི", "cakkhu": "མིག་གི"}.items():
    W[f"{key}viññāṇaṃ"] = f"{particle}་རྣམ་པར་ཤེས་པ"
    W[f"tajjā{key}viññāṇadhātu"] = f"དེ་ལས་སྐྱེས་པའི་{particle}་རྣམ་པར་ཤེས་པའི་ཁམས"
W["ekā kāyaviññāṇadhātu"] = "ལུས་ཀྱི་རྣམ་པར་ཤེས་པའི་ཁམས་གཅིག"
W["tajjāmanodhātu"] = "དེ་ལས་སྐྱེས་པའི་ཡིད་ཀྱི་ཁམས"

OPEN = "དུས་གང་གི་ཚེ་འདོད་པ་ན་སྤྱོད་པའི་དགེ་བའི་ལས་བྱས་པ་དང་བསགས་པའི་ཕྱིར་རྣམ་པར་སྨིན་པའི་"
BORN = "སྐྱེས་པར་གྱུར་པ"
EVEN, JOY, HAPPY = "བཏང་སྙོམས་དང་ལྷན་ཅིག་པ", "ཡིད་བདེ་བ་དང་ལྷན་ཅིག་པ", "བདེ་བ་དང་ལྷན་ཅིག་པ"
WHICH = "དེའི་ཚེ་གང་"
TOUCH = "སེམས་ཀྱི་འདུས་ཏེ་རེག་པ་ལས་སྐྱེས་པའི་"
BODY = "ལུས་ཀྱི་འདུས་ཏེ་རེག་པ་ལས་སྐྱེས་པའི་"
NEITHER = "སེམས་ཀྱི་སིམ་པ་ཡང་མ་ཡིན་མི་སིམ་པ་ཡང་མ་ཡིན་པ"
FELT = "སྡུག་བསྔལ་ཡང་མ་ཡིན་བདེ་བ་ཡང་མ་ཡིན་པ"
OTHERS = "གཞན་ཡང་དེའི་ཚེ་རྟེན་ཅིང་འབྲེལ་བར་འབྱུང་བའི་གཟུགས་ཅན་མ་ཡིན་པའི་ཆོས་གང་དག་ཡོད་པ"
ASIDE = ("ཚོར་བའི་ཕུང་པོ་བཞག་ནས། འདུ་ཤེས་ཀྱི་ཕུང་པོ་བཞག་ནས། རྣམ་པར་ཤེས་པའི་ཕུང་པོ་བཞག་ནས")


def from_element(name):
    return f"དེ་ལས་སྐྱེས་པའི་{name}་ཁམས་ཀྱི་འདུས་ཏེ་རེག་པ་ལས་སྐྱེས་པའི་"


def born_of(key):
    return from_element(W[f"tajjā{key}viññāṇadhātu"].replace("དེ་ལས་སྐྱེས་པའི་", "").replace("་ཁམས", ""))


HAPPYBODY = "ལུས་ཀྱི་སིམ་པ། ལུས་ཀྱི་བདེ་བ"
MANO = from_element("ཡིད་ཀྱི")

X = {
    "katame dhammā abyākatā": "ལུང་དུ་མ་བསྟན་པའི་ཆོས་རྣམས་གང་ཞེ་ན",
    "ime dhammā abyākatā": "ཆོས་འདི་དག་ནི་ལུང་དུ་མ་བསྟན་པའོ",
    "uppannaṃ hoti upekkhāsahagataṃ rūpārammaṇaṃ": f"{BORN}། {EVEN}། གཟུགས་ལ་དམིགས་པ",
    "upekkhāsahagataṃ saddārammaṇaṃ": f"{EVEN}། སྒྲ་ལ་དམིགས་པ",
    "yaṃ tasmiṃ samaye tajjācakkhuviññāṇadhātusamphassajaṃ cetasikaṃ neva sātaṃ nāsātaṃ":
        WHICH + born_of("cakkhu") + NEITHER,
    "cetosamphassajaṃ adukkhamasukhaṃ vedayitaṃ cetosamphassajā adukkhamasukhā vedanā":
        f"{TOUCH}{FELT}ར་མྱོང་བ། {TOUCH}{FELT}འི་ཚོར་བ",
    "yā tasmiṃ samaye tajjācakkhuviññāṇadhātusamphassajā": WHICH + born_of("cakkhu").rstrip("་"),
    "yā tasmiṃ samaye tajjākāyaviññāṇadhātusamphassajā": WHICH + born_of("kāya").rstrip("་"),
    "yaṃ tasmiṃ samaye tajjākāyaviññāṇadhātusamphassajaṃ kāyikaṃ sātaṃ kāyikaṃ sukhaṃ":
        WHICH + born_of("kāya") + HAPPYBODY,
    "kāyasamphassajaṃ sātaṃ sukhaṃ vedayitaṃ kāyasamphassajā sātā sukhā vedanā":
        f"{BODY}སིམ་པ་བདེ་བར་མྱོང་བ། {BODY}སིམ་པ་བདེ་བའི་ཚོར་བ",
    "yaṃ tasmiṃ samaye kāyikaṃ sātaṃ kāyikaṃ sukhaṃ kāyasamphassajaṃ": f"{WHICH}{HAPPYBODY}། {BODY.rstrip('་')}",
    "sātaṃ sukhaṃ vedayitaṃ kāyasamphassajā sātā sukhā vedanā": f"སིམ་པ་བདེ་བར་མྱོང་བ། {BODY}སིམ་པ་བདེ་བའི་ཚོར་བ",
    "yo tesaṃ arūpīnaṃ dhammānaṃ āyu ṭhiti yapanā yāpanā iriyanā vattanā pālanā jīvitaṃ":
        "གཟུགས་ཅན་མ་ཡིན་པའི་ཆོས་དེ་དག་གི་ཚེ། གནས་པ། འཚོ་བ། འཚོ་བར་བྱེད་པ། སྤྱོད་པ། འཇུག་པ། སྐྱོང་བ། སྲོག་གང་ཡིན་པ",
    "yaṃ tasmiṃ samaye tajjāmanodhātusamphassajaṃ cetasikaṃ neva sātaṃ nāsātaṃ":
        WHICH + from_element("ཡིད་ཀྱི") + NEITHER,
    "yā tasmiṃ samaye tajjāmanodhātusamphassajā": WHICH + from_element("ཡིད་ཀྱི").rstrip("་"),
    "ye vā pana tasmiṃ samaye aññepi atthi": "གཞན་ཡང་དེའི་ཚེ་གང་དག་ཡོད་པ",
    "ye vā pana tasmiṃ samaye": "གཞན་ཡང་དེའི་ཚེ",
    "paṭiccasamuppannā arūpino dhammā ṭhapetvā vedanākkhandhaṃ ṭhapetvā saññākkhandhaṃ ṭhapetvā viññāṇakkhandhaṃ":
        "རྟེན་ཅིང་འབྲེལ་བར་འབྱུང་བའི་གཟུགས་ཅན་མ་ཡིན་པའི་ཆོས། " + ASIDE,
    "aññepi atthi paṭiccasamuppannā arūpino dhammā ṭhapetvā vedanākkhandhaṃ ṭhapetvā saññākkhandhaṃ ṭhapetvā viññāṇakkhandhaṃ":
        "གཞན་རྟེན་ཅིང་འབྲེལ་བར་འབྱུང་བའི་གཟུགས་ཅན་མ་ཡིན་པའི་ཆོས་གང་དག་ཡོད་པ། " + ASIDE,
    "viññāṇakkhandhaṃ": "རྣམ་པར་ཤེས་པའི་ཕུང་པོ",
    "kusalavipākāni pañcaviññāṇāni": "དགེ་བའི་རྣམ་པར་སྨིན་པའི་རྣམ་པར་ཤེས་པ་ལྔའོ",
    "kusalavipākā manodhātu": "དགེ་བའི་རྣམ་པར་སྨིན་པའི་ཡིད་ཀྱི་ཁམས་སོ",
    "kusalavipākā manoviññāṇadhātu somanassasahagatā":
        "དགེ་བའི་རྣམ་པར་སྨིན་པའི་ཡིད་ཀྱི་རྣམ་པར་ཤེས་པའི་ཁམས་ཡིད་བདེ་བ་དང་ལྷན་ཅིག་པའོ",
    "kusalavipākā upekkhāsahagatā manoviññāṇadhātu":
        "དགེ་བའི་རྣམ་པར་སྨིན་པའི་བཏང་སྙོམས་དང་ལྷན་ཅིག་པའི་ཡིད་ཀྱི་རྣམ་པར་ཤེས་པའི་ཁམས་སོ",
    "aṭṭhamahāvipākā": "རྣམ་པར་སྨིན་པ་ཆེན་པོ་བརྒྱད་དོ",
    "rūpāvacaravipākā": "གཟུགས་ན་སྤྱོད་པའི་རྣམ་པར་སྨིན་པའོ",
    "arūpāvacaravipākā": "གཟུགས་མེད་པ་ན་སྤྱོད་པའི་རྣམ་པར་སྨིན་པའོ",
    "lokuttaravipāko": "འཇིག་རྟེན་ལས་འདས་པའི་རྣམ་པར་སྨིན་པའོ",
    "paṭhamamaggavipāko": "ལམ་དང་པོའི་རྣམ་པར་སྨིན་པའོ",
    "dutiyādimaggavipāko": "ལམ་གཉིས་པ་སོགས་ཀྱི་རྣམ་པར་སྨིན་པའོ",
    "kāmarā gabyāpādānaṃ anavasesappahānāya tatiyāya bhūmiyā pattiyā":
        "འདོད་ཆགས་དང་གནོད་སེམས་རྣམས་མ་ལུས་པར་སྤང་བའི་ཕྱིར། ས་གསུམ་པ་ཐོབ་པའི་ཕྱིར",
    "yā tesaṃ aññātāvīnaṃ dhammānaṃ aññā paññā pajānanā vicayo pavicayo dhammavicayo sallakkhaṇā":
        "ཀུན་ཤེས་པ་དང་ལྡན་པའི་ཆོས་དེ་དག་གི་ཀུན་ཤེས་པ། ཤེས་རབ། རབ་ཏུ་ཤེས་པ། རྣམ་པར་འབྱེད་པ། རབ་ཏུ་རྣམ་པར་འབྱེད་པ། "
        "ཆོས་རབ་ཏུ་རྣམ་པར་འབྱེད་པ། མཚན་ཉིད་རྟོགས་པ་གང་ཡིན་པ",
}

# result-consciousness openings
for key, tail in [("cakkhu", ""), ("sota", " uppannaṃ hoti"), ("ghāna", None), ("jivhā", None), ("kāya", None)]:
    name = W[f"{key}viññāṇaṃ"]
    if tail == "":
        X[f"yasmiṃ samaye kāmāvacarassa kusalassa kammassa katattā upacitattā vipākaṃ {key}viññāṇaṃ"] = OPEN + name
    elif tail:
        X[f"yasmiṃ samaye kāmāvacarassa kusalassa kammassa katattā upacitattā vipākaṃ {key}viññāṇaṃ{tail}"] = OPEN + name + BORN
for key, feel, obj in [("ghāna", EVEN, "དྲི"), ("jivhā", EVEN, "རོ"), ("kāya", HAPPY, "རེག་བྱ")]:
    pali = {"ghāna": "upekkhāsahagataṃ gandhārammaṇaṃ", "jivhā": "upekkhāsahagataṃ rasārammaṇaṃ",
            "kāya": "sukhasahagataṃ phoṭṭhabbārammaṇaṃ"}[key]
    X[f"{key}viññāṇaṃ uppannaṃ hoti {pali}"] = f"{W[key + 'viññāṇaṃ']}་{BORN}། {feel}། {obj}་ལ་དམིགས་པ"

RES = "yasmiṃ samaye kāmāvacarassa kusalassa kammassa katattā upacitattā vipākā "
X[RES + "manodhātu uppannā hoti"] = OPEN + "ཡིད་ཀྱི་ཁམས་" + BORN
X[RES + "manoviññāṇadhātu uppannā hoti"] = OPEN + "ཡིད་ཀྱི་རྣམ་པར་ཤེས་པའི་ཁམས་" + BORN
X["yasmiṃ samaye kāmāvacarassa kusalassa kammassa katattā upacitattā vipākā manoviññāṇadhātu"] = (
    OPEN + "ཡིད་ཀྱི་རྣམ་པར་ཤེས་པའི་ཁམས")

for pali, bo in OBJECT.items():
    X[pali + "ṃ"] = bo + "་ལ་དམིགས་པ"
X["upekkhāsahagatā rūpārammaṇā vā"] = EVEN + "། གཟུགས་ལ་དམིགས་པའམ"
X["somanassasahagatā rūpārammaṇā vā"] = JOY + "། གཟུགས་ལ་དམིགས་པའམ"
X["phoṭṭhabbārammaṇā vā yaṃ yaṃ vā panārabbha"] = "རེག་བྱ་ལ་དམིགས་པའམ། ཡང་ན་གང་དང་གང་ལ་བརྟེན་ཏེ་སྐྱེས་པ"
X["dhammārammaṇā vā yaṃ yaṃ vā panārabbha"] = "ཆོས་ལ་དམིགས་པའམ། ཡང་ན་གང་དང་གང་ལ་བརྟེན་ཏེ་སྐྱེས་པ"
KNOW, NOKNOW = "ཡེ་ཤེས་དང་ལྡན་པ", "ཡེ་ཤེས་དང་མི་ལྡན་པ"
PROMPT = "འདུ་བྱེད་དང་བཅས་པ"
X["uppannā hoti somanassasahagatā ñāṇasampayuttā"] = f"{BORN}། {JOY}། {KNOW}"
for feel_pali, feel in [("somanassasahagatā", JOY), ("upekkhāsahagatā", EVEN)]:
    for know_pali, know in [("ñāṇasampayuttā", KNOW), ("ñāṇavippayuttā", NOKNOW)]:
        base = f"{feel_pali} {know_pali}"
        X.setdefault(base, f"{feel}། {know}")
        X[base + " sasaṅkhārena"] = f"{feel}། {know}། {PROMPT}"
        X[base + " sasaṅkhārena rūpārammaṇā vā"] = f"{feel}། {know}། {PROMPT}། གཟུགས་ལ་དམིགས་པའམ"

# fruits: "of that same wholesome ... jhana, because done and developed"
for plane_pali, plane in [("rūpāvacarassa", "གཟུགས་ན་སྤྱོད་པའི"), ("arūpāvacarassa", "གཟུགས་མེད་པ་ན་སྤྱོད་པའི")]:
    X[f"tasseva {plane_pali} kusalassa kammassa katattā upacitattā"] = f"{plane}་དགེ་བའི་ལས་དེ་ཉིད་བྱས་པ་དང་བསགས་པའི་ཕྱིར"
P = {
    "tasseva rūpāvacarassa kusalassa kammassa katattā upacitattā": "གཟུགས་ན་སྤྱོད་པའི་དགེ་བའི་ལས་དེ་ཉིད་བྱས་པ་དང་བསགས་པའི་ཕྱིར",
    "tasseva arūpāvacarassa kusalassa kammassa katattā upacitattā": "གཟུགས་མེད་པ་ན་སྤྱོད་པའི་དགེ་བའི་ལས་དེ་ཉིད་བྱས་པ་དང་བསགས་པའི་ཕྱིར",
    "tasseva lokuttarassa kusalassa jhānassa katattā bhāvitattā": "འཇིག་རྟེན་ལས་འདས་པའི་དགེ་བའི་བསམ་གཏན་དེ་ཉིད་བྱས་པ་དང་བསྒོམས་པའི་ཕྱིར",
    "vipākaṃ": "རྣམ་པར་སྨིན་པ",
    "animittaṃ": "མཚན་མ་མེད་པ",
    "jhānaṃ": "བསམ་གཏན",
    "paṭhamaṃ": "དང་པོ",
    "ime dhammā kusalā": "ཆོས་འདི་དག་ནི་དགེ་བའོ",
}

# "...-nti kusalaṃ / vipāko": naming which is the wholesome and which the result
QUOTED = {
    "dandhābhiññanti": "མངོན་པར་ཤེས་པ་འགོར་བ", "khippābhiññanti": "མངོན་པར་ཤེས་པ་མྱུར་བ",
    "suññatanti": "སྟོང་པ་ཉིད", "animittanti": "མཚན་མ་མེད་པ", "appaṇihitanti": "སྨོན་པ་མེད་པ",
    "chandādhipateyyanti": "འདུན་པའི་བདག་པོ་ཅན",
}
for pali, bo in QUOTED.items():
    P[f"{pali} kusalaṃ"] = bo + "་ཞེས་པ་ནི་དགེ་བའོ"
    P[f"{pali} vipāko"] = bo + "་ཞེས་པ་ནི་རྣམ་པར་སྨིན་པའོ"
    P[pali] = bo + "་ཞེས་པ"
P["vipāko"] = "རྣམ་པར་སྨིན་པའོ"
P.update(table("""
suddhikasuññataṃ|སྟོང་པ་ཉིད་འབའ་ཞིག་པའོ
suññatapaṭipadā|སྟོང་པ་ཉིད་ཀྱི་ལམ་མོ
suddhikaappaṇihitaṃ|སྨོན་པ་མེད་པ་འབའ་ཞིག་པའོ
appaṇihitapaṭipadā|སྨོན་པ་མེད་པའི་ལམ་མོ
chandādhipateyyasuddhikapaṭipadā|འདུན་པའི་བདག་པོ་ཅན་གྱི་ལམ་འབའ་ཞིག་པའོ
chandādhipateyyasuddhikasuññatā|འདུན་པའི་བདག་པོ་ཅན་གྱི་སྟོང་པ་ཉིད་འབའ་ཞིག་པའོ
"""))

HEADS = {
    "1-1-7-0": "ལུང་དུ་མ་བསྟན་པའི་རྣམ་པར་སྨིན་པ།",
    "1-1-7-1-0": "དགེ་བའི་རྣམ་པར་སྨིན་པའི་རྣམ་པར་ཤེས་པ་ལྔ།",
    "1-1-7-2-0": "དགེ་བའི་རྣམ་པར་སྨིན་པའི་ཡིད་ཀྱི་ཁམས།",
    "1-1-7-3-0": "དགེ་བའི་རྣམ་པར་སྨིན་པའི་ཡིད་བདེ་བ་དང་ལྷན་ཅིག་པའི་ཡིད་ཀྱི་རྣམ་པར་ཤེས་པའི་ཁམས།",
    "1-1-7-4-0": "དགེ་བའི་རྣམ་པར་སྨིན་པའི་བཏང་སྙོམས་དང་ལྷན་ཅིག་པའི་ཡིད་ཀྱི་རྣམ་པར་ཤེས་པའི་ཁམས།",
    "1-1-7-5-0": "རྣམ་པར་སྨིན་པ་ཆེན་པོ་བརྒྱད།",
    "1-1-7-6-0": "གཟུགས་ན་སྤྱོད་པའི་རྣམ་པར་སྨིན་པ།",
    "1-1-7-7-0": "གཟུགས་མེད་པ་ན་སྤྱོད་པའི་རྣམ་པར་སྨིན་པ།",
    "1-1-8-0": "འཇིག་རྟེན་ལས་འདས་པའི་རྣམ་པར་སྨིན་པ། ལམ་དང་པོའི་རྣམ་པར་སྨིན་པ།",
    "1-1-8-2-0": "སྟོང་པ་ཉིད་འབའ་ཞིག་པ།",
    "1-1-8-3-0": "སྟོང་པ་ཉིད་ཀྱི་ལམ།",
    "1-1-8-4-0": "སྨོན་པ་མེད་པ་འབའ་ཞིག་པ།",
    "1-1-8-5-0": "སྨོན་པ་མེད་པའི་ལམ།",
    "1-1-8-7-0": "འདུན་པའི་བདག་པོ་ཅན་གྱི་ལམ་འབའ་ཞིག་པ།",
    "1-1-8-8-0": "འདུན་པའི་བདག་པོ་ཅན་གྱི་སྟོང་པ་ཉིད་འབའ་ཞིག་པ།",
    "1-1-8-9-0": "ལམ་གཉིས་པ་སོགས་ཀྱི་རྣམ་པར་སྨིན་པ།",
}

# ---- unwholesome results and merely functional states
W["dukkhindriyaṃ"] = "སྡུག་བསྔལ་གྱི་དབང་པོ"
PAINBODY = "ལུས་ཀྱི་མི་སིམ་པ། ལུས་ཀྱི་སྡུག་བསྔལ"
UNPAIN = "མི་སིམ་པ་སྡུག་བསྔལ"
BAD = "དུས་གང་གི་ཚེ་མི་དགེ་བའི་ལས་བྱས་པ་དང་བསགས་པའི་ཕྱིར་རྣམ་པར་སྨིན་པའི་"
FUNC = "དགེ་བ་ཡང་མ་ཡིན་མི་དགེ་བ་ཡང་མ་ཡིན་ལས་ཀྱི་རྣམ་པར་སྨིན་པ་ཡང་མ་ཡིན་པའི་བྱ་བ"
NOTYET = "དགེ་བ་ཡང་མ་ཡིན་མི་དགེ་བ་ཡང་མ་ཡིན་ལ"
FIRSTVAI = "བཏང་སྙོམས་དང་ལྷན་ཅིག་པ"

X.update({
    "yaṃ tasmiṃ samaye tajjāmanoviññāṇadhātusamphassajaṃ cetasikaṃ neva sātaṃ nāsātaṃ": WHICH + MANO + NEITHER,
    "yasmiṃ samaye akusalassa kammassa katattā upacitattā vipākaṃ cakkhuviññāṇaṃ uppannaṃ":
        BAD + "མིག་གི་རྣམ་པར་ཤེས་པ་" + BORN,
    "hoti upekkhāsahagataṃ rūpārammaṇaṃ": f"གྱུར་པ། {EVEN}། གཟུགས་ལ་དམིགས་པ",
    "sotaviññāṇaṃ uppannaṃ hoti upekkhāsahagataṃ saddārammaṇaṃ": f"རྣ་བའི་རྣམ་པར་ཤེས་པ་{BORN}། {EVEN}། སྒྲ་ལ་དམིགས་པ",
    "kāyaviññāṇaṃ uppannaṃ hoti dukkhasahagataṃ phoṭṭhabbārammaṇaṃ":
        f"ལུས་ཀྱི་རྣམ་པར་ཤེས་པ་{BORN}། སྡུག་བསྔལ་དང་ལྷན་ཅིག་པ། རེག་བྱ་ལ་དམིགས་པ",
    "yaṃ tasmiṃ samaye tajjākāyaviññāṇadhātusamphassajaṃ kāyikaṃ asātaṃ kāyikaṃ dukkhaṃ":
        WHICH + born_of("kāya") + PAINBODY,
    "kāyasamphassajaṃ asātaṃ dukkhaṃ vedayitaṃ kāyasamphassajā asātā dukkhā vedanā":
        f"{BODY}{UNPAIN}་བར་མྱོང་བ། {BODY}{UNPAIN}་བའི་ཚོར་བ",
    "yaṃ tasmiṃ samaye kāyikaṃ asātaṃ kāyikaṃ dukkhaṃ kāyasamphassajaṃ": f"{WHICH}{PAINBODY}། {BODY.rstrip('་')}",
    "asātaṃ dukkhaṃ vedayitaṃ kāyasamphassajā asātā dukkhā vedanā": f"{UNPAIN}་བར་མྱོང་བ། {BODY}{UNPAIN}་བའི་ཚོར་བ",
    "akusalavipākapañcaviññāṇāni": "མི་དགེ་བའི་རྣམ་པར་སྨིན་པའི་རྣམ་པར་ཤེས་པ་ལྔའོ",
    "yasmiṃ samaye akusalassa kammassa katattā upacitattā vipākā manodhātu uppannā hoti upekkhāsahagatā rūpārammaṇā":
        f"{BAD}ཡིད་ཀྱི་ཁམས་{BORN}། {EVEN}། གཟུགས་ལ་དམིགས་པ",
    "akusalavipākā manodhātu": "མི་དགེ་བའི་རྣམ་པར་སྨིན་པའི་ཡིད་ཀྱི་ཁམས་སོ",
    "yasmiṃ samaye akusalassa kammassa katattā upacitattā vipākā manoviññāṇadhātu uppannā hoti upekkhāsahagatā":
        f"{BAD}ཡིད་ཀྱི་རྣམ་པར་ཤེས་པའི་ཁམས་{BORN}། {EVEN}",
    "rūpārammaṇā vā": "གཟུགས་ལ་དམིགས་པའམ",
    "akusalavipākā manoviññāṇadhātu": "མི་དགེ་བའི་རྣམ་པར་སྨིན་པའི་ཡིད་ཀྱི་རྣམ་པར་ཤེས་པའི་ཁམས་སོ",
    "vipākā abyākatā": "རྣམ་པར་སྨིན་པའི་ལུང་དུ་མ་བསྟན་པའོ",
    "yasmiṃ samaye manodhātu uppannā hoti kiriyā neva kusalā nākusalā na ca":
        f"དུས་གང་གི་ཚེ་ཡིད་ཀྱི་ཁམས་{BORN}། བྱ་བ། {NOTYET}",
    "yasmiṃ samaye manoviññāṇadhātu uppannā hoti kiriyā neva kusalā nākusalā na ca":
        f"དུས་གང་གི་ཚེ་ཡིད་ཀྱི་རྣམ་པར་ཤེས་པའི་ཁམས་{BORN}། བྱ་བ། {NOTYET}",
    "kammavipākā upekkhāsahagatā rūpārammaṇā vā": f"ལས་ཀྱི་རྣམ་པར་སྨིན་པ་མ་ཡིན་པ། {EVEN}། གཟུགས་ལ་དམིགས་པའམ",
    "kammavipākā somanassasahagatā rūpārammaṇā vā": f"ལས་ཀྱི་རྣམ་པར་སྨིན་པ་མ་ཡིན་པ། {JOY}། གཟུགས་ལ་དམིགས་པའམ",
    "kammavipākā somanassasahagatā ñāṇasampayuttā": f"ལས་ཀྱི་རྣམ་པར་སྨིན་པ་མ་ཡིན་པ། {JOY}། {KNOW}",
    "kiriyā manodhātu": "བྱ་བའི་ཡིད་ཀྱི་ཁམས་སོ",
    "yā tasmiṃ samaye cittassa ṭhiti saṇṭhiti avaṭṭhiti avisāhāro":
        WHICH + "སེམས་ཀྱི་གནས་པ། ཡང་དག་པར་གནས་པ། བརྟན་པར་གནས་པ། མི་འཕྲོ་བ",
    "ye vā pana tasmiṃ samaye aññepi atthi paṭiccasamuppannā":
        "གཞན་ཡང་དེའི་ཚེ་རྟེན་ཅིང་འབྲེལ་བར་འབྱུང་བ་གང་དག་ཡོད་པ",
    "arūpino dhammā ṭhapetvā vedanākkhandhaṃ ṭhapetvā saññākkhandhaṃ ṭhapetvā viññāṇakkhandhaṃ":
        "གཟུགས་ཅན་མ་ཡིན་པའི་ཆོས། " + ASIDE,
    "kiriyā manoviññāṇadhātu somanassasahagatā": "བྱ་བའི་ཡིད་བདེ་བ་དང་ལྷན་ཅིག་པའི་ཡིད་ཀྱི་རྣམ་པར་ཤེས་པའི་ཁམས་སོ",
    "kiriyā manoviññāṇadhātu upekkhāsahagatā": "བྱ་བའི་བཏང་སྙོམས་དང་ལྷན་ཅིག་པའི་ཡིད་ཀྱི་རྣམ་པར་ཤེས་པའི་ཁམས་སོ",
    "ahetukā kiriyā abyākatā": "རྒྱུ་མེད་པའི་བྱ་བ་ལུང་དུ་མ་བསྟན་པའོ",
    "samādhindriyaṃ hoti manindriyaṃ hoti": "ཏིང་ངེ་འཛིན་གྱི་དབང་པོ་ཡོད། ཡིད་ཀྱི་དབང་པོ་ཡོད",
    "sahetukā kāmāvacarakiriyā": "རྒྱུ་དང་བཅས་པའི་འདོད་པ་ན་སྤྱོད་པའི་བྱ་བའོ",
    "yasmiṃ samaye rūpāvacaraṃ jhānaṃ bhāveti kiriyaṃ neva kusalaṃ nākusalaṃ na ca":
        f"དུས་གང་གི་ཚེ་གཟུགས་ན་སྤྱོད་པའི་བསམ་གཏན་བསྒོམ་པར་བྱེད་དེ། བྱ་བ། {NOTYET}",
    "yasmiṃ samaye arūpāvacaraṃ jhānaṃ bhāveti kiriyaṃ neva kusalaṃ nākusalaṃ na ca":
        f"དུས་གང་གི་ཚེ་གཟུགས་མེད་པ་ན་སྤྱོད་པའི་བསམ་གཏན་བསྒོམ་པར་བྱེད་དེ། བྱ་བ། {NOTYET}",
    "rūpāvacarakiriyā": "གཟུགས་ན་སྤྱོད་པའི་བྱ་བའོ",
    "arūpāvacarakiriyā": "གཟུགས་མེད་པ་ན་སྤྱོད་པའི་བྱ་བའོ",
    "pahānā": "སྤངས་པས",
})

CALM = "ལས་ཀྱི་རྣམ་པར་སྨིན་པ་མ་ཡིན་པ། མཐོང་བའི་ཆོས་ལ་བདེ་བར་གནས་པ"
P["kammavipākaṃ diṭṭhadhammasukhavihāraṃ"] = CALM

HEADS.update({
    "1-1-9-0": "མི་དགེ་བའི་རྣམ་པར་སྨིན་པའི་ལུང་དུ་མ་བསྟན་པ།",
    "1-1-9-1-0": "མི་དགེ་བའི་རྣམ་པར་སྨིན་པའི་རྣམ་པར་ཤེས་པ་ལྔ།",
    "1-1-9-2-0": "མི་དགེ་བའི་རྣམ་པར་སྨིན་པའི་ཡིད་ཀྱི་ཁམས།",
    "1-1-9-3-0": "མི་དགེ་བའི་རྣམ་པར་སྨིན་པའི་ཡིད་ཀྱི་རྣམ་པར་ཤེས་པའི་ཁམས།",
    "1-1-10-0": "རྒྱུ་མེད་པའི་བྱ་བ་ལུང་དུ་མ་བསྟན་པ།",
    "1-1-10-1-0": "བྱ་བའི་ཡིད་ཀྱི་ཁམས།",
    "1-1-10-2-0": "བྱ་བའི་ཡིད་བདེ་བ་དང་ལྷན་ཅིག་པའི་ཡིད་ཀྱི་རྣམ་པར་ཤེས་པའི་ཁམས།",
    "1-1-10-3-0": "བྱ་བའི་བཏང་སྙོམས་དང་ལྷན་ཅིག་པའི་ཡིད་ཀྱི་རྣམ་པར་ཤེས་པའི་ཁམས།",
    "1-1-10-4-0": "རྒྱུ་དང་བཅས་པའི་འདོད་པ་ན་སྤྱོད་པའི་བྱ་བ།",
    "1-1-10-5-0": "གཟུགས་ན་སྤྱོད་པའི་བྱ་བ།",
    "1-1-10-6-0": "གཟུགས་མེད་པ་ན་སྤྱོད་པའི་བྱ་བ།",
})
P["paṭighasaññānaṃ"] = "ཐོགས་པའི་འདུ་ཤེས་རྣམས"
P["sukhassa ca"] = "བདེ་བ་ཡང"
X["kiriyā abyākatā"] = "བྱ་བའི་ལུང་དུ་མ་བསྟན་པའོ"
X["cittuppādakaṇḍaṃ niṭṭhitaṃ"] = "སེམས་སྐྱེ་བའི་ལེའུ་རྫོགས་སོ"
