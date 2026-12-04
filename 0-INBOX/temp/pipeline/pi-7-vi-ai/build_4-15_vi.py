# -*- coding: utf-8 -*-
"""pi-7 Vietnamese zero-shot builder for 4-15-tikaduka-hetuduka.md (Dhammānulome tikadukapaṭṭhānaṃ: the hetu pair
with all 22 triplets, 1-1 Kusalattika-hetudukaṃ … 22-1 Sanidassanasappaṭighattika-hetudukaṃ, then the Kusalattika
with the other pairs of the hetu cluster, 1-2 sahetuka … 1-6 nahetusahetuka).

Imports build_sample_vi (S), family A (build_1-01A_vi), family B (build_1-01B_vi: the pañhā frame and its chains,
labels, count lines), family C (build_1-01C_vi), the Tikaduka setter (build_4-16_vi: «hiện tượng vừa <triplet member>
vừa <pair member>», the «vừa» chain merge, «Bộ ba về X với bộ đôi về Y»), 4-10 (note clauses, count lines with runs),
5-03 (triplet members of all 22 triplets, pi-1 wording) and the mirror chapter 4-02 (build_4-02_vi: triplet stems and
case endings, hetu members, Paṭicca / pañhā sentence handlers with the 3-03 chain handler for «…paccayo… nava…»,
note clauses, slips). The other hetu-cluster pair members are those of 3-01 (pi-1 ^1-M2-1 … ^1-M2-6).
Their tables are extended at run time only (B.LEX, 4-02's comb_list); nothing in their files changes.

Importing this module writes nothing; run
    python -I -X utf8 -B build_4-15_vi.py            builds the chapter
    python -I -X utf8 -B build_4-15_vi.py --debug    prints the lines no rule covers (writes nothing)
"""
import importlib
import pathlib
import re
import sys
import unicodedata

HERE = pathlib.Path(r"D:\Work\OpenPecha\abhidhamma-rails\0-INBOX\temp\pipeline\pi-7-vi-ai")
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))
import build_sample_vi as S  # noqa: E402

A = importlib.import_module("build_1-01A_vi")
B = importlib.import_module("build_1-01B_vi")
C = importlib.import_module("build_1-01C_vi")
D = importlib.import_module("build_4-10_vi")
B5 = importlib.import_module("build_5-03_vi")
T = importlib.import_module("build_4-16_vi")
Q = importlib.import_module("build_4-02_vi")          # mirror chapter (Dukatika hetuduka)
CH = "4-15-tikaduka-hetuduka.md"
cap, low, join_and = S.cap, S.low, S.join_and

# ================================================================ categories
TRI_VI = Q.TRI_VI                                     # pi-1 wording of the 22 triplets' members (5-03 / 4-02)
TRI_STEM = Q.TRI_STEM                                 # (stem, class); vipāka b / c glued «…dhammadhamm-» (4-02)
TRI_END = {   # class -> case -> endings of the triplet word in this chapter (no «ca» on it: «ca» follows the pair)
    "a": {"acc": ("aṃ",), "nom": ("o",), "gen": ("assa",)},
    "i": {"acc": ("iṃ",), "nom": ("ī", "i"), "gen": ("issa", "ino")},
    "ind": {"acc": ("",), "nom": ("",), "gen": ("",)},
}
PAIR = {   # pi-1 wording after «Các hiện tượng » (= 4-02 PAIR / 3-01 MEM; internal keys z… as 3-01)
    "hetu": Q.PAIR["hetu"], "nahetu": Q.PAIR["nahetu"],                               # ^1-M2-1
    "sahetuka": "có gốc rễ", "ahetuka": "không có gốc rễ",                             # ^1-M2-2
    "hetusampayutta": "gắn liền với gốc rễ", "hetuvippayutta": "không gắn liền với gốc rễ",   # ^1-M2-3
    "zhs": "vừa là gốc rễ vừa có gốc rễ", "zsn": "có gốc rễ nhưng không phải là gốc rễ",      # ^1-M2-4
    "zhh": "vừa là gốc rễ vừa gắn liền với gốc rễ",                                     # ^1-M2-5
    "zhn": "gắn liền với gốc rễ nhưng không phải là gốc rễ",
    "zns": "không phải là gốc rễ nhưng có gốc rễ",                                      # ^1-M2-6 (pi-1 ^1-1087)
    "zna": "không phải là gốc rễ và không có gốc rễ",                                   # pi-1 ^1-1088
}
PAIR_F = {   # key -> case -> (single form, form followed by «ca» in a list)
    "hetu": {"acc": ("hetuṃ", "hetuñca"), "nom": ("hetu", "hetu ca"), "gen": ("hetussa", "hetussa ca")},
    "nahetu": {"acc": ("nahetuṃ", "nahetuñca"), "nom": ("nahetu", "nahetu ca"), "gen": ("nahetussa", "nahetussa ca")},
    "zhs": {"acc": ("hetuñceva sahetukañca",), "nom": ("hetu ceva sahetuko ca",),
            "gen": ("hetussa ceva sahetukassa ca",)},
    "zsn": {"acc": ("sahetukañceva na ca hetuṃ", "sahetukañceva na ca hetuñca"),
            "nom": ("sahetuko ceva na ca hetu", "sahetuko ceva na ca hetu ca"),
            "gen": ("sahetukassa ceva na ca hetussa", "sahetukassa ceva na ca hetussa ca")},
    "zhh": {"acc": ("hetuñceva hetusampayuttañca",), "nom": ("hetu ceva hetusampayutto ca",),
            "gen": ("hetussa ceva hetusampayuttassa ca",)},
    "zhn": {"acc": ("hetusampayuttañceva na ca hetuṃ", "hetusampayuttañceva na ca hetuñca"),
            "nom": ("hetusampayutto ceva na ca hetu", "hetusampayutto ceva na ca hetu ca"),
            "gen": ("hetusampayuttassa ceva na ca hetussa", "hetusampayuttassa ceva na ca hetussa ca")},
    "zns": {"acc": ("nahetuṃ sahetukaṃ", "nahetuṃ sahetukañca"), "nom": ("nahetu sahetuko", "nahetu sahetuko ca"),
            "gen": ("nahetussa sahetukassa", "nahetussa sahetukassa ca")},
    "zna": {"acc": ("nahetuṃ ahetukaṃ", "nahetuṃ ahetukañca"), "nom": ("nahetu ahetuko", "nahetu ahetuko ca"),
            "gen": ("nahetussa ahetukassa", "nahetussa ahetukassa ca")},
}
for _p in ("sahetuka", "ahetuka", "hetusampayutta", "hetuvippayutta"):
    PAIR_F[_p] = {"acc": (_p[:-1] + "aṃ", _p[:-1] + "añca"), "nom": (_p[:-1] + "o", _p[:-1] + "o ca"),
                  "gen": (_p[:-1] + "assa", _p[:-1] + "assa ca")}


def tikaduka_noun(t, p):
    """«hiện tượng vừa <triplet member> vừa <pair member>» (4-16; a «vừa X vừa Y» pair member merges into the chain)"""
    return T.COMBINED_NOUN.format(a=T.combined_pred(TRI_VI[t], PAIR[p]))


ITEMS = {"acc": {}, "nom": {}, "gen": {}}            # Pāli item (lower case) -> Vietnamese noun phrase
for _case in ITEMS:
    for _t, (_st, _cl) in TRI_STEM.items():
        for _e in TRI_END[_cl][_case]:
            for _p, _forms in PAIR_F.items():
                for _pf in _forms[_case]:
                    _k = f"{_st}{_e} {_pf}"
                    assert ITEMS[_case].get(_k, tikaduka_noun(_t, _p)) == tikaduka_noun(_t, _p), _k
                    ITEMS[_case][_k] = tikaduka_noun(_t, _p)
_KEYS = {c: sorted(ITEMS[c], key=len, reverse=True) for c in ITEMS}


def comb_list(text, case):
    """'Kusalaṃ nahetuñca abyākataṃ nahetuñca' -> «hiện tượng vừa … vừa … và hiện tượng vừa … vừa …»"""
    rest, out = low(text.strip()).replace("naca ", "na ca "), []    # A.normalize glues «na ca» (undone here)
    for a, b in Q.TRI_SLIP.items():
        rest = re.sub(rf"\b{a}\b", b, rest)
    while rest:
        for k in _KEYS[case]:
            if rest == k or rest.startswith(k + " "):
                out.append(ITEMS[case][k])
                rest = rest[len(k):].strip()
                break
        else:
            raise ValueError(f"unknown combined category ({case}): {rest!r} in {text!r}")
    return join_and(out)


Q.comb_list = comb_list                               # 4-02's Paṭicca handler parses this chapter's items (run time)


# ---- family B lexicon: the combined nouns of the pañhā lines (nominative / dative, single and «ca … ca»)
def _register_b():
    groups = {}
    for t, (st, cl) in TRI_STEM.items():
        groups.setdefault(_group_of(t), []).append(t)
    for t, (st, cl) in TRI_STEM.items():
        for p, forms in PAIR_F.items():
            noun = tikaduka_noun(t, p)
            for e in TRI_END[cl]["nom"]:
                B.nom(f"{st}{e} {forms['nom'][0]} dhammo", noun, True)
            for e in TRI_END[cl]["gen"]:
                B.dat(f"{st}{e} {forms['gen'][0]} dhammassa", noun)
    # lists of two items of one triplet with the same pair word: «A ca B ca dhammā» / «A ca B ca dhammassa»
    for members in groups.values():
        for t1 in members:
            for t2 in members:
                if t1 == t2:
                    continue
                for p, forms in PAIR_F.items():
                    if len(forms["nom"]) < 2:
                        continue
                    n1, n2 = tikaduka_noun(t1, p), tikaduka_noun(t2, p)
                    s1, s2 = TRI_STEM[t1][0], TRI_STEM[t2][0]
                    for e1 in TRI_END[TRI_STEM[t1][1]]["nom"]:
                        for e2 in TRI_END[TRI_STEM[t2][1]]["nom"]:
                            B.nom(f"{s1}{e1} {forms['nom'][1]} {s2}{e2} {forms['nom'][1]} dhammā", join_and([n1, n2]))
                    for e1 in TRI_END[TRI_STEM[t1][1]]["gen"]:
                        for e2 in TRI_END[TRI_STEM[t2][1]]["gen"]:
                            # two members on one dhammassa: «cho A và B» (= build_1-01B_vi; harmonise 2026-11-27)
                            B.dat(f"{s1}{e1} {forms['gen'][1]} {s2}{e2} {forms['gen'][1]} dhammassa",
                                  join_and([n1, n2]))


TRIPLETS = [list(B5.MEMBERS)[i:i + 3] for i in range(0, len(B5.MEMBERS), 3)]


def _group_of(t):
    for i, g in enumerate(TRIPLETS):
        if t in g:
            return i
    raise KeyError(t)


_register_b()
for _k in [k for k in B.LEX if " na ca " in k]:       # B.norm glues «na ca» -> «naca» (A.normalize)
    B.LEX.setdefault(_k.replace(" na ca ", " naca "), B.LEX[_k])
# ^7-49-? (uppanna triplet) the explanations after the dash (family B words; 3-01 «sampayuttakānaṃ hetūnaṃ»)
HETU_PL = S.SUBJ["hetū"]                              # «các gốc rễ» (= 3-01 HETU_PL)
assert HETU_PL == "các gốc rễ"
for _w, _t in (("uppannā", "uppanna"), ("anuppannā", "anuppanna"), ("uppādī", "uppādī")):
    B.nom(f"{_w} hetū", f"{HETU_PL} {TRI_VI[_t]}")         # «các gốc rễ đã sinh khởi» (B «kusalā hetū» pattern)
B.dat("sampayuttakānaṃ hetūnaṃ", f"{HETU_PL} gắn liền với chúng")   # = 3-01 (plural subject: «chúng»)

# ---- count words of this chapter (S.NUMW / A.NUM stop at sattarasa; coordinator: cuddasa, ekavīsa, pañcavīsa)
NEW_NUM = {"cuddasa": "mười bốn", "soḷasa": "mười sáu", "ekavīsa": "hai mươi mốt", "tevīsa": "hai mươi ba",
           "pañcavīsa": "hai mươi lăm", "aṭṭhavīsa": "hai mươi tám", "tiṃsa": "ba mươi", "tettiṃsa": "ba mươi ba",
           "pañcatiṃsa": "ba mươi lăm", "sattatiṃsa": "ba mươi bảy"}
for _n, _v in NEW_NUM.items():
    assert S.NUMW.setdefault(_n, _v) == _v, _n
A.NUM.update(S.NUMW)
Q.NUM_BODY.update(S.NUMW)                             # «…paccayā… satta» after a Paṭicca frame (4-02 cond_tail)
for _n in S.NUMW:                                     # «…paccayo… satta… Ypaccayena…» (3-03 chain handler, = 4-02)
    if _n not in ("eko", "tayo", "cattāro"):
        B.LEX.setdefault(_n, ("PRE", C.CASES.format(n=S.NUMW[_n])))
B.LEX_KEYS[:] = sorted(B.LEX, key=len, reverse=True)

# ================================================================ headings
KUSALATTIKA = S.translate_heading_text("Kusalattikaṃ")   # «Bộ ba về thiện»
HETU_DUKA = Q.HETU_DUKA                                   # «Bộ đôi về gốc rễ»
DIVISION = "Các quan hệ điều kiện theo bộ ba với bộ đôi trong chiều thuận theo hiện tượng"
# terms «Tikadukapaṭṭhānaṃ = Các quan hệ điều kiện theo bộ ba với bộ đôi» + 4-02's «… trong chiều thuận theo hiện tượng»
assert Q.DIVISION == "Các quan hệ điều kiện theo bộ đôi với bộ ba trong chiều thuận theo hiện tượng"
DUKA_X = {   # pair headings (coordinator rule; = 3-01 DUKA_X): «là N» member -> bare noun, else «những gì …»
    "hetu": "gốc rễ", "sahetuka": "những gì " + PAIR["sahetuka"], "hetusampayutta": "những gì " + PAIR["hetusampayutta"],
    "hetusahetuka": "những gì " + PAIR["zhs"], "hetuhetusampayutta": "những gì " + PAIR["zhh"],
    "nahetusahetuka": "những gì " + PAIR["zns"],
}
assert S.DUKA_NAME.format(x=DUKA_X["hetu"]) == HETU_DUKA
PADA_X = {   # Xpadaṃ = «Thuật ngữ <pi-1 member>» (4-16 Lokuttarapadaṃ, 4-17 Anāsavapadaṃ); a «là N» member gives
    # the bare noun (coordinator pair-heading rule; 4-02 «Thuật ngữ quả của nghiệp»): Hetupadaṃ «Thuật ngữ gốc rễ»
    "Hetu": PAIR["hetu"][len("là "):], "Nahetu": PAIR["nahetu"], "Ahetuka": PAIR["ahetuka"],
    "Hetuvippayutta": PAIR["hetuvippayutta"], "Sahetukanahetu": PAIR["zsn"],
    "Hetusampayuttanahetu": PAIR["zhn"], "Nahetuahetuka": PAIR["zna"],
}
PADA_CATUKKA = "{c} của {p}"                              # Nahetupadapaccayacatukkaṃ «Bộ bốn về điều kiện của thuật ngữ …»


def tika_head(x):
    """'Kusala' / 'Vedanā' / 'Sanidassanasappaṭigha' -> «Bộ ba về …» (sample triplet headings)"""
    return S.translate_heading_text(cap(x) + "ttikaṃ")


def heading(text):
    if text.startswith("*") and text.endswith("*"):
        return "*" + heading(text[1:-1]) + "*"
    if text == "Dhammānulome tikadukapaṭṭhānaṃ":
        return DIVISION
    m = re.fullmatch(r"(?P<num>\d+-\d+\.? )(?P<t>.+)", text)          # «1-1. …», «1-6. …»: digits stay
    if m:
        return m["num"] + heading(m["t"])
    m = re.fullmatch(r"(?P<t>\S+?)t?tika-(?P<d>\S+)dukaṃ", text)       # Vedanāttika-hetudukaṃ / Kusalattika-…dukaṃ
    if m:
        return T.TIKADUKA_HEAD.format(t=tika_head(m["t"]), d=low(S.DUKA_NAME.format(x=DUKA_X[m["d"]])))
    m = re.fullmatch(r"(?P<x>\S+?)padaṃ", text)
    if m and m["x"] in PADA_X:
        return S.PADA.format(x=PADA_X[m["x"]])
    m = re.fullmatch(r"(?P<x>\S+?)padapaccayacatukkaṃ", text)
    if m and m["x"] in PADA_X:
        return PADA_CATUKKA.format(c=Q.heading("Paccayacatukkaṃ"), p=low(S.PADA.format(x=PADA_X[m["x"]])))
    if text == "Hetuārammaṇapaccayā":                  # = «Hetu-ārammaṇapaccayā» (4-16 heading)
        return T.heading("Hetu-ārammaṇapaccayā")
    if re.fullmatch(r"Paccanīyaṃ –\s?\S+", text):     # «Paccanīyaṃ –naadhipatipaccayo» (4-16 heading, space slip)
        return T.heading(text)
    return Q.heading(text)


def tikaduka_title(x):
    """'Saṃkiliṭṭhattikahetudukaṃ' / 'Sanidassanasappaṭighattikahetudukaṃ' -> «Bộ ba về … với bộ đôi về gốc rễ»"""
    m = re.fullmatch(r"(?P<t>\S+?)t?tika-?hetudukaṃ", x)
    return T.TIKADUKA_HEAD.format(t=tika_head(m["t"]), d=low(HETU_DUKA))


CLOSE_X = {
    "Hetugocchakaṃ niṭṭhitaṃ.": D.CLOSE.format(x=S.translate_heading_text("Hetugocchakaṃ")),
    # «Nhóm về gốc rễ đã hoàn tất.» (3-06 «Xgocchakaṃ niṭṭhitaṃ.» = «Nhóm về X đã hoàn tất.»)
    "Sanidassanasappaṭighattikahetudukaṃ niṭṭhitaṃ.":
        D.CLOSE.format(x=tikaduka_title("Sanidassanasappaṭighattikahetudukaṃ")),
    "Nahetupadaṃ.": S.PADA.format(x=PADA_X["Nahetu"]) + ".",          # ^7-49-84 a pada heading as a text line
}

# ================================================================ notes (extend 4-10's clause table at run time)
VARA5_L = [low(S.SECTION[v]) for v in Q.VARA5]
SAHA, SAMPAY = VARA5_L[0], VARA5_L[-1]
PATICCAV = Q.PATICCAV
VITTH = D.VITTHARETABBA
EVAM_V = C.VERB_EVAM["vitthāretabbaṃ"]               # «nên được trình bày chi tiết như vậy»
SABBATTHA = "ở mọi chỗ đều có {n}"                    # (sabbattha N) (4-10; A.SABBATTHA_EKAM)
assert A.SABBATTHA_EKAM == SABBATTHA.format(n=S.NUMW["ekaṃ"])
NEW_CLAUSE = {
    # five vāras in full: «…, mục về sự hòa lẫn và mục về sự gắn liền» (never «hòa lẫn lẫn»)
    "sahajātavārepi paccayavārepi nissayavārepi saṃsaṭṭhavārepi sampayuttavārepi sabbattha tīṇi":
        f"cả trong {join_and(VARA5_L)}, {SABBATTHA.format(n=S.NUMW['tīṇi'])}",
    "aññamaññanissayapaccayā sahajātapaccayasadisā":
        f"{join_and([S.cond_name('aññamañña'), S.cond_name('nissaya')])} đều giống như {S.cond_name('sahajāta')}",
    "sahajātavārampi…pe… sampayuttavārampi paṭiccavārasadisaṃ vitthāretabbaṃ":
        f"cả {SAHA}… lẫn {SAMPAY} đều {VITTH} giống như {PATICCAV}",          # (= 4-02 ALL5 wording)
    "sahajātavārampi paccayavārampi nissayavārampi saṃsaṭṭhavārampi sampayuttavārampi paṭiccavārasadisaṃ "
    "vitthāretabbaṃ": Q.ALL5,
    # ^7-49-79 «Yathā sahajātavārampi… sampayuttavārampi evaṃ vitthāretabbaṃ» (as written; comma before evaṃ added)
    "yathā sahajātavārampi… sampayuttavārampi evaṃ vitthāretabbaṃ":
        f"như cả {SAHA}… lẫn {SAMPAY}, {EVAM_V}",
    "yathā saṃkiliṭṭhattikahetudukaṃ, evaṃ vitthāretabbaṃ":
        f"như {low(tikaduka_title('Saṃkiliṭṭhattikahetudukaṃ'))}, {EVAM_V}",
}
for _n in ("ekaṃ", "dve", "tīṇi", "cattāri", "pañca", "cha", "satta"):     # ^7-49-85 … «hetupaccayā (ekaṃ). … (dve).»
    NEW_CLAUSE[_n] = S.NUMW[_n]                                           # the sentences numbered in words: «(một)»
for _k, _v in NEW_CLAUSE.items():
    assert _k not in D.CLAUSE or D.CLAUSE[_k] == _v, _k
D.CLAUSE.update(NEW_CLAUSE)


def note(t):
    """4-02 / 4-10 notes first; the Tikaduka notes of 4-16 … 4-20 (family A table) where 4-10 has none"""
    try:
        return D.note(t)
    except (ValueError, KeyError):
        return A.note(t)


Q.note = note                                         # run time: 4-02's line handlers use this chapter's notes


# ---- explanations after the dash that are pañhā clauses, not labels (^7-49-? uppanna triplet; family B)
_right_part = Q.right_part


def right_part(r):
    try:
        return _right_part(r)
    except ValueError:
        out = []
        for c in r.split("; "):
            m = re.fullmatch(r"(?P<x>\S+)…pe…", c)
            if m:                                       # «paṭisandhikkhaṇe…pe…» = «vào khoảnh khắc kết nối tái sinh…»
                pre = B.LEX[m["x"]]
                assert pre[0] == "PRE"
                out.append(pre[1].rstrip(",") + "…")
            else:
                out.append(B.gives(c))
        return "; ".join(out)


Q.right_part = right_part

# ================================================================ lines
SLIPS = [   # plain slips, rendered as meant (listed in notes-4-15.md)
    ("upekkhāsahagato nahetudhammo", "upekkhāsahagato nahetu dhammo"),          # spacing
    ("Maggādhipati nahetuṃ dhammaṃ", "Maggādhipatiṃ nahetuṃ dhammaṃ"),          # case ending (acc)
    ("paṭicca maggādhipatiṃ nahetu dhammo", "paṭicca maggādhipati nahetu dhammo"),   # case ending (nom)
    ("anantare cha samanantare cha", "anantare cha, samanantare cha"),          # comma missing
    ("adhipatiyā pañca…pe. …", "adhipatiyā pañca…pe…"),                         # «…pe. …»
    ("vitthārebbaṃ", "vitthāretabbaṃ"),                                         # spelling
    ("ārammaṇapaccayā (1) (saṃkhittaṃ.)", "ārammaṇapaccayā (1) (Saṃkhittaṃ.)"),  # ^7-49-16 capital (= 4-16 SLIPS)
]


def text_line(t):
    for a, b in SLIPS:
        t = t.replace(a, b)
    if t in CLOSE_X:
        return CLOSE_X[t]
    if t.endswith(" (2)…Pe…."):                        # ^7-49-? «… paccayo. (2)…Pe….» (capital P kept as …)
        return Q.text_line(t[:-len(" (2)…Pe….")]) + " (2)…"
    return Q.text_line(t)


def translate_line(line):
    m = S.LINE_RE.match(line)
    h, t, sid = m["h"] or "", m["t"], m["id"] or ""
    if h:
        return h + heading(t) + sid
    return text_line(t) + sid


def build(debug=False):
    Q.COUNT_LINES.clear()
    lines = S.read_pali(CH).split("\n")
    out, errs = [], []
    for i, x in enumerate(lines, 1):
        if not x.strip():
            out.append("")
            continue
        try:
            out.append(translate_line(x))
        except (ValueError, KeyError, IndexError, TypeError, AttributeError) as e:
            if not debug:
                raise
            errs.append((i, f"{type(e).__name__}: {str(e)[:250]}"))
            out.append("ERR")
    return lines, unicodedata.normalize("NFC", "\n".join(out)), errs


# ================================================================ checks
CROSS_BOOK = [(f"Các hiện tượng {PAIR[k]}.", 1) for k in ("hetu", "nahetu", "sahetuka", "ahetuka", "hetusampayutta",
                                                          "hetuvippayutta", "zhs", "zsn", "zhh", "zhn")] + [
    ("những hiện tượng này không phải là gốc rễ nhưng có gốc rễ", 1),
    ("những hiện tượng này không phải là gốc rễ và không có gốc rễ", 1),
    ("Nhóm về gốc rễ", 1),
]
Q01 = HERE / "build_3-01_vi.py"
MODELS = ("4-02-dukatika-hetuduka.md", "4-16-tikaduka-sappaccayaduka.md", "4-17-tikaduka-asavaduka.md",
          "4-18-tikaduka-upadanaduka.md", "4-19-tikaduka-sarammanaduka.md", "4-20-tikaduka-dassanenapahatabbaduka.md")


def check_cross_book():
    texts = {b: "\n".join(p.read_text(encoding="utf-8") for p in sorted(S.RAILS_DIR[b].glob("*.md")))
             for b in {b for _, b in CROSS_BOOK}}
    missing = [(s, b) for s, b in CROSS_BOOK if s not in texts[b]]
    for s, b in missing:
        print(f"CROSS-BOOK MISSING in pi-{b}: {s}")
    assert not missing, f"{len(missing)} cross-book strings not found"
    q = Q01.read_text(encoding="utf-8")
    for k in PAIR:
        assert f'"{k}": "{PAIR[k]}"' in q, k                 # hetu-cluster members = 3-01 MEM
    print(f"4-15 cross-book asserts: {len(CROSS_BOOK)} pi-1 strings found; pair members = 3-01")


def check_model(pali, out_lines):
    """lines identical in Pāli (IDs aside) with finished chapters must be identical in Vietnamese"""
    strip = lambda s: S.ID_TAIL.sub("", s)            # noqa: E731
    model = {}
    for name in MODELS:
        pv = S.OUT_DIR / name
        if not pv.exists():
            continue
        mp = S.read_pali(name).split("\n")
        mv = pv.read_text(encoding="utf-8").split("\n")
        if len(mp) != len(mv):
            continue
        for p, v in zip(mp, mv):
            if p.strip() and not p.startswith("#"):
                model.setdefault(strip(p), (name, strip(v)))
    same, diff = 0, []
    for i, (p, v) in enumerate(zip(pali, out_lines), 1):
        if p.strip() and strip(p) in model:
            same += 1
            if model[strip(p)][1] != strip(v):
                diff.append((i, model[strip(p)], strip(v)))
    for i, (n, a), b in diff:
        print(f"MODEL DIFF line {i} ({n}):\n  model: {a}\n  4-15:  {b}")
    print(f"lines identical in Pāli with finished chapters: {same}; Vietnamese differs: {len(diff)}")
    return diff


def main():
    debug = "--debug" in sys.argv
    pali, text, errs = build(debug)
    if debug:
        for i, e in errs:
            print(i, e)
        print(len(errs), "errors")
        return
    S.check_cross_book()
    A.check_cross_book()
    D.check_cross_book()
    B5.check_cross_book()
    T.check_cross_book()
    Q.check_cross_book()
    check_cross_book()
    assert tikaduka_noun("kusala", "hetu") == "hiện tượng vừa thiện vừa là gốc rễ"
    assert tikaduka_noun("kusala", "zhs") == "hiện tượng vừa thiện, vừa là gốc rễ, vừa có gốc rễ"
    out_lines = text.split("\n")
    assert len(out_lines) == len(pali)
    assert all(bool(a.strip()) == bool(b.strip()) for a, b in zip(pali, out_lines))
    fb = Q.check_family_b()
    diff = check_model(pali, out_lines)
    probs = S.check_lines(pali, text, CH)
    for p, v in zip([x for x in pali if x.strip()], [x for x in out_lines if x.strip()]):
        pl = p.replace("…Pe…", "…pe…").replace("…pe. …", "…pe…")
        if pl.count("…pe…") + pl.replace("…pe…", "").count("…") != v.count("…"):
            probs.append(f"ellipsis count differs: {v[:90]!r}")
        if p.count("(") != v.count("(") or p.count(")") != v.count(")"):
            probs.append(f"bracket count differs: {v[:90]!r}")
        if "sinh khởi sinh khởi" in v or "sinh ra sinh khởi" in v or "hòa lẫn lẫn" in v or " là là " in v:
            probs.append(f"doubled word: {v[:90]!r}")
    for p in probs[:60]:
        print("PROBLEM", p)
    print(f"{len(probs)} problems, {len(diff)} model differences, {len(fb)} family-B differences")
    if probs or diff or fb:
        sys.exit(1)
    S._write(S.OUT_DIR / CH, text)
    segs = len(re.findall(r"\^[0-9A-Za-z-]+\s*$", text, flags=re.M))
    print(f"wrote {CH}: {len(out_lines)} lines, {segs} segments; line checks OK")


if __name__ == "__main__":
    main()
