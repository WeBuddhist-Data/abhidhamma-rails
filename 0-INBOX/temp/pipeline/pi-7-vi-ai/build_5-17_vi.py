# -*- coding: utf-8 -*-
"""pi-7 Vietnamese zero-shot builder for 5-17-paccaniyanuloma-dukatika.md (Dhammapaccanīyānulome dukatikapaṭṭhānaṃ).

The paccanīyānuloma division frames of 5-15 (build_5-15_vi: REL frames, SINH_END comma rule, CLOSE) extended to
pairs by 5-16 (build_5-16_vi), here with the Dukatika combined categories: a NEGATED pair + triplet member is the
basis, a POSITIVE pair + triplet member arises.
    na<D> na<T> dhammaṃ paccayā / paṭicca <D'> <T'> dhammo uppajjati Xpaccayā
        = «Lấy / Tùy thuộc vào hiện tượng vừa không phải loại <D> vừa không phải loại <T> (làm điều kiện) mà
           hiện tượng vừa <D'> vừa <T'> sinh khởi do điều kiện X»
negated side = 5-05 (build_5-05_vi.comb_list: pair member first, 5-03 / 5-04 negation of each member, three members
               merged into one chain, stacked pairs keep their first word un-negated, «no» = «na»);
positive side = 4-02 / 4-10 (build_4-10_vi.dukatika_noun «hiện tượng vừa <pair member> vừa <triplet member>»), the pair
               members = the pi-1 wording of build_5-02_vi (PHRASE), the triplet members = 5-15 POS_VI (pi-1);
pañhā lines = family B (build_1-01B_vi.gives: «cho A và B» for «A-assa ca B-assa ca dhammassa»), its lexicon extended
               in memory with this chapter's subjects and datives (as 5-16); count lines = family B (count_line),
               runs of conditions sharing a count = 4-10 (translate_count_line);
headings = 5-05 / 5-04 / 5-03 / 4-10 (pair heading «… với …»), 5-16 («Sáu nhóm: …»).
Their tables are extended in memory only; no other file changes.

Importing writes nothing; run
    python -I -X utf8 -B build_5-17_vi.py            builds the chapter
    python -I -X utf8 -B build_5-17_vi.py --debug    prints the lines no rule covers (writes nothing)
"""
import importlib
import re
import sys
import unicodedata

HERE = r"D:\Work\OpenPecha\abhidhamma-rails\0-INBOX\temp\pipeline\pi-7-vi-ai"
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import build_sample_vi as S  # noqa: E402

A = importlib.import_module("build_1-01A_vi")         # family A
B = importlib.import_module("build_1-01B_vi")         # family B (pañhā frame, count lines)
P = importlib.import_module("build_5-15_vi")          # the paccanīyānuloma division setter
M16 = importlib.import_module("build_5-16_vi")        # the same division with pairs (headings, notes)
E5 = importlib.import_module("build_5-05_vi")         # negated Dukatika (paccanīya dukatika)
D = importlib.import_module("build_4-10_vi")          # Dukatika setter (positive combined form, count runs)
N4 = importlib.import_module("build_5-04_vi")         # negated pair members, pair headings
B5 = importlib.import_module("build_5-03_vi")         # negated triplet members, triplet headings, BEFORE_VERB
M2 = M16.M2                                           # build_5-02_vi: positive pair members (pi-1 wording)

CH = "5-17-paccaniyanuloma-dukatika.md"
cap, low, join_and = S.cap, S.low, S.join_and

# ================================================================ division heading and closing (5-15 pattern)
DIV_PALI = "Dhammapaccanīyānulome dukatikapaṭṭhānaṃ"
DIVISION = S.translate_heading_text(DIV_PALI)
CLOSE_DIVISION = P.CLOSE.format(x=DIVISION)
assert DIVISION == P.DIVISION.replace("theo bộ ba", "theo bộ đôi với bộ ba") == \
    "Các quan hệ điều kiện theo bộ đôi với bộ ba trong chiều nghịch rồi thuận theo hiện tượng"

# ================================================================ negated basis (5-05, extended in memory)
NEG_ADD = {}
for _st in ("ogh", "yog", "nīvaraṇ"):                 # 5-16 forms (5-04 rule), here inside the Dukatika chain
    for _e in ("aṃ", "o"):
        NEG_ADD[f"na{_st}{_e}"] = N4.NEG_FORM[f"na{_st}aṃ"][0]
# «no» = «na» before a pair word (5-06 / 5-05 rule): ^7-71-29 «Nocittaṃ», ^7-71-117 «Noupādā»
NEG_ADD["nocittaṃ"] = E5.PAIR_F["nacittaṃ"]
NEG_ADD["noupādā"] = E5.PAIR_F["naupādā"]
# na + pi-1 member «kenaci naviññeyya» (5-04 rule: a negative member keeps its pi-1 wording under the negation)
_KNV = B5.NEG.format(x=N4._drop_la(M2.MEM["kenaci_naviññeyy"][1]))
NEG_ADD["nakenaci naviññeyyaṃ"] = NEG_ADD["nakenaci naviññeyyo"] = _KNV
# ^7-71-88 note «Nasaṅkhataṃ nasappaccayasadisaṃ»: na + pi-1 saṅkhata / sappaccaya (5-03 NEG)
for _f, _st in (("nasaṅkhataṃ", "saṅkhat"), ("nasappaccayaṃ", "sappaccay")):
    NEG_ADD[_f] = E5.PAIR_F.get(_f, B5.NEG.format(x=N4._drop_la(M2.MEM[_st][1])))
for _f, _v in NEG_ADD.items():
    assert E5.PAIR_F.get(_f, _v) == _v, _f
    E5.PAIR_F[_f] = _v
E5._KEYS = sorted(set(E5.TRI_F) | set(E5.PAIR_F) | set(E5.HEAD_F) | {"ca", "ceva"}, key=len, reverse=True)
assert _KNV == "không phải loại không thể được một loại thức nào đó nhận biết"


def neg_items(text):
    return E5.comb_items(text)


def neg_list(text):
    return E5.comb_list(text)


# ================================================================ positive arising (4-10 form, 5-02 pair members)
POS_PAIR = {"nom": {}, "gen": {}}                     # Pāli phrase (lower case) -> pi-1 pair member
for _case in POS_PAIR:
    for _k, (_vi, _closes) in M2.PHRASE[_case].items():
        if not _closes:
            POS_PAIR[_case][_k] = _vi
POS_EXTRA = {
    # ^7-71-20 «sāsavo ceva noāsavo ca» (pi-1 has «sāsavo ceva no ca āsavo»): as written, X ceva Y ca «vừa X vừa Y»
    "sāsavo ceva noāsavo ca": N4.BOTH.format(x=M2.MEM["sāsav"][1], y=M2.MEM["noāsav"][1]),
    # na + a pair word where pi-1 has another form (acetasika, appītika; aniyyānika already negative): as written,
    # the 5-03 / 5-04 negation of the word (reported in notes-5-17.md)
    "nacetasiko": E5.PAIR_F["nacetasikaṃ"],
    "nasappītiko": E5.PAIR_F["nasappītikaṃ"],
    "naaniyyāniko": E5.PAIR_F["naaniyyānikaṃ"],
}
# pi-1 member b of the ogha / yoga / nīvaraṇa / upādāna pairs («no oghā …»): «không phải là <N>» (as noāsava)
NO_MEM = {}
for _st in ("ogh", "yog", "nīvaraṇ", "upādān"):
    _base = M2.MEM[_st][1]
    assert _base.startswith("là ")
    NO_MEM[f"no{_st}o"] = "không phải " + _base
assert M2.MEM["noāsav"][1] == "không phải " + M2.MEM["āsav"][1]
POS_EXTRA.update(NO_MEM)
for _k, _v in POS_EXTRA.items():
    assert _k not in POS_PAIR["nom"], _k
    POS_PAIR["nom"][_k] = _v
TRI_POS = {f: P.POS_VI[k] for f, (k, neg) in P.FORMS.items() if not neg}
TRI_POS["maggādhipati"] = P.POS_VI["maggādhipati"]     # nominative with short i (= 4-02)
TRI_POS["ajjhattabahiddhārammaṇaṃ"] = "có đối tượng ở nơi bản thân và ở bên ngoài bản thân"   # (note only; pi-1)
NEW_CROSS = ["Các hiện tượng có đối tượng ở nơi bản thân và ở bên ngoài bản thân"] + \
    ["Các hiện tượng " + v for v in NO_MEM.values()]


def pos_items(text, case):
    """'hetu kusalo ca nahetu kusalo ca' / 'hetussa ceva sahetukassa kusalassa ca …' -> [«hiện tượng vừa … vừa …», …]
    every item = one pair phrase + one triplet phrase (+ «ca»)"""
    words = M2._norm(text).split()
    table = POS_PAIR[case]
    results = set()

    def rec(i, acc):
        if i == len(words):
            results.add(tuple(acc))
            return
        for j in range(i + 1, len(words) + 1):
            pk = " ".join(words[i:j])
            if pk not in table:
                continue
            for k in range(j + 1, len(words) + 1):
                tk = " ".join(words[j:k])
                if tk not in TRI_POS:
                    continue
                noun = D.dukatika_noun(table[pk], TRI_POS[tk])
                if k < len(words) and words[k] == "ca":
                    rec(k + 1, acc + [noun])
                rec(k, acc + [noun])

    rec(0, [])
    if len(results) != 1:
        raise ValueError(f"{len(results)} readings of {text!r} ({case}): {sorted(results)[:3]}")
    return list(results.pop())


def pos_list(text, case="nom"):
    return join_and(pos_items(text, case))


# ================================================================ frames (5-15 REL templates)
FULL_RE = re.compile(r"(?P<a>.+?) dhammaṃ (?P<r>paṭicca|paccayā) (?P<b>.+?) (?:dhammo|dhammā) "
                     r"(?:uppajjati|uppajjanti) (?P<c>\S+paccayā)")
HALF_RE = re.compile(r"(?P<a>.+?) dhammaṃ (?P<r>paṭicca|paccayā)")
TRUNC_RE = re.compile(r"(?P<a>.+?) dhammaṃ (?P<r>paṭicca|paccayā) (?P<b>.+)")      # «… paṭicca lokiyo X…» (no verb)
PANHA_RE = re.compile(r"(?P<s>.+?) (?P<dh>dhammo|dhammā) (?P<o>.+?) dhammassa (?P<k>\S+?)paccayena paccayo")


def arising(b):
    bv = pos_list(b)
    if P.SINH_END.search(bv):                         # «… sinh ra, sinh khởi …» (5-03 / 4-18 / 5-15 rule)
        bv += B5.BEFORE_VERB
    return bv


def frame(m):
    return P.REL[m["r"]]["FRAME"].format(a=neg_list(m["a"]), b=arising(m["b"]), c=A.cond_chain(m["c"]))


def trunc(m):
    """«A dhammaṃ paṭicca B…» cut before the verb: the frame up to B, as written"""
    f = P.REL[m["r"]]["FRAME"]
    return f[:f.index("{b}") + 3].format(a=neg_list(m["a"]), b=pos_list(m["b"]))


# ---- pañhā lines: family B gives(), its lexicon extended in memory (subjects NOM, datives DAT)
B_CONFLICTS = []                                      # stays empty since harmonise 2026-11-27 (5-18 … 5-20 print it)


def _put(key, val):
    old = B.LEX.get(key)
    if old is not None and old != val:               # 4-02 now gives «cho A và B» itself (harmonise 2026-11-27)
        raise AssertionError((key, old, val))
    B.LEX[key] = val


def panha(p):
    m = PANHA_RE.fullmatch(p)
    _put(f"{low(m['s'])} {m['dh']}", ("NOM", neg_list(m["s"]), m["dh"] == "dhammo"))
    _put(f"{low(m['o'])} dhammassa", ("DAT", pos_list(m["o"], "gen")))   # «A-assa ca B-assa ca» = «cho A và B»
    B.LEX_KEYS[:] = sorted(B.LEX, key=len, reverse=True)
    return B.gives(low(p))


# ================================================================ counts, notes
CASES = B5.CASES                                      # «{n} trường hợp»
CASE_WORDS = {"ekaṃ", "dve", "tīṇi", "cattāri", "pañca", "cha", "satta", "nava"}
ONLY = "chỉ có {n}"                                   # tīṇeva / tīṇiyeva (family A «chỉ có ba câu hỏi»)
ONLY_W = {"tīṇiyeva": "tīṇi", "ekameva": "ekaṃ"}
GANITAKA = "theo cách đếm"                            # gaṇitakena (gaṇanā «cách đếm», 1-02)
PANHA = A.PANHA                                       # «câu hỏi»
KATABBA = D.KATABBA                                   # kātabbā / kātabbaṃ «nên được thực hiện» (4-10)
SAMKH = low(A.SAMKHITTA[:-1])                         # «đã được tóm lược»
SABB = E5.SABBATTHA_N                                 # «ở mọi chỗ đều có {n}»
MULA = "chuỗi khởi đầu bằng {x}"                      # Xmūla(ka) (family A chain_from; 4-10 «Xmūlake N»)
PURIMANAYA = "theo phương pháp trước"                 # purimanayena (naya «phương pháp», pi-3)
PURIMANAYEVA = "đúng theo phương pháp trước"          # purimanayeneva
PURIMA_SADISA = "giống như phần trước"                # purimasadisaṃ
PADA_IN = "ở thuật ngữ {x}"                           # a member named in the locative (Naakusale, Anidassanasappaṭighe)
NA_LABBHATI = "không thể có"                          # na / no labbhati (1-02)
DUKA_MULA = MULA.format(x="bộ đôi")                   # Dukamūla(ka)ṃ


def n(w):
    return S.NUMW[w]


def neg_noun(acc):
    return neg_list(acc)


def mula(acc):
    return MULA.format(x=neg_noun(acc))


def duka(key):
    return low(N4.heading(key + "dukaṃ"))


TRI_HEAD_AJJ = low(B5.heading("Ajjhattattikaṃ"))
NOTES = {
    "(Sabbattha nava pañhā.)": f"({cap(SABB.format(n=n('nava')))} {PANHA}.)",
    "(saṃkhittaṃ, nava pañhā)": f"({SAMKH}, {n('nava')} {PANHA})",
    "(Nava pañhā.)": f"({cap(n('nava'))} {PANHA}.)",
    "(saṃkhittaṃ, nava pañhā kātabbā)": f"({SAMKH}, {n('nava')} {PANHA} {KATABBA})",
    "(Nava pañhā kātabbā.)": f"({cap(n('nava'))} {PANHA} {KATABBA}.)",
    "(Dukamūlakaṃ ekaṃ.)": f"({cap(DUKA_MULA)} có {n('ekaṃ')}.)",
    "(Dukamūlaṃ ekaṃ saṃkhittaṃ, sabbattha tīṇi.)":
        f"({cap(DUKA_MULA)} có {n('ekaṃ')}, {SAMKH}, {SABB.format(n=n('tīṇi'))}.)",
    "(Āsavaāsavasampayuttadukaṃ natthi.)": f"(Không có {duka('Āsavaāsavasampayutta')}.)",
    "(Āsavaāsavasampayuttaduke pañhā na labbhati.)":
        f"(Trong {duka('Āsavaāsavasampayutta')} {NA_LABBHATI} {PANHA}.)",
    "(Naakusale tīṇi. Naabyākate tīṇi. Saṃkhittaṃ.)":
        (f"({cap(PADA_IN.format(x=E5.TRI_F['naakusalaṃ']))} có {n('tīṇi')}. "
         f"{cap(PADA_IN.format(x=E5.TRI_F['naabyākataṃ']))} có {n('tīṇi')}. {A.SAMKHITTA})"),
    "(Nava pañhā saṃkhittaṃ.)": f"({cap(n('nava'))} {PANHA}, {SAMKH}.)",       # comma added (punctuation)
    "(Ajjhattattiko na labbhati paṭiccavārādīsu.)":
        f"({cap(TRI_HEAD_AJJ)} {NA_LABBHATI} trong {low(S.ADI.format(x=S.SECTION['Paṭiccavāro']))}.)",
    "(Ajjhattabahiddhārammaṇaṃ natthi.)":
        f"(Không có những gì {TRI_POS['ajjhattabahiddhārammaṇaṃ']}.)",         # 4-02 «những gì …» + natthi
    "(Nahetunaanidassanasappaṭighamūlepi tīṇiyeva.)":
        f"(Trong {mula('nahetuṃ naanidassanasappaṭighaṃ')} cũng {ONLY.format(n=n('tīṇi'))}.)",
    "(Nasahetukanaanidassanasappaṭighamūlepi tīṇiyeva.)":
        f"(Trong {mula('nasahetukaṃ naanidassanasappaṭighaṃ')} cũng {ONLY.format(n=n('tīṇi'))}.)",
    "(Nahetusampayuttaṃ nasanidassanasappaṭighaṃ sahetukadukasadisaṃ. Tīṇi pañhā. Hetusahetukaduke ca "
    "hetuhetusampayuttaduke ca pañhā no labbhati.)":
        (f"({cap(neg_noun('nahetusampayuttaṃ nasanidassanasappaṭighaṃ'))} giống như {duka('Sahetuka')}. "
         f"{cap(n('tīṇi'))} {PANHA}. Trong {duka('Hetusahetuka')} và trong {duka('Hetuhetusampayutta')} "
         f"{NA_LABBHATI} {PANHA}.)"),
    "(Naappaccayanaanidassanaappaṭighamūlepi ekameva.)":
        f"(Trong {mula('naappaccayaṃ naanidassanaappaṭighaṃ')} cũng {ONLY.format(n=n('ekaṃ'))}.)",
    "(Nasaṅkhataṃ nasappaccayasadisaṃ.)":           # a category as a reference = «phần về những gì <D>» (4-10
        f"({cap(D.REF_CAT.format(p=E5.PAIR_F['nasaṅkhataṃ']))} giống như "   # REF_CAT; harmonise 2026-11-27, was
        f"{D.REF_CAT.format(p=E5.PAIR_F['nasappaccayaṃ'])}.)",                # «hiện tượng <D>»; = 5-10 / 5-14 / 5-20)
    "(Sabbattha tīṇi.)": f"({cap(SABB.format(n=n('tīṇi')))}.)",
    "(Gaṇitakena gaṇetabbā tīṇi pañhā.)": f"({cap(n('tīṇi'))} {PANHA} nên được đếm {GANITAKA}.)",
    "(tīṇiyeva pañhā kātabbā)": f"(chỉ {n('tīṇi')} {PANHA} {KATABBA})",
    "(purimanayena tīṇi pañhā)": f"({PURIMANAYA} có {n('tīṇi')} {PANHA})",
    "(Nasāsavaṃ naanidassanasappaṭighamūlassa purimanayena tīṇi pañhā.)":
        f"(Đối với {mula('nasāsavaṃ naanidassanasappaṭighaṃ')}, {PURIMANAYA} có {n('tīṇi')} {PANHA}.)",
    "(Naāsavasampayuttanaanidassanasappaṭighamūle tīṇiyeva.)":
        f"(Trong {mula('naāsavasampayuttaṃ naanidassanasappaṭighaṃ')} {ONLY.format(n=n('tīṇi'))}.)",
    "(Naāsavañceva naanāsavaṃ naanidassanasappaṭighamūlepi purimanayena tīṇiyeva.)":
        (f"(Trong {mula('naāsavañceva naanāsavaṃ naanidassanasappaṭighaṃ')} cũng {PURIMANAYA} "
         f"{ONLY.format(n=n('tīṇi'))}.)"),
    "(Āsavavippayuttanasāsavanaanidassanasappaṭighamūlepi purimanayeneva tīṇi pañhā.)":
        (f"(Trong {mula('āsavavippayuttaṃ nasāsavaṃ naanidassanasappaṭighaṃ')} cũng {PURIMANAYEVA} có "
         f"{n('tīṇi')} {PANHA}.)"),
    "(Tīṇi pañhā.)": f"({cap(n('tīṇi'))} {PANHA}.)",
    "(Anidassanasappaṭighe tīṇiyeva.)":
        f"({cap(PADA_IN.format(x=TRI_POS['anidassanasappaṭighe']))} {ONLY.format(n=n('tīṇi'))}.)",
    "(Cittasamuṭṭhānarūpeneva tīṇi, saṃkhittaṃ.)": f"(Chỉ với {S.CITTASAMUTTHANA} có {n('tīṇi')}, {SAMKH}.)",
}


def note(s):
    s = s.strip()
    if s in NOTES:
        return NOTES[s]
    try:
        return E5.note(s)                             # (Sabbattha nava.) …
    except (ValueError, KeyError):
        pass
    try:
        return M16.note(s)                            # (Saṃkhittaṃ.), the vāra and the «Yathā kusalattike …» notes
    except (ValueError, KeyError):
        pass
    return D.note(s)                                  # (sappaccayadukasadisaṃ)


EXACT = {
    "Ekaṃ.": cap(CASES.format(n=n("ekaṃ"))) + ".",
    "Gaṇitakena tīṇi.": f"{cap(GANITAKA)} có {CASES.format(n=n('tīṇi'))}.",
    "Gaṇitakena tīṇi pañhā.": f"{cap(GANITAKA)} có {n('tīṇi')} {PANHA}.",
    "Nahetu nadukkhāya vedanāya sampayuttamūlaṃ tīṇiyeva.":
        f"{cap(mula('nahetuṃ nadukkhāya vedanāya sampayuttaṃ'))} {ONLY.format(n=CASES.format(n=n('tīṇi')))}.",
    "Nakenaci viññeyyaṃ naanidassanasappaṭighassa purimasadisaṃ navapañhaṃ kātabbaṃ.":
        (f"Đối với {neg_noun('nakenaci viññeyyaṃ naanidassanasappaṭighaṃ')}, {n('nava')} {PANHA} {KATABBA} "
         f"{PURIMA_SADISA}."),
    "Nakenaci viññeyyaṃ naanidassanaappaṭighamūlassa navapañhameva.":
        f"Đối với {mula('nakenaci viññeyyaṃ naanidassanaappaṭighaṃ')}, {ONLY.format(n=n('nava'))} {PANHA}.",
}


# ================================================================ sentences
def count_line(s):
    try:
        return B.count_line(s)
    except ValueError:
        return D.translate_count_line(s)              # a run of conditions sharing one count (4-10)


def piece(p):
    p = p.strip()
    lp = low(p)
    if lp in CASE_WORDS:                              # «… tīṇi»
        return CASES.format(n=n(lp))
    if lp in ONLY_W:                                  # «… tīṇiyeva»
        return ONLY.format(n=CASES.format(n=n(ONLY_W[lp])))
    m = re.fullmatch(r"gaṇitakena (\S+)", lp)          # «… gaṇitakena tīṇi»
    if m:
        return f"{GANITAKA} có {CASES.format(n=n(m[1]))}"
    m = FULL_RE.fullmatch(p)
    if m:
        return frame(m)
    m = HALF_RE.fullmatch(p)
    if m:
        return P.REL[m["r"]]["PATICCA"].format(a=neg_list(m["a"]))
    if PANHA_RE.fullmatch(p):
        return panha(p)
    m = TRUNC_RE.fullmatch(p)
    if m:
        return trunc(m)
    if B.loc_key(p.split()[0]):                       # «… hetuyā tīṇi», «… ārammaṇe nava»
        return low(count_line(cap(p) + "."))[:-1]
    return E5.bare_pair(p)                            # «Naasaṅkhataṃ…pe…» (5-05: bare, as written)


def sentence(s):
    s = s.strip()
    if re.fullmatch(r"\(\d+\)", s):                   # «(3)»: digits stay
        return s
    if s in EXACT:
        return EXACT[s]
    if re.fullmatch(r"\([^()]*\)\.?", s):
        return note(s)
    m = re.fullmatch(r"(?P<n>\([^()]*\))…(?P<sp> ?)(?P<r>.+)", s)     # «(Saṃkhittaṃ.)… Ārammaṇe nava, …»
    if m:
        return note(m["n"]) + "…" + m["sp"] + sentence(m["r"])
    if s.startswith("…"):                             # «…Hetuyā tīṇi.»
        return "…" + sentence(s[1:])
    first = re.match(r"[^\s,.…]+", s).group(0)
    if B.loc_key(first) or S.ABL_RE.fullmatch(low(first)):
        return count_line(s)                          # «Hetuyā dve, …», «Hetupaccayā naārammaṇe tīṇi…»
    tail = ""
    m = re.fullmatch(r"(?P<b>.+?) (?P<n>\([^()]+\))(?P<d>\.?)", s)
    if m and not m["n"][1:-1].isdigit():
        s, tail = m["b"], " " + note(m["n"]) + m["d"]
    dot = s.endswith(".")
    if dot:
        s = s[:-1]
    out = ""
    for i, part in enumerate(re.split(r"(…pe…|…)", s)):
        if i % 2:
            out += "…"
            continue
        if not part.strip():
            continue
        v = piece(part)
        v = cap(v) if part.strip()[0].isupper() else low(v)
        out += (" " if part.startswith(" ") else "") + v
    if out.endswith("…"):                             # «…pe….» / «….» -> «…» (= 5-15 / 5-16)
        return out + tail
    return out + ("." if dot and not tail else "") + tail


def norm(t):
    return re.sub(r"dhammadhamm(aṃ|o)\b", r"dhamma dhamm\1", t)   # «navipākadhammadhammaṃ» (= 5-03 / 5-15)


def text_line(t):
    if t == f"{DIV_PALI} niṭṭhitaṃ.":
        return CLOSE_DIVISION
    return " ".join(sentence(x) for x in A.split_sents(norm(t).strip()))


# ================================================================ headings
def duka_name(x):
    if x in ("Cūḷantara", "Mahantara"):
        return S.ANTARADUKA[x + "dukaṃ"]
    if x == "Piṭṭhi":
        return N4.PITTHI                              # «Bộ đôi cuối» (pi-1)
    if x in N4.DUKA_X:
        return N4.heading(x + "dukaṃ")
    mem = M2.MEM[low(x)[:-1]][1]                      # Upādāna: pair heading rule «Bộ đôi về N» for a «là N» member
    assert mem.startswith("là "), x
    return S.DUKA_NAME.format(x=mem[len("là "):])


def duka_part(d):
    if d.endswith("ādichagocchakāni"):                # «Sáu nhóm: nhóm về xiềng xích và các mục khác» (5-16)
        return M16.heading(d)
    m = re.fullmatch(r"(?P<x>.+?)ādidukāni", d)       # Sahetuk|ādidukāni (= 5-05 «Các bộ đôi về … và các mục khác»)
    if m:
        return "Các " + low(S.ADI.format(x=duka_name(m["x"] + "a")))
    m = re.fullmatch(r"(?P<x>.+?)dukādi", d)          # Upādānadukādi, Mahantaradukādi (= 5-16)
    if m:
        return S.ADI.format(x=duka_name(m["x"]))
    m = re.fullmatch(r"(?P<x>.+?)dukāni", d)          # Cūḷantaradukāni (= 5-05), Mahantaradukāni, Piṭṭhidukāni
    if m:
        return "Các " + low(duka_name(m["x"]))
    m = re.fullmatch(r"(?P<x>.+?)duka", d)
    return duka_name(m["x"])


def heading(text):
    if text == DIV_PALI:
        return DIVISION
    m = re.fullmatch(r"(?P<num>\d+(?:-\d+)*\. )(?P<t>.+)", text)
    num, t = (m["num"], m["t"]) if m else ("", text)
    m = re.fullmatch(r"(?P<d>\S+)-(?P<t>\S+ttikaṃ)", t)
    if m:
        return num + D.DUKATIKA_HEAD.format(d=duka_part(m["d"]), t=low(B5.heading(cap(m["t"]))))
    return num + A.translate_heading(t)               # Paccanīyaṃ, Nahetu-naārammaṇapaccayā, Pañhāvāro, Hetupaccayo


def translate_line(line):
    m = S.LINE_RE.match(line)
    h, t, sid = m["h"] or "", m["t"], m["id"] or ""
    if h:
        return h + heading(t) + sid
    return text_line(t) + sid


def build(debug=False):
    lines = S.read_pali(CH).split("\n")
    out = []
    for i, l in enumerate(lines, 1):
        if not l.strip():
            out.append("")
            continue
        try:
            out.append(translate_line(l))
        except (ValueError, KeyError, AssertionError, IndexError, TypeError, AttributeError) as e:
            if not debug:
                raise
            print("UNCOVERED", i, repr(e)[:300])
            out.append(l)
    return lines, unicodedata.normalize("NFC", "\n".join(out))


# ================================================================ cross-book asserts
CROSS_BOOK = [(s, 1) for s in NEW_CROSS] + [
    ("Các hiện tượng là đối tượng của ô nhiễm", 1), ("Các hiện tượng không phải là ô nhiễm", 1),
    ("Các hiện tượng không phải là yếu tố đồng hành với tâm", 1), ("Các hiện tượng có sự hân hoan", 1),
    ("Các hiện tượng không dẫn đến giải thoát", 1), ("Các hiện tượng thấy được và có tính va chạm", 1),
    ("Các hiện tượng không thấy được nhưng có tính va chạm", 1), ("Bộ đôi cuối", 1), ("Bộ đôi xen giữa lớn", 1),
    ("đã hoàn tất", 1),
]


def check_cross_book():
    texts = {b: "\n".join(p.read_text(encoding="utf-8") for p in sorted(S.RAILS_DIR[b].glob("*.md")))
             for b in {b for _, b in CROSS_BOOK}}
    missing = [(s, b) for s, b in CROSS_BOOK if s not in texts[b]]
    for s, b in missing:
        print(f"CROSS-BOOK MISSING in pi-{b}: {s}")
    assert not missing, f"{len(missing)} cross-book strings not found"
    print(f"5-17 cross-book asserts: {len(CROSS_BOOK)} strings found")


def self_checks():
    # the negated side = 5-05, the positive side = 4-10 / 4-02, the division frame = 5-15
    assert neg_list("Nahetuṃ nakusalaṃ") == "hiện tượng vừa không phải loại gốc rễ vừa không phải loại thiện"
    assert pos_list("hetu kusalo") == "hiện tượng vừa là gốc rễ vừa thiện"
    assert pos_list("hetu vipākadhamma") == "hiện tượng vừa là gốc rễ vừa có khả năng sinh ra quả"
    assert pos_list("sārammaṇo kusalo") == D.comb_list("sārammaṇo kusalo", "nom")
    assert pos_list("cittasaṃsaṭṭhasamuṭṭhāno kusalo") == D.comb_list("cittasaṃsaṭṭhasamuṭṭhāno kusalo", "nom")
    assert pos_list("hetu kusalo ca nahetu kusalo ca") == \
        "hiện tượng vừa là gốc rễ vừa thiện và hiện tượng vừa không phải là gốc rễ vừa thiện"
    assert P.REL["paccayā"]["FRAME"].startswith("Lấy {a} làm điều kiện mà {b}")
    # family B: two members joined by ca … ca on one dhammassa = «cho A và B»
    assert B.gives("kusalo dhammo kusalassa ca abyākatassa ca dhammassa hetupaccayena paccayo") == (
        "hiện tượng thiện làm điều kiện bằng điều kiện gốc rễ cho hiện tượng thiện và hiện tượng không xác định "
        "về mặt đạo đức")
    # shared notes and counts agree with 5-15 / 5-16
    for s in ("(Saṃkhittaṃ.)",):
        assert note(s) == P.NOTES[s], s
    for s in ("Hetuyā tīṇi.", "Tīṇi."):
        assert sentence(s) == M16.sentence(s), s
    assert NOTES["(Sabbattha tīṇi.)"][1:-2] == cap(D.note("(sabbattha tīṇi)")[1:-1])


def main():
    if "--debug" in sys.argv:
        _, text = build(debug=True)
        print(text)
        return
    S.check_cross_book()
    A.check_cross_book()
    B5.check_cross_book()
    N4.check_cross_book()
    E5.check_cross_book()
    M2.check_cross_book()
    P.check_cross_book()
    check_cross_book()
    self_checks()
    pali, text = build()
    out_lines = text.split("\n")
    assert len(out_lines) == len(pali)
    assert all(bool(a.strip()) == bool(b.strip()) for a, b in zip(pali, out_lines))
    probs = S.check_lines(pali, text, CH)
    for p, v in zip([x for x in pali if x.strip()], [x for x in out_lines if x.strip()]):
        if p.count("…pe…") + p.replace("…pe…", "").count("…") != v.count("…"):
            probs.append(f"ellipsis count differs: {v[:80]!r}")
        if p.count("(") != v.count("(") or p.count(")") != v.count(")"):
            probs.append(f"bracket count differs: {v[:80]!r}")
        for bad in ("sinh khởi sinh khởi", "sinh ra sinh khởi", "sinh sinh khởi", "hòa lẫn lẫn", " là là ",
                    " vừa vừa ", "không phải loại không phải loại", "và cho ", "….", ". .", "  "):
            if bad in v:
                probs.append(f"{bad!r}: {v[:80]!r}")
    # identical Pāli sentence = identical Vietnamese
    seen = {}
    for p in pali:
        if not p.strip() or p.startswith("#") or "niṭṭhitaṃ" in p:
            continue
        for s in A.split_sents(norm(S.ID_TAIL.sub("", p)).strip()):
            v = sentence(s)
            assert seen.setdefault(s, v) == v, s
    for p in probs:
        print("PROBLEM", p)
    assert not probs, f"{len(probs)} problems"
    S._write(S.OUT_DIR / CH, text)
    segs = len(re.findall(r"\^[0-9A-Za-z-]+\s*$", text, flags=re.M))
    print(f"wrote {CH}: {len(out_lines)} lines, {segs} segments; line checks OK")


if __name__ == "__main__":
    main()
