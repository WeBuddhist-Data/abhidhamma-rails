# -*- coding: utf-8 -*-
"""pi-7 (Paṭṭhāna) Vietnamese zero-shot: chapter 3-03-asavagocchaka (Āsavagocchakaṃ, the six pairs of the
āsava cluster: Āsava-, Sāsava-, Āsavasampayutta-, Āsavasāsava-, Āsavaāsavasampayutta-, Āsavavippayuttasāsavadukaṃ).

Every repeated frame comes from the frame setters (imported, extended in memory only; no other file is edited):
    family A  build_1-01A_vi   Paṭiccavāra frames, distribution phrases, Saṅkhyāvāra count lines, notes
    family C  build_1-01C_vi   vāra relation words, fallback parser, notes
    family B  build_1-01B_vi   Pañhāvāra frame «A làm điều kiện bằng điều kiện X cho B», LEX, prose clauses
    1-03 / 1-05 / 2-04         line drivers, open frames, notes, the moha phrases («si mê», «sự si mê có …»)
    3-01      build_3-01_vi    the Duka chapter driver of the hetu cluster (same layout): line driver, notes
                               («cakkaṃ» «vòng xoay», «Mūlaṃ pucchitabbaṃ» …), pronoun «gắn liền với nó / chúng»,
                               clause and mixed-chain helpers; imported so every shared Duka frame is identical.
What is new here: the members of the six āsava pairs (pi-1 matrix ^1-M2-14 … ^1-M2-19, ^1-1116 / ^1-1476; = 4-17 /
5-04), the four āsavas (pi-1 ^1-1102), domanassasahagata (pi-1 ^1-413), the pair headings (coordinator rule; =
4-17 / 5-04 DUKA_X) and the notes of this chapter (all in notes-3-03.md).

    python -I -X utf8 -B build_3-03_vi.py           writes AI_translation/vietnamese/…zeroshot…/3-03-asavagocchaka.md
    python -I -X utf8 -B build_3-03_vi.py --debug   prints the lines no rule covers (writes nothing)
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
Q = importlib.import_module("build_3-01_vi")      # 3-01 (imports and extends 2-04, 1-03, 1-05, C, A, B)
P, T3, E, C, A, S, B = Q.P, Q.T3, Q.E, Q.C, Q.A, Q.S, Q.B
cap, low, join_and = S.cap, S.low, S.join_and

NAME = "3-03-asavagocchaka.md"
PALI = S.PALI_DIR / NAME
OUT = S.OUT_DIR / NAME
K, MB, VAT = S.KHANDHA, S.MAHABHUTA, S.VATTHU
MOHA, MOHA_Q, VU = P.MOHA, P.MOHA_Q, P.VU                   # «si mê» / «sự si mê» / «có sự hoài nghi … hay …»
DOSA = B.KILESA_W["dos"]                                    # «sân hận» (B)

# ================================================================ the six pairs (pi-1; = 4-17 PAIR / 5-04)
W = "ô nhiễm"                                               # āsava (pi-1 core term)
MEM = {   # key -> pi-1 wording after «Các hiện tượng » (internal tokens z… for the multi-word members)
    "āsava": "là ô nhiễm", "noāsava": "không phải là ô nhiễm",                              # ^1-M2-14
    "sāsava": "là đối tượng của ô nhiễm", "anāsava": "không phải là đối tượng của ô nhiễm",  # ^1-M2-15
    "āsavasampayutta": "gắn liền với ô nhiễm", "āsavavippayutta": "không gắn liền với ô nhiễm",   # ^1-M2-16
    "zas": "vừa là ô nhiễm vừa là đối tượng của ô nhiễm",                                  # ^1-M2-17
    "zsn": "là đối tượng của ô nhiễm nhưng không phải là ô nhiễm",
    "zaa": "vừa là ô nhiễm vừa gắn liền với ô nhiễm",                                      # ^1-M2-18
    "zan": "gắn liền với ô nhiễm nhưng không phải là ô nhiễm",
    "zvs": "không gắn liền với ô nhiễm nhưng là đối tượng của ô nhiễm",                    # ^1-M2-19 (pi-1 ^1-1116)
    "zva": "không gắn liền với ô nhiễm và không phải là đối tượng của ô nhiễm",            # pi-1 ^1-1476
}
PI1_STRINGS = [f"Các hiện tượng {MEM[k]}." for k in ("āsava", "noāsava", "sāsava", "anāsava", "āsavasampayutta",
                                                      "āsavavippayutta", "zas", "zsn", "zaa", "zan")] + [
    MEM["zvs"], MEM["zva"]]
# the four āsavas (pi-1 ^1-1102 «ô nhiễm dục lạc, ô nhiễm hiện hữu, ô nhiễm quan điểm, ô nhiễm vô minh»)
ASAVA4 = {"kām": "ô nhiễm dục lạc", "bhav": "ô nhiễm hiện hữu", "diṭṭh": "ô nhiễm quan điểm",
          "avijj": "ô nhiễm vô minh"}
ASAVA_PL = "các " + W                                       # āsavā / āsave / āsavānaṃ «các ô nhiễm»
DOM = "có nỗi buồn đi kèm"                                  # domanassasahagata (pi-1 ^1-413 «có nỗi buồn đi kèm»)
DVU = f"{DOM}, {VU}"                                        # domanassa- vicikicchā- uddhaccasahagata (A «… hay …»)

ACC_F = {"āsava": ("āsavaṃ", "āsavañca"), "noāsava": ("noāsavaṃ", "noāsavañca"),
         "sāsava": ("sāsavaṃ", "sāsavañca"), "anāsava": ("anāsavaṃ", "anāsavañca"),
         "āsavasampayutta": ("āsavasampayuttaṃ", "āsavasampayuttañca"),
         "āsavavippayutta": ("āsavavippayuttaṃ", "āsavavippayuttañca"),
         "zas": ("zasaṃ",), "zsn": ("zsnaṃ",), "zaa": ("zaaaṃ",), "zan": ("zanaṃ",), "zvs": ("zvsaṃ",),
         "zva": ("zvaaṃ",)}
NOM_F = {"āsava": "āsavo", "noāsava": "noāsavo", "sāsava": "sāsavo", "anāsava": "anāsavo",
         "āsavasampayutta": "āsavasampayutto", "āsavavippayutta": "āsavavippayutto", "zas": "zaso", "zsn": "zsno",
         "zaa": "zaao", "zan": "zano", "zvs": "zvso", "zva": "zvao"}
TOKENS = [   # Paṭicca-family lines only (longest first)
    (r"sāsavañceva no ca āsavañca", "zsnaṃ ca"), (r"sāsavañceva no ca āsavaṃ", "zsnaṃ"),
    (r"āsavasampayuttañceva no ca āsavañca", "zanaṃ ca"), (r"āsavasampayuttañceva no ca āsavaṃ", "zanaṃ"),
    (r"āsavasampayuttañceva no ca āsave", "zane"),            # ^7-26-116 «…ñceva no ca āsave khandhe» (as meant)
    (r"āsavañceva sāsavañca", "zasaṃ"), (r"āsavañceva āsavasampayuttañca", "zaaaṃ"),
    (r"āsavañceva āsavasampayuttaṃ", "zaaaṃ"),                # ^7-26-119 «ca» missing (as meant)
    (r"sāsave ceva no ca āsave", "zsne"),
    (r"āsavo ceva sāsavo ca", "zaso"), (r"sāsavo ceva no ca āsavo", "zsno"),
    (r"āsavo ceva āsavasampayutto ca", "zaao"), (r"āsavasampayutto ceva no ca āsavo", "zano"),
    (r"āsavavippayuttaṃ sāsavaṃ", "zvsaṃ"), (r"āsavavippayuttaṃ anāsavaṃ", "zvaaṃ"),
    (r"āsavavippayutto sāsavo", "zvso"), (r"āsavavippayutto anāsavo", "zvao"),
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
SAMP_W = f"các {K} {MEM['āsavasampayutta']}"                 # āsavasampayuttakā khandhā «các khối gắn liền với ô nhiễm»
VIPP_C = A.CETANA.format(a=MEM["āsavavippayutta"])           # vippayuttakā cetanā «chủ ý không gắn liền với ô nhiễm»

# ================================================================ Paṭicca-family tables (family A, in memory)
_q = A.X_ADJ
for _k in ("noāsava", "sāsava", "anāsava", "āsavasampayutta", "āsavavippayutta"):
    _q[_k[:-1] + "aṃ"] = MEM[_k]
    _q[_k[:-1] + "e"] = MEM[_k]
    _q[f"ahetukaṃ {_k[:-1]}aṃ"] = f"{P.AHETUKA}, {MEM[_k]}"   # two qualifiers: comma (= 1-04 / 2-04 / 3-01)
_q.update({"zsnaṃ": MEM["zsn"], "zanaṃ": MEM["zan"], "zvsaṃ": MEM["zvs"], "zvaaṃ": MEM["zva"],
           "zsne": MEM["zsn"], "zane": MEM["zan"],
           "domanassasahagataṃ": DOM, "domanassasahagate": DOM,
           "domanassasahagataṃ vicikicchāsahagataṃ uddhaccasahagataṃ": DVU,
           "domanassasahagate vicikicchāsahagate uddhaccasahagate": DVU})
P.X_FULL.update({f"{r}āsavaṃ": v for r, v in ASAVA4.items()})
P.X_FULL.update({
    "āsavaṃ": W, "āsave": ASAVA_PL,
    "domanassasahagataṃ mohaṃ": f"{MOHA_Q} {DOM}",
    "domanassasahagataṃ vicikicchāsahagataṃ uddhaccasahagataṃ mohaṃ": f"{MOHA_Q} {DVU}",
    "āsavasampayuttaṃ kāmāsavaṃ": f"{ASAVA4['kām']} {MEM['āsavasampayutta']}",   # ^7-26-115 (as written)
})
_Y = {f"{r}āsavo": v for r, v in ASAVA4.items()}
_Y.update({
    "āsavā": ASAVA_PL, "āsavā ca": ASAVA_PL, "āsavo": W,
    "āsavasampayuttakā khandhā": SAMP_W,
    "noāsavā khandhā": f"các {K} {MEM['noāsava']}", "ahetukā noāsavā khandhā": f"các {K} {P.AHETUKA}, {MEM['noāsava']}",
    "āsavavippayuttā khandhā": f"các {K} {MEM['āsavavippayutta']}",
    "ahetukā āsavavippayuttā khandhā": f"các {K} {P.AHETUKA}, {MEM['āsavavippayutta']}",
    "domanassasahagato moho": f"{MOHA_Q} {DOM}",
    "domanassasahagato vicikicchāsahagato uddhaccasahagato moho": f"{MOHA_Q} {DVU}",
    "domanassasahagatā khandhā ca": f"các {K} {DOM}",
    "domanassasahagatā vicikicchāsahagatā uddhaccasahagatā khandhā": f"các {K} {DVU}",
    "vippayuttakā cetanā": VIPP_C,
})
A.Y_NP.update(_Y)
P.ELL_Y2.update({"domanassasahagato moho": f"{MOHA_Q} {DOM}"})
_dist_sub_Q = A.dist_sub
NOTE_MID = re.compile(r"(?P<a>.+?) (?P<n>\([^()]*\)) (?P<b>.+)")


def dist_sub(item):
    """+ notes between the items of one distribution («… avijjāsavo (cakkaṃ bandhitabbaṃ) bhavāsavaṃ paṭicca …»)"""
    it = item.strip()
    m = re.fullmatch(r"(?P<n>\([^()]*\)) (?P<b>.+)", it)          # «…pe… (yāva asaññasattā) cakkhāyatanaṃ …»
    if m:
        return A.note(m["n"]) + " " + dist_sub(m["b"])
    m = NOTE_MID.fullmatch(it)
    if m and " paṭicca" in m["b"] and not it.startswith("("):
        return dist_sub(m["a"]) + " " + A.note(m["n"]) + " " + dist_sub(m["b"])
    return _dist_sub_Q(item)


A.dist_sub = dist_sub

# ================================================================ Pañhāvāra tables (family B, in memory)
CATF = {   # key: (nominative, dative) Pāli of the category noun
    "āsava": ("āsavo dhammo", "āsavassa dhammassa"), "noāsava": ("noāsavo dhammo", "noāsavassa dhammassa"),
    "āsavasampayutta": ("āsavasampayutto dhammo", "āsavasampayuttassa dhammassa"),
    "āsavavippayutta": ("āsavavippayutto dhammo", "āsavavippayuttassa dhammassa"),
    "zas": ("āsavo ceva sāsavo ca dhammo", "āsavassa ceva sāsavassa ca dhammassa"),
    "zsn": ("sāsavo ceva no ca āsavo dhammo", "sāsavassa ceva no ca āsavassa dhammassa"),
    "zaa": ("āsavo ceva āsavasampayutto ca dhammo", "āsavassa ceva āsavasampayuttassa ca dhammassa"),
    "zan": ("āsavasampayutto ceva no ca āsavo dhammo", "āsavasampayuttassa ceva no ca āsavassa dhammassa"),
}
for _k, (_n, _d) in CATF.items():
    B.nom(_n, S.CAT_NOUN.format(a=MEM[_k]), True)
    B.dat(_d, S.CAT_NOUN.format(a=MEM[_k]))
for _n, _d, _ks in (("āsavo ca noāsavo ca dhammā", "āsavassa ca noāsavassa ca dhammassa", ("āsava", "noāsava")),
                    ("āsavasampayutto ca āsavavippayutto ca dhammā",
                     "āsavasampayuttassa ca āsavavippayuttassa ca dhammassa", ("āsavasampayutta", "āsavavippayutta")),
                    ("āsavo ceva sāsavo ca sāsavo ceva no ca āsavo ca dhammā",
                     "āsavassa ceva sāsavassa ca sāsavassa ceva no ca āsavassa ca dhammassa", ("zas", "zsn")),
                    ("āsavo ceva āsavasampayutto ca āsavasampayutto ceva no ca āsavo ca dhammā",
                     "āsavassa ceva āsavasampayuttassa ca āsavasampayuttassa ceva no ca āsavassa ca dhammassa",
                     ("zaa", "zan"))):
    B.nom(_n, S.cats_vi(list(_ks)))
    B.dat(_d, S.cats_vi(list(_ks)))
for _r, _v in ASAVA4.items():
    B.nom(f"{_r}āsavo", _v, True)
    B.dat(f"{_r}āsavassa", _v)

END = {"npl": "ā", "nsg": "o", "dpl": "ānaṃ", "dsg": "assa", "apl": "e"}


def form(tpl, case):
    s = tpl.replace("{E}", END[case])
    return s.replace("ānaṃ ceva", "ānañceva")                # sāsavānañceva no ca āsavānaṃ


MEMBER_TPL = [   # (template, Vietnamese member)
    ("noāsav{E}", MEM["noāsava"]),
    ("āsavasampayutt{E}", MEM["āsavasampayutta"]), ("āsavasampayuttak{E}", MEM["āsavasampayutta"]),
    ("āsavavippayutt{E}", MEM["āsavavippayutta"]),
    ("sāsav{E} ceva no ca āsav{E}", MEM["zsn"]), ("āsavasampayutt{E} ceva no ca āsav{E}", MEM["zan"]),
    ("domanassasahagat{E} vicikicchāsahagat{E} uddhaccasahagat{E}", DVU),
    ("domanassasahagat{E}", DOM),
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
                         (f"{npl} khandhā ca moho ca", f"các {K} {_v} và {MOHA}", False),
                         (f"purimā purimā {npl} khandhā ca moho ca", f"các {K} {_v} và {MOHA} trước, trước nữa", False),
                         (f"pacchājātā {npl} khandhā ca moho ca", f"các {K} {_v} và {MOHA} sinh ra sau", False),
                         (f"{npl} khandhā ca vatthu ca", f"các {K} {_v} và {VAT}", False),
                         (f"{nsg} eko khandho", f"một {K} {_v}", True),
                         (f"{nsg} eko khandho ca vatthu ca", f"một {K} {_v} và {VAT}", True),
                         (f"{nsg} eko khandho ca moho ca", f"một {K} {_v} và {MOHA}", True),
                         (f"{nsg} moho", f"{MOHA_Q} {_v}", True),
                         (f"purimo purimo {nsg} moho", f"{MOHA_Q} {_v} trước, trước nữa", True)):
        B.nom(_n, _vi, _sg)
    if " " not in _t:
        B.nom(_t.replace("{E}", "ādhipati"), f"yếu tố chủ đạo {_v}", True)   # āsavasampayuttādhipati (= B kusalādhipati)
    B.dat(f"{dpl} khandhānaṃ", f"các {K} {_v}")
    B.dat(f"pacchimānaṃ pacchimānaṃ {dpl} khandhānaṃ", f"các {K} {_v} sau, sau nữa")
    B.dat(f"{dsg} mohassa", f"{MOHA_Q} {_v}")
    B.dat(f"pacchimassa pacchimassa {dsg} mohassa", f"{MOHA_Q} {_v} sau, sau nữa")
    B.ACC[f"{apl} khandhe"] = f"các {K} {_v}"
    B.ACC[f"{apl} khandhe ca mohañca"] = f"các {K} {_v} và {MOHA}"
    B.ACC[f"{apl} pahīne kilese"] = f"các phiền não {_v} đã được dứt bỏ"      # = 2-04
    B.NOMY[f"{npl} khandhā"] = f"các {K} {_v}"
    B.NOMY[f"{npl} khandhā ca moho ca"] = f"các {K} {_v} và {MOHA}"
B.dat("sāsavañceva no ca āsavānaṃ khandhānaṃ", f"các {K} {MEM['zsn']}")    # ^7-26-112 «sāsavañceva» (as meant)
# the āsavas themselves («các ô nhiễm»; = 3-01's «các gốc rễ» lines)
for _n, _v, _sg in (("āsavā", ASAVA_PL, False), ("purimā purimā āsavā", f"{ASAVA_PL} trước, trước nữa", False),
                    ("pacchājātā āsavā", f"{ASAVA_PL} sinh ra sau", False),
                    ("āsavā hetū", f"các gốc rễ {MEM['āsava']}", False),
                    ("āsavā ca noāsavā ca hetū", f"các gốc rễ {MEM['āsava']} và {MEM['noāsava']}", False),
                    ("āsavā ca sampayuttakā ca khandhā", f"{ASAVA_PL} và {SAMP_PL}", False),
                    ("purimā purimā āsavā ca sampayuttakā ca khandhā",
                     f"{ASAVA_PL} trước, trước nữa và {SAMP_PL}", False),
                    ("pacchājātā āsavā ca sampayuttakā ca khandhā", f"{ASAVA_PL} sinh ra sau và {SAMP_PL}", False),
                    ("āsavā ca vatthu ca", f"{ASAVA_PL} và {VAT}", False),
                    ("āsavā mahābhūtā ca", f"{ASAVA_PL} và các {MB}", False),      # ^7-26-38 first «ca» missing
                    ("āsavā ca kabaḷīkāro āhāro ca", f"{ASAVA_PL} và thức ăn trong vai trò dưỡng chất", False),
                    ("āsavā ca rūpajīvitindriyañca", f"{ASAVA_PL} và năng lực sống thuộc vật chất", False),
                    ("noāsavo eko khandho ca āsavā ca", f"một {K} {MEM['noāsava']} và {ASAVA_PL}", False),
                    ("noāsavo eko khandho ca kāmāsavo ca", f"một {K} {MEM['noāsava']} và {ASAVA4['kām']}", False),
                    ("kāmāsavo ca sampayuttakā ca khandhā", f"{ASAVA4['kām']} và {SAMP_SG}", False),
                    ("kāmāsavo ca vatthu ca", f"{ASAVA4['kām']} và {VAT}", False),
                    ("doso", DOSA, True), ("doso ca moho ca", f"{DOSA} và {MOHA}", False),
                    ("moho", MOHA, True),
                    ("āsavasampayuttā ceva no ca āsavā hetū", f"các gốc rễ {MEM['zan']}", False)):
    B.nom(_n, _v, _sg)
for _n, _v in (("āsavānaṃ", ASAVA_PL), ("āsavānañca", ASAVA_PL),
               ("pacchimānaṃ pacchimānaṃ āsavānaṃ", f"{ASAVA_PL} sau, sau nữa"),
               ("sampayuttakānaṃ āsavānaṃ", f"{ASAVA_PL} gắn liền với {Q.PRON}"),
               ("āsavasampayuttakānañca khandhānaṃ", SAMP_W), ("mohassa", MOHA)):
    B.dat(_n, _v)
B.ACC.update({"āsave": ASAVA_PL, "āsave ca sampayuttake ca khandhe": f"{ASAVA_PL} và {SAMP_PL}"})   # harmonise: after a plural «chúng» (sample; = 3-04)
B.NOMY.update({
    "āsavā": ASAVA_PL, "āsavā ca sampayuttakā ca khandhā": f"{ASAVA_PL} và {SAMP_PL}",
    "āsavā ca āsavasampayuttakā ca khandhā": f"{ASAVA_PL} và {SAMP_W}",
    "āsavasampayuttakā khandhā": SAMP_W,
})
B.SAMANGI_C.update({"noāsava": MEM["noāsava"], "āsavavippayutta": MEM["āsavavippayutta"]})
Q.SAMANGI_X.update({"noāsava": MEM["noāsava"], "āsavavippayutta": MEM["āsavavippayutta"]})
for _t, _v in MEMBER_TPL:                                   # «cakkhuṃ…pe… vatthuṃ X khandhe» (= 1-05 «chỗ dựa, các khối …»)
    B.ACC[f"vatthuṃ {form(_t, 'apl')} khandhe"] = f"{VAT}, các {K} {_v}"
B.dat("pacchimānaṃ pacchimānaṃ sāsavañceva no ca āsavānaṃ khandhānaṃ", f"các {K} {MEM['zsn']} sau, sau nữa")
B.nom("nānākkhaṇikā āsavavippayuttā cetanā",                # ^7-26-92 label without its dash (= 1-04 frame)
      f"chủ ý {B.LABELS['nānākkhaṇikā']}, {MEM['āsavavippayutta']}", True)
# cut-short words of the object lines (= 3-01 WORD_ONLY / 3-02 B.CLAUSE: «dānaṃ…pe…», «jhānā…pe…», «pubbe…pe…»)
DANA_PARTS = B.DANA.split(", ")                              # sau khi bố thí / thọ trì giới hạnh / thực hành ngày trai giới
Q.WORD_ONLY.update({"dānaṃ": DANA_PARTS[0], "uposathakammaṃ": DANA_PARTS[2],
                    "maggā": "từ con đường",                  # ablative cut short (= 3-01 «jhānā» «từ tầng thiền»)
                    "vikkhambhite": "đã bị đè nén"})          # «vikkhambhite…pe…» (B «các phiền não đã bị đè nén»)
for _w in ("dānaṃ", "uposathakammaṃ", "maggā", "vikkhambhite"):
    B.CLAUSE.setdefault(_w, Q.WORD_ONLY[_w])                 # the same words as a whole clause (= 3-02 B.CLAUSE)
B.CLAUSE_RE[:0] = [(r"(?P<x>.+) garuṃ katvā assādeti…pe… (?P<y>\S+) uppajjati",      # = 3-02
                    "lấy {x} làm điều trân trọng mà thỏa thích… {y} sinh khởi"),
                   (r"(?P<x>.+) garuṃ katvā assādeti", "lấy {x} làm điều trân trọng mà thỏa thích")]   # = B (cut)
for _n in ("ekaṃ", "tīṇi", "cattāri", "cha", "nava"):     # «…paccayo… nava… Ypaccayena paccayo…» (a count mid-chain)
    B.LEX[_n] = ("PRE", C.CASES.format(n=S.NUMW[_n]))
B.LEX_KEYS[:] = sorted(B.LEX, key=len, reverse=True)
_clause_Q = B.clause


def clause(c):
    """+ a note before a clause («(dutiyagamanaṃ) noāsave khandhe assādeti abhinandati»)"""
    c = c.strip()
    m = re.fullmatch(r"(?P<n>\((?:[^(){}]|\{[^}]*\})*\)) (?P<r>.+)", c)
    if m:
        return B.note_b(m["n"]) + " " + clause(m["r"])
    m = re.fullmatch(r"(?P<w>vikkhambhite|pubbe)…pe… (?P<r>.+ aniccato dukkhato anattato vipp?ass(?:ati|anti))", c)
    if m:                                     # ^7-26-78 «vikkhambhite…pe… pubbe…pe… cakkhuṃ…pe… vatthuṃ … vipassati»:
        return f"{Q.WORD_ONLY[m['w']]}… {clause(m['r'])}"   # the cut words stay before the «vipassati» clause
    m = re.fullmatch(r"uposathakammaṃ katvā (?P<r>.+)", c)          # = 3-02 «… thực hành ngày trai giới, …»
    if m:
        return f"{DANA_PARTS[2]}, {clause(m['r'])}"
    m = re.fullmatch(r"(?P<x>.+) garuṃ", c)                         # «nibbānaṃ garuṃ…pe…» (katvā cut; = 3-01)
    if m and m["x"] in B.ACC:
        return f"lấy {B.acc(m['x'])} làm điều trân trọng"
    return _clause_Q(c)


B.clause = clause
_prose_Q = B.prose


def prose(text):
    """+ a frame that starts after «…pe…» and runs on into further «; » clauses («… nibbānaṃ…pe… nibbānaṃ
    gotrabhussa, vodānassa, …paccayena paccayo; ariyā …»)"""
    try:
        return _prose_Q(text)
    except (ValueError, KeyError) as e:
        err = e
    for m in re.finditer(r"…(?:pe…)? ", text):
        left, right = text[:m.start()], text[m.end():]
        try:
            r = _prose_Q(right)
            return prose(left) + "… " + r
        except (ValueError, KeyError):
            continue
    raise err


B.prose = prose
T3.TINI_RE = re.compile(r"(?P<h>.*?)\s*…(?:pe…)? (?P<n>tīṇi|dve|ekaṃ|cattāri|pañca|cha|satta|nava)$")

# ================================================================ notes new in this chapter
KATABBA, PARIPUNNA, NINNANA, SIMILAR = Q.KATABBA, Q.PARIPUNNA, Q.NINNANA, Q.SIMILAR
PATICCA_VARA, VARA_ALL, EVAM_G, GANANA = Q.PATICCA_VARA, Q.VARA_ALL, Q.EVAM_G, C.GANANA
CAKKA = Q.NOTE_01["cakkaṃ"]                                  # «vòng xoay» (B / 3-01)
SAMKH = low(A.SAMKHITTA[:-1])                                # «đã được tóm lược»
DUKA_REF = {   # pair names as objects of comparison
    "āsava": low(S.DUKA_NAME.format(x=W)),                               # «bộ đôi về ô nhiễm»
    "lokiya": low(S.DUKA_NAME.format(x="thế gian")),                     # pi-2 Lokiyadukaṃ (coordinator rule)
}
CULA = "trong " + low(S.ANTARADUKA["Cūḷantaradukaṃ"])                  # cūḷantaraduke «trong bộ đôi xen giữa nhỏ»
GARUKA = "các đối tượng được trân trọng"                                # garukārammaṇā (new; B garuṃ katvā «trân trọng»)
LOKUTTARA = "phần vượt thế gian"                                        # lokuttaraṃ (4-16 Lokuttarapadaṃ «… vượt thế gian»)
ANULOMA_PADA = f"các thuật ngữ của {low(C.MODE['anulomaṃ'])}"           # anulomapadā / -padāni
NO_GOT = "{x} không nên được làm"                                       # X na kātabbaṃ


def chain_cat(k):
    return low(S.CHAIN_FROM.format(c=S.CAT_NOUN.format(a=MEM[k])))      # = 3-01 chain_cat


NOTE_03 = {
    # Paṭicca family
    "ekekampi cakkaṃ kātabbaṃ": f"từng cái một cũng nên làm thành {CAKKA}",       # B «Nên làm thành vòng xoay.»
    "cakkaṃ bandhitabbaṃ": f"nên kết thành {CAKKA}",                               # B «Nên kết thành vòng xoay.»
    "evaṃ cakkaṃ bandhitabbaṃ": f"nên kết thành {CAKKA} như vậy",
    "cakkaṃ. Saṃkhittaṃ": f"{CAKKA}. {A.SAMKHITTA[:-1]}",
    "sabbaṃ cakkaṃ": f"tất cả theo {CAKKA}",
    "Cakkaṃ. Evaṃ sabbe paccayā kātabbā.": f"{cap(CAKKA)}. Tất cả các {S.PACCAYA} {KATABBA} như vậy.",
    "Evaṃ sabbe paccayā vitthāretabbā. Saṃkhittaṃ.":
        f"Tất cả các {S.PACCAYA} {C.VERB_EVAM['vitthāretabbaṃ']}. {A.SAMKHITTA}",
    "āsavamūlakaṃ tīṇi, paṭiccasadisā": f"{chain_cat('āsava')} có ba, {SIMILAR.format(x=PATICCA_VARA)}",
    "evaṃ sabbe gaṇanā gaṇetabbā": f"tất cả các {GANANA} đều {EVAM_G}",
    "evaṃ itarepi dve gaṇanā kātabbā": f"hai {GANANA} còn lại cũng {KATABBA} như vậy",
    "Gaṇanāpi sampayuttavāropi saṃsaṭṭhavārasadiso.":
        f"Cả {GANANA} lẫn {VARA_ALL[4]} đều {SIMILAR.format(x=VARA_ALL[3])}.",
    "Nissayavāropi paccayavārasadiso.": f"{cap(VARA_ALL[2])} cũng {SIMILAR.format(x=VARA_ALL[1])}.",
    "Sampayuttavāropi saṃsaṭṭhavārasadiso.": f"{cap(VARA_ALL[4])} cũng {SIMILAR.format(x=VARA_ALL[3])}.",
    "Napacchājātapaccayā nava, naāsevanapaccayā nava.":
        (f"{cap(S.cond_abl('pacchājāta', True))} có {C.CASES.format(n=S.NUMW['nava'])}, "
         f"{S.cond_abl('āsevana', True)} có {C.CASES.format(n=S.NUMW['nava'])}."),
    "nahetumūlakaṃ natthi": f"không có {A.chain_from('hetu', True)}",
    "sabbattha nava, saṃkhittaṃ": f"{A.SABBATTHA_EKAM.replace('một', 'chín')}, {SAMKH}",
    "vipākaṃ natthi": f"không có {S.cond_name('vipāka')}",
    ("Evaṃ itare dve gaṇanāpi sahajātavārampi paccayavārampi nissayavārampi saṃsaṭṭhavārampi sampayuttavārampi "
     "paripuṇṇaṃ paṭiccasadisā."):
        (f"Như vậy, cả hai {GANANA} còn lại, {join_and(VARA_ALL)} đều {PARIPUNNA}, "   # «và» (= 3-02 / 2-08)
         f"{SIMILAR.format(x=PATICCA_VARA)}."),
    ("Evaṃ paṭiccavāropi sahajātavāropi paccayavāropi nissayavāropi saṃsaṭṭhavāropi sampayuttavāropi yathā "
     "āsavadukaṃ evaṃ kātabbaṃ, ninnānaṃ."):
        (f"Như vậy, cả {join_and([PATICCA_VARA] + VARA_ALL)} đều {KATABBA} như "          # «và» (= 3-02 / 2-08)
         f"{DUKA_REF['āsava']}, {NINNANA}."),
    "Yathā cūḷantaraduke lokiyadukaṃ evaṃ kātabbaṃ ninnānākaraṇaṃ.":
        f"Như {DUKA_REF['lokiya']} {CULA}, {KATABBA} như vậy, {NINNANA}.",
    "Yathā cūḷantaraduke lokiyadukaṃ evaṃ vitthāretabbaṃ ninnānākaraṇaṃ, saṃkhittaṃ.":
        f"Như {DUKA_REF['lokiya']} {CULA}, {C.VERB_EVAM['vitthāretabbaṃ']}, {NINNANA}, {SAMKH}.",
    # Pañhāvāro
    "tīṇi": C.CASES.format(n=S.NUMW["tīṇi"]),
    "evaṃ vitthāretabbaṃ": C.VERB_EVAM["vitthāretabbaṃ"],
    "evaṃ sabbaṃ vitthāretabbaṃ": f"tất cả {C.VERB_EVAM['vitthāretabbaṃ']}",
    "Idha assādanā natthi": "Ở đây không có sự thỏa thích",                    # assādeti «thỏa thích» (B)
    "dutiyagamanaṃ": Q.SECOND_PASS,                                              # 3-01 «hướng đi thứ hai»
    "vatthu ca dassetabbaṃ": f"cả {VAT} cũng nên được chỉ ra",
    "tīṇi ārammaṇasadisā, garukārammaṇā kātabbā":
        f"ba trường hợp, {SIMILAR.format(x=S.cond_name('ārammaṇa'))}, {KATABBA} thành {GARUKA}",
    "tīṇi, garukārammaṇā": f"ba trường hợp, {GARUKA}",
    "ārammaṇasadisā, garukārammaṇā": f"{SIMILAR.format(x=S.cond_name('ārammaṇa'))}, {GARUKA}",
    "ārammaṇasadisāyeva, purimā purimāti kātabbā.":
        f"{Q.EXACTLY.format(x=S.cond_name('ārammaṇa'))}, {KATABBA} thành: trước, trước nữa.",
    "ārammaṇasadisaṃyeva, vibhajanā natthi… tīṇi. Upanissayaṃ sabbaṃ kātabbaṃ":
        (f"{Q.EXACTLY.format(x=S.cond_name('ārammaṇa'))}, không có sự phân tích… ba trường hợp. "
         f"{cap(S.cond_name('upanissaya'))} {KATABBA} toàn bộ"),
    "anulomapadā paripuṇṇā": f"{ANULOMA_PADA} đều {PARIPUNNA}",
    "anulomapadāni gaṇitabbāni": f"{ANULOMA_PADA} nên được đếm",
    "āvajjanāpi vuṭṭhānampi natthi": f"không có cả {B.AVAJJANA} lẫn {B.VUTTHANA}",   # = 3-01 «Không có cả … lẫn …»
    "Pucchitabbaṃ mūlaṃ": f"{cap(Q.MULA)} {Q.PUCCHITABBA}",                      # = 3-01 «Mūlaṃ pucchitabbaṃ»
    "saṃkhittaṃ. Vitthāretabbaṃ": f"{SAMKH}. Nên được trình bày chi tiết",
    "saṃkhittaṃ, vitthāretabbaṃ": f"{SAMKH}, nên được trình bày chi tiết",
    ("Pañhāvāre hetupaccayepi ārammaṇapaccayepi lokuttaraṃ na kātabbaṃ, sekhā gotrabhuṃ paccavekkhanti, "
     "vodānaṃ paccavekkhantīti kātabbā. Adhipatipaccayampi sabbaṃ jānitvā kātabbaṃ."):
        (f"Trong {low(S.SECTION['Pañhāvāro'])}, cả ở {S.cond_name('hetu')} lẫn ở {S.cond_name('ārammaṇa')}, "
         f"{NO_GOT.format(x=LOKUTTARA)}, {KATABBA} thành: {B.SEKKHA} quán xét {B.GOTRABHU}, quán xét "
         f"{B.VODANA}. Cả {S.cond_name('adhipati')} cũng {KATABBA} toàn bộ sau khi đã hiểu rõ."),
    ("Āsavadukepi anantaraṃ iminā sadisaṃ kātabbaṃ. Āvajjanāpi vuṭṭhānampi evaṃ samuddiṭṭhaṃ saṃkhittaṃ. "
     "Sabbaṃ paripuṇṇaṃ. Āsavadukasadisaṃ kātabbaṃ, ninnānaṃ."):
        (f"Trong {DUKA_REF['āsava']}, {S.cond_name('anantara')} cũng {KATABBA} {SIMILAR.format(x='phần này')}. "
         f"Cả {B.AVAJJANA} lẫn {B.VUTTHANA} đều được nêu ra như vậy, {SAMKH}. Tất cả đều {PARIPUNNA}. "
         f"{cap(KATABBA)} {SIMILAR.format(x=DUKA_REF['āsava'])}, {NINNANA}."),
}
Q.NOTE_01.update(NOTE_03)

# ================================================================ headings
DUKA_X = {   # pair headings (coordinator rule; = 4-17 / 5-04 DUKA_X): «là N» member -> bare noun, else «những gì …»
    "Āsava": W, "Sāsava": "những gì " + MEM["sāsava"], "Āsavasampayutta": "những gì " + MEM["āsavasampayutta"],
    "Āsavasāsava": "những gì " + MEM["zas"], "Āsavaāsavasampayutta": "những gì " + MEM["zaa"],
    "Āsavavippayuttasāsava": "những gì " + MEM["zvs"],
}
HEAD_03 = {
    "*Vipākāhārapaccayā*": "*" + join_and([cap(S.cond_name("vipāka")), S.cond_name("āhāra")]) + "*",
}


def heading(t, pan):
    if t in HEAD_03:
        return HEAD_03[t]
    m = re.fullmatch(r"(?P<x>\S+)dukaṃ", t)
    if m and m["x"] in DUKA_X:
        return S.DUKA_NAME.format(x=DUKA_X[m["x"]])
    return Q.heading(t, pan)


CLOSE = Q.CLOSE                                  # «{x} đã hoàn tất.» (= 3-06 / 3-01)
EXACT_03 = {}
for _x in DUKA_X:
    EXACT_03[f"{_x}dukaṃ niṭṭhitaṃ."] = CLOSE.format(x=S.DUKA_NAME.format(x=DUKA_X[_x]))
EXACT_03["Āsavagocchakaṃ niṭṭhitaṃ."] = CLOSE.format(x=S.translate_heading_text("Āsavagocchakaṃ"))

# ================================================================ slips (rendered as meant; listed in the notes)
SLIPS = [
    ("( sabbattha nava", "(sabbattha nava"),       # ^7-26-118 spacing
    ("natthi )", "natthi)"),                       # ^7-26-91 spacing
    ("yāva āsaññasattā", "yāva asaññasattā"),      # ^7-26-56 spelling
    ("pakatūpanissayo …pe…", "pakatūpanissayo…pe…"),   # ^7-26-88 spacing
    ("paccayena paccayo …", "paccayena paccayo…"),     # ^7-26-122 spacing
    ("paṭisandhikkhaṇe …pe…", "paṭisandhikkhaṇe…pe…"),  # ^7-26-131 spacing
]


def normalize(t, pan):
    for a, b in SLIPS:
        t = t.replace(a, b)
    t = re.sub(r"(?<=\S) +(…)", r"\1", t)          # no space before «…» (= A / B / 3-01)
    t = P.normalize(t)
    return t if pan else tokenize(t)


EXACT_LINE = {}


def _line_793(t):
    """^7-26-122 line 6: a chain of ablatives with notes in the Pañhāvāra («Adhipatipaccayā… (…) anantarapaccayā…»)"""
    t = low(t).replace(".) Samanantarapaccayā", ".) samanantarapaccayā")   # capitals restored below
    out = cap(Q.mixed(t))
    return re.sub(r"(\.\) )(\S)", lambda m: m[1] + m[2].upper(), out)


# ================================================================ line driver (= 3-01's)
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
                if t in EXACT_03:
                    vi = EXACT_03[t]
                elif nt in EXACT_LINE:
                    vi = EXACT_LINE[nt]
                elif pan and nt.startswith("Adhipatipaccayā… ("):
                    vi = _line_793(nt)
                elif not pan:
                    vi = Q.vara_any(nt, name).replace(",…", "…")
                elif mode == "vib":
                    vi = Q.vib_any(nt)
                else:
                    vi = Q.count_any(nt)
            out.append(h + P.close_open_ca(open_paccaya(vi)) + sid)
        except (ValueError, KeyError, IndexError, TypeError, AttributeError) as e:
            if not debug:
                raise
            errs.append((i, f"{type(e).__name__}: {str(e)[:300]}"))
            out.append("ERR")
    return out, errs


def open_paccaya(vi):
    """«dve khandhe ca…pe…» in the Paccayavāra: the one «…» of the Pāli stays after «và»; the end of the relation
    word «làm điều kiện» follows without a second «…» (2-04 OPEN_CA gave «và… làm điều kiện…», one «…» too many);
    a comma or the full stop of the Pāli «…pe….» closes it"""
    def rep(m):
        nxt = m.string[m.end():]
        return "… làm điều kiện" + ("." if not nxt or re.match(r" \(\d", nxt) else ",")
    return re.sub(re.escape(P.OPEN_CA) + r" làm điều kiện…", rep, vi)


# ================================================================ checks
CROSS_BOOK = [(x, 1) for x in PI1_STRINGS] + [
    ("ô nhiễm dục lạc, ô nhiễm hiện hữu, ô nhiễm quan điểm, ô nhiễm vô minh", 1), ("có nỗi buồn đi kèm", 1),
    ("Nhóm về ô nhiễm", 1), ("Bộ đôi về thế gian", 2), ("Bộ đôi xen giữa nhỏ", 1),
]


def check_cross_book():
    texts = {b: "\n".join(p.read_text(encoding="utf-8") for p in sorted(S.RAILS_DIR[b].glob("*.md")))
             for b in {b for _, b in CROSS_BOOK}}
    missing = [(s, b) for s, b in CROSS_BOOK if s not in texts[b]]
    for s, b in missing:
        print(f"CROSS-BOOK MISSING in pi-{b}: {s}")
    assert not missing
    print(f"3-03 cross-book asserts: {len(CROSS_BOOK)} strings found")


MODELS = Q.MODELS + ("3-01-hetugocchaka.md",)


def check_model(pali, out_lines):
    """identical Pāli lines (IDs aside) in finished chapters must have identical Vietnamese (= 2-04 / 3-01 check)"""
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
        print(f"MODEL DIFF line {i} ({n}):\n  model: {a}\n  3-03:  {b}")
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
                or re.search(r"\bz(?:as|sn|aa|an|vs|va)", v)):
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
