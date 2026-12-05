# -*- coding: utf-8 -*-
"""pi-7 Vietnamese zero-shot builder for 5-15-paccaniyanuloma-tika.md (Dhammapaccanīyānulome tikapaṭṭhānaṃ).

FRAME SETTER of the paccanīyānuloma division (5-15 … 5-20 follow these frames): a NEGATED category is the basis,
a POSITIVE category arises.
    na<X> dhammaṃ paṭicca <Y> dhammo uppajjati Zpaccayā
        = «Tùy thuộc vào hiện tượng không phải loại <X> mà hiện tượng <Y> sinh khởi do điều kiện Z»
    na<X> dhammaṃ paccayā <Y> dhammo …   = «Lấy hiện tượng không phải loại <X> làm điều kiện mà hiện tượng <Y> …»
    na<X> dhammo <Y>assa dhammassa Zpaccayena paccayo
        = «Hiện tượng không phải loại <X> làm điều kiện bằng điều kiện Z cho hiện tượng <Y>»
<X> = 5-03 negation (B5.NEG «không phải loại <pi-1 member>», a leading «là» dropped); <Y> = the pi-1 matrix
wording verbatim (B5.PI1_LINE after «Các hiện tượng »; vipāka keeps «là»: «hiện tượng là quả của nghiệp», = 1-03).
Frames, distribution phrases, vāra relation words: family A / C (build_1-01A_vi, build_1-01C_vi); count lines:
family B (build_1-01B_vi.count_line); two members on one dhammassa «cho A và B» (= 1-01-B, harmonise 2026-11-27).
Other agents (5-16 … 5-20): P = importlib.import_module("build_5-15_vi"); P.cat_list(..), P.frame(..),
P.panha(..), P.DIVISION, P.CLOSE_DIVISION, P.POS_VI, P.NUM.

Importing writes nothing; run  python -I -X utf8 -B build_5-15_vi.py  to build the chapter.
"""
import importlib
import re
import sys
import unicodedata

HERE = r"D:\Work\OpenPecha\abhidhamma-rails\0-INBOX\temp\pipeline\pi-7-vi-ai"
sys.path.insert(0, HERE)
import build_sample_vi as S  # noqa: E402

A = importlib.import_module("build_1-01A_vi")
B = importlib.import_module("build_1-01B_vi")
C = importlib.import_module("build_1-01C_vi")        # vāra relation words (extends A's tables in memory)
B5 = importlib.import_module("build_5-03_vi")         # negated categories
try:                                                  # the mirror division (anulomapaccanīya), if built already
    M9 = importlib.import_module("build_5-09_vi")
except ImportError:
    M9 = None

CH = "5-15-paccaniyanuloma-tika.md"
cap, low, join_and = S.cap, S.low, S.join_and

# ================================================================ division heading and closing (SET HERE)
DIVISION = S.translate_heading_text("Dhammapaccanīyānulome tikapaṭṭhānaṃ")
CLOSE = "{x} " + S.NITTHITA + "."                     # X niṭṭhitaṃ. (= 5-01 / 5-03 / 5-07)
CLOSE_DIVISION = CLOSE.format(x=DIVISION)
assert DIVISION == "Các quan hệ điều kiện theo bộ ba trong chiều nghịch rồi thuận theo hiện tượng"
assert S.PATTHANA_IN_MODE.format(p=S.PATTHANA["tikatika"], m=low(S.DHAMMA_MODE["Dhammānulome"])) == \
    "Các quan hệ điều kiện theo bộ ba với bộ ba trong chiều thuận theo hiện tượng"   # = 5-01 DIVISION (same pattern)

# ================================================================ categories: negated basis, positive arising
P1 = B5.P1                                            # «Các hiện tượng »
POS_VI = {k: v[len(P1):] for k, v in B5.PI1_LINE.items()}   # pi-1 member verbatim (vipāka «là quả của nghiệp»)
assert POS_VI["kusala"] == S.CAT["kusala"] and POS_VI["vipāka"] == "là quả của nghiệp"
NEG_VI = {k: v[2] for k, v in B5.MEMBERS.items()}     # under the negation (5-03): «không phải loại <X>»

FORMS = {f: (k, True) for f, k in B5.FORMS.items()}   # na<X> forms (5-03)
for _k, (_stem, _cls, _vi) in B5.MEMBERS.items():
    for _e in B5.ENDINGS[_cls]:
        _f = _stem + _e
        assert _f not in FORMS, _f
        FORMS[_f] = (_k, False)
_FORM_KEYS = sorted(FORMS, key=len, reverse=True)


def cat_keys(phrase):
    """'nakusalañca naabyākatañca' / 'akusalo ca abyākato ca' / 'vipākadhamma' -> [(key, negated)]"""
    rest, out = low(phrase.strip()), []
    while rest:
        if rest == "ca" or rest.startswith("ca "):
            rest = rest[2:].strip()
            continue
        for f in _FORM_KEYS:
            if rest == f or rest.startswith(f + " "):
                out.append(FORMS[f])
                rest = rest[len(f):].strip()
                break
        else:
            raise ValueError(f"unknown category: {rest!r} (in {phrase!r})")
    return out


def cat_noun(key, neg):
    return B5.neg_noun(NEG_VI[key]) if neg else S.CAT_NOUN.format(a=POS_VI[key])


def cat_nouns(phrase):
    return [cat_noun(k, n) for k, n in cat_keys(phrase)]


def cat_list(phrase):
    return join_and(cat_nouns(phrase))


# ================================================================ frames (family A / C templates)
REL = {"paṭicca": C.templates(C.VARA["Paṭiccavāro"]["rel"]),     # «Tùy thuộc vào {a} mà {b} sinh khởi {c}»
       "paccayā": C.templates(C.VARA["Paccayavāro"]["rel"])}     # «Lấy {a} làm điều kiện mà {b} sinh khởi {c}»
assert REL["paṭicca"]["FRAME"] == S.FRAME
SINH_END = re.compile(r"\bsinh(?: khởi| ra)?$")       # coordinator comma rule (5-03 / 4-18)
FULL_RE = re.compile(r"(?P<a>.+?) dhammaṃ (?P<r>paṭicca|paccayā) (?P<b>.+?) (?:dhammo|dhammā) "
                     r"(?:uppajjati|uppajjanti) (?P<c>\S+paccayā)")
HALF_RE = re.compile(r"(?P<a>.+?) dhammaṃ (?P<r>paṭicca|paccayā)")
PANHA_RE = re.compile(r"(?P<s>.+?) (?:dhammo|dhammā) (?P<o>.+?) dhammassa (?P<k>\S+?)paccayena paccayo")


def frame(a, r, b, c):
    bv = cat_list(b)
    if SINH_END.search(bv):
        bv += B5.BEFORE_VERB
    return REL[r]["FRAME"].format(a=cat_list(a), b=bv, c=A.cond_chain(c))


def panha(s, o, k):
    """family B / 5-03 pañhā frame; two members on one dhammassa «cho A và B» (= build_1-01B_vi; harmonise
    2026-11-27, was «cho A và cho B»)"""
    objs = cat_nouns(o)
    objs = [S.join_and(objs)] if len(objs) == 2 else objs
    return S.GIVES.format(s=cat_list(s), x=S.COND[k], o=S._dat(objs))


def fragment(f):
    f = f.strip()
    m = FULL_RE.fullmatch(f)
    if m:
        return frame(m["a"], m["r"], m["b"], m["c"])
    m = HALF_RE.fullmatch(f)
    if m:
        return REL[m["r"]]["PATICCA"].format(a=cat_list(m["a"]))
    m = PANHA_RE.fullmatch(f)
    if m and m["k"] in S.COND:
        return panha(m["s"], m["o"], m["k"])
    return A.dist_sub(low(f))                         # distribution piece (family A)


# ================================================================ counts, notes
NUM = B.NUM                                           # family B count words, extended here at run time
NUMS_NEW = {"aṭṭhārasa": "mười tám", "tevīsa": "hai mươi ba", "dvāvīsa": "hai mươi hai",
            "chabbīsati": "hai mươi sáu", "chabbīsa": "hai mươi sáu", "ekavīsa": "hai mươi mốt",
            "ekūnapaññāsa": "bốn mươi chín", "aṭṭhavīsa": "hai mươi tám", "sattarasa": "mười bảy",
            "pañcatiṃsa": "ba mươi lăm"}
for _k, _v in NUMS_NEW.items():
    assert NUM.get(_k, _v) == _v and B5.NUMS.get(_k, _v) == _v, _k
    NUM[_k] = _v
CASES = B5.CASES                                      # «{n} trường hợp» (Tīṇi. / … pañca.)
BODY_NUM = {"ekaṃ", "dve", "tīṇi", "cattāri", "pañca", "cha", "satta"}
IN_VARA = "{v}, {c}"                                  # Saṃsaṭṭhavāre hetuyā nava… = «Trong mục về sự hòa lẫn, …»
SIYA_Q = S.SIYA                                       # editor's query «{… ?}» takes the question word «phải chăng»
NOTES = {
    "(Saṃkhittaṃ.)": "(" + A.SAMKHITTA + ")",
    "(Sahajātavāro paṭiccavārasadiso).":
        "(" + S.SADISA.format(x=S.SECTION["Sahajātavāro"], y=low(S.SECTION["Paṭiccavāro"]))[1:-2] + ").",
    "(Pañhāvāraṃ vitthāretabbaṃ.)": f"({S.SECTION['Pañhāvāro']} nên được trình bày chi tiết.)",
    "(Pañhāvārampi vitthāretabbaṃ.)": f"({S.SECTION['Pañhāvāro']} cũng nên được trình bày chi tiết.)",
}


def count_sentence(s):
    m = re.fullmatch(r"(?P<v>\S+vāre) (?P<rest>.+)", s)
    if m:
        return IN_VARA.format(v=cap(C.in_vara(m["v"])), c=low(B.count_line(cap(m["rest"]))))
    return B.count_line(s)


def ed_query(t):
    """{hetuyā aṭṭha?} -> «[phải chăng trường hợp điều kiện gốc rễ có tám?]» (editor's query, square brackets)"""
    m = re.fullmatch(r"\{(?P<c>\S+) (?P<n>\S+)\?\}", t)
    k = S.COND_LOC[m["c"]]
    return f"[{SIYA_Q} {S.COUNT_LOC.format(c=S.cond_name(k), n=NUM[m['n']])}?]"


TAIL_RE = re.compile(r"(?P<b>.*?)…(?:pe…)?(?: hetuyā (?P<h>\S+)(?: (?P<q>\{[^}]*\}))?| (?P<n>\S+))")


def sentence(s):
    s = s.strip()
    if re.fullmatch(r"\(\d+\)", s):
        return s
    if s.startswith("("):
        return NOTES[s]
    if s.endswith(".") and low(s[:-1]) in BODY_NUM:
        return cap(CASES.format(n=S.NUMW[low(s[:-1])])) + "."
    if A._loc(s.split()[0]) or S.ABL_RE.fullmatch(low(s.split()[0])) or re.match(r"\S+vāre hetuyā ", s):
        return count_sentence(s)
    core = s[:-1] if s.endswith(".") else s
    tail = ""
    m = TAIL_RE.fullmatch(core)
    if m and (m["h"] or m["n"] in BODY_NUM):
        core = m["b"]
        if m["h"]:
            tail = "… " + S.COUNT_LOC.format(c=S.cond_name("hetu"), n=NUM[m["h"]])
            if m["q"]:
                tail += " " + ed_query(m["q"])
        else:
            tail = "… " + CASES.format(n=S.NUMW[m["n"]])
        tail += "."
    trail = core.endswith("…") and not tail
    frags = [f for f in re.split(r"…(?:pe…)?", core) if f.strip()]
    outs = [fragment(f) for f in frags]
    out = "… ".join([cap(outs[0])] + [low(o) for o in outs[1:]])
    if tail:
        return out + tail
    return out + "…" if trail else out + "."


SLIPS = [
    # ^7-69-1: full stop missing before a new frame («… dve khandhā nakusalaṃ dhammaṃ paṭicca …»), as meant
    ("dve khandhe paṭicca dve khandhā nakusalaṃ dhammaṃ paṭicca",
     "dve khandhe paṭicca dve khandhā. Nakusalaṃ dhammaṃ paṭicca"),
]


def norm(t):
    for a, b in SLIPS:
        t = t.replace(a, b)
    t = re.sub(r"(?<=\S) (…)", r"\1", t)              # «hetupaccayā… pañca» stays; «X …» -> «X…»
    return re.sub(r"dhammadhamm(aṃ|o)\b", r"dhamma dhamm\1", t)   # «vipākadhammadhammo» = vipākadhamma dhammo


def body_line(t):
    return " ".join(sentence(x) for x in A.split_sents(norm(t).strip()))


# ================================================================ headings
TIKA_ADI = {"Parittattikādi": "Parittattikaṃ"}       # «12-16. Parittattikādi»
DVAYA = "Cặp {t}"                                     # Xttikadvayaṃ: the pair of triplets (X and X-ārammaṇa)
DVAYA_T = {"Atītattikadvayaṃ": "Atītattikaṃ", "Ajjhattattikadvayaṃ": "Ajjhattattikaṃ"}


def heading(text):
    m = re.fullmatch(r"(?P<num>\d+(?:-\d+)?\. )(?P<t>.+)", text)
    num, t = (m["num"], m["t"]) if m else ("", text)
    if t in ("Paṭiccavārādi", "Paccayavārādi"):
        return num + S.ADI.format(x=S.SECTION[t[:-3] + "o"])
    if t in TIKA_ADI:
        return num + S.ADI.format(x=S.translate_heading_text(TIKA_ADI[t]))
    if t in DVAYA_T:
        return num + DVAYA.format(t=low(S.translate_heading_text(DVAYA_T[t])))
    return num + B5.heading(t)                        # short triplet names -> full sample headings (5-03)


def text_line(t):
    if t == "Dhammapaccanīyānulome tikapaṭṭhānaṃ niṭṭhitaṃ.":
        return CLOSE_DIVISION
    return body_line(t)


def translate_line(line):
    m = S.LINE_RE.match(line)
    h, t, sid = m["h"] or "", m["t"], m["id"] or ""
    if h:
        return h + heading(t) + sid
    return text_line(t) + sid


def build():
    lines = S.read_pali(CH).split("\n")
    out = [translate_line(x) if x.strip() else "" for x in lines]
    return lines, unicodedata.normalize("NFC", "\n".join(out))


# ================================================================ cross-book asserts
CROSS_BOOK = [(B5.PI1_LINE[k], 1) for k in ("vipāka", "vipākadhamma", "nevavipāka", "upādinna", "anupādinna",
                                             "asaṃkiliṭṭha", "savitakka", "pīti", "bhāvanā", "nevadassana",
                                             "apacaya", "asekkha", "majjhima", "sammatta", "maggahetuka",
                                             "paccuppannārammaṇa", "bahiddhā", "anidassanaappaṭigha")] + [
    ("mục khác", 3), ("đã hoàn tất", 1), ("Chiều thuận", 6), ("Chiều nghịch", 6),
]


def check_cross_book():
    texts = {b: "\n".join(p.read_text(encoding="utf-8") for p in sorted(S.RAILS_DIR[b].glob("*.md")))
             for b in {b for _, b in CROSS_BOOK}}
    missing = [(s, b) for s, b in CROSS_BOOK if s not in texts[b]]
    for s, b in missing:
        print(f"CROSS-BOOK MISSING in pi-{b}: {s}")
    assert not missing, f"{len(missing)} cross-book strings not found"
    print(f"5-15 cross-book asserts: {len(CROSS_BOOK)} strings found")


def self_checks():
    # the frames agree with the setters on shared parts
    assert cat_list("nakusalañca naabyākatañca") == B5.neg_cats_vi("nakusalañca naabyākatañca")
    assert cat_list("akusalo ca abyākato ca") == S.cats_vi(["akusala", "abyākata"])
    assert frame("nakusalaṃ", "paṭicca", "akusalo", "hetupaccayā") == \
        "Tùy thuộc vào hiện tượng không phải loại thiện mà hiện tượng bất thiện sinh khởi do điều kiện gốc rễ"
    assert frame("nakusalaṃ", "paccayā", "kusalo", "hetupaccayā") == \
        "Lấy hiện tượng không phải loại thiện làm điều kiện mà hiện tượng thiện sinh khởi do điều kiện gốc rễ"
    assert panha("nakusalo", "akusalassa ca abyākatassa ca", "hetu") == (
        "hiện tượng không phải loại thiện làm điều kiện bằng điều kiện gốc rễ cho hiện tượng bất thiện "
        "và hiện tượng không xác định về mặt đạo đức")
    # a single-object pañhā line equals family B's own rendering
    assert cap(panha("kusalo", "akusalassa", "hetu")) == \
        B.gives_sentence("Kusalo dhammo akusalassa dhammassa hetupaccayena paccayo")
    # count lines equal 5-03's where 5-03 parses them
    assert B.count_line("Hetuyā tīṇi.") == B5.count_line("Hetuyā tīṇi.")
    t = "Nahetuyā cha, naārammaṇe cha…pe… novigate cha."         # family A count line (negated cases)
    assert B.count_line(t) == A.translate_count_line(t), t
    assert cap(CASES.format(n=S.NUMW["tīṇi"])) + "." == B5.sentence("Tīṇi.")
    if M9 is not None:                                # the mirror division reads the same on the shared parts
        assert M9.DIVISION == DIVISION.replace("chiều nghịch rồi thuận", "chiều thuận rồi nghịch")
        for ph in ("nakusalañca naabyākatañca", "akusalo ca abyākato ca", "navipākaṃ", "vipāko",
                   "nevadassanena nabhāvanāya pahātabbo", "naanuppanno ca nauppādī ca"):
            assert M9.nouns(M9.cats(ph)) == cat_list(ph), ph
        for n in ("(Saṃkhittaṃ.)", "(Pañhāvāraṃ vitthāretabbaṃ.)", "(Pañhāvārampi vitthāretabbaṃ.)"):
            assert M9.note(n) == NOTES[n], n


def main():
    S.check_cross_book()
    A.check_cross_book()
    B5.check_cross_book()
    check_cross_book()
    self_checks()
    pali, text = build()
    assert len(text.split("\n")) == len(pali)
    probs = S.check_lines(pali, text, CH)
    for p, v in zip([x for x in pali if x.strip()], [x for x in text.split("\n") if x.strip()]):
        if p.count("…pe…") + p.replace("…pe…", "").count("…") != v.count("…"):
            probs.append(f"ellipsis count differs: {v[:70]!r}")
        if p.count("(") != v.count("(") or p.count(")") != v.count(")"):
            probs.append(f"bracket count differs: {v[:70]!r}")
        if p.count("{") != v.count("[") or "{" in v:
            probs.append(f"editorial note brackets differ: {v[:70]!r}")
        if "hòa lẫn lẫn" in v:
            probs.append(f"«hòa lẫn lẫn»: {v[:70]!r}")
    # identical Pāli sentence = identical Vietnamese
    seen = {}
    for p in pali:
        if not p.strip() or p.startswith("#"):
            continue
        for s in A.split_sents(norm(S.ID_TAIL.sub("", p).strip())):
            if "niṭṭhitaṃ" in s:
                continue
            assert seen.setdefault(s, sentence(s)) == sentence(s), s
    for p in probs:
        print("PROBLEM", p)
    assert not probs, f"{len(probs)} problems"
    S._write(S.OUT_DIR / CH, text)
    segs = len(re.findall(r"\^[0-9A-Za-z-]+\s*$", text, flags=re.M))
    print(f"wrote {CH}: {len(text.splitlines())} lines, {segs} segments; line checks OK"
          f"{'' if M9 is None else ' (build_5-09_vi present)'}")


if __name__ == "__main__":
    main()
