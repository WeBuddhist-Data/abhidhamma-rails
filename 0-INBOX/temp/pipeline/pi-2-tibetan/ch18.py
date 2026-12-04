"""Chapter 18: the heart of the teaching (dhammahadaya)."""
import re

from glossary import adj, stem
from lex import SYN, reader

HEADS = {"2-18-1-0": "ཐམས་ཅད་བསྡུས་པའི་སྐབས།", "2-18-2-0": "སྐྱེས་པ་དང་མ་སྐྱེས་པའི་སྐབས།", "2-18-3-0": "གཏོགས་པ་དང་མ་གཏོགས་པའི་སྐབས།",
         "2-18-4-0": "ཆོས་བསྟན་པའི་སྐབས།", "2-18-5-0": "ས་བར་བསྟན་པའི་སྐབས།", "2-18-6-0": "སྐྱེད་པའི་ལས་དང་ཚེའི་ཚད་ཀྱི་སྐབས།",
         "2-18-6-1-0": "སྐྱེད་པའི་ལས།", "2-18-6-2-0": "ཚེའི་ཚད།", "2-18-7-0": "མངོན་པར་ཤེས་པར་བྱ་བ་ལ་སོགས་པའི་སྐབས།",
         "2-18-8-0": "དམིགས་པ་དང་བཅས་པ་དང་མེད་པའི་སྐབས།", "2-18-9-0": "མཐོང་ཐོས་ལ་སོགས་པ་བསྟན་པའི་སྐབས།",
         "2-18-10-0": "གསུམ་ཚན་ལ་སོགས་པ་བསྟན་པའི་སྐབས།", "2-18-10-1-0": "དགེ་བའི་གསུམ་ཚན།", "2-18-10-2-0": "ཚོར་བའི་གསུམ་ཚན།",
         "2-18-10-3-0": "རྣམ་སྨིན་གྱི་གསུམ་ཚན།", "2-18-10-4-0": "ཟིན་པའི་གསུམ་ཚན།", "2-18-10-5-0": "རྟོག་པའི་གསུམ་ཚན།",
         "2-18-10-6-0": "(༡) གཟུགས་ཀྱི་གཉིས་ཚན།", "2-18-10-7-0": "(༢) འཇིག་རྟེན་པའི་གཉིས་ཚན།"}
for base in ("2-18-2-", "2-18-3-", "2-18-4-"):
    HEADS[base + "1-0"], HEADS[base + "2-0"] = "འདོད་པའི་ཁམས།", "གཟུགས་ཀྱི་ཁམས།"
HEADS["2-18-2-3-0"] = HEADS["2-18-3-3-0"] = HEADS["2-18-4-4-0"] = "གཟུགས་མེད་པའི་ཁམས།"
HEADS["2-18-2-4-0"] = "མ་གཏོགས་པ།"
HEADS["2-18-3-4-0"] = "གཏོགས་པ་དང་མ་གཏོགས་པ།"
HEADS["2-18-4-3-0"] = "འདུ་ཤེས་མེད་པའི་སེམས་ཅན།"

LOC = {"kāmadhātuyā": ("འདོད་པའི་ཁམས་ཀྱི་", "འདོད་པའི་ཁམས་ལ་"), "rūpadhātuyā": ("གཟུགས་ཀྱི་ཁམས་ཀྱི་", "གཟུགས་ཀྱི་ཁམས་ལ་"),
       "arūpadhātuyā": ("གཟུགས་མེད་པའི་ཁམས་ཀྱི་", "གཟུགས་མེད་པའི་ཁམས་ལ་"), "apariyāpanne": ("མ་གཏོགས་པའི་", "མ་གཏོགས་པ་ལ་"),
       "asaññasattānaṃ devānaṃ upapattikkhaṇe": ("འདུ་ཤེས་མེད་པའི་ལྷ་རྣམས་སྐྱེས་པའི་སྐད་ཅིག་གི་", "འདུ་ཤེས་མེད་པའི་ལྷ་རྣམས་སྐྱེས་པའི་སྐད་ཅིག་ལ་")}
NUM = {"eko": "གཅིག", "ekā": "གཅིག", "ekaṃ": "གཅིག", "dve": "གཉིས", "tayo": "གསུམ", "tīṇi": "གསུམ", "tisso": "གསུམ", "cattāro": "བཞི", "cattāri": "བཞི",
       "catasso": "བཞི", "pañca": "ལྔ", "cha": "དྲུག", "satta": "བདུན", "aṭṭha": "བརྒྱད", "nava": "དགུ", "dasa": "བཅུ", "ekādasa": "བཅུ་གཅིག",
       "dvādasa": "བཅུ་གཉིས", "cuddasa": "བཅུ་བཞི", "soḷasa": "བཅུ་དྲུག", "sattarasa": "བཅུ་བདུན", "aṭṭhārasa": "བཅོ་བརྒྱད", "bāvīsati": "ཉི་ཤུ་རྩ་གཉིས",
       "tī": "གསུམ", "ti": "གསུམ", "nav": "དགུ", "das": "བཅུ", "ekādas": "བཅུ་གཅིག", "dvādas": "བཅུ་གཉིས", "cuddas": "བཅུ་བཞི"}
GRP = {"khandh": "ཕུང་པོ", "āyatan": "སྐྱེ་མཆེད", "dhātu": "ཁམས", "dhātuy": "ཁམས", "sacc": "བདེན་པ", "indriy": "དབང་པོ", "het": "རྒྱུ", "āhār": "ཟས",
       "phass": "རེག་པ", "vedan": "ཚོར་བ", "saññ": "འདུ་ཤེས", "cetan": "སེམས་པ", "citt": "སེམས"}
FUSED = {"pañcakkhandhā": ("khandh", "ལྔ"), "dvādasāyatanāni": ("āyatan", "བཅུ་གཉིས"), "bāvīsatindriyāni": ("indriy", "ཉི་ཤུ་རྩ་གཉིས"),
         "cuddasindriyāni": ("indriy", "བཅུ་བཞི"), "ekādasindriyāni": ("indriy", "བཅུ་གཅིག"), "dvādasindriyāni": ("indriy", "བཅུ་གཉིས"),
         "dasindriyā": ("indriy", "བཅུ"), "tīṇindriyā": ("indriy", "གསུམ"), "navindriyā": ("indriy", "དགུ"), "dasāyatanā": ("āyatan", "བཅུ")}


def group_of(w):
    for g in sorted(GRP, key=len, reverse=True):
        if w.startswith(g) and len(w) - len(g) <= 5:
            return g
    return None


def np(words):
    """'cattāro khandhā' -> (ཕུང་པོ, བཞི); fused compounds too."""
    if len(words) == 1 and words[0] in FUSED:
        g, n = FUSED[words[0]]
        return GRP[g], n
    if len(words) == 2 and words[1] in ("hetū", "akusalahetū", "kusalahetū") and words[0] in NUM:
        pre = {"hetū": "རྒྱུ", "akusalahetū": "མི་དགེ་བའི་རྒྱུ", "kusalahetū": "དགེ་བའི་རྒྱུ"}[words[1]]
        return pre, NUM[words[0]]
    if len(words) == 2 and words[0] in NUM:
        g = group_of(words[1])
        if g:
            return GRP[g], NUM[words[0]]
    return None


ITEMS = dict(SYN)
ITEMS.update({"lobho akusalahetu": "འདོད་ཆགས་མི་དགེ་བའི་རྒྱུ", "doso akusalahetu": "ཞེ་སྡང་མི་དགེ་བའི་རྒྱུ", "moho akusalahetu": "གཏི་མུག་མི་དགེ་བའི་རྒྱུ",
              "kabaḷīkārāhāro": "ཁམ་གྱི་ཟས", "kabaḷīkāro āhāro": "ཁམ་གྱི་ཟས", "cakkhusamphasso": "མིག་གི་འདུས་ཏེ་རེག་པ", "sotasamphasso": "རྣ་བའི་འདུས་ཏེ་རེག་པ",
              "ghānasamphasso": "སྣའི་འདུས་ཏེ་རེག་པ", "jivhāsamphasso": "ལྕེའི་འདུས་ཏེ་རེག་པ", "kāyasamphasso": "ལུས་ཀྱི་འདུས་ཏེ་རེག་པ",
              "manodhātusamphasso": "ཡིད་ཀྱི་ཁམས་ཀྱི་འདུས་ཏེ་རེག་པ", "manoviññāṇadhātusamphasso": "ཡིད་ཀྱི་རྣམ་ཤེས་ཁམས་ཀྱི་འདུས་ཏེ་རེག་པ",
              "rūpakkhandho": "གཟུགས་ཀྱི་ཕུང་པོ", "samudayasaccaṃ": "ཀུན་འབྱུང་བདེན་པ", "dukkhasaccaṃ": "སྡུག་བསྔལ་བདེན་པ",
              "maggasaccaṃ": "ལམ་བདེན་པ", "nirodhasaccaṃ": "འགོག་པའི་བདེན་པ", "dve saccā": "བདེན་པ་གཉིས"})
read = reader(ITEMS)
BH = [("kāmadhātu", "འདོད་པའི་ཁམས་སུ་"), ("rūpadhātu", "གཟུགས་ཀྱི་ཁམས་སུ་"), ("arūpadhātu", "གཟུགས་མེད་པའི་ཁམས་སུ་")]


def pred(w):
    neg = ""
    if w.startswith("na "):
        w, neg = w[3:], "མ་"
    w = w.replace("dhātu pariyāpann", "dhātupariyāpann")
    for p, b in BH:
        if re.fullmatch(p + r"pariyāpann(o|ā|aṃ)", w):
            return b + neg + "གཏོགས་པ"
    r = adj(("na " if neg else "") + w)
    return r


def subject(s):
    n = np(s.split())
    if n:
        return f"{n[0]}་{n[1]}"
    return ITEMS.get(s)


def translate(s):
    m = re.fullmatch(r"(?:(.+) )?kati (khandhā|āyatanāni|āyatanā|dhātuyo|saccāni|indriyāni|hetū|āhārā|phassā|vedanā|saññā|cetanā|cittāni)", s)
    if m and (not m[1] or m[1] in LOC):
        return f"{LOC[m[1]][1] if m[1] else ''}{GRP[group_of(m[2])]}་དུ་ཡོད"
    for loc, (of, at) in LOC.items():
        if s.startswith(loc + " "):
            n = np(s[len(loc) + 1:].split())
            if n:
                return f"{at}{n[0]}་{n[1]}་ཡོད"
    m = re.fullmatch(r"(?:tattha katam\S+) (.+)", s)
    if m:
        words, of = m[1].split(), ""
        for loc in LOC:
            if m[1].startswith(loc + " "):
                of, words = LOC[loc][0], m[1][len(loc) + 1:].split()
        n = np(words)
        if n:
            return f"དེ་ལ་{of}{n[0]}་{n[1]}་གང་ཞེ་ན"
    m = re.fullmatch(r"(?:ime|imā|imāni) vucc\S+(?: (.+))?", s)
    if m:
        if not m[1]:
            return "འདི་དག་ལ་ཞེས་བྱའོ"
        words, of = m[1].split(), ""
        for loc in LOC:
            if m[1].startswith(loc + " "):
                of, words = LOC[loc][0], m[1][len(loc) + 1:].split()
        n = np(words)
        if n:
            return f"འདི་དག་ནི་{of}{n[0]}་{n[1]}་ཞེས་བྱའོ"
    n = np(s.split())
    if n:
        return f"{n[0]}་{n[1]}"
    m = re.fullmatch(r"(\S+ \S+nnaṃ|\S+annaṃ \S+ānaṃ) kati (.+)", s)
    if m:
        w = m[1].split()
        gen = {"pañcannaṃ": "ལྔ", "dvādasannaṃ": "བཅུ་གཉིས", "aṭṭhārasannaṃ": "བཅོ་བརྒྱད", "catunnaṃ": "བཞི", "bāvīsatiyā": "ཉི་ཤུ་རྩ་གཉིས",
               "navannaṃ": "དགུ", "sattannaṃ": "བདུན"}.get(w[0])
        g, p = group_of(w[1]), pred(m[2])
        if gen and g and p:
            return f"{GRP[g]}་{gen}་ལས་{p}་དུ་ཡོད"
    m = re.fullmatch(r"kati (na .+)", s)
    if m and pred(m[1]):
        return f"{pred(m[1])}་དུ་ཡོད"
    m = re.fullmatch(r"siyā (.+)", s)
    if m and pred(m[1]):
        return f"ལ་ལ་{pred(m[1])}"
    words = s.split()
    for i in range(len(words) - 1, 0, -1):
        left, right = " ".join(words[:i]), " ".join(words[i:])
        sub = subject(left)
        if not sub:
            continue
        some = ""
        if right.startswith("siyā "):
            right, some = right[5:], "ལ་ལ་"
        p = pred(right)
        if p:
            return f"{sub}་ནི་{some}{p}འོ" if p.endswith(("པ", "བ")) is False else f"{sub}་ནི་{some}{p}་ཡིན"
    return read(s)

# arising at the moment of rebirth
DHATU = {"kāmadhātuyā": "འདོད་པའི་ཁམས་སུ་", "rūpadhātuyā": "གཟུགས་ཀྱི་ཁམས་སུ་", "arūpadhātuyā": "གཟུགས་མེད་པའི་ཁམས་སུ་",
         "asaññasattānaṃ devānaṃ": "འདུ་ཤེས་མེད་པའི་ལྷ་རྣམས་"}
BIRTH = "སྐྱེ་བའི་སྐད་ཅིག་ལ་"
UP = "upapattikkhaṇe"
_extra = {"pañcāyatan": ("སྐྱེ་མཆེད", "ལྔ"), "ekādasāyatan": ("སྐྱེ་མཆེད", "བཅུ་གཅིག"), "navāyatan": ("སྐྱེ་མཆེད", "དགུ"), "sattāyatan": ("སྐྱེ་མཆེད", "བདུན"),
          "dasāyatan": ("སྐྱེ་མཆེད", "བཅུ"), "terasindriy": ("དབང་པོ", "བཅུ་གསུམ"), "navindriy": ("དབང་པོ", "དགུ"), "aṭṭhindriy": ("དབང་པོ", "བརྒྱད"),
          "sattindriy": ("དབང་པོ", "བདུན"), "pañcindriy": ("དབང་པོ", "ལྔ"), "cattārindriy": ("དབང་པོ", "བཞི"), "ekindriy": ("དབང་པོ", "གཅིག"),
          "pañcakkhandh": ("ཕུང་པོ", "ལྔ"), "cuddasindriy": ("དབང་པོ", "བཅུ་བཞི"), "dasindriy": ("དབང་པོ", "བཅུ"), "dvādasindriy": ("དབང་པོ", "བཅུ་གཉིས")}
_np0 = np


def np(words):
    if len(words) == 1:
        for p, v in _extra.items():
            if words[0].startswith(p) and len(words[0]) - len(p) <= 3:
                return v
    if words == ["eko", "khandho"]:
        return "ཕུང་པོ", "གཅིག"
    if words[:2] == ["aparā", "dasa"] and len(words) == 3:
        return "ཁམས་གཞན", "བཅུ"
    if len(words) == 2 and words[0] == "aparāni":
        r = np(words[1:])
        if r:
            return r[0] + "་གཞན", r[1]
    if words == ["ekādasa", "dhātuyo"]:
        return "ཁམས", "བཅུ་གཅིག"
    if words == ["ahetukā"]:
        return "རྒྱུ་མེད་པ", ""
    return _np0(words)


def said(words):
    n = np(words)
    return None if not n else (n[0] + ("་" + n[1] if n[1] else ""))


WHO = {"kāmāvacarānaṃ devānaṃ": "འདོད་པ་ན་སྤྱོད་པའི་ལྷ་རྣམས་", "paṭhamakappikānaṃ manussānaṃ": "བསྐལ་པ་དང་པོའི་མི་རྣམས་",
       "opapātikānaṃ petānaṃ": "རྫུས་སྐྱེས་ཀྱི་ཡི་དྭགས་རྣམས་", "opapātikānaṃ asurānaṃ": "རྫུས་སྐྱེས་ཀྱི་ལྷ་མ་ཡིན་རྣམས་",
       "opapātikānaṃ tiracchānagatānaṃ": "རྫུས་སྐྱེས་ཀྱི་དུད་འགྲོ་རྣམས་", "opapātikānaṃ tiracchānagatānaṃ nerayikānaṃ": "རྫུས་སྐྱེས་ཀྱི་དུད་འགྲོ་དང་དམྱལ་བ་རྣམས་",
       "nerayikānaṃ paripuṇṇāyatanānaṃ": "སྐྱེ་མཆེད་ཡོངས་སུ་རྫོགས་པའི་དམྱལ་བ་རྣམས་",
       "opapātikānaṃ tiracchānagatānaṃ nerayikānaṃ paripuṇṇāyatanānaṃ": "རྫུས་སྐྱེས་ཀྱི་དུད་འགྲོ་དང་དམྱལ་བ་སྐྱེ་མཆེད་ཡོངས་སུ་རྫོགས་པ་རྣམས་",
       "jaccandhānaṃ": "དམུས་ལོང་རྣམས་", "jaccabadhirānaṃ": "སྐྱེས་ནས་འོན་པ་རྣམས་", "jaccandhabadhirānaṃ": "སྐྱེས་ནས་ལོང་ཞིང་འོན་པ་རྣམས་",
       "gabbhaseyyakānaṃ sattānaṃ": "མངལ་ན་ཉལ་བའི་སེམས་ཅན་རྣམས་", "napuṃsakānaṃ": "མ་ནིང་རྣམས་",
       "sahetukānaṃ ñāṇasampayuttānaṃ": "རྒྱུ་དང་བཅས་པ་ཤེས་པ་དང་མཚུངས་པར་ལྡན་པ་རྣམས་",
       "kāmāvacarānaṃ devānaṃ sahetukānaṃ ñāṇavippayuttānaṃ": "འདོད་པ་ན་སྤྱོད་པའི་ལྷ་རྒྱུ་དང་བཅས་པ་ཤེས་པ་དང་མི་ལྡན་པ་རྣམས་",
       "paṭhamakappikānaṃ manussānaṃ sahetukānaṃ ñāṇasampayuttānaṃ": "བསྐལ་པ་དང་པོའི་མི་རྒྱུ་དང་བཅས་པ་ཤེས་པ་དང་མཚུངས་པར་ལྡན་པ་རྣམས་",
       "paṭhamakappikānaṃ manussānaṃ sahetukānaṃ ñāṇavippayuttānaṃ": "བསྐལ་པ་དང་པོའི་མི་རྒྱུ་དང་བཅས་པ་ཤེས་པ་དང་མི་ལྡན་པ་རྣམས་",
       "gabbhaseyyakānaṃ sattānaṃ sahetukānaṃ ñāṇasampayuttānaṃ": "མངལ་ན་ཉལ་བའི་སེམས་ཅན་རྒྱུ་དང་བཅས་པ་ཤེས་པ་དང་མཚུངས་པར་ལྡན་པ་རྣམས་",
       "gabbhaseyyakānaṃ sattānaṃ sahetukānaṃ ñāṇavippayuttānaṃ": "མངལ་ན་ཉལ་བའི་སེམས་ཅན་རྒྱུ་དང་བཅས་པ་ཤེས་པ་དང་མི་ལྡན་པ་རྣམས་",
       "gabbhaseyyakānaṃ sattānaṃ ahetukānaṃ": "མངལ་ན་ཉལ་བའི་སེམས་ཅན་རྒྱུ་མེད་པ་རྣམས་"}
_t0 = translate


def translate(s):
    m = re.fullmatch(r"(?:(%s) )?(?:%s )?(.+?) pātubhava(?:nti|ti)" % ("|".join(DHATU), UP), s)
    if m:
        dh, body = DHATU.get(m[1], ""), m[2]
        w = body.split()
        if w[0] == "kati" and len(w) == 2:
            return f"{dh}{BIRTH}{GRP[group_of(w[1])]}་དུ་བྱུང་"
        for lead, fmt in [("sabbesaṃ", "ཐམས་ཅད་ལ་"), ("kassaci", "ལ་ལ་ལ་"), ("etesaṃ", "དེ་དག་ལ་")]:
            if w[0] == lead:
                rest = w[1:]
                if rest and rest[0] in ("imāni", "ime", "imā", "ayaṃ", "idaṃ"):
                    x = said(rest[1:])
                    return None if not x else f"{dh}{BIRTH}{fmt}{x}་པོ་འདི་དག་འབྱུང་"
                if rest and rest[0].startswith("katam"):
                    x = said(rest[1:])
                    return None if not x else f"{dh}{BIRTH}{fmt}{x}་གང་འབྱུང་ཞེ་ན"
                x = said(rest)
                return None if not x else f"{dh}{BIRTH if dh else ''}{fmt}{x}་འབྱུང་"
        if w[0].startswith("katam"):
            x = said(w[1:])
            return None if not x else f"{dh}{BIRTH}{x}་གང་འབྱུང་ཞེ་ན"
        if w[0] in ("imāni", "ime", "imā", "ayaṃ", "idaṃ"):
            x = said(w[1:])
            return None if not x else f"{dh}{BIRTH}འདི་ནི་{x}་འབྱུང་བའོ"
        x = said(w)
        if x:
            return f"{dh}{BIRTH if dh else ''}{x}་འབྱུང་"
    m = re.fullmatch(r"(%s) %s kassa (.+?)(?: pātubhava(?:nti|ti))?" % ("|".join(DHATU), UP), s)
    if m and said(m[2].split()):
        return f"{DHATU[m[1]]}{BIRTH}སུ་ལ་{said(m[2].split())}་འབྱུང་ཞེ་ན"
    m = re.fullmatch(r"(%s) %s sabbesaṃ (idaṃ|ayaṃ|katam\S+) (.+)" % ("|".join(DHATU), UP), s)
    if m and said(m[3].split()):
        tail = "གང་ཞེ་ན" if m[2].startswith("katam") else "་འདིའོ"
        return f"{DHATU[m[1]]}{BIRTH}ཐམས་ཅད་ལ་{said(m[3].split())}{tail}"
    m = re.fullmatch(r"(.+?) upapattikkhaṇe (.+?) pātubhava(?:nti|ti)", s)
    if m and m[1] in WHO and said(m[2].split()):
        return f"{WHO[m[1]]}{BIRTH}{said(m[2].split())}་འབྱུང་"
    if s in WHO:
        return WHO[s].rstrip("་")
    if s.endswith(" vā") :
        b = ITEMS.get(s[:-3])
        if b:
            return b + "འམ"
    return _t0(s)


X = {"kusalānaṃ vā dhammānaṃ vipākato kiriyābyākatesu vā dhammesu alobho": "དགེ་བའི་ཆོས་རྣམས་ཀྱི་རྣམ་སྨིན་ལས་སམ་བྱ་བ་ལུང་དུ་མ་བསྟན་པའི་ཆོས་རྣམས་ལ་འདོད་ཆགས་མེད་པ",
     "kusalānaṃ dhammānaṃ vipākato alobho": "དགེ་བའི་ཆོས་རྣམས་ཀྱི་རྣམ་སྨིན་ལས་འདོད་ཆགས་མེད་པ",
     "ime dve akusalahetū": "འདི་དག་ནི་མི་དགེ་བའི་རྒྱུ་གཉིས་སོ",
     "kati cittāni pātubhavanti": "སེམས་དུ་འབྱུང་",
     "upapattikkhaṇe": "སྐྱེ་བའི་སྐད་ཅིག་ལ", "rūpadhātuyā upapattikkhaṇe": "གཟུགས་ཀྱི་ཁམས་སུ་སྐྱེ་བའི་སྐད་ཅིག་ལ",
     "ṭhapetvā asaññasattānaṃ devānaṃ": "འདུ་ཤེས་མེད་པའི་ལྷ་རྣམས་མ་གཏོགས", "ṭhapetvā napuṃsakānaṃ": "མ་ནིང་རྣམས་མ་གཏོགས",
     "alobho vipākahetu": "འདོད་ཆགས་མེད་པ་རྣམ་སྨིན་གྱི་རྒྱུ", "adoso vipākahetu": "ཞེ་སྡང་མེད་པ་རྣམ་སྨིན་གྱི་རྒྱུ",
     "avasesānaṃ sattānaṃ ahetukā pātubhavanti": "སེམས་ཅན་ལྷག་མ་རྣམས་ལ་རྒྱུ་མེད་པར་འབྱུང་",
     "asaññasattā devā ahetukā anāhārā aphassakā avedanakā asaññakā acetanakā acittakā pātubhavanti": "འདུ་ཤེས་མེད་པའི་ལྷ་རྣམས་རྒྱུ་མེད། ཟས་མེད། རེག་པ་མེད། ཚོར་བ་མེད། འདུ་ཤེས་མེད། སེམས་པ་མེད། སེམས་མེད་པར་འབྱུང་",
     "kāyindriyaṃ manindriyaṃ": "ལུས་ཀྱི་དབང་པོ། ཡིད་ཀྱི་དབང་པོ",
     "itthindriyaṃ vā purisindriyaṃ vā": "མོའི་དབང་པོའམ་ཕོའི་དབང་པོའམ", "somanassindriyaṃ vā upekkhindriyaṃ vā": "ཡིད་བདེའི་དབང་པོའམ་བཏང་སྙོམས་དབང་པོའམ",
     "somanassindriyaṃ vā": "ཡིད་བདེའི་དབང་པོའམ", "upekkhindriyaṃ vā": "བཏང་སྙོམས་དབང་པོའམ", "pātubhavanti": "འབྱུང་"}

# knowability predicates, seen/heard, object-of-object
PR = {"abhiññeyy": "མངོན་པར་ཤེས་པར་བྱ་བ", "pariññeyy": "ཡོངས་སུ་ཤེས་པར་བྱ་བ", "pahātabb": "སྤང་བར་བྱ་བ", "bhāvetabb": "བསྒོམ་པར་བྱ་བ",
      "sacchikātabb": "མངོན་སུམ་དུ་བྱ་བ", "sārammaṇārammaṇ": "དམིགས་པ་དང་བཅས་པ་ལ་དམིགས་པ", "anārammaṇārammaṇ": "དམིགས་པ་མེད་པ་ལ་དམིགས་པ",
      "diṭṭh": "མཐོང་བ", "sut": "ཐོས་པ", "mut": "བྱེ་བྲག་ཕྱེད་པ", "viññāt": "རྣམ་པར་ཤེས་པ"}
for p, b in BH:
    PR[p + "pariyāpann"] = b + "གཏོགས་པ"
    PR[p[:-4] + "vacar"] = None
_pred0 = pred


def one_pred(w):
    for p, b in PR.items():
        if b and w.startswith(p) and w[len(p):] in ("o", "ā", "aṃ", "āni"):
            return b
    return None


def pred(w):
    w = w.replace("dhātu pariyāpann", "dhātupariyāpann")
    words, out, i = w.split(), [], 0
    while i < len(words):
        neg = words[i] == "na"
        i += neg
        some = i < len(words) and words[i] == "siyā"
        i += some
        if i >= len(words):
            break
        b = one_pred(words[i])
        if not b:
            return _pred0(w)
        out.append(("ལ་ལ་" if some else "") + (("མ་ཡིན་པ" and b + "་མིན་པ") if neg else b))
        i += 1
    return "། ".join(out) if out else _pred0(w)


ITEMS.update({"dhammāyatanaṃ": "ཆོས་ཀྱི་སྐྱེ་མཆེད", "manāyatanaṃ": "ཡིད་ཀྱི་སྐྱེ་མཆེད", "manoviññāṇadhātu": "ཡིད་ཀྱི་རྣམ་པར་ཤེས་པའི་ཁམས",
              "dhammadhātu": "ཆོས་ཀྱི་ཁམས", "jīvitindriyaṃ": "སྲོག་གི་དབང་པོ", "domanassindriyaṃ": "ཡིད་མི་བདེའི་དབང་པོ",
              "aññindriyaṃ": "ཀུན་ཤེས་པའི་དབང་པོ", "aññātāvindriyaṃ": "ཀུན་ཤེས་པ་དང་ལྡན་པའི་དབང་པོ",
              "anaññātaññassāmītindriyaṃ": "མི་ཤེས་པ་ཀུན་ཤེས་པར་བྱེད་པའི་དབང་པོ", "manoviññāṇadhātusamphasso": "ཡིད་ཀྱི་རྣམ་ཤེས་ཁམས་ཀྱི་འདུས་ཏེ་རེག་པ",
              "tīṇi saccāni": "བདེན་པ་གསུམ"})
FUSED.update({"cha indriyā": ("indriy", "དྲུག")})
_np1 = np


def np(words):
    if len(words) == 3 and words[0] in NUM and words[2] == "hetū" and words[1] == "abyākata":
        return "ལུང་མ་བསྟན་གྱི་རྒྱུ", NUM[words[0]]
    if len(words) == 2 and words[1] in ("abyākatahetū", "kusalahetū") and words[0] in NUM:
        return ("ལུང་མ་བསྟན་གྱི་རྒྱུ" if words[1] == "abyākatahetū" else "དགེ་བའི་རྒྱུ"), NUM[words[0]]
    if words == ["cha", "indriyā"]:
        return "དབང་པོ", "དྲུག"
    if words == ["cha", "cittā"]:
        return "སེམས", "དྲུག"
    return _np1(words)


# heavens and lifespans
DEVA = {"cātumahārājikānaṃ": "རྒྱལ་ཆེན་བཞི་རིས", "tāvatiṃsānaṃ": "སུམ་ཅུ་རྩ་གསུམ", "yāmānaṃ": "འཐབ་བྲལ", "tusitānaṃ": "དགའ་ལྡན",
        "nimmānaratīnaṃ": "འཕྲུལ་དགའ", "nimmānaratīnaṃ ": "འཕྲུལ་དགའ", "paranimmitavasavattīnaṃ": "གཞན་འཕྲུལ་དབང་བྱེད",
        "brahmapārisajjānaṃ": "ཚངས་རིས", "brahmapurohitānaṃ": "ཚངས་པ་མདུན་ན་འདོན", "mahābrahmānaṃ": "ཚངས་ཆེན", "parittābhānaṃ": "འོད་ཆུང",
        "appamāṇābhānaṃ": "ཚད་མེད་འོད", "ābhassarānaṃ": "འོད་གསལ", "parittasubhānaṃ": "དགེ་ཆུང", "appamāṇasubhānaṃ": "ཚད་མེད་དགེ",
        "subhakiṇhānaṃ": "དགེ་རྒྱས", "asaññasattānaṃ": "འདུ་ཤེས་མེད་པའི་སེམས་ཅན", "vehapphalānaṃ": "འབྲས་བུ་ཆེ", "avihānaṃ": "མི་ཆེ་བ",
        "atappānaṃ": "མི་གདུང་བ", "sudassānaṃ": "གྱ་ནོམ་སྣང", "sudassīnaṃ": "ཤིན་ཏུ་མཐོང", "akaniṭṭhānaṃ": "འོག་མིན",
        "ākāsānañcāyatanūpagānaṃ": "ནམ་མཁའ་མཐའ་ཡས་སྐྱེ་མཆེད་དུ་ཉེ་བར་སོང་བ", "viññāṇañcāyatanūpagānaṃ": "རྣམ་ཤེས་མཐའ་ཡས་སྐྱེ་མཆེད་དུ་ཉེ་བར་སོང་བ",
        "ākiñcaññāyatanūpagānaṃ": "ཅི་ཡང་མེད་པའི་སྐྱེ་མཆེད་དུ་ཉེ་བར་སོང་བ", "nevasaññānāsaññāyatanūpagānaṃ": "འདུ་ཤེས་མེད་འདུ་ཤེས་མེད་མིན་སྐྱེ་མཆེད་དུ་ཉེ་བར་སོང་བ"}
YEARS = {"vassasataṃ": "ལོ་བརྒྱ", "vassasatāni": "ལོ་བརྒྱ", "vassasahassaṃ": "ལོ་སྟོང", "vassasahassāni": "ལོ་སྟོང", "kappasahassaṃ": "བསྐལ་པ་སྟོང",
         "kappasahassāni": "བསྐལ་པ་སྟོང", "kappakappa": "བསྐལ་པ"}
CNT = {"dve": "གཉིས", "cattāri": "བཞི", "cattāro": "བཞི", "aṭṭha": "བརྒྱད", "soḷasa": "བཅུ་དྲུག", "pañca": "ལྔ", "vīsati": "ཉི་ཤུ",
       "cattārīsa": "བཞི་བཅུ", "saṭṭhi": "དྲུག་ཅུ", "caturāsīti": "བརྒྱད་ཅུ་རྩ་བཞི", "bāttiṃsa": "སུམ་ཅུ་རྩ་གཉིས", "catusaṭṭhi": "དྲུག་ཅུ་རྩ་བཞི"}
_t1 = translate


def translate(s):
    for d, b in DEVA.items():
        d = d.strip()
        if s == f"{d} devānaṃ kittakaṃ āyuppamāṇaṃ":
            return f"{b}་ཀྱི་ལྷ་རྣམས་ཀྱི་ཚེའི་ཚད་ཇི་ཙམ་ཞེ་ན"
        if s == f"{d} devānaṃ eso eko rattindivo":
            return f"དེ་ནི་{b}་ཀྱི་ལྷ་རྣམས་ཀྱི་ཉིན་ཞག་གཅིག་གོ"
        for lead in ("appekacce ", ""):
            if s == f"{lead}{d} devānaṃ sahabyataṃ upapajjanti":
                return ("ཁ་ཅིག་" if lead else "") + f"{b}་ཀྱི་ལྷ་རྣམས་ཀྱི་སྐལ་མཉམ་དུ་སྐྱེ"
        if s == f"appekacce {d}":
            return f"ཁ་ཅིག་{b}"
        for n, nb in [("paṭhamaṃ", "དང་པོ"), ("dutiyaṃ", "གཉིས་པ"), ("tatiyaṃ", "གསུམ་པ")]:
            for q, qb in [("parittaṃ", "ཆུང་ངུ"), ("majjhimaṃ", "འབྲིང་"), ("paṇītaṃ", "གྱ་ནོམ")]:
                full = f"{n} jhānaṃ {q} bhāvetvā {d} devānaṃ sahabyataṃ"
                if s in (full, full + " upapajjanti"):
                    return f"བསམ་གཏན་{nb}་{qb}་བསྒོམས་ནས་{b}་ཀྱི་ལྷ་རྣམས་ཀྱི་སྐལ་མཉམ་དུ་སྐྱེ"
        m = re.fullmatch(r"tena saṃvaccharena dibb\S+ (\S+) (\S+) %s devānaṃ āyuppamāṇaṃ" % d, s)
        if m and m[1] in CNT and m[2] in YEARS:
            return f"དེའི་ལོས་ལྷའི་{YEARS[m[2]]}་{CNT[m[1]]}་ནི་{b}་ཀྱི་ལྷ་རྣམས་ཀྱི་ཚེའི་ཚད་དོ"
    for n, nb in [("paṭhamaṃ", "དང་པོ"), ("dutiyaṃ", "གཉིས་པ"), ("tatiyaṃ", "གསུམ་པ")]:
        for q, qb in [("parittaṃ", "ཆུང་ངུ"), ("majjhimaṃ", "འབྲིང་"), ("paṇītaṃ", "གྱ་ནོམ")]:
            if s == f"{n} jhānaṃ {q} bhāvetvā kattha upapajjanti":
                return f"བསམ་གཏན་{nb}་{qb}་བསྒོམས་ནས་གང་དུ་སྐྱེ་ཞེ་ན"
    m = re.fullmatch(r"(\S+) (kappā|kappasahassāni|kappasahassānīti|vassasatāni)", s)
    if m and m[1] in CNT:
        unit = {"kappā": "བསྐལ་པ", "vassasatāni": "ལོ་བརྒྱ"}.get(m[2], "བསྐལ་པ་སྟོང་")
        return f"{unit}་{CNT[m[1]]}"
    m = re.fullmatch(r"yāni mānusakāni (\S+) (\S+)", s)
    if m and m[1] in CNT and m[2] in YEARS:
        return f"མིའི་{YEARS[m[2]]}་{CNT[m[1]]}་གང་ཡིན་པ"
    m = re.fullmatch(r"(?:pañcannaṃ khandhānaṃ|sattannaṃ cittānaṃ) kati (.+)", s)
    if m and pred(m[1]):
        head = "ཕུང་པོ་ལྔ" if s.startswith("pañc") else "སེམས་བདུན"
        return f"{head}་ལས་{pred(m[1])}་དུ་ཡོད"
    m = re.fullmatch(r"kati (.+)", s)
    if m and pred(m[1]):
        return f"{pred(m[1])}་དུ་ཡོད"
    if pred(s):
        return pred(s) + "འོ" if pred(s).endswith(("པ", "བ")) else pred(s)
    return _t1(s)


X.update({k: v for k, v in (r.split("|") for r in """sabbesaṃ ekā vedanā|ཐམས་ཅད་ལ་ཚོར་བ་གཅིག
kāmadhātuyā|འདོད་པའི་ཁམས་ཀྱི
kāmāvacarā dhammā|འདོད་པ་ན་སྤྱོད་པའི་ཆོས་རྣམས
na kāmāvacarā dhammā|འདོད་པ་ན་སྤྱོད་པ་མ་ཡིན་པའི་ཆོས་རྣམས
rūpāvacarā dhammā|གཟུགས་ན་སྤྱོད་པའི་ཆོས་རྣམས
na rūpāvacarā dhammā|གཟུགས་ན་སྤྱོད་པ་མ་ཡིན་པའི་ཆོས་རྣམས
arūpāvacarā dhammā|གཟུགས་མེད་ན་སྤྱོད་པའི་ཆོས་རྣམས
na arūpāvacarā dhammā|གཟུགས་མེད་ན་སྤྱོད་པ་མ་ཡིན་པའི་ཆོས་རྣམས
pariyāpannā dhammā|གཏོགས་པའི་ཆོས་རྣམས
apariyāpannā dhammā|མ་གཏོགས་པའི་ཆོས་རྣམས
heṭṭhato avīcinirayaṃ pariyantaṃ karitvā|འོག་ཏུ་མནར་མེད་དམྱལ་བ་མཐར་བྱས
uparito paranimmitavasavattī deve antokaritvā|སྟེང་དུ་གཞན་འཕྲུལ་དབང་བྱེད་ཀྱི་ལྷ་རྣམས་ནང་དུ་བྱས་ཏེ
yaṃ etasmiṃ antare etthāvacarā ettha pariyāpannā khandhadhātuāyatanā|བར་འདིར་གང་ཡིན་པ་འདི་ན་སྤྱོད་པ་འདིར་གཏོགས་པའི་ཕུང་པོ་དང་ཁམས་དང་སྐྱེ་མཆེད
uparito akaniṭṭhe deve antokaritvā|སྟེང་དུ་འོག་མིན་གྱི་ལྷ་རྣམས་ནང་དུ་བྱས་ཏེ
yaṃ etasmiṃ antare etthāvacarā ettha pariyāpannā samāpannassa vā upapannassa vā|བར་འདིར་གང་ཡིན་པ་འདི་ན་སྤྱོད་པ་འདིར་གཏོགས་པ། སྙོམས་པར་ཞུགས་པའམ་དེར་སྐྱེས་པའམ
diṭṭhadhammasukhavihārissa vā cittacetasikā dhammā|མཐོང་བའི་ཆོས་ལ་བདེ་བར་གནས་པའི་སེམས་དང་སེམས་ལས་བྱུང་བའི་ཆོས་རྣམས
heṭṭhato ākāsānañcāyatanūpage deve pariyantaṃ karitvā|འོག་ཏུ་ནམ་མཁའ་མཐའ་ཡས་སྐྱེ་མཆེད་དུ་ཉེ་བར་སོང་བའི་ལྷ་རྣམས་མཐར་བྱས
uparito nevasaññānāsaññāyatanūpage deve antokaritvā|སྟེང་དུ་འདུ་ཤེས་མེད་འདུ་ཤེས་མེད་མིན་སྐྱེ་མཆེད་དུ་ཉེ་བར་སོང་བའི་ལྷ་རྣམས་ནང་དུ་བྱས་ཏེ
yaṃ etasmiṃ antare etthāvacarā ettha pariyāpannā samāpannassa vā upapannassa vā diṭṭhadhammasukhavihārissa vā cittacetasikā dhammā|བར་འདིར་གང་ཡིན་པ་འདི་ན་སྤྱོད་པ་འདིར་གཏོགས་པ། སྙོམས་པར་ཞུགས་པའམ་དེར་སྐྱེས་པའམ་མཐོང་བའི་ཆོས་ལ་བདེ་བར་གནས་པའི་སེམས་དང་སེམས་ལས་བྱུང་བའི་ཆོས་རྣམས
sāsavā kusalākusalabyākatā dhammā kāmāvacarā|ཟག་པ་དང་བཅས་པའི་དགེ་བ་དང་མི་དགེ་བ་དང་ལུང་དུ་མ་བསྟན་པའི་ཆོས་འདོད་པ་ན་སྤྱོད་པ
devāti|ལྷ་ཞེས་བྱ་བ་ནི
tayo devā|ལྷ་གསུམ་སྟེ
sammutidevā|ཀུན་རྫོབ་ཀྱི་ལྷ
upapattidevā|སྐྱེ་བའི་ལྷ
visuddhidevā|རྣམ་པར་དག་པའི་ལྷ
sammutidevā nāma|ཀུན་རྫོབ་ཀྱི་ལྷ་ཞེས་བྱ་བ་ནི
rājāno|རྒྱལ་པོ་རྣམས
deviyo|བཙུན་མོ་རྣམས
kumārā|རྒྱལ་བུ་རྣམས
upapattidevā nāma|སྐྱེ་བའི་ལྷ་ཞེས་བྱ་བ་ནི
cātumahārājike deve upādāya tadupari devā|རྒྱལ་ཆེན་བཞི་རིས་ཀྱི་ལྷ་རྣམས་ནས་བཟུང་སྟེ་དེ་ཡན་ཆད་ཀྱི་ལྷ་རྣམས
visuddhidevā nāma|རྣམ་པར་དག་པའི་ལྷ་ཞེས་བྱ་བ་ནི
arahanto vuccanti|དགྲ་བཅོམ་པ་རྣམས་ལ་བྱའོ
dānaṃ datvā|སྦྱིན་པ་བྱིན
sīlaṃ samādiyitvā|ཚུལ་ཁྲིམས་ཡང་དག་པར་བླངས
uposathakammaṃ katvā kattha upapajjanti|གསོ་སྦྱོང་གི་ལས་བྱས་ནས་གང་དུ་སྐྱེ་ཞེ་ན
uposathakammaṃ katvā appekacce khattiyamahāsālānaṃ sahabyataṃ upapajjanti|གསོ་སྦྱོང་གི་ལས་བྱས་ནས་ཁ་ཅིག་རྒྱལ་རིགས་ཤིང་སཱ་ལ་ཆེན་པོ་ལྟ་བུའི་སྐལ་མཉམ་དུ་སྐྱེ
appekacce brāhmaṇamahāsālānaṃ sahabyataṃ upapajjanti|ཁ་ཅིག་བྲམ་ཟེ་ཤིང་སཱ་ལ་ཆེན་པོ་ལྟ་བུའི་སྐལ་མཉམ་དུ་སྐྱེ
appekacce gahapatimahāsālānaṃ sahabyataṃ upapajjanti|ཁ་ཅིག་ཁྱིམ་བདག་ཤིང་སཱ་ལ་ཆེན་པོ་ལྟ་བུའི་སྐལ་མཉམ་དུ་སྐྱེ
manussānaṃ kittakaṃ āyuppamāṇaṃ|མི་རྣམས་ཀྱི་ཚེའི་ཚད་ཇི་ཙམ་ཞེ་ན
vassasataṃ|ལོ་བརྒྱ
appaṃ vā bhiyyo|དེ་ལས་ཉུང་བའམ་མང་བའོ
tāya rattiyā tiṃsa rattiyo māso|ཞག་དེ་སུམ་ཅུ་ལ་ཟླ་བ
tāya rattiyā tiṃsarattiyo māso|ཞག་དེ་སུམ་ཅུ་ལ་ཟླ་བ
tena māsena dvādasamāsiyo saṃvaccharo|ཟླ་བ་དེ་བཅུ་གཉིས་ལ་ལོ
yaṃ mānusakaṃ vassasataṃ|མིའི་ལོ་བརྒྱ་གང་ཡིན་པ
yāni mānusakāni paññāsa vassāni|མིའི་ལོ་ལྔ་བཅུ་གང་ཡིན་པ
cātummahārājikānaṃ devānaṃ eso eko rattindivo|དེ་ནི་རྒྱལ་ཆེན་བཞི་རིས་ཀྱི་ལྷ་རྣམས་ཀྱི་ཉིན་ཞག་གཅིག་གོ
tena saṃvaccharena dibbāni pañca vassasatāni cātummahārājikānaṃ devānaṃ āyuppamāṇaṃ|དེའི་ལོས་ལྷའི་ལོ་ལྔ་བརྒྱ་ནི་རྒྱལ་ཆེན་བཞི་རིས་ཀྱི་ལྷ་རྣམས་ཀྱི་ཚེའི་ཚད་དོ
tena saṃvaccharena dibbaṃ vassasahassaṃ tāvatiṃsānaṃ devānaṃ āyuppamāṇaṃ|དེའི་ལོས་ལྷའི་ལོ་སྟོང་ནི་སུམ་ཅུ་རྩ་གསུམ་གྱི་ལྷ་རྣམས་ཀྱི་ཚེའི་ཚད་དོ
manussānaṃ gaṇanāya kittakaṃ hoti|མིའི་གྲངས་སུ་ཇི་ཙམ་འགྱུར་ཞེ་ན
navuti vassasatasahassāni|ལོ་འབུམ་ཕྲག་དགུ་བཅུའོ
tisso ca vassakoṭiyo saṭṭhi ca vassasatasahassāni|ལོ་བྱེ་བ་གསུམ་དང་འབུམ་ཕྲག་དྲུག་ཅུའོ
cuddasañca vassakoṭiyo cattārīsañca vassasatasahassāni|ལོ་བྱེ་བ་བཅུ་བཞི་དང་འབུམ་ཕྲག་བཞི་བཅུའོ
sattapaññāsa vassakoṭiyo saṭṭhi ca vassasatasahassāni|ལོ་བྱེ་བ་ལྔ་བཅུ་རྩ་བདུན་དང་འབུམ་ཕྲག་དྲུག་ཅུའོ
dve vassakoṭisatāni tiṃsañca vassakoṭiyo cattārīsañca vassasatasahassāni|ལོ་བྱེ་བ་ཉིས་བརྒྱ་སུམ་ཅུ་དང་འབུམ་ཕྲག་བཞི་བཅུའོ
nava ca vassakoṭisatāni ekavīsañca vassakoṭiyo saṭṭhi ca vassasatasahassānīti|ལོ་བྱེ་བ་དགུ་བརྒྱ་ཉི་ཤུ་རྩ་གཅིག་དང་འབུམ་ཕྲག་དྲུག་ཅུའོ
cha ete kāmāvacarā|འདོད་པ་ན་སྤྱོད་པ་དྲུག་པོ་འདི་དག
sabbakāmasamiddhino|འདོད་པ་ཐམས་ཅད་འབྱོར་པ་ཅན
sabbesaṃ ekasaṅkhāto|ཐམས་ཅད་ཀྱི་གཅིག་ཏུ་བགྲངས་པའི
āyu bhavati kittako|ཚེ་ཇི་ཙམ་ཡིན་ཞེ་ན
dvādasa koṭisataṃ tesaṃ|དེ་དག་གི་བྱེ་བ་ཆིག་སྟོང་ཉིས་བརྒྱ
aṭṭhavīsañca koṭiyo|བྱེ་བ་ཉི་ཤུ་རྩ་བརྒྱད
paññāsa satasahassāni|འབུམ་ཕྲག་ལྔ་བཅུ
vassaggena pakāsitāti|ལོའི་གྲངས་སུ་རབ་ཏུ་བསྟན་ཏོ
tesaṃ kittakaṃ āyuppamāṇaṃ|དེ་དག་གི་ཚེའི་ཚད་ཇི་ཙམ་ཞེ་ན
kappassa tatiyo bhāgo|བསྐལ་པའི་གསུམ་ཆའོ
upaḍḍhakappo|བསྐལ་པ་ཕྱེད་དོ
kappo|བསྐལ་པ་གཅིག་གོ
catutthaṃ jhānaṃ bhāvetvā ārammaṇanānattatā manasikāranānattatā chandanānattatā paṇidhinānattatā|བསམ་གཏན་བཞི་པ་བསྒོམས་ནས་དམིགས་པ་ཐ་དད་པ་དང་ཡིད་ལ་བྱེད་པ་ཐ་དད་པ་དང་འདུན་པ་ཐ་དད་པ་དང་སྨོན་པ་ཐ་དད་པ
adhimokkhanānattatā abhinīhāranānattatā paññānānattatā appekacce asaññasattānaṃ devānaṃ sahabyataṃ upapajjanti|མོས་པ་ཐ་དད་པ་དང་མངོན་པར་བསྒྲུབ་པ་ཐ་དད་པ་དང་ཤེས་རབ་ཐ་དད་པས་ཁ་ཅིག་འདུ་ཤེས་མེད་པའི་སེམས་ཅན་གྱི་ལྷ་རྣམས་ཀྱི་སྐལ་མཉམ་དུ་སྐྱེ
appekacce viññāṇañcāyatanūpagānaṃ|ཁ་ཅིག་རྣམ་ཤེས་མཐའ་ཡས་སྐྱེ་མཆེད་དུ་ཉེ་བར་སོང་བའི
devānaṃ sahabyataṃ upapajjanti|ལྷ་རྣམས་ཀྱི་སྐལ་མཉམ་དུ་སྐྱེ
upapajjanti|སྐྱེ
asaññasattānañca vehapphalānañca devānaṃ kittakaṃ āyuppamāṇaṃ|འདུ་ཤེས་མེད་པའི་སེམས་ཅན་དང་འབྲས་བུ་ཆེའི་ལྷ་རྣམས་ཀྱི་ཚེའི་ཚད་ཇི་ཙམ་ཞེ་ན
ukkhittā puññatejena|བསོད་ནམས་ཀྱི་གཟི་བྱིན་གྱིས་འཕངས་ཏེ
kāmarūpagatiṃ gatā|འདོད་པ་དང་གཟུགས་ཀྱི་འགྲོ་བར་སོང་།
bhavaggatampi sampattā|སྲིད་པའི་རྩེ་མོར་ཕྱིན་ཀྱང་
punāgacchanti duggatiṃ|སླར་ཡང་ངན་འགྲོར་འགྲོ
tāva dīghāyukā sattā|དེ་ཙམ་ཚེ་རིང་སེམས་ཅན་ཡང་
cavanti āyusaṅkhayā|ཚེ་ཟད་པས་ནི་འཆི་འཕོ་འགྱུར
natthi koci bhavo nicco|སྲིད་པ་རྟག་པ་འགའ་མེད་ཅེས
iti vuttaṃ mahesinā|དྲང་སྲོང་ཆེན་པོས་གསུངས་པ་ཡིན
tasmā hi dhīrā nipakā|དེ་ཕྱིར་བརྟན་ཞིང་ཟིལ་མངའ་བ
nipuṇā atthacintakā|མཁས་ཤིང་དོན་ལ་སེམས་པ་རྣམས
jarāmaraṇamokkhāya|རྒ་དང་འཆི་ལས་ཐར་བྱའི་ཕྱིར
bhāventi maggamuttamaṃ|ལམ་མཆོག་དག་ནི་སྒོམ་པར་བྱེད
bhāvayitvā suciṃ maggaṃ|གཙང་མའི་ལམ་ནི་བསྒོམས་ནས་སུ
nibbānogadhagāminaṃ|མྱ་ངན་འདས་པའི་གཏིང་འགྲོ་བ
sabbāsave pariññāya|ཟག་པ་ཐམས་ཅད་ཡོངས་ཤེས་ནས
parinibbanti anāsavāti|ཟག་མེད་ཡོངས་སུ་མྱ་ངན་འདའ""".split("\n"))})

X.update(dict(r.split("|") for r in """pañcakappasatāni|བསྐལ་པ་ལྔ་བརྒྱ
kappasahassaṃ|བསྐལ་པ་སྟོང་
saddāyatanaṃ na diṭṭhaṃ|སྒྲའི་སྐྱེ་མཆེད་མཐོང་བ་མིན
phoṭṭhabbāyatanaṃ na diṭṭhaṃ na sutaṃ|རེག་བྱའི་སྐྱེ་མཆེད་མཐོང་བའང་མིན་ཐོས་པའང་མིན
saddadhātu na diṭṭhā|སྒྲའི་ཁམས་མཐོང་བ་མིན
phoṭṭhabbadhātu na diṭṭhā na sutā|རེག་བྱའི་ཁམས་མཐོང་བའང་མིན་ཐོས་པའང་མིན
terasa dhātuyo na diṭṭhā na sutā na mutā|ཁམས་བཅུ་གསུམ་མཐོང་བའང་མིན་ཐོས་པའང་མིན་བྱེ་བྲག་ཕྱེད་པའང་མིན
bāvīsatindriyā na diṭṭhā na sutā na mutā|དབང་པོ་ཉི་ཤུ་རྩ་གཉིས་མཐོང་བའང་མིན་ཐོས་པའང་མིན་བྱེ་བྲག་ཕྱེད་པའང་མིན
siyā dukkhamasukhāya vedanāya sampayutto|ལ་ལ་སྡུག་མིན་བདེ་མིན་གྱི་ཚོར་བ་དང་མཚུངས་པར་ལྡན
kabaḷīkāro āhāro na vattabbo sukhāya vedanāya sampayuttoti pi|ཁམ་གྱི་ཟས་བདེ་བའི་ཚོར་བ་དང་མཚུངས་པར་ལྡན་ཞེས་ཀྱང་བརྗོད་པར་མི་བྱ
kāyaviññāṇadhātusamphasso siyā sukhāya vedanāya sampayutto|ལུས་ཀྱི་རྣམ་ཤེས་ཁམས་ཀྱི་འདུས་ཏེ་རེག་པ་ལ་ལ་བདེ་བའི་ཚོར་བ་དང་མཚུངས་པར་ལྡན
satta vedanā na vattabbā sukhāya vedanāya sampayuttātipi|ཚོར་བ་བདུན་བདེ་བའི་ཚོར་བ་དང་མཚུངས་པར་ལྡན་ཞེས་ཀྱང་བརྗོད་པར་མི་བྱ
pañca cittā adukkhamasukhāya|སེམས་ལྔ་སྡུག་མིན་བདེ་མིན་གྱི
vedanāya sampayuttā|ཚོར་བ་དང་མཚུངས་པར་ལྡན
dve dhātuyo siyā vipākā siyā vipākadhammadhammā|ཁམས་གཉིས་ལ་ལ་རྣམ་པར་སྨིན་པ། ལ་ལ་རྣམ་པར་སྨིན་པའི་ཆོས་ཅན
siyā anupādinnupādāniyo 4|ལ་ལ་ཉེ་བར་མ་བླངས་ལ་ཉེ་བར་ལེན་པར་འགྱུར་བ། ༤
siyā avitakkaavicāro siyā na vattabbo savitakkasavicārotipi|ལ་ལ་རྟོག་པ་མེད་ཅིང་དཔྱོད་པ་མེད་པ། ལ་ལ་རྟོག་པ་དང་བཅས་ཤིང་དཔྱོད་པ་དང་བཅས་པ་ཞེས་ཀྱང་བརྗོད་པར་མི་བྱ
pañca cittā avitakkaavicārā manodhātu savitakkasavicārā|སེམས་ལྔ་རྟོག་པ་མེད་ཅིང་དཔྱོད་པ་མེད། ཡིད་ཀྱི་ཁམས་རྟོག་པ་དང་བཅས་ཤིང་དཔྱོད་པ་དང་བཅས
satta cetanā satta cittā arūpā|སེམས་པ་བདུན་དང་སེམས་བདུན་གཟུགས་ཅན་མིན
catunnaṃ saccānaṃ kati lokiyā|བདེན་པ་བཞི་ལས་འཇིག་རྟེན་པ་དུ་ཡོད
manoviññāṇadhātusamphassajā vedanā siyā lokiyā|ཡིད་ཀྱི་རྣམ་ཤེས་ཁམས་ཀྱི་འདུས་ཏེ་རེག་པ་ལས་སྐྱེས་པའི་ཚོར་བ་ལ་ལ་འཇིག་རྟེན་པ
manoviññāṇadhātusamphassajā saññā siyā lokiyā|ཡིད་ཀྱི་རྣམ་ཤེས་ཁམས་ཀྱི་འདུས་ཏེ་རེག་པ་ལས་སྐྱེས་པའི་འདུ་ཤེས་ལ་ལ་འཇིག་རྟེན་པ
manoviññāṇadhātusamphassajā cetanā siyā lokiyā|ཡིད་ཀྱི་རྣམ་ཤེས་ཁམས་ཀྱི་འདུས་ཏེ་རེག་པ་ལས་སྐྱེས་པའི་སེམས་པ་ལ་ལ་འཇིག་རྟེན་པ
abhiññā dve sārammaṇā|མངོན་པར་ཤེས་པ་གཉིས་དམིགས་པ་དང་བཅས་པ
diṭṭhā kusalavedanā|མཐོང་བའི་དགེ་བའི་ཚོར་བ""".split("\n")))
for _p, _b in [("rūpadhātuyā", "གཟུགས་ཀྱི་ཁམས་སུ་"), ("arūpadhātuyā", "གཟུགས་མེད་པའི་ཁམས་སུ་")]:
    X[f"{_p} upapattikkhaṇe katamā ekā vedanā"] = _b + "སྐྱེ་བའི་སྐད་ཅིག་ལ་ཚོར་བ་གཅིག་གང་ཞེ་ན"
