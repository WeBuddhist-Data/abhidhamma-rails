# -*- coding: utf-8 -*-
"""pi-7 Vietnamese zero-shot, chapter 1-04-upadinnattika (the triplet on what is produced by kamma, whole chapter).

The Paṭicca … Sampayutta vāras run through family A / C (build_1-01A_vi, build_1-01C_vi: C swaps A's relation
templates per vāra); the Pañhāvāro runs through family B (build_1-01B_vi).  This builder only adds, in memory:
  * the three upādinna-triplet members (pi-1 matrix ^1-M1-4) to the category, adjective, noun-phrase and LEX tables;
  * the phrases and notes new in this chapter (listed in notes-1-04.md).
Generic helpers that 1-03 (build_1-03_vi, vipāka triplet, built at the same time) also needed are copied here with
the same strings (not imported: that builder registers its own triplet in the shared tables).  No other file is
edited.

    python -I -X utf8 -B build_1-04_vi.py           writes AI_translation/vietnamese/…/1-04-upadinnattika.md
    python -I -X utf8 -B build_1-04_vi.py --debug   prints the lines no rule covers (writes nothing)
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

NAME = "1-04-upadinnattika.md"
PALI = S.PALI_DIR / NAME
OUT = S.OUT_DIR / NAME
MODELS = ["1-01-kusalattika.md", "1-02-vedanattika.md", "1-03-vipakattika.md"]   # identical Pāli = identical Vi
BUILDER_1_03 = HERE / "build_1-03_vi.py"

# ================================================================ the upādinna triplet (pi-1 matrix ^1-M1-4)
MEM = {   # category key -> pi-1 matrix wording after «Các hiện tượng »
    "upādinnupādāniya": "do nghiệp tạo ra và là đối tượng của sự bám víu",
    "anupādinnupādāniya": "không do nghiệp tạo ra nhưng là đối tượng của sự bám víu",
    "anupādinnaanupādāniya": "không do nghiệp tạo ra và không phải là đối tượng của sự bám víu",
}
KEYS = list(MEM)
STEM = {k: k[:-1] for k in MEM}                           # upādinnupādāniy …
PI1_MATRIX = [f"({l}) Các hiện tượng {MEM[k]}" for l, k in zip("abc", MEM)]
K, MB, VAT = S.KHANDHA, S.MAHABHUTA, S.VATTHU
AHETUKA = S.X_ADJ["ahetukaṃ vipākābyākataṃ kiriyābyākataṃ"].split(", ")[0]   # «không có gốc rễ»
assert AHETUKA == "không có gốc rễ"
KUSALA_W = S.CAT["kusala"]                                # thiện
VIPAKA_W = "là quả của nghiệp"                            # vipāka (pi-1 matrix; = build_1-03 MEM["vipāka"])
COMBO = "{a}, {m}"                                        # two qualifiers: «không có gốc rễ, …» (1-02 / 1-03 AHETUKA)
NANAKKHANIKA = B.LABELS["nānākkhaṇikā"]                   # «khác thời điểm» (B label, here an adjective)
LOAI = "loại {m}"                                         # a kind of matter qualified by one or two members
KAYA = "thân thuộc {l}"                                   # Xssa kāyassa
KAYA_P = "thân này đã sinh ra trước, thuộc {l}"           # purejātassa imassa Xssa kāyassa (sample «thân này đã sinh ra trước»)
assert KAYA_P.startswith(B.LEX["purejātassa imassa kāyassa"][1])
KABALI = "thức ăn trong vai trò dưỡng chất"               # kabaḷīkāro āhāro (pi-1; = B)
assert B.LEX["kabaḷīkāro āhāro"][1] == KABALI
KABALI_M = KABALI + " thuộc {l}"                          # X kabaḷīkāro āhāro
RUPAJIVITA = B.LEX["rūpajīvitindriyaṃ"][1]                # năng lực sống thuộc vật chất


def loai(keys):
    return join_and(LOAI.format(m=MEM[k]) for k in keys)


S.CAT.update(MEM)
for _k, _st in STEM.items():
    _v = MEM[_k]
    S.ACC[_st + "aṃ"] = _k
    S.ACC[_st + "añca"] = _k
    S.NOM[_st + "o"] = _k
    # adjectives before khandha (A.X_ADJ): «một khối do nghiệp tạo ra …», «các khối không do nghiệp tạo ra …»
    A.X_ADJ[_st + "aṃ"] = _v
    A.X_ADJ[_st + "e"] = _v
    for _pre, _w in (("ahetuk", AHETUKA), ("kusal", KUSALA_W), ("vipāk", VIPAKA_W)):
        A.X_ADJ[f"{_pre}aṃ {_st}aṃ"] = COMBO.format(a=_w, m=_v)
        A.X_ADJ[f"{_pre}e {_st}e"] = COMBO.format(a=_w, m=_v)
        A.Y_NP[f"{_pre}ā {_st}ā khandhā"] = f"các {K} {COMBO.format(a=_w, m=_v)}"
    A.Y_NP[f"{_st}ā khandhā"] = f"các {K} {_v}"
    A.Y_NP[f"{_st}ā cetanā"] = A.CETANA.format(a=_v)
    A.Y_NP[f"kusalā {_st}ā cetanā"] = A.CETANA.format(a=COMBO.format(a=KUSALA_W, m=_v))
    A.Y_NP[f"{_st}ā kusalā cetanā"] = A.CETANA.format(a=COMBO.format(a=KUSALA_W, m=_v))   # same, Pāli order varies
    A.Y_NP[f"{_st}ā adhipati"] = f"yếu tố chủ đạo {_v}"                                  # = B «Xādhipati»
    A.Y_NP[_st + "o"] = S.CAT_NOUN.format(a=_v)              # bare category after …pe… (^7-5-4)
for _s in S.SENSE:   # cakkhuviññāṇasahagataṃ … (= build_1-03)
    A.X_ADJ.setdefault(f"{_s[0]}viññāṇasahagataṃ", f"có {C.VINNANA.format(s=_s[3])} đi kèm")

# numbers new in these counts
NUMW_NEW = {"ekā": "một", "tisso": "ba", "cuddasa": "mười bốn", "tevīsa": "hai mươi ba",
            "tevīsati": "hai mươi ba", "catuvīsati": "hai mươi bốn", "vīsati": "hai mươi",
            "bāvīsati": "hai mươi hai"}
for _n, _v in NUMW_NEW.items():
    S.NUMW.setdefault(_n, _v)
for _n in ("dasa", "ekādasa", "dvādasa", "sattarasa"):
    A.NUM.add(_n)
for _n in ("ekā", "cuddasa", "tevīsa", "tevīsati", "catuvīsati", "vīsati", "bāvīsati", "dasa", "ekādasa",
           "dvādasa", "sattarasa"):
    B.NUM.setdefault(_n, S.NUMW[_n])

# ================================================================ slips (rendered as meant; listed in the notes)
SLIPS = [
    ("tayokhandhā", "tayo khandhā"),                                                   # ^7-5-24 space
    ("khandhe paṭicca vatthu, vatthuṃ khandhā;", "khandhe paṭicca vatthu, vatthuṃ paṭicca khandhā;"),   # ^7-5-1 gapped
    ("nasamanantarapaccayā…. naaññamañña", "nasamanantarapaccayā… naaññamañña"),       # ^7-5-16 stray full stop
    ("Vatthu anupādinnupādāniyaṃ khandhānaṃ", "Vatthu anupādinnupādāniyānaṃ khandhānaṃ"),   # ^7-5-82 case
    ("pakatūnissayo", "pakatūpanissayo"),                                               # ^7-5-63 spelling
    ("assādenti abhinandati;", "assādenti abhinandanti;"),                             # ^7-5-52 / -53 number
    # commas between the three absolutives (the Vietnamese DANA has them anyway; = 1-02 PROTECT)
    ("dānaṃ datvā, sīlaṃ samādiyitvā, uposathakammaṃ katvā", "dānaṃ datvā sīlaṃ samādiyitvā uposathakammaṃ katvā"),
]


def normalize(t):
    for a, b in SLIPS:
        t = t.replace(a, b)
    return t


# ================================================================ notes new in this chapter
IN_KUSALA = "trong " + low(S.translate_heading_text("Kusalattikaṃ"))        # kusalattike «trong bộ ba về thiện»
OF_KUSALA = "của " + low(S.translate_heading_text("Kusalattikaṃ"))          # kusalattikassa (= 1-02)
UPADINNATTIKA = low(S.TIKA_NAME.format(x=S.TIKA_X["Upādinna"]))             # bộ ba về những gì do nghiệp tạo ra
GANANA = C.GANANA                                                          # «cách đếm»
GANANA_X = {   # what is counted / expounded in the 1-01 model (= build_1-03 GANANA_X where shared)
    "gaṇanā": GANANA,
    "paccanīyagaṇanā": f"{GANANA} theo {low(A.EXACT['Paccanīyaṃ.'][:-1])}",
    "anulomapaccanīyagaṇanā": low(A.EXACT["Anulomapaccanīyagaṇanā."][:-1]),
    "paccanīyānulomagaṇanā": f"{GANANA} theo {low(A.EXACT['Paccanīyānulomaṃ.'][:-1])}",
    "paṭiccagaṇanā": f"{GANANA} {C.in_vara('paṭiccavāre')}",               # = C «paṭiccavāragaṇanā»
    "paṭiccavāro": low(S.SECTION["Paṭiccavāro"]),
    "paccanīyavāro": f"mục theo {low(A.EXACT['Paccanīyaṃ.'][:-1])}",       # mục theo chiều nghịch
}
assert GANANA_X["paccanīyagaṇanā"] == "cách đếm theo chiều nghịch"
assert GANANA_X["paccanīyānulomagaṇanā"] == "cách đếm theo chiều nghịch rồi thuận"
DONE = {"gaṇitaṃ": "đã được đếm", "gaṇitā": "đã được đếm", "vitthāritaṃ": "đã được trình bày chi tiết",
        "vitthāritā": "đã được trình bày chi tiết", "vitthārito": "đã được trình bày chi tiết",
        "vibhattā": "đã được phân tích"}                    # vibhatta (1-03 vibhajitabbāni «nên được phân tích»)
THEN = {"gaṇetabbaṃ": "nên đếm như vậy", "gaṇetabbā": "nên đếm như vậy",
        "vitthāretabbaṃ": "nên được trình bày chi tiết như vậy", "vitthāretabbā": "nên được trình bày chi tiết như vậy",
        "vitthāretabbo": "nên được trình bày chi tiết như vậy"}
assert THEN["gaṇetabbaṃ"] == C.VERB_EVAM["gaṇetabbaṃ"] and THEN["vitthāretabbaṃ"] == C.VERB_EVAM["vitthāretabbaṃ"]
SAJJHAYA = " theo lối tụng đọc"                             # sajjhāyamaggena (= 1-02 / sample vācanāmaggena)
YATHA_K = re.compile(r"Yathā (?P<k>kusalattike|kusalattikassa) (?P<x>.+?)(?P<sj> sajjhāyamaggena)?"
                     r"(?: (?P<d>gaṇitaṃ|gaṇitā|vitthāritaṃ|vitthāritā|vitthārito|vibhattā))?,?"
                     r" evaṃ (?P<v>gaṇetabbaṃ|gaṇetabbā|vitthāretabbaṃ|vitthāretabbā|vitthāretabbo)\.")
ASAMMUYHA = "mà không nhầm lẫn"                            # asammohantena (= 1-02 asammuyhantena)
GAMBHIRA = "sâu xa"                                        # gambhīra (sample sugambhīrā «vô cùng sâu xa»)
SUKHUMATARA = "vi tế hơn"                                  # sukhumatara (pi-1 sukhuma «vi tế»)
VITTHARENA = "nên đếm một cách chi tiết"                   # vitthārena gaṇetabbaṃ
NOTE_04 = {   # inner text -> Vietnamese inner text
    "hetupaccayasadisā nava": f"giống như {S.cond_name('hetu')}, {C.CASES.format(n=S.NUMW['nava'])}",
    "paṭisandhi paripuṇṇaṃ": f"{C.PATISANDHI_N} {C.PARIPUNNA}",
    "Ekā pañhā.": f"{cap(B.NUM['ekā'])} {A.PANHA}.",
    "Catuvīsatipaccayā vitthāretabbā, avigatapaccayā.":
        f"{cap(S.NUMW['catuvīsati'])} {S.PACCAYA} nên được trình bày chi tiết, {S.cond_abl('avigata')}.",
    "vitthārena gaṇetabbaṃ": VITTHARENA,
    "Vitthārena gaṇetabbaṃ.": cap(VITTHARENA) + ".",
    ("Yathā kusalattikassa gaṇanā sajjhāyamaggena gaṇitā, evaṃ gaṇetabbā. Kusalattikassa gaṇanato upādinnattike "
     "gaṇanā gambhīrā sukhumatarā ca, evaṃ kātūna asammohantena gaṇetabbaṃ."):
        (f"Như {GANANA} {OF_KUSALA} {DONE['gaṇitā']}{SAJJHAYA}, {THEN['gaṇetabbā']}. So với {GANANA} {OF_KUSALA}, "
         f"{GANANA} trong {UPADINNATTIKA} thì {GAMBHIRA} và {SUKHUMATARA}, sau khi làm như vậy, nên đếm {ASAMMUYHA}."),
}
VARO_SADISO = re.compile(r"(?P<x>\S+)vāropi (?P<y>\S+)vāropi sadiso(?P<d>\.?)")   # (Paṭiccavāropi sahajātavāropi sadiso.)
# «Cả … và …» (not the family-A «Cả … lẫn …»): «mục về sự hòa lẫn lẫn mục …» would double «lẫn»
VARO_SADISO_VI = "Cả {x} và {y} đều giống nhau"


def yatha_kusala(t):
    """(Yathā kusalattike / kusalattikassa X [sajjhāyamaggena] [gaṇitā …], evaṃ gaṇetabbaṃ / vitthāretabbaṃ.)"""
    m = YATHA_K.fullmatch(t)
    if not m or m["x"] not in GANANA_X:
        return None
    x, sj = GANANA_X[m["x"]], SAJJHAYA if m["sj"] else ""
    done = DONE[m["d"]] if m["d"] else ""
    if m["k"] == "kusalattikassa":                        # genitive (= 1-02): «X của bộ ba về thiện đã được …»
        body = f"{x} {OF_KUSALA}" + (f" {done}" if done else "") + sj
    else:                                                 # locative (= 1-03): «X đã được … trong bộ ba về thiện»
        body = x + (f" {done}" if done else "") + sj + f" {IN_KUSALA}"
    return f"Như {body}, {THEN[m['v']]}."


def note_inner_04(t):
    """notes new in this chapter"""
    t = t.strip()
    if t in NOTE_04:
        return NOTE_04[t]
    y = yatha_kusala(t)
    if y:
        return y
    m = VARO_SADISO.fullmatch(t)
    if m:
        x, y = (low(S.SECTION[cap(w) + "vāro"]) for w in (m["x"], m["y"]))
        return VARO_SADISO_VI.format(x=x, y=y) + m["d"]
    m = re.fullmatch(rf"(?P<y>{S.STEMS_RE})sadisaṃ(?P<d>\.?)", t)    # bare condition stem: anantarasadisaṃ (= 1-03)
    if m:
        return low(S.SADISA_ONLY.format(y=S.cond_name(m["y"]))[1:-2]) + m["d"]
    raise KeyError(t)


_note_inner_C = A.note_inner                               # C's (which falls back to A's)


def note_inner(t):
    try:
        return note_inner_04(t)
    except KeyError:
        pass
    try:
        return _note_inner_C(t)
    except (ValueError, KeyError):
        parts = re.split(r"(?<=\.) ", t.strip())
        if len(parts) < 2:
            raise
        return " ".join(note_inner(x) for x in parts)


A.note_inner = note_inner


def note04(t):
    """'(…)' or '(…).' -> Vietnamese (B's note_b for its own forms)"""
    m = re.fullmatch(r"\((?P<i>.*)\)(?P<d>\.?)", t.strip())
    if not m:
        raise ValueError(f"not a note: {t!r}")
    if re.fullmatch(r"\d+", m["i"]):
        return t.strip()
    try:
        return A.note(t.strip())
    except (ValueError, KeyError):
        return B.note_b(f"({m['i']})") + m["d"]


# ================================================================ family A / C extensions
_x_phrase_C = A.x_phrase
_dist_sub_C = A.dist_sub
_cond_chain_A = A.cond_chain


def cond_chain(text):
    """A.cond_chain + notes between / after the conditions («naadhipatipaccayā (paṭisandhi paripuṇṇaṃ)…»)"""
    if "(" not in text:
        return _cond_chain_A(text)
    out = ""
    for piece in re.split(r"(\([^()]*\))", text.strip()):
        if not piece.strip():
            continue
        if piece.startswith("("):
            out += (" " if out else "") + note04(piece)
            continue
        p = piece.strip()
        lead = p.startswith("…")
        if lead:
            out += "…"
            p = p[1:].strip()
        if p:
            out += (" " if out else "") + _cond_chain_A(p)
    return out


A.cond_chain = cond_chain


def split_sents_a(text):
    """A.split_sents, but no split before a lower-case continuation (= build_1-03)"""
    out = []
    for s in A_split(text):
        if out and s[:1].islower():
            out[-1] = out[-1] + " " + s
        else:
            out.append(s)
    return out


A_split = A.split_sents
A.split_sents = split_sents_a


def dist_sub(item):
    """+ a bare run of modifiers «bāhiraṃ… āhārasamuṭṭhānaṃ… utusamuṭṭhānaṃ» (^7-5-5), a bare «rūpaṃ» (^7-5-36)
    and a note after «X paṭicca…» (^7-5-46 «tayo khandhe nissāya… (saṃkhittaṃ)»: A's DIST_ELL would drop it)"""
    m = re.fullmatch(r"(?P<a>.*…)\s*(?P<n>\([^()]*\))", item.strip())
    if m:
        return dist_sub(m["a"]) + " " + A.note(m["n"])
    words = [w.strip() for w in item.strip().split("…") if w.strip()]
    if words and all(w in A.MOD for w in words):
        return "… ".join(A.MOD[w] for w in words)
    if item.strip() == "rūpaṃ":
        return RUPA
    return _dist_sub_C(item)


RUPA = "vật chất"                                          # rūpaṃ (pi-1 rūpa «vật chất»; end of «… cittasamuṭṭhānaṃ rūpaṃ»)
A.dist_sub = dist_sub

# ----- C's fallback pieces: «A dhammaṃ paṭicca <chain>» and «A dhammaṃ paṭicca <category>» (no «dhammo»)
_piece_C = C.piece
ACC_CHAIN_RE = re.compile(r"(?P<a>.+?) dhammaṃ paṭicca (?P<c>" + C.ABL + r"(?: " + C.ABL + r")*)")
ACC_NOM_RE = re.compile(r"(?P<a>.+?) dhammaṃ paṭicca (?P<b>\S+o)")


def piece(p):
    lp = low(p.strip())
    m = ACC_CHAIN_RE.fullmatch(lp)
    if m:                                                 # «Upādinnupādāniyaṃ dhammaṃ paṭicca nissayapaccayā… nava»
        return f"{cap(C.rel(C._acc(m['a'])))}, {A.cond_chain(m['c'])}"
    m = ACC_NOM_RE.fullmatch(lp)
    if m and m["b"] in S.NOM:                             # «… dhammaṃ paṭicca anupādinnupādāniyo…pe…» (= C HALF)
        return S.FRAME.split(" sinh khởi ")[0].format(a=C._acc(m["a"]), b=C._nom(m["b"]))
    return _piece_C(p)


C.piece = piece

COUNT_START = re.compile(rf"(?:na|no)?(?:{'|'.join(S.COND_LOC)})\s")


def translate_vara(t, name):
    nt = normalize(t)
    m = re.fullmatch(r"(?P<h>.*…) (?P<n>\(\d+\))(?P<d>\.?)", nt)     # «…pe… (1)» / «…pe… (1).»
    if m:
        return translate_vara(m["h"], name) + " " + m["n"] + m["d"]
    m = re.fullmatch(r"(?P<f>.+? uppajj(?:ati|anti) " + C.ABL + r"); (?P<d>.+?)\.(?P<n> \(\d+\))?", nt)
    if m:                                                 # ^7-5-41 «… navipākapaccayā; vatthuṃ paccayā …» (no dash)
        frame = C.translate_text(m["f"] + ".", name)[:-1]
        with C.vara(name):
            dist = A.distribution(C.to_paticca(m["d"], name))
        return f"{frame}; {dist}." + (m["n"] or "")
    sents = A.split_sents(A.normalize(C.normalize(nt)).strip())
    if len(sents) > 1 and any(COUNT_START.match(low(s)) for s in sents[1:]):
        # ^7-5-50: a frame, a note and a count line in one line
        return " ".join(translate_vara(s, name) for s in sents)
    if re.fullmatch(r"\(.*\)\.?", nt) and not re.search(r"\S+ dhammaṃ", nt):
        return note04(nt)
    if COUNT_START.match(low(nt)) and "dhammaṃ" not in nt:
        return C.count_line(nt)
    return C.translate_text(nt, name)


# ================================================================ family B extensions (Pañhāvāro)
def nomf(k):
    return STEM[k] + "o"


def datf(k):
    return STEM[k] + "assa"


for _k, _st in STEM.items():
    _v = MEM[_k]
    noun = S.CAT_NOUN.format(a=_v)
    B.nom(f"{_st}o dhammo", noun, True)
    B.dat(f"{_st}assa dhammassa", noun)
    B.nom(f"{_st}ā hetū", f"các gốc rễ {_v}")
    B.nom(f"{_st}o eko khandho", f"một {K} {_v}", True)
    B.nom(f"vipāko {_st}o eko khandho", f"một {K} {COMBO.format(a=VIPAKA_W, m=_v)}", True)
    B.nom(f"{_st}ā khandhā", f"các {K} {_v}")
    B.nom(f"vipākā {_st}ā khandhā", f"các {K} {COMBO.format(a=VIPAKA_W, m=_v)}")
    B.nom(f"{_st}ādhipati", f"yếu tố chủ đạo {_v}", True)
    B.nom(f"{_st}ā cetanā", f"chủ ý {_v}", True)
    B.nom(f"{_st}ā kusalā cetanā", f"chủ ý {COMBO.format(a=KUSALA_W, m=_v)}", True)
    B.nom(f"nānākkhaṇikā {_st}ā cetanā", f"chủ ý {COMBO.format(a=NANAKKHANIKA, m=_v)}", True)
    B.nom(f"{_st}ā āhārā", f"các dưỡng chất {_v}")
    B.nom(f"{_st}ā indriyā", f"các năng lực {_v}")
    B.nom(f"{_st}āni jhānaṅgāni", f"các chi phần của tầng thiền {_v}")
    B.nom(f"{_st}āni maggaṅgāni", f"các chi phần của con đường {_v}")
    B.nom(f"purimā purimā {_st}ā khandhā", f"các {K} {_v} trước, trước nữa")
    B.dat(f"pacchimānaṃ pacchimānaṃ {_st}ānaṃ khandhānaṃ", f"các {K} {_v} sau, sau nữa")
    B.nom(f"pacchājātā {_st}ā khandhā", f"các {K} {_v} sinh ra sau")
    B.nom(f"{_st}ā khandhā ca mahābhūtā ca", f"các {K} {_v} và các {MB}")
    B.nom(f"{_st}o eko khandho ca vatthu ca", f"một {K} {_v} và {VAT}", True)
    B.nom(f"{_st}ā khandhā ca rūpajīvitindriyañca", f"các {K} {_v} và {RUPAJIVITA}")
    B.dat(f"{_st}ānaṃ khandhānaṃ", f"các {K} {_v}")
    B.dat(f"vipākānaṃ {_st}ānaṃ khandhānaṃ", f"các {K} {COMBO.format(a=VIPAKA_W, m=_v)}")
    B.nom(f"{_st}ā saddhā", f"{B.QUALITIES['saddh']} {_v}", True)
    B.dat(f"{_st}āya saddhāya", f"{B.QUALITIES['saddh']} {_v}")
    B.nom(f"{_st}o kabaḷīkāro āhāro", KABALI_M.format(l=loai([_k])), True)
    B.dat(f"{_st}assa kāyassa", KAYA.format(l=loai([_k])))
    B.dat(f"purejātassa imassa {_st}assa kāyassa", KAYA_P.format(l=loai([_k])))
    B.dat(f"purejātassa imassa {_st}assa ca kāyassa", KAYA_P.format(l=loai([_k])))   # ^7-5-84 «… ca kāyassa»
    for _s, _ay, _ind, _w, _oay, _ow in B.SENSES:
        B.nom(f"{_st}aṃ {_oay}", f"{S.AYATANA.format(s=_ow)} {_v}", True)
        B.nom(f"{_st}aṃ {_oay[:-1]}ñca {_ay[:-1]}ñca",
              f"{S.AYATANA.format(s=_ow)} {_v} và {S.AYATANA.format(s=_w)}", True)
        B.nom(f"{_st}aṃ {_oay[:-1]}ñca vatthu ca", f"{S.AYATANA.format(s=_ow)} {_v} và {VAT}", True)
    B.nom(f"{_st}aṃ ekaṃ mahābhūtaṃ", f"một {MB} {_v}", True)
    B.ACC[f"{_st}e khandhe"] = f"các {K} {_v}"
    for _o in ("rūpe", "sadde", "gandhe", "rase", "phoṭṭhabbe"):
        B.ACC[f"{_st}e {_o}"] = f"{B.ACC[_o]} {_v}"
    for _q in ("saddhaṃ", "sīlaṃ", "rūpaṃ"):
        B.ACC[f"{_st}aṃ {_q}"] = f"{B.ACC.get(_q, 'hình sắc')} {_v}"
    B.SAMANGI_C[_k] = _v
# two or three categories (subject «A ca B ca dhammā», dative «Assa ca Bssa ca [dhammassa]»), body, nutriment
for _a in KEYS:
    for _b in KEYS:
        if _a == _b:
            continue
        B.nom(f"{nomf(_a)} ca {nomf(_b)} ca dhammā", S.cats_vi([_a, _b]))
        B.dat(f"{datf(_a)} ca {datf(_b)} ca dhammassa", S.cats_vi([_a, _b]))
        B.dat(f"{datf(_a)} ca {datf(_b)} ca kāyassa", KAYA.format(l=loai([_a, _b])))
        B.dat(f"purejātassa imassa {datf(_a)} ca {datf(_b)} ca kāyassa", KAYA_P.format(l=loai([_a, _b])))
        B.nom(f"{nomf(_a)} ca {nomf(_b)} ca kabaḷīkāro āhāro", KABALI_M.format(l=loai([_a, _b])), True)
        B.nom(f"{STEM[_a]}ā khandhā ca {nomf(_b)} kabaḷīkāro āhāro ca",
              f"các {K} {MEM[_a]} và {KABALI_M.format(l=loai([_b]))}")
        B.nom(f"{STEM[_a]}ā khandhā ca {nomf(_b)} kabaḷīkāro āhāro ca rūpajīvitindriyañca",
              f"các {K} {MEM[_a]}, {KABALI_M.format(l=loai([_b]))} và {RUPAJIVITA}")
        B.nom(f"{STEM[_a]}ā khandhā ca {nomf(_a)} kabaḷīkāro āhāro ca rūpajīvitindriyañca",
              f"các {K} {MEM[_a]}, {KABALI_M.format(l=loai([_a]))} và {RUPAJIVITA}")   # ^7-5-86 as written
B.nom(" ca ".join(nomf(k) for k in KEYS) + " ca dhammā", S.cats_vi(KEYS))
B.dat(" ca ".join(datf(k) for k in KEYS) + " ca dhammassa", S.cats_vi(KEYS))
for _ar, _arv in B.ARUPA:
    B.dat(f"{_ar}vipākassa", f"hiện tượng là quả của nghiệp thuộc {_arv}")   # = build_1-03 (B «…vipākassa ca»)
for _s, _ay, _ind, _w, _oay, _ow in B.SENSES:
    B.nom(f"{_s}viññāṇaṃ", C.VINNANA.format(s=_w), True)                  # = build_1-03
B.nom("pañcaviññāṇaṃ", "năm loại thức", True)                             # pi-5 «năm loại thức» (= build_1-03)
B.dat("pañcannaṃ viññāṇānaṃ", "năm loại thức")
B.nom("vipākamanodhātu", f"{S.MANODHATU} là quả của nghiệp", True)       # pi-1 (= 1-02 / 1-03)
B.dat("vipākamanodhātuyā", f"{S.MANODHATU} là quả của nghiệp")
B.nom("vipākamanoviññāṇadhātu", f"{S.MANOVINNANADHATU} là quả của nghiệp", True)
B.dat("vipākamanoviññāṇadhātuyā", f"{S.MANOVINNANADHATU} là quả của nghiệp")
B.dat("kiriyamanoviññāṇadhātuyā", f"{S.MANOVINNANADHATU} mang tính chức năng")
B.nom("kusalākusalaṃ kammaṃ", S.SUBJ["kusalākusalaṃ kammaṃ"], True)      # sample «nghiệp thiện và bất thiện» (= 1-03)
B.nom("phalaṃ", B.PHALA, True)                                            # = 1-02
B.nom("phalasamāpatti", B.PHALASAMAPATTI, True)
B.LEX["ariyānaṃ"] = ("GEN", "của các bậc thánh")                          # ariyā «các bậc thánh» (1-02, pi-2)
B.LEX["nirodhā vuṭṭhahantassa"] = ("PRE", B.NIRODHA_VUTTHA)               # ^7-5-56 (cut off by «…»)
B.dat("dutiyassa", "thứ hai")                                             # «dutiyassa…pe…» (noun cut off)
_MODS3 = ("bāhiraṃ", "āhārasamuṭṭhānaṃ", "utusamuṭṭhānaṃ")
B.nom("… ".join(_MODS3) + " ekaṃ mahābhūtaṃ", f"một {MB} " + "… ".join(S.MOD[_m] for _m in _MODS3), True)
B.LEX["āhāraṃ"] = ("LABEL", B.LABELS["āhāraṃ"])                           # ^7-5-86 «…pe… āhāraṃ… X» (label cut short)
B.LEX_KEYS[:] = sorted(B.LEX, key=len, reverse=True)

ARIYA = "các bậc thánh"                                                   # ariyā (= 1-02 ARIYA)
KUSALAKUSALA = S.CAT_NOUN.format(a=S.PADA_X["Kusalākusala"])              # «hiện tượng thiện và bất thiện» (= 1-02 / 1-03)
NIRUDDHE = f"khi {KUSALAKUSALA} đã chấm dứt"                              # kusalākusale niruddhe (= build_1-03)
TADARAMMANA = "theo cách lấy cùng đối tượng ấy"                           # tadārammaṇatā (B)
B.CLAUSE.update({
    "kusalākusale niruddhe vipāko tadārammaṇatā uppajjati": f"{NIRUDDHE}, quả của nghiệp sinh khởi {TADARAMMANA}",
})
assert B.CLAUSE["kusale niruddhe vipāko tadārammaṇatā uppajjati"].endswith(
    f"quả của nghiệp sinh khởi {TADARAMMANA}")
for _k, _st in STEM.items():
    for _n in ("passati", "passanti"):
        B.CLAUSE[f"dibbena cakkhunā {_st}aṃ rūpaṃ {_n}"] = f"thấy hình sắc {MEM[_k]} bằng {B.DIBBACAKKHU}"
B.VERBS.update({"assādeti abhinandati": "thỏa thích, vui thích", "assādenti abhinandanti": "thỏa thích, vui thích",
                "uppannaṃ samāpattiṃ samāpajjanti": B.VERBS["uppannaṃ samāpajjanti"],
                "phalasamāpattiṃ samāpajjati": f"nhập vào {B.PHALASAMAPATTI}"})
B.CLAUSE_RE[:0] = [   # = build_1-03
    (r"(?P<x>.+) garuṃ katvā assādenti abhinandanti", "lấy {x} làm điều trân trọng mà thỏa thích, vui thích"),
    (r"(?P<x>.+) assādenti abhinandanti", "thỏa thích, vui thích với {x}"),
]
_clause_B = B.clause


def clause(c):
    c = c.strip()
    if c.startswith("ariyā "):                            # ariyā … (1-02 «các bậc thánh, …»)
        r = clause(c[len("ariyā "):])
        return ARIYA + (", " if r.startswith(("sau khi", "bằng")) else " ") + r
    return _clause_B(c)


B.clause = clause


# ----- open (abbreviated) pañhā sentences (= build_1-03 gives_open / labels_x / part_open)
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
    if not outs or any(o is None for o in outs):
        return None
    return "… ".join(outs)


def part_open(text):
    t = low(text.strip())
    lab = labels_x(t)
    if lab is not None:
        return lab
    m = re.fullmatch(r"(?P<f>.+?)…pe… (?P<l>.+)", t)
    if m and labels_x(m["l"]) is not None:
        return part_open(m["f"]) + "… " + labels_x(m["l"])
    try:
        return B.part(t)
    except (ValueError, KeyError):
        pass
    try:
        return gives_open(t)
    except (ValueError, KeyError):
        pass
    return B.prose(t)


DAT_ANY = "|".join(re.escape(k) for k in sorted((k for k, v in B.LEX.items() if v[0] == "DAT"
                                                and k.endswith("dhammassa")), key=len, reverse=True))
UDDHARA_RE = re.compile(rf"(?P<s>.+? dhamm[oā]) (?P<o>{DAT_ANY}) (?P<l>[^–]+)")
TINI_RE = re.compile(r"(?P<h>.*?)\s*…(?:pe…)? (?P<n>tīṇi|dve|ekaṃ|ekā)$")
NOTE_END = re.compile(r"(?P<h>.*\S) (?P<n>" + B.NOTE_TOK.pattern + r")$")


def vib_core(body):
    body = body.strip()
    m = NOTE_END.fullmatch(body)
    if m and not body.startswith("("):
        return vib_core(m["h"]) + " " + note04(m["n"])
    m = TINI_RE.fullmatch(body)
    if m:
        return vib_core(m["h"] + "…") + " " + C.CASES.format(n=S.NUMW[m["n"]])
    m = UDDHARA_RE.fullmatch(body)
    if m and labels_x(m["l"]) is not None and "paccay" not in m["l"]:
        return cap(B.UDDHARA.format(s=B.gives_np(m["s"]), o=B.gives_np(m["o"]), l=labels_x(m["l"])))
    trail = body.endswith("…")
    core = re.sub(r"…(?:pe…)?$", "", body) if trail else body
    if not trail:
        try:
            return B.vib_sentence(core)
        except (ValueError, KeyError):
            pass
    if " – " in core:
        left, right = core.split(" – ", 1)
        out = cap(part_open(left)) + " – " + part_open(right)
    else:
        out = cap(part_open(core))
    return out + ("…" if trail else "")


EXACT_04 = {   # ^7-5-62: «Dutiyassa maggassa…pe…» = the start of «dutiyassa maggassa parikammaṃ …» (cut short)
    "Dutiyassa maggassa…pe… tatiyassa maggassa…pe… catutthassa maggassa parikammaṃ catutthassa maggassa "
    "upanissayapaccayena paccayo.":
        "… ".join([cap(B.CHO.format(o=B.MAGGA_N.format(o=dict(B.ORD)["dutiy"]))),
                   B.CHO.format(o=B.MAGGA_N.format(o=dict(B.ORD)["tatiy"])),
                   B.gives("catutthassa maggassa parikammaṃ catutthassa maggassa upanissayapaccayena paccayo")])
        + ".",
}


def vib_sentence(s):
    s = s.strip()
    if s in EXACT_04:
        return EXACT_04[s]
    if re.fullmatch(r"\(\d+\)", s):
        return s
    if re.fullmatch(B.NOTE_TOK.pattern + r"\.?", s):
        return note04(s)
    body, end = (s[:-1], ".") if s.endswith(".") else (s, "")
    out = vib_core(body)
    return out if out.endswith("…") else out + end


def vib_line(text):
    t = B.norm(normalize(text)).strip()
    out = " ".join(vib_sentence(x) for x in B.split_sents(t))
    return out.replace(",…", "…")


B.EXACT_B.update({
    "Anulomaṃ.": A.EXACT["Anulomaṃ."], "Paccanīyaṃ.": A.EXACT["Paccanīyaṃ."],
    "Anulomapaccanīyaṃ.": C.EXACT["Anulomapaccanīyaṃ."], "Paccanīyānulomaṃ.": A.EXACT["Paccanīyānulomaṃ."],
    "Upādinnattikaṃ niṭṭhitaṃ.": f"{S.TIKA_NAME.format(x=S.TIKA_X['Upādinna'])} {S.NITTHITA}.",   # 2-09 / B frame
})


def count_line_b(text):
    t = normalize(text).strip()
    if re.fullmatch(r"\(.*\)\.?", t):
        return note04(t)
    return " ".join(note04(x) if re.fullmatch(r"\(.*\)\.?", x) else B.count_line(x)
                    for x in B.split_sents(B.norm(t)))


# ================================================================ headings
HEAD_04 = {"Sabhāgaṃ": B.SABHAGA.split(" với ")[0],          # «Phần tương hợp» (= build_1-03)
           "Natthi-vigatāvigatapaccayā": join_and([cap(S.cond_name("natthi")), S.cond_name("vigata"),
                                                   S.cond_name("avigata")])}   # = build_1-03
HEAD_ADI = {f"{cap(k)}paccayādi": S.ADI.format(x=cap(S.cond_name(k))) for k in S.COND}        # = 1-02
HEAD_ADI.update({f"Na{k}paccayādi": S.ADI.format(x=cap(S.cond_neg_name(k))) for k in S.COND})


def heading(t, pan):
    inner = t[1:-1] if t.startswith("*") and t.endswith("*") else None
    m = re.fullmatch(r"(?P<n>\d+-\d+\. )(?P<t>.+)", inner or "")
    if m:                                                 # *1-4. Paccayacatukkaṃ* (digits kept; = 3-06 / 4-10)
        return "*" + m["n"] + heading("*" + m["t"] + "*", pan)[1:]
    if inner in HEAD_04:
        return "*" + HEAD_04[inner] + "*"
    if inner in HEAD_ADI:
        return "*" + HEAD_ADI[inner] + "*"
    if inner is not None and inner.endswith(".") and inner[:-1] + "." in A.EXACT:   # *Paccanīyaṃ.*
        return "*" + A.EXACT[inner] + "*"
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
    ("năm loại thức", 5), ("Yếu tố ý là quả của nghiệp", 1), ("Yếu tố ý thức là quả của nghiệp", 1),
    ("Yếu tố ý thức mang tính chức năng", 1), ("vi tế", 1),
    ("Các bậc thánh", 2), ("thuộc loại", 1), ("Bộ ba về những gì do nghiệp tạo ra", 2),
]
# strings taken from the approved sample (build_sample_vi), not from pi-1 … pi-6
assert GAMBHIRA in S.VERSE_4                               # «vô cùng sâu xa»
assert ASAMMUYHA in S.EXACT_1_00[next(k for k, v in S.EXACT_1_00.items() if ASAMMUYHA in v)]
SHARED_1_03 = ['NIRUDDHE = f"khi {KUSALAKUSALA} đã chấm dứt"', 'S.SUBJ["kusalākusalaṃ kammaṃ"]', "năm loại thức",
               "hiện tượng là quả của nghiệp thuộc", "lấy {x} làm điều trân trọng mà thỏa thích, vui thích",
               "thỏa thích, vui thích với {x}", "cách đếm theo chiều nghịch", "đã được trình bày chi tiết",
               "Phần tương hợp", '"là quả của nghiệp"']


def check_cross_book():
    texts = {b: "\n".join(p.read_text(encoding="utf-8") for p in sorted(S.RAILS_DIR[b].glob("*.md")))
             for b in {b for _, b in CROSS_BOOK}}
    missing = [(s, b) for s, b in CROSS_BOOK if s not in texts[b]]
    for s, b in missing:
        print(f"CROSS-BOOK MISSING in pi-{b}: {s}")
    assert not missing
    print(f"1-04 cross-book asserts: {len(CROSS_BOOK)} strings found")


def check_1_03():
    """shared new frames: the strings 1-03 set must also be in its builder (alignment report only)"""
    if not BUILDER_1_03.exists():
        print("build_1-03_vi.py not present: no alignment check")
        return
    src = BUILDER_1_03.read_text(encoding="utf-8")
    miss = [s for s in SHARED_1_03 if s not in src]
    print(f"aligned with build_1-03_vi.py: {len(SHARED_1_03) - len(miss)}/{len(SHARED_1_03)} shared strings"
          + (f"; NOT FOUND: {miss}" if miss else ""))


def check_models(pali, out_lines):
    """identical Pāli lines (IDs aside) in the finished triplet chapters must have identical Vietnamese"""
    strip = lambda s: S.ID_TAIL.sub("", s)                 # noqa: E731
    diffs, same = [], 0
    for mname in MODELS:
        mp_path, mv_path = S.PALI_DIR / mname, S.OUT_DIR / mname
        if not mv_path.exists():
            continue
        mp = mp_path.read_text(encoding="utf-8").split("\n")
        mv = mv_path.read_text(encoding="utf-8").split("\n")
        model = {}
        for p, v in zip(mp, mv):
            if p.strip():
                model.setdefault(strip(p), strip(v))
        for i, (p, v) in enumerate(zip(pali, out_lines), 1):
            if p.strip() and strip(p) in model:
                same += 1
                if model[strip(p)] != strip(v):
                    diffs.append((mname, i, model[strip(p)], strip(v)))
    for mname, i, a, b in diffs:
        print(f"MODEL DIFF ({mname}) line {i}:\n  model: {a}\n  1-04:  {b}")
    print(f"lines identical in Pāli with {', '.join(MODELS)}: {same}; Vietnamese differs: {len(diffs)}")
    return diffs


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
    check_1_03()
    out_lines = [unicodedata.normalize("NFC", x) for x in out_lines]
    text = "\n".join(out_lines)
    assert len(out_lines) == len(pali)
    assert all(bool(a.strip()) == bool(b.strip()) for a, b in zip(pali, out_lines))
    diffs = check_models(pali, out_lines)
    probs = S.check_lines(pali, text, "1-04")
    for p in probs[:80]:
        print("PROBLEM", p)
    with open(OUT, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    segs = len(re.findall(r"\^[0-9A-Za-z-]+\s*$", text, flags=re.M))
    print(f"wrote {OUT.name}: {len(text.splitlines())} lines, {segs} segments")
    print("line checks:", "OK" if not probs else f"{len(probs)} problems")
    sys.exit(1 if (probs or diffs) else 0)


if __name__ == "__main__":
    main()
