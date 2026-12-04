# -*- coding: utf-8 -*-
"""pi-7 (Paṭṭhāna) Vietnamese zero-shot: chapter 4-01-kilesagocchaka (opening of part 4: Dhammānulome dukapaṭṭhānaṃ,
the eight pairs of the kilesa cluster and the Piṭṭhiduka, pairs 83 … 100 of the matrix).

Every repeated frame comes from the frame setters and the finished group chapters (imported, extended in memory
only; no other file is edited):
    family A / B / C, 1-03, 1-05, 2-04   (through build_3-01_vi)
    3-01      build_3-01_vi    the group-chapter layer: line helpers, notes, prose clauses, pronoun «nó» / «chúng»
    3-03      build_3-03_vi    member templates, clause / prose extensions, notes between distribution items
    3-05      build_3-05_vi    the gantha group (same layout; imported first), its notes and vāra lists
    3-04      build_3-04_vi    the saññojana group: the chain handler of the pañhā lines «…paccayo… nava…
                               Ypaccayena paccayo…» (vib_line / chain_line) and its x_phrase conjunctions
Importing 3-05 and 3-04 together leaves both chapters' outputs unchanged (checked in check_stack()).
What is new here: the members of the eight kilesa pairs (pi-1 matrix ^1-M2-75 … ^1-M2-81, ^1-1259 / ^1-1260;
= 4-19 / 4-12 / 5-04), the ten defilements (pi-1 ^1-1235; lobha / dosa / moha / māna / diṭṭhi / vicikicchā /
uddhacca as already used in pi-7), the Piṭṭhiduka members (pi-1 ^1-M2-83 … ^1-M2-99; = 4-20 / 5-04), the pair
headings (coordinator rule; = 5-04 DUKA_X) and the notes of this chapter (all in notes-4-01.md).

    python -I -X utf8 -B build_4-01_vi.py           writes AI_translation/vietnamese/…zeroshot…/4-01-kilesagocchaka.md
    python -I -X utf8 -B build_4-01_vi.py --debug   prints the lines no rule covers (writes nothing)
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
G5 = importlib.import_module("build_3-05_vi")     # 3-05 (gantha group; imports 3-03, which imports 3-01)
H4 = importlib.import_module("build_3-04_vi")     # 3-04 (saññojana group: chain handler)
V2 = importlib.import_module("build_2-02_vi")     # 2-02: «S O…» without the condition phrase (gives_nocond)
R = G5.R                                          # 3-03
Q = G5.Q                                          # 3-01
P = Q.P
T3, E, C, A, S, B = P.T3, P.E, P.C, P.A, P.S, P.B
cap, low, join_and = S.cap, S.low, S.join_and

NAME = "4-01-kilesagocchaka.md"
PALI = S.PALI_DIR / NAME
OUT = S.OUT_DIR / NAME
K, MB, VAT = S.KHANDHA, S.MAHABHUTA, S.VATTHU
MOHA, MOHA_Q, VU, UDDH = P.MOHA, P.MOHA_Q, P.VU, P.UDDH

# ================================================================ the eight kilesa pairs (pi-1; = 4-19 PAIR)
W = "phiền não"                                             # kilesa (pi-1 core term)
MEM = {   # key -> pi-1 wording after «Các hiện tượng » (internal tokens jk… for the multi-word members)
    "kilesa": f"là {W}", "nokilesa": f"không phải là {W}",                                   # ^1-M2-75
    "saṃkilesika": f"là đối tượng của {W}", "asaṃkilesika": f"không phải là đối tượng của {W}",   # ^1-M2-76
    "saṃkiliṭṭha": f"bị {W} làm vẩn đục", "asaṃkiliṭṭha": f"không bị {W} làm vẩn đục",        # ^1-M2-77
    "kilesasampayutta": f"gắn liền với {W}", "kilesavippayutta": f"không gắn liền với {W}",   # ^1-M2-78
    "jkss": f"vừa là {W} vừa là đối tượng của {W}",                                          # ^1-M2-79 (a)
    "jksn": f"là đối tượng của {W} nhưng không phải là {W}",                                 # ^1-M2-79 (b)
    "jkst": f"vừa là {W} vừa bị {W} làm vẩn đục",                                            # ^1-M2-80 (a)
    "jktn": f"bị {W} làm vẩn đục nhưng không phải là {W}",                                   # ^1-M2-80 (b)
    "jkkc": f"vừa là {W} vừa gắn liền với {W}",                                              # ^1-M2-81 (a)
    "jkcn": f"gắn liền với {W} nhưng không phải là {W}",                                     # ^1-M2-81 (b)
    "jkvs": f"không gắn liền với {W} nhưng là đối tượng của {W}",                            # pi-1 ^1-1259
    "jkva": f"không gắn liền với {W} và không phải là đối tượng của {W}",                    # pi-1 ^1-1260
}
PI1_STRINGS = [f"Các hiện tượng {MEM[k]}." for k in MEM if k not in ("jkvs", "jkva")] + [MEM["jkvs"], MEM["jkva"]]
KILESA_PL = "các " + W                                      # kilesā / kilese / kilesānaṃ «các phiền não»

# ----- the ten defilements (pi-1 ^1-1235 «sự tham lam, sự sân hận, sự si mê, sự kiêu mạn, quan điểm, sự hoài
# nghi, sự uể oải, sự xao động, sự không biết hổ thẹn, sự không biết ghê sợ tội lỗi»); lobha / dosa / moha keep the
# bare pi-7 words of the frame setters («tham lam» 3-01 / 3-05, «sân hận», «si mê» family B), māna / diṭṭhi /
# vicikicchā family B, uddhacca 4-12
DEF = {"lobh": Q.ROOTS["lobh"], "dos": B.KILESA_W["dos"], "moh": MOHA, "mān": B.KILESA_W["mān"],
       "diṭṭh": B.KILESA_W["diṭṭh"], "vicikicch": "sự hoài nghi", "thin": "sự uể oải", "uddhacc": "sự xao động",
       "ahirik": "sự không biết hổ thẹn", "anottapp": "sự không biết ghê sợ tội lỗi"}
assert DEF["lobh"] == "tham lam" and DEF["dos"] == "sân hận" and DEF["moh"] == "si mê"
assert DEF["mān"] == "sự kiêu mạn" and DEF["diṭṭh"] == "quan điểm"
PI1_KILESA10 = ("Mười chỗ dựa của phiền não – sự tham lam, sự sân hận, sự si mê, sự kiêu mạn, quan điểm, sự hoài "
                "nghi, sự uể oải, sự xao động, sự không biết hổ thẹn, sự không biết ghê sợ tội lỗi.")
DEF_NOM = {"lobho": "lobh", "doso": "dos", "moho": "moh", "māno": "mān", "diṭṭhi": "diṭṭh", "vicikicchā": "vicikicch",
           "thinaṃ": "thin", "uddhaccaṃ": "uddhacc", "ahirikaṃ": "ahirik", "anottappaṃ": "anottapp"}
DEF_ACC = {"lobhaṃ": "lobh", "dosaṃ": "dos", "mohaṃ": "moh", "mānaṃ": "mān", "diṭṭhiṃ": "diṭṭh",
           "vicikicchaṃ": "vicikicch", "thinaṃ": "thin", "uddhaccaṃ": "uddhacc", "ahirikaṃ": "ahirik",
           "anottappaṃ": "anottapp"}
DEF_DAT = {"lobhassa": "lobh", "dosassa": "dos", "mohassa": "moh", "mānassa": "mān", "diṭṭhiyā": "diṭṭh",
           "vicikicchāya": "vicikicch", "thinassa": "thin", "uddhaccassa": "uddhacc", "ahirikassa": "ahirik",
           "anottappassa": "anottapp"}
THIN_VAR = "thinaṃ {thīnaṃ (sī. syā.)}"                      # ^7-34-1 spelling variant (Sī., Syā.)

# ----- multi-word members: one internal token in the Paṭicca-family lines (never written; = 3-03 / 3-04 / 3-05)
ACC_F = {"kilesa": ("kilesaṃ", "kilesañca"), "nokilesa": ("nokilesaṃ", "nokilesañca"),
         "saṃkilesika": ("saṃkilesikaṃ", "saṃkilesikañca"), "asaṃkilesika": ("asaṃkilesikaṃ", "asaṃkilesikañca"),
         "saṃkiliṭṭha": ("saṃkiliṭṭhaṃ", "saṃkiliṭṭhañca"), "asaṃkiliṭṭha": ("asaṃkiliṭṭhaṃ", "asaṃkiliṭṭhañca"),
         "kilesasampayutta": ("kilesasampayuttaṃ", "kilesasampayuttañca"),
         "kilesavippayutta": ("kilesavippayuttaṃ", "kilesavippayuttañca"),
         "jkss": ("jkssaṃ",), "jksn": ("jksnaṃ",), "jkst": ("jkstaṃ",), "jktn": ("jktnaṃ",), "jkkc": ("jkkcaṃ",),
         "jkcn": ("jkcnaṃ",), "jkvs": ("jkvsaṃ",), "jkva": ("jkvaaṃ",)}
NOM_F = {"kilesa": "kileso", "nokilesa": "nokileso", "saṃkilesika": "saṃkilesiko", "asaṃkilesika": "asaṃkilesiko",
         "saṃkiliṭṭha": "saṃkiliṭṭho", "asaṃkiliṭṭha": "asaṃkiliṭṭho", "kilesasampayutta": "kilesasampayutto",
         "kilesavippayutta": "kilesavippayutto", "jkss": "jksso", "jksn": "jksno", "jkst": "jksto", "jktn": "jktno",
         "jkkc": "jkkco", "jkcn": "jkcno", "jkvs": "jkvso", "jkva": "jkvao"}
TOKENS = [   # Paṭicca-family lines only (longest first)
    (r"saṃkilesikañceva no ca kilesañca", "jksnaṃ ca"), (r"saṃkilesikañceva no ca kilesaṃ", "jksnaṃ"),
    (r"saṃkiliṭṭhañceva no ca kilesañca", "jktnaṃ ca"), (r"saṃkiliṭṭhañceva no ca kilesaṃ", "jktnaṃ"),
    (r"kilesasampayuttañceva no ca kilesañca", "jkcnaṃ ca"), (r"kilesasampayuttañceva no ca kilesaṃ", "jkcnaṃ"),
    (r"saṃkilesike ceva no ca kilese", "jksne"), (r"saṃkiliṭṭhe ceva no ca kilese", "jktne"),
    (r"kilesasampayutte ceva no ca kilese", "jkcne"),
    (r"kilesañceva saṃkilesikañca", "jkssaṃ ca"), (r"kilesañceva saṃkiliṭṭhañca", "jkstaṃ ca"),
    (r"kilesañceva kilesasampayuttañca", "jkkcaṃ ca"),
    (r"kileso ceva saṃkilesiko ca", "jksso"), (r"saṃkilesiko ceva no ca kileso", "jksno"),
    (r"kileso ceva saṃkiliṭṭho ca", "jksto"), (r"saṃkiliṭṭho ceva no ca kileso", "jktno"),
    (r"kileso ceva kilesasampayutto ca", "jkkco"), (r"kilesasampayutto ceva no ca kileso", "jkcno"),
    (r"kilesavippayuttaṃ saṃkilesikaṃ", "jkvsaṃ"), (r"kilesavippayuttaṃ asaṃkilesikaṃ", "jkvaaṃ"),
    (r"kilesavippayutto saṃkilesiko", "jkvso"), (r"kilesavippayutto asaṃkilesiko", "jkvao"),
]
TOKEN_RE = [(re.compile(r"(?<![^\s(–,;…])" + p + r"(?=[\s,.;…)]|$)", re.I), t) for p, t in TOKENS]


def tokenize(t):
    for rx, tok in TOKEN_RE:
        t = rx.sub(lambda m, tok=tok: cap(tok) if m[0][0].isupper() else tok, t)
    t = re.sub(r"(?i)(jk(?:ss|st|kc|sn|tn|cn)aṃ) ca dhammaṃ", r"\1 dhammaṃ", t)   # a lone «…ñca dhammaṃ»
    return t


S.CAT.update(MEM)
for _k, _forms in ACC_F.items():
    for _f in _forms:
        S.ACC[_f] = _k
for _k, _f in NOM_F.items():
    S.NOM[_f] = _k

SAMP_PL = Q.SAMP_PL                                          # «các khối gắn liền với chúng» (3-01)
SAMP_SG = Q.SAMP_SG                                          # «các khối gắn liền với nó»
SAMP_W = f"các {K} {MEM['kilesasampayutta']}"                # kilesasampayuttakā khandhā

# ================================================================ Paṭicca-family tables (family A, in memory)
_q = A.X_ADJ
for _k in ("nokilesa", "saṃkilesika", "asaṃkilesika", "saṃkiliṭṭha", "asaṃkiliṭṭha", "kilesasampayutta",
           "kilesavippayutta"):
    _q[_k[:-1] + "aṃ"] = MEM[_k]
    _q[_k[:-1] + "e"] = MEM[_k]
    _q[f"ahetukaṃ {_k[:-1]}aṃ"] = f"{P.AHETUKA}, {MEM[_k]}"   # two qualifiers: comma (= 1-04 / 2-04 / 3-01 / 3-05)
for _k in ("jksn", "jktn", "jkcn", "jkvs", "jkva"):
    _q[ACC_F[_k][0]] = MEM[_k]
    _q[_k + "e"] = MEM[_k]
S.VARIANT_KIND["thīnaṃ"] = S.SPELL                         # thinaṃ / thīnaṃ: spelling only
for _a, _r in DEF_ACC.items():
    P.X_FULL[_a] = DEF[_r]
P.X_FULL.update({"kilesaṃ": W, "kilese": KILESA_PL, THIN_VAR: f"{DEF['thin']} {S.variant('{thīnaṃ (sī. syā.)}')}"})
for _n, _r in DEF_NOM.items():
    A.Y_NP[_n] = DEF[_r]
A.Y_NP[THIN_VAR] = P.X_FULL[THIN_VAR]
A.Y_NP.update({
    "kilesā": KILESA_PL, "kilesā ca": KILESA_PL, "kileso": W,
    "kilesasampayuttakā khandhā": SAMP_W,
    "nokilesā khandhā": f"các {K} {MEM['nokilesa']}",
    "ahetukā nokilesā khandhā": f"các {K} {P.AHETUKA}, {MEM['nokilesa']}",
    "asaṃkiliṭṭhā khandhā": f"các {K} {MEM['asaṃkiliṭṭha']}",
    "saṃkiliṭṭhā khandhā": f"các {K} {MEM['saṃkiliṭṭha']}",
    "ahetukā asaṃkiliṭṭhā khandhā": f"các {K} {P.AHETUKA}, {MEM['asaṃkiliṭṭha']}",
    "kilesavippayuttā khandhā": f"các {K} {MEM['kilesavippayutta']}",
})

# ================================================================ Pañhāvāra tables (family B, in memory)
CATF = {   # key: (nominative, dative) Pāli of the category noun
    "kilesa": ("kileso dhammo", "kilesassa dhammassa"), "nokilesa": ("nokileso dhammo", "nokilesassa dhammassa"),
    "saṃkiliṭṭha": ("saṃkiliṭṭho dhammo", "saṃkiliṭṭhassa dhammassa"),
    "asaṃkiliṭṭha": ("asaṃkiliṭṭho dhammo", "asaṃkiliṭṭhassa dhammassa"),
    "kilesasampayutta": ("kilesasampayutto dhammo", "kilesasampayuttassa dhammassa"),
    "kilesavippayutta": ("kilesavippayutto dhammo", "kilesavippayuttassa dhammassa"),
    "jkss": ("kileso ceva saṃkilesiko ca dhammo", "kilesassa ceva saṃkilesikassa ca dhammassa"),
    "jksn": ("saṃkilesiko ceva no ca kileso dhammo", "saṃkilesikassa ceva no ca kilesassa dhammassa"),
    "jkst": ("kileso ceva saṃkiliṭṭho ca dhammo", "kilesassa ceva saṃkiliṭṭhassa ca dhammassa"),
    "jktn": ("saṃkiliṭṭho ceva no ca kileso dhammo", "saṃkiliṭṭhassa ceva no ca kilesassa dhammassa"),
}
for _k, (_n, _d) in CATF.items():
    B.nom(_n, S.CAT_NOUN.format(a=MEM[_k]), True)
    B.dat(_d, S.CAT_NOUN.format(a=MEM[_k]))
for _n, _d, _ks in (("kileso ca nokileso ca dhammā", "kilesassa ca nokilesassa ca dhammassa", ("kilesa", "nokilesa")),
                    ("saṃkiliṭṭho ca asaṃkiliṭṭho ca dhammā", "saṃkiliṭṭhassa ca asaṃkiliṭṭhassa ca dhammassa",
                     ("saṃkiliṭṭha", "asaṃkiliṭṭha")),
                    ("kileso ceva saṃkilesiko ca saṃkilesiko ceva no ca kileso ca dhammā",
                     "kilesassa ceva saṃkilesikassa ca saṃkilesikassa ceva no ca kilesassa ca dhammassa",
                     ("jkss", "jksn")),
                    ("kileso ceva saṃkiliṭṭho ca saṃkiliṭṭho ceva no ca kileso ca dhammā",
                     "kilesassa ceva saṃkiliṭṭhassa ca saṃkiliṭṭhassa ceva no ca kilesassa ca dhammassa",
                     ("jkst", "jktn"))):
    B.nom(_n, S.cats_vi(list(_ks)))
    B.dat(_d, S.cats_vi(list(_ks)))

MEMBER_TPL = [   # (template, Vietnamese member) (= 3-03 / 3-05 MEMBER_TPL)
    ("nokiles{E}", MEM["nokilesa"]),
    ("saṃkiliṭṭh{E}", MEM["saṃkiliṭṭha"]), ("asaṃkiliṭṭh{E}", MEM["asaṃkiliṭṭha"]),
    ("kilesasampayutt{E}", MEM["kilesasampayutta"]), ("kilesasampayuttak{E}", MEM["kilesasampayutta"]),
    ("kilesavippayutt{E}", MEM["kilesavippayutta"]),
    ("saṃkilesik{E} ceva no ca kiles{E}", MEM["jksn"]), ("saṃkiliṭṭh{E} ceva no ca kiles{E}", MEM["jktn"]),
    ("kilesasampayutt{E} ceva no ca kiles{E}", MEM["jkcn"]),
]
form = G5.form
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
    else:                                     # «saṃkilesikā ceva no ca kilesādhipati» (^7-34-78)
        _head, _last = _t.rsplit(" ", 1)
        B.nom(_head.replace("{E}", "ā") + " " + _last.replace("{E}", "ādhipati"), f"yếu tố chủ đạo {_v}", True)
    B.dat(f"{dpl} khandhānaṃ", f"các {K} {_v}")
    B.dat(f"pacchimānaṃ pacchimānaṃ {dpl} khandhānaṃ", f"các {K} {_v} sau, sau nữa")
    B.ACC[f"{apl} khandhe"] = f"các {K} {_v}"
    B.ACC[f"{apl} pahīne kilese"] = f"các phiền não {_v} đã được dứt bỏ"      # = 2-04 / 3-03
    B.ACC[f"vatthuṃ {apl} khandhe"] = f"{VAT}, các {K} {_v}"                 # = 3-03
    B.NOMY[f"{npl} khandhā"] = f"các {K} {_v}"
    B.SAMANGI_C[_t.replace("{E}", "a")] = _v
    Q.SAMANGI_X[_t.replace("{E}", "a")] = _v
# the defilements themselves («các phiền não»; = 3-01's «các gốc rễ», 3-05's «các nút thắt»)
for _n, _v, _sg in (("kilesā", KILESA_PL, False), ("kileso", W, True),
                    ("purimā purimā kilesā", f"{KILESA_PL} trước, trước nữa", False),
                    ("kilesā hetū", f"các gốc rễ {MEM['kilesa']}", False),
                    ("nokilesā hetū", f"các gốc rễ {MEM['nokilesa']}", False),
                    ("kilesā ceva saṃkilesikā ca hetū", f"các gốc rễ {MEM['jkss']}", False),
                    ("kilesā ceva saṃkiliṭṭhā ca hetū", f"các gốc rễ {MEM['jkst']}", False),
                    ("kilesā ca sampayuttakā ca khandhā", f"{KILESA_PL} và {SAMP_PL}", False),
                    ("kilesā ca vatthu ca", f"{KILESA_PL} và {VAT}", False),
                    ("kilesā ca mahābhūtā ca", f"{KILESA_PL} và các {MB}", False),
                    ("nokileso eko khandho ca kileso ca", f"một {K} {MEM['nokilesa']} và {W}", False)):
    B.nom(_n, _v, _sg)
for _n, _r in DEF_NOM.items():
    B.nom(_n, DEF[_r], True)
for _d, _r in DEF_DAT.items():
    B.dat(_d, DEF[_r])
    B.dat(_d + " ca", DEF[_r])
for _n, _v in (("kilesānaṃ", KILESA_PL), ("kilesānañca", KILESA_PL),
               ("pacchimānaṃ pacchimānaṃ kilesānaṃ", f"{KILESA_PL} sau, sau nữa"),
               ("sampayuttakānaṃ kilesānaṃ", f"{KILESA_PL} gắn liền với {Q.PRON}"),
               ("kilesasampayuttakānañca khandhānaṃ", SAMP_W)):
    B.dat(_n, _v)
B.ACC.update({"kilese": KILESA_PL})
B.NOMY.update({
    "kilesā": KILESA_PL, "kilesā ca sampayuttakā ca khandhā": f"{KILESA_PL} và {SAMP_PL}",
    "kilesā ca kilesasampayuttakā ca khandhā": f"{KILESA_PL} và {SAMP_W}",
    "kilesasampayuttakā khandhā": SAMP_W,
})
B.SAMANGI_C.update({"nokilesa": MEM["nokilesa"]})
Q.SAMANGI_X.update({"nokilesa": MEM["nokilesa"]})
for _n, _v, _sg in (("purimā purimā kilesā ca sampayuttakā ca khandhā",            # = 3-03 «… trước, trước nữa và …»
                     f"{KILESA_PL} trước, trước nữa và {SAMP_PL}", False),
                    ("kilesā ca sampayuttakā khandhā ca", f"{KILESA_PL} và {SAMP_PL}", False),   # ^7-34-31 / -87 order
                    ("nokileso eko khandho ca lobho ca", f"một {K} {MEM['nokilesa']} và {DEF['lobh']}", False),
                    ("kilesā ca sampayuttakā ca khandhā kabaḷīkāro āhāro ca",          # ^7-34-31 (three items)
                     f"{KILESA_PL}, {SAMP_PL} và thức ăn trong vai trò dưỡng chất", False),
                    ("kilesā ca sampayuttakā ca khandhā rūpajīvitindriyañca",
                     f"{KILESA_PL}, {SAMP_PL} và năng lực sống thuộc vật chất", False)):
    B.nom(_n, _v, _sg)
B.NOMY["kilesā ca sampayuttakā khandhā ca"] = f"{KILESA_PL} và {SAMP_PL}"
# ^7-34-91: «kilesassa ceva saṃkiliṭṭhassa ca saṃkiliṭṭhassa ceva no ca kilesassa dhammassa» (the last «ca» missing)
B.dat("kilesassa ceva saṃkiliṭṭhassa ca saṃkiliṭṭhassa ceva no ca kilesassa dhammassa", S.cats_vi(["jkst", "jktn"]))
_chain_piece_H = H4.chain_piece
COUNT_PIECE = {"nava pañhā": f"chín {Q.PANHA}"}             # ^7-34-90 a count mid-chain (= 3-03 / 3-04 «… nava…»)


COUNT_PIECE["novigatapaccayena paccayo"] = B.VERB_GIVES.format(x=S.COND["avigata"])   # ^7-35-101 «novigata-» (as avigata)


def chain_piece(p):
    return COUNT_PIECE[p.strip()] if p.strip() in COUNT_PIECE else _chain_piece_H(p)


H4.chain_piece = chain_piece
_clause_B = B.clause


def clause(c):
    """+ a note standing alone between two clauses («…pe… (kusalattikasadisaṃ); …», ^7-34-52)"""
    if re.fullmatch(r"\([^()]*\)", c.strip()):
        return B.note_b(c.strip())
    return _clause_B(c)


B.clause = clause
Q.WORD_ONLY.update({"uddhacca": DEF["uddhacc"],              # ^7-34-52 «uddhacca…pe…» (stem only; = uddhaccaṃ)
                    "pubbe samudāciṇṇe": "đã từng quen khởi lên trước đây"})   # cut short (B «các phiền não …»)
Q.ADV_ONLY["maggā vuṭṭhahitvā"] = dict(B.ADV_PREFIX)["maggā vuṭṭhahitvā"]   # «ariyā maggā vuṭṭhahitvā…pe…» (B)
P.X_FULL["ahetukaṃ asaṃkiliṭṭhaṃ"] = f"một {K} {P.AHETUKA}, {MEM['asaṃkiliṭṭha']}"   # cut short: head noun (= 3-05)
B.LEX_KEYS[:] = sorted(B.LEX, key=len, reverse=True)

# ================================================================ headings
DUKA_X = {   # pair headings (coordinator rule; = 5-04 DUKA_X / 4-19 / 4-20): «là N» -> bare noun, else «những gì …»
    "Kilesa": W, "Saṃkilesika": "những gì " + MEM["saṃkilesika"], "Saṃkiliṭṭha": "những gì " + MEM["saṃkiliṭṭha"],
    "Kilesasampayutta": "những gì " + MEM["kilesasampayutta"], "Kilesasaṃkilesika": "những gì " + MEM["jkss"],
    "Kilesasaṃkiliṭṭha": "những gì " + MEM["jkst"], "Kilesakilesasampayutta": "những gì " + MEM["jkkc"],
    "Kilesavippayuttasaṃkilesika": "những gì " + MEM["jkvs"],
}
PITTHI = "Bộ đôi cuối"                                       # Piṭṭhidukaṃ (pi-1 ^1-M-2-13-0; = 5-04)
HEAD_41 = {
    "Piṭṭhidukaṃ": PITTHI,
    "Pacchājātāsevanapaccayā": join_and([cap(S.cond_name("pacchājāta")), S.cond_name("āsevana")]),   # = 3-03
}


def duka_low(x):
    return low(S.DUKA_NAME.format(x=DUKA_X[x]))


def heading(t, pan):
    if t.startswith("*") and t.endswith("*") and t.strip("*") in HEAD_41:
        return "*" + HEAD_41[t.strip("*")] + "*"
    if t in HEAD_41:
        return HEAD_41[t]
    m = re.fullmatch(r"(?P<x>\S+)dukaṃ", t)
    if m and m["x"] in DUKA_X:
        return S.DUKA_NAME.format(x=DUKA_X[m["x"]])
    m = re.fullmatch(r"(?P<s>\*?)(?P<n>\d+-\d+\. )?Paṭiccavārādi(?P=s)", t)   # = 3-04 / 5-04 «1-7. Mục về … và các mục khác»
    if m:
        return m["s"] + (m["n"] or "") + S.ADI.format(x=S.SECTION["Paṭiccavāro"]) + m["s"]
    if t == "*Paccanīyaṃ.*":
        return f"*{C.MODE['paccanīyaṃ']}.*"
    if t == "4-5. Nissaya-saṃsaṭṭhavāro":                                     # = 3-05 «4-6. …»
        return "4-5. " + G5.VARA_HEAD(("Nissayavāro", "Saṃsaṭṭhavāro"))
    if t in G5.HEAD_05:
        return G5.HEAD_05[t]
    if t in H4.HEAD_04:
        return H4.HEAD_04[t]
    return Q.heading(t, pan)


# ================================================================ the Piṭṭhiduka (pi-1 matrix ^1-M2-83 … ^1-M2-99; = 4-20 PAIR / 5-04)
# (Pāli a-stem, internal token stem for the Paṭicca-family lines, pi-1 wording after «Các hiện tượng »)
PITTHI_PAIRS = [
    # the two-word members are merged into one word in every line (MERGE41; = 2-03 JOIN / 2-04 MERGE, which merge
    # the positive forms the same way: 2-04's «dassanenapahātabbahetuk-» registrations carry the same pi-1 wording)
    ("Dassanenapahātabba", ("dassanenapahātabb", "dassanenapahātabb", "cần dứt bỏ bằng sự thấy chân lý"),
     ("nadassanenapahātabb", "nadassanenapahātabb", "không cần dứt bỏ bằng sự thấy chân lý")),       # ^1-M2-83
    ("Bhāvanāyapahātabba", ("bhāvanāyapahātabb", "bhāvanāyapahātabb", "cần dứt bỏ bằng sự tu tập"),
     ("nabhāvanāyapahātabb", "nabhāvanāyapahātabb", "không cần dứt bỏ bằng sự tu tập")),             # ^1-M2-84
    ("Dassanenapahātabbahetuka", ("dassanenapahātabbahetuk", "dassanenapahātabbahetuk",
                                  "có gốc rễ cần dứt bỏ bằng sự thấy chân lý"),
     ("nadassanenapahātabbahetuk", "nadassanenapahātabbahetuk",
      "không có gốc rễ nào cần dứt bỏ bằng sự thấy chân lý")),                                        # ^1-M2-85
    ("Bhāvanāyapahātabbahetuka", ("bhāvanāyapahātabbahetuk", "bhāvanāyapahātabbahetuk",
                                  "có gốc rễ cần dứt bỏ bằng sự tu tập"),
     ("nabhāvanāyapahātabbahetuk", "nabhāvanāyapahātabbahetuk", "không có gốc rễ nào cần dứt bỏ bằng sự tu tập")),
    ("Savitakka", ("savitakk", "savitakk", "có sự hướng tâm"), ("avitakk", "avitakk", "không có sự hướng tâm")),
    ("Savicāra", ("savicār", "savicār", "có sự duy trì tâm"), ("avicār", "avicār", "không có sự duy trì tâm")),
    ("Sappītika", ("sappītik", "sappītik", "có sự hân hoan"), ("appītik", "appītik", "không có sự hân hoan")),
    ("Pītisahagata", ("pītisahagat", "pītisahagat", "có sự hân hoan đi kèm"),
     ("napītisahagat", "napītisahagat", "không có sự hân hoan đi kèm")),                              # ^1-M2-90
    ("Sukhasahagata", ("sukhasahagat", "sukhasahagat", "có hạnh phúc đi kèm"),
     ("nasukhasahagat", "nasukhasahagat", "không có hạnh phúc đi kèm")),                              # ^1-M2-91
    ("Upekkhāsahagata", ("upekkhāsahagat", "upekkhāsahagat", "có sự bình thản đi kèm"),
     ("naupekkhāsahagat", "naupekkhāsahagat", "không có sự bình thản đi kèm")),                       # ^1-M2-92
    ("Kāmāvacara", ("kāmāvacar", "kāmāvacar", "thuộc cõi dục lạc"),
     ("nakāmāvacar", "nakāmāvacar", "không thuộc cõi dục lạc")),                                      # ^1-M2-93
    ("Rūpāvacara", ("rūpāvacar", "rūpāvacar", "thuộc cõi hình sắc"),
     ("narūpāvacar", "narūpāvacar", "không thuộc cõi hình sắc")),                                     # ^1-M2-94
    ("Arūpāvacara", ("arūpāvacar", "arūpāvacar", "thuộc cõi không hình sắc"),
     ("naarūpāvacar", "naarūpāvacar", "không thuộc cõi không hình sắc")),                             # ^1-M2-95
    ("Pariyāpanna", ("pariyāpann", "pariyāpann", "nằm trong các cõi tồn tại"),
     ("apariyāpann", "apariyāpann", "không nằm trong các cõi tồn tại")),                              # ^1-M2-96
    ("Niyyānika", ("niyyānik", "niyyānik", "dẫn đến giải thoát"),
     ("aniyyānik", "aniyyānik", "không dẫn đến giải thoát")),                                         # ^1-M2-97
    ("Niyata", ("niyat", "niyat", "cố định"), ("aniyat", "aniyat", "không cố định")),                  # ^1-M2-98
    ("Sauttara", ("sauttar", "sauttar", "còn có điều cao hơn"),
     ("anuttar", "anuttar", "không có điều gì cao hơn")),                                             # ^1-M2-99
    ("Saraṇa", ("saraṇ", "saraṇ", "có xung đột"), ("araṇ", "araṇ", "không có xung đột")),             # (pi-1 matrix)
]
P_TOKENS = []
for _h, (_pa, _ta, _va), (_pb, _tb, _vb) in PITTHI_PAIRS:
    DUKA_X[_h] = "những gì " + _va                          # coordinator rule (no «là N» member here; = 5-04 / 4-20)
    for _p, _t, _v in ((_pa, _ta, _va), (_pb, _tb, _vb)):
        MEM[_t + "a"] = _v
        PI1_STRINGS.append(f"Các hiện tượng {_v}.")
        if _p != _t:
            P_TOKENS.append((_p, _t))
        S.CAT[_t + "a"] = _v
        for _e in ("aṃ", "añca"):
            S.ACC[_t + _e] = _t + "a"
        S.NOM[_t + "o"] = _t + "a"
        A.X_ADJ[_t + "aṃ"] = _v
        A.X_ADJ[_t + "e"] = _v
        A.X_ADJ[f"ahetukaṃ {_t}aṃ"] = f"{P.AHETUKA}, {_v}"
        A.Y_NP[f"{_t}ā khandhā"] = f"các {K} {_v}"
        A.Y_NP[f"ahetukā {_t}ā khandhā"] = f"các {K} {P.AHETUKA}, {_v}"
        B.nom(f"{_p}o dhammo", S.CAT_NOUN.format(a=_v), True)
        B.dat(f"{_p}assa dhammassa", S.CAT_NOUN.format(a=_v))
        MEMBER_TPL.append((_p + "{E}", _v))
    B.nom(f"{_pa}o ca {_pb}o ca dhammā", S.cats_vi([_ta + "a", _tb + "a"]))
    B.dat(f"{_pa}assa ca {_pb}assa ca dhammassa", S.cats_vi([_ta + "a", _tb + "a"]))
assert not P_TOKENS
MERGE41 = [(re.compile(r"(?<![^\s(–,;…])([Nn])a" + w + " pahātabb"), r"\1a" + w + "pahātabb")
           for w in ("dassanena", "bhāvanāya")] + [
          (re.compile(r"(?<![^\s(–,;…])([" + w[0].upper() + w[0] + "])" + w[1:] + " pahātabb"),
           r"\1" + w[1:] + "pahātabb") for w in ("dassanena", "bhāvanāya")]


def p_tokenize(t):
    for rx, rep in MERGE41:
        t = rx.sub(rep, t)
    return t


def register_members(tpls):
    """B forms of the members (= 3-03 / 3-05 MEMBER_TPL loop)"""
    for _t, _v in tpls:
        npl, nsg, dpl, dsg, apl = (form(_t, c) for c in ("npl", "nsg", "dpl", "dsg", "apl"))
        for _n, _vi, _sg in ((f"{npl} khandhā", f"các {K} {_v}", False),
                             (f"{npl} hetū", f"các gốc rễ {_v}", False),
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
        _head, _last = _t.rsplit(" ", 1) if " " in _t else ("", _t)
        B.nom((_head.replace("{E}", "ā") + " " if _head else "") + _last.replace("{E}", "ādhipati"),
              f"yếu tố chủ đạo {_v}", True)
        B.dat(f"{dpl} khandhānaṃ", f"các {K} {_v}")
        B.dat(f"pacchimānaṃ pacchimānaṃ {dpl} khandhānaṃ", f"các {K} {_v} sau, sau nữa")
        B.ACC[f"{apl} khandhe"] = f"các {K} {_v}"
        B.ACC[f"{apl} pahīne kilese"] = f"các phiền não {_v} đã được dứt bỏ"
        B.ACC[f"vatthuṃ {apl} khandhe"] = f"{VAT}, các {K} {_v}"
        B.NOMY[f"{npl} khandhā"] = f"các {K} {_v}"
        B.SAMANGI_C[_t.replace("{E}", "a")] = _v
        Q.SAMANGI_X[_t.replace("{E}", "a")] = _v


register_members(MEMBER_TPL[-2 * len(PITTHI_PAIRS):])
# ----- the kilesa words with a member («dassanena pahātabbaṃ rāgaṃ» …; = 2-03 KIL_ACC / KIL_NOM, with the Pāli
# two-word stems of this chapter and their negations)
KIL_ACC = {"rāgaṃ": B.ACC["rāgaṃ"], "dosaṃ": B.ACC["dosaṃ"], "mohaṃ": B.ACC["mohaṃ"], "mānaṃ": B.ACC["mānaṃ"],
           "diṭṭhiṃ": B.ACC["diṭṭhiṃ"], "patthanaṃ": B.ACC["patthanaṃ"], "domanassaṃ": B.ACC["domanassaṃ"]}
KIL_NOM = {"rāgo": "rāg", "doso": "dos", "moho": "moh", "māno": "mān"}
for _h, (_pa, _ta, _va), (_pb, _tb, _vb) in PITTHI_PAIRS[:2]:
    for _st, _v in ((_pa, _va), (_pb, _vb)):
        for _w, _wv in KIL_ACC.items():
            B.ACC[f"{_st}aṃ {_w}"] = f"{_wv} {_v}"
        for _w, _r in KIL_NOM.items():
            B.nom(f"{_st}o {_w}", f"{B.KILESA_W[_r]} {_v}", True)
            B.NOMY[f"{_st}o {_w}"] = f"{B.KILESA_W[_r]} {_v}"
            B.dat(f"{_st}assa {_r}assa", f"{B.KILESA_W[_r]} {_v}")
        B.NOMY[f"{_st}aṃ domanassaṃ"] = f"{B.NOMY['domanassaṃ']} {_v}"
        B.ACC[f"{_st}e pahīne kilese"] = B.ACC["pahīne kilese"].replace("các phiền não", f"các phiền não {_v}")
for _st, _v in (("dassanenapahātabbahetuk", MEM["dassanenapahātabbahetuka"]),
                ("nadassanenapahātabbahetuk", MEM["nadassanenapahātabbahetuka"]),
                ("bhāvanāyapahātabbahetuk", MEM["bhāvanāyapahātabbahetuka"]),
                ("nabhāvanāyapahātabbahetuk", MEM["nabhāvanāyapahātabbahetuka"])):
    B.ACC[f"{_st}aṃ rāgaṃ"] = f"{B.KILESA_W['rāg']} {_v}"           # = 2-04
    B.nom(f"{_st}o rāgo", f"{B.KILESA_W['rāg']} {_v}", True)
    B.NOMY[f"{_st}o rāgo"] = f"{B.KILESA_W['rāg']} {_v}"
    B.dat(f"{_st}assa rāgassa", f"{B.KILESA_W['rāg']} {_v}")
    B.NOMY[f"{_st}ā khandhā ca moho ca"] = f"các {K} {_v} và {MOHA}"
    B.nom(f"{_st}ā khandhā ca moho ca", f"các {K} {_v} và {MOHA}")
    B.ACC[f"{_st}e khandhe ca mohañca"] = f"các {K} {_v} và {MOHA}"
    B.ACC[f"vatthuṃ {_st}e khandhe ca mohañca"] = f"{VAT}, các {K} {_v} và {MOHA}"
    B.NOMY[f"{_st}aṃ domanassaṃ"] = f"{B.NOMY['domanassaṃ']} {_v}"
    P.X_FULL[f"ahetukaṃ {_st}aṃ"] = f"một {K} {P.AHETUKA}, {_v}"   # cut short: head noun supplied (= 3-05)
for _w, _wv in (("vicikicchāsahagat", "có sự hoài nghi đi kèm"), ("uddhaccasahagat", UDDH)):   # = 2-04 / 3-04
    B.dat(f"{_w}assa mohassa", f"{MOHA_Q} {_wv}")
    B.dat(f"pacchimassa pacchimassa {_w}assa mohassa", f"{MOHA_Q} {_wv} sau, sau nữa")
B.CLAUSE_RE[:0] = [   # B's clause frames with a two-word subject («dassanenapahātabbo rāgo»; = 2-03)
    (r"(?P<x>.+) ārabbha (?P<y>\S+ \S+) uppajj(?:ati|anti)", "{y} sinh khởi khi lấy {x} làm đối tượng"),
    (r"(?P<x>.+) ārabbha (?P<y>\S+ \S+ ca \S+ ca) uppajj(?:ati|anti)", "{y} sinh khởi khi lấy {x} làm đối tượng"),
    (r"(?P<x>.+) ārabbha (?P<y>\S+ \S+ ca \S+ ca) uppajj(?:ati|anti)", "{y} sinh khởi khi lấy {x} làm đối tượng"),
    (r"taṃ garuṃ katvā (?P<y>\S+ \S+) uppajjati", "{y} sinh khởi khi lấy điều ấy làm điều trân trọng"),
    (r"(?P<y>\S+ \S+) uppajjati", "{y} sinh khởi"),
]
_clause_2 = B.clause


def clause2(c):
    """«taṃ ārabbha dassanenapahātabbo rāgo…» (= 2-03 / 1-03 ARABBHA_SHORT, two-word subject)"""
    m = re.fullmatch(r"(?:(?P<a>.+?)…(?:pe…)? )?(?P<x>\S+ khandhe) aniccato…(?:pe…)? vipass(?:ati|anti)", c.strip())
    if m and m["x"] in B.ACC:              # ^7-35-14 «pubbe samudāciṇṇe…pe… X khandhe aniccato…pe… vipassati»
        see = f"nhìn thấy rõ {B.acc(m['x'])} là vô thường…"         # = the 3-01 / 3-03 rendering of the same cut
        if not m["a"]:
            return see
        a = Q.WORD_ONLY[m["a"]] if m["a"] in Q.WORD_ONLY else clause2(m["a"])
        return a + "… " + see
    c = c.strip()
    pieces =re.split(r"…(?:pe…)?\s*", c)
    if len(pieces) > 2 and re.search(r"(?:musā|pisuṇaṃ|samphaṃ|sandhiṃ|nillopaṃ|ekāgārikaṃ|paradāraṃ)…", c) \
            and not re.search(r"\(|aniccato|garuṃ|upanissāya|paccayena paccayo|assādeti", c):
        try:                               # piece by piece (= 3-01 clause), without B's exponential re-splitting
            out = []
            for p in pieces:
                p = p.strip()
                out.append("" if not p else Q.WORD_ONLY[p] if p in Q.WORD_ONLY else
                           B.acc(p) if p in B.ACC else clause2(p))
            return "… ".join(out).rstrip()
        except (ValueError, KeyError):
            pass
    m = re.fullmatch(r"(?P<x>.+?) (?P<s>\S+)ena cittena aniccato…(?:pe…)? vipass(?:ati|anti)", c)
    if m and m["s"] in STEM_MEM:           # = 2-02 «bằng tâm …, nhìn thấy rõ … là vô thường» (cut)
        return f"{INSTR.format(c=STEM_MEM[m['s']])}, nhìn thấy rõ {B.acc(m['x'])} là vô thường…"
    m = re.fullmatch(r"(?P<x>.+?) (?P<s>\S+)ena cittena garuṃ katvā assādeti abhinandati", c)
    if m and m["s"] in STEM_MEM:           # = 2-02
        return (f"{INSTR.format(c=STEM_MEM[m['s']])}, lấy {B.acc(m['x'])} làm điều trân trọng mà "
                f"{B.VERBS['assādeti abhinandati']}")
    m = re.fullmatch(r"(?:(?P<ar>ariyā) )?(?P<s>\S+)ena cittena(?: (?P<r>.+))?", c)
    if m and m["s"] in STEM_MEM:           # «appītikena cittena dānaṃ…» (= 1-02 / 2-02 «bằng tâm …, …»)
        head = INSTR.format(c=STEM_MEM[m["s"]])
        if m["r"] in ("paccavekkhati", "paccavekkhanti"):
            head = f"quán xét {head}"                                   # = 2-02
        elif m["r"]:
            head += ", " + (B.acc(m["r"]) if m["r"] in B.ACC else clause2(m["r"]))
        return f"{Q.ARIYA}, {head}" if m["ar"] else head
    m = re.fullmatch(r"(?P<x>.+?) upanissāya (?P<r>.+)", c)
    if m:                                  # B «nương tựa vào {x}, {v}» with a clause of this chapter after it
        try:
            return f"nương tựa vào {B.acc(m['x'])}, {clause2(m['r'])}"
        except (KeyError, ValueError):
            pass
    m = re.fullmatch(r"(?P<s>\S+)ā jhānā vuṭṭhahitvā(?: (?P<r>.+))?", c.strip())
    if m and m["s"] in STEM_MEM:           # «avitakkā jhānā vuṭṭhahitvā …» (= 2-02 «sau khi xuất khỏi tầng thiền …»)
        head = f"{dict(B.ADV_PREFIX)['jhānā vuṭṭhahitvā']} {STEM_MEM[m['s']]}"
        return head + (", " + clause2(m["r"]) if m["r"] else "")
    m = re.fullmatch(r"(?P<s>\S+)aṃ jhānaṃ uppādeti", c.strip())
    if m and m["s"] in STEM_MEM:           # = 2-02
        return f"{B.VERBS['jhānaṃ uppādeti']} {STEM_MEM[m['s']]}"
    m = re.fullmatch(r"(?:(?P<ar>ariyā) )?(?P<u>\S+) upanissāya (?P<x>\S+) aniccato…(?:pe…)? vipass(?:ati|anti)", c)
    if m and m["u"] in B.ACC and m["x"] in B.ACC:   # ^7-35-… «ariyā maggaṃ upanissāya saṅkhāre aniccato…pe… vipassanti»
        out = f"nương tựa vào {B.ACC[m['u']]}, nhìn thấy rõ {B.ACC[m['x']]} là vô thường…"
        return f"{Q.ARIYA} {out}" if m["ar"] else out
    m = re.fullmatch(r"(?:(?P<x>taṃ) )?ārabbha (?P<y>\S+ \S+)", c.strip())
    if m and m["y"] in B.NOMY:
        return T3.ARABBHA_SHORT.format(x=B.ACC["taṃ"] + " " if m["x"] else "", y=B.NOMY[m["y"]])
    return _clause_2(c)


B.clause = clause2
# ----- the mental factors that name a pair (vitakka «sự hướng tâm», pīti «sự hân hoan»: core terms / pi-1 members)
STEM_MEM = {st: v for _h, (sa, ta, va), (sb, tb, vb) in PITTHI_PAIRS for st, v in ((sa, va), (sb, vb))}
FACTOR = [   # (nom, acc, dat, Vietnamese, the two pair stems, «purima» / «pacchima» forms)
    ("vitakko", "vitakkaṃ", "vitakkassa", "sự hướng tâm", ("savitakk", "avitakk"), "purimo purimo",
     "pacchimassa pacchimassa"),
    ("pīti", "pītiṃ", "pītiyā", "sự hân hoan", ("sappītik", "appītik"), "purimā purimā", "pacchimāya pacchimāya"),
    ("sukhaṃ", "sukhaṃ", "sukhassa", "hạnh phúc", ("sukhasahagat", "nasukhasahagat"), "purimaṃ purimaṃ",
     "pacchimassa pacchimassa"),                                  # pi-1 sukhasahagata «có hạnh phúc đi kèm»
    ("upekkhā", "upekkhaṃ", "upekkhāya", "sự bình thản", ("upekkhāsahagat", "naupekkhāsahagat"), "purimā purimā",
     "pacchimāya pacchimāya"),                                    # pi-1 upekkhāsahagata «có sự bình thản đi kèm»
]
CJ = {f[0]: (f[0][:-1] + "ñca" if f[0].endswith("ṃ") else f[0] + " ca") for f in FACTOR}   # «sukhañca», «pīti ca»
for _n, _a, _d, _fv, _sts, _pur, _pac in FACTOR:
    A.Y_NP.update({_n: _fv, _n + " ca": _fv, f"{_n} cittasamuṭṭhānañca rūpaṃ": f"{_fv} và {S.CITTASAMUTTHANA}",
                   f"{CJ[_n]} cittasamuṭṭhānañca rūpaṃ": f"{_fv} và {S.CITTASAMUTTHANA}"})
    P.X_FULL.update({_a: _fv, f"ahetukaṃ {_a}": f"{_fv} {P.AHETUKA}"})
    if _n not in B.LEX:
        B.nom(_n, _fv, True)
    B.nom(f"{_pur} {_n}", f"{_fv} trước, trước nữa", True)
    B.NOMY.setdefault(_n, _fv)
    B.ACC.setdefault(_a, _fv)
    for _x in (_d, _d + " ca"):
        B.dat(_x, _fv)
    B.dat(f"{_pac} {_d}", f"{_fv} sau, sau nữa")
    for _st in _sts:
        _v = STEM_MEM[_st]
        for _p, _vi, _sg in ((f"{_st}ā khandhā ca {CJ[_n]}", f"các {K} {_v} và {_fv}", False),
                             (f"{_st}o eko khandho ca {CJ[_n]}", f"một {K} {_v} và {_fv}", False),
                             (f"purimā purimā {_st}ā khandhā ca {CJ[_n]}", f"các {K} {_v} và {_fv} trước, trước nữa",
                              False)):
            B.nom(_p, _vi, _sg)
        B.NOMY[f"{_st}ā khandhā ca {CJ[_n]}"] = f"các {K} {_v} và {_fv}"
        B.ACC[f"{_st}e khandhe ca {_a[:-1]}ñca"] = f"các {K} {_v} và {_fv}"
        B.ACC[f"vatthuṃ {_st}e khandhe ca {_a[:-1]}ñca"] = f"{VAT}, các {K} {_v} và {_fv}"
for _st, _v in STEM_MEM.items():   # the member after B's nouns (= 2-02 «sự chuyển đổi dòng dõi có …»)
    for _f, _base in (("gotrabhussa", "gotrabhussa"), ("vodānassa", "vodānassa"), ("maggassa", "maggassa"),
                      ("phalassa", "phalassa"), ("vuṭṭhānassa", "vuṭṭhānassa")):
        B.dat(f"{_st}assa {_f}", f"{B.LEX[_base][1]} {_v}")
    B.dat(f"{_st}āya phalasamāpattiyā", f"{B.LEX['phalasamāpattiyā'][1]} {_v}")
    for _w in ("jhānaṃ", "saddhaṃ", "sīlaṃ", "paññaṃ", "maggaṃ", "phalaṃ", "gotrabhuṃ", "vodānaṃ"):
        if _w in B.ACC:
            B.ACC[f"{_st}aṃ {_w}"] = f"{B.ACC[_w]} {_v}"
    B.nom(f"{_st}ā saddhā", f"niềm tin {_v}", True)
for _st, _v in STEM_MEM.items():   # more noun phrases with a member (1-02 / 2-02 words)
    A.X_ADJ[f"ahetuke {_st}e"] = f"{P.AHETUKA}, {_v}"                         # = 2-03
    B.nom(f"{_st}aṃ cuticittaṃ", f"tâm lúc chết {_v}", True)                   # cuticitta (1-02)
    B.dat(f"{_st}assa upapatticittassa", f"tâm tái sinh {_v}")                 # upapatticitta (1-02)
    B.nom(f"{_st}o maggo", f"{B.LEX['maggo'][1]} {_v}", True)
    for _w in ("gotrabhu", "anulomaṃ"):
        B.nom(f"{_st}aṃ {_w}", f"{B.LEX[_w][1]} {_v}", True)
    B.dat(f"vipākānaṃ {_st}ānaṃ khandhānaṃ", f"các {K} là quả của nghiệp và {_v}")   # = 2-03 VIPAKA_AND
for _st, _v in STEM_MEM.items():   # the kilesa words with a member, for every pair here (= 2-03 / 2-04)
    for _w, _wv in KIL_ACC.items():
        B.ACC.setdefault(f"{_st}aṃ {_w}", f"{_wv} {_v}")
    for _w, _r in KIL_NOM.items():
        if f"{_st}o {_w}" not in B.LEX:
            B.nom(f"{_st}o {_w}", f"{B.KILESA_W[_r]} {_v}", True)
        B.NOMY.setdefault(f"{_st}o {_w}", f"{B.KILESA_W[_r]} {_v}")
        if f"{_st}assa {_r}assa" not in B.LEX:
            B.dat(f"{_st}assa {_r}assa", f"{B.KILESA_W[_r]} {_v}")
    B.NOMY.setdefault(f"{_st}aṃ domanassaṃ", f"{B.NOMY['domanassaṃ']} {_v}")
    Q.WORD_ONLY.setdefault(f"{_st}ā jhānā", f"{Q.WORD_ONLY['jhānā']} {_v}")       # cut (3-01 «từ tầng thiền»)
for _n, _a, _d, _fv, _sts, _pur, _pac in FACTOR:
    for _st in _sts:
        _v = STEM_MEM[_st]
        for _tail, _tv in (("kabaḷīkāro āhāro ca", "thức ăn trong vai trò dưỡng chất"),
                           ("rūpajīvitindriyañca", "năng lực sống thuộc vật chất"), ("mahābhūtā ca", f"các {MB}"),
                           ("vatthu ca", VAT)):
            B.nom(f"{_st}ā khandhā ca {CJ[_n]} {_tail}", f"các {K} {_v}, {_fv} và {_tv}")
    B.ACC[f"senāsanaṃ {_a}"] = f"{B.SENASANA}, {_fv}"          # two objects side by side (= 3-04 «senāsanaṃ mohaṃ»)
    B.nom(f"senāsanaṃ {CJ[_n]}", f"{B.SENASANA} và {_fv}")      # «saddhā…pe… senāsanaṃ vitakko ca» (subjects)
    B.nom(f"āvajjanā ca {CJ[_n]}", f"{B.AVAJJANA} và {_fv}")
    for _st in _sts:
        B.nom(f"{_st}aṃ bhavaṅgañca {CJ[_n]}", f"{B.BHAVANGA} {STEM_MEM[_st]} và {_fv}")
B.nom("sukhasahagataṃ kāyaviññāṇañca sukhañca", f"{V2.KV} và hạnh phúc")   # 1-02 / 2-02 KV + sukha (^7-35-…)
KUSAKU = B.LEX["pītisahagataṃ kusalākusalaṃ"][1].replace(" " + STEM_MEM["pītisahagat"], "")   # = 2-02
for _n, _a, _d, _fv, _sts, _pur, _pac in FACTOR:
    A.Y_NP[CJ[_n]] = _fv
    for _p in (f"{CJ[_n]} sampayuttakā khandhā ca", f"{CJ[_n]} sampayuttakā ca khandhā"):
        B.nom(_p, f"{_fv} và {SAMP_SG}")
        B.NOMY[_p] = f"{_fv} và {SAMP_SG}"
        A.Y_NP[_p] = f"{_fv} và {SAMP_SG}"   # «upekkhā ca sampayuttakā khandhā ca»: «nó» after one (harmonise 2026-11-27)
    A.Y_NP[f"{_n} sampayuttakā ca khandhā"] = f"{_fv} và {SAMP_SG}"   # «vatthuṃ paṭicca vitakko sampayuttakā ca khandhā»
    for _st in _sts:
        B.nom(f"{_st}aṃ kusalākusalañca {CJ[_n]}", f"{KUSAKU} {STEM_MEM[_st]} và {_fv}")
        B.nom(f"purimā purimā {_st}ā khandhā ca {CJ[_n]}", f"các {K} {STEM_MEM[_st]} và {_fv} trước, trước nữa")
        B.ACC[f"{_st}e khandhe ca {_a[:-1]}ñca"] = f"các {K} {STEM_MEM[_st]} và {_fv}"
for _st, _v in STEM_MEM.items():
    B.nom(f"{_st}aṃ kusalākusalaṃ", f"{KUSAKU} {_v}", True)
    B.nom(f"purimā purimā {_st}ā", f"các {K} {_v} trước, trước nữa")   # ^7-35-… «…ā…pe…» (khandhā cut; supplied)
for _k in [k for k in B.LEX if k.endswith("jhānassa parikammaṃ")]:   # «dutiyassa jhānassa parikammañca vitakko ca»
    for _n, _a, _d, _fv, _sts, _pur, _pac in FACTOR:
        B.nom(_k[:-1] + "ñca " + _n + " ca", f"{B.LEX[_k][1]} và {_fv}")
for _st, _v in STEM_MEM.items():
    B.dat(f"{_st}assa bhavaṅgassa", f"{B.BHAVANGA} {_v}")
    B.nom(f"{_st}ā vipākamanoviññāṇadhātu", f"yếu tố ý thức là quả của nghiệp {_v}", True)
    for _n, _a, _d, _fv, _sts, _pur, _pac in FACTOR:
        if _st in _sts:
            B.nom(f"{_st}ā vipākamanoviññāṇadhātu ca {CJ[_n]}", f"yếu tố ý thức là quả của nghiệp {_v} và {_fv}")
    B.nom(f"{_st}aṃ phalaṃ", f"{B.LEX['phalassa'][1]} {_v}", True)
    B.nom(f"{_st}aṃ bhavaṅgaṃ", f"{B.BHAVANGA} {_v}", True)
    B.dat(f"{_st}āya saddhāya", f"{B.LEX['saddhāya'][1]} {_v}")
    B.dat(f"{_st}āya vipākamanoviññāṇadhātuyā", f"yếu tố ý thức là quả của nghiệp {_v}")   # 1-02 / coordinator
assert B.LEX["pītisahagatāya vipākamanoviññāṇadhātuyā"][1].startswith("yếu tố ý thức là quả của nghiệp")   # = 2-02
for _k in ("musā bhaṇati", "pisuṇaṃ bhaṇati", "samphaṃ palapati", "sandhiṃ chindati", "nillopaṃ harati",
           "ekāgārikaṃ karoti", "paripanthe tiṭṭhati", "paradāraṃ gacchati", "gāmaghātaṃ karoti"):
    Q.WORD_ONLY.setdefault(_k.split()[0], B.VERBS[_k])      # ^7-35-155 «musā…pe… pisuṇaṃ…pe…» (verb cut; B's whole phrase)
Q.WORD_ONLY.setdefault("abhiññaṃ",B.VERBS["abhiññaṃ uppādeti"].replace("làm phát sinh ", ""))   # cut «abhiññaṃ…pe…»
P.X_FULL["vicikicchāsahagataṃ uddhaccasahagataṃ upekkhaṃ"] =f"sự bình thản {VU}"   # ^7-35-… (A «… hay …»)
for _n, _a, _d, _fv, _sts, _pur, _pac in FACTOR:
    B.nom(f"{CJ[_n]} sampayuttakā ca khandhā", f"{_fv} và {SAMP_SG}")
    B.NOMY[f"{CJ[_n]} sampayuttakā ca khandhā"] = f"{_fv} và {SAMP_SG}"
    for _st in _sts:
        B.nom(f"{_st}aṃ cuticittañca {CJ[_n]}", f"tâm lúc chết {STEM_MEM[_st]} và {_fv}")
Q.WORD_ONLY["vipassanaṃ"] = B.VERBS["vipassanaṃ uppādeti"].replace("làm phát sinh ", "")   # cut «vipassanaṃ…pe…»
Q.WORD_ONLY["maggaṃ"] = B.VERBS["maggaṃ uppādeti"].replace("làm phát sinh ", "")
INSTR = "bằng tâm {c}"                                       # <member>ena cittena (= 1-02 / 2-02)
Q.WORD_ONLY["dibbena"] = "bằng thiên nhãn"                   # ^7-35-80 «dibbena…pe…» (cakkhunā cut; supplied, B words)
B.CLAUSE["dibbena"] = Q.WORD_ONLY["dibbena"]
Q.WORD_ONLY["uposathakammaṃ katvā"] =B.DANA.split(", ")[2]   # «uposathakammaṃ katvā…pe…» (cut; = 3-03 words)
B.CLAUSE["uposathakammaṃ katvā"] = Q.WORD_ONLY["uposathakammaṃ katvā"]
A.Y_NP["cittasamuṭṭhānañca"] = S.CITTASAMUTTHANA            # ^7-35-1 «…cittasamuṭṭhānañca…pe…» (rūpaṃ cut; supplied)
A.Y_NP["cittasamuṭṭhānaṃ"] = S.CITTASAMUTTHANA              # ^7-35-6 «… paccayā cittasamuṭṭhānaṃ.» (rūpaṃ missing)
B.LEX_KEYS[:] = sorted(B.LEX, key=len, reverse=True)

# ================================================================ notes
KATABBA, PARIPUNNA, NINNANA, SIMILAR = Q.KATABBA, Q.PARIPUNNA, Q.NINNANA, Q.SIMILAR
PATICCA_VARA, EVAM_G, GANANA, PANHA = Q.PATICCA_VARA, Q.EVAM_G, C.GANANA, Q.PANHA
VARA, VARA_ALL = G5.VARA, Q.VARA_ALL
CAKKA = Q.NOTE_01["cakkaṃ"]                                  # «vòng xoay»
SAMKHITTA = A.SAMKHITTA[:-1]                                 # «Đã được tóm lược»
SAMKH = low(SAMKHITTA)
VITTHARETABBA = G5.VITTHARETABBA                             # «nên được trình bày chi tiết»
MULA, PUCCHITABBA = Q.MULA, Q.PUCCHITABBA                    # «điểm khởi đầu», «nên được hỏi» (3-01)
GANANA2 = H4.GANANA2                                         # itare dve gaṇanā «hai cách đếm còn lại» (3-04)
MATIKA = G5.MATIKA                                           # anulomamātikā «ma trận của chiều thuận» (3-04 / 3-05)
LOKIYA_DUKA = G5.LOKIYA_DUKA                                 # pi-2 «bộ đôi về thế gian» (coordinator rule)
LOKUTTARA = G5.LOKUTTARA                                     # lokuttaraṃ «phần vượt thế gian» (3-03)
KILESA_DUKA = low(S.DUKA_NAME.format(x=W))                   # kilesaduka «bộ đôi về phiền não»
GHATANA_N = P.GHATANA_N                                      # ghaṭanā «các kết hợp» (B)
ADHI2 = "hai loại chủ đạo"                                   # dve adhipati (B labels «chủ đạo theo …»)
AMASANA = "sự đề cập"                                        # āmasanaṃ (= 5-04)
vara_list = G5.vara_list


def chain_cat(k):
    return low(S.CHAIN_FROM.format(c=S.CAT_NOUN.format(a=MEM[k])))      # = 3-01 / 3-03 chain_cat


def ghatana(c):
    return f"{GHATANA_N} với {S.cond_name(c)}"                          # B heading «Các kết hợp với điều kiện X»


NOTE_41 = {
    # Paṭicca family
    "cakkaṃ, saṃkhittaṃ": f"{CAKKA}, {SAMKH}",
    "arūpe dosamūlakaṃ natthi": f"{A.ARUPE} không có {low(S.CHAIN_FROM.format(c=DEF['dos']))}",
    "evaṃ navapi pañhā kātabbā": f"cả chín {PANHA} đều {KATABBA} như vậy",
    "Evaṃ sabbe paccayā kātabbā.": f"Tất cả các {S.PACCAYA} {KATABBA} như vậy.",          # = 3-03
    "Ārammaṇapaccaye nokilesamūle pañca viññāṇā kātabbā.":
        f"Ở {S.cond_name('ārammaṇa')}, trong {chain_cat('nokilesa')}, năm loại thức {KATABBA}.",
    "Cakkaṃ. Evaṃ nava pañhā kātabbā.": f"{cap(CAKKA)}. Chín {PANHA} {KATABBA} như vậy.",   # = 3-05 / 3-03
    "evaṃ nahetupañhā cattāri kātabbā.": f"bốn {PANHA} của {S.cond_neg_name('hetu')} {KATABBA} như vậy.",
    "yathā lokiyadukaṃ, evaṃ ninnānākaraṇaṃ.": f"như {LOKIYA_DUKA}, cũng vậy, {NINNANA}.",   # = 3-01 «như …, cũng vậy»
    "Yathā lokiyadukaṃ, evaṃ ninnānākaraṇaṃ.": f"Như {LOKIYA_DUKA}, cũng vậy, {NINNANA}.",
    "Kilesasampayuttadukaṃ saṃkiliṭṭhadukasadisaṃ, ninnānākaraṇaṃ.":
        f"{S.DUKA_NAME.format(x=DUKA_X['Kilesasampayutta'])} {SIMILAR.format(x=duka_low('Saṃkiliṭṭha'))}, {NINNANA}.",
    ("Evaṃ paṭiccavāropi sahajātavāropi paccayavāropi nissayavāropi saṃsaṭṭhavāropi sampayuttavāropi "
     "kilesadukasadisā. Ninnānākaraṇaṃ. Āmasanaṃ nānaṃ."):
        (f"Như vậy, cả {join_and([PATICCA_VARA] + VARA_ALL)} đều {SIMILAR.format(x=KILESA_DUKA)}. "
         f"{cap(NINNANA)}. {cap(AMASANA)} thì khác."),
    "Kilesasaṃkiliṭṭhadukasadisaṃ ninnānākaraṇaṃ, sabbe vārā.":
        f"{cap(SIMILAR.format(x=duka_low('Kilesasaṃkiliṭṭha')))}, {NINNANA}, tất cả các mục.",
    # Pañhāvāro
    "Mūlaṃ pucchitabbaṃ.": f"{cap(MULA)} {PUCCHITABBA}.",                                  # = 3-01 (+ «.»)
    "Mūlaṃ kātabbaṃ.": f"{cap(MULA)} {KATABBA}.",                                          # = 3-01 (+ «.»)
    "ārammaṇādhipatiyeva": f"chỉ có {B.LABELS['ārammaṇādhipati']}",                       # 3-01 «…yeva» «chỉ có»
    "saṃkhittaṃ. Vitthāretabbaṃ.": f"{SAMKH}. {cap(VITTHARETABBA)}.",                      # = 3-03 / 3-04 (+ «.»)
    "saṃkhittaṃ. Sahajātaṃ sahajātasadisaṃ, purejātaṃ purejātasadisaṃ.":
        (f"{SAMKH}. {cap(B.LABELS['sahajātaṃ'])} {SIMILAR.format(x=S.cond_name('sahajāta'))}, "
         f"{B.LABELS['purejātaṃ']} {SIMILAR.format(x=S.cond_name('purejāta'))}."),
    "sahajātaṃ sahajātasadisaṃ, purejātaṃ purejātasadisaṃ.":
        (f"{B.LABELS['sahajātaṃ']} {SIMILAR.format(x=S.cond_name('sahajāta'))}, "
         f"{B.LABELS['purejātaṃ']} {SIMILAR.format(x=S.cond_name('purejāta'))}."),
    "anulomamātikā kātabbā": f"{MATIKA} {KATABBA}",
    "evaṃ cattāri, kilesadukasadisaṃ.": f"như vậy có bốn, {SIMILAR.format(x=KILESA_DUKA)}.",
    "itare dve kilesadukasadisā, ghaṭanārammaṇāpi kilesadukasadisā":
        (f"hai trường hợp còn lại {SIMILAR.format(x=KILESA_DUKA)}, cả {ghatana('ārammaṇa')} cũng "
         f"{SIMILAR.format(x=KILESA_DUKA)}"),
    "Itare dvepi kilesadukasadisā. Ghaṭanādhipatipi.":
        (f"Cả hai trường hợp còn lại cũng {SIMILAR.format(x=KILESA_DUKA)}. Cả {ghatana('adhipati')} "
         f"cũng vậy."),
    "kilesadukasadisā": SIMILAR.format(x=KILESA_DUKA),
    ("Itare dve anantarā kilesadukasadisā, ninnānākaraṇā. Ghaṭanānantarampi sabbe paccayā kilesadukasadisā, "
     "ninnānākaraṇā. Upanissaye lokuttaraṃ natthi, idaṃ dukaṃ kilesadukasadisaṃ, ninnānākaraṇaṃ."):
        (f"Hai trường hợp {S.cond_name('anantara')} còn lại {SIMILAR.format(x=KILESA_DUKA)}, {NINNANA}. Cả "
         f"{ghatana('anantara')}, tất cả các {S.PACCAYA} đều {SIMILAR.format(x=KILESA_DUKA)}, {NINNANA}. Ở "
         f"{S.cond_name('upanissaya')} không có {LOKUTTARA}, bộ đôi này {SIMILAR.format(x=KILESA_DUKA)}, "
         f"{NINNANA}."),
    "Itarepi tīṇi kātabbā.": f"Ba trường hợp còn lại cũng {KATABBA}.",
    "Dve adhipati tīṇipi kātabbā, itare dvepi tīṇi kātabbā.":
        f"Với {ADHI2}, cả ba đều {KATABBA}, với cả hai trường hợp còn lại, ba trường hợp {KATABBA}.",
    "navapi kātabbā, āvajjanāpi vuṭṭhānampi natthi":
        f"cả chín đều {KATABBA}, không có cả {B.AVAJJANA} lẫn {B.VUTTHANA}",              # = 3-03
    "Navapi, tīṇiyeva padā kātabbā.": f"Cả chín, chỉ ba thuật ngữ {KATABBA}.",
    "purejātapaccayo pacchājātapaccayopi natthi":
        f"không có {S.cond_name('purejāta')} và cả {S.cond_name('pacchājāta')}",
    "yāva ajjhattikā mahābhūtā": f"cho đến các {MB} thuộc phần bên trong",              # = 3-07 / 3-08
    "kusalattikasadisaṃ": SIMILAR.format(x=low(S.translate_heading_text("Kusalattikaṃ"))),
}
for _v in ("Sahajātavāro", "Paccayavāro", "Nissayavāro", "Saṃsaṭṭhavāro", "Sampayuttavāro"):   # = 3-04
    NOTE_41[f"Evaṃ itare dve gaṇanāpi {_v[0].lower() + _v[1:-1]}opi kātabbo."] = \
        f"Như vậy, cả {GANANA2} lẫn {VARA[_v]} đều {KATABBA}."              # = 3-07 (same Pāli)
    NOTE_41[f"Itare dve gaṇanāpi {_v[0].lower() + _v[1:-1]}opi kātabbo."] = \
        f"Cả {GANANA2} lẫn {VARA[_v]} đều {KATABBA}."                       # harmonise: the 3-07 form without «Evaṃ»
ANU_PAT = SIMILAR.format(x=f"{low(C.MODE['anulomaṃ'])} của {PATICCA_VARA}")   # anulomapaṭiccasadisā
CHANDA_SAKA ="sự tham đắm do ý muốn đối với tài sản của mình"   # sakabhaṇḍe chandarāgo (= 2-03)
DPH_SIM = SIMILAR.format(x=duka_low("Dassanenapahātabbahetuka"))
for _k in ("Evaṃ paṭiccavāropi sahajātavāropi paccayavāropi nissayavāropi saṃsaṭṭhavāropi sampayuttavāropi "
           "dassanenapahātabbahetukadukasadisā.",):
    NOTE_41[_k] = f"Như vậy, cả {join_and([PATICCA_VARA] + VARA_ALL)} đều {DPH_SIM}."
NOTE_41["Uddhaccasahagato moho vicikicchāsahagatamohaṭṭhāne ṭhapetabbo."] = \
    f"{cap(MOHA_Q)} {UDDH} nên được đặt vào chỗ của {MOHA_Q} có sự hoài nghi đi kèm."
NOTE_41[("Evaṃ paṭiccavāropi sahajātavāropi paccayavāropi nissayavāropi saṃsaṭṭhavāropi sampayuttavāropi "
         "dassanenapahātabbahetukadukasadisā. Uddhaccasahagato moho vicikicchāsahagatamohaṭṭhāne ṭhapetabbo.")] = (
    f"Như vậy, cả {join_and([PATICCA_VARA] + VARA_ALL)} đều {DPH_SIM}. {cap(MOHA_Q)} {UDDH} nên được đặt vào chỗ "
    f"của {MOHA_Q} có sự hoài nghi đi kèm.")
_SAPP = duka_low("Sappītika")
_N1694 = [
    ("Evaṃ itare dve gaṇanāpi sahajātavāropi paṭiccavārasadisā.",
     f"Như vậy, cả {GANANA2} lẫn {VARA['Sahajātavāro']} đều {SIMILAR.format(x=PATICCA_VARA)}."),
    ("Paccayavāre pavattipi paṭisandhipi vitthāretabbā, yathā sappītikadukapaccayavārapaccanīyepi pavatte vatthu ca "
     "vitthāretabbaṃ, yathā sappītikaduke ekoyeva moho, evaṃ itare dve gaṇanāpi nissayavāropi saṃsaṭṭhavāropi "
     "sampayuttavāropi yathā sappītikadukaṃ, evaṃ kātabbaṃ.",
     f"Trong {VARA['Paccayavāro']}, cả {P.PAVATTI} lẫn {C.PATISANDHI_N} đều {VITTHARETABBA}, như trong "
     f"{low(C.MODE['paccanīyaṃ'])} của {VARA['Paccayavāro']} trong {_SAPP}, cả {VAT} trong {P.PAVATTI} cũng "
     f"{VITTHARETABBA}, như trong {_SAPP} chỉ có một {MOHA}, cũng vậy, cả "
     f"{join_and([GANANA2, VARA['Nissayavāro'], VARA['Saṃsaṭṭhavāro'], VARA['Sampayuttavāro']])} đều {KATABBA} "
     f"như {_SAPP}."),
]
for _k, _v in _N1694:
    NOTE_41[_k] = _v
NOTE_41[" ".join(k for k, _ in _N1694)] = " ".join(v for _, v in _N1694)
DASSANA_DUKA = duka_low("Dassanenapahātabba")               # dassanaduka (the first pair of the Piṭṭhiduka)
REF_BHAVANA = "phần về những gì " + MEM["bhāvanāyapahātabba"]             # bhāvanā as a reference (= 2-03 REF_D «phần về những gì …»)
NOTE_41.update({
    "Vatthupurejātaṃ saṃkhittaṃ.": f"{cap(B.LABELS['vatthupurejātaṃ'])} {SAMKH}.",
    "dassanenapahātabbahetukadukasadisā": SIMILAR.format(x=duka_low("Dassanenapahātabbahetuka")),
    "ārabbha dassanenapahātabbahetukadukasadisā":
        f"theo cách lấy làm đối tượng, {SIMILAR.format(x=duka_low('Dassanenapahātabbahetuka'))}",
    "ghaṭanārammaṇā tīṇipi kātabbā": f"cả ba {ghatana('ārammaṇa')} đều {KATABBA}",
    "ghaṭanūpanissayāpi tīṇipi kātabbā": f"cả ba {ghatana('upanissaya')} cũng {KATABBA}",
    ("Anantarapaccaye nabhāvanāyapahātabbahetukakāraṇā vicikicchāsahagato moho na kātabbo, uddhaccasahagato moho "
     "kātabbo."):
        (f"Ở {S.cond_name('anantara')}, vì lý do {S.CAT_NOUN.format(a=MEM['nabhāvanāyapahātabbahetuka'])}, "
         f"{MOHA_Q} có sự hoài nghi đi kèm không nên được làm, {MOHA_Q} {UDDH} {KATABBA}."),
    "nabhāvanāyapahātabbabhājanakāraṇe nānākkhaṇikā labbhati":
        (f"do phần phân chia về {S.CAT_NOUN.format(a=MEM['nabhāvanāyapahātabba'])}, có được loại "
         f"{B.LABELS['nānākkhaṇikā']}"),
    ("Saṃkhittaṃ. Yathā dassanenapahātabbahetukadukaṃ evaṃ bhāvanāyapahātabbahetukapaccayāpi paccanīyāpi vibhāgopi "
     "gaṇanāpi ninnānākaraṇā."):
        (f"{SAMKHITTA}. Như {duka_low('Dassanenapahātabbahetuka')}, ở {duka_low('Bhāvanāyapahātabbahetuka')} "
         f"cũng vậy, cả các {S.PACCAYA}, {low(C.MODE['paccanīyaṃ'])}, {G5.VIBHAGA} lẫn {GANANA} đều {NINNANA}."),
    "Parantena sakabhaṇḍachandarāgopi kātabbo.":
        f"Ở phần sau, cả {CHANDA_SAKA} cũng {KATABBA}.",
    "Parantena \"sakabhaṇḍachandarāgo\"ti kātabbaṃ.":
        f"Ở phần sau, {KATABBA} thành “{CHANDA_SAKA}”.",
    "sahajātāpi nānākkhaṇikāpi kātabbā§E§ dve nānākkhaṇikā":
        (f"cả {B.LABELS['sahajātā']} lẫn {B.LABELS['nānākkhaṇikā']} đều {KATABBA}… hai trường hợp "
         f"{B.LABELS['nānākkhaṇikā']}"),
    "saṃkhittaṃ. Savitakkadukasadisaṃ kātabbaṃ.":
        f"{SAMKH}. {cap(KATABBA)} {SIMILAR.format(x=duka_low('Savitakka'))}.",
    "Yāva asaññasattā": cap(Q.YAVA_ASANNA),
    ("saṃkhittaṃ. Pañcapi pañhā kātabbā. Yathā niyyānikadukaṃ evaṃ paṭiccavāropi sahajātavāropi paccayavāropi "
     "nissayavāropi saṃsaṭṭhavāropi sampayuttavāropi kātabbā, ninnānākaraṇaṃ āmasanaṃ nānaṃ"):
        (f"{SAMKH}. Cả năm {PANHA} đều {KATABBA}. Như {duka_low('Niyyānika')}, cả "
         f"{join_and([PATICCA_VARA] + VARA_ALL)} đều {KATABBA} như vậy, {NINNANA}, {AMASANA} thì khác"),
    "niyyānikadukasadisā ninnānākaraṇā": f"{SIMILAR.format(x=duka_low('Niyyānika'))}, {NINNANA}",
    "arūpadukasadisaṃ": SIMILAR.format(x=duka_low("Arūpāvacara")),
    "arūpāvacaradukasadisaṃ": SIMILAR.format(x=duka_low("Arūpāvacara")),
    "Yathā cūḷantaraduke lokiyadukasadisaṃ ninnānākaraṇaṃ.":
        f"{cap(SIMILAR.format(x=f'{LOKIYA_DUKA} {G5.CULA}'))}, {NINNANA}.",          # yathā + -sadisaṃ (= 3-01)
    "cattāri": C.CASES.format(n=S.NUMW["cattāri"]),
    "arūpadukasadisā": SIMILAR.format(x=duka_low("Arūpāvacara")),
    "Yāva ajjhattikā mahābhūtā.": f"Cho đến các {MB} thuộc phần bên trong.",
    "Pañca pañhā arūpāvacaradukasadisā": f"Năm {PANHA} {SIMILAR.format(x=duka_low('Arūpāvacara'))}",
    "anulomapaṭiccasadisā.": ANU_PAT + ".",
    "Pañca pañhā arūpāvacaradukasadisā, anulomapaṭiccasadisā.":
        f"Năm {PANHA} {SIMILAR.format(x=duka_low('Arūpāvacara'))}, {ANU_PAT}.",
    "yathā arūpāvacaradukassa paccayavāropi evaṃ kātabbo":
        f"{VARA['Paccayavāro']} cũng {KATABBA} như của {duka_low('Arūpāvacara')}",
    "saṃsaṭṭhavārepi dve pañhā kātabbā sabbattha.":
        f"cả trong {VARA['Saṃsaṭṭhavāro']}, ở mọi chỗ hai {PANHA} {KATABBA}.",
    "Evaṃ itare dve gaṇanāpi nissayavāropi kātabbo, saṃsaṭṭhavārepi dve pañhā kātabbā sabbattha.":
        (f"Như vậy, cả {GANANA2} lẫn {VARA['Nissayavāro']} đều {KATABBA}, cả trong {VARA['Saṃsaṭṭhavāro']}, "
         f"ở mọi chỗ hai {PANHA} {KATABBA}."),
    "Evaṃ itare dve gaṇanāpi nissayavāropi kātabbo": f"Như vậy, cả {GANANA2} lẫn {VARA['Nissayavāro']} đều {KATABBA}",
    "anulomamātikā gahetabbā": f"{MATIKA} nên được lấy",
    "anulome navapi pañhā.": f"ở {low(C.MODE['anulomaṃ'])} có cả chín {PANHA}.",
    "Sappītikadukasadisaṃ, anulome navapi pañhā.":
        f"{cap(SIMILAR.format(x=duka_low('Sappītika')))}, ở {low(C.MODE['anulomaṃ'])} có cả chín {PANHA}.",
    "Imāni paccayāni sappītikakaraṇena vibhajitabbāni.":
        f"Các {S.PACCAYA} này {P.VIBHAJITABBA} theo cách làm của {duka_low('Sappītika')}.",
    "itare dve pākatikā": "hai trường hợp còn lại theo cách thông thường",
    "mūlaṃ kātabbaṃ": f"{MULA} {KATABBA}",
    "Evaṃ imampi dukaṃ kātabbaṃ, ninnānākaraṇaṃ.": f"Bộ đôi này cũng {KATABBA} như vậy, {NINNANA}.",
    "arūpadukasadisā kātabbā, āmasanā nānāpadāyeva":
        f"{KATABBA} {SIMILAR.format(x=duka_low('Arūpāvacara'))}, {AMASANA} chỉ ở các thuật ngữ khác nhau",
    ("Evaṃ paccanīyavibhaṅgopi gaṇanāpi sappītikadukasadisaṃ kātabbaṃ, yadipi vimati atthi anulomaṃ passitvā "
     "gaṇetabbaṃ."):
        (f"Như vậy, cả phần phân tích theo {low(C.MODE['paccanīyaṃ'])} lẫn cách đếm đều {KATABBA} "
         f"{SIMILAR.format(x=duka_low('Sappītika'))}, dù có điều nghi ngờ, nên đếm sau khi đã xem "
         f"{low(C.MODE['anulomaṃ'])}."),
    "Sappītikadukasadisaṃ": cap(SIMILAR.format(x=duka_low("Sappītika"))),
    "sappītikadukasadisā": SIMILAR.format(x=duka_low("Sappītika")),
    "yathā savitakkadukasadisaṃ paccayavāre nānākaraṇaṃ.":
        f"{SIMILAR.format(x=duka_low('Savitakka'))}, trong {VARA['Paccayavāro']} có {C.NANAKARANA}.",
    "\"Upekkha\"nti navapi pañhā kātabbā, paṭisandhipavattipi vatthupi.":
        (f"Cả chín {PANHA} đều {KATABBA} thành “sự bình thản”, cả {C.PATISANDHI_N}, {P.PAVATTI} lẫn "
         f"{VAT}."),
    "Evaṃ navapi pañhā pavattipaṭisandhiyo yathā savitakkadukassa evaṃ kātabbā.":
        (f"Cả chín {PANHA}, {P.NOTE_04['pavattipaṭisandhi']}, đều {KATABBA} như vậy, như của "
         f"{duka_low('Savitakka')}."),
    "Tīṇiyeva moho, pavatte vatthupi kātabbā.":
        f"{cap(MOHA)} chỉ có ba, trong {P.PAVATTI}, cả {VAT} cũng {KATABBA}.",
    "Yathā savitakkadukaṃ sampayuttavāro evaṃ kātabbo.":
        f"Như {duka_low('Savitakka')}, {VARA['Sampayuttavāro']} {KATABBA} như vậy.",
    "Evaṃ pañca pañhā yathā savitakkaduke evaṃ kātabbā.":
        f"Năm {PANHA} {KATABBA} như vậy, như trong {duka_low('Savitakka')}.",
    "Evaṃ cattāri pañhā yathā savitakkadukassa.": f"Như vậy có bốn {PANHA}, như của {duka_low('Savitakka')}.",
    "Yathā sappītikadukaṃ evaṃ ārammaṇampi adhipatipi vitthāretabbā, \"upekkhā\"ti nānaṃ.":
        (f"Như {duka_low('Sappītika')}, cả {S.cond_name('ārammaṇa')} lẫn {S.cond_name('adhipati')} đều "
         f"{C.VERB_EVAM['vitthāretabbaṃ']}, sự khác biệt là “sự bình thản”."),
    "tīṇi upanissayā dutiyagamanasadisā": f"{G5.UPANISSAYA3} {SIMILAR.format(x=Q.SECOND_PASS)}",
    "Cattāri sahajātā nānākkhaṇikā kātabbā, dve nānākkhaṇikā ca.":
        (f"Bốn trường hợp {B.LABELS['sahajātā']}, {B.LABELS['nānākkhaṇikā']} {KATABBA}, và hai trường hợp "
         f"{B.LABELS['nānākkhaṇikā']}."),
    "Evaṃ paccanīyavibhaṅgopi itare tīṇi gaṇanāpi sappītikadukasadisā kātabbā.":
        (f"Như vậy, cả phần phân tích theo {low(C.MODE['paccanīyaṃ'])} lẫn ba {GANANA} còn lại đều {KATABBA} "
         f"{SIMILAR.format(x=duka_low('Sappītika'))}."),
    "Avasesā tīṇi pākatikā.": "Ba trường hợp còn lại theo cách thông thường.",
    "Avasesā gaṇanāpi sahajātavāropi kātabbo.": f"Các {GANANA} còn lại và {VARA['Sahajātavāro']} cũng {KATABBA}.",
    "paṭiccasadisā. Mūlaṃ kātabbaṃ.": f"{SIMILAR.format(x=PATICCA_VARA)}. {cap(MULA)} {KATABBA}.",
    "suddhake arūpamissake ca \"vipāka\"nti niyāmetabbaṃ, rūpamissake natthi. Saṃkhittaṃ":
        (f"ở phần thuần túy và phần pha lẫn với phi vật chất, {Q.NIYAMETABBA.format(x='“quả của nghiệp”')}, ở "
         f"phần pha lẫn với vật chất thì không có. {SAMKHITTA}"),
    "suddhike arūpe ca missake ca \"vipāka\"nti niyāmetabbaṃ":
        (f"ở phần thuần túy, ở phần phi vật chất và ở phần pha lẫn, "
         f"{Q.NIYAMETABBA.format(x='“quả của nghiệp”')}"),
    "Nakāmāvacaraṃ paṭiccavārasadisaṃ ninnānaṃ, idha sabbe mahābhūtā kātabbā.":
        (f"Phần về những gì {MEM['nakāmāvacara']} {SIMILAR.format(x=PATICCA_VARA)}, {NINNANA}, ở đây tất cả "
         f"các {MB} {KATABBA}."),
    "yāva asaññasattā, itare pañcapi pañhā, anulomaṃ kātabbaṃ":
        f"{Q.YAVA_ASANNA}, cả năm {PANHA} còn lại, {low(C.MODE['anulomaṃ'])} {KATABBA}",
    "saṃkhittaṃ. Mūlaṃ. Itarepi pañhā kātabbā": f"{SAMKH}. {cap(MULA)}. Các {PANHA} còn lại cũng {KATABBA}",
    "yāva ajjhattikaṃ mahābhūtaṃ": f"cho đến yếu tố cơ bản thuộc phần bên trong",
    "Yathā cūḷantaraduke lokiyadukaṃ.": f"Như {LOKIYA_DUKA} {G5.CULA}.",
    "yāva asaññasattā kātabbā": f"{KATABBA} {Q.YAVA_ASANNA}",                     # = 3-01 «… kātabbaṃ»
    "arūpadukasadisā kātabbā": f"{KATABBA} {SIMILAR.format(x=duka_low('Arūpāvacara'))}",
    "anulomaṃ": low(C.MODE["anulomaṃ"]), "paccanīyaṃ": low(C.MODE["paccanīyaṃ"]),
    "Cha kammāni cattāri sahajātāpi nānākkhaṇikāpi kātabbā, dve nānākkhaṇikā.":
        (f"Sáu trường hợp {S.cond_name('kamma')}: bốn trường hợp {KATABBA} cả {B.LABELS['sahajātā']} lẫn "
         f"{B.LABELS['nānākkhaṇikā']}, hai trường hợp {B.LABELS['nānākkhaṇikā']}."),
    "Ārammaṇepi adhipatiyāpi sappītikadukasadisā, sukhanti nānākaraṇaṃ.":
        (f"Cả ở {S.cond_name('ārammaṇa')} lẫn ở {S.cond_name('adhipati')} đều "
         f"{SIMILAR.format(x=duka_low('Sappītika'))}, sự khác biệt là hạnh phúc."),
    "Mūlaṃ. Tīṇipi sappītikadukasadisā.": f"{cap(MULA)}. Cả ba đều {SIMILAR.format(x=duka_low('Sappītika'))}.",
    "dutiyagamanasadisaṃ": SIMILAR.format(x=Q.SECOND_PASS),
    "heṭṭhā likhitaṃ lekhaṃ iminā kāraṇena daṭṭhabbaṃ":
        "điều đã được ghi ở phía dưới nên được hiểu theo cách này",
    "dutiyavārasadisaṃ": SIMILAR.format(x="lần thứ hai"),
    "tīṇipi upanissayā": f"cả {G5.UPANISSAYA3}",
    "sahajātāpi nānākkhaṇikāpi kātabbā":
        f"cả {B.LABELS['sahajātā']} lẫn {B.LABELS['nānākkhaṇikā']} đều {KATABBA}",
    ("Paccanīyavibhaṅgagaṇanāpi savitakkadukasadisā. Yadipi na sameti imaṃ anulomaṃ paccavekkhitvā gaṇetabbaṃ, "
     "itare dve gaṇanā gaṇetabbā."):
        (f"Phần phân tích và cách đếm theo {low(C.MODE['paccanīyaṃ'])} cũng "
         f"{SIMILAR.format(x=duka_low('Savitakka'))}. Dù có chỗ không khớp, nên đếm sau khi đã xem xét "
         f"{low(C.MODE['anulomaṃ'])} này, {GANANA2} nên được đếm."),
    "evaṃ pītisahagatadukaṃ vitthāretabbaṃ, sappītikadukasadisaṃ ninnānākaraṇaṃ, āmasanaṃ ninnānaṃ.":
        (f"{duka_low('Pītisahagata')} {C.VERB_EVAM['vitthāretabbaṃ']}, {SIMILAR.format(x=duka_low('Sappītika'))}, "
         f"{NINNANA}, {AMASANA} {NINNANA}."),
    "Evaṃ sukhasahagatadukaṃ vitthāretabbaṃ, yathā sappītikadukassa anulomapaṭiccavāro.":
        (f"{S.DUKA_NAME.format(x=DUKA_X['Sukhasahagata'])} {C.VERB_EVAM['vitthāretabbaṃ']}, như "
         f"{low(C.MODE['anulomaṃ'])} của {PATICCA_VARA} trong {duka_low('Sappītika')}."),
    "mūlaṃ kātabbaṃ.": f"{MULA} {KATABBA}.",
    "Yathā sappītike nahetupaccayasadisaṃ, ninnānaṃ sabbatthameva nava pañhā.":
        (f"Như ở {duka_low('Sappītika')}, {SIMILAR.format(x=S.cond_neg_name('hetu'))}, {NINNANA}, ở mọi chỗ "
         f"đều có chín {PANHA}."),
    "Ārammaṇepi adhipatiyāpi sappītikadukasadisā":
        (f"cả ở {S.cond_name('ārammaṇa')} lẫn ở {S.cond_name('adhipati')} đều "
         f"{SIMILAR.format(x=duka_low('Sappītika'))}"),
    "Evaṃ cattāri, sahajātāpi nānākkhaṇikāpi kātabbā.":
        f"Như vậy có bốn, cả {B.LABELS['sahajātā']} lẫn {B.LABELS['nānākkhaṇikā']} đều {KATABBA}.",
    "Avasesā dve pañhā hetupaccayasadisā ninnānā, ahetukanti niyāmetabbaṃ.":
        (f"Hai {PANHA} còn lại {SIMILAR.format(x=S.cond_name('hetu'))}, {NINNANA}, "
         f"{Q.NIYAMETABBA.format(x='không có gốc rễ')}."),                     # no quote marks in the Pāli
    "paṭisandhiyāpi dve": f"cả ở {C.PATISANDHI_N} cũng có hai",
    "paṭisandhiyāpi pavattisadisāyeva": f"cả ở {C.PATISANDHI_N} cũng {Q.EXACTLY.format(x=P.PAVATTI)}",
    "paṭisandhikkhaṇe dve kātabbā": f"{S.PRE['paṭisandhikkhaṇe']}, hai trường hợp {KATABBA}",
    "tīṇi, paṭisandhiyāpi": f"{C.CASES.format(n='ba')}, cả ở {C.PATISANDHI_N}",
    "paṭisandhikkhaṇe sahajātāpi dvepi kātabbā":
        f"{S.PRE['paṭisandhikkhaṇe']}, cả hai trường hợp {B.LABELS['sahajātā']} cũng {KATABBA}",
    "paṭisandhikkhaṇe, tīṇi": f"{S.PRE['paṭisandhikkhaṇe']}, {C.CASES.format(n='ba')}",
    ("Nava pañhā kātabbā. \"Ahetukā\"ti niyāmetabbā tīṇiyeva. Moho uddharitabbo, yathā paṭiccavāre "
     "hetupaccayasadisāyeva pañhā pañcaviññāṇā atirekā moho vitakkaṃ."):
        (f"Chín {PANHA} {KATABBA}. Chỉ ba trường hợp {Q.NIYAMETABBA.format(x='“không có gốc rễ”')}. "
         f"{cap(MOHA)} nên được trích xuất, như {Q.IN_PATICCA}, các {PANHA} "
         f"{Q.EXACTLY.format(x=S.cond_name('hetu'))}, năm loại thức là phần thêm, {MOHA}, sự hướng tâm."),
    "dutiyavāre likhitapadā sabbe kātabbā": f"tất cả các thuật ngữ đã được ghi ở lần thứ hai đều {KATABBA}",
    ("Yathā savitakkadukaṃ, evaṃ kātabbaṃ, ninnānākaraṇaṃ. Idha magge cattāri kātabbāni. Savicāraduke imaṃ "
     "nānākaraṇaṃ."):
        (f"Như {duka_low('Savitakka')}, {KATABBA} như vậy, {NINNANA}. Ở đây, ở {S.cond_name('magga')}, bốn "
         f"trường hợp {KATABBA}. Trong {duka_low('Savicāra')}, đây là {C.NANAKARANA}."),
    ("Yathā savitakkadukaṃ sabbattha, evaṃ sappītikadukaṃ kātabbaṃ, sabbattha pavattipaṭisandhi navapi pañhā."):
        (f"Như {duka_low('Savitakka')} ở mọi chỗ, {duka_low('Sappītika')} cũng {KATABBA} như vậy, ở mọi chỗ, "
         f"{P.NOTE_04['pavattipaṭisandhi']} đều có cả chín {PANHA}."),
    "yāva asaññasattāpi": f"cả {Q.YAVA_ASANNA}",
    "Anulomasadisā nava pañhā, pavattiyeva paṭisandhi natthi, ekoyeva moho.":
        (f"Chín {PANHA} {SIMILAR.format(x=low(C.MODE['anulomaṃ']))}, chỉ trong {P.PAVATTI}, không có "
         f"{C.PATISANDHI_N}, chỉ có một {MOHA}."),
    "Savitakkamūlakā avasesā dve pañhā kātabbā, ahetukaṃ ninnānaṃ.":
        f"Trong {chain_cat('savitakka')}, hai {PANHA} còn lại {KATABBA}, phần không có gốc rễ {NINNANA}.",
    "Saṃkhittaṃ. Hetupaccayasadisaṃ. \"Ahetuka\"nti niyāmetabbaṃ.":
        (f"{SAMKHITTA}. {cap(SIMILAR.format(x=S.cond_name('hetu')))}. "
         f"{cap(Q.NIYAMETABBA.format(x='“không có gốc rễ”'))}."),
    "Nava pañhā kātabbā.": f"Chín {PANHA} {KATABBA}.",
    "Evaṃ cha pañhā kātabbā anulomasadisā, ahetukāti niyāmetabbā, tīṇiyeva, moho uddharitabbo.":
        (f"Sáu {PANHA} {KATABBA} như vậy, {SIMILAR.format(x=low(C.MODE['anulomaṃ']))}, "
         f"{Q.NIYAMETABBA.format(x='không có gốc rễ')}, chỉ có ba, {MOHA} nên được trích xuất."),
    "tīṇipi upanissayā sabbattha kātabbā": f"cả {G5.UPANISSAYA3} đều {KATABBA} ở mọi chỗ",
    "tīṇi, pacchājātā": f"{C.CASES.format(n='ba')}, {B.LABELS['pacchājātā']}",
    "ekaṃ, paṭiccasadisaṃ": f"một trường hợp, {SIMILAR.format(x=PATICCA_VARA)}",
    "Yathā savitakkadukaṃ, evaṃ kātabbaṃ, ninnānākaraṇaṃ.":
        f"Như {duka_low('Savitakka')}, {KATABBA} như vậy, {NINNANA}.",
    ("Yathā savitakkaduke anulomapaccayavāraṃ, evaṃ pavattipaṭisandhi nava pañhā paripuṇṇā pīti "
     "ninnānākaraṇā."):
        (f"Như {low(C.MODE['anulomaṃ'])} của {VARA['Paccayavāro']} trong {duka_low('Savitakka')}, cũng vậy, "
         f"{P.NOTE_04['pavattipaṭisandhi']} có chín {PANHA} {PARIPUNNA}, phần về sự hân hoan {NINNANA}."),
    "Pavattipaṭisandhi kātabbā paṭiccavārasadisā, yāva asaññasattā.":
        (f"{cap(P.NOTE_04['pavattipaṭisandhi'])} {KATABBA}, {SIMILAR.format(x=PATICCA_VARA)}, "
         f"{Q.YAVA_ASANNA}."),
    "Avasesesu dvīsu anantarūpanissayo, pakatūpanissayo.":
        f"Ở hai trường hợp còn lại: {B.LABELS['anantarūpanissayo']}, {B.LABELS['pakatūpanissayo']}.",
    "saṃkhittaṃ, purejātasadisaṃ":f"{SAMKH}, {SIMILAR.format(x=S.cond_name('purejāta'))}",
    "yathā dassanadukaṃ, evaṃ vitthāretabbaṃ, ninnānākaraṇaṃ":
        f"như {DASSANA_DUKA}, {C.VERB_EVAM['vitthāretabbaṃ']}, {NINNANA}",           # = 3-01 «như …, … như vậy, …»
    ("Paccayavārapaccanīye nahetupaccaye uddhaccasahagate tīṇi, moho uddharitabbo. Sabbepi vārā dassanadukasadisā, "
     "uddhaccapaccanīyampi nānaṃ."):
        (f"Trong {low(C.MODE['paccanīyaṃ'])} của {VARA['Paccayavāro']}, ở {S.cond_neg_name('hetu')}, ở phần "
         f"{UDDH} có ba, {MOHA} nên được trích xuất. Tất cả các mục đều {SIMILAR.format(x=DASSANA_DUKA)}, cả chiều "
         f"nghịch liên quan đến sự xao động cũng khác."),
    "dassanadukasadisā bhāvanā ninnānākaraṇā":
        f"{REF_BHAVANA} {SIMILAR.format(x=DASSANA_DUKA)}, {NINNANA}",
    "Sabbapaccayā dassanadukasadisā, bhāvanā ninnānākaraṇā.":
        f"Tất cả các {S.PACCAYA} đều {SIMILAR.format(x=DASSANA_DUKA)}, {REF_BHAVANA} {NINNANA}.",
    "Paccanīyavibhaṅgo dassanadukasadiso vibhajitabbo. Evaṃ tīṇi gaṇanāpi gaṇetabbā.":
        (f"Phần phân tích theo {low(C.MODE['paccanīyaṃ'])} {P.VIBHAJITABBA} "
         f"{SIMILAR.format(x=DASSANA_DUKA)}. Cả ba {GANANA} cũng {EVAM_G}."),
})
Q.NOTE_01.update(NOTE_41)


CLOSE = Q.CLOSE
EXACT_41 = {}
for _x in DUKA_X:
    EXACT_41[f"{_x}dukaṃ niṭṭhitaṃ."] = CLOSE.format(x=S.DUKA_NAME.format(x=DUKA_X[_x]))
EXACT_41["Kilesagocchakaṃ niṭṭhitaṃ."] = CLOSE.format(x=S.translate_heading_text("Kilesagocchakaṃ"))
EXACT_41["Piṭṭhidukaṃ niṭṭhitaṃ."] = CLOSE.format(x=PITTHI)
EXACT_41["Dhammānulome dukapaṭṭhānaṃ niṭṭhitaṃ."] = CLOSE.format(x=Q.HEAD_01["Dhammānulome dukapaṭṭhānaṃ"])

# ================================================================ slips (rendered as meant; listed in the notes)
SLIPS = [
    ("paccavekkhati assādeti abhinandati", "paccavekkhati, assādeti abhinandati"),   # ^7-34-18 … comma missing
    ("vipassati assādeti abhinandati", "vipassati, assādeti abhinandati"),           # ^7-35-15 / -21 comma missing
    ("samāpattiṃ uppādeti dassanena", "samāpattiṃ uppādeti; dassanena"),             # ^7-35-19 «;» missing (= line 1)
    ("ārammaṇādhipati sahajātādhipati", "ārammaṇādhipati, sahajātādhipati"),         # comma missing
    ("samāpattiṃ uppādeti mānaṃ jappeti", "samāpattiṃ uppādeti, mānaṃ jappeti"),     # comma missing
    ("nabhāvanāya pahātabbassa, rāgassa", "nabhāvanāya pahātabbassa rāgassa"),       # ^7-35-42 stray comma
    ("labbhati )", "labbhati)"),                                                     # ^7-35-101 spacing
    ("diṭṭhi uppajjati appītike khandhe", "diṭṭhi uppajjati, appītike khandhe"),     # ^7-35-154 comma missing
    ("garuṃ katvā paccavekkhati viññāṇañcāyatanaṃ", "garuṃ katvā paccavekkhati, viññāṇañcāyatanaṃ"),   # ^7-35-210
    ("abhinandati taṃ garuṃ", "abhinandati, taṃ garuṃ"),                             # ^7-35-210 comma missing
    ("anāgataṃsañāṇassa, parikammaṃ anāgataṃsañāṇassa", "anāgataṃsañāṇassa parikammaṃ anāgataṃsañāṇassa"),
]
B.dat("sukhasahagatāya", "những gì " + STEM_MEM["sukhasahagat"])   # ^7-35-… «sukhasahagatāya … saddhāya» (cut; head supplied)
VIPAKA_AND = "là quả của nghiệp và {c}"                      # vipāka + member (= 1-02 / 2-03 VIPAKA_AND)
for _st, _v in STEM_MEM.items():
    A.X_ADJ[f"vipākaṃ {_st}aṃ"] = VIPAKA_AND.format(c=_v)
    A.X_ADJ[f"vipāke {_st}e"] = VIPAKA_AND.format(c=_v)
    A.Y_NP[f"vipākā {_st}ā khandhā"] = f"các {K} {VIPAKA_AND.format(c=_v)}"
    A.Y_NP[f"{_st}ādhipati"] = f"yếu tố chủ đạo {_v}"                      # = B «yếu tố chủ đạo …»
    A.Y_NP[f"{_st}ādhipati vipākaṃ"] = f"yếu tố chủ đạo {_v} là quả của nghiệp"   # ^7-35-… (as written)
for _k, _v in (("kāyaviññāṇadhātu", "yếu tố thức qua thân"), ("vipākamanodhātu", "yếu tố ý là quả của nghiệp")):
    if _k not in B.LEX:
        B.nom(_k, _v, True)
B.dat("vipākamanodhātuyā", "yếu tố ý là quả của nghiệp")      # coordinator (1-02)
B.nom("vipākamanodhātu ca upekkhā ca", "yếu tố ý là quả của nghiệp và sự bình thản")
for _o, _vo in (("paṭhamaṃ", "thứ nhất"), ("dutiyaṃ", "thứ hai"), ("tatiyaṃ", "thứ ba"), ("catutthaṃ", "thứ tư"),
                ("pañcamaṃ", "thứ năm")):
    B.ACC.setdefault(f"{_o} jhānaṃ", f"tầng thiền {_vo}")
for _a, _av in B.ARUPA:
    B.ACC.setdefault(_a + "ṃ", _av)                          # «ākāsānañcāyatanaṃ paccavekkhati» (B ARUPA words)
for _n, _a, _d, _fv, _sts, _pur, _pac in FACTOR:   # «kiriyañca upekkhā ca», «phalañca …», «nirodhā … nevasaññā…ñca …»
    B.nom(f"kiriyañca {CJ[_n]}", f"{B.LEX['kiriyaṃ'][1]} và {_fv}")
    B.nom(f"anulomañca {CJ[_n]}", f"{B.LEX['anulomaṃ'][1]} và {_fv}")
    B.nom(f"phalañca {CJ[_n]}",f"{B.ACC['phalaṃ']} và {_fv}")
    B.nom(f"nirodhā vuṭṭhahantassa nevasaññānāsaññāyatanañca {CJ[_n]}",
          f"{B.LEX['nevasaññānāsaññāyatanaṃ'][1]} {B.NIRODHA_VUTTHA} và {_fv}")
PATISAMBHIDA = {"attha": "về ý nghĩa", "dhamma": "về các hiện tượng", "nirutti": "về cách diễn đạt",
                "paṭibhāna": "về tài ứng đáp"}                 # pi-2 ^2-718 «hiểu biết thông suốt …»
for _k, _v in PATISAMBHIDA.items():
    B.dat(f"{_k}paṭisambhidāya", f"hiểu biết thông suốt {_v}")
B.nom("maggo ariyānaṃ", f"{B.LEX['maggo'][1]} của các bậc thánh", True)   # «maggo ariyānaṃ atthapaṭisambhidāya…»
for _a, _d in (("dibbaṃ cakkhuṃ", "dibbassa cakkhussa"), ("dibbaṃ sotadhātuṃ", "dibbāya sotadhātuyā"),
               ("iddhividhañāṇaṃ", "iddhividhañāṇassa"), ("anāgataṃsañāṇaṃ", "anāgataṃsañāṇassa"),
               ("cetopariyañāṇaṃ", "cetopariyañāṇassa"), ("pubbenivāsānussatiñāṇaṃ", "pubbenivāsānussatiñāṇassa"),
               ("yathākammūpagañāṇaṃ", "yathākammūpagañāṇassa")):
    if _d in B.LEX:
        B.ACC.setdefault(_a, B.LEX[_d][1])
MI_V = "cố định theo hướng sai lầm"                          # micchattaniyata (pi-1 triplet; = 2-10)
DOMANASSA = B.ACC["domanassaṃ"]
B.nom("aniyataṃ domanassaṃ", f"{DOMANASSA} {MEM['aniyata']}", True)                  # = 2-10
B.dat("niyatassa domanassassa", f"{DOMANASSA} {MEM['niyata']}")
B.nom("aniyatā micchādiṭṭhi", f"{B.LEX['micchādiṭṭhi'][1]} {MEM['aniyata']}", True)   # = 2-10 ANIYATA_MD
B.dat("niyatamicchādiṭṭhiyā", B.NIYATA_MD)                                            # B «quan điểm sai lầm cố định»
B.CLAUSE["yaṃ vatthuṃ āmasantassa micchattaniyatā khandhā uppajjanti"] = (           # = 2-10 «… parāmasantassa …»
    f"các {K} {MI_V} {S.UPPAJJATI} nơi người đang đề cập đến {VAT} nào")
B.nom("taṃ vatthu", f"thì {VAT} ấy", True)                                           # = 2-10
B.dat("micchattaniyatānaṃ khandhānaṃ", f"các {K} {MI_V}")
COUNT_PIECE["ekaṃyeva"] ="chỉ một trường hợp"                # «…paccayo… ekaṃyeva…» (3-01 «…yeva» «chỉ»)
Q.WORD_ONLY.setdefault("vipassanti", "nhìn thấy rõ")       # «aniccato…pe… vipassanti» (cut; = B «nhìn thấy rõ …»)
B.LEX_KEYS[:] = sorted(B.LEX, key=len, reverse=True)


def abl_chain(t):
    """«Naupanissayapaccayā… tīṇi… naāsevanapaccayā (note).» / «Naārammaṇapaccayā… tīṇi.»"""
    dot = t.endswith(".")
    body = t[:-1] if dot else t
    out = []
    for p in re.split(r"…(?:pe…)?\s*", body):
        p = p.strip()
        m = re.fullmatch(r"(?P<a>\S+paccayā)(?: (?P<n>\(.*\)))?", p)
        if m:
            out.append(S.parse_abl(m["a"]) + (" " + A.note(m["n"]) if m["n"] else ""))
        elif p in S.NUMW:
            out.append(C.CASES.format(n=S.NUMW[p]))
        else:
            raise ValueError(f"abl chain piece {p!r}")
    return cap("… ".join(out)) + ("." if dot else "")


def normalize(t, pan):
    for a, b in SLIPS:
        t = t.replace(a, b)
    t = re.sub(r"(?<=\S) +(…)", r"\1", t)          # no space before «…» (= A / B / 3-01 / 3-03 / 3-05)
    t = p_tokenize(P.normalize(t))
    return t if pan else tokenize(t)


EXACT_LINE = {}

# ================================================================ Paṭicca-family lines
NOTE_DASH = re.compile(r"(?P<f>.+? \S+paccayā) (?P<n>\([^()]*\)) – (?P<d>.+?)(?P<e>\.(?: \(\d+\))?)")
TRAIL_NOTE = re.compile(r"(?P<a>.+(?:\. \(\d+\)|\.)) (?P<n>\((?!\d+\))[^()]*\))")


NO_DASH = re.compile(r"(?P<f>.+? (?:dhammo|dhammā) uppajj(?:ati|anti) \S+paccayā) (?P<d>(?!–).+?)(?P<e>\.(?: \(\d+\))?)")


def vara_line(t, name):
    if re.fullmatch(r"(?:Na|No)?\S+paccayā… \S+(?:… .+)?\.?", t) and " – " not in t and "paṭicca" not in t:
        try:
            return abl_chain(t)
        except (ValueError, KeyError):
            pass
    m = re.fullmatch(r"(?P<f>.+? \S+paccayā)…pe… (?P<c>hetuyā .+)", t)
    if m:                                  # ^7-35-… frame cut by «…pe…», then the count line (one line)
        head = G5.vara_any(m["f"] + ".", name).rstrip(".")
        return head + "… " + low(Q.count_runs(m["c"]))
    m = NO_DASH.fullmatch(t)
    if m and " – " not in t and " paṭicca " in m["d"] and not m["d"].startswith("("):
        # ^7-35-53: the distribution follows the frame without the dash: no dash added (DASH RULE), a comma instead
        # (harmonise 2026-11-27: comma, = 3-02 ^7-25-83 / 4-03; was a colon)
        head = G5.vara_any(m["f"], name).rstrip(".")
        with C.vara(name):
            dist = A.distribution(C.to_paticca(m["d"], name))
        return f"{head}, {dist}{m['e']}"
    m = NOTE_DASH.fullmatch(t)
    if m:                                  # «… nahetupaccayā (yāva asaññasattā) – <distribution>. (1)» (^7-34-13)
        head = G5.vara_any(f"{m['f']} {m['n']}", name).rstrip(".")   # frame without a dash + note (family A)
        with C.vara(name):
            dist = A.distribution(C.to_paticca(m["d"], name))
        return f"{head} – {dist}{m['e']}"
    m = TRAIL_NOTE.fullmatch(t)
    if m:                                  # «… (1) (Evaṃ sabbe paccayā kātabbā.)», «… anottappaṃ. (Cakkaṃ. …)»
        return vara_line(m["a"], name) + " " + A.note(m["n"])
    m = re.fullmatch(r"(?P<a>.+\.) (?P<n>\((?!\d+\))[^()]*\)) (?P<z>\(\d+\))", t)
    if m:                                  # ^7-35-106 «… moho. (note) (3)»
        return vara_line(m["a"], name) + " " + A.note(m["n"]) + " " + m["z"]
    try:
        return G5.vara_any(t, name).replace(",…", "…")
    except (ValueError, KeyError, IndexError, TypeError, AttributeError):
        sents = A.split_sents(t)
        if len(sents) < 2:
            raise
    out = []                               # ^7-35-149: frame, note, then a distribution sentence without its frame
    for s in sents:
        m = re.fullmatch(r"(?P<n>\([^()]*\)) (?P<r>.+)", s)
        if m:                              # ^7-35-… «(Yāva asaññasattā) vicikicchāsahagate … moho.»
            core, dot = (m["r"][:-1], ".") if m["r"].endswith(".") else (m["r"], "")
            with C.vara(name):
                out.append(A.note(m["n"]) + " " + A.distribution(C.to_paticca(core, name)) + dot)
        elif s.startswith("(") or " dhammaṃ " in s:
            out.append(vara_line(s, name))
        else:
            core, dot = (s[:-1], ".") if s.endswith(".") else (s, "")
            with C.vara(name):
                out.append(cap(A.distribution(C.to_paticca(core, name))) + dot)
    return " ".join(out)


# ================================================================ Pañhāvāra lines
_LAB = r"(?:sahajātaṃ|purejātaṃ|pacchājātaṃ|āhāraṃ|indriyaṃ)"
UDDHARA_RE = re.compile(rf"(?P<s>[^.]+? dhammā) (?P<o>[^.]+? dhammassa) (?P<l>{_LAB}(?:(?:…|,) {_LAB})*)\.(?P<n> \(\d+\))?")


def uddhara_multi(t):
    """several «A ca B ca dhammā C dhammassa sahajātaṃ, …» sentences in one line"""
    parts = re.split(r"(?<=\.) (?=[A-ZĀ])", t)
    if len(parts) < 2 or not all(UDDHARA_RE.fullmatch(p) for p in parts):
        return None
    return " ".join(vib_line(p) for p in parts)


TWO_DASH = re.compile(r"(?P<a>.+? paccayo) – (?P<l>ārammaṇādhipati|sahajātādhipati) – (?P<r>.+?)(?P<e>\.(?: \(\d+\))?)")


def vib_line(t):
    if H4.CHAIN_HINT.search(t) and re.search(r"\([^()]*…[^()]*\)", t):   # ^7-35-162: «…» inside a note of a chain
        t = re.sub(r"\([^()]*\)", lambda m: m[0].replace("…", "§E§"), t)
    m = re.fullmatch(r"(?P<a>[^()]+?\.) (?P<n>\([^()]*\))…\s*(?P<r>[A-Z].+)", t)
    if m:                                  # ^7-35-175 «S O Xpaccayena paccayo – …. (note)… Ypaccayena paccayo… nava…»
        r, tail = m["r"], ""
        mt = re.fullmatch(r"(?P<r>.+?\.) (?P<n>\([^()]*\))", r)
        if mt:                             # ^7-35-192 a closing note sentence
            r, tail = mt["r"], " " + B.note_b(mt["n"])
        return vib_line(m["a"]) + " " + B.note_b(m["n"]) + "…" + H4.chain_line(r) + tail
    m = re.fullmatch(r"(?P<a>.+?\. )?Sahajātā – (?P<n>\([^()]*\))\.(?P<z> \(\d+\))?", t)
    if m:                                  # ^7-35-… «Sahajātā – (saṃkhittaṃ). (1)» (the dash as written)
        return ((vib_line(m["a"].strip()) + " " if m["a"] else "") + cap(B.LABELS["sahajātā"]) + " – "
                + B.note_b(m["n"]) + "." + (m["z"] or ""))
    CH2 = r" – [^…]+?paccayena paccayo… ?\S+paccayena paccayo"
    sents = B.split_sents(B.norm(t).strip())
    if len(sents) > 1 and any(re.search(CH2, s) for s in sents):
        return " ".join(vib_line(s) for s in sents)   # ^7-35-322: sentence by sentence
    m = re.fullmatch(r"(?P<a>[^…]+? – [^…]+?paccayena paccayo)…\s*(?P<r>\S+paccayena paccayo….+)", t)
    if m and H4.CHAIN_HINT.search(t):      # «Nānākkhaṇikā – … kammapaccayena paccayo… vipākapaccayena paccayo… ekaṃ…»
        return H4.vib_line(m["a"]) + "… " + low(H4.chain_line(m["r"]))
    m = re.fullmatch(r"(?P<n>\([^()]*\)) (?P<r>[A-ZĀ].+)", t)
    if m:                                  # ^7-35-98: a note line followed by a chain
        return B.note_b(m["n"]) + " " + vib_line(m["r"])
    m = re.fullmatch(r"(?P<c>(?:\S+paccayena paccayo… \S+, )+)(?P<r>\S+paccayena paccayo – .+)", t)
    if m:                                  # ^7-35-44 «Pacchājātapaccayena paccayo… dve, …, kammapaccayena paccayo – …»
        heads = [H4.chain_line(x) for x in m["c"].rstrip(", ").split(", ")]
        return cap(", ".join([heads[0]] + [low(x) for x in heads[1:]]) + ", " + low(vib_line(cap(m["r"]))))
    m = TWO_DASH.fullmatch(t)
    if m:                                  # ^7-35-97 «… paccayo – ārammaṇādhipati – dānaṃ…» (two dashes, as written)
        return (cap(T3.part_open(m["a"])) + " – " + B.LABELS[m["l"]] + " – " + low(T3.vib_core(m["r"]))
                + m["e"])
    m = UDDHARA_RE.fullmatch(t)
    if m:                                  # Paccanīyuddhāro labels cut by «…» or «,» (= 3-01 _uddhara)
        labs = re.split(r"(…|,) ", m["l"])
        lv = "".join(B.LABELS[x] if i % 2 == 0 else x + " " for i, x in enumerate(labs))
        return cap(B.UDDHARA.format(s=B.gives_np(low(m["s"])), o=B.gives_np(m["o"]), l=lv)) + "." + (m["n"] or "")
    um = uddhara_multi(t)
    if um:
        return um
    m = re.fullmatch(r"(?P<a>.+?\.) (?P<l>Sahajātaṃ) (?P<n>\([^()]*\)) (?P<r>.+)", t)
    if m:                                  # ^7-35-… «… Sahajātaṃ (saṃkhittaṃ) paṭisandhikkhaṇe vatthu …» (no dash)
        r = m["r"]
        tail = re.search(r"(?<=\.) (?=[A-ZĀ])", r)
        first, rest = (r[:tail.start()], r[tail.end():]) if tail else (r, "")
        out = (vib_line(m["a"]) + " " + cap(B.LABELS["sahajātaṃ"]) + " " + B.note_b(m["n"]) + " "
               + low(H4.vib_line(cap(first))))
        return out + (" " + vib_line(rest) if rest else "")
    try:
        return H4.vib_line(t)
    except (ValueError, KeyError, IndexError, TypeError, AttributeError):
        sents = [x for s in B.split_sents(B.norm(t).strip()) for x in re.split(r"(?<=\.)(?=…[A-ZĀ])", s)]
        if len(sents) < 2:
            raise
        out = []                               # sentence by sentence (^7-34-61 «… (saṃkhittaṃ). …Āsevana…»)
        for s in sents:
            out.append("…" + H4.vib_line(s[1:]) if s.startswith("…") else H4.vib_line(s))
        return " ".join(out)


def open_paccaya(vi):
    """= 3-03 open_paccaya, + a note right after the cut («dve khandhe ca…pe… (cakkaṃ).», ^7-34-11): no comma"""
    def rep(m):
        nxt = m.string[m.end():]
        if not nxt or re.match(r" \(\d", nxt):
            return "… làm điều kiện."
        return "… làm điều kiện" + ("" if re.match(r" \(", nxt) else ",")
    return re.sub(re.escape(P.OPEN_CA) + r" làm điều kiện…", rep, vi)


# ================================================================ line driver (= 3-05's)
def build(lines, debug=False, lo=0, hi=10 ** 6):
    import time
    out, errs = [], []
    name, pan, mode = "Paṭiccavāro", False, "vib"
    for i, line in enumerate(lines, 1):
        if not line.strip():
            out.append("")
            continue
        if debug and not (lo <= i <= hi) and not line.startswith("#"):
            out.append("SKIP")
            continue
        t0 = time.time()
        if debug and "--verbose" in sys.argv and lo <= i <= hi:
            print(i, "…", flush=True)
        m = S.LINE_RE.match(line)
        h, t, sid = m["h"] or "", m["t"], m["id"] or ""
        try:
            if h:
                inner = t.strip("*")
                if re.fullmatch(r"\S+dukaṃ", t):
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
                if t in EXACT_41:
                    vi = EXACT_41[t]
                elif nt in EXACT_LINE:
                    vi = EXACT_LINE[nt]
                elif not pan:
                    vi = vara_line(nt, name)
                elif mode == "vib":
                    vi = vib_line(nt)
                else:
                    try:
                        vi = Q.count_any(nt)
                    except (ValueError, KeyError):
                        vi = Q.count_runs(nt)    # «… naanantare nasamanantare cattāri, …» (a run; = 2-04 / 3-01)
            out.append(h + P.close_open_ca(open_paccaya(vi)) + sid)
        except (ValueError, KeyError, IndexError, TypeError, AttributeError) as e:
            if not debug:
                raise
            errs.append((i, f"{type(e).__name__}: {str(e)[:300]}"))
            print(i, errs[-1][1], flush=True)
            out.append("ERR")
        if debug and time.time() - t0 > 2:
            print(i, f"SLOW {time.time() - t0:.1f}s", flush=True)
    return out, errs


# ================================================================ checks
CROSS_BOOK = [(x, 1) for x in PI1_STRINGS] + [
    (PI1_KILESA10, 1), ("Nhóm về phiền não", 1), ("Bộ đôi cuối", 1), ("Bộ đôi về thế gian", 2),
    ("Các hiện tượng còn có điều cao hơn.", 1), ("Các hiện tượng có xung đột.", 1),
]
PI7 = [   # identical frames in finished pi-7 files (pair headings: 5-04 / 4-19 / 4-20)
    ("5-04-paccaniya-duka.md", S.DUKA_NAME.format(x=DUKA_X["Kilesavippayuttasaṃkilesika"])),
    ("5-04-paccaniya-duka.md", S.DUKA_NAME.format(x=DUKA_X["Dassanenapahātabbahetuka"])),
    ("5-04-paccaniya-duka.md", S.DUKA_NAME.format(x=DUKA_X["Saraṇa"])),
    ("4-19-tikaduka-kilesaduka.md", duka_low("Kilesasaṃkiliṭṭha")),
    ("4-20-tikaduka-dassanenapahatabbaduka.md", duka_low("Rūpāvacara")),
]


def check_cross_book():
    texts = {b: "\n".join(p.read_text(encoding="utf-8") for p in sorted(S.RAILS_DIR[b].glob("*.md")))
             for b in {b for _, b in CROSS_BOOK}}
    missing = [(s, b) for s, b in CROSS_BOOK if s not in texts[b]]
    for s, b in missing:
        print(f"CROSS-BOOK MISSING in pi-{b}: {s}")
    assert not missing
    miss7 = [(f, s) for f, s in PI7 if s not in (S.OUT_DIR / f).read_text(encoding="utf-8")]
    for f, s in miss7:
        print(f"PI-7 MISSING in {f}: {s}")
    assert not miss7
    print(f"4-01 cross-book asserts: {len(CROSS_BOOK)} pi-1/pi-2 strings, {len(PI7)} pi-7 strings found")


def check_stack():
    """the imported group chapters still build their own files unchanged with this chapter's tables loaded"""
    for M in (G5, H4):
        pali = unicodedata.normalize("NFC", M.PALI.read_text(encoding="utf-8")).split("\n")
        out = M.build(pali, True)[0]
        old = M.OUT.read_text(encoding="utf-8").split("\n")
        d = [i for i, (a, b) in enumerate(zip(out, old), 1) if unicodedata.normalize("NFC", a) != b]
        print(f"stack check {M.NAME}: {len(d)} lines differ {d[:5]}")


MODELS = G5.MODELS + ("3-05-ganthagocchaka.md", "3-07-nivaranagocchaka.md", "3-08-paramasagocchaka.md",
                      "3-09-mahantaraduka.md", "3-10-upadanagocchaka.md")


def main():
    debug = "--debug" in sys.argv
    pali = unicodedata.normalize("NFC", PALI.read_text(encoding="utf-8")).split("\n")
    lo = int(sys.argv[sys.argv.index("--from") + 1]) if "--from" in sys.argv else 0
    hi = int(sys.argv[sys.argv.index("--to") + 1]) if "--to" in sys.argv else 10 ** 6
    out_lines, errs = build(pali, debug, lo, hi)
    if debug:
        print(len(errs), "errors")
        if "--show" in sys.argv:
            for i, (p, v) in enumerate(zip(pali, out_lines), 1):
                if p.strip() and lo <= i <= hi:
                    print(f"{i} PI: {p}\n{i} VI: {v}")
        return
    for chk in (S.check_cross_book, A.check_cross_book, C.check_cross_book, B.check_cross_book_b,
                T3.check_cross_book, E.check_cross_book, P.check_cross_book, Q.check_cross_book, R.check_cross_book,
                G5.check_cross_book, H4.check_cross_book, check_cross_book):
        chk()
    out_lines = [unicodedata.normalize("NFC", x) for x in out_lines]
    text = "\n".join(out_lines)
    assert len(out_lines) == len(pali)
    assert all(bool(a.strip()) == bool(b.strip()) for a, b in zip(pali, out_lines))
    G5.MODELS = MODELS
    diff = G5.check_model(pali, out_lines)
    probs = S.check_lines(pali, text, NAME)
    for p, v in zip([x for x in pali if x.strip()], [x for x in out_lines if x.strip()]):
        if (" là là " in v or "sinh khởi sinh khởi" in v or "sinh sinh" in v or P.OPEN_CA in v or Q.PRON in v
                or re.search(r"\bjk[a-z]", v) or "hòa lẫn lẫn" in v or "ERR" in v):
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
    if "--stack" in sys.argv:
        check_stack()


if __name__ == "__main__":
    main()
