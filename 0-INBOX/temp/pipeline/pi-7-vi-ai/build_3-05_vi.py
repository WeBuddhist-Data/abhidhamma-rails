# -*- coding: utf-8 -*-
"""pi-7 (Paṭṭhāna) Vietnamese zero-shot: chapter 3-05-ganthagocchaka (Ganthagocchakaṃ, the six pairs of the knot
cluster: Gantha-, Ganthaniya-, Ganthasampayutta-, Ganthaganthaniya-, Ganthaganthasampayutta-,
Ganthavippayuttaganthaniyadukaṃ).

Every repeated frame comes from the frame setters and the finished group chapter 3-01 (imported, extended in memory
only; no other file is edited):
    family A / B / C, 1-03, 1-05, 2-04   (through build_3-01_vi)
    3-01      build_3-01_vi    the group-chapter layer: line helpers (vara_any, vib_any, count_any, count_runs,
                               mixed), notes ((cakkaṃ) «(vòng xoay)», Mūlaṃ kātabbaṃ / pucchitabbaṃ, yāva
                               asaññasattā …), prose clauses, the pronoun of «sampayuttakānaṃ …» («nó» / «chúng»)
    3-03      build_3-03_vi    the model group chapter (imported): member templates, clause / prose extensions,
                               notes between distribution items, open «ca» in the Paccayavāra, the notes shared
                               with this chapter (garukārammaṇā «các đối tượng được trân trọng», lokuttaraṃ «phần
                               vượt thế gian», «Như bộ đôi về thế gian trong bộ đôi xen giữa nhỏ, …» …)
What is new here: the members of the six gantha pairs (pi-1 matrix ^1-M2-26 … ^1-M2-31, ^1-1154 / ^1-1155; = 5-04),
the knots (pi-1 ^1-1140), the lobha / paṭigha phrases of the ganthasampayutta pair (pi-1 ^1-1493), the pair headings
(coordinator rule; = 5-04 DUKA_X) and the notes of this chapter (all in notes-3-05.md).

    python -I -X utf8 -B build_3-05_vi.py           writes AI_translation/vietnamese/…zeroshot…/3-05-ganthagocchaka.md
    python -I -X utf8 -B build_3-05_vi.py --debug   prints the lines no rule covers (writes nothing)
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
R = importlib.import_module("build_3-03_vi")      # 3-03 (the model group chapter; imports and extends 3-01)
Q = R.Q                                           # 3-01 (imports and extends 2-04, 1-03, 1-05, C, A, B)
P = Q.P
T3, E, C, A, S, B = P.T3, P.E, P.C, P.A, P.S, P.B
cap, low, join_and = S.cap, S.low, S.join_and

NAME = "3-05-ganthagocchaka.md"
PALI = S.PALI_DIR / NAME
OUT = S.OUT_DIR / NAME
K, MB, VAT = S.KHANDHA, S.MAHABHUTA, S.VATTHU
MOHA, MOHA_Q, VU = P.MOHA, P.MOHA_Q, P.VU

# ================================================================ the six pairs (pi-1; = 5-04)
W = "nút thắt"                                              # gantha (pi-1 core term)
MEM = {   # key -> pi-1 wording after «Các hiện tượng » (internal tokens zg… for the multi-word members)
    "gantha": "là nút thắt", "nogantha": "không phải là nút thắt",                          # ^1-M2-26
    "ganthaniya": "là đối tượng của nút thắt", "aganthaniya": "không phải là đối tượng của nút thắt",   # ^1-M2-27
    "ganthasampayutta": "gắn liền với nút thắt", "ganthavippayutta": "không gắn liền với nút thắt",   # ^1-M2-28
    "zgg": "vừa là nút thắt vừa là đối tượng của nút thắt",                                # ^1-M2-29 (a)
    "zgn": "là đối tượng của nút thắt nhưng không phải là nút thắt",                       # ^1-M2-29 (b)
    "zgs": "vừa là nút thắt vừa gắn liền với nút thắt",                                    # ^1-M2-30 (a)
    "zgp": "gắn liền với nút thắt nhưng không phải là nút thắt",                           # ^1-M2-30 (b)
    "zgv": "không gắn liền với nút thắt nhưng là đối tượng của nút thắt",                  # pi-1 ^1-1154
    "zgw": "không gắn liền với nút thắt và không phải là đối tượng của nút thắt",          # pi-1 ^1-1155
}
PI1_STRINGS = [f"Các hiện tượng {MEM[k]}." for k in ("gantha", "nogantha", "ganthaniya", "aganthaniya",
                                                      "ganthasampayutta", "ganthavippayutta", "zgg", "zgn", "zgs",
                                                      "zgp")] + [
    f"những hiện tượng này {MEM['zgv']}", f"những hiện tượng này {MEM['zgw']}"]

# the knots (pi-1 ^1-1140 «nút thắt của thân bằng sự thèm muốn, …»)
ABHIJJHA = "nút thắt của thân bằng sự thèm muốn"
SILABBATA = "nút thắt của thân bằng sự hiểu sai lệch về giới hạnh và nghi thức"
IDAMSACCA = "nút thắt của thân bằng sự cố chấp rằng chỉ điều này là sự thật"
GANTHA_PL = "các " + W                                      # ganthā / ganthe / ganthānaṃ «các nút thắt»
# the ganthasampayutta pair (pi-1 ^1-1493)
LOBHA = Q.ROOTS["lobh"]                                     # lobha «tham lam» (core term; = 3-01)
PATIGHA = "ác cảm"                                          # paṭigha (pi-1 ^1-1493 «sự ác cảm»; bare as 3-04)
DGV = "không gắn liền với sự mắc kẹt trong các quan điểm"   # diṭṭhigatavippayutta (pi-1 ^1-1493 / ^1-402)
DGVL = f"có sự tham lam đi kèm, {DGV}"                      # diṭṭhigatavippayuttalobhasahagata (pi-1 ^1-1493)
DOM = "có nỗi buồn đi kèm"                                  # domanassasahagata (pi-1 ^1-1493; = 3-03)
LOBHA_D = f"{LOBHA} {DGV}"                                  # diṭṭhigatavippayutto lobho
PATIGHA_D = f"{PATIGHA} {DOM}"                              # domanassasahagataṃ paṭighaṃ
KL = f"các {K} {DGVL} và {LOBHA}"                           # diṭṭhigatavippayuttalobhasahagatā khandhā ca lobho ca
KP = f"các {K} {DOM} và {PATIGHA}"                          # domanassasahagatā khandhā ca paṭighañca
KLP = f"{KL}, {KP}"                                         # … ca lobho ca domanassasahagatā khandhā ca paṭighañca

ACC_F = {"gantha": ("ganthaṃ", "ganthañca"), "nogantha": ("noganthaṃ", "noganthañca"),
         "ganthaniya": ("ganthaniyaṃ", "ganthaniyañca"), "aganthaniya": ("aganthaniyaṃ", "aganthaniyañca"),
         "ganthasampayutta": ("ganthasampayuttaṃ", "ganthasampayuttañca"),
         "ganthavippayutta": ("ganthavippayuttaṃ", "ganthavippayuttañca"),
         "zgg": ("zggaṃ",), "zgn": ("zgnaṃ",), "zgs": ("zgsaṃ",), "zgp": ("zgpaṃ",),
         "zgv": ("zgvaṃ",), "zgw": ("zgwaṃ",)}
NOM_F = {"gantha": "gantho", "nogantha": "nogantho", "ganthaniya": "ganthaniyo", "aganthaniya": "aganthaniyo",
         "ganthasampayutta": "ganthasampayutto", "ganthavippayutta": "ganthavippayutto", "zgg": "zggo",
         "zgn": "zgno", "zgs": "zgso", "zgp": "zgpo", "zgv": "zgvo", "zgw": "zgwo"}
TOKENS = [   # Paṭicca-family lines only (longest first)
    (r"ganthasampayuttañceva no ca ganthañca", "zgpaṃ ca"), (r"ganthasampayuttañceva no ca ganthaṃ", "zgpaṃ"),
    (r"ganthasampayutte ceva no ca ganthe", "zgpe"),
    (r"ganthañceva ganthaniyañca", "zggaṃ"), (r"ganthañceva ganthasampayuttañca", "zgsaṃ ca"),
    (r"gantho ceva ganthaniyo ca", "zggo"), (r"ganthaniyo ceva no ca gantho", "zgno"),
    (r"gantho ceva ganthasampayutto ca", "zgso"), (r"ganthasampayutto ceva no ca gantho", "zgpo"),
    (r"ganthavippayuttaganthaniyaṃ", "zgvaṃ"), (r"ganthavippayuttaganthaniyo", "zgvo"),
    (r"ganthavippayuttaṃ ganthaniyaṃ", "zgvaṃ"),
]
TOKEN_RE = [(re.compile(r"(?<![^\s(–,;…])" + p + r"(?=[\s,.;…)]|$)", re.I), t) for p, t in TOKENS]


def tokenize(t):
    for rx, tok in TOKEN_RE:
        t = rx.sub(lambda m, tok=tok: cap(tok) if m[0][0].isupper() else tok, t)
    t = re.sub(r"(?i)(zgsaṃ) ca dhammaṃ", r"\1 dhammaṃ", t)           # «ganthañceva ganthasampayuttañca dhammaṃ»
    return t


S.CAT.update(MEM)
for _k, _forms in ACC_F.items():
    for _f in _forms:
        S.ACC[_f] = _k
for _k, _f in NOM_F.items():
    S.NOM[_f] = _k

SAMP_PL = Q.SAMP_PL                                          # «các khối gắn liền với chúng» (3-01)
SAMP_SG = Q.SAMP_SG                                          # «các khối gắn liền với nó»
SAMP_W = f"các {K} {MEM['ganthasampayutta']}"                # ganthasampayuttakā khandhā

# ================================================================ Paṭicca-family tables (family A, in memory)
_q = A.X_ADJ
for _k in ("nogantha", "ganthaniya", "aganthaniya", "ganthasampayutta", "ganthavippayutta"):
    _q[_k[:-1] + "aṃ"] = MEM[_k]
    _q[_k[:-1] + "e"] = MEM[_k]
    _q[f"ahetukaṃ {_k[:-1]}aṃ"] = f"{P.AHETUKA}, {MEM[_k]}"   # two qualifiers: comma (= 1-04 / 2-04 / 3-01 / 3-03)
_q.update({"zgpaṃ": MEM["zgp"], "zgpe": MEM["zgp"], "zgvaṃ": MEM["zgv"],
           "diṭṭhigatavippayuttalobhasahagataṃ": DGVL, "diṭṭhigatavippayuttalobhasahagate": DGVL,
           "diṭṭhigatavippayuttaṃ lobhasahagataṃ": DGVL,     # ^7-28-63 two words (same members; reported)
           "domanassasahagataṃ": DOM, "domanassasahagate": DOM})
P.X_FULL.update({
    "sīlabbataparāmāsaṃ kāyaganthaṃ": SILABBATA, "sīlabbataparāmāsakāyaganthaṃ": SILABBATA,
    "abhijjhākāyaganthaṃ": ABHIJJHA, "idaṃsaccābhinivesaṃ kāyaganthaṃ": IDAMSACCA,
    "idaṃsaccābhinivesakāyaganthaṃ": IDAMSACCA,
    "arūpe idaṃsaccābhinivesaṃ kāyaganthaṃ": f"{IDAMSACCA} {A.ARUPE}",
    "ganthaṃ": W, "ganthe": GANTHA_PL,
    "diṭṭhigatavippayuttaṃ lobhaṃ": LOBHA_D, "lobhaṃ": LOBHA, "paṭighaṃ": PATIGHA,
})
A.Y_NP.update({
    "abhijjhākāyagantho": ABHIJJHA, "abhijjhākāyagantho ca": ABHIJJHA,
    "sīlabbataparāmāso kāyagantho": SILABBATA, "idaṃsaccābhiniveso kāyagantho": IDAMSACCA,
    "idaṃsaccābhinivesakāyagantho": IDAMSACCA,
    "ganthā": GANTHA_PL, "ganthā ca": GANTHA_PL, "gantho": W,
    "ganthasampayuttakā khandhā": SAMP_W,
    "noganthā khandhā": f"các {K} {MEM['nogantha']}",
    "ahetukā noganthā khandhā": f"các {K} {P.AHETUKA}, {MEM['nogantha']}",
    "ganthavippayuttā khandhā": f"các {K} {MEM['ganthavippayutta']}",
    "ahetukā ganthavippayuttā khandhā": f"các {K} {P.AHETUKA}, {MEM['ganthavippayutta']}",
    "lobho": LOBHA, "lobho ca": LOBHA, "paṭighaṃ": PATIGHA, "paṭighañca": PATIGHA,
    "diṭṭhigatavippayuttalobhasahagatā khandhā ca lobho ca": KL,
    "domanassasahagatā khandhā ca paṭighañca": KP,
})


# ================================================================ Pañhāvāra tables (family B, in memory)
CATF = {   # key: (nominative, dative) Pāli of the category noun
    "gantha": ("gantho dhammo", "ganthassa dhammassa"), "nogantha": ("nogantho dhammo", "noganthassa dhammassa"),
    "ganthasampayutta": ("ganthasampayutto dhammo", "ganthasampayuttassa dhammassa"),
    "ganthavippayutta": ("ganthavippayutto dhammo", "ganthavippayuttassa dhammassa"),
    "zgg": ("gantho ceva ganthaniyo ca dhammo", "ganthassa ceva ganthaniyassa ca dhammassa"),
    "zgn": ("ganthaniyo ceva no ca gantho dhammo", "ganthaniyassa ceva no ca ganthassa dhammassa"),
    "zgs": ("gantho ceva ganthasampayutto ca dhammo", "ganthassa ceva ganthasampayuttassa ca dhammassa"),
    "zgp": ("ganthasampayutto ceva no ca gantho dhammo", "ganthasampayuttassa ceva no ca ganthassa dhammassa"),
}
for _k, (_n, _d) in CATF.items():
    B.nom(_n, S.CAT_NOUN.format(a=MEM[_k]), True)
    B.dat(_d, S.CAT_NOUN.format(a=MEM[_k]))
B.dat("ganthaniyassa ceva no ca ganthassa ca dhammassa", S.CAT_NOUN.format(a=MEM["zgn"]))   # ^7-28-105 stray «ca»
for _n, _d, _ks in (("gantho ca nogantho ca dhammā", "ganthassa ca noganthassa ca dhammassa", ("gantha", "nogantha")),
                    ("ganthasampayutto ca ganthavippayutto ca dhammā",
                     "ganthasampayuttassa ca ganthavippayuttassa ca dhammassa",
                     ("ganthasampayutta", "ganthavippayutta")),
                    ("gantho ceva ganthaniyo ca ganthaniyo ceva no ca gantho ca dhammā",
                     "ganthassa ceva ganthaniyassa ca ganthaniyassa ceva no ca ganthassa ca dhammassa", ("zgg", "zgn")),
                    ("gantho ceva ganthasampayutto ca ganthasampayutto ceva no ca gantho ca dhammā",
                     "ganthassa ceva ganthasampayuttassa ca ganthasampayuttassa ceva no ca ganthassa ca dhammassa",
                     ("zgs", "zgp"))):
    B.nom(_n, S.cats_vi(list(_ks)))
    B.dat(_d, S.cats_vi(list(_ks)))

END = {"npl": "ā", "nsg": "o", "dpl": "ānaṃ", "dsg": "assa", "apl": "e"}


def form(tpl, case):
    s = tpl.replace("{E}", END[case])
    return s.replace("ānaṃ ceva", "ānañceva")                # = 3-03 form()


MEMBER_TPL = [   # (template, Vietnamese member) (= 3-03 MEMBER_TPL)
    ("noganth{E}", MEM["nogantha"]),
    ("ganthasampayutt{E}", MEM["ganthasampayutta"]), ("ganthasampayuttak{E}", MEM["ganthasampayutta"]),
    ("ganthavippayutt{E}", MEM["ganthavippayutta"]),
    ("ganthaniy{E} ceva no ca ganth{E}", MEM["zgn"]), ("ganthasampayutt{E} ceva no ca ganth{E}", MEM["zgp"]),
    ("diṭṭhigatavippayuttalobhasahagat{E}", DGVL), ("domanassasahagat{E}", DOM),
]
for _t, _v in MEMBER_TPL:
    npl, nsg, dpl, dsg, apl = (form(_t, c) for c in ("npl", "nsg", "dpl", "dsg", "apl"))
    for _n, _vi, _sg in ((f"{npl} khandhā", f"các {K} {_v}", False), (f"{npl} hetū", f"các gốc rễ {_v}", False),
                         (f"{nsg} hetu", f"gốc rễ {_v}", True),
                         (f"{npl} cetanā", A.CETANA.format(a=_v), True),
                         (f"{npl} āhārā", f"các dưỡng chất {_v}", False),
                         (f"{npl} indriyā", f"các năng lực {_v}", False),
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
    B.NOMY[f"{nsg} rāgo"] = f"{B.KILESA_W['rāg']} {_v}"                      # = 2-04 «sự tham đắm …»
    B.SAMANGI_C[_t.replace("{E}", "a")] = _v
    Q.SAMANGI_X[_t.replace("{E}", "a")] = _v
B.nom("noganthādhipati", f"yếu tố chủ đạo {MEM['nogantha']}", True)
# the knots themselves («các nút thắt»; = 3-01's «các gốc rễ», 3-03's «các ô nhiễm»)
for _n, _v, _sg in (("ganthā", GANTHA_PL, False), ("gantho", W, True),
                    ("purimā purimā ganthā", f"{GANTHA_PL} trước, trước nữa", False),
                    ("ganthā hetū", f"các gốc rễ {MEM['gantha']}", False),
                    ("noganthā hetū", f"các gốc rễ {MEM['nogantha']}", False),
                    ("ganthā ca noganthā ca hetū", f"các gốc rễ {MEM['gantha']} và {MEM['nogantha']}", False),
                    ("ganthā ceva ganthasampayuttā ca hetū", f"các gốc rễ {MEM['zgs']}", False),
                    ("ganthasampayuttā ceva no ca ganthā hetū", f"các gốc rễ {MEM['zgp']}", False),
                    ("ganthā ceva ganthasampayuttā ca ganthasampayuttā ceva no ca ganthā ca hetū",
                     f"các gốc rễ {MEM['zgs']} và {MEM['zgp']}", False),
                    ("ganthā ca sampayuttakā ca khandhā", f"{GANTHA_PL} và {SAMP_PL}", False),
                    ("ganthā ca vatthu ca", f"{GANTHA_PL} và {VAT}", False),
                    ("ganthā ca mahābhūtā ca", f"{GANTHA_PL} và các {MB}", False),
                    ("ganthā ca kabaḷīkāro āhāro ca", f"{GANTHA_PL} và thức ăn trong vai trò dưỡng chất", False),
                    ("ganthā ca rūpajīvitindriyañca", f"{GANTHA_PL} và năng lực sống thuộc vật chất", False),
                    ("nogantho eko khandho ca gantho ca", f"một {K} {MEM['nogantha']} và {W}", False),
                    ("nogantho eko khandho ca sīlabbataparāmāso kāyagantho ca",
                     f"một {K} {MEM['nogantha']} và {SILABBATA}", False),
                    ("sīlabbataparāmāso kāyagantho ca sampayuttakā ca khandhā", f"{SILABBATA} và {SAMP_SG}", False),
                    ("sīlabbataparāmāso kāyagantho ca vatthu ca", f"{SILABBATA} và {VAT}", False),
                    # the ganthasampayutta pair (pi-1 ^1-1493)
                    ("lobho", LOBHA, True), ("paṭighaṃ", PATIGHA, True),
                    ("diṭṭhigatavippayutto lobho", LOBHA_D, True),
                    ("domanassasahagataṃ paṭighaṃ", PATIGHA_D, True),
                    ("purimo purimo diṭṭhigatavippayutto lobho", f"{LOBHA_D} trước, trước nữa", True),
                    ("purimaṃ purimaṃ paṭighaṃ", f"{PATIGHA} trước, trước nữa", True),
                    ("diṭṭhigatavippayuttalobhasahagato hetu ca lobho ca", f"gốc rễ {DGVL} và {LOBHA}", False),
                    ("domanassasahagato hetu ca paṭighañca", f"gốc rễ {DOM} và {PATIGHA}", False),
                    ("diṭṭhigatavippayuttalobhasahagatā khandhā ca lobho ca", KL, False),
                    ("domanassasahagatā khandhā ca paṭighañca", KP, False),
                    ("diṭṭhigatavippayuttalobhasahagatā khandhā ca lobho ca domanassasahagatā khandhā ca paṭighañca",
                     KLP, False),
                    ("purimā purimā diṭṭhigatavippayuttalobhasahagatā khandhā ca lobho ca", f"{KL} trước, trước nữa",
                     False),
                    ("purimā purimā domanassasahagatā khandhā ca paṭighañca", f"{KP} trước, trước nữa", False),
                    ("pacchājātā diṭṭhigatavippayuttalobhasahagatā khandhā ca lobho ca domanassasahagatā khandhā ca "
                     "paṭighañca", f"{KLP} sinh ra sau", False),
                    ("diṭṭhigatavippayuttalobhasahagatā khandhā ca vatthu ca", f"các {K} {DGVL} và {VAT}", False),
                    ("domanassasahagatā khandhā ca vatthu ca", f"các {K} {DOM} và {VAT}", False),
                    ("diṭṭhigatavippayuttalobhasahagato eko khandho ca lobho ca", f"một {K} {DGVL} và {LOBHA}",
                     False),
                    ("domanassasahagato eko khandho ca paṭighañca", f"một {K} {DOM} và {PATIGHA}", False),
                    ("diṭṭhigatavippayuttalobhasahagato eko khandho ca vatthu ca", f"một {K} {DGVL} và {VAT}", False),
                    ("domanassasahagato eko khandho ca vatthu ca", f"một {K} {DOM} và {VAT}", False),
                    ("ganthasampayutto eko khandho ca vatthu ca", f"một {K} {MEM['ganthasampayutta']} và {VAT}", False),
                    ("ganthasampayuttā khandhā ca mahābhūtā ca", f"{SAMP_W} và các {MB}", False)):
    B.nom(_n, _v, _sg)
for _n, _v in (("ganthānaṃ", GANTHA_PL), ("ganthānañca", GANTHA_PL),
               ("pacchimānaṃ pacchimānaṃ ganthānaṃ", f"{GANTHA_PL} sau, sau nữa"),
               ("sampayuttakānaṃ ganthānaṃ", f"{GANTHA_PL} gắn liền với {Q.PRON}"),
               ("ganthasampayuttakānañca khandhānaṃ", SAMP_W),
               ("abhijjhākāyaganthassa", ABHIJJHA), ("abhijjhākāyaganthassa ca", ABHIJJHA),
               ("lobhassa", LOBHA), ("lobhassa ca", LOBHA), ("paṭighassa", PATIGHA), ("paṭighassa ca", PATIGHA),
               ("diṭṭhigatavippayuttassa lobhassa", LOBHA_D), ("diṭṭhigatavippayuttassa lobhassa ca", LOBHA_D),
               ("diṭṭhigatavippayuttalobhassa ca", LOBHA_D),                 # ^7-28-84 one word (as written)
               ("pacchimassa pacchimassa diṭṭhigatavippayuttassa lobhassa", f"{LOBHA_D} sau, sau nữa"),
               ("pacchimassa pacchimassa paṭighassa", f"{PATIGHA} sau, sau nữa"),
               ("pacchimassa pacchimassa lobhassa", f"{LOBHA} sau, sau nữa")):
    B.dat(_n, _v)
B.ACC.update({
    "ganthe": GANTHA_PL,
    "ganthavippayutte khandhe ca lobhañca paṭighañca": f"các {K} {MEM['ganthavippayutta']}, {LOBHA} và {PATIGHA}",
    "vatthuṃ ganthavippayutte khandhe ca lobhañca paṭighañca":
        f"{VAT}, các {K} {MEM['ganthavippayutta']}, {LOBHA} và {PATIGHA}",
    "ganthavippayutte khandhe ca lobhañca": f"các {K} {MEM['ganthavippayutta']} và {LOBHA}",
    "vatthuṃ ganthavippayutte khandhe ca lobhañca": f"{VAT}, các {K} {MEM['ganthavippayutta']} và {LOBHA}",
    "diṭṭhigatavippayuttalobhasahagate khandhe ca lobhañca": KL,
    "diṭṭhigatavippayuttalobhasahagate khandhe ca lobhañca domanassasahagate khandhe ca paṭighañca": KLP,
    "ganthaniye ceva no ca ganthe khandhe": f"các {K} {MEM['zgn']}",
    "vatthuṃ ganthaniye ceva no ca ganthe khandhe": f"{VAT}, các {K} {MEM['zgn']}",
    "ganthasampayutte ceva no ca ganthe khandhe": f"các {K} {MEM['zgp']}",
})
B.NOMY.update({
    "ganthā": GANTHA_PL, "ganthā ca sampayuttakā ca khandhā": f"{GANTHA_PL} và {SAMP_PL}",
    "ganthā ca ganthasampayuttakā ca khandhā": f"{GANTHA_PL} và {SAMP_W}",
    "ganthasampayuttakā khandhā": SAMP_W,
    "ganthaniyā ceva no ca ganthā khandhā": f"các {K} {MEM['zgn']}",
    "ganthasampayuttā ceva no ca ganthā khandhā": f"các {K} {MEM['zgp']}",
    "diṭṭhigatavippayutto lobho": LOBHA_D,
    "diṭṭhigatavippayuttalobhasahagatā khandhā ca lobho ca": KL,
    "diṭṭhigatavippayuttalobhasahagatā khandhā ca lobho ca domanassasahagatā khandhā ca paṭighañca": KLP,
    "domanassasahagatā khandhā ca paṭighañca": KP,
})
B.SAMANGI_C.update({"nogantha": MEM["nogantha"]})
Q.SAMANGI_X.update({"nogantha": MEM["nogantha"]})

# clause / prose extensions, cut-short words, count words mid-chain, notes between items: from 3-03 (imported)
P.X_FULL["ganthe ca sampayuttake khandhe ca"] = f"{GANTHA_PL} và {SAMP_PL}"   # ^7-28-3 (harmonise: after a plural «chúng», sample)
P.X_FULL["ahetukaṃ ganthavippayuttaṃ"] = f"một {K} {P.AHETUKA}, {MEM['ganthavippayutta']}"   # cut short: head noun
# «ekaṃ khandhaṃ» of the same frame supplied (= 3-01 «sahetuko…pe…»; reported in the notes)
B.CLAUSE["dānaṃ datvā sīlaṃ"] = f"sau khi bố thí, {B.QUALITIES['sīl']}"   # cut short (= 3-01 DANA_CUT)
B.ADV_PREFIX.append(("phalā vuṭṭhahitvā", "sau khi xuất khỏi thành quả"))   # = B «sau khi xuất khỏi …»
B.CLAUSE_RE[:0] = [
    (r"(?P<x>.+) garuṃ katvā taṃ assādeti abhinandati",          # ^7-28-23 «… garuṃ katvā taṃ assādeti …»
     "lấy {x} làm điều trân trọng mà thỏa thích, vui thích với " + B.ACC["taṃ"]),
    (r"(?P<x>.+) aniccato vipass(?:ati|anti)", "nhìn thấy rõ {x} là vô thường"),   # ^7-28-85 (B SEE_ANICCA, cut)
]
B.LEX_KEYS[:] = sorted(B.LEX, key=len, reverse=True)

# ================================================================ notes
KATABBA, PARIPUNNA, NINNANA, SIMILAR = Q.KATABBA, Q.PARIPUNNA, Q.NINNANA, Q.SIMILAR
PATICCA_VARA, EVAM_G, GANANA, PANHA = Q.PATICCA_VARA, Q.EVAM_G, C.GANANA, Q.PANHA
VARA = {v: low(S.SECTION[v]) for v in ("Paṭiccavāro", "Sahajātavāro", "Paccayavāro", "Nissayavāro",
                                       "Saṃsaṭṭhavāro", "Sampayuttavāro")}
CAKKA = Q.NOTE_01["cakkaṃ"]                                  # «vòng xoay»
SAMKHITTA = A.SAMKHITTA[:-1]                                 # «Đã được tóm lược»
SAMKH = low(SAMKHITTA)
VITTHARETABBA = "nên được trình bày chi tiết"
GANTHA_DUKA = low(S.DUKA_NAME.format(x=W))                   # «bộ đôi về nút thắt»
LOKIYA_DUKA = low(S.DUKA_NAME.format(x="thế gian"))          # pi-2 «Bộ đôi về thế gian» (coordinator rule)
CULA = "trong " + low(S.ANTARADUKA["Cūḷantaradukaṃ"])        # «trong bộ đôi xen giữa nhỏ» (= 3-03)
GARUKA = "các đối tượng được trân trọng"                     # garukārammaṇā (= 3-03)
LOKUTTARA = "phần vượt thế gian"                             # lokuttaraṃ (= 3-03)
ANULOMA_PADA = f"các thuật ngữ của {low(C.MODE['anulomaṃ'])}"   # anulomapadāni (= 3-03)
MATIKA = f"ma trận của {low(C.MODE['anulomaṃ'])}"            # anulomamātikā (= 3-04 / 3-02)
MULA, PUCCHITABBA = Q.MULA, Q.PUCCHITABBA                    # «điểm khởi đầu», «nên được hỏi» (3-01)
UPANISSAYA3 = "ba loại nương tựa mạnh mẽ"                    # tīṇi upanissayā (B labels «nương tựa mạnh mẽ theo …»)
NAPUREJATE = S.count_loc("purejāta", "ekaṃ", True).rsplit(" có ", 1)[0]   # «trường hợp không do điều kiện sinh trước»
VIBHAGA = "sự phân chia"                                     # vibhāgo (new)


def vara_list(keys):
    """«Cả a, b … và z» (the last pair joined by «và»: coordinator, = 3-02 / 2-08 / 3-04)"""
    return join_and([VARA[k] for k in keys])


NOTE_05 = {
    # Paṭicca family
    "Cakkaṃ. Saṃkhittaṃ.": f"{cap(CAKKA)}. {A.SAMKHITTA}",
    "Cakkaṃ": cap(CAKKA),
    "arūpe sīlabbataparāmāso natthi, evaṃ nava pañhā kātabbā":
        f"{A.ARUPE} không có {SILABBATA}, chín {PANHA} {KATABBA} như vậy",
    "saṃkhittaṃ, evaṃ gaṇetabbaṃ": f"{SAMKH}, {EVAM_G}",
    "evaṃ gaṇetabbaṃ, saṃkhittaṃ": f"{EVAM_G}, {SAMKH}",
    "Sahajātavāro paṭiccavārasadiso.": f"{S.SECTION['Sahajātavāro']} {SIMILAR.format(x=PATICCA_VARA)}.",
    "Sahajātavāro paṭiccavārasadiso": f"{S.SECTION['Sahajātavāro']} {SIMILAR.format(x=PATICCA_VARA)}",
    "paṭiccavārasadiso": SIMILAR.format(x=PATICCA_VARA),
    "Nissayavāro paccayavārasadisova. Saṃsaṭṭhavāropi sampayuttavāropi nava pañhā kātabbā, rūpaṃ natthi.":
        (f"{S.SECTION['Nissayavāro']} {Q.EXACTLY.format(x=VARA['Paccayavāro'])}. Ở cả "
         f"{vara_list(('Saṃsaṭṭhavāro', 'Sampayuttavāro'))}, chín {PANHA} {KATABBA}, không có vật chất."),
    "Yathā cūḷantaraduke lokiyadukaṃ evaṃ vibhajitabbaṃ ninnānākaraṇaṃ.":
        f"Như {LOKIYA_DUKA} {CULA}, {P.VIBHAJITABBA} như vậy, {NINNANA}.",
    "yathā cūḷantaraduke lokiyadukaṃ evaṃ vitthāretabbaṃ ninnānākaraṇaṃ":
        f"như {LOKIYA_DUKA} {CULA}, {C.VERB_EVAM['vitthāretabbaṃ']}, {NINNANA}",
    ("napurejāte vibhajantena arūpaṃ paṭhamaṃ kātabbaṃ, rūpaṃ yattha labbhati pacchā kātabbaṃ, paṭighañca arūpe "
     "natthi"):
        (f"khi phân tích ở {NAPUREJATE}, phần phi vật chất {KATABBA} trước, vật chất có ở chỗ nào thì {KATABBA} "
         f"sau, và {A.ARUPE} không có {PATIGHA}"),
    "Sahajātavāropi evaṃ kātabbo.": f"{S.SECTION['Sahajātavāro']} cũng {KATABBA} như vậy.",
    "paṭiccasadisā": SIMILAR.format(x=PATICCA_VARA), "paṭiccasadisaṃ": SIMILAR.format(x=PATICCA_VARA),
    "Nissayavāro paccayavārasadiso.": f"{S.SECTION['Nissayavāro']} {SIMILAR.format(x=VARA['Paccayavāro'])}.",
    "Nissayavāro paccayavārasadiso": f"{S.SECTION['Nissayavāro']} {SIMILAR.format(x=VARA['Paccayavāro'])}",
    "Sampayuttavāro saṃsaṭṭhavārasadiso.":
        f"{S.SECTION['Sampayuttavāro']} {SIMILAR.format(x=VARA['Saṃsaṭṭhavāro'])}.",
    "Sampayuttavāro saṃsaṭṭhavārasadiso":
        f"{S.SECTION['Sampayuttavāro']} {SIMILAR.format(x=VARA['Saṃsaṭṭhavāro'])}",
    ("Paṭiccavārampi sahajātavārampi paccayavārampi nissayavārampi saṃsaṭṭhavārampi sampayuttavārampi "
     "ganthadukasadisaṃ ninnānākaraṇaṃ."):
        (f"Cả {vara_list(('Paṭiccavāro', 'Sahajātavāro', 'Paccayavāro', 'Nissayavāro', 'Saṃsaṭṭhavāro', 'Sampayuttavāro'))}"
         f" đều {SIMILAR.format(x=GANTHA_DUKA)}, {NINNANA}."),
    "cakkaṃ bandhitabbaṃ. Saṃkhittaṃ": f"nên kết thành {CAKKA}. {SAMKHITTA}",       # 3-03 «nên kết thành vòng xoay»
    "Idha nahetupaccayo natthi": f"Ở đây không có {S.cond_neg_name('hetu')}",
    ("Evaṃ itare dve gaṇanāpi sahajātavāropi paccayavāropi nissayavāropi saṃsaṭṭhavāropi sampayuttavāropi "
     "paṭiccavārasadisā."):
        (f"Như vậy, cả hai {GANANA} còn lại, "
         f"{vara_list(('Sahajātavāro', 'Paccayavāro', 'Nissayavāro', 'Saṃsaṭṭhavāro', 'Sampayuttavāro'))} đều "
         f"{SIMILAR.format(x=PATICCA_VARA)}."),
    # Pañhāvāro
    "ārabbha kātabbā": f"{KATABBA} theo cách lấy làm đối tượng",               # 3-04 ārabbhayeva «chỉ …»
    "ārammaṇasadisā, garukārammaṇā kātabbā":
        f"{SIMILAR.format(x=S.cond_name('ārammaṇa'))}, {KATABBA} thành {GARUKA}",   # = 3-03
    "dve āvajjanā kātabbā, paṭhamo natthi": f"hai {B.AVAJJANA} {KATABBA}, không có trường hợp thứ nhất",
    "ekampi vuṭṭhānaṃ kātabbaṃ, majjhe": f"cả một {B.VUTTHANA} cũng {KATABBA}, ở giữa",
    "ārammaṇanayena kātabbā": f"{KATABBA} theo phương pháp của {S.cond_name('ārammaṇa')}",   # = 3-04
    "anulomapadāni paripuṇṇāni kātabbāni": f"{ANULOMA_PADA} {KATABBA} {PARIPUNNA}",
    "Tīsupi mūlā pucchitabbā": f"Ở cả ba, các {MULA} {PUCCHITABBA}",
    "Mūlā pucchitabbā": f"Các {MULA} {PUCCHITABBA}",
    "anantarasadisaṃ, āvajjanāpi vuṭṭhānampi natthi":
        f"{SIMILAR.format(x=S.cond_name('anantara'))}, không có cả {B.AVAJJANA} lẫn {B.VUTTHANA}",   # = 3-03
    "saṃkhittaṃ, vibhajitabbaṃ": f"{SAMKH}, {P.VIBHAJITABBA}",
    "Mūlaṃ pucchitabbaṃ, tīṇipi upanissayā": f"{cap(MULA)} {PUCCHITABBA}, cả {UPANISSAYA3}",
    "Mūlaṃ, tīṇipi upanissayā": f"{cap(MULA)}, cả {UPANISSAYA3}",
    "tīṇi upanissayā": UPANISSAYA3,
    "anulomamātikā vitthāretabbā": f"{MATIKA} {VITTHARETABBA}",
    "evaṃ nava pañhā vitthāretabbā": f"chín {PANHA} {C.VERB_EVAM['vitthāretabbaṃ']}",
    "evaṃ itarepi tīṇi vitthāretabbā": f"ba trường hợp còn lại cũng {C.VERB_EVAM['vitthāretabbaṃ']}",
    "Sabbaṃ vitthāretabbaṃ": f"Tất cả {VITTHARETABBA}",
    ("Ārabbha kātabbā. Imasmiṃ duke lokuttaraṃ natthi, ganthadukasadisaṃ, ninnānākaraṇaṃ. \"Ganthaniya\"nti "
     "niyāmetabbaṃ, magge nava pañhā kātabbā."):
        (f"{cap(KATABBA)} theo cách lấy làm đối tượng. Trong bộ đôi này không có {LOKUTTARA}, "
         f"{SIMILAR.format(x=GANTHA_DUKA)}, {NINNANA}. {cap(Q.NIYAMETABBA.format(x='“đối tượng của nút thắt”'))}, "
         f"ở {S.cond_name('magga')}, chín {PANHA} {KATABBA}."),
    ("Evaṃ itarepi tīṇi pañhā kātabbā ārammaṇasadisaṃyeva. Adhipatiyāpi anantarepi upanissayepi vibhāgo natthi."):
        (f"Ba {PANHA} còn lại cũng {KATABBA} như vậy, {Q.EXACTLY.format(x=S.cond_name('ārammaṇa'))}. Cả ở "
         f"{S.cond_name('adhipati')}, ở {S.cond_name('anantara')} lẫn ở {S.cond_name('upanissaya')} đều không có "
         f"{VIBHAGA}."),
    ("Arūpaṃyeva paccayaṃ, ekekassa tīṇi tīṇi kātabbā. Ārammaṇañca sahajātañca upanissayañca navasupi "
     "parivattetabbaṃ. Evaṃ pañhāvārepi sabbaṃ kātabbaṃ."):
        (f"Chỉ có phần phi vật chất là điều kiện, với mỗi cái, ba, ba trường hợp {KATABBA}. "
         f"{cap(join_and([S.cond_name(x) for x in ('ārammaṇa', 'sahajāta', 'upanissaya')]))} đều nên được hoán đổi "
         f"trong cả chín. Trong {low(S.SECTION['Pañhāvāro'])} cũng vậy, tất cả {KATABBA}."),
}
Q.NOTE_01.update(NOTE_05)

# ================================================================ headings
DUKA_X = {   # pair headings (coordinator rule; = 5-04 DUKA_X): «là N» member -> bare noun, else «những gì …»
    "Gantha": W, "Ganthaniya": "những gì " + MEM["ganthaniya"],
    "Ganthasampayutta": "những gì " + MEM["ganthasampayutta"],
    "Ganthaganthaniya": "những gì " + MEM["zgg"], "Ganthaganthasampayutta": "những gì " + MEM["zgs"],
    "Ganthavippayuttaganthaniya": "những gì " + MEM["zgv"],
}
VARA_HEAD = lambda keys: join_and([S.SECTION[k] if i == 0 else VARA[k] for i, k in enumerate(keys)])   # noqa: E731
HEAD_05 = {
    "4-6. Nissaya-saṃsaṭṭha-sampayuttavāro": "4-6. " + VARA_HEAD(("Nissayavāro", "Saṃsaṭṭhavāro", "Sampayuttavāro")),
    "1-7. Vārasattakaṃ": "1-7. Bộ bảy mục",                     # vārasattaka (new; = «Bộ bốn về điều kiện» pattern)
}
HEAD_05["1-4. Paccayacatukkaṃ"] = "1-4. " + Q.heading("Paccayacatukkaṃ", False)


def heading(t, pan):
    if t in HEAD_05:
        return HEAD_05[t]
    m = re.fullmatch(r"(?P<x>\S+)dukaṃ", t)
    if m and m["x"] in DUKA_X:
        return S.DUKA_NAME.format(x=DUKA_X[m["x"]])
    return Q.heading(t, pan)


CLOSE = Q.CLOSE
EXACT_05 = {}
for _x in DUKA_X:
    EXACT_05[f"{_x}dukaṃ niṭṭhitaṃ."] = CLOSE.format(x=S.DUKA_NAME.format(x=DUKA_X[_x]))
EXACT_05["Ganthagocchakaṃ niṭṭhitaṃ."] = CLOSE.format(x=S.translate_heading_text("Ganthagocchakaṃ"))

# ================================================================ slips (rendered as meant; listed in the notes)
SLIPS = [
    ("paccayo.(3)", "paccayo. (3)"),                       # ^7-28-75 spacing
    ("pakatūpanissayo …pe…", "pakatūpanissayo…pe…"),       # ^7-28-29 / -84 spacing
    ("pubbe suciṇṇāni …pe…", "pubbe suciṇṇāni…pe…"),       # ^7-28-23 spacing
    ("pāṇaṃ hanati …pe…", "pāṇaṃ hanati…pe…"),             # ^7-28-29 spacing
    ("maggapaccayena paccayo …", "maggapaccayena paccayo…"),   # ^7-28-90 spacing
    ("tayo khandhā …pe…", "tayo khandhā…pe…"),             # ^7-28-56 spacing
    ("paññaṃ …", "paññaṃ…"), ("dosassa …", "dosassa…"),     # ^7-28-83 / -84 spacing
]


def normalize(t, pan):
    for a, b in SLIPS:
        t = t.replace(a, b)
    t = re.sub(r"(?<=\S) +(…)", r"\1", t)          # no space before «…» (= A / B / 3-01 / 3-03)
    t = P.normalize(t)
    return t if pan else tokenize(t)


def abl_counts(t):
    """«Naadhipatipaccayā… nava, naanantarapaccayā… tīṇi, …» (2-09 «… do điều kiện gốc rễ… ba trường hợp.»)"""
    body, end = (t[:-1], ".") if t.endswith(".") else (t, "")
    out = []
    for it in body.split(", "):
        m = re.fullmatch(r"(?P<a>\S+paccayā)… (?P<n>\S+)", it)
        out.append(S.parse_abl(m["a"]) + "… " + C.CASES.format(n=S.NUMW[m["n"]]))
    return cap(", ".join(out)) + end


def vara_any(t, name):
    if re.match(r"(?:Na|No)?\S+paccayā… (?:ekaṃ|tīṇi|cha|nava),", t):
        return abl_counts(t)
    if re.match(r"(?:Na|No)?\S+paccayā (?:na|no)?\S+ (?:ekaṃ|tīṇi|cattāri|cha|satta|nava)\b", t):
        return Q.count_runs(t)
    return Q.vara_any(t, name)


EXACT_LINE = {}


def _line_7_28_7(nt):
    """^7-28-7: frame, distribution, note and count items in one line (= 3-01 _exact_lazy)"""
    head, rest = nt.split(" – ", 1)
    dist, counts = rest.split("), ", 1)
    dist, note = dist.split(" (", 1)
    with C.vara("Paṭiccavāro"):
        h = S.FRAME.format(a=C._acc("ganthaṃ"), b=C._nom("gantho"), c=S.cond_abl("purejāta", True))
        return (h + " – " + A.distribution(dist) + " " + A.note("(" + note + ")") + ", "
                + low(Q.count_runs(counts)))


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
                if t in EXACT_05:
                    vi = EXACT_05[t]
                elif nt in EXACT_LINE:
                    vi = EXACT_LINE[nt]
                elif not pan and "(arūpe sīlabbataparāmāso natthi" in nt:
                    vi = _line_7_28_7(nt)
                elif not pan:
                    vi = vara_any(nt, name).replace(",…", "…")
                elif mode == "vib":
                    vi = Q.vib_any(nt)
                else:
                    vi = Q.count_any(nt)
            vi = vi.replace(f"{DGV} và ", f"{DGV}, và ")      # the pi-1 member has its own comma: «…, và tham lam»
            out.append(h + P.close_open_ca(R.open_paccaya(vi)) + sid)
        except (ValueError, KeyError, IndexError, TypeError, AttributeError) as e:
            if not debug:
                raise
            errs.append((i, f"{type(e).__name__}: {str(e)[:300]}"))
            out.append("ERR")
    return out, errs


# ================================================================ checks
CROSS_BOOK = [(x, 1) for x in PI1_STRINGS] + [
    (f"{ABHIJJHA}, nút thắt của thân bằng sự ác ý, {SILABBATA}, {IDAMSACCA}", 1),
    (f"bốn loại tâm {DGVL}", 1), (f"hai loại tâm {DOM}", 1), ("sự ác cảm", 1), ("Nhóm về nút thắt", 1),
    ("Bộ đôi về thế gian", 2), ("Bộ đôi xen giữa nhỏ", 1),
]


def check_cross_book():
    texts = {b: "\n".join(p.read_text(encoding="utf-8") for p in sorted(S.RAILS_DIR[b].glob("*.md")))
             for b in {b for _, b in CROSS_BOOK}}
    missing = [(s, b) for s, b in CROSS_BOOK if s not in texts[b]]
    for s, b in missing:
        print(f"CROSS-BOOK MISSING in pi-{b}: {s}")
    assert not missing
    print(f"3-05 cross-book asserts: {len(CROSS_BOOK)} strings found")


MODELS = Q.MODELS + ("3-01-hetugocchaka.md", "3-02-culantaraduka.md", "3-03-asavagocchaka.md",
                     "3-04-sannojanagocchaka.md")


def check_model(pali, out_lines):
    Q.MODELS = MODELS
    return Q.check_model(pali, out_lines)


def main():
    debug = "--debug" in sys.argv
    pali = unicodedata.normalize("NFC", PALI.read_text(encoding="utf-8")).split("\n")
    out_lines, errs = build(pali, debug)
    if debug:
        for i, e in errs:
            print(i, e)
        print(len(errs), "errors")
        if "--show" in sys.argv:
            for p, v in zip(pali, out_lines):
                if p.strip():
                    print("PI:", p)
                    print("VI:", v)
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
    check_cross_book()
    out_lines = [unicodedata.normalize("NFC", x) for x in out_lines]
    text = "\n".join(out_lines)
    assert len(out_lines) == len(pali)
    assert all(bool(a.strip()) == bool(b.strip()) for a, b in zip(pali, out_lines))
    diff = check_model(pali, out_lines)
    probs = S.check_lines(pali, text, NAME)
    for p, v in zip([x for x in pali if x.strip()], [x for x in out_lines if x.strip()]):
        if (" là là " in v or "sinh khởi sinh khởi" in v or "sinh sinh" in v or P.OPEN_CA in v or Q.PRON in v
                or re.search(r"\bzg[a-z]", v) or "hòa lẫn lẫn" in v):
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


if __name__ == "__main__":
    main()
