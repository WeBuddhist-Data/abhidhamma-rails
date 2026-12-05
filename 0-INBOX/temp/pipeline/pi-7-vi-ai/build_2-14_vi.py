# -*- coding: utf-8 -*-
"""pi-7 Vietnamese zero-shot, chapter 2-14-atitarammanattika (Atītārammaṇattikaṃ, whole chapter).

Every repeated frame comes from the frame setters (imported, extended in memory only; no other file is edited):
    family A  build_1-01A_vi   Paṭiccavāra frames, distribution phrases, Saṅkhyāvāra count lines, notes
    family C  build_1-01C_vi   vāra frames (sahajāta / paccaya / nissaya / saṃsaṭṭha / sampayutta), notes
    family B  build_1-01B_vi   Pañhāvāra frame «A làm điều kiện bằng điều kiện X cho B», LEX, prose clauses
    2-08      build_2-08_vi    the closest model (an «-ārammaṇa» triplet): its stack (1-03 driver, 1-05 / 2-03
                               layers) and its object / predominance / proximity layers, reused as they are
What is new here: the atītārammaṇa members (pi-1 ^1-M1-19), the atīta members used with them (pi-1 ^1-M1-18), and
the few phrases and notes this chapter has and the models have not (all in notes-2-14.md).

    python -I -X utf8 -B build_2-14_vi.py           writes AI_translation/vietnamese/…/2-14-atitarammanattika.md
    python -I -X utf8 -B build_2-14_vi.py --debug   prints the lines no rule covers (writes nothing)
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
M28 = importlib.import_module("build_2-08_vi")     # ārammaṇa-triplet model (imports 1-03 / 1-05 / 2-03 and A / B / C)
M3, M5, M23 = M28.M3, M28.M5, M28.M23
C, A, S, B = M3.C, M3.A, M3.S, M3.B
cap, low, join_and = S.cap, S.low, S.join_and

NAME = "2-14-atitarammanattika.md"
PALI = S.PALI_DIR / NAME
OUT = S.OUT_DIR / NAME
K, MB, VAT = S.KHANDHA, S.MAHABHUTA, S.VATTHU
MODELS = ["1-01-kusalattika.md", "1-02-vedanattika.md", "1-03-vipakattika.md", "1-04-upadinnattika.md",
          "1-05-sankilitthattika.md", "2-01-vitakkattika.md", "2-02-pitittika.md", "2-03-dassanenapahatabbattika.md",
          "2-08-parittarammanattika.md", "2-09-hinattika.md", "2-10-micchattaniyatattika.md"]

# ================================================================ the atītārammaṇa triplet (pi-1 matrix ^1-M1-19)
MEM = {   # category key -> pi-1 matrix wording after «Các hiện tượng »
    "atītārammaṇa": "có đối tượng thuộc quá khứ",
    "anāgatārammaṇa": "có đối tượng thuộc tương lai",
    "paccuppannārammaṇa": "có đối tượng thuộc hiện tại",
}
PI1_MATRIX = [f"({l}) Các hiện tượng {v}." for l, v in zip("abc", MEM.values())]
STEM = {k: k[:-1] for k in MEM}
TIME = {"atīt": "thuộc quá khứ", "anāgat": "thuộc tương lai", "paccuppann": "thuộc hiện tại"}   # pi-1 ^1-M1-18
PI1_ATITA = [f"({l}) Các hiện tượng {v}." for l, v in zip("abc", TIME.values())]
BOTH = M28.BOTH                                           # «vừa {a} vừa {b}» (two triplet members, Pāli order)
AHETUKA = M28.AHETUKA                                     # «không có gốc rễ»
VIPAKA_AND = M28.VIPAKA_AND                               # «là quả của nghiệp và {c}»
CUTICITTA = M28.CUTICITTA                                 # «tâm lúc chết»
PATISANDHICITTA = "tâm kết nối tái sinh"                  # paṭisandhicitta (C «sự kết nối tái sinh»; ≠ upapatticitta)
ANUPASSANA = "sự quán sát về {x}"                         # Xānupassanā (pi-2 ^2-357 anupassanā «sự quán sát»)
ANUP = {"anicc": "vô thường", "dukkh": "khổ đau", "anatt": "cái không phải tự ngã"}   # = B SEE_ANICCA words


def both(st, t):
    return BOTH.format(a=MEM[st + "a"], b=TIME[t])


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
    A.Y_NP[f"{_st}ā cetanā"] = A.CETANA.format(a=_v)
    C.BARE_ADJ[_st + "aṃ"] = S.CAT_NOUN.format(a=_v)

# ================================================================ slips (rendered as meant; listed in the notes)
SLIPS = [
    ("ahetukapaṭisandhikkhaṇe …pe…", "ahetukapaṭisandhikkhaṇe…pe…"),    # ^7-20-6 space before «…pe…»
    ("moho natthi )", "moho natthi)"),                                  # ^7-20-14 space before «)»
    ("paccayo…(tayopi", "paccayo… (tayopi"),                            # ^7-20-30 space missing before «(»
]
_normalize_prev = M3.normalize


def normalize(t):
    for a, b in SLIPS:
        t = t.replace(a, b)
    return _normalize_prev(t)


M3.normalize = normalize
_translate_vara_prev = M3.translate_vara


def translate_vara(t, name):
    for a, b in SLIPS:
        t = t.replace(a, b)
    return _translate_vara_prev(t, name)


M3.translate_vara = translate_vara

# ================================================================ family B extensions (Pañhāvāro; = 2-08 loop)
NANA = dict(B.NANA)
ARUPA = dict(B.ARUPA)
for _k, _st in STEM.items():
    _v = MEM[_k]
    noun = S.CAT_NOUN.format(a=_v)
    B.nom(f"{_st}o dhammo", noun, True)
    B.dat(f"{_st}assa dhammassa", noun)
    B.nom(f"{_st}ā hetū", f"các gốc rễ {_v}")
    B.nom(f"{_st}ā khandhā", f"các {K} {_v}")
    B.nom(f"{_st}ādhipati", f"yếu tố chủ đạo {_v}", True)
    B.nom(f"{_st}ā cetanā", A.CETANA.format(a=_v), True)
    B.nom(f"purimā purimā {_st}ā khandhā", f"các {K} {_v} trước, trước nữa")
    B.dat(f"pacchimānaṃ pacchimānaṃ {_st}ānaṃ khandhānaṃ", f"các {K} {_v} sau, sau nữa")
    B.dat(f"{_st}ānaṃ khandhānaṃ", f"các {K} {_v}")
    B.dat(f"vipākānaṃ {_st}ānaṃ khandhānaṃ", f"các {K} {VIPAKA_AND.format(c=_v)}")
    B.SAMANGI_C[_k] = _v
    B.nom(f"{_st}aṃ cuticittaṃ", f"{CUTICITTA} {_v}", True)
    B.nom(f"{_st}aṃ paṭisandhicittaṃ", f"{PATISANDHICITTA} {_v}", True)
    B.dat(f"{_st}assa paṭisandhicittassa", f"{PATISANDHICITTA} {_v}")
    B.nom(f"{_st}aṃ bhavaṅgaṃ", f"{B.BHAVANGA} {_v}", True)
    B.dat(f"{_st}assa bhavaṅgassa", f"{B.BHAVANGA} {_v}")
    B.dat(f"{_st}āya āvajjanāya", f"{B.AVAJJANA} {_v}")
    B.dat(f"{_st}assa vuṭṭhānassa", f"{B.VUTTHANA} {_v}")
    for _n in ("iddhividhañāṇa", "cetopariyañāṇa", "anāgataṃsañāṇa"):
        B.nom(f"{_st}aṃ {_n}ṃ", f"{NANA[_n]} {_v}", True)
    B.ACC[f"{_st}e pahīne kilese"] = B.ACC["pahīne kilese"].replace("các phiền não", f"các phiền não {_v}")
    B.NOMY[f"{_st}o rāgo"] = f"{B.KILESA_W['rāg']} {_v}"
    for _a, _av in ANUP.items():                                          # strong support: the three contemplations
        B.nom(f"{_st}ā {_a}ānupassanā", f"{ANUPASSANA.format(x=_av)} {_v}", True)
        B.dat(f"{_st}āya {_a}ānupassanāya", f"{ANUPASSANA.format(x=_av)} {_v}")
    for _t in TIME:                                                       # two members (this triplet + atīta)
        B.ACC[f"{_st}e {_t}e khandhe"] = f"các {K} {both(_st, _t)}"
        B.nom(f"{_st}ā {_t}ā khandhā", f"các {K} {both(_st, _t)}")
        B.SAMANGI_C[f"{_st}a{_t}a"] = both(_st, _t)
        for _n in ("iddhividhañāṇa",):
            B.ACC[f"{_st}aṃ {_t}aṃ {_n}ṃ"] = f"{NANA[_n]} {both(_st, _t)}"
for _a, _av in ANUP.items():
    B.nom(f"{_a}ānupassanā", ANUPASSANA.format(x=_av), True)
    B.dat(f"{_a}ānupassanāya", ANUPASSANA.format(x=_av))
for _t, _tv in TIME.items():                                              # atītaṃ X (object) = «X thuộc quá khứ»
    for _a in ("viññāṇañcāyatana", "nevasaññānāsaññāyatana"):
        B.ACC[f"{_t}aṃ {_a}ṃ"] = f"{ARUPA[_a]} {_tv}"
    B.ACC[f"{_t}aṃ dibbaṃ cakkhuṃ"] = f"{B.DIBBACAKKHU} {_tv}"
B.LEX_KEYS[:] = sorted(B.LEX, key=len, reverse=True)
_clause_prev = B.clause
ELL = re.compile(r"…(?:pe…)? ")


def clause(c):
    """+ «A…pe… B…pe… <X khandhe> aniccato…pe… vipassati / garuṃ katvā assādeti …»: the bare objects A, B before
    the aggregates belong to the verb cut off before them, not to the verb of the aggregates (^7-20-21 / -23), so
    they stay a bare list and the aggregates clause is rendered on its own;
    + «X aniccato…pe… vipassati…pe… R»: the verb stands up front in Vietnamese (1-03 SEE_SHORT), so the two
    ellipses meet and are written once («… là vô thường… R»; ^7-20-22)"""
    c = c.strip()
    pieces = ELL.split(c)
    for j in range(1, len(pieces)):
        rest = "…pe… ".join(pieces[j:])
        if all(p.strip() in B.ACC and " " not in p.strip() for p in pieces[:j]) and \
                re.match(r"\S+ \S+ khandhe (?:aniccato|garuṃ katvā assādeti)", rest):
            return "… ".join(B.ACC[p.strip()] for p in pieces[:j]) + "… " + clause(rest)
    m = re.fullmatch(r"(?P<a>.+ aniccato…pe… vipass(?:ati|anti))…pe… (?P<r>.+)", c)
    if m:
        return clause(m["a"]) + " " + clause(m["r"])
    return _clause_prev(c)


B.clause = clause

# ================================================================ notes new in this chapter
PANHA = A.PANHA                                           # «câu hỏi»
KATABBA = C.KATABBA                                       # «nên được làm»
PARIPUNNA = C.PARIPUNNA                                   # «đầy đủ»
PATISANDHI_N = C.PATISANDHI_N                             # «sự kết nối tái sinh»
PAVATTI = "đời sống"                                      # pavatti (= 2-01 / 2-04 / 2-07; pi-6)
SAMKHITTA = B.SAMKHITTA                                   # «đã được tóm lược»
MOHA = B.KILESA_W["moh"]                                  # moho «si mê» (= 2-02 «Moho natthi.», 2-04)
SADISA = "giống như {y}"                                  # Xsadisaṃ / -ā (sample SADISA_ONLY)
SABBATTHA_N = A.SABBATTHA_EKAM.replace(" một", " {n}")    # (sabbattha N) «ở mọi chỗ đều có N»
VARA_N = {w: low(S.SECTION[w]) for w in C.VARA}
ANULOMA_M = low(C.MODE["anulomaṃ"])                       # «chiều thuận»
for _k, _st in STEM.items():
    A.X_ADJ[f"vipākaṃ {_st}aṃ"] = VIPAKA_AND.format(c=MEM[_k])   # = 2-07 «là quả của nghiệp và …»
NOTE_14 = {   # inner text of «( … )» -> Vietnamese inner text
    "adhipatiyā paṭisandhi natthi": f"ở {C.case_loc('adhipatiyā')} không có {PATISANDHI_N}",   # = 1-02
    "purejātepi āsevanepi paṭisandhi natthi":
        f"cả ở {C.case_loc('purejāte')} lẫn ở {C.case_loc('āsevane')} đều không có {PATISANDHI_N}",
    "vipākaṃ atītārammaṇaṃ ekaṃ khandhaṃ, tissopi pañhā paripuṇṇā. Pavattipaṭisandhi kātabbā":
        (S.PATICCA.format(a=A.x_phrase("vipākaṃ atītārammaṇaṃ ekaṃ khandhaṃ"))     # bare accusative (= 2-09)
         + f", cả ba {PANHA} đều {PARIPUNNA}. {cap(PAVATTI)} và {PATISANDHI_N} {KATABBA}"),
    "anulomasahajātasadisaṃ": SADISA.format(y=f"{S.cond_name('sahajāta')} trong {ANULOMA_M}"),
    "naadhipatisadisā": SADISA.format(y=S.cond_neg_name("adhipati")),                  # = 2-08 naadhipatisadisaṃ
    "navipāke paṭisandhi natthi": f"ở {C.case_loc('navipāke')} không có {PATISANDHI_N}",  # = C «Navippayutte …»
    "nahetusadisā tisso pañhā, moho natthi":
        f"ba {PANHA} {SADISA.format(y=S.cond_neg_name('hetu'))}, không có {MOHA}",     # = 2-07 «… pañhā» order
    "Sahajātavāropi paccayavāropi nissayavāropi saṃsaṭṭhavāropi sampayuttavāropi paṭiccavārasadisā.":
        M23.NOTE_23["Sahajātavāropi paccayavāropi nissayavāropi saṃsaṭṭhavāropi sampayuttavāropi "
                    "paṭiccavārasadiso"] + ".",                                         # = 2-02 ^7-U295 / 2-08
    "tayopi paccayā paṭiccavārasadisā": f"cả ba điều kiện đều {SADISA.format(y=VARA_N['Paṭiccavāro'])}",
    "saṃkhittaṃ, sabbattha nava": f"{SAMKHITTA}, {SABBATTHA_N.format(n=S.NUMW['nava'])}",
    "sabbattha tīṇi, saṃkhittaṃ": f"{SABBATTHA_N.format(n=S.NUMW['tīṇi'])}, {SAMKHITTA}",
}
_note_inner_prev = A.note_inner


def note_inner(t):
    if t.strip() in NOTE_14:
        return NOTE_14[t.strip()]
    return _note_inner_prev(t)


A.note_inner = note_inner
_note_b_prev = B.note_b


def note_b(t):
    if t[1:-1].strip() in NOTE_14:
        return "(" + NOTE_14[t[1:-1].strip()] + ")"
    return _note_b_prev(t)


B.note_b = note_b
_note03_prev = M3.note03


def note03(t):
    m = re.fullmatch(r"\((?P<i>.*)\)(?P<d>\.?)", t.strip())
    if m and m["i"].strip() in NOTE_14:
        return f"({NOTE_14[m['i'].strip()]}){m['d']}"
    return _note03_prev(t)


M3.note03 = note03

# ================================================================ Paṭicca count lines with runs of conditions (= 2-08)
_translate_vara_cnt = M3.translate_vara
COUNT_RE = re.compile(r"(?:Na|No|na|no)?\S+(?:yā|e) (?:\S+ )*(?:ekaṃ|dve|tīṇi|nava|satta)[ ,].*")


def translate_vara_cnt(t, name):
    try:
        return _translate_vara_cnt(t, name)
    except (ValueError, KeyError) as e:
        nt = normalize(t).strip()
        if COUNT_RE.fullmatch(nt) and "dhamma" not in nt:
            return M28.count_runs(nt)
        raise e


M3.translate_vara = translate_vara_cnt

# ================================================================ headings and exact lines
TIKA_HEAD = S.translate_heading_text("Atītārammaṇattikaṃ")
M3.EXACT_03.update({
    "Atītārammaṇattikaṃ niṭṭhitaṃ.": f"{TIKA_HEAD} {S.NITTHITA}.",
})


# ================================================================ line driver (= 1-03 driver)
def build(lines, debug=False):
    return M3.build(lines, debug)


# ================================================================ checks
CROSS_BOOK = [(x, 1) for x in PI1_MATRIX + PI1_ATITA] + [
    ("sự quán sát", 2),                    # pi-2 ^2-357 anupassanā
]


def check_cross_book():
    texts = {b: "\n".join(p.read_text(encoding="utf-8") for p in sorted(S.RAILS_DIR[b].glob("*.md")))
             for b in {b for _, b in CROSS_BOOK}}
    missing = [(s, b) for s, b in CROSS_BOOK if s not in texts[b]]
    for s, b in missing:
        print(f"CROSS-BOOK MISSING in pi-{b}: {s}")
    assert not missing
    print(f"2-14 cross-book asserts: {len(CROSS_BOOK)} strings found")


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
        print(f"MODEL DIFF line {i}:\n  {name}: {a}\n  2-14: {b}")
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
    check_cross_book()
    out_lines = [unicodedata.normalize("NFC", x) for x in out_lines]
    text = "\n".join(out_lines)
    assert len(out_lines) == len(pali)
    assert all(bool(a.strip()) == bool(b.strip()) for a, b in zip(pali, out_lines))
    diff = check_models(pali, out_lines)
    probs = S.check_lines(pali, text, "2-14")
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
