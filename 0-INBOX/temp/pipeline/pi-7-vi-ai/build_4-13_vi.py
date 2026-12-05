# -*- coding: utf-8 -*-
"""pi-7 Vietnamese zero-shot builder for 4-13-dukatika-dassanenapahatabbaduka.md (the Piṭṭhiduka pairs 83 … 100 of
the matrix with the Kusalattika; closes with Piṭṭhidukakusalattikaṃ niṭṭhitaṃ).

Imports build_sample_vi (S), family A (build_1-01A_vi: frames, distributions, notes), family B (build_1-01B_vi: pañhā
frame «A làm điều kiện bằng điều kiện X cho B», labels, count lines compared at build time), family C
(build_1-01C_vi: mode words), the Dukatika setter (build_4-10_vi: «hiện tượng vừa <pair member> vừa <triplet
member>», headings, notes, count lines with runs) and the finished Dukatika chapters 4-05 (imports 4-02 / 4-07),
4-06 and 4-12, whose clause tables (D.CLAUSE) and distribution phrases (A.X_NP / A.Y_NP) are extended on import.
Nothing in their files changes. Pair members = pi-1 wording (matrix ^1-M2-83 … ^1-M2-100 after «Các hiện tượng »;
= 4-20 PAIR and 5-04); pair headings = 5-04 DUKA_X; two members on one dhammassa «cho A và B» (= 1-01-B / 4-05).

Importing this module writes nothing; run
    python -I -X utf8 -B build_4-13_vi.py            builds the chapter
    python -I -X utf8 -B build_4-13_vi.py --debug    prints the lines no rule covers (writes nothing)
"""
import importlib
import pathlib
import re
import sys
import unicodedata

HERE = pathlib.Path(r"D:\Work\OpenPecha\abhidhamma-rails\0-INBOX\temp\pipeline\pi-7-vi-ai")
sys.path.insert(0, str(HERE))
import build_sample_vi as S  # noqa: E402

A = importlib.import_module("build_1-01A_vi")
B = importlib.import_module("build_1-01B_vi")
C = importlib.import_module("build_1-01C_vi")
D = importlib.import_module("build_4-10_vi")
Q5 = importlib.import_module("build_4-05_vi")          # imports 4-02 / 4-07 (D.CLAUSE extensions)
Q6 = importlib.import_module("build_4-06_vi")          # D.CLAUSE, vicikicchā distribution phrases
Q12 = importlib.import_module("build_4-12_vi")         # lokiyaduka… notes
G = importlib.import_module("build_4-07_vi")           # case forms: form(), pair_variants(), tri_variants()
CH = "4-13-dukatika-dassanenapahatabbaduka.md"
cap, low, join_and = S.cap, S.low, S.join_and

# ================================================================ categories
TRI = dict(S.CAT)                                     # kusala / akusala / abyākata (pi-1 ^1-M1-1)
PAIR = {   # pi-1 matrix after «Các hiện tượng » (= 4-20 PAIR, 5-04); {E} marks the a-stem case ending
    "dassanena pahātabba{E}": "cần dứt bỏ bằng sự thấy chân lý",                       # ^1-M2-83 (a)
    "nadassanena pahātabba{E}": "không cần dứt bỏ bằng sự thấy chân lý",               # ^1-M2-83 (b)
    "bhāvanāya pahātabba{E}": "cần dứt bỏ bằng sự tu tập",                             # ^1-M2-84 (a)
    "nabhāvanāya pahātabba{E}": "không cần dứt bỏ bằng sự tu tập",                     # ^1-M2-84 (b)
    "dassanena pahātabbahetuka{E}": "có gốc rễ cần dứt bỏ bằng sự thấy chân lý",       # ^1-M2-85 (a)
    "nadassanena pahātabbahetuka{E}": "không có gốc rễ nào cần dứt bỏ bằng sự thấy chân lý",   # ^1-M2-85 (b)
    "bhāvanāya pahātabbahetuka{E}": "có gốc rễ cần dứt bỏ bằng sự tu tập",             # ^1-M2-86 (a)
    "nabhāvanāya pahātabbahetuka{E}": "không có gốc rễ nào cần dứt bỏ bằng sự tu tập",  # ^1-M2-86 (b)
    "savitakka{E}": "có sự hướng tâm", "avitakka{E}": "không có sự hướng tâm",           # ^1-M2-87
    "savicāra{E}": "có sự duy trì tâm", "avicāra{E}": "không có sự duy trì tâm",         # ^1-M2-88
    "sappītika{E}": "có sự hân hoan", "appītika{E}": "không có sự hân hoan",             # ^1-M2-89
    "pītisahagata{E}": "có sự hân hoan đi kèm", "napītisahagata{E}": "không có sự hân hoan đi kèm",   # ^1-M2-90
    "sukhasahagata{E}": "có hạnh phúc đi kèm", "nasukhasahagata{E}": "không có hạnh phúc đi kèm",     # ^1-M2-91
    "upekkhāsahagata{E}": "có sự bình thản đi kèm",                                     # ^1-M2-92 (a)
    "naupekkhāsahagata{E}": "không có sự bình thản đi kèm",                             # ^1-M2-92 (b)
    "kāmāvacara{E}": "thuộc cõi dục lạc", "nakāmāvacara{E}": "không thuộc cõi dục lạc",   # ^1-M2-93
    "rūpāvacara{E}": "thuộc cõi hình sắc", "narūpāvacara{E}": "không thuộc cõi hình sắc",  # ^1-M2-94
    "arūpāvacara{E}": "thuộc cõi không hình sắc",                                       # ^1-M2-95 (a)
    "naarūpāvacara{E}": "không thuộc cõi không hình sắc",                               # ^1-M2-95 (b)
    "pariyāpanna{E}": "nằm trong các cõi tồn tại",                                      # ^1-M2-96 (a)
    "apariyāpanna{E}": "không nằm trong các cõi tồn tại",                               # ^1-M2-96 (b)
    "niyyānika{E}": "dẫn đến giải thoát", "aniyyānika{E}": "không dẫn đến giải thoát",   # ^1-M2-97
    "niyata{E}": "cố định", "aniyata{E}": "không cố định",                              # ^1-M2-98
    "sauttara{E}": "còn có điều cao hơn", "anuttara{E}": "không có điều gì cao hơn",     # ^1-M2-99 (= 5-04)
    "saraṇa{E}": "có xung đột", "araṇa{E}": "không có xung đột",                        # ^1-M2-100 (= 5-04)
}


def pv(stem):
    return PAIR[stem + "{E}"]


ITEMS = {"acc": {}, "nom": {}, "gen": {}}             # Pāli item -> Vietnamese noun phrase
for _case in ITEMS:
    for _t, _tv in TRI.items():
        for _p, _pv in PAIR.items():
            _noun = D.dukatika_noun(_pv, _tv)
            for _pf in G.pair_variants(_p, _case):
                for _tf in G.tri_variants(_t, _case):
                    _k = f"{_pf} {_tf}"
                    assert ITEMS[_case].get(_k, _noun) == _noun, _k
                    ITEMS[_case][_k] = _noun
# ^7-47-59 «Upekkhāsahagatañca naupekkhāsahagatañca dhammaṃ paṭicca …»: the pair members alone, without the
# triplet word (as written): «hiện tượng có sự bình thản đi kèm và hiện tượng không có sự bình thản đi kèm»
for _p, _pv in PAIR.items():
    ITEMS["acc"].setdefault(G.form(_p, "acc")[:-1] + "ñca", D.COMBINED_NOUN.format(a=_pv))
_KEYS = {c: sorted(ITEMS[c], key=len, reverse=True) for c in ITEMS}


def _items(text, case):
    rest, out = low(text.strip()), []
    while rest:
        for k in _KEYS[case]:
            if rest == k or rest.startswith(k + " "):
                out.append(ITEMS[case][k])
                rest = rest[len(k):].strip()
                break
        else:
            raise ValueError(f"unknown combined category ({case}): {rest!r} in {text!r}")
    return out


def comb_list(text, case):
    return join_and(_items(text, case))


def dat_list(text):
    """members on one dhammassa (family B / 4-05): «cho A và B» (= build_1-01B_vi; harmonise 2026-11-27)"""
    return B.CHO.format(o=join_and(_items(text, "gen")))


# ================================================================ headings
KUSALATTIKA = S.translate_heading_text("Kusalattikaṃ")      # «Bộ ba về thiện»
DUKA_X = {   # «Bộ đôi về …» (= 5-04 DUKA_X / 4-20 DUKA_X: «những gì <pi-1 (a) member>»)
    "Dassanenapahātabba": "những gì " + pv("dassanena pahātabba"),
    "Bhāvanāyapahātabba": "những gì " + pv("bhāvanāya pahātabba"),
    "Dassanenapahātabbahetuka": "những gì " + pv("dassanena pahātabbahetuka"),
    "Bhāvanāyapahātabbahetuka": "những gì " + pv("bhāvanāya pahātabbahetuka"),
    "Savitakka": "những gì " + pv("savitakka"), "Savicāra": "những gì " + pv("savicāra"),
    "Sappītika": "những gì " + pv("sappītika"), "Pītisahagata": "những gì " + pv("pītisahagata"),
    "Sukhasahagata": "những gì " + pv("sukhasahagata"), "Upekkhāsahagata": "những gì " + pv("upekkhāsahagata"),
    "Kāmāvacara": "những gì " + pv("kāmāvacara"), "Rūpāvacara": "những gì " + pv("rūpāvacara"),
    "Arūpāvacara": "những gì " + pv("arūpāvacara"), "Pariyāpanna": "những gì " + pv("pariyāpanna"),
    "Niyyānika": "những gì " + pv("niyyānika"), "Niyata": "những gì " + pv("niyata"),
    "Sauttara": "những gì " + pv("sauttara"), "Saraṇa": "những gì " + pv("saraṇa"),
}
PITTHI = "Bộ đôi cuối"                                # Piṭṭhidukaṃ (pi-1; = 5-04 / 5-06)


def duka_name(d):
    return S.DUKA_NAME.format(x=DUKA_X[d])


def dukatika_head(d):
    return D.DUKATIKA_HEAD.format(d=duka_name(d), t=low(KUSALATTIKA))


def heading(text):
    if text.startswith("*") and text.endswith("*"):
        return "*" + heading(text[1:-1]) + "*"
    m = re.fullmatch(r"(?P<num>\d+(?:-\d+)+\. )(?P<t>.+)", text)       # «83-1. …», «90-91-1. …»: digits stay
    if m:
        return m["num"] + heading(m["t"])
    m = re.fullmatch(r"(?P<d>\S+?)ādiduka-kusalattikaṃ", text)         # Pītisahagatādiduka (pītisahagat-ādi)
    if m and m["d"] + "a" in DUKA_X:
        d = cap("các " + low(S.ADI.format(x=duka_name(m["d"] + "a"))))   # = 4-20 «các bộ đôi về … và các mục khác»
        return D.DUKATIKA_HEAD.format(d=d, t=low(KUSALATTIKA))
    m = re.fullmatch(r"(?P<d>\S+?)duka-kusalattikaṃ", text)
    if m and m["d"] in DUKA_X:
        return dukatika_head(m["d"])
    return D.heading(text)


CLOSE_X = {"Piṭṭhidukakusalattikaṃ niṭṭhitaṃ.":
           D.CLOSE.format(x=D.DUKATIKA_HEAD.format(d=PITTHI, t=low(KUSALATTIKA)))}

# ================================================================ notes (extend 4-10's clause table at run time)
VITTH = D.VITTHARETABBA                               # «nên được trình bày chi tiết»
EVAM_V = C.VERB_EVAM["vitthāretabbaṃ"]                # «nên được trình bày chi tiết như vậy»
SAMP_IN = Q5.SAMP_IN                                  # «cả trong mục về sự cùng sinh… lẫn trong mục về sự gắn liền»
BOTH_PANHA = Q5.BOTH_PANHA                            # «cả mục về sự cùng sinh… lẫn mục hỏi đáp»
LBL = B.LABELS
SAHA_ADHI, ARAM_ADHI = LBL["sahajātādhipati"], LBL["ārammaṇādhipati"]
PANHA = A.PANHA                                       # «câu hỏi»
TERM = "thuật ngữ {x}"                                # a category named in a note (sample PADA «Thuật ngữ …»)
LOKIYA_DUKA = low(S.DUKA_NAME.format(x="thế gian"))   # pi-2 ^2-18-10-7-0 (= 4-12 / 4-06)
GHATANA_IN = "trong các kết hợp"                      # ghaṭane (family B «Các kết hợp»)
PACCANIYA_IN = "trong " + low(C.MODE["paccanīyaṃ"])   # paccanīye «trong chiều nghịch»
PANHAV_IN = "trong " + D.PANHAV                       # pañhāvāre «trong mục hỏi đáp»
PACC_PANHA_IN = f"trong {low(C.MODE['paccanīyaṃ'])} của {D.PANHAV}"   # paccanīye pañhāvāre (family B EXACT_B)
YATHA_PANHA = f"như {D.PANHAV} trong {D.KUSALA_TIKA}, {EVAM_V}"
UPEKKHA = "sự bình thản"                            # upekkhā (pi-1 member «có sự bình thản đi kèm»)

# a category in the locative inside a note («kāmāvacare ekaṃ», «kusalākusale indriye …») = «ở thuật ngữ X»
LOC = {G.form(k, "acc")[:-2] + "e": v for k, v in PAIR.items()}       # «kāmāvacare», «nadassanena pahātabbe»
LOC.update({
    "dassane": pv("dassanena pahātabba"),             # abbreviated dassanena pahātabbe (as meant; reported)
    "nadassane": pv("nadassanena pahātabba"),
    "naarūpe": pv("naarūpāvacara"),                   # ^7-47-84 abbreviated naarūpāvacare (reported)
    "kusalākusale": S.PADA_X["Kusalākusala"],         # «thiện và bất thiện»
    "kusale": TRI["kusala"], "akusale": TRI["akusala"], "abyākate": TRI["abyākata"],
    "dutiye": "thứ hai",                              # dutiye (5-07 «Thuật ngữ thứ ba»)
})
# «X-mūlakaṃ / -mūlake / -mūle» = «chuỗi khởi đầu bằng hiện tượng X» (4-10 m3)
MULA = {"dassanena pahātabba": pv("dassanena pahātabba"), "dassana": pv("dassanena pahātabba"),
        "arūpāvacara": pv("arūpāvacara")}
PREFIX = [("paccanīye pañhāvāre", PACC_PANHA_IN), ("paccanīye", PACCANIYA_IN), ("pañhāvāre", PANHAV_IN)]
NUMS = set(S.NUMW)


def chain_of(x):
    return low(S.CHAIN_FROM.format(c=D.COMBINED_NOUN.format(a=MULA[x])))


def term(loc):
    return TERM.format(x=LOC[loc])


def _ref(x):
    """reference inside «…sadisaṃ»: Xduka[T] (pair keys of this chapter, spaces dropped), lokiya…, kusala…"""
    m = re.fullmatch(r"(?P<d>.+?)duka(?P<t>kusala|akusala|abyākata)?", x.replace(" ", ""))
    if m:
        d = next((k for k in DUKA_X if low(k) == m["d"]), None)
        dn = low(duka_name(d)) if d else (LOKIYA_DUKA if m["d"] == "lokiya" else None)
        if dn:
            return f"{TERM.format(x=S.CAT[m['t']])} của {dn}" if m["t"] else dn
    if x in TRI:
        return TERM.format(x=TRI[x])
    raise ValueError(f"unknown reference: {x!r}")


def count_rest(r):
    """«nahetuyā nava…pe… najhāne cha» / «indriye jhāne cha» -> 4-10 count line, lower-case start"""
    v = D.translate_count_line(r)
    return low(v[:1]) + v[1:]


def extra_clause(key):
    """the note clauses new in this chapter (lower-case key, no final dot)"""
    pre = []
    for p, v in PREFIX:
        if key.startswith(p + " "):
            pre.append(v)
            key = key[len(p) + 1:]
            break
    m = re.fullmatch(r"(?P<a>\S+) dhammaṃ paṭicca…pe… (?P<r>.+)", key)
    if m and not pre and m["a"][:-1] in TRI:          # «Akusalaṃ dhammaṃ paṭicca…pe… paccanīye nahetuyā ekaṃ»
        return S.PATICCA.format(a=D.COMBINED_NOUN.format(a=TRI[m["a"][:-1]])) + "… " + extra_clause(m["r"])
    m = re.fullmatch(r"(?P<l>\S+) (?P<n>\S+)", key)
    if m and m["l"] in LOC and m["n"] in NUMS:        # «kāmāvacare ekaṃ» / «abyākate nava»
        return ", ".join(pre + [f"ở {term(m['l'])} có {S.NUMW[m['n']]}"])
    m = re.fullmatch(r"(?P<l>\S+) (?P<x>(?:ārammaṇādhipati|sahajātādhipati)(?:yeva)?)(?: (?P<y>sahajātādhipati))?",
                     key)
    if m and m["l"] in LOC and not pre:               # «niyate sahajātādhipati», «kāmāvacare sahajātādhipatiyeva»
        x = m["x"]
        lb = ONLY.format(x=LBL[x[:-4]]) if x.endswith("yeva") else "là " + LBL[x]
        if m["y"]:                                    # «dutiye ārammaṇādhipati sahajātādhipati» (comma missing)
            lb += ", " + LBL[m["y"]]
        return f"ở {term(m['l'])} {lb}"
    m = re.fullmatch(r"(?P<l>\S+) (?P<r>.+)", key)
    if m and m["l"] in LOC:                           # «kusalākusale indriye jhāne cha»
        return ", ".join(pre + [f"ở {term(m['l'])}", count_rest(m["r"])])
    if pre:                                           # «paccanīye nahetuyā nava, najhāne cha»
        return ", ".join(pre + [count_rest(key)])
    m = re.fullmatch(r"(?P<x>.+?)(?:mūlakaṃ|mūlake|mūle) (?P<n>\S+)", key)
    if m and m["x"] in MULA and m["n"] in NUMS:
        c = chain_of(m["x"])
        return (f"{c} có " if key.split()[-2].endswith("mūlakaṃ") else f"trong {c} có ") + S.NUMW[m["n"]]
    m = re.fullmatch(r"(?P<x>.+?)sadisaṃ", key)
    if m:
        return f"giống như {_ref(m['x'])}"
    raise ValueError(f"unknown note clause: {key!r}")


NEW_CLAUSE = {
    "sahajātavārepi…pe… sampayuttavārepi sabbattha vitthāretabbaṃ": f"{SAMP_IN}, ở mọi chỗ đều {VITTH}",
    "kātabbā": D.KATABBA,                             # «nên được thực hiện» (4-10)
    # = 4-16 / 4-20 «(Như mục hỏi đáp trong bộ ba về thiện, nên được trình bày chi tiết như vậy.)»
    "yathā kusalattike pañhāvāraṃ, evaṃ vitthāretabbaṃ": YATHA_PANHA,
    "yathā kusalattike pañhāvāraṃ evaṃ vitthāretabbaṃ": YATHA_PANHA,     # comma missing (as meant)
    "ārammaṇādhipati": ARAM_ADHI, "sahajātādhipati": SAHA_ADHI,
    "ekārammaṇādhipati": f"một trường hợp {ARAM_ADHI}",
    "heṭṭhā tīsu sahajātādhipati": f"trong ba trường hợp trước là {SAHA_ADHI}",   # 4-10 «ettha chasu …»
    "cattāri sahajātādhipati": f"có bốn, là {SAHA_ADHI}",                        # 4-12 «majjhe tīṇi …»
    "ghaṭane ekaṃ": f"{GHATANA_IN} có một",
    "kusalampi akusalampi abyākatampi sappītikadukasadisaṃ":
        (f"cả {TERM.format(x=TRI['kusala'])}, {TERM.format(x=TRI['akusala'])} lẫn "
         f"{TERM.format(x=TRI['abyākata'])} đều giống như {low(duka_name('Sappītika'))}"),
    "upekkhāti nānāupekkhā abyākate":
        f"{UPEKKHA} tức là các loại {UPEKKHA} khác nhau ở {TERM.format(x=TRI['abyākata'])}",
    "evaṃ sabbattha akusalaṃ vitthāretabbaṃ": f"ở mọi chỗ, {TERM.format(x=TRI['akusala'])} {EVAM_V}",
    "yathā kāmāvacaradukaabyākatasadisaṃ, ettakāyeva pañhā heṭṭhuparikaṃ parivattanti":
        (f"như {_ref('kāmāvacaradukaabyākata')}, giống như vậy, chỉ có chừng ấy {PANHA} được hoán đổi "
         f"giữa trên và dưới"),
    "sahajātavārampi…pe… pañhāvārampi sabbattha vitthāretabbaṃ lokiyadukaabyākatasadisaṃ":
        f"{BOTH_PANHA}, ở mọi chỗ đều {VITTH} giống như {_ref('lokiyadukaabyākata')}",
}
ONLY = Q5.Q2.ONLY                                     # «chỉ có {x}» (4-02)
NEW_CLAUSE["sahajātādhipatiyeva"] = ONLY.format(x=SAHA_ADHI)
for _k, _v in NEW_CLAUSE.items():
    assert _k not in D.CLAUSE or D.CLAUSE[_k] == _v, (_k, D.CLAUSE[_k], _v)
D.CLAUSE.update(NEW_CLAUSE)
_clause_d = D.clause


def _clause_ext(c):
    """4-10's clause table first; the patterns of this chapter where it has none"""
    try:
        return _clause_d(c)
    except ValueError:
        v = extra_clause(low(c))
        return cap(v) if c[:1].isupper() else v


D.clause = _clause_ext                                # run-time only (D.note_inner reads the module global)

# ================================================================ body sentences
SLIPS = [("kusalaṃ dhamma paṭicca", "kusalaṃ dhammaṃ paṭicca")]     # ^7-47-11 «dhamma» (spelling, as meant)
PANHA_RE = re.compile(r"(?P<s>.+?) (?:dhammo|dhammā) (?P<o>.+?) dhammassa (?P<k>\S+)paccayena paccayo")
FRAG_RE = re.compile(r"(?P<a>.+?) dhammaṃ paṭicca…pe…(?: (?P<n>\S+))?")
SINH_END = re.compile(r"(?:sinh khởi|sinh ra|sinh)$")


def body_sentence(s):
    s = s.strip()
    if re.fullmatch(r"\(\d+\)", s):
        return s
    if s.startswith("("):
        return D.note(s)
    dot = s.endswith(".")
    core = s[:-1] if dot else s
    tail = ""
    m = D.NOTE_TAIL.fullmatch(core)
    if m:                                             # «… hetupaccayā (saṃkhittaṃ)»
        core, tail = m["body"], " (" + D.note_inner(m["n"]) + ")"
    m = FRAG_RE.fullmatch(core)
    if m and (m["n"] is None or m["n"] in S.NUMW):    # «A dhammaṃ paṭicca…pe….» / «… paṭicca…pe… cha (…).»
        out = cap(S.PATICCA.format(a=comb_list(m["a"], "acc"))) + "…"
        if m["n"]:
            out += " " + D.CASES.format(n=S.NUMW[m["n"]])
        return out + tail + ("." if dot and (m["n"] or tail) else "")
    count = ""
    m = re.fullmatch(r"(?P<c>.+)… (?P<n>\S+)", core)
    if m and m["n"] in S.NUMW:                        # «…paccayā… tīṇi» / «…paccayo… tīṇi»
        core, count = m["c"], "… " + D.CASES.format(n=S.NUMW[m["n"]])
    m = re.fullmatch(r"(?P<c>.+paccayā) (?P<n>\S+) pañhā", core)
    if m and m["n"] in S.NUMW:                        # ^7-47-61 «… hetupaccayā nava pañhā»
        core, count = m["c"], f", {S.NUMW[m['n']]} {PANHA}"
    m = D.FRAME_RE.fullmatch(core)
    if m:
        b = comb_list(m["b"], "nom")
        if SINH_END.search(b):
            b += ","
        out = S.FRAME.format(a=comb_list(m["a"], "acc"), b=b, c=A.cond_chain(m["c"]))
        if m["d"]:
            out += " – " + A.distribution(m["d"])     # ^7-47-3 (family A / 4-06 distribution phrases)
    else:
        m = PANHA_RE.fullmatch(core)
        if not m:
            raise ValueError(f"unmatched sentence: {s!r}")
        out = cap(f"{comb_list(m['s'], 'nom')} {B.VERB_GIVES.format(x=S.COND[low(m['k'])])} {dat_list(m['o'])}")
    return out + count + tail + ("." if dot else "")


def body_line(t):
    return " ".join(body_sentence(x) for x in A.split_sents(t.strip()))


COUNT_LINES = []
RUN_LINES = []


def text_line(t):
    t = A.normalize(t)
    t = re.sub(r"(?<=\S) +(…)", r"\1", t)            # «magge cattāri …pe…»: no space before «…» (= 4-02 / 4-05)
    for a, b in SLIPS:
        t = t.replace(a, b)
    if t in CLOSE_X:
        return CLOSE_X[t]
    if "dhammaṃ paṭicca" in t or "paccayena paccayo" in t:
        return body_line(t)
    if t.startswith("(") and t.endswith((")", ").")):
        return D.note(t)
    try:
        v = D.translate_count_line(t)
    except ValueError:
        v = Q5.count_line_run(t)
        RUN_LINES.append((t, v))
    COUNT_LINES.append((t, v))
    return v


def translate_line(line):
    m = S.LINE_RE.match(line)
    h, t, sid = m["h"] or "", m["t"], m["id"] or ""
    if h:
        return h + heading(t) + sid
    return text_line(t) + sid


def build(debug=False):
    COUNT_LINES.clear()
    RUN_LINES.clear()
    lines = S.read_pali(CH).splitlines()
    out, errs = [], []
    for i, x in enumerate(lines, 1):
        if not x.strip():
            out.append("")
            continue
        try:
            out.append(translate_line(x))
        except (ValueError, KeyError, IndexError, TypeError, AttributeError, AssertionError) as e:
            if not debug:
                raise
            errs.append((i, f"{type(e).__name__}: {str(e)[:250]}"))
            out.append("ERR")
    text = "\n".join(out).rstrip("\n") + "\n"
    return lines, unicodedata.normalize("NFC", re.sub(r"\n{3,}", "\n\n", text)), errs


# ================================================================ cross-book asserts (single named files only)
PI1_MATIKA = S.RAILS_DIR[1] / "1-matika.md"           # pi-1 matrix (^1-M1-1, ^1-M2-83 … ^1-M2-100)
CROSS_BOOK = [f"Các hiện tượng {v}." for v in PAIR.values()] + [
    f"Các hiện tượng {v}." for v in TRI.values()] + [PITTHI]
# strings shared with finished pi-7 files (identical Pāli = identical Vietnamese)
PI7 = [
    ("4-20-tikaduka-dassanenapahatabbaduka.md", "các " + low(S.ADI.format(x=duka_name("Pītisahagata")))),
    ("4-12-dukatika-kilesaduka.md", f"Giống như {_ref('lokiyadukaabyākata')}"),
    ("4-20-tikaduka-dassanenapahatabbaduka.md", f"({cap(YATHA_PANHA)}.)"),
    ("4-05-dukatika-asavaduka.md", f"{cap(SAMP_IN)}, ở mọi chỗ đều có {S.NUMW['ekaṃ']}"),
]


def check_cross_book():
    text = PI1_MATIKA.read_text(encoding="utf-8")
    missing = [s for s in CROSS_BOOK if s not in text]
    for s in missing:
        print(f"CROSS-BOOK MISSING in pi-1 1-matika.md: {s}")
    assert not missing, f"{len(missing)} cross-book strings not found"
    miss7 = [(f, s) for f, s in PI7 if s not in (S.OUT_DIR / f).read_text(encoding="utf-8")]
    for f, s in miss7:
        print(f"PI-7 MISSING in {f}: {s}")
    assert not miss7, f"{len(miss7)} pi-7 shared strings not found"
    q504 = (HERE / "build_5-04_vi.py").read_text(encoding="utf-8")
    for k in ("Sauttara", "Saraṇa"):
        assert f'"{k}": "{DUKA_X[k]}"' in q504, k
    for v in PAIR.values():                           # every member = 5-04's Piṭṭhiduka members
        assert f'"a", "{v}")' in q504, v
    print(f"4-13 cross-book asserts: {len(CROSS_BOOK)} pi-1 strings, {len(PI7)} pi-7 strings, 5-04 members found")


def check_family_b():
    diffs, same = [], 0
    for p, v in COUNT_LINES:
        try:
            b = B.count_line(p)
        except (ValueError, KeyError):
            continue
        if b == v:
            same += 1
        else:
            diffs.append((p, v, b))
    for p, v, b in diffs:
        print("FAMILY-B DIFF", p, "\n   ours:", v, "\n   B:   ", b)
    print(f"family-B count lines: {same} identical, {len(COUNT_LINES) - same - len(diffs)} not parsable by B")
    return diffs


MODELS = ("4-02-dukatika-hetuduka.md", "4-03-dukatika-sahetukaduka.md", "4-04-dukatika-hetusampayuttaduka.md",
          "4-05-dukatika-asavaduka.md", "4-06-dukatika-sannojanaduka.md", "4-07-dukatika-ganthaduka.md",
          "4-08-dukatika-nivaranaduka.md", "4-09-dukatika-paramasaduka.md", "4-10-dukatika-sarammanaduka.md",
          "4-11-dukatika-upadanaduka.md", "4-12-dukatika-kilesaduka.md")


def check_model(pali, out_lines):
    """identical Pāli lines (IDs aside) in finished Dukatika chapters must have identical Vietnamese (= 4-05)"""
    strip = lambda x: S.ID_TAIL.sub("", x)            # noqa: E731
    model = {}
    for name in MODELS:
        p = S.OUT_DIR / name
        if not p.exists():
            continue
        mp = S.read_pali(name).split("\n")
        mv = p.read_text(encoding="utf-8").split("\n")
        if len(mp) != len(mv):
            continue
        for a, b in zip(mp, mv):
            if a.strip():
                model.setdefault(strip(a), (name, strip(b)))
    same, diff = 0, []
    for i, (p, v) in enumerate(zip(pali, out_lines), 1):
        if p.strip() and strip(p) in model:
            same += 1
            # 4-11 writes «bộ đôi về những gì thuộc thế gian» in lokiyaduka… notes; the coordinator rule (pi-2
            # heading) is «bộ đôi về thế gian» (= 4-12 / 4-06): that difference is reported, not copied
            mv = model[strip(p)][1].replace("bộ đôi về những gì thuộc thế gian", LOKIYA_DUKA)
            if mv != strip(v):
                diff.append((i, model[strip(p)], strip(v)))
    for i, (n, a), b in diff:
        print(f"MODEL DIFF line {i} ({n}):\n  model: {a}\n  4-13:  {b}")
    print(f"lines identical in Pāli with finished Dukatika chapters: {same}; Vietnamese differs: {len(diff)}")
    return diff


def main():
    debug = "--debug" in sys.argv
    pali, text, errs = build(debug)
    if debug:
        for i, e in errs:
            print(i, e)
        print(len(errs), "errors")
        for p, v in RUN_LINES:
            print("RUN", p, "\n   ->", v)
        return
    S.check_cross_book()
    A.check_cross_book()
    D.check_cross_book()
    check_cross_book()
    assert D.dukatika_noun(pv("savitakka"), TRI["kusala"]) == "hiện tượng vừa có sự hướng tâm vừa thiện"
    out_lines = text.splitlines()
    assert len(out_lines) == len(pali)
    assert all(bool(a.strip()) == bool(b.strip()) for a, b in zip(pali, out_lines))
    fb = check_family_b()
    diff = check_model(pali, out_lines)
    probs = S.check_lines(pali, text, CH)
    for p, v in zip([x for x in pali if x.strip()], [x for x in out_lines if x.strip()]):
        if p.count("…pe…") + p.replace("…pe…", "").count("…") != v.count("…"):
            probs.append(f"ellipsis count differs: {v[:90]!r}")
        if p.count("(") != v.count("(") or p.count(")") != v.count(")"):
            probs.append(f"bracket count differs: {v[:90]!r}")
        if re.search(r"\bsinh sinh|sinh khởi sinh khởi|\blà là\b|hòa lẫn lẫn|…\.", v):
            probs.append(f"doubled word / «….»: {v[:90]!r}")
    for p in probs:
        print("PROBLEM", p)
    print(f"{len(probs)} problems, {len(diff)} model differences, {len(fb)} family-B differences")
    if probs or diff or fb:
        sys.exit(1)
    S._write(S.OUT_DIR / CH, text)
    segs = len(re.findall(r"\^[0-9A-Za-z-]+\s*$", text, flags=re.M))
    print(f"wrote {CH}: {len(out_lines)} lines, {segs} segments; line checks OK")


if __name__ == "__main__":
    main()
