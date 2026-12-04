# -*- coding: utf-8 -*-
"""pi-7 (Paṭṭhāna) Vietnamese zero-shot: chapter 3-10-upadanagocchaka (Upādānagocchakaṃ, the six pairs of the
clinging cluster: Upādāna-, Upādāniya-, Upādānasampayutta-, Upādānaupādāniya-, Upādānaupādānasampayutta-,
Upādānavippayuttaupādāniyadukaṃ).

Every repeated frame comes from the frame setters and the finished group chapters (imported, extended in memory
only; no other file is edited):
    family A / B / C, 1-03, 1-05, 2-04   (through build_3-01_vi)
    3-01      build_3-01_vi    the group-chapter layer: line helpers, notes, prose clauses, pronoun «nó / chúng»
    3-03      build_3-03_vi    member templates, notes between distribution items, open «ca» in the Paccayavāra
    3-04      build_3-04_vi    the chain handler «S O Xpaccayena paccayo… N… Ypaccayena paccayo…», vāra notes
What is new here: the members of the six upādāna pairs (pi-1 matrix ^1-M2-69 … ^1-M2-73, ^1-1233 / ^1-1234; = 4-11),
the four kinds of clinging (pi-1 ^1-1219), the lobha phrases of the upādānasampayutta pair (pi-1 ^1-402; = 3-05),
the pair headings (coordinator rule; = 4-11 DUKA_X) and the notes of this chapter (all in notes-3-10.md).

    python -I -X utf8 -B build_3-10_vi.py           writes AI_translation/vietnamese/…zeroshot…/3-10-upadanagocchaka.md
    python -I -X utf8 -B build_3-10_vi.py --debug   prints the lines no rule covers (writes nothing)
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
R = importlib.import_module("build_3-03_vi")      # 3-03 (imports and extends 3-01)
H4 = importlib.import_module("build_3-04_vi")     # 3-04 (chain handler, vāra notes; extends 3-01 too)
Q = R.Q                                           # 3-01
P = Q.P
T3, E, C, A, S, B = P.T3, P.E, P.C, P.A, P.S, P.B
cap, low, join_and = S.cap, S.low, S.join_and

NAME = "3-10-upadanagocchaka.md"
PALI = S.PALI_DIR / NAME
OUT = S.OUT_DIR / NAME
K, MB, VAT = S.KHANDHA, S.MAHABHUTA, S.VATTHU
MOHA, MOHA_Q, VU = P.MOHA, P.MOHA_Q, P.VU

# ================================================================ the six pairs (pi-1; = 4-11 PAIR)
W = "sự bám víu"                                            # upādāna (pi-1 core term)
MEM = {   # key -> pi-1 wording after «Các hiện tượng » (internal tokens yu… for the multi-word members)
    "upādāna": f"là {W}", "noupādāna": f"không phải là {W}",                                 # ^1-M2-69
    "upādāniya": f"là đối tượng của {W}", "anupādāniya": f"không phải là đối tượng của {W}",  # ^1-M2-70
    "upādānasampayutta": f"gắn liền với {W}", "upādānavippayutta": f"không gắn liền với {W}",  # ^1-M2-71
    "yuu": f"vừa là {W} vừa là đối tượng của {W}",                                          # ^1-M2-72 (a)
    "yun": f"là đối tượng của {W} nhưng không phải là {W}",                                 # ^1-M2-72 (b)
    "yus": f"vừa là {W} vừa gắn liền với {W}",                                              # ^1-M2-73 (a)
    "yup": f"gắn liền với {W} nhưng không phải là {W}",                                     # ^1-M2-73 (b)
    "yuv": f"không gắn liền với {W} nhưng là đối tượng của {W}",                            # pi-1 ^1-1233
    "yuw": f"không gắn liền với {W} và không phải là đối tượng của {W}",                    # pi-1 ^1-1234
}
PI1_STRINGS = [f"Các hiện tượng {MEM[k]}." for k in ("upādāna", "noupādāna", "upādāniya", "anupādāniya",
                                                      "upādānasampayutta", "upādānavippayutta", "yuu", "yun",
                                                      "yus", "yup")] + [
    f"những hiện tượng này {MEM['yuv']}", f"những hiện tượng này {MEM['yuw']}"]
# the four kinds of clinging (pi-1 ^1-1219)
UP4 = {"kām": f"{W} vào dục lạc", "diṭṭh": f"{W} vào quan điểm", "sīlabbat": f"{W} vào giới hạnh và nghi thức",
       "attavād": f"{W} vào học thuyết về tự ngã"}
PI1_UP4 = "Bốn sự bám víu – " + ", ".join(UP4.values())
UP_PL = "các " + W                                          # upādānā / upādāne / upādānānaṃ «các sự bám víu»
# the upādānasampayutta pair (pi-1 ^1-402 / ^1-1493; = 3-05)
LOBHA = Q.ROOTS["lobh"]                                     # lobha «tham lam» (= 3-01 / 3-05)
DGV = "không gắn liền với sự mắc kẹt trong các quan điểm"   # diṭṭhigatavippayutta (pi-1 ^1-402; = 3-05)
DGVL = f"có sự tham lam đi kèm, {DGV}"                      # diṭṭhigatavippayuttalobhasahagata (= 3-05)
LOBHA_D = f"{LOBHA} {DGV}"                                  # diṭṭhigatavippayutto lobho (= 3-05)
KL = f"các {K} {DGVL} và {LOBHA}"                           # …lobhasahagatā khandhā ca lobho ca (= 3-05)
RAGA = B.KILESA_W["rāg"]                                    # rāga (B «sự tham đắm»)

ACC_F = {"upādāna": ("upādānaṃ", "upādānañca"), "noupādāna": ("noupādānaṃ", "noupādānañca"),
         "upādāniya": ("upādāniyaṃ", "upādāniyañca"), "anupādāniya": ("anupādāniyaṃ", "anupādāniyañca"),
         "upādānasampayutta": ("upādānasampayuttaṃ", "upādānasampayuttañca"),
         "upādānavippayutta": ("upādānavippayuttaṃ", "upādānavippayuttañca"),
         "yuu": ("yuuaṃ",), "yun": ("yunaṃ",), "yus": ("yusaṃ",), "yup": ("yupaṃ",), "yuv": ("yuvaṃ",),
         "yuw": ("yuwaṃ",)}
NOM_F = {"upādāna": "upādāno", "noupādāna": "noupādāno", "upādāniya": "upādāniyo", "anupādāniya": "anupādāniyo",
         "upādānasampayutta": "upādānasampayutto", "upādānavippayutta": "upādānavippayutto", "yuu": "yuuo",
         "yun": "yuno", "yus": "yuso", "yup": "yupo", "yuv": "yuvo", "yuw": "yuwo"}
TOKENS = [   # Paṭicca-family lines only (longest first)
    (r"upādāniyañceva no ca upādānañca", "yunaṃ ca"), (r"upādāniyañceva no ca upādānaṃ", "yunaṃ"),
    (r"upādānasampayuttañceva no ca upādānañca", "yupaṃ ca"), (r"upādānasampayuttañceva no ca upādānaṃ", "yupaṃ"),
    (r"upādānañceva upādāniyañca", "yuuaṃ"), (r"upādānañceva upādānasampayuttañca", "yusaṃ"),
    (r"upādāniye ceva no ca upādāne", "yune"), (r"upādānasampayutte ceva no ca upādāne", "yupe"),
    (r"upādāno ceva upādāniyo ca", "yuuo"), (r"upādāniyo ceva no ca upādāno", "yuno"),
    (r"upādāno ceva upādānasampayutto ca", "yuso"), (r"upādānasampayutto ceva no ca upādāno", "yupo"),
    (r"upādānavippayuttaṃ upādāniyañca", "yuvaṃ ca"), (r"upādānavippayuttaṃ anupādāniyañca", "yuwaṃ ca"),
    (r"upādānavippayuttaṃ upādāniyaṃ", "yuvaṃ"), (r"upādānavippayuttaṃ anupādāniyaṃ", "yuwaṃ"),
    (r"upādānavippayutte anupādāniye", "yuwe"),
    (r"upādānavippayutto upādāniyo", "yuvo"), (r"upādānavippayutto anupādāniyo", "yuwo"),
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
SAMP_SG = Q.SAMP_SG                                          # «các khối gắn liền với nó»
SAMP_W = f"các {K} {MEM['upādānasampayutta']}"               # upādānasampayuttakā khandhā

# ================================================================ Paṭicca-family tables (family A, in memory)
_q = A.X_ADJ
for _k in ("noupādāna", "upādāniya", "anupādāniya", "upādānasampayutta", "upādānavippayutta"):
    _q[_k[:-1] + "aṃ"] = MEM[_k]
    _q[_k[:-1] + "e"] = MEM[_k]
    _q[f"ahetukaṃ {_k[:-1]}aṃ"] = f"{P.AHETUKA}, {MEM[_k]}"   # two qualifiers: comma (= 1-04 / 2-04 / 3-01 / 3-03)
for _k in ("yun", "yup", "yuv", "yuw"):
    _q[_k + "aṃ"] = MEM[_k]
    _q[_k + "e"] = MEM[_k]
_q.update({"diṭṭhigatavippayuttalobhasahagataṃ": DGVL, "diṭṭhigatavippayuttalobhasahagate": DGVL})   # = 3-05
P.X_FULL.update({f"{r}upādānaṃ": v for r, v in UP4.items()})
P.X_FULL.update({
    "upādānaṃ": W, "upādāne": UP_PL,
    "arūpe attavādupādānaṃ": f"{UP4['attavād']} {A.ARUPE}",
    "diṭṭhigatavippayuttaṃ lobhaṃ": LOBHA_D, "lobhaṃ": LOBHA,                          # = 3-05
    "arūpe diṭṭhigatavippayuttaṃ lobhaṃ": f"{LOBHA_D} {A.ARUPE}",
})
_Y = {f"{r}upādānaṃ": v for r, v in UP4.items()}
_Y.update({f"{r}upādānañca": v for r, v in UP4.items()})
_Y.update({
    "upādānā": UP_PL, "upādānā ca": UP_PL,
    "upādānasampayuttakā khandhā": SAMP_W, "upādānasampayuttā khandhā": SAMP_W,
    "noupādānā khandhā": f"các {K} {MEM['noupādāna']}",
    "ahetukā noupādānā khandhā": f"các {K} {P.AHETUKA}, {MEM['noupādāna']}",
    "upādānavippayuttā khandhā": f"các {K} {MEM['upādānavippayutta']}",
    "ahetukā upādānavippayuttā khandhā": f"các {K} {P.AHETUKA}, {MEM['upādānavippayutta']}",
    "lobho": LOBHA, "lobho ca": LOBHA,                                                  # = 3-05
    "diṭṭhigatavippayutto lobho": LOBHA_D,
    "diṭṭhigatavippayuttalobhasahagatā khandhā ca lobho ca": KL,                        # = 3-05
})
A.Y_NP.update(_Y)

# ================================================================ Pañhāvāra tables (family B, in memory)
CATF = {   # key: (nominative, dative) Pāli of the category noun
    "upādāna": ("upādāno dhammo", "upādānassa dhammassa"),
    "noupādāna": ("noupādāno dhammo", "noupādānassa dhammassa"),
    "upādānasampayutta": ("upādānasampayutto dhammo", "upādānasampayuttassa dhammassa"),
    "upādānavippayutta": ("upādānavippayutto dhammo", "upādānavippayuttassa dhammassa"),
    "yuu": ("upādāno ceva upādāniyo ca dhammo", "upādānassa ceva upādāniyassa ca dhammassa"),
    "yun": ("upādāniyo ceva no ca upādāno dhammo", "upādāniyassa ceva no ca upādānassa dhammassa"),
    "yus": ("upādāno ceva upādānasampayutto ca dhammo", "upādānassa ceva upādānasampayuttassa ca dhammassa"),
    "yup": ("upādānasampayutto ceva no ca upādāno dhammo",
            "upādānasampayuttassa ceva no ca upādānassa dhammassa"),
}
for _k, (_n, _d) in CATF.items():
    B.nom(_n, S.CAT_NOUN.format(a=MEM[_k]), True)
    B.dat(_d, S.CAT_NOUN.format(a=MEM[_k]))
B.dat("upādāniyassa ceva no ca upādānassa ca dhammassa", S.CAT_NOUN.format(a=MEM["yun"]))   # ^7-33-100 stray «ca»
for _n, _d, _ks in (("upādāno ca noupādāno ca dhammā", "upādānassa ca noupādānassa ca dhammassa",
                     ("upādāna", "noupādāna")),
                    ("upādānasampayutto ca upādānavippayutto ca dhammā",
                     "upādānasampayuttassa ca upādānavippayuttassa ca dhammassa",
                     ("upādānasampayutta", "upādānavippayutta")),
                    ("upādāno ceva upādāniyo ca upādāniyo ceva no ca upādāno ca dhammā",
                     "upādānassa ceva upādāniyassa ca upādāniyassa ceva no ca upādānassa ca dhammassa", ("yuu", "yun")),
                    ("upādāno ceva upādānasampayutto ca upādānasampayutto ceva no ca upādāno ca dhammā",
                     "upādānassa ceva upādānasampayuttassa ca upādānasampayuttassa ceva no ca upādānassa ca dhammassa",
                     ("yus", "yup"))):
    B.nom(_n, S.cats_vi(list(_ks)))
    B.dat(_d, S.cats_vi(list(_ks)))

END = {"npl": "ā", "nsg": "o", "dpl": "ānaṃ", "dsg": "assa", "apl": "e"}


def form(tpl, case):
    s = tpl.replace("{E}", END[case])
    return s.replace("ānaṃ ceva", "ānañceva")                # = 3-03 form()


MEMBER_TPL = [   # (template, Vietnamese member) (= 3-03 / 3-05 MEMBER_TPL)
    ("noupādān{E}", MEM["noupādāna"]),
    ("upādānasampayutt{E}", MEM["upādānasampayutta"]), ("upādānasampayuttak{E}", MEM["upādānasampayutta"]),
    ("upādānavippayutt{E}", MEM["upādānavippayutta"]), ("upādānavippayuttak{E}", MEM["upādānavippayutta"]),
    ("upādāniy{E} ceva no ca upādān{E}", MEM["yun"]), ("upādānasampayutt{E} ceva no ca upādān{E}", MEM["yup"]),
    ("diṭṭhigatavippayuttalobhasahagat{E}", DGVL),
]
for _t, _v in MEMBER_TPL:
    npl, nsg, dpl, dsg, apl = (form(_t, c) for c in ("npl", "nsg", "dpl", "dsg", "apl"))
    for _n, _vi, _sg in ((f"{npl} khandhā", f"các {K} {_v}", False), (f"{npl} hetū", f"các gốc rễ {_v}", False),
                         (f"{npl} cetanā", A.CETANA.format(a=_v), True),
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
        B.nom(_t.replace("{E}", "ādhipati"), f"yếu tố chủ đạo {_v}", True)   # = 3-03 / B kusalādhipati
    B.dat(f"{dpl} khandhānaṃ", f"các {K} {_v}")
    B.dat(f"pacchimānaṃ pacchimānaṃ {dpl} khandhānaṃ", f"các {K} {_v} sau, sau nữa")
    B.ACC[f"{apl} khandhe"] = f"các {K} {_v}"
    B.ACC[f"{apl} pahīne kilese"] = f"các phiền não {_v} đã được dứt bỏ"      # = 2-04 / 3-03
    B.ACC[f"vatthuṃ {apl} khandhe"] = f"{VAT}, các {K} {_v}"                 # = 3-03
    B.NOMY[f"{npl} khandhā"] = f"các {K} {_v}"
    B.NOMY[f"{nsg} rāgo"] = f"{RAGA} {_v}"                                    # = 2-04 / 3-05
    B.SAMANGI_C[_t.replace("{E}", "a")] = _v
    Q.SAMANGI_X[_t.replace("{E}", "a")] = _v
# clinging itself («các sự bám víu»; = 3-03's «các ô nhiễm», 3-04's «các xiềng xích»)
for _n, _v, _sg in (("upādānā", UP_PL, False), ("upādānaṃ", W, True),
                    ("purimā purimā upādānā", f"{UP_PL} trước, trước nữa", False),
                    ("pacchājātā upādānā", f"{UP_PL} sinh ra sau", False),
                    ("upādānā hetū", f"các gốc rễ {MEM['upādāna']}", False),
                    ("noupādānā hetū", f"các gốc rễ {MEM['noupādāna']}", False),
                    ("upādānā ca noupādānā ca hetū", f"các gốc rễ {MEM['upādāna']} và {MEM['noupādāna']}", False),
                    ("upādānā ceva upādāniyā ca hetū", f"các gốc rễ {MEM['yuu']}", False),
                    ("upādānā ceva upādānasampayuttā ca hetū", f"các gốc rễ {MEM['yus']}", False),
                    ("upādānā ceva upādānasampayuttā ca upādānasampayuttā ceva no ca upādānā ca hetū",
                     f"các gốc rễ {MEM['yus']} và {MEM['yup']}", False),
                    ("upādānā ca sampayuttakā ca khandhā", f"{UP_PL} và {SAMP_PL}", False),
                    ("purimā purimā upādānā ca sampayuttakā ca khandhā", f"{UP_PL} trước, trước nữa và {SAMP_PL}",
                     False),
                    ("upādānā ca vatthu ca", f"{UP_PL} và {VAT}", False),
                    ("upādānā ca mahābhūtā ca", f"{UP_PL} và các {MB}", False),
                    ("upādānā ca sampayuttakā ca khandhā kabaḷīkāro āhāro ca",
                     f"{UP_PL}, {SAMP_PL} và thức ăn trong vai trò dưỡng chất", False),
                    ("upādānā ca sampayuttakā ca khandhā rūpajīvitindriyañca",
                     f"{UP_PL}, {SAMP_PL} và năng lực sống thuộc vật chất", False),
                    ("noupādāno eko khandho ca upādānā ca", f"một {K} {MEM['noupādāna']} và {UP_PL}", False),
                    ("noupādāno eko khandho ca diṭṭhupādānañca", f"một {K} {MEM['noupādāna']} và {UP4['diṭṭh']}",
                     False),
                    ("diṭṭhupādānaṃ", UP4["diṭṭh"], True),
                    ("diṭṭhupādānañca sampayuttakā ca khandhā", f"{UP4['diṭṭh']} và {SAMP_SG}", False),
                    ("diṭṭhupādānañca vatthu ca", f"{UP4['diṭṭh']} và {VAT}", False),
                    ("upādānā ceva upādānasampayuttā ca khandhā", f"các {K} {MEM['yus']}", False),
                    ("purimā purimā upādānā ceva upādānasampayuttā ca khandhā",
                     f"các {K} {MEM['yus']} trước, trước nữa", False),
                    ("upādānasampayutto eko khandho ca vatthu ca", f"một {K} {MEM['upādānasampayutta']} và {VAT}",
                     False),
                    # the upādānasampayutta pair (= 3-05)
                    ("lobho", LOBHA, True),
                    ("diṭṭhigatavippayutto lobho", LOBHA_D, True),
                    ("purimo purimo diṭṭhigatavippayutto lobho", f"{LOBHA_D} trước, trước nữa", True),
                    ("diṭṭhigatavippayuttalobhasahagato moho ca lobho ca", f"{MOHA_Q} {DGVL} và {LOBHA}", False),
                    ("diṭṭhigatavippayuttalobhasahagatā khandhā ca lobho ca", KL, False),
                    ("purimā purimā diṭṭhigatavippayuttalobhasahagatā khandhā ca lobho ca", f"{KL} trước, trước nữa",
                     False),
                    ("pacchājātā diṭṭhigatavippayuttalobhasahagatā khandhā ca lobho ca", f"{KL} sinh ra sau", False),
                    ("diṭṭhigatavippayuttalobhasahagatā khandhā ca lobho ca kabaḷīkāro āhāro ca",
                     f"các {K} {DGVL}, {LOBHA} và thức ăn trong vai trò dưỡng chất", False),
                    ("diṭṭhigatavippayuttalobhasahagatā khandhā ca lobho ca rūpajīvitindriyañca",
                     f"các {K} {DGVL}, {LOBHA} và năng lực sống thuộc vật chất", False),
                    ("diṭṭhigatavippayuttalobhasahagato eko khandho ca lobho ca", f"một {K} {DGVL} và {LOBHA}",
                     False),
                    ("diṭṭhigatavippayuttalobhasahagato eko khandho ca vatthu ca", f"một {K} {DGVL} và {VAT}", False),
                    ("diṭṭhigatavippayutto rāgo", f"{RAGA} {DGV}", True)):
    B.nom(_n, _v, _sg)
for _n, _v in (("upādānānaṃ", UP_PL), ("upādānānañca", UP_PL),
               ("pacchimānaṃ pacchimānaṃ upādānānaṃ", f"{UP_PL} sau, sau nữa"),
               ("sampayuttakānaṃ upādānānaṃ", f"{UP_PL} gắn liền với {Q.PRON}"),
               ("upādānānaṃ sampayuttakānañca khandhānaṃ", f"{UP_PL} và cho {SAMP_PL}"),   # = 3-04
               ("pacchimānaṃ pacchimānaṃ upādānānaṃ sampayuttakānañca khandhānaṃ",
                f"{UP_PL} sau, sau nữa và cho {SAMP_PL}"),
               ("pacchimānaṃ pacchimānaṃ upādānānaṃ khandhānaṃ", f"các {K} {MEM['upādāna']} sau, sau nữa"),  # as written
               ("kāmupādānassa", UP4["kām"]), ("kāmupādānassa ca", UP4["kām"]),
               ("lobhassa", LOBHA), ("lobhassa ca", LOBHA),                                      # = 3-05
               ("diṭṭhigatavippayuttassa lobhassa", LOBHA_D), ("diṭṭhigatavippayuttalobhassa", LOBHA_D),
               ("pacchimassa pacchimassa diṭṭhigatavippayuttassa lobhassa", f"{LOBHA_D} sau, sau nữa"),
               ("upādānasampayuttakānañceva no ca upādānānaṃ khandhānaṃ", f"các {K} {MEM['yup']}"),
               ("upādānavippayuttassa rāgassa", f"{RAGA} {MEM['upādānavippayutta']}"),
               ("upādānasampayuttassa rāgassa", f"{RAGA} {MEM['upādānasampayutta']}")):
    B.dat(_n, _v)
B.ACC.update({
    "upādāne": UP_PL, "upādānaṃ": W,
    "upādānavippayutte khandhe ca lobhañca": f"các {K} {MEM['upādānavippayutta']} và {LOBHA}",
    "vatthuṃ upādānavippayutte khandhe ca lobhañca": f"{VAT}, các {K} {MEM['upādānavippayutta']} và {LOBHA}",
    "diṭṭhigatavippayuttalobhasahagate khandhe ca lobhañca": KL,
    "upādānavippayuttaṃ rāgaṃ": f"{RAGA} {MEM['upādānavippayutta']}",
})
B.NOMY.update({
    "upādānā": UP_PL, "upādānā ca sampayuttakā ca khandhā": f"{UP_PL} và {SAMP_PL}",
    "upādānasampayuttā khandhā": SAMP_W,
    "upādāniyā ceva no ca upādānā khandhā": f"các {K} {MEM['yun']}",
    "upādānasampayuttā ceva no ca upādānā khandhā": f"các {K} {MEM['yup']}",
    "upādānā ca sampayuttakā ca khandhā": f"{UP_PL} và {SAMP_PL}",
    "diṭṭhigatavippayutto lobho": LOBHA_D,
    "diṭṭhigatavippayuttalobhasahagatā khandhā ca lobho ca": KL,
    "upādānavippayuttā khandhā ca lobho ca": f"các {K} {MEM['upādānavippayutta']} và {LOBHA}",
})
B.nom("upādānāni maggaṅgāni", f"các chi phần của con đường {MEM['upādāna']}")      # = B «… maggaṅgāni»
B.nom("upādāniyā ceva no ca upādānādhipati", f"yếu tố chủ đạo {MEM['yun']}", True)
VIPAKA_AND = Q.VIPAKA_AND                                    # «là quả của nghiệp và {c}» (= 1-02 / 3-01)
B.nom("vipāko noupādāno eko khandho", f"một {K} {VIPAKA_AND.format(c=MEM['noupādāna'])}", True)   # = 3-01
B.nom("vipāko upādānavippayutto eko",                        # ^7-33-82 «khandho» missing: head noun supplied
      f"một {K} {VIPAKA_AND.format(c=MEM['upādānavippayutta'])}", True)
B.NOMY["diṭṭhigatavippayutto rāgo"] = f"{RAGA} {DGV}"
# labels standing alone as a clause («(Mūlaṃ kātabbaṃ) ārammaṇādhipati, sahajātādhipati.»; B LABELS)
for _l in ("ārammaṇādhipati", "sahajātādhipati", "ārammaṇūpanissayo", "anantarūpanissayo", "pakatūpanissayo"):
    B.CLAUSE.setdefault(_l, B.LABELS[_l])
B.CLAUSE["vicikicchā uddhaccaṃ domanassaṃ uppajjati"] = (                       # ^7-33-99 (no commas in the Pāli)
    f"{B.NOMY['vicikicchā']}, {B.NOMY['uddhaccaṃ']}, {B.NOMY['domanassaṃ']} {S.UPPAJJATI}")
Q.WORD_ONLY["uposathakammaṃ katvā"] = R.DANA_PARTS[2]       # «uposathakammaṃ katvā…pe…» (= 3-03 «… trai giới»)
Q.WORD_ONLY["pubbe samudāciṇṇe"] = "đã từng quen khởi lên trước đây"   # cut (B «… kilese» without its noun)
Q.ADV_ONLY["maggā vuṭṭhahitvā"] = dict(B.ADV_PREFIX)["maggā vuṭṭhahitvā"]   # «sau khi xuất khỏi con đường» (B)
# objects whose verb is cut by «…pe…» (^7-33-27 / -77): the object alone, no verb added (B VERBS give the verbs)
CUT_OBJ = {"adinnaṃ": "của không được cho", "musā": "dối", "pisuṇaṃ": "lời chia rẽ", "samphaṃ": "lời phù phiếm",
           "sandhiṃ": "chỗ đột nhập", "nillopaṃ": "sự cướp bóc", "ekāgārikaṃ": "một ngôi nhà",
           "paripanthe": "bên đường", "paradāraṃ": "vợ người khác", "gāmaghātaṃ": "sự cướp phá làng"}
Q.WORD_ONLY.update(CUT_OBJ)
B.VERBS.update({k: v for k, v in CUT_OBJ.items() if k == "adinnaṃ"})   # «senāsanaṃ upanissāya adinnaṃ…pe…»
B.CLAUSE.setdefault("uposathakammaṃ katvā", R.DANA_PARTS[2])
B.CLAUSE_RE[:0] = [
    (r"taṃ garuṃ katvā (?P<y>.+) uppajjati", "{y} sinh khởi khi lấy điều ấy làm điều trân trọng"),   # = B (two words)
    (r"taṃ ārabbha (?P<y>.+) uppajjati", "{y} sinh khởi khi lấy điều ấy làm đối tượng"),               # = B
    (r"taṃ ārabbha (?P<y>.+)", "khi lấy điều ấy làm đối tượng, {y}"),       # verb cut by …pe… (comes later)
    (r"(?P<x>.+) paccavekkhati assādeti abhinandati", "quán xét {x}, thỏa thích, vui thích"),       # = B words
]
B.LEX_KEYS[:] = sorted(B.LEX, key=len, reverse=True)


def _memo(fn):
    """B.clause / B.gives try every «…pe…» split recursively; on the long object lines (^7-33-27, -77) that is
    exponential: memoize results and failures (same text, same answer)"""
    cache = {}

    def wrap(t):
        if t not in cache:
            try:
                cache[t] = (True, fn(t))
            except (ValueError, KeyError) as e:
                cache[t] = (False, e)
        ok, v = cache[t]
        if ok:
            return v
        raise v
    return wrap


B.clause = _memo(B.clause)
B.gives = _memo(B.gives)
B.prose = _memo(B.prose)

# ================================================================ notes
KATABBA, PARIPUNNA, NINNANA, SIMILAR = Q.KATABBA, Q.PARIPUNNA, Q.NINNANA, Q.SIMILAR
PATICCA_VARA, EVAM_G, GANANA, PANHA = Q.PATICCA_VARA, Q.EVAM_G, C.GANANA, Q.PANHA
VARA = {v: low(S.SECTION[v]) for v in ("Paṭiccavāro", "Sahajātavāro", "Paccayavāro", "Nissayavāro",
                                       "Saṃsaṭṭhavāro", "Sampayuttavāro")}
CAKKA = Q.NOTE_01["cakkaṃ"]                                  # «vòng xoay»
SAMKHITTA = A.SAMKHITTA[:-1]                                 # «Đã được tóm lược»
SAMKH = low(SAMKHITTA)
VITTHARETABBA = "nên được trình bày chi tiết"
UPADANA_DUKA = low(S.DUKA_NAME.format(x=W))                  # «bộ đôi về sự bám víu»
LOKIYA_DUKA = low(S.DUKA_NAME.format(x="thế gian"))          # pi-2 «Bộ đôi về thế gian» (coordinator rule)
CULA = "trong " + low(S.ANTARADUKA["Cūḷantaradukaṃ"])        # «trong bộ đôi xen giữa nhỏ» (= 3-03)
LOKUTTARA = "phần vượt thế gian"                             # lokuttaraṃ (= 3-03)
MATIKA = f"ma trận của {low(C.MODE['anulomaṃ'])}"            # anulomamātikā (= 3-04 / 3-05)
MULA, PUCCHITABBA = Q.MULA, Q.PUCCHITABBA
ARUPA_ONLY = "chỉ phần phi vật chất"                         # arūpaṃyeva (= 3-04)
GANANA2 = f"hai {GANANA} còn lại"                            # itare dve gaṇanā (= 3-04)
ADHI = {k: B.LABELS[k] for k in ("ārammaṇādhipati", "sahajātādhipati")}
GHATANA = "các kết hợp"                                      # ghaṭanā (B GHAT_H «Các kết hợp»; = 3-02)
AMASANA = "sự đề cập"                                        # āmasanaṃ (5-04)
NANA = C.NANAKARANA                                          # «sự khác biệt»
DASSETABBA = "nên được chỉ ra"                               # dassetabbo (= 3-02 DASSETABBA)


def vara_list(keys):
    """«a, b … và z» (the last pair joined by «và»: coordinator, = 3-02 / 2-08 / 3-04 / 3-05)"""
    return join_and([VARA[k] for k in keys])


ALL6 = ("Paṭiccavāro", "Sahajātavāro", "Paccayavāro", "Nissayavāro", "Saṃsaṭṭhavāro", "Sampayuttavāro")
NOTE_10 = {
    # Paṭicca family
    "sabbaṃ cakkaṃ kātabbaṃ": f"tất cả đều nên làm thành {CAKKA}",
    "sabbe cakkā kātabbā": f"tất cả các {CAKKA} đều {KATABBA}",
    "cakkaṃ kātabbaṃ": f"nên làm thành {CAKKA}",
    "navapi pañhā kātabbā, rūpaṃ chaḍḍetabbaṃ": f"cả chín {PANHA} đều {KATABBA}, vật chất nên được bỏ ra",
    "saṃkhittaṃ, navapi pañhā arūpe dve upādānā":
        f"{SAMKH}, cả chín {PANHA}, {A.ARUPE} có hai {W}",
    "cakkaṃ. Evaṃ navapi pañhā kātabbā": f"{CAKKA}. Cả chín {PANHA} đều {KATABBA} như vậy",
    "Evaṃ itare dve gaṇanāpi nissayavāropi kātabbo.":                              # = 3-07 (identical Pāli)
        f"Như vậy, cả {GANANA2} lẫn {VARA['Nissayavāro']} đều {KATABBA}.",
    "Evaṃ itare dve gaṇanāpi sampayuttavāropi kātabbo.":
        f"Như vậy, cả {GANANA2} lẫn {VARA['Sampayuttavāro']} đều {KATABBA}.",
    "Itare dve gaṇanāpi kātabbā. Sahajātavāro paṭiccavārasadiso.":
        f"{cap(GANANA2)} cũng {KATABBA}. {S.SECTION['Sahajātavāro']} {SIMILAR.format(x=PATICCA_VARA)}.",
    "ārammaṇe noupādānamūlake pañcāyatanañca vatthuñca kātabbā":
        (f"ở {S.cond_name('ārammaṇa')}, trong {low(S.CHAIN_FROM.format(c=S.CAT_NOUN.format(a=MEM['noupādāna'])))}, "
         f"năm lĩnh vực nhận biết và {VAT} đều {KATABBA}"),
    "Saṃkhittaṃ. Ārammaṇapaccayamhi pañca viññāṇā kātabbā.":
        f"{SAMKHITTA}. Ở {S.cond_name('ārammaṇa')}, năm loại thức {KATABBA}.",
    "paṭiccasadisaṃ, arūpaṃyeva kātabbaṃ": f"{SIMILAR.format(x=PATICCA_VARA)}, {ARUPA_ONLY} {KATABBA}",
    "yathā lokiyadukaṃ, evaṃ kātabbaṃ. Ninnānākaraṇaṃ": f"như {LOKIYA_DUKA}, {KATABBA} như vậy. {cap(NINNANA)}",
    "anulomamātikā kātabbā": f"{MATIKA} {KATABBA}",
    ("Yathā upādānadukaṃ evaṃ paṭiccavāropi sahajātavāropi paccayavāropi nissayavāropi saṃsaṭṭhavāropi "
     "sampayuttavāropi kātabbā, ninnānākaraṇā, āmasanaṃ nānākaraṇaṃ."):
        (f"Như {UPADANA_DUKA}, cả {vara_list(ALL6)} đều {KATABBA} như vậy, {NINNANA}, {AMASANA} là {NANA}."),
    ("Saṃkhittaṃ. Āmasanaṃ nānākaraṇaṃ upādānadukasadisaṃ nava pañhā. Rūpaṃ natthi. Evaṃ sabbepi vārā "
     "vitthāretabbā. Arūpaṃyeva."):
        (f"{SAMKHITTA}. {cap(AMASANA)} là {NANA}, chín {PANHA} {SIMILAR.format(x=UPADANA_DUKA)}. Không có vật chất. "
         f"Tất cả các mục cũng {VITTHARETABBA} như vậy. {cap(ARUPA_ONLY)}."),
    "Imaṃ dukaṃ cūḷantaraduke lokiyadukasadisaṃ, ninnānākaraṇaṃ.":
        f"Bộ đôi này {SIMILAR.format(x=f'{LOKIYA_DUKA} {CULA}')}, {NINNANA}.",           # = 3-04
    # Pañhāvāro
    "ārabbha kātabbā": f"{KATABBA} theo cách lấy làm đối tượng",                   # = 3-05
    "ārammaṇādhipatiyeva": f"chỉ có {ADHI['ārammaṇādhipati']}",
    "ārabbha kātabbā, ārammaṇādhipatiyeva":
        f"{KATABBA} theo cách lấy làm đối tượng, chỉ có {ADHI['ārammaṇādhipati']}",
    "paccayasadisaṃ": SIMILAR.format(x=VARA["Paccayavāro"]),
    "ekoyeva kabaḷīkāro āhāro": "chỉ có một thức ăn trong vai trò dưỡng chất",
    "rūpajīvitindriyaṃ ekaṃyeva": "chỉ có một năng lực sống thuộc vật chất",
    "iminā kāraṇena nava pañhā kātabbā": f"theo cách này, chín {PANHA} {KATABBA}",
    "saṃkhittaṃ, paṭiccasadisaṃ": f"{SAMKH}, {SIMILAR.format(x=PATICCA_VARA)}",
    "sahajātasadisaṃ": SIMILAR.format(x=f"phần {B.LABELS['sahajātaṃ']}"),
    "purejātasadisaṃ": SIMILAR.format(x=f"phần {B.LABELS['purejātaṃ']}"),
    "saṃkhittaṃ, sahajātasadisaṃ sahajātaṃ vibhajitabbaṃ, purejātasadisaṃ purejātaṃ":
        (f"{SAMKH}, phần {B.LABELS['sahajātaṃ']} {P.VIBHAJITABBA} "
         f"{SIMILAR.format(x=f'phần {B.LABELS['sahajātaṃ']}')}, phần {B.LABELS['purejātaṃ']} "
         f"{SIMILAR.format(x=f'phần {B.LABELS['purejātaṃ']}')}"),
    "imesu sahajātaṃ sahajātasadisaṃ, purejātaṃ purejātasadisaṃ":
        (f"trong những điều này, phần {B.LABELS['sahajātaṃ']} "
         f"{SIMILAR.format(x=f'phần {B.LABELS['sahajātaṃ']}')}, phần {B.LABELS['purejātaṃ']} "
         f"{SIMILAR.format(x=f'phần {B.LABELS['purejātaṃ']}')}"),
    "anulomamātikā": MATIKA,
    "upādānadukasadisā ninnānā, nava pañhā": f"{SIMILAR.format(x=UPADANA_DUKA)}, {NINNANA}, chín {PANHA}",
    "saṃkhittaṃ, itare dve upādānadukasadisā": f"{SAMKH}, hai trường hợp còn lại {SIMILAR.format(x=UPADANA_DUKA)}",
    "heṭṭhā adhipati tīṇi, upādānadukasadisā":
        f"ở phần dưới, {S.cond_name('adhipati')} có ba, {SIMILAR.format(x=UPADANA_DUKA)}",
    "avasesā dvepi ārammaṇādhipati sahajātādhipatipi upādānadukasadisā":
        (f"cả hai trường hợp còn lại, {ADHI['ārammaṇādhipati']} và cả {ADHI['sahajātādhipati']}, đều "
         f"{SIMILAR.format(x=UPADANA_DUKA)}"),
    ("Ghaṭanā adhipati tīṇi, upādānadukasadisā. Sabbe paccayā upādānadukasadisā. Upādāniye lokuttaraṃ natthi, "
     "paccanīyampi itare dve gaṇanāpi upādānadukasadisaṃ."):
        (f"{cap(GHATANA)} của {S.cond_name('adhipati')} có ba, {SIMILAR.format(x=UPADANA_DUKA)}. Tất cả các "
         f"{S.PACCAYA} {SIMILAR.format(x=UPADANA_DUKA)}. Ở phần về những gì {MEM['upādāniya']} không có "
         f"{LOKUTTARA}, cả {low(C.MODE['paccanīyaṃ'])} lẫn {GANANA2} đều {SIMILAR.format(x=UPADANA_DUKA)}."),
    "tīṇipi kātabbā, ghaṭane tīṇipi kātabbā":
        f"cả ba đều {KATABBA}, ở {GHATANA} cả ba cũng {KATABBA}",
    "tīṇipi, tīsupi dvepi adhipati kātabbā, ghaṭanādhipatipi tīṇi":
        (f"cả ba, ở cả ba, cả hai {S.cond_name('adhipati')} đều {KATABBA}, {S.cond_name('adhipati')} trong "
         f"{GHATANA} cũng có ba"),
    "evaṃ navapi pañhā kātabbā, āvajjanāpi vuṭṭhānampi natthi":
        f"cả chín {PANHA} đều {KATABBA} như vậy, không có cả {B.AVAJJANA} lẫn {B.VUTTHANA}",
    "tīṇi ghaṭanupanissayepi tīṇi":
        f"ba trường hợp, ở {S.cond_name('upanissaya')} trong {GHATANA} cũng có ba",
    ("imesu catūsupi yathā kammapaccaye diṭṭhigatavippayutto lobho dassito evaṃ dassetabbo. Cattāri cattāri "
     "pañhā"):
        (f"ở cả bốn điều kiện này, {LOBHA_D} {DASSETABBA} như đã được chỉ ra ở {S.cond_name('kamma')}. Mỗi điều "
         f"kiện có bốn {PANHA}"),
    "tīṇi upanissayā": "ba loại nương tựa mạnh mẽ",                                  # = 3-05
    "evaṃ navapi kātabbā, ekekassa mūle tīṇi tīṇi pañhā":
        f"cả chín đều {KATABBA} như vậy, ở {MULA} của mỗi cái có ba, ba {PANHA}",
    "sabbaṃ paripuṇṇaṃ": f"tất cả đều {PARIPUNNA}",
    "yāva ajjhattikā mahābhūtā": f"cho đến các {MB} thuộc phần bên trong",       # pi-1 ajjhattika (5-04 yāva)
    "yāva kāyaviññāṇaṃ": f"cho đến {B.VINNANA.format(s='thân')}",
}
Q.NOTE_01.update(NOTE_10)
H4.NOTE_34.update({k: v for k, v in NOTE_10.items() if k in H4.NOTE_34})   # (none expected; 3-04 wins otherwise)

# ================================================================ headings
DUKA_X = {   # pair headings (coordinator rule; = 4-11 DUKA_X): «là N» member -> bare noun, else «những gì …»
    "Upādāna": W, "Upādāniya": "những gì " + MEM["upādāniya"],
    "Upādānasampayutta": "những gì " + MEM["upādānasampayutta"],
    "Upādānaupādāniya": "những gì " + MEM["yuu"], "Upādānaupādānasampayutta": "những gì " + MEM["yus"],
    "Upādānavippayuttaupādāniya": "những gì " + MEM["yuv"],
}


HEAD_10 = {   # two conditions in one heading (= 3-03 «*Vipākāhārapaccayā*»)
    "*Pacchājātāsevanapaccayā*": "*" + join_and([cap(S.cond_name("pacchājāta")), S.cond_name("āsevana")]) + "*",
}


def heading(t, pan):
    if t in HEAD_10:
        return HEAD_10[t]
    m = re.fullmatch(r"(?P<x>\S+)dukaṃ", t)
    if m and m["x"] in DUKA_X:
        return S.DUKA_NAME.format(x=DUKA_X[m["x"]])
    return H4.heading(t, pan)


CLOSE = Q.CLOSE
EXACT_10 = {}
for _x in DUKA_X:
    EXACT_10[f"{_x}dukaṃ niṭṭhitaṃ."] = CLOSE.format(x=S.DUKA_NAME.format(x=DUKA_X[_x]))
EXACT_10["Upādānagocchakaṃ niṭṭhitaṃ."] = CLOSE.format(x=S.translate_heading_text("Upādānagocchakaṃ"))
EXACT_10["Tatiyo bhāgo niṭṭhito."] = "Phần thứ ba đã hoàn tất."      # no book name in the Pāli (cf. coordinator closings)

# ================================================================ slips (rendered as meant; listed in the notes)
SLIPS = [
    ("noupādānaṃ ca dhammaṃ", "noupādānañca dhammaṃ"),    # ^7-33-7 «noupādānaṃ ca» (as meant)
    ("cittasamuṭṭhānānañca rūpaṃ", "cittasamuṭṭhānañca rūpaṃ"),   # ^7-33-95 genitive ending (as meant)
    ("anantarūpanissayo pakatūpanissayo", "anantarūpanissayo, pakatūpanissayo"),   # ^7-33-77 comma missing
    ("asaññasattā )", "asaññasattā)"),                     # ^7-33-60 spacing
    ("pakatūpanissayo …pe…", "pakatūpanissayo…pe…"),
    ("pubbe suciṇṇāni …pe…", "pubbe suciṇṇāni…pe…"),
    ("pahīne kilese …pe…", "pahīne kilese…pe…"),
    ("dānaṃ …pe…", "dānaṃ…pe…"),
    ("purejātapaccayena paccayo …", "purejātapaccayena paccayo…"),
]


def normalize(t, pan):
    for a, b in SLIPS:
        t = t.replace(a, b)
    t = re.sub(r"(?<=\S) +(…)", r"\1", t)          # no space before «…» (= A / B / 3-01 / 3-03 / 3-04)
    t = P.normalize(t)
    return t if pan else tokenize(t)


EXACT_LINE = {}
_chain_piece_04 = H4.chain_piece


def chain_piece(p):
    """+ a label inside a chain («… tīṇi… ārammaṇādhipati… tīṇi (…)»)"""
    if p.strip() in B.LABELS:
        return B.LABELS[p.strip()]
    return _chain_piece_04(p)


H4.chain_piece = chain_piece
CUT_TAIL = re.compile(r"(?P<a>.+ \(\d\)) ?…(?P<b>\S+paccayena paccayo)\.")


def vib_line(nt):
    """+ «… (1) …Āsevanapaccayena paccayo.» (a cut-off next condition after the count)"""
    m = CUT_TAIL.fullmatch(nt)
    if m:
        return f"{H4.vib_line(m['a'])} …{cap(_chain_piece_04(m['b']))}."
    return H4.vib_line(nt)


def _exact_lines():
    """lines built from the frames above (need the parsers)"""
    with C.vara("Sahajātavāro"):
        dist = A.distribution("diṭṭhupādānaṃ paṭicca kāmupādānaṃ")
    EXACT_LINE.update({
        # ^7-U409 (quote moved to cover the whole example; reported)
        '(Sahajātavāro paṭiccavārasadiso vibhajantena diṭṭhupādānaṃ "sahajātaṃ kāmupādāna"nti kātabbaṃ.)':
            (f"({S.SECTION['Sahajātavāro']} {SIMILAR.format(x=PATICCA_VARA)}; khi phân tích, {KATABBA} thành "
             f"“{dist}”.)"),
    })


# ================================================================ line driver (= 3-04's)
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
        if "--trace" in sys.argv:
            print("LINE", i, flush=True)
        if "--skip" in sys.argv and str(i) in sys.argv[sys.argv.index("--skip") + 1].split(","):
            out.append("SKIP")
            continue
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
                if t in EXACT_10:
                    vi = EXACT_10[t]
                elif nt in EXACT_LINE:
                    vi = EXACT_LINE[nt]
                elif not pan:
                    vi = H4.vara_line(nt, name)
                elif mode == "vib":
                    vi = vib_line(nt)
                else:
                    vi = Q.count_any(nt)
            vi = vi.replace(f"{DGV} và ", f"{DGV}, và ")      # the pi-1 member has its own comma (= 3-05)
            vi = P.close_open_ca(R.open_paccaya(vi)).replace("……", "… …")
            vi = vi.replace("làm điều kiện, (", "làm điều kiện (")   # ^7-33-13 «… ca…pe… (cakkaṃ …)»: no comma
            out.append(h + vi + sid)
        except (ValueError, KeyError, IndexError, TypeError, AttributeError) as e:
            if not debug:
                raise
            errs.append((i, f"{type(e).__name__}: {str(e)[:300]}"))
            out.append("ERR")
    return out, errs


# ================================================================ checks
CROSS_BOOK = [(x, 1) for x in PI1_STRINGS] + [
    (PI1_UP4, 1), (f"tâm bất thiện sinh khởi, có niềm vui đi kèm, {DGV}", 1), ("Nhóm về sự bám víu", 1),
    ("Bộ đôi về thế gian", 2), ("Bộ đôi xen giữa nhỏ", 1),
]


def check_cross_book():
    texts = {b: "\n".join(p.read_text(encoding="utf-8") for p in sorted(S.RAILS_DIR[b].glob("*.md")))
             for b in {b for _, b in CROSS_BOOK}}
    missing = [(s, b) for s, b in CROSS_BOOK if s not in texts[b]]
    for s, b in missing:
        print(f"CROSS-BOOK MISSING in pi-{b}: {s}")
    assert not missing
    print(f"3-10 cross-book asserts: {len(CROSS_BOOK)} strings found")


MODELS = Q.MODELS + ("3-01-hetugocchaka.md", "3-02-culantaraduka.md", "3-03-asavagocchaka.md",
                     "3-04-sannojanagocchaka.md", "3-05-ganthagocchaka.md", "3-06-oghayogagocchaka.md",
                     "3-07-nivaranagocchaka.md", "3-08-paramasagocchaka.md", "3-09-mahantaraduka.md")


def check_model(pali, out_lines):
    """identical Pāli lines (IDs aside) in finished chapters must have identical Vietnamese (= 3-01 / 3-04 check)"""
    strip = lambda s: S.ID_TAIL.sub("", s)                 # noqa: E731
    model = {}
    for name in MODELS:
        pv = S.OUT_DIR / name
        pp = S.PALI_DIR / name
        if not pv.exists() or not pp.exists():
            continue
        mp = pp.read_text(encoding="utf-8").split("\n")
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
        print(f"MODEL DIFF line {i} ({n}):\n  model: {a}\n  3-10:  {b}")
    print(f"lines identical in Pāli with finished chapters: {same}; Vietnamese differs: {len(diff)}")
    return diff


def main():
    debug = "--debug" in sys.argv
    if "--trace" in sys.argv:
        import faulthandler
        faulthandler.dump_traceback_later(int(sys.argv[sys.argv.index("--trace") + 1]), exit=True)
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
    Q.check_cross_book()
    R.check_cross_book()
    H4.check_cross_book()
    check_cross_book()
    out_lines = [unicodedata.normalize("NFC", x) for x in out_lines]
    text = "\n".join(out_lines)
    assert len(out_lines) == len(pali)
    assert all(bool(a.strip()) == bool(b.strip()) for a, b in zip(pali, out_lines))
    diff = check_model(pali, out_lines)
    probs = S.check_lines(pali, text, NAME)
    for p, v in zip([x for x in pali if x.strip()], [x for x in out_lines if x.strip()]):
        if (" là là " in v or "sinh khởi sinh khởi" in v or "sinh sinh" in v or P.OPEN_CA in v or Q.PRON in v
                or re.search(r"\byu[a-z]", v) or "hòa lẫn lẫn" in v):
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
