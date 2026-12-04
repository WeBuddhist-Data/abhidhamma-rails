# -*- coding: utf-8 -*-
"""pi-7 Vietnamese zero-shot builder for 5-12-anulomapaccaniya-tikaduka.md (Dhammānulomapaccanīye tikadukapaṭṭhānaṃ).

Anulomapaccanīya division (frames SET by 5-09, extended to pairs by 5-10 and to Dukatika by 5-11): a POSITIVE
combined category is the basis, a NEGATED combined category arises / is conditioned:
    A dhammaṃ paṭicca naB dhammo uppajjati Xpaccayā
        = «Tùy thuộc vào hiện tượng <A> mà hiện tượng <naB> sinh khởi do điều kiện X»
    A dhammaṃ paccayā naB dhammo uppajjati Xpaccayā (family C)
        = «Lấy hiện tượng <A> làm điều kiện mà hiện tượng <naB> sinh khởi do điều kiện X»
    A dhammo naB dhammassa Xpaccayena paccayo
        = whatever build_1-01B_vi's gives() produces (subject / dative registered in B.LEX, as 5-10 / 5-11 / 5-16);
          two members joined by ca … ca on ONE dhammassa = «cho A và B» (family B)
positive combined (Tikaduka, 4-16 / 4-15): «hiện tượng vừa <triplet member> vừa <pair member>» (T.combined_pred:
    a «vừa X vừa Y» pair member merges into one chain); members = pi-1 wording (5-09 triplet forms, 5-10 pair forms)
negated combined (paccanīya Tikaduka, 5-06): F6.neg_comb_noun «hiện tượng vừa không phải loại <T> vừa không phải
    loại <D>», Pāli order; ceva / stacked pairs one chain; negated compound pair member «… cũng không phải loại vừa X
    vừa Y»; «no» = «na»
headings = 4-16 TIKADUKA_HEAD «<Bộ ba về X> với <bộ đôi về Y>» (triplet names 5-03 / 5-11, pair names 5-04 DUKA_X)
notes / counts = 5-09 / 5-10 / 5-11 note table, family B count_items; runs of conditions sharing a count = 4-10.

The lexicon (triplet words, positive and negated pair words) is 5-11's (build_5-11_vi.LEX), copied and extended
here; only the parse order differs (triplet word first). Imports build_sample_vi (S), build_5-11_vi (X, and through
it 5-10, 5-09, 5-05, 1-01A/B/C, 5-03, 5-04, 5-02, 4-10, 4-15, 4-16 …) and build_5-06_vi (F6). Their tables are
extended in memory only; no other file changes. Importing writes nothing; run
    python -I -X utf8 -B build_5-12_vi.py            builds the chapter
    python -I -X utf8 -B build_5-12_vi.py --debug    prints the lines no rule covers (writes nothing)
"""
import importlib
import re
import sys
import unicodedata

HERE = r"D:\Work\OpenPecha\abhidhamma-rails\0-INBOX\temp\pipeline\pi-7-vi-ai"
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import build_sample_vi as S  # noqa: E402

X = importlib.import_module("build_5-11_vi")      # anulomapaccanīya Dukatika (5-09 / 5-10 frames, lexicon)
Y, Z, A, B, C, N, D = X.Y, X.Z, X.A, X.B, X.C, X.N, X.D
N4, P2, F5 = X.N4, X.P2, X.F5
T = importlib.import_module("build_4-16_vi")      # Tikaduka setter (combined_pred, TIKADUKA_HEAD)
Q15 = importlib.import_module("build_4-15_vi")    # anuloma Tikaduka hetuduka (headings, B.LEX subjects)
F6 = importlib.import_module("build_5-06_vi")     # paccanīya Tikaduka (negated combined noun)
B_STRICT = importlib.import_module("build_1-01B_vi")
assert B is B_STRICT and Y.T is T and F6.T is T

CH = "5-12-anulomapaccaniya-tikaduka.md"
cap, low, join_and = S.cap, S.low, S.join_and

# ================================================================ division heading and closing (5-09 pattern)
MODE = "Dhammānulomapaccanīye"
DIVISION = S.PATTHANA_IN_MODE.format(p=S.PATTHANA["tikaduka"], m=low(S.DHAMMA_MODE[MODE]))
assert DIVISION == "Các quan hệ điều kiện theo bộ ba với bộ đôi trong chiều thuận rồi nghịch theo hiện tượng"
CLOSE = Z.CLOSE                                                    # «{x} đã hoàn tất.»

# ================================================================ lexicon (5-11's, copied and extended)
LEX = {k: list(v) for k, v in X.LEX.items()}


def _add(phrase, entry):
    key = tuple(low(phrase.replace("_", " ")).split())
    if entry not in LEX.setdefault(key, []):
        LEX[key].append(entry)


# positive pair members that close a list item with their own «ca» (5-10 POS; 5-11 left them out)
for _case in ("acc", "nom"):
    for _k, (_vi, _closes) in Y.POS[_case].items():
        if _closes:
            _add(_k, ("P", _case.upper(), _vi))
# negated forms this chapter writes that the 5-04 / 5-10 / 5-11 tables lack
NAKENACI_NA = N.NEG.format(x=T.PAIR["nakenaci viññeyya"])         # na + member b «kenaci naviññeyya»
assert ("N", "NOM", NAKENACI_NA) in LEX[("nanakenaci", "viññeyyo")]
_add("nakenaci naviññeyyo", ("N", "NOM", NAKENACI_NA))             # ^7-66-23 (= nanakenaci viññeyyo)
_add("nano āsavo", ("N", "NOM", N4.NEG_FORM["nanoāsavo"][0]))      # ^7-66-27 / -104 «nano āsavo ca» (word order)
# «no» = «na» in the arising slot (5-06 / 5-11): every «noX» without a negated entry takes «naX»'s
NO_AS_NA = []
for _k in list(LEX):
    _w = _k[0]
    if _w.startswith("no") and not any(e[0] == "N" for e in LEX[_k]):
        _na = ("na" + _w[2:],) + _k[1:]
        for _e in LEX.get(_na, []):
            if _e[0] == "N":
                _add(" ".join(_k), _e)
                NO_AS_NA.append(" ".join(_k))
# na + the pair's own member b written with «no» (^7-66-41 «nanocittasahabhū»; = 5-11 «nanocittasamuṭṭhāno»)
for _k in list(LEX):
    _w = _k[0]
    if _w.startswith("nano") and len(_k) == 1 and not any(e[0] == "N" for e in LEX[_k]):
        for _e in LEX.get((_w[2:],), []):
            if _e[0] == "P" and _e[1] == "NOM":
                _add(_w, ("N", "NOM", N.NEG.format(x=_e[2])))
for _w in ("nanocittasahabhū",):
    if (_w,) not in LEX or not any(e[0] == "N" for e in LEX[(_w,)]):
        _add(_w, ("N", "NOM", N.NEG.format(x=P2.MEM["nocittasahabh"][1])))
MAXW = max(len(k) for k in LEX)
SLIPS = [("naanupannassa", "naanuppannassa")]                      # ^7-66-83 spelling (pp), rendered as meant


def _units(words, i):
    for n in range(1, MAXW + 1):
        for e in LEX.get(tuple(words[i:i + n]), ()):
            yield e, i + n


def _ok_case(e_case, case):
    return e_case in (case, "ANY")


def _parse(words, side, case, lenient, bare):
    """all readings of a list of Tikaduka categories: [[(triplet predicate | None, [pair pieces])], …]
    item = triplet word + pair word(s), then an optional «ca»; bare = fragments (an item may lack one of the two)"""
    memo = {}
    neg = side == "neg"

    def pairs(i):                                                  # pair pieces starting at word i
        res = []
        for e, j in _units(words, i):
            if e[0] == "P" and _ok_case(e[1], case) and (not neg or lenient):
                res.append(([e[2]], j))
            if e[0] == "N" and _ok_case(e[1], case) and (neg or lenient):
                res.append(([e[2]], j))
                for e2, k in _units(words, j):                     # naX ceva naY (ca)
                    if e2[0] != "CEVA":
                        continue
                    for e3, m in _units(words, k):
                        if e3[0] == "N" and _ok_case(e3[1], case):
                            res.append(([e[2], e3[2]], m))
            if e[0] == "H" and _ok_case(e[1], case) and neg:       # stacked: head word + negated second word
                for e2, k in _units(words, j):
                    if e2[0] == "N" and _ok_case(e2[1], case):
                        res.append(([e[2], e2[2]], k))
        return res

    def nxt(k):
        return [k + 1, k] if k < len(words) and words[k] == "ca" else [k]

    def items(i):
        if i == len(words):
            return [[]]
        if i not in memo:
            out = []
            for e, j in _units(words, i):
                if e[0] != "T" or not _ok_case(e[2], case):
                    continue
                if e[1] != neg and not lenient:
                    continue
                for pieces, k in pairs(j):
                    for kk in nxt(k):
                        out += [[(e[3], pieces)] + r for r in items(kk)]
                if bare:
                    for kk in nxt(j):
                        out += [[(e[3], [])] + r for r in items(kk)]
            if bare:
                for pieces, k in pairs(i):
                    for kk in nxt(k):
                        out += [[(None, pieces)] + r for r in items(kk)]
            memo[i] = out
        return memo[i]

    return items(0)


def _noun(side, t, pieces):
    if t is None:
        assert len(pieces) == 1
        return S.CAT_NOUN.format(a=pieces[0])
    if not pieces:
        return S.CAT_NOUN.format(a=t)
    if side == "pos":
        assert len(pieces) == 1, pieces
        return T.COMBINED_NOUN.format(a=T.combined_pred(t, pieces[0]))   # 4-16 (merged chain for «vừa» members)
    return F6.neg_comb_noun([t] + list(pieces))                          # 5-06


AS_WRITTEN = []


def comb_items(text, side, case, bare=False):
    words = low(text.strip()).split()
    modes = [(False, False), (False, True), (True, False), (True, True)] if bare else [(False, False), (True, False)]
    for lenient, bare_mode in modes:
        rs = _parse(words, side, case, lenient, bare_mode)
        if bare_mode:                                              # a fragment is one item, cut short
            rs = [r for r in rs if len(r) == 1]
        res = {tuple(_noun(side, t, p) for t, p in r) for r in rs}
        if res:
            break
    if len(res) != 1:
        raise ValueError(f"{len(res)} readings of {text!r} ({side}, {case})")
    if lenient:
        AS_WRITTEN.append(text)
    return list(res.pop())


def comb_list(text, side, case, bare=False):
    return join_and(comb_items(text, side, case, bare))


# the combined nouns equal the setters'
assert comb_list("Kusalaṃ hetuṃ", "pos", "ACC") == Q15.tikaduka_noun("kusala", "hetu") == \
    "hiện tượng vừa thiện vừa là gốc rễ"
assert comb_list("kusalaṃ hetuñceva sahetukañca", "pos", "ACC") == Q15.tikaduka_noun("kusala", "zhs")
assert comb_list("Kusalaṃ sappaccayaṃ", "pos", "ACC") == T.comb_list("Kusalaṃ sappaccayaṃ", "acc")
assert comb_list("nakusalo nahetu ca naabyākato nahetu ca", "neg", "NOM") == \
    F6.comb_list("nakusalo nahetu ca naabyākato nahetu ca")
assert comb_list("naakusalo nahetu ceva naahetuko ca", "neg", "NOM") == F6.comb_list("naakusalaṃ nahetuñceva naahetukañca")
assert comb_list("nakusalo nahetu nasahetuko", "neg", "NOM") == F6.comb_list("nakusalaṃ nahetuṃ nasahetukaṃ")
assert comb_list("nasanidassanasappaṭigho āsavavippayutto nasāsavo", "neg", "NOM") == \
    F6.comb_list("nasanidassanasappaṭighaṃ āsavavippayuttaṃ nasāsavaṃ")
assert comb_list("naanidassanaappaṭigho nocittasaṃsaṭṭhasamuṭṭhāno", "neg", "NOM") == \
    F6.comb_list("naanidassanaappaṭighaṃ nacittasaṃsaṭṭhasamuṭṭhānaṃ")             # «no» = «na» (5-06)
assert comb_list("nakusalassa nahetussa", "neg", "DAT") == F6.comb_list("nakusalaṃ nahetuṃ")

# ================================================================ headings
TIKA_NAMES = ("Kusala", "Vedanā", "Vipāka", "Upādinna", "Saṃkiliṭṭha", "Vitakka", "Pīti", "Dassana", "Dassanahetu",
              "Ācayagāmi", "Sekkha", "Paritta", "Parittārammaṇa", "Hīna", "Micchattaniyata", "Maggārammaṇa",
              "Uppanna", "Atīta", "Atītārammaṇa", "Ajjhatta", "Ajjhattārammaṇa", "Sanidassana")
_SAME = 0
for _t in TIKA_NAMES:                                              # 5-03 / 5-11 triplet names = 4-15's where it has them
    try:
        _q = Q15.tika_head(_t if _t != "Sanidassana" else "Sanidassanasappaṭigha")
    except ValueError:                                             # short names (Dassanattika …): 5-03 full headings
        continue
    assert X.tika_head(low(_t) + "ttikaṃ") == low(_q), _t
    _SAME += 1
assert _SAME >= 15, _SAME
DUKA_KEY = {"ajjhatta": "Ajjhattika", "cittānuparivatta": "Cittānuparivatti"}   # Pāli short names -> 5-04 keys
CHA_GOCCHAKA_DUKANI = "các bộ đôi trong {g}"                       # chagocchakadukāni (new)


def duka_head(d):
    """the pair part of a Tikaduka heading, lower case"""
    if d == "āsavagocchakaṃ":
        return low(S.translate_heading_text("Āsavagocchakaṃ"))     # «nhóm về ô nhiễm»
    if d == "piṭṭhidukaṃ":
        return low(N4.PITTHI)                                       # «bộ đôi cuối» (pi-1)
    if d == "chagocchakadukāni":
        return CHA_GOCCHAKA_DUKANI.format(g=low(F5.CHA_GOCCHAKA))  # «sáu nhóm» (4-17 / 5-05)
    if d == "upādānādidukāni":
        return F6.DUKA_HEAD["upādānādidukāni"]                      # = 5-06
    m = re.fullmatch(r"(?P<x>\S+?)ādidukāni", d)
    if m:
        x = m["x"] + "a"
        return low(F5._many_duka(DUKA_KEY.get(x, cap(x))))          # «các bộ đôi về … và các mục khác» (5-05)
    m = re.fullmatch(r"(?P<x>\S+?)dukaṃ", d)
    return low(S.DUKA_NAME.format(x=N4.DUKA_X[DUKA_KEY.get(m["x"], cap(m["x"]))]))


def heading(text):
    if text == f"{MODE} tikadukapaṭṭhānaṃ":
        return DIVISION
    m = re.fullmatch(r"(?P<num>\d+(?:-\d+)*\. )(?P<t>.+)", text)    # «1-1.», «22-63-65.»: digits stay
    num, t = (m["num"], m["t"]) if m else ("", text)
    m = re.fullmatch(r"(?P<t>\S+?ttika)-(?P<d>\S+)", t)
    if m:
        return num + T.TIKADUKA_HEAD.format(t=cap(X.tika_head(low(m["t"]) + "ṃ")), d=duka_head(m["d"]))
    if t == "Hetu-ārammaṇapaccayā":
        return num + T.heading(t)                                   # 4-16
    return X.heading(text)


for _h in ("1-1. Kusalattika-hetudukaṃ", "1-2. Kusalattika-sahetukadukaṃ", "1-83. Kusalattika-piṭṭhidukaṃ",
           "1-14-19. Kusalattika-āsavagocchakaṃ"):
    assert heading(_h) == F6.heading(_h), (_h, heading(_h), F6.heading(_h))
assert heading("1-69-82. Kusalattika-upādānādidukāni") == F6.heading("1-69-82. Kusalattika-upādānādidukāni")
assert heading("2-1. Vedanāttika-hetudukaṃ") == Q15.heading("2-1. Vedanāttika-hetudukaṃ")
assert heading("22-1. Sanidassanattika-hetudukaṃ") == "22-1. " + T.TIKADUKA_HEAD.format(
    t=Q15.tika_head("Sanidassanasappaṭigha"), d=low(Q15.HETU_DUKA))
assert heading("1-7. Paṭiccavārādi") == X.heading("1-7. Paṭiccavārādi")

# ================================================================ notes (5-09 clause table, extended in memory)
PADA = X.PADA                                                      # «thuật ngữ …»
WHAT = X.WHAT                                                      # «những gì …»
PANHA, KATABBA = X.PANHA, X.KATABBA                                # «câu hỏi», «nên được làm»


def _duka_ref(key):
    return low(S.DUKA_NAME.format(x=N4.DUKA_X[key]))


POS1 = {k: v for k, v in Z.POS_BASE.items()}                       # triplet members, pi-1 wording
NEW_CLAUSE = {
    # 4-15 (D.CLAUSE): «cả … lẫn … đều nên được trình bày chi tiết giống như mục về sự tùy thuộc»
    "sahajātavārampi…pe… sampayuttavārampi paṭiccavārasadisaṃ vitthāretabbaṃ":
        D.CLAUSE["sahajātavārampi…pe… sampayuttavārampi paṭiccavārasadisaṃ vitthāretabbaṃ"],
    # Xdukasadisaṃ = «giống như bộ đôi về …» (4-16 sappaccayadukasadisaṃ; Lokiya = pi-2 «bộ đôi về thế gian»)
    "sahetukadukasadisaṃ": f"giống như {_duka_ref('Sahetuka')}",
    "lokiyadukasadisaṃ": f"giống như {_duka_ref('Lokiya')}",
    "saṃkhittaṃ, cittadukasadisaṃ": f"{low(A.SAMKHITTA[:-1])}, giống như {_duka_ref('Citta')}",
    # «Ete saṃkhittā» = «Những phần này đã được tóm lược»; dukattayaṃ «ba bộ đôi» (new)
    "ete saṃkhittā, dukattayaṃ cittadukasadisaṃ":
        f"những phần này {low(A.SAMKHITTA[:-1])}, ba bộ đôi giống như {_duka_ref('Citta')}",
    # Akusalaṃ / abyākataṃ: the triplet member named alone = «thuật ngữ …» (5-11 «Akusalaṃ kusalasadisaṃ»)
    "akusalaṃ tīṇi kātabbaṃ, abyākataṃ tīṇi kātabbaṃ":
        f"với {PADA(S.CAT['akusala'])}, {S.NUMW['tīṇi']} trường hợp {KATABBA}; "
        f"với {PADA(S.CAT['abyākata'])}, {S.NUMW['tīṇi']} trường hợp {KATABBA}",
    # pair members as a reference = «phần về những gì …» (harmonise 2026-11-27: was «thuật ngữ …»; = the mirror 5-18
    # «(Saṅkhataṃ sappaccayasadisaṃ.)», 5-10 / 5-14 / 5-20, 4-10 REF_CAT)
    "asaṅkhataṃ appaccayasadisaṃ":
        f"phần về những gì {P2.MEM['asaṅkhat'][1]} giống như phần về những gì {P2.MEM['appaccay'][1]}",
    "cha pañhā kātabbā": f"{S.NUMW['cha']} {PANHA} {KATABBA}",       # = 5-11 «Nava pañhā kātabbā»
    "sabbattha ekavīsa": F6.SABBATTHA_N.format(n=S.NUMW["ekavīsa"]),  # = 5-04 / 5-10 «(Sabbattha nava.)»
    "etena upāyena kenaci naviññeyye ekūnavīsati pañhā kātabbā":
        f"{F5.UPAYA}, trong {PADA(T.PAIR['nakenaci viññeyya'])}, {S.NUMW['ekūnavīsati']} {PANHA} {KATABBA}",
}
for _k, _v in NEW_CLAUSE.items():
    assert Z.NOTE_CLAUSE.get(_k, _v) == _v, _k
Z.NOTE_CLAUSE.update(NEW_CLAUSE)
COUNTED_KEY = ("(Yathā kusalattike pañhāvārassa anulomampi paccanīyampi anulomapaccanīyampi paccanīyānulomampi "
               "gaṇitaṃ evaṃ gaṇetabbaṃ.)")                       # 5-03; here with a comma before «evaṃ» (= 5-16)
NOTE_EXACT = {COUNTED_KEY.replace("gaṇitaṃ evaṃ", "gaṇitaṃ, evaṃ"): N.NOTES[COUNTED_KEY]}


def note(s):
    s = s.strip()
    if s in NOTE_EXACT:
        return NOTE_EXACT[s]
    return Z.note(s)


assert note("(Sahajātavārampi…pe… sampayuttavārampi paṭiccavārasadisaṃ.)") == "(" + T.SAHAJATA_ADI + ".)"

# ================================================================ special sentences (counts named by a category)
CASES = N.CASES                                                    # «{n} trường hợp»
CASE_WORDS = {"ekaṃ", "dve", "tīṇi", "cattāri", "pañca", "cha", "satta", "nava"}
ONLY = "chỉ có {n}"                                                # Nyeva (5-11 ONLY_N)
WITH = "Với {x}, {c}."                                             # instrumental «Xena N» (new)
HAS = "{x} có {c}."                                                # «Abyākato ekaṃ.» (5-11 EXACT pattern)
IN_PADA = "Trong {x} có {c}."                                      # locative «Xe N» (4-10 «(Xmūlake N)» pattern)


def _cases(n):
    return CASES.format(n=S.NUMW[n])


EXACT = {
    "Akusalena tīṇiyeva.": WITH.format(x=comb_list("akusalaṃ", "pos", "ACC", True), c=ONLY.format(n=_cases("tīṇi"))),
    "Abyākatena tīṇiyeva.": WITH.format(x=comb_list("abyākataṃ", "pos", "ACC", True),
                                         c=ONLY.format(n=_cases("tīṇi"))),
    "Abyākatāni tīṇi.": HAS.format(x=cap(S.CAT_PL.format(a=S.CAT["abyākata"])), c=_cases("tīṇi")),
    "Acetasikāni nava.": HAS.format(x=cap(S.CAT_PL.format(a=P2.MEM["acetasik"][1])), c=_cases("nava")),
    "Cittavippayutte tīṇi.": IN_PADA.format(x=PADA(P2.MEM["cittavippayutt"][1]), c=_cases("tīṇi")),
}
for _t in ("Kusalaṃ", "Akusalaṃ", "Abyākataṃ"):                    # ^7-66-19 «Kusalaṃ appaṭighena tīṇi.»
    EXACT[f"{_t} appaṭighena tīṇi."] = WITH.format(x=comb_list(f"{_t} appaṭighaṃ", "pos", "ACC"), c=_cases("tīṇi"))
for _t in ("Kusalaṃ", "Akusalaṃ"):                                 # «Kusalaṃ appaṭighañca abyākataṃ appaṭighañca tīṇi.»
    _x = f"{_t} appaṭighañca abyākataṃ appaṭighañca"
    EXACT[f"{_x} tīṇi."] = HAS.format(x=cap(comb_list(_x, "pos", "ACC")), c=_cases("tīṇi"))

# ================================================================ sentences
FRAME_RE = re.compile(r"(?P<a>.+?) dhammaṃ (?P<v>paṭicca|paccayā) (?P<b>.+?)(?: dhammo| dhammā) "
                      r"(?:uppajjati|uppajjanti) (?P<c>\S+paccayā)")
HEAD_RE = re.compile(r"(?P<a>.+?) dhammaṃ (?P<v>paṭicca|paccayā) (?P<b>.+?)(?: dhammo| dhammā)?")
FRAG_RE = re.compile(r"(?P<a>.+?) dhammaṃ paṭicca(?: (?P<n>\S+))?")
TAIL_RE = re.compile(r"(?P<b>.+?)(?: dhammo| dhammā) (?:uppajjati|uppajjanti) (?P<c>\S+paccayā)")
BAREB_RE = re.compile(r"(?P<b>.+?)(?: dhammo| dhammā)")
PANHA_RE = X.PANHA_RE
PANHA_FRAG_RE = re.compile(r"(?P<s>.+?) (?P<sd>dhammo|dhammā) (?P<o>\S+assa(?: \S+assa)*)")
SINH_END = X.SINH_END
PACCAYA_FRAME = X.PACCAYA_FRAME                                    # «Lấy {a} làm điều kiện mà {b} sinh khởi {c}»
VERB_TAIL = " sinh khởi {c}"
assert S.FRAME.endswith(" mà {b}" + VERB_TAIL) and PACCAYA_FRAME.endswith(" mà {b}" + VERB_TAIL)
TPL = {"paṭicca": S.FRAME, "paccayā": PACCAYA_FRAME}
TAIL_TPL = "{b}" + VERB_TAIL                                       # «… mà» part cut off by …pe… (new piece)


def _b(text):
    b = comb_list(text, "neg", "NOM")
    return b + N.BEFORE_VERB if SINH_END.search(b) else b


def frame(m):
    return TPL[m["v"]].format(a=comb_list(m["a"], "pos", "ACC"), b=_b(m["b"]), c=S.parse_abl(m["c"]))


def head(m):
    """«A dhammaṃ paṭicca naB dhammo…pe…» (verb cut off) = «Tùy thuộc vào A mà B…»"""
    tpl = TPL[m["v"]][:-len(VERB_TAIL)]
    return tpl.format(a=comb_list(m["a"], "pos", "ACC"), b=comb_list(m["b"], "neg", "NOM", True))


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


def panha_frag(m):
    """«S dhammo Oassa…pe…» (cut off before «dhammassa … paccayo»): subject and dative only, as written"""
    return comb_list(m["s"], "pos", "NOM") + " " + B.CHO.format(o=comb_list(m["o"], "neg", "DAT"))


def piece(p):
    p = p.strip()
    if p.startswith("("):
        return note(p)
    if low(p) in CASE_WORDS:                                       # «… tīṇi»
        return CASES.format(n=S.NUMW[low(p)])
    m = re.fullmatch(r"(?P<n>\S+) pañhā", p)                       # «…pe… satta pañhā»
    if m and m["n"] in S.NUMW:
        return f"{S.NUMW[m['n']]} {PANHA}"
    m = FRAME_RE.fullmatch(p)
    if m:
        return frame(m)
    if PANHA_RE.fullmatch(p):
        return panha(p)
    if X.is_count(p):                                              # «… hetuyā nava»
        return X.count(p)
    m = FRAG_RE.fullmatch(p)
    if m and (m["n"] is None or low(m["n"]) in CASE_WORDS):        # «A dhammaṃ paṭicca» (… / tīṇi)
        out = S.PATICCA.format(a=comb_list(m["a"], "pos", "ACC"))
        return out + (", " + CASES.format(n=S.NUMW[low(m["n"])]) if m["n"] else "")
    m = HEAD_RE.fullmatch(p)
    if m and " uppajja" not in p:
        return head(m)
    m = TAIL_RE.fullmatch(p)
    if m:
        return TAIL_TPL.format(b=_b(m["b"]), c=S.parse_abl(m["c"]))
    m = PANHA_FRAG_RE.fullmatch(p)
    if m and "paccayo" not in p:
        return panha_frag(m)
    m = BAREB_RE.fullmatch(p)
    if m:
        return comb_list(m["b"], "neg", "NOM", True)
    readings = []                                                  # bare words: negated nominative or basis
    for side, case in (("neg", "NOM"), ("pos", "ACC")):
        try:
            v = comb_list(p, side, case, True)
        except ValueError:
            continue
        readings.append(v if side == "neg" else S.PATICCA.format(a=v))
    if len(readings) != 1:
        raise ValueError(f"unknown piece: {p!r} ({len(readings)} readings)")
    return readings[0]


BRACE_RE = re.compile(r"(?P<a>.+?) (?P<br>\{[^}]*\})(?P<d>\.?)")


def brace(br):
    """editorial query in braces = «[…]» (coordinator rule): «{hetuyā aṭṭha?}»; a query takes the question word
    «phải chăng» (style rule; = 5-15 «[phải chăng trường hợp điều kiện gốc rễ có tám?]», harmonise 2026-11-27)"""
    m = re.fullmatch(r"\{(?P<c>[^?]+)(?P<q>\??)\}", br)
    c = X.count(m["c"])
    if m["q"]:
        c = f"{S.SIYA} {c[:1].lower()}{c[1:]}"
    return f"[{c}{m['q']}]"


def sentence(s):
    s = s.strip()
    if re.fullmatch(r"\(\d+\)", s):
        return s
    if s in X.ONE:
        return X.ONE[s]
    if s in EXACT:
        return EXACT[s]
    if s.endswith(".") and low(s[:-1]) in CASE_WORDS:              # «Tīṇi.» «Pañca.»
        return cap(CASES.format(n=S.NUMW[low(s[:-1])])) + "."
    m = BRACE_RE.fullmatch(s)
    if m:
        out = sentence(m["a"] + m["d"])
        return (out[:-1] + " " + brace(m["br"]) + ".") if m["d"] else out + " " + brace(m["br"])
    if s.startswith("("):
        return note(s)
    m = re.fullmatch(r"(?P<x>.+) niṭṭhitaṃ\.", s)
    if m:
        x = DIVISION if m["x"] == f"{MODE} tikadukapaṭṭhānaṃ" else S.translate_heading_text(m["x"])
        return CLOSE.format(x=x)
    if X.is_count(s):                                              # count line: Hetuyā … / Ārammaṇe …
        body = s[:-1] if s.endswith(".") else s
        out = cap(X.count(body))
        return out if out.endswith("…") else out + ("." if s.endswith(".") else "")
    dot = s.endswith(".")
    body = s[:-1] if dot else s
    trail = body.endswith("…")
    pieces = [x for x in re.split(r"…(?:pe…)?", body) if x.strip()]
    out = cap("… ".join(low(piece(x)) if i else piece(x) for i, x in enumerate(pieces)))
    if trail:
        return out + "…"
    return out + ("." if dot else "")


def body_line(t):
    t = Z.norm(t).strip()
    for a, b in SLIPS:
        t = t.replace(a, b)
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
CROSS_BOOK = [
    ("Các hiện tượng " + P2.MEM["acetasik"][1] + ".", 1), ("Các hiện tượng " + P2.MEM["cittavippayutt"][1] + ".", 1),
    ("Các hiện tượng " + P2.MEM["asaṅkhat"][1] + ".", 1), ("Các hiện tượng " + P2.MEM["appaccay"][1] + ".", 1),
    ("Các hiện tượng không xác định về mặt đạo đức.", 1), ("Bộ đôi về thế gian", 2), ("Nhóm về ô nhiễm", 1),
    ("Nhóm về gốc rễ", 1), ("Bộ đôi cuối", 1), ("đã hoàn tất", 1), ("Tùy thuộc vào", 2)]
MODELS = ("5-11-anulomapaccaniya-dukatika.md", "5-10-anulomapaccaniya-duka.md", "5-09-anulomapaccaniya-tika.md",
          "5-06-paccaniya-tikaduka.md", "4-15-tikaduka-hetuduka.md", "4-16-tikaduka-sappaccayaduka.md",
          "5-18-paccaniyanuloma-tikaduka.md")
# ^7-66-147: since harmonise 2026-11-27 5-03 (and so this note) has 4-15's form «(Như trong bộ ba về thiện, cả … lẫn
# … đã được đếm, nên đếm như vậy.)», so the line is checked against 4-15 like every other (no exemption left)
MODEL_EXEMPT = set()


def check_cross_book():
    texts = {b: "\n".join(p.read_text(encoding="utf-8") for p in sorted(S.RAILS_DIR[b].glob("*.md")))
             for b in {b for _, b in CROSS_BOOK}}
    missing = [(s, b) for s, b in CROSS_BOOK if s not in texts[b]]
    for s, b in missing:
        print(f"CROSS-BOOK MISSING in pi-{b}: {s}")
    assert not missing, f"{len(missing)} cross-book strings not found"
    print(f"5-12 cross-book asserts: {len(CROSS_BOOK)} strings found")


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
        print(f"MODEL DIFF line {i} ({n}):\n  model: {a}\n  5-12:  {b}")
    print(f"lines identical in Pāli with finished chapters: {same}; Vietnamese differs: {len(diff)}")
    return diff


def main():
    if "--debug" in sys.argv:
        build(debug=True)
        print("as written:", sorted(set(AS_WRITTEN)))
        return
    S.check_cross_book()
    N.check_cross_book()
    N4.check_cross_book()
    P2.check_cross_book()
    Z.check_cross_book()
    Y.check_cross_book()
    F5.check_cross_book()
    X.check_cross_book()
    T.check_cross_book()
    F6.check_cross_book()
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
                                "cho cho ", "….", "{", "}")):
            probs.append(f"doubled word / brace: {v[:70]!r}")
    seen = {}
    for p in pali:
        if not p.strip() or p.startswith("#"):
            continue
        t = Z.norm(S.ID_TAIL.sub("", p)).strip()
        for a, b in SLIPS:
            t = t.replace(a, b)
        for s in A.split_sents(t):
            v = sentence(s)
            if seen.setdefault(s, v) != v:
                probs.append(f"same Pāli sentence, different Vietnamese: {s[:60]!r}")
    diff = check_model(pali, out_lines)
    for p in probs:
        print("PROBLEM", p)
    print("as written (lenient readings):", sorted(set(AS_WRITTEN)))
    assert not probs, f"{len(probs)} problems"
    assert not diff, f"{len(diff)} model differences"
    assert len(out_lines) == len(pali), "line count differs"
    S._write(S.OUT_DIR / CH, text)
    segs = len(re.findall(r"\^[0-9A-Za-z-]+\s*$", text, flags=re.M))
    print(f"wrote {CH}: {len(out_lines)} lines, {segs} segments; line checks OK")


if __name__ == "__main__":
    main()
