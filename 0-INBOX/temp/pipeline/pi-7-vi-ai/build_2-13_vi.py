# -*- coding: utf-8 -*-
"""pi-7 Vietnamese zero-shot, chapter 2-13-atitattika (Atītattikaṃ, whole chapter; Pañhāvāro only).

Every repeated frame comes from the frame setters (imported, extended in memory only; no other file is edited):
    family A  build_1-01A_vi   count lines, notes
    family C  build_1-01C_vi   notes, exact lines
    family B  build_1-01B_vi   Pañhāvāra frame «A làm điều kiện bằng điều kiện X cho B», LEX, prose clauses
    1-03/1-05/2-05             the line driver of a later triplet chapter and its extensions, as they are
What is new here: the three members of the atīta triplet (pi-1 matrix ^1-M1-18: «thuộc quá khứ / thuộc tương lai /
thuộc hiện tại») and the phrases built on them; the «sampadā … patthayamāno» series of the future strong support
(pi-1 sampadā «sự thành tựu về …», pi-2 vaṇṇa «vẻ đẹp», pi-1 patthanā «sự mong ước»); the notes this chapter has
and the earlier chapters have not (all in notes-2-13.md).

    python -I -X utf8 -B build_2-13_vi.py           writes AI_translation/vietnamese/…/2-13-atitattika.md
    python -I -X utf8 -B build_2-13_vi.py --debug   prints the lines no rule covers (writes nothing)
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
M25 = importlib.import_module("build_2-05_vi")     # later-triplet driver stack (1-03 + 1-05 + 2-05 layers)
M3, M5 = M25.M3, M25.M5
C, A, S, B = M3.C, M3.A, M3.S, M3.B
cap, low, join_and = S.cap, S.low, S.join_and

NAME = "2-13-atitattika.md"
PALI = S.PALI_DIR / NAME
OUT = S.OUT_DIR / NAME
K, MB, VAT = S.KHANDHA, S.MAHABHUTA, S.VATTHU
BUILDER_2_12 = HERE / "build_2-12_vi.py"

# ================================================================ the atīta triplet (pi-1 matrix ^1-M1-18)
MEM = {   # category key -> pi-1 matrix wording after «Các hiện tượng »
    "atīta": "thuộc quá khứ",
    "anāgata": "thuộc tương lai",
    "paccuppanna": "thuộc hiện tại",
}
PI1_MATRIX = [f"({l}) Các hiện tượng {v}." for l, v in zip("abc", MEM.values())]
AT_V, AN_V, PA_V = MEM.values()
CETANA = A.CETANA                                         # «chủ ý {a}»
ADHIPATI = "yếu tố chủ đạo {v}"                           # Xādhipati (= B «Xādhipati», 2-05 / 2-11)
VIPAKA_AND = M25.VIPAKA_AND                               # «là quả của nghiệp và {c}» (1-02 / 2-05)
assert VIPAKA_AND == "là quả của nghiệp và {c}"
VIPAKA_AFTER = "{c} là quả của nghiệp"                    # «<member> vipākānaṃ khandhānaṃ» (member first, Pāli order)


def F(k):
    """a-stem forms: acc sg, nom sg, nom pl, acc pl, dat sg, gen/dat pl, fem dat sg"""
    st = k[:-1]
    return {"acc": st + "aṃ", "nom": st + "o", "pl": st + "ā", "accpl": st + "e", "dat": st + "assa",
            "gen": st + "ānaṃ", "fdat": st + "āya"}


# ---- the «sampadā» series (anāgataṃ cakkhusampadaṃ patthayamāno …)
SAMPADA = "sự thành tựu về {x}"                           # pi-1 ^1-M2-136 sīlasampadā «Sự thành tựu về giới hạnh»
VANNA = "vẻ đẹp"                                          # vaṇṇa (pi-2 vaṇṇaṃ paṭicca «dựa vào vẻ đẹp»)
SAMPADA_X = {"cakkhu": "mắt", "sota": "tai", "ghāna": "mũi", "jivhā": "lưỡi", "kāya": "thân", "vaṇṇa": VANNA,
             "sadda": "âm thanh", "gandha": "mùi", "rasa": "vị", "phoṭṭhabba": "vật xúc chạm"}
PATTHAYA_V = "trong khi mong ước {x}, {v}"                # X patthayamāno V (= 2-12 PATTHAYA; pi-1 patthanā «sự mong ước»)
PATTHAYA = PATTHAYA_V.split(", ")[0]                      # «X patthayamāno…pe…» «trong khi mong ước X…»
PATTHAYA_ALONE = PATTHAYA.split(" {x}")[0]                # «…patthayamāno…pe…» (object cut off) «trong khi mong ước…»
SHARED_2_12 = [f'PATTHAYA = "{PATTHAYA_V}"', f'SAMPADA = "{SAMPADA}"', f'"vaṇṇa": "{VANNA}"']   # strings 2-12 also has
KAYIKA_CUT = "những gì nơi thân"                          # «kāyikassa…pe…» (noun cut off; 2-05 «những gì …»)
assert B.SUKHA_K.endswith(" nơi thân")

S.CAT.update(MEM)
for _k, _v in MEM.items():
    _f = F(_k)
    noun = S.CAT_NOUN.format(a=_v)
    B.nom(f"{_f['nom']} dhammo", noun, True)
    B.dat(f"{_f['dat']} dhammassa", noun)
    B.nom(f"{_f['pl']} hetū", f"các gốc rễ {_v}")
    B.nom(f"{_f['pl']} khandhā", f"các {K} {_v}")
    B.nom(f"{_f['pl'][:-1]}ādhipati", ADHIPATI.format(v=_v), True)        # paccuppannādhipati
    B.nom(f"purimā purimā {_f['pl']} khandhā", f"các {K} {_v} trước, trước nữa")
    B.dat(f"pacchimānaṃ pacchimānaṃ {_f['gen']} khandhānaṃ", f"các {K} {_v} sau, sau nữa")
    B.dat(f"{_f['gen']} khandhānaṃ", f"các {K} {_v}")
    B.nom(f"{_f['pl']} cetanā", CETANA.format(a=_v), True)
    B.nom(f"pacchājātā {_f['pl']} khandhā", f"các {K} {_v} sinh ra sau")
    B.dat(f"{_f['gen']} vipākānaṃ khandhānaṃ", f"các {K} {VIPAKA_AFTER.format(c=_v)}")
    B.nom(f"vipāko {_f['nom']} eko khandho", f"một {K} {VIPAKA_AND.format(c=_v)}", True)
    B.nom(f"{_f['pl']} saddhā", f"{B.QUALITIES['saddh']} {_v}", True)    # = 2-05
    B.dat(f"{_f['fdat']} saddhāya", f"{B.QUALITIES['saddh']} {_v}")
    B.ACC[f"{_f['accpl']} khandhe"] = f"các {K} {_v}"
    for _w in ("cakkhuṃ", "sotaṃ", "saddhaṃ", "sīlaṃ", "utuṃ"):         # «atītaṃ cakkhuṃ» «mắt thuộc quá khứ»
        B.ACC[f"{_f['acc']} {_w}"] = f"{B.ACC[_w]} {_v}"
    B.nom(f"{_f['acc']} utu", f"{B.UTU} {_v}", True)                     # ^7-19-8 «paccuppannaṃ utu…» (gender as written)
    B.SAMANGI_C[_k] = _v
B.ACC["paccuppannaṃ bhojanaṃ senāsanaṃ"] = f"{B.BHOJANA}, {B.SENASANA} {PA_V}"   # no «ca» in the source: a comma
for _s, _sv in SAMPADA_X.items():
    B.ACC[f"{_s}sampadaṃ"] = SAMPADA.format(x=_sv)
    B.nom(f"{_s}sampadā", SAMPADA.format(x=_sv), True)
B.ACC[f"anāgataṃ cakkhusampadaṃ"] = f"{SAMPADA.format(x='mắt')} {AN_V}"
B.nom("anāgatā cakkhusampadā", f"{SAMPADA.format(x='mắt')} {AN_V}", True)
B.dat("kāyikassa", KAYIKA_CUT)
B.LEX_KEYS[:] = sorted(B.LEX, key=len, reverse=True)

# ---- clauses cut short by «…pe…»
B.CLAUSE["dānaṃ datvā sīlaṃ samādiyitvā uposathakammaṃ"] = B.DANA     # «uposathakammaṃ…pe…» (katvā taṃ cut off)
B.CLAUSE["dānaṃ datvā sīlaṃ samādiyitvā"] = B.DANA.rsplit(", ", 1)[0]  # «sau khi bố thí, thọ trì giới hạnh»
assert B.CLAUSE["dānaṃ datvā sīlaṃ samādiyitvā"] == "sau khi bố thí, thọ trì giới hạnh"
B.VERBS.setdefault("paccavekkhati", "quán xét")                        # «…pe… paccavekkhati» (object cut off; B «quán xét {x}»)
assert ("(?P<x>.+) paccavekkh(?:ati|anti)", "quán xét {x}") in B.CLAUSE_RE

# ================================================================ slips (rendered as meant; listed in the notes)
SLIPS = [
    ("vipāko paccuppano eko", "vipāko paccuppanno eko"),             # ^7-19-13 «paccuppano» (one n)
    ("dānaṃ deti sīlaṃ samādiyati", "dānaṃ deti, sīlaṃ samādiyati"),  # ^7-19-8 (1) comma missing
    ("ghānasampadaṃ jivhāsampadaṃ", "ghānasampadaṃ, jivhāsampadaṃ"),  # ^7-19-8 (1) separator missing
    ("phoṭṭhabbasampadaṃ…patthayamāno", "phoṭṭhabbasampadaṃ… patthayamāno"),   # ^7-19-8 (1) space missing
]
_normalize_prev = M3.normalize


def normalize(t):
    for a, b in SLIPS:
        t = t.replace(a, b)
    return _normalize_prev(t)


M3.normalize = normalize

# ================================================================ the «patthayamāno» clause
_clause_prev = B.clause


def patthaya_item(p):
    p = p.strip()
    if p == "patthayamāno":
        return PATTHAYA_ALONE
    m = re.fullmatch(r"(?P<x>.+?) patthayamāno(?: (?P<v>.+))?", p)
    if m:
        x = B.acc(m["x"])
        return PATTHAYA_V.format(x=x, v=B.prose(m["v"])) if m["v"] else PATTHAYA.format(x=x)
    return ", ".join(B.ACC[q] for q in p.split(", "))


MEMBER_ACC = "|".join(F(k)["acc"] for k in MEM)
SEE_CUT = re.compile(rf"(?P<x>(?:{MEMBER_ACC}) .+?) aniccato(?P<r>…(?:pe…)? .+)")
OBJ_THEN_UPANISSAYA = re.compile(r"(?P<a>\S+)…pe… (?P<b>.+ upanissāya .+)")
SEE_SHORT = M3.SEE_SHORT                                  # «nhìn thấy rõ {x} là vô thường» (1-03)


def clause(c):
    """«X patthayamāno…pe… Y… Z… patthayamāno…pe… W patthayamāno V»: items cut by «…» / «…pe…», each an object
    (B.ACC), «X patthayamāno» «mong ước X», or «X patthayamāno V» «mong ước X, V».
    «atītaṃ cakkhuṃ…pe… vatthuṃ… atīte khandhe aniccato…pe… V»: the whole object list after «nhìn thấy rõ»
    (as the full «… aniccato dukkhato anattato vipassati» of ^7-19-2).
    «vipassanaṃ…pe… X upanissāya V»: the cut object first, then the new «nương tựa vào X, V»."""
    cs = c.strip()
    if "patthayamāno" in cs:
        try:
            return "… ".join(patthaya_item(p) for p in re.split(r"…(?:pe…)? ", cs))
        except (KeyError, ValueError):
            pass
    m = SEE_CUT.fullmatch(cs)
    if m:
        try:
            return SEE_SHORT.format(x=B.acc(m["x"])) + "… " + B.clause(m["r"].lstrip("…").removeprefix("pe…").strip())
        except (KeyError, ValueError):
            pass
    m = OBJ_THEN_UPANISSAYA.fullmatch(cs)
    if m and m["a"] in B.ACC:
        try:
            return B.ACC[m["a"]] + "… " + B.clause(m["b"])
        except (KeyError, ValueError):
            pass
    return _clause_prev(c)


B.clause = clause

# ================================================================ notes new in this chapter
SADISA = M25.SADISA                                       # «giống như {y}»
TIKA_UPPANNA = low(S.translate_heading_text("Uppannattikaṃ"))   # «bộ ba về những gì đã sinh khởi»
IN_TIKA = "trong {t}"                                     # Xttike (1-03 IN_KUSALA «trong bộ ba về thiện»)
assert M3.IN_KUSALA == IN_TIKA.format(t=low(S.translate_heading_text("Kusalattikaṃ")))
PADA_N = low(S.PADA.split(" {x}")[0])                     # pada «thuật ngữ» (pi-6)
EVA_ONLY = "chỉ có {n}"                                   # ekaṃyeva «chỉ có một»
NOTE_13 = {   # inner text of «( … )» -> Vietnamese inner text
    "uppannattike atthisadisaṃ":
        f"{SADISA.format(y=S.cond_name('atthi'))} {IN_TIKA.format(t=TIKA_UPPANNA)}",
    "imesu padesu ekaṃyeva": f"ở những {PADA_N} này {EVA_ONLY.format(n=S.NUMW['ekaṃ'])}",
}
_note_inner_prev = A.note_inner


def note_inner(t):
    if t.strip() in NOTE_13:
        return NOTE_13[t.strip()]
    return _note_inner_prev(t)


A.note_inner = note_inner
_note_b_prev = B.note_b


def note_b(t):
    if t[1:-1].strip() in NOTE_13:
        return "(" + NOTE_13[t[1:-1].strip()] + ")"
    return _note_b_prev(t)


B.note_b = note_b

# ================================================================ count lines: a run of conditions cut by «…pe…»
_count_b_prev = B.count_line
RUN_TOK = re.compile(r"…pe…|…|\([^)]*\)|[,;.]|[^\s,;.…()]+")


def _neg_item(t):
    k, neg = A._loc(t)
    return S.count_loc(k, "ekaṃ", neg).rsplit(" có ", 1)[0][len("trường hợp "):]


def count_runs_pe(text):
    """2-05 count_runs, plus a run of conditions sharing one count with «…pe…» inside («naadhipatiyā naanantare
    … naupanissaye…pe… nasampayutte … novigate ekaṃ»): «trường hợp X, Y… Z, W và V có một»"""
    toks = RUN_TOK.findall(A.normalize(text))
    out, i, prev = [], 0, None
    while i < len(toks):
        t = toks[i]
        if S.ABL_RE.fullmatch(low(t)):
            out.append(("A", S.parse_abl(t)))
        elif A._loc(t):
            run, seps = [], []
            while i < len(toks) and (A._loc(toks[i]) or (toks[i] in ("…pe…", "…") and i + 1 < len(toks)
                                                          and A._loc(toks[i + 1]))):
                if toks[i] in ("…pe…", "…"):
                    seps[-1] = "… "
                else:
                    run.append(_neg_item(toks[i]))
                    seps.append(None)
                i += 1
            if i >= len(toks) or toks[i] not in A.NUM:
                raise ValueError(f"condition run without a count: {text!r}")
            s = run[0]
            for j in range(1, len(run)):
                if seps[j - 1] == "… ":
                    s += "… "
                elif j == len(run) - 1:
                    s += " và "
                else:
                    s += ", "
                s += run[j]
            out.append(("C", f"trường hợp {s} có {S.NUMW[toks[i]]}"))
        elif t in ("…pe…", "…"):
            out.append(("E", "…"))
        elif t in ",;.":
            out.append(("P", t))
        elif t.startswith("("):
            out.append(("N", f"({A.note_inner(t[1:-1])})"))
        else:
            raise ValueError(f"unknown count token {t!r} in {text!r}")
        i += 1
    res = ""
    for typ, val in out:
        if typ in "AC":
            if prev and prev[0] in "AC":
                res += ", "
            elif prev and prev[0] in "ENP":
                res += " "
            res += val
        elif typ == "E":
            res += "…"
        elif typ == "P":
            if val == "." and prev and prev[0] == "E":
                prev = (typ, val)
                continue
            res += val
        elif typ == "N":
            res += " " + val
        prev = (typ, val)
    return cap(res)


def count_line_b(text):
    try:
        return _count_b_prev(text)
    except ValueError:
        return " ".join(count_runs_pe(x) for x in B.split_sents(B.norm(text).strip()))


B.count_line = count_line_b

# ================================================================ headings and exact lines
TIKA_HEAD = S.translate_heading_text("Atītattikaṃ")
M3.HEAD_03["Natthivigatāvigatapaccayā"] = M3.HEAD_03["Natthi-vigatāvigatapaccayā"]   # same heading, no hyphen
M3.EXACT_03.update({
    "Atītattikaṃ niṭṭhitaṃ.": f"{TIKA_HEAD} {S.NITTHITA}.",
    "Pañhāvāro.": S.SECTION["Pañhāvāro"] + ".",          # closing line (= C EXACT «Xvāro.» «Mục về ….»)
})


# ================================================================ line driver (= 1-03 driver)
def build(lines, debug=False):
    return M3.build(lines, debug)


# ================================================================ checks
CROSS_BOOK = [(x, 1) for x in PI1_MATRIX] + [("Sự thành tựu về giới hạnh", 1), ("vẻ đẹp", 2), ("sự mong ước", 1),
                                             ("thuật ngữ", 6)]


def check_cross_book():
    texts = {b: "\n".join(p.read_text(encoding="utf-8") for p in sorted(S.RAILS_DIR[b].glob("*.md")))
             for b in {b for _, b in CROSS_BOOK}}
    missing = [(s, b) for s, b in CROSS_BOOK if s not in texts[b]]
    for s, b in missing:
        print(f"CROSS-BOOK MISSING in pi-{b}: {s}")
    assert not missing
    print(f"2-13 cross-book asserts: {len(CROSS_BOOK)} strings found")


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
    M5.check_cross_book()
    M25.check_cross_book()
    check_cross_book()
    out_lines = [unicodedata.normalize("NFC", x) for x in out_lines]
    text = "\n".join(out_lines)
    assert len(out_lines) == len(pali)
    assert all(bool(a.strip()) == bool(b.strip()) for a, b in zip(pali, out_lines))
    diff = M5.check_model(pali, out_lines)
    probs = S.check_lines(pali, text, "2-13")
    for p in probs[:80]:
        print("PROBLEM", p)
    if BUILDER_2_12.exists():   # aligned by copy (2-12 is not imported: it changes the shared modules)
        t12 = BUILDER_2_12.read_text(encoding="utf-8")
        print("build_2-12_vi.py shared frames:", ", ".join(f"{s!r} {'OK' if s in t12 else 'DIFFERS'}"
                                                         for s in SHARED_2_12))
    else:
        print("build_2-12_vi.py: not present")
    if probs or diff:
        sys.exit(1)
    with open(OUT, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    segs = len(re.findall(r"\^[0-9A-Za-z-]+\s*$", text, flags=re.M))
    print(f"wrote {OUT.name}: {len(text.splitlines())} lines, {segs} segments; line checks OK")


if __name__ == "__main__":
    main()
