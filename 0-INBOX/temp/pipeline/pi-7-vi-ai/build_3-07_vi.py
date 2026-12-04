# -*- coding: utf-8 -*-
"""pi-7 (Paṭṭhāna) Vietnamese zero-shot: chapter 3-07-nivaranagocchaka (Nīvaraṇagocchakaṃ, the six pairs of the
hindrance cluster: Nīvaraṇa-, Nīvaraṇiya-, Nīvaraṇasampayutta-, Nīvaraṇanīvaraṇiya-, Nīvaraṇanīvaraṇasampayutta-,
Nīvaraṇavippayuttanīvaraṇiyadukaṃ).

Every repeated frame comes from the frame setters (imported, extended in memory only; no other file is edited):
    family A  build_1-01A_vi   Paṭiccavāra frames, distribution phrases, Saṅkhyāvāra count lines, notes
    family C  build_1-01C_vi   vāra relation words, fallback parser, notes
    family B  build_1-01B_vi   Pañhāvāra frame «A làm điều kiện bằng điều kiện X cho B», LEX, prose clauses
    1-03 / 1-05 / 2-04         line drivers, open frames, notes, the moha phrases («si mê», «sự si mê có …»)
    3-01      build_3-01_vi    the Duka chapter driver of the hetu cluster (same layout): line driver, notes
                               («cakkaṃ» «vòng xoay», «Mūlaṃ pucchitabbaṃ» …), pronoun «gắn liền với nó / chúng»,
                               clause and mixed-chain helpers.
The design follows build_3-03_vi.py (āsava cluster, same six-pair layout): multi-word members are merged into one
internal token in the Paṭicca-family lines (never written); in the Pañhāvāra they are B LEX entries.
What is new here: the members of the six nīvaraṇa pairs (pi-1 matrix ^1-M2-44 … ^1-M2-48, ^1-1178 / ^1-1179;
= 4-17 / 5-04 «là chướng ngại»), the hindrances by name (pi-1 ^1-1158 / ^1-1176), the pair headings (coordinator
rule) and the notes of this chapter (all in notes-3-07.md).

    python -I -X utf8 -B build_3-07_vi.py           writes AI_translation/vietnamese/…zeroshot…/3-07-nivaranagocchaka.md
    python -I -X utf8 -B build_3-07_vi.py --debug   prints the lines no rule covers (writes nothing)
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
R = importlib.import_module("build_3-03_vi")      # 3-03 (āsava cluster, same layout; imports and extends 3-01)
Q = R.Q                                           # 3-01 (imports and extends 2-04, 1-03, 1-05, C, A, B)
P, T3, E, C, A, S, B = Q.P, Q.T3, Q.E, Q.C, Q.A, Q.S, Q.B
cap, low, join_and = S.cap, S.low, S.join_and

NAME = "3-07-nivaranagocchaka.md"
PALI = S.PALI_DIR / NAME
OUT = S.OUT_DIR / NAME
K, MB, VAT = S.KHANDHA, S.MAHABHUTA, S.VATTHU
MOHA, MOHA_Q, VU = P.MOHA, P.MOHA_Q, P.VU                   # «si mê» / «sự si mê» / «có sự hoài nghi … hay …»

# ================================================================ the six pairs (pi-1; = 4-17 / 5-04 «là chướng ngại»)
W = "chướng ngại"                                           # nīvaraṇa (pi-1 core term)
MEM = {   # key -> pi-1 wording after «Các hiện tượng » (internal tokens j… for the multi-word members)
    "nīvaraṇa": f"là {W}", "nonīvaraṇa": f"không phải là {W}",                              # ^1-M2-44
    "nīvaraṇiya": f"là đối tượng của {W}", "anīvaraṇiya": f"không phải là đối tượng của {W}",  # ^1-M2-45
    "nīvaraṇasampayutta": f"gắn liền với {W}", "nīvaraṇavippayutta": f"không gắn liền với {W}",   # ^1-M2-46
    "jns": f"vừa là {W} vừa là đối tượng của {W}",                                       # ^1-M2-47 (a)
    "jin": f"là đối tượng của {W} nhưng không phải là {W}",                              # ^1-M2-47 (b)
    "jnc": f"vừa là {W} vừa gắn liền với {W}",                                           # ^1-M2-48 (a)
    "jcn": f"gắn liền với {W} nhưng không phải là {W}",                                  # ^1-M2-48 (b)
    "jvs": f"không gắn liền với {W} nhưng là đối tượng của {W}",                         # pi-1 ^1-1178
    "jva": f"không gắn liền với {W} và không phải là đối tượng của {W}",                 # pi-1 ^1-1179
}
PI1_STRINGS = [f"Các hiện tượng {MEM[k]}." for k in ("nīvaraṇa", "nonīvaraṇa", "nīvaraṇiya", "anīvaraṇiya",
                                                      "nīvaraṇasampayutta", "nīvaraṇavippayutta", "jns", "jin",
                                                      "jnc", "jcn")] + [
    f"những hiện tượng này {MEM['jvs']}", f"những hiện tượng này {MEM['jva']}"]
# the hindrances by name (pi-1 ^1-1158 «chướng ngại ý muốn dục lạc, chướng ngại ác ý, …»; ^1-1176 xao động / hối tiếc)
NIV = {"kāmacchanda": "ý muốn dục lạc", "byāpāda": "ác ý", "thinamiddha": "uể oải và đờ đẫn",
       "uddhacca": "xao động", "kukkucca": "hối tiếc", "vicikicchā": "hoài nghi", "avijjā": "vô minh"}
NIV_VI = {k: f"{W} {v}" for k, v in NIV.items()}
PI1_NIV = ("Sáu chướng ngại – chướng ngại ý muốn dục lạc, chướng ngại ác ý, chướng ngại uể oải và đờ đẫn, "
           "chướng ngại xao động và hối tiếc, chướng ngại hoài nghi, chướng ngại vô minh.")
NIV_PL = f"các {W}"                                          # nīvaraṇā / nīvaraṇe / nīvaraṇānaṃ (plural noun)
NIV_SG = W                                                    # nīvaraṇañca (one hindrance)

ACC_F = {"nīvaraṇa": ("nīvaraṇaṃ", "nīvaraṇañca"), "nonīvaraṇa": ("nonīvaraṇaṃ", "nonīvaraṇañca"),
         "nīvaraṇiya": ("nīvaraṇiyaṃ", "nīvaraṇiyañca"), "anīvaraṇiya": ("anīvaraṇiyaṃ", "anīvaraṇiyañca"),
         "nīvaraṇasampayutta": ("nīvaraṇasampayuttaṃ", "nīvaraṇasampayuttañca"),
         "nīvaraṇavippayutta": ("nīvaraṇavippayuttaṃ", "nīvaraṇavippayuttañca"),
         "jns": ("jnsaṃ",), "jin": ("jinaṃ",), "jnc": ("jncaṃ",), "jcn": ("jcnaṃ",), "jvs": ("jvsaṃ",),
         "jva": ("jvaaṃ",)}
NOM_F = {"nīvaraṇa": "nīvaraṇo", "nonīvaraṇa": "nonīvaraṇo", "nīvaraṇiya": "nīvaraṇiyo",
         "anīvaraṇiya": "anīvaraṇiyo", "nīvaraṇasampayutta": "nīvaraṇasampayutto",
         "nīvaraṇavippayutta": "nīvaraṇavippayutto", "jns": "jnso", "jin": "jino", "jnc": "jnco", "jcn": "jcno",
         "jvs": "jvso", "jva": "jvao"}
TOKENS = [   # Paṭicca-family lines only (longest first)
    (r"nīvaraṇañceva nīvaraṇiyañca", "jnsaṃ"), (r"nīvaraṇañceva nīvaraṇasampayuttañca", "jncaṃ"),
    (r"nīvaraṇiyañceva no ca nīvaraṇañca", "jinaṃ ca"), (r"nīvaraṇiyañceva no ca nīvaraṇaṃ", "jinaṃ"),
    (r"nīvaraṇasampayuttañceva no ca nīvaraṇañca", "jcnaṃ ca"),
    (r"nīvaraṇasampayuttañceva no ca nīvaraṇaṃ", "jcnaṃ"),
    (r"nīvaraṇo ceva nīvaraṇiyo ca", "jnso"), (r"nīvaraṇo ceva nīvaraṇasampayutto ca", "jnco"),
    (r"nīvaraṇiyo ceva no ca nīvaraṇo", "jino"), (r"nīvaraṇasampayutto ceva no ca nīvaraṇo", "jcno"),
    (r"nīvaraṇiye ceva no ca nīvaraṇe", "jine"), (r"nīvaraṇasampayutte ceva no ca nīvaraṇe", "jcne"),
    (r"nīvaraṇavippayuttaṃ nīvaraṇiyaṃ", "jvsaṃ"), (r"nīvaraṇavippayuttaṃ anīvaraṇiyaṃ", "jvaaṃ"),
    (r"nīvaraṇavippayutto nīvaraṇiyo", "jvso"), (r"nīvaraṇavippayutto anīvaraṇiyo", "jvao"),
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

SAMP_PL = Q.SAMP_PL                                          # «các khối gắn liền với chúng» (3-01)
SAMP_SG = Q.SAMP_SG                                          # «các khối gắn liền với nó» (5-04 / 2-04)

# ================================================================ Paṭicca-family tables (family A, in memory)
_q = A.X_ADJ
for _k in ("nonīvaraṇa", "nīvaraṇiya", "anīvaraṇiya", "nīvaraṇasampayutta", "nīvaraṇavippayutta"):
    _q[_k[:-1] + "aṃ"] = MEM[_k]
    _q[_k[:-1] + "e"] = MEM[_k]
    _q[f"ahetukaṃ {_k[:-1]}aṃ"] = f"{P.AHETUKA}, {MEM[_k]}"   # two qualifiers: comma (= 1-04 / 2-04 / 3-01 / 3-03)
for _k in ("jin", "jcn", "jvs", "jva"):
    _q[("jvaaṃ" if _k == "jva" else _k + "aṃ")] = MEM[_k]
    _q[_k + "e"] = MEM[_k]
X_NIV = {f"{k}nīvaraṇaṃ": v for k, v in NIV_VI.items()}
P.X_FULL.update(X_NIV)
P.X_FULL.update({"nīvaraṇe": NIV_PL, "nīvaraṇaṃ": NIV_SG})
_Y = {f"{k}nīvaraṇaṃ": v for k, v in NIV_VI.items()}
_Y.update({
    "nīvaraṇā": NIV_PL, "nīvaraṇā ca": NIV_PL,
    "sampayuttakā ca khandhā": SAMP_PL,
    "nonīvaraṇā khandhā": f"các {K} {MEM['nonīvaraṇa']}",
    "ahetukā nonīvaraṇā khandhā": f"các {K} {P.AHETUKA}, {MEM['nonīvaraṇa']}",
    "nīvaraṇasampayuttā khandhā": f"các {K} {MEM['nīvaraṇasampayutta']}",
    "nīvaraṇavippayuttā khandhā": f"các {K} {MEM['nīvaraṇavippayutta']}",
    "ahetukā nīvaraṇavippayuttā khandhā": f"các {K} {P.AHETUKA}, {MEM['nīvaraṇavippayutta']}",
    "vicikicchāsahagato uddhaccasahagato moho": f"{MOHA_Q} {VU}",
})
A.Y_NP.update(_Y)

# ================================================================ Pañhāvāra tables (family B, in memory)
CATF = {   # key: (nominative, dative) Pāli of the category noun
    "nīvaraṇa": ("nīvaraṇo dhammo", "nīvaraṇassa dhammassa"),
    "nonīvaraṇa": ("nonīvaraṇo dhammo", "nonīvaraṇassa dhammassa"),
    "nīvaraṇasampayutta": ("nīvaraṇasampayutto dhammo", "nīvaraṇasampayuttassa dhammassa"),
    "nīvaraṇavippayutta": ("nīvaraṇavippayutto dhammo", "nīvaraṇavippayuttassa dhammassa"),
    "jns": ("nīvaraṇo ceva nīvaraṇiyo ca dhammo", "nīvaraṇassa ceva nīvaraṇiyassa ca dhammassa"),
    "jin": ("nīvaraṇiyo ceva no ca nīvaraṇo dhammo", "nīvaraṇiyassa ceva no ca nīvaraṇassa dhammassa"),
    "jnc": ("nīvaraṇo ceva nīvaraṇasampayutto ca dhammo", "nīvaraṇassa ceva nīvaraṇasampayuttassa ca dhammassa"),
    "jcn": ("nīvaraṇasampayutto ceva no ca nīvaraṇo dhammo",
            "nīvaraṇasampayuttassa ceva no ca nīvaraṇassa dhammassa"),
}
for _k, (_n, _d) in CATF.items():
    B.nom(_n, S.CAT_NOUN.format(a=MEM[_k]), True)
    B.dat(_d, S.CAT_NOUN.format(a=MEM[_k]))
for _n, _d, _ks in (("nīvaraṇo ca nonīvaraṇo ca dhammā", "nīvaraṇassa ca nonīvaraṇassa ca dhammassa",
                     ("nīvaraṇa", "nonīvaraṇa")),
                    ("nīvaraṇasampayutto ca nīvaraṇavippayutto ca dhammā",
                     "nīvaraṇasampayuttassa ca nīvaraṇavippayuttassa ca dhammassa",
                     ("nīvaraṇasampayutta", "nīvaraṇavippayutta")),
                    ("nīvaraṇo ceva nīvaraṇiyo ca nīvaraṇiyo ceva no ca nīvaraṇo ca dhammā",
                     "nīvaraṇassa ceva nīvaraṇiyassa ca nīvaraṇiyassa ceva no ca nīvaraṇassa ca dhammassa",
                     ("jns", "jin")),
                    ("nīvaraṇo ceva nīvaraṇasampayutto ca nīvaraṇasampayutto ceva no ca nīvaraṇo ca dhammā",
                     "nīvaraṇassa ceva nīvaraṇasampayuttassa ca nīvaraṇasampayuttassa ceva no ca nīvaraṇassa ca "
                     "dhammassa", ("jnc", "jcn"))):
    B.nom(_n, S.cats_vi(list(_ks)))
    B.dat(_d, S.cats_vi(list(_ks)))
for _r, _v in NIV_VI.items():
    B.nom(f"{_r}nīvaraṇaṃ", _v, True)
    B.dat(f"{_r}nīvaraṇassa", _v)

END = {"npl": "ā", "nsg": "o", "dpl": "ānaṃ", "dsg": "assa", "apl": "e"}


def form(tpl, case):
    s = tpl.replace("{E}", END[case])
    return s.replace("ānaṃ ceva", "ānañceva")


MEMBER_TPL = [   # (template, Vietnamese member)  (= 3-03 MEMBER_TPL)
    ("nonīvaraṇ{E}", MEM["nonīvaraṇa"]),
    ("nīvaraṇasampayutt{E}", MEM["nīvaraṇasampayutta"]), ("nīvaraṇasampayuttak{E}", MEM["nīvaraṇasampayutta"]),
    ("nīvaraṇavippayutt{E}", MEM["nīvaraṇavippayutta"]),
    ("nīvaraṇiy{E} ceva no ca nīvaraṇ{E}", MEM["jin"]), ("nīvaraṇasampayutt{E} ceva no ca nīvaraṇ{E}", MEM["jcn"]),
]
for _t, _v in MEMBER_TPL:
    npl, nsg, dpl, dsg, apl = (form(_t, c) for c in ("npl", "nsg", "dpl", "dsg", "apl"))
    for _n, _vi, _sg in ((f"{npl} khandhā", f"các {K} {_v}", False), (f"{npl} hetū", f"các gốc rễ {_v}", False),
                         (f"{npl} cetanā", A.CETANA.format(a=_v), True),
                         (f"{npl} āhārā", f"các dưỡng chất {_v}", False),
                         (f"{npl} indriyā", f"các năng lực {_v}", False),
                         (f"{npl} adhipati", f"yếu tố chủ đạo {_v}", True),
                         (f"purimā purimā {npl} khandhā", f"các {K} {_v} trước, trước nữa", False),
                         (f"pacchājātā {npl} khandhā", f"các {K} {_v} sinh ra sau", False),
                         (f"{npl} khandhā ca mahābhūtā ca", f"các {K} {_v} và các {MB}", False),
                         (f"{npl} khandhā ca kabaḷīkāro āhāro ca",
                          f"các {K} {_v} và thức ăn trong vai trò dưỡng chất", False),
                         (f"{npl} khandhā ca rūpajīvitindriyañca",
                          f"các {K} {_v} và năng lực sống thuộc vật chất", False),
                         (f"{npl} khandhā ca vatthu ca", f"các {K} {_v} và {VAT}", False),
                         (f"{nsg} eko khandho", f"một {K} {_v}", True),
                         (f"{nsg} eko khandho ca vatthu ca", f"một {K} {_v} và {VAT}", True)):
        B.nom(_n, _vi, _sg)
    if " " not in _t:
        B.nom(_t.replace("{E}", "ādhipati"), f"yếu tố chủ đạo {_v}", True)   # nonīvaraṇādhipati (= B kusalādhipati)
    B.dat(f"{dpl} khandhānaṃ", f"các {K} {_v}")
    B.dat(f"pacchimānaṃ pacchimānaṃ {dpl} khandhānaṃ", f"các {K} {_v} sau, sau nữa")
    B.ACC[f"{apl} khandhe"] = f"các {K} {_v}"
    B.ACC[f"{apl} pahīne kilese"] = f"các phiền não {_v} đã được dứt bỏ"      # = 2-04
    B.NOMY[f"{npl} khandhā"] = f"các {K} {_v}"
# the hindrances themselves («các chướng ngại»; = 3-03's «các ô nhiễm» lines)
for _n, _v, _sg in (("nīvaraṇā", NIV_PL, False), ("nīvaraṇāni", NIV_PL, False),
                    ("purimā purimā nīvaraṇā", f"{NIV_PL} trước, trước nữa", False),
                    ("pacchājātā nīvaraṇā", f"{NIV_PL} sinh ra sau", False),
                    ("nīvaraṇā hetū", f"các gốc rễ {MEM['nīvaraṇa']}", False),
                    ("nīvaraṇā ca sampayuttakā ca khandhā", f"{NIV_PL} và {SAMP_PL}", False),
                    ("purimā purimā nīvaraṇā ca sampayuttakā ca khandhā",
                     f"{NIV_PL} trước, trước nữa và {SAMP_PL}", False),
                    ("pacchājātā nīvaraṇā ca sampayuttakā ca khandhā", f"{NIV_PL} sinh ra sau và {SAMP_PL}", False),
                    ("nīvaraṇā ca vatthu ca", f"{NIV_PL} và {VAT}", False),
                    ("nīvaraṇā ca mahābhūtā ca", f"{NIV_PL} và các {MB}", False),
                    ("nīvaraṇā ca sampayuttakā khandhā ca kabaḷīkāro āhāro ca",
                     f"{NIV_PL}, {SAMP_PL} và thức ăn trong vai trò dưỡng chất", False),
                    ("nīvaraṇā ca sampayuttakā khandhā ca rūpajīvitindriyañca",
                     f"{NIV_PL}, {SAMP_PL} và năng lực sống thuộc vật chất", False),
                    ("nonīvaraṇo eko khandho ca nīvaraṇā ca", f"một {K} {MEM['nonīvaraṇa']} và {NIV_PL}", False),
                    ("nonīvaraṇo eko khandho ca kāmacchandanīvaraṇañca",
                     f"một {K} {MEM['nonīvaraṇa']} và {NIV_VI['kāmacchanda']}", False),
                    ("kāmacchandanīvaraṇañca sampayuttakā ca khandhā", f"{NIV_VI['kāmacchanda']} và {SAMP_SG}", False),
                    ("kāmacchandanīvaraṇañca vatthu ca", f"{NIV_VI['kāmacchanda']} và {VAT}", False),
                    ("nīvaraṇā ceva nīvaraṇiyā ca hetū", f"các gốc rễ {MEM['jns']}", False),
                    ("nīvaraṇiyā ceva no ca nīvaraṇā hetū", f"các gốc rễ {MEM['jin']}", False),
                    ("nīvaraṇā ceva nīvaraṇasampayuttā ca hetū", f"các gốc rễ {MEM['jnc']}", False)):
    B.nom(_n, _v, _sg)
for _n, _v in (("nīvaraṇānaṃ", NIV_PL), ("nīvaraṇānañca", NIV_PL),
               ("pacchimānaṃ pacchimānaṃ nīvaraṇānaṃ", f"{NIV_PL} sau, sau nữa"),
               ("pacchimānaṃ pacchimānaṃ nīvaraṇānañca", f"{NIV_PL} sau, sau nữa"),
               ("sampayuttakānaṃ nīvaraṇānaṃ", f"{NIV_PL} gắn liền với {Q.PRON}"),
               ("nīvaraṇasampayuttakānaṃ khandhānaṃ", f"các {K} {MEM['nīvaraṇasampayutta']}")):
    B.dat(_n, _v)
B.ACC.update({"nīvaraṇe": NIV_PL, "nīvaraṇe ca sampayuttake ca khandhe": f"{NIV_PL} và {SAMP_PL}"})   # harmonise: after a plural «chúng» (sample)
B.NOMY.update({
    "nīvaraṇā": NIV_PL, "nīvaraṇā ca sampayuttakā ca khandhā": f"{NIV_PL} và {SAMP_PL}",
})
B.SAMANGI_C.update({"nonīvaraṇa": MEM["nonīvaraṇa"], "nīvaraṇasampayutta": MEM["nīvaraṇasampayutta"]})
Q.SAMANGI_X.update({"nonīvaraṇa": MEM["nonīvaraṇa"], "nīvaraṇasampayutta": MEM["nīvaraṇasampayutta"]})
for _t, _v in MEMBER_TPL:                                   # «cakkhuṃ…pe… vatthuṃ X khandhe» (= 3-03 / 1-05)
    B.ACC[f"vatthuṃ {form(_t, 'apl')} khandhe"] = f"{VAT}, các {K} {_v}"
for _n in ("dve", "pañca"):                                 # a count mid-chain (= 3-03, which has the others)
    B.LEX.setdefault(_n, ("PRE", C.CASES.format(n=S.NUMW[_n])))
B.LEX_KEYS[:] = sorted(B.LEX, key=len, reverse=True)

# ================================================================ notes new in this chapter
KATABBA, PARIPUNNA, NINNANA, SIMILAR = Q.KATABBA, Q.PARIPUNNA, Q.NINNANA, Q.SIMILAR
PATICCA_VARA, VARA_ALL, EVAM_G, GANANA = Q.PATICCA_VARA, Q.VARA_ALL, Q.EVAM_G, C.GANANA
CAKKA = Q.NOTE_01["cakkaṃ"]                                  # «vòng xoay» (B / 3-01)
SAMKH = low(A.SAMKHITTA[:-1])                                # «đã được tóm lược»
PANHA = Q.PANHA                                              # «câu hỏi»
VITTH = "nên được trình bày chi tiết"                        # vitthāretabbaṃ / -o / -ā (= 3-01 / 3-02)
VITTH_EVAM = C.VERB_EVAM["vitthāretabbaṃ"]                   # «nên được trình bày chi tiết như vậy»
VARA_N = {w: low(S.SECTION[w]) for w in C.VARA}
NIV_DUKA = low(S.DUKA_NAME.format(x=W))                      # «bộ đôi về chướng ngại»
LOKIYA_DUKA = R.DUKA_REF["lokiya"]                           # «bộ đôi về thế gian» (pi-2; = 3-03)
YAVA = "cho đến {x}"                                         # yāva X (= 3-02 YAVA / 5-04)
AJJHATTA_MB = f"các {MB} thuộc phần bên trong"               # ajjhattikā mahābhūtā (pi-1 ajjhattika «thuộc phần bên trong»)
OTHER = "{n} {p} kia"                                        # itare … «… kia» (= 3-02 OTHER)
MATIKA_ANU = f"ma trận của {low(C.MODE['anulomaṃ'])}"        # anulomamātikā (= 3-02 MATIKA; core mātikā «ma trận»)
GANANA_ANU = f"{GANANA} theo {low(C.MODE['anulomaṃ'])}"      # anulomagaṇanā (= B «Cách đếm theo chiều thuận»)
VIBHAJ = P.VIBHAJITABBA                                      # «nên được phân tích» (2-04 / 3-01)
ARABBHA = "theo cách lấy làm đối tượng"                      # «ārabbha» as a word (B «khi lấy X làm đối tượng»)
PARIVATT = "nên được hoán đổi"                               # parivattetabbā (new)
PACCAVEKKH = "sau khi đã quán xét"                           # paccavekkhitvā (B paccavekkhati «quán xét»)
PURIMA = "trước, trước nữa"                                  # purimā purimā (= B / 3-03 «… trước, trước nữa»)


def vara_and(names):
    """«Xvāropi Yvāropi …» -> «mục về …, mục về … và mục về …» (coordinator / 3-02: last pair with «và»)"""
    return join_and(VARA_N[n] for n in names)


def chain_cat(k):
    return low(S.CHAIN_FROM.format(c=S.CAT_NOUN.format(a=MEM[k])))      # = 3-01 / 3-03 chain_cat


NOTE_07 = {
    # Paṭicca family
    "Sahajātavāropi evaṃ vitthāretabbo": f"{S.SECTION['Sahajātavāro']} cũng {VITTH_EVAM}",
    "Sahajātavāropi evaṃ kātabbo.": f"{S.SECTION['Sahajātavāro']} cũng {KATABBA} như vậy.",   # = 3-02 VARA_EVAM
    "Evaṃ itare dve gaṇanāpi sampayuttavāropi kātabbo.":
        f"Như vậy, cả hai {GANANA} còn lại lẫn {VARA_N['Sampayuttavāro']} đều {KATABBA}.",
    "Evaṃ itare dve gaṇanāpi nissayavāropi kātabbo.":
        f"Như vậy, cả hai {GANANA} còn lại lẫn {VARA_N['Nissayavāro']} đều {KATABBA}.",
    "yāva ajjhattikā mahābhūtā": YAVA.format(x=AJJHATTA_MB),
    "cakkaṃ. Sabbaṃ nīvaraṇaṃ vitthāretabbaṃ": f"{CAKKA}. Tất cả các {W} đều {VITTH}",
    "cakkaṃ. Sabbepi nīvaraṇā kātabbā": f"{CAKKA}. Tất cả các {W} cũng {KATABBA}",
    "cakkaṃ. Saṃkhittaṃ.": f"{CAKKA}. {A.SAMKHITTA}",
    "Avasesā pañhā sabbe vitthāretabbā. Arūpaṃ paṭhamaṃ kātabbaṃ, rūpaṃ pacchā yathā labhati.":
        (f"Tất cả các {PANHA} còn lại đều {VITTH}. Phần phi vật chất {KATABBA} trước, phần vật chất sau, "
         f"tùy theo điều có được."),                                   # 3-01 «arūpameva» «chỉ có phần phi vật chất»
    "Evaṃ sabbe gaṇanā vibhajitabbā, nīvaraṇadukasadisaṃ ninnānākaraṇaṃ.":
        f"Tất cả các {GANANA} {VIBHAJ} như vậy, {SIMILAR.format(x=NIV_DUKA)}, {NINNANA}.",
    "nīvaraṇiyadukaṃ yathā lokiyadukaṃ evaṃ kātabbaṃ ninnānākaraṇaṃ":
        (f"{low(S.DUKA_NAME.format(x='những gì ' + MEM['nīvaraṇiya']))}, như {LOKIYA_DUKA}, {KATABBA} như vậy, "
         f"{NINNANA}"),
    "Nīvaraṇadukassa mātikā idha katā.": f"Ma trận của {NIV_DUKA} đã được làm ở đây.",
    ("Evaṃ sahajātavāropi paccayavāropi nissayavāropi saṃsaṭṭhavāropi sampayuttavāropi paṭiccavārasadisā "
     "ninnānākaraṇā."):
        (f"Như vậy, cả {vara_and(['Sahajātavāro', 'Paccayavāro', 'Nissayavāro', 'Saṃsaṭṭhavāro', 'Sampayuttavāro'])}"
         f" đều {SIMILAR.format(x=PATICCA_VARA)}, {NINNANA}."),
    "Yathā cūḷantaraduke lokiyadukaṃ evaṃ kātabbaṃ ninnānākaraṇaṃ.":
        R.NOTE_03["Yathā cūḷantaraduke lokiyadukaṃ evaṃ kātabbaṃ ninnānākaraṇaṃ."],      # = 3-03
    "yāva asaññasattā. Saṃkhittaṃ": f"{Q.YAVA_ASANNA}. {A.SAMKHITTA[:-1]}",
    "anulomamātikā": MATIKA_ANU,
    "anulomagaṇanā": GANANA_ANU,
    # Pañhāvāro
    "ārabbha kātabbā": f"{KATABBA} {ARABBHA}",
    "ārammaṇādhipatiyeva": f"chỉ có {B.LABELS['ārammaṇādhipati']}",
    "garukārammaṇāyeva": f"chỉ có {R.GARUKA}",
    "tīṇi upanissayā": f"ba loại {low(S.cond_name('upanissaya')).replace('điều kiện ', '')}",
    "purejātaṃ ārammaṇasadisaṃ kusalākusalassa vibhajitabbaṃ":
        (f"{S.cond_name('purejāta')} {SIMILAR.format(x=S.cond_name('ārammaṇa'))}, {VIBHAJ} cho hiện tượng thiện "
         f"và bất thiện"),
    "evaṃ avasesā cattāri pañhā kātabbā": f"bốn {PANHA} còn lại cũng {KATABBA} như vậy",
    "evaṃ nīvaraṇamūle tīṇi": f"như vậy, trong {chain_cat('nīvaraṇa')} có ba",          # = 3-01 «hetumūlake tīṇi»
    "yāva āvajjanāya": YAVA.format(x=B.AVAJJANA),
    "yāva āvajjanā tāva kātabbā": f"{KATABBA} {YAVA.format(x=B.AVAJJANA)}",
    "idha purimā purimāti natthi": f"ở đây không có: {PURIMA}",   # = 3-03 «… thành: trước, trước nữa»
    "evaṃ itarepi tīṇi kātabbā": f"{OTHER.format(n='ba', p='trường hợp')} cũng {KATABBA} như vậy",
    ("Ārammaṇasadisā adhipatipaccayā, purejātampi ārammaṇasadisaṃ. Upanissayepi lokuttaraṃ na kātabbaṃ. "
     "Saṃkhittaṃ, evaṃ vitthāretabbaṃ yathā nīvaraṇadukaṃ, evaṃ paccavekkhitvā kātabbaṃ."):
        (f"{cap(S.cond_name('adhipati'))} {SIMILAR.format(x=S.cond_name('ārammaṇa'))}, {S.cond_name('purejāta')} "
         f"cũng {SIMILAR.format(x=S.cond_name('ārammaṇa'))}. Ở {S.cond_name('upanissaya')} cũng vậy, "
         f"{R.NO_GOT.format(x=R.LOKUTTARA)}. {A.SAMKHITTA[:-1]}, {VITTH} như {NIV_DUKA}, {KATABBA} như vậy "
         f"{PACCAVEKKH}."),
    "āvajjanāpi vuṭṭhānampi natthi, sabbattha purimā purimā kātabbā":
        f"{R.NOTE_03['āvajjanāpi vuṭṭhānampi natthi']}, ở mọi chỗ đều {KATABBA} thành: {PURIMA}",
    "ārammaṇasadisaṃ, vipāko natthi": f"{SIMILAR.format(x=S.cond_name('ārammaṇa'))}, không có quả của nghiệp",
    "evaṃ navapi tīsu padesu parivattetabbā": f"như vậy, cả chín {PARIVATT} trong ba {C.PADA}",
}
Q.NOTE_01.update(NOTE_07)
_note_inner_prev = A.note_inner


def note_inner(t):
    t2 = t.strip()
    return NOTE_07[t2] if t2 in NOTE_07 else _note_inner_prev(t)


A.note_inner = note_inner
_note_b_prev = B.note_b


def note_b(t):
    t2 = t.strip()[1:-1].strip()
    return "(" + NOTE_07[t2] + ")" if t2 in NOTE_07 else _note_b_prev(t)


B.note_b = note_b

# ----- cut-short words of the object / strong-support lines (= 3-03 WORD_ONLY / 3-02 B.CLAUSE)
CUT_07 = {"pubbe samudāciṇṇe": "đã từng quen khởi lên trước đây",   # B «các phiền não đã từng quen khởi lên trước đây»
          "vipassanaṃ": "sự thấu suốt", "abhiññaṃ": "sự hiểu biết trực tiếp"}   # B VERBS «làm phát sinh …»
assert B.ACC["pubbe samudāciṇṇe kilese"].endswith(CUT_07["pubbe samudāciṇṇe"])
assert B.VERBS["vipassanaṃ uppādeti"].endswith(CUT_07["vipassanaṃ"])
assert B.VERBS["abhiññaṃ uppādeti"].endswith(CUT_07["abhiññaṃ"])
Q.WORD_ONLY.update(CUT_07)
for _w, _v in CUT_07.items():
    B.CLAUSE.setdefault(_w, _v)
B.CLAUSE.setdefault("doso", B.KILESA_W["dos"])                     # «rāgo… doso… moho….» (verb cut off; = B NOMY)
B.CLAUSE.setdefault("moho", B.KILESA_W["moh"])
B.CLAUSE.setdefault("sahajātā", B.LABELS["sahajātā"])               # a label list after a note («(…) sahajātā, …»)
B.CLAUSE.setdefault("nānākkhaṇikā", B.LABELS["nānākkhaṇikā"])
B.CLAUSE.setdefault("ārammaṇādhipati", B.LABELS["ārammaṇādhipati"])   # «(Mūlaṃ kātabbaṃ) ārammaṇādhipati – …»
B.CLAUSE.setdefault("vipākapaccayā", S.cond_abl("vipāka"))          # «Vipākapaccayā… ekaṃ.» (= 2-09 «… do điều kiện X…»)
B.CLAUSE["vicikicchaṃ ārabbha vicikicchā"] = (                      # «… vicikicchā…pe…» (uppajjati cut off)
    f"khi lấy {B.ACC['vicikicchaṃ']} làm đối tượng, {B.NOMY['vicikicchā']}")
B.nom("nīvaraṇasampayuttā ceva no ca nīvaraṇādhipati", f"yếu tố chủ đạo {MEM['jcn']}", True)   # = B «yếu tố chủ đạo …»
B.dat("avijjānīvaraṇassa ca", NIV_VI["avijjā"])                    # «… avijjānīvaraṇassa ca cittasamuṭṭhānānañca …»
B.LEX_KEYS[:] = sorted(B.LEX, key=len, reverse=True)
# ^7-30-1 spelling variant of thinamiddha (Syā.)
S.VARIANT_KIND["thīnamiddhanīvaraṇaṃ"] = S.SPELL
A.Y_NP["thinamiddhanīvaraṇaṃ {thīnamiddhanīvaraṇaṃ (syā.)}"] = (
    f"{NIV_VI['thinamiddha']} {S.variant('{thīnamiddhanīvaraṇaṃ (syā.)}')}")
# ^7-30-55 «ahetukaṃ nīvaraṇavippayuttaṃ…pe…» (noun cut off): the head noun «một khối» of the same frame supplied
P.X_FULL["ahetukaṃ nīvaraṇavippayuttaṃ"] = f"một {K} {P.AHETUKA}, {MEM['nīvaraṇavippayutta']}"
_dist_sub_R = A.dist_sub


def dist_sub(item):
    """+ a bare «dve» cut by «…pe…» (^7-30-5: «…pe… dve…pe…» = «tùy thuộc vào hai…», not a count)"""
    if item.strip() == "dve":
        return _dist_sub_R("dve khandhe")[:-len(" " + K)]
    return _dist_sub_R(item)


A.dist_sub = dist_sub
_prose_R = B.prose
OBJ_RUN = re.compile(r"(?P<a>\S+…pe… \S+), (?P<b>\S+ \S+…pe… \S+) upanissāya (?P<v>.+)")


def prose(text):
    """+ ^7-30-74 «sīlaṃ…pe… paññaṃ, kāyikaṃ sukhaṃ…pe… senāsanaṃ upanissāya pāṇaṃ hanati…»: one object list
    before «upanissāya» (B «nương tựa vào {x}, {v}»; the comma of the list stays)"""
    if "; " in text:
        parts = text.split("; ")
        if any(OBJ_RUN.fullmatch(p) for p in parts):
            out = []
            for p in parts:
                m = OBJ_RUN.fullmatch(p)
                out.append(f"nương tựa vào {B.acc(m['a'])}, {B.acc(m['b'])}, {B.clause(m['v'])}" if m
                           else _prose_R(p))
            return "; ".join(out)
    return _prose_R(text)


B.prose = prose

# ----- Pañhāvāra chains «Xpaccayena paccayo (…)… Ypaccayena paccayo… N…» (= 3-04 chain_line, copied)
CHAIN_HINT = re.compile(r"paccayena paccayo…(?:pe…)? ?(?:ekaṃ|dve|tīṇi|cattāri|pañca|cha|satta|nava)\b")


def chain_piece(p):
    p = p.strip()
    m = re.fullmatch(r"(?P<b>.*?)\s*(?P<n>\((?:[^()]|\([^()]*\))*\))", p)
    if m:
        return (chain_piece(m["b"]) + " " if m["b"] else "") + A.note(m["n"])
    if p in S.NUMW:
        return C.CASES.format(n=S.NUMW[p])
    m = re.fullmatch(rf"(?P<k>{S.STEMS_RE})paccayena paccayo", low(p))
    if m:
        return B.VERB_GIVES.format(x=S.COND[m["k"]])
    return cap(B.gives(low(p)))


def chain_line(t):
    t = B.norm(t).strip()
    dot = t.endswith(".")
    body = t[:-1] if dot else t
    out = [chain_piece(p) if p.strip() else "" for p in re.split(r"…(?:pe…)?", body)]
    s = "… ".join(x for x in out[:-1]) + ("…" if out[-1] == "" else "… " + out[-1]) + ("." if dot else "")
    return cap(s)


ADHIP_NODASH = re.compile(r"(?P<l>[Ss]ahajātādhipati|[Āā]rammaṇādhipati) (?P<r>(?!–).+)")


def vib_07(t):
    """Q.vib_any, sentence by sentence where needed: ^7-30-102 «Ārammaṇādhipati nīvaraṇasampayutte …» has no dash
    after the label (none added: a comma, = 3-01 ^7-24-22); a chain without a subject (= 3-04)"""
    try:
        return Q.vib_any(t)
    except (ValueError, KeyError, IndexError, TypeError, AttributeError) as e:
        err = e
    if CHAIN_HINT.search(t) and " – " not in t:
        return chain_line(t)
    sents = B.split_sents(B.norm(t).strip())
    out = []
    for s in sents:
        m = ADHIP_NODASH.fullmatch(s)
        if m and " – " not in s:
            r, end = (m["r"][:-1], ".") if m["r"].endswith(".") else (m["r"], "")
            out.append(cap(B.LABELS[low(m["l"])]) + ", " + B.clause(r) + end)
        else:
            out.append(Q.vib_any(s))
    if len(sents) < 2 and not out:
        raise err
    return " ".join(out)


# ----- the verse of ^7-30-51 (how often a hindrance arises together with hindrances)
PATIGHA = "ác cảm"                                            # paṭigha (pi-1 ^1-1118 «xiềng xích ác cảm»)
VERSE = {
    "Dvikkhattuṃ kāmacchandena, catukkhattuṃ paṭighena ca;":
        f"Hai lần với {NIV['kāmacchanda']}, bốn lần với {PATIGHA};",
    "Uddhaccaṃ vicikicchā ca, ubhopete sakiṃ sakiṃ;":
        f"{cap(NIV['uddhacca'])} và {NIV['vicikicchā']}, cả hai thứ này mỗi thứ một lần;",
    "Nīvaraṇānaṃ nīvaraṇehi, aṭṭhavidhaṃ payojanaṃ.":
        f"Sự phối hợp của {NIV_PL} với {NIV_PL}, gồm tám cách.",
}

# ================================================================ headings
DUKA_X = {   # pair headings (coordinator rule; = 4-17 / 5-04): «là N» member -> bare noun, else «những gì …»
    "Nīvaraṇa": W, "Nīvaraṇiya": "những gì " + MEM["nīvaraṇiya"],
    "Nīvaraṇasampayutta": "những gì " + MEM["nīvaraṇasampayutta"],
    "Nīvaraṇanīvaraṇiya": "những gì " + MEM["jns"], "Nīvaraṇanīvaraṇasampayutta": "những gì " + MEM["jnc"],
    "Nīvaraṇavippayuttanīvaraṇiya": "những gì " + MEM["jvs"],
}
HEAD_07 = {}
TRAIL_NOTE = re.compile(r"(?P<f>.+?[.)]) (?P<n>\([A-ZĀĪŪ][^()]*\))")   # «… rūpaṃ. (Avasesā …)» a closing note line


def heading(t, pan):
    if t == "*Pacchājātāsevanapaccayā*":                     # ^7-3-1-7-62-8-0 (no hyphen) = ^7-3-1-7-28-8-0
        return heading("*Pacchājāta-āsevanapaccayā*", pan)
    if t in HEAD_07:
        return HEAD_07[t]
    m = re.fullmatch(r"(?P<x>\S+)dukaṃ", t)
    if m and m["x"] in DUKA_X:
        return S.DUKA_NAME.format(x=DUKA_X[m["x"]])
    return Q.heading(t, pan)


CLOSE = Q.CLOSE                                  # «{x} đã hoàn tất.» (= 3-06 / 3-01)
EXACT_07 = {}
for _x in DUKA_X:
    EXACT_07[f"{_x}dukaṃ niṭṭhitaṃ."] = CLOSE.format(x=S.DUKA_NAME.format(x=DUKA_X[_x]))
EXACT_07["Nīvaraṇagocchakaṃ niṭṭhitaṃ."] = CLOSE.format(x=S.translate_heading_text("Nīvaraṇagocchakaṃ"))

# ================================================================ slips (rendered as meant; listed in the notes)
SLIPS = [
    ("tīṇi )", "tīṇi)"),                                   # ^7-30-41 spacing
    ("(Mūlaṃ pucchitabbaṃ )", "(Mūlaṃ pucchitabbaṃ)"),     # ^7-30-31 spacing
]


def normalize(t, pan):
    for a, b in SLIPS:
        t = t.replace(a, b)
    t = re.sub(r"(?<=\S) +(…)", r"\1", t)          # no space before «…» (= A / B / 3-01 / 3-03)
    t = P.normalize(t)
    return t if pan else tokenize(t)


EXACT_LINE = {}


# ================================================================ line driver (= 3-01's / 3-03's)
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
                if t in EXACT_07:
                    vi = EXACT_07[t]
                elif nt in EXACT_LINE:
                    vi = EXACT_LINE[nt]
                elif t in VERSE:
                    vi = VERSE[t]
                elif not pan and TRAIL_NOTE.fullmatch(nt) and " – " in nt:
                    m2 = TRAIL_NOTE.fullmatch(nt)
                    vi = Q.vara_any(m2["f"], name).replace(",…", "…") + " " + A.note(m2["n"])
                elif not pan:
                    vi = Q.vara_any(nt, name).replace(",…", "…")
                elif mode == "vib":
                    vi = vib_07(nt)
                else:
                    vi = Q.count_any(nt)
            out.append(h + P.close_open_ca(R.open_paccaya(vi)) + sid)
        except (ValueError, KeyError, IndexError, TypeError, AttributeError) as e:
            if not debug:
                raise
            errs.append((i, f"{type(e).__name__}: {str(e)[:300]}"))
            out.append("ERR")
    return out, errs


# ================================================================ checks
CROSS_BOOK = [(x, 1) for x in PI1_STRINGS] + [(PI1_NIV, 1), ("Nhóm về chướng ngại", 1),
                                              ("chướng ngại xao động", 1), ("chướng ngại hối tiếc", 1)]


def check_cross_book():
    texts = {b: "\n".join(p.read_text(encoding="utf-8") for p in sorted(S.RAILS_DIR[b].glob("*.md")))
             for b in {b for _, b in CROSS_BOOK}}
    missing = [(s, b) for s, b in CROSS_BOOK if s not in texts[b]]
    for s, b in missing:
        print(f"CROSS-BOOK MISSING in pi-{b}: {s}")
    assert not missing
    print(f"3-07 cross-book asserts: {len(CROSS_BOOK)} strings found")


MODELS = Q.MODELS + ("3-01-hetugocchaka.md",)


def check_model(pali, out_lines):
    """identical Pāli lines (IDs aside) in finished chapters must have identical Vietnamese (= 3-01 / 3-03 check)"""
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
        print(f"MODEL DIFF line {i} ({n}):\n  model: {a}\n  3-07:  {b}")
    print(f"lines identical in Pāli with finished chapters: {same}; Vietnamese differs: {len(diff)}")
    return diff


def main():
    debug = "--debug" in sys.argv
    pali = unicodedata.normalize("NFC", PALI.read_text(encoding="utf-8")).split("\n")
    out_lines, errs = build(pali, debug)
    if debug:
        for i, e in errs:
            print(i, e)
        print(len(errs), "errors")
        if "--show" in sys.argv:
            for i, (p, v) in enumerate(zip(pali, out_lines), 1):
                if p.strip():
                    print(f"{i}: {v}")
        return
    S.check_cross_book()
    A.check_cross_book()
    C.check_cross_book()
    B.check_cross_book_b()
    T3.check_cross_book()
    E.check_cross_book()
    P.check_cross_book()
    Q.check_cross_book()
    check_cross_book()
    out_lines = [unicodedata.normalize("NFC", x) for x in out_lines]
    text = "\n".join(out_lines)
    assert len(out_lines) == len(pali)
    assert all(bool(a.strip()) == bool(b.strip()) for a, b in zip(pali, out_lines))
    diff = check_model(pali, out_lines)
    probs = S.check_lines(pali, text, NAME)
    for p, v in zip([x for x in pali if x.strip()], [x for x in out_lines if x.strip()]):
        if (" là là " in v or "sinh khởi sinh khởi" in v or "sinh sinh" in v or P.OPEN_CA in v or Q.PRON in v
                or re.search(r"\bj(?:ns|in|nc|cn|vs|va)", v)):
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
