# -*- coding: utf-8 -*-
"""pi-7 Vietnamese zero-shot builder for 5-09-anulomapaccaniya-tika.md (Dhammānulomapaccanīye tikapaṭṭhānaṃ).

FRAME SETTER of the anulomapaccanīya division (5-09 … 5-14 follow these frames; all listed in notes-5-09.md):
a POSITIVE category is the basis, a NEGATED category arises / is conditioned.
    A dhammaṃ paṭicca naB dhammo uppajjati Xpaccayā – <dist>
        = «Tùy thuộc vào hiện tượng <A> mà hiện tượng không phải loại <B> sinh khởi do điều kiện X – <dist>»
    A dhammo naB dhammassa Xpaccayena paccayo
        = «Hiện tượng <A> làm điều kiện bằng điều kiện X cho hiện tượng không phải loại <B>»
positive side = family A / pi-1 wording («hiện tượng <pi-1 member>», S.CAT_NOUN; vipāka keeps «là»);
negated side  = 5-03 (N.neg_noun: «hiện tượng không phải loại <X>», a leading «là» dropped);
the explanation after the dash = family A (A.distribution, with C's bare-adjective accusative);
two members on one dhammassa = family B «cho a và b» (harmonise 2026-11-27), three «cho a, cho b và cho c»; count lines = family B (B.count_items).

Imports build_sample_vi (S), build_1-01A_vi (A), build_1-01C_vi (C), build_1-01B_vi (B), build_5-03_vi (N) and
build_4-10_vi (D, note clauses, asserted only). Their tables are extended in memory only; no other file changes.
Importing writes nothing; run
    python -I -X utf8 -B build_5-09_vi.py            builds the chapter
    python -I -X utf8 -B build_5-09_vi.py --debug    prints the lines no rule covers (writes nothing)
"""
import importlib
import re
import sys
import unicodedata

HERE = r"D:\Work\OpenPecha\abhidhamma-rails\0-INBOX\temp\pipeline\pi-7-vi-ai"
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import build_sample_vi as S  # noqa: E402

A = importlib.import_module("build_1-01A_vi")     # family A
C = importlib.import_module("build_1-01C_vi")     # family C (extends A in memory: bare adjective accusative)
B = importlib.import_module("build_1-01B_vi")     # family B (count lines)
N = importlib.import_module("build_5-03_vi")      # negated categories (NEG, neg_noun, MEMBERS)
D = importlib.import_module("build_4-10_vi")      # note clauses (asserted)

CH = "5-09-anulomapaccaniya-tika.md"
cap, low, join_and = S.cap, S.low, S.join_and
assert N.NEG == "không phải loại {x}"

# ================================================================ division heading and closing (SET HERE)
MODE = "Dhammānulomapaccanīye"
DIVISION = S.PATTHANA_IN_MODE.format(p=S.PATTHANA["tika"], m=low(S.DHAMMA_MODE[MODE]))
# «Các quan hệ điều kiện theo bộ ba trong chiều thuận rồi nghịch theo hiện tượng» (= 5-03 «… trong chiều nghịch …»,
#  5-01 «… với bộ ba trong chiều thuận …»; mode words = terms file / sample DHAMMA_MODE)
CLOSE = "{x} " + S.NITTHITA + "."
assert DIVISION == "Các quan hệ điều kiện theo bộ ba trong chiều thuận rồi nghịch theo hiện tượng"
assert S.VERSE_MODE["anulomapaccanīya"] == "trong chiều thuận rồi nghịch"

# ================================================================ categories: positive and negated
POS_BASE = {k: v[len(N.P1):] for k, v in N.PI1_LINE.items()}       # pi-1 wording, «là» kept (vipāka)
NEG_BASE = {k: v[2] for k, v in N.MEMBERS.items()}                 # 5-03 base («là» dropped)
ENDS = {"a": {"aṃ": "ACC", "añca": "ACC", "o": "NOM", "assa": "DAT"},
        "i": {"iṃ": "ACC", "iñca": "ACC", "ī": "NOM", "i": "NOM", "issa": "DAT", "ino": "DAT"},
        "ind": {"": "ANY"}}
FORMS = {}                                                        # surface form -> (key, negated, case)
for _k, (_stem, _cls, _vi) in N.MEMBERS.items():
    if _cls == "cpd":                                             # «vipākadhammadhammaṃ», «…dhammadhammo» (one word)
        _stem, _cls = _stem + "adhamm", "a"
    for _e, _case in ENDS[_cls].items():
        for _neg, _pre in ((False, ""), (True, "na")):
            _f = _pre + _stem + _e
            assert _f not in FORMS, _f
            FORMS[_f] = (_k, _neg, _case)
FORM_KEYS = sorted(FORMS, key=len, reverse=True)
STRUCT = ("dhammo", "dhammaṃ", "dhammassa", "dhammā", "ca")


def cats(phrase):
    """'naakusalo ca naabyākato ca dhammā' / 'Sukhāya vedanāya sampayuttaṃ dhammaṃ' -> [(key, neg, case)]"""
    rest, out = low(phrase.strip()), []
    while rest:
        for w in STRUCT:
            if rest == w or rest.startswith(w + " "):
                rest = rest[len(w):].strip()
                break
        else:
            for f in FORM_KEYS:
                if rest == f or rest.startswith(f + " "):
                    out.append(FORMS[f])
                    rest = rest[len(f):].strip()
                    break
            else:
                raise ValueError(f"unknown category: {rest!r} (in {phrase!r})")
    if not out:
        raise ValueError(f"no category in {phrase!r}")
    return out


def noun(c):
    k, neg, _ = c
    return N.neg_noun(NEG_BASE[k]) if neg else S.CAT_NOUN.format(a=POS_BASE[k])


def nouns(cs):
    return join_and(noun(c) for c in cs)


# the kusala triad keeps the sample / family A wording
for _k in ("kusala", "akusala", "abyākata"):
    assert POS_BASE[_k] == S.CAT[_k]

# ================================================================ distribution (family A tables, extended in memory)
VEDANA = {k: POS_BASE[k] for k in ("sukha", "dukkha", "adukkhamasukha")}
for _k, _vi in VEDANA.items():                                    # «một khối / các khối gắn liền với cảm giác …»
    _st = N.MEMBERS[_k][0]                                        # «sukhāya vedanāya sampayutt»
    A.X_ADJ[_st + "aṃ"] = _vi
    A.X_ADJ[_st + "e"] = _vi
SUKHAVEDANA = "cảm giác dễ chịu"                                  # sukhavedanā (pi-1 member «… cảm giác dễ chịu»)
A.Y_NP["sukhavedanā"] = SUKHAVEDANA
A.X_NP["mahābhūtaṃ"] = S.MAHABHUTA                                # bare «mahābhūtaṃ…pe…» (2-09: «tùy thuộc vào …»)
C.BARE_ADJ["vipākābyākataṃ kiriyābyākataṃ"] = S.CAT_NOUN.format(a=S.X_ADJ["vipākābyākataṃ kiriyābyākataṃ"])
assert C.BARE_ADJ["vipākābyākataṃ"] == S.CAT_NOUN.format(a=S.VIPAKA_ABY)   # family C ^7-2-343

# ================================================================ numbers (count lines and notes)
NEW_NUM = {"ekūnavīsa": "mười chín", "ekūnavīsati": "mười chín", "pannarasa": "mười lăm",
           "chabbīsa": "hai mươi sáu", "aṭṭhārasa": "mười tám", "sattarasa": "mười bảy", "soḷasa": "mười sáu",
           "tevīsa": "hai mươi ba", "cuddasa": "mười bốn", "ekūnapaññāsa": "bốn mươi chín",
           "aṭṭhavīsa": "hai mươi tám", "catuvīsa": "hai mươi bốn", "pañcatiṃsa": "ba mươi lăm",
           "ekavīsa": "hai mươi mốt"}
for _n, _v in NEW_NUM.items():
    assert S.NUMW.setdefault(_n, _v) == _v, _n
B.NUM.update(S.NUMW)
for _n, _v in N.NUMS.items():                                     # = 5-03 count words
    assert S.NUMW.get(_n, _v) == _v, _n
CASES = N.CASES                                                   # «{n} trường hợp» (5-03 / 2-09)
CASE_WORDS = {"tīṇi", "pañca", "cha", "satta"}

# ================================================================ notes
VITTH = D.VITTHARETABBA                                           # «nên được trình bày chi tiết»
VITTHARO = "được trình bày chi tiết"                              # vitthāro (5-04)
SABBATTHA = "ở mọi chỗ đều"                                       # sabbattha (5-04 / family A)
PANHAV = low(S.SECTION["Pañhāvāro"])
VARA = {"sahajātavārampi": "Sahajātavāro", "paccayavārampi": "Paccayavāro", "nissayavārampi": "Nissayavāro",
        "saṃsaṭṭhavārampi": "Saṃsaṭṭhavāro", "sampayuttavārampi": "Sampayuttavāro", "pañhāvārampi": "Pañhāvāro"}
VARE = {"paccayavārepi": "Paccayavāro"}
TAIL = {"vitthāretabbaṃ": f" đều {VITTH}",
        "paṭiccavārasadisaṃ": f" đều giống như {low(S.SECTION['Paṭiccavāro'])}",
        "sabbattha vitthāretabbaṃ": f", {SABBATTHA} {VITTH}"}
NOTE_CLAUSE = {   # lower-case Pāli clause (no final dot) -> Vietnamese (lower case)
    "saṃkhittaṃ": low(A.SAMKHITTA[:-1]),
    "cittasamuṭṭhānarūpameva ettha vattati, ekūnavīsati pañhā kātabbā":
        f"ở đây chỉ có {S.CITTASAMUTTHANA} được áp dụng, {S.NUMW['ekūnavīsati']} {A.PANHA} {C.KATABBA}",
    "paccanīyaṃ vitthāretabbaṃ": f"{low(S.PACCAYA_MODE['Paccanīyaṃ'])} {VITTH}",
    "pañhāvāraṃ vitthāretabbaṃ": f"{PANHAV} {VITTH}",
    "pañhāvārampi vitthāretabbaṃ": f"{PANHAV} cũng {VITTH}",          # = 5-02 «… cũng … như vậy» without evaṃ
    "pañhāvāre na sadisaṃ": f"trong {PANHAV} thì không giống",
    "vitthāretabbaṃ": VITTH,
    "sabbattha vitthāro": f"{SABBATTHA} {VITTHARO}",                   # = 5-04
    "sabbattha vitthāretabbaṃ": f"{SABBATTHA} {VITTH}",                # = 5-07
    "saṃkiliṭṭhasaṃkilesikattikasadisaṃ":
        f"giống như {low(S.translate_heading_text('Saṃkiliṭṭhattikaṃ'))}",
    "mahābhūtā natthi": f"không có các {S.MAHABHUTA}",
}
for _n in ("cha", "pañca"):                                       # (Cha pañhā.) «(Sáu câu hỏi.)» (= 1-03 «(Bảy câu hỏi)»)
    NOTE_CLAUSE[f"{_n} pañhā"] = f"{S.NUMW[_n]} {A.PANHA}"
NOTE_CLAUSE["cha pañhā, saṃkhittaṃ"] = f"{NOTE_CLAUSE['cha pañhā']}, {NOTE_CLAUSE['saṃkhittaṃ']}"


def vara_list(key):
    """'sahajātavārampi…pe… sampayuttavārampi pañhāvārampi sabbattha vitthāretabbaṃ' -> «cả X… Y lẫn Z, …»
    two items «cả X lẫn Y»; more: «, » (or «… » at …pe…), the last pair «lẫn», but «và» after «mục về sự hòa lẫn»"""
    toks = re.findall(r"\S+vārampi|…pe…", key)
    m = re.fullmatch(r"(?:\S+vārampi(?:…pe…)? ?)+(?P<t>[^…]+)", key)
    if not m or m["t"] not in TAIL or not toks:
        return None
    items, seps, pe = [], [], False
    for t in toks:
        if t == "…pe…":
            pe = True
            continue
        if items:
            seps.append("… " if pe else ", ")
        items.append(low(S.SECTION[VARA[t]]))
        pe = False
    if len(items) < 2:
        return None
    last = "và" if items[-2] == low(S.SECTION["Saṃsaṭṭhavāro"]) else "lẫn"
    seps[-1] = ("… " if seps[-1] == "… " else " ") + last + " "
    out = "cả " + items[0] + "".join(s + i for s, i in zip(seps, items[1:]))
    return out + TAIL[m["t"]]


def clause(c):
    key = low(c.strip())
    if key in NOTE_CLAUSE:
        v = NOTE_CLAUSE[key]
    else:
        v = vara_list(key)
        if v is None:
            m = re.fullmatch(r"(?P<w>\S+vārepi) (?P<r>.+)", key)
            if not (m and m["w"] in VARE):
                raise ValueError(f"unknown note clause: {c!r}")
            v = f"cả trong {low(S.SECTION[VARE[m['w']]])}, {B.count_items(m['r'])}"
    return cap(v) if c[:1].isupper() else v


def note(s):
    """'(…)' or '(…).'"""
    m = re.fullmatch(r"\((?P<i>.*)\)(?P<d>\.?)", s.strip())
    if not m:
        raise ValueError(f"not a note: {s!r}")
    parts = []
    for x in re.split(r"(?<=\.) ", m["i"]):
        dot = "." if x.endswith(".") else ""
        parts.append(clause(x[:-1] if dot else x) + dot)
    return f"({' '.join(parts)}){m['d']}"


# the shared notes must equal the other setters' wording
assert note("(Sahajātavārampi paccayavārampi nissayavārampi saṃsaṭṭhavārampi sampayuttavārampi "
            "paṭiccavārasadisaṃ.)") == N.NOTES["(Sahajātavārampi paccayavārampi nissayavārampi saṃsaṭṭhavārampi "
                                               "sampayuttavārampi paṭiccavārasadisaṃ.)"]
for _k in ("sahajātavārampi…pe… pañhāvārampi vitthāretabbaṃ", "sahajātavārampi…pe… sampayuttavārampi vitthāretabbaṃ"):
    assert clause(_k) == D.CLAUSE[_k], (_k, clause(_k), D.CLAUSE[_k])
assert note("(Saṃkhittaṃ.)") == N.NOTES["(Saṃkhittaṃ.)"]

# ================================================================ sentences
FRAME_RE = re.compile(r"(?P<a>.+?) paṭicca (?P<b>.+?) (?:uppajjati|uppajjanti) (?P<c>\S+paccayā)(?: – (?P<d>.+))?")
PANHA_RE = re.compile(r"(?P<s>.+?) (?P<k>\S+?)paccayena paccayo")
COUNT_RE = re.compile(r"(?:na|no)?\S+ \S+(?:, .+)?")
BEFORE_VERB = N.BEFORE_VERB                                       # «… sinh khởi, sinh khởi …» (5-03 rule)


def frame(m):
    a = cats(m["a"])
    b = cats(m["b"])
    assert all(c[2] in ("ACC", "ANY") for c in a) and all(c[2] in ("NOM", "ANY") for c in b), m.group(0)
    bv = nouns(b)
    if bv.endswith(" " + S.UPPAJJATI):
        bv += BEFORE_VERB
    out = S.FRAME.format(a=nouns(a), b=bv, c=S.parse_abl(m["c"]))
    if m["d"]:
        out += " – " + A.distribution(m["d"])
    return out


def panha(m):
    cs = cats(m["s"])
    subj = [c for c in cs if c[2] == "NOM"]
    objs = [c for c in cs if c[2] == "DAT"]
    assert subj and objs and cs == subj + objs, m.group(0)
    objs = [noun(c) for c in objs]
    objs = [join_and(objs)] if len(objs) == 2 else objs          # two members on one dhammassa «cho A và B» (= build_1-01B_vi; harmonise 2026-11-27)
    return S.GIVES.format(s=nouns(subj), x=S.COND[m["k"]], o=S._dat(objs))


def piece(p):
    p = p.strip()
    if p.startswith("("):
        return note(p)
    if low(p) in CASE_WORDS:                                      # «… tīṇi» / «…pe… satta»
        return CASES.format(n=S.NUMW[low(p)])
    m = FRAME_RE.fullmatch(p)
    if m:
        return frame(m)
    m = PANHA_RE.fullmatch(p)
    if m and m["k"] in S.COND:
        return panha(m)
    if COUNT_RE.fullmatch(p) and B.loc_key(p.split()[0]):        # «… hetuyā dve»
        return B.count_items(p)
    return A.distribution(p)                                      # a distribution piece after a dash


def sentence(s):
    s = s.strip()
    if re.fullmatch(r"\(\d+\)", s):
        return s
    if s.startswith("("):
        return note(s)
    if B.loc_key(s.split()[0]):                                   # count line: Hetuyā … / Nahetuyā …
        return cap(B.count_items(s))
    body = s[:-1] if s.endswith(".") else s
    trail = body.endswith("…")
    pieces = [x for x in re.split(r"…(?:pe…)?", body) if x.strip()]
    out = cap("… ".join(low(piece(x)) if i else piece(x) for i, x in enumerate(pieces)))
    return out + ("…" if trail else ".")


def norm(t):
    return re.sub(r"\s+…", "…", t)                               # «paccayo ….» / «hetupaccayā … hetuyā»


def body_line(t):
    return " ".join(sentence(x) for x in A.split_sents(norm(t).strip()))


def translate_text(t):
    if t == f"{MODE} tikapaṭṭhānaṃ niṭṭhitaṃ.":
        return CLOSE.format(x=DIVISION)
    return body_line(t)


def heading(t):
    if t == f"{MODE} tikapaṭṭhānaṃ":
        return DIVISION
    return N.heading(t)


def translate_line(line):
    m = S.LINE_RE.match(line)
    h, t, sid = m["h"] or "", m["t"], m["id"] or ""
    if h:
        return h + heading(t) + sid
    return translate_text(t) + sid


def build(debug=False):
    lines = S.read_pali(CH).splitlines()
    out = []
    for l in lines:
        if not l.strip():
            out.append("")
            continue
        try:
            out.append(translate_line(l))
        except (ValueError, KeyError, AssertionError) as e:
            if not debug:
                raise
            print("UNCOVERED", repr(e)[:160], "|", l[:100])
            out.append(l)
    text = "\n".join(out).rstrip("\n") + "\n"
    return lines, unicodedata.normalize("NFC", re.sub(r"\n{3,}", "\n\n", text))


# ================================================================ cross-book asserts
CROSS_BOOK = [("cảm giác dễ chịu", 1), ("yếu tố cơ bản", 1), ("đã hoàn tất", 1), ("giống như", 6),
              ("Tùy thuộc vào", 2)]


def check_cross_book():
    texts = {b: "\n".join(p.read_text(encoding="utf-8") for p in sorted(S.RAILS_DIR[b].glob("*.md")))
             for b in {b for _, b in CROSS_BOOK}}
    missing = [(s, b) for s, b in CROSS_BOOK if s not in texts[b]]
    for s, b in missing:
        print(f"CROSS-BOOK MISSING in pi-{b}: {s}")
    assert not missing, f"{len(missing)} cross-book strings not found"
    print(f"5-09 cross-book asserts: {len(CROSS_BOOK)} strings found")


def main():
    if "--debug" in sys.argv:
        build(debug=True)
        return
    S.check_cross_book()
    N.check_cross_book()                                          # pi-1 member lines (positive and negated bases)
    check_cross_book()
    pali, text = build()
    probs = S.check_lines(pali, text, CH)
    for p, v in zip([l for l in pali if l.strip()], [l for l in text.splitlines() if l.strip()]):
        if p.count("…pe…") + p.replace("…pe…", "").count("…") != v.count("…"):
            probs.append(f"ellipsis count differs: {v[:70]!r}")
    # identical Pāli = identical Vietnamese: every Pāli sentence maps to one Vietnamese string
    seen = {}
    for p in pali:
        if not p.strip() or p.startswith("#"):
            continue
        for s in A.split_sents(norm(S.ID_TAIL.sub("", p)).strip()):
            v = sentence(s) if "niṭṭhitaṃ" not in s else translate_text(s)
            assert seen.setdefault(s, v) == v, s
    for p in probs:
        print("PROBLEM", p)
    assert not probs, f"{len(probs)} problems"
    assert len(text.splitlines()) == len(pali), "line count differs"
    S._write(S.OUT_DIR / CH, text)
    segs = len(re.findall(r"\^[0-9A-Za-z-]+\s*$", text, flags=re.M))
    print(f"wrote {CH}: {len(text.splitlines())} lines, {segs} segments; line checks OK")


if __name__ == "__main__":
    main()
