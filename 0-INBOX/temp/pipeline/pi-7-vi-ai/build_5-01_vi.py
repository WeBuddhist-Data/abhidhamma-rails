# -*- coding: utf-8 -*-
"""pi-7 Vietnamese zero-shot builder for 5-01-anuloma-tikatika.md (Dhammānulome tikatikapaṭṭhānaṃ: the Kusalattika
with the other 21 triplets, 1-1 Kusalattika-vedanāttikaṃ … 1-21 Kusalattika-sanidassanattikaṃ, then the other
triplets with the Kusalattika, 2-1 Vedanāttika-kusalattikaṃ … 22-1 Sanidassanattika-kusalattikaṃ; opens the fifth part).

Imports build_sample_vi (S), family A (build_1-01A_vi), family B (build_1-01B_vi: the pañhā frame «A làm điều kiện
bằng điều kiện X cho B»), family C (build_1-01C_vi), 4-10 (note clauses, count lines), 5-03 (pi-1 triplet members),
4-16 (combined-noun chain), 4-02 (triplet stems / case endings, Paṭicca and pañhā line handlers with the 3-03 chain
handler), 4-15 (count words, notes, run-time hooks into 4-02) and the Tikatika setter 5-07 (tikatika_noun,
TIKATIKA_HEAD, tika_name): this is the positive (anuloma) Tikatika, so 5-07's category / heading forms are taken
WITHOUT its negation: «hiện tượng vừa <T1> vừa <T2>» in Pāli order, <T> = pi-1 matrix wording (vipāka keeps «là»,
as in the positive Tikaduka 4-15 / 4-21).
Their tables are extended at run time only (B.LEX, D.CLAUSE, 4-02's comb_list, 5-07's SHORT); nothing in their
files changes.

Importing this module writes nothing; run
    python -I -X utf8 -B build_5-01_vi.py            builds the chapter
    python -I -X utf8 -B build_5-01_vi.py --debug    prints the lines no rule covers (writes nothing)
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
P = importlib.import_module("build_4-15_vi")          # hooks Q (notes, right_part, count words) at run time
K = importlib.import_module("build_5-07_vi")          # Tikatika setter
CH = "5-01-anuloma-tikatika.md"
cap, low, join_and = S.cap, S.low, S.join_and

# ================================================================ categories (Tikatika, positive)
TRI_VI = Q.TRI_VI                                     # pi-1 wording of the 22 triplets' members (vipāka «là quả …»)
TRI_STEM = Q.TRI_STEM                                 # (stem, class); vipāka b / c glued «…dhammadhamm-» (4-02)
END1 = P.TRI_END                                      # endings of the first word (no «ca» on it)
END2 = Q.END                                          # endings of the second word («ca» forms included)
KUSALA3 = ("kusala", "akusala", "abyākata")
OTHERS = [k for k in TRI_STEM if k not in KUSALA3]


def tikatika_noun(t1, t2):
    """«hiện tượng vừa <T1> vừa <T2>» (5-07 without the negation)"""
    return K.tikatika_noun(TRI_VI[t1], TRI_VI[t2])


PAIRS = [(a, b) for a in KUSALA3 for b in OTHERS] + [(b, a) for a in KUSALA3 for b in OTHERS]
ITEMS = {"acc": {}, "nom": {}, "gen": {}}            # Pāli item (lower case) -> Vietnamese noun phrase
for _case in ITEMS:
    for _t1, _t2 in PAIRS:
        _s1, _c1 = TRI_STEM[_t1]
        _s2, _c2 = TRI_STEM[_t2]
        for _e1 in END1[_c1][_case]:
            for _e2 in END2[_c2][_case]:
                _k = f"{_s1}{_e1} {_s2}{_e2}"
                _v = tikatika_noun(_t1, _t2)
                assert ITEMS[_case].get(_k, _v) == _v, _k
                ITEMS[_case][_k] = _v
_KEYS = {c: sorted(ITEMS[c], key=len, reverse=True) for c in ITEMS}


def comb_list(text, case):
    """'Kusalaṃ parittañca abyākataṃ parittañca' -> «hiện tượng vừa … vừa … và hiện tượng vừa … vừa …»"""
    rest, out = low(text.strip()), []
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
    """family B lexicon: subjects «<T1> <T2> dhammo», datives «<T1> <T2> dhammassa» (single items only here)"""
    for t1, t2 in PAIRS:
        (s1, c1), (s2, c2) = TRI_STEM[t1], TRI_STEM[t2]
        glued = s2.endswith("dhammadhamm")            # «kusalo vipākadhammadhammo» has no separate «dhammo»
        noun = tikatika_noun(t1, t2)
        for e1 in END1[c1]["nom"]:
            for e2 in END2[c2]["nom"]:
                if not e2.endswith("ca"):
                    B.nom(f"{s1}{e1} {s2}{e2}" + ("" if glued else " dhammo"), noun, True)
        for e1 in END1[c1]["gen"]:
            for e2 in END2[c2]["gen"]:
                if not e2.endswith("ca"):
                    B.dat(f"{s1}{e1} {s2}{e2}" + ("" if glued else " dhammassa"), noun)


_register_b()
B.LEX_KEYS[:] = sorted(B.LEX, key=len, reverse=True)
NEW_NUM = {"sattatiṃsa": "ba mươi bảy"}               # = 4-15 NEW_NUM (already there; asserted)
for _n, _v in NEW_NUM.items():
    assert S.NUMW.setdefault(_n, _v) == _v, _n

# ================================================================ headings
DIVISION = "Các quan hệ điều kiện theo bộ ba với bộ ba trong chiều thuận theo hiện tượng"
# terms «Tikatikapaṭṭhānaṃ = Các quan hệ điều kiện theo bộ ba với bộ ba» + 4-15's «… trong chiều thuận theo hiện tượng»
assert P.DIVISION == "Các quan hệ điều kiện theo bộ ba với bộ đôi trong chiều thuận theo hiện tượng"
K.SHORT.setdefault("Dassanahetuka", "Dassanenapahātabbahetuka")      # short triplet names: full sample headings
K.SHORT.setdefault("Dassanahetu", "Dassanenapahātabbahetuka")        # (5-03 / 4-21 SHORT)
K.SHORT.setdefault("Micchatta", "Micchattaniyata")
PADA_HEAD = dict(Q.PADA_HEAD)                         # «Thuật ngữ <5-03 member base>» (= 4-02 / 5-07)
PADA_HEAD["Adukkhamasukhavedanāyasampayuttapadaṃ"] = PADA_HEAD["Adukkhamasukhāyavedanāyasampayuttapadaṃ"]  # spelling
assert PADA_HEAD["Dukkhāyavedanāyasampayuttapadaṃ"] == K.PADA_HEAD["Dukkhāyavedanāyasampayuttapadaṃ"]
# Mahaggatādipadāni (plural): «Các thuật ngữ rộng lớn và các mục khác» (5-07 Xādittikāni «Các bộ ba về X và các mục khác»)
ADI_PADA = {"Mahaggatādipadāni": "Các " + low(S.ADI.format(x=S.PADA.format(x=B5.MEMBERS["mahaggata"][2])))}


def heading(text):
    if text == "Dhammānulome tikatikapaṭṭhānaṃ":
        return DIVISION
    m = re.fullmatch(r"(?P<num>\d+-\d+\. )(?P<t>.+)", text)          # «1-1. …», «1-7. Paṭiccavārādi»: digits stay
    if m:
        return m["num"] + heading(m["t"])
    if text in PADA_HEAD:
        return PADA_HEAD[text]
    if text in ADI_PADA:
        return ADI_PADA[text]
    if text == "Hetu-ārammaṇapaccayā":
        return T.heading(text)
    m = re.fullmatch(r"(?P<t>\S+?ttika)-(?P<u>\S+?ttikaṃ)", text)
    if m:
        return K.TIKATIKA_HEAD.format(t=K.tika_name(m["t"]), d=low(K.tika_name(m["u"])))
    return K.heading(text)


CLOSE = D.CLOSE                                       # «{x} đã hoàn tất.»
CLOSE_X = {
    "Kusalattikasanidassanattikaṃ niṭṭhitaṃ.":
        CLOSE.format(x=K.TIKATIKA_HEAD.format(t=K.tika_name("Kusalattika"), d=low(K.tika_name("sanidassanattikaṃ")))),
    "Dhammānulome tikatikapaṭṭhānaṃ niṭṭhitaṃ.": CLOSE.format(x=DIVISION),
}

# ================================================================ notes (extend 4-10's clause table at run time)
SAHA = low(S.SECTION["Sahajātavāro"])
SAMPAY = low(S.SECTION["Sampayuttavāro"])
PATICCAV = low(S.SECTION["Paṭiccavāro"])
PANHAV = low(S.SECTION["Pañhāvāro"])
VITTHARO = "được trình bày chi tiết"                  # vitthāro (5-04 / 5-06 / 5-07 / 4-21)
SABB_VITTH = f"ở mọi chỗ đều {VITTHARO}"              # sabbattha vitthāro (5-06)
BOTH_IN = D.BOTH_IN                                   # «cả trong mục về sự cùng sinh… lẫn trong mục hỏi đáp»
BOTH_PANHA = D.BOTH_VARA.format(b=PANHAV)             # «cả mục về sự cùng sinh… lẫn mục hỏi đáp»
EVAM_V = C.VERB_EVAM["vitthāretabbaṃ"]               # «nên được trình bày chi tiết như vậy»
NEW_CLAUSE = {
    # (= 4-16 SAHAJATA_ADI / YATHA_KUSALA_PANHA, as 4-21 registers them; with or without the comma before evaṃ)
    "sahajātavārampi…pe… sampayuttavārampi paṭiccavārasadisaṃ": low(T.SAHAJATA_ADI),
    "yathā kusalattike pañhāvāraṃ, evaṃ vitthāretabbaṃ": low(T.YATHA_KUSALA_PANHA),
    "yathā kusalattike pañhāvāraṃ evaṃ vitthāretabbaṃ": low(T.YATHA_KUSALA_PANHA),
    "sabbattha vitthāro": SABB_VITTH,
    "sabbattha vitthāretabbaṃ": f"ở mọi chỗ đều {D.VITTHARETABBA}",                     # (5-07)
    "sahajātavārepi…pe… pañhāvārepi sabbattha vitthāro": f"{BOTH_IN}, {SABB_VITTH}",    # = 4-21
    "sahajātavārampi…pe… pañhāvārampi sabbattha vitthāro": f"{BOTH_PANHA}, {SABB_VITTH}",
    "sahajātavārepi…pe… pañhāvārepi sabbattha vitthāretabbaṃ": f"{BOTH_IN}, ở mọi chỗ đều {D.VITTHARETABBA}",
    "paṭiccavārepi…pe… pañhāvārepi sabbattha ekaṃ":
        f"cả trong {PATICCAV}… lẫn trong {PANHAV}, {A.SABBATTHA_EKAM}",              # (= 4-16 / 4-10 frame)
    # three vāras named, the first two cut by …pe…: «cả trong …… trong … lẫn trong …»
    "sahajātavārepi…pe… sampayuttavārepi pañhāvārepi sabbattha vitthāro":
        f"cả trong {SAHA}… trong {SAMPAY} lẫn trong {PANHAV}, {SABB_VITTH}",
    "sahajātavārampi…pe… sampayuttavārampi pañhāvārampi vitthāretabbaṃ":
        f"cả {SAHA}… {SAMPAY} lẫn {PANHAV} đều {D.VITTHARETABBA}",
    # «(Saṃkhittaṃ…pe… sahajātavārampi…pe… …)»: the cut-short «saṃkhittaṃ…pe…» kept («đã được tóm lược…»)
    "saṃkhittaṃ…pe… sahajātavārampi…pe… sampayuttavārampi paṭiccavārasadisaṃ":
        f"{low(A.SAMKHITTA[:-1])}… {low(T.SAHAJATA_ADI)}",
    "sahajātavārampi…pe… sampayuttavārampi paṭiccavārasadisaṃ, evaṃ vitthāretabbaṃ":
        f"{low(T.SAHAJATA_ADI)}, {EVAM_V}",
    "satta, saṃkhittaṃ": f"{S.NUMW['satta']}, {low(A.SAMKHITTA[:-1])}",              # ^7-55-133 «(satta, saṃkhittaṃ)»
    "dasa": S.NUMW["dasa"],
}
for _k, _v in NEW_CLAUSE.items():
    assert _k not in D.CLAUSE or D.CLAUSE[_k] == _v, (_k, D.CLAUSE.get(_k))
D.CLAUSE.update(NEW_CLAUSE)

# ================================================================ lines
SLIPS = [   # plain slips, rendered as meant (listed in notes-5-01.md)
    ("anantare pañca avigate tīṇi", "anantare pañca, avigate tīṇi"),           # ^7-55-35 comma missing
    ("Sahajātavārampi …pe…", "Sahajātavārampi…pe…"),                           # ^7-55-59 space before «…pe…»
]


def cut_run(t):
    """^7-55-96 «A dhammaṃ…pe… B dhammaṃ paṭicca C dhammo uppajjati hetupaccayā. (1)»: the bare accusative cut by
    …pe… (2-09 «tùy thuộc vào …») then the full frame, lower-cased (4-21 frag_run)"""
    pre, post = t.split("…pe… ", 1)
    if not pre.endswith(" dhammaṃ"):
        raise ValueError(f"unmatched cut line: {t!r}")
    last = P.text_line(post)
    return cap(S.PATICCA.format(a=comb_list(pre[:-len(" dhammaṃ")], "acc"))) + "… " + low(last[:1]) + last[1:]


def text_line(t):
    for a, b in SLIPS:
        t = t.replace(a, b)
    if t in CLOSE_X:
        return CLOSE_X[t]
    if "dhammaṃ…pe… " in t:
        return cut_run(t)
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
CROSS_BOOK = [(B5.PI1_LINE[k], 1) for k in ("kusala", "sukha", "vipāka", "sanidassana", "mahaggata")]
MODELS = ("4-15-tikaduka-hetuduka.md", "4-16-tikaduka-sappaccayaduka.md", "4-17-tikaduka-asavaduka.md",
          "4-18-tikaduka-upadanaduka.md", "4-19-tikaduka-sarammanaduka.md",
          "4-20-tikaduka-dassanenapahatabbaduka.md", "4-21-tikaduka-sauttaraduka.md", "5-07-paccaniya-tikatika.md")


def check_cross_book():
    texts = {b: "\n".join(p.read_text(encoding="utf-8") for p in sorted(S.RAILS_DIR[b].glob("*.md")))
             for b in {b for _, b in CROSS_BOOK}}
    missing = [(s, b) for s, b in CROSS_BOOK if s not in texts[b]]
    for s, b in missing:
        print(f"CROSS-BOOK MISSING in pi-{b}: {s}")
    assert not missing, f"{len(missing)} cross-book strings not found"
    print(f"5-01 cross-book asserts: {len(CROSS_BOOK)} pi-1 strings found")


def check_model(pali, out_lines):
    """lines identical in Pāli (IDs aside) with finished chapters must be identical in Vietnamese"""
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
            if p.strip() and not p.startswith("#"):
                model.setdefault(strip(p), (name, strip(v)))
    same, diff = 0, []
    for i, (p, v) in enumerate(zip(pali, out_lines), 1):
        if p.strip() and strip(p) in model:
            same += 1
            if model[strip(p)][1] != strip(v):
                diff.append((i, model[strip(p)], strip(v)))
    for i, (n, a), b in diff:
        print(f"MODEL DIFF line {i} ({n}):\n  model: {a}\n  5-01:  {b}")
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
    K.check_cross_book()
    check_cross_book()
    assert tikatika_noun("kusala", "sukha") == "hiện tượng vừa thiện vừa gắn liền với cảm giác dễ chịu"   # 5-07 note
    assert tikatika_noun("vipāka", "abyākata") == \
        "hiện tượng vừa là quả của nghiệp vừa không xác định về mặt đạo đức"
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
