# -*- coding: utf-8 -*-
"""pi-7 Vietnamese zero-shot builder for 4-21-tikaduka-sauttaraduka.md (the last two Piṭṭhiduka pairs with the
triplets: 1-99 Kusalattika-sauttaradukaṃ, 1-100 Kusalattika-saraṇadukaṃ, 2-100 … 22-100 X-ttika-saraṇadukaṃ; closes
the Kusalattika Piṭṭhiduka, the Tikaduka in the Dhammānulome and the fourth part).

Imports build_sample_vi (S), family A (build_1-01A_vi), family B (build_1-01B_vi: the pañhā frame «A làm điều kiện
bằng điều kiện X cho B»), family C (build_1-01C_vi), the Tikaduka setter (build_4-16_vi: «hiện tượng vừa <triplet
member> vừa <pair member>», «Bộ ba về X với bộ đôi về Y»), 4-10 (note clauses, count lines), 5-03 (pi-1 triplet
members of all 22 triplets), 4-02 (triplet stems / case endings, Paṭicca and pañhā line handlers with the 3-03 chain
handler) and 4-15 (the Tikaduka chapter over all 22 triplets: count words, notes, triplet headings, run-time hooks
into 4-02). Pair members = pi-1 matrix ^1-M2-99 / ^1-M2-100, as 4-13 / 4-14 / 5-04 (sauttara «còn có điều cao
hơn», anuttara «không có điều gì cao hơn», saraṇa «có xung đột», araṇa «không có xung đột»).
Their tables are extended at run time only (B.LEX, D.CLAUSE, 4-02's comb_list); nothing in their files changes.

Importing this module writes nothing; run
    python -I -X utf8 -B build_4-21_vi.py            builds the chapter
    python -I -X utf8 -B build_4-21_vi.py --debug    prints the lines no rule covers (writes nothing)
"""
import importlib
import pathlib
import re
import sys
import unicodedata

HERE = pathlib.Path(r"D:\Work\OpenPecha\abhidhamma-rails\0-INBOX\temp\pipeline\pi-7-vi-ai")
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))
import build_sample_vi as S  # noqa: E402

A = importlib.import_module("build_1-01A_vi")
B = importlib.import_module("build_1-01B_vi")
C = importlib.import_module("build_1-01C_vi")
D = importlib.import_module("build_4-10_vi")
B5 = importlib.import_module("build_5-03_vi")
T = importlib.import_module("build_4-16_vi")
Q = importlib.import_module("build_4-02_vi")
P = importlib.import_module("build_4-15_vi")          # Tikaduka over the 22 triplets (hooks Q at run time)
CH = "4-21-tikaduka-sauttaraduka.md"
cap, low, join_and = S.cap, S.low, S.join_and

# ================================================================ categories
TRI_VI, TRI_STEM, TRI_END = P.TRI_VI, P.TRI_STEM, P.TRI_END
PAIR = {   # pi-1 matrix after «Các hiện tượng » (= 4-13 PAIR, 5-04)
    "sauttara": "còn có điều cao hơn", "anuttara": "không có điều gì cao hơn",        # ^1-M2-99
    "saraṇa": "có xung đột", "araṇa": "không có xung đột",                            # ^1-M2-100
}
PAIR_F = {p: {"acc": (p + "ṃ", p + "ñca"), "nom": (p[:-1] + "o", p[:-1] + "o ca"),
              "gen": (p + "ssa", p + "ssa ca")} for p in PAIR}


def tikaduka_noun(t, p):
    """«hiện tượng vừa <triplet member> vừa <pair member>» (4-16)"""
    return T.COMBINED_NOUN.format(a=T.combined_pred(TRI_VI[t], PAIR[p]))


ITEMS = {"acc": {}, "nom": {}, "gen": {}}            # Pāli item (lower case) -> Vietnamese noun phrase
for _case in ITEMS:
    for _t, (_st, _cl) in TRI_STEM.items():
        for _e in TRI_END[_cl][_case]:
            for _p, _forms in PAIR_F.items():
                for _pf in _forms[_case]:
                    _k = f"{_st}{_e} {_pf}"
                    assert ITEMS[_case].get(_k, tikaduka_noun(_t, _p)) == tikaduka_noun(_t, _p), _k
                    ITEMS[_case][_k] = tikaduka_noun(_t, _p)
_KEYS = {c: sorted(ITEMS[c], key=len, reverse=True) for c in ITEMS}


def comb_list(text, case):
    """'Kusalaṃ sauttarañca abyākataṃ sauttarañca' -> «hiện tượng vừa … vừa … và hiện tượng vừa … vừa …»"""
    rest, out = low(text.strip()), []
    for a, b in Q.TRI_SLIP.items():
        rest = re.sub(rf"\b{a}\b", b, rest)
    while rest:
        for k in _KEYS[case]:
            if rest == k or rest.startswith(k + " "):
                out.append(ITEMS[case][k])
                rest = rest[len(k):].strip()
                break
        else:
            raise ValueError(f"unknown combined category ({case}): {rest!r} in {text!r}")
    return join_and(out)


Q.comb_list = comb_list                               # 4-02's Paṭicca handler parses this chapter's items (run time)


def _register_b():
    """family B lexicon: subjects «… dhammo» / «A ca B ca dhammā», datives «… dhammassa» (= 4-15 _register_b)"""
    for t, (st, cl) in TRI_STEM.items():
        for p, forms in PAIR_F.items():
            noun = tikaduka_noun(t, p)
            for e in TRI_END[cl]["nom"]:
                B.nom(f"{st}{e} {forms['nom'][0]} dhammo", noun, True)
            for e in TRI_END[cl]["gen"]:
                B.dat(f"{st}{e} {forms['gen'][0]} dhammassa", noun)
    for members in P.TRIPLETS:
        for t1 in members:
            for t2 in members:
                if t1 == t2:
                    continue
                for p, forms in PAIR_F.items():
                    n1, n2 = tikaduka_noun(t1, p), tikaduka_noun(t2, p)
                    s1, s2 = TRI_STEM[t1][0], TRI_STEM[t2][0]
                    for e1 in TRI_END[TRI_STEM[t1][1]]["nom"]:
                        for e2 in TRI_END[TRI_STEM[t2][1]]["nom"]:
                            B.nom(f"{s1}{e1} {forms['nom'][1]} {s2}{e2} {forms['nom'][1]} dhammā", join_and([n1, n2]))
                    for e1 in TRI_END[TRI_STEM[t1][1]]["gen"]:
                        for e2 in TRI_END[TRI_STEM[t2][1]]["gen"]:
                            # two datives: «cho A và cho B» (family B dative run; the CHO frame adds the first «cho»)
                            B.dat(f"{s1}{e1} {forms['gen'][1]} {s2}{e2} {forms['gen'][1]} dhammassa",
                                  f"{n1} và cho {n2}")


_register_b()
B.LEX_KEYS[:] = sorted(B.LEX, key=len, reverse=True)

# ================================================================ headings
KUSALATTIKA = S.translate_heading_text("Kusalattikaṃ")   # «Bộ ba về thiện»
DUKA_X = {"sauttara": "những gì " + PAIR["sauttara"], "saraṇa": "những gì " + PAIR["saraṇa"]}   # = 4-13 / 5-04
PADA_X = {"Anuttara": PAIR["anuttara"], "Araṇa": PAIR["araṇa"]}   # Xpadaṃ = «Thuật ngữ <pi-1 (b) member>» (4-16 / 4-20)
PITTHI = "Bộ đôi cuối"                                    # Piṭṭhidukaṃ (pi-1; = 4-13 / 5-04 / 5-06)
SHORT = {"Sanidassana": "Sanidassanasappaṭigha",          # short triplet names take the full sample heading (5-03)
         "Dassana": "Dassanenapahātabba", "Dassanahetu": "Dassanenapahātabbahetuka"}


def tika_head(x):
    return P.tika_head(SHORT.get(cap(x), cap(x)))


def tikaduka_head(t, d):
    return T.TIKADUKA_HEAD.format(t=tika_head(t), d=low(S.DUKA_NAME.format(x=DUKA_X[d])))


def heading(text):
    if text.startswith("*") and text.endswith("*"):
        return "*" + heading(text[1:-1]) + "*"
    m = re.fullmatch(r"(?P<num>\d+ ?-\d+\. )(?P<t>.+)", text)        # «1-99. …», «11 -100. …»: digits, space stay
    if m:
        return m["num"] + heading(m["t"])
    m = re.fullmatch(r"(?P<t>\S+?)t?tika-(?P<d>sauttara|saraṇa)dukaṃ", text)
    if m:
        return tikaduka_head(m["t"], m["d"])
    m = re.fullmatch(r"(?P<x>\S+?)padaṃ", text)
    if m and m["x"] in PADA_X:
        return S.PADA.format(x=PADA_X[m["x"]])
    return P.heading(text)


CLOSE = D.CLOSE                                           # «{x} đã hoàn tất.»
CLOSE_X = {
    "Kusalattikapiṭṭhidukaṃ niṭṭhitaṃ.": CLOSE.format(x=T.TIKADUKA_HEAD.format(t=KUSALATTIKA, d=low(PITTHI))),
    "Sanidassanattikasaraṇadukaṃ niṭṭhitaṃ.": CLOSE.format(x=tikaduka_head("Sanidassana", "saraṇa")),
    "Dhammānulome tikadukapaṭṭhānaṃ niṭṭhitaṃ.": CLOSE.format(x=P.DIVISION),
    # as written (no «Paṭṭhānapāḷi»): «Phần thứ tư đã hoàn tất.» (sample PART / BHAGA words)
    "Catuttho bhāgo niṭṭhito.": f"Phần thứ {S.BHAGA['Catuttho']} {S.NITTHITA}.",
}

# ================================================================ notes (extend 4-10's clause table at run time)
SAHA = low(S.SECTION["Sahajātavāro"])
PANHAV = low(S.SECTION["Pañhāvāro"])
BOTH_IN = D.BOTH_IN                                       # «cả trong mục về sự cùng sinh… lẫn trong mục hỏi đáp»
BOTH_PANHA = D.BOTH_VARA.format(b=PANHAV)                 # «cả mục về sự cùng sinh… lẫn mục hỏi đáp»
VITTHARO = "được trình bày chi tiết"                      # vitthāro (5-04 / 5-06 / 5-07)
NEW_CLAUSE = {
    # (Sahajātavārepi…pe… pañhāvārepi sabbattha vitthāro.) (4-10 «…, ở mọi chỗ đều có một» + 5-06 «(sabbattha vitthāro)»)
    "sahajātavārepi…pe… pañhāvārepi sabbattha vitthāro": f"{BOTH_IN}, ở mọi chỗ đều {VITTHARO}",
    # (Sahajātavārepi…pe… pañhāvārepi tattakāva pañhā.) (4-10 «tattakā eva pañhā» «chỉ có chừng ấy câu hỏi»)
    "sahajātavārepi…pe… pañhāvārepi tattakāva pañhā": f"{BOTH_IN} đều chỉ có chừng ấy {A.PANHA}",
    # (Sahajātavārampi…pe… pañhāvārampi sabbattha vitthāretabbaṃ.)
    "sahajātavārampi…pe… pañhāvārampi sabbattha vitthāretabbaṃ":
        f"{BOTH_PANHA}, ở mọi chỗ đều {D.VITTHARETABBA}",
    # inside a count-line note «(saṃkhittaṃ. Sahajātavārampi…pe… …)» (= 4-16 SAHAJATA_ADI / YATHA_KUSALA_PANHA)
    "sahajātavārampi…pe… sampayuttavārampi paṭiccavārasadisaṃ": low(T.SAHAJATA_ADI),
    "yathā kusalattike pañhāvāraṃ, evaṃ vitthāretabbaṃ": low(T.YATHA_KUSALA_PANHA),
}
for _k, _v in NEW_CLAUSE.items():
    assert _k not in D.CLAUSE or D.CLAUSE[_k] == _v, (_k, D.CLAUSE.get(_k))
D.CLAUSE.update(NEW_CLAUSE)

# ================================================================ lines
SLIPS = []                                                # none rendered as meant so far


def frag_run(t):
    """^7-54-97 «A dhammaṃ paṭicca…pe… B dhammaṃ paṭicca…pe… C dhammaṃ paṭicca D dhammo uppajjati hetupaccayā
    (saṃkhittaṃ).» = family A fragments «Tùy thuộc vào A…» then the full frame (4-18 / 4-20 frag_line)"""
    pieces = t.split("…pe… ")
    out = []
    for p in pieces[:-1]:
        if not p.endswith(" dhammaṃ paṭicca"):
            raise ValueError(f"unmatched fragment: {p!r} in {t!r}")
        out.append(S.PATICCA.format(a=comb_list(p[:-len(" dhammaṃ paṭicca")], "acc")) + "…")
    last = Q.paticca_sentence(A.normalize(pieces[-1]))
    out.append(low(last[:1]) + last[1:])
    return cap(" ".join(out))


def cut_line(t):
    """^7-54-104 «A dhammaṃ…pe… hetupaccayā.» = «Tùy thuộc vào A… do điều kiện gốc rễ.» (2-09 bare accusative cut
    by …pe…: «tùy thuộc vào …»)"""
    m = re.fullmatch(r"(?P<a>.+?) dhammaṃ…pe… (?P<c>\S+paccayā)(?P<d>\.?)", t)
    if not m:
        raise ValueError(f"unmatched cut line: {t!r}")
    return cap(S.PATICCA.format(a=comb_list(m["a"], "acc"))) + "… " + Q.cond_tail(m["c"]) + m["d"]


def text_line(t):
    for a, b in SLIPS:
        t = t.replace(a, b)
    if t in CLOSE_X:
        return CLOSE_X[t]
    if "dhammaṃ paṭicca…pe… " in t:
        return frag_run(t)
    if "dhammaṃ…pe… " in t:
        return cut_line(t)
    return P.text_line(t)


def translate_line(line):
    m = S.LINE_RE.match(line)
    h, t, sid = m["h"] or "", m["t"], m["id"] or ""
    if h:
        return h + heading(t) + sid
    return text_line(t) + sid


def build(debug=False):
    Q.COUNT_LINES.clear()
    lines = S.read_pali(CH).split("\n")
    out, errs = [], []
    for i, x in enumerate(lines, 1):
        if not x.strip():
            out.append("")
            continue
        try:
            out.append(translate_line(x))
        except (ValueError, KeyError, IndexError, TypeError, AttributeError) as e:
            if not debug:
                raise
            errs.append((i, f"{type(e).__name__}: {str(e)[:250]}"))
            out.append("ERR")
    return lines, unicodedata.normalize("NFC", "\n".join(out)), errs


# ================================================================ checks
CROSS_BOOK = [(f"Các hiện tượng {v}.", 1) for v in PAIR.values()] + [(PITTHI, 1)]
MODELS = ("4-15-tikaduka-hetuduka.md", "4-16-tikaduka-sappaccayaduka.md", "4-17-tikaduka-asavaduka.md",
          "4-18-tikaduka-upadanaduka.md", "4-19-tikaduka-sarammanaduka.md",
          "4-20-tikaduka-dassanenapahatabbaduka.md")
PI7 = [   # pair words shared with finished pi-7 files (identical Pāli = identical Vietnamese)
    ("4-14-dukatika-saranaduka.md", f"{S.DUKA_NAME.format(x=DUKA_X['saraṇa'])} với "),
    ("4-16-tikaduka-sappaccayaduka.md", f"({cap(T.YATHA_KUSALA_PANHA)}.)"),
]


def check_cross_book():
    texts = {b: "\n".join(p.read_text(encoding="utf-8") for p in sorted(S.RAILS_DIR[b].glob("*.md")))
             for b in {b for _, b in CROSS_BOOK}}
    missing = [(s, b) for s, b in CROSS_BOOK if s not in texts[b]]
    for s, b in missing:
        print(f"CROSS-BOOK MISSING in pi-{b}: {s}")
    assert not missing, f"{len(missing)} cross-book strings not found"
    q13 = (HERE / "build_4-13_vi.py").read_text(encoding="utf-8")
    for k, v in PAIR.items():
        assert f'"{k}{{E}}": "{v}"' in q13, k             # pair members = 4-13
    miss7 = [(f, s) for f, s in PI7 if s not in (S.OUT_DIR / f).read_text(encoding="utf-8")]
    for f, s in miss7:
        print(f"PI-7 MISSING in {f}: {s}")
    assert not miss7, f"{len(miss7)} pi-7 shared strings not found"
    print(f"4-21 cross-book asserts: {len(CROSS_BOOK)} pi-1 strings, {len(PI7)} pi-7 strings; pair members = 4-13")


def check_model(pali, out_lines):
    """lines identical in Pāli (IDs aside) with finished Tikaduka chapters must be identical in Vietnamese"""
    strip = lambda s: S.ID_TAIL.sub("", s)            # noqa: E731
    model = {}
    for name in MODELS:
        pv = S.OUT_DIR / name
        if not pv.exists():
            continue
        mp = S.read_pali(name).split("\n")
        mv = pv.read_text(encoding="utf-8").split("\n")
        if len(mp) != len(mv):
            continue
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
        print(f"MODEL DIFF line {i} ({n}):\n  model: {a}\n  4-21:  {b}")
    print(f"lines identical in Pāli with finished chapters: {same}; Vietnamese differs: {len(diff)}")
    return diff


def main():
    debug = "--debug" in sys.argv
    pali, text, errs = build(debug)
    if debug:
        for i, e in errs:
            print(i, e)
        print(len(errs), "errors")
        return
    S.check_cross_book()
    A.check_cross_book()
    D.check_cross_book()
    B5.check_cross_book()
    T.check_cross_book()
    Q.check_cross_book()
    check_cross_book()
    assert tikaduka_noun("kusala", "sauttara") == "hiện tượng vừa thiện vừa còn có điều cao hơn"
    assert tikaduka_noun("sukha", "araṇa") == "hiện tượng vừa gắn liền với cảm giác dễ chịu vừa không có xung đột"
    out_lines = text.split("\n")
    assert len(out_lines) == len(pali)
    assert all(bool(a.strip()) == bool(b.strip()) for a, b in zip(pali, out_lines))
    fb = Q.check_family_b()
    diff = check_model(pali, out_lines)
    probs = S.check_lines(pali, text, CH)
    for p, v in zip([x for x in pali if x.strip()], [x for x in out_lines if x.strip()]):
        if p.count("…pe…") + p.replace("…pe…", "").count("…") != v.count("…"):
            probs.append(f"ellipsis count differs: {v[:90]!r}")
        if p.count("(") != v.count("(") or p.count(")") != v.count(")"):
            probs.append(f"bracket count differs: {v[:90]!r}")
        if "sinh khởi sinh khởi" in v or "sinh ra sinh khởi" in v or "hòa lẫn lẫn" in v or " là là " in v:
            probs.append(f"doubled word: {v[:90]!r}")
    for p in probs[:60]:
        print("PROBLEM", p)
    print(f"{len(probs)} problems, {len(diff)} model differences, {len(fb)} family-B differences")
    if probs or diff or fb:
        sys.exit(1)
    S._write(S.OUT_DIR / CH, text)
    segs = len(re.findall(r"\^[0-9A-Za-z-]+\s*$", text, flags=re.M))
    print(f"wrote {CH}: {len(out_lines)} lines, {segs} segments; line checks OK")


if __name__ == "__main__":
    main()
