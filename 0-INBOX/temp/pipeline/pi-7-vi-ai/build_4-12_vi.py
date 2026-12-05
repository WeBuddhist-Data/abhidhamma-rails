# -*- coding: utf-8 -*-
"""pi-7 Vietnamese zero-shot builder for 4-12-dukatika-kilesaduka.md (the kilesa pairs 75 … 82 of the matrix with
the Kusalattika).

Imports build_sample_vi (S), family A (build_1-01A_vi: frames, distributions, count chains), family B
(build_1-01B_vi: pañhā frame and count lines, compared at build time), family C (build_1-01C_vi; no vāra text of its
own here), the Dukatika setter (build_4-10_vi: «hiện tượng vừa <pair member> vừa <triplet member>», headings, notes),
the gocchaka Dukatika chapter 4-07 (build_4-07_vi: case forms, note clauses) and the Tikaduka kilesa chapter 4-19
(build_4-19_vi: the kilesa pair members, pi-1 ^1-M2-75 … 81, ^1-1259 / ^1-1260, with their cross-book asserts).
Their tables are extended at run time only (A.X_NP, A.Y_NP, D.CLAUSE); nothing in their files changes.

Importing this module writes nothing; run
    python -I -X utf8 -B build_4-12_vi.py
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
C = importlib.import_module("build_1-01C_vi")         # noqa: F841  (family C: no sahajāta / paccaya … vāra text here)
D = importlib.import_module("build_4-10_vi")
G = importlib.import_module("build_4-07_vi")          # gocchaka Dukatika: form(), pair_variants(), tri_variants()
K = importlib.import_module("build_4-19_vi")          # kilesa pair members (pi-1), pair-heading words
CH = "4-12-dukatika-kilesaduka.md"
cap, low, join_and = S.cap, S.low, S.join_and

# ================================================================ categories
TRI = dict(S.CAT)                                     # kusala / akusala / abyākata (pi-1 ^1-M1-1)
KILESA = K.KILESA                                     # «phiền não»
PAIR = dict(K.PAIR)                                   # pi-1 wording after «Các hiện tượng » ({E} = a-stem ending)

ITEMS = {"acc": {}, "nom": {}, "gen": {}}             # Pāli item -> Vietnamese noun phrase (= 4-08 / 4-09)
for _case in ITEMS:
    for _t, _tv in TRI.items():
        for _p, _pv in PAIR.items():
            _noun = D.dukatika_noun(_pv, _tv)
            for _pf in G.pair_variants(_p, _case):
                for _tf in G.tri_variants(_t, _case):
                    assert ITEMS[_case].get(f"{_pf} {_tf}", _noun) == _noun, (_pf, _tf)
                    ITEMS[_case][f"{_pf} {_tf}"] = _noun
_KEYS = {c: sorted(ITEMS[c], key=len, reverse=True) for c in ITEMS}


def comb_list(text, case):
    """'Kilesaṃ akusalañca nokilesaṃ akusalañca' -> «hiện tượng vừa … vừa … và hiện tượng vừa … vừa …»"""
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
DUKA_X = {   # coordinator pair-heading rule (= 4-19 DUKA_X): «là N» member -> bare N; else «những gì <member>»
    "Kilesa": K.DUKA_X["kilesa"],
    "Saṃkilesika": K.DUKA_X["saṃkilesika"],
    "Saṃkiliṭṭha": K.DUKA_X["saṃkiliṭṭha"],
    "Kilesasampayutta": K.DUKA_X["kilesasampayutta"],
    # ^7-4-2-11-8-0 «Saṃkilesasaṃkilesikaduka» (the matrix pair is kilesasaṃkilesika, pi-1 ^1-M2-79; saṃkilesa =
    # kilesa): the same pair, the same heading
    "Saṃkilesasaṃkilesika": K.DUKA_X["kilesasaṃkilesika"],
    "Kilesasaṃkiliṭṭha": K.DUKA_X["kilesasaṃkiliṭṭha"],
    "Kilesakilesasampayutta": K.DUKA_X["kilesakilesasampayutta"],
    "Kilesavippayuttasaṃkilesika": K.DUKA_X["kilesavippayuttasaṃkilesika"],
}


def heading(text):
    if text.startswith("*") and text.endswith("*"):
        return "*" + heading(text[1:-1]) + "*"
    m = re.fullmatch(r"(?P<num>\d+-\d+\. )(?P<t>.+)", text)            # «75-1. …», «1-7. …»: digits stay
    if m:
        return m["num"] + heading(m["t"])
    m = re.fullmatch(r"(?P<d>\S+?)duka-kusalattikaṃ", text)
    if m and m["d"] in DUKA_X:
        return D.DUKATIKA_HEAD.format(d=S.DUKA_NAME.format(x=DUKA_X[m["d"]]), t=low(KUSALATTIKA))
    return D.heading(text)


KILESA_G = S.translate_heading_text("Kilesagocchakaṃ")      # «Nhóm về phiền não» (pi-1)
CLOSE_X = {   # «Nhóm về phiền não với bộ ba về thiện đã hoàn tất.» (= 4-07 / 4-08 / 4-09 closing)
    "Kilesagocchakakusalattikaṃ niṭṭhitaṃ.":
        D.CLOSE.format(x=D.DUKATIKA_HEAD.format(d=KILESA_G, t=low(KUSALATTIKA))),
}

# ================================================================ notes (extend 4-10's clause table at run time)
LOKIYA_DUKA = S.DUKA_NAME.format(x="thế gian")        # pi-2 ^2-18-10-7-0 «Bộ đôi về thế gian» (= 4-16 / 4-09)
KILESA_DUKA = S.DUKA_NAME.format(x=DUKA_X["Kilesa"])  # «Bộ đôi về phiền não»
SAHA_ADHI = B.LABELS["sahajātādhipati"]               # family B «chủ đạo theo sự cùng sinh»


def _term_of(t, duka):
    """XdukaTsadisaṃ = «giống như thuật ngữ T của bộ đôi về X» (= 4-10 _ref)"""
    return f"giống như {low(S.PADA.format(x=S.CAT[t]))} của {low(duka)}"


BOTH_PANHA = D.BOTH_VARA.format(b=D.PANHAV)            # «cả mục về sự cùng sinh… lẫn mục hỏi đáp»
NEW_CLAUSE = {
    "lokiyadukakusalasadisaṃ": _term_of("kusala", LOKIYA_DUKA),
    "lokiyadukaabyākatasadisaṃ": _term_of("abyākata", LOKIYA_DUKA),
    "kilesadukaakusalasadisaṃ": _term_of("akusala", KILESA_DUKA),
    "majjhe tīṇi sahajātādhipati": f"ở giữa có ba, là {SAHA_ADHI}",
    # = 4-08
    "sahajātavārepi…pe… pañhāvārepi sabbattha vitthāretabbaṃ": f"{D.BOTH_IN}, ở mọi chỗ đều {D.VITTHARETABBA}",
    # = 4-20 BOTH_IN_VITTH
    "sahajātavārepi…pe… pañhāvārepi vitthāretabbaṃ": f"{D.BOTH_IN} đều {D.VITTHARETABBA}",
    # vārampi form of the above (= 4-07 «… vāropi sabbattha vitthāretabbā»)
    "sahajātavārampi…pe… pañhāvārampi sabbattha vitthāretabbaṃ": f"{BOTH_PANHA}, ở mọi chỗ đều {D.VITTHARETABBA}",
}
for _k, _v in NEW_CLAUSE.items():
    assert _k not in D.CLAUSE or D.CLAUSE[_k] == _v, _k
D.CLAUSE.update(NEW_CLAUSE)

# ================================================================ distributions (nahetu, ^7-46-4; extend family A)
VICIKICCHA = "sự hoài nghi"                           # vicikicchā (pi-1; = family B NOMY)
UDDHACCA = "sự xao động"                              # uddhacca (pi-1; = family B NOMY)
MOHA_V = "sự si mê có sự hoài nghi đi kèm"            # vicikicchāsahagato moho (pi-1 ^1-1444)
MOHA_U = "sự si mê có sự xao động đi kèm"             # uddhaccasahagato moho (pi-1 ^1-1444)
KH_V = f"các {S.KHANDHA} có sự hoài nghi đi kèm"      # vicikicchāsahagate khandhe (A's SAHAGATA_VU split)
KH_U = f"các {S.KHANDHA} có sự xao động đi kèm"
NEW_X = {
    "vicikicchaṃ": VICIKICCHA, "uddhaccaṃ": UDDHACCA,
    "vicikicchāsahagate khandhe ca vicikicchañca": join_and([KH_V, VICIKICCHA]),
    "uddhaccasahagate khandhe ca uddhaccañca": join_and([KH_U, UDDHACCA]),
}
NEW_Y = {"vicikicchāsahagato moho": MOHA_V, "uddhaccasahagato moho": MOHA_U}
for _tbl, _new in ((A.X_NP, NEW_X), (A.Y_NP, NEW_Y)):
    for _k, _v in _new.items():
        assert _k not in _tbl or _tbl[_k] == _v, _k
        _tbl[_k] = _v
assert A.SAHAGATA_VU == f"{KH_V[len('các ' + S.KHANDHA + ' '):]} hay {KH_U[len('các ' + S.KHANDHA + ' '):]}"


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
    m = re.fullmatch(r"(?P<body>.+) (?P<n>\(\d+\))", core)
    if m:                                             # ^7-46-4 «… moho (1).»: the number stays as written
        core, tail = m["body"], " " + m["n"]
    else:
        m = D.NOTE_TAIL.fullmatch(core)
        if m:                                         # «… hetupaccayā (saṃkhittaṃ)»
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
CROSS_BOOK = [
    (f"Các hiện tượng {v}.", 1) for k, v in PAIR.items() if not k.startswith("kilesavippayutta{E} ")] + [
    (f"không gắn liền với {KILESA} nhưng là đối tượng của {KILESA}", 1),           # ^1-1259
    (f"không gắn liền với {KILESA} và không phải là đối tượng của {KILESA}", 1),    # ^1-1260
    (KILESA_G, 1), (LOKIYA_DUKA, 2),
    (cap(MOHA_V), 1), (cap(MOHA_U), 1), (VICIKICCHA, 1), (UDDHACCA, 1),
]
# strings shared with finished pi-7 files (identical Pāli = identical Vietnamese)
PI7 = [
    ("4-08-dukatika-nivaranaduka.md", f"({cap(NEW_CLAUSE['sahajātavārepi…pe… pañhāvārepi sabbattha vitthāretabbaṃ'])}.)"),
    ("4-20-tikaduka-dassanenapahatabbaduka.md", cap(NEW_CLAUSE["sahajātavārepi…pe… pañhāvārepi vitthāretabbaṃ"])),
    ("4-16-tikaduka-sappaccayaduka.md", f"(Cả trong {low(S.SECTION['Sahajātavāro'])}… lẫn trong {D.PANHAV}, "
                                        f"{A.SABBATTHA_EKAM}.)"),
    ("4-19-tikaduka-kilesaduka.md", low(S.DUKA_NAME.format(x=DUKA_X["Kilesavippayuttasaṃkilesika"]))),
]


def check_cross_book():
    texts = {b: "\n".join(p.read_text(encoding="utf-8") for p in sorted(S.RAILS_DIR[b].glob("*.md")))
             for b in {b for _, b in CROSS_BOOK}}
    missing = [(s, b) for s, b in CROSS_BOOK if s not in texts[b]]
    for s, b in missing:
        print(f"CROSS-BOOK MISSING in pi-{b}: {s}")
    assert not missing, f"{len(missing)} cross-book strings not found"
    miss7 = []
    for f, s in PI7:
        p = S.OUT_DIR / f
        if not p.exists():
            print(f"PI-7 file not present (skipped): {f}")
            continue
        if s not in p.read_text(encoding="utf-8"):
            miss7.append((f, s))
    for f, s in miss7:
        print(f"PI-7 MISSING in {f}: {s}")
    assert not miss7, f"{len(miss7)} pi-7 shared strings not found"
    print(f"4-12 cross-book asserts: {len(CROSS_BOOK)} pi-1/pi-2 strings, {len(PI7) - 0} pi-7 strings checked")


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
    K.check_cross_book()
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
        if "sinh khởi sinh khởi" in v or "sinh ra sinh khởi" in v:
            probs.append(f"comma rule: {v[:70]!r}")
    for p in probs:
        print("PROBLEM", p)
    assert not probs, f"{len(probs)} problems"
    assert len(text.splitlines()) == len(pali)
    S._write(S.OUT_DIR / CH, text)
    segs = len(re.findall(r"\^[0-9A-Za-z-]+\s*$", text, flags=re.M))
    print(f"wrote {CH}: {len(text.splitlines())} lines, {segs} segments; line checks OK")


if __name__ == "__main__":
    main()
