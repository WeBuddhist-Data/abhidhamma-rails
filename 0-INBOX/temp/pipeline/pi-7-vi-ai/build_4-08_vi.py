# -*- coding: utf-8 -*-
"""pi-7 Vietnamese zero-shot builder for 4-08-dukatika-nivaranaduka.md (the nīvaraṇa pairs 44 … 49 of the matrix
with the Kusalattika).

Imports build_sample_vi (S), family A (build_1-01A_vi: frames, distributions, count chains), family B
(build_1-01B_vi: pañhā frame and count lines, compared at build time), the Dukatika setter (build_4-10_vi:
«hiện tượng vừa <pair member> vừa <triplet member>», headings, notes) and the gocchaka Dukatika chapter 4-07
(build_4-07_vi: case forms of the gocchaka pair members, its note clauses). Their tables are extended at run time
only (A.X_NP, A.Y_NP, D.CLAUSE); nothing in their files changes.
Pair members = pi-1 wording (matrix ^1-M2-44 … ^1-M2-48 after «Các hiện tượng »; the nīvaraṇavippayutta pairs from
pi-1 ^1-1178 / ^1-1179, where the matrix ^1-M2-49 has a sentence form), as 4-07 does for the gantha pairs.

Importing this module writes nothing; run
    python -I -X utf8 -B build_4-08_vi.py
to build the chapter.
"""
import importlib
import re
import sys
import unicodedata

sys.path.insert(0, r"D:\Work\OpenPecha\abhidhamma-rails\0-INBOX\temp\pipeline\pi-7-vi-ai")
import build_sample_vi as S  # noqa: E402

A = importlib.import_module("build_1-01A_vi")
B = importlib.import_module("build_1-01B_vi")
D = importlib.import_module("build_4-10_vi")
G = importlib.import_module("build_4-07_vi")         # gocchaka Dukatika (gantha): form helpers, note clauses
CH = "4-08-dukatika-nivaranaduka.md"
cap, low, join_and = S.cap, S.low, S.join_and

# ================================================================ categories
TRI = dict(S.CAT)                                     # kusala / akusala / abyākata (pi-1 ^1-M1-1)
NV, NVY = "nīvaraṇa{E}", "nīvaraṇiya{E}"
PAIR = {   # pi-1, after «Các hiện tượng »; {E} marks the case ending of an a-stem (= 4-07)
    NV: "là chướng ngại",                                                           # ^1-M2-44 (a)
    "no" + NV: "không phải là chướng ngại",                                        # ^1-M2-44 (b)
    NVY: "là đối tượng của chướng ngại",                                           # ^1-M2-45 (a)
    "a" + NVY: "không phải là đối tượng của chướng ngại",                          # ^1-M2-45 (b)
    "nīvaraṇasampayutta{E}": "gắn liền với chướng ngại",                           # ^1-M2-46 (a)
    "nīvaraṇavippayutta{E}": "không gắn liền với chướng ngại",                     # ^1-M2-46 (b)
    f"{NV} ceva {NVY} ca": "vừa là chướng ngại vừa là đối tượng của chướng ngại",               # ^1-M2-47 (a)
    f"{NVY} ceva no ca {NV}": "là đối tượng của chướng ngại nhưng không phải là chướng ngại",   # ^1-M2-47 (b)
    f"{NV} ceva nīvaraṇasampayutta{{E}} ca": "vừa là chướng ngại vừa gắn liền với chướng ngại",  # ^1-M2-48 (a)
    "nīvaraṇasampayutta{E} ceva no ca " + NV:
        "gắn liền với chướng ngại nhưng không phải là chướng ngại",                                # ^1-M2-48 (b)
    # ^1-M2-49 is a sentence in the matrix; the member wording is pi-1 ^1-1178 / ^1-1179:
    f"nīvaraṇavippayutta{{E}} {NVY}": "không gắn liền với chướng ngại nhưng là đối tượng của chướng ngại",
    f"nīvaraṇavippayutta{{E}} a{NVY}":
        "không gắn liền với chướng ngại và không phải là đối tượng của chướng ngại",
}
# ^7-42-25 «nīvaraṇo ca nīvaraṇiyo ca akusalo dhammo» (ca … ca where the pair has ceva … ca): same member «vừa … vừa …»
CA_CA = {f"{NV} ca {NVY} ca": PAIR[f"{NV} ceva {NVY} ca"]}

ITEMS = {"acc": {}, "nom": {}, "gen": {}}             # Pāli item -> Vietnamese noun phrase
for _case in ITEMS:
    for _t, _tv in TRI.items():
        for _p, _pv in list(PAIR.items()) + list(CA_CA.items()):
            _noun = D.dukatika_noun(_pv, _tv)
            for _pf in G.pair_variants(_p, _case):
                for _tf in G.tri_variants(_t, _case):
                    ITEMS[_case].setdefault(f"{_pf} {_tf}", _noun)
        # ^7-42-5 «Nīvaraṇañca nonīvaraṇañca akusalaṃ dhammaṃ»: two pair members sharing one triplet word
        #   = «hiện tượng vừa là chướng ngại vừa bất thiện và hiện tượng vừa không phải là chướng ngại vừa bất thiện»
        if _case == "acc":
            ITEMS[_case][f"nīvaraṇañca nonīvaraṇañca {G.form(_t[:-1] + 'a{E}', 'acc')}"] = join_and(
                [D.dukatika_noun(PAIR[NV], _tv), D.dukatika_noun(PAIR["no" + NV], _tv)])


def comb_list(text, case):
    """'Nīvaraṇaṃ akusalañca nonīvaraṇaṃ akusalañca' -> «hiện tượng vừa … vừa … và hiện tượng vừa … vừa …»"""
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
DUKA_X = {   # pair-heading rule: a «là N» member bare (N), every other pair «những gì <member>» (= 4-07 / 4-17)
    "Nīvaraṇa": PAIR[NV][len("là "):],
    "Nīvaraṇiya": "những gì " + PAIR[NVY],
    "Nīvaraṇasampayutta": "những gì " + PAIR["nīvaraṇasampayutta{E}"],
    "Nīvaraṇanīvaraṇiya": "những gì " + PAIR[f"{NV} ceva {NVY} ca"],
    "Nīvaraṇanīvaraṇasampayutta": "những gì " + PAIR[f"{NV} ceva nīvaraṇasampayutta{{E}} ca"],
    "Nīvaraṇavippayuttanīvaraṇiya": "những gì " + PAIR[f"nīvaraṇavippayutta{{E}} {NVY}"],
}


def heading(text):
    if text.startswith("*") and text.endswith("*"):
        return "*" + heading(text[1:-1]) + "*"
    m = re.fullmatch(r"(?P<num>\d+-\d+\. )(?P<t>.+)", text)            # «44-1. …», «1-7. …»: digits stay
    if m:
        return m["num"] + heading(m["t"])
    m = re.fullmatch(r"(?P<d>\S+?)duka-kusalattikaṃ", text)
    if m and m["d"] in DUKA_X:
        return D.DUKATIKA_HEAD.format(d=S.DUKA_NAME.format(x=DUKA_X[m["d"]]), t=low(KUSALATTIKA))
    return D.heading(text)


NIVARANA_G = S.translate_heading_text("Nīvaraṇagocchakaṃ")   # «Nhóm về chướng ngại» (pi-1 ^1-M2-49)
CLOSE_X = {   # «Nhóm về chướng ngại với bộ ba về thiện đã hoàn tất.» (= 4-07's gantha closing)
    "Nīvaraṇagocchakakusalattikaṃ niṭṭhitaṃ.":
        D.CLOSE.format(x=D.DUKATIKA_HEAD.format(d=NIVARANA_G, t=low(KUSALATTIKA))),
}

# ================================================================ notes (extend 4-10's clause table at run time)
SAMP_IN = f"cả trong {low(S.SECTION['Sahajātavāro'])}… lẫn trong {D.SAMPAY}"    # Sahajātavārepi… sampayuttavārepi
NEW_CLAUSE = {
    "sahajātavārepi…pe… pañhāvārepi sabbattha nava": f"{D.BOTH_IN}, ở mọi chỗ đều có {S.NUMW['nava']}",
    "sahajātavārepi… sampayuttavārepi sabbattha nava": f"{SAMP_IN}, ở mọi chỗ đều có {S.NUMW['nava']}",
    "sahajātavārepi…pe… pañhāvārepi sabbattha vitthāretabbaṃ": f"{D.BOTH_IN}, ở mọi chỗ đều {D.VITTHARETABBA}",
}
for _k, _v in NEW_CLAUSE.items():
    assert _k not in D.CLAUSE or D.CLAUSE[_k] == _v, _k
D.CLAUSE.update(NEW_CLAUSE)

# ================================================================ distributions (nahetu, ^7-42-5; extend family A)
VICIKICCHA_N = "chướng ngại hoài nghi"                # vicikicchānīvaraṇaṃ (pi-1 ^1-1158)
UDDHACCA_N = "chướng ngại xao động"                   # uddhaccanīvaraṇaṃ (pi-1 Aṭṭhakathākaṇḍa, Nīvaraṇagocchaka)
AVIJJA_N = "chướng ngại vô minh"                      # avijjānīvaraṇaṃ (pi-1 ^1-1158)
SAMP_KHANDHE_PL = f"các {S.KHANDHA} gắn liền với chúng"   # sampayuttake ca khandhe after two elements (sample «… chúng»)
NEW_X = {
    # juxtaposed without ca = one or the other, as family A's «có sự hoài nghi đi kèm hay có sự xao động đi kèm»
    "vicikicchānīvaraṇaṃ uddhaccanīvaraṇaṃ": f"{VICIKICCHA_N} hay {UDDHACCA_N}",
    "vicikicchānīvaraṇañca uddhaccanīvaraṇañca sampayuttake ca khandhe":
        join_and([VICIKICCHA_N, UDDHACCA_N, SAMP_KHANDHE_PL]),
}
NEW_Y = {"avijjānīvaraṇaṃ": AVIJJA_N}
for _tbl, _new in ((A.X_NP, NEW_X), (A.Y_NP, NEW_Y)):
    for _k, _v in _new.items():
        assert _k not in _tbl or _tbl[_k] == _v, _k
        _tbl[_k] = _v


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
    if m and m["n"] in S.NUMW:                        # «…paccayā… tīṇi»
        core, count = m["c"], "… " + D.CASES.format(n=S.NUMW[m["n"]])
    m = D.FRAME_RE.fullmatch(core)
    if m:
        out = S.FRAME.format(a=comb_list(m["a"], "acc"), b=comb_list(m["b"], "nom"), c=A.cond_chain(m["c"]))
        if m["d"]:
            out += " – " + A.distribution(m["d"])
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
CROSS_BOOK = [(f"Các hiện tượng {v}.", 1) for k, v in PAIR.items() if not k.startswith("nīvaraṇavippayutta{E} ")] + [
    ("những hiện tượng này không gắn liền với chướng ngại nhưng là đối tượng của chướng ngại", 1),        # ^1-1178
    ("những hiện tượng này không gắn liền với chướng ngại và không phải là đối tượng của chướng ngại", 1),  # ^1-1179
    ("Nhóm về chướng ngại", 1), (VICIKICCHA_N, 1), (UDDHACCA_N, 1), (AVIJJA_N, 1),
]
# strings shared with finished pi-7 files (identical Pāli = identical Vietnamese)
PI7 = [
    ("4-07-dukatika-ganthaduka.md", f"({cap(D.BOTH_VARA.format(b=D.PANHAV))} đều {D.VITTHARETABBA}.)"),
    ("4-16-tikaduka-sappaccayaduka.md", f"(Cả trong {low(S.SECTION['Sahajātavāro'])}… lẫn trong {D.PANHAV}, "
                                        f"{A.SABBATTHA_EKAM}.)"),
    ("4-10-dukatika-sarammanaduka.md", "(" + cap(D.CLAUSE[
        "yathā kusalattike pañhāvārassa anulomampi paccanīyampi anulomapaccanīyampi paccanīyānulomampi gaṇitaṃ, "
        "evaṃ gaṇetabbaṃ"])),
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
    print(f"4-08 cross-book asserts: {len(CROSS_BOOK)} pi-1 strings, {len(PI7)} pi-7 strings found")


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
    G.check_cross_book()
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
