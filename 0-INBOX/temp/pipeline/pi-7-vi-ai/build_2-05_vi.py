# -*- coding: utf-8 -*-
"""pi-7 Vietnamese zero-shot, chapter 2-05-acayagamittika (Ācayagāmittikaṃ, whole chapter).

Every repeated frame comes from the frame setters (imported, extended in memory only; no other file is edited):
    family A  build_1-01A_vi   Paṭiccavāra frames, distribution phrases, Saṅkhyāvāra count lines, notes
    family C  build_1-01C_vi   vāra frames (sahajāta / paccaya / nissaya / saṃsaṭṭha / sampayutta), notes
    family B  build_1-01B_vi   Pañhāvāra frame «A làm điều kiện bằng điều kiện X cho B», LEX, prose clauses
    1-03/1-05 build_1-03_vi / build_1-05_vi   the line driver of a later triplet chapter (A + C + B), reused as it is
What is new here: the three members of the ācayagāmi triplet (pi-1 matrix ^1-M1-10; i-stem forms) and the
phrases built on them, plus the notes this chapter has and 1-01 … 1-05 have not (all in notes-2-05.md).

    python -I -X utf8 -B build_2-05_vi.py           writes AI_translation/vietnamese/…/2-05-acayagamittika.md
    python -I -X utf8 -B build_2-05_vi.py --debug   prints the lines no rule covers (writes nothing)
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

NAME = "2-05-acayagamittika.md"
PALI = S.PALI_DIR / NAME
OUT = S.OUT_DIR / NAME
K, MB, VAT = S.KHANDHA, S.MAHABHUTA, S.VATTHU

# ================================================================ the ācayagāmi triplet (pi-1 matrix ^1-M1-10)
MEM = {   # category key (i-stem) -> pi-1 matrix wording after «Các hiện tượng »
    "ācayagāmi": "dẫn đến sự tích lũy",
    "apacayagāmi": "dẫn đến sự giảm trừ",
    "nevācayagāmināpacayagāmi": "không dẫn đến sự tích lũy cũng không dẫn đến sự giảm trừ",
}
PI1_MATRIX = [f"(a) Các hiện tượng {MEM['ācayagāmi']}.", f"(b) Các hiện tượng {MEM['apacayagāmi']}.",
              f"(c) Các hiện tượng {MEM['nevācayagāmināpacayagāmi']} ["]
A_V, AP_V, N_V = MEM.values()
AHETUKA = M5.AHETUKA                                      # «không có gốc rễ»
VIPAKA_C = M5.VIPAKA_C                                    # «là quả của nghiệp, {c}» (member with «cũng»; = 1-05 / 2-03)
VIPAKA_AND = "là quả của nghiệp và {c}"                   # 1-02 form (members without a conjunction)
ADHIPATI = "yếu tố chủ đạo {v}"                           # X adhipati (= B «Xādhipati», 1-04 / 2-01 Y_NP)
CETANA = A.CETANA                                         # «chủ ý {a}»
UPARIPI = "cũng vậy ở các chỗ sau"                        # evamuparipi (pi-2 ^2-172 …)


def F(k):
    """i-stem forms of a member: acc sg, acc + ca, nom (sg / pl, also acc pl adjective), dat sg, gen/dat pl, fem dat"""
    return {"acc": k + "ṃ", "acca": k + "ñca", "nom": k[:-1] + "ī", "dat": k + "ssa",
            "gen": k[:-1] + "īnaṃ", "fdat": k + "yā"}


def vipaka_of(v):
    return (VIPAKA_C if " cũng " in v else VIPAKA_AND).format(c=v)


S.CAT.update(MEM)
for _k, _v in MEM.items():
    _f = F(_k)
    S.ACC[_f["acc"]] = _k
    S.ACC[_f["acca"]] = _k
    S.NOM[_f["nom"]] = _k
    A.X_ADJ[_f["acc"]] = _v                               # «một khối dẫn đến sự tích lũy»
    A.X_ADJ[_f["nom"]] = _v                               # «ācayagāmī khandhe» «các khối …»
    A.X_ADJ[f"ahetukaṃ {_f['acc']}"] = f"{AHETUKA}, {_v}"
    A.Y_NP[f"{_f['nom']} khandhā"] = f"các {K} {_v}"
    A.Y_NP[f"ahetukā {_f['nom']} khandhā"] = f"các {K} {AHETUKA}, {_v}"
    A.Y_NP[f"{_f['nom']} cetanā"] = CETANA.format(a=_v)
    A.Y_NP[f"{_f['nom']} adhipati"] = ADHIPATI.format(v=_v)

# numbers of these counts
S.NUMW.setdefault("pannarasa", "mười lăm")               # coordinator rules (4-16 pannarasa «mười lăm»)
assert S.NUMW["pannarasa"] == "mười lăm"
for _n in ("dasa", "ekādasa", "dvādasa", "terasa", "cuddasa", "sattarasa", "pannarasa"):
    A.NUM.add(_n)
B.NUM.update({n: S.NUMW[n] for n in ("cuddasa", "dvādasa", "terasa", "dasa", "ekādasa", "sattarasa")})

# ================================================================ slips (rendered as meant; listed in the notes)
SLIPS = [
    ("Ācayagāmiṃ dhammaṃ paṭicca, ācayagāmī", "Ācayagāmiṃ dhammaṃ paṭicca ācayagāmī"),   # ^7-11-6 stray comma
    ("Nevācayagāmīnāpacayagāmī dhammo", "Nevācayagāmināpacayagāmī dhammo"),   # ^7-11-56 «-gāmīnā-» spelling
    ("Kāyikaṃ dukkhaṃ …pe…", "Kāyikaṃ dukkhaṃ…pe…"),                         # ^7-11-56 spacing
    ("anāgataṃsañāṇassa, ārammaṇapaccayena", "anāgataṃsañāṇassa ārammaṇapaccayena"),   # ^7-11-47 (1) stray comma
]
_normalize_03 = M3.normalize


def normalize(t):
    for a, b in SLIPS:
        t = t.replace(a, b)
    return _normalize_03(t)


M3.normalize = normalize

# ================================================================ variant «{ācayagāmi (sī. syā.) evamuparipi}»
_variant_B = B.variant_b


def variant_b(text):
    m = re.fullmatch(r"\{(?P<w>.+?) \((?P<s>[^)]+)\) evamuparipi\}", text.strip())
    if m:
        sig = ", ".join(cap(x.strip()) + "." for x in m["s"].split(".") if x.strip())
        return f"[{B.VARIANT_KIND[m['w']]} ({sig}): {m['w']}, {UPARIPI}]"
    return _variant_B(text)


B.variant_b = variant_b
B.VARIANT_KIND["ācayagāmi"] = S.SPELL                    # ācayagāmī / ācayagāmi: spelling only
VAR_MOVE = re.compile(r"^(?P<a>Ācayagāmī) (?P<v>\{[^}]*\}) (?P<b>dhammo)")   # variant after the noun phrase

# ================================================================ family B extensions (Pañhāvāro)
for _k, _v in MEM.items():
    _f = F(_k)
    _n = _f["nom"]
    noun = S.CAT_NOUN.format(a=_v)
    B.nom(f"{_n} dhammo", noun, True)
    B.dat(f"{_f['dat']} dhammassa", noun)
    B.nom(f"{_n} hetū", f"các gốc rễ {_v}")
    B.nom(f"{_n} eko khandho", f"một {K} {_v}", True)
    B.nom(f"{_n} khandhā", f"các {K} {_v}")
    B.nom(f"{_n} adhipati", ADHIPATI.format(v=_v), True)
    B.nom(f"{_n} cetanā", CETANA.format(a=_v), True)
    B.nom(f"purimā purimā {_n} khandhā", f"các {K} {_v} trước, trước nữa")
    B.dat(f"pacchimānaṃ pacchimānaṃ {_f['gen']} khandhānaṃ", f"các {K} {_v} sau, sau nữa")
    B.nom(f"pacchājātā {_n} khandhā", f"các {K} {_v} sinh ra sau")
    B.nom(f"{_n} khandhā ca mahābhūtā ca", f"các {K} {_v} và các {MB}")
    B.nom(f"{_n} eko khandho ca vatthu ca", f"một {K} {_v} và {VAT}", True)
    B.nom(f"{_n} khandhā ca kabaḷīkāro āhāro ca", f"các {K} {_v} và thức ăn trong vai trò dưỡng chất")
    B.nom(f"{_n} khandhā ca rūpajīvitindriyañca", f"các {K} {_v} và năng lực sống thuộc vật chất")
    B.dat(f"{_f['gen']} khandhānaṃ", f"các {K} {_v}")
    B.nom(f"vipāko {_n} eko khandho", f"một {K} {vipaka_of(_v)}", True)
    B.nom(f"{_n} saddhā", f"{B.QUALITIES['saddh']} {_v}", True)           # = 1-02 / 1-04
    B.dat(f"{_f['fdat']} saddhāya", f"{B.QUALITIES['saddh']} {_v}")
    B.ACC[f"{_n} khandhe"] = f"các {K} {_v}"
    for _q in ("saddhaṃ", "sīlaṃ"):                                       # = 1-04
        B.ACC[f"{_f['acc']} {_q}"] = f"{B.ACC[_q]} {_v}"
    B.SAMANGI_C[_k] = _v
for _a in MEM:
    for _b in MEM:
        if _a != _b:
            B.nom(f"{F(_a)['nom']} ca {F(_b)['nom']} ca dhammā", S.cats_vi([_a, _b]))
            B.dat(f"{F(_a)['dat']} ca {F(_b)['dat']} ca dhammassa", S.cats_vi([_a, _b]))
for _m in ("bāhiraṃ", "āhārasamuṭṭhānaṃ", "utusamuṭṭhānaṃ", "asaññasattānaṃ"):
    B.nom(_m, A.MOD[_m], True)                            # «bāhiraṃ… asaññasattānaṃ…pe…» (noun cut off; = 1-03 dist_sub)
B.dat("paṭibhānapaṭisambhidāya", f"hiểu biết thông suốt về {dict(B.PATISAMBHIDA)['paṭibhāna']}")   # spelling «-ānap-»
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
B.VERBS["attānaṃ ātāpeti paritāpeti pariyiṭṭhimūlakaṃ dukkhaṃ paccanubhoti"] = (
    B.VERBS["attānaṃ ātāpeti paritāpeti"] + ", " + B.VERBS["pariyiṭṭhimūlakaṃ dukkhaṃ paccanubhoti"])   # no comma here
B.CLAUSE_RE[:0] = [
    (r"(?P<x>.+) aniccato…pe… vipass(?:ati|anti)", B.SEE_ANICCA.split(", ")[0] + "…"),   # «X aniccato…pe… vipassanti»
    (r"(?P<x>.+) garuṃ katvā assādeti", "lấy {x} làm điều trân trọng mà thỏa thích"),   # (B «… assādeti abhinandati»)
]
_clause_05 = B.clause


UPANISSAYA_CUT = re.compile(r"(?P<x>.+?) upanissāya…pe… (?P<v>.+)")   # «X… Y upanissāya…pe… vipassati» (^7-11-56)


def clause(c):
    m = UPANISSAYA_CUT.fullmatch(c.strip())
    if m:
        try:
            return f"nương tựa vào {B.acc(m['x'])}… {clause(m['v'])}"   # = 1-03 UPANISSAYA_V with «…» for «…pe…»
        except (KeyError, ValueError):
            pass
    try:
        return _clause_05(c)
    except (KeyError, ValueError) as e:
        err = e
    parts = re.split(r"…pe… ", c.strip())                 # objects / clauses cut by «…pe…»
    if len(parts) > 1:
        try:
            return "… ".join(_clause_05(p) for p in parts)
        except (KeyError, ValueError):
            pass
    raise err


B.clause = clause

# ================================================================ notes new in this chapter
SEC = S.SECTION
PANHA = A.PANHA                                           # «câu hỏi»
KATABBA = C.KATABBA                                       # «nên được làm»
PARIPUNNA = C.PARIPUNNA                                   # «đầy đủ»
NO_PATISANDHI = f"không có {C.PATISANDHI_N}"              # paṭisandhi natthi
GHATANA = low(B.GHAT_H)                                   # ghaṭanā «các kết hợp»
NAYA = "phương pháp"                                      # naya (pi-3; 4-10 «phương pháp về thiện»)
SADISA = "giống như {y}"                                  # Ysadisa (S.SADISA_ONLY)
assert low(S.SADISA_ONLY.format(y="X")[1:-2]) == SADISA.format(y="X")
TIKA_KUSALA = low(S.translate_heading_text("Kusalattikaṃ"))   # «bộ ba về thiện»
IN_PATICCA = C.in_vara("paṭiccavāre")                     # «trong mục về sự tùy thuộc»
PATICCA_V = low(SEC["Paṭiccavāro"])
NOTE_05 = {   # inner text of «( … )» -> Vietnamese inner text
    "paṭisandhi natthi": NO_PATISANDHI,
    "sabbepi mahābhūtā kātabbā": f"tất cả các {MB} đều {KATABBA}",
    "cittasamuṭṭhānampi kaṭattārūpampi upādārūpampi natthi":
        f"cả {S.CITTASAMUTTHANA}, {S.KATATTARUPA} lẫn {S.UPADARUPA} đều không có",
    "kusalattikasadisā satta pañhā": f"{SADISA.format(y=TIKA_KUSALA)}, bảy {PANHA}",
    "ekā pañhā sabbe mahābhūtā kātabbā": f"một {PANHA}, tất cả các {MB} đều {KATABBA}",
    "paripuṇṇaṃ, paṭisandhi natthi": f"{PARIPUNNA}, {NO_PATISANDHI}",
    "paripuṇṇaṃ": PARIPUNNA,
    "tīṇi": C.CASES.format(n=S.NUMW["tīṇi"]),
    "evaṃ gaṇetabbaṃ": C.VERB_EVAM["gaṇetabbaṃ"],
    "idhāpi ghaṭanā hetusadisā": f"ở đây {GHATANA} cũng {SADISA.format(y=S.cond_name('hetu'))}",
    "saṃkhittaṃ, sabbe ghaṭanā kātabbā": f"{B.SAMKHITTA}, tất cả {GHATANA} đều {KATABBA}",
    "Paṭiccavārasadisaṃ": cap(SADISA.format(y=PATICCA_V)),
    "paṭiccavārasadisā, satta pañhā": f"{SADISA.format(y=PATICCA_V)}, bảy {PANHA}",
    "paripuṇṇaṃ kātabbaṃ, paṭisandhikkhaṇe natthi": f"{KATABBA} cho {PARIPUNNA}, {S.PATISANDHI} không có",
    "paṭiccavārasadisaṃ, tīṇi": f"{SADISA.format(y=PATICCA_V)}, {C.CASES.format(n=S.NUMW['tīṇi'])}",
    "ācayagāminayena kātabbaṃ": f"{KATABBA} theo {NAYA} của {S.CAT_NOUN.format(a=A_V)}",
    "dve kātabbā dassitanayena": f"{C.CASES.format(n=S.NUMW['dve'])} {KATABBA} theo {NAYA} đã được chỉ ra",
    ("Sahajātapaccaye paṭiccavāre sahajātavārasadisā nava pañhā. Aññamaññapaccaye paṭiccavāre "
     "aññamaññasadisaṃ tīṇi. Nissayapaccaye paccayavāre nissayavārasadisaṃ. Cattāripi hi visuṃ ghaṭanā natthi. "
     "Terasa pañhā."):
        (f"Ở {S.cond_name('sahajāta')}, {IN_PATICCA}, có chín {PANHA} "
         f"{SADISA.format(y=low(SEC['Sahajātavāro']))}. Ở {S.cond_name('aññamañña')}, {IN_PATICCA}, có "
         f"{C.CASES.format(n=S.NUMW['tīṇi'])} {SADISA.format(y=S.cond_name('aññamañña'))}. "
         f"Ở {S.cond_name('nissaya')}, {C.in_vara('paccayavāre')}, {SADISA.format(y=low(SEC['Nissayavāro']))}. "
         f"Thật vậy, cả bốn đều không có {GHATANA[4:]} riêng. Mười ba {PANHA}."),
}
VARA_SADISA = re.compile(r"(?P<x>\S+vāro) (?P<y>\S+vāra)sadiso(?P<d>\.?)")   # (Xvāro Yvārasadiso.)


def note_inner_05(t):
    t = t.strip()
    if t in NOTE_05:
        return NOTE_05[t]
    m = VARA_SADISA.fullmatch(t)
    y = cap(m["y"][:-1]) + "o" if m else None              # paṭiccavāra- -> Paṭiccavāro
    if m and m["x"] in SEC and y in SEC:
        return f"{SEC[m['x']]} {SADISA.format(y=low(SEC[y]))}{m['d']}"
    raise KeyError(t)


_note_inner_prev = A.note_inner


def note_inner(t):
    try:
        return note_inner_05(t)
    except KeyError:
        pass
    return _note_inner_prev(t)


A.note_inner = note_inner
_note_b_prev = B.note_b


def note_b(t):
    try:
        return "(" + note_inner_05(t[1:-1]) + ")"
    except KeyError:
        return _note_b_prev(t)


B.note_b = note_b

# ================================================================ count lines: runs of conditions sharing a count (4-10 / 2-01 frame)
ALL_SAME = {"sabbattha": A.SABBATTHA_EKAM.split(" đều")[0]}   # «ở mọi chỗ»
_count_A = A.translate_count_line


def count_runs(text):
    """«sahajāte aññamaññe nissaye pañca» = «trường hợp điều kiện cùng sinh, điều kiện lẫn nhau và điều kiện nương
    tựa có năm»; «… kamme sabbattha tīṇi» = «…, ở mọi chỗ đều có ba» (= 4-10 / 2-01)"""
    toks = re.findall(r"…pe…|…|\([^)]*\)|[,;.]|[^\s,;.…()]+", A.normalize(text))
    items, i = [], 0
    while i < len(toks):
        t = toks[i]
        if S.ABL_RE.fullmatch(low(t)):
            items.append(("A", S.parse_abl(t)))
        elif A._loc(t):
            run = []
            while i < len(toks) and A._loc(toks[i]):
                k, neg = A._loc(toks[i])
                run.append(S.count_loc(k, "ekaṃ", neg).rsplit(" có ", 1)[0][len("trường hợp "):])
                i += 1
            if i < len(toks) and toks[i] in A.NUM:
                items.append(("C", f"trường hợp {join_and(run)} có {S.NUMW[toks[i]]}"))
            elif i + 1 < len(toks) and toks[i] in ALL_SAME and toks[i + 1] in A.NUM:
                items.append(("C", f"trường hợp {join_and(run)}, {ALL_SAME[toks[i]]} đều có {S.NUMW[toks[i + 1]]}"))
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

# ================================================================ Pañhāvāro lines new in this chapter
_vib_line_03 = M3.vib_line
NO_DASH_LAB = re.compile(r"(?P<a>.+? atthipaccayena paccayo) (?P<l>sahajātaṃ, purejātaṃ)\. (?P<r>.+)")


def vib_line(text):
    t = VAR_MOVE.sub(r"\g<a> \g<b> \g<v>", text)
    m = NO_DASH_LAB.fullmatch(t.strip())
    if m:   # ^7-11-67 (1): no «–» before the labels in the source: «… cho …: cùng sinh, sinh trước.» (B colon form)
        return _vib_line_03(m["a"] + ".")[:-1] + ": " + B.labels(m["l"]) + ". " + _vib_line_03(m["r"])
    return _vib_line_03(t).replace("…, ", "… ")         # «aniccato…pe… vipassanti, assādenti»: no «…,»


M3.vib_line = vib_line

# ================================================================ Paṭicca … Saṃsaṭṭha lines new in this chapter
BARE_NOM = {   # nominatives standing alone in a distribution (what arises; the noun cut off by the source)
    "pañcaviññāṇaṃ": "năm loại thức",                     # pi-5 / B «pañcaviññāṇaṃ»
    "ahetukā nevācayagāmināpacayagāmī": f"những gì {AHETUKA}, {N_V}",   # ^7-11-33 (khandhā cut off)
}
A.Y_NP["ahetukā nevācayagāmināpacayagāmī"] = BARE_NOM["ahetukā nevācayagāmināpacayagāmī"]   # «vatthuṃ paccayā …»
B.VERBS.setdefault("vipassati", B.SEE_ANICCA.split(" {x}")[0])   # «…pe… vipassati» «… nhìn thấy rõ» (object cut off)
_dist_sub_prev = A.dist_sub


def dist_sub(item):
    it = item.strip()
    if it in BARE_NOM:
        return BARE_NOM[it]
    m = re.fullmatch(r"(?P<n>ekaṃ|dve|tīṇi) (?P<note>\([^()]*\))", it)    # «… ekaṃ (paṭisandhi natthi); …»
    if m:
        return C.CASES.format(n=S.NUMW[m["n"]]) + " " + A.note(m["note"])
    return _dist_sub_prev(item)


A.dist_sub = dist_sub
CHAIN_SPLIT = re.compile(r"(?:…pe…|…) (?=(?:na|no)(?:" + S.STEMS_RE + r")paccayā(?: –|…))")
_translate_vara_03 = M3.translate_vara


def translate_vara(t, name):
    """+ several «Xpaccayā – <distribution>» runs on one line (^7-11-33): each run after «…pe…» is a condition
    phrase, a dash and its own distribution; a run without a dash is a plain condition chain"""
    segs = CHAIN_SPLIT.split(t) if t.count(" – ") > 1 else [t]
    if len(segs) == 1:
        return _translate_vara_03(t, name)
    first = _translate_vara_03(segs[0], name)
    if first.endswith(".") and not segs[0].rstrip().endswith("."):   # the run goes on after «…pe…»
        first = first[:-1]
    return "… ".join([first] + [_chain_piece(s, name) for s in segs[1:]])


def _chain_piece(s, name):
    s = s.strip()
    dot = s.endswith(".") and not s.endswith("….")
    core = s[:-1] if s.endswith(".") else s
    m = re.fullmatch(rf"(?P<c>(?:na|no)(?:{S.STEMS_RE})paccayā) – (?P<d>.+)", core)
    if not m:
        return A.cond_chain(core) + ("." if dot else "")
    with C.vara(name):
        dd = A.distribution(C.to_paticca(m["d"], name))
    return f"{A.cond_chain(m['c'])} – {dd}" + ("." if dot and not dd.endswith("…") else "")


M3.translate_vara = translate_vara

# ================================================================ headings and exact lines
TIKA_HEAD = S.translate_heading_text("Ācayagāmittikaṃ")
M3.EXACT_03.update({
    "Ācayagāmittikaṃ niṭṭhitaṃ.": f"{TIKA_HEAD} {S.NITTHITA}.",
})


# ================================================================ line driver (= 1-03 driver)
def build(lines, debug=False):
    return M3.build(lines, debug)


# ================================================================ checks
CROSS_BOOK = [(x, 1) for x in PI1_MATRIX] + [(UPARIPI, 2)]


def check_cross_book():
    texts = {b: "\n".join(p.read_text(encoding="utf-8") for p in sorted(S.RAILS_DIR[b].glob("*.md")))
             for b in {b for _, b in CROSS_BOOK}}
    missing = [(s, b) for s, b in CROSS_BOOK if s not in texts[b]]
    for s, b in missing:
        print(f"CROSS-BOOK MISSING in pi-{b}: {s}")
    assert not missing
    print(f"2-05 cross-book asserts: {len(CROSS_BOOK)} strings found")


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
    M5.check_cross_book()
    check_cross_book()
    out_lines = [unicodedata.normalize("NFC", x) for x in out_lines]
    text = "\n".join(out_lines)
    assert len(out_lines) == len(pali)
    assert all(bool(a.strip()) == bool(b.strip()) for a, b in zip(pali, out_lines))
    diff = M5.check_model(pali, out_lines)
    probs = S.check_lines(pali, text, "2-05")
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
