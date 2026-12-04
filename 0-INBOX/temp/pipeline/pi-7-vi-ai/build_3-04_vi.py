# -*- coding: utf-8 -*-
"""pi-7 (Paṭṭhāna) Vietnamese zero-shot: chapter 3-04-sannojanagocchaka (Saññojanagocchakaṃ, the six pairs of the
fetter cluster: Saññojana-, Saññojaniya-, Saññojanasampayutta-, Saññojanasaññojaniya-,
Saññojanasaññojanasampayutta-, Saññojanavippayuttasaññojaniyadukaṃ).

Every repeated frame comes from the frame setters and the finished group chapter 3-01 (imported, extended in memory
only; no other file is edited):
    family A / B / C, 1-03, 1-05, 2-04   (through build_3-01_vi)
    3-01      build_3-01_vi    the group-chapter layer: line helpers (vara_any, vib_any, count_any, count_runs),
                               notes ((cakkaṃ) «(vòng xoay)», Mūlaṃ kātabbaṃ, yāva asaññasattā …), prose clauses,
                               the pronoun of «sampayuttakānaṃ …» («nó» / «chúng»)
What is new here: the members of the six saññojana pairs (pi-1 matrix ^1-M2-20 … ^1-M2-25, ^1-1138 / ^1-1139;
= 4-17 / 5-04), the ten fetters (pi-1 ^1-1118), the pair headings (coordinator rule; = 5-04 DUKA_X), the chains
«S O Xpaccayena paccayo… N… Ypaccayena paccayo… N» and the notes of this chapter (all in notes-3-04.md).
The multi-word members are merged into one internal token in the Paṭicca-family lines (never written; = 3-01 /
3-03); in the Pañhāvāra they are B LEX entries.

    python -I -X utf8 -B build_3-04_vi.py           writes AI_translation/vietnamese/…zeroshot…/3-04-sannojanagocchaka.md
    python -I -X utf8 -B build_3-04_vi.py --debug   prints the lines no rule covers (writes nothing)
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
H = importlib.import_module("build_3-01_vi")      # 3-01 (imports and extends 2-04, 1-03, 1-05, C, A, B)
P = H.P
T3, E, C, A, S, B = P.T3, P.E, P.C, P.A, P.S, P.B
cap, low, join_and = S.cap, S.low, S.join_and

NAME = "3-04-sannojanagocchaka.md"
PALI = S.PALI_DIR / NAME
OUT = S.OUT_DIR / NAME
K, MB, VAT = S.KHANDHA, S.MAHABHUTA, S.VATTHU
MOHA, MOHA_Q, VU, UDDH = P.MOHA, P.MOHA_Q, P.VU, P.UDDH      # «si mê» / «sự si mê» / … / «có sự xao động đi kèm»
W = "xiềng xích"                                            # saññojana (pi-1 core term saṃyojana)

# ================================================================ the six pairs (pi-1 ^1-M2-20 … ^1-M2-25)
MEM = {   # key -> pi-1 wording after «Các hiện tượng » (internal tokens q… for the multi-word members)
    "saññojana": f"là {W}", "nosaññojana": f"không phải là {W}",                          # ^1-M2-20
    "saññojaniya": f"là đối tượng của {W}", "asaññojaniya": f"không phải là đối tượng của {W}",   # ^1-M2-21
    "saññojanasampayutta": f"gắn liền với {W}", "saññojanavippayutta": f"không gắn liền với {W}",  # ^1-M2-22
    "qss": f"vừa là {W} vừa là đối tượng của {W}",                                       # ^1-M2-23 (a)
    "qsn": f"là đối tượng của {W} nhưng không phải là {W}",                              # ^1-M2-23 (b)
    "qsc": f"vừa là {W} vừa gắn liền với {W}",                                           # ^1-M2-24 (a)
    "qcn": f"gắn liền với {W} nhưng không phải là {W}",                                  # ^1-M2-24 (b)
    "qvs": f"không gắn liền với {W} nhưng là đối tượng của {W}",                         # pi-1 ^1-1138
    "qva": f"không gắn liền với {W} và không phải là đối tượng của {W}",                 # pi-1 ^1-1139
}
PI1_STRINGS = [f"Các hiện tượng {MEM[k]}." for k in ("saññojana", "nosaññojana", "saññojaniya", "asaññojaniya",
                                                      "saññojanasampayutta", "saññojanavippayutta", "qss", "qsn",
                                                      "qsc", "qcn")] + [
    f"những hiện tượng này {MEM['qvs']}", f"những hiện tượng này {MEM['qva']}"]
ACC_F = {"saññojana": ("saññojanaṃ", "saññojanañca"), "nosaññojana": ("nosaññojanaṃ", "nosaññojanañca"),
         "saññojaniya": ("saññojaniyaṃ",), "asaññojaniya": ("asaññojaniyaṃ",),
         "saññojanasampayutta": ("saññojanasampayuttaṃ", "saññojanasampayuttañca"),
         "saññojanavippayutta": ("saññojanavippayuttaṃ", "saññojanavippayuttañca"),
         "qss": ("qssaṃ",), "qsn": ("qsnaṃ",), "qsc": ("qscaṃ",), "qcn": ("qcnaṃ",), "qvs": ("qvsaṃ",),
         "qva": ("qvaaṃ",)}
NOM_F = {"saññojana": "saññojano", "nosaññojana": "nosaññojano", "saññojaniya": "saññojaniyo",
         "asaññojaniya": "asaññojaniyo", "saññojanasampayutta": "saññojanasampayutto",
         "saññojanavippayutta": "saññojanavippayutto", "qss": "qsso", "qsn": "qsno", "qsc": "qsco", "qcn": "qcno",
         "qvs": "qvso", "qva": "qvao"}
TOKENS = [   # Paṭicca-family lines only (longest first)
    (r"saññojanañceva saññojaniyañca", "qssaṃ"), (r"saññojanañceva saññojanasampayuttañca", "qscaṃ"),
    (r"saññojaniyañceva no ca saññojanañca", "qsnaṃ ca"), (r"saññojaniyañceva no ca saññojanaṃ", "qsnaṃ"),
    (r"saññojanasampayuttañceva no ca saññojanañca", "qcnaṃ ca"),
    (r"saññojanasampayuttañceva no ca saññojanaṃ", "qcnaṃ"),
    (r"saññojano ceva saññojaniyo ca", "qsso"), (r"saññojano ceva saññojanasampayutto ca", "qsco"),
    (r"saññojaniyo ceva no ca saññojano", "qsno"), (r"saññojanasampayutto ceva no ca saññojano", "qcno"),
    (r"saññojaniye ceva no ca saññojane", "qsne"), (r"saññojanasampayutte ceva no ca saññojane", "qcne"),
    (r"saññojanavippayuttaṃ saññojaniyaṃ", "qvsaṃ"), (r"saññojanavippayuttaṃ asaññojaniyaṃ", "qvaaṃ"),
    (r"saññojanavippayutto saññojaniyo", "qvso"), (r"saññojanavippayutto asaññojaniyo", "qvao"),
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

# ----- the ten fetters (pi-1 ^1-1118 «Mười xiềng xích – xiềng xích tham đắm dục lạc, …»)
FETTER = {"kāmarāga": "tham đắm dục lạc", "paṭigha": "ác cảm", "māna": "kiêu mạn", "diṭṭhi": "quan điểm",
          "vicikicchā": "hoài nghi", "sīlabbataparāmāsa": "hiểu sai lệch về giới hạnh và nghi thức",
          "bhavarāga": "tham đắm hiện hữu", "issā": "ganh tị", "macchariya": "keo kiệt", "avijjā": "vô minh"}
FETTER_VI = {k: f"{W} {v}" for k, v in FETTER.items()}
PI1_FETTERS = "Mười xiềng xích – " + ", ".join(FETTER_VI.values()) + "."
SNJ_PL = f"các {W}"                                           # saññojanā / saññojane / saññojanānaṃ (plural noun)
SNJ_SG = W                                                    # saññojanañca (one fetter, in a list)
SAMP_PL = H.SAMP_PL                                           # «các khối gắn liền với chúng» (= 3-01)
SAMP_SG = H.SAMP_SG                                           # «các khối gắn liền với nó» (= 3-01)
SAMP_W = f"các {K} {MEM['saññojanasampayutta']}"              # saññojanasampayuttakā khandhā

# ================================================================ Paṭicca-family tables (family A, in memory)
_q = A.X_ADJ
for _k in ("qsn", "qcn", "qvs", "qva"):
    _q[_k + "aṃ"] = MEM[_k]
    _q[_k + "e"] = MEM[_k]
_q["qvaaṃ"] = MEM["qva"]
for _st, _k in (("nosaññojan", "nosaññojana"), ("saññojaniy", "saññojaniya"),
                ("saññojanasampayutt", "saññojanasampayutta"), ("saññojanavippayutt", "saññojanavippayutta")):
    _q[_st + "aṃ"] = MEM[_k]
    _q[_st + "e"] = MEM[_k]
    _q[f"ahetukaṃ {_st}aṃ"] = f"{P.AHETUKA}, {MEM[_k]}"     # two qualifiers: comma (= 1-04 / 2-04 / 3-01)
_q["saññojanasampayuttake"] = MEM["saññojanasampayutta"]      # ^7-27-45 «saññojanasampayuttake khandhe» (-ka form)
P.X_FULL.update({f"{k}saññojanaṃ": v for k, v in FETTER_VI.items()})
P.X_FULL.update({"saññojane": SNJ_PL, "saññojanaṃ": SNJ_SG})
_Y = {f"{k}saññojanaṃ": v for k, v in FETTER_VI.items()}
_Y.update({
    "saññojanā": SNJ_PL, "saññojanā ca": SNJ_PL, "saññojanañca": SNJ_SG,
    "sampayuttakā ca khandhā": SAMP_PL,
    "nosaññojanā khandhā": f"các {K} {MEM['nosaññojana']}",
    "saññojanavippayuttā khandhā": f"các {K} {MEM['saññojanavippayutta']}",
    "saññojanasampayuttakā khandhā": SAMP_W,
    "ahetukā saññojanavippayuttā khandhā ca": f"các {K} {P.AHETUKA}, {MEM['saññojanavippayutta']}",
    "uddhaccasahagatā khandhā ca": f"các {K} {UDDH}",
})
A.Y_NP.update(_Y)
_x_phrase_P = A.x_phrase
CONJ_PIECE = {"sampayuttake ca khandhe": SAMP_SG, "mahābhūte ca": f"các {MB}"}


def x_phrase(text):
    """+ conjunctions of fetters / aggregates / base / great elements («kāmarāgasaññojanañca sampayuttake ca
    khandhe», «nosaññojanaṃ ekaṃ khandhañca saññojane ca», «saññojane ca vatthuñca» …) (= 3-01 / 3-03 x_phrase)"""
    t = text.strip()
    if t in P.X_FULL:
        return P.X_FULL[t]
    try:
        return _x_phrase_P(t)
    except (ValueError, KeyError):
        pass
    for k in CONJ_PIECE:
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
    for p in pieces:
        m = re.fullmatch(r"§(\d)§", p)
        out.append(list(CONJ_PIECE.values())[int(m[1])] if m else x_phrase(p))
    return join_and(out)


A.x_phrase = x_phrase

# ================================================================ Pañhāvāra tables (family B, in memory)
CATF = {   # key: (nominative, dative) Pāli of the category noun
    "saññojana": ("saññojano dhammo", "saññojanassa dhammassa"),
    "nosaññojana": ("nosaññojano dhammo", "nosaññojanassa dhammassa"),
    "saññojanasampayutta": ("saññojanasampayutto dhammo", "saññojanasampayuttassa dhammassa"),
    "saññojanavippayutta": ("saññojanavippayutto dhammo", "saññojanavippayuttassa dhammassa"),
    "qsc": ("saññojano ceva saññojanasampayutto ca dhammo", "saññojanassa ceva saññojanasampayuttassa ca dhammassa"),
    "qcn": ("saññojanasampayutto ceva no ca saññojano dhammo",
            "saññojanasampayuttassa ceva no ca saññojanassa dhammassa"),
}
for _k, (_n, _d) in CATF.items():
    B.nom(_n, S.CAT_NOUN.format(a=MEM[_k]), True)
    B.dat(_d, S.CAT_NOUN.format(a=MEM[_k]))
for _n, _d, _ks in (("saññojano ca nosaññojano ca dhammā", "saññojanassa ca nosaññojanassa ca dhammassa",
                     ("saññojana", "nosaññojana")),
                    ("saññojanasampayutto ca saññojanavippayutto ca dhammā",
                     "saññojanasampayuttassa ca saññojanavippayuttassa ca dhammassa",
                     ("saññojanasampayutta", "saññojanavippayutta")),
                    ("saññojano ceva saññojanasampayutto ca saññojanasampayutto ceva no ca saññojano ca dhammā",
                     "saññojanassa ceva saññojanasampayuttassa ca saññojanasampayuttassa ceva no ca saññojanassa ca "
                     "dhammassa", ("qsc", "qcn"))):
    B.nom(_n, S.cats_vi(list(_ks)))
    B.dat(_d, S.cats_vi(list(_ks)))
# member forms of the noun phrases of the pañhā lines (= 3-01 FORMS):
#   (key, nom pl, nom sg masc, fem sg, dat pl, acc pl, adhipati compound)
FORMS = [
    ("saññojana", [], [], [], [], [], []),
    ("nosaññojana", ["nosaññojanā"], ["nosaññojano"], [], ["nosaññojanānaṃ"], ["nosaññojane"], []),
    ("saññojanasampayutta", ["saññojanasampayuttā", "saññojanasampayuttakā"], ["saññojanasampayutto"],
     ["saññojanasampayuttā", "saññojanasampayuttakā"], ["saññojanasampayuttānaṃ", "saññojanasampayuttakānaṃ"],
     ["saññojanasampayutte"], ["saññojanasampayuttādhipati"]),
    ("saññojanavippayutta", ["saññojanavippayuttā"], ["saññojanavippayutto"], ["saññojanavippayuttā"],
     ["saññojanavippayuttānaṃ"], ["saññojanavippayutte"], ["saññojanavippayuttādhipati"]),
    ("qcn", ["saññojanasampayuttā ceva no ca saññojanā"], [], [], [], ["saññojanasampayutte ceva no ca saññojane"],
     []),
]
for _k, _npl, _nsg, _fem, _dpl, _apl, _adh in FORMS:
    _v = MEM[_k]
    for _f in _npl:
        B.nom(f"{_f} khandhā", f"các {K} {_v}")
        B.nom(f"{_f} hetū", f"các gốc rễ {_v}")
        B.nom(f"purimā purimā {_f} khandhā", f"các {K} {_v} trước, trước nữa")
        B.nom(f"pacchājātā {_f} khandhā", f"các {K} {_v} sinh ra sau")
        B.nom(f"{_f} khandhā ca mahābhūtā ca", f"các {K} {_v} và các {MB}")
        B.nom(f"{_f} khandhā ca kabaḷīkāro āhāro ca", f"các {K} {_v} và thức ăn trong vai trò dưỡng chất")
        B.nom(f"{_f} khandhā ca rūpajīvitindriyañca", f"các {K} {_v} và năng lực sống thuộc vật chất")
        B.nom(f"{_f} khandhā ca moho ca", f"các {K} {_v} và {MOHA}")
        B.nom(f"{_f} khandhā ca moho ca mahābhūtā ca", f"các {K} {_v}, {MOHA} và các {MB}")
        B.nom(f"pacchājātā {_f} khandhā ca moho ca", f"các {K} {_v} và {MOHA} sinh ra sau")   # = 2-04 / 3-01
        B.NOMY[f"{_f} khandhā"] = f"các {K} {_v}"
        B.NOMY[f"{_f} khandhā ca moho ca"] = f"các {K} {_v} và {MOHA}"
    for _f in _nsg:
        B.nom(f"{_f} eko khandho", f"một {K} {_v}", True)
        B.nom(f"{_f} eko khandho ca vatthu ca", f"một {K} {_v} và {VAT}", True)
    for _f in _fem:
        B.nom(f"{_f} cetanā", A.CETANA.format(a=_v), True)
    for _f in _dpl:
        B.dat(f"{_f} khandhānaṃ", f"các {K} {_v}")
        B.dat(f"pacchimānaṃ pacchimānaṃ {_f} khandhānaṃ", f"các {K} {_v} sau, sau nữa")
    for _f in _apl:
        B.ACC[f"{_f} khandhe"] = f"các {K} {_v}"
        B.ACC[f"{_f} pahīne kilese"] = f"các phiền não {_v} đã được dứt bỏ"      # = 2-04 / 3-01
        B.ACC[f"{_f} khandhe ca mohañca"] = f"các {K} {_v} và {MOHA}"
    for _f in _adh:
        B.nom(_f, f"yếu tố chủ đạo {_v}", True)                                  # = B «yếu tố chủ đạo thiện»
for _n, _v, _sg in (("saññojanā", SNJ_PL, False), ("purimā purimā saññojanā", f"{SNJ_PL} trước, trước nữa", False),
                    ("saññojanā hetū", f"các gốc rễ {MEM['saññojana']}", False),
                    ("saññojanā ceva saññojanasampayuttā ca hetū", f"các gốc rễ {MEM['qsc']}", False),
                    ("uddhaccasahagatā cetanā", A.CETANA.format(a=UDDH), True)):
    B.nom(_n, _v, _sg)
for _n, _v in (("saññojanānaṃ", SNJ_PL), ("pacchimānaṃ pacchimānaṃ saññojanānaṃ", f"{SNJ_PL} sau, sau nữa"),
               ("sampayuttakānaṃ saññojanānaṃ", f"{SNJ_PL} gắn liền với {H.PRON}"),     # «nó» / «chúng» (3-01)
               # two datives whose pronoun refers to the first one: «cho các xiềng xích và cho các khối … với chúng»
               ("saññojanānaṃ sampayuttakānañca khandhānaṃ", f"{SNJ_PL} và cho {SAMP_PL}"),
               ("pacchimassa pacchimassa uddhaccasahagatassa mohassa", f"{MOHA_Q} {UDDH} sau, sau nữa"),
               ("uddhaccasahagatassa mohassa", f"{MOHA_Q} {UDDH}")):
    B.dat(_n, _v)
for _r, _v in FETTER_VI.items():
    B.nom(f"{_r}saññojano", _v, True)                        # ^7-27-106 «kāmarāgasaññojano» (masculine, as written)
    B.dat(f"{_r}saññojanassa", _v)
B.NOMY.update({
    "saññojanā": SNJ_PL, "saññojanasampayuttakā khandhā": SAMP_W,
    "saññojanā ca sampayuttakā ca khandhā": f"{SNJ_PL} và {SAMP_PL}",
    "saññojanā ca saññojanasampayuttakā ca khandhā": f"{SNJ_PL} và {SAMP_W}",
    "saññojanasampayuttā ceva no ca saññojanā khandhā": f"các {K} {MEM['qcn']}",
    "saññojanavippayuttā khandhā ca moho ca": f"các {K} {MEM['saññojanavippayutta']} và {MOHA}",
})
B.ACC.update({
    "saññojane": SNJ_PL, "saññojanaṃ": SNJ_SG,
    "saññojane ca sampayuttake ca khandhe": f"{SNJ_PL} và {SAMP_PL}",
    "uddhaccasahagate khandhe ca mohañca": f"các {K} {UDDH} và {MOHA}",
})
for _k, _x in list(B.ACC.items()):                         # «vatthuṃ X khandhe»: two objects side by side (= 1-05
    if re.fullmatch(r"\S+ (?:ceva no ca \S+ )?khandhe(?: ca mohañca)?", _k) and not _k.startswith("vatthuṃ"):
        B.ACC[f"vatthuṃ {_k}"] = f"{VAT}, {_x}"            #   «chỗ dựa, các khối …»)
B.ACC["senāsanaṃ mohaṃ"] = f"{B.SENASANA}, {MOHA}"          # ^7-27-78 two objects side by side (= «vatthuṃ X khandhe»)
B.nom("senāsanaṃ moho", f"{B.SENASANA}, {MOHA}", True)      # ^7-27-78 (2) «senāsanaṃ moho rāgassa» (no «ca»)
B.nom("nosaññojano", f"một {K} {MEM['nosaññojana']}", True)   # ^7-27-30 «Sahajāto – nosaññojano…pe…» (cut; = 3-01)
B.dat("pacchimānaṃ", f"các {K} sau")                        # «… khandhā pacchimānaṃ…pe…» (cut; head noun supplied)
H.ADV_ONLY["maggā"] = "từ con đường"                       # «ariyā maggā…pe…» (cut; = 3-01 «jhānā» «từ tầng thiền»)
# «dānaṃ (datvā) sīlaṃ…pe… uposathakammaṃ…pe…» cut short: the words of 3-01 DANA_CUT («sau khi bố thí, giới hạnh…
# thực hành ngày trai giới»), piece by piece
H.WORD_ONLY.update({"dānaṃ": "sau khi bố thí",             # = 3-03 «dānaṃ…pe… = sau khi bố thí…»
                    "dānaṃ datvā sīlaṃ": f"sau khi bố thí, {B.QUALITIES['sīl']}",
                    "uposathakammaṃ": "thực hành ngày trai giới"})
H.ADV_ONLY["dānaṃ datvā sīlaṃ"] = H.WORD_ONLY["dānaṃ datvā sīlaṃ"]   # ^7-27-19 «… – dānaṃ datvā sīlaṃ…pe… tīṇi»
assert H.DANA_CUT == f"sau khi bố thí, {B.QUALITIES['sīl']}… thực hành ngày trai giới"
A.Y_NP["uddhaccasahagato moho ca"] = f"{MOHA_Q} {UDDH}"
B.SAMANGI_C.update({"nosaññojana": MEM["nosaññojana"], "saññojanavippayutta": MEM["saññojanavippayutta"]})
H.SAMANGI_X.update({"nosaññojana": MEM["nosaññojana"], "saññojanavippayutta": MEM["saññojanavippayutta"]})
B.LEX_KEYS[:] = sorted(B.LEX, key=len, reverse=True)

# ================================================================ notes new in this chapter
PANHA, KATABBA, SIMILAR, NINNANA = H.PANHA, H.KATABBA, H.SIMILAR, H.NINNANA
PATICCA_VARA, YAVA_ASANNA, EVAM_G = H.PATICCA_VARA, H.YAVA_ASANNA, H.EVAM_G
SAMKHITTA = A.SAMKHITTA[:-1]                                    # «Đã được tóm lược»
VIBHAJITABBA = P.VIBHAJITABBA                                   # «nên được phân tích»
VITTHARETABBA = "nên được trình bày chi tiết"                   # (= sample / 3-01)
VARA = {v: low(S.SECTION[v]) for v in ("Paṭiccavāro", "Sahajātavāro", "Paccayavāro", "Nissayavāro",
                                       "Saṃsaṭṭhavāro", "Sampayuttavāro")}
GANANA2 = f"hai {C.GANANA} còn lại"                             # itare dve gaṇanā (3-01 «Hai cách đếm còn lại»)
ASAVA_DUKA = low(S.DUKA_NAME.format(x="ô nhiễm"))               # āsava (the āsava pair; = 3-03 / 4-17 heading)
LOKIYA_DUKA = low(S.DUKA_NAME.format(x="thế gian"))             # lokiyaduka (pi-2 «Bộ đôi về thế gian»)
CULANTARA = low(S.ANTARADUKA["Cūḷantaradukaṃ"])                 # «bộ đôi xen giữa nhỏ» (pi-1)
LOKUTTARA = "phần vượt thế gian"                                # lokuttaraṃ (pi-1 «vượt thế gian»; = 3-03)
ARUPA_ONLY = "chỉ phần phi vật chất"                            # arūpāyeva (3-01 «chỉ có phần phi vật chất»)
NANAKKHANIKA = B.LABELS["nānākkhaṇikā"]                         # «khác thời điểm» (B)
ADHI2 = f"cả {B.LABELS['ārammaṇādhipati']} lẫn {B.LABELS['sahajātādhipati']}"
NOTE_34 = {
    # Paṭicca family
    "cakkaṃ bandhitabbaṃ": "nên kết thành vòng xoay",           # B «Nên kết thành vòng xoay.»
    "cakkaṃ. Saṃkhittaṃ": f"{H.NOTE_01['cakkaṃ']}. {SAMKHITTA}",
    "Ārammaṇapaccaye rūpaṃ natthi. Adhipatipaccayo hetusadiso, vicikicchāsaññojanaṃ natthi.":
        (f"Ở {S.cond_name('ārammaṇa')} không có vật chất. {cap(S.cond_name('adhipati'))} "
         f"{SIMILAR.format(x=S.cond_name('hetu'))}, không có {FETTER_VI['vicikicchā']}."),
    "yāva asaññasattā, saṃkhittaṃ": f"{YAVA_ASANNA}, {low(SAMKHITTA)}",
    "yāva asaññasattā, mahābhūtā": f"{YAVA_ASANNA}, các {MB}",
    "yāva mahābhūtā": f"cho đến các {MB}",                      # = 5-04
    "yāva paṭisandhi": f"cho đến {C.PATISANDHI_N}",
    "Saṃkhittaṃ. Āsavagocchakasadisaṃ. Naārammaṇāpi sabbe uddharitabbā.":
        (f"{SAMKHITTA}. {cap(SIMILAR.format(x=low(S.translate_heading_text('Āsavagocchakaṃ'))))}. "
         f"Tất cả các trường hợp {low(S.cond_abl('ārammaṇa', True))} cũng nên được trích xuất."),
    "evaṃ sabbaṃ gaṇetabbaṃ": f"tất cả {EVAM_G}",
    "paṭiccasadisaṃ": SIMILAR.format(x=PATICCA_VARA), "paṭiccasadisā": SIMILAR.format(x=PATICCA_VARA),
    "yattha yattha vatthu labbhati, tattha tattha ninnetabbaṃ":
        f"ở bất cứ chỗ nào có {VAT}, ở chỗ ấy nên đưa vào",
    "Evaṃ itarepi dve gaṇanā ca nissayavāro ca kātabbo.":
        f"Như vậy, cả {GANANA2} lẫn {VARA['Nissayavāro']} đều {KATABBA}.",   # harmonise: = 3-07 / 3-10 / 4-01
    "evaṃ nava pañhā. Arūpāyeva kātabbā": f"chín {PANHA} như vậy. {cap(ARUPA_ONLY)} {KATABBA}",
    "Saṃsaṭṭhavāropi sampayuttavāropi evaṃ kātabbā.":
        f"Cả {VARA['Saṃsaṭṭhavāro']} và {VARA['Sampayuttavāro']} đều {KATABBA} như vậy.",   # «và» (= 3-02 / 2-08)
    "anulomamātikā": f"ma trận của {low(C.MODE['anulomaṃ'])}",   # mātikā «ma trận» (core term)
    "Cūḷantaraduke lokiyadukasadisaṃ, ninnānākaraṇaṃ.":
        f"{cap(SIMILAR.format(x=f'{LOKIYA_DUKA} trong {CULANTARA}'))}, {NINNANA}.",
    "Imaṃ dukaṃ cūḷantaraduke lokiyadukasadisaṃ ninnānākaraṇaṃ.":
        f"Bộ đôi này {SIMILAR.format(x=f'{LOKIYA_DUKA} trong {CULANTARA}')}, {NINNANA}.",
    "Saññojanagocchake paṭhamadukasadisaṃ.":
        f"{cap(SIMILAR.format(x='bộ đôi thứ nhất trong ' + low(S.translate_heading_text('Saññojanagocchakaṃ'))))}.",
    "Evaṃ imampi dukaṃ vitthāretabbaṃ, ninnānākaraṇaṃ ṭhapetvā lokuttaraṃ":
        f"Bộ đôi này cũng {VITTHARETABBA} như vậy, {NINNANA}, {C.THAPETVA} {LOKUTTARA}"
        if hasattr(C, "THAPETVA") else
        f"Bộ đôi này cũng {VITTHARETABBA} như vậy, {NINNANA}, ngoại trừ {LOKUTTARA}",
    ("Evaṃ itare dve gaṇanāpi sahajātavāropi kātabbo. Paccayavāropi nissayavāropi saṃsaṭṭhavāropi "
     "sampayuttavāropi paṭiccavārasadisā."):
        (f"Như vậy, cả {GANANA2} lẫn {VARA['Sahajātavāro']} đều {KATABBA}. Cả "   # harmonise: = 3-07 / 4-01
         f"{join_and([VARA[v] for v in ('Paccayavāro', 'Nissayavāro', 'Saṃsaṭṭhavāro', 'Sampayuttavāro')])} đều "
         f"{SIMILAR.format(x=PATICCA_VARA)}."),                  # «Cả a, b, c và d đều» (= 3-02 vara_list / 2-08)
    "Itare dve gaṇanāpi sampayuttavāropi kātabbo.":
        f"Cả {GANANA2} lẫn {VARA['Sampayuttavāro']} đều {KATABBA}.",   # harmonise: the 3-07 form without «Evaṃ»
    "Nissayavāropi paccayavārasadiso.":
        f"{S.SECTION['Nissayavāro']} cũng {SIMILAR.format(x=VARA['Paccayavāro'])}.",
    "saṃkhittaṃ, evaṃ kātabbaṃ": f"{low(SAMKHITTA)}, {KATABBA} như vậy",
    "anulomapadāni gaṇitabbāni": f"các thuật ngữ của {low(C.MODE['anulomaṃ'])} nên được đếm",
    "anulomapadāni kātabbāni": f"các thuật ngữ của {low(C.MODE['anulomaṃ'])} {KATABBA}",
    "dve pañhā kātabbā": f"hai {PANHA} {KATABBA}",
    # Pañhāvāro
    "ārabbhayeva kātabbā": f"chỉ {KATABBA} theo cách lấy làm đối tượng",
    "garukārammaṇā": "các đối tượng được trân trọng",           # = 3-03
    "tiṇṇampi ārammaṇādhipati, sahajātādhipatipi kātabbā, vibhajitabbā tīṇipi":
        f"cho cả ba, {ADHI2} đều {KATABBA}, cả ba đều {VIBHAJITABBA}",
    "evaṃ dvepi kātabbā": f"cả hai cũng {KATABBA} như vậy",
    "evaṃ tīṇipi": "cả ba cũng như vậy",
    "vibhajitabbaṃ": VIBHAJITABBA,
    "saṃkhittaṃ, āsavasadisaṃ": f"{low(SAMKHITTA)}, {SIMILAR.format(x=ASAVA_DUKA)}",
    "vibhajitabbaṃ āsavasadisaṃ": f"{VIBHAJITABBA} {SIMILAR.format(x=ASAVA_DUKA)}",
    "āsavasadisaṃ": SIMILAR.format(x=ASAVA_DUKA),
    "saṃkhittaṃ. Vitthāretabbaṃ": f"{low(SAMKHITTA)}. {cap(VITTHARETABBA)}",
    "āvajjanāpi vuṭṭhānampi natthi": f"không có cả {B.AVAJJANA} lẫn {B.VUTTHANA}",
    "imāsu tīsupi pañhāsu ārammaṇādhipatipi sahajātādhipatipi kātabbā":
        f"ở cả ba {PANHA} này, {ADHI2} đều {KATABBA}",
    "ninnānākaraṇaṃ, vibhajanā natthi. Ārammaṇasadisā":
        f"{NINNANA}, không có sự phân tích. {cap(SIMILAR.format(x=S.cond_name('ārammaṇa')))}",
    "ārammaṇanayena kātabbā": f"{KATABBA} theo phương pháp của {S.cond_name('ārammaṇa')}",
    "Saṃkhittaṃ. Evaṃ nava pañhā kātabbā. Tīsuyeva padesu parivattetabbā, nānākkhaṇikā natthi.":
        (f"{SAMKHITTA}. Chín {PANHA} {KATABBA} như vậy. Chỉ nên hoán đổi trong ba thuật ngữ, không có loại "
         f"{NANAKKHANIKA}."),
}
_ni04_H = P.note_inner_04


def note_inner_04(t):
    t2 = t.strip()
    if t2 in NOTE_34:
        return NOTE_34[t2]
    return _ni04_H(t)


P.note_inner_04 = note_inner_04
_clause_H = B.clause


def clause(c):
    """+ a clause after a note («(Mūlaṃ kātabbaṃ) saññojane ārabbha … uppajjanti»)"""
    c = c.strip()
    m = re.fullmatch(r"(?P<n>\([^()]*\)) (?P<r>.+)", c)
    if m:
        return A.note(m["n"]) + " " + B.clause(m["r"])
    return _clause_H(c)


B.clause = clause

# ================================================================ headings
DUKA_X = {   # pair headings (coordinator rule; = 5-04 DUKA_X): «là N» member -> bare noun, else «những gì …»
    "Saññojana": W, "Saññojaniya": "những gì " + MEM["saññojaniya"],
    "Saññojanasampayutta": "những gì " + MEM["saññojanasampayutta"],
    "Saññojanasaññojaniya": "những gì " + MEM["qss"],
    "Saññojanasaññojanasampayutta": "những gì " + MEM["qsc"],
    "Saññojanavippayuttasaññojaniya": "những gì " + MEM["qvs"],
}
HEAD_04 = {
    "1-4. Paccayānulomādi": "1-4. " + S.ADI.format(x=S.PACCAYA_MODE["Paccayānulomaṃ"]),
    "1-7. Paṭiccavārādi": "1-7. " + S.ADI.format(x=S.SECTION["Paṭiccavāro"]),            # = 5-04
}


def heading(t, pan):
    if t in HEAD_04:
        return HEAD_04[t]
    m = re.fullmatch(r"(?P<x>\S+)dukaṃ", t)
    if m and m["x"] in DUKA_X:
        return S.DUKA_NAME.format(x=DUKA_X[m["x"]])
    return H.heading(t, pan)


CLOSE = H.CLOSE                              # Xdukaṃ / Xgocchakaṃ niṭṭhitaṃ. (= 3-06 / 3-01)
EXACT_04 = {}
for _x in DUKA_X:
    EXACT_04[f"{_x}dukaṃ niṭṭhitaṃ."] = CLOSE.format(x=S.DUKA_NAME.format(x=DUKA_X[_x]))
EXACT_04["Saññojanagocchakaṃ niṭṭhitaṃ."] = CLOSE.format(x=S.translate_heading_text("Saññojanagocchakaṃ"))

# ================================================================ slips (rendered as meant; listed in the notes)
SLIPS = [
    ("…pe….(1)", "…pe…. (1)"),                    # ^7-27-63 no space before «(1)»
    ("natthi )", "natthi)"),                      # ^7-27-82 spacing
]


def normalize(t, pan):
    for a, b in SLIPS + H.SLIPS:
        t = t.replace(a, b)
    t = re.sub(r"(?<=\S) +(…)", r"\1", t)          # «aniccato …pe…», «paccayo … nava»: no space before «…» (= 3-01)
    t = P.normalize(t)
    return t if pan else tokenize(t)


# ================================================================ Pañhāvāra chains «S O Xpaccayena paccayo… N… Ypaccayena paccayo… N»
CHAIN_HINT = re.compile(r"paccayena paccayo…(?:pe…)? ?(?:ekaṃ|dve|tīṇi|cattāri|pañca|cha|satta|nava)\b")
NOTE_RE = re.compile(r"\((?:[^()]|\([^()]*\))*\)")


def chain_piece(p):
    p = p.strip()
    m = re.fullmatch(r"(?P<b>.*?)\s*(?P<n>\((?:[^()]|\([^()]*\))*\))", p)
    if m:
        return (chain_piece(m["b"]) + " " if m["b"] else "") + A.note(m["n"])
    if p in S.NUMW:
        return C.CASES.format(n=S.NUMW[p])
    m = re.fullmatch(rf"(?P<k>{S.STEMS_RE})paccayena paccayo", p)
    if m:
        return B.VERB_GIVES.format(x=S.COND[m["k"]])
    return cap(B.gives(low(p)))


def chain_line(t):
    """the pañhā line as a chain of pieces cut by «…» (1-02 / 1-05 / 2-16 pattern «… làm điều kiện bằng điều kiện Y…»,
    a count «… N trường hợp», 4-10 / A TINI)"""
    t = B.norm(t).strip()
    dot = t.endswith(".")
    body = t[:-1] if dot else t
    pieces = re.split(r"…(?:pe…)?", body)
    out = []
    for i, p in enumerate(pieces):
        if not p.strip():
            out.append("")
            continue
        out.append(chain_piece(p))
    return "… ".join(x for x in out[:-1]) + ("…" if out[-1] == "" else "… " + out[-1]) + ("." if dot else "")


def vib_line(t):
    if CHAIN_HINT.search(t) and " – " not in t and ". " not in re.sub(NOTE_RE, "", t):
        return chain_line(t)
    return H.vib_any(t)


# ================================================================ Paṭicca-family lines
def vara_line(t, name):
    toks = t.split()
    if len(toks) > 1 and S.ABL_RE.fullmatch(low(toks[0])) and A._loc(toks[1].strip(",")):
        return H.count_runs(t)                       # «Hetupaccayā naārammaṇe tīṇi, …» (a count line)
    m = NOTE_DIST.fullmatch(t)
    if m:                                            # ^7-27-51 / 53: «… hetupaccayā (yāva paṭisandhi), <dist>. (1)»
        head = H.vara_any(m["f"], name)              # frame without a dash + note (family A)
        with C.vara(name):
            dist = A.distribution(C.to_paticca(m["d"], name))
        return f"{head}, {dist}.{m['n'] or ''}"
    out = H.vara_any(t, name).replace(",…", "…")
    m = re.search(r"\) (\(\d+\))$", t)
    if m and out.endswith(f"). {m[1]}"):            # harmonise: no full stop the Pāli lacks («(cakkaṃ) (1)», ^7-27-11)
        out = out[:-len(m[1]) - 2] + " " + m[1]
    return out


NOTE_DIST = re.compile(r"(?P<f>.+? \S+paccayā \([^()]*\)), (?P<d>.+?)\.(?P<n> \(\d+\))?")


EXACT_LINE = {}


def _exact_lines():
    """lines built from the notes and frames above (need the parsers)"""
    with C.vara("Paṭiccavāro"):
        frag = cap(S.PATICCA.format(a=S.cats_vi(["qva"])))
    EXACT_LINE.update({
        # ^7-27-3 line 4: a note line followed by a condition chain
        ("(Ārammaṇapaccaye rūpaṃ natthi. Adhipatipaccayo hetusadiso, vicikicchāsaññojanaṃ natthi.) "
         "Anantarapaccayā…pe… avigatapaccayā."):
            (f"({NOTE_34['Ārammaṇapaccaye rūpaṃ natthi. Adhipatipaccayo hetusadiso, vicikicchāsaññojanaṃ natthi.']}) "
             f"{cap(S.cond_abl('anantara'))}… {S.cond_abl('avigata')}."),
        # ^7-27-116 line 3: family A fragment + note
        "Qvaaṃ dhammaṃ…pe… (dve pañhā kātabbā).": f"{frag}… ({NOTE_34['dve pañhā kātabbā']}).",
    })


# ================================================================ line driver (= 3-01's)
def build(lines, debug=False):
    _exact_lines()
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
                if t in EXACT_04:
                    vi = EXACT_04[t]
                elif nt in EXACT_LINE:
                    vi = EXACT_LINE[nt]
                elif not pan:
                    vi = vara_line(nt, name)
                elif mode == "vib":
                    vi = vib_line(nt)
                else:
                    vi = H.count_any(nt)
            vi = P.close_open_ca(vi).replace("……", "… …")    # two cuts in a row («vipassati…pe…»): both «…» kept
            out.append(h + vi + sid)
        except (ValueError, KeyError, IndexError, TypeError, AttributeError) as e:
            if not debug:
                raise
            errs.append((i, f"{type(e).__name__}: {str(e)[:300]}"))
            out.append("ERR")
    return out, errs


# ================================================================ checks
CROSS_BOOK = [(x, 1) for x in PI1_STRINGS] + [(PI1_FETTERS, 1), ("Nhóm về xiềng xích", 1), ("vượt thế gian", 1),
                                              ("Bộ đôi về thế gian", 2)]


def check_cross_book():
    texts = {b: "\n".join(p.read_text(encoding="utf-8") for p in sorted(S.RAILS_DIR[b].glob("*.md")))
             for b in {b for _, b in CROSS_BOOK}}
    missing = [(s, b) for s, b in CROSS_BOOK if s not in texts[b]]
    for s, b in missing:
        print(f"CROSS-BOOK MISSING in pi-{b}: {s}")
    assert not missing
    print(f"3-04 cross-book asserts: {len(CROSS_BOOK)} strings found")


MODELS = H.MODELS + ("3-01-hetugocchaka.md", "3-03-asavagocchaka.md")


def check_model(pali, out_lines):
    """identical Pāli lines (IDs aside) in finished chapters must have identical Vietnamese (= 3-01 check)"""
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
        print(f"MODEL DIFF line {i} ({n}):\n  model: {a}\n  3-04:  {b}")
    print(f"lines identical in Pāli with finished chapters: {same}; Vietnamese differs: {len(diff)}")
    return diff


def main():
    debug = "--debug" in sys.argv
    if "--trace" in sys.argv:
        import faulthandler
        faulthandler.dump_traceback_later(60, exit=True)
    pali = unicodedata.normalize("NFC", PALI.read_text(encoding="utf-8")).split("\n")
    out_lines, errs = build(pali, debug)
    if debug:
        for i, e in errs:
            print(i, e)
        print(len(errs), "errors")
        if "--show" in sys.argv:
            for i, (p, v) in enumerate(zip(pali, out_lines), 1):
                if p.strip():
                    print(f"{i} PI: {p}\n{i} VI: {v}")
        return
    S.check_cross_book()
    A.check_cross_book()
    C.check_cross_book()
    B.check_cross_book_b()
    T3.check_cross_book()
    E.check_cross_book()
    P.check_cross_book()
    H.check_cross_book()
    check_cross_book()
    out_lines = [unicodedata.normalize("NFC", x) for x in out_lines]
    text = "\n".join(out_lines)
    assert len(out_lines) == len(pali)
    assert all(bool(a.strip()) == bool(b.strip()) for a, b in zip(pali, out_lines))
    diff = check_model(pali, out_lines)
    probs = S.check_lines(pali, text, NAME)
    for p, v in zip([x for x in pali if x.strip()], [x for x in out_lines if x.strip()]):
        if (" là là " in v or "sinh khởi sinh khởi" in v or "sinh sinh" in v or P.OPEN_CA in v or H.PRON in v
                or re.search(r"\bq(?:ss|sn|sc|cn|vs|va)", v)):
            probs.append(f"doubled word / marker / token: {v[:90]!r}")
        if p.count("(") != v.count("(") or p.count(")") != v.count(")"):
            probs.append(f"bracket count differs: {v[:90]!r}")
        pe = p.count("…pe…") + p.replace("…pe…", "").count("…")
        if pe != v.count("…"):
            probs.append(f"ellipsis count {pe} vs {v.count('…')}: {v[:90]!r}")
    for p in probs[:80]:
        print("PROBLEM", p)
    print(f"{len(probs)} problems, {len(diff)} model differences")
    if probs or diff:
        sys.exit(1)
    with open(OUT, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    segs = len(re.findall(r"\^[0-9A-Za-z-]+\s*$", text, flags=re.M))
    print(f"wrote {OUT.name}: {len(text.splitlines())} lines, {segs} segments")
    print("line checks: OK")


if __name__ == "__main__":
    main()
