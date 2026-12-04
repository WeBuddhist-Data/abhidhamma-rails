"""Chapter 17: the thirty-six courses of craving (taṇhāvicarita)."""
import re

WHO = {"khattiy": "རྒྱལ་རིགས", "brāhmaṇ": "བྲམ་ཟེ", "vess": "རྗེའུ་རིགས", "sudd": "དམངས་རིགས", "gahaṭṭh": "ཁྱིམ་པ",
       "pabbajit": "རབ་ཏུ་བྱུང་བ", "dev": "ལྷ", "manuss": "མི", "nevasaññīnāsaññī": "འདུ་ཤེས་ཅན་མིན་འདུ་ཤེས་མེད་མིན",
       "rūpī": "གཟུགས་ཅན", "arūpī": "གཟུགས་མེད་པ", "saññī": "འདུ་ཤེས་ཅན", "asaññī": "འདུ་ཤེས་མེད་པ"}
STATE = {
    "asmī": "ངའོ", "itthasmī": "ང་འདི་ལྟའོ", "evasmī": "ང་དེ་བཞིན་ནོ", "aññathāsmī": "ང་གཞན་དུའོ",
    "bhavissa": "ང་འབྱུང་བར་འགྱུར", "itthaṃ bhavissa": "ང་འདི་ལྟར་འབྱུང་བར་འགྱུར",
    "evaṃ bhavissa": "ང་དེ་བཞིན་དུ་འབྱུང་བར་འགྱུར", "aññathā bhavissa": "ང་གཞན་དུ་འབྱུང་བར་འགྱུར",
    "asasmī": "ང་རྟག་གོ", "sātasmī": "ང་ཆད་དོ", "siya": "ང་གྱུར་ཅིག", "itthaṃ siya": "ང་འདི་ལྟར་གྱུར་ཅིག",
    "evaṃ siya": "ང་དེ་བཞིན་དུ་གྱུར་ཅིག", "aññathā siya": "ང་གཞན་དུ་གྱུར་ཅིག",
}
STATE.update({"apāhaṃ " + k: "ཅི་མ་རུང་" + v for k, v in list(STATE.items()) if "siya" in k})


def state(x):
    """'asmīti', 'itthaṃ siyanti', 'iminā bhavissanti' -> Tibetan phrase."""
    pre = ""
    if x.startswith("iminā "):
        pre, x = "འདིས་", x[6:]
    for end in ("ti", "nti"):
        if x.endswith(end) and x[: -len(end)] in STATE:
            return pre + STATE[x[: -len(end)]]
    return None


def who(x):
    """-> (name, tail) for 'khattiyosmīti', 'khattiyo bhavissanti', 'rūpī siyanti'."""
    for stem, bo in WHO.items():
        m = re.fullmatch(stem + r"(?:o|a)?(smīti| bhavissanti| siyanti|)", x)
        if m:
            tail = {"smīti": "ཡིན་ནོ", " bhavissanti": "འགྱུར་རོ", " siyanti": "གྱུར་ཅིག", "": ""}[m[1]]
            return bo, tail
    return None


def craving(s):
    m = re.fullmatch(r"(?:\((\d+)\) )?kathañca (.+) hoti", s)
    if m and state(m[2]):
        n = f"({m[1].translate(str.maketrans('0123456789', '༠༡༢༣༤༥༦༧༨༩'))}) " if m[1] else ""
        return f"{n}ཇི་ལྟར་ན་{state(m[2])}་སྙམ་དུ་འགྱུར་ཞེ་ན"
    m = re.fullmatch(r"(?:evaṃ )?(.+?) hoti", s)
    if m and state(m[1]):
        return (f"དེ་ལྟར་{state(m[1])}་སྙམ་དུ་འགྱུར་རོ" if s.startswith("evaṃ ") else f"{state(m[1])}་སྙམ་དུ་འགྱུར")
    m = re.fullmatch(r"(.+?) vā", s)
    if m and state(m[1]):
        return state(m[1]) + "་སྙམ་པའམ"
    m = re.fullmatch(r"(.+?) (chandaṃ|mānaṃ|diṭṭhiṃ) paṭilabhati", s)
    if m:
        head, x = "", m[1]
        if x.startswith("viññāṇaṃ "):
            head, x = "རྣམ་པར་ཤེས་པ་", x[9:]
        if state(x):
            what = {"chandaṃ": "འདུན་པ", "mānaṃ": "ང་རྒྱལ", "diṭṭhiṃ": "ལྟ་བ"}[m[2]]
            return f"{head}{state(x)}་སྙམ་པའི་{what}་ཐོབ་བོ"
    pre = ""
    x = s
    for p, bo in (("viññāṇaṃ ", "རྣམ་པར་ཤེས་པ་ལ་"), ("iminā ", "འདིས་"), ("apāhaṃ ", "ཅི་མ་རུང་")):
        if x.startswith(p):
            pre, x = pre + bo, x[len(p):]
    if x.endswith(" vā") and who(x[:-3]):
        n, tail = who(x[:-3])
        return f"{pre}ང་{n}་{tail}་སྙམ་པའམ"
    m = re.fullmatch(r"(?:(parapuggalaṃ upanidhāya) )?yathā so (.+?)(?: (iminā|apāhaṃ))?(?: (.+?) vā)?", s)
    if m:
        a = who(m[2])
        if a:
            out = ("གང་ཟག་གཞན་ལ་བལྟོས་ནས་" if m[1] else "") + f"ཇི་ལྟར་དེ་{a[0]}་ཡིན་པ"
            if m[4]:
                rest = m[4]
                neg = bool(re.search(r"\b(nāhaṃ|na) ", rest + " "))
                rest = re.sub(r"^(nāhaṃ tathā|na tathā|tathāhaṃ|tathā) ", "", rest)
                b = who(rest)
                if not b:
                    return None
                x = {"iminā": "འདིས་", "apāhaṃ": "ཅི་མ་རུང་"}.get(m[3], "")
                out += f"། {x}ང་དེ་བཞིན་དུ་{b[0]}་" + ("མ་" if neg else "") + f"{b[1]}་སྙམ་པའམ"
            return out
        return None
    if s == "parapuggalaṃ upanidhāya yathā so khattiyo":
        return "གང་ཟག་གཞན་ལ་བལྟོས་ནས་ཇི་ལྟར་དེ་རྒྱལ་རིགས་ཡིན་པ"
    m = re.fullmatch(r"iminā (nāhaṃ tathā|tathāhaṃ) (.+?) vā", s)
    if m and who(m[2]):
        n, tail = who(m[2])
        return f"འདིས་ང་དེ་བཞིན་དུ་{n}་" + ("མ་" if m[1].startswith("nā") else "") + f"{tail}་སྙམ་པའམ"
    if state(s):
        return state(s) + "་སྙམ་དུ"
    if s.startswith("viññāṇaṃ ") or s.startswith("viññāṇaṃ iminā "):
        x = s[9:]
        pre = ""
        if x.startswith("iminā "):
            pre, x = "འདིས་", x[6:]
        base = {"niccosmi dhuvosmi sassatosmi avipariṇāmadhammosmīti": "ང་རྟག་གོ བརྟན་ནོ། ཐེར་ཟུག་གོ འགྱུར་བའི་ཆོས་མེད་དོ་སྙམ་དུ",
                "ucchijjissāmi vinassissāmi na bhavissāmīti": "ང་ཆད་པར་འགྱུར། འཇིག་པར་འགྱུར། མི་འབྱུང་ངོ་སྙམ་དུ"}.get(x)
        if base:
            return "རྣམ་པར་ཤེས་པ་" + pre + base
    return None
