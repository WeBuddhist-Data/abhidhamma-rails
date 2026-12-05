# -*- coding: utf-8 -*-
"""pi-7 Vietnamese zero-shot builder for 4-07-dukatika-ganthaduka.md (the gantha pairs 26 … 31 of the matrix with the
Kusalattika; Ogha- and Yogagocchaka abbreviated).

Imports build_sample_vi (S), family A (build_1-01A_vi), family B (build_1-01B_vi: pañhā frame and count lines,
compared at build time) and the Dukatika setter (build_4-10_vi: «hiện tượng vừa <pair member> vừa <triplet member>»,
headings, notes). Their tables are extended at run time only (D.CLAUSE); nothing in their files changes.
Pair members = pi-1 wording (matrix ^1-M2-26 … ^1-M2-30 after «Các hiện tượng »; the ganthavippayutta pairs from
pi-1 ^1-1154 / ^1-1155, where the matrix ^1-M2-31 has a sentence form), as 4-17 does for the āsava pairs.

Importing this module writes nothing; run
    python -I -X utf8 -B build_4-07_vi.py
to build the chapter.
"""
import importlib
import re
import sys
import unicodedata

sys.path.insert(0, r"D:\Work\OpenPecha\abhidhamma-rails\0-INBOX\temp\pipeline\pi-7-vi-ai")
import build_sample_vi as S  # noqa: E402

A = importlib.import_module("build_1-01A_vi")
D = importlib.import_module("build_4-10_vi")
B = importlib.import_module("build_1-01B_vi")
CH = "4-07-dukatika-ganthaduka.md"
cap, low, join_and = S.cap, S.low, S.join_and

# ================================================================ categories
TRI = dict(S.CAT)                                     # kusala / akusala / abyākata (pi-1 ^1-M1-1)
# pair members (pi-1, after «Các hiện tượng »); {E} marks the case ending of an a-stem
PAIR = {
    "gantha{E}": "là nút thắt",                                                   # ^1-M2-26 (a)
    "nogantha{E}": "không phải là nút thắt",                                      # ^1-M2-26 (b)
    "ganthaniya{E}": "là đối tượng của nút thắt",                                 # ^1-M2-27 (a)
    "aganthaniya{E}": "không phải là đối tượng của nút thắt",                     # ^1-M2-27 (b)
    "ganthasampayutta{E}": "gắn liền với nút thắt",                               # ^1-M2-28 (a)
    "ganthavippayutta{E}": "không gắn liền với nút thắt",                         # ^1-M2-28 (b)
    "gantha{E} ceva ganthaniya{E} ca": "vừa là nút thắt vừa là đối tượng của nút thắt",           # ^1-M2-29 (a)
    "ganthaniya{E} ceva no ca gantha{E}": "là đối tượng của nút thắt nhưng không phải là nút thắt",  # ^1-M2-29 (b)
    "gantha{E} ceva ganthasampayutta{E} ca": "vừa là nút thắt vừa gắn liền với nút thắt",          # ^1-M2-30 (a)
    "ganthasampayutta{E} ceva no ca gantha{E}": "gắn liền với nút thắt nhưng không phải là nút thắt",  # ^1-M2-30 (b)
    # ^1-M2-31 is a sentence in the matrix; the member wording is pi-1 ^1-1154 / ^1-1155:
    "ganthavippayutta{E} ganthaniya{E}": "không gắn liền với nút thắt nhưng là đối tượng của nút thắt",
    "ganthavippayutta{E} aganthaniya{E}": "không gắn liền với nút thắt và không phải là đối tượng của nút thắt",
}
ENDS = {"acc": ("añceva", "añca", "aṃ"), "nom": ("o ceva", "o ca", "o"), "gen": ("assa ceva", "assa ca", "assa")}


def form(tpl, case):
    """'gantha{E} ceva ganthaniya{E} ca' -> acc 'ganthañceva ganthaniyañca' / nom 'gantho ceva ganthaniyo ca'
    (= 4-17's form())"""
    e = ENDS[case]
    s = tpl.replace("a{E} ceva", e[0])
    s = re.sub(r"a\{E\} ca$", e[1], s)
    return s.replace("a{E}", e[2])


def pair_variants(tpl, case):
    """the pair form, plus the form used in a ca-list, where the closing «ca» of «X ceva Y ca» is carried by the
    triplet word: ^7-41-26 «Ganthañceva ganthaniyaṃ akusalañca …»"""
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


def comb_list(text, case):
    """'Ganthaṃ akusalañca noganthaṃ akusalañca' -> «hiện tượng vừa … vừa … và hiện tượng vừa … vừa …»"""
    rest, out = low(text.strip()), []
    keys = sorted(ITEMS[case], key=len, reverse=True)
    while rest:
        for k in keys:
            if rest == k or rest.startswith(k + " "):
                out.append(ITEMS[case][k])
                rest = rest[len(k):].strip()
                break
        else:
            raise ValueError(f"unknown combined category ({case}): {rest!r} in {text!r}")
    return join_and(out)


# ================================================================ headings
KUSALATTIKA = S.translate_heading_text("Kusalattikaṃ")      # «Bộ ba về thiện»
DUKA_X = {   # matrix pair for «Bộ đôi về …»: a gocchaka word bare, other pairs «những gì <member>» (= 4-17)
    "Gantha": PAIR["gantha{E}"][len("là "):],
    "Ganthaniya": "những gì " + PAIR["ganthaniya{E}"],
    "Ganthasampayutta": "những gì " + PAIR["ganthasampayutta{E}"],
    "Ganthaganthaniya": "những gì " + PAIR["gantha{E} ceva ganthaniya{E} ca"],
    "Ganthaganthasampayutta": "những gì " + PAIR["gantha{E} ceva ganthasampayutta{E} ca"],
    "Ganthavippayuttaganthaniya": "những gì " + PAIR["ganthavippayutta{E} ganthaniya{E}"],
}


def heading(text):
    if text.startswith("*") and text.endswith("*"):
        return "*" + heading(text[1:-1]) + "*"
    m = re.fullmatch(r"(?P<num>\d+-\d+\. )(?P<t>.+)", text)            # «26-1. …», «1-7. …»: digits stay
    if m:
        return m["num"] + heading(m["t"])
    m = re.fullmatch(r"(?P<d>\S+?)duka-kusalattikaṃ", text)
    if m and m["d"] in DUKA_X:
        return D.DUKATIKA_HEAD.format(d=S.DUKA_NAME.format(x=DUKA_X[m["d"]]), t=low(KUSALATTIKA))
    return D.heading(text)


GANTHA_G = S.translate_heading_text("Ganthagocchakaṃ")      # «Nhóm về nút thắt»
CLOSE_X = {   # «Nhóm về nút thắt với bộ ba về thiện đã hoàn tất.» (4-10 CLOSE with the Dukatika head)
    "Ganthagocchakakusalattikaṃ niṭṭhitaṃ.": D.CLOSE.format(x=D.DUKATIKA_HEAD.format(d=GANTHA_G, t=low(KUSALATTIKA))),
}

# ================================================================ notes (extend 4-10's clause table at run time)
PATICCAV = low(S.SECTION["Paṭiccavāro"])               # «mục về sự tùy thuộc»
BOTH_SAMP = D.BOTH_VARA.format(b=D.SAMPAY)             # «cả mục về sự cùng sinh… lẫn mục về sự gắn liền»
BOTH_PANHA = D.BOTH_VARA.format(b=D.PANHAV)            # «cả mục về sự cùng sinh… lẫn mục hỏi đáp»
SAME_PATICCA = f"{BOTH_SAMP} đều giống như {PATICCAV}"                         # = 4-16 / 4-17
SAME_PATICCA_V = f"{BOTH_SAMP} đều {D.VITTHARETABBA} giống như {PATICCAV}"    # 4-10 «… sadisaṃ vitthāretabbaṃ»
LOKIYA, LOKUTTARA = "thuộc thế gian", "vượt thế gian"  # pi-1 ^1-M2-12 (lokiya / lokuttara)
OGHA_G = S.GOCCHAKA_NAME.format(x="dòng lũ")           # pi-1 Oghagocchakaṃ «Nhóm về dòng lũ»
YOGA_G = S.GOCCHAKA_NAME.format(x="ách")               # pi-1 ^1-M2-43 «Nhóm về ách»
ASAVA_KT = D.DUKATIKA_HEAD.format(d=low(S.translate_heading_text("Āsavagocchakaṃ")), t=low(KUSALATTIKA))
NEW_CLAUSE = {
    "sahajātavāropi…pe… sampayuttavāropi paṭiccavārasadisā vitthāretabbā": SAME_PATICCA_V,
    "sahajātavārampi…pe… sampayuttavārampi paṭiccavārasadisaṃ vitthāretabbaṃ": SAME_PATICCA_V,
    "sahajātavāropi…pe… sampayuttavāropi paṭiccavārasadisā": SAME_PATICCA,
    "sahajātavārampi…pe… sampayuttavārampi paṭiccavārasadisaṃ": SAME_PATICCA,
    "sahajātavāropi…pe… pañhāvāropi vitthāretabbā": f"{BOTH_PANHA} đều {D.VITTHARETABBA}",   # = 4-10 vārampi
    "sahajātavāropi…pe… sampayuttavāropi vitthāretabbā": f"{BOTH_SAMP} đều {D.VITTHARETABBA}",
    "sahajātavāropi…pe… pañhāvāropi sabbattha vitthāretabbā": f"{BOTH_PANHA}, ở mọi chỗ đều {D.VITTHARETABBA}",
    "lokiyalokuttaragamanasadisaṃ": f"giống như {D.GAMANA} của những gì {LOKIYA} và {LOKUTTARA}",
    "oghagocchakampi yogagocchakampi āsavagocchakakusalattikasadisaṃ":
        f"cả {low(OGHA_G)} lẫn {low(YOGA_G)} đều giống như {ASAVA_KT}",
}
for _k, _v in NEW_CLAUSE.items():
    assert _k not in D.CLAUSE or D.CLAUSE[_k] == _v, _k
D.CLAUSE.update(NEW_CLAUSE)

# ================================================================ body sentences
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
    if m and m["n"] in S.NUMW:                        # «…paccayā… tīṇi» / «…paccayo… tīṇi»
        core, count = m["c"], "… " + D.CASES.format(n=S.NUMW[m["n"]])
    m = D.FRAME_RE.fullmatch(core)
    if m:
        if m["d"]:
            raise ValueError(f"distribution not expected here: {s!r}")
        out = S.FRAME.format(a=comb_list(m["a"], "acc"), b=comb_list(m["b"], "nom"), c=A.cond_chain(m["c"]))
    else:
        m = D.PANHA_RE.fullmatch(core)
        if not m or m["d"]:
            raise ValueError(f"unmatched sentence: {s!r}")
        # family B: «S làm điều kiện bằng điều kiện X cho O» (one dative here)
        out = cap(f"{comb_list(m['s'], 'nom')} {B.VERB_GIVES.format(x=S.COND[low(m['k'])])} "
                  f"{B.CHO.format(o=comb_list(m['o'], 'gen'))}")
    return out + count + tail + ("." if dot else "")


def body_line(t):
    return " ".join(body_sentence(x) for x in A.split_sents(t.strip()))


COUNT_LINES = []                                      # (pali, vietnamese) for the family-B comparison


def text_line(t):
    t = A.normalize(t)                                # «(Sahajātavārepi …pe…»: no space before … (= family A)
    if t in CLOSE_X:
        return CLOSE_X[t]
    if "dhammaṃ paṭicca" in t or "paccayena paccayo" in t:
        return body_line(t)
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
CROSS_BOOK = [(f"Các hiện tượng {v}.", 1) for k, v in PAIR.items() if not k.startswith("ganthavippayutta{E} ")] + [
    ("những hiện tượng này không gắn liền với nút thắt nhưng là đối tượng của nút thắt", 1),        # ^1-1154
    ("những hiện tượng này không gắn liền với nút thắt và không phải là đối tượng của nút thắt", 1),  # ^1-1155
    ("Nhóm về nút thắt", 1), ("Nhóm về dòng lũ", 1), ("Nhóm về ách", 1), ("Nhóm về ô nhiễm", 1),
    (f"Các hiện tượng {LOKIYA}.", 1), (f"Các hiện tượng {LOKUTTARA}.", 1),
]
# strings shared with finished pi-7 files (identical Pāli = identical Vietnamese)
PI7 = [
    ("4-16-tikaduka-sappaccayaduka.md", f"({cap(SAME_PATICCA)}.)"),
    ("4-17-tikaduka-asavaduka.md", f"({cap(SAME_PATICCA)}.)"),
    ("4-10-dukatika-sarammanaduka.md", f"({cap(BOTH_PANHA)} đều {D.VITTHARETABBA}.)"),
    ("4-10-dukatika-sarammanaduka.md", "(" + cap(D.CLAUSE[
        "yathā kusalattike pañhāvārassa anulomampi paccanīyampi anulomapaccanīyampi paccanīyānulomampi gaṇitaṃ, "
        "evaṃ gaṇetabbaṃ"]) + ".)"),
    ("4-16-tikaduka-sappaccayaduka.md", f"(Cả trong {low(S.SECTION['Sahajātavāro'])}… lẫn trong {D.PANHAV}, "
                                        f"{A.SABBATTHA_EKAM}.)"),
]


def check_cross_book():
    texts = {b: "\n".join(p.read_text(encoding="utf-8") for p in sorted(S.RAILS_DIR[b].glob("*.md")))
             for b in {b for _, b in CROSS_BOOK}}
    missing = [(s, b) for s, b in CROSS_BOOK if s not in texts[b]]
    for s, b in missing:
        print(f"CROSS-BOOK MISSING in pi-{b}: {s}")
    assert not missing, f"{len(missing)} cross-book strings not found"
    miss7 = [(f, s) for f, s in PI7 if s not in (S.OUT_DIR / f).read_text(encoding="utf-8")]
    for f, s in miss7:
        print(f"PI-7 MISSING in {f}: {s}")
    assert not miss7, f"{len(miss7)} pi-7 shared strings not found"
    print(f"4-07 cross-book asserts: {len(CROSS_BOOK)} pi-1 strings, {len(PI7)} pi-7 strings found")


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


def main():
    S.check_cross_book()
    A.check_cross_book()
    D.check_cross_book()
    check_cross_book()
    assert S.GIVES.format(s="A", x="X", o=S._dat(["B"])) == f"A {B.VERB_GIVES.format(x='X')} {B.CHO.format(o='B')}"
    pali, text = build()
    check_family_b()
    probs = S.check_lines(pali, text, CH)
    for p, v in zip([x for x in pali if x.strip()], [x for x in text.splitlines() if x.strip()]):
        if p.count("…pe…") + p.replace("…pe…", "").count("…") != v.count("…"):
            probs.append(f"ellipsis count differs: {v[:70]!r}")
        if p.count("(") != v.count("(") or p.count(")") != v.count(")"):
            probs.append(f"bracket count differs: {v[:70]!r}")
    for p in probs:
        print("PROBLEM", p)
    assert not probs, f"{len(probs)} problems"
    assert len(text.splitlines()) == len(pali)
    S._write(S.OUT_DIR / CH, text)
    segs = len(re.findall(r"\^[0-9A-Za-z-]+\s*$", text, flags=re.M))
    print(f"wrote {CH}: {len(text.splitlines())} lines, {segs} segments; line checks OK")


if __name__ == "__main__":
    main()
