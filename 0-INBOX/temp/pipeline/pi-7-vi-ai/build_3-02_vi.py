# -*- coding: utf-8 -*-
"""pi-7 Vietnamese zero-shot, chapter 3-02-culantaraduka (Cūḷantaradukaṃ, the seven pairs 7 … 13, whole chapter).

Every repeated frame comes from the frame setters (imported, extended in memory only; no other file is edited):
    family A  build_1-01A_vi   Paṭiccavāra frames, distribution phrases, Saṅkhyāvāra count lines, notes
    family C  build_1-01C_vi   vāra frames (sahajāta / paccaya / nissaya / saṃsaṭṭha / sampayutta), notes
    family B  build_1-01B_vi   Pañhāvāra frame «A làm điều kiện bằng điều kiện X cho B», LEX, prose clauses
    2-14      build_2-14_vi    the latest finished later-triplet stack (2-08 / 1-03 driver, 1-05 / 2-03 layers)
    4-16      build_4-16_vi    the members of these seven pairs and their headings (Tikaduka setter)
What is new here: the pair members registered in the tables (pi-1 matrix ^1-M2-7 … 13, the wording 4-16 / 5-04
use), the matter words of the sappaṭigha pair (pi-1 rūpakaṇḍa), a line driver that goes back to the Paṭicca
frames at each new pair, and the notes this chapter has and the models have not (all in notes-3-02.md).

    python -I -X utf8 -B build_3-02_vi.py           writes AI_translation/vietnamese/…/3-02-culantaraduka.md
    python -I -X utf8 -B build_3-02_vi.py --debug   prints the lines no rule covers (writes nothing)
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
M14 = importlib.import_module("build_2-14_vi")     # latest later-triplet stack (imports 2-08 / 1-03 / 1-05 / 2-03)
M28 = M14.M28
M3, M5, M23 = M28.M3, M28.M5, M28.M23
C, A, S, B = M3.C, M3.A, M3.S, M3.B
T = importlib.import_module("build_4-16_vi")       # pair members and pair headings (4-16 setter)
assert T.A is A and T.S is S
cap, low, join_and = S.cap, S.low, S.join_and

NAME = "3-02-culantaraduka.md"
PALI = S.PALI_DIR / NAME
OUT = S.OUT_DIR / NAME
K, MB, VAT = S.KHANDHA, S.MAHABHUTA, S.VATTHU
MODELS = ["1-01-kusalattika.md", "1-02-vedanattika.md", "1-03-vipakattika.md", "1-04-upadinnattika.md",
          "1-05-sankilitthattika.md", "2-01-vitakkattika.md", "2-02-pitittika.md", "2-03-dassanenapahatabbattika.md",
          "2-08-parittarammanattika.md", "2-09-hinattika.md", "2-10-micchattaniyatattika.md",
          "2-14-atitarammanattika.md", "3-06-oghayogagocchaka.md"]
BUILDER_3_01 = HERE / "build_3-01_vi.py"

# ================================================================ the seven pairs (pi-1 matrix ^1-M2-7 … 13; = 4-16 PAIR)
# key -> (stem used for the case endings, Vietnamese = pi-1 wording after «Các hiện tượng »)
MEM = {
    "sappaccaya": T.PAIR["sappaccaya"], "appaccaya": T.PAIR["appaccaya"],
    "saṅkhata": T.PAIR["saṅkhata"], "asaṅkhata": T.PAIR["asaṅkhata"],
    "sanidassana": T.PAIR["sanidassana"], "anidassana": T.PAIR["anidassana"],
    "sappaṭigha": T.PAIR["sappaṭigha"], "appaṭigha": T.PAIR["appaṭigha"],
    "rūpī": T.PAIR["rūpī"], "arūpī": T.PAIR["arūpī"],
    "lokiya": T.PAIR["lokiya"], "lokuttara": T.PAIR["lokuttara"],
    # «kenaci viññeyya» / «kenaci naviññeyya» (pi-1 «kenaci na viññeyyā», member b) are joined into one internal
    # token before parsing (parse input only; the Pāli is not changed)
    "kenaciviññeyya": T.PAIR["kenaci viññeyya"], "kenacinaviññeyya": T.PAIR["nakenaci viññeyya"],
}
PI1_MATRIX = [f"Các hiện tượng {MEM[k]}." for k in MEM if not k.startswith("kenaci")] + [
    "Các hiện tượng mà một loại thức nào đó có thể nhận biết.",
    "Các hiện tượng mà một loại thức nào đó không thể nhận biết."]
AHETUKA = M28.AHETUKA                                       # «không có gốc rễ»
VIPAKA_AND = M28.VIPAKA_AND                                 # «là quả của nghiệp và {c}» (1-02 / 2-08)


def forms(k):
    """the case forms of a pair member"""
    if k in ("rūpī", "arūpī"):
        st = k[:-1]                                         # rūp-
        return {"acc": st + "iṃ", "accca": st + "iñca", "nom": st + "ī", "pl": st + "ino", "plx": st + "ī",
                "accpl": st + "ino", "dat": st + "issa", "gen": st + "īnaṃ", "genca": st + "īnañca",
                "adhi": st + "ī adhipati", "fdat": None, "comp": st + "i"}
    st = k[:-1]
    return {"acc": st + "aṃ", "accca": st + "añca", "nom": st + "o", "pl": st + "ā", "plx": st + "ā",
            "accpl": st + "e", "dat": st + "assa", "gen": st + "ānaṃ", "genca": st + "ānañca",
            "adhi": st + "ādhipati", "fdat": st + "āya", "comp": st + "a"}


PAIRS = [("sappaccaya", "appaccaya"), ("saṅkhata", "asaṅkhata"), ("sanidassana", "anidassana"),
         ("sappaṭigha", "appaṭigha"), ("rūpī", "arūpī"), ("lokiya", "lokuttara"),
         ("kenaciviññeyya", "kenacinaviññeyya")]
TOKEN_RE = [(re.compile(r"(?<![^\s(–,;…])([Kk])enaci naviññeyy"), r"\1enacinaviññeyy"),
            (re.compile(r"(?<![^\s(–,;…])([Kk])enaci viññeyy"), r"\1enaciviññeyy")]


def tokenize(t):
    for rx, rep in TOKEN_RE:
        t = rx.sub(rep, t)
    return t


# ---- matter words of the sappaṭigha / rūpī pairs (pi-1 rūpakaṇḍa ^1-M… «yếu tố nước», «năng lực nữ tính» …)
APO = "yếu tố nước"                                          # āpodhātu (pi-1)
ITTHI, PURISA, JIVITA = "năng lực nữ tính", "năng lực nam tính", "năng lực sống"   # pi-1
KABALI = B.LEX["kabaḷīkāro āhāro"][1]                        # thức ăn trong vai trò dưỡng chất (pi-1, = B)
LOAI = "loại {m}"                                            # 1-04: a kind of matter qualified by a member
KAYA_THIS = "thân này thuộc {l}"                             # imassa Xssa kāyassa (1-04 «thân thuộc …» + «thân này»)
KAYA_P = "thân này đã sinh ra trước, thuộc {l}"              # purejātassa imassa Xssa kāyassa (= 1-04 KAYA_P)
RUPA_VISIBLE = "vật chất {m}"                                # sanidassanaṃ rūpaṃ (rūpa «vật chất», pi-1)
AJJHATTIKA_BAHIRA = "thuộc phần bên trong và bên ngoài"      # ajjhattikabāhira (pi-1 «thuộc phần bên trong / bên ngoài»)


def loai(keys):
    return join_and(LOAI.format(m=MEM[k]) for k in keys)


# ================================================================ family A / C tables (Paṭicca … Sampayutta vāras)
S.CAT.update(MEM)
RUPA_Y = {"cittasamuṭṭhānañca rūpaṃ": S.CITTASAMUTTHANA, "cittasamuṭṭhānaṃ rūpaṃ": S.CITTASAMUTTHANA,
          "kaṭattā ca rūpaṃ": S.KATATTARUPA, "kaṭattārūpaṃ": S.KATATTARUPA, "upādārūpaṃ": S.UPADARUPA}
RUPA_DAT = {"cittasamuṭṭhānānaṃ rūpānaṃ": S.CITTASAMUTTHANA, "cittasamuṭṭhānānañca rūpānaṃ": S.CITTASAMUTTHANA,
            "kaṭattārūpānaṃ": S.KATATTARUPA, "kaṭattā ca rūpānaṃ": S.KATATTARUPA, "upādārūpānaṃ": S.UPADARUPA}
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
for _a, _b in PAIRS:                                         # «sanidassanañca anidassanañca …» (both members)
    _fa, _fb = forms(_a), forms(_b)
    _both = f"{MEM[_a]} và {MEM[_b]}"
    A.X_ADJ[f"{_fa['accca']} {_fb['accca']}"] = _both
    A.Y_NP[f"{_fa['pl']} ca {_fb['pl']} ca tayo khandhā"] = f"ba {K} {_both}"
    for _n, _nv in RUPA_Y.items():
        A.Y_NP[f"{_fa['accca']} {_fb['accca']} {_n}"] = f"{_nv} {_both}"
A.X_NP["āpodhātuṃ"] = APO
for _s in S.SENSE:
    A.X_NP[_s[4]] = S.AYATANA.format(s=_s[5])                # phoṭṭhabbāyatanaṃ «lĩnh vực vật xúc chạm»
    A.Y_NP[_s[1]] = S.AYATANA.format(s=_s[3])                # cakkhāyatanaṃ (what arises) «lĩnh vực mắt»
    A.Y_NP[_s[4]] = S.AYATANA.format(s=_s[5])                # rasāyatanaṃ …
A.Y_NP.update({"āpodhātu": APO, "āpodhātu ca": APO, "itthindriyaṃ": ITTHI, "kabaḷīkāro āhāro": KABALI})
_x_phrase_prev = A.x_phrase


def x_phrase(text):
    """+ «X ekaṃ mahābhūtañca āpodhātuñca» / «X mahābhūte ca āpodhātuñca» / «phoṭṭhabbāyatanañca āpodhātuñca»"""
    t = text.strip()
    m = re.fullmatch(r"(?P<x>.+?)(?:ñca| ca) āpodhātuñca", t)
    if m:
        x = m["x"] + ("ṃ" if m["x"].endswith("a") else "")
        return join_and([_x_phrase_prev(x), APO])
    return _x_phrase_prev(t)


A.x_phrase = x_phrase

# ================================================================ family B tables (Pañhāvāro)
NANA = dict(B.NANA)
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
        B.nom(f"{_pl} khandhā ca kabaḷīkāro āhāro ca", f"các {K} {_v} và {KABALI}")
        B.nom(f"{_pl} khandhā ca rūpajīvitindriyañca", f"các {K} {_v} và {B.LEX['rūpajīvitindriyaṃ'][1]}")
        B.nom(f"{_pl} mahābhūtā", f"các {MB} {_v}")
        B.nom(f"{_pl} saddhā", f"{B.QUALITIES['saddh']} {_v}", True)
        B.ACC[f"{_f['accpl']} khandhe"] = f"các {K} {_v}"
    B.nom(f"{_f['nom']} eko khandho", f"một {K} {_v}", True)
    B.nom(f"{_f['nom']} eko khandho ca vatthu ca", f"một {K} {_v} và {VAT}", True)
    B.nom(f"vipāko {_f['nom']} eko khandho", f"một {K} {VIPAKA_AND.format(c=_v)}", True)
    B.nom(f"vipāko {_f['nom']}", S.CAT_NOUN.format(a=VIPAKA_AND.format(c=_v)), True)   # «vipāko appaṭigho…pe…»
    B.nom(_f["adhi"], f"yếu tố chủ đạo {_v}", True)
    B.nom(f"{_f['acc']} ekaṃ mahābhūtaṃ", f"một {MB} {_v}", True)
    B.dat(f"pacchimānaṃ pacchimānaṃ {_f['gen']} khandhānaṃ", f"các {K} {_v} sau, sau nữa")
    B.dat(f"{_f['gen']} khandhānaṃ", f"các {K} {_v}")
    B.dat(f"{_f['gen']} mahābhūtānaṃ", f"các {MB} {_v}")
    for _gen in (_f["gen"], _f["genca"]):
        for _n, _nv in RUPA_DAT.items():
            B.dat(f"{_gen} {_n}", f"{_nv} {_v}")
    B.dat(f"imassa {_f['dat']} kāyassa", KAYA_THIS.format(l=loai([_k])))
    B.dat(f"purejātassa imassa {_f['dat']} kāyassa", KAYA_P.format(l=loai([_k])))
    B.SAMANGI_C[_f["comp"]] = _v
    if _f["fdat"]:
        B.dat(f"{_f['fdat']} saddhāya", f"{B.QUALITIES['saddh']} {_v}")
    B.ACC[f"{_f['acc']} saddhaṃ"] = f"{B.QUALITIES['saddh']} {_v}"
    B.ACC[f"{_f['acc']} sīlaṃ"] = f"{B.QUALITIES['sīl']} {_v}"
for _a, _b in PAIRS:
    _fa, _fb = forms(_a), forms(_b)
    B.nom(f"{_fa['nom']} ca {_fb['nom']} ca dhammā", S.cats_vi([_a, _b]))
    B.dat(f"{_fa['dat']} ca {_fb['dat']} ca dhammassa", S.cats_vi([_a, _b]))
    B.dat(f"imassa {_fa['dat']} ca {_fb['dat']} ca kāyassa", KAYA_THIS.format(l=loai([_a, _b])))
    B.dat(f"purejātassa imassa {_fa['dat']} ca {_fb['dat']} ca kāyassa", KAYA_P.format(l=loai([_a, _b])))
    for _n, _nv in RUPA_DAT.items():
        B.dat(f"{_fa['genca']} {_fb['genca']} {_n}", f"{_nv} {MEM[_a]} và {MEM[_b]}")
B.ACC["sanidassanaṃ rūpaṃ"] = RUPA_VISIBLE.format(m=MEM["sanidassana"])
B.ACC.update({"itthindriyaṃ": ITTHI, "purisindriyaṃ": PURISA, "jīvitindriyaṃ": JIVITA, "āpodhātuṃ": APO,
              "kabaḷīkāraṃ āhāraṃ": KABALI, "kāyaṃ": B.ACC["kāyaṃ"]})
B.nom("āpodhātu", APO, True)
B.dat("āpodhātuyā", APO)
B.dat("āpodhātuyā ca", APO)
B.dat("itthindriyassa", ITTHI)
B.dat("kabaḷīkārassa āhārassa", KABALI)
for _s, _ay, _ind, _w, _oay, _ow in B.SENSES:
    B.dat(_ay[:-1] + "ssa", S.AYATANA.format(s=_w))                 # cakkhāyatanassa
    B.dat(_oay[:-1] + "ssa", S.AYATANA.format(s=_ow))               # phoṭṭhabbāyatanassa
    B.nom(f"{_oay[:-1]}ñca vatthu ca", f"{S.AYATANA.format(s=_ow)} và {VAT}", True)
    B.nom(f"{_ay[:-1]}ñca vatthu ca", f"{S.AYATANA.format(s=_w)} và {VAT}", True)
    B.nom(f"{_oay[:-1]}ñca {_ay[:-1]}ñca", f"{S.AYATANA.format(s=_ow)} và {S.AYATANA.format(s=_w)}", True)
    B.nom(f"{_ind[:-1]}ñca", S.INDRIYA.format(s=_w), True)          # «kāyindriyañca…pe…» (cut short)
B.nom("phalaṃ", B.PHALA, True)                                      # = 1-02
B.nom("nirodhā vuṭṭhahantassa nevasaññānāsaññāyatanaṃ",
      f"{dict(B.ARUPA)['nevasaññānāsaññāyatana']} {B.NIRODHA_VUTTHA}", True)   # = 1-02
_MODS = ("bāhiraṃ", "āhārasamuṭṭhānaṃ", "utusamuṭṭhānaṃ", "asaññasattānaṃ")
_MODS_VI = [S.MOD[_m] for _m in _MODS]
B.nom("bāhirā… āhārasamuṭṭhānā… utusamuṭṭhānā… asaññasattānaṃ mahābhūtā", f"các {MB} " + "… ".join(_MODS_VI))
LEX_PRE = {"bāhiraṃ… āhārasamuṭṭhānaṃ… utusamuṭṭhānaṃ… asaññasattānaṃ": "… ".join(_MODS_VI),   # noun cut off
           "bāhiraṃ, āhārasamuṭṭhānaṃ, utusamuṭṭhānaṃ, asaññasattānaṃ": ", ".join(_MODS_VI)}   # (= 1-03 dist_sub)
for _k, _v in LEX_PRE.items():
    B.LEX[_k] = ("PRE", _v)
B.nom("dve khandhā ca", f"hai {K} và")                               # «dve khandhā ca…pe…» (the second noun cut off)
for _a, _b in PAIRS:                                                 # «… sappaṭighānañca appaṭighānañca…pe…» (noun cut off)
    B.dat(f"{forms(_a)['genca']} {forms(_b)['genca']}", f"những gì {MEM[_a]} và {MEM[_b]}")
for _k in MEM:                                                       # «vatthuṃ anidassane khandhe» (two objects, no «ca»)
    B.ACC[f"vatthuṃ {forms(_k)['accpl']} khandhe"] = f"{VAT}, các {K} {MEM[_k]}"
for _s in S.SENSE:                                                   # «kāyaviññāṇasahagataṃ…pe…» (noun cut off; = 1-03
    C.BARE_ADJ[f"{_s[0]}viññāṇasahagataṃ"] = f"{K} {A.X_ADJ[_s[0] + 'viññāṇasahagataṃ']}"   # «kāyaviññāṇasahagato»)
B.LEX_KEYS[:] = sorted(B.LEX, key=len, reverse=True)

# ================================================================ headings
DUKA_HEAD = {f"{cap(k)}dukaṃ": S.DUKA_NAME.format(x=v) for k, v in T.DUKA_X.items()}   # pair headings (4-16 / 5-04)
assert DUKA_HEAD["Lokiyadukaṃ"] == "Bộ đôi về thế gian"
VARA_N = {w: low(S.SECTION[w]) for w in C.VARA}
HEAD_32 = {
    "Paccayānulomādi": S.ADI.format(x=S.PACCAYA_MODE["Paccayānulomaṃ"]),
    "Nissaya-saṃsaṭṭha-sampayuttavāro": cap(join_and([VARA_N[v] for v in ("Nissayavāro", "Saṃsaṭṭhavāro",
                                                                            "Sampayuttavāro")])),
    "Sahajāta-paccaya-nissaya-saṃsaṭṭha-sampayuttavāro": M3.HEAD_03["Sahajāta-paccaya-nissaya-saṃsaṭṭha-sampayuttavāro"],
    "Vipākāhārapaccayā": join_and([cap(S.cond_name("vipāka")), S.cond_name("āhāra")]),
}


def heading(t, pan):
    inner = t[1:-1] if t.startswith("*") and t.endswith("*") else t
    star = "*" if inner != t else ""
    m = re.fullmatch(r"(?P<d>\d+(?:-\d+)?\. )(?P<t>.+)", inner)
    num, core = (m["d"], m["t"]) if m else ("", inner)
    if core in DUKA_HEAD:
        return star + num + DUKA_HEAD[core] + star
    if core in HEAD_32:
        return star + num + HEAD_32[core] + star
    return M3.heading(t, pan)


# ================================================================ closings and exact lines
CLOSE = "{x} " + S.NITTHITA + "."
for _h, _v in DUKA_HEAD.items():
    M3.EXACT_03[f"{_h} niṭṭhitaṃ."] = CLOSE.format(x=_v)
M3.EXACT_03["Cūḷantaradukaṃ niṭṭhitaṃ."] = CLOSE.format(x=S.ANTARADUKA["Cūḷantaradukaṃ"])
M3.EXACT_03["Anulomaṃ."] = A.EXACT["Anulomaṃ."]

# ================================================================ notes new in this chapter
PANHA = A.PANHA                                             # «câu hỏi»
KATABBA = C.KATABBA                                         # «nên được làm» (kātabbaṃ / kātabbā / kātabbo)
VITTHARETABBA = "nên được trình bày chi tiết"               # vitthāretabbaṃ (sample / A / 5-04)
VITTHARETABBA_EVAM = C.VERB_EVAM["vitthāretabbaṃ"]          # «nên được trình bày chi tiết như vậy»
SADISA = M14.SADISA                                         # «giống như {y}» (2-14 / 2-10)
SABBATTHA_N = M14.SABBATTHA_N                               # «ở mọi chỗ đều có {n}» (A / C)
SAMKHITTA = B.SAMKHITTA                                     # «đã được tóm lược»
PAVATTI = M14.PAVATTI                                       # «đời sống» (2-01 / 2-14)
PATISANDHI_N = C.PATISANDHI_N                               # «sự kết nối tái sinh»
NIYAMETABBA = "nên được xác định"                           # niyāmetabbaṃ (= 2-02 NIYAMETABBA)
VIBHAJITABBA = M3.VIBHAJITABBA                              # «nên được phân tích»
AVASESA = C.AVASESA                                         # «những phần còn lại»
ONLY = "chỉ có {n} {p}"                                     # ekāyeva pañhā (A «ở mọi chỗ chỉ có ba câu hỏi»)
ASANNA = "chúng sinh Vô Tưởng"                              # asaññasattā (pi-6; sample MOD «của chúng sinh Vô Tưởng»)
YAVA = "cho đến {x}"                                        # yāva X (= 5-04 «(cho đến các yếu tố cơ bản)»)
assert S.MOD["asaññasattānaṃ"] == "của " + ASANNA
OTHER = "{n} {p} kia"                                       # itare (dve) pañhā «hai câu hỏi kia»
AGGE = "ở phần đầu"                                         # agge «at the head»
JANITVA = "sau khi đã biết rõ"                              # jānitvā
DASSETABBA = "nên được chỉ ra"                              # dassetabbāni (2-01 dīpetabbā «nên được chỉ ra»)
GHATANA = "các kết hợp"                                     # ghaṭanā (B GHAT_H «Các kết hợp»)
assert B.GHAT_H == cap(GHATANA)
NINNANAKARANA = importlib.import_module("build_3-06_vi").NINNANAKARANA
assert NINNANAKARANA == "không có sự khác biệt"             # = 3-06
MATIKA = "ma trận của {m}"                                  # anulomamātikā (core mātikā «ma trận»)
PADA = C.PADA                                               # «thuật ngữ»
REF = "phần về những gì {x}"                                # a member as a reference (4-10 / 2-08 REF_M)
PATICCA_V = VARA_N["Paṭiccavāro"]                           # «mục về sự tùy thuộc»
ANULOMA_M = low(C.MODE["anulomaṃ"])                         # «chiều thuận»
PACCANIYA_M = low(C.MODE["paccanīyaṃ"])                     # «chiều nghịch»
SUDDHA = low(S.SECTION["Suddhaṃ"])                          # «đơn thuần»
GANANA = C.GANANA                                           # «cách đếm»
SAPPACCAYA_DUKA = low(DUKA_HEAD["Sappaccayadukaṃ"])         # «bộ đôi về những gì có điều kiện»
FIVE = ("Sahajātavāro", "Paccayavāro", "Nissayavāro", "Saṃsaṭṭhavāro", "Sampayuttavāro")


def vara_list(words):
    """«Xvāropi Yvāropi …» -> «mục về …, mục về … và mục về …» (after «Cả»; = 2-08 «Cả a, b, c, d và e đều …»;
    3-01's «… lẫn …» gives «mục về sự hòa lẫn lẫn mục về sự gắn liền», reported)"""
    return join_and(VARA_N[cap(re.sub(r"pi$", "", w))] for w in words)


def tisu(n):
    return {"tīsupi": "trong cả ba", "dvīsupi": "trong cả hai"}[n]


NOTE_32 = {
    "yāva asaññasattā": YAVA.format(x=ASANNA),
    "Yāva asaññasattā": cap(YAVA.format(x=ASANNA)),
    "saṃkhittaṃ. Yāva asaññasattā": f"{SAMKHITTA}. {cap(YAVA.format(x=ASANNA))}",
    ("Evaṃ paccayavāropi nissayavāropi saṃsaṭṭhavāropi sampayuttavāropi vitthāretabbo, sabbattha ekāyeva "
     "pañhā."):
        (f"Cả {vara_list(['paccayavāropi', 'nissayavāropi', 'saṃsaṭṭhavāropi', 'sampayuttavāropi'])} đều "
         f"{VITTHARETABBA_EVAM}, {A.SABBATTHA_EKAM.split(' đều')[0]} {ONLY.format(n='một', p=PANHA)}."),
    "sabbattha ekāyeva pañhā": f"{A.SABBATTHA_EKAM.split(' đều')[0]} {ONLY.format(n='một', p=PANHA)}",
    "dve pañhā upanissayamūlaṃ": f"hai {PANHA} ở {A.chain_from('upanissaya')}",
    "Imaṃ dukaṃ yathā sappaccayadukaṃ, evaṃ gaṇetabbaṃ, ninnānākaraṇaṃ.":
        f"Như {SAPPACCAYA_DUKA}, {S.DUKA} này {C.VERB_EVAM['gaṇetabbaṃ']}, {NINNANAKARANA}.",
    "Saṃkhittaṃ, sabbe kātabbā.": f"{cap(SAMKHITTA)}, tất cả {KATABBA}.",
    "saṃkhittaṃ, sabbe kātabbā": f"{SAMKHITTA}, tất cả {KATABBA}",
    "sabbe kātabbā": f"tất cả {KATABBA}",
    "Evaṃ sabbe kātabbā.": f"Tất cả {KATABBA} như vậy.",
    "itarepi dve pañhā kātabbā": f"{OTHER.format(n='hai', p=PANHA)} cũng {KATABBA}",
    "itarepi dve kātabbā. Saṃkhittaṃ": f"{OTHER.format(n='hai', p='trường hợp')} cũng {KATABBA}. {cap(SAMKHITTA)}",
    "evaṃ sabbaṃ sappaccayagaṇanāhi saddhiṃ kātabbaṃ":
        f"tất cả {KATABBA} như vậy, cùng với các {GANANA} của {SAPPACCAYA_DUKA}",
    "vitthāretabbaṃ": VITTHARETABBA,
    "tīsupi kabaḷīkāro āhāro kātabbo": f"{tisu('tīsupi')}, {KABALI} {KATABBA}",
    "tīsupi rūpajīvitindriyaṃ": f"{tisu('tīsupi')}, {B.LEX['rūpajīvitindriyaṃ'][1]}",
    "tīsupi jīvitindriyaṃ agge kātabbaṃ": f"{tisu('tīsupi')}, {JIVITA} {KATABBA} {AGGE}",
    "avasesā dvepi pañhā kātabbā, paṭisandhi kabaḷīkāro āhāro dvīsupi kātabbo agge":
        (f"cả hai {PANHA} còn lại cũng {KATABBA}, {tisu('dvīsupi')}, {PATISANDHI_N}, {KABALI} {KATABBA} "
         f"{AGGE}"),
    "paṭisandhi vajjetabbā, kaṭattārūpā ca": f"{PATISANDHI_N} và {S.KATATTARUPA} nên được loại trừ",
    "sabbe mahābhūtā kātabbā": f"tất cả các {MB} {KATABBA}",
    "ime ajjhattikabāhirā mahābhūtā kātabbā": f"các {MB} {AJJHATTIKA_BAHIRA} này {KATABBA}",
    ("Appaṭighamūlakaṃ itarepi dve pañhā kātabbā. Ghaṭanepi tīṇi pañhā kātabbā. Ajjhattikā bāhirā mahābhūtā "
     "sabbe jānitvā kātabbā."):
        (f"Ở chuỗi khởi đầu bằng {S.CAT_NOUN.format(a=MEM['appaṭigha'])}, {OTHER.format(n='hai', p=PANHA)} "
         f"cũng {KATABBA}. Ở {GHATANA}, ba {PANHA} cũng {KATABBA}. Tất cả các {MB} {AJJHATTIKA_BAHIRA} "
         f"{KATABBA} {JANITVA}."),
    "sabbaṃ saṃkhittaṃ": f"tất cả {SAMKHITTA}",
    "Avasesā pañca pañhā paṭiccavārasadisā.": f"Năm {PANHA} còn lại {SADISA.format(y=PATICCA_V)}.",
    "evaṃ paccanīyagaṇanāpi kātabbā": f"{GANANA} theo {PACCANIYA_M} cũng {KATABBA} như vậy",
    ("Saṃsaṭṭhavārepi sabbattha ekaṃ, saṃkhittaṃ. Avigatapaccayā, ekāyeva pañhā. Dvepi vārā kātabbā."):
        (f"Trong {VARA_N['Saṃsaṭṭhavāro']} cũng vậy, {A.SABBATTHA_EKAM}, {SAMKHITTA}. "
         f"{cap(S.cond_abl('avigata'))}, {ONLY.format(n='một', p=PANHA)}. Cả hai mục đều {KATABBA}."),
    "Mūlaṃ kātabbaṃ": f"Điểm khởi đầu {KATABBA}",           # mūla (A «điểm khởi đầu của chuỗi»)
    "dvinnampi mūlā kātabbā": f"điểm khởi đầu của cả hai đều {KATABBA}",
    "paṭiccasadisā paṭhamapañhā": f"{PANHA} thứ nhất {SADISA.format(y=PATICCA_V)}",
    "paṭiccasadisaṃ yāva asaññasattā": f"{SADISA.format(y=PATICCA_V)}, {YAVA.format(x=ASANNA)}",
    "paṭiccasadisaṃ": SADISA.format(y=PATICCA_V),
    "purejātasadisaṃ": SADISA.format(y=S.cond_name("purejāta")),
    "anulomamātikā gaṇetabbā": f"{MATIKA.format(m=ANULOMA_M)} nên được đếm",
    "anulomamātikā kātabbā": f"{MATIKA.format(m=ANULOMA_M)} {KATABBA}",
    "nahetupaccayā nava pañhā, ahetukanti niyāmetabbaṃ":
        f"{S.cond_abl('hetu', True)} có chín {PANHA}, {NIYAMETABBA} là {AHETUKA}",
    "evaṃ avasesā pañhā, pavattipaṭisandhi vibhajitabbā":
        f"các {PANHA} còn lại cũng như vậy, {PAVATTI} và {PATISANDHI_N} {VIBHAJITABBA}",
    "pavattipaṭisandhi kātabbā": f"{PAVATTI} và {PATISANDHI_N} {KATABBA}",       # = 2-14 «Pavattipaṭisandhi kātabbā»
    ("Evaṃ paccanīyādīni gaṇanāpi sampayuttavārepi sabbe kātabbā. Ekoyeva pañho"):
        (f"Như vậy, cả các {GANANA} theo {PACCANIYA_M} và các mục khác, cả trong {VARA_N['Sampayuttavāro']}, "
         f"tất cả đều {KATABBA}. {cap(ONLY.format(n='một', p=PANHA))}"),
    ("Sahajātapaccaye satta, iha ghaṭanā natthi. Aññamaññapaccaye cha, nissayapaccaye satta pañhā, iha ghaṭanā "
     "natthi"):
        (f"Ở {C.CASE.format(c=S.cond_name('sahajāta'))} có bảy, ở đây không có {GHATANA}. "
         f"Ở {C.CASE.format(c=S.cond_name('aññamañña'))} có sáu, ở {C.CASE.format(c=S.cond_name('nissaya'))} "
         f"có bảy {PANHA}, ở đây không có {GHATANA}"),
    "pañca pañhā, ghaṭanā natthi": f"năm {PANHA}, không có {GHATANA}",
    ("naāsevanamūlake lokuttare suddhake vipākoti niyāmetabbaṃ, avasesā pakatikāyeva"):
        (f"trong {A.chain_from('āsevana', True)}, ở {REF.format(x=MEM['lokuttara'])} trong phần {SUDDHA}, "
         f"{NIYAMETABBA} là quả của nghiệp, {AVASESA} vẫn như bình thường"),
    "lokuttare arūpe vipākanti niyāmetabbaṃ":
        f"ở {REF.format(x=MEM['lokuttara'])}, {A.ARUPE}, {NIYAMETABBA} là quả của nghiệp",
    "naanantarapadādī paccanīyasadisā":
        f"{PADA} {S.cond_neg_name('anantara')} và các mục khác {SADISA.format(y=PACCANIYA_M)}",
    "nasamanantarapadādī paccanīyasadisā":
        f"{PADA} {S.cond_neg_name('samanantara')} và các mục khác {SADISA.format(y=PACCANIYA_M)}",
    "Saṃsaṭṭhavāro evaṃ vitthāretabbo, saha gaṇanāhi dve pañhā":
        f"{S.SECTION['Saṃsaṭṭhavāro']} {VITTHARETABBA_EVAM}, cùng với các {GANANA}, hai {PANHA}",
    "paṭisandhi kātabbā": f"{PATISANDHI_N} {KATABBA}",       # = 1-03 «paṭisandhi kātabbā {…}.»
    "evaṃ cattāripi gaṇanā paripuṇṇā": f"như vậy, cả bốn {GANANA} đều {C.PARIPUNNA}",
    ("Sahajātavāropi paccayavāropi nissayavāropi saṃsaṭṭhavāropi sampayuttavāropi evaṃ vitthāretabbā. "
     "Paccayavāre vatthu ca pañcāyatanāni ca dassetabbāni. Yathā yathā labbhati taṃ taṃ kātabbaṃ"):
        (f"Cả {vara_list([v + 'pi' for v in FIVE])} đều {VITTHARETABBA_EVAM}. "
         f"{cap(C.in_vara('paccayavāre'))}, {VAT} và năm lĩnh vực nhận biết {DASSETABBA}. "
         f"Điều gì có được như thế nào thì điều ấy {KATABBA} như thế ấy"),   # = 3-01 «yathā labbhanti tathā …»
}
VARA_SADISO = re.compile(r"(?P<x>\S+?vāro)(?P<pi>pi)? (?P<y>\S+?vāra)sadiso(?P<d>\.?)")
VARA_EVAM = re.compile(r"(?P<x>\S+?vāro)(?P<pi>pi)? evaṃ kātabbo(?P<d>\.?)")
SABBATTHA_RE = re.compile(r"sabbattha (?P<n>\S+)")


def note32(t):
    """inner text of «( … )» -> Vietnamese inner text, or None"""
    t = t.strip()
    if t in NOTE_32:
        return NOTE_32[t]
    m = VARA_SADISO.fullmatch(t)                             # (Sahajātavāropi paṭiccavārasadiso.) (= 2-03 / 2-10)
    if m:
        also = " cũng" if m["pi"] else ""
        return f"{S.SECTION[cap(m['x'])]}{also} {SADISA.format(y=VARA_N[cap(m['y'][:-1]) + 'o'])}{m['d']}"
    m = VARA_EVAM.fullmatch(t)                               # (Nissayavāropi evaṃ kātabbo.)
    if m:
        also = " cũng" if m["pi"] else ""
        return f"{S.SECTION[m['x']]}{also} {KATABBA} như vậy{m['d']}"
    m = SABBATTHA_RE.fullmatch(t)                            # (sabbattha ekaṃ / tīṇi / pañca) (= A / C)
    if m and m["n"] in S.NUMW:
        return SABBATTHA_N.format(n=S.NUMW[m["n"]])
    return None


_note_inner_prev = A.note_inner


def note_inner(t):
    r = note32(t)
    return r if r is not None else _note_inner_prev(t)


A.note_inner = note_inner
_note_b_prev = B.note_b


def note_b(t):
    r = note32(t[1:-1])
    return "(" + r + ")" if r is not None else _note_b_prev(t)


B.note_b = note_b

# ================================================================ slips (rendered as meant; listed in the notes)
SLIPS = [
    ("ārammaṇe ekaṃ anantare ekaṃ…pe…", "ārammaṇe ekaṃ, anantare ekaṃ…pe…"),          # ^7-25-6 comma missing
    ("lokuttarasa dhammassa", "lokuttarassa dhammassa"),                              # ^7-25-156 «lokuttarasa»
    ("atthipaccayena paccayo…pe… dve khandhe…pe… (saṃkhittaṃ. Yāva",                   # ^7-25-46 (1) acc. for nom.
     "atthipaccayena paccayo…pe… dve khandhā…pe… (saṃkhittaṃ. Yāva"),
    ("paṭisandhikkhaṇe…pe… pacchājātā – ", "paṭisandhikkhaṇe…pe…. Pacchājātā – "),        # ^7-25-126 (2) «.» missing
    ("dānaṃ datvā, sīlaṃ samādiyitvā, uposathakammaṃ katvā",                            # ^7-25-9 commas (Vietnamese
     "dānaṃ datvā sīlaṃ samādiyitvā uposathakammaṃ katvā"),                             #   DANA keeps them)
    ("paṭisandhikkhaṇe …pe…", "paṭisandhikkhaṇe…pe…"),                                  # spacing
    ("sahajātapaccayena paccayo …pe…", "sahajātapaccayena paccayo…pe…"),
    ("sahajātapaccayena paccayo … pacchājātapaccayena", "sahajātapaccayena paccayo… pacchājātapaccayena"),
    ("dve khandhe …pe…", "dve khandhe…pe…"), ("aniccato …pe…", "aniccato…pe…"),
    ("cakkhuviññāṇassa …pe…", "cakkhuviññāṇassa…pe…"), ("uposathakammaṃ …pe…", "uposathakammaṃ…pe…"),
    ("vatthuṃ …pe…", "vatthuṃ…pe…"), ("ekaṃ mahābhūtaṃ …pe…", "ekaṃ mahābhūtaṃ…pe…"),
    ("napurejāte satta …pe…", "napurejāte satta…pe…"),
    ("pacchājāte ekaṃ āsevane ekaṃ", "pacchājāte ekaṃ, āsevane ekaṃ"),                # ^7-25-128 comma missing
]


RUPA_RUN = re.compile(r"(?<=rūpaṃ), (?=(?:kaṭattārūpaṃ|upādārūpaṃ)(?:[,.;…]| |$))")


def normalize(t):
    for a, b in SLIPS:
        t = t.replace(a, b)
    if "dhammaṃ" in t:
        # parse input only: «… rūpaṃ, kaṭattārūpaṃ, upādārūpaṃ» is one run of what arises (the list commas come
        # back in the Vietnamese «a, b và c»); A's distribution would split it into items with no «paṭicca»
        t = RUPA_RUN.sub(" ", t)
    return t


# ================================================================ Paṭicca … Sampayutta: distribution pieces
_dist_sub_prev = A.dist_sub
SENSE_BASES = {_s[1] for _s in S.SENSE} | {_s[4] for _s in S.SENSE}


def dist_sub(item):
    """+ a note before the piece («…pe… (yāva asaññasattā) vicikicchāsahagate …»), a bare chain of conditions
    («…pe… adhipatipaccayā… (saṃkhittaṃ) avigatapaccayā»), a run of nominatives without «paṭicca»
    («…pe… rasāyatanaṃ āpodhātu itthindriyaṃ…pe…»)"""
    it = item.strip()
    m = re.fullmatch(r"(?P<n>\([^()]*\))\s*(?P<r>.+)", it)
    if m:
        return M3.note03(m["n"]) + " " + dist_sub(m["r"])
    m = re.fullmatch(rf"(?P<h>.*?)(?P<m>(?:(?:{'|'.join(_MODS)})… )+)(?P<r>\S+ paṭicca .+)", it)
    if m:   # ^7-25-60: «… bāhiraṃ… asaññasattānaṃ… āpodhātuṃ paṭicca …»: every modifier keeps its «…»
        mods = "… ".join(S.MOD[x] for x in m["m"].split("… ") if x) + "… "
        head = dist_sub(m["h"].rstrip("… ").strip()) + "… " if m["h"].strip() else ""
        return head + mods + dist_sub(m["r"])
    if it in SENSE_BASES:   # «X paṭicca cakkhāyatanaṃ…pe… rasāyatanaṃ»: the bare base after «…» is what arises
        return A.Y_NP[it]
    try:
        return _dist_sub_prev(item)
    except (ValueError, KeyError):
        pass
    if re.fullmatch(rf"(?:{C.ABL}(?:…(?:pe…)? ?| |$))+", low(it)):
        return A.cond_chain(it)
    return A.y_phrase(it)


A.dist_sub = dist_sub

# ================================================================ Pañhāvāro: clauses new in this chapter
DANA_PARTS = B.DANA.split(", ")                              # sau khi bố thí / thọ trì giới hạnh / thực hành ngày trai giới
assert DANA_PARTS == ["sau khi bố thí", "thọ trì giới hạnh", "thực hành ngày trai giới"]
SILA = B.QUALITIES["sīl"]                                    # «giới hạnh»
UPOSATHA = DANA_PARTS[2]                                     # «thực hành ngày trai giới»
DANA_CUT = {   # «sīlaṃ…pe…» (samādiyitvā cut off): the bare object stays, as 2-08 / 1-03 do with cut verbs
    "dānaṃ datvā sīlaṃ": f"{DANA_PARTS[0]}, {SILA}",
    "dānaṃ…pe… sīlaṃ": f"{DANA_PARTS[0]}… {SILA}",
}
SAMPADA = "sự thành tựu về {x}"                              # = 2-13 SAMPADA (pi-1 sīlasampadā)
VANNA = "vẻ đẹp"                                             # = 2-13 «vaṇṇa»
PATTHAYA_V = "trong khi mong ước {x}, {v}"                   # = 2-13 PATTHAYA_V
B.ACC["vaṇṇasampadaṃ"] = SAMPADA.format(x=VANNA)
B.nom("vaṇṇasampadā", SAMPADA.format(x=VANNA), True)
B.CLAUSE.setdefault("dānaṃ", DANA_PARTS[0])                  # «dānaṃ…pe…» (datvā cut off)
B.CLAUSE.setdefault("jhānā", "từ tầng thiền")                # = 2-10 «jhānā…pe…»
B.CLAUSE.setdefault("pubbe", "trước đây")                    # «pubbe…pe…» (suciṇṇāni cut off; B «… trước đây»)
B.CLAUSE["ariyā pahīne kilese"] = f"{B.ARIYA if hasattr(B, 'ARIYA') else 'các bậc thánh'}, {B.ACC['pahīne kilese']}"
# ^7-25-113 «ariyā pahīne kilese…pe…» (verb cut off): a comma after the subject (B SUBJ_PREFIX style)
B.CLAUSE["dānaṃ…pe… sīlaṃ…pe… uposathakammaṃ karoti"] = f"{B.VERBS['dānaṃ deti']}… {SILA}… {UPOSATHA}"
B.CLAUSE_RE[:0] = [(r"(?P<x>.+) aniccato dukkhato anattato", B.SEE_ANICCA),   # «… anattato…pe…» (verb cut off)
                   # «X garuṃ katvā assādeti…pe… rāgo uppajjati» (B «lấy X làm điều trân trọng mà thỏa thích, …»)
                   (r"(?P<x>.+) garuṃ katvā assādeti…pe… (?P<y>\S+) uppajjati",
                    "lấy {x} làm điều trân trọng mà thỏa thích… {y} sinh khởi")]
B.LEX_KEYS[:] = sorted(B.LEX, key=len, reverse=True)
_clause_prev = B.clause


def clause(c):
    c = c.strip()
    if c in B.CLAUSE:
        return B.CLAUSE[c]
    if c.startswith("ariyā pahīne kilese…pe… "):              # ^7-25-113: verb cut off: comma after the subject
        return "các bậc thánh, " + clause(c[len("ariyā "):])
    m = re.fullmatch(r"(?P<d>dānaṃ datvā sīlaṃ|dānaṃ…pe… sīlaṃ)…pe… (?P<r>.+)", c)
    if m:
        r = m["r"]
        if r.startswith("uposathakammaṃ katvā "):
            return f"{DANA_CUT[m['d']]}… {UPOSATHA}, {clause(r[len('uposathakammaṃ katvā '):])}"
        return f"{DANA_CUT[m['d']]}… {clause(r)}"
    m = re.fullmatch(r"(?P<x>\S+) patthayamāno (?P<v>.+)", c)
    if m:
        return PATTHAYA_V.format(x=B.acc(m["x"]), v=clause(m["v"]))
    return _clause_prev(c)


B.clause = clause
_prose_prev = B.prose


def prose(text):
    """+ «dānaṃ…pe… (saṃkhittaṃ) nibbānaṃ maggassa, phalassa …paccayena paccayo; …» (^7-25-114)"""
    t = text.strip()
    if t.startswith("dānaṃ…pe… ("):
        return f"{DANA_PARTS[0]}… " + _prose_prev(t[len("dānaṃ…pe… "):])
    if "; " in t and re.search(r"[^;]*?, [^;]*? upanissāya ", t):
        # ^7-25-74: «…; sīlaṃ…pe… kāyikaṃ sukhaṃ, kāyikaṃ dukkhaṃ, bhojanaṃ upanissāya …; …»: each «; » part on its
        # own, so that 2-08's rule puts «nương tựa vào» before the whole object list
        try:
            return "; ".join(_prose_prev(p) for p in t.split("; "))
        except (ValueError, KeyError):
            pass
    return _prose_prev(t)


B.prose = prose

# ---- abbreviated pañhā sentences: «… Xpaccayena paccayo… tīṇi… Ypaccayena paccayo… ekaṃ.»
NUMS = "ekaṃ|dve|tīṇi|cattāri|pañca|cha|satta|nava"
NUM_SEG = re.compile(rf"…(?:pe…)?\s*(?P<n>{NUMS})(?P<note> \([^()]*\))?(?=…|, |$)")
LOC_TAIL = re.compile(rf"(?P<h>.+?), (?P<l1>\S+e) (?P<n1>{NUMS}), (?P<l2>\S+e) (?P<n2>{NUMS})")
MEMBER_LOC = {forms(k)["accpl"]: k for k in MEM}            # lokiye / lokuttare (locative = acc. pl. form)
IN_REF = "ở {r} có {n}"                                      # «lokiye ekaṃ» = «ở phần về những gì thuộc thế gian có một»
_vib_core_prev = M3.vib_core


def _cont(vi):
    """a continuation piece: no capital (B caps every sentence start)"""
    return vi if vi.startswith("Niết") else low(vi)


def vib_core(body):
    b = body.strip()
    m = re.fullmatch(r"(?P<n>\((?:[^()]|\([^()]*\))*\)) (?P<r>[a-zāīū].+)", b)    # (Mūlaṃ kātabbaṃ) pacchājātā …
    if m:
        return M3.note03(m["n"]) + " " + _cont(vib_core(m["r"]))
    m = re.fullmatch(r"(?P<s>.+? dhammā) (?P<o>\S+(?: ca \S+ ca)? dhammassa) (?P<l>[^–]+)", b)
    if m and "paccay" not in m["l"] and M3.labels_x(m["l"]) is not None:          # labels cut by «…»
        return cap(B.UDDHARA.format(s=B.gives_np(m["s"]), o=B.gives_np(m["o"]), l=M3.labels_x(m["l"])))
    m = re.fullmatch(r"(?P<f>.+?paccayena paccayo) (?P<l>sahajātaṃ, purejātaṃ)", b)
    if m:                                    # ^7-25-83 (2): the dash is missing in the Pāli: a comma (= 3-01 ^7-24-22)
        return vib_core(m["f"]) + ", " + B.labels(m["l"])
    try:
        return _vib_core_prev(b)
    except (ValueError, KeyError):
        err = sys.exc_info()[1]
    m = LOC_TAIL.fullmatch(b)
    if m and m["l1"] in MEMBER_LOC and m["l2"] in MEMBER_LOC:
        locs = ", ".join(IN_REF.format(r=REF.format(x=MEM[MEMBER_LOC[m[l]]]), n=S.NUMW[m[n]])
                         for l, n in (("l1", "n1"), ("l2", "n2")))
        return vib_core(m["h"]) + ", " + locs
    segs, pos = [], 0
    for mm in NUM_SEG.finditer(b):
        segs.append((b[pos:mm.start()], mm["n"], mm["note"] or ""))
        pos = mm.end()
        sep = re.match(r"…(?:pe…)?\s*|, ", b[pos:])
        segs[-1] += (sep.group(0) if sep else "",)
        pos += len(sep.group(0)) if sep else 0
    if not segs:
        raise err
    out = []
    for j, (seg, n, note, sep) in enumerate(segs):
        vi = _vib_core_prev(seg.strip() + "…")
        out.append((vi if j == 0 else _cont(vi)) + " " + C.CASES.format(n=S.NUMW[n])
                   + (" " + M3.note03(note.strip()) if note else "")
                   + ("… " if sep.startswith("…") else ", " if sep else ""))
    rest = b[pos:].strip()
    if rest:
        out.append(_cont(vib_core(rest)))
    return "".join(out).rstrip()


M3.vib_core = vib_core

# ================================================================ line driver (= 1-03 driver, back to the Paṭicca
# frames at each pair; a Pañhāvāra line is a pañhā line or a count line by its content)
COUNT_START = re.compile(rf"(?:na|no)?(?:{'|'.join(S.COND_LOC)})\s|(?:na|no)?(?:{S.STEMS_RE})paccayā\s", re.I)


def build(lines, debug=False):
    out, errs = [], []
    name, pan = "Paṭiccavāro", False
    for i, line in enumerate(lines, 1):
        if not line.strip():
            out.append("")
            continue
        m = S.LINE_RE.match(line)
        h, t, sid = m["h"] or "", m["t"], m["id"] or ""
        try:
            t = normalize(tokenize(t))
            sents = A.split_sents(t)
            if not h and not pan and len(sents) > 1 and COUNT_START.match(t) and "dhammaṃ" not in t:
                # ^7-25-110: a count line and a note on one line
                out.append(" ".join(M3.translate_vara(x, name) for x in sents) + sid)
                continue
            if h:
                inner = t.strip("*")
                core = re.sub(r"^\d+(?:-\d+)?\. ", "", inner)
                if core in DUKA_HEAD or core == "Cūḷantaradukaṃ":
                    pan, name = False, "Paṭiccavāro"
                if inner in C.VARA:
                    name = inner
                if inner == "Pañhāvāro":
                    pan = True
                out.append(h + heading(t, pan) + sid)
            elif not pan:
                out.append(M3.translate_vara(t, name).replace(",…", "…") + sid)
            elif ("dhammassa" in t or "paccayena paccayo" in t) and not COUNT_START.match(t):
                out.append(M3.vib_line(t) + sid)
            else:
                out.append(M3.count_line_b(t) + sid)
        except (ValueError, KeyError, IndexError, TypeError) as e:
            if not debug:
                raise
            errs.append((i, f"{type(e).__name__}: {str(e)[:300]}"))
            out.append("ERR")
    return out, errs


# ================================================================ checks
CROSS_BOOK = [(x, 1) for x in PI1_MATRIX] + [
    ("là yếu tố nước", 1), ("là năng lực nữ tính", 1), ("là năng lực nam tính", 1), ("năng lực sống", 1),
    ("thuộc phần bên trong", 1), ("thuộc phần bên ngoài", 1), ("Bộ đôi về thế gian", 2),
]


def check_cross_book():
    texts = {b: "\n".join(p.read_text(encoding="utf-8") for p in sorted(S.RAILS_DIR[b].glob("*.md")))
             for b in {b for _, b in CROSS_BOOK}}
    missing = [(s, b) for s, b in CROSS_BOOK if s not in texts[b]]
    for s, b in missing:
        print(f"CROSS-BOOK MISSING in pi-{b}: {s}")
    assert not missing
    print(f"3-02 cross-book asserts: {len(CROSS_BOOK)} strings found")


def check_models(pali, out_lines):
    """identical Pāli lines (IDs aside) in the finished chapters must have identical Vietnamese"""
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
        print(f"MODEL DIFF line {i}:\n  {name}: {a}\n  3-02: {b}")
    print(f"lines identical in Pāli with the models: {same}; Vietnamese differs: {len(diff)}")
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
                    print(f"{i} PI: {p}\n{i} VI: {v}")
        return
    S.check_cross_book()
    A.check_cross_book()
    C.check_cross_book()
    B.check_cross_book_b()
    M3.check_cross_book()
    M5.check_cross_book()
    M23.check_cross_book()
    M28.check_cross_book()
    M14.check_cross_book()
    T.check_cross_book()
    check_cross_book()
    out_lines = [unicodedata.normalize("NFC", x) for x in out_lines]
    text = "\n".join(out_lines)
    assert len(out_lines) == len(pali)
    assert all(bool(a.strip()) == bool(b.strip()) for a, b in zip(pali, out_lines))
    assert "kenaciviññeyy" not in text and "kenacinaviññeyy" not in text
    diff = check_models(pali, out_lines)
    probs = S.check_lines(pali, text, "3-02")
    for p, v in zip([x for x in pali if x.strip()], [x for x in out_lines if x.strip()]):
        if p.count("…pe…") + p.replace("…pe…", "").count("…") != v.count("…"):
            probs.append(f"ellipsis count {p.count('…pe…') + p.replace('…pe…', '').count('…')} vs {v.count('…')}: "
                         f"{v[:90]!r}")
    for p in probs[:120]:
        print("PROBLEM", p)
    if BUILDER_3_01.exists():
        print("build_3-01_vi.py exists: shared Duka frames to be aligned (see notes-3-02.md)")
    if probs or diff:
        sys.exit(1)
    with open(OUT, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    segs = len(re.findall(r"\^[0-9A-Za-z-]+\s*$", text, flags=re.M))
    print(f"wrote {OUT.name}: {len(text.splitlines())} lines, {segs} segments; line checks OK")


if __name__ == "__main__":
    main()
