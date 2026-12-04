# -*- coding: utf-8 -*-
"""pi-7 Vietnamese zero-shot, chapter 2-06-sekkhattika (Sekkhattikaṃ, whole chapter).

Every repeated frame comes from the frame setters (imported, extended in memory only; no other file is edited):
    family A  build_1-01A_vi   Paṭiccavāra frames, distribution phrases, Saṅkhyāvāra count lines, notes
    family C  build_1-01C_vi   vāra frames (sahajāta / paccaya / nissaya / saṃsaṭṭha / sampayutta), notes
    family B  build_1-01B_vi   Pañhāvāra frame «A làm điều kiện bằng điều kiện X cho B», LEX, prose clauses
    1-03/1-05 build_1-03_vi / build_1-05_vi   the line driver of a later triplet chapter (A + C + B), reused as it is
    2-02      build_2-02_vi.run_count_line logic (runs of conditions sharing a count; copied, = 4-10)
What is new here: the three members of the sekkha triplet (pi-1 matrix ^1-M1-11; a-stem forms) and the phrases
built on them, plus the notes this chapter has and 1-01 … 2-02 have not (all in notes-2-06.md).

    python -I -X utf8 -B build_2-06_vi.py           writes AI_translation/vietnamese/…/2-06-sekkhattika.md
    python -I -X utf8 -B build_2-06_vi.py --debug   prints the lines no rule covers (writes nothing)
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

NAME = "2-06-sekkhattika.md"
PALI = S.PALI_DIR / NAME
OUT = S.OUT_DIR / NAME
K, MB, VAT = S.KHANDHA, S.MAHABHUTA, S.VATTHU
MODELS = ["1-01-kusalattika.md", "1-02-vedanattika.md", "1-03-vipakattika.md", "1-04-upadinnattika.md",
          "1-05-sankilitthattika.md", "2-01-vitakkattika.md", "2-02-pitittika.md"]

# ================================================================ the sekkha triplet (pi-1 matrix ^1-M1-11)
MEM = {   # category key -> pi-1 matrix wording after «Các hiện tượng »
    "sekkha": "thuộc về người còn đang tu học",
    "asekkha": "thuộc về người đã hoàn tất tu học",
    "nevasekkhanāsekkha": "không thuộc về người còn đang tu học cũng không thuộc về người đã hoàn tất tu học",
}
PI1_MATRIX = [f"(a) Các hiện tượng {MEM['sekkha']}.", f"(b) Các hiện tượng {MEM['asekkha']}.",
              f"(c) Các hiện tượng {MEM['nevasekkhanāsekkha']} ["]
STEM = {k: k[:-1] for k in MEM}                            # sekkh / asekkh / nevasekkhanāsekkh
SK_V, ASK_V, NSK_V = MEM.values()
PERSON = {"sekkha": "người còn đang tu học", "asekkha": "người đã hoàn tất tu học"}   # pi-1 (the member's person)
AHETUKA = M5.AHETUKA                                      # «không có gốc rễ»
VIPAKA_C = M5.VIPAKA_C                                    # «là quả của nghiệp, {c}» (member with «cũng»; = 1-05)
VIPAKA_AND = "là quả của nghiệp và {c}"                   # 1-02 form (members without a conjunction)
ADHIPATI = "yếu tố chủ đạo {v}"                           # X adhipati / Xādhipati (= B, 1-03 «yếu tố chủ đạo …»)
CETANA = A.CETANA                                         # «chủ ý {a}»
OF_PERSON = "{n} của {p}"                                 # sekkhaṃ phalaṃ … (= B «sekkhāya phalasamāpattiyā»)
assert B.LEX["sekkhāya phalasamāpattiyā"][1] == OF_PERSON.format(n=B.PHALASAMAPATTI, p=PERSON["sekkha"])


def vipaka_of(v):
    return (VIPAKA_C if " cũng " in v else VIPAKA_AND).format(c=v)


S.CAT.update(MEM)
for _k, _st in STEM.items():
    _v = MEM[_k]
    S.ACC[_st + "aṃ"] = _k
    S.ACC[_st + "añca"] = _k
    S.NOM[_st + "o"] = _k
    A.X_ADJ[_st + "aṃ"] = _v                               # «một khối thuộc về người còn đang tu học»
    A.X_ADJ[_st + "e"] = _v                                # «các khối …»
    A.X_ADJ[f"ahetukaṃ {_st}aṃ"] = f"{AHETUKA}, {_v}"      # = 1-03 / 1-05 «không có gốc rễ, …»
    A.X_ADJ[f"vipākaṃ {_st}aṃ"] = vipaka_of(_v)
    A.X_ADJ[f"vipāke {_st}e"] = VIPAKA_C.format(c=_v)     # comma form: followed by «… và các yếu tố cơ bản» (^7-12-4)
    A.Y_NP[f"{_st}ā khandhā"] = f"các {K} {_v}"
    A.Y_NP[f"ahetukā {_st}ā khandhā"] = f"các {K} {AHETUKA}, {_v}"
    A.Y_NP[f"{_st}ā cetanā"] = CETANA.format(a=_v)
    A.Y_NP[f"{_st}o adhipati"] = ADHIPATI.format(v=_v)

# numbers of these counts
for _n in ("dasa", "dvādasa", "terasa", "cuddasa", "sattarasa"):
    A.NUM.add(_n)
B.NUM.update({n: S.NUMW[n] for n in ("cuddasa", "dvādasa", "terasa", "dasa", "sattarasa")})

# ================================================================ slips (rendered as meant; listed in the notes)
SLIPS = [
    ("magga" + "paccaya… sampayutta", "maggapaccayā… sampayutta"),             # ^7-12-5 «-paccaya» for -paccayā
    ("aññamaññapaccaya… nissayapaccayā … upanissaya", "aññamaññapaccayā… nissayapaccayā… upanissaya"),   # ^7-12-22
    ("upanissayapaccayena paccaya – ārammaṇūpanissayo", "upanissayapaccayena paccayo – ārammaṇūpanissayo"),  # ^7-12-53
    ("cittasamuṭṭhānaṃ rūpaṃ.(2)", "cittasamuṭṭhānaṃ rūpaṃ. (2)"),             # ^7-12-11 spacing
    ("paṭisandhi natthi )", "paṭisandhi natthi)"),                            # ^7-12-12 spacing
    ("(sekkhamūlake tīṇi )", "(sekkhamūlake tīṇi)"),                          # ^7-12-62 spacing
    ("dve khandhe …pe… kammapaccayā", "dve khandhe…pe… kammapaccayā"),         # ^7-12-4 spacing
    ("paṭisandhikkhaṇe …pe… khandhe", "paṭisandhikkhaṇe…pe… khandhe"),         # ^7-12-3 spacing
    ("kilese paccavekkhanti vikkhambhite", "kilese paccavekkhanti, vikkhambhite"),   # ^7-12-44 comma missing
    ("Sekkhā phalasamāpattiyā kāyikassa", "Sekkhā phalasamāpatti kāyikassa"),  # ^7-12-53 -iyā for the subject -i
]                                                                               # (= the parallel ^7-12-54)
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
    B.nom(f"{_st}ādhipati", ADHIPATI.format(v=_v), True)
    B.nom(f"{_st}ā cetanā", CETANA.format(a=_v), True)
    B.nom(f"purimā purimā {_st}ā khandhā", f"các {K} {_v} trước, trước nữa")
    B.dat(f"pacchimānaṃ pacchimānaṃ {_st}ānaṃ khandhānaṃ", f"các {K} {_v} sau, sau nữa")
    B.nom(f"pacchājātā {_st}ā khandhā", f"các {K} {_v} sinh ra sau")
    B.nom(f"{_st}ā khandhā ca mahābhūtā ca", f"các {K} {_v} và các {MB}")
    B.nom(f"{_st}o eko khandho ca vatthu ca", f"một {K} {_v} và {VAT}", True)
    B.nom(f"{_st}ā khandhā ca kabaḷīkāro āhāro ca", f"các {K} {_v} và thức ăn trong vai trò dưỡng chất")
    B.nom(f"{_st}ā khandhā ca rūpajīvitindriyañca", f"các {K} {_v} và năng lực sống thuộc vật chất")
    B.dat(f"{_st}ānaṃ khandhānaṃ", f"các {K} {_v}")
    B.dat(f"vipākānaṃ {_st}ānaṃ khandhānaṃ", f"các {K} {vipaka_of(_v)}")
    B.nom(f"vipāko {_st}o eko khandho", f"một {K} {vipaka_of(_v)}", True)
    B.ACC[f"{_st}e khandhe"] = f"các {K} {_v}"
    B.ACC[f"vatthuṃ {_st}e khandhe"] = f"{VAT}, các {K} {_v}"
    B.SAMANGI_C[_k] = _v
for _a in MEM:
    for _b in MEM:
        if _a != _b:
            B.nom(f"{STEM[_a]}o ca {STEM[_b]}o ca dhammā", S.cats_vi([_a, _b]))
            B.dat(f"{STEM[_a]}assa ca {STEM[_b]}assa ca dhammassa", S.cats_vi([_a, _b]))
# fruits of the two persons (pi-1 sekkha / asekkha «người còn đang / đã hoàn tất tu học»; = B sekkhāya phalasamāpattiyā)
for _k in ("sekkha", "asekkha"):
    _st, _p = STEM[_k], PERSON[_k]
    B.nom(f"{_st}aṃ phalaṃ", OF_PERSON.format(n=B.PHALA, p=_p), True)
    B.dat(f"{_st}assa phalassa", OF_PERSON.format(n=B.PHALA, p=_p))
    B.ACC[f"{_st}aṃ phalaṃ"] = OF_PERSON.format(n=B.PHALA, p=_p)
    B.dat(f"{_st}āya phalasamāpattiyā", OF_PERSON.format(n=B.PHALASAMAPATTI, p=_p))
    B.nom(f"{_st}ā phalasamāpatti", OF_PERSON.format(n=B.PHALASAMAPATTI, p=_p), True)
# qualities of the third member (= 1-04 / 2-05 «niềm tin <member>»)
_nst = STEM["nevasekkhanāsekkha"]
for _q in ("saddh", "paññ"):
    if _q in B.QUALITIES:
        B.nom(f"{_nst}ā {_q}ā", f"{B.QUALITIES[_q]} {NSK_V}", True)
        B.dat(f"{_nst}āya {_q}āya", f"{B.QUALITIES[_q]} {NSK_V}")
for _q in ("saddhaṃ", "sīlaṃ"):
    B.ACC[f"{_nst}aṃ {_q}"] = f"{B.ACC[_q]} {NSK_V}"
for _m in ("bāhiraṃ", "āhārasamuṭṭhānaṃ", "utusamuṭṭhānaṃ", "asaññasattānaṃ"):
    B.nom(_m, A.MOD[_m], True)                            # «bāhiraṃ… asaññasattānaṃ…pe…» (noun cut off; = 1-03 dist_sub)
B.LEX_KEYS[:] = sorted(B.LEX, key=len, reverse=True)
UPPADETI = M5.UPPADETI                                    # «làm phát sinh »
OBJ_CUT = {   # objects whose verb the source cuts with «…pe…» («sīlaṃ…pe… uposathakammaṃ…pe…»): the noun alone
    "uposathakammaṃ": "việc thực hành ngày trai giới",     # B «uposathakammaṃ karoti» «thực hành ngày trai giới»
    "vipassanaṃ": B.VERBS["vipassanaṃ uppādeti"][len(UPPADETI):],
    "abhiññaṃ": B.VERBS["abhiññaṃ uppādeti"][len(UPPADETI):],
    "samāpattiṃ": B.VERBS["samāpattiṃ uppādeti"][len(UPPADETI):],
}
for _o, _ov in OBJ_CUT.items():
    B.ACC.setdefault(_o, _ov)
B.CLAUSE_RE[:0] = [
    (r"(?P<x>.+) aniccato…pe… vipass(?:ati|anti)", B.SEE_ANICCA.split(", ")[0] + "…"),   # «X aniccato…pe… vipassanti»
    (r"(?P<x>.+) garuṃ katvā assādeti", "lấy {x} làm điều trân trọng mà thỏa thích"),   # (B «… assādeti abhinandati»)
]
_clause_prev = B.clause


def clause(c):
    try:
        return _clause_prev(c)
    except (KeyError, ValueError) as e:
        err = e
    parts = re.split(r"…pe… ", c.strip())                 # objects / clauses cut by «…pe…»
    if len(parts) > 1:
        try:
            return "… ".join(_clause_prev(p) for p in parts)
        except (KeyError, ValueError):
            pass
    raise err


B.clause = clause

# ================================================================ notes new in this chapter
SEC = S.SECTION
PANHA = A.PANHA                                           # «câu hỏi»
KATABBA = C.KATABBA                                       # «nên được làm»
PARIPUNNA = C.PARIPUNNA                                   # «đầy đủ»
CASES = C.CASES                                           # «{n} trường hợp»
NO_PATISANDHI = f"không có {C.PATISANDHI_N}"              # paṭisandhi natthi
SADISA = "giống như {y}"                                  # Ysadisa (S.SADISA_ONLY)
assert low(S.SADISA_ONLY.format(y="X")[1:-2]) == SADISA.format(y="X")
TIKA_KUSALA = low(S.translate_heading_text("Kusalattikaṃ"))   # «bộ ba về thiện»
IN_PATICCA = C.in_vara("paṭiccavāre")                     # «trong mục về sự tùy thuộc»
PATICCA_V = low(SEC["Paṭiccavāro"])
NOTE_06 = {   # inner text of «( … )» -> Vietnamese inner text
    "paṭisandhi natthi": NO_PATISANDHI,
    "paripuṇṇaṃ, paṭisandhi natthi": f"{PARIPUNNA}, {NO_PATISANDHI}",
    "paripuṇṇaṃ": PARIPUNNA,
    "tīṇi": CASES.format(n=S.NUMW["tīṇi"]),
    "satta": CASES.format(n=S.NUMW["satta"]),
    "evaṃ gaṇetabbaṃ": C.VERB_EVAM["gaṇetabbaṃ"],
    "paṭiccavārasadisaṃ": SADISA.format(y=PATICCA_V),
    "sabbe mahābhūtā kātabbā": f"tất cả các {MB} đều {KATABBA}",           # (2-05 «sabbepi …» the same)
    "tīṇi, paripuṇṇaṃ": f"{CASES.format(n=S.NUMW['tīṇi'])}, {PARIPUNNA}",
    "paripuṇṇaṃ, paṭisandhipi mahābhūtāpi sabbe":
        f"{PARIPUNNA}, cả {C.PATISANDHI_N} lẫn tất cả các {MB}",            # sabbe agrees with mahābhūtā
    "kusalattikasadisā": SADISA.format(y=TIKA_KUSALA),
    "paripuṇṇaṃ, ekaṃ": f"{PARIPUNNA}, {CASES.format(n=S.NUMW['ekaṃ'])}",
    "dve kātabbā": f"{CASES.format(n=S.NUMW['dve'])} {KATABBA}",            # (2-05 «dve kātabbā dassitanayena»)
    "anantarasadisaṃ, aṭṭha pañhā": f"{SADISA.format(y=S.cond_name('anantara'))}, tám {PANHA}",
}
SEKKHA_REF = f"phần về những gì {SK_V}"                    # sekkha- as a reference (2-04 / 4-10 «phần về …»)
NOTE_06.update({
    "sekkhasadisā": SADISA.format(y=SEKKHA_REF),
    "sekkhasadisaṃ": SADISA.format(y=SEKKHA_REF),
    "dve pañhā kātabbā, sekkhasadisā": f"hai {PANHA} {KATABBA}, {SADISA.format(y=SEKKHA_REF)}",
    # Xmūlake N (2-02 «sukhamūle tīṇi»; A «Trong chuỗi khởi đầu bằng …»)
    "sekkhamūlake tīṇi": f"trong chuỗi khởi đầu bằng {S.CAT_NOUN.format(a=SK_V)} có {CASES.format(n='ba')}",
    "asekkhamūlake tīṇi": f"trong chuỗi khởi đầu bằng {S.CAT_NOUN.format(a=ASK_V)} có {CASES.format(n='ba')}",
    "nevasekkhanāsekkhamūlake tīṇi":
        f"trong chuỗi khởi đầu bằng {S.CAT_NOUN.format(a=NSK_V)} có {CASES.format(n='ba')}",
    # Xghaṭanesu N (B «Các kết hợp với …»)
    "sekkhaghaṭanesu tīṇi": f"trong {low(B.GHAT_H)} với {S.CAT_NOUN.format(a=SK_V)} có {CASES.format(n='ba')}",
})
VARA_SADISA = re.compile(r"(?P<x>\S+vāro) (?P<y>\S+vāra)sadiso(?P<d>\.?)")   # (Xvāro Yvārasadiso.)


def note_inner_06(t):
    t = t.strip()
    if t in NOTE_06:
        return NOTE_06[t]
    m = VARA_SADISA.fullmatch(t)
    y = cap(m["y"][:-1]) + "o" if m else None              # paṭiccavāra- -> Paṭiccavāro
    if m and m["x"] in SEC and y in SEC:
        return f"{SEC[m['x']]} {SADISA.format(y=low(SEC[y]))}{m['d']}"
    raise KeyError(t)


_note_inner_prev = A.note_inner


def note_inner(t):
    try:
        return note_inner_06(t)
    except KeyError:
        pass
    return _note_inner_prev(t)


A.note_inner = note_inner
_note_b_prev = B.note_b


def note_b(t):
    try:
        return "(" + note_inner_06(t[1:-1]) + ")"
    except KeyError:
        return _note_b_prev(t)


B.note_b = note_b

# ================================================================ count lines: runs of conditions sharing a count (4-10 / 2-02 frame)
SABBATTHA_N = A.SABBATTHA_EKAM.replace(" một", " {n}")   # sabbattha N «ở mọi chỗ đều có N» (A / C)
_count_A = A.translate_count_line


def _case(k, neg):
    return S.count_loc(k, "ekaṃ", neg).rsplit(" có ", 1)[0][len("trường hợp "):]


def count_runs(text):
    """«sahajāte aññamaññe nissaye pañca» = «trường hợp điều kiện cùng sinh, điều kiện lẫn nhau và điều kiện nương
    tựa có năm» (= 4-10 / 2-02 run_count_line)"""
    toks = re.findall(r"…pe…|…|\([^)]*\)|[,;.]|[^\s,;.…()]+", A.normalize(text))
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
            elif i + 1 < len(toks) and toks[i] == "sabbattha" and toks[i + 1] in A.NUM:
                items.append(("C", f"trường hợp {join_and(run)}, {SABBATTHA_N.format(n=S.NUMW[toks[i + 1]])}"))
                i += 1
            else:
                raise ValueError(f"condition run without a count: {text!r}")
        elif t in ("…pe…", "…"):
            items.append(("E", "…"))
        elif t in ",;.":
            items.append(("P", t))
        elif t.startswith("("):
            items.append(("N", f"({A.note_inner(t[1:-1])})"))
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


def count_line_a(text):
    try:
        return _count_A(text)
    except ValueError:
        return count_runs(text)


A.translate_count_line = count_line_a
_count_B = B.count_line


def count_line_b(text):
    try:
        return _count_B(text)
    except ValueError:
        return " ".join(count_runs(x) for x in B.split_sents(B.norm(text).strip()))


B.count_line = count_line_b

# ================================================================ Paṭicca … Saṃsaṭṭha lines no single rule covers
# Each recipe cuts the (normalised) Pāli line into pieces, each with its own kind; the pieces + Pāli separators
# must rebuild the line exactly (asserted), every piece goes through the setters' parsers, only the joins are here.
NSK_NOUN = S.CAT_NOUN.format(a=NSK_V)
GHATANA = low(B.GHAT_H)                                   # ghaṭanā «các kết hợp»
NOTE_06.update({
    # ^7-12-10 «(ekaṃ, paripuṇṇaṃ, sekkhañca, nevasekkhanāsekkhañca, ghaṭanā paripuṇṇā, dvepi kātabbā. Nava)»
    "ekaṃ, paripuṇṇaṃ, sekkhañca, nevasekkhanāsekkhañca, ghaṭanā paripuṇṇā, dvepi kātabbā. Nava":
        (f"{CASES.format(n=S.NUMW['ekaṃ'])}, {PARIPUNNA}, {S.cats_vi(['sekkha', 'nevasekkhanāsekkha'])}, "
         f"{GHATANA} {PARIPUNNA}, cả hai đều {KATABBA}. {cap(CASES.format(n=S.NUMW['nava']))}"),
})
RECIPES = {   # line start -> [(kind, Pāli piece, Pāli separator after it, Vietnamese separator after it)]
    "Nevasekkhanāsekkhaṃ dhammaṃ paṭicca nevasekkhanāsekkho dhammo uppajjati āsevanapaccayā – nevasekkhanāsekkhaṃ ekaṃ": [
        ("FD", "Nevasekkhanāsekkhaṃ dhammaṃ paṭicca nevasekkhanāsekkho dhammo uppajjati āsevanapaccayā – "
               "nevasekkhanāsekkhaṃ ekaṃ khandhaṃ paṭicca tayo khandhā…pe… dve khandhe…pe…", " ", " "),
        ("CH", "kammapaccayā, vipākapaccayā", " – ", " – "),
        ("D", "vipākaṃ sekkhaṃ ekaṃ khandhaṃ paṭicca tayo khandhā…pe… dve khandhe…pe…", " ", " "),
        ("N", "(tīṇi, paripuṇṇaṃ)", ".", "."),
    ],
    "Nevasekkhanāsekkhaṃ dhammaṃ paṭicca nevasekkhanāsekkho dhammo uppajjati naadhipatipaccayā… (paripuṇṇaṃ": [
        ("F", "Nevasekkhanāsekkhaṃ dhammaṃ paṭicca nevasekkhanāsekkho dhammo uppajjati naadhipatipaccayā", "… ", "… "),
        ("N", "(paripuṇṇaṃ, paṭisandhipi mahābhūtāpi sabbe)", " ", " "),
        ("CH", "naanantarapaccayā… nasamanantarapaccayā… naaññamaññapaccayā… naupanissayapaccayā… "
               "napurejātapaccayā", "… ", "… "),
        ("NUM", "satta", " ", " "),
        ("N", "(kusalattikasadisā)", "… ", "… "),
        ("CH", "napacchājātapaccayā…pe… naāsevanapaccayā", ". ", ". "),
        ("DC", "Vipākaṃ sekkhaṃ ekaṃ khandhaṃ paṭicca tayo khandhā…pe… dve khandhe…pe…", ". ", " "),
        ("L", "(1)", "", ""),
    ],
    "Nevasekkhanāsekkhaṃ dhammaṃ paṭicca nevasekkhanāsekkho dhammo uppajjati naāsevanapaccayā… nevasekkhanāsekkhaṃ (": [
        ("F", "Nevasekkhanāsekkhaṃ dhammaṃ paṭicca nevasekkhanāsekkho dhammo uppajjati naāsevanapaccayā", "… ", "… "),
        ("ACC", "nevasekkhanāsekkhaṃ", " ", " "),
        ("N", "(ekaṃ, paripuṇṇaṃ, sekkhañca, nevasekkhanāsekkhañca, ghaṭanā paripuṇṇā, dvepi kātabbā. Nava)", " ", " "),
        ("CH", "nakammapaccayā", " – ", " – "),
        ("D", "sekkhe khandhe paṭicca sekkhā cetanā", ".", "."),
    ],
    "Nevasekkhanāsekkhaṃ dhammaṃ paccayā nevasekkhanāsekkho dhammo uppajjati hetupaccayā (paripuṇṇaṃ),": [
        ("F", "Nevasekkhanāsekkhaṃ dhammaṃ paccayā nevasekkhanāsekkho dhammo uppajjati hetupaccayā", " ", " "),
        ("N", "(paripuṇṇaṃ)", ", ", ", "),
        ("D", "mahābhūte paccayā cittasamuṭṭhānaṃ rūpaṃ kaṭattārūpaṃ upādārūpaṃ, vatthuṃ paccayā "
              "nevasekkhanāsekkhā khandhā", ". ", ". "),
        ("L", "(1)", "", ""),
    ],
    "Nevasekkhanāsekkhaṃ dhammaṃ paccayā nevasekkhanāsekkho dhammo uppajjati ārammaṇapaccayā… ekaṃ, vatthuṃ": [
        ("F", "Nevasekkhanāsekkhaṃ dhammaṃ paccayā nevasekkhanāsekkho dhammo uppajjati ārammaṇapaccayā", "… ", "… "),
        ("NUM", "ekaṃ", ", ", ", "),
        ("D", "vatthuṃ paccayā nevasekkhanāsekkhā khandhā, cakkhāyatanaṃ paccayā cakkhuviññāṇaṃ…pe… kāyāyatanaṃ "
              "paccayā kāyaviññāṇaṃ, vatthuṃ paccayā nevasekkhanāsekkhā khandhā", ". ", ". "),
        ("L", "(1)", "", ""),
    ],
    "Sekkhaṃ dhammaṃ paccayā sekkho dhammo uppajjati kammapaccayā… vipākapaccayā – vipākaṃ": [
        ("FD", "Sekkhaṃ dhammaṃ paccayā sekkho dhammo uppajjati kammapaccayā… vipākapaccayā – vipākaṃ sekkhaṃ ekaṃ "
               "khandhaṃ…pe…", " ", " "),
        ("CH", "āhārapaccayā… indriyapaccayā… jhānapaccayā… maggapaccayā… sampayuttapaccayā… vippayuttapaccayā… "
               "atthipaccayā… natthipaccayā… vigatapaccayā… avigatapaccayā", ".", "."),
    ],
    "Nevasekkhanāsekkhaṃ dhammaṃ paccayā nevasekkhanāsekkho dhammo uppajjati naadhipatipaccayā (paripuṇṇaṃ) ": [
        ("F", "Nevasekkhanāsekkhaṃ dhammaṃ paccayā nevasekkhanāsekkho dhammo uppajjati naadhipatipaccayā", " ", " "),
        ("N", "(paripuṇṇaṃ)", " ", " "),
        ("D", "asaññasattānaṃ…pe… cakkhāyatanaṃ…pe… vatthuṃ paccayā nevasekkhanāsekkhā khandhā", ". ", ". "),
        ("L", "(1)", "", ""),
    ],
}
VARIANT_NSK = "{nevasekhānāsekho (sī.), nevasekkhānāsekkho (syā. ka.)}"   # ^7-12-1, after the member
VARIANT_NSK_VI = f"[{S.SPELL} (Sī.): nevasekhānāsekho, (Syā., Ka.): nevasekkhānāsekkho]"   # pi-4 two-sigla form


def _piece(kind, p, name):
    if kind in ("F", "FD"):
        out = _translate_vara_prev(p, name)
        return out[:-1] if out.endswith(".") and not out.endswith("…") else out
    if kind == "CH":                                       # «Xpaccayā, Ypaccayā» = «do điều kiện X, do điều kiện Y»
        return ", ".join(A.cond_chain(x) for x in p.split(", "))
    if kind == "N":
        return M3.note03(p)
    if kind == "NUM":
        return CASES.format(n=S.NUMW[p])
    if kind in ("D", "DC"):
        with C.vara(name):
            d = A.distribution(C.to_paticca(low(p) if kind == "DC" else p, name))
        return cap(d) if kind == "DC" else d
    if kind == "ACC":                                      # bare accusative (A fragment «Tùy thuộc vào A…»)
        return f"tùy thuộc vào {S.CAT_NOUN.format(a=S.CAT[S.ACC[p]])}"
    if kind == "L":
        return p
    raise ValueError(kind)


def recipe(t, name):
    for start, parts in RECIPES.items():
        if t.startswith(start):
            assert "".join(p + ps for _, p, ps, _ in parts) == t, f"recipe does not rebuild the line: {t[:80]!r}"
            return "".join(_piece(k, p, name) + vs for k, p, _, vs in parts)
    return None


_translate_vara_prev = M3.translate_vara


def translate_vara(t, name):
    nt = normalize(t)
    r = recipe(nt.strip(), name)
    if r is not None:
        return r
    if VARIANT_NSK in nt:                                  # translate without the variant, then put it after the member
        out = _translate_vara_prev(nt.replace(" " + VARIANT_NSK, ""), name)
        head, sep, tail = out.partition(" mà ")
        assert tail.startswith(NSK_NOUN)
        return head + sep + NSK_NOUN + " " + VARIANT_NSK_VI + tail[len(NSK_NOUN):]
    return _translate_vara_prev(t, name)


M3.translate_vara = translate_vara

# ================================================================ Pañhāvāro lines no single rule covers
PANHA_EXACT = {}
_SS = "Sekkho dhammo sekkhassa dhammassa sahajātapaccayena paccayo"
PANHA_EXACT[
    _SS + "…pe… (paṭiccavāre sahajātasadisaṃ, nava pañhā) aññamaññapaccayena paccayo (paṭiccavāre "
    "aññamaññasadisaṃ, tīṇi. Nissayapaccaye kusalattike nissayapaccayasadisaṃ, terasa pañhā)."] = (
    f"{cap(B.gives(low(_SS)))}… ({SADISA.format(y=S.cond_name('sahajāta'))} {IN_PATICCA}, chín {PANHA}) "
    f"{B.VERB_GIVES.format(x=B.COND['aññamañña'])} ({SADISA.format(y=S.cond_name('aññamañña'))} {IN_PATICCA}, "
    f"{CASES.format(n=S.NUMW['tīṇi'])}. Ở {S.cond_name('nissaya')}, {SADISA.format(y=S.cond_name('nissaya'))} "
    f"trong {TIKA_KUSALA}, mười ba {PANHA}).")
_vib_line_prev = M3.vib_line


def vib_line(text):
    t = normalize(text).strip()
    if t in PANHA_EXACT:
        return PANHA_EXACT[t]
    return _vib_line_prev(text)


M3.vib_line = vib_line

# ================================================================ headings and exact lines
TIKA_HEAD = S.translate_heading_text("Sekkhattikaṃ")
M3.EXACT_03.update({
    "Sekkhattikaṃ niṭṭhitaṃ.": f"{TIKA_HEAD} {S.NITTHITA}.",
    "Pañhāvāro.": S.SECTION["Pañhāvāro"] + ".",
})


# ================================================================ line driver (= 1-03 driver)
def build(lines, debug=False):
    return M3.build(lines, debug)


# ================================================================ checks
CROSS_BOOK = [(x, 1) for x in PI1_MATRIX]


def check_cross_book():
    texts = {b: "\n".join(p.read_text(encoding="utf-8") for p in sorted(S.RAILS_DIR[b].glob("*.md")))
             for b in {b for _, b in CROSS_BOOK}}
    missing = [(s, b) for s, b in CROSS_BOOK if s not in texts[b]]
    for s, b in missing:
        print(f"CROSS-BOOK MISSING in pi-{b}: {s}")
    assert not missing
    print(f"2-06 cross-book asserts: {len(CROSS_BOOK)} strings found")


def check_models(pali, out_lines):
    """identical Pāli lines (IDs aside) in the finished triplet chapters must have identical Vietnamese"""
    strip = lambda s: S.ID_TAIL.sub("", s)                 # noqa: E731
    model = {}
    for name in MODELS:
        pv = S.OUT_DIR / name
        if not pv.exists():
            continue
        mp = (S.PALI_DIR / name).read_text(encoding="utf-8").split("\n")
        mv = pv.read_text(encoding="utf-8").split("\n")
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
        print(f"MODEL DIFF line {i}:\n  {name}: {a}\n  2-06: {b}")
    print(f"lines identical in Pāli with finished chapters: {same}; Vietnamese differs: {len(diff)}")
    return diff


def probe(mode, items):
    """--probe v|p|b|c <Pāli> …: print one translation per string (development aid; writes nothing)"""
    import traceback
    if mode == "n":                                       # line numbers of the chapter: the builder's own output
        pali = unicodedata.normalize("NFC", PALI.read_text(encoding="utf-8")).split("\n")
        out, errs = build(pali, True)
        for n in items:
            print(n, "PI:", pali[int(n) - 1])
            print(n, "VI:", out[int(n) - 1])
        return
    for s in items:
        try:
            if mode in ("v", "p", "s"):
                vara = {"v": "Paṭiccavāro", "p": "Paccayavāro", "s": "Saṃsaṭṭhavāro"}[mode]
                print(M3.translate_vara(s, vara))
            elif mode == "b":
                print(M3.vib_line(s))
            else:
                print(M3.count_line_b(s))
        except Exception:
            traceback.print_exc()


def main():
    if "--probe" in sys.argv:
        i = sys.argv.index("--probe")
        probe(sys.argv[i + 1], sys.argv[i + 2:])
        return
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
                    print("PI:", p[:400])
                    print("VI:", v[:400])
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
    probs = S.check_lines(pali, text, "2-06")
    for v in [x for x in out_lines if x.strip()]:
        if " là là " in v or "sinh khởi sinh khởi" in v or "sinh sinh" in v:
            probs.append(f"doubled word: {v[:70]!r}")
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
