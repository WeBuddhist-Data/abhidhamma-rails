# -*- coding: utf-8 -*-
"""pi-7 (Paṭṭhāna) Vietnamese zero-shot: chapter 2-02-pitittika (Bộ ba về sự hân hoan), whole chapter.

Every repeated frame is imported from the frame setters (in memory only; no other file is edited):
    family A  build_1-01A_vi   Paṭiccavāra frames, distribution phrases, Saṅkhyāvāra count lines, notes
    family C  build_1-01C_vi   vāra relation words, fallback parser, notes (extends A)
    family B  build_1-01B_vi   Pañhāvāra frame «A làm điều kiện bằng điều kiện X cho B», LEX, prose words,
                               ghaṭanā / pañhā counts, headings
The clause layer for the object / predominance / strong-support explanations follows build_1-02_vi.py (the first
triplet chapter with «X-ena cittena»), the two-member categories follow build_1-03_vi.py (S.cats_vi).
What is new here: the members of the pīti triplet (pi-1 matrix ^1-M1-7) and the phrases built on them, plus the
notes this chapter has and 1-01 … 1-03 have not (all listed in notes-2-02.md).

Pañhāvāra part: the pair «pītisahagat-E ca sukhasahagat-E ca» is first replaced by one internal stem «pisusahagat-E»
(asserted absent from the output), so every phrase has one slot for the member.

    python -I -X utf8 -B build_2-02_vi.py          writes AI_translation\\vietnamese\\…zeroshot…\\2-02-pitittika.md
    python -I -X utf8 -B build_2-02_vi.py --debug  lists lines no rule covers (writes nothing)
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
import build_sample_vi as S  # noqa: E402
A = importlib.import_module("build_1-01A_vi")   # family A
C = importlib.import_module("build_1-01C_vi")   # family C (extends A in memory)
B = importlib.import_module("build_1-01B_vi")   # family B
assert B.A is A and C.A is A
cap, low, join_and = S.cap, S.low, S.join_and

NAME = "2-02-pitittika.md"
PALI = S.PALI_DIR / NAME
OUT = S.OUT_DIR / NAME
MODELS = ["1-01-kusalattika.md", "1-02-vedanattika.md", "1-03-vipakattika.md"]   # identical Pāli = identical Vietnamese

# ================================================================ the pīti triplet (pi-1 matrix ^1-M1-7)
MEM = {"pīti": "có sự hân hoan đi kèm",          # (a) pītisahagatā dhammā (pi-1)
       "sukha": "có hạnh phúc đi kèm",           # (b) sukhasahagatā dhammā (pi-1)
       "upekkhā": "có sự bình thản đi kèm"}      # (c) upekkhāsahagatā dhammā (pi-1)
PI1_MATRIX = ["(a) Các hiện tượng có sự hân hoan đi kèm.", "(b) Các hiện tượng có hạnh phúc đi kèm.",
              "(c) Các hiện tượng có sự bình thản đi kèm."]
PISU = join_and([MEM["pīti"], MEM["sukha"]])      # pītisahagatā ca sukhasahagatā ca (one set of aggregates)
MV = dict(MEM, pisu=PISU)
K = S.KHANDHA
AHETUKA = "không có gốc rễ, {c}"                  # ahetukaṃ + member (= 1-02 / sample)
VIPAKA_AND = "là quả của nghiệp và {c}"           # vipāko / vipākānaṃ + member (= 1-02)
INSTR = "bằng tâm {c}"                            # <member>ena cittena (= 1-02)
SUKHA_KV = "có sự dễ chịu đi kèm"                 # sukhasahagataṃ with kāyaviññāṇa (pi-1 ^1-443; = 1-02)
KAYAVINNANA = C.VINNANA.format(s="thân")          # thức qua thân
KV = f"{KAYAVINNANA} {SUKHA_KV}"                  # sukhasahagataṃ kāyaviññāṇaṃ (= 1-02)
SAHAGATA_KV = f"{SUKHA_KV}, có thức qua thân đi kèm"   # sukhasahagataṃ kāyaviññāṇasahagataṃ (= 1-02)
CATUVINNANA = "có bốn loại thức đi kèm"           # catuviññāṇasahagataṃ (= 1-02)
ARIYA = "các bậc thánh"                           # ariyā (= 1-02)
CUTICITTA = "tâm lúc chết"                        # (= 1-02)
UPAPATTICITTA = "tâm tái sinh"                    # (= 1-02)
VIPAKA_MD = "yếu tố ý là quả của nghiệp"          # (= 1-02)
VIPAKA_MVD = "yếu tố ý thức là quả của nghiệp"    # (= 1-02)
KIRIYA_MVD = "yếu tố ý thức mang tính chức năng"  # (= 1-02)
KUSALAKUSALA = "hiện tượng thiện và bất thiện"    # kusalākusalaṃ (= 1-02)
PANCA_VINNANA = "năm loại thức"                   # pañcannaṃ viññāṇānaṃ (= 1-03, pi-5)
KUSALATTIKA = low(S.TIKA_NAME.format(x=S.TIKA_X["Kusala"]))     # bộ ba về thiện
PITITTIKA = S.TIKA_NAME.format(x=S.TIKA_X["Pīti"])              # Bộ ba về sự hân hoan

S.NUMW.setdefault("soḷasa", "mười sáu")           # (= 1-03)
for _n in ("dasa", "soḷasa", "dve", "ekaṃ"):
    A.NUM.add(_n)
for _n in ("soḷasa", "dasa"):
    B.NUM.setdefault(_n, S.NUMW[_n])

# ================================================================ Paṭiccavāra part (A's / the sample's tables)
for _st, _v in MEM.items():
    _key, _p = _st + "sahagata", _st + "sahagat"
    S.CAT[_key] = _v                                   # «hiện tượng có sự hân hoan đi kèm» (S.CAT_NOUN)
    S.ACC[_p + "aṃ"] = _key
    S.ACC[_p + "añca"] = _key
    S.NOM[_p + "o"] = _key
    A.X_ADJ[_p + "aṃ"] = _v                            # «một khối có sự hân hoan đi kèm»
    A.X_ADJ[_p + "e"] = _v                             # «các khối có sự hân hoan đi kèm»
    A.X_ADJ["ahetukaṃ " + _p + "aṃ"] = AHETUKA.format(c=_v)
    for _n, _nv in (("tayo", "ba"), ("dve", "hai")):
        A.Y_NP[f"{_p}ā {_n} khandhā"] = f"{_nv} {K} {_v}"
    A.Y_NP[_p + "ā cetanā"] = A.CETANA.format(a=_v)    # «chủ ý có sự hân hoan đi kèm»
A.X_ADJ["pītisahagatañca sukhasahagatañca"] = PISU
A.X_ADJ["ahetukaṃ pītisahagatañca sukhasahagatañca"] = AHETUKA.format(c=PISU)
for _n, _nv in (("tayo", "ba"), ("dve", "hai")):
    A.Y_NP[f"pītisahagatā ca sukhasahagatā ca {_n} khandhā"] = f"{_nv} {K} {PISU}"
A.X_ADJ["sukhasahagataṃ kāyaviññāṇasahagataṃ"] = SAHAGATA_KV
A.X_ADJ["catuviññāṇasahagataṃ"] = CATUVINNANA

# ---------------------------------------------------------------- notes new in this chapter (inner text)
PATISANDHI_N = C.PATISANDHI_N                         # sự kết nối tái sinh
PARIPUNNA = C.PARIPUNNA                               # đầy đủ
KATABBA = C.KATABBA                                   # nên được làm
CASES = C.CASES                                       # «{n} trường hợp»
PANHA = A.PANHA                                       # câu hỏi
ARUPE = A.ARUPE                                       # ở cõi không hình sắc
IMINA = "theo cách này"                               # iminā kāraṇena (C etenupāyena «theo cách này»)
ANUMAJJA = "trong khi rà soát lần lượt"               # anumajjantena (cf. A sajjhāyantena «trong khi tụng đọc»)
PASSITVA = "sau khi xem xét"                          # passitvā
NIYAMETABBA = "nên được xác định"                     # niyāmetabba
VIBHAJITABBA = "nên được phân tích"                   # vibhajitabbaṃ (= 1-03 vibhajitabbāni)
VITTHARETABBA = "nên được trình bày chi tiết"         # vitthāretabbā (A / C)
VITTHARENA = "nên đếm một cách chi tiết"              # vitthārena gaṇetabbaṃ (= 1-04)
DIPETABBA = "nên chỉ ra"                              # dīpetabbo
GAMANA = "hướng đi"                                   # gamanāni (= 1-05 / 4-10 gamanā)
NAYA = "phương pháp"                                  # naya (pi-1 «theo phương pháp»)
GANANA = C.GANANA                                     # cách đếm
MODE_N = {"anuloma": low(A.EXACT["Anulomaṃ."][:-1]), "paccanīya": low(A.EXACT["Paccanīyaṃ."][:-1]),
          "anulomapaccanīya": low(C.MODE["anulomapaccanīyaṃ"]),
          "paccanīyānuloma": low(A.EXACT["Paccanīyānulomaṃ."][:-1])}
VARA_N = {v: low(S.SECTION[v]) for v in ("Paṭiccavāro", "Sahajātavāro", "Paccayavāro", "Nissayavāro",
                                         "Saṃsaṭṭhavāro", "Sampayuttavāro")}
SUKHA_CHAIN = f"trong chuỗi khởi đầu bằng {S.CAT_NOUN.format(a=MEM['sukha'])}"   # sukhamūle
PITI_PHRASE = f"phần {MEM['pīti']}"                   # pītisahagataṃ (as what is gone over)
NOTE_P = {
    # Paṭiccavāro
    "paṭisandhikkhaṇe natthi": f"{S.PATISANDHI} không có",
    "purejāte paṭisandhikkhaṇe natthi": f"ở {S.cond_name('purejāta')}, {S.PATISANDHI} không có",
    "āsevane vipākaṃ natthi": f"ở {S.cond_name('āsevana')} không có quả của nghiệp",
    "Evaṃ anulomagaṇanā gaṇetabbā.": f"{cap(GANANA)} theo {MODE_N['anuloma']} nên đếm như vậy.",
    "naadhipatipaṭisandhikkhaṇe paripuṇṇaṃ":
        f"{S.cond_neg_name('adhipati')} {S.PATISANDHI} {PARIPUNNA}",
    '"arūpe"ti niyāmetabbaṃ "paṭisandhikkhaṇe"ti ca':
        f"“{ARUPE}” {NIYAMETABBA}, và cả “{S.PATISANDHI}”",
    "Iminā kāraṇena dasa pañhā vitthāretabbā.": f"{cap(IMINA)}, mười {PANHA} {VITTHARETABBA}.",
    "paripuṇṇaṃ, paṭisandhi natthi": f"{PARIPUNNA}, không có {PATISANDHI_N}",
    "Namaggapaccayā nahetupaccayasadisaṃ.": f"{cap(S.cond_neg_name('magga'))} giống như {S.cond_neg_name('hetu')}.",
    "Moho natthi.": f"Không có {B.KILESA_W['moh']}.",
    "Navippayuttapaccayā paripuṇṇaṃ arūpapañhameva.":
        f"{cap(S.cond_neg_name('vippayutta'))} {PARIPUNNA}, chỉ có {PANHA} về cõi không hình sắc.",
    "paccanīyaṃ paripuṇṇaṃ kātabbaṃ": f"{MODE_N['paccanīya']} {KATABBA} cho {PARIPUNNA}",   # = C «… nên được làm cho đầy đủ»
    "Anulomapaccanīyaṃ vitthārena gaṇetabbaṃ.": f"{cap(MODE_N['anulomapaccanīya'])} {VITTHARENA}.",
    "Sahajātavāropi paccayavāropi nissayavāropi saṃsaṭṭhavāropi sampayuttavāropi paṭiccavārasadisā.":
        ("Cả " + ", ".join(VARA_N[v] for v in ("Sahajātavāro", "Paccayavāro", "Nissayavāro", "Saṃsaṭṭhavāro"))
         + f" và {VARA_N['Sampayuttavāro']} đều giống như {VARA_N['Paṭiccavāro']}."),   # «và»: no «hòa lẫn lẫn» (= 1-04)
    # Pañhāvāro
    "sukhamūle tīṇi": f"{SUKHA_CHAIN} có {CASES.format(n=S.NUMW['tīṇi'])}",
    "Iminā kāraṇena sabbesaṃ padānaṃ paccayoti dīpetabbo":
        f"{cap(IMINA)}, {DIPETABBA} rằng đó là {S.PACCAYA} cho tất cả các {C.PADA}",
    "Tāniyeva ca gamanāni niyāmetabbāni.": f"Và chính những {GAMANA} ấy {NIYAMETABBA}.",
    "anantarapaccayasadisaṃ": f"giống như {S.cond_name('anantara')}",
    "paṭiccasadisaṃ sahajāte dasa pañhā":
        f"giống như {VARA_N['Paṭiccavāro']}, ở {S.cond_name('sahajāta')} có mười {PANHA}",
    "dasa pañhā kātabbā": f"mười {PANHA} {KATABBA}",
    "saṃkhittaṃ. Pītinayaṃ passitvā kātabbaṃ":
        f"{B.SAMKHITTA}. {cap(KATABBA)} {PASSITVA} {NAYA} của phần về sự hân hoan",
    "cattāripi gaṇanāni passitvā kātabbāni": f"cả bốn {GANANA} đều {KATABBA} {PASSITVA}",
    "cattāri kātabbāni, pītisahagataṃ anumajjantena vibhajitabbaṃ":
        f"bốn {CASES.format(n='').strip()} {KATABBA}, {VIBHAJITABBA} {ANUMAJJA} {PITI_PHRASE}",
    "Yathā paṭiccavāre hetupaccaye evaṃ vitthāretabbā dasa pañhā.":
        f"Như ở {S.cond_name('hetu')} {C.in_vara('paṭiccavāre')}, mười {PANHA} {VITTHARETABBA} như vậy.",
    "dasa pañhā vitthāretabbā": f"mười {PANHA} {VITTHARETABBA}",
    "natthipi vigatampi anantarasadisaṃ":
        f"cả {S.cond_name('natthi')} lẫn {S.cond_name('vigata')} đều giống như {S.cond_name('anantara')}",
    "Kusalattikaṃ anulomaṃ anumajjantena gaṇetabbaṃ.":
        f"Nên đếm {ANUMAJJA} {MODE_N['anuloma']} của {KUSALATTIKA}.",
    "Paccanīyaṃ anumajjantena gaṇetabbaṃ.": f"Nên đếm {ANUMAJJA} {MODE_N['paccanīya']}.",
    "Anulomapaccanīyaṃ anumajjantena gaṇetabbaṃ.": f"Nên đếm {ANUMAJJA} {MODE_N['anulomapaccanīya']}.",
    "Paccanīyānulomaṃ anumajjantena gaṇetabbaṃ.": f"Nên đếm {ANUMAJJA} {MODE_N['paccanīyānuloma']}.",
}
_note_inner_prev = A.note_inner                       # C's (which falls back to A's)


def note_inner(t):
    t0 = t.strip()
    if t0 in NOTE_P:
        return NOTE_P[t0]
    try:
        return _note_inner_prev(t0)
    except (ValueError, KeyError):
        parts = re.split(r"(?<=\.) ", t0)
        if len(parts) < 2:
            raise
        return " ".join(note_inner(x) for x in parts)


A.note_inner = note_inner
_note_b_prev = B.note_b


def note_v(n):
    m = re.fullmatch(r"\((?P<i>.*)\)(?P<d>\.?)", n.strip())
    if m and m["i"].strip() in NOTE_P:
        return f"({NOTE_P[m['i'].strip()]}){m['d']}"
    return _note_b_prev(n)


B.note_b = note_v
_cond_chain_A = A.cond_chain


def _chain_plain(text):
    """A.cond_chain + bare condition stems cut by «…» (^7-8-4 «āhāra…pe… indriya… jhāna…») = «điều kiện X…»"""
    t = text.strip()
    frags = [f for f in re.split(r"\s*…(?:pe…)?\s*", t) if f]
    if not any(f in S.COND for f in frags):
        return _cond_chain_A(text)
    out = "… ".join(S.cond_name(f) if f in S.COND else _cond_chain_A(f) for f in frags)
    return out + "…" if t.endswith("…") else out


def cond_chain(text):
    """A.cond_chain + notes between the conditions of a frame («adhipatipaccayā… (paṭisandhikkhaṇe natthi) …»)"""
    if "(" not in text:
        return _chain_plain(text)
    out = []
    for piece in re.split(r"(\((?:[^()]|\([^()]*\))*\))", text):
        if not piece.strip():
            continue
        if piece.startswith("("):
            out.append(A.note(piece))
            continue
        p = piece.strip()
        m = re.match(r"…(?:pe…)?\s*", p)
        if m and out:                                  # «(note)… napacchājātapaccayā»: the «…» stays after the note
            out[-1] += "…"
            p = p[m.end():]
        if p:
            out.append(_chain_plain(p))
    return " ".join(out)


A.cond_chain = cond_chain
_split_A = A.split_sents


def split_sents_a(text):
    """A.split_sents, but no split before a lower-case continuation («… (paṭisandhikkhaṇe natthi) anantara…»)
    (= build_1-03_vi.split_sents_a)"""
    out = []
    for s in _split_A(text):
        if out and s[:1].islower():
            out[-1] = out[-1] + " " + s
        else:
            out.append(s)
    return out


A.split_sents = split_sents_a

ADI_RE = re.compile(rf"(?P<n>na|no)?(?P<k>{S.STEMS_RE})paccayādi")
RANGE_RE = re.compile(rf"(?P<n1>na|no)?(?P<a>{S.STEMS_RE})-(?P<n2>na|no)?(?P<b>{S.STEMS_RE})paccayā")


def _cname(k, neg):
    return S.cond_neg_name(k) if neg else S.cond_name(k)


def heading_inner(inner, pan):
    m = re.fullmatch(r"(?P<d>\d+(?:-\d+)?\.) (?P<t>.+)", inner)          # «2-6. Sahajāta-…-sampayuttavāro»
    if m:
        return m["d"] + " " + heading_inner(m["t"], pan)
    if inner == "Sahajāta-paccaya-nissaya-saṃsaṭṭha-sampayuttavāro":
        return cap(join_and([VARA_N[v] for v in ("Sahajātavāro", "Paccayavāro", "Nissayavāro", "Saṃsaṭṭhavāro",
                                                  "Sampayuttavāro")]))
    m = ADI_RE.fullmatch(low(inner))                                   # Ārammaṇapaccayādi / Najhānapaccayādi (= 1-03)
    if m:
        return S.ADI.format(x=cap(_cname(m["k"], m["n"])))
    m = RANGE_RE.fullmatch(low(inner))                                 # Aññamañña-nissayapaccayā (= 1-03 join_and)
    if m:
        return cap(join_and([_cname(m["a"], m["n1"]), _cname(m["b"], m["n2"])]))
    if inner == "Pītittikaṃ":
        return PITITTIKA
    t = B.heading_b(f"*{inner}*") if pan else C.translate_heading(f"*{inner}*")
    return t[1:-1]


def heading(t, pan):
    if t.startswith("*") and t.endswith("*"):
        return "*" + heading_inner(t[1:-1], pan) + "*"
    return B.heading_b(t) if pan else C.translate_heading(t)


PATICCA_SLIPS = [("tayo khandhā …pe…", "tayo khandhā…pe…")]          # ^7-8-1: space before …pe…


def translate_paticca(t, vara):
    for a, b in PATICCA_SLIPS:
        t = t.replace(a, b)
    try:
        return C.translate_text(t, vara)
    except ValueError:
        if "dhammaṃ" in t:
            raise
    return count_line_v(t, False)


# ================================================================ Pañhāvāra part: tokens and B's LEX extended
COMBO = re.compile(r"(?P<P>[Pp])ītisahagat(?P<e>\S*?)(?P<c>ñca| ca) sukhasahagat(?P=e)(?P=c)(?=[\s,.;…)]|$)")


def tokenize(t):
    """«pītisahagat-E ca sukhasahagat-E ca» -> «pisusahagat-E» (ñca restores -ṃ)"""
    t = t.replace("pītisahagatasukhasahagatacitta", "pisusahagatacitta")
    return COMBO.sub(lambda m: ("Pisu" if m["P"] == "P" else "pisu") + "sahagat" + m["e"]
                     + ("ṃ" if m["c"] == "ñca" else ""), t)


def nom(k, v, sg=False):
    B.LEX[k] = ("NOM", v, sg)


def dat(k, v):
    B.LEX[k] = ("DAT", v)


def vipaka_and(st):
    """«là quả của nghiệp và <member>»; the pair joins as one list («là quả của nghiệp, có … và có …»: no «và … và»)"""
    if st == "pisu":
        return join_and(["là quả của nghiệp", MEM["pīti"], MEM["sukha"]])
    return VIPAKA_AND.format(c=MV[st])


for _st, _cv in MV.items():
    _p = _st + "sahagat"
    _va = vipaka_and(_st)
    if _st == "pisu":
        _cats = S.cats_vi(["pītisahagata", "sukhasahagata"])          # «hiện tượng … và hiện tượng …» (= 1-01 B)
        nom(_p + "o dhammā", _cats)
        dat(_p + "assa dhammassa", _cats)
        nom(_p + "ā adhipati", f"yếu tố chủ đạo {_cv}", True)
    else:
        nom(_p + "o dhammo", S.CAT_NOUN.format(a=_cv), True)
        dat(_p + "assa dhammassa", S.CAT_NOUN.format(a=_cv))
        nom(_p + "ādhipati", f"yếu tố chủ đạo {_cv}", True)
    nom(_p + "ā hetū", f"các gốc rễ {_cv}")
    nom(_p + "ā khandhā", f"các {K} {_cv}")
    nom("purimā purimā " + _p + "ā khandhā", f"các {K} {_cv} trước, trước nữa")
    dat("pacchimānaṃ pacchimānaṃ " + _p + "ānaṃ khandhānaṃ", f"các {K} {_cv} sau, sau nữa")
    dat("pacchimānaṃ pacchimānaṃ " + _p + "ānaṃ", f"những gì {_cv} sau, sau nữa")      # ^7-8-37 (khandhānaṃ left out)
    dat(_p + "ānaṃ khandhānaṃ", f"các {K} {_cv}")
    dat("sampayuttakānaṃ " + _p + "ānaṃ khandhānaṃ", B.SAMP_K.format(k=f"{K} {_cv}", p="nó"))
    dat("§sampayuttakānaṃ " + _p + "ānaṃ khandhānaṃ", B.SAMP_K.format(k=f"{K} {_cv}", p="chúng"))
    dat("vipākānaṃ " + _p + "ānaṃ khandhānaṃ", f"các {K} {_va}")
    nom(_p + "ā cetanā", A.CETANA.format(a=_cv), True)
    nom(_p + "o eko khandho", f"một {K} {_cv}", True)
    nom(_p + "o vipāko eko khandho", f"một {K} {_va}", True)
    nom(_p + "aṃ anulomaṃ", f"{B.ANULOMA} {_cv}", True)
    nom(_p + "aṃ gotrabhu", f"{B.GOTRABHU} {_cv}", True)
    nom(_p + "aṃ vodānaṃ", f"{B.VODANA} {_cv}", True)
    dat(_p + "assa gotrabhussa", f"{B.GOTRABHU} {_cv}")
    dat(_p + "assa vodānassa", f"{B.VODANA} {_cv}")
    dat(_p + "assa maggassa", f"con đường {_cv}")
    dat(_p + "āya phalasamāpattiyā", f"{B.PHALASAMAPATTI} {_cv}")
    dat(_p + "assa vuṭṭhānassa", f"{B.VUTTHANA} {_cv}")
    nom(_p + "aṃ cuticittaṃ", f"{CUTICITTA} {_cv}", True)
    dat(_p + "assa upapatticittassa", f"{UPAPATTICITTA} {_cv}")
    nom(_p + "aṃ bhavaṅgaṃ", f"{B.BHAVANGA} {_cv}", True)
    dat(_p + "assa bhavaṅgassa", f"{B.BHAVANGA} {_cv}")
    _mvd = VIPAKA_MVD.replace("là quả của nghiệp", _va)          # = 1-02 «… là quả của nghiệp và <member>»
    nom(_p + "ā vipākamanoviññāṇadhātu", _mvd, True)
    dat(_p + "āya vipākamanoviññāṇadhātuyā", _mvd)
    nom(_p + "aṃ kusalākusalaṃ", f"{KUSALAKUSALA} {_cv}", True)
    nom(_p + "ā saddhā", f"{B.QUALITIES['saddh']} {_cv}", True)
    dat(_p + "āya saddhāya", f"{B.QUALITIES['saddh']} {_cv}")
nom("sukhasahagataṃ kāyaviññāṇaṃ", KV, True)
dat("sukhasahagatassa kāyaviññāṇassa", KV)
nom("vipākamanodhātu", VIPAKA_MD, True)
dat("vipākamanodhātuyā", VIPAKA_MD)
dat("kiriyamanoviññāṇadhātuyā", KIRIYA_MVD)
dat("pañcannaṃ viññāṇānaṃ", PANCA_VINNANA)
nom("phalaṃ", B.PHALA, True)
nom("nirodhā vuṭṭhahantassa nevasaññānāsaññāyatanaṃ", f"{dict(B.ARUPA)['nevasaññānāsaññāyatana']} {B.NIRODHA_VUTTHA}",
    True)
B.LEX_KEYS[:] = sorted(B.LEX, key=len, reverse=True)

# ---------------------------------------------------------------- prose clauses (built from B's strings; = 1-02)
MEMRE = "pīti|sukha|upekkhā|pisu"


def V(n):
    return rf"(?P<{n}>{MEMRE})sahagat"


def instr(st):
    return INSTR.format(c=MV[st])


NOMN = {"rāgo": B.KILESA_W["rāg"], "khandhā": f"các {K}"}
NOMY_V = dict(B.NOMY, doso=B.KILESA_W["dos"], moho=B.KILESA_W["moh"])
VERBS_V = dict(B.VERBS, **{"assādeti abhinandati": "thỏa thích, vui thích",       # = 1-02 / 1-03
                           "assādenti abhinandanti": "thỏa thích, vui thích"})
VUTTHAHITVA = [x[1] for x in B.ADV_PREFIX if x[0] in ("jhānā vuṭṭhahitvā", "maggā vuṭṭhahitvā")]
PHALA_VUTTHAHITVA = VUTTHAHITVA[1].replace("con đường", B.PHALA)       # sau khi xuất khỏi thành quả (= 1-02)
OBJECT = "sinh khởi khi lấy {x} làm đối tượng"          # = B / 1-02
GARU = "sinh khởi khi lấy điều ấy làm điều trân trọng"   # = B / 1-02
DANA_1 = B.DANA.split(", ")[0]                           # dānaṃ datvā «sau khi bố thí»
SEE_ANICCA = B.SEE_ANICCA
CLAUSE_X = {"dānaṃ datvā": DANA_1}


def acc1(p):
    p = p.strip()
    if "§ " in p:
        return ", ".join(acc1(x) for x in p.split("§ "))
    m = re.fullmatch(rf"{V('a')}e khandhe", p)
    if m:
        return f"các {K} {MV[m['a']]}"
    m = re.fullmatch(rf"{V('a')}e pahīne kilese", p)
    if m:
        return B.ACC["pahīne kilese"].replace("các phiền não", f"các phiền não {MV[m['a']]}")
    if p == "sukhasahagataṃ kāyaviññāṇaṃ":
        return KV
    m = re.fullmatch(rf"{V('a')}aṃ (?P<n>\S+)", p)
    if m:
        return f"{B.ACC[m['n']]} {MV[m['a']]}"
    return B.ACC[p]


def acc_v(x):
    return "… ".join(acc1(p) for p in re.split(r"…(?:pe…)?\s*", x))


def nom_v(y):
    m = re.fullmatch(rf"{V('a')}(?:o|ā) (?P<n>.+)", y)
    if m:
        return f"{NOMN[m['n']]} {MV[m['a']]}"
    return NOMY_V[y]


SEE = r"aniccato dukkhato anattato vipass(?:ati|anti)"
ENJOY = r"assād(?:eti|enti) abhinand(?:ati|anti)"
CLAUSE_V = [(re.compile(rx), fn) for rx, fn in [
    (rf"{V('a')}ena cittena", lambda m: instr(m["a"])),
    (rf"{V('a')}ena cittena paccavekkhati", lambda m: f"quán xét {instr(m['a'])}"),
    (rf"taṃ {V('a')}ena cittena paccavekkhati", lambda m: f"quán xét {B.ACC['taṃ']} {instr(m['a'])}"),
    (rf"{V('a')}ena cittena taṃ garuṃ katvā paccavekkhati",
     lambda m: f"lấy điều ấy làm điều trân trọng mà quán xét {instr(m['a'])}"),
    (rf"(?P<x>.+?) {V('a')}ena cittena {SEE} {ENJOY}",
     lambda m: f"{instr(m['a'])}, {SEE_ANICCA.format(x=acc_v(m['x']))}, {VERBS_V['assādeti abhinandati']}"),
    (rf"(?P<x>.+?) {V('a')}ena cittena {SEE}",
     lambda m: f"{instr(m['a'])}, {SEE_ANICCA.format(x=acc_v(m['x']))}"),
    (rf"(?P<x>.+?) {V('a')}ena cittena garuṃ katvā assādeti abhinandati",
     lambda m: f"{instr(m['a'])}, lấy {acc_v(m['x'])} làm điều trân trọng mà {VERBS_V['assādeti abhinandati']}"),
    (rf"ariyā {V('a')}ena cittena (?P<r>.+)", lambda m: f"{ARIYA}, {instr(m['a'])}, {clause_v(m['r'])}"),
    (rf"{V('a')}ena cittena (?P<r>.+)", lambda m: f"{instr(m['a'])}, {clause_v(m['r'])}"),
    (r"dānaṃ datvā sīlaṃ samādiyitvā uposathakammaṃ katvā (?P<r>.+)", lambda m: f"{B.DANA}, {clause_v(m['r'])}"),
    (rf"{V('a')}ā jhānā vuṭṭhahitvā§ maggā vuṭṭhahitvā§ phalā vuṭṭhahitvā (?P<r>.+)",
     lambda m: (f"{VUTTHAHITVA[0]} {MV[m['a']]}, {VUTTHAHITVA[1]}, {PHALA_VUTTHAHITVA}, "
                f"{clause_v(m['r'])}")),
    (r"taṃ garuṃ katvā (?P<y>.+) uppajjati", lambda m: f"{nom_v(m['y'])} {GARU}"),
    (r"(?P<x>.+?) ārabbha (?P<y>.+) uppajj(?:ati|anti)",
     lambda m: f"{nom_v(m['y'])} {OBJECT.format(x=acc_v(m['x']))}"),
    (rf"cetopariyañāṇena {V('a')}acittasamaṅgissa cittaṃ jān(?:āti|anti)",
     lambda m: f"bằng {B.CETOPARIYA}, biết tâm của {B.SAMANGI.format(a=MV[m['a']])}"),
    (r"(?P<x>.+?) upanissāya (?P<r>.+)", lambda m: f"nương tựa vào {acc_v(m['x'])}, {clause_v(m['r'])}"),
    (r"(?P<x>.+?) paccavekkhanti", lambda m: f"quán xét {acc_v(m['x'])}"),
    (r"(?P<x>.+?) jānanti", lambda m: f"biết {acc_v(m['x'])}"),
    (rf"{V('a')}aṃ jhānaṃ uppādeti", lambda m: f"{VERBS_V['jhānaṃ uppādeti']} {MV[m['a']]}"),
    (r"(?P<y>\S+) uppajjati", lambda m: f"{NOMY_V[m['y']]} {S.UPPAJJATI}"),
]]
PROTECT = [("dānaṃ datvā, sīlaṃ samādiyitvā, uposathakammaṃ katvā", "dānaṃ datvā sīlaṃ samādiyitvā uposathakammaṃ katvā"),
           # ^7-8-20: «maggā vuṭṭhahitvā phalā vuṭṭhahitvā, taṃ» (commas shifted) = the parallels' «…, phalā … taṃ»
           ("jhānā vuṭṭhahitvā, maggā vuṭṭhahitvā phalā vuṭṭhahitvā, taṃ",
            "jhānā vuṭṭhahitvā, maggā vuṭṭhahitvā, phalā vuṭṭhahitvā taṃ"),
           ("jhānā vuṭṭhahitvā, maggā vuṭṭhahitvā, phalā vuṭṭhahitvā",
            "jhānā vuṭṭhahitvā§ maggā vuṭṭhahitvā§ phalā vuṭṭhahitvā"),
           # ^7-8-34: comma missing between «patthanaṃ» and «sukhasahagataṃ kāyaviññāṇaṃ» (one list of objects)
           ("patthanaṃ sukhasahagataṃ kāyaviññāṇaṃ", "patthanaṃ§ sukhasahagataṃ kāyaviññāṇaṃ")]


def gives_nocond(t):
    """«S O…» with the condition phrase left out by the source (= 1-02); also a bare subject («S…pe…»)"""
    toks = B.scan(t)
    if any(x[0] == "COND" for x in toks):
        raise ValueError(f"not a frame without condition: {t!r}")
    out, last_sg = [], False
    for x in toks:
        if x[0] == "SEP":
            out.append("…" if x[1].startswith("…") else x[1])
        elif x[0] == "NOM":
            out.append(x[1])
            last_sg = x[2]
        elif x[0] == "DAT":
            out.append(B.CHO.format(o=x[1]))
        elif x[0] == "DYN":
            out.append(B.CHO.format(o=B.SAMP_K.format(k=K, p="nó" if last_sg else "chúng")))
        elif x[0] in ("PRE", "NOTE"):
            out.append(x[1])
        else:
            raise ValueError(x[0])
    return re.sub(r" {2,}", " ", "".join(out)).strip()


def clause_v(c, nocond=False):
    """nocond: a piece cut out by «…pe…» may lack its condition phrase («dve khandhā dvinnaṃ khandhānaṃ…pe…»)"""
    c = c.strip()
    m = re.fullmatch(r"(?P<c>.+?) (?P<n>\((?:[^(){}]|\{[^}]*\})*\))", c)
    if m:
        return clause_v(m["c"]) + " " + note_v(m["n"])
    m = re.fullmatch(r"(?P<c>.+?) (?P<v>\{[^}]*\})", c)
    if m:
        return clause_v(m["c"]) + " " + B.variant_b(m["v"])
    if c in VERBS_V:
        return VERBS_V[c]
    if c in CLAUSE_X:
        return CLAUSE_X[c]
    if c in B.CLAUSE:
        return B.CLAUSE[c]
    lab = B.labels(c)
    if lab is not None:
        return lab
    for rx, fn in CLAUSE_V:
        m = rx.fullmatch(c)
        if m:
            try:
                return fn(m)
            except (KeyError, ValueError):
                pass
    try:
        return B.gives(c)
    except ValueError:
        pass
    if nocond:
        try:
            return gives_nocond(c)
        except (ValueError, KeyError):
            pass
    for m in re.finditer(r"…(?:pe…)? ", c):           # two clauses cut by an ellipsis
        try:
            return clause_v(c[:m.start()], True) + "… " + clause_v(c[m.end():], True)
        except (KeyError, ValueError):
            continue
    raise ValueError(f"unknown clause: {c!r}")


def split_top(t):
    """split on ', ' / '; ' outside (…) and {…}; returns [clause, sep, clause, …] (= 1-02)"""
    out, depth, start, i = [], 0, 0, 0
    while i < len(t):
        ch = t[i]
        if ch in "({":
            depth += 1
        elif ch in ")}":
            depth -= 1
        elif depth == 0 and t.startswith((", ", "; "), i):
            out += [t[start:i], t[i:i + 2]]
            start = i + 2
            i += 2
            continue
        i += 1
    return out + [t[start:]]


def prose_v(t):
    for a, b in PROTECT:
        t = t.replace(a, b)
    parts = split_top(t)
    out, i = [], 0
    while i < len(parts):
        p = parts[i]
        if p in (", ", "; "):
            out.append(p)
            i += 1
            continue
        try:
            out.append(clause_v(p))
            i += 1
            continue
        except (KeyError, ValueError) as e:
            err = e
        for j in range(i + 2, len(parts), 2):            # a pañhā frame with commas inside
            try:
                out.append(B.gives("".join(parts[i:j + 1])))
                i = j + 1
                break
            except ValueError:
                continue
        else:
            raise err
    return "".join(out)


PIECE_V = {"paṭisandhikkhaṇe": S.PATISANDHI}


def piece_v(t):
    t = low(t.strip())
    if t in PIECE_V:
        return PIECE_V[t]
    lab = B.labels(t)
    if lab is not None:
        return lab
    try:
        return B.gives(t)
    except ValueError:
        pass
    try:
        return gives_nocond(t)
    except (ValueError, KeyError):
        pass
    try:
        return prose_v(t)
    except (ValueError, KeyError):
        subs = [x for x in t.split("…pe…") if x.strip()]
        if len(subs) < 2:
            raise
    return "… ".join(piece_v(x) for x in subs)


VIB_SLIPS = [
    # ^7-8-27: full stop missing between two pañhā sentences
    ("kiriyamanoviññāṇadhātuyā anantarapaccayena paccayo sukhasahagataṃ bhavaṅgaṃ",
     "kiriyamanoviññāṇadhātuyā anantarapaccayena paccayo. Sukhasahagataṃ bhavaṅgaṃ"),
    # ^7-8-34 / ^7-8-35: comma missing between «patthanā» and «sukhasahagataṃ kāyaviññāṇaṃ» (two subjects)
    ("patthanā sukhasahagataṃ kāyaviññāṇaṃ", "patthanā, sukhasahagataṃ kāyaviññāṇaṃ"),
]
NOTE_END = re.compile(r"(?P<h>.*\S)\s*(?P<n>\((?:[^(){}]|\{[^}]*\})*\))$")
PL_SUBJ = re.compile(r"(?<=hetū )sampayuttakānaṃ (?=\S+sahagatānaṃ khandhānaṃ)")


def vib_sentence_v(s):
    s = s.strip()
    if re.fullmatch(r"\(\d+\)", s):
        return s
    m = re.fullmatch(r"(?P<n>" + B.NOTE_TOK.pattern + r")(?P<d>\.?)", s)
    if m:
        return note_v(m["n"]) + m["d"]
    body, end = (s[:-1], ".") if s.endswith(".") else (s, "")
    note = ""
    m = NOTE_END.fullmatch(body)
    if m and not body.startswith("("):
        body, note = m["h"], " " + note_v(m["n"])
    tail = ""
    m = re.fullmatch(r"(?P<b>.*?)(?:…pe…|…)", body)
    if m:                                             # «…pe….» at the end = «…» (A)
        body, tail = m["b"], "…"
        if not note:
            end = ""
    if " – " in body:
        left, right = body.split(" – ", 1)
        out = cap(piece_v(left)) + " – " + piece_v(right)
    else:
        out = cap(piece_v(body))
    return out + tail + note + end


def vib_line_v(text):
    t = B.norm(text)
    for a, b in VIB_SLIPS:
        t = t.replace(a, b)
    t = PL_SUBJ.sub("§sampayuttakānaṃ ", tokenize(t))
    return " ".join(vib_sentence_v(x) for x in B.split_sents(t.strip()))


# ---------------------------------------------------------------- Pañhāvāra counts
B.EXACT_B.update({
    "Paccanīyaṃ.": A.EXACT["Paccanīyaṃ."],
    "Paccanīyānulomaṃ.": A.EXACT["Paccanīyānulomaṃ."],
    "Anulomapaccanīyaṃ.": C.EXACT["Anulomapaccanīyaṃ."],
    "Pītittikaṃ niṭṭhitaṃ.": f"{PITITTIKA} {S.NITTHITA}.",   # 2-09 / 1-01-B frame
})


SABBATTHA_N = A.SABBATTHA_EKAM.replace(" một", " {n}")   # sabbattha N «ở mọi chỗ đều có N» (A / C)
SABBE_N = "tất cả đều có {n}"                           # sabbe N (after a run of conditions)


def _case(k, neg):
    return S.count_loc(k, "ekaṃ", neg).rsplit(" có ", 1)[0][len("trường hợp "):]


def run_count_line(text):
    """A's count rules + runs of conditions sharing one count (= 4-10 «trường hợp a, b và c có N»), closed by
    a number, by «sabbattha N» or by «sabbe N»"""
    toks = re.findall(r"…pe…|…|\([^)]*\)|[,;.]|[^\s,;.…()]+", text)
    items, i = [], 0
    while i < len(toks):
        t = toks[i]
        if S.ABL_RE.fullmatch(low(t)):
            items.append(("A", S.parse_abl(t)))
        elif A._loc(t):
            run = []
            while i < len(toks) and A._loc(toks[i]):
                run.append(_case(*A._loc(toks[i])))
                i += 1
            if i < len(toks) and toks[i] in A.NUM:
                items.append(("C", f"trường hợp {join_and(run)} có {S.NUMW[toks[i]]}"))
            elif i + 1 < len(toks) and toks[i] in ("sabbattha", "sabbe") and toks[i + 1] in A.NUM:
                tmpl = SABBATTHA_N if toks[i] == "sabbattha" else SABBE_N
                items.append(("C", f"trường hợp {join_and(run)}, {tmpl.format(n=S.NUMW[toks[i + 1]])}"))
                i += 1
            else:
                raise ValueError(f"condition run without a count: {text!r}")
        elif t in ("…pe…", "…"):
            items.append(("E", "…"))
        elif t in ",;.":
            items.append(("P", t))
        elif t.startswith("("):
            items.append(("N", A.note(t)))
        else:
            raise ValueError(f"unknown count token {t!r} in {text!r}")
        i += 1
    out, prev = "", None
    for typ, val in items:
        if typ in "AC":
            if prev and prev[0] in "AC":
                if typ == "C" and prev[0] == "C":
                    raise ValueError(f"count items without comma: {text!r}")
                out += ", "
            elif prev and prev[0] in "ENP":
                out += " "
            out += val
        elif typ == "E":
            out += "…"
        elif typ == "P":
            if val == "." and prev and prev[0] == "E":
                prev = (typ, val)
                continue
            out += val
        elif typ == "N":
            if prev:
                out += " "
            out += val
        prev = (typ, val)
    return cap(out)


def count_line_v(text, pan):
    t = A.normalize(text).strip()
    if t in B.EXACT_B:
        return B.EXACT_B[t]
    if t in A.EXACT:
        return A.EXACT[t]
    if t in C.EXACT:
        return C.EXACT[t]
    if re.fullmatch(r"\(.*\)\.?", t):
        return A.note(t)
    try:
        return B.count_line(t) if pan else A.translate_count_line(t)
    except ValueError:
        return run_count_line(t)


# ================================================================ line driver
def build(lines, debug=False):
    out, errs = [], []
    vara, pan, mode = "Paṭiccavāro", False, "vib"
    for i, line in enumerate(lines, 1):
        if not line.strip():
            out.append("")
            continue
        m = S.LINE_RE.match(line)
        h, t, sid = m["h"] or "", m["t"], m["id"] or ""
        try:
            if h:
                inner = t.strip("*")
                if inner in C.VARA:
                    vara = inner
                if inner == "Pañhāvāro":
                    pan = True
                if pan and inner in ("Vibhaṅgavāro", "Paccanīyuddhāro"):
                    mode = "vib"
                elif pan and inner in ("Saṅkhyāvāro", "Paccayapaccanīyaṃ", "Paccayānulomapaccanīyaṃ",
                                       "Paccayapaccanīyānulomaṃ"):
                    mode = "count"
                out.append(h + heading(t, pan) + sid)
            elif not pan:
                out.append(translate_paticca(t, vara) + sid)
            elif mode == "vib":
                out.append(vib_line_v(t) + sid)
            else:
                out.append(count_line_v(t, True) + sid)
        except (ValueError, KeyError, IndexError, TypeError) as e:
            if not debug:
                raise
            errs.append((i, f"{type(e).__name__}: {str(e)[:240]}"))
            out.append("ERR")
    return out, errs


# ================================================================ checks
CROSS_BOOK = [(x, 1) for x in PI1_MATRIX] + [
    ("có sự dễ chịu đi kèm", 1), ("thức qua thân", 1), ("bậc thánh", 1),
    ("lúc chết", 5), ("tâm tái sinh", 6), ("Yếu tố ý là quả của nghiệp", 1), ("Yếu tố ý thức là quả của nghiệp", 1),
    ("Yếu tố ý thức mang tính chức năng", 1), ("năm loại thức", 5), ("phương pháp", 1), ("đầy đủ", 2),
]


def check_cross_book():
    texts = {b: "\n".join(p.read_text(encoding="utf-8") for p in sorted(S.RAILS_DIR[b].glob("*.md")))
             for b in {b for _, b in CROSS_BOOK}}
    missing = [(s, b) for s, b in CROSS_BOOK if s not in texts[b]]
    for s, b in missing:
        print(f"CROSS-BOOK MISSING in pi-{b}: {s}")
    assert not missing
    print(f"2-02 cross-book asserts: {len(CROSS_BOOK)} strings found")


def check_models(pali, out_lines):
    """identical Pāli lines (IDs aside) in the finished triplet chapters must have identical Vietnamese"""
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
        print(f"MODEL DIFF line {i}:\n  {name}: {a}\n  2-02: {b}")
    print(f"lines identical in Pāli with {', '.join(MODELS)}: {same}; Vietnamese differs: {len(diff)}")
    return diff


def main():
    debug = "--debug" in sys.argv
    pali = unicodedata.normalize("NFC", PALI.read_text(encoding="utf-8")).split("\n")
    out_lines, errs = build(pali, debug)
    if debug:
        for n, e in errs:
            print(n, e)
        print(len(errs), "errors")
        return
    S.check_cross_book()
    A.check_cross_book()
    C.check_cross_book()
    B.check_cross_book_b()
    check_cross_book()
    out_lines = [unicodedata.normalize("NFC", x) for x in out_lines]
    text = "\n".join(out_lines)
    assert len(out_lines) == len(pali)
    assert all(bool(a.strip()) == bool(b.strip()) for a, b in zip(pali, out_lines))
    assert "pisu" not in text.lower() and "§" not in text, "internal token left in the output"
    diff = check_models(pali, out_lines)
    probs = S.check_lines(pali, text, "2-02")
    for p in probs[:80]:
        print("PROBLEM", p)
    with open(OUT, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    segs = len(re.findall(r"\^[0-9A-Za-z-]+\s*$", text, flags=re.M))
    print(f"wrote {OUT.name}: {len(text.splitlines())} lines, {segs} segments")
    print("line checks:", "OK" if not probs else f"{len(probs)} problems")
    sys.exit(1 if (probs or diff) else 0)


if __name__ == "__main__":
    main()
