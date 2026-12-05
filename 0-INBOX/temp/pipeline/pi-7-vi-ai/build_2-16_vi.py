# -*- coding: utf-8 -*-
"""pi-7 Vietnamese zero-shot, chapter 2-16-ajjhattarammanattika (Ajjhattārammaṇattikaṃ, whole chapter).

Every repeated frame comes from the frame setters (imported, extended in memory only; no other file is edited):
    family A  build_1-01A_vi   Paṭiccavāra frames, distribution phrases, Saṅkhyāvāra count lines, notes
    family C  build_1-01C_vi   vāra frames (sahajāta / paccaya / nissaya / saṃsaṭṭha / sampayutta), notes
    family B  build_1-01B_vi   Pañhāvāra frame «A làm điều kiện bằng điều kiện X cho B», LEX, prose clauses
    2-08      build_2-08_vi    the closest «-ārammaṇa» triplet (1-03 driver + 1-05 / 2-03 layers + its own:
                               two triplet members «vừa … vừa …», Xpaccavekkhati prose, samaṅgi frame, count runs)
What is new here: the ajjhattārammaṇa members (pi-1 matrix ^1-M1-21), the ajjhatta words they combine with
(pi-1 matrix ^1-M1-20; the same strings build_2-15_vi uses) and what this chapter has and the models have not
(all in notes-2-16.md).

    python -I -X utf8 -B build_2-16_vi.py           writes AI_translation/vietnamese/…/2-16-ajjhattarammanattika.md
    python -I -X utf8 -B build_2-16_vi.py --debug   prints the lines no rule covers (writes nothing)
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
M214 = importlib.import_module("build_2-14_vi")    # atītārammaṇa triplet (passes; on top of 2-08's stack)
M28 = M214.M28                                     # closest -ārammaṇa triplet (imports 1-03 / 1-05 / 2-03 / A / B / C)
M3, M5, M23 = M28.M3, M28.M5, M28.M23
C, A, S, B = M3.C, M3.A, M3.S, M3.B
cap, low, join_and = S.cap, S.low, S.join_and

NAME = "2-16-ajjhattarammanattika.md"
PALI = S.PALI_DIR / NAME
OUT = S.OUT_DIR / NAME
K, MB, VAT = S.KHANDHA, S.MAHABHUTA, S.VATTHU
MODELS = M214.MODELS + ["2-11-maggarammanattika.md", "2-12-uppannattika.md", "2-14-atitarammanattika.md"]

# ================================================================ the ajjhattārammaṇa triplet (pi-1 matrix ^1-M1-21)
MEM = {   # category key -> pi-1 matrix wording after «Các hiện tượng »
    "ajjhattārammaṇa": "có đối tượng ở nơi bản thân",
    "bahiddhārammaṇa": "có đối tượng ở bên ngoài bản thân",
    "ajjhattabahiddhārammaṇa": "có đối tượng ở nơi bản thân và ở bên ngoài bản thân",
}
PI1_MATRIX = [f"({l}) Các hiện tượng {v}." for l, v in zip("abc", MEM.values())]
STEM = {k: k[:-1] for k in MEM}
TWO = ("ajjhattārammaṇa", "bahiddhārammaṇa")              # the members the chapter uses
AJ = {"ajjhatt": "ở nơi bản thân", "bahiddhā": "ở bên ngoài bản thân"}   # ajjhatta triplet (pi-1 ^1-M1-20, = 2-15)
PI1_AJJHATTA = [f"(a) Các hiện tượng {AJ['ajjhatt']}.", f"(b) Các hiện tượng {AJ['bahiddhā']}."]
AJ_FORMS = {   # ajjhatta word forms -> key (bahiddhā is indeclinable)
    "ajjhattaṃ": "ajjhatt", "ajjhatte": "ajjhatt", "ajjhattā": "ajjhatt", "bahiddhā": "bahiddhā",
}
BOTH = M28.BOTH                                           # «vừa {a} vừa {b}» (5-07 Tikatika rule, = 2-08)
AHETUKA = M28.AHETUKA
VIPAKA_AND = M28.VIPAKA_AND                               # «là quả của nghiệp và {c}»
ANUPASSANA, ANUP = M214.ANUPASSANA, M214.ANUP             # «sự quán sát về {x}» (= 2-14; pi-2 ^2-357)
ARUPA = dict(B.ARUPA)


def both(k, aj):
    return BOTH.format(a=MEM[k], b=AJ[aj])


S.CAT.update(MEM)
for _k in TWO:
    _st, _v = STEM[_k], MEM[_k]
    S.ACC[_st + "aṃ"] = _k
    S.NOM[_st + "o"] = _k
    A.X_ADJ[_st + "aṃ"] = _v
    A.X_ADJ[_st + "e"] = _v
    A.X_ADJ[f"ahetukaṃ {_st}aṃ"] = f"{AHETUKA}, {_v}"
    A.Y_NP[f"{_st}ā khandhā"] = f"các {K} {_v}"
    A.Y_NP[f"{_st}ā cetanā"] = A.CETANA.format(a=_v)
    C.BARE_ADJ[_st + "aṃ"] = S.CAT_NOUN.format(a=_v)

# ================================================================ slips (rendered as meant; listed in the notes)
SLIPS = [
    ("naadhipatipaccayā … (", "naadhipatipaccayā… ("),          # ^7-22-5 space before «…»
    ("(sabbattha dve )", "(sabbattha dve)"),                    # ^7-22-24 space before «)»
    ("vipāke dve …pe…", "vipāke dve…pe…"),                      # ^7-22-24 space before «…pe…»
    ("jhānapaccayena paccayo … ", "jhānapaccayena paccayo… "),  # ^7-22-23 space before «…»
    ("paccayo…vigatapaccayena", "paccayo… vigatapaccayena"),    # ^7-22-23 space missing after «…»
    ("anattānupassanā, ajjhattārammaṇāya", "anattānupassanā ajjhattārammaṇāya"),   # ^7-22-19 (1) stray comma (= 2-05)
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

# ================================================================ family B extensions (Pañhāvāro)
for _k in TWO:
    _st, _v = STEM[_k], MEM[_k]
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
    B.nom(f"{_st}aṃ cuticittaṃ", f"{M28.CUTICITTA} {_v}", True)
    B.dat(f"{_st}assa upapatticittassa", f"{M28.UPAPATTICITTA} {_v}")
    B.nom(f"{_st}aṃ bhavaṅgaṃ", f"{B.BHAVANGA} {_v}", True)
    B.dat(f"{_st}āya āvajjanāya", f"{B.AVAJJANA} {_v}")
    B.dat(f"{_st}assa vuṭṭhānassa", f"{B.VUTTHANA} {_v}")
    B.nom(f"{_st}aṃ anulomaṃ", f"{B.ANULOMA} {_v}", True)
    B.ACC[f"{_st}e pahīne kilese"] = B.ACC["pahīne kilese"].replace("các phiền não", f"các phiền não {_v}")
    B.NOMY[f"{_st}o rāgo"] = f"{B.KILESA_W['rāg']} {_v}"
    for _a, _av in ANUP.items():                          # strong support: the three contemplations (= 2-14)
        B.nom(f"{_st}ā {_a}ānupassanā", f"{ANUPASSANA.format(x=_av)} {_v}", True)
        B.dat(f"{_st}āya {_a}ānupassanāya", f"{ANUPASSANA.format(x=_av)} {_v}")
    for _aj in AJ:                                        # two members (this triplet + ajjhatta), Pāli order
        _b = both(_k, _aj)
        B.SAMANGI_C[f"{_st}a{_aj}"] = _b
        _acc = "ajjhattaṃ" if _aj == "ajjhatt" else "bahiddhā"
        _pl = "ajjhatte" if _aj == "ajjhatt" else "bahiddhā"
        _nom = "ajjhattā" if _aj == "ajjhatt" else "bahiddhā"
        B.ACC[f"{_st}e {_pl} khandhe"] = f"các {K} {_b}"
        B.nom(f"{_st}ā {_nom} khandhā", f"các {K} {_b}")
        B.ACC[f"{_st}aṃ {_acc} dibbaṃ cakkhuṃ"] = f"{B.DIBBACAKKHU} {_b}"
for _aj, _ajv in AJ.items():                              # ajjhattaṃ / bahiddhā X (object) = «X ở nơi bản thân …»
    _acc = "ajjhattaṃ" if _aj == "ajjhatt" else "bahiddhā"
    for _a in ("viññāṇañcāyatana", "nevasaññānāsaññāyatana"):
        B.ACC[f"{_acc} {_a}ṃ"] = f"{ARUPA[_a]} {_ajv}"
B.LEX_KEYS[:] = sorted(B.LEX, key=len, reverse=True)

_clause_prev = B.clause
ELL = re.compile(r"…(?:pe…)? ")


def clause(c):
    """= 2-14 clause rule, + bare objects of two words («dibbaṃ sotadhātuṃ… iddhividhañāṇaṃ… <X Y khandhe>
    aniccato…pe… vipassati», ^7-22-13): the objects before the aggregates belong to the verb cut off before them,
    so they stay a bare list and the aggregates clause is rendered on its own"""
    c = c.strip()
    pieces = ELL.split(c)
    for j in range(1, len(pieces)):
        rest = "…pe… ".join(pieces[j:])
        if all(p.strip() in B.ACC for p in pieces[:j]) and \
                re.match(r"\S+ \S+ khandhe (?:aniccato|garuṃ katvā assādeti)", rest):
            return "… ".join(B.ACC[p.strip()] for p in pieces[:j]) + "… " + clause(rest)
    return _clause_prev(c)


B.clause = clause
B.LEX.setdefault("nirodhā vuṭṭhahantassa", ("PRE", B.NIRODHA_VUTTHA))   # «…pe… nirodhā vuṭṭhahantassa… X» (= 1-04)
B.LEX_KEYS[:] = sorted(B.LEX, key=len, reverse=True)
for _k in TWO:                                            # «pañcaviññāṇasahagataṃ Xṃ ekaṃ khandhaṃ» (1-04 comma rule)
    A.X_ADJ[f"pañcaviññāṇasahagataṃ {STEM[_k]}aṃ"] = f"{A.X_ADJ['pañcaviññāṇasahagataṃ']}, {MEM[_k]}"

# ================================================================ notes new in this chapter (read by 2-14's note hooks)
SAMKHITTA, SABBATTHA_N, SADISA, MOHA = M214.SAMKHITTA, M214.SABBATTHA_N, M214.SADISA, M214.MOHA
NINNANAKARANA = "không có sự khác biệt"                   # ninnānākaraṇaṃ (= 3-06; pi-6 natthi nānākaraṇaṃ)
NOTE_16 = {
    "saṃkhittaṃ, sabbattha dve": f"{SAMKHITTA}, {SABBATTHA_N.format(n=S.NUMW['dve'])}",          # = 2-14 «… nava»
    "saṃkhittaṃ, sabbattha cattāri": f"{SAMKHITTA}, {SABBATTHA_N.format(n=S.NUMW['cattāri'])}",
    "sabbattha dve. Evaṃ gaṇetabbaṃ":
        f"{SABBATTHA_N.format(n=S.NUMW['dve'])}. {cap(C.VERB_EVAM['gaṇetabbaṃ'])}",
    "anulomasahajātasadisaṃ, ninnānākaraṇaṃ": f"{M214.NOTE_14['anulomasahajātasadisaṃ']}, {NINNANAKARANA}",
    "nahetusadiso. Moho natthi": f"{SADISA.format(y=S.cond_neg_name('hetu'))}. Không có {MOHA}",   # = 2-14 words
}
for _k, _v in NOTE_16.items():
    assert _k not in M214.NOTE_14
    M214.NOTE_14[_k] = _v
M214.NOTE_14.setdefault("sabbattha dve", SABBATTHA_N.format(n=S.NUMW["dve"]))   # = A «(sabbattha N)» (B count path)
assert A.note_inner("sabbattha dve") == M214.NOTE_14["sabbattha dve"]

# ================================================================ Paṭicca lines new in this chapter
# several «Xpaccayā – <dist>» runs on one line whose condition chain carries a note (^7-22-6, ^7-22-7):
# 2-03's MID_CHAIN, extended in memory with «Xpaccayā (note)» and «… (note) Ypaccayā»
_COND = r"(?:na|no)?[a-zāīū]+paccayā"
_NOTE = r"\([^()]*\)"
M23.MID_CHAIN = re.compile(rf"(?P<d>.+?)(?P<sep>…pe… |… |, )(?P<c>(?:{_NOTE} )?{_COND}(?: {_NOTE})?"
                           rf"(?:(?:…(?:pe…)? |, | )(?:{_NOTE} )?{_COND}(?: {_NOTE})?)*(?:… (?:tīṇi|dve|ekaṃ))?)")
_dist_run_prev = M23.dist_run


def dist_run(d, name):
    """+ a run that ends «…pe…. (n)» (the full stop after the ellipsis is dropped, = the models' «… (1)») or has a
    sentence break «…pe…. Paṭisandhikkhaṇe» inside (^7-22-6: «… Vào khoảnh khắc kết nối tái sinh»)"""
    d = d.strip()
    m = re.fullmatch(r"(?P<d>.*?) (?P<n>\(\d+\))", d)
    num = " " + m["n"] if m else ""
    if m:
        d = m["d"]
    if d.endswith("…pe…."):
        d = d[:-1]
    sents = d.split("…pe…. ")
    if len(sents) == 1:
        return _dist_run_prev(d, name) + num
    outs = [_dist_run_prev(s + ("…pe…" if j < len(sents) - 1 else ""), name) for j, s in enumerate(sents)]
    return " ".join([outs[0]] + [cap(o) for o in outs[1:]]) + num


M23.dist_run = dist_run
BARE_CUT = re.compile(r"(?P<h>.+?)…pe… (?P<x>\S+ \S+) ekaṃ…pe…\.(?P<n> \(\d+\))?")
CUT_ONE = "một cái {x}"   # «X ekaṃ…pe…» (khandhaṃ cut off by the source; «cái» stands for the noun; reported)
_translate_vara_16 = M3.translate_vara


def translate_vara_16(t, name):
    """+ «A dhammaṃ paṭicca B dhammo uppajjati <chain>…pe… <adj> <member> ekaṃ…pe….» (^7-22-7 (1)): the noun is
    cut off after «ekaṃ»; the bare accusative = «tùy thuộc vào …» (2-09 rule)"""
    try:
        return _translate_vara_16(t, name)
    except (ValueError, KeyError) as e:
        err = e
    nt = M3.split_dhammadhamma(normalize(t)).strip()
    m = BARE_CUT.fullmatch(nt)
    if m:
        hm = M23.HEAD_RE.fullmatch(m["h"])
        if hm and re.fullmatch(M23.VARA_PALI[name], hm["r"]) and m["x"] in A.X_ADJ:
            with C.vara(name):
                out = S.FRAME.format(a=C._acc(hm["a"]), b=C._nom(hm["b"]), c=M23.chain_any(hm["c"]))
            return (out + "… " + S.PATICCA.format(a=CUT_ONE.format(x=A.X_ADJ[m["x"]])) + "…"
                    + (m["n"] or ""))
    raise err


M3.translate_vara = translate_vara_16


# ================================================================ count lines: a run of conditions cut by «…pe…»
def count_runs(text):
    """= 2-08 count_runs, + a run of conditions sharing one count that «…pe…» cuts in the middle («naanantare
    nasamanantare … nakamme…pe… nonatthiyā novigate dve»): the cut stands as «…» inside the run, the last part of
    the run is joined with «và» («… điều kiện nghiệp… không do điều kiện vắng mặt và không do … có hai»)"""
    toks = re.findall(r"…pe…|…|\([^)]*\)|[,;.]|[^\s,;.…()]+", A.normalize(text))
    items, i = [], 0
    while i < len(toks):
        t = toks[i]
        if S.ABL_RE.fullmatch(low(t)):
            items.append(("A", S.parse_abl(t)))
        elif A._loc(t):
            parts, run = [], []
            while i < len(toks):
                if A._loc(toks[i]):
                    k, neg = A._loc(toks[i])
                    run.append(S.count_loc(k, "ekaṃ", neg).rsplit(" có ", 1)[0][len("trường hợp "):])
                    i += 1
                elif toks[i] in ("…pe…", "…") and run and i + 1 < len(toks) and A._loc(toks[i + 1]):
                    parts.append(run)
                    run = []
                    i += 1
                else:
                    break
            parts.append(run)
            if i < len(toks) and toks[i] in A.NUM:
                body = "… ".join([", ".join(p) for p in parts[:-1]] + [join_and(parts[-1])])
                items.append(("C", f"trường hợp {body} có {S.NUMW[toks[i]]}"))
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


_count_line_b_16 = M3.count_line_b


def count_line_b(text):
    try:
        return _count_line_b_16(text)
    except ValueError as e:
        if "condition run without a count" not in str(e):
            raise
    return " ".join(count_runs(x) for x in B.split_sents(B.norm(normalize(text)).strip()))


M3.count_line_b = count_line_b

# ================================================================ headings and exact lines
TIKA_HEAD = S.translate_heading_text("Ajjhattārammaṇattikaṃ")
M3.EXACT_03.update({
    "Ajjhattārammaṇattikaṃ niṭṭhitaṃ.": f"{TIKA_HEAD} {S.NITTHITA}.",
})


# ================================================================ line driver (= 1-03 driver)
def build(lines, debug=False):
    return M3.build(lines, debug)


# ================================================================ checks
CROSS_BOOK = [(x, 1) for x in PI1_MATRIX + PI1_AJJHATTA]


def check_cross_book():
    texts = {b: "\n".join(p.read_text(encoding="utf-8") for p in sorted(S.RAILS_DIR[b].glob("*.md")))
             for b in {b for _, b in CROSS_BOOK}}
    missing = [(s, b) for s, b in CROSS_BOOK if s not in texts[b]]
    for s, b in missing:
        print(f"CROSS-BOOK MISSING in pi-{b}: {s}")
    assert not missing
    print(f"2-16 cross-book asserts: {len(CROSS_BOOK)} strings found")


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
        print(f"MODEL DIFF line {i}:\n  {name}: {a}\n  2-16: {b}")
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
    M214.check_cross_book()
    check_cross_book()
    out_lines = [unicodedata.normalize("NFC", x) for x in out_lines]
    text = "\n".join(out_lines)
    assert len(out_lines) == len(pali)
    assert all(bool(a.strip()) == bool(b.strip()) for a, b in zip(pali, out_lines))
    diff = check_models(pali, out_lines)
    probs = S.check_lines(pali, text, "2-16")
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
