# -*- coding: utf-8 -*-
"""pi-7 Vietnamese zero-shot, chapter 2-07-parittattika (Parittattikaṃ, whole chapter).

Every repeated frame comes from the frame setters (imported, extended in memory only; no other file is edited):
    family A  build_1-01A_vi   Paṭiccavāra frames, distribution phrases, Saṅkhyāvāra count lines, notes
    family C  build_1-01C_vi   vāra frames (sahajāta / paccaya / nissaya / saṃsaṭṭha / sampayutta), notes
    family B  build_1-01B_vi   Pañhāvāra frame «A làm điều kiện bằng điều kiện X cho B», LEX, prose clauses
    1-03      build_1-03_vi    the line driver of a later triplet chapter (A + C + B), reused as it is
    1-05      build_1-05_vi    its clause / note layers (stack on 1-03's)
What is new here: the three members of the paritta triplet (pi-1 matrix ^1-M1-12: «hạn hẹp», «rộng lớn»,
«không thể đo lường») and the phrases built on them, plus the notes this chapter has and the earlier chapters
have not (all in notes-2-07.md).

    python -I -X utf8 -B build_2-07_vi.py           writes AI_translation/vietnamese/…/2-07-parittattika.md
    python -I -X utf8 -B build_2-07_vi.py --debug   prints the lines no rule covers (writes nothing)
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
M3 = importlib.import_module("build_1-03_vi")      # later-triplet driver (imports families C / A / B)
M5 = importlib.import_module("build_1-05_vi")      # its clause / note layers stack on 1-03's
C, A, S, B = M3.C, M3.A, M3.S, M3.B
assert M5.B is B and M5.A is A
cap, low, join_and = S.cap, S.low, S.join_and

NAME = "2-07-parittattika.md"
PALI = S.PALI_DIR / NAME
OUT = S.OUT_DIR / NAME
K, MB, VAT = S.KHANDHA, S.MAHABHUTA, S.VATTHU
MODELS = ["1-01-kusalattika.md", "1-02-vedanattika.md", "1-03-vipakattika.md", "1-04-upadinnattika.md",
          "1-05-sankilitthattika.md", "2-01-vitakkattika.md", "2-02-pitittika.md", "2-08-parittarammanattika.md"]

# ================================================================ the paritta triplet (pi-1 matrix ^1-M1-12)
MEM = {   # category key -> pi-1 matrix wording after «Các hiện tượng »
    "paritta": "hạn hẹp",
    "mahaggata": "rộng lớn",
    "appamāṇa": "không thể đo lường",
}
PI1_MATRIX = [f"({l}) Các hiện tượng {v}." for l, v in zip("abc", MEM.values())]
STEM = {"paritta": "paritt", "mahaggata": "mahaggat", "appamāṇa": "appamāṇ"}
P_V, M_V, AP_V = MEM.values()
AHETUKA = M5.AHETUKA                                      # «không có gốc rễ»
VIPAKA_AND = "là quả của nghiệp và {c}"                   # vipāko / vipākānaṃ + member (= 1-02)
KUSALA = S.CAT["kusala"]                                  # «thiện»
VIPAKA = "là quả của nghiệp"
CHAIN = "{a}, {b}"                                        # two qualifiers before a member (= 1-04 comma rule)

S.CAT.update(MEM)
for _k, _st in STEM.items():
    _v = MEM[_k]
    S.ACC[_st + "aṃ"] = _k
    S.ACC[_st + "añca"] = _k
    S.NOM[_st + "o"] = _k
    A.X_ADJ[_st + "aṃ"] = _v
    A.X_ADJ[_st + "e"] = _v
    A.X_ADJ[f"ahetukaṃ {_st}aṃ"] = f"{AHETUKA}, {_v}"
    A.X_ADJ[f"ahetuke {_st}e"] = f"{AHETUKA}, {_v}"
    A.X_ADJ[f"vipākaṃ {_st}aṃ"] = VIPAKA_AND.format(c=_v)
    A.X_ADJ[f"vipāke {_st}e"] = VIPAKA_AND.format(c=_v)
    A.X_ADJ[f"kusalaṃ {_st}aṃ"] = f"{KUSALA} và {_v}"
    A.X_ADJ[f"kusale {_st}e"] = f"{KUSALA} và {_v}"
    A.Y_NP[f"{_st}ā khandhā"] = f"các {K} {_v}"
    A.Y_NP[f"ahetukā {_st}ā khandhā"] = f"các {K} {AHETUKA}, {_v}"
    A.Y_NP[f"vipākā {_st}ā khandhā"] = f"các {K} {VIPAKA_AND.format(c=_v)}"
    A.Y_NP[f"{_st}ā cetanā"] = A.CETANA.format(a=_v)

for _n in ("dasa", "dvādasa", "terasa", "cuddasa", "sattarasa", "ekādasa", "pannarasa"):
    A.NUM.add(_n)
B.NUM.update({n: S.NUMW[n] for n in ("cuddasa", "dvādasa", "terasa", "dasa", "sattarasa", "ekādasa")})
B.NUM.setdefault("pannarasa", "mười lăm")

for _k, _st in STEM.items():   # «mahaggatādhipati» / «mahaggatā adhipati» (Y noun of the Paṭicca frames; = 2-01)
    A.Y_NP[f"{_st}ādhipati"] = f"yếu tố chủ đạo {MEM[_k]}"
    A.Y_NP[f"{_st}ā adhipati"] = f"yếu tố chủ đạo {MEM[_k]}"
    A.Y_NP[f"vipākā {_st}ā khandhā"] = f"các {K} {VIPAKA_AND.format(c=MEM[_k])}"

# ================================================================ slips (rendered as meant; listed in the notes)
SLIPS = [
    ("upanissayapaccayā … purejātapaccayā", "upanissayapaccayā… purejātapaccayā"),   # ^7-13-8 space before «…»
    ("maggapaccayā,… sampayuttapaccayā", "maggapaccayā… sampayuttapaccayā"),         # ^7-13-8 comma before «…»
    ("rūpaṃ.(2)", "rūpaṃ. (2)"),                                                     # ^7-13-17 space
    ("mahābhūtaṃ…pe….(1)", "mahābhūtaṃ…pe…. (1)"),                                   # ^7-13-18 space
    ("…pe… 53asaññasattānaṃ", "…pe… asaññasattānaṃ"),                               # ^7-13-35 page number «53»
    ("āsevanapaccayā(vipākopi", "āsevanapaccayā (vipākopi"),                         # ^7-13-43 space
    ("(evaṃ gaṇatabbaṃ)", "(evaṃ gaṇetabbaṃ)"),                                      # ^7-13-53 spelling
    ("avigate eka (evaṃ", "avigate ekaṃ (evaṃ"),                                     # ^7-13-54 «eka»
]
SUPPLY = [   # parse input only: a head noun cut off by the source, supplied for the reader (reported)
    ("ahetukapaṭisandhikkhaṇe ekaṃ…pe…", "ahetukapaṭisandhikkhaṇe ekaṃ khandhaṃ…pe…"),   # ^7-13-24
]
SLIPS += SUPPLY
_normalize_03 = M3.normalize


def normalize(t):
    for a, b in SLIPS:
        t = t.replace(a, b)
    return _normalize_03(t)


M3.normalize = normalize

# ================================================================ family B extensions (Pañhāvāro)
for _k, _st in STEM.items():
    _v = MEM[_k]
    noun = S.CAT_NOUN.format(a=_v)
    B.nom(f"{_st}o dhammo", noun, True)
    B.dat(f"{_st}assa dhammassa", noun)
    B.nom(f"{_st}ā hetū", f"các gốc rễ {_v}")
    B.nom(f"{_st}o eko khandho", f"một {K} {_v}", True)
    B.nom(f"{_st}ā khandhā", f"các {K} {_v}")
    B.nom(f"{_st}ādhipati", f"yếu tố chủ đạo {_v}", True)
    B.nom(f"{_st}ā cetanā", A.CETANA.format(a=_v), True)
    B.nom(f"purimā purimā {_st}ā khandhā", f"các {K} {_v} trước, trước nữa")
    B.dat(f"pacchimānaṃ pacchimānaṃ {_st}ānaṃ khandhānaṃ", f"các {K} {_v} sau, sau nữa")
    B.nom(f"pacchājātā {_st}ā khandhā", f"các {K} {_v} sinh ra sau")
    B.nom(f"{_st}ā khandhā ca mahābhūtā ca", f"các {K} {_v} và các {MB}")
    B.nom(f"{_st}o eko khandho ca vatthu ca", f"một {K} {_v} và {VAT}", True)
    B.nom(f"{_st}ā khandhā ca kabaḷīkāro āhāro ca", f"các {K} {_v} và thức ăn trong vai trò dưỡng chất")
    B.nom(f"{_st}ā khandhā ca rūpajīvitindriyañca", f"các {K} {_v} và năng lực sống thuộc vật chất")
    B.dat(f"{_st}ānaṃ khandhānaṃ", f"các {K} {_v}")
    B.dat(f"vipākānaṃ {_st}ānaṃ khandhānaṃ", f"các {K} {VIPAKA_AND.format(c=_v)}")
    B.nom(f"vipāko {_st}o eko khandho", f"một {K} {VIPAKA_AND.format(c=_v)}", True)
    B.ACC[f"{_st}e khandhe"] = f"các {K} {_v}"
    B.SAMANGI_C[_k] = _v
for _a in MEM:
    for _b in MEM:
        if _a != _b:
            B.nom(f"{STEM[_a]}o ca {STEM[_b]}o ca dhammā", S.cats_vi([_a, _b]))
            B.dat(f"{STEM[_a]}assa ca {STEM[_b]}assa ca dhammassa", S.cats_vi([_a, _b]))
B.LEX_KEYS[:] = sorted(B.LEX, key=len, reverse=True)

# ----- object / proximity / strong-support material with a member (= 1-02 / 2-01 / 2-02 word order)
CUTICITTA, UPAPATTICITTA = "tâm lúc chết", "tâm tái sinh"            # (= 1-02)
QUAL_ACC = {"saddhaṃ": "saddh", "sīlaṃ": "sīl", "sutaṃ": "sut", "cāgaṃ": "cāg", "paññaṃ": "paññ"}
for _k, _st in STEM.items():
    _v = MEM[_k]
    B.nom(f"{_st}aṃ cuticittaṃ", f"{CUTICITTA} {_v}", True)
    B.dat(f"{_st}assa upapatticittassa", f"{UPAPATTICITTA} {_v}")
    B.nom(f"{_st}aṃ bhavaṅgaṃ", f"{B.BHAVANGA} {_v}", True)
    B.dat(f"{_st}assa vuṭṭhānassa", f"{B.VUTTHANA} {_v}")
    B.nom(f"pacchājātā {_st}ā khandhā", f"các {K} {_v} sinh ra sau")
    for _a, _q in QUAL_ACC.items():
        B.ACC[f"{_st}aṃ {_a}"] = f"{B.QUALITIES[_q]} {_v}"
    B.nom(f"{_st}ā saddhā", f"{B.QUALITIES['saddh']} {_v}", True)
    B.dat(f"{_st}āya saddhāya", f"{B.QUALITIES['saddh']} {_v}")
    B.VERBS[f"{_st}aṃ jhānaṃ uppādeti"] = f"{B.VERBS['jhānaṃ uppādeti']} {_v}"
    B.ACC[f"{_st}e khandhe"] = f"các {K} {_v}"
B.VERBS.setdefault("phalasamāpattiṃ uppādeti", f"làm phát sinh {B.PHALASAMAPATTI}")
B.VERBS.update({"vipassati assādeti abhinandati": "thỏa thích, vui thích",       # after «X aniccato…pe…» (1-03)
                "vipassanti assādenti abhinandanti": "thỏa thích, vui thích"})
B.nom("phalaṃ", B.PHALA, True)
_NEVA = dict(B.ARUPA)["nevasaññānāsaññāyatana"]
B.nom("nevasaññānāsaññāyatanaṃ nirodhā vuṭṭhahantassa", f"{_NEVA} {B.NIRODHA_VUTTHA}", True)
for _m in ("bāhiraṃ", "āhārasamuṭṭhānaṃ", "utusamuṭṭhānaṃ", "asaññasattānaṃ"):
    B.nom(_m, S.MOD[_m], True)                                     # «… asaññasattānaṃ…pe…» (noun cut off; = 2-03)
B.dat("tasseva", f"chính {B.ACC['taṃ']}")                           # tasseva «cho chính điều ấy»
for _o, _ov in B.ORD:                                               # paṭhamaṃ jhānaṃ (object of paccavekkhati / garuṃ katvā)
    B.ACC[f"{_o}aṃ jhānaṃ"] = B.JHANA_N.format(o=_ov)
for _ar, _arv in B.ARUPA:
    B.ACC[f"{_ar}ṃ"] = _arv
for _n, _nv in B.NANA:
    B.ACC[f"{_n}ṃ"] = _nv
B.ACC.update({"dibbaṃ cakkhuṃ": B.DIBBACAKKHU, "dibbaṃ sotadhātuṃ": B.DIBBASOTA})
B.LEX_KEYS[:] = sorted(B.LEX, key=len, reverse=True)
if (r"(?P<x>.+) garuṃ katvā", "lấy {x} làm điều trân trọng") not in B.CLAUSE_RE:   # = 2-03 (cut before the verb)
    B.CLAUSE_RE.append((r"(?P<x>.+) garuṃ katvā", "lấy {x} làm điều trân trọng"))
BRACE = {   # the editor's queries in «{…}» (^7-13-77): translated in square brackets (harmonise: coordinator rule)
    "{paṭhamassa jhānassa (?)}": "[cho " + B.JHANA_N.format(o="thứ nhất") + " (?)]",
    "{nevasaññānāsaññāyatanassa (?) aññesu tikesu oloketabbaṃ}":
        "[cho " + _NEVA + " (?), nên xem ở các bộ ba khác]",
}
_variant_prev = B.variant_b


def variant_b(text):
    if text.strip() in BRACE:
        return BRACE[text.strip()]
    return _variant_prev(text)


B.variant_b = variant_b
UPOSATHA = {"uposathaṃ": "ngày trai giới", "uposathakammaṃ": "ngày trai giới",   # cut short (B DANA; = 2-08)
            "vipassanaṃ": "sự thấu suốt"}                                                  # (B VERBS)
_clause_prev = B.clause


def clause(c):
    c = c.strip()
    pieces = re.split(r"…(?:pe…)? ", c)
    if len(pieces) > 1:   # «sīlaṃ…pe… uposathaṃ…pe… vipassanaṃ uppādeti»: verbs / nouns cut short by the source
        outs = []
        for p in pieces:
            p = p.strip()
            if p in B.VERBS:
                outs.append(B.VERBS[p])
            elif p in UPOSATHA:
                outs.append(UPOSATHA[p])
            elif p in B.ACC:
                outs.append(B.ACC[p])
            else:
                outs = None
                break
        if outs:
            return "… ".join(outs)
    m = re.fullmatch(r"(?P<x>.+) aniccato…pe… vipass(?:ati|anti)", c)   # the verb is in «nhìn thấy rõ» (1-03)
    if m:
        try:
            return M3.SEE_SHORT.format(x=B.acc(m["x"])) + "…"
        except KeyError:
            pass
    m = re.fullmatch(r"(?P<x>\S+) upanissāya (?P<v>.+ aniccato…pe… vipass(?:ati|anti))", c)
    if m and m["x"] in B.ACC:                           # = B «nương tựa vào {x}, {v}»
        return M3.UPANISSAYA_V.format(x=B.ACC[m["x"]], v=clause(m["v"]))
    m = re.fullmatch(r"pakatūpanissayo (?P<r>.+)", c)   # ^7-13-72: «Pakatūpanissayo» without its dash (no dash added)
    if m:
        return f"{B.LABELS['pakatūpanissayo']}: {clause(m['r'])}"
    return _clause_prev(c)


B.clause = clause

# ================================================================ notes new in this chapter
PANHA = A.PANHA                                                    # câu hỏi
KATABBA = C.KATABBA                                                # nên được làm
PARIPUNNA = C.PARIPUNNA                                            # đầy đủ
PATISANDHI_N = C.PATISANDHI_N                                      # sự kết nối tái sinh
PAVATTI = "đời sống"                                               # pavatti (= 2-01)
VITTH = "nên được trình bày chi tiết"                              # vitthāretabbā (= 2-01)
ALL_MB = f"tất cả các {MB}"
VARA_N = {w: low(S.SECTION[w]) for w in C.VARA}
NUMV = lambda n: S.NUMW[n]                                         # noqa: E731
NOTE_27 = {   # inner -> Vietnamese inner
    "sabbepi mahābhūtā kātabbā": f"{ALL_MB} cũng {KATABBA}",
    "sabbe mahābhūtā kātabbā": f"{ALL_MB} {KATABBA}",
    "tisso pañhā kātabbā": f"ba {PANHA} {KATABBA}",
    "terasa pañhā": f"{NUMV('terasa')} {PANHA}",                    # lower case as the Pāli (1-03 «(Satta pañhā)»)
    "sabbe mahābhūtā vitthāretabbā, arūpe parittamūlake tisso pañhā":
        f"{ALL_MB} {VITTH}, {A.ARUPE}, trong chuỗi khởi đầu bằng {S.CAT_NOUN.format(a=P_V)} có ba {PANHA}",
    "vitthāretabbaṃ": VITTH,
    "evaṃ gaṇetabbaṃ": C.VERB_EVAM["gaṇetabbaṃ"],
    "Sahajātavāropi paṭiccavārasadiso.": f"{S.SECTION['Sahajātavāro']} cũng giống như {VARA_N['Paṭiccavāro']}.",
    "Nissayavāro paccayavārasadiso.": f"{S.SECTION['Nissayavāro']} giống như {VARA_N['Paccayavāro']}.",
    "Sampayuttavāro saṃsaṭṭhavārasadiso": f"{S.SECTION['Sampayuttavāro']} giống như {VARA_N['Saṃsaṭṭhavāro']}",
    "paṭisandhikkhaṇe tīṇipi kātabbā": f"{S.PATISANDHI}, cả ba {C.CASES.format(n='').strip()} đều {KATABBA}",
    "avasesā cha pañhā hetupaccayasadisā satta kātabbā":
        f"sáu {PANHA} còn lại giống như {S.cond_name('hetu')}, {C.CASES.format(n='bảy')} {KATABBA}",
    "paṭisandhi natthi, sattarasa pañhā paripuṇṇā":
        f"không có {PATISANDHI_N}, {NUMV('sattarasa')} {PANHA} {PARIPUNNA}",
    "paṭiccavārasadisaṃ. Pañca": f"giống như {VARA_N['Paṭiccavāro']}. {C.CASES.format(n='Năm')}",
    "paṭiccavārasadisā dvādasa pañhā": f"{NUMV('dvādasa')} {PANHA} giống như {VARA_N['Paṭiccavāro']}",
    "paripuṇṇaṃ, vipākoti niddisitabbaṃ cittasamuṭṭhānaṃ rūpaṃ vipākoti na kātabbaṃ":
        f"{PARIPUNNA}, nên được chỉ rõ là {VIPAKA[3:]}, {S.CITTASAMUTTHANA} không nên được làm thành {VIPAKA[3:]}",
    "paṭisandhivipākopi natthi": f"cũng không có {VIPAKA[3:]} lúc kết nối tái sinh",
    "paṭisandhi natthi": f"không có {PATISANDHI_N}",
    "vipākopi paṭisandhipi natthi": f"không có cả {VIPAKA[3:]} lẫn {PATISANDHI_N}",
    "pavattipaṭisandhi kātabbā": f"{PAVATTI} và {PATISANDHI_N} {KATABBA}",
    "tisso pañhā, pavattipaṭisandhi kātabbā": f"ba {PANHA}, {PAVATTI} và {PATISANDHI_N} {KATABBA}",
    "pavattimeva": f"chỉ có {PAVATTI}",
    "cakkaṃ kātabbaṃ": "nên làm thành vòng xoay",                                   # = B «Cakkaṃ kātabbaṃ.»
    "cakkaṃ kātabbaṃ kusalattikasadisaṃ":
        f"nên làm thành vòng xoay giống như {low(S.translate_heading_text('Kusalattikaṃ'))}",
}
assert B.NOTE_X["Cakkaṃ kātabbaṃ."] == "Nên làm thành vòng xoay."
_nk = next(k for k in NOTE_27 if "vipākoti" in k)
NOTE_27[_nk.replace("na kātabbaṃ", "nakātabbaṃ")] = NOTE_27[_nk]          # A.normalize joins «na kātabbaṃ»
S.NUMW.setdefault("pannarasa", "mười lăm")                         # (coordinator: pannarasa «mười lăm»)
_note_inner_prev = A.note_inner


def note_inner(t):
    if t.strip() in NOTE_27:
        return NOTE_27[t.strip()]
    return _note_inner_prev(t)


A.note_inner = note_inner
_note_b_prev = B.note_b


def note_b(t):
    if t[1:-1].strip() in NOTE_27:
        return f"({NOTE_27[t[1:-1].strip()]})"
    return _note_b_prev(t)


B.note_b = note_b
_note03_prev = M3.note03


def note03(t):
    m = re.fullmatch(r"\((?P<i>.*)\)(?P<d>\.?)", t.strip())
    if m and m["i"] in NOTE_27:
        return f"({NOTE_27[m['i']]}){m['d']}"
    return _note03_prev(t)


M3.note03 = note03

# ================================================================ count lines: runs of conditions sharing one count
SABBATTHA_N = A.SABBATTHA_EKAM.replace(" một", " {n}")


def _case(k, neg):
    return S.count_loc(k, "ekaṃ", neg).rsplit(" có ", 1)[0][len("trường hợp "):]


def _join_run(run):
    """[(name, after_ellipsis)] -> «a, b… c và d» (a «…» of the source stays where it is)"""
    out = ""
    for j, (nm, ell) in enumerate(run):
        if j:
            out += "… " if ell else (" và " if j == len(run) - 1 else ", ")
        out += nm
    return out


def run_count_line(text):
    """= build_2-02_vi.run_count_line (4-10 «trường hợp a, b và c có N»), plus a run cut by «…pe…»
    («anantare samanantare sahajāte…pe… vigate avigate ekaṃ»)"""
    toks = re.findall(r"…pe…|…|\([^)]*\)|[,;.]|[^\s,;.…()]+", text)
    items, i = [], 0
    while i < len(toks):
        t = toks[i]
        if S.ABL_RE.fullmatch(low(t)):
            items.append(("A", S.parse_abl(t)))
        elif A._loc(t):
            run, ell = [], False
            while i < len(toks):
                if A._loc(toks[i]):
                    run.append((_case(*A._loc(toks[i])), ell))
                    ell = False
                    i += 1
                elif toks[i] in ("…pe…", "…") and i + 1 < len(toks) and A._loc(toks[i + 1]) and run:
                    ell = True
                    i += 1
                else:
                    break
            if i < len(toks) and toks[i] in A.NUM:
                items.append(("C", f"trường hợp {_join_run(run)} có {S.NUMW[toks[i]]}"))
            else:
                raise ValueError(f"condition run without a count: {text!r}")
        elif t in ("…pe…", "…"):
            items.append(("E", "…"))
        elif t in ",;.":
            items.append(("P", t))
        elif t.startswith("("):
            items.append(("N", note03(t)))
        else:
            raise ValueError(f"unknown count token {t!r} in {text!r}")
        i += 1
    out, prev = "", None
    for typ, val in items:
        if typ in "AC":
            if prev and prev[0] in "AC":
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


_count_b_prev = M3.count_line_b


def count_line_b(text):
    try:
        return _count_b_prev(text)
    except (ValueError, KeyError):
        return run_count_line(normalize(text).strip())


M3.count_line_b = count_line_b

# ================================================================ Paṭicca-family frames with condition chains (= 2-03)
CHAIN_TOK = re.compile(r"…pe…|…|\([^()]*\)|,|\s+|[^\s…(),]+")


def chain_any(text):
    toks = CHAIN_TOK.findall(text.strip())
    assert "".join(toks) == text.strip(), text
    out, prev = [], None
    for t in toks:
        if t.isspace():
            out.append(t)
            continue
        if t in ("…", "…pe…"):
            out.append("…")
            kind = "E"
        elif t == ",":
            out.append(",")
            kind = "P"
        elif t.startswith("("):
            out.append(note03(t))
            kind = "N"
        elif t in S.NUMW:
            out.append(C.CASES.format(n=S.NUMW[t]))
            kind = "K"
        elif S.ABL_RE.fullmatch(t):
            if prev == "A" and out and out[-1] == " ":
                out[-1] = ", "
            out.append(S.parse_abl(t))
            kind = "A"
        else:
            raise ValueError(f"not a chain token: {t!r} in {text!r}")
        prev = kind
    return "".join(out)


HEAD_RE = re.compile(r"(?P<a>\S+(?: \S+ñca)?) dhammaṃ (?P<r>\S+) (?P<b>\S+(?: ca \S+ ca)?) (?:dhammo|dhammā) "
                     r"(?:uppajjati|uppajjanti) (?P<c>(?:na|no)?\S+paccayā(?:[^–]*))")
VARA_PALI = {k: v["pali"] for k, v in C.VARA.items()}


def chain_line(nt, name):
    dot = "." if nt.endswith(".") else ""
    m = HEAD_RE.fullmatch(nt[:-1] if dot else nt)
    if not m or not re.fullmatch(VARA_PALI[name], m["r"]):
        return None
    with C.vara(name):
        out = S.FRAME.format(a=C._acc(m["a"]), b=C._nom(m["b"]), c=chain_any(m["c"]))
    return out + ("" if out.endswith("…") else dot)


MID_CHAIN = re.compile(r"(?P<d>.+?)(?P<sep>…pe… |… |, | )(?P<c>(?:na|no)?[a-zāīū]+paccayā"
                       r"(?:(?:…(?:pe…)? |, | )(?:na|no)?[a-zāīū]+paccayā)*)")


LAST_CHAIN = re.compile(r"(?P<d>.+?) (?P<n>\([^()]*\)), (?P<c>(?:na|no)?[a-zāīū]+paccayā.*)")


def dist_run(d, name):
    d = d.strip()
    m = re.fullmatch(r"(?P<b>.*?)\s*(?P<n>\([^()]*\))(?P<p>,?)", d)       # a note at the end of the run
    if m:
        me = re.fullmatch(r"(?P<c>.*?)\s*(?P<e>…pe…|…)?", m["b"])
        core = dist_run(me["c"], name) if me["c"].strip() else ""
        return core + ("…" if me["e"] else "") + " " + note03(m["n"]) + m["p"]
    with C.vara(name):
        out = C.fallback_core(C.to_paticca(d, name))
    return low(out[:1]) + out[1:]


def multi_dash(nt, name):
    """«A dhammaṃ <rel> B dhammo uppajjati Xpaccayā[… Ypaccayā] – <dist>[… Zpaccayā – <dist> …]»"""
    dot = "." if nt.endswith(".") else ""
    num = ""
    mm = re.fullmatch(r"(?P<h>.*?) ?(?P<n>\(\d+\))", nt)
    if mm:
        nt, num, dot = mm["h"], " " + mm["n"], ""
        if nt.endswith("."):
            nt, dot = nt[:-1], "."
    parts = (nt[:-1] if (dot and nt.endswith(".")) else nt).split(" – ")
    if len(parts) < 2:
        return None
    m = HEAD_RE.fullmatch(parts[0])
    if not m or not re.fullmatch(VARA_PALI[name], m["r"]):
        return None
    with C.vara(name):
        out = S.FRAME.format(a=C._acc(m["a"]), b=C._nom(m["b"]), c=chain_any(m["c"]))
    for p in parts[1:]:
        mm = MID_CHAIN.fullmatch(p) if p is not parts[-1] else None
        if mm:
            sep = {"…pe… ": "… ", "… ": "… ", ", ": ", ", " ": " "}[mm["sep"]]
            out += " – " + dist_run(mm["d"], name) + sep + chain_any(mm["c"])
        elif p is parts[-1] and LAST_CHAIN.fullmatch(p):          # «<dist> (note), Xpaccayā (note), Y…pe… Z»
            mm = LAST_CHAIN.fullmatch(p)
            out += " – " + dist_run(mm["d"], name) + " " + note03(mm["n"]) + ", " + chain_any(mm["c"])
        elif p is parts[-1]:
            tail = ""
            if p.endswith("…pe…"):
                p, tail = p[:-len("…pe…")], "…"
            out += " – " + dist_run(p, name) + tail
        else:
            return None
    if not out.endswith("…"):
        out += dot
    return out + num


_translate_vara_03 = M3.translate_vara


def translate_vara(t, name):
    nt = M3.split_dhammadhamma(normalize(t))
    if nt in EXACT_27:
        return EXACT_27[nt]
    try:
        return _translate_vara_03(t, name)
    except (ValueError, KeyError) as e:
        err = e
    for fn in (chain_line, multi_dash):
        try:
            r = fn(A.normalize(nt), name)
        except (ValueError, KeyError, AssertionError):
            r = None
        if r:
            return r
    try:
        return run_count_line(A.normalize(nt).strip())
    except (ValueError, KeyError):
        pass
    raise err


M3.translate_vara = translate_vara

# ================================================================ headings and exact lines
TIKA_HEAD = S.translate_heading_text("Parittattikaṃ")
EXACT_27 = {
    "(Sahajātavāropi paṭiccavārasadiso.)": f"({NOTE_27['Sahajātavāropi paṭiccavārasadiso.']})",
    "(Nissayavāro paccayavārasadiso.)": f"({NOTE_27['Nissayavāro paccayavārasadiso.']})",
    "(Sampayuttavāro saṃsaṭṭhavārasadiso).": f"({NOTE_27['Sampayuttavāro saṃsaṭṭhavārasadiso']}).",
}
with C.vara("Paccayavāro"):   # ^7-13-29: the distribution cut down to «appamāṇe…» (noun left out; «những gì», reported)
    EXACT_27["Appamāṇaṃ dhammaṃ paccayā appamāṇo dhammo uppajjati hetupaccayā – appamāṇe… tīṇi."] = (
        S.FRAME.format(a=C._acc("appamāṇaṃ"), b=C._nom("appamāṇo"), c=S.parse_abl("hetupaccayā"))
        + f" – những gì {AP_V}… {A.TINI}.")
M3.EXACT_03.update({
    "Parittattikaṃ niṭṭhitaṃ.": f"{TIKA_HEAD} {S.NITTHITA}.",
})


# ================================================================ line driver (= 1-03 driver)
AND_AND = [(re.compile(f"{q} và {v} và (?!cho )"), f"{q} và {v} cùng với ")
           for q in (VIPAKA, KUSALA) for v in MEM.values()]


def no_double_and(s):
    """«các khối là quả của nghiệp và rộng lớn và các yếu tố cơ bản» -> «… rộng lớn cùng với các yếu tố cơ bản»
    (= 2-01 join_vt: no reader takes what follows for part of the member); a dative run «… và cho …» stays"""
    for rx, b in AND_AND:
        s = rx.sub(b, s)
    return s


def build(lines, debug=False):
    out, errs = M3.build(lines, debug)
    return [no_double_and(x) for x in out], errs


# ================================================================ checks
CROSS_BOOK = [(x, 1) for x in PI1_MATRIX] + [("đời sống", 6), ("bậc thánh", 1), ("không có gốc rễ", 1)]


def check_cross_book():
    texts = {b: "\n".join(p.read_text(encoding="utf-8") for p in sorted(S.RAILS_DIR[b].glob("*.md")))
             for b in {b for _, b in CROSS_BOOK}}
    missing = [(s, b) for s, b in CROSS_BOOK if s not in texts[b]]
    for s, b in missing:
        print(f"CROSS-BOOK MISSING in pi-{b}: {s}")
    assert not missing
    print(f"2-07 cross-book asserts: {len(CROSS_BOOK)} strings found")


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
        print(f"MODEL DIFF line {i}:\n  {name}: {a}\n  2-07: {b}")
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
        if "--show" in sys.argv:                       # --show a-b: print Pāli / Vietnamese of lines a … b
            a, b = map(int, sys.argv[sys.argv.index("--show") + 1].split("-"))
            for n in range(a, b + 1):
                if pali[n - 1].strip():
                    print(f"[{n}] P: {pali[n - 1]}\n     V: {out_lines[n - 1]}")
        return
    S.check_cross_book()
    A.check_cross_book()
    C.check_cross_book()
    B.check_cross_book_b()
    M5.check_cross_book()
    check_cross_book()
    out_lines = [unicodedata.normalize("NFC", x) for x in out_lines]
    text = "\n".join(out_lines)
    assert len(out_lines) == len(pali)
    assert all(bool(a.strip()) == bool(b.strip()) for a, b in zip(pali, out_lines))
    diff = check_models(pali, out_lines)
    probs = S.check_lines(pali, text, "2-07")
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
