# -*- coding: utf-8 -*-
"""pi-7 Vietnamese zero-shot, chapter 1-03-vipakattika (the triplet on results of action, whole chapter).

The Paṭicca … Sampayutta vāras run through family A / C (build_1-01A_vi, build_1-01C_vi: C swaps A's relation
templates per vāra); the Pañhāvāro runs through family B (build_1-01B_vi).  This builder only adds, in memory:
  * the three vipāka-triplet members (pi-1 matrix ^1-M1-3) to the category, adjective, noun-phrase and LEX tables;
  * the few phrases and notes new in this chapter (abbreviated pañhā sentences, «sota… ghāna…», notes «Yathā
    kusalattike …», «(Satta pañhā)», «sabhāgaṃ» / «ghaṭanā» headings …), listed in notes-1-03.md.
No other file is edited.

    python -I -X utf8 -B build_1-03_vi.py           writes AI_translation/vietnamese/…/1-03-vipakattika.md
    python -I -X utf8 -B build_1-03_vi.py --debug   prints the lines no rule covers (writes nothing)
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

NAME = "1-03-vipakattika.md"
PALI = S.PALI_DIR / NAME
OUT = S.OUT_DIR / NAME
MODEL_PALI = S.PALI_DIR / "1-01-kusalattika.md"          # model chapter (identical Pāli = identical Vietnamese)
MODEL_VI = S.OUT_DIR / "1-01-kusalattika.md"
BUILDER_1_02 = HERE / "build_1-02_vi.py"

# ================================================================ the vipāka triplet (pi-1 matrix ^1-M1-3)
MEM = {   # category key -> pi-1 matrix wording after «Các hiện tượng »
    "vipāka": "là quả của nghiệp",
    "vipākadhammadhamma": "có khả năng sinh ra quả",
    "nevavipākanavipākadhammadhamma": "không phải là quả của nghiệp cũng không có khả năng sinh ra quả",
}
STEM = {"vipāka": "vipāk", "vipākadhammadhamma": "vipākadhammadhamm",
        "nevavipākanavipākadhammadhamma": "nevavipākanavipākadhammadhamm"}
PI1_MATRIX = [f"({l}) Các hiện tượng {MEM[k]}." for l, k in zip("abc", MEM)]
K, MB, VAT = S.KHANDHA, S.MAHABHUTA, S.VATTHU
AHETUKA = S.X_ADJ["ahetukaṃ vipākābyākataṃ kiriyābyākataṃ"].split(", ")[0]   # «không có gốc rễ»
assert AHETUKA == "không có gốc rễ"
SAHAGATA = "có {x} đi kèm"                                # Xsahagata (pi-1 «có niềm vui đi kèm»; A «có năm loại thức đi kèm»)
assert A.PANCAVINNANA_SAHAGATA == SAHAGATA.format(x="năm loại thức")
VINNANA = C.VINNANA                                       # «thức qua {s}» (pi-1)
UBHAYA = "cả hai loại"                                    # ubhayaṃ (pi-1 tadubhayaṃ «cả hai loại ấy»)

S.CAT.update(MEM)
for _k in ("vipākadhammadhamma", "nevavipākanavipākadhammadhamma"):   # «Vipākadhamma dhammaṃ / dhammo» (frame)
    S.ACC[_k[:-len("dhamma")]] = _k
    S.NOM[_k[:-len("dhamma")]] = _k
for _k, _st in STEM.items():
    _v = MEM[_k]
    S.ACC[_st + "aṃ"] = _k
    S.ACC[_st + "añca"] = _k
    S.NOM[_st + "o"] = _k
    # adjectives before khandha (A.X_ADJ): «một khối là quả của nghiệp», «các khối có khả năng sinh ra quả» …
    A.X_ADJ[_st + "aṃ"] = _v
    A.X_ADJ[_st + "e"] = _v
    A.X_ADJ[f"ahetukaṃ {_st}aṃ"] = f"{AHETUKA}, {_v}"
    A.X_ADJ[f"ahetuke {_st}e"] = f"{AHETUKA}, {_v}"
    A.Y_NP[f"{_st}ā khandhā"] = f"các {K} {_v}"
    A.Y_NP[f"ahetukā {_st}ā khandhā"] = f"các {K} {AHETUKA}, {_v}"
    A.Y_NP[f"{_st}ā cetanā"] = A.CETANA.format(a=_v)
A.Y_NP["ubhayañca"] = UBHAYA
A.Y_NP["vipāko ca ubhayañca"] = join_and([S.CAT_NOUN.format(a=MEM["vipāka"]), UBHAYA])   # ^7-4-72
for _s in S.SENSE:   # cakkhuviññāṇasahagataṃ ekaṃ khandhaṃ «một khối có thức qua mắt đi kèm»
    A.X_ADJ[f"{_s[0]}viññāṇasahagataṃ"] = SAHAGATA.format(x=VINNANA.format(s=_s[3]))
SENSE_W = {_s[0]: _s[3] for _s in S.SENSE}               # sota… ghāna… jivhā… kāya… = tai… mũi… lưỡi… thân…

# numbers new in these counts
NUMW_NEW = {"soḷasa": "mười sáu", "cuddasa": "mười bốn"}
for _n, _v in NUMW_NEW.items():
    S.NUMW.setdefault(_n, _v)
for _n in ("dasa", "ekādasa", "dvādasa", "terasa", "sattarasa", "soḷasa", "cuddasa", "pannarasa"):
    A.NUM.add(_n)
B.NUM.update({n: S.NUMW[n] for n in ("soḷasa", "cuddasa", "ekādasa", "dvādasa", "terasa", "dasa",
                                     "sattarasa")})
B.NUM.setdefault("pannarasa", "mười lăm")

# ================================================================ slips (rendered as meant; listed in the notes)
SLIPS = [
    ("Vipākadhammadhammaṃ paṭicca tīṇi.", "Vipākadhammadhammaṃ paṭicca… tīṇi."),       # ^7-4-10 «…» missing
    ("uppajjati nahetupaccayā ahetukaṃ vipākaṃ ekaṃ khandhaṃ sahajātā",                  # ^7-4-55 dash / comma missing
     "uppajjati nahetupaccayā, ahetukaṃ vipākaṃ ekaṃ khandhaṃ sahajātā"),
    ("nevavipākanavipākadhamma-dhammo", "nevavipākanavipākadhammadhammo"),              # ^7-4-61 hyphen
    ("arūpe vipāke ekaṃ khandhaṃ", "arūpe vipākaṃ ekaṃ khandhaṃ"),                      # ^7-4-47 vipāke for vipākaṃ
    ("vipākā hetū sappayuttakānaṃ", "vipākā hetū sampayuttakānaṃ"),                      # ^7-4-90
    ("diṭṭhi uppajjati,. Sahajātādhipati", "diṭṭhi uppajjati. Sahajātādhipati"),         # ^7-4-96 «,.»
    ("assādenti abhinandati;", "assādenti abhinandanti;"),                               # ^7-4-94 number
    ("paṭisandhikhaṇe", "paṭisandhikkhaṇe"),                                             # ^7-4-116 spelling
    ("evaṃ vitthāratabbaṃ", "evaṃ vitthāretabbaṃ"),                                      # ^7-U278 spelling
    ("cittasamuṭṭhānañca rūpānaṃ āhārapaccayena", "cittasamuṭṭhānānañca rūpānaṃ āhārapaccayena"),   # ^7-4-110
]


SLIPS_B = [   # Pañhāvāro
    ("Kāyikaṃ sukhaṃ kāyikaṃ dukkhaṃ saddhāya", "Kāyikaṃ sukhaṃ, kāyikaṃ dukkhaṃ saddhāya"),        # ^7-4-102 comma
]
# abbreviated ordinals: the head noun of the same phrase is supplied for the reader («paṭhamassa…pe…» after
# «paṭhamassa jhānassa parikammaṃ» = «cho tầng thiền thứ nhất…»); parse input only, the Pāli is not changed
ORD_HEAD = [
    ("jhānassa parikammaṃ paṭhamassa…pe…", "jhānassa parikammaṃ paṭhamassa jhānassa…pe…"),
    ("paṭhamaṃ jhānaṃ dutiyassa…pe…", "paṭhamaṃ jhānaṃ dutiyassa jhānassa…pe…"),
    ("paṭhamassa maggassa parikammaṃ paṭhamassa…pe…", "paṭhamassa maggassa parikammaṃ paṭhamassa maggassa…pe…"),
    ("catutthassa maggassa parikammaṃ catutthassa…pe…", "catutthassa maggassa parikammaṃ catutthassa maggassa…pe…"),
    ("paṭhamo maggo dutiyassa…pe…", "paṭhamo maggo dutiyassa maggassa…pe…"),
]
REL_WORDS = "paṭicca|paccayā|sahajāto|nissāya|saṃsaṭṭho|sampayutto"


def normalize(t):
    for a, b in SLIPS:
        t = t.replace(a, b)
    return t


def split_dhammadhamma(t):
    """frame level only: «Vipākadhammadhammaṃ paṭicca …dhammadhammo uppajjati» = «Vipākadhamma dhammaṃ paṭicca …
    dhamma dhammo uppajjati» (the -dhamma- member + dhammaṃ / dhammo, as 5-03 reads it)"""
    t = re.sub(rf"dhammadhammaṃ(?= (?:{REL_WORDS})(?=[\s…,.]|$))", "dhamma dhammaṃ", t)
    return re.sub(r"dhammadhammo(?= uppajj)", "dhamma dhammo", t)


# ================================================================ notes new in this chapter
IN_KUSALA = "trong " + low(S.translate_heading_text("Kusalattikaṃ"))        # kusalattike «trong bộ ba về thiện»
OF_KUSALA = "của " + low(S.translate_heading_text("Kusalattikaṃ"))          # kusalattikassa
GANANA = C.GANANA                                                          # «cách đếm»
GANANA_X = {   # what is counted / expounded in the 1-01 model
    "gaṇanā": GANANA,
    "paccanīyagaṇanā": f"{GANANA} theo {low(A.EXACT['Paccanīyaṃ.'][:-1])}",
    "anulomapaccanīyagaṇanā": low(A.EXACT["Anulomapaccanīyagaṇanā."][:-1]),
    "paccanīyānulomagaṇanā": f"{GANANA} theo {low(A.EXACT['Paccanīyānulomaṃ.'][:-1])}",
    "pañhāvārassa anulomagaṇanā": f"{GANANA} theo {low(A.EXACT['Anulomaṃ.'][:-1])} của {low(S.SECTION['Pañhāvāro'])}",
    "nahetumūlakaṃ": A.chain_from("hetu", True),
    "paccanīyānulomaṃ": low(A.EXACT["Paccanīyānulomaṃ."][:-1]),
}
assert GANANA_X["paccanīyagaṇanā"] == "cách đếm theo chiều nghịch"
assert GANANA_X["anulomapaccanīyagaṇanā"] == "cách đếm theo chiều thuận rồi nghịch"
DONE = {"gaṇitaṃ": "đã được đếm", "gaṇitā": "đã được đếm",
        "vitthāritaṃ": "đã được trình bày chi tiết", "vitthāritā": "đã được trình bày chi tiết"}
THEN = {"gaṇetabbaṃ": "nên đếm như vậy", "vitthāretabbaṃ": "nên được trình bày chi tiết như vậy",
        "vitthāretabbā": "nên được trình bày chi tiết như vậy"}
assert THEN["gaṇetabbaṃ"] == C.VERB_EVAM["gaṇetabbaṃ"] and THEN["vitthāretabbaṃ"] == C.VERB_EVAM["vitthāretabbaṃ"]
EVAM_SUBJ = {"": "", "idaṃ ": "phần này ", "idhāpi ": "ở đây cũng "}
YATHA_K = re.compile(r"Yathā kusalattike (?P<x>.+?)(?: (?P<d>gaṇitaṃ|gaṇitā|vitthāritaṃ|vitthāritā))?,?"
                     r" evaṃ (?P<s>idaṃ |idhāpi )?(?P<v>gaṇetabbaṃ|vitthāretabbaṃ|vitthāretabbā)\.")
SAJJHAYA_MAGGA = "lối tụng đọc"                           # sajjhāyamagga (sample vācanāmagga «lối tụng đọc»)
NANATTA = "sự khác nhau"                                  # nānattaṃ (C nānākaraṇaṃ «sự khác biệt»)
VIBHAJITABBA = "nên được phân tích"                       # vibhajitabbāni (pi-2 vibhaṅga «Phân tích»)
PATISANDHI_N = C.PATISANDHI_N                             # «sự kết nối tái sinh»
PANHA_N = "({n} {p})"                                     # (Satta pañhā) «(Bảy câu hỏi)»
NOTE_03 = {   # inner text -> Vietnamese inner text
    "sahajātaṃ sabbaṃ hetupaccayasadisaṃ": f"toàn bộ {S.cond_name('sahajāta')} giống như {S.cond_name('hetu')}",
    "sahajāte idaṃ nānākaraṇaṃ": f"ở {S.cond_name('sahajāta')}, đây là {C.NANAKARANA}",
    "idaṃ nānattaṃ": f"đây là {NANATTA}",
    "Yathā anulomaṃ sahajātasadisaṃ.": f"Như trong {low(A.EXACT['Anulomaṃ.'][:-1])}, giống như {S.cond_name('sahajāta')}.",
    "adhipatiyā paṭisandhikkhaṇe natthi": C.NOTE_C["adhipati paṭisandhikkhaṇe natthi."][:-1],
    "mūlakaṃ saṃkhittaṃ": B.NOTE_X["mūlakaṃ saṃkhittaṃ"],
    "Sabbāni padāni vitthāretabbāni.": f"Tất cả các {C.PADA} nên được trình bày chi tiết.",   # = 1-01 ^7-2-386
    "Sabbāni padāni vibhajitabbāni.": f"Tất cả các {C.PADA} {VIBHAJITABBA}.",
    "Yathā kusalattikassa gaṇanā, evaṃ gaṇetabbaṃ.": f"Như {GANANA} {OF_KUSALA}, {THEN['gaṇetabbaṃ']}.",
    "Asammohantena eso sajjhāyamaggo.": f"Đây là {SAJJHAYA_MAGGA} cho người không nhầm lẫn.",
    "Yathā kusalattike sajjhāyamaggena gaṇitaṃ, evaṃ idhāpi gaṇetabbaṃ.":
        f"Như {DONE['gaṇitaṃ']} theo {SAJJHAYA_MAGGA} {IN_KUSALA}, {EVAM_SUBJ['idhāpi ']}{THEN['gaṇetabbaṃ']}.",
    "Paṭisandhipi imesaṃ tiṇṇannaṃ kātabbā.": f"{cap(PATISANDHI_N)} cũng {C.KATABBA} cho ba trường hợp này.",
    "paṭisandhi kātabbā {kātabbaṃ (sī.)}.": f"{PATISANDHI_N} {C.KATABBA} [{S.VAR} (Sī.): kātabbaṃ].",
    "Natthi-vigataṃ anantarasadisaṃ, avigataṃ atthisadisaṃ.":
        (f"{cap(S.cond_name('natthi'))} và {S.cond_name('vigata')} giống như {S.cond_name('anantara')}, "
         f"{S.cond_name('avigata')} giống như {S.cond_name('atthi')}."),
}
assert NOTE_03["Sabbāni padāni vitthāretabbāni."] == C.NOTE_C[
    "Sabbāni padāni vitthāretabbāni, imāni alikhitesu padesu tīṇi pañhā."].split(",")[0] + "."


def yatha_kusala(t):
    """(Yathā kusalattike X [gaṇitaṃ / vitthāritaṃ], evaṃ [idaṃ / idhāpi] gaṇetabbaṃ / vitthāretabbaṃ.)"""
    m = YATHA_K.fullmatch(t)
    if not m or m["x"] not in GANANA_X:
        return None
    x = GANANA_X[m["x"]] + (" " + DONE[m["d"]] if m["d"] else "")
    return f"Như {x} {IN_KUSALA}, {EVAM_SUBJ[m['s'] or '']}{THEN[m['v']]}."


def note_inner_03(t):
    """notes new in this chapter (no sentence split here)"""
    t = t.strip()
    if t in NOTE_03:
        return NOTE_03[t]
    y = yatha_kusala(t)
    if y:
        return y
    m = re.fullmatch(r"(?P<n>\S+) pañhā", t)                          # (Satta pañhā) «(Bảy câu hỏi)»
    if m and low(m["n"]) in B.NUM:
        return cap(f"{B.NUM[low(m['n'])]} {A.PANHA}")
    m = re.fullmatch(rf"(?P<y>{S.STEMS_RE})sadisaṃ(?P<d>\.?)", t)    # bare condition stem: anantarasadisaṃ
    if m:
        return low(S.SADISA_ONLY.format(y=S.cond_name(m["y"]))[1:-2]) + m["d"]
    raise KeyError(t)


_note_inner_C = A.note_inner                               # C's (which falls back to A's)


def note_inner(t):
    try:
        return note_inner_03(t)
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


def note03(t):
    """'(…)' or '(…).' -> Vietnamese (B's note_b first for its own forms)"""
    m = re.fullmatch(r"\((?P<i>.*)\)(?P<d>\.?)", t.strip())
    if not m:
        raise ValueError(f"not a note: {t!r}")
    if re.fullmatch(r"\d+", m["i"]):
        return t.strip()
    try:
        return A.note(t.strip())                            # A.note -> note_inner (this chapter, then C, then A)
    except (ValueError, KeyError):
        return B.note_b(f"({m['i']})") + m["d"]


# ================================================================ family A / C extensions
_x_phrase_C = A.x_phrase
_dist_sub_C = A.dist_sub


def x_phrase(text):
    """+ «X ekaṃ khandhañca cakkhāyatanañca» / «dve khandhe ca cakkhāyatanañca» (aggregates and the sense base)"""
    t = text.strip()
    m = re.fullmatch(r"(?P<x>.+?)(?:ñca| ca) (?P<b>\S+āyatana)ñca", t)
    if m:
        x = m["x"] + ("ṃ" if m["x"].endswith("khandha") else "")
        return join_and([_x_phrase_C(x), A.X_NP[m["b"] + "ṃ"]])
    return _x_phrase_C(t)


def dist_sub(item):
    """+ leading sense stems «sota… ghāna… jivhā… kāya… <item>» = «tai… mũi… lưỡi… thân… <item>»"""
    parts = item.strip().split("… ")
    lead = []
    while parts and parts[0].rstrip("…") in SENSE_W and parts[0].rstrip("…") != "cakkhu":
        lead.append(SENSE_W[parts.pop(0).rstrip("…")])
    if lead:
        rest = "… ".join(parts)
        return "… ".join(lead + ([_dist_sub_C(rest)] if rest.strip() else []))
    m = re.fullmatch(r"(?P<a>.+?) (?P<n>\([^()]*\)) (?P<c>\S+paccayā)", item.strip())   # ^7-4-33 note mid-item
    if m:
        return f"{dist_sub(m['a'])} {note03(m['n'])} {A.cond_chain(m['c'])}"
    mods = [p.strip().rstrip("…") for p in item.strip().split("… ")]
    if all(p in A.MOD for p in mods):                 # «bāhiraṃ… āhārasamuṭṭhānaṃ… asaññasattānaṃ» (no noun)
        return "… ".join(A.MOD[p] for p in mods)
    return _dist_sub_C(item)


A.x_phrase = x_phrase
A.dist_sub = dist_sub
_piece_C = C.piece
HALF_V = re.compile(r"(?P<a>.+?) dhammaṃ paṭicca (?P<b>.+?) (?:dhammo|dhammā) (?:uppajjati|uppajjanti)")
NOM_V = re.compile(r"(?P<b>.+?) (?:dhammo|dhammā) (?:uppajjati|uppajjanti)")


def piece(p):
    """C.piece + pieces cut before the condition: «A dhammaṃ paṭicca B dhammo uppajjati…pe…» / «B dhammo uppajjati…pe…»"""
    try:
        return _piece_C(p)
    except (ValueError, KeyError):
        lp = low(p.strip())
        m = HALF_V.fullmatch(lp)
        if m:
            return S.FRAME.format(a=C._acc(m["a"]), b=C._nom(m["b"]), c="").rstrip()
        m = NOM_V.fullmatch(lp)
        if m:
            return f"{C._nom(m['b'])} {S.UPPAJJATI}"
        raise


C.piece = piece

_cond_chain_A = A.cond_chain


def cond_chain(text):
    """+ notes between the conditions of a frame: «anantarapaccayā… (ārammaṇapaccayasadisaṃ) sahajātapaccayā…»"""
    if "(" not in text:
        return _cond_chain_A(text)
    out = []
    for piece in re.split(r"(\([^()]*\))", text):
        if not piece.strip():
            continue
        if piece.startswith("("):
            out.append(note03(piece))
            continue
        p = piece.strip()
        m = re.match(r"…(?:pe…)?\s*", p)
        if m and out:                                  # «(saṃkhittaṃ)… upanissayapaccayā…»: the «…» stays after the note
            out[-1] += "…"
            p = p[m.end():]
        if p:
            out.append(_cond_chain_A(p))
    return " ".join(out)


A.cond_chain = cond_chain


def split_sents_a(text):
    """A.split_sents, but no split before a lower-case continuation («… (ārammaṇapaccayasadisaṃ) sahajātapaccayā…»)"""
    out = []
    for s in A_split(text):
        if out and s[:1].islower():
            out[-1] = out[-1] + " " + s
        else:
            out.append(s)
    return out


A_split = A.split_sents
A.split_sents = split_sents_a


def frame_open(text, name):
    """«Vipākañca nevavipāka…dhammañca… tīṇi.» (accusatives, no relation word): categories + «…»"""
    m = re.fullmatch(r"(?P<a>\S+ñca(?: \S+ñca)*)…(?P<r>.*)", text)
    if not m:
        return None
    cats = S.cats_vi(S._cats_from(m["a"].split(), S.ACC))
    rest = m["r"].strip().rstrip(".")
    if rest in S.NUMW:
        return f"{cap(cats)}… {C.CASES.format(n=S.NUMW[rest])}."
    return None


CHAIN_DASH = re.compile(rf"(?P<c>(?:(?:na|no)?(?:{S.STEMS_RE})paccayā(?:…(?:pe…)? ?| ))+)– (?P<d>.+?)"
                        r"(?: (?P<n>\([^()]*\)))?(?P<end>\.?)")


def chain_dash(nt, name):
    """«Sahajātapaccayā…pe… aññamaññapaccayā – <distribution>.» (conditions only before the dash)"""
    num = re.search(r" (\(\d+\))$", nt)
    if num:
        nt = nt[:num.start()]
    m = CHAIN_DASH.fullmatch(low(nt))
    if not m:
        return None
    if num:
        return chain_dash(nt, name) + " " + num.group(1)
    with C.vara(name):
        d = A.distribution(C.to_paticca(m["d"], name))
    out = cap(A.cond_chain(m["c"].strip())) + " – " + d
    if m["n"]:
        out += " " + note03(m["n"])
    return out + ("" if out.endswith("…") else m["end"])


def translate_vara(t, name):
    nt = split_dhammadhamma(normalize(t))
    if nt in EXACT_03:
        return EXACT_03[nt]
    fo = frame_open(nt, name)
    if fo:
        return fo
    m = re.fullmatch(r"(?P<h>.*…) (?P<n>\(\d+\))", nt)                 # «…pe… (4)»: the number after an ellipsis
    if m:
        return translate_vara(m["h"], name) + " " + m["n"]
    m = re.fullmatch(r"(?P<h>.*… (?:tīṇi|dve|ekaṃ)) (?P<n>\([^()]*\))(?P<d>\.?)", nt)   # «… tīṇi (note).» (^7-4-71/72)
    if m:
        return translate_vara(m["h"] + ".", name)[:-1] + " " + note03(m["n"]) + m["d"]
    out = _translate_vara(nt, name)
    if nt.endswith(")") and out.endswith(")."):                         # A adds a full stop the Pāli lacks (^7-4-77)
        out = out[:-1]
    return out


def _translate_vara(nt, name):
    if re.fullmatch(r"\(.*\)\.?", nt) and not re.search(r"\S+ dhammaṃ", nt):
        return note03(nt)
    cd = chain_dash(A.normalize(nt), name)
    if cd:
        return cd
    return C.translate_text(nt, name)


# ================================================================ family B extensions (Pañhāvāro)
for _k, _st in STEM.items():
    _v = MEM[_k]
    noun = S.CAT_NOUN.format(a=_v)
    if _k == "vipāka":
        B.nom("vipāko dhammo", noun, True)
        B.dat("vipākassa dhammassa", noun)
    else:
        B.nom(_st + "o", noun, True)
        B.dat(_st + "assa", noun)
        B.dat(_st + "assa dhammassa", noun)
    B.nom(f"{_st}ā hetū", f"các gốc rễ {_v}")
    B.nom(f"{_st}o eko khandho", f"một {K} {_v}", True)
    B.nom(f"{_st}ā khandhā", f"các {K} {_v}")
    B.nom(f"{_st}ādhipati", f"yếu tố chủ đạo {_v}", True)
    B.nom(f"{_st}ā cetanā", f"chủ ý {_v}", True)
    B.nom(f"{_st}ā āhārā", f"các dưỡng chất {_v}")
    B.nom(f"{_st}ā indriyā", f"các năng lực {_v}")
    B.nom(f"{_st}ā jhānaṅgā", f"các chi phần của tầng thiền {_v}")
    B.nom(f"{_st}ā maggaṅgā", f"các chi phần của con đường {_v}")
    B.nom(f"purimā purimā {_st}ā khandhā", f"các {K} {_v} trước, trước nữa")
    B.dat(f"pacchimānaṃ pacchimānaṃ {_st}ānaṃ khandhānaṃ", f"các {K} {_v} sau, sau nữa")
    B.nom(f"pacchājātā {_st}ā khandhā", f"các {K} {_v} sinh ra sau")
    B.nom(f"{_st}ā khandhā ca mahābhūtā ca", f"các {K} {_v} và các {MB}")
    B.nom(f"{_st}o eko khandho ca vatthu ca", f"một {K} {_v} và {VAT}", True)
    B.nom(f"{_st}ā khandhā ca kabaḷīkāro āhāro ca", f"các {K} {_v} và thức ăn trong vai trò dưỡng chất")
    B.nom(f"pacchājātā {_st}ā khandhā ca rūpajīvitindriyañca",
          f"các {K} {_v} sinh ra sau và năng lực sống thuộc vật chất")
    B.nom(f"{_st}ā khandhā ca rūpajīvitindriyañca", f"các {K} {_v} và năng lực sống thuộc vật chất")
    B.dat(f"{_st}ānaṃ khandhānaṃ", f"các {K} {_v}")
    B.ACC[f"{_st}e khandhe"] = f"các {K} {_v}"
    B.SAMANGI_C[_k] = _v
# two categories (subject «A ca B ca dhammā», dative «Assa ca Bssa ca [dhammassa]»)
_NOMF = {"vipāka": "vipāko", "vipākadhammadhamma": "vipākadhammadhammo",
         "nevavipākanavipākadhammadhamma": "nevavipākanavipākadhammadhammo"}
_DATF = {"vipāka": "vipākassa", "vipākadhammadhamma": "vipākadhammadhammassa",
         "nevavipākanavipākadhammadhamma": "nevavipākanavipākadhammadhammassa"}
for _a in MEM:
    for _b in MEM:
        if _a == _b:
            continue
        B.nom(f"{_NOMF[_a]} ca {_NOMF[_b]} ca dhammā", S.cats_vi([_a, _b]))
        B.dat(f"{_DATF[_a]} ca {_DATF[_b]} ca", S.cats_vi([_a, _b]))
        B.dat(f"{_DATF[_a]} ca {_DATF[_b]} ca dhammassa", S.cats_vi([_a, _b]))
for _ar, _arv in B.ARUPA:
    B.dat(f"{_ar}vipākassa", f"hiện tượng là quả của nghiệp thuộc {_arv}")   # = B «…vipākassa ca»
for _s, _ay, _ind, _w, _oay, _ow in B.SENSES:
    _sv = SAHAGATA.format(x=VINNANA.format(s=_w))
    B.nom(f"{_s}viññāṇaṃ", VINNANA.format(s=_w), True)
    B.dat(f"{_s}viññāṇasahagatānaṃ khandhānaṃ", f"các {K} {_sv}")
    B.nom(f"{_s}viññāṇasahagato eko khandho ca {_ay[:-1]}ñca", f"một {K} {_sv} và {S.AYATANA.format(s=_w)}", True)
    B.nom(f"{_s}viññāṇasahagato", f"{K} {_sv}", True)                     # «kāyaviññāṇasahagato…pe…»
    B.nom(f"{_ind[:-1]}ñca {_s}viññāṇañca", f"{S.INDRIYA.format(s=_w)} và {VINNANA.format(s=_w)}", True)
B.nom("pañcaviññāṇaṃ", "năm loại thức", True)                             # pi-5 «năm loại thức»
B.dat("pañcannaṃ viññāṇānaṃ", "năm loại thức")
B.nom("vipākamanodhātu", f"{S.MANODHATU} là quả của nghiệp", True)       # pi-1 «Yếu tố ý là quả của nghiệp thiện»
B.dat("vipākamanodhātuyā", f"{S.MANODHATU} là quả của nghiệp")
B.nom("vipākamanoviññāṇadhātu", f"{S.MANOVINNANADHATU} là quả của nghiệp", True)
B.dat("vipākamanoviññāṇadhātuyā", f"{S.MANOVINNANADHATU} là quả của nghiệp")
B.dat("kiriyamanoviññāṇadhātuyā", f"{S.MANOVINNANADHATU} mang tính chức năng")   # pi-1 «Yếu tố ý thức mang tính chức năng»
B.nom("sekkhānaṃ anulomaṃ", f"{B.ANULOMA} của {B.SEKKHA}", True)          # = B «arahato anulomaṃ»
B.nom("kusalākusalaṃ kammaṃ", S.SUBJ["kusalākusalaṃ kammaṃ"], True)      # sample «nghiệp thiện và bất thiện»
B.nom("phalasamāpatti", B.PHALASAMAPATTI, True)
B.dat("tiṇṇannaṃ", "ba")                                                  # «tiṇṇannaṃ…pe…» (noun cut off)
B.dat("dvinnaṃ", "hai")
B.LEX["purejāta"] = ("TRUNC", "purejāta")                                 # «purejāta…pe…» (cut condition phrase)
B.VARIANT_KIND["kammavipākassa"] = S.VAR
B.LEX_KEYS[:] = sorted(B.LEX, key=len, reverse=True)
KUSALAKUSALA = S.CAT_NOUN.format(a=S.PADA_X["Kusalākusala"])              # «hiện tượng thiện và bất thiện» (sample, = 1-02)
NIRUDDHE = f"khi {KUSALAKUSALA} đã chấm dứt"                              # kusalākusale niruddhe (B «khi hiện tượng thiện đã chấm dứt»)
TADARAMMANA = "theo cách lấy cùng đối tượng ấy"                           # tadārammaṇatā (B)
B.CLAUSE.update({
    "kusalākusale niruddhe vipāko tadārammaṇatā uppajjati":
        f"{NIRUDDHE}, quả của nghiệp sinh khởi {TADARAMMANA}",
    "kusalākusale niruddhe vipāko tadārammaṇatā": f"{NIRUDDHE}, quả của nghiệp {TADARAMMANA}",
    "vipāko tadārammaṇatā": f"quả của nghiệp {TADARAMMANA}",
    "tadārammaṇatā uppajjati": f"sinh khởi {TADARAMMANA}",
    "dibbena cakkhunā rūpaṃ": f"hình sắc bằng {B.DIBBACAKKHU}",
    "dibbāya sotadhātuyā saddaṃ": f"âm thanh bằng {B.DIBBASOTA}",
    "dibbena cakkhunā": f"bằng {B.DIBBACAKKHU}",
})
assert B.CLAUSE["kusale niruddhe vipāko tadārammaṇatā uppajjati"].endswith(
    f"quả của nghiệp sinh khởi {TADARAMMANA}")
B.VERBS.update({"assādeti abhinandati": "thỏa thích, vui thích", "assādenti abhinandanti": "thỏa thích, vui thích",
                "assādenti": "thỏa thích", "assādeti": "thỏa thích",
                "anuppannaṃ kusalasamāpattiṃ uppādenti": "làm phát sinh thành tựu thiền thiện chưa sinh khởi"})
assert B.VERBS["anuppannaṃ samāpattiṃ uppādenti"] == "làm phát sinh thành tựu thiền chưa sinh khởi"
B.dat("saṅghabhedakakammassa", dict(B.ANANTARIYA)["saṅghabhedakamma"])   # spelling of saṅghabhedakamma
B.CLAUSE["purimā purimā…pe… paccayo"] = (S.PURIMA.format(a="").replace("  ", " ") + "… "
                                          + B.VERB_GIVES.split(" bằng ")[0])   # «các hiện tượng trước, trước nữa… làm điều kiện»
B.LEX_KEYS[:] = sorted(B.LEX, key=len, reverse=True)
B.CLAUSE_RE[:0] = [
    (r"(?P<x>.+) garuṃ katvā assādenti abhinandanti", "lấy {x} làm điều trân trọng mà thỏa thích, vui thích"),
    (r"(?P<x>.+) assādenti abhinandanti", "thỏa thích, vui thích với {x}"),
]
SEE_SHORT = "nhìn thấy rõ {x} là vô thường"                                # «X aniccato…pe…» (B SEE_ANICCA cut short)
assert B.SEE_ANICCA.startswith(SEE_SHORT)
ARABBHA_SHORT = "khi lấy {x}làm đối tượng, {y}"                           # «[taṃ] ārabbha rāgo…pe…»
_clause_B = B.clause


def clause(c):
    c = c.strip()
    m = re.fullmatch(r"(?P<x>.+) aniccato", c)
    if m:
        return SEE_SHORT.format(x=B.acc(m["x"]))
    m = re.fullmatch(r"(?:(?P<x>taṃ) )?ārabbha (?P<y>\S+)", c)
    if m and m["y"] in B.NOMY:
        return ARABBHA_SHORT.format(x=B.ACC["taṃ"] + " " if m["x"] else "", y=B.NOMY[m["y"]])
    if c in B.ACC:
        return B.ACC[c]
    if c in B.NOMY:
        return B.NOMY[c]
    m = re.fullmatch(r"(?P<x>.+?) upanissāya (?P<v>.+…(?:pe…)? .+)", c)   # «X… Y upanissāya V…pe… W» (cut verbs)
    if m:
        try:
            return UPANISSAYA_V.format(x=B.acc(m["x"]), v=clause(m["v"]))
        except (KeyError, ValueError):
            pass
    return _clause_B(c)


UPANISSAYA_V = "nương tựa vào {x}, {v}"                                    # = B CLAUSE_RE «… upanissāya …»
assert ("(?P<x>.+) upaniss(?:ā|a)ya (?P<v>.+)", UPANISSAYA_V) in B.CLAUSE_RE


B.clause = clause
_prose_B = B.prose


def prose(text):
    """B.prose + a pañhā frame that starts after «…pe…» inside a prose run («… ātāpeti paritāpeti…pe… saddhā…pe…
    patthanā kāyikassa sukhassa, … upanissayapaccayena paccayo»): the earliest split whose right side is a frame"""
    try:
        return _prose_B(text)
    except (ValueError, KeyError) as e:
        err = e
    for m in re.finditer(r"…(?:pe…)? ", text):
        left, right = text[:m.start()], text[m.end():]
        try:
            r = B.gives(right)
        except (ValueError, KeyError):
            continue
        return prose(left) + "… " + r
    raise err


B.prose = prose

# ----- open (abbreviated) pañhā sentences: the last clause has no condition phrase («S O…pe…»)


def _gen_target(cl, g):
    """the dative a genitive («sekkhānaṃ», «arahato») closes: the last one after it before the next subject"""
    tgt = None
    for j in range(g + 1, len(cl)):
        if cl[j][0] == "NOM":
            break
        if cl[j][0] in ("DAT", "DYN"):
            tgt = j
    return tgt


def gives_open(text, strict=False):
    """B.gives; strict=False also takes a sentence whose last clause (or whole) lacks «Xpaccayena paccayo»:
    «S cho O…» (no verb); a truncated condition («purejāta…pe…») supplies the verb of its clause.  A genitive
    after a run cut by «…pe…» goes after the last dative of that run («… cho X… cho Y của những người …»)."""
    toks = B.scan(text)
    clauses, cur = [], []
    for t in toks:
        cur.append(t)
        if t[0] == "COND":
            clauses.append(cur)
            cur = []
    if cur:
        if strict and any(t[0] in ("NOM", "DAT", "DYN") for t in cur):
            raise ValueError(f"pañhā frame without condition: {text!r}")
        clauses.append(cur)
    if strict and not any(t[0] == "COND" for t in toks):
        raise ValueError(f"no condition phrase: {text!r}")
    out, last_sg, gen = [], False, None
    for cl in clauses:
        cond = next((t[1] for t in cl if t[0] == "COND"), None)
        if cond is None:
            cond = next((t[1] for t in cl if t[0] == "TRUNC" and len(t) > 1), None)
        verb = B.VERB_GIVES.format(x=B.COND[cond]) if cond else None
        first_dat = next((i for i, t in enumerate(cl) if t[0] in ("DAT", "DYN")), None)
        joiners = B._dat_runs(cl)
        last_dat = None
        for i, t in enumerate(cl):
            if t[0] == "GEN":
                last_dat = _gen_target(cl, i)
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
            elif typ == "TRUNC":
                pass
    s = "".join(out)
    s = re.sub(r" +(?=[.,;…])", "", s)
    return re.sub(r" {2,}", " ", s).strip()


def gives_strict(text):
    return gives_open(text, strict=True)


B.gives = gives_strict


def labels_x(text):
    """B.labels + labels cut by «…» («sahajātaṃ… purejātaṃ»)"""
    parts = [p.strip() for p in re.split(r"…(?:pe…)?", text) if p.strip()]
    outs = [B.labels(low(p)) for p in parts]
    if any(o is None for o in outs):
        return None
    return "… ".join(outs)


def part_open(text):
    """one side of « – » (or a whole sentence) that may be abbreviated"""
    t = low(text.strip())
    lab = labels_x(t)
    if lab is not None:
        return lab
    m = re.fullmatch(r"(?P<f>.+?)…pe… (?P<l>.+)", t)              # «S O…pe… sahajātaṃ, pacchājātaṃ»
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


UDDHARA_RE = re.compile(r"(?P<s>.+? dhammā) (?P<o>vipākassa dhammassa|vipākadhammadhammassa|"
                        r"nevavipākanavipākadhammadhammassa) (?P<l>[^–]+)")
TINI_RE = re.compile(r"(?P<h>.*?)\s*…(?:pe…)? (?P<n>tīṇi|dve|ekaṃ)$")
NOTE_END = re.compile(r"(?P<h>.*\S) (?P<n>" + B.NOTE_TOK.pattern + r")$")


def vib_core(body):
    """a pañhā sentence without its final full stop"""
    body = body.strip()
    m = NOTE_END.fullmatch(body)
    if m and not body.startswith("("):
        return vib_core(m["h"]) + " " + note03(m["n"])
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


def vib_sentence(s):
    s = s.strip()
    if re.fullmatch(r"\(\d+\)", s):
        return s
    if re.fullmatch(B.NOTE_TOK.pattern + r"\.?", s):
        return note03(s)
    if s in EXACT_03:
        return EXACT_03[s]
    body, end = (s[:-1], ".") if s.endswith(".") else (s, "")
    out = vib_core(body)
    return out if out.endswith("…") else out + end


def vib_line(text):
    t = normalize(text)
    for a, b in SLIPS_B + ORD_HEAD:
        t = t.replace(a, b)
    t = B.norm(t).strip()
    out = " ".join(vib_sentence(x) for x in B.split_sents(t))
    return out.replace(",…", "…")


def count_line_b(text):
    t = normalize(text).strip()
    if t in EXACT_03:
        return EXACT_03[t]
    if t in C.EXACT or t in A.EXACT:
        return C.translate_plain(t)
    if re.fullmatch(r"\(.*\)\.?", t):
        return note03(t)
    return B.count_line(t)


# ================================================================ headings and exact lines
HEAD_03 = {"Sabhāgaṃ": B.SABHAGA.split(" với ")[0],          # «Phần tương hợp» (B «Phần tương hợp với …»)
           "Ghaṭanā": B.GHAT_H,                              # «Các kết hợp» (B)
           "Natthi-vigatāvigatapaccayā": join_and([cap(S.cond_name("natthi")), S.cond_name("vigata"),
                                                   S.cond_name("avigata")])}
EXACT_03 = {
    "Anulomagaṇanā.": cap(f"{GANANA} theo {low(A.EXACT['Anulomaṃ.'][:-1])}") + ".",
    "Vipākattikaṃ niṭṭhitaṃ.": f"{S.TIKA_NAME.format(x=S.TIKA_X['Vipāka'])} {S.NITTHITA}.",   # 2-09 / 1-01-B frame
}


ADI_RE = re.compile(rf"(?P<n>na|no)?(?P<k>{S.STEMS_RE})paccayādi")


def heading_inner(inner, pan):
    if inner in HEAD_03:
        return HEAD_03[inner]
    m = re.fullmatch(r"(?P<d>\d+(?:-\d+)?\.) (?P<t>.+)", inner)          # «1-4. Paccayacatukkaṃ»
    if m:
        return m["d"] + " " + heading_inner(m["t"], pan)
    m = ADI_RE.fullmatch(low(inner))                                   # Anantarapaccayādi / Naanantarapaccayādi
    if m:
        k = S.cond_neg_name(m["k"]) if m["n"] else S.cond_name(m["k"])
        return S.ADI.format(x=cap(k))
    t = B.heading_b(f"*{inner}*") if pan else C.translate_heading(f"*{inner}*")
    return t[1:-1]


assert heading_inner("Atthipaccayādi", False) == C.HEAD_ADI["Atthipaccayādi"]


def heading(t, pan):
    if t.startswith("*") and t.endswith("*"):
        return "*" + heading_inner(t[1:-1], pan) + "*"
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
    ("Yếu tố ý thức mang tính chức năng", 1), ("có niềm vui đi kèm", 1), ("Cả hai loại", 1),
    ("Thức qua mắt", 1), ("Phân tích", 2),
]


def check_cross_book():
    texts = {b: "\n".join(p.read_text(encoding="utf-8") for p in sorted(S.RAILS_DIR[b].glob("*.md")))
             for b in {b for _, b in CROSS_BOOK}}
    missing = [(s, b) for s, b in CROSS_BOOK if s not in texts[b]]
    for s, b in missing:
        print(f"CROSS-BOOK MISSING in pi-{b}: {s}")
    assert not missing
    print(f"1-03 cross-book asserts: {len(CROSS_BOOK)} strings found")


def check_model(pali, out_lines):
    """identical Pāli lines (IDs aside) in the model chapter 1-01 must have identical Vietnamese"""
    mp = MODEL_PALI.read_text(encoding="utf-8").split("\n")
    mv = MODEL_VI.read_text(encoding="utf-8").split("\n")
    strip = lambda s: S.ID_TAIL.sub("", s)                 # noqa: E731
    model = {}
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
        print(f"MODEL DIFF line {i}:\n  1-01: {a}\n  1-03: {b}")
    print(f"lines identical in Pāli with 1-01: {same}; Vietnamese differs: {len(diff)}")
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
    probs = S.check_lines(pali, text, "1-03")
    for p in probs[:80]:
        print("PROBLEM", p)
    if BUILDER_1_02.exists():
        print("build_1-02_vi.py exists: shared new frames to be aligned (see notes-1-03.md)")
    with open(OUT, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    segs = len(re.findall(r"\^[0-9A-Za-z-]+\s*$", text, flags=re.M))
    print(f"wrote {OUT.name}: {len(text.splitlines())} lines, {segs} segments")
    print("line checks:", "OK" if not probs else f"{len(probs)} problems")
    sys.exit(1 if (probs or diff) else 0)


if __name__ == "__main__":
    main()
