"""Chapter 1, Abhidhammabhajaniya of the five aggregates (and the shared 'ways of classifying' formulas)."""
from glossary import adj

HEADS = {"2-1-2-0": "ཆོས་མངོན་པའི་རབ་དབྱེ།", "2-1-2-1-0": "གཟུགས་ཀྱི་ཕུང་པོ།", "2-1-2-2-0": "ཚོར་བའི་ཕུང་པོ།",
         "2-1-2-3-0": "འདུ་ཤེས་ཀྱི་ཕུང་པོ།", "2-1-2-4-0": "འདུ་བྱེད་ཀྱི་ཕུང་པོ།", "2-1-2-5-0": "རྣམ་པར་ཤེས་པའི་ཕུང་པོ།"}
KHANDHA = {"rūpakkhandho": "གཟུགས་ཀྱི་ཕུང་པོ", "vedanākkhandho": "ཚོར་བའི་ཕུང་པོ", "saññākkhandho": "འདུ་ཤེས་ཀྱི་ཕུང་པོ",
           "saṅkhārakkhandho": "འདུ་བྱེད་ཀྱི་ཕུང་པོ", "viññāṇakkhandho": "རྣམ་པར་ཤེས་པའི་ཕུང་པོ"}
NUM = {"ekavidhena": "གཅིག", "duvidhena": "གཉིས", "tividhena": "གསུམ", "catubbidhena": "བཞི", "pañcavidhena": "ལྔ",
       "chabbidhena": "དྲུག", "sattavidhena": "བདུན", "aṭṭhavidhena": "བརྒྱད", "navavidhena": "དགུ", "dasavidhena": "བཅུ",
       "ekādasavidhena": "བཅུ་གཅིག", "catuvīsatividhena": "ཉི་ཤུ་རྩ་བཞི", "tiṃsavidhena": "སུམ་ཅུ", "tiṃsatividhena": "སུམ་ཅུ",
       "bahuvidhena": "དུ་མ"}
KHANDHA["manāyatanaṃ"] = "ཡིད་ཀྱི་སྐྱེ་མཆེད"
DOOR = {"cakkhu": "མིག་གི", "sota": "རྣ་བའི", "ghāna": "སྣའི", "jivhā": "ལྕེའི", "kāya": "ལུས་ཀྱི", "mano": "ཡིད་ཀྱི",
        "manodhātu": "ཡིད་ཀྱི་ཁམས་ཀྱི", "manoviññāṇadhātu": "ཡིད་ཀྱི་རྣམ་པར་ཤེས་པའི་ཁམས་ཀྱི"}
SUBJ = {}
for d, bo in DOOR.items():
    for p, n in [("vedanā", "ཚོར་བ"), ("saññā", "འདུ་ཤེས"), ("cetanā", "སེམས་པ")]:
        SUBJ[f"{d}samphassajā {p}"] = f"{bo}་འདུས་ཏེ་རེག་པ་ལས་སྐྱེས་པའི་{n}"
    for k, kb in KHANDHA.items():
        SUBJ[f"{d}samphassapaccayā {k}"] = f"{bo}་འདུས་ཏེ་རེག་པའི་རྐྱེན་གྱི་{kb}"
    SUBJ[f"{d}samphassapaccayā"] = f"{bo}་འདུས་ཏེ་རེག་པའི་རྐྱེན་གྱི"
SUBJ["kāyaviññāṇaṃ"] = "ལུས་ཀྱི་རྣམ་པར་ཤེས་པ"
SUBJ["manoviññāṇadhātu"] = "ཡིད་ཀྱི་རྣམ་པར་ཤེས་པའི་ཁམས"

X = {
    "sabbaṃ rūpaṃ na hetu": "གཟུགས་ཐམས་ཅད་རྒྱུ་མ་ཡིན",
    "saṅkhataṃ": "འདུས་བྱས", "rūpaṃ": "གཟུགས", "uppannaṃ": "སྐྱེས་པ",
    "(yathā rūpakaṇḍe vibhattaṃ": "(གཟུགས་ཀྱི་སྐབས་སུ་ཇི་ལྟར་རྣམ་པར་ཕྱེ་བ་བཞིན",
    "tathā idha vibhajitabbaṃ": "འདིར་ཡང་དེ་བཞིན་དུ་རྣམ་པར་དབྱེ་བར་བྱའོ",
    "(yathā kusalattike vitthāro": "(དགེ་བའི་གསུམ་ཚན་ལ་རྒྱས་པར་བཤད་པ་ཇི་ལྟ་བ་བཞིན",
    "evaṃ sabbepi tikā vitthāretabbā": "དེ་བཞིན་དུ་གསུམ་ཚན་ཐམས་ཅད་ཀྱང་རྒྱས་པར་བྱའོ",
    "(": "(", ")": ")",
    "dukamūlakaṃ": "གཉིས་ཚན་གྱི་རྩ་བ་ཅན", "tikamūlakaṃ": "གསུམ་ཚན་གྱི་རྩ་བ་ཅན", "ubhatovaḍḍhakaṃ": "གཉི་གར་འཕེལ་བ",
    "tividhena": "རྣམ་པ་གསུམ་གྱི་སྒོ་ནས", "atthi": "ཡང་ཡོད", "abhidhammabhājanīyaṃ": "ཆོས་མངོན་པའི་རབ་དབྱེའོ",
}


def pred_with_atthi(s):
    """'atthi A atthi B' -> both existential statements."""
    parts = [p.strip() for p in s.split("atthi ") if p.strip()]
    out = []
    for p in parts:
        bo = adj(p)
        if not bo:
            return None
        out.append(f"{bo}་ཡང་ཡོད")
    return "། ".join(out)


def translate(s):
    w = s.split()
    if len(w) >= 2 and w[0] in NUM and w[1] in KHANDHA:
        head = f"རྣམ་པ་{NUM[w[1 - 1]]}འི་སྒོ་ནས་" if NUM[w[0]].endswith(("བཞི", "དྲུག")) else f"རྣམ་པ་{NUM[w[0]]}་གི་སྒོ་ནས་"
        head = {"གཅིག": "རྣམ་པ་གཅིག་གི་སྒོ་ནས་", "གཉིས": "རྣམ་པ་གཉིས་ཀྱི་སྒོ་ནས་", "གསུམ": "རྣམ་པ་གསུམ་གྱི་སྒོ་ནས་",
                "བཞི": "རྣམ་པ་བཞིའི་སྒོ་ནས་", "ལྔ": "རྣམ་པ་ལྔའི་སྒོ་ནས་", "དྲུག": "རྣམ་པ་དྲུག་གི་སྒོ་ནས་",
                "བདུན": "རྣམ་པ་བདུན་གྱི་སྒོ་ནས་", "བརྒྱད": "རྣམ་པ་བརྒྱད་ཀྱི་སྒོ་ནས་", "དགུ": "རྣམ་པ་དགུའི་སྒོ་ནས་",
                "བཅུ": "རྣམ་པ་བཅུའི་སྒོ་ནས་", "བཅུ་གཅིག": "རྣམ་པ་བཅུ་གཅིག་གི་སྒོ་ནས་",
                "ཉི་ཤུ་རྩ་བཞི": "རྣམ་པ་ཉི་ཤུ་རྩ་བཞིའི་སྒོ་ནས་", "སུམ་ཅུ": "རྣམ་པ་སུམ་ཅུའི་སྒོ་ནས་", "དུ་མ": "རྣམ་པ་དུ་མའི་སྒོ་ནས་"}[NUM[w[0]]]
        k = KHANDHA[w[1]]
        if len(w) == 2:
            return head + k + "་ནི"
        bo = translate(" ".join(w[2:]))
        return f"{head}{k}་ནི། {bo}" if bo else None
    if w[0] == "evaṃ" and len(w) == 3 and w[1] in NUM and w[2] in KHANDHA:
        return "དེ་ལྟར་" + translate(f"{w[1]} {w[2]}")[: -len("་ནི")] + "འོ"
    if w[0] == "aparopi":
        bo = translate(" ".join(w[1:]))
        return "ཡང་གཞན་ཡང་" + bo if bo else None
    if s.startswith("atthi rūpaṃ "):
        bo = adj(s[len("atthi rūpaṃ "):])
        return f"{bo}་ཡིན་པའི་གཟུགས་ཡོད" if bo else None
    if s.startswith("yaṃ taṃ rūpaṃ "):
        a, _, b = s[len("yaṃ taṃ rūpaṃ "):].partition(" taṃ ")
        ex = b.startswith("atthi ")
        x, y = adj(a), adj(b[6:] if ex else b)
        if not (x and y):
            return None
        subj = f"{x}་ཡིན་པའི་གཟུགས་གང་ཡིན་པ་དེ"
        return f"{subj}་ལ་{y}་ཡང་ཡོད" if ex else f"{subj}་ནི་{y}་ཡིན"
    if s.startswith("atthi "):
        return pred_with_atthi(s)
    head, sep, tail = s.partition(" atthi ")
    if sep and head in SUBJ:
        bo = pred_with_atthi("atthi " + tail)
        return f"{SUBJ[head]}་ལ་{bo}" if bo else None
    if s in SUBJ:
        return SUBJ[s]
    if len(w) == 2 and w[0] in KHANDHA and adj(w[1]):
        return f"{KHANDHA[w[0]]}་{adj(w[1])}"
    for k, kb in KHANDHA.items():
        if s.startswith(k + " ") and adj(s[len(k) + 1:]):
            return f"{kb}་{adj(s[len(k) + 1:])}"
    return adj(s)


X["kāyaviññeyyaṃ rūpaṃ atthi sukhasamphassaṃ"] = "ལུས་ཀྱི་རྣམ་པར་ཤེས་པས་རྣམ་པར་ཤེས་པར་བྱ་བའི་གཟུགས་ལ་རེག་ན་བདེ་བ་ཡང་ཡོད"
X["na indriyaṃ rūpaṃ atthi sappaṭighaṃ"] = "དབང་པོ་མ་ཡིན་པའི་གཟུགས་ལ་ཐོགས་པ་དང་བཅས་པ་ཡང་ཡོད"


HEADS.update({"2-1-3-0": "དྲི་བ་དྲིས་པ།", "2-1-3-1-0": "གསུམ་ཚན།", "2-1-3-2-0": "གཉིས་ཚན།"})
X["khandhavibhaṅgo niṭṭhito"] = "ཕུང་པོའི་རྣམ་པར་དབྱེ་བ་རྫོགས་སོ"
