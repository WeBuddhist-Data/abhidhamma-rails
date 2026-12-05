# -*- coding: utf-8 -*-
"""pi-7 (Paṭṭhāna) Vietnamese zero-shot: chapter 3-08-paramasagocchaka (Parāmāsagocchakaṃ, the five pairs of the
parāmāsa cluster: Parāmāsa-, Parāmaṭṭha-, Parāmāsasampayutta-, Parāmāsaparāmaṭṭha-, Parāmāsavippayuttaparāmaṭṭhadukaṃ).

Every repeated frame comes from the frame setters (imported, extended in memory only; no other file is edited):
    family A  build_1-01A_vi   Paṭiccavāra frames, distribution phrases, Saṅkhyāvāra count lines, notes
    family C  build_1-01C_vi   vāra relation words, fallback parser, notes
    family B  build_1-01B_vi   Pañhāvāra frame «A làm điều kiện bằng điều kiện X cho B», LEX, prose clauses
    1-03 / 1-05 / 2-04         line drivers, open frames, notes, the moha phrases
    3-01      build_3-01_vi    the Duka chapter driver of the gocchaka layout, notes, clause and mixed-chain helpers
    3-03      build_3-03_vi    the āsava cluster (same layout, finished and passing when this was built): its generic
                               extensions (notes between items, cut-short words, «…pe…» prose, open «ca» in the
                               Paccayavāra, «Cả a, b … và e» for vāra lists) are imported so the shared frames match
What is new here: the members of the five parāmāsa pairs (pi-1 matrix ^1-M2-50 … ^1-M2-53, ^1-1189 / ^1-1190; the
wording build_4-09_vi uses), the pair headings (coordinator rule; = 4-09 DUKA_X), the parāmāsa as a thing («sự hiểu
sai lệch», pi-1 core term) and the notes of this chapter (all in notes-3-08.md).

    python -I -X utf8 -B build_3-08_vi.py           writes AI_translation/vietnamese/…zeroshot…/3-08-paramasagocchaka.md
    python -I -X utf8 -B build_3-08_vi.py --debug   prints the lines no rule covers (writes nothing)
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
R = importlib.import_module("build_3-03_vi")      # 3-03 (imports and extends 3-01, 2-04, 1-03, 1-05, C, A, B)
Q = R.Q                                            # 3-01
P, T3, E, C, A, S, B = Q.P, Q.T3, Q.E, Q.C, Q.A, Q.S, Q.B
cap, low, join_and = S.cap, S.low, S.join_and

NAME = "3-08-paramasagocchaka.md"
PALI = S.PALI_DIR / NAME
OUT = S.OUT_DIR / NAME
K, MB, VAT = S.KHANDHA, S.MAHABHUTA, S.VATTHU
MOHA, MOHA_Q, VU = P.MOHA, P.MOHA_Q, P.VU

# ================================================================ the five pairs (pi-1; = 4-09 PAIR)
W = "sự hiểu sai lệch"                                      # parāmāsa (pi-1 core term; = 4-09 P)
MEM = {   # key -> pi-1 wording after «Các hiện tượng » (internal tokens zq… for the multi-word members)
    "parāmāsa": f"là {W}", "noparāmāsa": f"không phải là {W}",                         # ^1-M2-50
    "parāmaṭṭha": f"bị {W} nắm giữ", "aparāmaṭṭha": f"không bị {W} nắm giữ",            # ^1-M2-51
    "parāmāsasampayutta": f"gắn liền với {W}", "parāmāsavippayutta": f"không gắn liền với {W}",   # ^1-M2-52
    "zqa": f"vừa là {W} vừa bị {W} nắm giữ",                                           # ^1-M2-53
    "zqb": f"bị {W} nắm giữ nhưng không phải là {W}",
    "zqc": f"không gắn liền với {W} nhưng bị {W} nắm giữ",                             # pi-1 ^1-1189
    "zqd": f"không gắn liền với {W} và không bị {W} nắm giữ",                          # pi-1 ^1-1190
}
PI1_STRINGS = [f"Các hiện tượng {MEM[k]}." for k in ("parāmāsa", "noparāmāsa", "parāmaṭṭha", "aparāmaṭṭha",
                                                      "parāmāsasampayutta", "parāmāsavippayutta", "zqa", "zqb")] + [
    f"những hiện tượng này {MEM['zqc']}", f"những hiện tượng này {MEM['zqd']}"]

ACC_F = {"parāmāsa": ("parāmāsaṃ", "parāmāsañca"), "noparāmāsa": ("noparāmāsaṃ", "noparāmāsañca"),
         "parāmaṭṭha": ("parāmaṭṭhaṃ", "parāmaṭṭhañca"), "aparāmaṭṭha": ("aparāmaṭṭhaṃ", "aparāmaṭṭhañca"),
         "parāmāsasampayutta": ("parāmāsasampayuttaṃ", "parāmāsasampayuttañca"),
         "parāmāsavippayutta": ("parāmāsavippayuttaṃ", "parāmāsavippayuttañca"),
         "zqa": ("zqaaṃ",), "zqb": ("zqbaṃ",), "zqc": ("zqcaṃ",), "zqd": ("zqdaṃ",)}
NOM_F = {"parāmāsa": "parāmāso", "noparāmāsa": "noparāmāso", "parāmaṭṭha": "parāmaṭṭho",
         "aparāmaṭṭha": "aparāmaṭṭho", "parāmāsasampayutta": "parāmāsasampayutto",
         "parāmāsavippayutta": "parāmāsavippayutto", "zqa": "zqao", "zqb": "zqbo", "zqc": "zqco", "zqd": "zqdo"}
TOKENS = [   # Paṭicca-family lines only (longest first)
    (r"parāmaṭṭhañceva no ca parāmāsañca", "zqbaṃ ca"), (r"parāmaṭṭhañceva no ca parāmāsaṃ", "zqbaṃ"),
    (r"parāmāsañceva parāmaṭṭhañca", "zqaaṃ"),
    (r"parāmaṭṭhe ceva no ca parāmāse", "zqbe"),
    (r"parāmāso ceva parāmaṭṭho ca", "zqao"), (r"parāmaṭṭho ceva no ca parāmāso", "zqbo"),
    (r"parāmāsavippayuttaṃ parāmaṭṭhaṃ", "zqcaṃ"), (r"parāmāsavippayuttaṃ aparāmaṭṭhaṃ", "zqdaṃ"),
    (r"parāmāsavippayutto parāmaṭṭho", "zqco"), (r"parāmāsavippayutto aparāmaṭṭho", "zqdo"),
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
SAMP_SG = Q.SAMP_SG                                          # «các khối gắn liền với nó» (3-01)
SAMP_W = f"các {K} {MEM['parāmāsasampayutta']}"              # parāmāsasampayuttakā khandhā (= 3-03 SAMP_W)
RAGA = B.KILESA_W["rāg"]                                     # «sự tham đắm» (B)
KABALI = B.LEX["kabaḷīkāro āhāro"][1]                        # «thức ăn trong vai trò dưỡng chất» (B)
JIVITA_R = B.LEX["rūpajīvitindriyaṃ"][1]                     # «năng lực sống thuộc vật chất» (B)
AH = P.AHETUKA                                               # «không có gốc rễ»

# ================================================================ Paṭicca-family tables (family A, in memory)
_q = A.X_ADJ
for _k in ("noparāmāsa", "parāmaṭṭha", "aparāmaṭṭha", "parāmāsasampayutta", "parāmāsavippayutta"):
    _q[_k[:-1] + "aṃ"] = MEM[_k]
    _q[_k[:-1] + "e"] = MEM[_k]
    _q[f"ahetukaṃ {_k[:-1]}aṃ"] = f"{AH}, {MEM[_k]}"        # two qualifiers: comma (= 1-04 / 2-04 / 3-01 / 3-03)
_q.update({"zqbaṃ": MEM["zqb"], "zqbe": MEM["zqb"], "zqcaṃ": MEM["zqc"], "zqdaṃ": MEM["zqd"],
           "zqaaṃ": MEM["zqa"]})
P.X_FULL.update({"parāmāsaṃ": W, "parāmāse": W})            # the parāmāsa itself (one kind: no «các»; reported)
A.Y_NP.update({
    "parāmāso": W, "parāmāso ca": W,
    "noparāmāsā khandhā": f"các {K} {MEM['noparāmāsa']}", "ahetukā noparāmāsā khandhā": f"các {K} {AH}, {MEM['noparāmāsa']}",
    "parāmāsavippayuttā khandhā": f"các {K} {MEM['parāmāsavippayutta']}",
    "ahetukaparāmāsavippayuttā khandhā": f"các {K} {AH}, {MEM['parāmāsavippayutta']}",   # one compound in the Pāli
    "parāmāsasampayuttakā khandhā": SAMP_W,
    "parāmāso ca sampayuttakā ca khandhā": f"{W} và {SAMP_SG}",   # singular parāmāso: «nó» (= 3-01 alobho ca …)
})

# ================================================================ Pañhāvāra tables (family B, in memory; = 3-03 layout)
CATF = {   # key: (nominative, dative) Pāli of the category noun
    "parāmāsa": ("parāmāso dhammo", "parāmāsassa dhammassa"),
    "noparāmāsa": ("noparāmāso dhammo", "noparāmāsassa dhammassa"),
    "parāmāsasampayutta": ("parāmāsasampayutto dhammo", "parāmāsasampayuttassa dhammassa"),
    "parāmāsavippayutta": ("parāmāsavippayutto dhammo", "parāmāsavippayuttassa dhammassa"),
    "zqa": ("parāmāso ceva parāmaṭṭho ca dhammo", "parāmāsassa ceva parāmaṭṭhassa ca dhammassa"),
    "zqb": ("parāmaṭṭho ceva no ca parāmāso dhammo", "parāmaṭṭhassa ceva no ca parāmāsassa dhammassa"),
}
for _k, (_n, _d) in CATF.items():
    B.nom(_n, S.CAT_NOUN.format(a=MEM[_k]), True)
    B.dat(_d, S.CAT_NOUN.format(a=MEM[_k]))
for _n, _d, _ks in (("parāmāso ca noparāmāso ca dhammā", "parāmāsassa ca noparāmāsassa ca dhammassa",
                     ("parāmāsa", "noparāmāsa")),
                    ("parāmāsasampayutto ca parāmāsavippayutto ca dhammā",
                     "parāmāsasampayuttassa ca parāmāsavippayuttassa ca dhammassa",
                     ("parāmāsasampayutta", "parāmāsavippayutta")),
                    ("parāmāso ceva parāmaṭṭho ca parāmaṭṭho ceva no ca parāmāso ca dhammā",
                     "parāmāsassa ceva parāmaṭṭhassa ca parāmaṭṭhassa ceva no ca parāmāsassa ca dhammassa",
                     ("zqa", "zqb"))):
    B.nom(_n, S.cats_vi(list(_ks)))
    B.dat(_d, S.cats_vi(list(_ks)))

MEMBER_TPL = [   # (template, Vietnamese member); form() = 3-03's case endings
    ("noparāmās{E}", MEM["noparāmāsa"]),
    ("parāmāsasampayutt{E}", MEM["parāmāsasampayutta"]), ("parāmāsasampayuttak{E}", MEM["parāmāsasampayutta"]),
    ("parāmāsavippayutt{E}", MEM["parāmāsavippayutta"]),
    ("parāmaṭṭh{E} ceva no ca parāmās{E}", MEM["zqb"]),
]
form = R.form
for _t, _v in MEMBER_TPL:
    npl, nsg, dpl, dsg, apl = (form(_t, c) for c in ("npl", "nsg", "dpl", "dsg", "apl"))
    for _n, _vi, _sg in ((f"{npl} khandhā", f"các {K} {_v}", False), (f"{npl} hetū", f"các gốc rễ {_v}", False),
                         (f"{npl} cetanā", A.CETANA.format(a=_v), True),
                         (f"{npl} āhārā", f"các dưỡng chất {_v}", False),
                         (f"{npl} indriyā", f"các năng lực {_v}", False),
                         (f"purimā purimā {npl} khandhā", f"các {K} {_v} trước, trước nữa", False),
                         (f"pacchājātā {npl} khandhā", f"các {K} {_v} sinh ra sau", False),
                         (f"{npl} khandhā ca mahābhūtā ca", f"các {K} {_v} và các {MB}", False),
                         (f"{npl} khandhā ca kabaḷīkāro āhāro ca", f"các {K} {_v} và {KABALI}", False),
                         (f"{npl} khandhā ca rūpajīvitindriyañca", f"các {K} {_v} và {JIVITA_R}", False),
                         (f"{npl} khandhā ca vatthu ca", f"các {K} {_v} và {VAT}", False),
                         (f"{nsg} eko khandho", f"một {K} {_v}", True),
                         (f"{nsg} eko khandho ca vatthu ca", f"một {K} {_v} và {VAT}", True),
                         (f"{nsg} rāgo", f"{RAGA} {_v}", True)):
        B.nom(_n, _vi, _sg)
    if " " not in _t:
        B.nom(_t.replace("{E}", "ādhipati"), f"yếu tố chủ đạo {_v}", True)   # = B kusalādhipati / 3-03
    B.dat(f"{dpl} khandhānaṃ", f"các {K} {_v}")
    B.dat(f"pacchimānaṃ pacchimānaṃ {dpl} khandhānaṃ", f"các {K} {_v} sau, sau nữa")
    B.dat(f"{dsg} rāgassa", f"{RAGA} {_v}")
    B.ACC[f"{apl} khandhe"] = f"các {K} {_v}"
    B.ACC[f"vatthuṃ {apl} khandhe"] = f"{VAT}, các {K} {_v}"              # = 3-03 / 1-05
    B.ACC[f"{apl} pahīne kilese"] = f"các phiền não {_v} đã được dứt bỏ"  # = 2-04 / 3-03
    B.ACC[f"{nsg[:-1]}aṃ rāgaṃ"] = f"{RAGA} {_v}"
    B.ACC[f"{nsg[:-1]}aṃ mohaṃ"] = f"{MOHA_Q} {_v}"          # qualified moha «sự si mê …» (= A / 2-04 / 3-03)
    B.NOMY[f"{npl} khandhā"] = f"các {K} {_v}"
    B.NOMY[f"{nsg} rāgo"] = f"{RAGA} {_v}"
B.nom("parāmāsāni maggaṅgāni", f"các chi phần của con đường {MEM['parāmāsa']}")   # = B «… {member}»
B.dat("parāmāsampayuttakānaṃ khandhānaṃ", SAMP_W)            # ^7-31-76 «parāmāsampayuttakānaṃ» (as meant)
# the parāmāsa itself («sự hiểu sai lệch»; = 3-03's «các ô nhiễm» lines, singular here)
for _n, _v, _sg in (("parāmāso", W, True), ("purimo purimo parāmāso", f"{W} trước, trước nữa", True),
                    ("parāmāso ca sampayuttakā ca khandhā", f"{W} và {SAMP_SG}", False),
                    ("purimo purimo parāmāso ca sampayuttakā ca khandhā", f"{W} trước, trước nữa và {SAMP_SG}", False),
                    ("parāmāso ca mahābhūtā ca", f"{W} và các {MB}", False),
                    ("parāmāso ca vatthu ca", f"{W} và {VAT}", False),
                    ("noparāmāso eko khandho ca parāmāso ca", f"một {K} {MEM['noparāmāsa']} và {W}", False),
                    ("parāmāso ca sampayuttakā ca khandhā kabaḷīkāro āhāro ca", f"{W}, {SAMP_SG} và {KABALI}", False),
                    ("parāmāso ca sampayuttakā ca khandhā rūpajīvitindriyañca", f"{W}, {SAMP_SG} và {JIVITA_R}",
                     False)):
    B.nom(_n, _v, _sg)
for _n, _v in (("parāmāsassa", W), ("parāmāsassa ca", W), ("pacchimassa pacchimassa parāmāsassa", f"{W} sau, sau nữa")):
    B.dat(_n, _v)
B.ACC.update({"parāmāsaṃ": W, "parāmāsañca sampayuttake ca khandhe": f"{W} và {SAMP_SG}"})
B.NOMY.update({"parāmāso": W, "parāmāso ca sampayuttakā ca khandhā": f"{W} và {SAMP_SG}"})
B.SAMANGI_C.update({"noparāmāsa": MEM["noparāmāsa"], "parāmāsasampayutta": MEM["parāmāsasampayutta"],
                    "parāmāsavippayutta": MEM["parāmāsavippayutta"]})
Q.SAMANGI_X.update({"noparāmāsa": MEM["noparāmāsa"], "parāmāsasampayutta": MEM["parāmāsasampayutta"],
                    "parāmāsavippayutta": MEM["parāmāsavippayutta"]})
for _t, _v in MEMBER_TPL:                                     # «saddhaṃ upanissāya X rāgo uppajjati» (B «Y sinh khởi»)
    B.CLAUSE[f"{form(_t, 'nsg')} rāgo uppajjati"] = f"{RAGA} {_v} {S.UPPAJJATI}"
_clause_08 = B.clause


def clause(c):
    """+ «X upanissāya Y rāgo uppajjati» (B «nương tựa vào X, …»; the verb clause from B.CLAUSE above)"""
    c = c.strip()
    m = re.fullmatch(r"(?P<x>.+?) upanissāya (?P<v>.+ rāgo uppajjati)", c)
    if m and m["v"] in B.CLAUSE:
        return f"nương tựa vào {B.acc(m['x'])}, {B.CLAUSE[m['v']]}"
    return _clause_08(c)


B.clause = clause
B.dat("pacchimassa pacchimassa parāmāsassa ca", f"{W} sau, sau nữa")
B.LABELS["pacchājāto"] = B.LABELS["pacchājātā"]               # «Pacchājāto –» (masc.; = «Sahajāto» «cùng sinh»)
for _n in ("dve", "pañca", "satta"):                           # «…paccayo… pañca… Ypaccayena paccayo…» (= 3-03's numbers)
    B.LEX.setdefault(_n, ("PRE", C.CASES.format(n=S.NUMW[_n])))
UPANISSAYA3 = f"theo ba loại {S.cond_name('upanissaya')[len('điều kiện '):]}"   # tīṇi upanissayā (^7-31-29)
B.LEX["tīṇi upanissayā"] = ("PRE", UPANISSAYA3 + ",")
Q.WORD_ONLY["parāmāsāni maggaṅgāni"] = f"các chi phần của con đường {MEM['parāmāsa']}"   # cut short (= B «… {member}»)
B.CLAUSE["parāmāsañca sampayuttake ca khandhe garuṃ katvā parāmāso"] = \
    f"lấy {W} và {SAMP_SG} làm điều trân trọng, {W}"           # ^7-31-22: «… parāmāso…» (verb cut off)
B.LEX_KEYS[:] = sorted(B.LEX, key=len, reverse=True)

# ================================================================ notes new in this chapter
KATABBA, NINNANA, SIMILAR, GANANA = Q.KATABBA, Q.NINNANA, Q.SIMILAR, C.GANANA
PANHA, VARA_ALL, PATICCA_VARA = A.PANHA, Q.VARA_ALL, Q.PATICCA_VARA
CULA, LOKUTTARA = R.CULA, R.LOKUTTARA                        # «trong bộ đôi xen giữa nhỏ», «phần vượt thế gian» (3-03)
LOKIYA_D = R.DUKA_REF["lokiya"]                              # «bộ đôi về thế gian» (pi-2; 3-03)
PARAMASA_D = low(S.DUKA_NAME.format(x=W))                    # «bộ đôi về sự hiểu sai lệch»
PARAMATTHA_D = low(S.DUKA_NAME.format(x="những gì " + MEM["parāmaṭṭha"]))
MATIKA = f"ma trận của {low(C.MODE['anulomaṃ'])}"            # anulomamātikā (= 3-02 «ma trận của chiều thuận»)
ARABBHA = "theo cách lấy làm đối tượng"                       # ārabbha kātabbāni (B ārabbha «lấy … làm đối tượng»)
NOTE_08 = {
    "yāva asaññasattā mahābhūtā": f"cho đến các {MB} {S.MOD['asaññasattānaṃ']}",   # (= 5-04 «cho đến các yếu tố cơ bản»)
    "yāva ajjhattikā mahābhūtā": f"cho đến các {MB} thuộc phần bên trong",        # pi-1 ajjhattika (= 3-02)
    "evaṃ sabbattha kātabbaṃ": f"ở mọi chỗ đều {KATABBA} như vậy",
    "evaṃ pañca pañhā kātabbā arūpeyeva, saṃsaṭṭhavāropi sampayuttavāropi evaṃ kātabbā":
        (f"năm {PANHA} {KATABBA} như vậy, chỉ {A.ARUPE}, cả {VARA_ALL[3]} và {VARA_ALL[4]} đều {KATABBA} "
         f"như vậy"),                                        # «… hòa lẫn và …» (coordinator: not «lẫn»)
    "evaṃ pañca pañhā kātabbā": f"năm {PANHA} {KATABBA} như vậy",
    "ārammaṇādhipatiyeva kātabbā": f"chỉ {B.LABELS['ārammaṇādhipati']} {KATABBA}",
    "pacchājātā kātabbā": f"các trường hợp {B.LABELS['pacchājātā']} {KATABBA}",
    "anulomamātikā": MATIKA,
    "anulomamātikā kātabbā": f"{MATIKA} {KATABBA}",          # = 3-02
    "Mūlaṃ kātabbaṃ.": f"{cap(Q.MULA)} {KATABBA}.",
    "parāmaṭṭhadukaṃ yathā cūḷantaraduke lokiyadukaṃ evaṃ kātabbaṃ ninnānākaraṇaṃ":
        f"như {LOKIYA_D} {CULA}, {PARAMATTHA_D} {KATABBA} như vậy, {NINNANA}",   # = 3-03 «Yathā cūḷantaraduke …»
    "Evaṃ itare dve gaṇanāpi sampayuttavārāpi kātabbā.":
        f"Như vậy, cả hai {GANANA} còn lại lẫn {VARA_ALL[4]} đều {KATABBA}.",
    "Sabbe vārā yathā parāmāsadukaṃ evaṃ kātabbaṃ ninnānākaraṇaṃ.":
        f"Tất cả các mục đều {KATABBA} như {PARAMASA_D}, {NINNANA}.",              # = 3-03 «… như bộ đôi về ô nhiễm, …»
    "ārabbha kātabbāni parāmāsadukasadisaṃ": f"{KATABBA} {ARABBHA}, {SIMILAR.format(x=PARAMASA_D)}",
    "yāva āvajjanā sabbaṃ kātabbaṃ": f"tất cả, cho đến {B.AVAJJANA}, đều {KATABBA}",   # = 3-01 «Tất cả, cho đến …»
    ("Evaṃ itarepi tīṇi ārabbha kātabbāni. Imaṃ dukaṃ parāmāsadukasadisaṃ. Lokuttaraṃ yahiṃ na labbhati tahiṃ na "
     "kātabbaṃ."):
        (f"Như vậy, ba trường hợp kia cũng {KATABBA} {ARABBHA}. {cap(S.DUKA)} này {SIMILAR.format(x=PARAMASA_D)}. "
         f"Ở chỗ nào không thể có {LOKUTTARA} thì ở chỗ ấy không nên được làm."),   # 3-03 «… không nên được làm»
}
for _k, _v in NOTE_08.items():
    assert _k not in Q.NOTE_01 or Q.NOTE_01[_k] == _v, _k
Q.NOTE_01.update(NOTE_08)
VARA_SADISO = re.compile(r"(?P<x>\S+?vāro)(?P<pi>pi)? (?P<y>\S+?vāra)sadiso(?P<d>\.?)")   # = 3-02 VARA_SADISO
VARA_N = {w: low(S.SECTION[w]) for w in C.VARA}
_note_inner_08 = P.note_inner_04


def note_inner(t):
    """+ «(Xvāropi Yvārasadiso.)» = 3-02's «(Mục về X cũng giống như mục về Y.)»"""
    m = VARA_SADISO.fullmatch(t.strip())
    if m and t.strip() not in Q.NOTE_01:
        also = " cũng" if m["pi"] else ""
        return f"{S.SECTION[cap(m['x'])]}{also} {SIMILAR.format(x=VARA_N[cap(m['y'][:-1]) + 'o'])}{m['d']}"
    return _note_inner_08(t)


P.note_inner_04 = note_inner


# ================================================================ line driver (= 3-03 / 3-01)
DUKA_X = {   # pair headings (coordinator rule; = 4-09 DUKA_X): «là N» member -> bare noun, else «những gì …»
    "Parāmāsa": W, "Parāmaṭṭha": "những gì " + MEM["parāmaṭṭha"],
    "Parāmāsasampayutta": "những gì " + MEM["parāmāsasampayutta"],
    "Parāmāsaparāmaṭṭha": "những gì " + MEM["zqa"],
    "Parāmāsavippayuttaparāmaṭṭha": "những gì " + MEM["zqc"],
}
HEAD_08 = {
    "*Pacchājātāsevanapaccayā*": "*" + join_and([cap(S.cond_name("pacchājāta")), S.cond_name("āsevana")]) + "*",
    "1-7. Paṭiccavārādi": "1-7. " + S.ADI.format(x=S.SECTION["Paṭiccavāro"]),    # terms file «… và các mục khác»
}


def heading(t, pan):
    if t in HEAD_08:
        return HEAD_08[t]
    m = re.fullmatch(r"(?P<x>\S+)dukaṃ", t)
    if m and m["x"] in DUKA_X:
        return S.DUKA_NAME.format(x=DUKA_X[m["x"]])
    return R.heading(t, pan)


CLOSE = Q.CLOSE                                  # «{x} đã hoàn tất.» (= 3-06 / 3-01 / 3-03)
EXACT_08 = {}
for _x in DUKA_X:
    EXACT_08[f"{_x}dukaṃ niṭṭhitaṃ."] = CLOSE.format(x=S.DUKA_NAME.format(x=DUKA_X[_x]))
EXACT_08["Parāmāsagocchakaṃ niṭṭhitaṃ."] = CLOSE.format(x=S.translate_heading_text("Parāmāsagocchakaṃ"))

SLIPS = [
    ("(anulomamātikā )", "(anulomamātikā)"),                  # ^7-31-44 spacing
    ("vipassati assādeti abhinandati", "vipassati, assādeti abhinandati"),   # ^7-31-30 comma missing (as elsewhere)
]
FRAG_NOTE = re.compile(r"(?P<f>\S+ dhammaṃ paṭicca…pe…) (?P<n>\(.+\))\.")   # ^7-31-45 «X dhammaṃ paṭicca…pe… (…).»


def normalize(t, pan):
    for a, b in SLIPS:
        t = t.replace(a, b)
    t = re.sub(r"(?<=\S) +(…)", r"\1", t)          # no space before «…» (= A / B / 3-01 / 3-03)
    t = P.normalize(t)
    return t if pan else tokenize(t)


EXACT_LINE = {}
POST_FIX = [   # ^7-31-35: «parāmāso sampayuttakānañca khandhānaṃ …» (first dative after a singular subject: «nó»,
    # not the sample's «chúng» for «sampayuttakānañca» after another dative; reported)
    (f"Cùng sinh – {W} làm điều kiện bằng điều kiện hiện diện cho {SAMP_PL} và",
     f"Cùng sinh – {W} làm điều kiện bằng điều kiện hiện diện cho {SAMP_SG} và"),
]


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
                if t in EXACT_08:
                    vi = EXACT_08[t]
                elif nt in EXACT_LINE:
                    vi = EXACT_LINE[nt]
                elif not pan and FRAG_NOTE.fullmatch(nt):
                    mm = FRAG_NOTE.fullmatch(nt)
                    vi = Q.vara_any(mm["f"], name) + " " + A.note(mm["n"]) + "."
                elif (not pan and "dhammaṃ" not in nt and len(A.split_sents(nt)) > 1
                      and A._loc(nt.split()[0].strip(","))):
                    # ^7-31-62: two count sentences on one line, each on its own (= 3-02 driver)
                    vi = " ".join(Q.vara_any(x, name) for x in A.split_sents(nt))
                elif not pan:
                    vi = Q.vara_any(nt, name).replace(",…", "…")
                elif mode == "vib":
                    vi = Q.vib_any(nt)
                else:
                    vi = Q.count_any(nt)
            for a, b in POST_FIX:
                vi = vi.replace(a, b)
            out.append(h + P.close_open_ca(R.open_paccaya(vi)) + sid)
        except (ValueError, KeyError, IndexError, TypeError, AttributeError) as e:
            if not debug:
                raise
            errs.append((i, f"{type(e).__name__}: {str(e)[:300]}"))
            out.append("ERR")
    return out, errs


def main():
    debug = "--debug" in sys.argv
    if "--probe" in sys.argv:                     # print how the imported setters render a note (writes nothing)
        for t in sys.argv[sys.argv.index("--probe") + 1:]:
            try:
                print(t, "->", A.note(t))
            except Exception as e:                # noqa: BLE001
                print(t, "ERR", e)
        return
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
    check_cross_book()
    out_lines = [unicodedata.normalize("NFC", x) for x in out_lines]
    text = "\n".join(out_lines)
    assert len(out_lines) == len(pali)
    assert all(bool(a.strip()) == bool(b.strip()) for a, b in zip(pali, out_lines))
    diff = check_model(pali, out_lines)
    probs = S.check_lines(pali, text, NAME)
    for p, v in zip([x for x in pali if x.strip()], [x for x in out_lines if x.strip()]):
        if (" là là " in v or "sinh khởi sinh khởi" in v or "sinh sinh" in v or P.OPEN_CA in v or Q.PRON in v
                or re.search(r"\bz[a-z]{2}", v) or "hòa lẫn lẫn" in v):
            probs.append(f"doubled word / marker / token: {v[:90]!r}")
        if p.count("(") != v.count("(") or p.count(")") != v.count(")"):
            probs.append(f"bracket count differs: {v[:90]!r}")
        pe = p.count("…pe…") + p.replace("…pe…", "").count("…")
        if pe != v.count("…"):
            probs.append(f"ellipsis count {pe} vs {v.count('…')}: {v[:90]!r}")
        if p.count("–") != v.count("–"):
            probs.append(f"dash count differs: {v[:90]!r}")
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


# ================================================================ checks
CROSS_BOOK = [(x, 1) for x in PI1_STRINGS] + [
    ("Nhóm về sự hiểu sai lệch", 1), ("thuộc phần bên trong", 1), ("Bộ đôi về thế gian", 2),
]


def check_cross_book():
    texts = {b: "\n".join(p.read_text(encoding="utf-8") for p in sorted(S.RAILS_DIR[b].glob("*.md")))
             for b in {b for _, b in CROSS_BOOK}}
    missing = [(s, b) for s, b in CROSS_BOOK if s not in texts[b]]
    for s, b in missing:
        print(f"CROSS-BOOK MISSING in pi-{b}: {s}")
    assert not missing
    # pair headings = 4-09's (Dukatika setter of the same pairs; its finished file is read, not imported)
    f409 = S.OUT_DIR / "4-09-dukatika-paramasaduka.md"
    if f409.exists():
        t409 = f409.read_text(encoding="utf-8")
        for x in DUKA_X.values():
            assert S.DUKA_NAME.format(x=x) in t409, x
    print(f"3-08 cross-book asserts: {len(CROSS_BOOK)} strings found; pair headings = 4-09")


# finished chapters (and the sibling gocchaka chapters when their file matches their Pāli line for line)
MODELS = tuple(R.MODELS) + ("3-02-culantaraduka.md", "3-03-asavagocchaka.md", "3-04-sannojanagocchaka.md",
                            "3-05-ganthagocchaka.md", "3-07-nivaranagocchaka.md")


def check_model(pali, out_lines):
    """identical Pāli lines (IDs aside) in finished chapters must have identical Vietnamese (= 3-01 / 3-03 check)"""
    strip = lambda s: S.ID_TAIL.sub("", s)                 # noqa: E731
    model = {}
    for name in MODELS:
        pv, pp = S.OUT_DIR / name, S.PALI_DIR / name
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
        print(f"MODEL DIFF line {i} ({n}):\n  model: {a}\n  3-08:  {b}")
    print(f"lines identical in Pāli with finished chapters: {same}; Vietnamese differs: {len(diff)}")
    return diff


if __name__ == "__main__":
    main()
