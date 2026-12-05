# -*- coding: utf-8 -*-
"""pi-7 Vietnamese zero-shot builder for 4-09-dukatika-paramasaduka.md (the parāmāsa pairs 50 … 54 of the matrix
with the Kusalattika).

Imports build_sample_vi (S), family A (build_1-01A_vi), family B (build_1-01B_vi: pañhā frame, labels and count
lines, compared at build time), family C (build_1-01C_vi: loaded, no vāra frame of its own occurs here), the Dukatika
setter (build_4-10_vi: «hiện tượng vừa <pair member> vừa <triplet member>», headings, notes, count lines) and the
gocchaka Dukatika chapter build_4-07_vi (case forms of «X ceva Y ca» pairs, its extra note clauses). Their tables are
extended at run time only (D.CLAUSE); nothing in their files changes.
Pair members = pi-1 wording (matrix ^1-M2-50 … ^1-M2-53 after «Các hiện tượng »; the parāmāsavippayutta pairs from
pi-1 ^1-1189 / ^1-1190, where the matrix ^1-M2-54 has a sentence form), as 4-07 does for the gantha pairs.

Importing this module writes nothing; run
    python -I -X utf8 -B build_4-09_vi.py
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
C = importlib.import_module("build_1-01C_vi")   # noqa: F841  (family C: no sahajāta / paccaya … vāra text here)
D = importlib.import_module("build_4-10_vi")
G = importlib.import_module("build_4-07_vi")    # gocchaka Dukatika: form(), pair_variants(), tri_variants(), clauses
CH = "4-09-dukatika-paramasaduka.md"
cap, low, join_and = S.cap, S.low, S.join_and

# ================================================================ categories
TRI = dict(S.CAT)                                     # kusala / akusala / abyākata (pi-1 ^1-M1-1)
P = "sự hiểu sai lệch"                                # parāmāsa (pi-1 ^1-M2-50, core terms)
PAIR = {   # pi-1 wording after «Các hiện tượng »; {E} marks the case ending of an a-stem (4-07 form())
    "parāmāsa{E}": f"là {P}",                                                       # ^1-M2-50 (a)
    "noparāmāsa{E}": f"không phải là {P}",                                          # ^1-M2-50 (b)
    "parāmaṭṭha{E}": f"bị {P} nắm giữ",                                             # ^1-M2-51 (a)
    "aparāmaṭṭha{E}": f"không bị {P} nắm giữ",                                      # ^1-M2-51 (b)
    "parāmāsasampayutta{E}": f"gắn liền với {P}",                                   # ^1-M2-52 (a)
    "parāmāsavippayutta{E}": f"không gắn liền với {P}",                             # ^1-M2-52 (b)
    "parāmāsa{E} ceva parāmaṭṭha{E} ca": f"vừa là {P} vừa bị {P} nắm giữ",          # ^1-M2-53 (a)
    "parāmaṭṭha{E} ceva no ca parāmāsa{E}": f"bị {P} nắm giữ nhưng không phải là {P}",   # ^1-M2-53 (b)
    # ^1-M2-54 is a sentence in the matrix; the member wording is pi-1 ^1-1189 / ^1-1190:
    "parāmāsavippayutta{E} parāmaṭṭha{E}": f"không gắn liền với {P} nhưng bị {P} nắm giữ",
    "parāmāsavippayutta{E} aparāmaṭṭha{E}": f"không gắn liền với {P} và không bị {P} nắm giữ",
}

ITEMS = {"acc": {}, "nom": {}, "gen": {}}             # Pāli item -> Vietnamese noun phrase
for _case in ITEMS:
    for _t, _tv in TRI.items():
        for _p, _pv in PAIR.items():
            _noun = D.dukatika_noun(_pv, _tv)
            for _pf in G.pair_variants(_p, _case):
                for _tf in G.tri_variants(_t, _case):
                    assert ITEMS[_case].get(f"{_pf} {_tf}", _noun) == _noun, (_pf, _tf)
                    ITEMS[_case][f"{_pf} {_tf}"] = _noun


def comb_list(text, case):
    """'Parāmāsaṃ akusalañca noparāmāsaṃ akusalañca' -> «hiện tượng vừa … vừa … và hiện tượng vừa … vừa …»
    (= 4-07 comb_list over this chapter's items)"""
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
DUKA_X = {   # coordinator pair-heading rule: a «là N» member gives bare N, every other pair «những gì <member>»
    "Parāmāsa": PAIR["parāmāsa{E}"][len("là "):],
    "Parāmaṭṭha": "những gì " + PAIR["parāmaṭṭha{E}"],
    "Parāmāsasampayutta": "những gì " + PAIR["parāmāsasampayutta{E}"],
    "Parāmāsaparāmaṭṭha": "những gì " + PAIR["parāmāsa{E} ceva parāmaṭṭha{E} ca"],
    "Parāmāsavippayuttaparāmaṭṭha": "những gì " + PAIR["parāmāsavippayutta{E} parāmaṭṭha{E}"],
}


def heading(text):
    if text.startswith("*") and text.endswith("*"):
        return "*" + heading(text[1:-1]) + "*"
    m = re.fullmatch(r"(?P<num>\d+-\d+\. )(?P<t>.+)", text)            # «50-1. …», «1-7. …»: digits stay
    if m:
        return m["num"] + heading(m["t"])
    m = re.fullmatch(r"(?P<d>\S+?)duka-kusalattikaṃ", text)
    if m and m["d"] in DUKA_X:
        return D.DUKATIKA_HEAD.format(d=S.DUKA_NAME.format(x=DUKA_X[m["d"]]), t=low(KUSALATTIKA))
    return D.heading(text)


PARAMASA_G = S.translate_heading_text("Parāmāsagocchakaṃ")  # «Nhóm về sự hiểu sai lệch» (pi-1)
CLOSE_X = {   # «Nhóm về sự hiểu sai lệch với bộ ba về thiện đã hoàn tất.» (= 4-07 CLOSE_X pattern)
    "Parāmāsagocchakakusalattikaṃ niṭṭhitaṃ.":
        D.CLOSE.format(x=D.DUKATIKA_HEAD.format(d=PARAMASA_G, t=low(KUSALATTIKA))),
}

# ================================================================ notes (extend 4-10's clause table at run time)
LOKIYA, LOKUTTARA = G.LOKIYA, G.LOKUTTARA             # pi-1 ^1-M2-12 «thuộc thế gian» / «vượt thế gian»
LOKIYA_DUKA = S.DUKA_NAME.format(x="thế gian")        # pi-2 ^2-18-10-7-0 Lokiyadukaṃ «Bộ đôi về thế gian» (= 4-16)
ARAMMANADHIPATI = B.LABELS["ārammaṇādhipati"]         # family B «chủ đạo theo đối tượng»
NEW_CLAUSE = {
    "lokiyadukasadisaṃ": f"giống như {low(LOKIYA_DUKA)}",
    "lokiyalokuttaradukasadisaṃ": f"giống như {low(S.DUKA_NAME.format(x=f'những gì {LOKIYA} và {LOKUTTARA}'))}",
    "majjhime ca ante ca ārammaṇādhipati": f"ở giữa và ở cuối là {ARAMMANADHIPATI}",
}
for _k, _v in NEW_CLAUSE.items():
    assert _k not in D.CLAUSE or D.CLAUSE[_k] == _v, _k
D.CLAUSE.update(NEW_CLAUSE)


# ================================================================ body sentences (= 4-07 body_sentence)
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
    if m:                                             # «… hetupaccayā (saṃkhittaṃ)» / «(sabbattha ekaṃ)»
        core, tail = m["body"], " (" + D.note_inner(m["n"]) + ")"
    count = ""
    m = re.fullmatch(r"(?P<c>.+)… (?P<n>\S+)", core)
    if m and m["n"] in S.NUMW:                        # «…paccayā… tīṇi» / «…paccayā… ekaṃ»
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
CROSS_BOOK = [(f"Các hiện tượng {v}.", 1) for k, v in PAIR.items() if not k.startswith("parāmāsavippayutta{E} ")] + [
    (f"những hiện tượng này không gắn liền với {P} nhưng bị {P} nắm giữ", 1),       # ^1-1189
    (f"những hiện tượng này không gắn liền với {P} và không bị {P} nắm giữ", 1),    # ^1-1190
    (PARAMASA_G, 1), (f"Các hiện tượng {LOKIYA}.", 1), (f"Các hiện tượng {LOKUTTARA}.", 1),
    (LOKIYA_DUKA, 2),
]
# strings shared with finished pi-7 files (identical Pāli = identical Vietnamese)
PI7 = [
    ("4-07-dukatika-ganthaduka.md", f"({cap(D.BOTH_VARA.format(b=D.SAMPAY))} đều {D.VITTHARETABBA}.)"),
    ("4-07-dukatika-ganthaduka.md", f"({cap(D.BOTH_VARA.format(b=D.PANHAV))} đều {D.VITTHARETABBA}.)"),
    ("4-07-dukatika-ganthaduka.md", "(" + cap(D.CLAUSE[
        "yathā kusalattike pañhāvārassa anulomampi paccanīyampi anulomapaccanīyampi paccanīyānulomampi gaṇitaṃ, "
        "evaṃ gaṇetabbaṃ"]) + ".)"),
    ("4-16-tikaduka-sappaccayaduka.md", f"(Cả trong {low(S.SECTION['Sahajātavāro'])}… lẫn trong {D.PANHAV}, "
                                        f"{A.SABBATTHA_EKAM}.)"),
    ("4-07-dukatika-ganthaduka.md", "giống như hướng đi của những gì thuộc thế gian và vượt thế gian"),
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
    print(f"4-09 cross-book asserts: {len(CROSS_BOOK)} pi-1 / pi-2 strings, {len(PI7)} pi-7 strings found")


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
        if re.search(r"sinh(?: khởi| ra)? sinh", v) or re.search(r"\blà là\b", v):
            probs.append(f"doubled verb / «là»: {v[:70]!r}")
    for p in probs:
        print("PROBLEM", p)
    assert not probs, f"{len(probs)} problems"
    assert len(text.splitlines()) == len(pali)
    S._write(S.OUT_DIR / CH, text)
    segs = len(re.findall(r"\^[0-9A-Za-z-]+\s*$", text, flags=re.M))
    print(f"wrote {CH}: {len(text.splitlines())} lines, {segs} segments; line checks OK")


if __name__ == "__main__":
    main()
