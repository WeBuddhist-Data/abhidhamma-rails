"""Chapter 16 remainder: table k16.txt plus generators."""
import pathlib
import re

T = {}
for row in (pathlib.Path(__file__).resolve().parent / "k16.txt").read_text(encoding="utf-8-sig").splitlines():
    if row.strip():
        p, b = row.split("|", 1)
        T[p.strip().lower()] = b.strip()
DIGITS = str.maketrans("0123456789", "༠༡༢༣༤༥༦༧༨༩")
LINK = dict(zip(
    "avijj saṅkhār viññāṇ nāmarūp saḷāyatan phass vedan taṇh upādān bhav jāt jarāmaraṇ".split(),
    "མ་རིག་པ འདུ་བྱེད རྣམ་པར་ཤེས་པ མིང་གཟུགས སྐྱེ་མཆེད་དྲུག རེག་པ ཚོར་བ སྲེད་པ ལེན་པ སྲིད་པ སྐྱེ་བ རྒ་ཤི".split()))
LEVEL = {"kāma": "འདོད་པ", "vitakka": "རྟོག་པ", "avitakka": "རྟོག་མེད", "nibbidā": "སྐྱོ་བ", "pītisukha": "དགའ་བདེ",
         "upekkhā": "བཏང་སྙོམས", "adukkhamasukha": "སྡུག་མིན་བདེ་མིན", "rūpa": "གཟུགས",
         "ākāsānañcāyatana": "ནམ་མཁའ་མཐའ་ཡས་སྐྱེ་མཆེད", "viññāṇañcāyatana": "རྣམ་ཤེས་མཐའ་ཡས་སྐྱེ་མཆེད",
         "ākiñcaññāyatana": "ཅི་ཡང་མེད་པའི་སྐྱེ་མཆེད", "nevasaññānāsaññāyatana": "འདུ་ཤེས་མེད་འདུ་ཤེས་མེད་མིན་སྐྱེ་མཆེད"}
JHANA = {"paṭhamassa jhānassa": "བསམ་གཏན་དང་པོ", "dutiyassa jhānassa": "བསམ་གཏན་གཉིས་པ",
         "tatiyassa jhānassa": "བསམ་གཏན་གསུམ་པ", "catutthassa jhānassa": "བསམ་གཏན་བཞི་པ",
         "ākāsānañcāyatanassa": "ནམ་མཁའ་མཐའ་ཡས་སྐྱེ་མཆེད", "viññāṇañcāyatanassa": "རྣམ་ཤེས་མཐའ་ཡས་སྐྱེ་མཆེད",
         "ākiñcaññāyatanassa": "ཅི་ཡང་མེད་པའི་སྐྱེ་མཆེད"}
PART = {"hānabhāginī": "ཉམས་པ", "ṭhitibhāginī": "གནས་པ", "visesabhāginī": "ཁྱད་པར", "nibbedhabhāginī": "ངེས་འབྱེད"}
ACT = {"mātaraṃ jīvitā voropeyya": "མ་སྲོག་དང་འབྲལ་བ", "pitaraṃ jīvitā voropeyya": "ཕ་སྲོག་དང་འབྲལ་བ",
       "arahantaṃ jīvitā voropeyya": "དགྲ་བཅོམ་པ་སྲོག་དང་འབྲལ་བ",
       "paduṭṭhena cittena tathāgatassa lohitaṃ uppādeyya": "སྡང་སེམས་ཀྱིས་དེ་བཞིན་གཤེགས་པའི་སྐུ་ལས་ཁྲག་འབྱིན་པ",
       "saṅghaṃ bhindeyya": "དགེ་འདུན་དབྱེན་བྱེད་པ", "aññaṃ satthāraṃ uddiseyya": "སྟོན་པ་གཞན་འཛིན་པ",
       "aṭṭhamaṃ bhavaṃ nibbatteyya": "སྲིད་པ་བརྒྱད་པ་འགྲུབ་པ",
       "kañci saṅkhāraṃ niccato upagaccheyya": "འདུ་བྱེད་འགའ་ཞིག་རྟག་པར་འཛིན་པ",
       "kañci saṅkhāraṃ sukhato upagaccheyya": "འདུ་བྱེད་འགའ་ཞིག་བདེ་བར་འཛིན་པ",
       "kañci dhammaṃ atthato upagaccheyya": "ཆོས་འགའ་ཞིག་བདག་ཏུ་འཛིན་པ",
       "sakkattaṃ kareyya": "བརྒྱ་བྱིན་ཉིད་བྱེད་པ", "mārattaṃ kareyya": "བདུད་ཉིད་བྱེད་པ",
       "brahmattaṃ kareyya": "ཚངས་པ་ཉིད་བྱེད་པ"}
ONLY = {"ekissā lokadhātuyā dve arahanto sammāsambuddhā apubbaṃ acarimaṃ uppajjeyyuṃ": "འཇིག་རྟེན་གྱི་ཁམས་གཅིག་ཏུ་རྫོགས་པའི་སངས་རྒྱས་གཉིས་སྔ་ཕྱི་མེད་པར་འབྱུང་བ",
        "ekissā lokadhātuyā eko arahaṃ sammāsambuddho uppajjeyya": "འཇིག་རྟེན་གྱི་ཁམས་གཅིག་ཏུ་རྫོགས་པའི་སངས་རྒྱས་གཅིག་འབྱུང་བ",
        "ekissā lokadhātuyā dve rājāno cakkavattī apubbaṃ acarimaṃ uppajjeyyuṃ": "འཇིག་རྟེན་གྱི་ཁམས་གཅིག་ཏུ་འཁོར་ལོས་སྒྱུར་བའི་རྒྱལ་པོ་གཉིས་སྔ་ཕྱི་མེད་པར་འབྱུང་བ",
        "ekissā lokadhātuyā eko rājā cakkavattī uppajjeyya": "འཇིག་རྟེན་གྱི་ཁམས་གཅིག་ཏུ་འཁོར་ལོས་སྒྱུར་བའི་རྒྱལ་པོ་གཅིག་འབྱུང་བ",
        "itthī arahaṃ assa sammāsambuddho": "བུད་མེད་རྫོགས་པའི་སངས་རྒྱས་སུ་འགྱུར་བ",
        "puriso arahaṃ assa sammāsambuddho": "སྐྱེས་པ་རྫོགས་པའི་སངས་རྒྱས་སུ་འགྱུར་བ",
        "itthī rājā assa cakkavattī": "བུད་མེད་འཁོར་ལོས་སྒྱུར་བའི་རྒྱལ་པོར་འགྱུར་བ",
        "puriso rājā assa cakkavattī": "སྐྱེས་པ་འཁོར་ལོས་སྒྱུར་བའི་རྒྱལ་པོར་འགྱུར་བ"}
DOOR = {"kāya": "ལུས", "vacī": "ངག", "mano": "ཡིད"}
COND = {"gati": "འགྲོ་བ", "upadhi": "རྟེན", "kāla": "དུས", "payoga": "སྦྱོར་བ"}


def link(x):
    for k, v in LINK.items():
        if x.startswith(k):
            return v
    return None


def possible(s):
    can = "ṭhānañca kho etaṃ vijjati "
    cannot = re.match(r"aṭṭhānametaṃ anavakāso ", s)
    if s.startswith(can):
        body, end = s[len(can):], "་ནི་གནས་ཡོད་དོ"
    elif cannot:
        body, end = s[cannot.end():], "་ནི་གནས་མ་ཡིན་སྐབས་མེད་དོ"
    else:
        body, end = s, ""
    who = ""
    if body.startswith("yaṃ "):
        body = body[4:]
    for k, v in (("diṭṭhisampanno puggalo ", "ལྟ་བ་ཕུན་སུམ་ཚོགས་པའི་གང་ཟག་གིས་"), ("puthujjano ", "སོ་སོའི་སྐྱེ་བོས་"),
                 ("puriso sakkattaṃ", "སྐྱེས་པས་"), ("itthī sakkattaṃ", "བུད་མེད་ཀྱིས་")):
        if body.startswith(k):
            who = v
            body = body[len(k):] if not k.endswith("sakkattaṃ") else body.split(" ", 1)[1]
            break
    if body in ACT:
        return who + ACT[body] + end
    if body in ONLY:
        return ONLY[body] + end
    m = re.fullmatch(r"(kāya|vacī|mano)(duc|su)caritassa(?: (iṭṭho|aniṭṭho) .*vipāko nibbatteyya)?", body)
    if m:
        act = f"{DOOR[m[1]]}་ཀྱི་" + ("ཉེས་སྤྱོད" if m[2] == "duc" else "ལེགས་སྤྱད")
        act = act.replace("་ཀྱི་", "་ཀྱི་" if m[1] == "kāya" else "་གི་")
        if not m[3]:
            return act + "་ལས"
        fruit = "སྡུག་པ། དགའ་བ། ཡིད་དུ་འོང་བའི་རྣམ་སྨིན" if m[3] == "iṭṭho" else "མི་སྡུག་པ། མི་དགའ་བ། ཡིད་དུ་མི་འོང་བའི་རྣམ་སྨིན"
        return f"{act}་ལས་{fruit}་འབྱུང་བ{end}"
    m = re.fullmatch(r"(?:yaṃ )?(kāya|vacī|mano)(duc|su)caritasamaṅgī(?: tannidānaṃ tappaccayā(?: (.+))?)?", body) or \
        re.fullmatch(r"()()(kāyassa bhedā .+)", body)
    if m:
        out = ""
        if m[1]:
            gen = "ཀྱི" if m[1] == "kāya" else "གི"
            out = f"{DOOR[m[1]]}་{gen}་" + ("ཉེས་སྤྱོད" if m[2] == "duc" else "ལེགས་སྤྱད") + "་དང་ལྡན་པ"
            if "tannidānaṃ" in body:
                out += "་དེའི་གཞི་དང་རྐྱེན་གྱིས"
        if m[3]:
            if "sugatiṃ" in m[3]:
                dest = "བདེ་འགྲོ་མཐོ་རིས་ཀྱི་འཇིག་རྟེན་དུ"
            elif "apāyaṃ" in m[3]:
                dest = "ངན་སོང་ངན་འགྲོ་ལོག་པར་ལྟུང་བ་དམྱལ་བར"
            else:
                return None
            if m[3].startswith("kāyassa"):
                out += "་ལུས་ཞིག་ནས་ཤི་བའི་འོག་ཏུ་"
            out += dest + "་སྐྱེ་བ" + end
        return out.lstrip("་")
    return None


def kamma(s):
    m = re.fullmatch(r"(atthekaccāni (pāpakāni|kalyāṇāni) kammasamādānāni)?\s*(?:(gati|upadhi|kāla|payoga)(sampatti|vipatti)"
                     r"(paṭibāḷhāni na vipaccanti|ṃ āgamma vipaccanti|ṃ āgamma vipaccantī))?", s)
    if not m or not s:
        return None
    out = ""
    if m[1]:
        out = ("སྡིག་པ" if m[2] == "pāpakāni" else "དགེ་བ") + "འི་ལས་ཡང་དག་པར་བླངས་པ་ཁ་ཅིག"
    if m[3]:
        c = COND[m[3]] + ("་ཕུན་སུམ་ཚོགས་པ" if m[4] == "sampatti" else "་རྒུད་པ")
        out += ("་ནི་" if out else "") + (f"{c}ས་བཀག་པས་རྣམ་པར་མི་སྨིན" if m[5].startswith("paṭi") else f"{c}་ལ་བརྟེན་ནས་རྣམ་པར་སྨིན")
    return out


def translate(s):
    if s in T:
        return T[s]
    m = re.fullmatch(r"(paṭhamassa jhānassa|dutiyassa jhānassa|tatiyassa jhānassa|catutthassa jhānassa|\S+yatanassa) lābhiṃ (.+)", s)
    if m and m[1] in JHANA:
        rest = translate(m[2])
        return f"{JHANA[m[1]]}་ཐོབ་པ་ལ་{rest}" if rest else None
    m = re.fullmatch(r"(\S+?)(?:sahagatā|sahagatā) saññāmanasikārā samudācaranti(?: virāgūpasañhitā)?(?: (\S+) paññā)?", s)
    if m and m[1] in LEVEL and (not m[2] or m[2] in PART):
        out = f"{LEVEL[m[1]]}་དང་ལྷན་ཅིག་པའི་འདུ་ཤེས་དང་ཡིད་ལ་བྱེད་པ་རྣམས་ཀུན་ཏུ་སྤྱོད་པ་"
        if "virāgū" in s:
            out += "འདོད་ཆགས་དང་བྲལ་བ་དང་ལྡན་པ་"
        return out + (f"ནི་{PART[m[2]]}་འི་ཆ་དང་མཐུན་པའི་ཤེས་རབ་བོ".replace("་འི", "འི") if m[2] else "ཡིན་ནོ")
    m = re.fullmatch(r"(\S+?)paccayā (\S+?)(?:oti|īti|āti|āti|iti|nti|ti) ñāṇaṃ", s.replace("’", ""))
    if m and link(m[1]) and link(m[2]):
        return f"{link(m[1])}འི་རྐྱེན་གྱིས་{link(m[2])}འོ་ཞེས་ཤེས་པ".replace("པའི་རྐྱེན", "པའི་རྐྱེན")
    m = re.fullmatch(r"(?:(atītampi|anāgatampi) addhānaṃ )(.+)", s)
    if m and translate(m[2]):
        when = "འདས་པའི" if m[1] == "atītampi" else "མ་འོངས་པའི"
        return f"{when}་དུས་སུའང་{translate(m[2])}"
    m = re.fullmatch(r"asati (\S+?)(?:yā|āya) natthi (\S+?)(?:nti|āti|ti) ñāṇaṃ", s)
    if m and link(m[1]) and link(m[2]):
        return f"{link(m[1])}་མེད་ན་{link(m[2])}་མེད་དོ་ཞེས་ཤེས་པ"
    m = re.fullmatch(r"(\S+?)(samudayepetaṃ|nirodhepetaṃ|nirodhagāminiyā paṭipadāyapetaṃ|yapetaṃ|epetaṃ|esupetaṃ|yāpetaṃ) ñāṇaṃ", s)
    if m and link(m[1]):
        mid = {"samudayepetaṃ": "འི་ཀུན་འབྱུང", "nirodhepetaṃ": "འི་འགོག་པ",
               "nirodhagāminiyā paṭipadāyapetaṃ": "་འགོག་པར་འགྲོ་བའི་ལམ"}.get(m[2], "")
        return f"{link(m[1])}{mid}་ལའང་ཤེས་པ"
    if s.startswith("anavakāso "):
        return possible("aṭṭhānametaṃ " + s)
    m = re.fullmatch(r"yaṃ (kāya|vacī|mano)(duc|su)caritassa", s)
    if m:
        return possible(s[4:])
    m = re.fullmatch(r"yaṃ (kāya|vacī|mano)(duc|su)caritassa (iṭṭho|aniṭṭho) .+", s)
    if m:
        return possible(s[4:])
    return kamma(s) or possible(s)
