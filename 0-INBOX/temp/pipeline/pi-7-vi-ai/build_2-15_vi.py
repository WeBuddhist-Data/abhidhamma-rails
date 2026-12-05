# -*- coding: utf-8 -*-
"""pi-7 Vietnamese zero-shot, chapter 2-15-ajjhattattika (Ajjhattattikaṃ, whole chapter).

Every repeated frame comes from the frame setters (imported, extended in memory only; no other file is edited):
    family A  build_1-01A_vi   Paṭiccavāra frames, distribution phrases, Saṅkhyāvāra count lines, notes
    family C  build_1-01C_vi   vāra frames (sahajāta / paccaya / nissaya / saṃsaṭṭha / sampayutta), notes
    family B  build_1-01B_vi   Pañhāvāra frame «A làm điều kiện bằng điều kiện X cho B», LEX, prose clauses
    1-03/1-05/2-05             the line driver of a later triplet chapter (A + C + B) and its extensions, as they are
What is new here: the members of the ajjhatta triplet (pi-1 matrix ^1-M1-20; a-stem ajjhatta, indeclinable
bahiddhā) and the phrases built on them, plus what this chapter has and the earlier chapters have not
(all in notes-2-15.md).

    python -I -X utf8 -B build_2-15_vi.py           writes AI_translation/vietnamese/…/2-15-ajjhattattika.md
    python -I -X utf8 -B build_2-15_vi.py --debug   prints the lines no rule covers (writes nothing)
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
M25 = importlib.import_module("build_2-05_vi")     # later-triplet driver stack (1-03 + 1-05 + 2-05 layers)
M3, M5 = M25.M3, M25.M5
C, A, S, B = M3.C, M3.A, M3.S, M3.B
cap, low, join_and = S.cap, S.low, S.join_and

NAME = "2-15-ajjhattattika.md"
PALI = S.PALI_DIR / NAME
OUT = S.OUT_DIR / NAME
K, MB, VAT = S.KHANDHA, S.MAHABHUTA, S.VATTHU

# ================================================================ the ajjhatta triplet (pi-1 matrix ^1-M1-20)
MEM = {   # category key -> pi-1 matrix wording after «Các hiện tượng »
    "ajjhatta": "ở nơi bản thân",
    "bahiddhā": "ở bên ngoài bản thân",
    "ajjhattabahiddhā": "ở nơi bản thân và ở bên ngoài bản thân",
}
PI1_MATRIX = [f"({l}) Các hiện tượng {v}." for l, v in zip("abc", MEM.values())]
AJ_V, BA_V, AB_V = MEM.values()
ADHIPATI = "yếu tố chủ đạo {v}"                           # X adhipati (= 1-03 / 1-05 / 2-05 / 2-10 / 2-12)
CETANA = A.CETANA                                         # «chủ ý {a}»


def F(k):
    """case forms: acc sg, nom sg, nom pl, acc pl, dat sg, gen/dat pl, fem dat sg (bahiddhā is indeclinable)"""
    if k == "bahiddhā":
        return {x: "bahiddhā" for x in ("acc", "nom", "pl", "accpl", "dat", "gen", "fdat")}
    st = k[:-1]
    return {"acc": st + "aṃ", "nom": st + "o", "pl": st + "ā", "accpl": st + "e",
            "dat": st + "assa", "gen": st + "ānaṃ", "fdat": st + "āya"}


TWO = ("ajjhatta", "bahiddhā")                            # the members the chapter uses on their own
AHETUKA = M5.AHETUKA                                      # «không có gốc rễ»
S.CAT.update(MEM)
for _k in TWO:
    _v, _f = MEM[_k], F(_k)
    S.ACC[_f["acc"]] = _k
    S.NOM[_f["nom"]] = _k
    for _form in {_f["acc"], _f["accpl"]}:
        A.X_ADJ[_form] = _v                                # «một khối ở nơi bản thân», «các khối …»
        A.X_ADJ[f"ahetukaṃ {_form}"] = f"{AHETUKA}, {_v}"  # = 1-03 / 2-05 / 2-10 «không có gốc rễ, …»
    A.Y_NP[f"{_f['pl']} khandhā"] = f"các {K} {_v}"
    A.Y_NP[f"ahetukā {_f['pl']} khandhā"] = f"các {K} {AHETUKA}, {_v}"
    A.Y_NP[f"{_f['pl']} cetanā"] = CETANA.format(a=_v)

# ================================================================ family B extensions (Pañhāvāro)
PARO = "người khác"                                       # paro (a person other than the one in question; new)
VIPAKA_AND = M5.VIPAKA_C                                  # vipākānaṃ X «là quả của nghiệp, {c}» (1-05 comma form:
# the locative member after «và» would give «… và ở nơi bản thân và cho vật chất …» in the dative run)
assert VIPAKA_AND == "là quả của nghiệp, {c}"
KAYA = "thân thuộc loại {v}"                              # Xssa kāyassa (= 1-04 KAYA «thân thuộc loại …»)
KABALI = B.LEX["kabaḷīkāro āhāro"][1]                     # «thức ăn trong vai trò dưỡng chất» (pi-1)
KABALI_M = KABALI + " thuộc loại {v}"                     # X kabaḷīkāro āhāro (= 1-04 KABALI_M)
AJJHATTIKA = "thuộc phần bên trong"                       # ajjhattika (pi-1 matrix «Các hiện tượng thuộc phần bên trong»)
for _k in TWO:
    _v, _f = MEM[_k], F(_k)
    noun = S.CAT_NOUN.format(a=_v)
    B.nom(f"{_f['nom']} dhammo", noun, True)
    B.dat(f"{_f['dat']} dhammassa", noun)
    B.nom(f"{_f['pl']} hetū", f"các gốc rễ {_v}")
    B.nom(f"{_f['nom']} eko khandho", f"một {K} {_v}", True)
    B.nom(f"{_f['pl']} khandhā", f"các {K} {_v}")
    B.dat(f"{_f['gen']} khandhānaṃ", f"các {K} {_v}")
    B.ACC[f"{_f['accpl']} khandhe"] = f"các {K} {_v}"
    _adh = "bahiddhādhipati" if _k == "bahiddhā" else "ajjhattādhipati"
    B.nom(_adh, ADHIPATI.format(v=_v), True)                              # = B «Xādhipati»
    B.nom(f"{_f['pl']} cetanā", CETANA.format(a=_v), True)
    B.nom(f"{_f['pl']} āhārā", f"các dưỡng chất {_v}")                    # = B «X āhārā»
    B.nom(f"purimā purimā {_f['pl']} khandhā", f"các {K} {_v} trước, trước nữa")
    B.dat(f"pacchimānaṃ pacchimānaṃ {_f['gen']} khandhānaṃ", f"các {K} {_v} sau, sau nữa")
    B.nom(f"pacchājātā {_f['pl']} khandhā", f"các {K} {_v} sinh ra sau")
    B.dat(f"vipākānaṃ {_f['gen']} khandhānaṃ", f"các {K} {VIPAKA_AND.format(c=_v)}")
    B.nom(f"{_f['nom']} kabaḷīkāro āhāro", KABALI_M.format(v=_v), True)
    B.dat(f"{_f['dat']} kāyassa", KAYA.format(v=_v))
    B.nom(f"{_f['pl']} saddhā", f"{B.QUALITIES['saddh']} {_v}", True)    # = 1-02 / 2-05 / 2-10
    B.dat(f"{_f['fdat']} saddhāya", f"{B.QUALITIES['saddh']} {_v}")
    for _q in ("saddhaṃ", "sīlaṃ"):                                       # = 1-04 / 2-05 / 2-10
        B.ACC[f"{_f['acc']} {_q}"] = f"{B.ACC[_q]} {_v}"
    for _s, _ay, _ind, _w, _oay, _ow in B.SENSES:
        _acc_s = {"cakkhu": "cakkhuṃ", "sota": "sotaṃ", "ghāna": "ghānaṃ", "jivhā": "jivhaṃ", "kāya": "kāyaṃ"}[_s]
        B.ACC[f"{_f['acc']} {_acc_s}"] = f"{_w} {_v}"                       # ajjhattaṃ cakkhuṃ «mắt ở nơi bản thân»
        B.nom(f"{_f['acc']} {_ay}", f"{S.AYATANA.format(s=_w)} {_v}", True)
        B.nom(f"{_f['acc']} {_oay}", f"{S.AYATANA.format(s=_ow)} {_v}", True)
        B.dat(f"{_f['dat']} {_s}viññāṇassa", f"{B.VINNANA.format(s=_w)} {_v}")
B.SAMANGI_C["ajjhatta"] = AJ_V                                            # ajjhattacittasamaṅgissa
B.SAMANGI_C["bahiddhā"] = BA_V
_AJ, _BA = F("ajjhatta"), F("bahiddhā")
B.nom("ajjhatto ca bahiddhā ca dhammā", S.cats_vi(TWO))
B.nom("ajjhatto dhammo ca bahiddhā dhammo ca", S.cats_vi(TWO))
B.nom("ajjhatto kabaḷīkāro āhāro ca bahiddhā kabaḷīkāro āhāro ca",
      join_and([KABALI_M.format(v=AJ_V), KABALI_M.format(v=BA_V)]))
for _s, _ay, _ind, _w, _oay, _ow in B.SENSES:                             # «A rūpāyatanañca B cakkhāyatanañca»
    for _x, _y in (("ajjhatta", "bahiddhā"), ("bahiddhā", "ajjhatta")):
        _fx, _fy = F(_x), F(_y)
        _obj = f"{S.AYATANA.format(s=_ow)} {MEM[_x]}"
        B.nom(f"{_fx['acc']} {_oay[:-1]}ñca {_fy['acc']} {_ay[:-1]}ñca",
              join_and([_obj, f"{S.AYATANA.format(s=_w)} {MEM[_y]}"]), True)
        B.nom(f"{_fx['acc']} {_oay[:-1]}ñca {_fy['acc']} {_s} ca", join_and([_obj, f"{_w} {MEM[_y]}"]), True)
        B.nom(f"{_fx['acc']} {_oay[:-1]}ñca {_fy['acc']} vatthu ca", join_and([_obj, f"{VAT} {MEM[_y]}"]), True)
B.nom("ajjhattikā indriyā", f"các năng lực {AJJHATTIKA}")                 # ^7-21-45
B.nom("dve khandhe", f"hai {K}")                                          # ^7-21-46 «dve khandhe…pe…» (as written)
B.SUBJ_PREFIX.insert(0, ("paro", PARO))
JHANA_VUTTHA = dict(B.ADV_PREFIX)["jhānā vuṭṭhahitvā"]                    # «sau khi xuất khỏi tầng thiền»
B.CLAUSE["jhānā vuṭṭhahitvā"] = JHANA_VUTTHA                              # «jhānā vuṭṭhahitvā…pe…» (cut short)
GARU = "lấy {x} làm điều trân trọng"                                      # X garuṃ katvā (B «lấy X làm điều trân trọng mà …»)
assert any(t and t.startswith(GARU + " mà ") for _, t in B.CLAUSE_RE)
B.CLAUSE_RE.append((r"(?P<x>.+) garuṃ katvā", GARU))                      # «X garuṃ katvā…pe…» (cut short)
CETO = "bằng " + B.CETOPARIYA + ", biết tâm của {c}"                     # = B CLAUSE_RE cetopariyañāṇena …
assert any(t == CETO for _, t in B.CLAUSE_RE)
CETO_BA = CETO.format(c=B.SAMANGI.format(a=BA_V))                         # «bahiddhā cittasamaṅgissa» (two words)
B.CLAUSE["cetopariyañāṇena bahiddhā cittasamaṅgissa cittaṃ jānāti"] = CETO_BA
B.CLAUSE["cetopariyañāṇena bahiddhā cittasamaṅgissa"] = CETO_BA.split(", biết ")[0] + ", " + (
    "của " + B.SAMANGI.format(a=BA_V))                                    # «…cittasamaṅgissa…pe…» (cut short)
B.LEX_KEYS[:] = sorted(B.LEX, key=len, reverse=True)

# ================================================================ slips (rendered as meant; listed in the notes)
SLIPS = [
    ("saṅghaṃ bhindati bahiddhā saddhā…pe…", "saṅghaṃ bhindati. Bahiddhā saddhā…pe…"),   # ^7-21-35 (1) «.» missing
    ("dibbāya sotudhātuyā", "dibbāya sotadhātuyā"),                                        # ^7-21-28 (1) spelling
    ("rūpāyatanaṃ ajjhattaṃ cakkhuviññāṇassa", "rūpāyatanaṃ ajjhattassa cakkhuviññāṇassa"),   # ^7-21-29 (2) case
    ("phoṭṭhabbāyatanaṃ ajjhattaṃ kāyaviññāṇassa", "phoṭṭhabbāyatanaṃ ajjhattassa kāyaviññāṇassa"),
    ("phalassa, adhipatipaccayena paccayo", "phalassa adhipatipaccayena paccayo"),           # ^7-21-31 (2) stray comma
    ("noavigate cattāri (evaṃ gaṇetabbaṃ)\x00", "noavigate cattāri (evaṃ gaṇetabbaṃ).\x00"),  # ^7-21-54 «.» missing
]
# parse aids: «…» in place of «…pe…» before a full stop (same Vietnamese «…»), so the item keeps its ellipsis
PARSE_ONLY = [
    ("utusamuṭṭhānaṃ…. (1)", "utusamuṭṭhānaṃ…pe…. (1)"),                  # ^7-21-11 (2)
]
_normalize_prev = M3.normalize


def normalize(t):
    t += "\x00"                                          # end-of-line anchor for the SLIPS
    for a, b in SLIPS + PARSE_ONLY:
        t = t.replace(a, b)
    return _normalize_prev(t.rstrip("\x00"))


M3.normalize = normalize

# ================================================================ clauses / phrases new in this chapter (Pañhāvāro)
SAMUDACINNA = B.ACC["pubbe samudāciṇṇe kilese"].replace("các phiền não ", "")   # «pubbe samudāciṇṇe…pe…» (noun cut)
B.ACC["pubbe samudāciṇṇe"] = SAMUDACINNA
B.CLAUSE["ajjhattikā indriyā"] = B.LEX["ajjhattikā indriyā"][1]
GARU_SHORT = "khi lấy điều ấy làm điều trân trọng, {y}"                    # «taṃ garuṃ katvā rāgo…pe…» (= 1-03 ARABBHA_SHORT)
B.CLAUSE["taṃ garuṃ katvā rāgo"] = GARU_SHORT.format(y=B.NOMY["rāgo"])
# «[paro] X cakkhuṃ…pe… vatthuṃ… Y khandhe aniccato …»: the whole object run (from the eye on) is what is seen
# as impermanent, so «nhìn thấy rõ» stands before the first object (as in the full, uncut sentences)
OBJ_START = re.compile(r"(?:paro )?(?:\S+ )?cakkhuṃ(?:…|$)")
_clause_prev = B.clause


def clause(c):
    c = c.strip()
    left, sep, right = c.partition(" aniccato")
    if sep and "…pe… " in left and not left.startswith("@"):
        segs = left.split("…pe… ")
        starts = [i for i, s in enumerate(segs) if OBJ_START.match(s)]
        if starts:
            i = starts[-1]
            obj = "…pe… ".join(segs[i:])
            paro = obj.startswith("paro ")
            if paro:
                obj = obj[len("paro "):]
            B.ACC["@OBJ"] = B.acc(obj)
            try:
                seen = _clause_prev("@OBJ" + sep + right)
            finally:
                del B.ACC["@OBJ"]
            seen = (PARO + " " if paro else "") + seen
            head = "… ".join(clause(s) for s in segs[:i])
            return (head + "… " if head else "") + seen
    return _clause_prev(c)


B.clause = clause
# ^7-21-35 (1): «paro X…pe… patthanaṃ, kāyikaṃ sukhaṃ…pe… senāsanaṃ upanissāya …»: one object run before
# «upanissāya» (the comma would split it into two clauses); parsed as one run, the comma put back in the Vietnamese
VIB_SUBST = [
    ("paro bahiddhā saddhaṃ…pe… patthanaṃ, kāyikaṃ sukhaṃ…pe…", "paro bahiddhā saddhaṃ…pe… patthanaṃ…pe… kāyikaṃ sukhaṃ…pe…",
     f"{B.KILESA_W['patthan']}… {B.SUKHA_K}", f"{B.KILESA_W['patthan']}, {B.SUKHA_K}"),
]
_vib_line_prev = M3.vib_line


def vib_line(text):
    subs = [s for s in VIB_SUBST if s[0] in text]
    for p_from, p_to, _, _ in subs:
        text = text.replace(p_from, p_to)
    out = _vib_line_prev(text)
    for _, _, v_from, v_to in subs:
        assert out.count(v_from) == 1, (out, v_from)
        out = out.replace(v_from, v_to)
    return out


M3.vib_line = vib_line

# ================================================================ notes new in this chapter
PANHA = A.PANHA                                           # «câu hỏi»
KATABBA = C.KATABBA                                       # «nên được làm»
PARIPUNNA = C.PARIPUNNA                                   # «đầy đủ»
PATISANDHI_N = C.PATISANDHI_N                             # «sự kết nối tái sinh»
SADISA = M25.SADISA                                       # «giống như {y}»
PATICCA_V = M25.PATICCA_V                                 # «mục về sự tùy thuộc»
NINNANA = "không có sự khác biệt"                         # ninnānākaraṇaṃ (= 3-06 / 2-04)
PAVATTI = "đời sống"                                      # pavatti (= 2-01 / 2-04 / 2-07 / 2-14; pi-6)
GAMANA = "hướng đi"                                       # gamanaṃ (= 4-10 / 2-02 / 2-04)
PART_REF = "phần về những gì {x}"                         # a member as a reference (= 2-10 / 4-10)
ATIREKA = "là phần thêm vào"                              # atirekaṃ (new)
ANUMAJJA = "trong khi rà soát lần lượt"                   # anumajjantena (= 2-02)
MATIKAPADA = f"các {C.PADA} của ma trận"                  # mātikāpadāni (mātikā «ma trận», core term)
ALL = M25.ALL_SAME["sabbattha"]                           # «ở mọi chỗ»
YEVA_SADISA = "giống hệt như {y}"                         # Xsadisaṃyeva (new)
assert B.KILESA_W["moh"] == "si mê"                       # moho in «Moho natthi» (B)
MODE_ANU, MODE_PAC = low(C.MODE["anulomaṃ"]), low(C.MODE["paccanīyaṃ"])
PURIMA_BA = S.PURIMA.format(a=BA_V).replace("các hiện tượng ", "")        # «ở bên ngoài bản thân trước, trước nữa»
NOTE_15 = {   # inner text of «( … )» -> Vietnamese inner text
    "purejātepi āsevanepi paṭisandhi natthi":
        f"ở cả {C.case_loc('purejāte')} lẫn {C.case_loc('āsevane')} đều không có {PATISANDHI_N}",
    "anulomasahajātasadisaṃ, ninnānākaraṇaṃ":
        f"{SADISA.format(y=S.cond_name('sahajāta') + ' trong ' + MODE_ANU)}, {NINNANA}",
    "Moho natthi": f"Không có {B.KILESA_W['moh']}",                       # = 2-02 / 2-04 / 2-14 / 2-16 «Không có si mê»
    "nahetusadisaṃ.": SADISA.format(y=S.cond_neg_name("hetu")) + ".",
    "saṃkhittaṃ, sabbattha dve": f"{B.SAMKHITTA}, {A.SABBATTHA_EKAM.replace('một', S.NUMW['dve'])}",
    "vatthuṃ atirekaṃ, paṭiccavārasadisaṃ": f"{VAT} {ATIREKA}, {SADISA.format(y=PATICCA_V)}",
    "sahajātavāre paripuṇṇā": f"{PARIPUNNA} {C.in_vara('sahajātavāre')}",
    "mahābhūtānaṃ khandhānañca pacchā pañcāyatanāni ca vatthu ca kātabbā":
        f"sau các {MB} và các {K}, năm lĩnh vực và {VAT} {KATABBA}",
    "pavattipaṭisandhipi mahābhūtāpi kātabbā": f"cả {PAVATTI} và {PATISANDHI_N} lẫn các {MB} đều {KATABBA}",
    "paṭiccavārasadisaṃ": SADISA.format(y=PATICCA_V),
    "paṭiccavārapaccanīye vippayuttasadisaṃ":
        f"{SADISA.format(y=S.cond_name('vippayutta'))} trong {MODE_PAC} của {PATICCA_V}",
    "Saṃsaṭṭhavāropi sampayuttavāropi vitthāretabbo.":                    # = 1-05 «… cũng nên được trình bày chi tiết.»
        cap(join_and([low(S.SECTION[v]) for v in ("Saṃsaṭṭhavāro", "Sampayuttavāro")]))
        + " cũng nên được trình bày chi tiết.",
    "purimā purimā bahiddhāti nānākaraṇaṃ, taṃyeva gamanaṃ":
        f"{C.NANAKARANA} là: {PURIMA_BA}; chính {GAMANA} ấy",
    "ajjhattasadisaṃyeva": YEVA_SADISA.format(y=PART_REF.format(x=AJ_V)),
    "paripuṇṇaṃ, paṭiccavārasadisaṃ": f"{PARIPUNNA}, {SADISA.format(y=PATICCA_V)}",
    "pavattipaṭisandhi": f"{PAVATTI} và {PATISANDHI_N}",                  # = 2-04
    "rūpajīvitindriyampi vitthāretabbaṃ": f"{B.LEX['rūpajīvitindriyaṃ'][1]} cũng nên được trình bày chi tiết",
    "mātikāpadāni anumajjantena vitthāretabbāni": f"nên được trình bày chi tiết {ANUMAJJA} {MATIKAPADA}",
    "bahiddhā ninnānākaraṇaṃ, mātikāpadāni vitthāretabbāni":
        f"{PART_REF.format(x=BA_V)} {NINNANA}, {MATIKAPADA} nên được trình bày chi tiết",
    "saṃkhittaṃ, sabbattha cha kātabbā": f"{B.SAMKHITTA}, {ALL}, {C.CASES.format(n=S.NUMW['cha'])} {KATABBA}",
    "anulomapadāni gaṇetabbāni": f"nên đếm các {C.PADA} của {MODE_ANU}",
}
assert C.NANAKARANA == "sự khác biệt" and C.CASES == "{n} trường hợp"
_note_inner_prev = A.note_inner


def note_inner(t):
    if t.strip() in NOTE_15:
        return NOTE_15[t.strip()]
    return _note_inner_prev(t)


A.note_inner = note_inner
_note_b_prev = B.note_b


def note_b(t):
    if t[1:-1].strip() in NOTE_15:
        return "(" + NOTE_15[t[1:-1].strip()] + ")"
    return _note_b_prev(t)


B.note_b = note_b

# ================================================================ Paṭicca / Paccaya lines new in this chapter
C.BARE_ADJ["pañcaviññāṇasahagataṃ"] = f"những gì {A.PANCAVINNANA_SAHAGATA}"   # ^7-21-13 (noun cut; = 2-05 / 2-10)
CHAIN_TOK = re.compile(r"\([^()]*\)|…pe…|…|,|[^\s,…()]+")


def chain_vi(text, name):
    """a condition chain with notes, commas and «…» (and, ^7-21-20, a cut distribution item inside)"""
    toks = CHAIN_TOK.findall(A.normalize(text))
    out, prev, words = "", None, []

    def flush():
        nonlocal out, prev
        if words:
            with C.vara(name):
                piece = A.dist_sub(C.to_paticca(" ".join(words), name))
            out += (" " if prev else "") + piece
            prev = "W"
            words.clear()
    for t in toks:
        if S.ABL_RE.fullmatch(low(t)):
            flush()
            out += {None: "", "A": ", ", "C": " ", "E": " ", "N": " ", "W": " "}[prev] + S.parse_abl(t)
            prev = "A"
        elif t.startswith("("):
            flush()
            out += (" " if prev else "") + M3.note03(t)
            prev = "N"
        elif t in ("…", "…pe…"):
            flush()
            out += "…"
            prev = "E"
        elif t == ",":
            flush()
            out += ","
            prev = "C"
        else:
            words.append(t)
    flush()
    return out


FRAME_15 = re.compile(r"(?P<a>\S+) dhammaṃ (?P<rel>paṭicca|paccayā) (?P<b>\S+) dhammo uppajjati (?P<rest>.+)")
ABL1 = rf"(?:na|no)?(?:{S.STEMS_RE})paccayā"
TAIL = re.compile(rf"(?P<d>.+?)…pe… (?P<tail>{ABL1}(?:,? {ABL1})*)\.")    # ^7-21-14 (2): conditions after the items
# parse aid inside a distribution (the Vietnamese gets the note back at the same spot)
VI_SUBST = [   # (Pāli, Pāli without the note, Vietnamese without it, Vietnamese with it)
    ("Paṭisandhikkhaṇe (paripuṇṇaṃ) ekaṃ mahābhūtaṃ", "Paṭisandhikkhaṇe ekaṃ mahābhūtaṃ",
     f"{cap(S.PATISANDHI)}, ", f"{cap(S.PATISANDHI)} ({PARIPUNNA}), "),     # ^7-21-10
]
_translate_vara_prev = M3.translate_vara


def frame_line(t, name):
    nt = A.normalize(normalize(t)).strip()
    m = FRAME_15.fullmatch(nt)
    if not m:
        return None
    rest, d, sep, tail = m["rest"], None, None, None
    if " – " in rest:
        c, d = rest.split(" – ", 1)
        sep = " – "
    else:
        mm = re.search(r"\), (?=[a-zāīū])(?!(?:na|no)?\S+paccayā)", rest)   # «(note), <distribution>»
        if mm:
            c, d, sep = rest[:mm.start() + 1], rest[mm.end():], ", "
        else:
            c = rest
    dot = c.endswith(".") and d is None
    if dot:
        c = c[:-1]
    with C.vara(name):
        head = S.FRAME.format(a=C._acc(m["a"]), b=C._nom(m["b"]), c=chain_vi(c, name))
        synth_head = S.FRAME.format(a=C._acc(m["a"]), b=C._nom(m["b"]), c=S.cond_abl("hetu"))
    if d is None:
        return head + ("." if dot and not head.endswith("…") else "")
    mt = TAIL.fullmatch(d)
    if mt:
        d, tail = mt["d"] + "…pe….", mt["tail"]
    synth = f"{m['a']} dhammaṃ {m['rel']} {m['b']} dhammo uppajjati hetupaccayā – {d}"
    out = _translate_vara_prev(synth, name)
    assert out.startswith(synth_head + " – "), (out, synth_head)
    out = head + sep + out[len(synth_head) + 3:]
    if tail:
        assert out.endswith("…"), out
        out += " " + chain_vi(tail, name) + "."
    return out


def translate_vara(t, name):
    nt = t
    subs = [s for s in VI_SUBST if s[0] in nt]
    for p_from, p_to, _, _ in subs:
        nt = nt.replace(p_from, p_to)
    try:
        out = _translate_vara_prev(nt, name)
    except (ValueError, KeyError) as e:
        out = frame_line(nt, name)
        if out is None:
            raise e
    for _, _, v_from, v_to in subs:
        assert out.count(v_from) == 1, (out, v_from)
        out = out.replace(v_from, v_to)
    return out


M3.translate_vara = translate_vara

# ================================================================ headings and exact lines
TIKA_HEAD = S.translate_heading_text("Ajjhattattikaṃ")
_V3 = ("Nissayavāro", "Saṃsaṭṭhavāro", "Sampayuttavāro")
M3.HEAD_03["Nissaya-saṃsaṭṭha-sampayuttavāro"] = join_and(                # = 1-05 VARA_HEAD «2-6 …» pattern
    [S.SECTION[v] if i == 0 else low(S.SECTION[v]) for i, v in enumerate(_V3)])
assert M5.VARA_HEAD.endswith(", " + M3.HEAD_03["Nissaya-saṃsaṭṭha-sampayuttavāro"][0].lower()
                             + M3.HEAD_03["Nissaya-saṃsaṭṭha-sampayuttavāro"][1:])
M3.HEAD_03["Natthivigatāvigatapaccayā"] = M3.HEAD_03["Natthi-vigatāvigatapaccayā"]      # hyphen only
UDD = lambda o: cap(B.UDDHARA.format(s=S.cats_vi(TWO), o=S.CAT_NOUN.format(a=MEM[o]),   # noqa: E731
                                     l=B.labels("purejātaṃ, āhāraṃ"))) + "."
M3.EXACT_03.update({
    "Ajjhattattikaṃ niṭṭhitaṃ.": f"{TIKA_HEAD} {S.NITTHITA}.",
    "Hetuyā dve, ārammaṇe…pe… avigate dve.":
        f"{cap(S.count_loc('hetu', 'dve'))}, {C.case_loc('ārammaṇe')}… {S.count_loc('avigata', 'dve')}.",
    "Pañhāvāro.": S.SECTION["Pañhāvāro"] + ".",
    "Ajjhatto dhammo ca bahiddhā dhammo ca ajjhattassa dhammassa purejātaṃ, āhāraṃ.": UDD("ajjhatta"),
    "Ajjhatto dhammo ca bahiddhā dhammo ca bahiddhā dhammassa purejātaṃ, āhāraṃ.": UDD("bahiddhā"),
})


# ================================================================ line driver (= 1-03 driver)
def build(lines, debug=False):
    return M3.build(lines, debug)


# ================================================================ checks
CROSS_BOOK = [(x, 1) for x in PI1_MATRIX] + [
    ("(a) Các hiện tượng thuộc phần bên trong.", 1),      # ajjhattika (pi-1 matrix)
    ("Ma trận", 1),                                        # mātikā
    ("trong đời sống", 6),                                 # pavatti (pi-6 pavatte; = 2-01 / 2-04)
]


def check_cross_book():
    texts = {b: "\n".join(p.read_text(encoding="utf-8") for p in sorted(S.RAILS_DIR[b].glob("*.md")))
             for b in {b for _, b in CROSS_BOOK}}
    missing = [(s, b) for s, b in CROSS_BOOK if s not in texts[b]]
    for s, b in missing:
        print(f"CROSS-BOOK MISSING in pi-{b}: {s}")
    assert not missing
    print(f"2-15 cross-book asserts: {len(CROSS_BOOK)} strings found")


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
    M5.check_cross_book()
    M25.check_cross_book()
    check_cross_book()
    out_lines = [unicodedata.normalize("NFC", x) for x in out_lines]
    text = "\n".join(out_lines)
    assert len(out_lines) == len(pali)
    assert all(bool(a.strip()) == bool(b.strip()) for a, b in zip(pali, out_lines))
    diff = M5.check_model(pali, out_lines)
    probs = S.check_lines(pali, text, "2-15")
    for p in probs[:80]:
        print("PROBLEM", p)
    if probs or diff:
        sys.exit(1)
    with open(OUT, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    segs = len(re.findall(r"\^[0-9A-Za-z-]+\s*$", text, flags=re.M))
    print(f"wrote {OUT.name}: {len(text.splitlines())} lines, {segs} segments; line checks OK")


if __name__ == "__main__":
    main()
