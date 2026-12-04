# -*- coding: utf-8 -*-
"""pi-7 (Paṭṭhāna) Vietnamese zero-shot: chapter 3-01-hetugocchaka (Hetugocchakaṃ, the six pairs of the root
cluster: Hetu-, Sahetuka-, Hetusampayutta-, Hetusahetuka-, Hetuhetusampayutta-, Nahetusahetukadukaṃ).

Every repeated frame comes from the frame setters (imported, extended in memory only; no other file is edited):
    family A  build_1-01A_vi   Paṭiccavāra frames, distribution phrases, Saṅkhyāvāra count lines, notes
    family C  build_1-01C_vi   vāra relation words, fallback parser, notes
    family B  build_1-01B_vi   Pañhāvāra frame «A làm điều kiện bằng điều kiện X cho B», LEX, prose clauses
    1-03 / 1-05 / 2-04         line drivers, open frames, notes, the moha phrases («si mê», «sự si mê có …»)
What is new here: the members of the six hetu pairs (pi-1 matrix ^1-M2-1 … ^1-M2-6, wording after «Các hiện tượng »,
as 4-10 / 4-16 / 5-04 use them), the root words alobha / adosa / amoha / lobha / dosa / moha (pi-1 core terms), the
pair headings (coordinator rule), and the notes of this chapter (all in notes-3-01.md).

Multi-word Pāli members are merged into one internal token in the Paṭicca-family lines (never written), so the
setters' one-word category parsers apply unchanged; in the Pañhāvāra they are B LEX entries.

    python -I -X utf8 -B build_3-01_vi.py           writes AI_translation/vietnamese/…zeroshot…/3-01-hetugocchaka.md
    python -I -X utf8 -B build_3-01_vi.py --debug   prints the lines no rule covers (writes nothing)
Importing writes nothing.
"""
import importlib
import pathlib
import re
import sys
import unicodedata

HERE = pathlib.Path(r"D:\Work\OpenPecha\abhidhamma-rails\0-INBOX\temp\pipeline\pi-7-vi-ai")
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))
P = importlib.import_module("build_2-04_vi")      # 2-04 (imports and extends 1-03, 1-05, C, A, B)
T3, E, C, A, S, B = P.T3, P.E, P.C, P.A, P.S, P.B
cap, low, join_and = S.cap, S.low, S.join_and

NAME = "3-01-hetugocchaka.md"
PALI = S.PALI_DIR / NAME
OUT = S.OUT_DIR / NAME
K, MB, VAT = S.KHANDHA, S.MAHABHUTA, S.VATTHU
MOHA, MOHA_Q, VU = P.MOHA, P.MOHA_Q, P.VU                   # «si mê» / «sự si mê» / «có sự hoài nghi … hay …»

# ================================================================ the six pairs (pi-1 matrix ^1-M2-1 … ^1-M2-6)
MEM = {   # key -> pi-1 wording after «Các hiện tượng » (internal tokens z… for the two-word members)
    "hetu": "là gốc rễ", "nahetu": "không phải là gốc rễ",                       # ^1-M2-1
    "sahetuka": "có gốc rễ", "ahetuka": "không có gốc rễ",                         # ^1-M2-2
    "hetusampayutta": "gắn liền với gốc rễ", "hetuvippayutta": "không gắn liền với gốc rễ",   # ^1-M2-3
    "zhs": "vừa là gốc rễ vừa có gốc rễ", "zsn": "có gốc rễ nhưng không phải là gốc rễ",      # ^1-M2-4
    "zhh": "vừa là gốc rễ vừa gắn liền với gốc rễ",                                  # ^1-M2-5
    "zhn": "gắn liền với gốc rễ nhưng không phải là gốc rễ",
    "zns": "không phải là gốc rễ nhưng có gốc rễ",                                   # ^1-M2-6 (pi-1 ^1-1087)
    "zna": "không phải là gốc rễ và không có gốc rễ",                                # pi-1 ^1-1088
}
PI1_STRINGS = [f"Các hiện tượng {MEM[k]}." for k in ("hetu", "nahetu", "sahetuka", "ahetuka", "hetusampayutta",
                                                      "hetuvippayutta", "zhs", "zsn", "zhh", "zhn")] + [
    "những hiện tượng này không phải là gốc rễ nhưng có gốc rễ",
    "những hiện tượng này không phải là gốc rễ và không có gốc rễ"]
DUKA_X = {   # pair headings (coordinator rule; = 5-04 DUKA_X): «là N» member -> bare noun, else «những gì …»
    "Hetu": "gốc rễ", "Sahetuka": "những gì " + MEM["sahetuka"], "Hetusampayutta": "những gì " + MEM["hetusampayutta"],
    "Hetusahetuka": "những gì " + MEM["zhs"], "Hetuhetusampayutta": "những gì " + MEM["zhh"],
    "Nahetusahetuka": "những gì " + MEM["zns"],
}
ACC_F = {"hetu":("hetuṃ", "hetuñca"), "nahetu": ("nahetuṃ", "nahetuñca"),
         "sahetuka": ("sahetukaṃ", "sahetukañca"), "ahetuka": ("ahetukaṃ", "ahetukañca"),
         "hetusampayutta": ("hetusampayuttaṃ", "hetusampayuttañca"), "hetuvippayutta": ("hetuvippayuttaṃ",),
         "zhs": ("zhsaṃ",), "zsn": ("zsnaṃ",), "zhh": ("zhhaṃ",), "zhn": ("zhnaṃ",), "zns": ("znsaṃ",),
         "zna": ("znaaṃ",)}
NOM_F = {"hetu": "hetu", "nahetu": "nahetu", "sahetuka": "sahetuko", "ahetuka": "ahetuko",
         "hetusampayutta": "hetusampayutto", "hetuvippayutta": "hetuvippayutto", "zhs": "zhso", "zsn": "zsno",
         "zhh": "zhho", "zhn": "zhno", "zns": "znso", "zna": "znao"}
TOKENS = [   # Paṭicca-family lines only (longest first)
    (r"hetuñceva sahetukañca", "zhsaṃ"), (r"hetuñceva hetusampayuttañca", "zhhaṃ"),
    (r"sahetukañceva na ca hetuñca", "zsnaṃ ca"), (r"sahetukañceva na ca hetuṃ", "zsnaṃ"),
    (r"hetusampayuttañceva na ca hetuñca", "zhnaṃ ca"), (r"hetusampayuttañceva na ca hetuṃ", "zhnaṃ"),
    (r"hetu ceva sahetuko ca", "zhso"), (r"hetu ceva hetusampayutto ca", "zhho"),
    (r"sahetuko ceva na ca hetu", "zsno"), (r"hetusampayutto ceva na ca hetu", "zhno"),
    (r"sahetuke ceva na ca hetū", "zsne"),
    (r"nahetuṃ sahetukañca", "znsaṃ ca"), (r"nahetuṃ ahetukañca", "znaaṃ ca"),
    (r"nahetuṃ sahetukaṃ", "znsaṃ"), (r"nahetuṃ ahetukaṃ", "znaaṃ"),
    (r"nahetu sahetuko", "znso"), (r"nahetu ahetuko", "znao"),
    (r"nahetū sahetuke", "znse"), (r"nahetū ahetuke", "znae"),
    (r"nahetū sahetukā", "znsā"), (r"nahetū ahetukā", "znaā"),
]
TOKEN_RE = [(re.compile(r"(?<![^\s(–,;…])" + p + r"(?=[\s,.;…)]|$)", re.I), t) for p, t in TOKENS]


def tokenize(t):
    for rx, tok in TOKEN_RE:
        t = rx.sub(lambda m, tok=tok: cap(tok) if m[0][0].isupper() else tok, t)
    return t


S.CAT.update(MEM)
for _k, _forms in ACC_F.items():
    for _f in _forms:
        S.ACC[_f] = _k
for _k, _f in NOM_F.items():
    S.NOM[_f] = _k

# ----- root words (pi-1 core terms: lobha «tham lam», alobha «sự không tham lam» …; bare moha «si mê» = B / 2-04)
ROOTS = {"alobh": "sự không tham lam", "ados": "sự không sân hận", "amoh": "sự không si mê",
         "lobh": "tham lam", "dos": B.KILESA_W["dos"], "moh": MOHA}
assert ROOTS["dos"] == "sân hận" and ROOTS["moh"] == "si mê"
HETU_W = "gốc rễ"                                            # hetu (a root, as a thing; sample «các gốc rễ»)
HETU_PL = S.SUBJ["hetū"]                                     # «các gốc rễ»
SAMP_PL = f"các {K} gắn liền với chúng"                      # sampayuttakā ca khandhā after other members
SAMP_SG = P.SAMP_SG                                          # «các khối gắn liền với nó»
VIPAKA_AND = "là quả của nghiệp và {c}"                       # vipākaṃ + member (= 1-02 VIPAKA_AND)

# ================================================================ Paṭicca-family tables (family A, in memory)
_q = A.X_ADJ
_q.update({
    "nahetuṃ": MEM["nahetu"], "nahetū": MEM["nahetu"],
    "ahetukaṃ nahetuṃ": f"{P.AHETUKA}, {MEM['nahetu']}",      # two qualifiers: comma (= 1-04 / 2-04)
    "sahetukaṃ": MEM["sahetuka"], "sahetuke": MEM["sahetuka"],
    "ahetukaṃ": MEM["ahetuka"], "ahetuke": MEM["ahetuka"],
    "hetusampayuttaṃ": MEM["hetusampayutta"], "hetusampayutte": MEM["hetusampayutta"],
    "zsnaṃ": MEM["zsn"], "zsne": MEM["zsn"], "znsaṃ": MEM["zns"], "znse": MEM["zns"],
    "znaaṃ": MEM["zna"], "znae": MEM["zna"],
    "vicikicchāsahagataṃ uddhaccasahagataṃ": VU,
    "vipākaṃ sahetukaṃ": VIPAKA_AND.format(c=MEM["sahetuka"]),          # = 1-02 «là quả của nghiệp và …»
    "vipākaṃ ahetukaṃ": VIPAKA_AND.format(c=MEM["ahetuka"]),
})
X_ROOT = {f"{r}aṃ": v for r, v in ROOTS.items()}
P.X_FULL.update(X_ROOT)
P.X_FULL.update({
    "hetuṃ": HETU_W, "hetuṃ dhammaṃ": S.CAT_NOUN.format(a=MEM["hetu"]),
    "pañcaviññāṇaṃ": B.LEX["pañcaviññāṇaṃ"][1],
    "hetuñca nahetuñca khandhe": f"các {K} {MEM['hetu']} và {MEM['nahetu']}",
})
_Y = {f"{r}o": v for r, v in ROOTS.items()}
for _k, _v in list(_Y.items()):
    _Y[_k + " ca"] = _v
_Y.update({
    "hetū": HETU_PL, "hetu ca": HETU_W,
    "sampayuttakā ca khandhā": SAMP_PL,
    "sahetukā khandhā": f"các {K} {MEM['sahetuka']}", "ahetukā khandhā": f"các {K} {MEM['ahetuka']}",
    "znsā khandhā": f"các {K} {MEM['zns']}", "znaā khandhā": f"các {K} {MEM['zna']}",
    "sahetukā cetanā": A.CETANA.format(a=MEM["sahetuka"]), "ahetukā cetanā": A.CETANA.format(a=MEM["ahetuka"]),
    "vicikicchāsahagatā uddhaccasahagatā khandhā": f"các {K} {VU}",
})
A.Y_NP.update(_Y)
_x_phrase_P = A.x_phrase
CONJ_PIECE = {"sampayuttake ca khandhe": SAMP_SG, "mahābhūte ca": f"các {MB}"}


def x_phrase(text):
    """+ conjunctions of roots / aggregates / base / great elements («alobhañca sampayuttake ca khandhe»,
    «nahetuṃ ekaṃ khandhañca hetuñca», «dve khandhe ca alobhañca», «hetuñca mahābhūte ca» …)"""
    t = text.strip()
    if t in P.X_FULL:
        return P.X_FULL[t]
    try:
        return _x_phrase_P(t)
    except (ValueError, KeyError):
        pass
    for k, v in CONJ_PIECE.items():
        t = t.replace(k, "§" + str(list(CONJ_PIECE).index(k)) + "§ ca")
    pieces, cur = [], []
    for w in t.split():
        if w == "ca":
            pieces.append(" ".join(cur))
            cur = []
        elif w.endswith("ñca"):
            cur.append(w[:-3] + "ṃ")
            pieces.append(" ".join(cur))
            cur = []
        else:
            cur.append(w)
    if cur or len(pieces) < 2:
        raise ValueError(f"unknown dependency phrase: {text!r}")
    out = []
    for i, p in enumerate(pieces):
        m = re.fullmatch(r"§(\d)§", p)
        v = list(CONJ_PIECE.values())[int(m[1])] if m else x_phrase(p)
        if m and v == SAMP_SG and i and PL_LAST.search(pieces[i - 1]):
            v = SAMP_PL           # harmonise: after a plural («kilese ca sampayuttake ca khandhe») «… với chúng» (sample)
        out.append(v)
    return join_and(out)


PL_LAST = re.compile(r"(?:e|ū)$")                             # a plural accusative (kilese, āsave, khandhe, hetū …)


def plural_pron(it, out):
    """harmonise 2026-11-27, sample rule («nó» after a singular, «chúng» after a plural, 1-00 / 1-01): what arises
    «X paṭicca sampayuttakā khandhā / cetanā» with X a plural accusative (kilese, saññojane, … khandhe) takes «chúng»"""
    m = re.match(r"(?P<x>.+?) (?:paṭicca|paccayā|nissāya) sampayuttakā (?:khandhā|cetanā)\b", it)
    if m and PL_LAST.search(m["x"]) and not m["x"].endswith("sampayuttake ca khandhe"):
        y = out.find("gắn liền với nó")
        if y >= 0 and not re.search(r"tùy thuộc vào|\blấy\b|nương tựa vào", out[:y]):   # Y stands first
            out = out[:y] + "gắn liền với chúng" + out[y + len("gắn liền với nó"):]
    return out


A.x_phrase = x_phrase

# ================================================================ Pañhāvāra tables (family B, in memory)
CATF = {   # key: (nominative, dative) Pāli of the category noun
    "hetu": ("hetu dhammo", "hetussa dhammassa"), "nahetu": ("nahetu dhammo", "nahetussa dhammassa"),
    "sahetuka": ("sahetuko dhammo", "sahetukassa dhammassa"), "ahetuka": ("ahetuko dhammo", "ahetukassa dhammassa"),
    "zhs": ("hetu ceva sahetuko ca dhammo", "hetussa ceva sahetukassa ca dhammassa"),
    "zsn": ("sahetuko ceva na ca hetu dhammo", "sahetukassa ceva na ca hetussa dhammassa"),
    "zns": ("nahetu sahetuko dhammo", "nahetusahetukassa dhammassa"),
    "zna": ("nahetu ahetuko dhammo", "nahetuahetukassa dhammassa"),
}
for _k, (_n, _d) in CATF.items():
    B.nom(_n, S.CAT_NOUN.format(a=MEM[_k]), True)
    B.dat(_d, S.CAT_NOUN.format(a=MEM[_k]))
for _n, _d, _ks in (("hetu ca nahetu ca dhammā", "hetussa ca nahetussa ca dhammassa", ("hetu", "nahetu")),
                    ("sahetuko ca ahetuko ca dhammā", "sahetukassa ca ahetukassa ca dhammassa", ("sahetuka", "ahetuka")),
                    ("hetu ceva sahetuko ca sahetuko ceva na ca hetu ca dhammā",
                     "hetussa ceva sahetukassa ca sahetukassa ceva na ca hetussa ca dhammassa", ("zhs", "zsn")),
                    ("nahetu sahetuko ca nahetu ahetuko ca dhammā",
                     "nahetusahetukassa ca nahetuahetukassa ca dhammassa", ("zns", "zna"))):
    B.nom(_n, S.cats_vi(list(_ks)))
    B.dat(_d, S.cats_vi(list(_ks)))
B.nom("hetū ca nahetū ca dhammā", S.cats_vi(["hetu", "nahetu"]))     # plural spelling, same words
B.dat("sahetukassa ceva na ca hetussa ca dhammassa", S.CAT_NOUN.format(a=MEM["zsn"]))   # ^7-24-146 stray «ca»
for _r, _v in ROOTS.items():
    B.nom(f"{_r}o", _v, True)
    B.dat(f"{_r}assa", _v)
    B.dat(f"{_r}assa ca", _v)
CUTICITTA, UPAPATTICITTA = "tâm lúc chết", "tâm tái sinh"            # = 1-02
PRON = "§"                                                            # «gắn liền với nó / chúng», set per sentence
# member forms of the noun phrases of the pañhā lines:
#   (key, nom pl, nom sg masc, fem sg, dat pl, neuter sg, gen sg, acc pl, adhipati compound)
FORMS = [
    ("nahetu", ["nahetū"], ["nahetu"], ["nahetu"], ["nahetūnaṃ"], [], [], ["nahetū"], ["nahetu adhipati"]),
    ("sahetuka", ["sahetukā"], ["sahetuko"], ["sahetukā"], ["sahetukānaṃ"], ["sahetukaṃ"], ["sahetukassa"],
     ["sahetuke"], ["sahetukādhipati"]),
    ("ahetuka", ["ahetukā"], ["ahetuko"], ["ahetukā"], ["ahetukānaṃ"], ["ahetukaṃ"], ["ahetukassa"], ["ahetuke"],
     []),
    ("zsn", ["sahetukā ceva na ca hetū"], ["sahetuko ceva na ca hetu"], ["sahetukā ceva na ca hetū"],
     ["sahetukānañceva na ca hetūnaṃ"], [], [], ["sahetuke ceva na ca hetū"], ["sahetuko ceva na ca hetu adhipati"]),
    ("zhs", [], [], [], [], [], [], [], ["hetu ceva sahetukādhipati"]),
    ("zns", ["nahetū sahetukā", "nahetu sahetukā"], ["nahetu sahetuko"], ["nahetu sahetukā"],
     ["nahetusahetukānaṃ"], ["nahetu sahetukaṃ"], ["nahetusahetukassa"], ["nahetū sahetuke"],
     ["nahetusahetukādhipati", "nahetu sahetukādhipati"]),
    ("zna", ["nahetū ahetukā", "nahetu ahetukā"], ["nahetu ahetuko"], ["nahetu ahetukā"], ["nahetuahetukānaṃ"],
     ["nahetu ahetukaṃ"], ["nahetuahetukassa"], ["nahetū ahetuke"], []),
]
for _k, _npl, _nsg, _fem, _dpl, _neu, _gen, _apl, _adh in FORMS:
    _v = MEM[_k]
    for _f in _npl:
        B.nom(f"{_f} khandhā", f"các {K} {_v}")
        B.nom(f"{_f} āhārā", f"các dưỡng chất {_v}")
        B.nom(f"{_f} indriyā", f"các năng lực {_v}")
        B.nom(f"{_f} hetū", f"các gốc rễ {_v}")
        B.nom(f"purimā purimā {_f} khandhā", f"các {K} {_v} trước, trước nữa")
        B.nom(f"pacchājātā {_f} khandhā", f"các {K} {_v} sinh ra sau")
        B.nom(f"{_f} khandhā ca mahābhūtā ca", f"các {K} {_v} và các {MB}")
        B.nom(f"{_f} khandhā ca kabaḷīkāro āhāro ca", f"các {K} {_v} và thức ăn trong vai trò dưỡng chất")
        B.nom(f"{_f} khandhā ca rūpajīvitindriyañca", f"các {K} {_v} và năng lực sống thuộc vật chất")
        B.nom(f"{_f} khandhā ca moho ca", f"các {K} {_v} và {MOHA}")
        B.nom(f"pacchājātā {_f} khandhā ca moho ca", f"các {K} {_v} và {MOHA} sinh ra sau")   # = 2-04
        B.nom(f"vipākā {_f} khandhā", f"các {K} {VIPAKA_AND.format(c=_v)}")
        B.NOMY[f"{_f} khandhā"] = f"các {K} {_v}"
        B.NOMY[f"{_f} khandhā ca moho ca"] = f"các {K} {_v} và {MOHA}"
    for _f in _nsg:
        B.nom(f"{_f} eko khandho", f"một {K} {_v}", True)
        B.nom(f"{_f} eko khandho ca vatthu ca", f"một {K} {_v} và {VAT}", True)
        B.nom(f"vipāko {_f} eko khandho", f"một {K} {VIPAKA_AND.format(c=_v)}", True)
        B.NOMY[f"{_f} vipāko"] = f"quả của nghiệp {_v}"
    for _f in _fem:
        B.nom(f"{_f} cetanā", A.CETANA.format(a=_v), True)
    for _f in _dpl:
        B.dat(f"{_f} khandhānaṃ", f"các {K} {_v}")
        B.dat(f"pacchimānaṃ pacchimānaṃ {_f} khandhānaṃ", f"các {K} {_v} sau, sau nữa")
        B.dat(f"vipākānaṃ {_f} khandhānaṃ", f"các {K} {VIPAKA_AND.format(c=_v)}")
    for _f in _neu:
        B.nom(f"{_f} cuticittaṃ", f"{CUTICITTA} {_v}", True)
        B.nom(f"{_f} bhavaṅgaṃ", f"{B.BHAVANGA} {_v}", True)
    for _f in _gen:
        B.dat(f"{_f} upapatticittassa", f"{UPAPATTICITTA} {_v}")
        B.dat(f"{_f} bhavaṅgassa", f"{B.BHAVANGA} {_v}")
        B.dat(f"{_f} vuṭṭhānassa", f"{B.VUTTHANA} {_v}")
    for _f in _apl:
        B.ACC[f"{_f} khandhe"] = f"các {K} {_v}"
        B.ACC[f"{_f} pahīne kilese"] = f"các phiền não {_v} đã được dứt bỏ"      # = 2-04
        B.ACC[f"{_f} khandhe ca mohañca"] = f"các {K} {_v} và {MOHA}"
    for _f in _adh:
        B.nom(_f, f"yếu tố chủ đạo {_v}", True)                                  # = B «yếu tố chủ đạo thiện»
B.nom("ahetukāni jhānaṅgāni", f"các chi phần của tầng thiền {MEM['ahetuka']}")
# the roots themselves (hetu member: «gốc rễ»; sample «các gốc rễ»)
for _n, _v, _sg in (("hetū", HETU_PL, False), ("hetu adhipati", f"yếu tố chủ đạo {MEM['hetu']}", True),
                    ("purimā purimā hetū", f"{HETU_PL} trước, trước nữa", False),
                    ("pacchājātā hetū", f"{HETU_PL} sinh ra sau", False),
                    ("sahetukā hetū", f"các gốc rễ {MEM['sahetuka']}", False),
                    ("hetū ca sampayuttakā ca khandhā", f"{HETU_PL} và {SAMP_PL}", False),
                    ("purimā purimā hetū ca sampayuttakā ca khandhā", f"{HETU_PL} trước, trước nữa và {SAMP_PL}", False),
                    ("pacchājātā hetū ca sampayuttakā ca khandhā", f"{HETU_PL} sinh ra sau và {SAMP_PL}", False),
                    ("hetū ca mahābhūtā ca", f"{HETU_PL} và các {MB}", False),
                    ("hetū ca kabaḷīkāro āhāro ca", f"{HETU_PL} và thức ăn trong vai trò dưỡng chất", False),
                    ("hetū ca rūpajīvitindriyañca", f"{HETU_PL} và năng lực sống thuộc vật chất", False),
                    ("hetū ca vatthu ca", f"{HETU_PL} và {VAT}", False),
                    ("nahetu eko khandho ca hetū ca", f"một {K} {MEM['nahetu']} và {HETU_PL}", False),
                    ("moho ca", MOHA, True)):
    B.nom(_n, _v, _sg)
for _r in ("alobh", "lobh"):
    B.nom(f"{_r}o ca sampayuttakā ca khandhā", f"{ROOTS[_r]} và {SAMP_SG}")
    B.nom(f"{_r}o ca vatthu ca", f"{ROOTS[_r]} và {VAT}")
    B.nom(f"nahetu eko khandho ca {_r}o ca", f"một {K} {MEM['nahetu']} và {ROOTS[_r]}")
B.nom("vipāko alobho", f"{ROOTS['alobh']} là quả của nghiệp", True)          # = B «… là quả của nghiệp»
for _n, _v in (("hetūnaṃ", HETU_PL), ("hetūnañca", HETU_PL), ("pacchimānaṃ pacchimānaṃ hetūnaṃ",
                                                                f"{HETU_PL} sau, sau nữa"),
               ("sampayuttakānaṃ hetūnaṃ", f"các gốc rễ gắn liền với {PRON}"),
               ("vipākānaṃ hetūnaṃ", f"các gốc rễ là quả của nghiệp"),
               ("vicikicchāsahagatassa uddhaccasahagatassa mohassa", f"{MOHA_Q} {VU}"),
               ("vicikicchāsahagatānaṃ uddhaccasahagatānaṃ khandhānaṃ", f"các {K} {VU}"),
               ("pacchimānaṃ pacchimānaṃ vicikicchāsahagatānaṃ uddhaccasahagatānaṃ khandhānaṃ",
                f"các {K} {VU} sau, sau nữa")):
    B.dat(_n, _v)
LEX_DYN2 = "sampayuttakānañca khandhānaṃ"                      # after another dative: «… với chúng» (sample rule)
B.dat(LEX_DYN2, SAMP_PL)
# harmonise 2026-11-27: after ONE singular dative («cittassa / cakkhuviññāṇassa / parāmāsassa ca sampayuttakānañca
# khandhānaṃ») the pronoun is «nó», as the approved sample 1-00 («… cho yếu tố thức qua mắt và cho các hiện tượng gắn
# liền với nó»); after a plural dative or a run of two or more datives it stays «chúng»
_SG_DAT = re.compile(r"(?:assa|ssa|āya|uyā|iyā|ino|uno)(?: ca)?$")
_REV = {"n": -1, "m": {}}
_scan_b = B.scan


def _lex_key(t):
    if _REV["n"] != len(B.LEX) or id(t) not in _REV["m"]:
        _REV["m"], _REV["n"] = {id(v): k for k, v in B.LEX.items()}, len(B.LEX)
    return _REV["m"].get(id(t))


def scan_dyn2(text):
    toks = _scan_b(text)
    for i, t in enumerate(toks):
        if t[0] != "DAT" or _lex_key(t) != LEX_DYN2:
            continue
        dats, j = [], i - 1
        while j >= 0 and (toks[j][0] in ("DAT", "DYN") or (toks[j][0] == "SEP" and toks[j][1] in (" ", ", "))):
            if toks[j][0] != "SEP":
                dats.append(toks[j])
            j -= 1
        if len(dats) == 1 and dats[0][0] == "DAT" and _SG_DAT.search(_lex_key(dats[0]) or ""):
            toks[i] = ("DAT", SAMP_SG)
    return toks


B.scan = scan_dyn2
B.nom("phalaṃ", B.PHALA, True)                                   # = 1-02
for _n, _v, _sg in (("vicikicchāsahagatā uddhaccasahagatā khandhā", f"các {K} {VU}", False),
                    ("vicikicchāsahagatā uddhaccasahagatā khandhā ca moho ca", f"các {K} {VU} và {MOHA}", False),
                    ("purimā purimā vicikicchāsahagatā uddhaccasahagatā khandhā", f"các {K} {VU} trước, trước nữa",
                     False),
                    ("purimā purimā vicikicchāsahagatā uddhaccasahagatā khandhā ca moho ca",
                     f"các {K} {VU} và {MOHA} trước, trước nữa", False),                      # = 2-04
                    ("pacchājātā vicikicchāsahagatā uddhaccasahagatā khandhā ca moho ca",
                     f"các {K} {VU} và {MOHA} sinh ra sau", False),
                    ("vicikicchāsahagatā uddhaccasahagatā khandhā ca vatthu ca", f"các {K} {VU} và {VAT}", False),
                    ("vicikicchāsahagato uddhaccasahagato eko khandho", f"một {K} {VU}", True),
                    ("vicikicchāsahagato uddhaccasahagato eko khandho ca moho ca", f"một {K} {VU} và {MOHA}", True),
                    ("vicikicchāsahagato uddhaccasahagato eko khandho ca vatthu ca", f"một {K} {VU} và {VAT}", True),
                    ("bhojanaṃ, senāsanaṃ, moho ca", f"{B.BHOJANA}, {B.SENASANA} và {MOHA}", True),
                    ("kāyikaṃ sukhaṃ moho ca", f"{B.SUKHA_K} và {MOHA}", True)):
    B.nom(_n, _v, _sg)
B.NOMY.update({
    "hetū": HETU_PL, "hetū ca sampayuttakā ca khandhā": f"{HETU_PL} và {SAMP_PL}",
    "vicikicchāsahagatā uddhaccasahagatā khandhā ca moho ca": f"các {K} {VU} và {MOHA}",
    "ahetukā khandhā ca moho ca": f"các {K} {MEM['ahetuka']} và {MOHA}",
})
B.ACC.update({
    "hetuṃ": HETU_W, "hetuñca sampayuttake ca khandhe": f"{HETU_W} và {SAMP_SG}",
    "hetū ca sampayuttake ca khandhe": f"{HETU_PL} và {SAMP_PL}",         # ^7-24-141 «hetū ca» (as written)
    "vicikicchāsahagate uddhaccasahagate khandhe ca mohañca": f"các {K} {VU} và {MOHA}",
    "ahetuke khandhe ca mohañca": f"các {K} {MEM['ahetuka']} và {MOHA}",
})
B.SAMANGI_C.update({"nahetu": MEM["nahetu"], "sahetuka": MEM["sahetuka"], "ahetuka": MEM["ahetuka"],
                    "nahetusahetuka": MEM["zns"], "nahetuahetuka": MEM["zna"]})
B.NOMY["nahetū khandhā ca hetū ca"] = f"các {K} {MEM['nahetu']} và {HETU_PL}"
B.ACC["pubbe"] = "trước đây"
for _m in ("bāhiraṃ", "āhārasamuṭṭhānaṃ", "utusamuṭṭhānaṃ"):              # «…pe… bāhiraṃ… …» (modifier alone; = 2-04)
    B.LEX.setdefault(_m, ("PRE", S.MOD[_m]))
B.LEX["sahajātādhipati"] = ("LABEL", B.LABELS["sahajātādhipati"] + ",")   # ^7-24-22 label without its dash
# cut short (the head noun of the same sentence supplied; reported in the notes)
B.nom("sahetuko", f"một {K} {MEM['sahetuka']}", True)                   # ^7-24-116 «paṭisandhikkhaṇe sahetuko…pe…»
B.dat("purejātassa", "thân này đã sinh ra trước")                       # ^7-24-193 «purejātassa…pe…»
B.nom("dve khandhā ca", f"hai {K} và{P.OPEN_CA}")                       # «dve khandhā ca…pe…» (= 2-04 OPEN_CA)
B.nom("nirodhā vuṭṭhahantassa, nevasaññānāsaññāyatanaṃ",
      f"{dict(B.ARUPA)['nevasaññānāsaññāyatana']} {B.NIRODHA_VUTTHA}", True)   # comma in the source (= 1-02)
B.LEX_KEYS[:] = sorted(B.LEX, key=len, reverse=True)
_gives_P = B.gives


def gives(text):
    """B.gives + the pronoun of «sampayuttakānaṃ hetūnaṃ» («nó» after a singular subject, «chúng» after a plural)"""
    s = _gives_P(text)
    if PRON in s:
        last_sg, prons = False, []
        for t in B.scan(text):
            if t[0] == "NOM":
                last_sg = t[2]
            elif t[0] == "DAT" and PRON in t[1]:
                prons.append("nó" if last_sg else "chúng")
        for p in prons:
            s = s.replace(PRON, p, 1)
    return s


B.gives = gives
_variant_b_P = B.variant_b
VARIANT_01 = {   # ^7-24-19: a reading variant with an editor's remark (coordinator: remark inside the square brackets)
    "{ākāsānañcāyatanakiriyaṃ (syā.) evamuparipi tīsu ṭhānesu}":
        f"[{S.VAR} (Syā.): ākāsānañcāyatanakiriyaṃ, cũng vậy ở ba chỗ tiếp theo]",
}


def variant_b(text):
    return VARIANT_01[text.strip()] if text.strip() in VARIANT_01 else _variant_b_P(text)


B.variant_b = variant_b

# ----- prose clauses of the object / predominance explanations (B / 1-03 / 2-04 strings)
DANA_CUT = f"sau khi bố thí, {B.QUALITIES['sīl']}… thực hành ngày trai giới"   # dānaṃ datvā sīlaṃ…pe… uposatha…
SAMANGI_X = {"nahetu": MEM["nahetu"], "sahetuka": MEM["sahetuka"], "ahetuka": MEM["ahetuka"],
             "sahetukā ceva na ca hetu": MEM["zsn"], "nahetusahetuka": MEM["zns"], "nahetuahetuka": MEM["zna"]}
_clause_P = B.clause


def clause(c):
    c = c.strip()
    m = re.fullmatch(r"dānaṃ datvā sīlaṃ…pe… uposathakammaṃ katvā (?P<r>.+)", c)
    if m:
        return f"{DANA_CUT}, {B.clause(m['r'])}"
    m = re.fullmatch(r"(?P<x>.+) garuṃ katvā (?P<y>.+) uppajj(?:ati|anti)", c)
    if m and m["y"] in B.NOMY:
        return f"{B.NOMY[m['y']]} sinh khởi khi lấy {B.acc(m['x'])} làm điều trân trọng"   # = B (taṃ garuṃ katvā)
    m = re.fullmatch(r"(?P<x>.+) garuṃ katvā", c)                       # «maggaṃ garuṃ katvā…pe…» (cut short)
    if m and m["x"] in B.ACC:
        return f"lấy {B.acc(m['x'])} làm điều trân trọng"                   # = B CLAUSE_RE
    if c in ADV_ONLY:
        return ADV_ONLY[c]
    m = re.fullmatch(r"ariyā (?P<r>.+)", c)                              # = 1-02 / 2-04 «các bậc thánh …»
    if m:
        r = B.clause(m["r"])
        r0 = re.split(r"…(?:pe…)?", m["r"])[0].strip()
        cut = r0 in B.ACC and r0.endswith("pahīne kilese") and r.startswith(B.acc(r0))   # harmonise: «ariyā … pahīne kilese…pe…» (verb cut): comma (= 3-02)
        return ARIYA + (", " if r.startswith("sau khi") or cut else " ") + r
    m = re.fullmatch(r"kusalākusale niruddhe (?P<y>.+ vipāko) tadārammaṇatā uppajjati", c)
    if m and m["y"] in B.NOMY:
        return f"{T3.NIRUDDHE}, {B.NOMY[m['y']]} {S.UPPAJJATI} {T3.TADARAMMANA}"            # = 1-03
    m = re.fullmatch(r"cetopariyañāṇena (?P<c>.+)cittasamaṅgissa cittaṃ jān(?:āti|anti)", c)
    if m and m["c"] in SAMANGI_X:
        return f"bằng {B.CETOPARIYA}, biết tâm của {B.SAMANGI.format(a=SAMANGI_X[m['c']])}"   # = B CLAUSE_RE
    try:
        return _clause_P(c)
    except (ValueError, KeyError):
        pass
    if re.fullmatch(r"\S+āyatanaṃ \S+viññāṇassa(?:…(?:pe…)? ?\S+āyatanaṃ \S+viññāṇassa)*…?(?:pe…)?", c):
        return T3.gives_open(c)                         # «rūpāyatanaṃ cakkhuviññāṇassa…pe… …» (no condition phrase)
    pieces = re.split(r"…(?:pe…)?\s*", c)              # «pahīne kilese…pe… vikkhambhite kilese…pe… pubbe…pe… …»
    if len(pieces) > 1:
        out = []
        for p in pieces:
            p = p.strip()
            if not p:
                out.append("")
            elif p in WORD_ONLY:
                out.append(WORD_ONLY[p])
            elif p in B.ACC:
                out.append(B.acc(p))
            else:
                out.append(B.clause(p))
        return "… ".join(out).rstrip()
    raise ValueError(f"unknown clause: {c!r}")


ARIYA = "các bậc thánh"                                             # ariyā (= 1-02 / 2-04)
ADV_ONLY = {"jhānā vuṭṭhahitvā": dict(B.ADV_PREFIX)["jhānā vuṭṭhahitvā"]}   # «sau khi xuất khỏi tầng thiền» (B)
WORD_ONLY = {"pubbe": "trước đây",                                  # pubbe (B «… trước đây»), cut short
             "jhānā": "từ tầng thiền"}                              # jhānā (ablative), cut short
B.clause = clause

# ================================================================ notes new in this chapter
PANHA = A.PANHA                                                   # «câu hỏi»
KATABBA = C.KATABBA                                               # «nên được làm»
PARIPUNNA = C.PARIPUNNA                                           # «đầy đủ»
PATISANDHI_N = C.PATISANDHI_N                                     # «sự kết nối tái sinh»
NINNANA = P.NINNANA                                               # «không có sự khác biệt»
GAMANA = P.GAMANA                                                 # «hướng đi» (4-10)
GHATANA_N = P.GHATANA_N                                           # «các kết hợp» (B)
YAVA_ASANNA = f"cho đến {S.MOD['asaññasattānaṃ'].replace('của ', '')}"   # yāva asaññasattā «cho đến chúng sinh Vô Tưởng»
IN_PATICCA = C.in_vara("paṭiccavāre")                            # «trong mục về sự tùy thuộc»
PATICCA_VARA = low(S.SECTION["Paṭiccavāro"])                      # «mục về sự tùy thuộc»
SIMILAR = P.SIMILAR                                               # «giống như {x}»
EXACTLY = "giống hệt như {x}"                                     # Xsadisaṃyeva / -sadisāyeva («hệt» = yeva)
NIYAMETABBA = "nên được xác định là {x}"                          # Xnti niyāmetabbaṃ (2-01 / 2-11)
FIRST_PASS = f"{GAMANA} thứ nhất"                                 # paṭhamagamanaṃ
SECOND_PASS = f"{GAMANA} thứ hai"                                 # dutiyagamanaṃ
MULA = "điểm khởi đầu"                                            # mūla (A «điểm khởi đầu của chuỗi», C)
PUCCHITABBA = "nên được hỏi"                                      # pucchitabbaṃ / -āni (new)
HERE_NO_GHAT = f"ở đây không có {GHATANA_N}"                      # iha ghaṭanā natthi
EVAM_G = P.EVAM_G                                                 # «nên đếm như vậy»
ANUMAJJA = "trong khi rà soát kỹ"                                 # anumajjantena (cf. A sajjhāyantena «trong khi tụng đọc»)
ONE_SAME = "cả ba đều giống nhau"                                 # tīṇipi ekasadisaṃ / ekasadisā (C «… đều giống nhau»)
VITTHARO = "được trình bày chi tiết"                              # vitthāro (= 5-04 VITTHARO)


def chain_cat(k):
    """Xmūlakaṃ of a category (the series that starts from that category, 4-10 pattern)"""
    return low(S.CHAIN_FROM.format(c=S.CAT_NOUN.format(a=MEM[k])))


NOTE_01 = {
    # Paṭiccavāro
    "cakkaṃ": "vòng xoay",                                        # cakka (B «… vòng xoay»)
    "rūpaṃ chaḍḍetvā arūpeyeva nava pañhā": f"bỏ vật chất ra, chỉ {A.ARUPE} có chín {PANHA}",
    "paṭisandhi natthi, paripuṇṇaṃ": f"không có {PATISANDHI_N}, {PARIPUNNA}",
    "imaṃ nānaṃ": f"đây là {C.NANAKARANA}",
    "sabbe mahābhūtā yāva asaññasattā": f"tất cả các {MB}, {YAVA_ASANNA}",
    "dvīsupi paṭisandhi natthi": f"ở cả hai trường hợp đều không có {PATISANDHI_N}",
    "napurejātasadisaṃ, arūpapañhāyeva":
        f"{SIMILAR.format(x=S.cond_neg_name('purejāta'))}, chỉ có các {PANHA} {A.ARUPE}",
    "evaṃ anumajjantena gaṇetabbaṃ": f"{EVAM_G} {ANUMAJJA}",
    "jhānampi maggampi sahajātapaccayasadisā, bāhirā mahābhūtā natthi":
        (f"cả {S.cond_name('jhāna')} lẫn {S.cond_name('magga')} đều {SIMILAR.format(x=S.cond_name('sahajāta'))}, "
         f"không có các {MB} {S.MOD['bāhiraṃ']}"),
    "ime pañca pañhā hetusadisā, ninnānaṃ":
        f"năm {PANHA} này {SIMILAR.format(x=S.cond_name('hetu'))}, {NINNANA}",
    "saṃkhittaṃ, yāva asaññasattā": f"{low(A.SAMKHITTA[:-1])}, {YAVA_ASANNA}",
    "Sabbaṃ yāva asaññasattā tāva kātabbaṃ.": f"Tất cả, {YAVA_ASANNA}, đều {KATABBA}.",
    "anulomasahajātasadisā": SIMILAR.format(x=f"{S.cond_name('sahajāta')} trong {low(C.MODE['anulomaṃ'])}"),
    "yāva asaññasattā tāva vitthāro": f"{YAVA_ASANNA} đều {VITTHARO}",
    "yāva asaññasattā": YAVA_ASANNA,
    "sahetukamūlakaṃ paṭiccavārasadisaṃ": f"{chain_cat('sahetuka')} {SIMILAR.format(x=PATICCA_VARA)}",
    "paṭiccavārasadisaṃyeva": EXACTLY.format(x=PATICCA_VARA),
    "adhipatiyā nava pañhā pavatteyeva": f"ở {C.case_loc('adhipatiyā')}, có chín {PANHA} chỉ trong {P.PAVATTI}",
    "paripuṇṇaṃ nava": f"{PARIPUNNA}, có chín",
    "yāva asaññasattā moho natthi": f"{YAVA_ASANNA}, không có {MOHA}",
    "ghaṭanā tīṇi, pavattipaṭisandhi paripuṇṇaṃ. Saṃkhittaṃ":
        f"{GHATANA_N} có ba, {P.NOTE_04['pavattipaṭisandhi']} {PARIPUNNA}. {A.SAMKHITTA[:-1]}",
    "saṃkhittaṃ. Sabbattha nava, evaṃ gaṇetabbaṃ":
        f"{low(A.SAMKHITTA)} {cap(A.SABBATTHA_EKAM.replace('một', 'chín'))}, {EVAM_G}",
    "saṃkhittaṃ. Sabbattha nava": f"{low(A.SAMKHITTA)} {cap(A.SABBATTHA_EKAM.replace('một', 'chín'))}",
    "saṃkhittaṃ. Sabbattha tīṇi": f"{low(A.SAMKHITTA)} {cap(A.SABBATTHA_EKAM.replace('một', 'ba'))}",
    "saṃkhittaṃ. Sabbattha satta": f"{low(A.SAMKHITTA)} {cap(A.SABBATTHA_EKAM.replace('một', 'bảy'))}",
    "Saṃkhittaṃ. Sabbattha nava": f"{A.SAMKHITTA} {cap(A.SABBATTHA_EKAM.replace('một', 'chín'))}",
    "saṃkhittaṃ. Evaṃ vibhajitabbaṃ": f"{low(A.SAMKHITTA)} {cap(P.VIBHAJITABBA)} như vậy",
    # Pañhāvāro
    "paṭhamagamanaṃyeva, āvajjanā natthi. Rūpāyatanaṃ cakkhuviññāṇassa…pe… phoṭṭhabbāyatanaṃ kāyaviññāṇassāti idaṃ natthi":
        (f"chỉ có {FIRST_PASS}, không có {B.AVAJJANA}. Không có điều này: {S.AYATANA.format(s='hình sắc')} cho "
         f"{B.VINNANA.format(s='mắt')}… {S.AYATANA.format(s='vật xúc chạm')} cho {B.VINNANA.format(s='thân')}"),
    "tattha tattha ṭhitena imaṃ kātabbaṃ dutiyagamanasadisaṃ":
        f"khi xuất phát từ từng chỗ ấy, điều này {KATABBA} {SIMILAR.format(x=SECOND_PASS)}",
    "vitthāretabbaṃ yāva. Nahetū khandhā":                          # stray full stop (as meant)
        f"nên được trình bày chi tiết cho đến các {K} {MEM['nahetu']}",
    "saṃkhittaṃ. Yāva vatthu nahetū ca khandhā tāva kātabbaṃ":
        f"{low(A.SAMKHITTA)} {cap(KATABBA)} cho đến {VAT} và các {K} {MEM['nahetu']}",
    "yāva vatthu nahetū khandhā, ca tāva kātabbaṃ":                 # «nahetū khandhā, ca» = nahetū ca khandhā
        f"{KATABBA} cho đến {VAT} và các {K} {MEM['nahetu']}",
    "nahetumūlakaṃ tīṇipi ekasadisaṃ": f"trong {chain_cat('nahetu')}, {ONE_SAME}",
    "ime dvepi paṭiccasadisā. Nissayapaccayo paccayavāre nissayapaccayasadiso.":
        (f"cả hai điều kiện này đều {SIMILAR.format(x=PATICCA_VARA)}. {cap(S.cond_name('nissaya'))} "
         f"{SIMILAR.format(x=S.cond_name('nissaya') + ' ' + C.in_vara('paccayavāre'))}."),
    "paṭiccavārasadisaṃ. Vipākavibhaṅge nava pañhā":
        (f"{SIMILAR.format(x=PATICCA_VARA)}. Trong phần phân tích về {S.cond_name('vipāka')} có chín {PANHA}"),
    "hetumūlake tīṇi": f"trong {chain_cat('hetu')} có ba",
    "evaṃ indriyapaccayā vitthāretabbā. Nava":
        f"{S.cond_name('indriya')} nên được trình bày chi tiết như vậy. Chín trường hợp",
    "Imesu dvīsu nava.": "Ở hai điều kiện này có chín.",
    "paṭiccavāre sahajātasadisaṃ, iha ghaṭanā natthi":
        f"{SIMILAR.format(x=S.cond_name('sahajāta') + ' ' + IN_PATICCA)}, {HERE_NO_GHAT}",
    "paṭiccavāre nissayapaccayasadisaṃ, iha ghaṭanā natthi":
        f"{SIMILAR.format(x=S.cond_name('nissaya') + ' ' + IN_PATICCA)}, {HERE_NO_GHAT}",
    "anantarasadisaṃ. Āvajjanampi bhavaṅgampi natthi, āsevanapaccaye vajjetabbā navapi":
        (f"{SIMILAR.format(x=S.cond_name('anantara'))}. Không có cả {B.AVAJJANA} lẫn {B.BHAVANGA}, ở "
         f"{S.cond_name('āsevana')} nên loại bỏ cả chín"),
    "paṭiccavāre sampayuttasadisā cha pañhā":
        f"sáu {PANHA} {SIMILAR.format(x=S.cond_name('sampayutta') + ' ' + IN_PATICCA)}",
    "yathā paṭiccavārasadisaṃ": SIMILAR.format(x=PATICCA_VARA),     # yathā + -sadisaṃ: one «giống như» (reported)
    "vitthāretabbaṃ": "nên được trình bày chi tiết",
    "yathā paṭhamagamanaṃ evaṃ ninnānaṃ": f"như {FIRST_PASS}, cũng vậy, {NINNANA}",
    "paṭhamagamanaṃyeva": f"chỉ có {FIRST_PASS}",
    "Sahetuko ceva na ca hetumūlakaṃ tīṇipi ekasadisā.": f"Trong {chain_cat('zsn')}, {ONE_SAME}.",
    "tīṇipi paccayā paṭiccavāre hetusadisā":
        f"cả ba điều kiện đều {SIMILAR.format(x=S.cond_name('hetu') + ' ' + IN_PATICCA)}",
    "Mūlaṃ kātabbaṃ": f"{cap(MULA)} {KATABBA}",
    "imesaṃ dvinnampi pañhānaṃ mūlāni pucchitabbāni": f"{MULA} của cả hai {PANHA} này {PUCCHITABBA}",
    "Sahetuko ceva na ca hetumūlake iminākārena vitthāretabbā avasesā dve pañhā.":
        f"Trong {chain_cat('zsn')}, hai {PANHA} còn lại nên được trình bày chi tiết theo cách này.",
    "Dve mūlāni pucchitabbāni": f"Hai {MULA} {PUCCHITABBA}",
    "Mūlaṃ pucchitabbaṃ": f"{cap(MULA)} {PUCCHITABBA}",
    "yathā hetupaccayā evaṃ vitthāretabbaṃ, navapi vipākanti niyāmetabbaṃ":
        (f"như {S.cond_name('hetu')}, nên được trình bày chi tiết như vậy, cả chín đều "
         f"{NIYAMETABBA.format(x=S.COND['vipāka'])}"),
    "indriyanti niyāmetabbaṃ, navapi paripuṇṇaṃ":
        f"{NIYAMETABBA.format(x=S.COND['indriya'])}, cả chín đều {PARIPUNNA}",
    "iha ghaṭanā natthi, satta pañhā": f"{HERE_NO_GHAT}, bảy {PANHA}",
    "cha pañhā": f"sáu {PANHA}",
    "pavattipaṭisandhi satta pañhā, iha ghaṭanā natthi":
        f"{P.NOTE_04['pavattipaṭisandhi']} có bảy {PANHA}, {HERE_NO_GHAT}",
    "cattāripi kātabbāni": f"cả bốn đều {KATABBA}",
    "yāva asaññasattā kātabbaṃ": f"{KATABBA} {YAVA_ASANNA}",
}
_ni04_P = P.note_inner_04


def note_inner_04(t):
    t2 = t.strip()
    if t2 in NOTE_01:
        return NOTE_01[t2]
    return _ni04_P(t)


P.note_inner_04 = note_inner_04
VARA_ALL = [low(S.SECTION[v]) for v in ("Sahajātavāro", "Paccayavāro", "Nissayavāro", "Saṃsaṭṭhavāro",
                                        "Sampayuttavāro")]
NOTE_01.update({
    "dutiyaupanissayasadisaṃ": SIMILAR.format(x=f"{S.cond_name('upanissaya')} thứ hai"),
    "yathā hetusahetukadukaṃ evaṃ vitthāretabbaṃ, ninnānākaraṇaṃ":
        (f"như {low(S.DUKA_NAME.format(x=DUKA_X['Hetusahetuka']))}, nên được trình bày chi tiết như vậy, "
         f"{NINNANA}"),
    "Iminā kāraṇena vitthāretabbaṃ yathā sahetukadukaṃ ninnānākaraṇaṃ.":
        (f"Theo cách này nên được trình bày chi tiết như {low(S.DUKA_NAME.format(x=DUKA_X['Sahetuka']))}, "
         f"{NINNANA}."),
    "Saṃkhittaṃ. Evaṃ vitthāretabbaṃ.": f"{A.SAMKHITTA} Nên được trình bày chi tiết như vậy.",
    "Sahajātavāropi paccayavāropi nissayavāropi saṃsaṭṭhavāropi sampayuttavāropi paṭiccavārasadisā.":
        (f"Cả {', '.join(VARA_ALL[:4])} và {VARA_ALL[4]} đều {SIMILAR.format(x=PATICCA_VARA)}."),   # «và»: no «hòa lẫn lẫn» (harmonise, = 2-02)
    "Sahajātavārepi evaṃ gaṇetabbaṃ.": f"Trong {VARA_ALL[0]} cũng {EVAM_G}.",
    "Evaṃ avasesāpi dve gaṇanā gaṇetabbā.": f"Hai {C.GANANA} còn lại cũng {EVAM_G}.",
    ("Sahajātavāropi paccayavāropi nissayavāropi paṭiccavārasadisāyeva pañhā. Mahābhūtesu niṭṭhitesu "
     "\"vatthuṃ paccayā\"ti kātabbā. Pañcāyatanāni anulomepi paccanīyepi yathā labbhanti tathā kātabbā. "
     "Saṃsaṭṭhavāropi sampayuttavāropi paripuṇṇo. Rūpaṃ natthi, arūpameva."):
        (f"Cả {VARA_ALL[0]}, {VARA_ALL[1]} lẫn {VARA_ALL[2]} đều có các {PANHA} "
         f"{EXACTLY.format(x=PATICCA_VARA)}. Khi các {MB} đã xong, nên làm thành “"
         f"{C.VARA['Paccayavāro']['rel'].format(a=VAT)}”. Năm lĩnh vực nhận biết, cả trong "
         f"{low(C.MODE['anulomaṃ'])} lẫn trong {low(C.MODE['paccanīyaṃ'])}, có được như thế nào thì {KATABBA} "
         f"như thế ấy. Cả {VARA_ALL[3]} và {VARA_ALL[4]} đều {PARIPUNNA}. Không có vật chất, chỉ có phần "
         f"phi vật chất."),
})
_dist_sub_01 = A.dist_sub
NOTE_TAIL = re.compile(r"(?P<i>.*\S) (?P<n>\((?:[^()]|\([^()]*\))*\))")


def dist_sub(item):
    """+ a note as a whole piece («…pe… (yāva asaññasattā)») and a note after an item («… moho (cakkaṃ)»)"""
    it = item.strip()
    if re.fullmatch(r"\([^()]*\)", it):
        return A.note(it)
    m = NOTE_TAIL.fullmatch(it)
    if m:
        return dist_sub(m["i"]) + " " + A.note(m["n"])
    m = re.fullmatch(r"(?P<x>.+ sampayuttake ca khandhe) paṭicca (?P<y>sampayuttakā (?:khandhā|cetanā))", it)
    if m:            # what arises goes with both (plural: «chúng»); the accusative «… với nó» stays (= its root)
        y = (SAMP_PL if m["y"].endswith("khandhā") else A.CETANA.format(a="gắn liền với chúng"))
        return S.DIST.format(y=y, x=x_phrase(m["x"]))
    return plural_pron(it, _dist_sub_01(item))


A.dist_sub = dist_sub
A.Y_NP["sabbe mahābhūtā"] = f"tất cả các {MB}"                       # «…pe… sabbe mahābhūtā…pe…» (what arises)

# ================================================================ mixed chains (conditions, notes and distributions)
MIX_TOK = re.compile(rf"(\((?:[^()]|\([^()]*\))*\)|(?<![^\s…(])(?:na|no)?(?:{S.STEMS_RE})paccayā(?=[\s…,.;)]|$)|…pe…|…)")


def mixed(rest):
    """«ārammaṇapaccayā (note)… adhipatipaccayā (note) <distribution>… (note) anantarapaccayā… …» -> Vietnamese"""
    out = []
    for tok in MIX_TOK.split(rest):
        if not tok:
            continue
        if tok in ("…", "…pe…"):
            out.append("…")
        elif tok.startswith("("):
            out.append(A.note(tok))
        elif S.ABL_RE.fullmatch(low(tok)):
            out.append(S.parse_abl(tok))
        elif tok.strip() in ("", "."):
            out.append(tok)
        else:
            lead = tok[:len(tok) - len(tok.lstrip())]
            trail = tok[len(tok.rstrip()):]
            core = tok.strip()
            dot = core.endswith(".") and not core.endswith("…")
            core = core[:-1] if dot else core
            out.append(lead + A.distribution(core) + ("." if dot else "") + trail)
    return "".join(out)


def frame_mixed(t, name="Paṭiccavāro"):
    m = re.fullmatch(r"(?P<a>.+?) dhammaṃ paṭicca (?P<b>.+?) (?:dhammo|dhammā) (?:uppajjati|uppajjanti) (?P<r>.+)",
                     C.to_paticca(t, name))
    with C.vara(name):
        head = S.FRAME.format(a=C._acc(m["a"]), b=C._nom(m["b"]), c="").rstrip()
        return head + " " + mixed(m["r"])


# ================================================================ count lines with runs and «…pe…» (2-04 count_runs)
def count_runs(text):
    toks = re.findall(r"…pe…|…|\([^)]*\)|[,;.]|[^\s,;.…()]+", text)
    items, i = [], 0
    while i < len(toks):
        t = toks[i]
        if S.ABL_RE.fullmatch(low(t)):
            items.append(("A", S.parse_abl(t)))
        elif A._loc(t):
            run = []
            while i < len(toks) and A._loc(toks[i]):
                k, neg = A._loc(toks[i])
                run.append(S.count_loc(k, "ekaṃ", neg).rsplit(" có ", 1)[0][len("trường hợp "):])
                i += 1
            if i < len(toks) and toks[i] in A.NUM:
                items.append(("C", f"trường hợp {join_and(run)} có {S.NUMW[toks[i]]}"))
            else:
                raise ValueError(f"condition run without a count: {text!r}")
        elif t in ("…pe…", "…"):
            items.append(("E", "…"))
        elif t in ",;.":
            items.append(("P", t))
        elif t.startswith("("):
            items.append(("N", A.note(t)))
        else:
            raise ValueError(f"unknown count token {t!r} in {text!r}")
        i += 1
    out, prev = "", None
    for typ, val in items:
        if typ in "AC":
            if prev and prev[0] in "AC":
                out += ", "
            elif prev and prev[0] in "ENP":
                out += " " if prev[0] != "E" else " "
            out += val
        elif typ == "E":
            out += "…"
        elif typ == "P":
            if val == "." and prev and prev[0] == "E":
                prev = (typ, val)
                continue
            out += val
        elif typ == "N":
            out += (" " if prev else "") + val
        prev = (typ, val)
    return cap(out)


# ================================================================ headings
VARA_LIST = ("Sahajātavāro", "Paccayavāro", "Nissayavāro", "Saṃsaṭṭhavāro", "Sampayuttavāro")
VARA_HEAD = join_and([S.SECTION[v] if i == 0 else low(S.SECTION[v]) for i, v in enumerate(VARA_LIST)])   # = 1-05
HEAD_01 = {
    "2-6 Sahajāta-paccaya-nissaya-saṃsaṭṭha-sampayuttavāro": "2-6 " + VARA_HEAD,          # = 1-05
    "2-6. Sahajāta-paccaya-nissaya-saṃsaṭṭha-sampayuttavāro": "2-6. " + VARA_HEAD,
    "Dhammānulome dukapaṭṭhānaṃ": S.PATTHANA_IN_MODE.format(p=S.PATTHANA["duka"],
                                                            m=low(S.DHAMMA_MODE["Dhammānulome"])),   # terms file
    "Nakammapaccayādi": S.ADI.format(x=cap(S.cond_neg_name("kamma"))),
    "Anulomapaccanīyaṃ": C.MODE["anulomapaccanīyaṃ"],                     # «Chiều thuận rồi nghịch» (C)
    "*1-4. Paccayānulomādi*": "*1-4. " + S.ADI.format(x=S.PACCAYA_MODE["Paccayānulomaṃ"]) + "*",
}


def heading(t, pan):
    if t in HEAD_01:
        return HEAD_01[t]
    m = re.fullmatch(r"(?P<x>\S+)dukaṃ", t)
    if m and m["x"] in DUKA_X:
        return S.DUKA_NAME.format(x=DUKA_X[m["x"]])
    return T3.heading(t, pan)


CLOSE = "{x} " + S.NITTHITA + "."            # Xdukaṃ / Xgocchakaṃ niṭṭhitaṃ. (= 3-06 / B)
EXACT_01 = {}
for _x in DUKA_X:
    EXACT_01[f"{_x}dukaṃ niṭṭhitaṃ."] = CLOSE.format(x=S.DUKA_NAME.format(x=DUKA_X[_x]))
EXACT_01["Hetugocchakaṃ niṭṭhitaṃ."] = CLOSE.format(x=S.translate_heading_text("Hetugocchakaṃ"))


# ================================================================ slips (rendered as meant; listed in the notes)
SLIPS = [
    ("…pe….(", "…pe…. ("),                       # ^7-24-6, ^7-24-128: no space before «(1)»
    ("paccayo.(2)", "paccayo. (2)"),              # ^7-24-144
    ("…pe…(", "…pe… ("),                          # ^7-24-169
    ("ādhipatiyā", "adhipatiyā"),                 # ^7-24-201 spelling
    ("(anantarasadisaṃ.)… Sahajātapaccayena", "(anantarasadisaṃ.)… sahajātapaccayena"),   # ^7-24-27 capital
    ("natthi )", "natthi)"), ("navapi )", "navapi)"),   # spacing
    ("anāgataṃsañāṇassa, ārammaṇapaccayena", "anāgataṃsañāṇassa ārammaṇapaccayena"),   # ^7-24-176/177 comma
    ("anicc ato", "aniccato"),
]


def normalize(t, pan):
    for a, b in SLIPS:
        t = t.replace(a, b)
    t = re.sub(r"(?<=\S) +(…)", r"\1", t)          # «aniccato …pe…», «sotaṃ …pe…»: no space before «…» (= A / B)
    t = P.normalize(t)
    return t if pan else tokenize(t)


def count_any(t):
    """2-04 / 1-03 / B count lines; A / C for a count line with «…pe…» between the items"""
    try:
        return P.count_line(t)
    except (ValueError, KeyError):
        return C.count_line(t)


def vara_any(t, name):
    try:
        return P.vara_line(t, name)
    except (ValueError, KeyError, IndexError, TypeError):
        if re.fullmatch(r"\(.*\)\.?", t):
            return A.note(t)                             # a note line of the Paṭicca family
        if A._loc(t.split()[0].strip(",")):
            return count_runs(t)                         # a count line with runs / «…pe…»
        raise


DOUBLE_DASH = re.compile(r"(?P<a>.+?) – (?P<l>[^–]+?)…pe… (?P<l2>\S+) – (?P<r>.+)")


def vib_any(t):
    """P.vib_line, sentence by sentence; a sentence with a second label list and dash («… – ārammaṇūpanissayo, …,
    pakatūpanissayo…pe… pakatūpanissayo – …») is split at both dashes"""
    out = []
    for s in B.split_sents(B.norm(t).strip()):
        m = DOUBLE_DASH.fullmatch(s)
        if m and T3.labels_x(low(m["l"])) is not None and T3.labels_x(low(m["l2"])) is not None:
            r, end = (m["r"][:-1], ".") if m["r"].endswith(".") else (m["r"], "")
            out.append(cap(T3.part_open(m["a"])) + " – " + T3.labels_x(low(m["l"])) + "… "
                       + T3.labels_x(low(m["l2"])) + " – " + low(T3.vib_core(r)) + end)
        else:
            out.append(P.vib_line(s))
    return " ".join(out)


# ================================================================ line driver (= 2-04's)
def build(lines, debug=False):
    out, errs = [], []
    name, pan, mode = "Paṭiccavāro", False, "vib"
    for i, line in enumerate(lines, 1):
        if not line.strip():
            out.append("")
            continue
        m = S.LINE_RE.match(line)
        h, t, sid = m["h"] or "", m["t"], m["id"] or ""
        try:
            if h:
                inner = t.strip("*")
                if re.fullmatch(r"\S+dukaṃ", t) and t[:-5] in DUKA_X:
                    name, pan, mode = "Paṭiccavāro", False, "vib"
                if inner in C.VARA:
                    name = inner
                if inner == "Pañhāvāro":
                    pan = True
                if pan and inner in ("Vibhaṅgavāro", "Paccanīyuddhāro"):
                    mode = "vib"
                elif pan and inner in ("Saṅkhyāvāro", "Paccayapaccanīyaṃ", "Paccayānulomapaccanīyaṃ",
                                       "Paccayapaccanīyānulomaṃ"):
                    mode = "count"
                vi = heading(t, pan)
            else:
                nt = normalize(t, pan)
                if t in EXACT_01:
                    vi = EXACT_01[t] if EXACT_01[t] is not None else _exact_lazy(t)
                elif nt in EXACT_LINE:
                    vi = EXACT_LINE[nt]
                elif not pan:
                    vi = vara_any(nt, name).replace(",…", "…")
                elif mode == "vib":
                    vi = vib_any(nt)
                else:
                    vi = count_any(nt)
            out.append(h + P.close_open_ca(vi) + sid)
        except (ValueError, KeyError, IndexError, TypeError, AttributeError) as e:
            if not debug:
                raise
            errs.append((i, f"{type(e).__name__}: {str(e)[:300]}"))
            out.append("ERR")
    return out, errs


EXACT_LINE = {}


def _uddhara(s_pali, o_pali, labels):
    """«A ca B ca dhammā C dhammassa sahajātaṃ… purejātaṃ.» (B UDDHARA, labels cut by «…»)"""
    return cap(B.UDDHARA.format(s=B.gives_np(s_pali), o=B.gives_np(o_pali),
                                l="… ".join(B.LABELS[x] for x in labels)))


_NS2 = "nahetu sahetuko ca nahetu ahetuko ca dhammā"
EXACT_01.update({
    # ^7-24-4: conditions, notes and a distribution in one chain
    ("Hetuṃ dhammaṃ paṭicca hetu dhammo uppajjati ārammaṇapaccayā (rūpaṃ chaḍḍetvā arūpeyeva nava pañhā)… "
     "adhipatipaccayā (paṭisandhi natthi, paripuṇṇaṃ) ekaṃ mahābhūtaṃ paṭicca…pe… mahābhūte paṭicca "
     "cittasamuṭṭhānaṃ rūpaṃ upādārūpaṃ… (imaṃ nānaṃ) anantarapaccayā… samanantarapaccayā… sahajātapaccayā "
     "(sabbe mahābhūtā yāva asaññasattā)… aññamaññapaccayā… nissayapaccayā… upanissayapaccayā… purejātapaccayā… "
     "āsevanapaccayā (dvīsupi paṭisandhi natthi)… kammapaccayā… vipākapaccayā (saṃkhittaṃ)… avigatapaccayā."): None,
    # ^7-24-131: a distribution, a note and count items in one sentence
    ("Hetuñceva sahetukañca dhammaṃ paṭicca hetu ceva sahetuko ca dhammo uppajjati naadhipatipaccayā – alobhaṃ "
     "paṭicca adoso amoho (cakkaṃ); paṭisandhikkhaṇe…pe… (paripuṇṇaṃ nava), napurejāte nava, napacchājāte nava, "
     "naāsevane nava."): None,
    # ^7-24-198: Paccanīyuddhāro labels cut by «…»
    f"{cap(_NS2)} nahetusahetukassa dhammassa sahajātaṃ… purejātaṃ. (1)":
        _uddhara(_NS2, "nahetusahetukassa dhammassa", ["sahajātaṃ", "purejātaṃ"]) + ". (1)",
    f"{cap(_NS2)} nahetuahetukassa dhammassa sahajātaṃ… pacchājātaṃ… āhāraṃ… indriyaṃ. (2)":
        _uddhara(_NS2, "nahetuahetukassa dhammassa", ["sahajātaṃ", "pacchājātaṃ", "āhāraṃ", "indriyaṃ"]) + ". (2)",
})


def _exact_lazy(t):
    """the two lines built from the mixed-chain helpers (need the parsers)"""
    nt = normalize(t, False)
    if t.startswith("Hetuṃ dhammaṃ paṭicca hetu dhammo uppajjati ārammaṇapaccayā (rūpaṃ"):
        return frame_mixed(nt)
    head, rest = nt.split(" – ", 1)
    first, second = rest.split("; ", 1)
    pe, counts = second.split("), ", 1)
    with C.vara("Paṭiccavāro"):
        h = S.FRAME.format(a=C._acc(head.split(" dhammaṃ")[0]), b=C._nom("zhso"), c=S.cond_abl("adhipati", True))
        return (h + " – " + A.distribution(first) + "; " + A.dist_item(pe + ")") + ", "
                + low(count_runs(counts)))

# ================================================================ checks
CROSS_BOOK = [(x, 1) for x in PI1_STRINGS] + [
    ("sự không tham lam", 1), ("sự không sân hận", 1), ("sự không si mê", 1), ("tham lam", 1),
    ("Nhóm về gốc rễ", 1),
]


def check_cross_book():
    texts = {b: "\n".join(p.read_text(encoding="utf-8") for p in sorted(S.RAILS_DIR[b].glob("*.md")))
             for b in {b for _, b in CROSS_BOOK}}
    missing = [(s, b) for s, b in CROSS_BOOK if s not in texts[b]]
    for s, b in missing:
        print(f"CROSS-BOOK MISSING in pi-{b}: {s}")
    assert not missing
    print(f"3-01 cross-book asserts: {len(CROSS_BOOK)} strings found")


def main():
    debug = "--debug" in sys.argv
    pali = unicodedata.normalize("NFC", PALI.read_text(encoding="utf-8")).split("\n")
    out_lines, errs = build(pali, debug)
    if debug:
        for i, e in errs:
            print(i, e)
        print(len(errs), "errors")
        return
    S.check_cross_book()
    A.check_cross_book()
    C.check_cross_book()
    B.check_cross_book_b()
    T3.check_cross_book()
    E.check_cross_book()
    P.check_cross_book()
    check_cross_book()
    out_lines = [unicodedata.normalize("NFC", x) for x in out_lines]
    text = "\n".join(out_lines)
    assert len(out_lines) == len(pali)
    assert all(bool(a.strip()) == bool(b.strip()) for a, b in zip(pali, out_lines))
    diff = check_model(pali, out_lines)
    probs = S.check_lines(pali, text, NAME)
    for p, v in zip([x for x in pali if x.strip()], [x for x in out_lines if x.strip()]):
        if (" là là " in v or "sinh khởi sinh khởi" in v or "sinh sinh" in v or P.OPEN_CA in v or PRON in v
                or re.search(r"\bz(?:hs|sn|hh|hn|ns|na)", v)):
            probs.append(f"doubled word / marker / token: {v[:90]!r}")
        if p.count("(") != v.count("(") or p.count(")") != v.count(")"):
            probs.append(f"bracket count differs: {v[:90]!r}")
        pe = p.count("…pe…") + p.replace("…pe…", "").count("…")
        if pe != v.count("…"):
            probs.append(f"ellipsis count {pe} vs {v.count('…')}: {v[:90]!r}")
    for p in probs[:80]:
        print("PROBLEM", p)
    print(f"{len(probs)} problems, {len(diff)} model differences")
    if probs or (diff and "--force" not in sys.argv):
        sys.exit(1)
    with open(OUT, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    segs = len(re.findall(r"\^[0-9A-Za-z-]+\s*$", text, flags=re.M))
    print(f"wrote {OUT.name}: {len(text.splitlines())} lines, {segs} segments")
    print("line checks: OK")


MODELS = ("1-01-kusalattika.md", "1-02-vedanattika.md", "1-03-vipakattika.md", "1-04-upadinnattika.md",
          "1-05-sankilitthattika.md", "2-03-dassanenapahatabbattika.md", "2-04-dassanenapahatabbahetukattika.md",
          "5-04-paccaniya-duka.md", "3-06-oghayogagocchaka.md")


def check_model(pali, out_lines):
    """identical Pāli lines (IDs aside) in finished chapters must have identical Vietnamese (2-04 check)"""
    strip = lambda s: S.ID_TAIL.sub("", s)                 # noqa: E731
    model = {}
    for name in MODELS:
        pv = S.OUT_DIR / name
        if not pv.exists():
            continue
        mp = (S.PALI_DIR / name).read_text(encoding="utf-8").split("\n")
        mv = pv.read_text(encoding="utf-8").split("\n")
        if len(mp) != len(mv):
            continue
        for p, v in zip(mp, mv):
            if p.strip():
                model.setdefault(strip(p), (name, strip(v)))
    same, diff = 0, []
    for i, (p, v) in enumerate(zip(pali, out_lines), 1):
        if p.strip() and strip(p) in model:
            same += 1
            if model[strip(p)][1] != strip(v):
                diff.append((i, model[strip(p)], strip(v)))
    for i, (n, a), b in diff:
        print(f"MODEL DIFF line {i} ({n}):\n  model: {a}\n  3-01:  {b}")
    print(f"lines identical in Pāli with finished chapters: {same}; Vietnamese differs: {len(diff)}")
    return diff


if __name__ == "__main__":
    main()
