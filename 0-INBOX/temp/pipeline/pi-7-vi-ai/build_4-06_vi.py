# -*- coding: utf-8 -*-
"""pi-7 Vietnamese zero-shot builder for 4-06-dukatika-sannojanaduka.md (the saññojana pairs 20 … 25 of the matrix
with the Kusalattika).

Model: 4-07 (gantha pairs, same six-pair layout). Imports build_sample_vi (S), family A (build_1-01A_vi: frames,
distribution phrases, notes), family B (build_1-01B_vi: pañhā frame, chains, count lines compared at build time),
family C (build_1-01C_vi: mode words) and the Dukatika setter (build_4-10_vi: «hiện tượng vừa <pair member> vừa
<triplet member>», headings, notes, count lines with runs). Their tables are extended at run time only (D.CLAUSE);
nothing in their files changes.
Pair members = pi-1 wording (matrix ^1-M2-20 … ^1-M2-24; the saññojanavippayutta pairs from pi-1 ^1-1138 / ^1-1139),
= 3-04 MEM / 5-04. Pair headings = 5-04 DUKA_X (coordinator rule). Pañhā chains (one subject, one object, several
conditions: «…paccayo… Ypaccayena paccayo…») = 4-02 («… cho O… làm điều kiện bằng điều kiện Y…»).

Importing this module writes nothing; run
    python -I -X utf8 -B build_4-06_vi.py
to build the chapter.
"""
import importlib
import pathlib
import re
import sys
import unicodedata

sys.path.insert(0, r"D:\Work\OpenPecha\abhidhamma-rails\0-INBOX\temp\pipeline\pi-7-vi-ai")
import build_sample_vi as S  # noqa: E402

A = importlib.import_module("build_1-01A_vi")
B = importlib.import_module("build_1-01B_vi")
C = importlib.import_module("build_1-01C_vi")
D = importlib.import_module("build_4-10_vi")
CH = "4-06-dukatika-sannojanaduka.md"
cap, low, join_and = S.cap, S.low, S.join_and

# ================================================================ categories
W = "xiềng xích"                                      # saññojana (pi-1 core term; = 3-04 / 5-04)
TRI = dict(S.CAT)                                     # kusala / akusala / abyākata (pi-1 ^1-M1-1)
# pair members (pi-1, after «Các hiện tượng »); {E} marks the case ending of an a-stem
PAIR = {
    "saññojana{E}": f"là {W}",                                                    # ^1-M2-20 (a)
    "nosaññojana{E}": f"không phải là {W}",                                       # ^1-M2-20 (b)
    "saññojaniya{E}": f"là đối tượng của {W}",                                    # ^1-M2-21 (a)
    "asaññojaniya{E}": f"không phải là đối tượng của {W}",                        # ^1-M2-21 (b)
    "saññojanasampayutta{E}": f"gắn liền với {W}",                                # ^1-M2-22 (a)
    "saññojanavippayutta{E}": f"không gắn liền với {W}",                          # ^1-M2-22 (b)
    "saññojana{E} ceva saññojaniya{E} ca": f"vừa là {W} vừa là đối tượng của {W}",             # ^1-M2-23 (a)
    "saññojaniya{E} ceva no ca saññojana{E}": f"là đối tượng của {W} nhưng không phải là {W}",  # ^1-M2-23 (b)
    "saññojana{E} ceva saññojanasampayutta{E} ca": f"vừa là {W} vừa gắn liền với {W}",         # ^1-M2-24 (a)
    "saññojanasampayutta{E} ceva no ca saññojana{E}": f"gắn liền với {W} nhưng không phải là {W}",  # ^1-M2-24 (b)
    # ^1-M2-25 is a sentence in the matrix; the member wording is pi-1 ^1-1138 / ^1-1139 (= 3-04 qvs / qva):
    "saññojanavippayutta{E} saññojaniya{E}": f"không gắn liền với {W} nhưng là đối tượng của {W}",
    "saññojanavippayutta{E} asaññojaniya{E}": f"không gắn liền với {W} và không phải là đối tượng của {W}",
}
ENDS = {"acc": ("añceva", "añca", "aṃ"), "nom": ("o ceva", "o ca", "o"), "gen": ("assa ceva", "assa ca", "assa")}


def form(tpl, case):
    """'saññojana{E} ceva saññojaniya{E} ca' -> acc 'saññojanañceva saññojaniyañca' (= 4-07 / 4-17 form())"""
    e = ENDS[case]
    s = tpl.replace("a{E} ceva", e[0])
    s = re.sub(r"a\{E\} ca$", e[1], s)
    return s.replace("a{E}", e[2])


def pair_variants(tpl, case):
    """the pair form, plus the ca-list form where the closing «ca» of «X ceva Y ca» is carried by the triplet word
    (^7-40-37 «Saññojanañceva saññojanasampayuttaṃ akusalañca …»; = 4-07)"""
    f = form(tpl, case)
    out = [f]
    if case == "acc" and f.endswith("añca"):
        out.append(f[:-4] + "aṃ")
    elif case != "acc" and f.endswith(" ca"):
        out.append(f[:-3])
    return out


def tri_variants(t, case):
    f = form(t[:-1] + "a{E}", case)
    return [f, f[:-2] + "añca" if case == "acc" else f + " ca"]


ITEMS = {"acc": {}, "nom": {}, "gen": {}}             # Pāli item -> Vietnamese noun phrase
for _case in ITEMS:
    for _t, _tv in TRI.items():
        for _p, _pv in PAIR.items():
            _noun = D.dukatika_noun(_pv, _tv)
            for _pf in pair_variants(_p, _case):
                for _tf in tri_variants(_t, _case):
                    ITEMS[_case].setdefault(f"{_pf} {_tf}", _noun)
_KEYS = {c: sorted(ITEMS[c], key=len, reverse=True) for c in ITEMS}


def comb_list(text, case):
    """'Saññojaniyaṃ abyākatañca asaññojaniyaṃ abyākatañca' -> «hiện tượng vừa … vừa … và hiện tượng vừa … vừa …»"""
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


# ================================================================ headings
KUSALATTIKA = S.translate_heading_text("Kusalattikaṃ")      # «Bộ ba về thiện»
DUKA_X = {   # «Bộ đôi về …» (coordinator rule; = 5-04 DUKA_X for the saññojana pairs)
    "Saññojana": W,
    "Saññojaniya": "những gì " + PAIR["saññojaniya{E}"],
    "Saññojanasampayutta": "những gì " + PAIR["saññojanasampayutta{E}"],
    "Saññojanasaññojaniya": "những gì " + PAIR["saññojana{E} ceva saññojaniya{E} ca"],
    "Saññojanasaññojanasampayutta": "những gì " + PAIR["saññojana{E} ceva saññojanasampayutta{E} ca"],
    "Saññojanavippayuttasaññojaniya": "những gì " + PAIR["saññojanavippayutta{E} saññojaniya{E}"],
}


def heading(text):
    if text.startswith("*") and text.endswith("*"):
        return "*" + heading(text[1:-1]) + "*"
    m = re.fullmatch(r"(?P<num>\d+-\d+\. )(?P<t>.+)", text)            # «20-1. …», «1-7. …»: digits stay
    if m:
        return m["num"] + heading(m["t"])
    m = re.fullmatch(r"(?P<d>\S+?)duka-kusalattikaṃ", text)
    if m and m["d"] in DUKA_X:
        return D.DUKATIKA_HEAD.format(d=S.DUKA_NAME.format(x=DUKA_X[m["d"]]), t=low(KUSALATTIKA))
    if text == "Paccanīyuddhāro":
        return B.PACCANIYUDDHARA                      # (= 4-02)
    return D.heading(text)


SANNOJANA_G = S.translate_heading_text("Saññojanagocchakaṃ")   # «Nhóm về xiềng xích»
CLOSE_X = {   # «Nhóm về xiềng xích với bộ ba về thiện đã hoàn tất.» (= 4-07 pattern)
    "Saññojanagocchakakusalattikaṃ niṭṭhitaṃ.":
        D.CLOSE.format(x=D.DUKATIKA_HEAD.format(d=SANNOJANA_G, t=low(KUSALATTIKA))),
}

# ================================================================ notes (extend 4-10's clause table at run time)
PATICCAV = low(S.SECTION["Paṭiccavāro"])               # «mục về sự tùy thuộc»
BOTH_SAMP = D.BOTH_VARA.format(b=D.SAMPAY)             # «cả mục về sự cùng sinh… lẫn mục về sự gắn liền»
BOTH_PANHA = D.BOTH_VARA.format(b=D.PANHAV)            # «cả mục về sự cùng sinh… lẫn mục hỏi đáp»
SAME_PATICCA = f"{BOTH_SAMP} đều giống như {PATICCAV}"                         # = 4-07 / 4-16 / 4-17
SAME_PATICCA_V = f"{BOTH_SAMP} đều {D.VITTHARETABBA} giống như {PATICCAV}"    # = 4-07
LOKIYA_DUKA = low(S.DUKA_NAME.format(x="thế gian"))    # lokiyaduka (pi-2 «Bộ đôi về thế gian»; = 3-04)
CULANTARA = low(S.ANTARADUKA["Cūḷantaradukaṃ"])        # «bộ đôi xen giữa nhỏ» (pi-1; = 3-04)
LOKIYA_IN_CUL = f"{LOKIYA_DUKA} trong {CULANTARA}"     # cūḷantaraduke lokiyaduka- (= 3-04)
NATABBA = "nên được hiểu"                              # ñātabbaṃ [new]
NEW_CLAUSE = {
    "sahajātavāropi…pe… sampayuttavāropi paṭiccavārasadisā vitthāretabbā": SAME_PATICCA_V,       # = 4-07
    "sahajātavāropi… sampayuttavāropi paṭiccavārasadisā vitthāretabbā": SAME_PATICCA_V,          # «…» as written
    "sahajātavāropi…pe… sampayuttavāropi paṭiccavārasadisā": SAME_PATICCA,                       # = 4-07
    "sahajātavāropi…pe… pañhāvāropi vitthāretabbā": f"{BOTH_PANHA} đều {D.VITTHARETABBA}",       # = 4-07
    "sahajātavāropi…pe… sampayuttavāropi vitthāretabbā": f"{BOTH_SAMP} đều {D.VITTHARETABBA}",   # = 4-07
    "sahajātavāropi…pe… pañhāvāropi sabbattha vitthāretabbā":
        f"{BOTH_PANHA}, ở mọi chỗ đều {D.VITTHARETABBA}",                                        # = 4-07
    # 3-04 «Cūḷantaraduke lokiyadukasadisaṃ, …» = «Giống như bộ đôi về thế gian trong bộ đôi xen giữa nhỏ, …»
    "cūḷantaraduke lokiyadukasadisaṃ": f"giống như {LOKIYA_IN_CUL}",
    # «yathā X Ysadisaṃ» = «như X, giống như Y» (4-10 «yathā mahantaraduke …sadisaṃ» «như trong …, giống như …»)
    "yathā cūḷantaraduke lokiyadukasadisaṃ": f"như trong {CULANTARA}, giống như {LOKIYA_DUKA}",
    "yathā cūḷantaraduke lokiyadukagamanaṃ, evaṃ imampi ñātabbaṃ":
        f"như {D.GAMANA} của {LOKIYA_IN_CUL}, điều này cũng {NATABBA} như vậy",
}
for _k in ("anulomaṃ", "paccanīyaṃ"):
    NEW_CLAUSE[_k] = low(C.MODE[_k])                  # «(saṃkhittaṃ, anulomaṃ)» (= 4-02)
for _k, _v in NEW_CLAUSE.items():
    assert _k not in D.CLAUSE or D.CLAUSE[_k] == _v, _k
D.CLAUSE.update(NEW_CLAUSE)

# ================================================================ distributions (^7-40-23; extend family A, = 4-12)
MOHA_V = "sự si mê có sự hoài nghi đi kèm"            # vicikicchāsahagato moho (pi-1 ^1-1444; = 4-12)
MOHA_U = "sự si mê có sự xao động đi kèm"             # uddhaccasahagato moho (pi-1 ^1-1444; = 4-12)
KH_V = f"các {S.KHANDHA} có sự hoài nghi đi kèm"      # vicikicchāsahagate khandhe (A's SAHAGATA_VU split; = 4-12)
KH_U = f"các {S.KHANDHA} có sự xao động đi kèm"       # uddhaccasahagate khandhe (= 4-12)
NEW_X = {"vicikicchāsahagate khandhe": KH_V, "uddhaccasahagate khandhe": KH_U}
NEW_Y = {"vicikicchāsahagato moho": MOHA_V, "uddhaccasahagato moho": MOHA_U}
for _tbl, _new in ((A.X_NP, NEW_X), (A.Y_NP, NEW_Y)):
    for _k, _v in _new.items():
        assert _k not in _tbl or _tbl[_k] == _v, _k
        _tbl[_k] = _v
assert A.SAHAGATA_VU == f"{KH_V[len('các ' + S.KHANDHA + ' '):]} hay {KH_U[len('các ' + S.KHANDHA + ' '):]}"

# ================================================================ body sentences
CHAIN_SPLIT = re.compile(r"… (?=\S+paccayena paccayo\b)")


def panha(core):
    """«S O Xpaccayena paccayo… Ypaccayena paccayo…» -> «S làm điều kiện bằng điều kiện X cho O… làm điều kiện bằng
    điều kiện Y…» (family B; chain = 4-02)"""
    parts = CHAIN_SPLIT.split(core)
    m = D.PANHA_RE.fullmatch(parts[0])
    if not m or m["d"]:
        raise ValueError(f"unmatched pañhā sentence: {core!r}")
    out = cap(f"{comb_list(m['s'], 'nom')} {B.VERB_GIVES.format(x=S.COND[low(m['k'])])} "
              f"{B.CHO.format(o=comb_list(m['o'], 'gen'))}")
    for p in parts[1:]:
        mm = re.fullmatch(r"(?P<k>\S+)paccayena paccayo", p)
        if not mm:
            raise ValueError(f"unmatched chain link {p!r} in {core!r}")
        out += "… " + B.VERB_GIVES.format(x=S.COND[low(mm["k"])])
    return out


def body_sentence(s):
    s = s.strip()
    if re.fullmatch(r"\(\d+\)", s):
        return s
    if s.startswith("("):
        return D.note(s)
    dot = s.endswith(".")
    core = s[:-1] if dot else s
    tail = ""
    m = D.NOTE_TAIL.fullmatch(core)
    if m:                                             # «… hetupaccayā (saṃkhittaṃ)»
        core, tail = m["body"], " (" + D.note_inner(m["n"]) + ")"
    count = ""
    m = re.fullmatch(r"(?P<c>.+)… (?P<n>\S+)", core)
    if m and m["n"] in S.NUMW:                        # «…paccayā… tīṇi» / «…paccayo… nava»
        core, count = m["c"], "… " + D.CASES.format(n=S.NUMW[m["n"]])
    m = D.FRAME_RE.fullmatch(core)
    if m:
        out = S.FRAME.format(a=comb_list(m["a"], "acc"), b=comb_list(m["b"], "nom"), c=A.cond_chain(m["c"]))
        if m["d"]:
            out += " – " + A.distribution(m["d"])     # ^7-40-23 (family A distribution phrases)
    else:
        out = panha(core)
    return out + count + tail + ("." if dot else "")


def body_line(t):
    return " ".join(body_sentence(x) for x in A.split_sents(t.strip()))


COUNT_SLIPS = [("Nahetuyā nava naārammaṇe", "Nahetuyā nava, naārammaṇe")]   # ^7-40-34 comma missing (as meant; = 4-02)
COUNT_LINES = []                                      # (pali, vietnamese) for the family-B comparison
LEAD_NOTE = re.compile(r"(?P<a>[^()]+)\. (?P<n>\(.+\)\.?)")


def text_line(t):
    t = A.normalize(t)                                # «(Sahajātavārepi …pe…»: no space before … (= family A)
    if t in CLOSE_X:
        return CLOSE_X[t]
    if "dhammaṃ paṭicca" in t or "paccayena paccayo" in t:
        return body_line(t)
    m = LEAD_NOTE.fullmatch(t)
    if m and low(m["a"]) in D.CLAUSE:                 # ^7-40-15 «Cūḷantaraduke lokiyadukasadisaṃ. (…)»
        return f"{D.clause(m['a'])}. {D.note(m['n'])}"
    for a, b in COUNT_SLIPS:
        t = t.replace(a, b)
    v = D.translate_count_line(t)
    COUNT_LINES.append((t, v))
    return v


def translate_line(line):
    m = S.LINE_RE.match(line)
    h, t, sid = m["h"] or "", m["t"], m["id"] or ""
    if h:
        return h + heading(t) + sid
    return text_line(t) + sid


def build():
    COUNT_LINES.clear()
    lines = S.read_pali(CH).splitlines()
    out = [translate_line(x) if x.strip() else "" for x in lines]
    text = "\n".join(out).rstrip("\n") + "\n"
    return lines, unicodedata.normalize("NFC", re.sub(r"\n{3,}", "\n\n", text))


# ================================================================ cross-book asserts
CROSS_BOOK = [(f"Các hiện tượng {v}.", 1) for k, v in PAIR.items()
              if not k.startswith("saññojanavippayutta{E} ")] + [
    (f"những hiện tượng này {PAIR['saññojanavippayutta{E} saññojaniya{E}']}", 1),     # ^1-1138
    (f"những hiện tượng này {PAIR['saññojanavippayutta{E} asaññojaniya{E}']}", 1),    # ^1-1139
    ("Nhóm về xiềng xích", 1), ("Bộ đôi xen giữa nhỏ", 1), (MOHA_V, 1), (MOHA_U, 1),
    ("Bộ đôi về thế gian", 2),
]
HERE = pathlib.Path(r"D:\Work\OpenPecha\abhidhamma-rails\0-INBOX\temp\pipeline\pi-7-vi-ai")
MODELS = ("4-07-dukatika-ganthaduka.md", "4-05-dukatika-asavaduka.md", "4-02-dukatika-hetuduka.md",
          "4-03-dukatika-sahetukaduka.md", "4-04-dukatika-hetusampayuttaduka.md", "4-08-dukatika-nivaranaduka.md",
          "4-09-dukatika-paramasaduka.md", "4-10-dukatika-sarammanaduka.md", "4-11-dukatika-upadanaduka.md",
          "4-12-dukatika-kilesaduka.md")


def check_cross_book():
    texts = {b: "\n".join(p.read_text(encoding="utf-8") for p in sorted(S.RAILS_DIR[b].glob("*.md")))
             for b in {b for _, b in CROSS_BOOK}}
    missing = [(s, b) for s, b in CROSS_BOOK if s not in texts[b]]
    for s, b in missing:
        print(f"CROSS-BOOK MISSING in pi-{b}: {s}")
    assert not missing, f"{len(missing)} cross-book strings not found"
    # pair members = 3-04 MEM, headings = 5-04 DUKA_X (string checks; those builders are not imported)
    q34 = (HERE / "build_3-04_vi.py").read_text(encoding="utf-8")
    assert 'W = "xiềng xích"' in q34 and '"qvs": f"không gắn liền với {W} nhưng là đối tượng của {W}"' in q34
    q54 = (HERE / "build_5-04_vi.py").read_text(encoding="utf-8")
    assert '("Saññojana", "xiềng xích", "Saññojaniya", "Saññojanasaññojanasampayutta")' in q54
    print(f"4-06 cross-book asserts: {len(CROSS_BOOK)} pi-1 / pi-2 strings found; members = 3-04, headings = 5-04")


def check_family_b():
    """count lines: where family B's count_line can parse the line (no run of conditions), it must agree."""
    diffs, same = [], 0
    for p, v in COUNT_LINES:
        try:
            b = B.count_line(p)
        except (ValueError, KeyError):
            continue
        if b == v:
            same += 1
        else:
            diffs.append((p, v, b))
    for p, v, b in diffs:
        print("FAMILY-B DIFF", p, "\n   ours:", v, "\n   B:   ", b)
    assert not diffs, f"{len(diffs)} count lines differ from family B"
    print(f"family-B count lines: {same} identical, {len(COUNT_LINES) - same} not parsable by B (runs / notes)")


def check_model(pali, out_lines):
    """lines identical in Pāli (IDs aside) with the finished Dukatika chapters must be identical in Vietnamese
    (= 4-02's check)"""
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
        print(f"MODEL DIFF line {i} ({n}):\n  model: {a}\n  4-06:  {b}")
    print(f"lines identical in Pāli with finished Dukatika chapters: {same}; Vietnamese differs: {len(diff)}")
    return diff


def main():
    S.check_cross_book()
    A.check_cross_book()
    D.check_cross_book()
    check_cross_book()
    assert S.GIVES.format(s="A", x="X", o=S._dat(["B"])) == f"A {B.VERB_GIVES.format(x='X')} {B.CHO.format(o='B')}"
    assert D.dukatika_noun(PAIR["saññojana{E}"], TRI["akusala"]) == f"hiện tượng vừa là {W} vừa bất thiện"
    pali, text = build()
    check_family_b()
    out_lines = text.splitlines()
    assert len(out_lines) == len(pali)
    diff = check_model(pali, out_lines)
    probs = S.check_lines(pali, text, CH)
    for p, v in zip([x for x in pali if x.strip()], [x for x in out_lines if x.strip()]):
        if p.count("…pe…") + p.replace("…pe…", "").count("…") != v.count("…"):
            probs.append(f"ellipsis count differs: {v[:70]!r}")
        if p.count("(") != v.count("(") or p.count(")") != v.count(")"):
            probs.append(f"bracket count differs: {v[:70]!r}")
        if "hòa lẫn lẫn" in v or " là là " in v or "sinh khởi sinh khởi" in v:
            probs.append(f"doubled word: {v[:70]!r}")
    for p in probs:
        print("PROBLEM", p)
    assert not probs and not diff, f"{len(probs)} problems, {len(diff)} model differences"
    S._write(S.OUT_DIR / CH, text)
    segs = len(re.findall(r"\^[0-9A-Za-z-]+\s*$", text, flags=re.M))
    print(f"wrote {CH}: {len(out_lines)} lines, {segs} segments; line checks OK")


if __name__ == "__main__":
    main()
