# -*- coding: utf-8 -*-
"""pi-7 Vietnamese zero-shot, chapter 2-08-parittarammanattika (Parittārammaṇattikaṃ, whole chapter).

Every repeated frame comes from the frame setters (imported, extended in memory only; no other file is edited):
    family A  build_1-01A_vi   Paṭiccavāra frames, distribution phrases, Saṅkhyāvāra count lines, notes
    family C  build_1-01C_vi   vāra frames (sahajāta / paccaya / nissaya / saṃsaṭṭha / sampayutta), notes
    family B  build_1-01B_vi   Pañhāvāra frame «A làm điều kiện bằng điều kiện X cho B», LEX, prose clauses
    1-03      build_1-03_vi    the line driver of a later triplet chapter (A + C + B), reused as it is
    1-05      build_1-05_vi    its clause / note layers (stack on 1-03's)
    2-03      build_2-03_vi    its layers: several «Xpaccayā – …» runs on one line, condition chains with notes,
                               two-word subjects in B's clause frames, NOTE_23
build_2-07_vi.py (paritta triplet) was not final when this was built (its --debug left 66 lines open, no output):
it is NOT imported; only the three paritta member words are copied, from pi-1 ^1-M1-12 (asserted), the same strings
2-07 uses («hạn hẹp», «rộng lớn», «không thể đo lường»).
What is new here: the parittārammaṇa members (pi-1 ^1-M1-13) and the prose of the object / predominance /
proximity / strong-support explanations (all in notes-2-08.md).

    python -I -X utf8 -B build_2-08_vi.py           writes AI_translation/vietnamese/…/2-08-parittarammanattika.md
    python -I -X utf8 -B build_2-08_vi.py --debug   prints the lines no rule covers (writes nothing)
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
M23 = importlib.import_module("build_2-03_vi")     # 2-03 layers (finished chapter)
C, A, S, B = M3.C, M3.A, M3.S, M3.B
assert M5.B is B and M23.B is B and M23.M3 is M3
cap, low, join_and = S.cap, S.low, S.join_and

NAME = "2-08-parittarammanattika.md"
PALI = S.PALI_DIR / NAME
OUT = S.OUT_DIR / NAME
K, MB, VAT = S.KHANDHA, S.MAHABHUTA, S.VATTHU
MODELS = ["1-01-kusalattika.md", "1-02-vedanattika.md", "1-03-vipakattika.md", "1-04-upadinnattika.md",
          "1-05-sankilitthattika.md", "2-01-vitakkattika.md", "2-02-pitittika.md", "2-03-dassanenapahatabbattika.md",
          "2-09-hinattika.md"]

# ================================================================ the parittārammaṇa triplet (pi-1 matrix ^1-M1-13)
MEM = {   # category key -> pi-1 matrix wording after «Các hiện tượng »
    "parittārammaṇa": "có đối tượng hạn hẹp",
    "mahaggatārammaṇa": "có đối tượng rộng lớn",
    "appamāṇārammaṇa": "có đối tượng không thể đo lường",
}
PI1_MATRIX = [f"({l}) Các hiện tượng {v}." for l, v in zip("abc", MEM.values())]
STEM = {k: k[:-1] for k in MEM}
PAR = {"paritt": "hạn hẹp", "mahaggat": "rộng lớn", "appamāṇ": "không thể đo lường"}   # paritta triplet (pi-1 ^1-M1-12)
PI1_PARITTA = [f"({l}) Các hiện tượng {v}." for l, v in zip("abc", PAR.values())]
BOTH = "vừa {a} vừa {b}"                                  # two triplet members, Pāli order (5-07 Tikatika rule)
AHETUKA = M5.AHETUKA                                      # «không có gốc rễ»
VIPAKA_AND = "là quả của nghiệp và {c}"                   # vipākānaṃ + member (1-02 form; member has no «và»)
CUTICITTA, UPAPATTICITTA = "tâm lúc chết", "tâm tái sinh"  # (= 1-02 / 2-02)
PACCAVEKKHANA = "sự quán xét về {x}"                       # Xpaccavekkhaṇaṃ (B paccavekkhati «quán xét»)


def both(st, pst):
    return BOTH.format(a=MEM[st + "a"], b=PAR[pst])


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
    C.BARE_ADJ[_st + "aṃ"] = S.CAT_NOUN.format(a=_v)      # «Paṭisandhikkhaṇe mahaggatārammaṇaṃ…pe…» (= 2-03)

# ================================================================ slips (rendered as meant; listed in the notes)
SLIPS = [
    ("dve khandhā…namaggapaccayā", "dve khandhā… namaggapaccayā"),          # ^7-14-8 space missing after «…»
    ("Appamāṇārammaṇaṃ mahaggatā khandhā", "Appamāṇārammaṇā mahaggatā khandhā"),   # ^7-14-16 -aṃ for -ā
    ("samāpattiṃ uppādeti appamāṇārammaṇā saddhā", "samāpattiṃ uppādeti. Appamāṇārammaṇā saddhā"),  # ^7-14-27 «.»
    ("paccayena paccaya…", "paccayena paccayo…"),                            # ^7-14-33 paccaya for paccayo (twice)
]
_normalize_prev = M3.normalize


def normalize(t):
    for a, b in SLIPS:
        t = t.replace(a, b)
    return _normalize_prev(t)


M3.normalize = normalize
_translate_vara_prev = M3.translate_vara                  # 2-03's driver normalizes with its own function first


def translate_vara(t, name):
    for a, b in SLIPS:
        t = t.replace(a, b)
    return _translate_vara_prev(t, name)


M3.translate_vara = translate_vara

# ================================================================ family B extensions (Pañhāvāro)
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
    # object / proximity material with the member
    B.nom(f"{_st}aṃ cuticittaṃ", f"{CUTICITTA} {_v}", True)
    B.dat(f"{_st}assa upapatticittassa", f"{UPAPATTICITTA} {_v}")
    B.nom(f"{_st}aṃ bhavaṅgaṃ", f"{B.BHAVANGA} {_v}", True)
    B.dat(f"{_st}āya āvajjanāya", f"{B.AVAJJANA} {_v}")
    B.dat(f"{_st}assa vuṭṭhānassa", f"{B.VUTTHANA} {_v}")
    B.nom(f"{_st}aṃ anulomaṃ", f"{B.ANULOMA} {_v}", True)
    for _n in ("iddhividhañāṇa", "cetopariyañāṇa"):
        B.ACC[f"{_st}aṃ {_n}ṃ"] = f"{NANA[_n]} {_v}"
        B.nom(f"{_st}aṃ {_n}ṃ", f"{NANA[_n]} {_v}", True)
    B.ACC[f"{_st}e pahīne kilese"] = B.ACC["pahīne kilese"].replace("các phiền não", f"các phiền não {_v}")  # = 2-03
    B.NOMY[f"{_st}o rāgo"] = f"{B.KILESA_W['rāg']} {_v}"
    # strong-support material with the member
    B.ACC[f"{_st}aṃ saddhaṃ"] = f"{B.QUALITIES['saddh']} {_v}"
    B.ACC[f"{_st}aṃ sīlaṃ"] = f"{B.QUALITIES['sīl']} {_v}"
    B.nom(f"{_st}ā saddhā", f"{B.QUALITIES['saddh']} {_v}", True)
    B.dat(f"{_st}āya saddhāya", f"{B.QUALITIES['saddh']} {_v}")
    B.VERBS[f"{_st}aṃ jhānaṃ uppādeti"] = f"{B.VERBS['jhānaṃ uppādeti']} {_v}"
    # two triplet members (this one + paritta), Pāli order
    for _p in PAR:
        B.ACC[f"{_st}e {_p}e khandhe"] = f"các {K} {both(_st, _p)}"
        B.nom(f"{_st}ā {_p}ā khandhā", f"các {K} {both(_st, _p)}")
        B.SAMANGI_C[f"{_st}a{_p}a"] = both(_st, _p)
# words without a member (B constants)
B.ACC.setdefault("dibbaṃ cakkhuṃ", B.DIBBACAKKHU)
B.ACC.setdefault("dibbaṃ sotadhātuṃ", B.DIBBASOTA)
for _n, _nv in B.NANA:
    B.ACC.setdefault(f"{_n}ṃ", _nv)
for _a, _av in B.ARUPA:
    B.ACC.setdefault(f"{_a}ṃ", _av)
PV_X = {   # Xpaccavekkhaṇaṃ: what is reviewed
    "paṭhamajjhāna": B.JHANA_N.format(o="thứ nhất"), "nevasaññānāsaññāyatana": ARUPA["nevasaññānāsaññāyatana"],
    "dibbacakkhu": B.DIBBACAKKHU, "dibbasotadhātu": B.DIBBASOTA,
    "iddhividhañāṇa": NANA["iddhividhañāṇa"], "cetopariyañāṇa": NANA["cetopariyañāṇa"],
    "pubbenivāsānussatiñāṇa": NANA["pubbenivāsānussatiñāṇa"], "yathākammūpagañāṇa": NANA["yathākammūpagañāṇa"],
    "anāgataṃsañāṇa": NANA["anāgataṃsañāṇa"],
    "magga": "con đường", "phala": B.PHALA, "nibbāna": B.NIBBANA,
}
for _x, _xv in PV_X.items():
    B.ACC[f"{_x}paccavekkhaṇaṃ"] = PACCAVEKKHANA.format(x=_xv)
    B.nom(f"{_x}paccavekkhaṇaṃ", PACCAVEKKHANA.format(x=_xv), True)
B.ACC["rāgaṃ dosaṃ"] = f"{B.ACC['rāgaṃ']}, {B.ACC['dosaṃ']}"   # ^7-14-25 «rāgaṃ dosaṃ…»: comma missing
# objects whose verb the ellipsis leaves out («vipassanaṃ…pe… abhiññaṃ…pe… samāpattiṃ uppādeti»; = 2-01 ACC7)
for _w, _wv in {"samāpattiṃ": "thành tựu thiền", "abhiññaṃ": "sự hiểu biết trực tiếp", "vipassanaṃ": "sự thấu suốt",
                "uposathakammaṃ": "ngày trai giới"}.items():
    assert _w == "uposathakammaṃ" or _wv in B.VERBS[_w[:-1] + "ṃ uppādeti"]
    B.ACC.setdefault(_w, _wv)
assert "ngày trai giới" in B.VERBS["uposathakammaṃ karoti"]
SEE_CUT = M3.SEE_SHORT + "…"                                 # «X aniccato…pe… vipassati» (verb said once, up front)
B.CLAUSE_RE[:0] = [(r"(?P<x>.+) aniccato…pe… vipass(?:ati|anti)", SEE_CUT)]
_clause_prev = B.clause


def clause(c):
    """+ «vipassanaṃ…pe… abhiññaṃ…pe… samāpattiṃ uppādeti» = 1-05 uppadeti_list («làm phát sinh A… B… C»), …pe… = …"""
    c = c.strip()
    if re.fullmatch(r"(?:\S+…(?:pe…)? )+\S+ uppādeti", c) and "…pe…" in c:
        try:
            return M5.uppadeti_list(c.replace("…pe… ", "… "))
        except KeyError:
            pass
    return _clause_prev(c)


B.clause = clause
_prose_prev = B.prose
ACC_SEP = re.compile(r"(, |…(?:pe…)? )")
UPANISSAYA_V = M3.UPANISSAYA_V                             # «nương tựa vào {x}, {v}» (= B / 1-03)


def prose(text):
    """+ «A…pe… B, C…pe… D upanissāya V» (objects with commas before upanissāya): the commas belong to the object
    list, so «nương tựa vào» stands before the whole list («Nương tựa vào giới hạnh… trí tuệ, sự tham đắm… , …»)"""
    m = re.fullmatch(r"(?P<x>[^;]*?, [^;]*?) upanissāya (?P<v>.+)", text.strip())
    if m:
        parts = ACC_SEP.split(m["x"])
        if all((p in B.ACC) if i % 2 == 0 else True for i, p in enumerate(parts)):
            x = "".join(B.ACC[p] if i % 2 == 0 else ("… " if p.startswith("…") else p) for i, p in enumerate(parts))
            return UPANISSAYA_V.format(x=x, v=prose(m["v"]))
    return _prose_prev(text)


B.prose = prose
B.LEX_KEYS[:] = sorted(B.LEX, key=len, reverse=True)

# ================================================================ notes, headings, exact lines
VARA_N = {w: low(S.SECTION[w]) for w in C.VARA}
FIVE = ("Sahajātavāro", "Paccayavāro", "Nissayavāro", "Saṃsaṭṭhavāro", "Sampayuttavāro")
FIVE_VI = join_and([VARA_N[v] for v in FIVE])                # = 1-05 / 2-02 heading
REF_M = "phần về những gì " + MEM["mahaggatārammaṇa"]        # mahaggatārammaṇe (4-10 reference form)
NOTE_28 = {
    "mahaggatārammaṇe paṭisandhi natthi": f"ở {REF_M} không có {C.PATISANDHI_N}",     # 1-02 «(ở trường hợp …)»
    "napacchājātapaccayañca naāsevanapaccayañca naadhipatisadisaṃ":
        f"cả {S.cond_neg_name('pacchājāta')} và {S.cond_neg_name('āsevana')} đều giống như "
        f"{S.cond_neg_name('adhipati')}",
    "Sahajātavāropi paccayavāropi nissayavāropi saṃsaṭṭhavāropi sampayuttavāropi paṭiccavārasadiso":
        "Cả " + ", ".join(VARA_N[v] for v in FIVE[:-1]) + f" và {VARA_N['Sampayuttavāro']} đều giống như "
        f"{VARA_N['Paṭiccavāro']}",                         # = 2-02 ^7-U295 (paṭiccavārasadisā)
    "paṭiccavārasadisā kātabbā": f"{C.KATABBA} giống như {VARA_N['Paṭiccavāro']}",
}
for _k, _v in NOTE_28.items():
    assert _k not in M23.NOTE_23
    M23.NOTE_23[_k] = _v                                     # read by 2-03's note hooks (A / B / 1-03)
TIKA_HEAD = S.translate_heading_text("Parittārammaṇattikaṃ")
M3.HEAD_03["Sahajāta-paccaya-nissaya-saṃsaṭṭha-sampayuttavāro"] = cap(FIVE_VI)
M3.EXACT_03.update({
    "Parittārammaṇattikaṃ niṭṭhitaṃ.": f"{TIKA_HEAD} {S.NITTHITA}.",
    "Pañhāvāro.": S.SECTION["Pañhāvāro"] + ".",
})

# ================================================================ count lines: runs of conditions sharing a count
ALL_SAME = {"sabbattha": A.SABBATTHA_EKAM.split(" đều")[0]}


def count_runs(text):
    """= 2-01 count7 / 4-10: «indriye jhāne magge sampayutte atthiyā tīṇi» «trường hợp a, b … và e có ba»"""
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


_count_line_b_prev = M3.count_line_b


def count_line_b(text):
    try:
        return _count_line_b_prev(text)
    except ValueError as e:
        if "count without number" not in str(e):
            raise
    return " ".join(count_runs(x) for x in B.split_sents(B.norm(normalize(text)).strip()))


M3.count_line_b = count_line_b


# ================================================================ line driver (= 1-03 driver)
def build(lines, debug=False):
    return M3.build(lines, debug)


# ================================================================ checks
CROSS_BOOK = [(x, 1) for x in PI1_MATRIX + PI1_PARITTA]


def check_cross_book():
    texts = {b: "\n".join(p.read_text(encoding="utf-8") for p in sorted(S.RAILS_DIR[b].glob("*.md")))
             for b in {b for _, b in CROSS_BOOK}}
    missing = [(s, b) for s, b in CROSS_BOOK if s not in texts[b]]
    for s, b in missing:
        print(f"CROSS-BOOK MISSING in pi-{b}: {s}")
    assert not missing
    print(f"2-08 cross-book asserts: {len(CROSS_BOOK)} strings found")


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
        print(f"MODEL DIFF line {i}:\n  {name}: {a}\n  2-08: {b}")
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
            for i, l in enumerate(out_lines, 1):
                if l.strip():
                    print(i, l)
        return
    S.check_cross_book()
    A.check_cross_book()
    C.check_cross_book()
    B.check_cross_book_b()
    M3.check_cross_book()
    M5.check_cross_book()
    M23.check_cross_book()
    check_cross_book()
    out_lines = [unicodedata.normalize("NFC", x) for x in out_lines]
    text = "\n".join(out_lines)
    assert len(out_lines) == len(pali)
    assert all(bool(a.strip()) == bool(b.strip()) for a, b in zip(pali, out_lines))
    diff = check_models(pali, out_lines)
    probs = S.check_lines(pali, text, "2-08")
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
