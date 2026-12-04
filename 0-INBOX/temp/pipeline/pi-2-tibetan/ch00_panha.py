"""The question sections (Panhapucchaka), shared by all chapters."""
from glossary import adj

HEADS = {}
SUBJ = {
    "rūpakkhandho": "གཟུགས་ཀྱི་ཕུང་པོ", "vedanākkhandho": "ཚོར་བའི་ཕུང་པོ", "saññākkhandho": "འདུ་ཤེས་ཀྱི་ཕུང་པོ",
    "saṅkhārakkhandho": "འདུ་བྱེད་ཀྱི་ཕུང་པོ", "viññāṇakkhandho": "རྣམ་པར་ཤེས་པའི་ཕུང་པོ",
    "cattāro khandhā": "ཕུང་པོ་བཞི", "tayo khandhā": "ཕུང་པོ་གསུམ", "dve khandhā": "ཕུང་པོ་གཉིས",
}
OF = {"pañcannaṃ khandhānaṃ": "ཕུང་པོ་ལྔ་ལས", "dvādasannaṃ āyatanānaṃ": "སྐྱེ་མཆེད་བཅུ་གཉིས་ལས", "aṭṭhārasannaṃ dhātūnaṃ": "ཁམས་བཅོ་བརྒྱད་ལས"}
for pali, bo in [("dasāyatanā", "བཅུ"), ("dvāyatanā", "གཉིས"), ("pañcāyatanā", "ལྔ"), ("cattāro āyatanā", "བཞི"),
                 ("ekādasāyatanā", "བཅུ་གཅིག"), ("navāyatanā", "དགུ"), ("chāyatanā", "དྲུག")]:
    SUBJ[pali] = "སྐྱེ་མཆེད་" + bo
for pali, bo in [("manāyatanaṃ", "ཡིད"), ("dhammāyatanaṃ", "ཆོས"), ("rūpāyatanaṃ", "གཟུགས"), ("saddāyatanaṃ", "སྒྲ")]:
    SUBJ[pali] = "སྒྲའི་སྐྱེ་མཆེད" if bo == "སྒྲ" else bo + "་ཀྱི་སྐྱེ་མཆེད"
NUMBER = {"dve": "གཉིས", "tisso": "གསུམ", "cha": "དྲུག", "satta": "བདུན", "aṭṭha": "བརྒྱད", "nava": "དགུ", "dasa": "བཅུ",
          "ekādasa": "བཅུ་གཅིག", "dvādasa": "བཅུ་གཉིས", "pannarasa": "བཅོ་ལྔ", "soḷasa": "བཅུ་དྲུག", "sattarasa": "བཅུ་བདུན",
          "pañca": "ལྔ"}
for pali, bo in NUMBER.items():
    SUBJ[f"{pali} dhātuyo"] = "ཁམས་" + bo
SUBJ["sattadhātuyo"] = "ཁམས་བདུན"
for pali, bo in [("cakkhu", "མིག་གི"), ("rūpa", "གཟུགས་ཀྱི"), ("sadda", "སྒྲའི"), ("kāyaviññāṇa", "ལུས་ཀྱི་རྣམ་པར་ཤེས་པའི"),
                 ("manoviññāṇa", "ཡིད་ཀྱི་རྣམ་པར་ཤེས་པའི"), ("mano", "ཡིད་ཀྱི"), ("dhamma", "ཆོས་ཀྱི")]:
    SUBJ[pali + "dhātu"] = bo + "་ཁམས"
X = {
    "tipi": "ཞེས་ཀྱང", "ti pi": "ཞེས་ཀྱང", "ntipi": "ཞེས་ཀྱང", "ti": "ཞེས", "nti": "ཞེས",
    "pañhāpucchakaṃ": "དྲི་བ་དྲིས་པའོ", "niṭṭhito": "རྫོགས་སོ",
    "cittena sampayutto": "སེམས་དང་མཚུངས་པར་ལྡན་པ", "cittena vippayutto": "སེམས་དང་མི་ལྡན་པ",
    "cittena saṃsaṭṭho": "སེམས་དང་འགྲོགས་པ", "cittena visaṃsaṭṭho": "སེམས་དང་མི་འགྲོགས་པ",
}


def said(bo):
    """predicate + copula"""
    if bo.endswith("ཡིན་པ"):
        return bo[: -len("་པ")]
    return bo + "་ཡིན"


def predicate(s):
    s = s.strip()
    if s.endswith(("āti", "oti")):
        inner = predicate(s[:-3] + ("ā" if s.endswith("āti") else "o"))
        return inner + "་ཞེས་བྱའོ" if inner else None
    if s in ("na vattabbo", "na vattabbā", "na vattabbaṃ"):
        return "བརྗོད་པར་མི་བྱ"
    if s.startswith("siyā "):
        rest = s[5:]
        if rest.startswith("na vattabb"):
            return "ལ་ལ་བརྗོད་པར་མི་བྱ"
        if " na " in rest and not adj(rest):
            parts = rest.split(" na ")
            out = [adj(parts[0])] + [adj(x) for x in parts[1:]]
            if all(out):
                return f"ལ་ལ་{out[0]}་ཡིན་ལ་" + "་དང་".join(out[1:]) + "་མ་ཡིན"
            return None
        bo = adj(rest) or X.get(rest)
        return "ལ་ལ་" + said(bo) if bo else None
    bo = adj(s) or X.get(s)
    return said(bo) if bo else None


X["cittena sampayutta"] = X["cittena sampayutto"]
X["cittena vippayutta"] = X["cittena vippayutto"]
X["cittena saṃsaṭṭha"] = X["cittena saṃsaṭṭho"]
X["cittena visaṃsaṭṭha"] = X["cittena visaṃsaṭṭho"]


X["cittena sampayuttā"] = X["cittena sampayutto"]
X["cittena vippayuttā"] = X["cittena vippayutto"]
X["cittena saṃsaṭṭhā"] = X["cittena saṃsaṭṭho"]
X["cittena visaṃsaṭṭhā"] = X["cittena visaṃsaṭṭho"]


def translate(s):
    if s.startswith("kati "):
        a = adj(s[5:])
        return f"{a}་དུ" if a else None
    for of, bo in OF.items():
        if s.startswith(of + " kati "):
            a = adj(s[len(of) + 6:])
            return f"{bo}་{a}་དུ" if a else None
    for subj in sorted(SUBJ, key=len, reverse=True):
        if s == subj:
            return SUBJ[subj] + "་ནི"
        if s.startswith(subj + " "):
            rest = s[len(subj) + 1:]
            p = predicate(rest)
            if not p:
                import ch00b_subjects
                p = ch00b_subjects.translate(rest)
            return f"{SUBJ[subj]}་ནི་{p}" if p else None
    if s.startswith("siyā "):
        return predicate(s)
    if s in ("na vattabbo", "na vattabbā", "na vattabbaṃ") or (s.endswith(("āti", "oti")) and predicate(s)):
        return predicate(s)
    return None
