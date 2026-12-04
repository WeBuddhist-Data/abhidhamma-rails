"""Chapter 17: minor items (khuddakavatthu). Term table in k17.txt."""
import pathlib
import re

import build_ids
from craving import craving
from lex import SYN, reader

HERE = pathlib.Path(__file__).resolve().parent
T = {}
for table_file in sorted(HERE.glob("k17*.txt")):
    for row in table_file.read_text(encoding="utf-8-sig").splitlines():
        if row.strip():
            p, b = row.split("|", 1)
            T[p.strip().lower()] = b.strip()
for p, b in list(T.items()):
    # accusative / nominative variants
    if p.endswith("o"):
        T.setdefault(p[:-1] + "aṃ", b)
DIGITS = str.maketrans("0123456789", "༠༡༢༣༤༥༦༧༨༩")
LETTERS = {"ka": "ཀ", "kha": "ཁ", "ga": "ག", "gha": "ང"}


def term(t):
    t = t.strip()
    if t in T:
        return T[t]
    parts = re.split(r"\s+ca\s*", t)
    if len(parts) == 3 and not parts[2] and parts[0] in T:
        two = parts[1]
        if two in T:
            return f"{T[parts[0]]}་དང་{T[two]}"
    m = re.fullmatch(r"(.+?) ca (.+?)ñ?ca", t)
    if m:
        a = T.get(m[1]) or T.get(m[1][:-1] + "ṃ")
        two = m[2]
        b = T.get(two) or T.get(two + "ṃ") or T.get(two[:-1] + "ṃ")
        if a and b:
            return f"{a}་དང་{b}"
    m = re.fullmatch(r"(.+?)ñca (.+?)ñca", t)
    if m:
        a, b = T.get(m[1] + "ṃ"), T.get(m[2] + "ṃ")
        if a and b:
            return f"{a}་དང་{b}"
    return None


HEADS = {}
for bid, text in build_ids.headings("2-17-"):
    m = re.fullmatch(r"\((\d+(?:-\d+)?)(?:\. (Ka))?\)\s*(.+)", text)
    k = re.fullmatch(r"\((Ka|Kha|Ga|Gha)\)\s*(.+)", text)
    if m:
        b = term(m[3].lower())
        if b:
            HEADS[bid] = f"({m[1].translate(DIGITS)}{' ཀ' if m[2] else ''}) {b}།"
    elif k:
        b = term(k[2].lower())
        if b:
            HEADS[bid] = f"({LETTERS[k[1].lower()]}) {b}།"
for i, b in enumerate("གཅིག་ཚན གཉིས་ཚན གསུམ་ཚན བཞི་ཚན ལྔ་ཚན དྲུག་ཚན བདུན་ཚན བརྒྱད་ཚན དགུ་ཚན བཅུ་ཚན".split()):
    HEADS["2-17-1-0" if i == 0 else f"2-17-1-{i}-0"] = b + "་གྱི་མངོན་པ།"
for i, b in enumerate("གཅིག་ཚན གཉིས་ཚན གསུམ་ཚན བཞི་ཚན ལྔ་ཚན དྲུག་ཚན བདུན་ཚན བརྒྱད་ཚན དགུ་ཚན བཅུ་ཚན".split(), 2):
    HEADS[f"2-17-{i}-0"] = b + "་གྱི་བསྟན་པ།"

_read = reader({**SYN, **T})

PATICCA = dict(zip(
    "jātiṃ gottaṃ ārogyaṃ yobbanaṃ jīvitaṃ lābhaṃ sakkāraṃ garukāraṃ purekkhāraṃ parivāraṃ bhogaṃ vaṇṇaṃ sutaṃ paṭibhānaṃ rattaññutaṃ piṇḍapātikattaṃ anavaññātaṃ iriyāpathaṃ iddhiṃ yasaṃ sīlaṃ jhānaṃ sippaṃ ārohaṃ pariṇāhaṃ saṇṭhānaṃ pāripūriṃ".split(),
    "རིགས རུས ནད་མེད་པ ལང་ཚོ འཚོ་བ རྙེད་པ བཀུར་སྟི རི་མོར་བྱ་བ མདུན་དུ་བདར་བ འཁོར ལོངས་སྤྱོད ཁ་དོག ཐོས་པ སྤོབས་པ དུས་རིང་ཤེས་པ བསོད་སྙོམས་པ་ཉིད མི་བརྙས་པ སྤྱོད་ལམ རྫུ་འཕྲུལ གྲགས་པ ཚུལ་ཁྲིམས བསམ་གཏན བཟོ གཟུགས་མཐོ་བ གཟུགས་སྦོམ་པ དབྱིབས ཡོངས་སུ་རྫོགས་པ".split()))
BY = {"jātiyā": "རིགས", "gottena": "རུས", "kolaputtiyena": "རིགས་བཟང་པོའི་བུ་ཉིད", "vaṇṇapokkharatāya": "མདོག་མཛེས་པ",
      "dhanena": "ནོར", "ajjhenena": "ཀློག་པ", "kammāyatanena": "ལས་ཀྱི་གནས", "sippāyatanena": "བཟོའི་གནས",
      "vijjāṭṭhānena": "རིག་པའི་གནས", "sutena": "ཐོས་པ", "paṭibhānena": "སྤོབས་པ", "sīlena": "ཚུལ་ཁྲིམས",
      "vatena": "བརྟུལ་ཞུགས", "sīlabbatena": "ཚུལ་ཁྲིམས་དང་བརྟུལ་ཞུགས", "pāpikāya vā diṭṭhiyā": "ལྟ་བ་ངན་པ"}
END = {"mā maṃ pare avajāniṃsūti": "གཞན་དག་གིས་བདག་ལ་བརྙས་པར་མ་གྱུར་ཅིག་ཅེས་སོ",
       "mānaṃ jappeti": "ང་རྒྱལ་བྱེད་དོ", "omānaṃ jappeti": "དམན་པའི་ང་རྒྱལ་བྱེད་དོ",
       "parehi seyyaṃ attānaṃ dahati": "བདག་གཞན་དག་ལས་མཆོག་ཏུ་འཛིན་ནོ",
       "parehi sadisaṃ attānaṃ dahati": "བདག་གཞན་དག་དང་མཉམ་པར་འཛིན་ནོ",
       "parehi hīnaṃ attānaṃ dahati": "བདག་གཞན་དག་ལས་དམན་པར་འཛིན་ནོ"}
START = {"idhekacco pubbakālaṃ": "འདི་ན་ལ་ལ་དུས་སྔར", "idhekacco": "འདི་ན་ལ་ལ", "idhekacco seyyo hoti": "འདི་ན་ལ་ལ་མཆོག་ཡིན་ཏེ",
         "idhekacco sadiso hoti": "འདི་ན་ལ་ལ་མཉམ་པ་ཡིན་ཏེ", "idhekacco hīno hoti": "འདི་ན་ལ་ལ་དམན་པ་ཡིན་ཏེ"}


def grounds(s):
    """'<ground> vā <ground> vā ... [aññataraññatarena vatthunā <verb>]' lists."""
    head = ""
    for k in sorted(START, key=len, reverse=True):
        if s.startswith(k + " "):
            head, s = START[k] + "། ", s[len(k) + 1:]
            break
    tail = ""
    m = re.search(r"(?:^| )aññataraññatarena vatthunā (.+)$", s)
    if m:
        if m[1] not in END:
            return None
        tail, s = "གང་ཡང་རུང་བའི་དངོས་པོས་" + END[m[1]], s[:m.start()]
    items = []
    s = s.strip()
    if s:
        s = s.replace("pāpikāya vā diṭṭhiyā", "pāpikāya_diṭṭhiyā")
        parts = [x.strip() for x in re.split(r"(?<!\S)vā(?!\S)", s)]
        if parts[-1] == "":
            parts.pop()
        for x in parts:
            if x == "pāpikāya_diṭṭhiyā" or x == "pāpikāya_diṭṭhiyā":
                items.append("ལྟ་བ་ངན་པའམ")
                continue
            w = x.split()
            bad = "pāpakena" in w or "pāpakā" in w
            w = [y for y in w if y != "pāpakena"]
            if len(w) != 1 or w[0] not in BY:
                return None
            items.append(("ངན་པའི་" if bad else "") + BY[w[0]] + "སམ")
    if not items and not tail:
        return None
    return head + "། ".join(items + ([tail] if tail else []))


def piece(x):
    x = x.strip()
    b = term(x)
    if b:
        return b
    m = re.fullmatch(r"(.+?)(?: ca|ñca)", x)
    if m:
        a = T.get(m[1]) or T.get(m[1] + "ṃ")
        if a:
            return a + "་དང"
    return None


def numbered(s):
    """A mātikā list line: '<fragment> (1) term (2) term ...'."""
    parts = re.split(r"\((\d+)\)", s)
    out = []
    if parts[0].strip():
        b = piece(parts[0])
        if not b:
            return None
        out.append(b)
    for n, x in zip(parts[1::2], parts[2::2]):
        b = piece(x) if x.strip() else ""
        if b is None:
            return None
        out.append(f"({n.translate(DIGITS)}) {b}".rstrip())
    return " ".join(out)


def translate(s):
    if s in T:
        return T[s]
    if craving(s):
        return craving(s)
    if re.search(r"\(\d+\)", s):
        return numbered(s)
    if piece(s):
        return piece(s)
    m = re.fullmatch(r"\((\d+)\)\s*(.+)", s)
    if m:
        b = translate(m[2])
        return f"({m[1].translate(DIGITS)}) {b}" if b else None
    b = term(s)
    if b:
        return b
    m = re.fullmatch(r"tattha katam(?:o|ā|aṃ|e|āni) (.+)", s)
    if m and term(m[1]):
        return f"དེ་ལ་{term(m[1])}་གང་ཞེ་ན"
    m = re.fullmatch(r"(?:ime|imā|imāni) (.+)", s)
    if m and term(m[1]):
        return f"འདི་དག་ནི་{term(m[1])}འོ"
    m = re.fullmatch(r"(\S+) paṭicca(?: (.+))?", s)
    if m and m[1] in PATICCA:
        rest = _read(m[2]) if m[2] else ""
        if rest is not None:
            return f"{PATICCA[m[1]]}་ལ་བརྟེན་ནས" + (f"། {rest}" if rest else "")
    if " vā" in s or "aññataraññatarena" in s:
        g = grounds(s)
        if g:
            return g
    m = re.fullmatch(r"(yo|yā|yaṃ|ye)( evarūp\S+)? (.+)", s)
    if m:
        b = _read(m[3])
        if b:
            return ("གང་འདི་ལྟ་བུའི་" + b) if m[2] else (b + "་གང་ཡིན་པ")
    return _read(s)


HEADS.update({
    "2-17-3-14-0": "(༡༤) ཚིག་མི་འཇམ་པ་དང་ཕེབས་པར་སྨྲ་བ་མེད་པ།",
    "2-17-6-7-0": "(༧) སེམས་ཀྱི་འཆིང་བ་ལྔ།",
    "2-17-8-1-0": "(༡) བག་ལ་ཉལ་བདུན།",
    "2-17-9-4-0": "(༤) འཕགས་པ་མིན་པའི་ཐ་སྙད་བརྒྱད།",
    "2-17-10-6-0": "(༦-༩) རློམ་པ་དགུ་ལ་སོགས་པ།",
    "2-17-12-0": "སྲེད་པས་རྣམ་པར་སྤྱད་པའི་བསྟན་པ།",
    "2-17-12-1-0": "(༡) ནང་གི་ལ་བརྟེན་པ།",
    "2-17-12-2-0": "(༢) ཕྱི་རོལ་གྱི་ལ་བརྟེན་པ།",
})
