# -*- coding: utf-8 -*-
"""pi-7 Vietnamese zero-shot, chapter 2-03-dassanenapahatabbattika (Dassanenapahātabbattikaṃ, whole chapter).

Every repeated frame comes from the frame setters (imported, extended in memory only; no other file is edited):
    family A  build_1-01A_vi   Paṭiccavāra frames, distribution phrases, Saṅkhyāvāra count lines, notes
    family C  build_1-01C_vi   vāra frames (sahajāta / paccaya / nissaya / saṃsaṭṭha / sampayutta), notes
    family B  build_1-01B_vi   Pañhāvāra frame «A làm điều kiện bằng điều kiện X cho B», LEX, prose clauses
    1-05      build_1-05_vi    the line driver of a later triplet chapter (A + C + B), reused as it is
What is new here: the three members of the dassanena pahātabba triplet (pi-1 matrix ^1-M1-8, the same words as the
4-20 pair members) and the phrases built on them, plus the notes this chapter has and 1-01 … 1-05 have not
(all in notes-2-03.md).

The members are two- and three-word phrases («dassanena pahātabbaṃ», «nevadassanena nabhāvanāya pahātabbaṃ»).
The frame parsers read one word per category, so the parse input joins each member into one word
(«dassanenapahātabbaṃ»); the Pāli file is not changed.

    python -I -X utf8 -B build_2-03_vi.py           writes AI_translation/vietnamese/…/2-03-dassanenapahatabbattika.md
    python -I -X utf8 -B build_2-03_vi.py --debug   prints the lines no rule covers (writes nothing)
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

NAME = "2-03-dassanenapahatabbattika.md"
PALI = S.PALI_DIR / NAME
OUT = S.OUT_DIR / NAME
K, MB, VAT = S.KHANDHA, S.MAHABHUTA, S.VATTHU

# ================================================================ the dassanena pahātabba triplet (pi-1 ^1-M1-8)
MEM = {   # joined category key -> pi-1 matrix wording after «Các hiện tượng » (= 4-20 pair members (a))
    "dassanenapahātabba": "cần dứt bỏ bằng sự thấy chân lý",
    "bhāvanāyapahātabba": "cần dứt bỏ bằng sự tu tập",
    "nevadassanenanabhāvanāyapahātabba":
        "không cần dứt bỏ bằng sự thấy chân lý cũng không cần dứt bỏ bằng sự tu tập",
}
PI1_MATRIX = [f"({l}) Các hiện tượng {v}." for l, v in zip("abc", MEM.values())]
STEM = {k: k[:-1] for k in MEM}
D_V, BH_V, N_V = MEM.values()
AHETUKA = M5.AHETUKA                                      # «không có gốc rễ»
VIPAKA_C = "là quả của nghiệp, {c}"                       # vipāko / vipākānaṃ + member (= 1-05; N has «cũng»)
VIPAKA_AND = "là quả của nghiệp và {c}"                   # 1-02 form (members without a conjunction)

JOIN = [   # parse input only: the member phrases become one word each
    (re.compile(r"(?<![^\s(–…])([Nn])evadassanena nabhāvanāya pahātabb"), r"\1evadassanenanabhāvanāyapahātabb"),
    (re.compile(r"(?<![^\s(–…])([Dd])assanena pahātabb"), r"\1assanenapahātabb"),
    (re.compile(r"(?<![^\s(–…])([Bb])hāvanāya pahātabb"), r"\1hāvanāyapahātabb"),
]


def vipaka_of(v):
    return (VIPAKA_C if " cũng " in v else VIPAKA_AND).format(c=v)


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
    A.Y_NP[f"{_st}ā khandhā"] = f"các {K} {_v}"
    A.Y_NP[f"ahetukā {_st}ā khandhā"] = f"các {K} {AHETUKA}, {_v}"
    A.Y_NP[f"{_st}ā cetanā"] = A.CETANA.format(a=_v)

# numbers of these counts
for _n in ("dasa", "dvādasa", "terasa", "cuddasa", "sattarasa"):
    A.NUM.add(_n)
B.NUM.update({n: S.NUMW[n] for n in ("cuddasa", "dvādasa", "terasa", "dasa")})

# ================================================================ slips (rendered as meant; listed in the notes)
SLIPS = [
    ("utusamuṭṭhāna… ekaṃ", "utusamuṭṭhānaṃ… ekaṃ"),      # ^7-9-26 «utusamuṭṭhāna…» (ṃ missing)
    ("rāgassa.. dosassa", "rāgassa… dosassa"),             # ^7-9-83 «..» for «…»
    ("(evaṃ gaṇetabbaṃ )", "(evaṃ gaṇetabbaṃ)"),           # ^7-9-104 space before «)»
    ("paññaṃ… kāyikaṃ… sukhaṃ…", "paññaṃ… kāyikaṃ sukhaṃ…"),  # ^7-9-85 «…» inside «kāyikaṃ sukhaṃ» (cf. line 3)
]
SUPPLY = [   # parse input only: a head noun cut off by the source, supplied from the same phrase (reported)
    ("asaññasattānaṃ ekaṃ…pe… cakkhāyatanaṃ", "asaññasattānaṃ ekaṃ mahābhūtaṃ…pe… cakkhāyatanaṃ"),   # ^7-9-43
]
_normalize_03 = M3.normalize


def joined(t):
    for rx, rep in JOIN:
        t = rx.sub(rep, t)
    return t


def normalize(t):
    for a, b in SLIPS + SUPPLY:
        t = t.replace(a, b)
    return joined(_normalize_03(t))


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
    B.dat(f"vipākānaṃ {_st}ānaṃ khandhānaṃ", f"các {K} {vipaka_of(_v)}")
    B.nom(f"vipāko {_st}o eko khandho", f"một {K} {vipaka_of(_v)}", True)
    B.ACC[f"{_st}e khandhe"] = f"các {K} {_v}"
    B.SAMANGI_C[_k] = _v
for _a in MEM:
    for _b in MEM:
        if _a != _b:
            B.nom(f"{STEM[_a]}o ca {STEM[_b]}o ca dhammā", S.cats_vi([_a, _b]))
            B.dat(f"{STEM[_a]}assa ca {STEM[_b]}assa ca dhammassa", S.cats_vi([_a, _b]))
B.LEX_KEYS[:] = sorted(B.LEX, key=len, reverse=True)

# ----- the kilesa words with a member («dassanena pahātabbaṃ rāgaṃ» …): B's words + the member after them
KIL_ACC = {"rāgaṃ": B.ACC["rāgaṃ"], "dosaṃ": B.ACC["dosaṃ"], "mohaṃ": B.ACC["mohaṃ"], "mānaṃ": B.ACC["mānaṃ"],
           "diṭṭhiṃ": B.ACC["diṭṭhiṃ"], "patthanaṃ": B.ACC["patthanaṃ"], "domanassaṃ": B.ACC["domanassaṃ"]}
KIL_NOM = {"rāgo": "rāg", "doso": "dos", "moho": "moh", "māno": "mān"}
for _k, _st in STEM.items():
    _v = MEM[_k]
    for _w, _wv in KIL_ACC.items():
        B.ACC[f"{_st}aṃ {_w}"] = f"{_wv} {_v}"                     # «sự tham đắm cần dứt bỏ bằng sự thấy chân lý»
    for _w, _r in KIL_NOM.items():
        B.nom(f"{_st}o {_w}", f"{B.KILESA_W[_r]} {_v}", True)
        B.NOMY[f"{_st}o {_w}"] = f"{B.KILESA_W[_r]} {_v}"
        B.dat(f"{_st}assa {_r}assa", f"{B.KILESA_W[_r]} {_v}")
    B.NOMY[f"{_st}aṃ domanassaṃ"] = f"{B.NOMY['domanassaṃ']} {_v}"
    B.ACC[f"{_st}e pahīne kilese"] = B.ACC["pahīne kilese"].replace("các phiền não", f"các phiền não {_v}")   # = 1-02
    B.dat(f"{_st}assa", S.CAT_NOUN.format(a=_v))                   # «…assa…pe…» (dhammassa cut off)
    B.CLAUSE[f"jhāne parihīne vippaṭisārissa {_st}aṃ domanassaṃ uppajjati"] = \
        B.CLAUSE["jhāne parihīne vippaṭisārissa domanassaṃ uppajjati"].replace("nỗi buồn", f"nỗi buồn {_v}")
B.dat("dhammassa", "hiện tượng")                                   # «…pe… dhammassa» (the member cut off)
B.dat("pacchimānaṃ pacchimānaṃ", "các phần sau, sau nữa")          # noun cut off (1-05 «các phần trước, trước nữa»)
for _m in ("bāhiraṃ", "āhārasamuṭṭhānaṃ", "utusamuṭṭhānaṃ", "asaññasattānaṃ"):
    B.nom(_m, S.MOD[_m], True)                                     # «… asaññasattānaṃ…pe…» (noun cut off)
B.nom("pañcaviññāṇaṃ", "năm loại thức", True)                     # = 1-03
B.LEX_KEYS[:] = sorted(B.LEX, key=len, reverse=True)
B.CLAUSE_RE[:0] = [   # B's clause frames with a two-word subject («dassanena pahātabbo rāgo»)
    (r"(?P<x>.+) ārabbha (?P<y>\S+ \S+) uppajjati", "{y} sinh khởi khi lấy {x} làm đối tượng"),
    (r"taṃ garuṃ katvā (?P<y>\S+ \S+) uppajjati", "{y} sinh khởi khi lấy điều ấy làm điều trân trọng"),
    (r"(?P<y>\S+ \S+) uppajjati", "{y} sinh khởi"),
]
assert ("(?P<x>.+) ārabbha (?P<y>\\S+) uppajjati", "{y} sinh khởi khi lấy {x} làm đối tượng") in B.CLAUSE_RE
_clause_prev = B.clause


def clause(c):
    c = c.strip()
    m = re.fullmatch(r"(?:(?P<x>taṃ) )?ārabbha (?P<y>\S+ \S+)", c)   # = 1-03 ARABBHA_SHORT, two-word subject
    if m and m["y"] in B.NOMY:
        return M3.ARABBHA_SHORT.format(x=B.ACC["taṃ"] + " " if m["x"] else "", y=B.NOMY[m["y"]])
    m = re.fullmatch(r"(?P<x>.+?)… upanissāya (?P<v>.+)", c)       # «… senāsanaṃ… upanissāya V» (ellipsis before)
    if m:
        try:
            return f"nương tựa vào {B.acc(m['x'])}… {clause(m['v'])}"   # = B «nương tựa vào {x}, {v}», «…» for «,»
        except (KeyError, ValueError):
            pass
    return _clause_prev(c)


B.clause = clause
JHANA_VUTTHA = dict(B.ADV_PREFIX)["jhānā vuṭṭhahitvā"]            # «sau khi xuất khỏi tầng thiền»
B.CLAUSE.update({
    "jhānā vuṭṭhahitvā": JHANA_VUTTHA,                             # cut short by …pe…
    "pubbe": "trước đây",                                          # «pubbe…pe…» (B «những việc đã khéo làm trước đây»)
})
assert B.ACC["pubbe suciṇṇāni"].endswith(" trước đây")
B.CLAUSE_RE.append((r"(?P<x>.+) garuṃ katvā", "lấy {x} làm điều trân trọng"))   # cut before the verb (B frame)
# pakatūpanissaya: one's own / another's goods (pi-2 chandarāga «sự tham đắm do ý muốn», pariggaha «sự chiếm hữu»)
CHANDARAGA = "sự tham đắm do ý muốn"
B.nom("sakabhaṇḍe chandarāgo", f"{CHANDARAGA} đối với tài sản của mình", True)
B.dat("parabhaṇḍe chandarāgassa", f"{CHANDARAGA} đối với tài sản của người khác")
B.nom("sakapariggahe chandarāgo", f"{CHANDARAGA} đối với những gì mình chiếm hữu", True)
B.dat("parapariggahe chandarāgassa", f"{CHANDARAGA} đối với những gì người khác chiếm hữu")
B.LEX_KEYS[:] = sorted(B.LEX, key=len, reverse=True)

# ================================================================ family A / C extensions (Paṭicca- … Sampayuttavāro)
VU = {"vicikicchā": A.SAHAGATA_VU.split(" hay ")[0], "uddhacca": A.SAHAGATA_VU.split(" hay ")[1]}
assert VU == {"vicikicchā": "có sự hoài nghi đi kèm", "uddhacca": "có sự xao động đi kèm"}
MOHA = A.Y_NP["vicikicchāsahagato uddhaccasahagato moho"].split(" có ")[0]          # «sự si mê»
for _w, _wv in VU.items():
    A.X_ADJ[f"{_w}sahagate"] = _wv                                 # vicikicchāsahagate khandhe «các khối có …»
    A.Y_NP[f"{_w}sahagato moho"] = f"{MOHA} {_wv}"                 # pi-1 «sự si mê có sự hoài nghi đi kèm»
    B.NOMY[f"{_w}sahagato moho"] = f"{MOHA} {_wv}"

PANCAVINNANA = "năm loại thức"                                     # B / 1-03 «năm loại thức»
A.Y_NP["pañcaviññāṇaṃ"] = PANCAVINNANA                             # «– pañcaviññāṇaṃ…pe…» (bare noun, case open)
for _k, _st in STEM.items():   # bare members as the whole accusative (C BARE_ADJ: the neuter substantive)
    C.BARE_ADJ[_st + "aṃ"] = S.CAT_NOUN.format(a=MEM[_k])
    C.BARE_ADJ[f"ahetukaṃ {_st}aṃ"] = S.CAT_NOUN.format(a=f"{AHETUKA}, {MEM[_k]}")
C.BARE_ADJ["ahetukaṃ"] = S.CAT_NOUN.format(a=AHETUKA)
C.BARE_ADJ["nevadassanena nabhāvanāya"] = CUT_NOM_N = S.CAT_NOUN.format(a=N_V)   # member cut short (reported)

PANHA = A.PANHA
VARA_N ={w: low(S.SECTION[w]) for w in C.VARA}
REF_D = "phần về những gì " + D_V                                  # «dassanena» as a reference (4-10 REF_CAT)
NOTE_23 = {   # inner -> Vietnamese inner
    "paṭisandhi natthi": f"không có {C.PATISANDHI_N}",
    "paripuṇṇaṃ, paṭisandhi natthi": f"{C.PARIPUNNA}, không có {C.PATISANDHI_N}",
    "vipākapaṭisandhi natthi": f"không có quả của nghiệp và {C.PATISANDHI_N}",
    "paṭisandhi natthi, vipākañca": f"không có {C.PATISANDHI_N}, và quả của nghiệp",
    "paripuṇṇaṃ. Ajjhattikā ca asaññasattānañca mahābhūtā":
        f"{C.PARIPUNNA}. Các {MB} thuộc phần bên trong và {S.MOD['asaññasattānaṃ']}",
    "paripuṇṇaṃ, ajjhattikā mahābhūtā ca āhārasamuṭṭhānañca":
        f"{C.PARIPUNNA}, các {MB} thuộc phần bên trong và {S.MOD['āhārasamuṭṭhānaṃ']}",
    "paripuṇṇaṃ hetupaccayasadisaṃ": f"{C.PARIPUNNA}, giống như {S.cond_name('hetu')}",
    "naadhipatipaccayasadisaṃ, paṭisandhi natthi":
        f"giống như {S.cond_neg_name('adhipati')}, không có {C.PATISANDHI_N}",
    "kusalattike vippayuttapaccayasadisaṃ": f"giống như {S.cond_name('vippayutta')} {M3.IN_KUSALA}",
    "naārammaṇasadisaṃ": f"giống như {S.cond_neg_name('ārammaṇa')}",
    "avasesā hetupaccayasadisā": f"{C.AVASESA} giống như {S.cond_name('hetu')}",
    "imāni padāni anumajjantena anulomaṃ gaṇetabbaṃ":
        f"trong khi rà soát các {C.PADA} này, nên đếm theo {low(A.EXACT['Anulomaṃ.'][:-1])}",
    "Ñatvā gaṇetabbaṃ.": "Nên đếm sau khi đã hiểu rõ.",
    "Evaṃ anumajjantena gaṇetabbaṃ.": f"{cap(C.VERB_EVAM['gaṇetabbaṃ'])} trong khi rà soát.",
    "evaṃ gaṇetabbaṃ": C.VERB_EVAM["gaṇetabbaṃ"],
    "Sahajātavāro paṭiccavārasadiso.": f"{S.SECTION['Sahajātavāro']} giống như {VARA_N['Paṭiccavāro']}.",
    "Nissayavāro paccayasadiso kātabbo.":
        f"{S.SECTION['Nissayavāro']} {C.KATABBA} giống như {VARA_N['Paccayavāro']}.",
    "sampayuttavāro saṃsaṭṭhavārasadiso": f"{VARA_N['Sampayuttavāro']} giống như {VARA_N['Saṃsaṭṭhavāro']}",
    "sabbāni padāni vitthāretabbāni tīṇi, tīṇi":
        f"tất cả các {C.PADA} nên được trình bày chi tiết, {A.TINI}, {A.TINI}",
    "idampi dassanena sadisaṃ": f"phần này cũng giống như {REF_D}",
    "dassanena sadisaṃ kātabbaṃ": f"{C.KATABBA} giống như {REF_D}",
    "dve pañhā kātabbā": f"hai {PANHA} {C.KATABBA}",
}
_note_inner_prev = A.note_inner


def note_inner(t):
    if t.strip() in NOTE_23:
        return NOTE_23[t.strip()]
    return _note_inner_prev(t)


A.note_inner = note_inner
_note_b_prev = B.note_b


def note_b(t):
    if t[1:-1].strip() in NOTE_23:
        return f"({NOTE_23[t[1:-1].strip()]})"
    return _note_b_prev(t)


B.note_b = note_b
_note03_prev = M3.note03


def note03(t):
    m = re.fullmatch(r"\((?P<i>.*)\)(?P<d>\.?)", t.strip())
    if m and m["i"] in NOTE_23:
        return f"({NOTE_23[m['i']]}){m['d']}"
    return _note03_prev(t)


M3.note03 = note03

# ----- condition chains with notes and counts («nissayapaccayā… (…) upanissayapaccayā… tīṇi… purejātapaccayā…»)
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
                out[-1] = ", "                                     # «nahetupaccayā ārammaṇapaccayā» (sample)
            out.append(S.parse_abl(t))
            kind = "A"
        else:
            raise ValueError(f"not a chain token: {t!r} in {text!r}")
        prev = kind
    return "".join(out)


HEAD_RE = re.compile(r"(?P<a>\S+) dhammaṃ (?P<r>\S+) (?P<b>\S+(?: ca \S+ ca)?) (?:dhammo|dhammā) "
                     r"(?:uppajjati|uppajjanti) (?P<c>(?:na|no)?\S+paccayā(?:[^–]*))")


def chain_line(nt, name):
    """«A dhammaṃ <rel> B dhammo uppajjati <chain with notes / counts>.» (no dash)"""
    dot = "." if nt.endswith(".") else ""
    m = HEAD_RE.fullmatch(nt[:-1] if dot else nt)
    if not m or not re.fullmatch(VARA_PALI[name], m["r"]):
        return None
    with C.vara(name):
        out = S.FRAME.format(a=C._acc(m["a"]), b=C._nom(m["b"]), c=chain_any(m["c"]))
    return out + ("" if out.endswith("…") else dot)


VARA_PALI = {k: v["pali"] for k, v in C.VARA.items()}
CUT_NOM = {   # a member cut short by the source; the frame word is completed for the reader (reported)
    "bhāvanāya": S.CAT_NOUN.format(a=BH_V),
    "nevadassanena": S.CAT_NOUN.format(a=N_V),
    "nevadassanena nabhāvanāya": S.CAT_NOUN.format(a=N_V),
}
_piece_prev = C.piece


def piece(p):
    """+ «A dhammaṃ <rel> B» with «dhammo» cut off («… bhāvanāya pahātabbo…pe…», «… bhāvanāya… tīṇi»)"""
    try:
        return _piece_prev(p)
    except (ValueError, KeyError):
        lp = low(p.strip())
        m = re.fullmatch(r"(?P<a>.+?) dhammaṃ paṭicca (?P<b>\S+(?: \S+)?)", lp)
        if m:
            b = CUT_NOM.get(m["b"]) or C._nom(m["b"])
            return S.FRAME.split(" sinh khởi ")[0].format(a=C._acc(m["a"]), b=b)
        raise


C.piece = piece

OPEN_RE = re.compile(r"(?P<a>\S+aṃ)(?: dhammaṃ)?…pe… (?P<rest>(?:na|no)?\S+paccayā – .+)")
SENT_23 = {   # whole sentences of the Paṭicca- … Sampayuttavāra the frame parsers do not cover
    "Utusamuṭṭhānaṃ, asaññasattānaṃ ekaṃ mahābhūtaṃ…pe….":
        cap(S.DIST_ELL.format(x=f"một {MB} {S.MOD['utusamuṭṭhānaṃ']}, {S.MOD['asaññasattānaṃ']}")),
}


def open_line(nt, name):
    """«Aṃ[ dhammaṃ]…pe… naXpaccayā – <distribution>[ (n)]» (the frame cut down to the accusative)"""
    num = ""
    m = re.fullmatch(r"(?P<h>.*?) (?P<n>\(\d+\))", nt)
    if m:
        nt, num = m["h"], " " + m["n"]
    sents = A.split_sents(nt)
    m = OPEN_RE.fullmatch(sents[0])
    if not m:
        return None
    with C.vara(name):
        head = cap(S.PATICCA.format(a=C._acc(m["a"]))) + "…"
    rest = M3.chain_dash(m["rest"], name)
    if rest is None:
        return None
    outs = [head + " " + low(rest[:1]) + rest[1:]]
    for s in sents[1:]:
        outs.append(SENT_23[s] if s in SENT_23 else M3._translate_vara(s, name))
    return " ".join(outs) + num


MID_CHAIN = re.compile(r"(?P<d>.+?)(?P<sep>…pe… |… |, )(?P<c>(?:na|no)?[a-zāīū]+paccayā"
                       r"(?:(?:…(?:pe…)? |, | )(?:na|no)?[a-zāīū]+paccayā)*(?:… (?:tīṇi|dve|ekaṃ))?)")


def dist_run(d, name):
    """a distribution run cut by …pe… (frame pieces allowed), lower-case start"""
    with C.vara(name):
        out = C.fallback_core(C.to_paticca(d, name))
    return low(out[:1]) + out[1:]


def multi_dash(nt, name):
    """«A dhammaṃ <rel> B dhammo uppajjati Xpaccayā – <dist>…pe… Ypaccayā – <dist> …» (several conditions,
    each with its own distribution, in one sentence)"""
    dot = "." if nt.endswith(".") else ""
    parts = (nt[:-1] if dot else nt).split(" – ")
    if len(parts) < 3:
        return None
    m = HEAD_RE.fullmatch(parts[0])
    if not m or not re.fullmatch(VARA_PALI[name], m["r"]):
        return None
    with C.vara(name):
        out = S.FRAME.format(a=C._acc(m["a"]), b=C._nom(m["b"]), c=chain_any(m["c"]))
    for p in parts[1:]:
        mm = MID_CHAIN.fullmatch(p)
        if mm:
            sep = "… " if mm["sep"].startswith("…") else ", "
            out += " – " + dist_run(mm["d"], name) + sep + chain_any(mm["c"])
        elif p is parts[-1]:
            out += " – " + dist_run(p, name)
        else:
            return None
    return out + ("" if out.endswith("…") else dot)


_translate_vara_03 = M3.translate_vara


def translate_vara(t, name):
    """1-03's driver first; the forms new here only where it has no rule"""
    nt = M3.split_dhammadhamma(normalize(t))
    if nt in EXACT_23:
        return EXACT_23[nt]
    try:
        return _translate_vara_03(t, name)
    except (ValueError, KeyError) as e:
        err = e
    for fn in (multi_dash, chain_line, open_line):
        try:
            r = fn(A.normalize(nt), name)
        except (ValueError, KeyError):
            r = None
        if r:
            return r
    raise err


M3.translate_vara = translate_vara

# ================================================================ headings and exact lines
TIKA_HEAD = S.translate_heading_text("Dassanenapahātabbattikaṃ")
M3.HEAD_03.update({
    "Paccayānulomādi": S.ADI.format(x=S.PACCAYA_MODE["Paccayānulomaṃ"]),
    "Natthivigatāvigatapaccayā": M3.HEAD_03["Natthi-vigatāvigatapaccayā"],
})
M3.EXACT_03.update({
    "Dassanenapahātabbattikaṃ niṭṭhitaṃ.": f"{TIKA_HEAD} {S.NITTHITA}.",
})
D_N, BH_N, N_N = (S.CAT_NOUN.format(a=v) for v in (D_V, BH_V, N_V))
SAMS = C.VARA["Saṃsaṭṭhavāro"]["rel"]                             # «hòa lẫn với {a}»
NEG = S.cond_abl
EXACT_23 = {   # Paṭicca- … Sampayuttavāra lines (joined parse form -> Vietnamese)
    # ^7-9-64: several conditions run together, members and nouns cut short (as written)
    joined("Dassanena pahātabbaṃ dhammaṃ saṃsaṭṭho dassanena pahātabbo dhammo uppajjati naadhipatipaccayā… "
           "napurejātapaccayā… napacchājātapaccayā… naāsevanapaccayā… nakammapaccayā… navipākapaccayā… – "
           "nevadassanena nabhāvanāya…pe… najhānapaccayā – pañcaviññāṇaṃ…pe… namaggapaccayā – ahetukaṃ…pe… "
           "nevadassanena nabhāvanāya pahātabbo…pe… navippayuttapaccayā… tīṇi."):
        (cap(SAMS.format(a=D_N)) + f" mà {D_N} sinh khởi "
         + "… ".join(NEG(k, True) for k in ("adhipati", "purejāta", "pacchājāta", "āsevana", "kamma", "vipāka"))
         + f"… – {SAMS.format(a=N_N)}… {NEG('jhāna', True)} – {PANCAVINNANA}… "
         f"{NEG('magga', True)} – {SAMS.format(a=C.BARE_ADJ['ahetukaṃ'])}… {N_N}… {NEG('vippayutta', True)}… "
         f"{A.TINI}."),
}
B_NOTE_SAMKH = B.note_b("(saṃkhittaṃ)")
M3.EXACT_03.update({   # Pañhāvāra sentences (joined parse form)
    # ^7-9-91: the āhāra … sampayutta conditions in one abbreviated run
    B.norm(joined("Dassanena pahātabbo dhammo dassanena pahātabbassa dhammassa āhārapaccayena paccayo (saṃkhittaṃ) "
                  "kabaḷīkāro… satta pañhā… indriyapaccayena paccayo… cakkhundriyañca…pe… rūpajīvitindriyañca …pe… "
                  "satta pañhā jhānapaccayena paccayo… maggapaccayena paccayo… sampayuttapaccayena paccayo.")):
        (f"{cap(D_N)} {B.VERB_GIVES.format(x=B.COND['āhāra'])} {B.CHO.format(o=D_N)} {B_NOTE_SAMKH} thức ăn… "
         f"bảy {PANHA}… {B.VERB_GIVES.format(x=B.COND['indriya'])}… {S.INDRIYA.format(s='mắt')}… và "
         f"năng lực sống thuộc vật chất… bảy {PANHA} {B.VERB_GIVES.format(x=B.COND['jhāna'])}… "
         f"{B.VERB_GIVES.format(x=B.COND['magga'])}… {B.VERB_GIVES.format(x=B.COND['sampayutta'])}."),
})


# ================================================================ line driver (= 1-03 driver)
def build(lines, debug=False):
    return M3.build(lines, debug)


# ================================================================ checks
CROSS_BOOK = [(x, 1) for x in PI1_MATRIX] + [
    ("thuộc phần bên trong", 1), ("sự tham đắm do ý muốn", 2), ("sự chiếm hữu", 2),
    ("sự si mê có sự hoài nghi đi kèm", 1), ("sự si mê có sự xao động đi kèm", 1),
]


def check_cross_book():
    texts = {b: "\n".join(p.read_text(encoding="utf-8") for p in sorted(S.RAILS_DIR[b].glob("*.md")))
             for b in {b for _, b in CROSS_BOOK}}
    missing = [(s, b) for s, b in CROSS_BOOK if s not in texts[b]]
    for s, b in missing:
        print(f"CROSS-BOOK MISSING in pi-{b}: {s}")
    assert not missing
    print(f"2-03 cross-book asserts: {len(CROSS_BOOK)} strings found")


MODEL_CHAPTERS = ("1-01-kusalattika.md", "1-02-vedanattika.md", "1-03-vipakattika.md", "1-04-upadinnattika.md",
                  "1-05-sankilitthattika.md", "2-09-hinattika.md")


def check_model(pali, out_lines):
    """identical Pāli lines (IDs aside) in the finished triplet chapters must have identical Vietnamese"""
    strip = lambda s: S.ID_TAIL.sub("", s)                 # noqa: E731
    model = {}
    for name in MODEL_CHAPTERS:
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
    for i, (n, a), b in diff:
        print(f"MODEL DIFF line {i} ({n}):\n  model: {a}\n  2-03:  {b}")
    print(f"lines identical in Pāli with {len(MODEL_CHAPTERS)} finished chapters: {same}; "
          f"Vietnamese differs: {len(diff)}")
    return diff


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
    M3.check_cross_book()
    M5.check_cross_book()
    check_cross_book()
    out_lines = [unicodedata.normalize("NFC", x) for x in out_lines]
    text = "\n".join(out_lines)
    assert len(out_lines) == len(pali)
    assert all(bool(a.strip()) == bool(b.strip()) for a, b in zip(pali, out_lines))
    diff = check_model(pali, out_lines)
    probs = S.check_lines(pali, text, "2-03")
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
