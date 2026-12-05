# -*- coding: utf-8 -*-
"""pi-7 Vietnamese zero-shot builder for 5-02-anuloma-dukaduka.md (Dhammānulome dukadukapaṭṭhānaṃ: the hetu pair
with the other pairs, 1-1 Hetuduka-sahetukadukaṃ … 1-82 Hetuduka-piṭṭhidukaṃ, then the other pairs with the hetu
pair, 2-1 Sahetukaduka-hetudukaṃ … 83-1 Piṭṭhiduka-hetudukaṃ; closes the Anulomapaṭṭhāna).

Mirror of 5-01 (positive Tikatika, build_5-01_vi.py): imports build_sample_vi (S), and through 5-01 family A
(build_1-01A_vi), family B (build_1-01B_vi: the pañhā frame «A làm điều kiện bằng điều kiện X cho B», count lines),
family C (build_1-01C_vi), 4-10 (note clauses, count lines, mahantara pair members), 5-03, 4-16 (cūḷantara members,
«vừa» chain), 4-02 (Paṭicca / pañhā line handlers with the 3-03 chain handler), 4-15 (hetu-cluster members, notes,
run-time hooks into 4-02); also 4-17 (āsava-cluster members), 5-04 (pi-1 bases of every pair member, pair headings)
and the Dukaduka setter 5-08 (DUKADUKA_HEAD, duka_part). This is the positive (anuloma) Dukaduka, so 5-08's
category / heading forms are taken WITHOUT its negation:
    <D1> <D2> dhammo / dhammaṃ / dhammassa  =  hiện tượng vừa <D1> vừa <D2>      (Pāli order)
<D> = the pi-1 matrix wording of the pair member (after «Các hiện tượng », «là» kept, as in the positive Tikaduka /
Dukatika); a member that is itself «vừa X vừa Y» (X ceva Y ca, cittasaṃsaṭṭhasamuṭṭhāna …) merges into one chain
«vừa …, vừa …, vừa …» (4-16 / 4-10 / 5-08); a stacked gocchaka pair (nahetu sahetuka, āsavavippayutta sāsava …) is one
member in its pi-1 wording («không phải là gốc rễ nhưng có gốc rễ», 4-15 / 4-17); a negated compound member
(nocittasaṃsaṭṭhasamuṭṭhāna «không phải vừa X vừa Y») cannot sit inside the chain: «hiện tượng <D1> cũng <D2>»
(5-06 / 5-08 CHAIN_NEG_COMPOUND; here D1 is always the negative «không phải là gốc rễ»).
Their tables are extended at run time only (B.LEX, D.CLAUSE, 4-02's comb_list); nothing in their files changes.

Importing this module writes nothing; run
    python -I -X utf8 -B build_5-02_vi.py            builds the chapter
    python -I -X utf8 -B build_5-02_vi.py --debug    prints the lines no rule covers (writes nothing)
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

M = importlib.import_module("build_5-01_vi")          # positive Tikatika mirror (its run-time hooks included)
A, B, C, D, T, Q, P, K = M.A, M.B, M.C, M.D, M.T, M.Q, M.P, M.K
D8 = importlib.import_module("build_5-08_vi")         # Dukaduka setter (negated)
N4 = D8.N4                                            # 5-04: pi-1 bases of all pair members, pair headings
AS = importlib.import_module("build_4-17_vi")         # āsava-cluster members (pi-1)
CH = "5-02-anuloma-dukaduka.md"
cap, low, join_and = S.cap, S.low, S.join_and

# ================================================================ pair members (positive, pi-1 wording)
MEM = {}          # stem (lower case, multi-word stems with "_") -> (class, Vietnamese)


def _add(stem, cls, vi):
    assert MEM.get(stem, (cls, vi)) == (cls, vi), (stem, MEM[stem], vi)
    MEM[stem] = (cls, vi)


for _st, _cl, _vi in N4.NEG_MEMBERS:                  # 5-04 «na<X>» rows: the base X is the positive member
    _add(_st[2:], _cl, _vi)                           # nahet -> het, nanahet -> nahet, noāsav -> āsav …
_add("saṅkhat", "a", T.PAIR["saṅkhata"])              # 4-16 (5-04 has only naasaṅkhata)
_D_STEM = {"nocittasamuṭṭhāna": ("nocittasamuṭṭhān", "a"), "nocittasahabhū": ("nocittasahabh", "uu"),
           "nocittānuparivatti": ("nocittānuparivatt", "i"),
           "nocittasaṃsaṭṭhasamuṭṭhāna": ("nocittasaṃsaṭṭhasamuṭṭhān", "a"),
           "nocittasaṃsaṭṭhasamuṭṭhānasahabhū": ("nocittasaṃsaṭṭhasamuṭṭhānasahabh", "uu"),
           "nocittasaṃsaṭṭhasamuṭṭhānānuparivatti": ("nocittasaṃsaṭṭhasamuṭṭhānānuparivatt", "i")}
for _k, (_st, _cl) in _D_STEM.items():                # 4-10 (mahantara member b, pi-1)
    _add(_st, _cl, D.PAIR[_k])
_add("cittavisaṃsaṭṭh", "a", D.PAIR["nocittasaṃsaṭṭha"])   # pi-1 cittavisaṃsaṭṭha «không hòa lẫn với tâm» (4-10)
_add("kenaci_naviññeyy", "a", T.PAIR["nakenaci viññeyya"])  # ^7-56-31 «kenaci naviññeyyaṃ» = nakenaci viññeyyaṃ
# the cross-checks with the other setters' tables
assert MEM["het"][1] == P.PAIR["hetu"] and MEM["nahet"][1] == P.PAIR["nahetu"]
for _k in ("sahetuka", "ahetuka", "hetusampayutta", "hetuvippayutta"):
    assert MEM[_k[:-1]][1] == P.PAIR[_k], _k
for _k, _v in T.PAIR.items():
    assert MEM[_k.replace(" ", "_")[:-1]][1] == _v, _k
for _k, _v in D.PAIR.items():
    if _k in ("nocittasaṃsaṭṭha",) or _k in _D_STEM:
        continue
    _st = _k if _k.endswith("upādā") else _k[:-1]
    assert MEM[_st][1] == _v, (_k, MEM[_st], _v)
for _k, _v in AS.PAIR.items():
    if " " not in _k:
        assert MEM[_k.replace("a{E}", "")][1] == _v, _k

# compound members (one member, several Pāli words): (pattern with {cls:stem} slots, Vietnamese)
# «X ceva Y ca» (pi-1 ^1-M2-4 / 5 / 17 / 18) and the stacked gocchaka pairs (pi-1 ^1-1087 / 1088 / 1116 / 1476)
CEVA = [("het", "u", "sahetuk", "a", "ca", P.PAIR["zhs"]), ("sahetuk", "a", "het", "u", "na", P.PAIR["zsn"]),
        ("het", "u", "hetusampayutt", "a", "ca", P.PAIR["zhh"]), ("hetusampayutt", "a", "het", "u", "na", P.PAIR["zhn"]),
        ("āsav", "a", "sāsav", "a", "ca", AS.PAIR["āsava{E} ceva sāsava{E} ca"]),
        ("sāsav", "a", "āsav", "a", "no", AS.PAIR["sāsava{E} ceva no ca āsava{E}"]),
        ("āsav", "a", "āsavasampayutt", "a", "ca", AS.PAIR["āsava{E} ceva āsavasampayutta{E} ca"]),
        ("āsavasampayutt", "a", "āsav", "a", "no", AS.PAIR["āsavasampayutta{E} ceva no ca āsava{E}"])]
STACK = [("nahet", "u", "sahetuk", "a", P.PAIR["zns"]), ("nahet", "u", "ahetuk", "a", P.PAIR["zna"]),
         ("āsavavippayutt", "a", "sāsav", "a", AS.PAIR["āsavavippayutta{E} sāsava{E}"]),
         ("āsavavippayutt", "a", "anāsav", "a", AS.PAIR["āsavavippayutta{E} anāsava{E}"])]
GLUED = {"nahetusahetuk": ("a", P.PAIR["zns"])}       # 6-1 «Nahetusahetukaṃ nahetuṃ» (one word)

END = {   # class -> case -> (base, with «ca» (closes a list item), «ceva» form)
    "a": {"acc": ("aṃ", "añca", "añceva"), "nom": ("o", "o ca", "o ceva"), "gen": ("assa", "assa ca", "assa ceva")},
    "u": {"acc": ("uṃ", "uñca", "uñceva"), "nom": ("u", "u ca", "u ceva"), "gen": ("ussa", "ussa ca", "ussa ceva")},
    "ii": {"acc": ("iṃ", "iñca", None), "nom": ("ī", "ī ca", None), "gen": ("issa", "issa ca", None)},
    "uu": {"acc": ("uṃ", "uñca", None), "nom": ("ū", "ū ca", None), "gen": ("uno", "uno ca", None)},
    "i": {"acc": ("iṃ", "iñca", None), "nom": ("ī", "ī ca", None), "gen": ("ino", "ino ca", None)},
    "ind": {"acc": ("", " ca", None), "nom": ("", " ca", None), "gen": ("", " ca", None)},
}
PHRASE = {"acc": {}, "nom": {}, "gen": {}}            # case -> Pāli phrase (lower case) -> (Vietnamese, closes item)


def _ph(case, key, vi, closes):
    key = key.replace("_", " ")
    assert PHRASE[case].get(key, (vi, closes)) == (vi, closes), (case, key)
    PHRASE[case][key] = (vi, closes)


for _case in PHRASE:
    for _st, (_cl, _vi) in list(MEM.items()) + list(GLUED.items()):
        _b, _ca, _ce = END[_cl][_case]
        _ph(_case, _st + _b, _vi, False)
        _ph(_case, _st + _ca, _vi, True)
    for _s1, _c1, _s2, _c2, _j, _vi in CEVA:
        _e1, _e2 = END[_c1][_case], END[_c2][_case]
        if _j == "ca":                                 # X ceva Y ca (the nominative also without the final «ca»)
            if _case == "acc":
                _ph(_case, f"{_s1}{_e1[2]} {_s2}{_e2[1]}", _vi, False)
            else:
                _ph(_case, f"{_s1}{_e1[0]} ceva {_s2}{_e2[0]} ca", _vi, False)
                _ph(_case, f"{_s1}{_e1[0]} ceva {_s2}{_e2[0]}", _vi, False)
        else:                                          # X ceva na / no ca Y
            _first = f"{_s1}{_e1[2]}" if _case == "acc" else f"{_s1}{_e1[0]} ceva"
            _ph(_case, f"{_first} {_j} ca {_s2}{_e2[0]}", _vi, False)
    for _s1, _c1, _s2, _c2, _vi in STACK:
        _e1, _e2 = END[_c1][_case], END[_c2][_case]
        _ph(_case, f"{_s1}{_e1[0]} {_s2}{_e2[0]}", _vi, False)
        _ph(_case, f"{_s1}{_e1[0]} {_s2}{_e2[1]}", _vi, True)
_PH_WORDS = {c: sorted(((k.split(), v) for k, v in PHRASE[c].items()), key=lambda x: -len(x[0])) for c in PHRASE}

CHAIN_NEG_COMPOUND = "{t} cũng {d}"                   # = 5-06 / 5-08 (negated compound member)
assert D8.N6.CHAIN_NEG_COMPOUND == CHAIN_NEG_COMPOUND


def dukaduka_pred(d1, d2):
    """«vừa là gốc rễ vừa có gốc rễ»; «vừa …» members merge into one chain «vừa …, vừa …, vừa …»"""
    if d2.startswith("không phải vừa ") or d1.startswith("không phải vừa "):
        assert d1.startswith("không phải ") and d2.startswith("không phải "), (d1, d2)
        return CHAIN_NEG_COMPOUND.format(t=d1, d=d2)
    pieces = []
    for d in (d1, d2):
        pieces += d[len("vừa "):].split(" vừa ") if d.startswith("vừa ") else [d]
    if len(pieces) == 2:
        return T.COMBINED_PRED.format(t=pieces[0], d=pieces[1])          # «vừa {t} vừa {d}»
    return ", ".join("vừa " + p for p in pieces)


def dukaduka_noun(d1, d2):
    return D8.DUKADUKA_NOUN.format(a=dukaduka_pred(d1, d2))


SPELL = [("no parāmās", "noparāmās")]                 # ^7-56-43 «hetu no parāmāso» = noparāmāso (spacing)


def _norm(text):
    t = low(text.strip()).replace("naca ", "na ca ")   # A.normalize glues «na ca» (undone here, as 4-15)
    for a, b in SPELL:
        t = t.replace(a, b)
    return t


def _parses(words, case, i=0):
    """all segmentations of words[i:] into member phrases -> list of [(vi, closes), …]"""
    if i == len(words):
        return [[]]
    out = []
    for ph, val in _PH_WORDS[case]:
        if words[i:i + len(ph)] == ph:
            for rest in _parses(words, case, i + len(ph)):
                out.append([val] + rest)
    return out


def comb_items(text, case):
    """'Hetuṃ sahetukañca nahetuṃ sahetukañca' -> [«hiện tượng vừa … vừa …», …]: every item has two members"""
    words = _norm(text).split()
    results = set()
    for parse in _parses(words, case):
        items, cur = [], []
        for vi, closes in parse:
            cur.append(vi)
            if closes:
                items.append(cur)
                cur = []
        if cur:
            items.append(cur)
        if all(len(it) == 2 for it in items):
            results.add(tuple(dukaduka_noun(*it) for it in items))
    if len(results) != 1:
        raise ValueError(f"{len(results)} readings of the category words ({case}) {text!r}: {sorted(results)[:3]}")
    return list(results.pop())


def comb_list(text, case):
    return join_and(comb_items(text, case))


Q.comb_list = comb_list                               # 4-02's Paṭicca handler parses this chapter's items (run time)


def _register_b():
    """family B lexicon: subjects «D1 D2 dhammo», datives «D1 D2 dhammassa», lists «… ca … ca dhammā / dhammassa»
    (the hetu / nahetu pairs with the single-word members of this chapter's pañhā lines)"""
    firsts = ("het", "nahet")
    for s2 in ("sahetuk", "ahetuk", "hetusampayutt", "hetuvippayutt", "sappaccay"):
        c2, v2 = MEM[s2]
        for s1 in firsts:
            c1, v1 = MEM[s1]
            n = dukaduka_noun(v1, v2)
            B.nom(f"{s1}{END[c1]['nom'][0]} {s2}{END[c2]['nom'][0]} dhammo", n, True)
            B.dat(f"{s1}{END[c1]['gen'][0]} {s2}{END[c2]['gen'][0]} dhammassa", n)
        (ca, va), (cb, vb) = MEM["het"], MEM["nahet"]
        na, nb = dukaduka_noun(va, v2), dukaduka_noun(vb, v2)
        B.nom(f"het{END[ca]['nom'][0]} {s2}{END[c2]['nom'][1]} nahet{END[cb]['nom'][0]} {s2}{END[c2]['nom'][1]} "
              f"dhammā", join_and([na, nb]))
        # two members on one dhammassa: «cho A và B» (= build_1-01B_vi / 4-15; harmonise 2026-11-27)
        B.dat(f"het{END[ca]['gen'][0]} {s2}{END[c2]['gen'][1]} nahet{END[cb]['gen'][0]} {s2}{END[c2]['gen'][1]} "
              f"dhammassa", join_and([na, nb]))


_register_b()
B.LEX_KEYS[:] = sorted(B.LEX, key=len, reverse=True)

# ================================================================ headings
DIVISION = "Các quan hệ điều kiện theo bộ đôi với bộ đôi trong chiều thuận theo hiện tượng"
# terms «Dukadukapaṭṭhānaṃ = Các quan hệ điều kiện theo bộ đôi với bộ đôi» + 5-01's «… trong chiều thuận theo hiện tượng»
assert M.DIVISION == "Các quan hệ điều kiện theo bộ ba với bộ ba trong chiều thuận theo hiện tượng"
DUKADUKA_HEAD = D8.DUKADUKA_HEAD                      # «{t} với {d}»
PADA_X = {"Sahetuka": P.PAIR["sahetuka"], "Ahetuka": P.PAIR["ahetuka"]}   # Xpadaṃ «Thuật ngữ <pi-1 member>» (4-15)
assert P.PADA_X["Ahetuka"] == PADA_X["Ahetuka"]
GROUP = {"saññojanādiduka": D8.duka_part("saññojanādidukāni")}   # «20-1. Saññojanādiduka-…» (compound stem)


def duka_part(word):
    """'Hetuduka' / 'sahetukadukaṃ' / 'āsavagocchaka' / 'saññojanādidukāni' -> name (capitalised)"""
    w = low(word)
    w = w[:-1] if w.endswith("ṃ") else w
    if w in GROUP:
        return GROUP[w]
    if w in D8._PART:
        return D8.duka_part(w)
    if w.endswith("gocchaka"):
        return S.translate_heading_text(cap(w) + "ṃ")             # «Nhóm về sự bám víu» (sample / pi-1)
    m = re.fullmatch(r"(?P<x>\S+)duka", w)
    if m and cap(m["x"]) in N4.DUKA_X:
        return S.DUKA_NAME.format(x=N4.DUKA_X[cap(m["x"])])       # 5-04 pair headings (coordinator rule)
    raise ValueError(f"unknown pair name: {word!r}")


def heading(text):
    if text == "Dhammānulome dukadukapaṭṭhānaṃ":
        return DIVISION
    m = re.fullmatch(r"(?P<num>\d+(?:-\d+)*\. )(?P<t>.+)", text)      # «1-1.», «1-19-53.», «69-74-1.»: digits stay
    if m:
        return m["num"] + heading(m["t"])
    m = re.fullmatch(r"(?P<x>\S+?)padaṃ", text)
    if m and m["x"] in PADA_X:
        return S.PADA.format(x=PADA_X[m["x"]])
    m = re.fullmatch(r"(?P<a>[^-\s]+)-(?P<b>[^-\s]+)", text)
    if m and not text.endswith("paccayā"):
        return DUKADUKA_HEAD.format(t=duka_part(m["a"]), d=low(duka_part(m["b"])))
    return M.heading(text)                            # Paṭiccavārādi, Paccayacatukkaṃ, Hetu-ārammaṇapaccayā …


CLOSE = D.CLOSE                                       # «{x} đã hoàn tất.»
HETU = duka_part("Hetuduka")


def _hd(x):
    return DUKADUKA_HEAD.format(t=HETU, d=low(duka_part(x)))


CLOSE_X = {
    "Cūḷantaradukaṃ niṭṭhitaṃ.": CLOSE.format(x=duka_part("cūḷantaraduka")),
    "Hetudukaāsavagocchakaṃ niṭṭhitaṃ.": CLOSE.format(x=_hd("āsavagocchaka")),
    "Hetudukaparāmāsagocchakaṃ niṭṭhitaṃ.": CLOSE.format(x=_hd("parāmāsagocchaka")),
    "Hetudukamahantaradukaṃ niṭṭhitaṃ.": CLOSE.format(x=_hd("mahantaraduka")),
    "Hetudukapiṭṭhidukaṃ niṭṭhitaṃ.": CLOSE.format(x=_hd("piṭṭhiduka")),
    "Dhammānulome dukadukapaṭṭhānaṃ niṭṭhitaṃ.": CLOSE.format(x=DIVISION),
    "Anulomapaṭṭhānaṃ niṭṭhitaṃ.": CLOSE.format(x=f"{S.BOOK_TITLE} {S.VERSE_MODE['anuloma']}"),
    # = 5-08 «Paccanīyapaṭṭhānaṃ niṭṭhitaṃ.» with the mode word «trong chiều thuận» (coordinator rule)
}
assert D8.text_line("Paccanīyapaṭṭhānaṃ niṭṭhitaṃ.") == \
    CLOSE.format(x=f"{S.BOOK_TITLE} {S.VERSE_MODE['paccanīya']}")

# ================================================================ notes (extend 4-10's clause table at run time)
SAHA = low(S.SECTION["Sahajātavāro"])
SAMPAY = low(S.SECTION["Sampayuttavāro"])
PATICCAV = low(S.SECTION["Paṭiccavāro"])
PANHAV = low(S.SECTION["Pañhāvāro"])
VARA5_L = list(P.VARA5_L)                             # the five vāras (sahajāta … sampayutta)
VITTH = D.VITTHARETABBA                               # «nên được trình bày chi tiết»
EVAM_V = C.VERB_EVAM["vitthāretabbaṃ"]               # «nên được trình bày chi tiết như vậy»
NOT_VIPAKA = "không có " + S.cond_name("vipāka")      # vipākaṃ natthi (family A NATTHI_IN «không có điều kiện …»)
NEW_CLAUSE = {
    # five vāras in full: «…, mục về sự hòa lẫn và mục về sự gắn liền» (never «hòa lẫn lẫn»; = 4-02 ALL5 / 4-15)
    "sahajātavārampi paccayavārampi nissayavārampi saṃsaṭṭhavārampi sampayuttavārampi paṭiccavārasadisaṃ":
        f"cả {join_and(VARA5_L)} đều giống như {PATICCAV}",
    "sahajātavārampi…pe… pañhāvārampi evaṃ vitthāretabbaṃ": f"cả {SAHA}… lẫn {PANHAV} đều {EVAM_V}",   # = 4-18
    "sahajātavārampi…pe… sampayuttavārampi pañhāvārampi paṭiccavārasadisaṃ vitthāretabbaṃ":
        f"cả {SAHA}… {SAMPAY} lẫn {PANHAV} đều {VITTH} giống như {PATICCAV}",   # 5-01 three vāras + 4-15 frame
    "pañhāvārampi evaṃ vitthāretabbaṃ": f"{PANHAV} cũng {EVAM_V}",
    "sabbattha gocchakaṃ vitthāretabbaṃ": f"ở mọi chỗ, nhóm đều {VITTH}",
    "vipākaṃ natthi": NOT_VIPAKA,
}
assert low(A.note("(Āsevanamūlake vipākaṃ natthi.)")).endswith(NOT_VIPAKA + ".)")
assert Q.ALL5 == f"cả {join_and(VARA5_L)} đều {VITTH} giống như {PATICCAV}"
_B18 = importlib.import_module("build_4-18_vi")
assert _B18.BOTH_EVAM == cap(NEW_CLAUSE["sahajātavārampi…pe… pañhāvārampi evaṃ vitthāretabbaṃ"])
for _k, _v in NEW_CLAUSE.items():
    assert _k not in D.CLAUSE or D.CLAUSE[_k] == _v, (_k, D.CLAUSE.get(_k))
D.CLAUSE.update(NEW_CLAUSE)
note = P.note                                         # 4-10 / 4-02 clauses first, then family A

# ================================================================ lines
SLIPS = [   # plain slips, rendered as meant (listed in notes-5-02.md)
    ("upanissaye nava avigate nava", "upanissaye nava, avigate nava"),         # ^7-56-8 comma missing
]
FRAG_SEP = re.compile(r"(?<=paṭicca)(…pe…|…) ")       # «A dhammaṃ paṭicca…pe… B dhammaṃ paṭicca …»
FRAG = re.compile(r"(?P<a>.+?) dhammaṃ paṭicca")


def frag_sentence(s):
    """fragment runs «A dhammaṃ paṭicca…pe… B dhammaṃ paṭicca…(pe…)(.)», the last fragment possibly a full frame,
    a note possibly after the last «…»: «tùy thuộc vào A… tùy thuộc vào B…» (2-09 / 5-06 / 5-08 fragments)"""
    after = ""
    m = re.fullmatch(r"(?P<b>.+?…) (?P<n>\([^()]+\)\.?)", s)          # «paṭicca… (sabbattha nava).»
    if m:
        s, after = m["b"], " " + note(m["n"])
    end = ""
    m = re.fullmatch(r"(?P<b>.+?paṭicca)(?P<e>…(?:pe…)?)\.?", s)       # trailing «paṭicca…», «…pe…», «…pe….»
    if m:
        s, end = m["b"], "…"
    parts = FRAG_SEP.split(s)
    out = []
    for i, p in enumerate(parts):
        if i % 2:
            out.append("… ")
            continue
        fm = FRAG.fullmatch(p)
        if fm:
            out.append(S.PATICCA.format(a=comb_list(fm["a"], "acc")))
        else:                                          # the last fragment is a full frame
            assert i == len(parts) - 1 and not end, s
            v = Q.paticca_sentence(p)
            out.append(low(v[:1]) + v[1:])
    return cap("".join(out)) + end + after


def text_line(t):
    for a, b in SLIPS:
        t = t.replace(a, b)
    if t in CLOSE_X:
        return CLOSE_X[t]
    t2 = re.sub(r"(?<=\S) +(…)", r"\1", t)            # «paṭicca …pe…» (^7-56-43): no space before … (= 4-02)
    if "paṭicca…" in t2:
        out = []
        for s in B.split_sents(t2.strip()):
            if re.fullmatch(r"\(\d+\)\.?", s):
                out.append(s)
            elif s.startswith("("):
                out.append(note(s))
            elif "paṭicca…" in s:
                out.append(frag_sentence(s))
            else:
                out.append(Q.paticca_sentence(s))
        return " ".join(out)
    return P.text_line(t)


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
        except (ValueError, KeyError, IndexError, TypeError, AttributeError, AssertionError) as e:
            if not debug:
                raise
            errs.append((i, f"{type(e).__name__}: {str(e)[:250]}"))
            out.append("ERR")
    return lines, unicodedata.normalize("NFC", "\n".join(out)), errs


# ================================================================ checks
P1 = "Các hiện tượng "
CROSS_BOOK = sorted({(P1 + v, 1) for _st, (_c, v) in MEM.items() if "thể được một loại thức" not in v}
                    | {(P1 + v, 1) for *_x, v in CEVA}
                    | {(v, 1) for *_x, v in STACK}                  # pi-1 ^1-1087 / 1088 / 1116 / 1476 (prose)
                    | {("Bộ đôi về thế gian", 2), ("Bộ đôi cuối", 1), ("Nhóm về sự bám víu", 1),
                       ("Nhóm về phiền não", 1), ("Nhóm về sự hiểu sai lệch", 1)})
MODELS = ("4-15-tikaduka-hetuduka.md", "4-16-tikaduka-sappaccayaduka.md", "4-17-tikaduka-asavaduka.md",
          "4-18-tikaduka-upadanaduka.md", "4-19-tikaduka-sarammanaduka.md", "4-20-tikaduka-dassanenapahatabbaduka.md",
          "4-21-tikaduka-sauttaraduka.md", "5-01-anuloma-tikatika.md", "5-08-paccaniya-dukaduka.md")


def check_cross_book():
    texts = {b: "\n".join(p.read_text(encoding="utf-8") for p in sorted(S.RAILS_DIR[b].glob("*.md")))
             for b in {b for _, b in CROSS_BOOK}}
    missing = [(s, b) for s, b in CROSS_BOOK if s not in texts[b]]
    for s, b in missing:
        print(f"CROSS-BOOK MISSING in pi-{b}: {s}")
    assert not missing, f"{len(missing)} cross-book strings not found"
    print(f"5-02 cross-book asserts: {len(CROSS_BOOK)} strings found")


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
    T.check_cross_book()
    Q.check_cross_book()
    P.check_cross_book()
    M.check_cross_book()
    D8.check_cross_book()
    check_cross_book()
    # the Dukaduka frame (5-08 without the negation) and its chains
    assert comb_list("hetuṃ sahetukaṃ", "acc") == "hiện tượng vừa là gốc rễ vừa có gốc rễ"
    assert comb_list("hetu hetu ceva sahetuko", "nom") == "hiện tượng vừa là gốc rễ, vừa là gốc rễ, vừa có gốc rễ"
    assert comb_list("nahetuṃ ahetukaṃ nahetuṃ", "acc") == \
        "hiện tượng vừa không phải là gốc rễ và không có gốc rễ vừa không phải là gốc rễ"
    assert comb_list("nahetuṃ nocittasaṃsaṭṭhasamuṭṭhānaṃ", "acc") == \
        "hiện tượng không phải là gốc rễ cũng không phải vừa hòa lẫn với tâm vừa do tâm sinh ra"
    assert comb_list("hetuṃ sahetukañca nahetuṃ sahetukañca", "acc") == \
        "hiện tượng vừa là gốc rễ vừa có gốc rễ và hiện tượng vừa không phải là gốc rễ vừa có gốc rễ"
    out_lines = text.split("\n")
    assert len(out_lines) == len(pali)
    assert all(bool(a.strip()) == bool(b.strip()) for a, b in zip(pali, out_lines))
    fb = Q.check_family_b()
    diff = check_model(pali, out_lines)
    probs = S.check_lines(pali, text, CH)
    for p, v in zip([x for x in pali if x.strip()], [x for x in out_lines if x.strip()]):
        if p.count("…pe…") + p.replace("…pe…", "").count("…") != v.count("…"):
            probs.append(f"ellipsis count differs: {v[:90]!r}")
        if p.count("(") != v.count("(") or p.count(")") != v.count(")"):
            probs.append(f"bracket count differs: {v[:90]!r}")
        if ("sinh khởi sinh khởi" in v or "sinh ra sinh khởi" in v or "hòa lẫn lẫn" in v or " là là " in v
                or " vừa vừa " in v):
            probs.append(f"doubled word: {v[:90]!r}")
    # identical Pāli sentence = identical Vietnamese (within this file)
    seen = {}
    for p, v in zip(pali, out_lines):
        if p.strip() and not p.startswith("#"):
            key = S.ID_TAIL.sub("", p)
            if seen.setdefault(key, S.ID_TAIL.sub("", v)) != S.ID_TAIL.sub("", v):
                probs.append(f"same Pāli line, different Vietnamese: {key[:70]!r}")
    for p in probs[:60]:
        print("PROBLEM", p)
    print(f"{len(probs)} problems, {len(diff)} model differences, {len(fb)} family-B differences")
    if probs or diff or fb:
        sys.exit(1)
    S._write(S.OUT_DIR / CH, text)
    segs = len(re.findall(r"\^[0-9A-Za-z-]+\s*$", text, flags=re.M))
    print(f"wrote {CH}: {len(out_lines)} lines, {segs} segments; line checks OK")


def check_model(pali, out_lines):
    """lines identical in Pāli (IDs aside) with finished chapters must be identical in Vietnamese (= 5-01)"""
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
        print(f"MODEL DIFF line {i} ({n}):\n  model: {a}\n  5-02:  {b}")
    print(f"lines identical in Pāli with finished chapters: {same}; Vietnamese differs: {len(diff)}")
    return diff


if __name__ == "__main__":
    main()
