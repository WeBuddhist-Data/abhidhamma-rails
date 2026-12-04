"""Subjects and forms of the question sections of chapters 4-15."""
import re

from glossary import adj, add
import ch00_panha as p

N = {"dve": "གཉིས", "dvi": "གཉིས", "tīṇi": "གསུམ", "tīṇ": "གསུམ", "tayo": "གསུམ", "tisso": "གསུམ", "cattār": "བཞི", "cattāri": "བཞི",
     "pañc": "ལྔ", "cha": "དྲུག", "satta": "བདུན", "satt": "བདུན", "aṭṭh": "བརྒྱད", "nav": "དགུ", "das": "བཅུ", "ekādas": "བཅུ་གཅིག",
     "dvādas": "བཅུ་གཉིས", "teras": "བཅུ་གསུམ", "cuddas": "བཅུ་བཞི", "pannaras": "བཅོ་ལྔ", "soḷas": "བཅུ་དྲུག",
     "sattaras": "བཅུ་བདུན", "aṭṭhāras": "བཅོ་བརྒྱད", "ekavīsat": "ཉི་ཤུ་རྩ་གཅིག"}
S = p.SUBJ
for k in ["cha", "nav", "tīṇ", "das", "pannaras", "aṭṭh", "cattār", "ekādas", "dvādas", "satt", "cuddas", "dv", "aṭṭhāras",
          "ekavīsat", "soḷas", "teras", "pañc", "sattaras"]:
    bo = N.get(k) or N["dve"]
    S[f"{k}indriyā"] = "དབང་པོ་" + bo
S["cha indriyā"] = "དབང་པོ་དྲུག"
for w, bo in [("dve saccā", "བདེན་པ་གཉིས"), ("tīṇi saccāni", "བདེན་པ་གསུམ"), ("dukkhasaccaṃ", "སྡུག་བསྔལ་གྱི་བདེན་པ"),
              ("samudayasaccaṃ", "ཀུན་འབྱུང་གི་བདེན་པ"), ("nirodhasaccaṃ", "འགོག་པའི་བདེན་པ"), ("maggasaccaṃ", "ལམ་གྱི་བདེན་པ"),
              ("manindriyaṃ", "ཡིད་ཀྱི་དབང་པོ"), ("jīvitindriyaṃ", "སྲོག་གི་དབང་པོ"), ("domanassindriyaṃ", "ཡིད་མི་བདེ་བའི་དབང་པོ"),
              ("somanassindriyaṃ", "ཡིད་བདེ་བའི་དབང་པོ"), ("upekkhindriyaṃ", "བཏང་སྙོམས་ཀྱི་དབང་པོ"),
              ("anaññātaññassāmītindriyaṃ", "མ་ཤེས་པ་ཤེས་པར་བྱའོ་སྙམ་པའི་དབང་པོ"), ("aññindriyaṃ", "ཀུན་ཤེས་པའི་དབང་པོ"),
              ("aññātāvindriyaṃ", "ཀུན་ཤེས་པ་དང་ལྡན་པའི་དབང་པོ"),
              ("tayo iddhipādā", "རྫུ་འཕྲུལ་གྱི་རྐང་པ་གསུམ"), ("cittiddhipādo", "སེམས་ཀྱི་རྫུ་འཕྲུལ་གྱི་རྐང་པ"),
              ("vīmaṃsiddhipādo", "དཔྱོད་པའི་རྫུ་འཕྲུལ་གྱི་རྐང་པ"),
              ("satta maggaṅgā", "ལམ་གྱི་ཡན་ལག་བདུན"), ("sammādiṭṭhi", "ཡང་དག་པའི་ལྟ་བ"), ("sammāsaṅkappo", "ཡང་དག་པའི་རྟོག་པ"),
              ("cha bojjhaṅgā", "བྱང་ཆུབ་ཀྱི་ཡན་ལག་དྲུག"), ("pītisambojjhaṅgo", "དགའ་བ་ཡང་དག་བྱང་ཆུབ་ཀྱི་ཡན་ལག"),
              ("dhammavicayasambojjhaṅgo", "ཆོས་རབ་ཏུ་རྣམ་འབྱེད་ཡང་དག་བྱང་ཆུབ་ཀྱི་ཡན་ལག"),
              ("paṭhamaṃ jhānaṃ", "བསམ་གཏན་དང་པོ"), ("catutthaṃ jhānaṃ", "བསམ་གཏན་བཞི་པ"), ("tīṇi jhānāni", "བསམ་གཏན་གསུམ"),
              ("dve jhānāni", "བསམ་གཏན་གཉིས"),
              ("tisso appamaññāyo", "ཚད་མེད་གསུམ"), ("mettā", "བྱམས་པ"), ("upekkhā", "བཏང་སྙོམས"),
              ("atthapaṭisambhidā", "དོན་སོ་སོ་ཡང་དག་པར་རིག་པ"), ("dhammapaṭisambhidā", "ཆོས་སོ་སོ་ཡང་དག་པར་རིག་པ"),
              ("niruttipaṭisambhidā", "ངེས་པའི་ཚིག་སོ་སོ་ཡང་དག་པར་རིག་པ"), ("paṭibhānapaṭisambhidā", "སྤོབས་པ་སོ་སོ་ཡང་དག་པར་རིག་པ"),
              ("tisso paṭisambhidā", "སོ་སོ་ཡང་དག་པར་རིག་པ་གསུམ"), ("dve paṭisambhidā", "སོ་སོ་ཡང་དག་པར་རིག་པ་གཉིས")]:
    S[w] = bo
p.OF.update({"aṭṭhannaṃ maggaṅgānaṃ": "ལམ་གྱི་ཡན་ལག་བརྒྱད་ལས", "bāvīsatīnaṃ indriyānaṃ": "དབང་པོ་ཉི་ཤུ་རྩ་གཉིས་ལས",
             "catunnaṃ appamaññānaṃ": "ཚད་མེད་བཞི་ལས", "catunnaṃ ariyasaccānaṃ": "འཕགས་པའི་བདེན་པ་བཞི་ལས",
             "catunnaṃ iddhipādānaṃ": "རྫུ་འཕྲུལ་གྱི་རྐང་པ་བཞི་ལས", "catunnaṃ jhānānaṃ": "བསམ་གཏན་བཞི་ལས",
             "catunnaṃ paṭisambhidānaṃ": "སོ་སོ་ཡང་དག་པར་རིག་པ་བཞི་ལས", "catunnaṃ sammappadhānānaṃ": "ཡང་དག་པའི་སྤོང་བ་བཞི་ལས",
             "catunnaṃ satipaṭṭhānānaṃ": "དྲན་པ་ཉེ་བར་གཞག་པ་བཞི་ལས", "pañcannaṃ sikkhāpadānaṃ": "བསླབ་པའི་གཞི་ལྔ་ལས",
             "sattannaṃ bojjhaṅgānaṃ": "བྱང་ཆུབ་ཀྱི་ཡན་ལག་བདུན་ལས"})

add("""
appamāṇārammaṇaṃ|ཚད་མེད་པ་ལ་དམིགས་པ
paccuppannāramaṇaṃ|ད་ལྟར་བྱུང་བ་ལ་དམིགས་པ
maggādhipatī|ལམ་གྱི་བདག་པོ་ཅན
maggādhipatinī|ལམ་གྱི་བདག་པོ་ཅན
apacayagāminī|འགྲིབ་པར་འགྲོ་བ
nevācayagāmināpacayagāminī|འཕེལ་བར་ཡང་མི་འགྲོ་འགྲིབ་པར་ཡང་མི་འགྲོ་བ
sahetūkā|རྒྱུ་དང་བཅས་པ
na bhāvanāyapahātabbā|བསྒོམ་པས་སྤང་བར་མི་བྱ་བ
anidassanaapaṭighā|བསྟན་དུ་མེད་ཅིང་ཐོགས་པ་མེད་པ
nahetūahetukā;na hetu ahetuko;na hetuahetuko|རྒྱུ་མ་ཡིན་ལ་རྒྱུ་མེད་པ
anāsavā āsavavippayuttā;āsavavippayuttā anāsavā|ཟག་པ་དང་མི་ལྡན་ལ་ཟག་པ་མེད་པ
āsavavippayuttā sāsavā|ཟག་པ་དང་མི་ལྡན་ལ་ཟག་པ་དང་བཅས་པ
gantho ceva ganthasampayutta|མདུད་པ་ཡང་ཡིན་ལ་མདུད་པ་དང་མཚུངས་པར་ལྡན་པ་ཡང་ཡིན་པ
acetasiko|སེམས་ལས་བྱུང་བ་མ་ཡིན་པ
arūpāni|གཟུགས་ཅན་མ་ཡིན་པ
appaccayaṃ|རྐྱེན་མེད་པ
asaṅkhataṃ|འདུས་མ་བྱས
""")
add("na hetu ahetuko|རྒྱུ་མ་ཡིན་ལ་རྒྱུ་མེད་པ")

STOP = {"pītiṃ": "དགའ་བ", "sukhaṃ": "བདེ་བ", "upekkhaṃ": "བཏང་སྙོམས", "vitakkaṃ": "རྟོག་པ", "vicāraṃ": "དཔྱོད་པ",
        "sukhaṃ vedanaṃ": "བདེ་བའི་ཚོར་བ", "adukkhamasukhaṃ vedanaṃ": "སྡུག་བསྔལ་ཡང་མིན་བདེ་བ་ཡང་མིན་པའི་ཚོར་བ"}


def quoted(s):
    """'...tipi' / '...ti' written without quotation marks."""
    for end, tail in (("ntipi", "་ཞེས་ཀྱང"), ("tipi", "་ཞེས་ཀྱང"), ("nti", "་ཞེས"), ("ti", "་ཞེས")):
        if s.endswith(end):
            body = s[: -len(end)].strip()
            for cand in (body, re.sub(r"(\S)cā$", r"\1 cā", body)):
                if adj(cand):
                    return adj(cand) + tail
    return None


def translate(s):
    if s.startswith("na vattabb"):
        rest = s.split(" ", 2)[2] if len(s.split()) > 2 else ""
        q = quoted(rest)
        return f"བརྗོད་པར་མི་བྱ་སྟེ། {q}" if q else None
    if s.endswith("yeva") and adj(s[:-4]):
        return adj(s[:-4]) + "་ཁོ་ན"
    m = re.match(r"etthuppann(?:aṃ|e) (.+) ṭhapetvā (.+)$", s)
    if m:
        what = STOP.get(m[1]) or ("རྟོག་པ་དང་དཔྱོད་པ" if m[1] == "vitakkavicāre" else None)
        rest = m[2].split()
        preds = [adj(m[2])] if adj(m[2]) else [adj(x) for x in rest]
        if what and all(preds):
            return f"འདིར་སྐྱེས་པའི་{what}་མ་གཏོགས་པ། " + "། ".join(preds)
        return None
    return quoted(s)
