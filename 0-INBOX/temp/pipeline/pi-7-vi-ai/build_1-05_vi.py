# -*- coding: utf-8 -*-
"""pi-7 Vietnamese zero-shot, chapter 1-05-sankilitthattika (Saṃkiliṭṭhattikaṃ, whole chapter).

Every repeated frame comes from the frame setters (imported, extended in memory only; no other file is edited):
    family A  build_1-01A_vi   Paṭiccavāra frames, distribution phrases, Saṅkhyāvāra count lines, notes
    family C  build_1-01C_vi   fallback parser, notes (extends A)
    family B  build_1-01B_vi   Pañhāvāra frame «A làm điều kiện bằng điều kiện X cho B», LEX, prose clauses,
                               ghaṭanā / pañhā counts, headings
What is new here: the three members of the saṃkiliṭṭha triplet (pi-1 matrix ^1-M1-5) and the phrases built on
them, plus a few notes and clauses this chapter has and 1-01 / 1-02 have not (all in notes-1-05.md).
Shared frames of 2-09 (hīnattika, «… Saṃkiliṭṭhattikasadisaṃ …») are A's frames, which 2-09 already uses.

    python -I -X utf8 -B build_1-05_vi.py           writes AI_translation/vietnamese/…/1-05-sankilitthattika.md
    python -I -X utf8 -B build_1-05_vi.py --debug   prints the lines no rule covers (writes nothing)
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
C = importlib.import_module("build_1-01C_vi")     # family C (imports and extends family A)
A = C.A
S = A.S
B = importlib.import_module("build_1-01B_vi")     # family B
assert B.A is A
cap, low, join_and = S.cap, S.low, S.join_and

NAME = "1-05-sankilitthattika.md"
PALI = S.PALI_DIR / NAME
OUT = S.OUT_DIR / NAME
K, MB, VAT = S.KHANDHA, S.MAHABHUTA, S.VATTHU

# ================================================================ the saṃkiliṭṭha triplet (pi-1 matrix ^1-M1-5)
MEM = {   # category key -> pi-1 matrix wording after «Các hiện tượng »
    "saṃkiliṭṭhasaṃkilesika": "bị phiền não làm vẩn đục và là đối tượng của phiền não",
    "asaṃkiliṭṭhasaṃkilesika": "không bị phiền não làm vẩn đục nhưng là đối tượng của phiền não",
    "asaṃkiliṭṭhaasaṃkilesika": "không bị phiền não làm vẩn đục và không phải là đối tượng của phiền não",
}
PI1_MATRIX = [f"({l}) Các hiện tượng {v}" for l, v in zip("abc", MEM.values())]
STEM = {k: k[:-1] for k in MEM}                            # saṃkiliṭṭhasaṃkilesik …
AHETUKA = "không có gốc rễ"                               # ahetuka (sample / 1-03)
assert S.X_ADJ["ahetukaṃ vipākābyākataṃ kiriyābyākataṃ"].startswith(AHETUKA + ", ")
VIPAKA_C = "là quả của nghiệp, {c}"                       # vipāko / vipākānaṃ + member (comma: the members have «và»)
CETANA_KUSALA = "chủ ý thiện {c}"                         # Xā kusalā cetanā (A.CETANA «chủ ý thiện»)
assert A.CETANA.format(a=S.CAT["kusala"]) == "chủ ý thiện"
ARIYA = "các bậc thánh"                                   # ariyā (= 1-02)

S.CAT.update(MEM)
for _k, _st in STEM.items():
    _v = MEM[_k]
    S.ACC[_st + "aṃ"] = _k
    S.ACC[_st + "añca"] = _k
    S.NOM[_st + "o"] = _k
    A.X_ADJ[_st + "aṃ"] = _v                               # «một khối bị phiền não làm vẩn đục …»
    A.X_ADJ[_st + "e"] = _v                                # «các khối …»
    A.X_ADJ[f"ahetukaṃ {_st}aṃ"] = f"{AHETUKA}, {_v}"      # = 1-03 «không có gốc rễ, …»
    A.Y_NP[f"{_st}ā khandhā"] = f"các {K} {_v}"

# numbers new in these counts (= 1-03)
for _n, _v in {"cuddasa": "mười bốn"}.items():
    S.NUMW.setdefault(_n, _v)
for _n in ("dasa", "dvādasa", "terasa", "cuddasa"):
    A.NUM.add(_n)
B.NUM.update({n: S.NUMW[n] for n in ("cuddasa", "dvādasa", "terasa", "dasa")})

# ================================================================ slips (rendered as meant; listed in the notes)
SLIPS = [
    ("asaṅkiliṭṭhasaṃkilisikassa", "asaṃkiliṭṭhasaṃkilesikassa"),     # ^7-6-28 spelling
    ("vodānaṃ maggassa … anulomaṃ", "vodānaṃ maggassa… anulomaṃ"),     # ^7-6-13 spacing
]


def normalize(t):
    for a, b in SLIPS:
        t = t.replace(a, b)
    return t


# ================================================================ notes new in this chapter
IN_KUSALA = "trong " + low(S.translate_heading_text("Kusalattikaṃ"))        # kusalattike «trong bộ ba về thiện»
GANANA = C.GANANA                                                          # «cách đếm»
GANANA_X = {   # what is counted / analysed in the 1-01 model
    "": "",
    "paccanīyagaṇanā": f"{GANANA} theo {low(A.EXACT['Paccanīyaṃ.'][:-1])}",
    "anulomapaccanīyagaṇanā": low(A.EXACT["Anulomapaccanīyagaṇanā."][:-1]),
    "paccanīyānulomagaṇanā": f"{GANANA} theo {low(A.EXACT['Paccanīyānulomaṃ.'][:-1])}",
}
assert GANANA_X["paccanīyagaṇanā"] == "cách đếm theo chiều nghịch"
assert GANANA_X["anulomapaccanīyagaṇanā"] == "cách đếm theo chiều thuận rồi nghịch"
DONE = {"vibhattaṃ": "đã được phân tích", "vibhattā": "đã được phân tích"}
THEN = {"gaṇetabbaṃ": C.VERB_EVAM["gaṇetabbaṃ"], "vitthāretabbaṃ": C.VERB_EVAM["vitthāretabbaṃ"],
        "vibhajitabbaṃ": "nên được phân tích như vậy"}                  # vibhajati (pi-2 vibhaṅga «Phân tích»)
YATHA_K = re.compile(r"Yathā kusalattike(?: (?P<x>\S+gaṇanā))?(?: (?P<d>vibhattaṃ|vibhattā))?, evaṃ "
                     r"(?P<v>gaṇetabbaṃ|vitthāretabbaṃ|vibhajitabbaṃ)(?P<dot>\.?)")
VARA_LIST = ["Sahajātavāro", "Paccayavāro", "Nissayavāro", "Saṃsaṭṭhavāro", "Sampayuttavāro"]
NOTE_05 = {
    "Sahajātavāropi paccayavāropi nissayavāropi saṃsaṭṭhavāropi sampayuttavāropi vitthāretabbo.":
        cap(join_and([low(S.SECTION[v]) for v in VARA_LIST])) + " cũng nên được trình bày chi tiết.",
}


def yatha_kusala(t):
    """Yathā kusalattike [X] [vibhattaṃ / vibhattā], evaṃ gaṇetabbaṃ / vitthāretabbaṃ / vibhajitabbaṃ."""
    m = YATHA_K.fullmatch(t.strip())
    if not m or (m["x"] or "") not in GANANA_X:
        return None
    x = GANANA_X[m["x"] or ""]
    d = DONE[m["d"]] if m["d"] else ""
    head = " ".join(p for p in (x, d, IN_KUSALA) if p)
    return f"Như {head}, {THEN[m['v']]}{m['dot']}"


def note_inner_05(t):
    t = t.strip()
    if t in NOTE_05:
        return NOTE_05[t]
    y = yatha_kusala(t)
    if y:
        return y
    raise KeyError(t)


_note_inner_C = A.note_inner


def note_inner(t):
    try:
        return note_inner_05(t)
    except KeyError:
        pass
    return _note_inner_C(t)


A.note_inner = note_inner


def note05(t):
    """'(…)' or '(…).' -> Vietnamese"""
    m = re.fullmatch(r"\((?P<i>.*)\)(?P<d>\.?)", t.strip())
    if not m:
        raise ValueError(f"not a note: {t!r}")
    if re.fullmatch(r"\d+", m["i"]):
        return t.strip()
    try:
        return A.note(t.strip())
    except (ValueError, KeyError):
        return B.note_b(f"({m['i']})") + m["d"]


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
    B.nom(f"{_st}ā kusalā cetanā", CETANA_KUSALA.format(c=_v), True)
    B.nom(f"{_st}ā āhārā", f"các dưỡng chất {_v}")
    B.nom(f"{_st}ā indriyā", f"các năng lực {_v}")
    B.nom(f"purimā purimā {_st}ā khandhā", f"các {K} {_v} trước, trước nữa")
    B.dat(f"pacchimānaṃ pacchimānaṃ {_st}ānaṃ khandhānaṃ", f"các {K} {_v} sau, sau nữa")
    B.nom(f"pacchājātā {_st}ā khandhā", f"các {K} {_v} sinh ra sau")
    B.nom(f"{_st}ā khandhā ca mahābhūtā ca", f"các {K} {_v} và các {MB}")
    B.nom(f"{_st}o eko khandho ca vatthu ca", f"một {K} {_v} và {VAT}", True)
    B.nom(f"{_st}ā khandhā ca kabaḷīkāro āhāro ca", f"các {K} {_v} và thức ăn trong vai trò dưỡng chất")
    B.nom(f"{_st}ā khandhā ca rūpajīvitindriyañca", f"các {K} {_v} và năng lực sống thuộc vật chất")
    B.dat(f"{_st}ānaṃ khandhānaṃ", f"các {K} {_v}")
    B.dat(f"vipākānaṃ {_st}ānaṃ khandhānaṃ", f"các {K} {VIPAKA_C.format(c=_v)}")
    B.nom(f"vipāko {_st}o eko khandho", f"một {K} {VIPAKA_C.format(c=_v)}", True)
    B.nom(f"vipākā {_st}ā khandhā", f"các {K} {VIPAKA_C.format(c=_v)}")
    B.ACC[f"{_st}e khandhe"] = f"các {K} {_v}"
    B.ACC[f"vatthuṃ {_st}e khandhe"] = f"{VAT}, các {K} {_v}"
    B.SAMANGI_C[_k] = _v
# two categories (subject «A ca B ca dhammā», dative «Assa ca Bssa ca dhammassa»)
for _a in MEM:
    for _b in MEM:
        if _a != _b:
            B.nom(f"{STEM[_a]}o ca {STEM[_b]}o ca dhammā", S.cats_vi([_a, _b]))
            B.dat(f"{STEM[_a]}assa ca {STEM[_b]}assa ca dhammassa", S.cats_vi([_a, _b]))
B.dat("tiṇṇannaṃ", "ba")                                  # «tiṇṇannaṃ…pe…» (= 1-03)
B.nom("phalaṃ", B.PHALA, True)                            # = 1-02
B.nom("nirodhā vuṭṭhahantassa nevasaññānāsaññāyatanaṃ",
      f"{dict(B.ARUPA)['nevasaññānāsaññāyatana']} {B.NIRODHA_VUTTHA}", True)   # = 1-02
PURIMA_BARE = "các phần trước, trước nữa"                 # «purimā purimā…pe…» (noun cut off by the source)
B.nom("purimā purimā", PURIMA_BARE)
B.LEX["sahajātā"] = ("LABEL", B.LABELS["sahajātā"] + ":")   # «– sahajātā X cetanā …» (= B «purejātaṃ» label)
B.LEX["=19"] = ("NOTE", "=19")                            # ^7-6-21: «=19» in the source, kept as written
B.LEX["ariyānaṃ"] = ("GEN", f"của {ARIYA}")               # maggo ariyānaṃ atthappaṭisambhidāya (= B «arahato»)
B.LEX_KEYS[:] = sorted(B.LEX, key=len, reverse=True)
UPPADETI = "làm phát sinh "                               # Xṃ uppādeti (B VERBS)
B.VERBS.update({
    "phalasamāpattiṃ samāpajjati": f"nhập vào {B.PHALASAMAPATTI}",          # B «uppannaṃ samāpajjati» «nhập vào …»
    "uppannaṃ samāpattiṃ samāpajjanti": B.VERBS["uppannaṃ samāpajjanti"],   # samāpattiṃ spelled out, same sense
})
PROTECT = [("dānaṃ datvā, sīlaṃ samādiyitvā, uposathakammaṃ katvā",      # B DANA has the commas itself
            "dānaṃ datvā sīlaṃ samādiyitvā uposathakammaṃ katvā")]        # (= 1-02 PROTECT)


def uppadeti_list(c):
    """«jhānaṃ… vipassanaṃ… abhiññaṃ uppādeti» = «làm phát sinh tầng thiền… sự thấu suốt… sự hiểu biết trực tiếp»"""
    m = re.fullmatch(r"(?P<x>(?:\S+… )+\S+) uppādeti", c)
    if not m:
        return None
    objs = [B.VERBS[w.rstrip("…") + " uppādeti"][len(UPPADETI):] for w in m["x"].split(" ")]
    return UPPADETI + "… ".join(objs)
B.SUBJ_PREFIX.insert(0, ("ariyā", ARIYA))
B.VERBS.update({"assādeti abhinandati": "thỏa thích, vui thích", "assādenti abhinandanti": "thỏa thích, vui thích",
                "assādenti": "thỏa thích", "assādeti": "thỏa thích"})      # = 1-03
B.CLAUSE_RE[:0] = [
    (r"(?P<x>.+) garuṃ katvā assādenti abhinandanti", "lấy {x} làm điều trân trọng mà thỏa thích, vui thích"),
    (r"(?P<x>.+) assādenti abhinandanti", "thỏa thích, vui thích với {x}"),
]                                                          # = 1-03
SEE_SHORT = "nhìn thấy rõ {x} là vô thường"                # «X aniccato…pe…» (= 1-03)
ARABBHA_SHORT = "khi lấy {x}làm đối tượng, {y}"            # «[taṃ] ārabbha rāgo…pe…» (= 1-03)
ARABBHA_X = "khi lấy {x} làm đối tượng"                   # «X ārabbha…pe…» (what arises cut off)
_clause_B = B.clause


def clause(c):
    c = c.strip()
    m = re.fullmatch(r"(?P<x>.+) aniccato", c)
    if m:
        return SEE_SHORT.format(x=B.acc(m["x"]))
    m = re.fullmatch(r"(?:(?P<x>taṃ) )?ārabbha (?P<y>\S+)", c)
    if m and m["y"] in B.NOMY:
        return ARABBHA_SHORT.format(x=B.ACC["taṃ"] + " " if m["x"] else "", y=B.NOMY[m["y"]])
    m = re.fullmatch(r"(?P<x>\S+) ārabbha", c)
    if m and m["x"] in B.ACC:
        return ARABBHA_X.format(x=B.ACC[m["x"]])
    if c in B.ACC:
        return B.ACC[c]
    if c in B.NOMY:
        return B.NOMY[c]
    u = uppadeti_list(c)
    if u:
        return u
    m = re.fullmatch(r"ariyā (?P<r>cetopariyañāṇena .+)", c)          # «Các bậc thánh, bằng hiểu biết …, biết …»
    if m:
        return f"{ARIYA}, {_clause_B(m['r'])}"
    m = re.fullmatch(r"(?P<x>[^,;]*…[^,;]*?) upanissāya (?P<v>.+)", c)  # «Sīlaṃ… sutaṃ… senāsanaṃ upanissāya …»
    if m:
        try:
            return f"nương tựa vào {B.acc(m['x'])}, {clause(m['v'])}"   # = 1-01 «Nương tựa vào giới hạnh… …, …»
        except (KeyError, ValueError):
            pass
    return _clause_B(c)


B.clause = clause


# ----- open (abbreviated) pañhā sentences: the last clause has no condition phrase («S O…pe…») (= 1-03)
def gives_open(text):
    toks = B.scan(text)
    clauses, cur = [], []
    for t in toks:
        cur.append(t)
        if t[0] == "COND":
            clauses.append(cur)
            cur = []
    if cur:
        clauses.append(cur)
    out, last_sg, gen = [], False, None
    for cl in clauses:
        cond = next((t[1] for t in cl if t[0] == "COND"), None)
        verb = B.VERB_GIVES.format(x=B.COND[cond]) if cond else None
        first_dat = next((i for i, t in enumerate(cl) if t[0] in ("DAT", "DYN")), None)
        joiners = B._dat_runs(cl)
        last_dat = max(joiners) if joiners else first_dat
        for i, t in enumerate(cl):
            typ = t[0]
            if typ == "SEP":
                if (i + 1) in joiners and t[1] in (" ", ", "):
                    continue
                out.append("…" if t[1].startswith("…") else t[1])
            elif typ == "NOM":
                out.append(t[1])
                last_sg = t[2]
            elif typ in ("DAT", "DYN"):
                vi = t[1] if typ == "DAT" else B.SAMP_K.format(k=K, p="nó" if last_sg else "chúng")
                if i in joiners:
                    out.append(joiners[i])
                if i == first_dat and verb:
                    out.append(verb + " ")
                out.append(B.CHO.format(o=vi))
                if gen and i == last_dat:
                    out.append(" " + gen)
                    gen = None
            elif typ == "COND":
                if first_dat is None:
                    out.append(verb)
            elif typ in ("PRE", "LABEL", "NOTE"):
                out.append(t[1])
            elif typ == "GEN":
                gen = t[1]
    s = "".join(out)
    s = re.sub(r" +(?=[.,;…])", "", s)
    return re.sub(r" {2,}", " ", s).strip()


def labels_x(text):
    parts = [p.strip() for p in re.split(r"…(?:pe…)?", text) if p.strip()]
    outs = [B.labels(low(p)) for p in parts]
    if any(o is None for o in outs):
        return None
    return "… ".join(outs)


def part_open(text):
    t = low(text.strip())
    lab = labels_x(t)
    if lab is not None:
        return lab
    try:
        return B.part(t)
    except (ValueError, KeyError):
        pass
    try:
        return gives_open(t)
    except (ValueError, KeyError):
        pass
    return B.prose(t)


TINI_RE = re.compile(r"(?P<h>.*?)\s*…(?:pe…)? (?P<n>tīṇi|dve|ekaṃ)$")
NOTE_END = re.compile(r"(?P<h>.*\S) (?P<n>" + B.NOTE_TOK.pattern + r")$")
UDDHARA_RE = re.compile(r"(?P<s>.+? dhamm[oā]) (?P<o>\S+(?: ca \S+ ca)? dhammassa) (?P<l>[^–]+)")


def vib_core(body):
    body = body.strip()
    m = NOTE_END.fullmatch(body)
    if m and not body.startswith("("):
        return vib_core(m["h"]) + " " + note05(m["n"])
    m = TINI_RE.fullmatch(body)
    if m:
        return vib_core(m["h"] + "…") + " " + C.CASES.format(n=S.NUMW[m["n"]])
    m = UDDHARA_RE.fullmatch(body)
    if m and labels_x(low(m["l"])) is not None and "paccay" not in m["l"]:
        return cap(B.UDDHARA.format(s=B.gives_np(m["s"]), o=B.gives_np(m["o"]), l=labels_x(low(m["l"]))))
    trail = body.endswith("…")
    core = re.sub(r"…(?:pe…)?$", "", body) if trail else body
    if not trail:
        try:
            return B.vib_sentence(core)
        except (ValueError, KeyError):
            pass
    if " – " in core:
        left, right = core.split(" – ", 1)
        out = cap(part_open(left)) + " – " + right_side(right)
    else:
        out = cap(part_open(core))
    return out + ("…" if trail else "")


def right_side(right):
    """the right of « – »; a second label after «…pe…» («…pe… purejātaṃ – cakkhuṃ …», ^7-6-27) starts a new part"""
    m = re.fullmatch(r"(?P<a>.+)…pe… (?P<l>\S+) – (?P<b>.+)", right)
    if m and B.labels(low(m["l"])) is not None:
        return part_open(m["a"]) + "… " + B.labels(low(m["l"])) + " – " + right_side(m["b"])
    return part_open(right)


def vib_sentence(s):
    s = s.strip()
    if re.fullmatch(r"\(\d+\)", s):
        return s
    if re.fullmatch(B.NOTE_TOK.pattern + r"\.?", s):
        return note05(s)
    if s in EXACT_05:
        return EXACT_05[s]
    body, end = (s[:-1], ".") if s.endswith(".") else (s, "")
    out = vib_core(body)
    return out if out.endswith("…") else out + end


def vib_line(text):
    t = B.norm(normalize(text)).strip()
    for a, b in PROTECT:
        t = t.replace(a, b)
    out = " ".join(vib_sentence(x) for x in B.split_sents(t))
    return out.replace(",…", "…")


def count_line_b(text):
    t = normalize(text).strip()
    if t in EXACT_05:
        return EXACT_05[t]
    if re.fullmatch(r"\(.*\)\.?", t):
        return note05(t)
    sents = B.split_sents(B.norm(t))
    return " ".join(EXACT_05[x] if x in EXACT_05 else
                    (note05(x) if re.fullmatch(r"\(.*\)\.?", x) else B.count_line(x)) for x in sents)


# ================================================================ Paṭiccavāra part
def translate_vara(t, name):
    nt = normalize(t)
    if nt in EXACT_05:
        return EXACT_05[nt]
    sents = A.split_sents(A.normalize(nt).strip())
    if len(sents) > 1 and any(x in EXACT_05 or x.startswith("(Yathā") for x in sents):
        return " ".join(translate_vara(x, name) for x in sents)
    if re.fullmatch(r"\(.*\)\.?", nt) and not re.search(r"\S+ dhammaṃ", nt):
        return note05(nt)
    return C.translate_text(nt, name)


# ================================================================ headings and exact lines
VARA_HEAD = join_and([S.SECTION[v] if i == 0 else low(S.SECTION[v]) for i, v in enumerate(VARA_LIST)])
HEAD_05 = {
    "2-6 Sahajāta-paccaya-nissaya-saṃsaṭṭha-sampayuttavāro": "2-6 " + VARA_HEAD,
    "Ghaṭanā": B.GHAT_H,                                   # «Các kết hợp» (B; = 1-03)
    "Samanantarapaccayādi": S.ADI.format(x=cap(S.cond_name("samanantara"))),
    "Jhānapaccayādi": S.ADI.format(x=cap(S.cond_name("jhāna"))),
    "Natthi-vigatāvigatapaccayā": join_and([cap(S.cond_name("natthi")), S.cond_name("vigata"),
                                            S.cond_name("avigata")]),
}
EXACT_05 = {
    "Saṃkiliṭṭhattikaṃ niṭṭhitaṃ.": f"{S.TIKA_NAME.format(x=S.TIKA_X['Saṃkiliṭṭha'])} {S.NITTHITA}.",
    "Paṭṭhānapāḷi paṭhamo bhāgo niṭṭhito.":
        f"Phần thứ {S.BHAGA['Paṭhamo']} của bộ “{S.BOOK_TITLE}” {S.NITTHITA}.",   # harmonise: coordinator part-closing form
    "Anulomaṃ.": A.EXACT["Anulomaṃ."],
    "Paccanīyaṃ.": A.EXACT["Paccanīyaṃ."],
    "Anulomapaccanīyaṃ.": C.EXACT["Anulomapaccanīyaṃ."],
    "Paccanīyānulomaṃ.": A.EXACT["Paccanīyānulomaṃ."],
    "Paṭiccavāro.": A.EXACT["Paṭiccavāro."],
}


def heading(t, pan):
    inner = t[1:-1] if t.startswith("*") and t.endswith("*") else None
    if inner in HEAD_05:
        return "*" + HEAD_05[inner] + "*"
    return B.heading_b(t) if pan else C.translate_heading(t)


# ================================================================ line driver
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
                if inner in C.VARA:
                    name = inner
                if inner == "Pañhāvāro":
                    pan = True
                if pan and inner in ("Vibhaṅgavāro", "Paccanīyuddhāro"):
                    mode = "vib"
                elif pan and inner in ("Saṅkhyāvāro", "Paccayapaccanīyaṃ", "Paccayānulomapaccanīyaṃ",
                                       "Paccayapaccanīyānulomaṃ"):
                    mode = "count"
                out.append(h + heading(t, pan) + sid)
            elif not pan:
                out.append(translate_vara(t, name).replace(",…", "…") + sid)
            elif mode == "vib":
                out.append(vib_line(t) + sid)
            else:
                out.append(count_line_b(t) + sid)
        except (ValueError, KeyError, IndexError, TypeError) as e:
            if not debug:
                raise
            errs.append((i, f"{type(e).__name__}: {str(e)[:220]}"))
            out.append("ERR")
    return out, errs


# ================================================================ checks
CROSS_BOOK = [(x, 1) for x in PI1_MATRIX] + [
    ("bị phiền não làm vẩn đục", 2), ("bậc thánh", 1), ("Các bậc thánh", 2), ("Phân tích", 2),
    ("không có gốc rễ", 1),
]


def check_cross_book():
    texts = {b: "\n".join(p.read_text(encoding="utf-8") for p in sorted(S.RAILS_DIR[b].glob("*.md")))
             for b in {b for _, b in CROSS_BOOK}}
    missing = [(s, b) for s, b in CROSS_BOOK if s not in texts[b]]
    for s, b in missing:
        print(f"CROSS-BOOK MISSING in pi-{b}: {s}")
    assert not missing
    print(f"1-05 cross-book asserts: {len(CROSS_BOOK)} strings found")


def check_model(pali, out_lines):
    """identical Pāli lines (IDs aside) in the model chapter 1-01 and in 1-02 must have identical Vietnamese"""
    strip = lambda s: S.ID_TAIL.sub("", s)                 # noqa: E731
    model = {}
    for name in ("1-01-kusalattika.md", "1-02-vedanattika.md"):
        mp = (S.PALI_DIR / name).read_text(encoding="utf-8").split("\n")
        mv = (S.OUT_DIR / name).read_text(encoding="utf-8").split("\n")
        for p, v in zip(mp, mv):
            if p.strip():
                model.setdefault(strip(p), strip(v))
    same, diff = 0, []
    for i, (p, v) in enumerate(zip(pali, out_lines), 1):
        if p.strip() and strip(p) in model:
            same += 1
            if model[strip(p)] != strip(v):
                diff.append((i, model[strip(p)], strip(v)))
    for i, a, b in diff:
        print(f"MODEL DIFF line {i}:\n  model: {a}\n  1-05: {b}")
    print(f"lines identical in Pāli with 1-01 / 1-02: {same}; Vietnamese differs: {len(diff)}")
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
    check_cross_book()
    out_lines = [unicodedata.normalize("NFC", x) for x in out_lines]
    text = "\n".join(out_lines)
    assert len(out_lines) == len(pali)
    assert all(bool(a.strip()) == bool(b.strip()) for a, b in zip(pali, out_lines))
    diff = check_model(pali, out_lines)
    probs = S.check_lines(pali, text, "1-05")
    # the book title in “…” of the part closing (coordinator rule, = 5-20 QUOTED_OK) is the one quote the Pāli lacks
    _qp = [p for p in probs if p.endswith("quotes pali (0, 0) vs vi (2, 0)")]
    if len(_qp) == 1 and sum(EXACT_05["Paṭṭhānapāḷi paṭhamo bhāgo niṭṭhito."] in x for x in out_lines) == 1:
        probs = [p for p in probs if p not in _qp]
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
