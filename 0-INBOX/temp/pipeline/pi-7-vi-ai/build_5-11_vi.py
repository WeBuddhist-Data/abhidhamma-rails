# -*- coding: utf-8 -*-
"""pi-7 Vietnamese zero-shot builder for 5-11-anulomapaccaniya-dukatika.md (Dhammānulomapaccanīye dukatikapaṭṭhānaṃ).

Anulomapaccanīya division (frames SET by 5-09, extended to pairs by 5-10): a POSITIVE combined category is the basis,
a NEGATED combined category arises / is conditioned:
    A dhammaṃ paṭicca naB dhammo uppajjati Xpaccayā
        = «Tùy thuộc vào hiện tượng <A> mà hiện tượng <naB> sinh khởi do điều kiện X»
    A dhammaṃ paccayā naB dhammo uppajjati Xpaccayā (family C)
        = «Lấy hiện tượng <A> làm điều kiện mà hiện tượng <naB> sinh khởi do điều kiện X»
    A dhammo naB dhammassa Xpaccayena paccayo
        = whatever build_1-01B_vi's gives() produces (subject / dative registered in B.LEX, as 5-10 / 5-16);
          two members joined by ca … ca on ONE dhammassa = «cho A và B» (family B)
positive combined (Dukatika, 4-10 / 4-02): «hiện tượng vừa <pair member> vừa <triplet member>» -> D.dukatika_noun;
    pair members = 5-10 / 5-02 positive side (pi-1 wording, «là» kept; X ceva Y ca, stacked pairs merge into one chain);
    triplet members = pi-1 wording (5-09 / 5-03 tables)
negated combined (paccanīya Dukatika, 5-05): «hiện tượng vừa không phải loại <D> vừa không phải loại <T>»,
    pair member first; ceva / stacked pairs one chain «vừa …, vừa …, vừa …» (stacked head word un-negated, 5-04);
    a negated compound pair member = 5-06 «hiện tượng không phải loại <T> cũng không phải loại vừa X vừa Y»;
    «no» = «na» (5-06) -> F5.dukatika_pred
headings = 4-10 DUKATIKA_HEAD «<Bộ đôi về X> với <bộ ba về Y>» (pair names: coordinator rule, 5-04 DUKA_X)
notes / counts = 5-09 / 5-10 note table, family B count_items; runs of conditions sharing a count = 4-10.

Imports build_sample_vi (S), build_5-10_vi (Y, and through it 5-09, 1-01A/B/C, 5-03, 5-04, 5-02, 4-10, 4-16, 4-02 …)
and build_5-05_vi (F5). Their tables are extended in memory only; no other file changes.
Importing writes nothing; run
    python -I -X utf8 -B build_5-11_vi.py            builds the chapter
    python -I -X utf8 -B build_5-11_vi.py --debug    prints the lines no rule covers (writes nothing)
"""
import importlib
import re
import sys
import unicodedata

HERE = r"D:\Work\OpenPecha\abhidhamma-rails\0-INBOX\temp\pipeline\pi-7-vi-ai"
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import build_sample_vi as S  # noqa: E402

Y = importlib.import_module("build_5-10_vi")      # anulomapaccanīya pairs (5-09 frames extended)
Z, A, B, C, N, D = Y.Z, Y.A, Y.B, Y.C, Y.N, Y.D
N4, P2, G = Y.N4, Y.P2, Y.G
F5 = importlib.import_module("build_5-05_vi")     # negated Dukatika (paccanīya dukatika)
B_STRICT = importlib.import_module("build_1-01B_vi")
assert B is B_STRICT and F5.B1 is B and F5.D is D

CH = "5-11-anulomapaccaniya-dukatika.md"
cap, low, join_and = S.cap, S.low, S.join_and

# ================================================================ division heading and closing (5-09 pattern)
MODE = "Dhammānulomapaccanīye"
DIVISION = S.PATTHANA_IN_MODE.format(p=S.PATTHANA["dukatika"], m=low(S.DHAMMA_MODE[MODE]))
assert DIVISION == "Các quan hệ điều kiện theo bộ đôi với bộ ba trong chiều thuận rồi nghịch theo hiện tượng"
CLOSE = Z.CLOSE                                                    # «{x} đã hoàn tất.»

# ================================================================ lexicon
# word tuple -> list of entries; entries: ("T", neg, case, predicate, closes) triplet word;
# ("P", case, vi) positive pair member (complete, ceva / stacked included); ("N", case, vi) negated pair word;
# ("H", case, vi) the un-negated head word of a stacked pair (5-04 HEAD_FORM); ("CA",) / ("CEVA",)
LEX = {}


def _add(phrase, entry):
    key = tuple(low(phrase.replace("_", " ")).split())
    if entry not in LEX.setdefault(key, []):
        LEX[key].append(entry)


def _case_of(word):
    if re.search(r"(?:assa|issa|ussa|uno|ino)$", word):
        return "DAT"
    if re.search(r"(?:aṃ|iṃ|uṃ)$", word):
        return "ACC"
    return "NOM"


# ---- triplet words: 5-09 FORMS (pi-1 wording; negated = 5-03 «không phải loại <X>»)
for _f, _c in Z.FORMS.items():
    _noun = Z.noun(_c)
    assert _noun.startswith("hiện tượng "), _noun
    _add(_f, ("T", _c[1], _c[2], _noun[len("hiện tượng "):], _f.endswith("ñca")))
assert Z.noun(Z.FORMS["nakusalo"]) == F5.comb_list("nahetu nakusalo").replace("vừa không phải loại gốc rễ vừa ", "")

# ---- positive pair members (5-10 POS = 5-02 MEM, pi-1 wording, «là» kept)
POS_ADD = {   # pair member b of four gocchakas written with «no» (pi-1 «Các hiện tượng không phải là …»)
    "noogh": ("a", "không phải là dòng lũ"), "noyog": ("a", "không phải là ách"),
    "nonīvaraṇ": ("a", "không phải là chướng ngại"), "noupādān": ("a", "không phải là sự bám víu"),
}
assert POS_ADD["noupādān"][1] == F5.F6.NEG_PAIR["nanoupādān"][1]   # 5-06 (pi-1 ^1-M2-69 member b)
for _st, (_cl, _vi) in POS_ADD.items():
    assert _st not in P2.MEM, _st
    for _case in ("acc", "nom"):
        _add(_st + P2.END[_cl][_case][0], ("P", _case.upper(), _vi))
for _case in ("acc", "nom"):
    for _k, (_vi, _closes) in Y.POS[_case].items():
        if not _closes or "ceva" in _k:                            # «hetuñca» (closing) is not a Dukatika pair word
            _add(_k, ("P", _case.upper(), _vi))
for _s1, _c1, _s2, _c2, _j, _vi in Y.CEVA:                         # nominative «X ceva Y ca» / «X ceva na ca Y»
    _e1, _e2 = P2.END[_c1]["nom"], P2.END[_c2]["nom"]
    if _j == "ca":
        _add(f"{_s1}{_e1[2]} {_s2}{_e2[1]}", ("P", "NOM", _vi))
        _add(f"{_s1}{_e1[2]} {_s2}{_e2[0]}", ("P", "NOM", _vi))    # ^7-65-32 «hetu ceva sahetuko kusalo ca» (ca missing)
    else:
        _add(f"{_s1}{_e1[2]} {_j} ca {_s2}{_e2[0]}", ("P", "NOM", _vi))

# ---- negated pair words (5-04 NEG_FORM, with 5-10's additions) and stacked head words
for _f, (_vi, _mark) in N4.NEG_FORM.items():
    if _mark is None:
        _add(_f, ("N", "ANY" if _f.endswith("upādā") else _case_of(_f), _vi))
for _f, (_vi, _mark) in N4.HEAD_FORM.items():
    if _mark is None:
        _add(_f, ("H", _case_of(_f), _vi))
NEG_ALIAS = {   # forms this chapter writes («no» = «na», 5-06; «nana ca X» = na + naX, 5-05)
    "nocittasahabhū": "nacittasahabhū", "nocittānuparivattī": "nacittānuparivattī",
    "nocittasaṃsaṭṭhasamuṭṭhāno": "nacittasaṃsaṭṭhasamuṭṭhāno",
    "nocittasaṃsaṭṭhasamuṭṭhānasahabhū": "nacittasaṃsaṭṭhasamuṭṭhānasahabhū",
    "nocittasaṃsaṭṭhasamuṭṭhānānuparivattī": "nacittasaṃsaṭṭhasamuṭṭhānānuparivatti",
    "nana ca hetussa": "nanahetussa", "nana hetussa": "nanahetussa", "nano ca āsavo": "nanoāsavo",
}
for _a, _b in NEG_ALIAS.items():
    _add(_a, ("N", _case_of(_a.split()[-1]), N4.NEG_FORM[_b][0]))
# ^7-65-52 «nanocittasamuṭṭhāno» (na + the pair's own member b nocittasamuṭṭhāna; the basis is cittasamuṭṭhānaṃ):
# as written, «không phải loại không do tâm sinh ra» (reported)
_add("nanocittasamuṭṭhāno", ("N", "NOM", N.NEG.format(x=P2.MEM["nocittasamuṭṭhān"][1])))
_add("ca", ("CA",))
_add("ceva", ("CEVA",))
MAXW = max(len(k) for k in LEX)


def _units(words, i):
    """(entry, next index) for every lexicon phrase starting at word i"""
    for n in range(1, MAXW + 1):
        for e in LEX.get(tuple(words[i:i + n]), ()):
            yield e, i + n


def _ok_case(e_case, case):
    return e_case in (case, "ANY")


def _parse(words, side, case, lenient):
    """all readings of a list of combined categories: [[(pair pieces, triplet predicate)], …]"""
    memo = {}

    def tri(i, pieces):                                            # the triplet word closing an item
        out = []
        for e, j in _units(words, i):
            if e[0] != "T" or not _ok_case(e[2], case):
                continue
            if e[1] != (side == "neg") and not lenient:
                continue
            closes = e[4]
            if j < len(words) and words[j] == "ca":
                j, closes = j + 1, True
            out += [[((pieces, e[3]), closes)] + r for r in items(j)]
        return out

    def items(i):
        if i == len(words):
            return [[]]
        if i not in memo:
            out = []
            for e, j in _units(words, i):
                if side == "pos" and e[0] == "P" and _ok_case(e[1], case):
                    out += tri(j, [e[2]])
                if side == "neg" and e[0] == "N" and _ok_case(e[1], case):
                    out += tri(j, [e[2]])
                    for e2, k in _units(words, j):                 # X ceva Y (ca)
                        if e2[0] != "CEVA":
                            continue
                        for e3, m in _units(words, k):
                            if e3[0] == "N" and _ok_case(e3[1], case):
                                if m < len(words) and words[m] == "ca":
                                    out += tri(m + 1, [e[2], e3[2]])
                                out += tri(m, [e[2], e3[2]])
                if side == "neg" and e[0] == "H" and _ok_case(e[1], case):   # stacked: head + negated second word
                    for e2, k in _units(words, j):
                        if e2[0] == "N" and _ok_case(e2[1], case):
                            out += tri(k, [e[2], e2[2]])
            memo[i] = out
        return memo[i]

    res = []
    for r in items(0):
        if all(closes for _, closes in r[:-1]):
            res.append([it for it, _ in r])
    return res


def _noun(side, pieces, t):
    if side == "pos":
        assert len(pieces) == 1
        return D.dukatika_noun(pieces[0], t)                       # 4-10 (merged chain for «vừa … vừa …» members)
    return S.CAT_NOUN.format(a=F5.dukatika_pred(list(pieces) + [t]))   # 5-05


AS_WRITTEN = []                                                    # lenient readings (positive triplet word negated slot)


def comb_items(text, side, case):
    words = low(text.strip()).split()
    for lenient in (False, True):
        res = {tuple(_noun(side, p, t) for p, t in r) for r in _parse(words, side, case, lenient)}
        if res:
            break
    if len(res) != 1:
        raise ValueError(f"{len(res)} readings of {text!r} ({side}, {case})")
    if lenient:
        AS_WRITTEN.append(text)
    return list(res.pop())


def comb_list(text, side, case):
    return join_and(comb_items(text, side, case))


assert comb_list("Hetuṃ kusalaṃ", "pos", "ACC") == "hiện tượng vừa là gốc rễ vừa thiện"          # 4-02
assert comb_list("nahetuṃ nakusalaṃ", "neg", "ACC") == F5.comb_list("nahetuṃ nakusalaṃ")         # 5-05
assert comb_list("nahetu nasahetuko nakusalo", "neg", "NOM") == F5.comb_list("nahetuṃ nasahetukaṃ nakusalaṃ")
assert comb_list("nahetussa ceva naahetukassa ca nakusalassa", "neg", "DAT") == \
    F5.comb_list("nahetuñceva naahetukañca nakusalaṃ")
assert comb_list("Hetu ceva sahetuko ca kusalo", "pos", "NOM") == "hiện tượng vừa là gốc rễ, vừa có gốc rễ, vừa thiện"
assert comb_list("nocittasaṃsaṭṭhasamuṭṭhāno nakusalo", "neg", "NOM") == \
    F5.comb_list("nocittasaṃsaṭṭhasamuṭṭhānaṃ nakusalaṃ")

# ================================================================ headings
TIKA_KEEP = {"kusalattikaṃ", "vedanāttikaṃ"}


def tika_head(t):
    """'kusalattikaṃ' / 'dassanattikaṃ' / 'sanidassanattikaṃ' -> «bộ ba về …» (5-03 headings, short names full)"""
    return low(N.heading(cap(t)))


def duka_head(d):
    if d == "Dvigocchakāni":
        return "Hai nhóm"                                          # cf. 5-05 Chagocchakāni «Sáu nhóm» (4-17)
    m = re.fullmatch(r"(?P<x>\S+?)ādidukāni", d)                  # Hetusahetukādidukāni (5-05 _many_duka)
    if m:
        return F5._many_duka(m["x"] + "a")
    m = re.fullmatch(r"(?P<x>\S+?)duka", d)
    return S.DUKA_NAME.format(x=N4.DUKA_X[m["x"]])


assert duka_head("Hetuduka") == F5.DUKA_HEAD["Hetuduka"]
assert duka_head("Nahetusahetukaduka") == F5.DUKA_HEAD["Nahetusahetukaduka"]
assert duka_head("Sappaccayādidukāni") == G.ADI_DUKANI.format(x=low(S.ADI.format(x=S.DUKA_NAME.format(
    x=N4.DUKA_X["Sappaccaya"]))))                                    # = 3-06 / 5-10 «Các bộ đôi về … và các mục khác»
assert tika_head("kusalattikaṃ") == F5.TIKA_HEAD["kusalattikaṃ"]
assert tika_head("sanidassanattikaṃ") == F5.TIKA_HEAD["sanidassanattikaṃ"]


def heading(text):
    if text == f"{MODE} dukatikapaṭṭhānaṃ":
        return DIVISION
    m = re.fullmatch(r"(?P<num>\d+(?:-\d+)*\. )(?P<t>.+)", text)    # «1-1.», «4-5-1.», «100-22.»: digits stay
    num, t = (m["num"], m["t"]) if m else ("", text)
    if t == "Paṭiccavārādi":
        return num + S.ADI.format(x=S.SECTION["Paṭiccavāro"])       # = 5-05 / 4-10
    if t == "Paccanīyuddhāro":
        return num + B.PACCANIYUDDHARA
    m = re.fullmatch(r"(?P<d>\S+?)-(?P<t>\S+ttikaṃ)", t)
    if m:
        return num + D.DUKATIKA_HEAD.format(d=duka_head(m["d"]), t=tika_head(m["t"]))
    return num + A.translate_heading(t)


# ================================================================ notes (5-09 clause table, extended in memory)
PADA = lambda x: low(S.PADA.format(x=x))                           # noqa: E731  «thuật ngữ …»
ABY_PADA = PADA(S.CAT["abyākata"])                                 # = 4-10 _ref('abyākata')
ABY_CHAIN = low(S.CHAIN_FROM.format(c=ABY_PADA))                   # «chuỗi khởi đầu bằng thuật ngữ không xác định …»
PACCAYAVASENA = "theo sự làm điều kiện"                            # paccayavasena (paccaya = «sự làm điều kiện», vāra)
ONLY_N = "chỉ có {n}"                                              # Nyeva (4-02 ONLY «chỉ có …»)
KATABBA = C.KATABBA                                                # «nên được làm» (family C; pañhā kātabbā = 5-09)
PANHA = A.PANHA                                                    # «câu hỏi»
WHAT = "những gì {x}"                                              # = 4-02 WHAT (a member named alone)
assert getattr(Y.Q, "WHAT", WHAT) == WHAT


def _duka_ref(key):
    return low(S.DUKA_NAME.format(x=N4.DUKA_X[key]))


NEW_CLAUSE = {
    "tīṇi": N.CASES.format(n=S.NUMW["tīṇi"]),                      # «(tīṇi)» = «(ba trường hợp)»
    "ekaṃ": N.CASES.format(n=S.NUMW["ekaṃ"]),                      # «(Ekaṃ.)» = «(Một trường hợp.)»
    "cittasamuṭṭhānameva, ārammaṇaṃ natthi":                    # 4-02 WHAT «những gì …»; 5-05 «không có điều kiện …»
        f"{ONLY_N.format(n=WHAT.format(x=P2.MEM['cittasamuṭṭhān'][1]))}, không có {S.cond_name('ārammaṇa')}",
    "etena upāyena nava pañhā kātabbā": f"{F5.UPAYA}, {S.NUMW['nava']} {PANHA} {KATABBA}",
    "nava pañhā kātabbā": f"{S.NUMW['nava']} {PANHA} {KATABBA}",
    "nava pañhā": f"{S.NUMW['nava']} {PANHA}",
    "saṃkhittaṃ, hetuhetusampayuttadukaṃ hetusahetukadukasadisaṃ":
        f"{low(A.SAMKHITTA[:-1])}, {F5.SADISA.format(x=_duka_ref('Hetuhetusampayutta'), y=_duka_ref('Hetusahetuka'))}",
    "āsavaāsavasampayuttadukaṃ āsavasāsavadukasadisaṃ":         # 5-05 SADISA pattern
        F5.SADISA.format(x=_duka_ref("Āsavaāsavasampayutta"), y=_duka_ref("Āsavasāsava")),
    # 4-16 / 5-10 (the Vietnamese already has the comma)
    "yathā kusalattike pañhāvāraṃ, evaṃ vitthāretabbaṃ": Z.NOTE_CLAUSE["yathā kusalattike pañhāvāraṃ evaṃ vitthāretabbaṃ"],
    "saṃkhittaṃ sappaccayasadisaṃ":f"{low(A.SAMKHITTA[:-1])}, giống như phần về {N4.DUKA_X['Sappaccaya']}",
    "akusalaṃ kusalasadisaṃ": f"{PADA(S.CAT['akusala'])} giống như {PADA(S.CAT['kusala'])}",
    "anāgato atītasadiso": f"{PADA(Z.POS_BASE['anāgata'])} giống như {PADA(Z.POS_BASE['atīta'])}",
    "abyākatamūlaṃ tīṇiyeva paccayavasena": f"{ABY_CHAIN} {ONLY_N.format(n=S.NUMW['tīṇi'])}, {PACCAYAVASENA}",
    "abyākatamūlaṃ tīṇiyeva": f"{ABY_CHAIN} {ONLY_N.format(n=S.NUMW['tīṇi'])}",
    "abyākatamūlaṃ ekaṃyeva": f"{ABY_CHAIN} {ONLY_N.format(n=S.NUMW['ekaṃ'])}",
    "abyākatamūlaṃ dve": f"{ABY_CHAIN} có {S.NUMW['dve']}",
    "abyākatamūle dve": f"trong {ABY_CHAIN} có {S.NUMW['dve']}",          # = 4-10 «(Xmūlake N)»
    "abyākatavāre sabbattha paccayavasena gaṇetabbaṃ":         # vāra «mục về …» (sample SECTION)
        f"trong mục về {S.CAT_NOUN.format(a=S.CAT['abyākata'])}, {Z.SABBATTHA} nên đếm {PACCAYAVASENA}",
}
assert NEW_CLAUSE["cittasamuṭṭhānameva, ārammaṇaṃ natthi"].startswith("chỉ có những gì do tâm sinh ra")
for _k, _v in NEW_CLAUSE.items():
    assert Z.NOTE_CLAUSE.get(_k, _v) == _v, _k
Z.NOTE_CLAUSE.update(NEW_CLAUSE)
note = Z.note
assert note("(Sahajātavārampi…pe… nissayavārampi paṭiccavārasadisaṃ.)") == \
    "(Cả mục về sự cùng sinh… lẫn mục về sự nương tựa đều giống như mục về sự tùy thuộc.)"
assert "hòa lẫn và mục về sự gắn liền" in Z.vara_list(
    "sahajātavārampi paccayavārampi nissayavārampi saṃsaṭṭhavārampi sampayuttavārampi paṭiccavārasadisaṃ")

# ================================================================ sentences
FRAME_RE = re.compile(r"(?P<a>.+?)(?: dhammaṃ|(?<=dhammaṃ)) (?P<v>paṭicca|paccayā) (?P<b>.+?)(?: dhammo| dhammā|"
                      r"(?<=dhammo)) (?:uppajjati|uppajjanti) (?P<c>\S+paccayā)")
PANHA_RE = re.compile(r"(?P<s>.+?) (?P<sd>dhammo|dhammā) (?P<o>.+?) dhammassa (?P<k>\S+?)paccayena paccayo(?:, .+)?")
NOTE_TAIL = re.compile(r"(?P<b>.+?) (?P<n>\([^()]+\))")
SINH_END = re.compile(r"\bsinh(?: khởi| ra)?$")                  # comma before the verb (5-03 / 4-18 rule)
PACCAYA_FRAME = C.templates(C.VARA["Paccayavāro"]["rel"])["FRAME"]   # «Lấy {a} làm điều kiện mà {b} sinh khởi {c}»
assert PACCAYA_FRAME == "Lấy {a} làm điều kiện mà {b} sinh khởi {c}"
ONE = Y.ONE                                                        # «Ekaṃ.» = «Một trường hợp.»
CASE_WORDS = {"ekaṃ", "dve", "tīṇi", "cattāri", "nava"}
EXACT = {   # ^7-65-37 «Abyākato ekaṃ.» (the abyākata member has one case)
    "Abyākato ekaṃ.": f"{cap(S.CAT_NOUN.format(a=S.CAT['abyākata']))} có {N.CASES.format(n=S.NUMW['ekaṃ'])}.",
}


def frame(m):
    b = comb_list(m["b"], "neg", "NOM")
    if SINH_END.search(b):
        b += N.BEFORE_VERB
    tpl = S.FRAME if m["v"] == "paṭicca" else PACCAYA_FRAME
    return tpl.format(a=comb_list(m["a"], "pos", "ACC"), b=b, c=S.parse_abl(m["c"]))


def panha(text):
    """register the subject / dative phrases in family B's lexicon, then let B.gives_sentence() render the line"""
    m = PANHA_RE.fullmatch(text)
    s_key = low(f"{m['s']} {m['sd']}")
    o_key = low(f"{m['o']} dhammassa")
    s_vi = comb_list(m["s"], "pos", "NOM")
    o_vi = comb_list(m["o"], "neg", "DAT")                         # «A ca B ca» on one dhammassa -> «A và B»
    for key, entry in ((s_key, ("NOM", s_vi, m["sd"] == "dhammo")), (o_key, ("DAT", o_vi))):
        assert B.LEX.get(key, entry) == entry, (key, B.LEX[key], entry)
        if key not in B.LEX:
            B.LEX[key] = entry
            B.LEX_KEYS[:] = sorted(B.LEX, key=len, reverse=True)
    return B.gives_sentence(text)


def is_count(p):
    w = p.split()[0]
    return bool(B.loc_key(w)) or bool(S.ABL_RE.fullmatch(low(w)))


def count(p):
    """family B count items; a run of conditions sharing one count (B has none) = 4-10 «… và … có N»"""
    try:
        return Y.count(p)
    except ValueError:
        return low(D.translate_count_line(p))


def piece(p):
    p = p.strip()
    if p.startswith("("):
        return note(p)
    m = NOTE_TAIL.fullmatch(p)
    if m and not FRAME_RE.fullmatch(p):                            # «tīṇi (cittasamuṭṭhānameva, …)»
        return piece(m["b"]) + " " + note(m["n"])
    if low(p) in CASE_WORDS:                                       # «… tīṇi»
        return N.CASES.format(n=S.NUMW[low(p)])
    m = FRAME_RE.fullmatch(p)
    if m:
        return frame(m)
    if PANHA_RE.fullmatch(p):
        return panha(p)
    if is_count(p):                                                # «… hetuyā nava»
        return count(p)
    raise ValueError(f"unknown piece: {p!r}")


def sentence(s):
    s = s.strip()
    if re.fullmatch(r"\(\d+\)", s):
        return s
    if s in ONE:
        return ONE[s]
    if s in EXACT:
        return EXACT[s]
    if s.startswith("("):
        return note(s)
    m = re.fullmatch(r"(?P<x>.+) niṭṭhitaṃ\.", s)
    if m:
        x = DIVISION if m["x"] == f"{MODE} dukatikapaṭṭhānaṃ" else S.translate_heading_text(m["x"])
        return CLOSE.format(x=x)
    m = re.fullmatch(r"(?P<b>.+?) (?P<n>\([^()]+\))(?P<d>\.?)", s)
    if m and is_count(s) and not re.fullmatch(r"\(\d+\)", m["n"]):   # «Hetuyā ekaṃ…pe… (saṃkhittaṃ …).»
        return cap(count(m["b"])) + " " + note(m["n"]) + m["d"]
    if is_count(s):                                                # count line: Hetuyā … / Nahetuyā …
        body = s[:-1] if s.endswith(".") else s
        out = cap(count(body))
        return out if out.endswith("…") else out + ("." if s.endswith(".") else "")
    body = s[:-1] if s.endswith(".") else s
    trail = body.endswith("…")
    pieces = [x for x in re.split(r"…(?:pe…)?", body) if x.strip()]
    out = cap("… ".join(low(piece(x)) if i else piece(x) for i, x in enumerate(pieces)))
    return out + ("…" if trail else ".")


def body_line(t):
    t = Z.norm(t).strip()
    return " ".join(sentence(x) for x in A.split_sents(t))


def translate_line(line):
    m = S.LINE_RE.match(line)
    h, t, sid = m["h"] or "", m["t"], m["id"] or ""
    if h:
        return h + heading(t) + sid
    return body_line(t) + sid


def build(debug=False):
    AS_WRITTEN.clear()
    lines = S.read_pali(CH).splitlines()
    out = []
    for i, l in enumerate(lines, 1):
        if not l.strip():
            out.append("")
            continue
        try:
            out.append(translate_line(l))
        except (ValueError, KeyError, AssertionError, AttributeError, TypeError) as e:
            if not debug:
                raise
            print("UNCOVERED", i, repr(e)[:300])
            out.append(l)
    text = "\n".join(out).rstrip("\n") + "\n"
    return lines, unicodedata.normalize("NFC", re.sub(r"\n{3,}", "\n\n", text))


# ================================================================ cross-book asserts
CROSS_BOOK = [("Các hiện tượng " + v + ".", 1) for _, v in POS_ADD.values()] + [
    ("Bộ đôi về thế gian", 2), ("Nhóm về gốc rễ", 1), ("Bộ đôi xen giữa nhỏ", 1), ("Bộ đôi xen giữa lớn", 1),
    ("Nhóm về ô nhiễm", 1), ("Các hiện tượng vừa là gốc rễ vừa có gốc rễ", 1), ("Các hiện tượng có xung đột.", 1),
    ("Các hiện tượng không do tâm sinh ra.", 1), ("đã hoàn tất", 1), ("Tùy thuộc vào", 2)]
MODELS = ("5-10-anulomapaccaniya-duka.md", "5-09-anulomapaccaniya-tika.md", "5-05-paccaniya-dukatika.md",
          "4-02-dukatika-hetuduka.md", "4-10-dukatika-sarammanaduka.md", "4-03-dukatika-sahetukaduka.md",
          "5-17-paccaniyanuloma-dukatika.md")
MODEL_EXEMPT = set()                                               # none needed (6 identical lines, all equal)


def check_cross_book():
    texts = {b: "\n".join(p.read_text(encoding="utf-8") for p in sorted(S.RAILS_DIR[b].glob("*.md")))
             for b in {b for _, b in CROSS_BOOK}}
    missing = [(s, b) for s, b in CROSS_BOOK if s not in texts[b]]
    for s, b in missing:
        print(f"CROSS-BOOK MISSING in pi-{b}: {s}")
    assert not missing, f"{len(missing)} cross-book strings not found"
    print(f"5-11 cross-book asserts: {len(CROSS_BOOK)} strings found")


def check_model(pali, out_lines):
    """lines identical in Pāli (IDs aside) with the named finished chapters must be identical in Vietnamese"""
    strip = lambda s: S.ID_TAIL.sub("", s)                         # noqa: E731
    model = {}
    for name in MODELS:
        pv = S.OUT_DIR / name
        if not pv.exists():
            continue
        try:
            mp = S.read_pali(name).split("\n")
        except (OSError, FileNotFoundError):
            continue
        mv = pv.read_text(encoding="utf-8").split("\n")
        if len(mp) != len(mv):
            continue
        for p, v in zip(mp, mv):
            if p.strip() and not p.startswith("#"):
                model.setdefault(strip(p), (name, strip(v)))
    same, diff = 0, []
    for i, (p, v) in enumerate(zip(pali, out_lines), 1):
        if p.strip() and not p.startswith("#") and strip(p) in model:
            same += 1
            if model[strip(p)][1] != strip(v) and strip(p) not in MODEL_EXEMPT:
                diff.append((i, model[strip(p)], strip(v)))
    for i, (n, a), b in diff:
        print(f"MODEL DIFF line {i} ({n}):\n  model: {a}\n  5-11:  {b}")
    print(f"lines identical in Pāli with finished chapters: {same}; Vietnamese differs: {len(diff)}")
    return diff


def main():
    if "--debug" in sys.argv:
        build(debug=True)
        return
    S.check_cross_book()
    N.check_cross_book()
    N4.check_cross_book()
    P2.check_cross_book()
    Z.check_cross_book()
    Y.check_cross_book()
    F5.check_cross_book()
    check_cross_book()
    pali, text = build()
    out_lines = text.splitlines()
    probs = S.check_lines(pali, text, CH)
    for p, v in zip([l for l in pali if l.strip()], [l for l in out_lines if l.strip()]):
        if p.count("…pe…") + p.replace("…pe…", "").count("…") != v.count("…"):
            probs.append(f"ellipsis count differs: {v[:70]!r}")
        if p.count("(") != v.count("(") or p.count(")") != v.count(")"):
            probs.append(f"bracket count differs: {v[:70]!r}")
        if any(x in v for x in ("sinh khởi sinh khởi", "sinh ra sinh khởi", "hòa lẫn lẫn", " là là ", " vừa vừa ",
                                "cho cho ", "….")):
            probs.append(f"doubled word: {v[:70]!r}")
    # identical Pāli = identical Vietnamese: every Pāli sentence maps to one Vietnamese string
    seen = {}
    for p in pali:
        if not p.strip() or p.startswith("#"):
            continue
        for s in A.split_sents(Z.norm(S.ID_TAIL.sub("", p)).strip()):
            v = sentence(s)
            if seen.setdefault(s, v) != v:
                probs.append(f"same Pāli sentence, different Vietnamese: {s[:60]!r}")
    diff = check_model(pali, out_lines)
    for p in probs:
        print("PROBLEM", p)
    print("as written (positive triplet word in the negated slot):", sorted(set(AS_WRITTEN)))
    assert not probs, f"{len(probs)} problems"
    assert not diff, f"{len(diff)} model differences"
    assert len(out_lines) == len(pali), "line count differs"
    S._write(S.OUT_DIR / CH, text)
    segs = len(re.findall(r"\^[0-9A-Za-z-]+\s*$", text, flags=re.M))
    print(f"wrote {CH}: {len(out_lines)} lines, {segs} segments; line checks OK")


if __name__ == "__main__":
    main()
