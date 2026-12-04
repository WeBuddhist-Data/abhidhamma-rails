# -*- coding: utf-8 -*-
"""pi-7 Vietnamese zero-shot, chapter 3-09-mahantaraduka (Mahantaradukaṃ, the fourteen pairs 55 … 68, whole chapter).

Every repeated frame comes from the frame setters (imported, extended in memory only; no other file is edited):
    3-02      build_3-02_vi    the closest model (Cūḷantaraduka): its stack brings 2-14 / 2-08 / 1-03 / 1-05 / 2-03
                               and families A (build_1-01A_vi), B (build_1-01B_vi) and C (build_1-01C_vi)
    4-10      build_4-10_vi    the members of these fourteen pairs (pi-1 matrix ^1-M2-55 … 68) and duka_x
    4-18      build_4-18_vi    the same members (Tikaduka), «Bộ đôi xen giữa lớn»
What is new here: the pair members registered in the tables (with the declensions -bhū, -vatti and the indeclinable
upādā), the pair headings (coordinator pair-heading rule), the mind words of these pairs (citta as a member and as
the noun «tâm»), and the notes this chapter has and the models have not (all in notes-3-09.md).

    python -I -X utf8 -B build_3-09_vi.py           writes AI_translation/vietnamese/…/3-09-mahantaraduka.md
    python -I -X utf8 -B build_3-09_vi.py --debug   prints the lines no rule covers (writes nothing)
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
Q = importlib.import_module("build_3-01_vi")        # 3-01 (hetu group: the member that is also a thing, «gốc rễ»)
P = importlib.import_module("build_3-02_vi")        # closest model (and its whole stack); imported last, so its
M14, M28, M3 = P.M14, P.M28, P.M3                   # handlers come first (3-02 then rebuilds byte-identically but
C, A, S, B = P.C, P.A, P.S, P.B                     # for 1 line; 3-01 but for 3, among them its «hòa lẫn lẫn»)
assert Q.A is A and Q.B is B and Q.C is C and Q.S is S
D = importlib.import_module("build_4-10_vi")        # pair members of this chapter (pi-1 wording)
T18 = importlib.import_module("build_4-18_vi")      # the same members (Tikaduka)
assert D.S is S and T18.A is A and T18.B is B
cap, low, join_and = S.cap, S.low, S.join_and

NAME = "3-09-mahantaraduka.md"
PALI = S.PALI_DIR / NAME
OUT = S.OUT_DIR / NAME
K, MB, VAT = S.KHANDHA, S.MAHABHUTA, S.VATTHU
MODELS = P.MODELS + ["3-02-culantaraduka.md", "3-01-hetugocchaka.md", "3-03-asavagocchaka.md",
                     "3-04-sannojanagocchaka.md"]

# ================================================================ the fourteen pairs (pi-1 matrix ^1-M2-55 … 68)
MEM = {k: D.PAIR[k] for k in (
    "sārammaṇa", "anārammaṇa", "citta", "nocitta", "cetasika", "acetasika", "cittasampayutta", "cittavippayutta",
    "cittasaṃsaṭṭha", "cittasamuṭṭhāna", "nocittasamuṭṭhāna", "cittasahabhū", "nocittasahabhū",
    "cittānuparivatti", "nocittānuparivatti", "cittasaṃsaṭṭhasamuṭṭhāna", "nocittasaṃsaṭṭhasamuṭṭhāna",
    "cittasaṃsaṭṭhasamuṭṭhānasahabhū", "nocittasaṃsaṭṭhasamuṭṭhānasahabhū",
    "cittasaṃsaṭṭhasamuṭṭhānānuparivatti", "nocittasaṃsaṭṭhasamuṭṭhānānuparivatti",
    "ajjhattika", "bāhira", "upādā", "noupādā", "upādinna", "anupādinna")}
MEM["cittavisaṃsaṭṭha"] = D.PAIR["nocittasaṃsaṭṭha"]     # pi-1 cittavisaṃsaṭṭha «không hòa lẫn với tâm» (= 4-10)
assert T18.PAIR["citta"] == MEM["citta"] and T18.PAIR["upādinna"] == MEM["upādinna"]
PI1_MATRIX = [f"Các hiện tượng {v}." for v in MEM.values()]
AHETUKA = M28.AHETUKA                                       # «không có gốc rễ»
VIPAKA_AND = M28.VIPAKA_AND                                 # «là quả của nghiệp và {c}»
TAM = "tâm"                                                 # citta, the noun (core terms «tâm»)


def forms(k):
    """the case forms of a pair member"""
    if k.endswith("upādā"):                                 # indeclinable
        return {"acc": k, "accca": k + " ca", "nom": k, "pl": k, "plx": k, "accpl": k, "dat": k, "gen": k,
                "genca": k + " ca", "adhi": k + "dhipati", "fdat": None, "comp": k}
    if k.endswith("bhū"):
        st = k[:-1]
        return {"acc": st + "uṃ", "accca": st + "uñca", "nom": k, "pl": k, "plx": st + "uno", "accpl": k,
                "dat": st + "ussa", "gen": st + "ūnaṃ", "genca": st + "ūnañca", "adhi": k + " adhipati",
                "fdat": None, "comp": k}
    if k.endswith("vatti"):
        return {"acc": k + "ṃ", "accca": k + "ñca", "nom": k, "pl": k + "no", "plx": k[:-1] + "ī", "accpl": k + "no",
                "dat": k + "no", "gen": k + "naṃ", "genca": k + "nañca", "adhi": k + " adhipati", "fdat": None,
                "comp": k}
    st = k[:-1]
    return {"acc": st + "aṃ", "accca": st + "añca", "nom": st + "o", "pl": st + "ā", "plx": st + "ā",
            "accpl": st + "e", "dat": st + "assa", "gen": st + "ānaṃ", "genca": st + "ānañca",
            "adhi": st + "ādhipati", "fdat": st + "āya", "comp": st + "a"}


PAIRS = [("sārammaṇa", "anārammaṇa"), ("citta", "nocitta"), ("cetasika", "acetasika"),
         ("cittasampayutta", "cittavippayutta"), ("cittasaṃsaṭṭha", "cittavisaṃsaṭṭha"),
         ("cittasamuṭṭhāna", "nocittasamuṭṭhāna"), ("cittasahabhū", "nocittasahabhū"),
         ("cittānuparivatti", "nocittānuparivatti"), ("cittasaṃsaṭṭhasamuṭṭhāna", "nocittasaṃsaṭṭhasamuṭṭhāna"),
         ("cittasaṃsaṭṭhasamuṭṭhānasahabhū", "nocittasaṃsaṭṭhasamuṭṭhānasahabhū"),
         ("cittasaṃsaṭṭhasamuṭṭhānānuparivatti", "nocittasaṃsaṭṭhasamuṭṭhānānuparivatti"),
         ("ajjhattika", "bāhira"), ("upādā", "noupādā"), ("upādinna", "anupādinna")]

# ================================================================ family A / C tables (Paṭicca … Sampayutta vāras)
_clash = [f for k in MEM for f in (forms(k)["acc"], forms(k)["nom"]) if f in S.ACC and S.ACC[f] != k]
assert not _clash, _clash
S.CAT.update(MEM)
RUPA_Y, RUPA_DAT = P.RUPA_Y, P.RUPA_DAT
for _k, _v in MEM.items():
    _f = forms(_k)
    S.ACC[_f["acc"]] = _k
    S.ACC[_f["accca"]] = _k
    S.NOM[_f["nom"]] = _k
    for _a in (_f["acc"], _f["accpl"]):
        A.X_ADJ[_a] = _v
        A.X_ADJ[f"ahetukaṃ {_a}" if _a == _f["acc"] else f"ahetuke {_a}"] = f"{AHETUKA}, {_v}"
    for _pl in {_f["pl"], _f["plx"]}:
        A.Y_NP[f"{_pl} khandhā"] = f"các {K} {_v}"
        A.Y_NP[f"ahetukā {_pl} khandhā"] = f"các {K} {AHETUKA}, {_v}"
        A.Y_NP[f"{_pl} tayo khandhā"] = f"ba {K} {_v}"
        A.Y_NP[f"{_pl} mahābhūtā"] = f"các {MB} {_v}"
        A.Y_NP[f"{_pl} cetanā"] = A.CETANA.format(a=_v)
    for _n, _nv in RUPA_Y.items():
        A.Y_NP[f"{_f['acc']} {_n}"] = f"{_nv} {_v}"
    C.BARE_ADJ[_f["acc"]] = S.CAT_NOUN.format(a=_v)
for _a, _b in PAIRS:
    _fa, _fb = forms(_a), forms(_b)
    _both = f"{MEM[_a]} và {MEM[_b]}"
    A.X_ADJ[f"{_fa['accca']} {_fb['accca']}"] = _both
    A.Y_NP[f"{_fa['pl']} ca {_fb['pl']} ca tayo khandhā"] = f"ba {K} {_both}"
    for _n, _nv in RUPA_Y.items():
        A.Y_NP[f"{_fa['accca']} {_fb['accca']} {_n}"] = f"{_nv} {_both}"

# ================================================================ family B tables (Pañhāvāro)
for _k, _v in MEM.items():
    _f = forms(_k)
    noun = S.CAT_NOUN.format(a=_v)
    B.nom(f"{_f['nom']} dhammo", noun, True)
    B.dat(f"{_f['dat']} dhammassa", noun)
    for _pl in {_f["pl"], _f["plx"]}:
        B.nom(f"{_pl} hetū", f"các gốc rễ {_v}")
        B.nom(f"{_pl} khandhā", f"các {K} {_v}")
        B.nom(f"{_pl} cetanā", A.CETANA.format(a=_v), True)
        B.nom(f"{_pl} āhārā", f"các dưỡng chất {_v}")
        B.nom(f"purimā purimā {_pl} khandhā", f"các {K} {_v} trước, trước nữa")
        B.nom(f"pacchājātā {_pl} khandhā", f"các {K} {_v} sinh ra sau")
        B.nom(f"{_pl} khandhā ca mahābhūtā ca", f"các {K} {_v} và các {MB}")
        B.nom(f"{_pl} khandhā ca kabaḷīkāro āhāro ca", f"các {K} {_v} và {P.KABALI}")
        B.nom(f"{_pl} khandhā ca rūpajīvitindriyañca", f"các {K} {_v} và {B.LEX['rūpajīvitindriyaṃ'][1]}")
        B.nom(f"{_pl} mahābhūtā", f"các {MB} {_v}")
        B.ACC[f"{_f['accpl']} khandhe"] = f"các {K} {_v}"
    B.nom(f"{_f['nom']} eko khandho", f"một {K} {_v}", True)
    B.nom(f"{_f['nom']} eko khandho ca vatthu ca", f"một {K} {_v} và {VAT}", True)
    B.nom(f"vipāko {_f['nom']} eko khandho", f"một {K} {VIPAKA_AND.format(c=_v)}", True)
    B.nom(_f["adhi"], f"yếu tố chủ đạo {_v}", True)
    B.nom(f"{_f['acc']} ekaṃ mahābhūtaṃ", f"một {MB} {_v}", True)
    B.dat(f"pacchimānaṃ pacchimānaṃ {_f['gen']} khandhānaṃ", f"các {K} {_v} sau, sau nữa")
    B.dat(f"{_f['gen']} khandhānaṃ", f"các {K} {_v}")
    B.dat(f"{_f['gen']} mahābhūtānaṃ", f"các {MB} {_v}")
    for _gen in (_f["gen"], _f["genca"]):
        for _n, _nv in RUPA_DAT.items():
            B.dat(f"{_gen} {_n}", f"{_nv} {_v}")
    B.dat(f"imassa {_f['dat']} kāyassa", P.KAYA_THIS.format(l=f"loại {_v}"))
    B.dat(f"purejātassa imassa {_f['dat']} kāyassa", P.KAYA_P.format(l=f"loại {_v}"))
    B.SAMANGI_C[_f["comp"]] = _v
for _a, _b in PAIRS:
    _fa, _fb = forms(_a), forms(_b)
    B.nom(f"{_fa['nom']} ca {_fb['nom']} ca dhammā", S.cats_vi([_a, _b]))
    B.dat(f"{_fa['dat']} ca {_fb['dat']} ca dhammassa", S.cats_vi([_a, _b]))

# ---- citta, the noun «tâm» (the member «là tâm» only with dhamma; as 3-01 hetu «gốc rễ» / «là gốc rễ»)
SAMP_SG, SAMP_PL = Q.SAMP_SG, Q.SAMP_PL                     # «các khối gắn liền với nó / chúng» (3-01)
for _w in ("cittaṃ", "ahetukaṃ cittaṃ"):
    A.X_ADJ.pop(_w, None)
C.BARE_ADJ.pop("cittaṃ", None)
Q.P.X_FULL.update({"cittaṃ": TAM, "ahetukaṃ cittaṃ": f"{TAM} {AHETUKA}"})
A.Y_NP.update({"cittaṃ": TAM, "cittañca": TAM, "citta ca": TAM})
B.nom("cittaṃ", TAM, True)
B.nom("cittañca", TAM, True)
B.nom("purimaṃ purimaṃ cittaṃ", f"{TAM} trước, trước nữa", True)
B.nom("cittañca sampayuttakā ca khandhā", f"{TAM} và {SAMP_SG}", True)
B.nom("purimaṃ purimaṃ cittañca sampayuttakā ca khandhā", f"{TAM} và {SAMP_SG} trước, trước nữa", True)
B.dat("cittassa", TAM)
B.dat("cittassa ca", TAM)
B.dat("pacchimassa pacchimassa cittassa", f"{TAM} sau, sau nữa")
B.dat("vipākassa cittassa", f"{TAM} là quả của nghiệp")      # (B «các khối là quả của nghiệp»)
B.ACC["cittaṃ"] = TAM
B.ACC["cittañca sampayuttake ca khandhe"] = f"{TAM} và {SAMP_SG}"
B.NOMY.update({"cittaṃ": TAM, "cittañca sampayuttakā ca khandhā": f"{TAM} và {SAMP_SG}"})
for _k, _v in MEM.items():
    for _pl in {forms(_k)["pl"], forms(_k)["plx"]}:
        B.NOMY[f"{_pl} khandhā"] = f"các {K} {_v}"
        B.NOMY[f"{_pl} khandhā ca cittañca"] = f"các {K} {_v} và {TAM}"
        B.nom(f"{_pl} indriyā", f"các năng lực {_v}")                     # = 3-01 «các năng lực …»
        B.nom(f"{_pl} khandhā ca cittañca", f"các {K} {_v} và {TAM}")
        B.nom(f"pacchājātā {_pl} khandhā ca cittañca", f"các {K} {_v} và {TAM} sinh ra sau")
        A.Y_NP[f"{_pl} khandhā ca cittañca"] = f"các {K} {_v} và {TAM}"
    _f = forms(_k)
    A.X_NP["cittaṃ"] = TAM
    B.nom(f"{_f['nom']} eko khandho ca cittañca", f"một {K} {_v} và {TAM}", True)
    B.nom(f"{_f['nom']} kabaḷīkāro āhāro", f"{P.KABALI} {_v}", True)
    B.dat(f"{_f['dat']} kāyassa", f"thân thuộc loại {_v}")                 # 1-04 «(Xssa) kāyassa»
    B.dat(f"{_f['dat']} kāyassa ca", f"thân thuộc loại {_v}")
    B.ACC[f"{_f['accpl']} khandhe ca cittañca"] = f"các {K} {_v} và {TAM}"
    B.ACC[f"{_f['accpl']} rūpe"] = P.RUPA_VISIBLE.format(m=_v)            # «vật chất …» (rūpa, pi-1; = 3-02)
def loai(keys):
    return join_and(P.LOAI.format(m=MEM[k]) for k in keys)                # = 3-02 loai («loại X và loại Y»)


for _a, _b in PAIRS:
    _fa, _fb = forms(_a), forms(_b)
    B.dat(f"imassa {_fa['dat']} ca {_fb['dat']} ca kāyassa", P.KAYA_THIS.format(l=loai([_a, _b])))
    B.dat(f"purejātassa imassa {_fa['dat']} ca {_fb['dat']} ca kāyassa", P.KAYA_P.format(l=loai([_a, _b])))
    B.dat(f"imassa {_fa['dat']} kāyassa ca {_fb['dat']} kāyassa ca",
          P.KAYA_THIS.format(l=loai([_a]) + " và thân thuộc " + loai([_b])))
    B.dat(f"purejātassa imassa {_fa['dat']} kāyassa ca {_fb['dat']} kāyassa ca",
          P.KAYA_P.format(l=loai([_a]) + " và thân thuộc " + loai([_b])))
    B.nom(f"{_fa['pl']} ca {_fb['pl']} ca āhārā", f"các dưỡng chất {MEM[_a]} và {MEM[_b]}")
    B.nom(f"{_fa['pl']} ca {_fb['pl']} ca indriyā", f"các năng lực {MEM[_a]} và {MEM[_b]}")
    B.nom(f"{_fa['pl']} ca {_fb['pl']} ca khandhā", f"các {K} {MEM[_a]} và {MEM[_b]}")
    B.nom(f"{_fa['nom']} ca {_fb['nom']} ca kabaḷīkāro āhāro", f"{P.KABALI} {MEM[_a]} và {MEM[_b]}", True)
    for _gen in ({_fa["genca"], _fa["gen"] + " ca"}):
        for _n, _nv in RUPA_DAT.items():
            B.dat(f"{_gen} {_fb['genca']} {_n}", f"{_nv} {MEM[_a]} và {MEM[_b]}")
            B.dat(f"{_gen} {_fb['gen']} ca {_n}", f"{_nv} {MEM[_a]} và {MEM[_b]}")
    B.dat(f"{_fa['genca']} {_fb['genca']}", f"những gì {MEM[_a]} và {MEM[_b]}")
SENSE_W = {}
for _s in S.SENSE:
    _vin = A.Y_NP[f"{_s[0]}viññāṇaṃ"]                                       # «thức qua mắt»
    _sah = A.X_ADJ[f"{_s[0]}viññāṇasahagataṃ"]                             # «có thức qua mắt đi kèm»
    _ay = S.AYATANA.format(s=_s[3])                                         # «lĩnh vực mắt»
    SENSE_W[_s[0]] = (_vin, _sah, _ay)
    A.X_NP[f"{_s[0]}viññāṇaṃ"] = _vin
    A.Y_NP[f"{_s[0]}viññāṇañca"] = _vin
    A.X_ADJ[f"{_s[0]}viññāṇasahagate"] = _sah
    A.Y_NP[f"{_s[0]}viññāṇasahagatā khandhā"] = f"các {K} {_sah}"
    B.nom(f"{_s[0]}viññāṇasahagatā khandhā", f"các {K} {_sah}")
    B.nom(f"{_s[0]}viññāṇasahagatā khandhā ca {_s[1][:-1]}ñca", f"các {K} {_sah} và {_ay}")
    B.nom(f"{_s[0]}viññāṇasahagato eko khandho ca {_s[1][:-1]}ñca {_s[0]}viññāṇañca",
          f"một {K} {_sah}, {_ay} và {_vin}", True)
    B.nom(f"{_s[0]}viññāṇasahagato eko khandho ca {_s[0]}viññāṇañca", f"một {K} {_sah} và {_vin}", True)
    B.nom(f"{_s[0]}viññāṇañca", _vin, True)
    B.dat(f"{_s[0]}viññāṇassa ca", _vin)
# ---- prose clauses of the object / predominance explanations new in this chapter
SEE = "quán xét điều ấy"                                    # taṃ paccavekkhati (1-01 «quán xét điều ấy»)
ENJOY = B.VERBS["assādeti abhinandati"]                     # «thỏa thích, vui thích» (1-03)
VIPASSATI = "nhìn thấy rõ"                                  # vipassati (1-01 «nhìn thấy rõ … là vô thường»)
GARU_V = "lấy {x} làm điều trân trọng mà {v}"               # = B «lấy X làm điều trân trọng mà quán xét»
LAB = B.LABELS
B.CLAUSE.update({
    "taṃ paccavekkhati assādeti abhinandati": f"{SEE}, {ENJOY}",
    "taṃ garuṃ katvā paccavekkhati assādeti abhinandati": GARU_V.format(x="điều ấy", v=f"quán xét, {ENJOY}"),
    "vipassati assādeti abhinandati": ENJOY,                # after «X aniccato…pe…» (verb already «nhìn thấy rõ X …»;
                                                            # = 2-08 / 2-10 «… là vô thường…, thỏa thích, vui thích»)
    "maggā vuṭṭhahitvā": "sau khi xuất khỏi con đường",    # = 1-01 «sau khi xuất khỏi con đường»
    "maggā": "từ con đường",                                # cut short (= 2-10 «jhānā…» «từ tầng thiền»)
    "ārammaṇādhipati": LAB["ārammaṇādhipati"],              # label after «…» (no dash)
    "ārammaṇūpanissayo": LAB["ārammaṇūpanissayo"],
    "sahajātaṃ": LAB["sahajātaṃ"], "pacchājātaṃ": LAB["pacchājātaṃ"],
})
_S = B.SENASANA
B.ACC["senāsanaṃ cittaṃ"] = f"{_S}, {TAM}"                   # «utuṃ… bhojanaṃ… senāsanaṃ cittaṃ upanissāya …»
B.nom("senāsanaṃ cittaṃ", f"{_S}, {TAM}", True)
B.nom("cittañca vatthuñca", f"{TAM} và {VAT}", True)
B.nom("cittañca mahābhūtā ca", f"{TAM} và các {MB}", True)
B.nom("cittañca sampayuttakā ca khandhā kabaḷīkāro āhāro ca", f"{TAM}, {SAMP_SG} và {P.KABALI}", True)
B.nom("cittañca sampayuttakā ca khandhā rūpajīvitindriyañca",
      f"{TAM}, {SAMP_SG} và {B.LEX['rūpajīvitindriyaṃ'][1]}", True)
for _k, _v in MEM.items():
    _f = forms(_k)
    B.ACC[f"vatthuṃ {_f['accpl']} khandhe"] = f"{VAT}, các {K} {_v}"          # = 3-02 (two objects, no «ca»)
    for _pl in {_f["pl"], _f["plx"]}:
        B.nom(f"purimā purimā {_pl}", f"những gì {_v} trước, trước nữa")       # noun cut off by …pe…
        B.nom(f"{_pl} khandhā ca cittañca mahābhūtā ca", f"các {K} {_v}, {TAM} và các {MB}")
        B.nom(f"{_pl} khandhā ca cittañca kabaḷīkāro āhāro ca", f"các {K} {_v}, {TAM} và {P.KABALI}")
        B.nom(f"{_pl} khandhā ca cittañca rūpajīvitindriyañca",
              f"các {K} {_v}, {TAM} và {B.LEX['rūpajīvitindriyaṃ'][1]}")
        B.nom(f"{_pl} khandhā ca vatthu ca", f"các {K} {_v} và {VAT}")
        B.NOMY[f"{_pl} khandhā ca cittañca"] = f"các {K} {_v} và {TAM}"
for _s in S.SENSE:
    _vin, _sah, _ay = SENSE_W[_s[0]]
    B.nom(f"{_s[0]}viññāṇasahagato eko khandho ca {_s[1][:-1]}ñca", f"một {K} {_sah} và {_ay}", True)
    A.X_NP[f"{_s[0]}viññāṇasahagate"] = f"các {K} {_sah}"   # «kāyaviññāṇasahagate…pe…» (noun cut off; = 3-02)
    A.X_NP[_s[1][:-1] + "ñca"] = _ay                         # «kāyāyatanañca…pe…» (cut off)
    B.dat(f"{_s[0]}viññāṇasahagatānañca khandhānaṃ", f"các {K} {_sah}")
SAMP_CITTA = f"các {K} {MEM['cittasampayutta']}"          # cittasampayuttakā khandhā «các khối gắn liền với tâm»
A.Y_NP.update({
    "cittasampayuttakā khandhā": SAMP_CITTA, "ahetukā cittasampayuttakā khandhā": f"các {K} {AHETUKA}, "
                                                                                  f"{MEM['cittasampayutta']}",
    "cittaṃ sampayuttakā khandhā ca": f"{TAM} và {SAMP_SG}",   # ^7-32-194 «cittaṃ sampayuttakā khandhā ca» (as written)
    "cittaṃ sampayuttakā ca khandhā": f"{TAM} và {SAMP_SG}",
    "cittañca sampayuttakā ca khandhā": f"{TAM} và {SAMP_SG}",     # one element before: «nó» (sample rule)
})
for _s in S.SENSE:
    _vin = SENSE_W[_s[0]][0]
    A.Y_NP.setdefault(f"{_s[0]}viññāṇaṃ sampayuttakā ca khandhā", f"{_vin} và {SAMP_SG}")
    B.nom(f"{_s[0]}viññāṇasahagato eko khandho", f"một {K} {SENSE_W[_s[0]][1]}", True)
    B.nom(f"{_s[0]}viññāṇasahagatā", f"các {K} {SENSE_W[_s[0]][1]}")       # cut short (noun supplied; = 3-02)
    B.nom(f"{_s[0]}viññāṇasahagatā khandhā {_s[1]}", f"các {K} {SENSE_W[_s[0]][1]}, {SENSE_W[_s[0]][2]}")
    B.nom(f"{_s[0]}viññāṇasahagato eko khandho ca {_s[1]} ca", f"một {K} {SENSE_W[_s[0]][1]} và {SENSE_W[_s[0]][2]}",
          True)
for _k, _v in MEM.items():
    C.BARE_ADJ[f"ahetukaṃ {forms(_k)['acc']}"] = S.CAT_NOUN.format(a=f"{AHETUKA}, {_v}")   # «ahetukaṃ cetasikaṃ…»
    B.ACC[f"{forms(_k)['accpl']} pahīne kilese"] = f"các phiền não {_v} đã được dứt bỏ"      # = 3-01 / 2-04
B.nom("cittasampayuttakā khandhā", SAMP_CITTA)
B.dat("cittasampayuttakānaṃ khandhānaṃ", SAMP_CITTA)
B.nom("cittasampayuttakā khandhā ca kabaḷīkāro āhāro ca", f"{SAMP_CITTA} và {P.KABALI}")
B.nom("cittasampayuttakā khandhā ca rūpajīvitindriyañca", f"{SAMP_CITTA} và {B.LEX['rūpajīvitindriyaṃ'][1]}")
B.dat("kaṭattā rūpānaṃ", S.KATATTARUPA)                      # «cittaṃ kaṭattā rūpānaṃ» (without «ca», as written)
B.dat("pacchimassa pacchimassa", "những gì sau, sau nữa")    # «… pacchimassa pacchimassa…pe…» (noun cut off)
UPEKKHA_I, SUKHA_I, DUKKHA_I = "năng lực bình thản", "năng lực dễ chịu", "năng lực khó chịu"   # pi-1
for _s in S.SENSE:
    _ind = S.INDRIYA.format(s=_s[3])                         # «năng lực mắt»
    B.nom(f"{_s[2][:-1]}ñca upekkhindriyañca", f"{_ind} và {UPEKKHA_I}", True)
    B.nom(f"{_s[2][:-1]}ñca sukhindriyañca", f"{_ind} và {SUKHA_I}", True)
    B.nom(f"{_s[2][:-1]}ñca dukkhindriyañca", f"{_ind} và {DUKKHA_I}", True)
B.CLAUSE.update({
    "paṭisandhikkhaṇe": S.PRE["paṭisandhikkhaṇe"],
    "maggā vuṭṭhahitvā maggaṃ garuṃ": "sau khi xuất khỏi con đường, lấy con đường làm điều trân trọng",
    "ārammaṇādhipati – ariyā maggā": f"{LAB['ārammaṇādhipati']} – các bậc thánh, từ con đường",
    ("cetopariyañāṇena cittasampayuttasamaṅgissa cittaṃ jānanti"):     # ^7-32-… as written (no «citta» before
        f"bằng {B.CETOPARIYA}, biết tâm của người có được {S.CAT_NOUN.format(a=MEM['cittasampayutta'])}",
})
for _x, _xv in (("cittasamuṭṭhānaṃ rūpāyatanañca", f"{S.AYATANA.format(s='hình sắc')} {MEM['cittasamuṭṭhāna']}"),
                ("anupādinnaṃ rūpāyatanañca", f"{S.AYATANA.format(s='hình sắc')} {MEM['anupādinna']}")):
    for _s in S.SENSE[:1]:
        B.nom(f"{_x} {_s[1][:-1]}ñca", f"{_xv} và {S.AYATANA.format(s=_s[3])}", True)
    B.nom(f"{_x} vatthu ca", f"{_xv} và {VAT}", True)
B.nom("anupādinnaṃ rūpāyatanaṃ", f"{S.AYATANA.format(s='hình sắc')} {MEM['anupādinna']}", True)
B.LEX_KEYS[:] = sorted(B.LEX, key=len, reverse=True)
_clause_39_prev = B.clause


def clause39(c):
    """+ a note before a clause: «(paṭhamagamanaṃ) acetasike khandhe garuṃ katvā …» (= 3-03)"""
    c = c.strip()
    m = re.fullmatch(r"(?P<n>\([^()]*\)) (?P<r>.+)", c)
    if m:
        return B.note_b(m["n"]) + " " + B.clause(m["r"])
    return _clause_39_prev(c)


B.clause = clause39


def clause39b(c):
    c = c.strip()
    if re.fullmatch(r"\([^()]*\)", c):                      # a note standing alone between commas
        return B.note_b(c)
    if c in B.LEX and B.LEX[c][0] == "NOM":                 # a subject cut short by …pe… («dve khandhā ca…pe…»)
        return B.LEX[c][1]
    m = re.fullmatch(r"(?P<h>\S+?) – (?P<r>.+)", c)         # «ārammaṇādhipati – …» (a second dash, as written)
    if m and m["h"] in LAB:
        return f"{LAB[m['h']]} – {B.clause(m['r'])}"
    if c.startswith("pubbe samudāciṇṇe…pe… "):             # cut object of another verb («… kilese jānanti»)
        return f"{B.ACC['pubbe samudāciṇṇe']}… {B.clause(c[len('pubbe samudāciṇṇe…pe… '):])}"
    m = re.fullmatch(r"(?P<a>.+ aniccato…pe… vipassati)…pe… (?P<r>.+)", c)
    if m:                                                   # «X aniccato…pe… vipassati…pe… domanassaṃ …»: both «…» kept
        return f"{B.clause(m['a'])}… {B.clause(m['r'])}"
    m = re.fullmatch(r"(?P<a>.+?…pe…) (?P<n>\([^()]*\)) (?P<b>.+)", c)
    if m:                                                   # «… jhānaṃ…pe… (saṃkhittaṃ, …) pubbe samudāciṇṇe…pe… …»
        return f"{B.clause(m['a'])} {B.note_b(m['n'])} {B.clause(m['b'])}"
    m = re.fullmatch(r"(?P<h>.+paccayena paccayo), (?P<n>\([^()]*\))", c)
    if m:                                                   # «… paccayo, (tīṇipi pūretvā kātabbā, …)»
        return f"{B.clause(m['h'])}, {B.note_b(m['n'])}"
    m = re.fullmatch(r"cetopariyañāṇena (?P<c>\S+?)samaṅgissa cittaṃ jān(?:āti|anti)", c)
    if m and m["c"] in MEM:                                 # «nocittasamaṅgissa» (no «citta» before samaṅgī; as written)
        return f"bằng {B.CETOPARIYA}, biết tâm của người có được {S.CAT_NOUN.format(a=MEM[m['c']])}"
    try:
        return clause39(c)
    except (ValueError, KeyError):
        if "paccayena paccayo" in c or "āyatan" not in c or not re.search(r"viññāṇassa|khandhānaṃ", c):
            raise
    return M3.gives_open(c)                                 # «Xāyatanaṃ … Yviññāṇassa» without its verb (= 1-03 / 3-01)


B.clause = clause39b
B.CLAUSE.update({
    "dibbena cakkhunā anupādinnaṃ rūpaṃ passati":
        B.CLAUSE["dibbena cakkhunā rūpaṃ passati"].replace("hình sắc", f"hình sắc {MEM['anupādinna']}"),
    "cittañca sampayuttakā khandhā ca": f"{TAM} và {SAMP_SG}",
    "phalaṃ garuṃ": "lấy thành quả làm điều trân trọng",    # = 3-02 «phalaṃ garuṃ katvā…pe…»
    "dvepi kātabbā": f"cả hai cũng {P.KATABBA}",           # = 3-04 «(evaṃ dvepi kātabbā)»
})
for _k, _v in MEM.items():
    _f = forms(_k)
    B.CLAUSE[f"dibbena cakkhunā {_f['acc']} rūpaṃ passati"] = \
        B.CLAUSE["dibbena cakkhunā rūpaṃ passati"].replace("hình sắc", f"hình sắc {_v}")
    A.X_ADJ[f"ahetuke {_f['accpl']}"] = f"{AHETUKA}, {_v}"
    A.Y_NP[f"{_f['acc']} rūpaṃ"] = P.RUPA_VISIBLE.format(m=_v)            # «nocittasaṃsaṭṭhasamuṭṭhānaṃ rūpaṃ»
    A.Y_NP[f"{_f['accca']} rūpaṃ"] = P.RUPA_VISIBLE.format(m=_v)
    B.dat(f"{_f['gen']} rūpānaṃ", P.RUPA_VISIBLE.format(m=_v))
    B.dat(f"vipākānaṃ {_f['gen']} khandhānaṃ", f"các {K} {VIPAKA_AND.format(c=_v)}")   # = 3-01
    for _pl in {_f["pl"], _f["plx"]}:
        B.nom(f"purimā purimā {_pl}", f"các {K} {_v} trước, trước nữa")   # noun cut off by …pe… (supplied)
        if not _k.endswith("upādā"):
            B.nom(_pl, f"các {K} {_v}")                                   # «cittasamuṭṭhānā…pe…» (supplied)
        for _k2, _v2 in MEM.items():
            B.nom(f"{_pl} khandhā ca {forms(_k2)['nom']} kabaḷīkāro āhāro ca", f"các {K} {_v} và {P.KABALI} {_v2}")
    for _s in S.SENSE:
        _oa, _a = S.AYATANA.format(s=_s[5]), S.AYATANA.format(s=_s[3])
        B.nom(f"{_f['acc']} {_s[4]}", f"{_oa} {_v}", True)
        B.nom(f"{_f['acc']} {_s[4][:-1]}ñca {_s[1][:-1]}ñca", f"{_oa} {_v} và {_a}", True)
        B.nom(f"{_f['acc']} {_s[4][:-1]}ñca vatthu ca", f"{_oa} {_v} và {VAT}", True)
        B.nom(f"{_f['acc']} {_s[4]} ca", f"{_oa} {_v} và", True)          # «… phoṭṭhabbāyatanaṃ ca…pe…»
for _s in S.SENSE:
    _vin, _sah, _ay = SENSE_W[_s[0]]
    _ind = S.INDRIYA.format(s=_s[3])
    B.nom(f"{_s[4][:-1]}ñca", S.AYATANA.format(s=_s[5]), True)          # «phoṭṭhabbāyatanañca…pe…»
    B.nom(f"{_s[2]} ca", f"{_ind} và", True)                             # «kāyindriyaṃ ca…pe…»
    B.nom(f"{_s[2][:-1]}ñca sukhindriyaṃ ca", f"{_ind} và {SUKHA_I}", True)
    B.nom(f"{_s[0]}viññāṇasahagatā khandhā ca", f"các {K} {_sah} và")
    B.nom(f"{_s[0]}viññāṇasahagatā khandhā {_s[1][:-1]}ñca", f"các {K} {_sah} và {_ay}")   # one «ca» (as written)
    A.X_NP[f"{_s[0]}viññāṇasahagataṃ"] = f"{K} {_sah}"                    # «…sahagataṃ…pe…» (= 3-02 / 1-03)
A.X_NP["pañcaviññāṇasahagataṃ"] = f"{K} {A.X_ADJ['pañcaviññāṇasahagataṃ']}"
C.BARE_ADJ["pañcaviññāṇasahagataṃ"] = A.X_NP["pañcaviññāṇasahagataṃ"]
Q.P.X_FULL["bāhiraṃ ekaṃ khandhaṃ cittañca"] = f"một {K} {MEM['bāhira']} và {TAM}"   # ^7-32-321 (one «ca»)
B.dat("sampayuttakānañca rūpānaṃ", "vật chất gắn liền với nó")          # ^7-32-… «rūpānaṃ» (as written)
B.ACC["pubbe samudāciṇṇe"] = "những gì đã từng quen khởi lên trước đây"  # noun cut off (B «… kilese jānanti»)
for _a, _b in PAIRS:
    _fa, _fb = forms(_a), forms(_b)
    _kb = f"các {K} {MEM[_a]} và {MEM[_b]}"
    B.nom(f"{_fa['pl']} ca {_fb['pl']} ca khandhā kabaḷīkāro āhāro ca", f"{_kb} và {P.KABALI}")
    B.nom(f"{_fa['pl']} ca {_fb['pl']} ca khandhā rūpajīvitindriyañca", f"{_kb} và {B.LEX['rūpajīvitindriyaṃ'][1]}")
    B.nom(f"pacchājātā {_fa['pl']} ca {_fb['pl']} ca khandhā", f"{_kb} sinh ra sau")
B.NOMY["cittañca sampayuttakā khandhā ca"] = f"{TAM} và {SAMP_SG}"      # ^7-32-345 «… khandhā ca» (as written)
for _k, _v in MEM.items():
    _f = forms(_k)
    B.ACC[f"{_f['accpl']} rūpe"] = f"{B.ACC['rūpe']} {_v}"                 # «upādinne rūpe… gandhe…» (sights)
    B.ACC[f"kāyaṃ {_f['accpl']} rūpe"] = f"{B.ACC['kāyaṃ']}, {B.ACC['rūpe']} {_v}"
    B.ACC[f"phoṭṭhabbe {_f['accpl']} khandhe"] = f"{B.ACC['phoṭṭhabbe']}, các {K} {_v}"
    B.ACC[f"{_f['acc']} cittaṃ"] = f"{TAM} {_v}"                           # «ajjhattikaṃ cittaṃ»
    B.ACC[f"{_f['acc']} utuṃ"] = f"{B.ACC['utuṃ']} {_v}"
    B.nom(f"{_f['acc']} utu", f"{B.ACC['utuṃ']} {_v}", True)
for _x in ("rase", "phoṭṭhabbe"):
    B.ACC[f"{_x} vatthuṃ"] = f"{B.ACC[_x]}, {VAT}"
for _a, _b in PAIRS:
    _fa, _fb = forms(_a), forms(_b)
    B.dat(f"{_fa['dat']} ca {_fb['dat']} ca kāyassa", f"thân thuộc {loai([_a, _b])}")
    B.dat(f"{_fa['dat']} dhammassa ca {_fb['dat']} dhammassa ca", S.cats_vi([_a, _b]))
    for _n, _nv in list(RUPA_Y.items()) + [("rūpaṃ", None)]:
        for _k2 in (_a, _b):
            _f2 = forms(_k2)
            if _nv is None:
                if _k2 == "upādā":                                         # «tayo mahābhūtā upādā ca rūpaṃ»
                    A.Y_NP["upādā ca rūpaṃ"] = S.UPADARUPA
                continue
            A.Y_NP[f"{_f2['pl']} ca {_n}"] = f"{_nv} {MEM[_k2]}"            # «tayo khandhā noupādā ca cittasamuṭṭhānaṃ rūpaṃ»
ADJ_SHORT = {"cittasahabhu": "cittasahabhū", "nocittasahabhu": "nocittasahabhū",     # stem forms qualifying
             "cittānuparivattiṃ": "cittānuparivatti"}                                # rūpaṃ (as written)
for _w, _k in ADJ_SHORT.items():
    for _n, _nv in RUPA_Y.items():
        A.Y_NP[f"{_w} {_n}"] = f"{_nv} {MEM[_k]}"
for _n, _nv in RUPA_Y.items():
    A.Y_NP[f"cittasahabhu ca nocittasahabhu ca {_n}"] = f"{_nv} {MEM['cittasahabhū']} và {MEM['nocittasahabhū']}"
SAMPADA_W = {"cakkhu": "mắt", "kāya": "thân", "vaṇṇa": P.VANNA, "sadda": "âm thanh", "gandha": "mùi", "rasa": "vị"}
for _w, _wv in SAMPADA_W.items():
    B.ACC[f"{_w}sampadaṃ"] = P.SAMPADA.format(x=_wv)                       # = 3-02 / 2-13 «sự thành tựu về …»
    B.nom(f"{_w}sampadā", P.SAMPADA.format(x=_wv), True)
B.LEX_KEYS[:] = sorted(B.LEX, key=len, reverse=True)
P.HEAD_32["Pacchājātāsevanapaccayā"] = join_and([cap(S.cond_name("pacchājāta")), S.cond_name("āsevana")])

# ================================================================ headings
DUKA_HEAD = {f"{cap(a)}dukaṃ": S.DUKA_NAME.format(x=D.duka_x(a if a in D.PAIR else "nocittasaṃsaṭṭha"))
             for a, _b in PAIRS}
DUKA_HEAD["Cittasaṃsaṭṭhadukaṃ"] = S.DUKA_NAME.format(x=D.duka_x("cittasaṃsaṭṭha"))
assert DUKA_HEAD["Cittadukaṃ"] == "Bộ đôi về tâm"
assert DUKA_HEAD["Sārammaṇadukaṃ"] == "Bộ đôi về những gì có đối tượng"
P.DUKA_HEAD.clear()
P.DUKA_HEAD.update(DUKA_HEAD)
for _h, _v in DUKA_HEAD.items():
    M3.EXACT_03[f"{_h} niṭṭhitaṃ."] = P.CLOSE.format(x=_v)
M3.EXACT_03["Mahantaradukaṃ niṭṭhitaṃ."] = P.CLOSE.format(x=S.ANTARADUKA["Mahantaradukaṃ"])

# ================================================================ notes new in this chapter
PANHA, KATABBA, SADISA, SAMKHITTA = P.PANHA, P.KATABBA, P.SADISA, P.SAMKHITTA   # câu hỏi / nên được làm / …
VARA_N = P.VARA_N                                           # «mục về sự …»
PATICCA_V, PACCAYA_V = VARA_N["Paṭiccavāro"], VARA_N["Paccayavāro"]
NINNANA = Q.NINNANA                                         # «không có sự khác biệt» (2-04 / 3-06)
GAMANA, FIRST_PASS, MULA, PUCCHITABBA = Q.GAMANA, Q.FIRST_PASS, Q.MULA, Q.PUCCHITABBA   # 3-01
GANANA2 = f"hai {C.GANANA} còn lại"                         # itare dve gaṇanā (= 3-01 / 3-04 GANANA2)
PATI = S.PRE["paṭisandhikkhaṇe"]                            # «vào khoảnh khắc kết nối tái sinh»
PATI_AH = S.PRE["ahetukapaṭisandhikkhaṇe"]
PATISANDHI_N, PAVATTI = P.PATISANDHI_N, P.PAVATTI          # «sự kết nối tái sinh» / «đời sống»
MOHA = Q.MOHA                                               # «si mê» (bare moho; = 2-04 / 3-01)
TINIYEVA_MOHO = f"{MOHA} chỉ có ở ba trường hợp"            # tīṇiyeva moho (new)
LAB = B.LABELS
ADHI2 = f"cả {LAB['ārammaṇādhipati']} lẫn {LAB['sahajātādhipati']}"   # = 3-04 ADHI2
ADHI_ONLY = f"chỉ có {LAB['ārammaṇādhipati']}"             # ārammaṇādhipatiyeva
ADHIPATI_W = "yếu tố chủ đạo"                               # adhipati (B «yếu tố chủ đạo …»; 4-10)
GARUKA = "các đối tượng được trân trọng"                    # garukārammaṇā (= 3-03 / 3-04)
PANCAVINNANA = B.LEX["pañcaviññāṇaṃ"][1]                    # «năm loại thức»
PURETUKAMA = "bởi người muốn làm cho đầy đủ"                # pūretukāmena (new)
PURIMA_PASS = f"{GAMANA} trước"                              # purimagamanaṃ (new; 3-01 FIRST_PASS «hướng đi thứ nhất»)
KHAC = "sự khác biệt là đây"                                 # imaṃ nānaṃ (new; nānākaraṇaṃ «sự khác biệt»)
GHATANA_P = f"sự kết hợp các {PANHA}"                        # pañhāghaṭanā (new; 4-10 «sự kết hợp»)
UDDHARITABBA = "nên được trích xuất"                        # uddharitabbaṃ (= 3-04 «… nên được trích xuất»)
ARUPA_ALL = "phần phi vật chất"                             # arūpaṃ (3-01 / 3-04 «phần phi vật chất»)
NIKKHITTA = "các thuật ngữ đã được nêu ra"                  # nikkhittapadāni (new)
FIRST_GHAT = f"phương pháp của kết hợp thứ nhất"            # paṭhamaghaṭanānayena (new; B GHAT_H «Các kết hợp»)
ASAMMOHA = "bởi người không nhầm lẫn"                       # asammohantena (1-03 «cho người không nhầm lẫn»)
PADA_PL = "các thuật ngữ"                                   # padā (C.PADA «thuật ngữ»)
YAVA, ASANNA = P.YAVA, P.ASANNA                             # «cho đến {x}» / «chúng sinh Vô Tưởng»
VITTH = P.VITTHARETABBA                                     # «nên được trình bày chi tiết»
VIBH = M3.VIBHAJITABBA                                      # «nên được phân tích»
PARIPUNNA = C.PARIPUNNA                                     # «đầy đủ»
ANULOMA_M = P.ANULOMA_M                                     # «chiều thuận»
NUMV = {"ekaṃ": "một", "dve": "hai", "tīṇi": "ba", "pañca": "năm", "cha": "sáu", "nava": "chín"}


def duka_ref(k):
    """«bộ đôi về …» of a pair of this chapter (lower case)"""
    return low(DUKA_HEAD[f"{cap(k)}dukaṃ"])


def chain_mem(k):
    """«chuỗi khởi đầu bằng hiện tượng …» (4-10 «Xmūlake»)"""
    return low(S.CHAIN_FROM.format(c=S.CAT_NOUN.format(a=MEM[k])))


MB_AJJH = f"các {MB} {MEM['ajjhattika']}"                  # ajjhattikā mahābhūtā


def gan_vara(v, evam=True, sabbe=""):
    """(Evaṃ) itare dve gaṇanāpi Xvāropi (sabbe) kātabbo"""
    # harmonise: the majority form of 3-07 / 3-08 / 3-10 / 4-01 «Như vậy, cả … lẫn … đều nên được làm»
    s = f"cả {GANANA2} lẫn {VARA_N[v]}{', tất cả' if sabbe else ''} đều {KATABBA}"
    return f"Như vậy, {s}" if evam else cap(s)


SAMP_V, NIS_V = "Sampayuttavāro", "Nissayavāro"
NOTE_39 = {
    "paṭiccasadisā": SADISA.format(y=PATICCA_V), "paṭiccasadisaṃ": SADISA.format(y=PATICCA_V),
    "paccayasadisā": SADISA.format(y=PACCAYA_V),
    "Evaṃ itare dve gaṇanāpi sampayuttavārāpi kātabbā.": gan_vara(SAMP_V) + ".",
    "Evaṃ itare dve gaṇanāpi sampayuttavāropi kātabbā.": gan_vara(SAMP_V) + ".",
    "Evaṃ itare dve gaṇanāpi sampayuttavāropi kātabbo.": gan_vara(SAMP_V) + ".",
    "Evaṃ itare dve gaṇanāpi nissayavāropi kātabbo.": gan_vara(NIS_V) + ".",
    "Evaṃ itare dve gaṇanāpi sampayuttavāropi sabbe kātabbā.": gan_vara(SAMP_V, sabbe=True) + ".",
    "Itare dve gaṇanāpi sampayuttavāropi kātabbo.": gan_vara(SAMP_V, evam=False) + ".",   # = 3-04
    "Itare dve gaṇanāpi sampayuttavāropi sabbaṃ kātabbaṃ.": gan_vara(SAMP_V, evam=False, sabbe=True) + ".",
    "evaṃ itare dvepi gaṇanā kātabbā": f"{GANANA2} cũng {KATABBA} như vậy",
    "itare dve gaṇanā, imassa sadisāyeva kātabbā": f"{GANANA2}, cũng chỉ {KATABBA} giống như phần này",
    "paccayavāre nissayasadiso": f"{SADISA.format(y=S.cond_name('nissaya'))} trong {PACCAYA_V}",
    "yāva mahābhūtā": YAVA.format(x=f"các {MB}"),            # = 5-04 / 3-04
    "yāva utusamuṭṭhānaṃ": YAVA.format(x=f"vật chất {S.MOD['utusamuṭṭhānaṃ']}"),
    "yāva asaññasattā kātabbā": f"{KATABBA} {YAVA.format(x=ASANNA)}",
    "yāva asaññasattā, evaṃ tīṇi noupādāmūlake":
        f"{YAVA.format(x=ASANNA)}, như vậy, trong {chain_mem('noupādā')} có ba",
    "paṭhamagamanasadisaṃ ninnānākaraṇaṃ, imaṃ nānaṃ": f"{SADISA.format(y=FIRST_PASS)}, {NINNANA}, {KHAC}",
    "dvepi gamanā paṭhamagamanasadisaṃ ninnānākaraṇaṃ. Ārammaṇādhipati sahajātādhipati kātabbā":
        (f"cả hai {GAMANA} đều {SADISA.format(y=FIRST_PASS)}, {NINNANA}. {cap(LAB['ārammaṇādhipati'])} và "
         f"{LAB['sahajātādhipati']} {KATABBA}"),
    "tīṇipi garukārammaṇā kātabbā, ārammaṇādhipatiyeva": f"cả ba đều {KATABBA} thành {GARUKA}, {ADHI_ONLY}",
    "ime dve pūretukāmena kātabbā, purimagamanasadisaṃ":
        f"hai trường hợp này {KATABBA} {PURETUKAMA}, {SADISA.format(y=PURIMA_PASS)}",
    "ime dvepi pūretukāmena sabbattha kātabbā, paṭhamagamanasadisaṃ ninnānākaraṇaṃ":
        f"cả hai trường hợp này {KATABBA} ở mọi chỗ {PURETUKAMA}, {SADISA.format(y=FIRST_PASS)}, {NINNANA}",
    "paṭisandhikkhaṇepi dve": f"{PATI} cũng có hai",
    "paṭisandhikkhaṇe dvepi kātabbā, saṃkhittaṃ": f"{PATI}, cả hai cũng {KATABBA}, {SAMKHITTA}",
    "paṭisandhikkhaṇe dvepi kātabbā": f"{PATI}, cả hai cũng {KATABBA}",
    "ahetukapaṭisandhikkhaṇe dvepi kātabbā": f"{PATI_AH}, cả hai cũng {KATABBA}",
    "paṭisandhikkhaṇe dvepi kātabbā, yāva ajjhattikā mahābhūtā":
        f"{PATI}, cả hai cũng {KATABBA}, {YAVA.format(x=MB_AJJH)}",
    "paṭisandhikkhaṇe tīṇipi kātabbā": f"{PATI}, cả ba cũng {KATABBA}",
    "paṭisandhikkhaṇe ekaṃ": f"{PATI} có một",
    "paṭisandhikkhaṇe dve": f"{PATI} có hai",
    "paṭisandhikkhaṇe ekaṃ, saṃkhittaṃ": f"{PATI} có một, {SAMKHITTA}",
    "paṭisandhikkhaṇe dve, saṃkhittaṃ": f"{PATI} có hai, {SAMKHITTA}",
    "paṭisandhikkhaṇe ekaṃ kātabbaṃ": f"{PATI}, một trường hợp {KATABBA}",
    "paṭisandhikkhaṇe ekaṃ kātabbaṃ, saṃkhittaṃ": f"{PATI}, một trường hợp {KATABBA}, {SAMKHITTA}",
    "paṭisandhikkhaṇe dve kātabbā": f"{PATI}, hai trường hợp {KATABBA}",
    "paṭisandhikkhaṇe tīṇi kātabbā": f"{PATI}, ba trường hợp {KATABBA}",
    "paṭisandhikkhaṇe dvepi": f"{PATI} cũng có cả hai",
    "paṭisandhikkhaṇe": PATI,
    "paṭisandhiyā dve kātabbā": f"ở {PATISANDHI_N}, hai trường hợp {KATABBA}",
    "paṭisandhikkhaṇe dvepi paṭiccavārasadisā": f"{PATI}, cả hai cũng {SADISA.format(y=PATICCA_V)}",
    "paṭisandhikkhaṇe tīṇipi kātabbā paṭiccavārasadisā":
        f"{PATI}, cả ba cũng {KATABBA}, {SADISA.format(y=PATICCA_V)}",
    "paṭisandhikkhaṇe dvepi kātabbā paṭiccavārasadisā":
        f"{PATI}, cả hai cũng {KATABBA}, {SADISA.format(y=PATICCA_V)}",
    ("Nava pañhā pañcaviññāṇampi yathā ārammaṇapaccayā evaṃ kātabbaṃ, tīsuyeva moho. Sabbe pañhā "
     "pavattipaṭisandhiyā kātabbā asammohantena."):
        (f"Chín {PANHA}; cả {PANCAVINNANA} cũng {KATABBA} như ở trường hợp {S.cond_abl('ārammaṇa')}, chỉ ở ba "
         f"trường hợp có {MOHA}. Tất cả các {PANHA} {KATABBA} theo {PAVATTI} và {PATISANDHI_N}, {ASAMMOHA}."),
    "evaṃ pañcapi pañhā kātabbā, tīṇiyeva moho. Saṃkhittaṃ":
        f"cả năm {PANHA} cũng {KATABBA} như vậy, {TINIYEVA_MOHO}. {cap(SAMKHITTA)}",
    "paṭhamagamanasadisaṃ": SADISA.format(y=FIRST_PASS),
    "paṭhamagamanaṃ": FIRST_PASS,
    "ārammaṇādhipatiyeva": ADHI_ONLY,
    "evaṃ tīṇi kātabbāni, paṭhamagamanasadisaṃ. Pūritvā kātabbaṃ, ninnānākaraṇaṃ":
        (f"ba trường hợp {KATABBA} như vậy, {SADISA.format(y=FIRST_PASS)}. {cap(KATABBA)} cho đầy đủ, "
         f"{NINNANA}"),
    "āvajjanāpi vuṭṭhānampi natthi": "không có cả sự hướng đến lẫn sự xuất khỏi",   # = 3-03 / 3-04
    "Mūlaṃ pucchitabbaṃ, tīṇi upanissayā": f"{cap(MULA)} {PUCCHITABBA}, ba loại nương tựa mạnh mẽ",
    "tīṇi, paṭhamagamanasadisaṃ ninnānākaraṇaṃ": f"ba trường hợp, {SADISA.format(y=FIRST_PASS)}, {NINNANA}",
    "purejātasadisaṃ ninnānākaraṇaṃ": f"{SADISA.format(y=S.cond_name('purejāta'))}, {NINNANA}",
    "purejātasadisaṃ ninnānaṃ": f"{SADISA.format(y=S.cond_name('purejāta'))}, {NINNANA}",
    "purejātasadisaṃ, ninnānākaraṇaṃ": f"{SADISA.format(y=S.cond_name('purejāta'))}, {NINNANA}",
    "saṃkhittaṃ. Purejātasadisaṃ ninnānākaraṇaṃ":
        f"{SAMKHITTA}. {cap(SADISA.format(y=S.cond_name('purejāta')))}, {NINNANA}",
    "purejātasadisaṃ purejātaṃ kātabbaṃ. Sabbaṃ saṃkhittaṃ. Vitthāretabbaṃ":
        (f"{cap(LAB['purejātaṃ'])} {KATABBA} {SADISA.format(y=S.cond_name('purejāta'))}. Tất cả {SAMKHITTA}. "
         f"{cap(VITTH)}"),
    "pacchājātasadisaṃ kātabbaṃ": f"{KATABBA} {SADISA.format(y=S.cond_name('pacchājāta'))}",
    "Evaṃ navapi pañhā kātabbā. Ahetukanti sabbattha niyāmetabbaṃ, ekaṃyeva mohaṃ mūlapade.":
        (f"Cả chín {PANHA} cũng {KATABBA} như vậy. Ở mọi chỗ {Q.NIYAMETABBA.format(x=AHETUKA)}, ở thuật ngữ gốc "
         f"chỉ có một {MOHA}."),
    "Evaṃ dve pañhā pavattipaṭisandhi kātabbā. Saṃkhittaṃ.":
        f"Hai {PANHA}, {PAVATTI} và {PATISANDHI_N} {KATABBA} như vậy. {SAMKHITTA[0].upper()}{SAMKHITTA[1:]}.",
    "paṭiccasadisā, pañhāghaṭanā natthi": f"{SADISA.format(y=PATICCA_V)}, không có {GHATANA_P}",
    "paccayavārasadisā, pañhāghaṭanā natthi": f"{SADISA.format(y=PACCAYA_V)}, không có {GHATANA_P}",
    "Cittasaṃsaṭṭhadukaṃ yathā cittasampayuttadukaṃ evaṃ kātabbaṃ, ninnānākaraṇaṃ.":
        f"Như {duka_ref('cittasampayutta')}, {duka_ref('cittasaṃsaṭṭha')} {KATABBA} như vậy, {NINNANA}.",
    "Sabbe navapi pañhā kātabbā, paṭiccavārasadisā. Pañcaviññāṇampi kātabbaṃ. Tīṇiyeva moho.":
        (f"Tất cả chín {PANHA} đều {KATABBA}, {SADISA.format(y=PATICCA_V)}. {cap(PANCAVINNANA)} cũng {KATABBA}. "
         f"{cap(TINIYEVA_MOHO)}."),
    "pañca pañhā kātabbā. Tīṇi. Moho": f"năm {PANHA} {KATABBA}. Ba trường hợp. {cap(MOHA)}",
    "ārabbha kātabbā": f"{KATABBA} theo cách lấy làm đối tượng",
    "tīṇipi ārammaṇādhipati, sahajātādhipatipi kātabbā":
        f"cả ba đều là {LAB['ārammaṇādhipati']}, {LAB['sahajātādhipati']} cũng {KATABBA}",
    "vuṭṭhānaṃ natthi": "không có sự xuất khỏi",
    "tīṇi kātabbā, vuṭṭhānaṃ natthi": f"ba trường hợp {KATABBA}, không có sự xuất khỏi",
    "tīṇi pañhā kātabbā": f"ba {PANHA} {KATABBA}",
    "iminākāreneva pacchājāto vitthāretabbo": f"{S.cond_name('pacchājāta')} {VITTH} theo đúng cách này",
    "paccayavārasadisaṃ paṭisandhipi pavattipi kātabbā sabbesampi pañhānaṃ.":
        (f"{SADISA.format(y=PACCAYA_V)}, cả {PATISANDHI_N} lẫn {PAVATTI} đều {KATABBA} cho tất cả các "
         f"{PANHA}."),
    "anulomagaṇanā kātabbā": f"{C.GANANA} theo {ANULOMA_M} {KATABBA}",
    "arūpaṃ sabbaṃ uddharitabbaṃ. Cittasamuṭṭhānadukasadisaṃ.":
        f"Tất cả {ARUPA_ALL} {UDDHARITABBA}. {cap(SADISA.format(y=duka_ref('cittasamuṭṭhāna')))}.",
    "mahābhūtā chasupi pañhesu kātabbā, adhipatiyā tīsu natthi.":
        f"các {MB} {KATABBA} trong cả sáu {PANHA}, ở trường hợp {S.cond_name('adhipati')}, trong ba {PANHA} thì không có.",
    ('Evaṃ navapi pañhā kātabbā. "Ahetuka"nti niyāmetabbaṃ. Yathā anulome labbhati evaṃ kātabbaṃ. Tīṇi moho yathā '
     'cittasamuṭṭhānaduke evameva kātabbā.'):
        (f"Cả chín {PANHA} cũng {KATABBA} như vậy. {cap(Q.NIYAMETABBA.format(x='“' + AHETUKA + '”'))}. Điều gì có "
         f"được trong {ANULOMA_M} thì {KATABBA} như vậy. Ba trường hợp {MOHA} {KATABBA} đúng như trong "
         f"{duka_ref('cittasamuṭṭhāna')}."),
    "paṭiccavārasadisaṃ, sabbe mahābhūtā": f"{SADISA.format(y=PATICCA_V)}, tất cả các {MB}",
    "paṭiccasadisaṃ, sabbe mahābhūtā": f"{SADISA.format(y=PATICCA_V)}, tất cả các {MB}",
    "sabbe mahābhūtā paṭiccasadisaṃ": f"tất cả các {MB} {SADISA.format(y=PATICCA_V)}",
    ("Imaṃ cittasamuṭṭhānadukaṃ paccayavāre ārammaṇasadisaṃ. Channampi imesaṃ pañcaviññāṇamūlā kātabbā. "
     "Saṃkhittaṃ."):
        (f"Trong {PACCAYA_V}, {duka_ref('cittasamuṭṭhāna')} này {SADISA.format(y=S.cond_name('ārammaṇa'))}. Ở cả "
         f"sáu trường hợp này, các {MULA} bằng {PANCAVINNANA} đều {KATABBA}. {cap(SAMKHITTA)}."),
    ("Saṃkhittaṃ. Sabbaṃ kātabbaṃ. Paccayavārassa pañcaviññāṇaṃ channampi mūlā kātabbā. Sabbe mahābhūte tīṇiyeva "
     "moho. Saṃkhittaṃ."):
        (f"{cap(SAMKHITTA)}. Tất cả {KATABBA}. Với {PANCAVINNANA} của {PACCAYA_V}, các {MULA} của cả sáu trường "
         f"hợp đều {KATABBA}. Tất cả các {MB}; {TINIYEVA_MOHO}. {cap(SAMKHITTA)}."),
    "tīṇi, moho": f"ba trường hợp, {MOHA}",
    "Tīṇiyeva moho": cap(TINIYEVA_MOHO),
    "saṃkhittaṃ. Tīṇiyeva moho": f"{SAMKHITTA}. {cap(TINIYEVA_MOHO)}",
    "cittasamuṭṭhānadukasadisaṃ, ninnānākaraṇaṃ": f"{SADISA.format(y=duka_ref('cittasamuṭṭhāna'))}, {NINNANA}",
    "cittasamuṭṭhānadukasadisaṃ": SADISA.format(y=duka_ref("cittasamuṭṭhāna")),
    "cittasamuṭṭhānadukasadisā": SADISA.format(y=duka_ref("cittasamuṭṭhāna")),
    "ārammaṇādhipatipi sahajātādhipatipi kātabbā": f"{ADHI2} đều {KATABBA}",
    ("ārammaṇādhipatipi sahajātādhipatipi imesampi tiṇṇaṃ kātabbā. Navapi pañhā cittasamuṭṭhānadukasadisā. Ante "
     "tīṇi ārammaṇādhipatiyeva"):
        (f"{ADHI2} cũng {KATABBA} cho cả ba trường hợp này. Cả chín {PANHA} đều "
         f"{SADISA.format(y=duka_ref('cittasamuṭṭhāna'))}. Ở cuối, ba trường hợp {ADHI_ONLY}"),
    "nocittasahabhū mūlaṃyeva labbhati, cittasamuṭṭhānadukasadisā. Tīṇipi ninnānākaraṇaṃ":
        (f"chỉ có được {MULA} là {S.CAT_NOUN.format(a=MEM['nocittasahabhū'])}, "
         f"{SADISA.format(y=duka_ref('cittasamuṭṭhāna'))}. Cả ba đều {NINNANA}"),
    "cittasamuṭṭhānadukasadisā. Imampi ekaṃ kabaḷīkāraāhārasadisaṃ":
        (f"{cap(SADISA.format(y=duka_ref('cittasamuṭṭhāna')))}. Một trường hợp này cũng "
         f"{SADISA.format(y=P.KABALI)}"),
    "sabbaṃ paṭisandhiyaṃ kātabbaṃ, sahajātaṃ purejātampi":
        f"tất cả {KATABBA} ở {PATISANDHI_N}, cả {LAB['sahajātaṃ']} lẫn {LAB['purejātaṃ']}",
    "yathā cittasahabhūdukaṃ evaṃ imaṃ dukaṃ kātabbaṃ, ninnānākaraṇaṃ":
        f"như {duka_ref('cittasahabhū')}, {S.DUKA} này {KATABBA} như vậy, {NINNANA}",
    "yathā cittasaṃsaṭṭhasamuṭṭhānadukaṃ, evaṃ imampi dukaṃ, ninnānākaraṇaṃ":
        f"như {duka_ref('cittasaṃsaṭṭhasamuṭṭhāna')}, {S.DUKA} này cũng như vậy, {NINNANA}",
    "yathā cittasaṃsaṭṭhasamuṭṭhānadukasadisaṃ, ninnānākaraṇaṃ":   # «yathā … sadisaṃ» (both words; reported)
        f"cũng {SADISA.format(y=duka_ref('cittasaṃsaṭṭhasamuṭṭhāna'))}, {NINNANA}",
    "evaṃ nava pañhā kātabbā. Paccayavāre pañcaviññāṇampi kātabbaṃ, tīṇiyeva moho":
        (f"chín {PANHA} {KATABBA} như vậy. Trong {PACCAYA_V}, {PANCAVINNANA} cũng {KATABBA}, "
         f"{TINIYEVA_MOHO}"),
    "Saṃkhittaṃ. Yathā cittasahabhūduke ārammaṇaṃ evaṃ kātabbaṃ, ninnānākaraṇaṃ. Navapi pañhā.":
        (f"{cap(SAMKHITTA)}. Như {S.cond_name('ārammaṇa')} trong {duka_ref('cittasahabhū')}, {KATABBA} như "
         f"vậy, {NINNANA}. Cả chín {PANHA}."),
    "dvepi adhipatī kātabbā": f"cả hai {ADHIPATI_W} đều {KATABBA}",
    "dvepi adhipati kātabbā": f"cả hai {ADHIPATI_W} đều {KATABBA}",
    "Ekāyeva adhipati kātabbā, navapi pañhā. Yathā cittasahabhūdukaṃ, evaṃ kātabbaṃ, ninnānākaraṇaṃ":
        (f"Chỉ một {ADHIPATI_W} {KATABBA}, cả chín {PANHA}. Như {duka_ref('cittasahabhū')}, {KATABBA} như vậy, "
         f"{NINNANA}"),
    "navapi pañhā cittasahabhūdukasadisā": f"cả chín {PANHA} đều {SADISA.format(y=duka_ref('cittasahabhū'))}",
    "navapi pañhā cittasahabhūdukasadisā, ninnānākaraṇaṃ":
        f"cả chín {PANHA} đều {SADISA.format(y=duka_ref('cittasahabhū'))}, {NINNANA}",
    "cittasahabhūdukasadisā": SADISA.format(y=duka_ref("cittasahabhū")),
    "cittasahabhūdukasadisā, ninnānākaraṇaṃ": f"{SADISA.format(y=duka_ref('cittasahabhū'))}, {NINNANA}",
    "cittasahabhūdukasadisā, ninnānākaraṇaṃ. Tīṇipi pacchājātā. Dve. Ekamūlānaṃ ekā ghaṭanā":
        (f"{SADISA.format(y=duka_ref('cittasahabhū'))}, {NINNANA}. Cả ba đều là {LAB['pacchājātā']}. Hai trường "
         f"hợp. Ở các chuỗi có một {MULA}, có một kết hợp"),
    "cittasahabhūdukasadisā ninnānākaraṇā. Tīṇipi sahajātā, nānākkhaṇikā":
        (f"{SADISA.format(y=duka_ref('cittasahabhū'))}, {NINNANA}. Cả ba đều là {LAB['sahajātā']}, "
         f"{LAB['nānākkhaṇikā']}"),
    "cittasahabhūgamanasadisā, ekaṃyeva kabaḷīkāraṃ āhāraṃ":
        f"{SADISA.format(y=GAMANA + ' của ' + duka_ref('cittasahabhū'))}, chỉ một {P.KABALI}",
    "sabbattha nava, anulomamātikā": f"{P.SABBATTHA_N.format(n='chín')}, {P.MATIKA.format(m=ANULOMA_M)}",
    "Saṃkhittaṃ. Evaṃ navapi pañhā kātabbā. Pañcaviññāṇampi pavesetvā tīṇiyeva moho.":
        (f"{cap(SAMKHITTA)}. Cả chín {PANHA} cũng {KATABBA} như vậy. Kể cả khi đưa {PANCAVINNANA} vào, "
         f"{TINIYEVA_MOHO}."),
    "evaṃ pañca kātabbā, tīṇiyeva moho": f"năm trường hợp {KATABBA} như vậy, {TINIYEVA_MOHO}",
    "saṃkhittaṃ, sabbaṃ kātabbaṃ": f"{SAMKHITTA}, tất cả {KATABBA}",
    "Mūlaṃ": cap(MULA),
    "dve adhipatī tiṇṇampi kātabbā": f"hai {ADHIPATI_W} {KATABBA} cho cả ba",
    "tiṇṇampi ekāyeva adhipati": f"cả ba chỉ có một {ADHIPATI_W}",
    "tiṇṇampi ekasadisā": "cả ba đều giống nhau",
    "tīṇipi pūretvā kātabbā, cittassāti kātabbā, sampayuttakānañcāti kātabbā":
        (f"cả ba đều {KATABBA} cho đầy đủ, {KATABBA} cả cho {TAM}, {KATABBA} cả cho các {K} gắn liền "
         f"với nó"),
    "evaṃ navapi pañhā kātabbā": f"cả chín {PANHA} cũng {KATABBA} như vậy",
    "nava pañhā kātabbā": f"chín {PANHA} {KATABBA}",
    ("Idha atthi sabbaṭṭhāne sahajātaṃ paccayavārasadisaṃ. Purejātaṃ purejātasadisaṃ. Pacchājātaṃ "
     "pacchājātasadisaṃ kātabbaṃ, ninnānākaraṇaṃ"):
        (f"Ở đây, ở mọi chỗ của {S.cond_name('atthi')}, {LAB['sahajātaṃ']} {SADISA.format(y=PACCAYA_V)}. "
         f"{cap(LAB['purejātaṃ'])} {SADISA.format(y=S.cond_name('purejāta'))}. {cap(LAB['pacchājātaṃ'])} "
         f"{KATABBA} {SADISA.format(y=S.cond_name('pacchājāta'))}, {NINNANA}"),
    "sabbaṃ vitthāretabbaṃ": f"tất cả {VITTH}",
    ("sahajātapaccayavārasadisaṃ ninnānākaraṇaṃ, paṭhamagamanasadisaṃyeva. Sabbe padā paṭhamaghaṭanānayena "
     "vibhajitabbā"):
        (f"phần {LAB['sahajātaṃ']} {SADISA.format(y=PACCAYA_V)}, {NINNANA}, chỉ {SADISA.format(y=FIRST_PASS)}. "
         f"Tất cả {PADA_PL} {VIBH} theo {FIRST_GHAT}"),
    "saṃkhittaṃ. Sabbe padā vibhajitabbā paṭhamaghaṭanānayena":
        f"{SAMKHITTA}. Tất cả {PADA_PL} {VIBH} theo {FIRST_GHAT}",
    "noupādāmūlake tīṇipi paṭiccasadisā, ninnānākaraṇā":
        f"trong {chain_mem('noupādā')}, cả ba đều {SADISA.format(y=PATICCA_V)}, {NINNANA}",
    "tīṇipi paṭiccasadisā, ninnānākaraṇā": f"cả ba đều {SADISA.format(y=PATICCA_V)}, {NINNANA}",
    "noupādāmūlake tīṇi, paṭisandhikkhaṇe tīṇipi kātabbā":
        f"trong {chain_mem('noupādā')} có ba, {PATI}, cả ba cũng {KATABBA}",
    "anulomamātikā vitthāretabbā": f"{P.MATIKA.format(m=ANULOMA_M)} {VITTH}",
    "nahetusadisaṃ, moho natthi": f"{SADISA.format(y=S.cond_neg_name('hetu'))}, không có {MOHA}",
    "saṃkhittaṃ. Upādinnamūlake tīṇi.": f"{SAMKHITTA}. Trong {chain_mem('upādinna')} có ba.",
    "upādinnamūlake tīṇi, paṭhamasseva rūpajīvitindriyaṃ, itaresu natthi":
        (f"trong {chain_mem('upādinna')} có ba, chỉ ở trường hợp thứ nhất có "
         f"{B.LEX['rūpajīvitindriyaṃ'][1]}, ở các trường hợp kia không có"),
    "saṃkhittaṃ. Yathā nikkhittapadāni vibhajitabbāni paripuṇṇāni":
        f"{SAMKHITTA}. {cap(VIBH)} {PARIPUNNA} như {NIKKHITTA}",
    "saṃkhittaṃ, yathā nikkhittapadāni vitthāretabbāni": f"{SAMKHITTA}, {VITTH} như {NIKKHITTA}",
    "saṃkhittaṃ, yathā nikkhittapadāni vibhajitabbāni": f"{SAMKHITTA}, {VIBH} như {NIKKHITTA}",
    "anulomaṃ": low(A.EXACT["Anulomaṃ."].rstrip(".")),
    "paccanīyaṃ": low(A.EXACT["Paccanīyaṃ."].rstrip(".")),
}
_note32_prev = P.note32


def note32(t):
    t = t.strip()
    for k in (t, t.rstrip()):
        if k in NOTE_39:
            return NOTE_39[k]
    if t.rstrip(". ") in NOTE_39 and t.endswith("."):
        return NOTE_39[t.rstrip(". ")] + "."
    return _note32_prev(t)


P.note32 = note32

# ================================================================ slips (rendered as meant; listed in the notes)
SLIPS = [
    ("cetasiko khandhe saṃsaṭṭhaṃ cittaṃ", "cetasike khandhe saṃsaṭṭhaṃ cittaṃ"),       # ^7-32-115 (2) nom. for acc.
    ("khandhā uppajanti", "khandhā uppajjanti"),                                       # ^7-32-120 «uppajanti»
    ("vodānassa. Maggassa, phalassa", "vodānassa, maggassa, phalassa"),               # ^7-32-124 (1) «.» for «,»
    ("anantarūpanissayo pakatūpanissayo", "anantarūpanissayo, pakatūpanissayo"),      # ^7-32-128 comma missing
    ("patthanaṃ kāyikaṃ sukhaṃ…", "patthanaṃ, kāyikaṃ sukhaṃ…"),                       # ^7-32-172 comma missing
    ("dhammā cittavippayuttassa sahajātaṃ", "dhammā cittavippayuttassa dhammassa sahajātaṃ"),   # «dhammassa» missing
    ("cittasaṃsaṭṭhā sampayuttakā khandhā", "cittaṃ saṃsaṭṭhā sampayuttakā khandhā"),   # ^7-32-… one word for two
    ("khandhañca citañca", "khandhañca cittañca"),                                     # «citañca»
    ("cittasahabhuṃ eka khandhañca", "cittasahabhuṃ ekaṃ khandhañca"),                 # «eka»
    ("ahetukā nocitte khandhā vicikicchāsahagate", "ahetukā nocittā khandhā, vicikicchāsahagate"),  # ^7-32-… (1)
    ("No upādā dhammo", "Noupādā dhammo"),                                             # spacing
    ("Upādā dhammañca noupādā dhammañca dhammaṃ", "Upādā ca noupādā ca dhammaṃ"),     # ^7-32-387 «dhamma» thrice
    ("āsevanapaccayena paccayo … ekaṃ", "āsevanapaccayena paccayo… ekaṃ"),             # spacing
    ("paccayo …pe…", "paccayo…pe…"), ("cakkhuṃ …pe…", "cakkhuṃ…pe…"), ("kāyāyatanaṃ …pe…", "kāyāyatanaṃ…pe…"),
    ("paṭisandhikkhaṇe …pe…", "paṭisandhikkhaṇe…pe…"), ("cakkhuviññāṇassa …pe…", "cakkhuviññāṇassa…pe…"),
    ("pakatūpanissayo …pe…", "pakatūpanissayo…pe…"), ("deti …pe…", "deti…pe…"),
    ("(Mūlaṃ pucchitabbaṃ )", "(Mūlaṃ pucchitabbaṃ)"),
]
_normalize_prev = P.normalize


BAHIRA_TOK = "zbāhiraṃ"                                     # internal token (never written): bāhiraṃ as the pair
A.X_ADJ[BAHIRA_TOK] = MEM["bāhira"]                         # member before «ekaṃ khandhañca …» (not the modifier
A.X_ADJ[f"ahetukaṃ {BAHIRA_TOK}"] = f"{AHETUKA}, {MEM['bāhira']}"
for _n, _nv in RUPA_Y.items():                              # of mahābhūta, which A moves after the noun)
    A.Y_NP.pop(f"cittaṃ {_n}", None)                        # «cittaṃ kaṭattā ca rūpaṃ» = «tâm và vật chất …»
    A.Y_NP.pop(f"cittañca {_n}", None)                      # (citta the noun, not the member)
A.Y_NP.pop("cittaṃ rūpaṃ", None)
A.Y_NP.pop("cittañca rūpaṃ", None)


def normalize(t):
    for a, b in SLIPS:
        t = t.replace(a, b)
    if "dhammaṃ" in t:
        t = t.replace("bāhiraṃ ekaṃ khandhañca", f"{BAHIRA_TOK} ekaṃ khandhañca")
    return _normalize_prev(t)


# ---- distribution: commas inside a note do not split the items; a count or a note after a piece; modifiers
#      without «…» («bāhiraṃ āhārasamuṭṭhānaṃ utusamuṭṭhānaṃ ekaṃ mahābhūtaṃ paṭicca …»)
_distribution_prev = A.distribution
COMMA_IN_NOTE = "§"


def distribution(text):
    t = re.sub(r"\([^()]*\)", lambda m: m[0].replace(", ", COMMA_IN_NOTE), text)
    return _distribution_prev(t)


A.distribution = distribution
_note32_c = note32


def note32c(t):
    return _note32_c(t.replace(COMMA_IN_NOTE, ", "))


P.note32 = note32c
_dist_sub_39 = A.dist_sub
MODS_RE = "|".join(re.escape(m) for m in sorted(A.MOD, key=len, reverse=True))
NUMS_RE = "ekaṃ|dve|tīṇi|cattāri|pañca|cha|satta|nava"


def dist_sub39(item):
    it = item.strip().replace(COMMA_IN_NOTE, ", ")
    m = re.fullmatch(r"(?:(?P<p>paṭisandhikkhaṇe) )?bāhiraṃ ekaṃ khandhaṃ cittañca paṭicca (?P<y>.+)", it)
    if m:                                                   # ^7-32-321 «bāhiraṃ ekaṃ khandhaṃ cittañca» (one «ca»)
        d = S.DIST.format(y=A.y_phrase(m["y"]), x=Q.P.X_FULL["bāhiraṃ ekaṃ khandhaṃ cittañca"])
        return f"{S.PRE[m['p']]}, {d}" if m["p"] else d
    m = re.fullmatch(rf"(?P<p>paṭisandhikkhaṇe|ahetukapaṭisandhikkhaṇe) (?P<n>{NUMS_RE})", it)
    if m:                                                   # «paṭisandhikkhaṇe ekaṃ (saṃkhittaṃ)»
        return f"{S.PRE[m['p']]} có {NUMV[m['n']]}"
    m = re.fullmatch(rf"(?P<r>.+?) (?P<n>\([^()]*\)) (?P<c>{NUMS_RE})", it)
    if m:                                                   # «… khandhā (paṭisandhikkhaṇe dvepi kātabbā) tīṇi»
        return f"{dist_sub39(m['r'])} {M3.note03(m['n'])} {NUMV[m['c']]} trường hợp"
    m = re.fullmatch(rf"(?P<m>(?:(?:{MODS_RE}) )*(?:{MODS_RE}))(?: (?P<r>.+))?", it)
    if m and " " in m["m"]:
        mods = ", ".join(A.MOD[x] for x in m["m"].split())
        if not m["r"]:                                      # the noun cut off by …pe…
            return mods
        mm = re.fullmatch(r"(?P<x>.+?) paṭicca (?P<y>.+)", m["r"])
        if mm:
            return S.DIST.format(y=A.y_phrase(mm["y"]), x=f"{A.x_phrase(mm['x'])} {mods}")
        return S.PATICCA.format(a=f"{A.x_phrase(m['r'])} {mods}")     # bare accusative (= 2-09)
    return _dist_sub_39(item.replace(COMMA_IN_NOTE, ", "))


A.dist_sub = dist_sub39
NUM_ALT = f"(?:{NUMS_RE})"
ABL_COUNT_RE = re.compile(rf"(?:(?:na|no)?\S+paccayā {NUM_ALT}(?:…pe…|, )?\s*)+\.?")


def abl_counts(t):
    """«Anantarapaccayā tīṇi, samanantarapaccayā tīṇi, sahajātapaccayā pañca.» (= 3-03 «Không do điều kiện sinh sau
    có chín trường hợp, …»)"""
    out = ""
    for m in re.finditer(rf"(?P<a>(?:na|no)?\S+paccayā) (?P<n>{NUM_ALT})(?P<s>…pe…|, )?", t):
        out += f"{S.parse_abl(m['a'])} có {NUMV.get(m['n'], S.NUMW.get(m['n']))} trường hợp"
        out += {"…pe…": "… ", ", ": ", ", None: ""}[m["s"]]
    return cap(out.strip()) + ("." if t.endswith(".") else "")


_translate_vara_prev = M3.translate_vara


def translate_vara39(t, name):
    s = t.strip()
    if ABL_COUNT_RE.fullmatch(s) and not s.startswith(("Hetupaccayā ", "Nahetupaccayā ")) and "dhammaṃ" not in s:
        return abl_counts(s)
    try:
        return _translate_vara_prev(t, name)
    except ValueError:
        if "(" in s or "dhammaṃ" in s:
            raise
    return D.translate_count_line(A.normalize(s))         # bare condition before …pe… (= 4-10 / 4-18)


M3.translate_vara = translate_vara39
NOVERB = re.compile(r"(?P<f>.+? dhammaṃ \S+ .+? dhamm[oā] uppajj\S+ \S+paccayā); (?P<d>.+?)(?P<e>\.(?: \(\d\))?)")


def vara_line39(t, name):
    """one Paṭicca … Sampayutta line: sentences (a frame and a count line may share a line); ^7-32-… (3) the dash of
    the frame missing («… naārammaṇapaccayā; paṭisandhikkhaṇe …»): no dash added, «; » kept"""
    m = NOVERB.fullmatch(t.strip())
    if m:
        head = M3.translate_vara(m["f"] + ".", name)[:-1]
        return f"{head}; {A.distribution(m['d'])}{m['e']}"
    sents = A.split_sents(t)
    if len(sents) > 1 and any(COUNT_START.match(x) for x in sents[1:]) and "dhammaṃ" in sents[0]:
        return " ".join(M3.translate_vara(x, name) for x in sents)
    return M3.translate_vara(t, name)


_vib_core_39 = M3.vib_core


def vib_core39(body):
    b = body.strip()
    if b.endswith("paccayo,"):                              # ^7-32-… «… paccayo, (tīṇipi …)» (comma before the note)
        return vib_core39(b[:-1]) + ","
    m = re.fullmatch(r"(?P<p>paṭisandhikkhaṇe)…pe… (?P<r>.+)", b)
    if m:                                                   # «paṭisandhikkhaṇe…pe… sampayuttapaccayena paccayo… ekaṃ»
        return f"{S.PRE[m['p']]}… {P._cont(vib_core39(m['r']))}"
    m = re.fullmatch(rf"(?P<h>.+?…\s*{NUM_ALT}); (?P<r>.+)", b)
    if m:                                                   # «… indriyapaccayena paccayo… tīṇi; paṭisandhikkhaṇe…pe…»
        return vib_core39(m["h"]) + "; " + P._cont(vib_core39(m["r"]))
    m = re.fullmatch(rf"(?P<h>.+paccayena paccayo) (?P<n>\([^()]*\)) (?P<c>{NUM_ALT})(?:, (?P<r>.+))?", b)
    if m:                                                   # «… nissayapaccayena paccayo (… sadisā) pañca»
        out = f"{_vib_core_39(m['h'])} {M3.note03(m['n'])} {NUMV[m['c']]} trường hợp"
        return out + (", " + P._cont(_vib_core_39(m["r"])) if m["r"] else "")
    m = re.fullmatch(r"(?P<l>\S+) – (?P<n>\([^()]*\))", b)
    if m and low(m["l"]) in LAB:                            # «Pakatūpanissayo – (tīṇi pañhā kātabbā)»
        return f"{cap(LAB[low(m['l'])])} – {M3.note03(m['n'])}"
    m = re.fullmatch(r"(?P<s>.+? dhammā) (?P<o>\S+ dhammassa ca \S+ dhammassa ca) (?P<l>(?:\S+aṃ, )*\S+aṃ)", b)
    if m and M3.labels_x(m["l"]) is not None:               # «… upādā dhammassa ca noupādā dhammassa ca pacchājātaṃ, …»
        return cap(B.UDDHARA.format(s=B.gives_np(m["s"]), o=B.gives_np(m["o"]), l=M3.labels_x(m["l"])))
    return _vib_core_39(b)


M3.vib_core = vib_core39
_prose_39 = B.prose


ARUPA_RUN = re.compile(r"(?P<h>.*?)(?P<a>(?:(?:ākāsānañc|viññāṇañc|ākiñcaññ)āyatanaṃ…pe… )+)(?P<r>\S+āyatanaṃ .+paccayena "
                       r"paccayo)")


def prose39(text):
    t = text.strip()
    m = ARUPA_RUN.fullmatch(t)
    if m and (not m["h"] or m["h"].endswith(", ")):
        # «…, ākāsānañcāyatanaṃ…pe… ākiñcaññāyatanaṃ…pe… rūpāyatanaṃ X…pe… … paccayo»: the cut ārūpa subjects stand
        # alone, the condition phrase before the first dative of the chain (family B rule)
        head = prose39(m["h"][:-2]) + ", " if m["h"] else ""
        run = "… ".join(B.LEX[a.strip()][1] for a in m["a"].split("…pe…") if a.strip()) + "… "
        return head + run + low(B.gives(m["r"]))
    if re.search(r"\([^()]*, [^()]*\)", t):                 # a comma inside a note does not split the clauses
        t = re.sub(r"\([^()]*\)", lambda m: m[0].replace(", ", COMMA_IN_NOTE), t)
    if " – " in t:                                          # ^7-32-… a second dash inside the explanation (kept)
        try:
            return _prose_39(t)
        except (ValueError, KeyError):
            return " – ".join(_prose_39(p) for p in t.split(" – "))
    res = _prose_39(t)
    if re.search(r" cho [^,;…]+, làm điều kiện bằng", res) and t.endswith("paccayena paccayo"):
        # the condition phrase landed after the first object of a dative run: re-cut the sentence at the «…pe…»
        # where the last S-O chain begins, so that the phrase stands before the first dative (family B rule)
        for mm in re.finditer(r"…pe… ", t):
            head, tail = t[:mm.start() + len("…pe…")], t[mm.end():]
            if not re.match(r"\S+āyatanaṃ ", tail):
                continue
            try:
                return _prose_39(head) + " " + low(B.gives(tail))
            except (ValueError, KeyError):
                continue
    return res


B.prose = prose39
_note_b_39 = B.note_b


def note_b39(t):
    return _note_b_39(t.replace(COMMA_IN_NOTE, ", "))


B.note_b = note_b39
_count_line_b_prev = M3.count_line_b


def count_line_b39(t):
    try:
        return _count_line_b_prev(t)
    except ValueError:
        if "(" in t:
            raise
    return D.translate_count_line(A.normalize(t))         # bare condition before …pe… (= 4-10 / 4-18)


M3.count_line_b = count_line_b39
# ---- Pañhāvāra chains «S O Xpaccayena paccayo… N (note)… Ypaccayena paccayo… N» (= 3-04 chain_line, per sentence)
CHAIN_HINT = re.compile(rf"paccayena paccayo(?:…(?:pe…)? ?(?:{NUMS_RE})\b| \([^()]*\)…)")


def chain_piece(p, first=False):
    p = p.strip()
    m = re.fullmatch(r"(?P<b>.*?)\s*(?P<n>\((?:[^()]|\([^()]*\))*\))", p)
    if m:
        return (chain_piece(m["b"], first) + " " if m["b"] else "") + M3.note03(m["n"])
    if p in S.NUMW:
        return C.CASES.format(n=S.NUMW[p])
    if not first:
        for sep in ("; ", ", "):
            if sep in p:                                    # «tīṇi, maggapaccayena paccayo» / «tīṇi; paṭisandhikkhaṇe»
                return sep.join(chain_piece(x) for x in p.split(sep))
    if p in S.PRE:
        return S.PRE[p]
    m = re.fullmatch(rf"(?P<k>{S.STEMS_RE})paccayena paccayo", p)
    if m:
        return B.VERB_GIVES.format(x=S.COND[m["k"]])
    if first:
        return _vib_core_39(p)
    return low(B.gives(low(p))) if not p[:1].isupper() else B.gives(low(p))


def chain_sentence(s):
    dot = s.endswith(".")
    body = s[:-1] if dot else s
    pieces = re.split(r"…(?:pe…)?", body)
    out = [chain_piece(p, i == 0) if p.strip() else "" for i, p in enumerate(pieces)]
    vi = "… ".join(out[:-1]) + ("…" if out[-1] == "" else "… " + out[-1])
    return vi + ("." if dot and out[-1] != "" else "")     # «…pe….» = «…» (B / A)


def vib_line39(t):
    t = B.norm(t).strip()
    if not CHAIN_HINT.search(t):
        return M3.vib_line(t)
    out = []
    for s in A.split_sents(t):
        if re.fullmatch(r"\(\d\)", s):
            out.append(s)
        elif CHAIN_HINT.search(s):
            try:
                out.append(chain_sentence(s))
            except (ValueError, KeyError):
                out.append(M3.vib_line(s))
        else:
            out.append(M3.vib_line(s))
    return " ".join(out)


# ---- lines whose «(» has no «)» in the Pāli (kept so): the open note is rendered as it stands
OPEN_NOTE = {
    "Nocittasahabhū dhammo cittasahabhussa dhammassa atthipaccayena paccayo – sahajātaṃ, purejātaṃ (saṃkhittaṃ. (2)":
        None,
    ("Upādinno dhammo anupādinnassa dhammassa atthipaccayena paccayo – sahajātaṃ, purejātaṃ, pacchājātaṃ, āhāraṃ "
     "(saṃkhittaṃ, yathā nikkhittapadāni vitthāretabbāni. (2)"): None,
}


def open_note_line(t):
    """«… – sahajātaṃ, purejātaṃ (saṃkhittaṃ. (2)»: the frame, the labels, then the unclosed note as written"""
    m = re.fullmatch(r"(?P<f>.+?paccayena paccayo) – (?P<l>.+?) \((?P<n>[^()]+?)\. (?P<x>\(\d\))", t)
    inner = NOTE_39.get(m["n"]) or A.note_inner(m["n"])
    return f"{M3.vib_core(m['f'])} – {B.labels(m['l'])} ({inner}. {m['x']}"


# ================================================================ line driver (= 3-02 driver)
COUNT_START = P.COUNT_START


# comma rule (5-03 / 4-18; harmonise 2026-11-27): a subject ending in «sinh ra» / «sinh» / «sinh khởi» takes a comma
# before the frame verb («… do tâm sinh ra, sinh khởi do điều kiện …», «… phái sinh, sinh khởi …», also before
# «sinh khởi khi lấy …»), so no «sinh sinh» / «sinh ra sinh khởi» appears
SINH_COMMA = re.compile(r"\b(sinh ra|sinh khởi|sinh) (?=sinh khởi (?:không do điều kiện|do điều kiện|khi lấy))")


def sinh_comma(v):
    return SINH_COMMA.sub(r"\1, ", v)


def build(lines, debug=False):
    out, errs = [], []
    name, pan = "Paṭiccavāro", False
    import time
    for i, line in enumerate(lines, 1):
        if "--time" in sys.argv:
            print("LINE", i, time.time(), flush=True)
        if not line.strip():
            out.append("")
            continue
        m = S.LINE_RE.match(line)
        h, t, sid = m["h"] or "", m["t"], m["id"] or ""
        try:
            t = normalize(t)
            sents = A.split_sents(t)
            if not h and not pan and len(sents) > 1 and COUNT_START.match(t) and "dhammaṃ" not in t:
                out.append(" ".join(M3.translate_vara(x, name) for x in sents) + sid)
                continue
            if h:
                inner = t.strip("*")
                core = re.sub(r"^\d+(?:-\d+)?\. ", "", inner)
                if core in DUKA_HEAD or core == "Mahantaradukaṃ":
                    pan, name = False, "Paṭiccavāro"
                if inner in C.VARA:
                    name = inner
                if inner == "Pañhāvāro":
                    pan = True
                out.append(h + P.heading(t, pan) + sid)
            elif not pan:
                out.append(sinh_comma(vara_line39(t, name).replace(",…", "…")) + sid)
            elif t.strip() in OPEN_NOTE:
                out.append(open_note_line(t.strip()) + sid)
            elif ("dhammassa" in t or "paccayena paccayo" in t) and not COUNT_START.match(t):
                out.append(sinh_comma(vib_line39(t)) + sid)
            else:
                out.append(M3.count_line_b(t) + sid)
        except (ValueError, KeyError, IndexError, TypeError, AttributeError) as e:
            if not debug:
                raise
            errs.append((i, f"{type(e).__name__}: {str(e)[:300]}"))
            out.append("ERR")
    return out, errs


# ================================================================ checks
CROSS_BOOK = [(x, 1) for x in PI1_MATRIX] + [("Bộ đôi xen giữa lớn", 1)]


def check_cross_book():
    texts = {b: "\n".join(p.read_text(encoding="utf-8") for p in sorted(S.RAILS_DIR[b].glob("*.md")))
             for b in {b for _, b in CROSS_BOOK}}
    missing = [(s, b) for s, b in CROSS_BOOK
               if s not in texts[b] and not (s.endswith(".") and s[:-1] + " [" in texts[b])]
    for s, b in missing:
        print(f"CROSS-BOOK MISSING in pi-{b}: {s}")
    assert not missing
    print(f"3-09 cross-book asserts: {len(CROSS_BOOK)} strings found")


def check_models(pali, out_lines):
    strip = lambda s: S.ID_TAIL.sub("", s)                 # noqa: E731
    model = {}
    for name in MODELS:
        mp = (S.PALI_DIR / name).read_text(encoding="utf-8").split("\n")
        mv = (S.OUT_DIR / name).read_text(encoding="utf-8").split("\n")
        for p, v in zip(mp, mv):
            if p.strip():
                model.setdefault(strip(p), (name, strip(v)))
    same, diff = 0, []
    for i, (p, v) in enumerate(zip(pali, out_lines), 1):
        if p.strip() and strip(p) in model:
            same += 1
            if model[strip(p)][1] != strip(v):
                diff.append((i, model[strip(p)], strip(v)))
    for i, (name, a), b in diff:
        print(f"MODEL DIFF line {i}:\n  {name}: {a}\n  3-09: {b}")
    print(f"lines identical in Pāli with the models: {same}; Vietnamese differs: {len(diff)}")
    return diff


def lookup(pat, n=3):
    """--lookup PAT [N]: the model lines (Pāli / Vietnamese) whose Pāli matches PAT (development aid; writes nothing)"""
    for name in MODELS:
        mp = (S.PALI_DIR / name).read_text(encoding="utf-8").split("\n")
        mv = (S.OUT_DIR / name).read_text(encoding="utf-8").split("\n")
        k = 0
        for p, v in zip(mp, mv):
            m = re.search(pat, p)
            if m and k < n:
                print(name, "PI:", p[max(0, m.start() - 120):m.end() + 120])
                print("    VI:", v[:700])
                k += 1


def main():
    if "--lookup" in sys.argv:
        i = sys.argv.index("--lookup")
        return lookup(sys.argv[i + 1], int(sys.argv[i + 2]) if len(sys.argv) > i + 2 else 3)
    debug = "--debug" in sys.argv
    pali = unicodedata.normalize("NFC", PALI.read_text(encoding="utf-8")).split("\n")
    out_lines, errs = build(pali, debug)
    if debug:
        rng = [a for a in sys.argv if re.fullmatch(r"\d+-\d+", a)]
        lo, hi = (map(int, rng[0].split("-")) if rng else (0, 10 ** 6))
        for i, e in errs:
            if lo <= i <= hi:
                print(i, e[:200])
                m = re.search(r"'([^']{4,})'", e)
                if "--ctx" in sys.argv and m:
                    j = pali[i - 1].find(m[1][:40])
                    if j >= 0:
                        print("    CTX:", pali[i - 1][max(0, j - 150):j + len(m[1]) + 100])
        print(len(errs), "errors")
        if "--find" in sys.argv:
            pat = sys.argv[sys.argv.index("--find") + 1]
            for i, (p, v) in enumerate(zip(pali, out_lines), 1):
                if re.search(pat, v):
                    print(f"{i} PI: {p}\n{i} VI: {v}")
        if "--show" in sys.argv:
            for i, (p, v) in enumerate(zip(pali, out_lines), 1):
                if p.strip() and lo <= i <= hi:
                    print(f"{i} PI: {p}\n{i} VI: {v}")
        return
    S.check_cross_book()
    A.check_cross_book()
    C.check_cross_book()
    B.check_cross_book_b()
    M3.check_cross_book()
    P.M5.check_cross_book()
    P.M23.check_cross_book()
    M28.check_cross_book()
    M14.check_cross_book()
    P.T.check_cross_book()
    P.check_cross_book()
    D.check_cross_book()
    check_cross_book()
    out_lines = [unicodedata.normalize("NFC", x) for x in out_lines]
    text = "\n".join(out_lines)
    assert len(out_lines) == len(pali)
    assert all(bool(a.strip()) == bool(b.strip()) for a, b in zip(pali, out_lines))
    diff = check_models(pali, out_lines)
    probs = S.check_lines(pali, text, "3-09")
    for p, v in zip([x for x in pali if x.strip()], [x for x in out_lines if x.strip()]):
        if p.count("…pe…") + p.replace("…pe…", "").count("…") != v.count("…"):
            probs.append(f"ellipsis count {p.count('…pe…') + p.replace('…pe…', '').count('…')} vs {v.count('…')}: "
                         f"{v[:90]!r}")
        if p.count("(") != v.count("(") or p.count(")") != v.count(")"):
            probs.append(f"bracket count differs: {v[:90]!r}")
    for p in probs[:120]:
        print("PROBLEM", p)
    if probs or diff:
        sys.exit(1)
    with open(OUT, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    segs = len(re.findall(r"\^[0-9A-Za-z-]+\s*$", text, flags=re.M))
    print(f"wrote {OUT.name}: {len(text.splitlines())} lines, {segs} segments; line checks OK")


if __name__ == "__main__":
    main()
