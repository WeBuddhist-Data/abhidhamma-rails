# -*- coding: utf-8 -*-
"""pi-7 Vietnamese zero-shot builder for 4-05-dukatika-asavaduka.md (the āsava pairs 14 … 19 of the matrix with the
Kusalattika; closes with Āsavagocchakaṃ niṭṭhitaṃ).

Imports build_sample_vi (S), family A (build_1-01A_vi), family B (build_1-01B_vi: pañhā frame «A làm điều kiện bằng
điều kiện X cho B», labels, count lines compared at build time), family C (build_1-01C_vi), the Dukatika setter
(build_4-10_vi: «hiện tượng vừa <pair member> vừa <triplet member>», headings, notes, count lines) and the finished
Dukatika chapters 4-02 / 4-07 (importing them extends 4-10's clause table at run time: the five-vāra notes, the mode
words). Nothing in their files changes.
Pair members = pi-1 wording (matrix ^1-M2-14 … ^1-M2-18 after «Các hiện tượng »; the āsavavippayutta pairs as
pi-1 ^1-1116 / ^1-1476, = 3-03 MEM and 4-17 PAIR). Pañhā chains «…ārammaṇapaccayena paccayo… sahajātapaccayena
paccayo…» = 4-03 / 3-01 («… cho O… làm điều kiện bằng điều kiện cùng sinh…»); two members on one dhammassa «cho A và B» (= 1-01-B).

Importing this module writes nothing; run
    python -I -X utf8 -B build_4-05_vi.py            builds the chapter
    python -I -X utf8 -B build_4-05_vi.py --debug    prints the lines no rule covers (writes nothing)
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
C = importlib.import_module("build_1-01C_vi")
Q2 = importlib.import_module("build_4-02_vi")          # Dukatika hetuduka (extends D.CLAUSE on import)
G = importlib.import_module("build_4-07_vi")           # gocchaka Dukatika (extends D.CLAUSE on import)
CH = "4-05-dukatika-asavaduka.md"
cap, low, join_and = S.cap, S.low, S.join_and

# ================================================================ categories
TRI = dict(S.CAT)                                     # kusala / akusala / abyākata (pi-1 ^1-M1-1)
W = "ô nhiễm"                                         # āsava (pi-1 core term; = 3-03 W)
PAIR = {   # pi-1 wording after «Các hiện tượng » (= 3-03 MEM, 4-17 PAIR); {E} marks the a-stem case ending
    "āsava{E}": f"là {W}", "noāsava{E}": f"không phải là {W}",                                   # ^1-M2-14
    "sāsava{E}": f"là đối tượng của {W}", "anāsava{E}": f"không phải là đối tượng của {W}",       # ^1-M2-15
    "āsavasampayutta{E}": f"gắn liền với {W}", "āsavavippayutta{E}": f"không gắn liền với {W}",   # ^1-M2-16
    "āsava{E} ceva sāsava{E} ca": f"vừa là {W} vừa là đối tượng của {W}",                       # ^1-M2-17
    "sāsava{E} ceva no ca āsava{E}": f"là đối tượng của {W} nhưng không phải là {W}",
    "āsava{E} ceva āsavasampayutta{E} ca": f"vừa là {W} vừa gắn liền với {W}",                  # ^1-M2-18
    "āsavasampayutta{E} ceva no ca āsava{E}": f"gắn liền với {W} nhưng không phải là {W}",
    # ^1-M2-19 is a sentence in the matrix; the member wording is pi-1 ^1-1116 / ^1-1476 (= 3-03 / 4-17):
    "āsavavippayutta{E} sāsava{E}": f"không gắn liền với {W} nhưng là đối tượng của {W}",
    "āsavavippayutta{E} anāsava{E}": f"không gắn liền với {W} và không phải là đối tượng của {W}",
}

ITEMS = {"acc": {}, "nom": {}, "gen": {}}             # Pāli item -> Vietnamese noun phrase
for _case in ITEMS:
    for _t, _tv in TRI.items():
        for _p, _pv in PAIR.items():
            _noun = D.dukatika_noun(_pv, _tv)
            for _pf in G.pair_variants(_p, _case):    # 4-07 forms: «āsavañceva sāsavañca» / «… sāsavaṃ akusalañca»
                for _tf in G.tri_variants(_t, _case):
                    _k = f"{_pf} {_tf}"
                    assert ITEMS[_case].get(_k, _noun) == _noun, _k
                    ITEMS[_case][_k] = _noun
_KEYS = {c: sorted(ITEMS[c], key=len, reverse=True) for c in ITEMS}


def _items(text, case):
    rest, out = low(text.strip()), []
    while rest:
        for k in _KEYS[case]:
            if rest == k or rest.startswith(k + " "):
                out.append(ITEMS[case][k])
                rest = rest[len(k):].strip()
                break
        else:
            raise ValueError(f"unknown combined category ({case}): {rest!r} in {text!r}")
    return out


def comb_list(text, case):
    """'Sāsavaṃ abyākatañca anāsavaṃ abyākatañca' -> «hiện tượng vừa … vừa … và hiện tượng vừa … vừa …»"""
    return join_and(_items(text, case))


def dat_list(text):
    """members on one dhammassa (family B): «cho A và B» (= build_1-01B_vi; harmonise 2026-11-27)"""
    return B.CHO.format(o=join_and(_items(text, "gen")))


# ================================================================ headings
KUSALATTIKA = S.translate_heading_text("Kusalattikaṃ")      # «Bộ ba về thiện»
DUKA_X = {   # coordinator pair-heading rule (= 4-17 DUKA_X): «là N» member bare, others «những gì <member>»
    "Āsava": W,
    "Sāsava": "những gì " + PAIR["sāsava{E}"],
    "Āsavasampayutta": "những gì " + PAIR["āsavasampayutta{E}"],
    "Āsavasāsava": "những gì " + PAIR["āsava{E} ceva sāsava{E} ca"],
    "Āsavaāsavasampayutta": "những gì " + PAIR["āsava{E} ceva āsavasampayutta{E} ca"],
    "Āsavavippayuttasāsava": "những gì " + PAIR["āsavavippayutta{E} sāsava{E}"],
}


def dukatika_head(d):
    return D.DUKATIKA_HEAD.format(d=S.DUKA_NAME.format(x=DUKA_X[d]), t=low(KUSALATTIKA))


HEAD_05 = {
    "Paccanīyuddhāro": B.PACCANIYUDDHARA,             # family B «Phần trích xuất cho chiều nghịch» (= 4-02 / 4-03)
}
# «Hetu-ārammaṇapaccayā» comes from family A's heading table via 4-10: «Điều kiện gốc rễ và điều kiện đối tượng»
assert D.heading("Hetu-ārammaṇapaccayā") == cap(join_and(S._cond_noun(x + "paccayo") for x in ("hetu", "ārammaṇa")))


def heading(text):
    if text.startswith("*") and text.endswith("*"):
        return "*" + heading(text[1:-1]) + "*"
    m = re.fullmatch(r"(?P<num>\d+-\d+\. )(?P<t>.+)", text)            # «14-1. …», «1-7. …»: digits stay
    if m:
        return m["num"] + heading(m["t"])
    if text in HEAD_05:
        return HEAD_05[text]
    m = re.fullmatch(r"(?P<d>\S+?)duka-kusalattikaṃ", text)
    if m and m["d"] in DUKA_X:
        return dukatika_head(m["d"])
    return D.heading(text)


ASAVA_G = S.translate_heading_text("Āsavagocchakaṃ")        # «Nhóm về ô nhiễm» (pi-1; = 3-03)
CLOSE_X = {f"{_d}dukakusalattikaṃ niṭṭhitaṃ.": D.CLOSE.format(x=dukatika_head(_d)) for _d in DUKA_X}
CLOSE_X["Āsavagocchakaṃ niṭṭhitaṃ."] = D.CLOSE.format(x=ASAVA_G)  # = 3-03 / 3-06 «Nhóm về X đã hoàn tất.»

# ================================================================ notes (extend 4-10's clause table at run time)
VITTH = D.VITTHARETABBA                                # «nên được trình bày chi tiết»
PACCAYAV = low(S.SECTION["Paccayavāro"])
VARA5 = [low(S.SECTION[x]) for x in ("Sahajātavāro", "Paccayavāro", "Nissayavāro", "Saṃsaṭṭhavāro",
                                     "Sampayuttavāro")]
BOTH_SAMP = D.BOTH_VARA.format(b=D.SAMPAY)             # «cả mục về sự cùng sinh… lẫn mục về sự gắn liền» (4-07)
BOTH_PANHA = D.BOTH_VARA.format(b=D.PANHAV)            # «cả mục về sự cùng sinh… lẫn mục hỏi đáp» (4-07)
SAMP_IN = f"cả trong {D.SAHAJATA}… lẫn trong {D.SAMPAY}"   # Sahajātavārepi… sampayuttavārepi (= 4-08 SAMP_IN)
SAHA_ADHI = B.LABELS["sahajātādhipati"]               # family B «chủ đạo theo sự cùng sinh»
NEW_CLAUSE = {
    # «…vāropi sabbattha vitthāretabbo» (singular) = 4-07's «… pañhāvāropi sabbattha vitthāretabbā»
    "sahajātavāropi…pe… sampayuttavāropi sabbattha vitthāretabbo": f"{BOTH_SAMP}, ở mọi chỗ đều {VITTH}",
    "sahajātavāropi…pe… pañhāvāropi vitthāretabbo": f"{BOTH_PANHA} đều {VITTH}",          # = 4-07 «…vitthāretabbā»
    "majjhe tiṇṇaṃ sahajātādhipati labbhati": f"trong ba trường hợp ở giữa có thể có {SAHA_ADHI}",
    "sahajātavārepi paccayavārepi…pe… pañhāvārepi sabbattha ekaṃ":
        f"cả trong {D.SAHAJATA}, trong {PACCAYAV}… lẫn trong {D.PANHAV}, {A.SABBATTHA_EKAM}",
    # the five vāras in full without «paṭiccavārasadisā»: «… mục về sự hòa lẫn và mục về sự gắn liền …»
    "sahajātavāropi paccayavāropi nissayavāropi saṃsaṭṭhavāropi sampayuttavāropi vitthāretabbā":
        f"cả {join_and(VARA5)} đều {VITTH}",
}
for _n in ("ekaṃ", "dve", "pañca", "nava"):                   # = 4-08 «(Sahajātavārepi… sampayuttavārepi sabbattha nava.)»
    for _e in ("…pe…", "…"):
        NEW_CLAUSE[f"sahajātavārepi{_e} sampayuttavārepi sabbattha {_n}"] = \
            f"{SAMP_IN}, ở mọi chỗ đều có {S.NUMW[_n]}"
for _k, _v in NEW_CLAUSE.items():
    assert _k not in D.CLAUSE or D.CLAUSE[_k] == _v, _k
D.CLAUSE.update(NEW_CLAUSE)
for _k in ("anulomaṃ", "paccanīyaṃ"):                 # mode words (4-02 / C MODE)
    assert D.CLAUSE[_k] == low(C.MODE[_k]), _k

# ================================================================ body sentences
SLIPS = [("sāsavoca", "sāsavo ca")]                   # ^7-39-36 «sāsavoca» (spacing, as meant)
PANHA_RE = re.compile(r"(?P<s>.+?) (?:dhammo|dhammā) (?P<o>.+?) dhammassa (?P<k>\S+)paccayena paccayo"
                      r"(?P<chain>(?:… \S+paccayena paccayo)*)")      # = 4-03 PANHA_RE (no distribution here)
CHAIN_ITEM = re.compile(r"… (?P<k>\S+)paccayena paccayo")
SINH_END = re.compile(r"(?:sinh khởi|sinh ra|sinh)$")   # comma rule (5-03 / 4-18): no «sinh sinh»


def gives(k):
    return B.VERB_GIVES.format(x=S.COND[low(k)])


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
        b = comb_list(m["b"], "nom")
        if SINH_END.search(b):
            b += ","
        out = S.FRAME.format(a=comb_list(m["a"], "acc"), b=b, c=A.cond_chain(m["c"]))
    else:
        m = PANHA_RE.fullmatch(core)
        if not m:
            raise ValueError(f"unmatched sentence: {s!r}")
        # family B: «S làm điều kiện bằng điều kiện X cho O» / «… cho O1 và O2»; a chain of further
        # conditions «… làm điều kiện bằng điều kiện Y…» (= 4-03 / 3-01)
        out = cap(f"{comb_list(m['s'], 'nom')} {gives(m['k'])} {dat_list(m['o'])}")
        for c in CHAIN_ITEM.finditer(m["chain"]):
            out += "… " + gives(c["k"])
    return out + count + tail + ("." if dot else "")


def body_line(t):
    return " ".join(body_sentence(x) for x in A.split_sents(t.strip()))


# ================================================================ count lines
def count_line_run(text):
    """4-10's count line, plus a run of two conditions without a count before …pe… («nakamme navipāke…pe…
    namagge ekaṃ»): «trường hợp X và Y…», the run form of «trường hợp X, Y và Z có N» without its count."""
    try:
        return D.translate_count_line(text)
    except ValueError as e:
        if "condition run without a count" not in str(e):
            raise
    run_w = []
    for m in re.finditer(r"(?P<run>(?:[^\s,…]+ )+[^\s,…]+)…pe…", text):
        words = m["run"].split()
        j = len(words)
        while j and A._loc(words[j - 1]):
            j -= 1
        if len(words) - j > 1:
            run_w = words[j:]
            break
    assert len(run_w) > 1, text
    names = []
    for w in run_w:
        k, neg = A._loc(w)
        names.append(S.count_loc(k, "ekaṃ", neg).rsplit(" có ", 1)[0][len("trường hợp "):])
    # translate with the run collapsed to its first word, then put the joined run in its place
    v = D.translate_count_line(text.replace(" ".join(run_w) + "…pe…", run_w[0] + "…pe…", 1))
    one = f"trường hợp {names[0]}…"
    assert v.count(one) == 1 or cap(one) in v, (text, v)
    full = f"trường hợp {join_and(names)}…"
    if one in v:
        return v.replace(one, full, 1)
    return v.replace(cap(one), cap(full), 1)


COUNT_LINES = []                                      # (pali, vietnamese) for the family-B comparison
RUN_LINES = []


def text_line(t):
    t = A.normalize(t)
    t = re.sub(r"(?<=\S) +(…)", r"\1", t)            # «dve …pe…»: no space before «…» (= 4-02)
    for a, b in SLIPS:
        t = t.replace(a, b)
    if t in CLOSE_X:
        return CLOSE_X[t]
    if "dhammaṃ paṭicca" in t or "paccayena paccayo" in t:
        return body_line(t)
    try:
        v = D.translate_count_line(t)
    except ValueError:
        v = count_line_run(t)
        RUN_LINES.append((t, v))
    COUNT_LINES.append((t, v))
    return v


def translate_line(line):
    m = S.LINE_RE.match(line)
    h, t, sid = m["h"] or "", m["t"], m["id"] or ""
    if h:
        return h + heading(t) + sid
    return text_line(t) + sid


def build(debug=False):
    COUNT_LINES.clear()
    RUN_LINES.clear()
    lines = S.read_pali(CH).splitlines()
    out, errs = [], []
    for i, x in enumerate(lines, 1):
        if not x.strip():
            out.append("")
            continue
        try:
            out.append(translate_line(x))
        except (ValueError, KeyError, IndexError, TypeError, AttributeError, AssertionError) as e:
            if not debug:
                raise
            errs.append((i, f"{type(e).__name__}: {str(e)[:250]}"))
            out.append("ERR")
    text = "\n".join(out).rstrip("\n") + "\n"
    return lines, unicodedata.normalize("NFC", re.sub(r"\n{3,}", "\n\n", text)), errs


# ================================================================ cross-book asserts (single named files only)
PI1_MATIKA = S.RAILS_DIR[1] / "1-matika.md"           # pi-1 matrix (^1-M1-1, ^1-M2-14 … ^1-M2-19)
CROSS_BOOK = [f"Các hiện tượng {PAIR[k]}." for k in PAIR if not k.startswith("āsavavippayutta{E} ")] + [
    f"Các hiện tượng {v}." for v in TRI.values()] + ["Nhóm về ô nhiễm"]
# strings shared with finished pi-7 files (identical Pāli = identical Vietnamese); the āsavavippayutta members
# (pi-1 ^1-1116 / ^1-1476) are checked against the finished 3-03 / 4-17 files that took them from pi-1
PI7 = [
    ("3-03-asavagocchaka.md", PAIR["āsavavippayutta{E} sāsava{E}"]),
    ("3-03-asavagocchaka.md", PAIR["āsavavippayutta{E} anāsava{E}"]),
    ("4-17-tikaduka-asavaduka.md", PAIR["āsavavippayutta{E} sāsava{E}"]),
    ("4-17-tikaduka-asavaduka.md", PAIR["āsavavippayutta{E} anāsava{E}"]),
    ("3-03-asavagocchaka.md", D.CLOSE.format(x=ASAVA_G)),
    ("3-03-asavagocchaka.md", join_and(VARA5)),
    ("4-17-tikaduka-asavaduka.md", "Bộ ba về thiện với " + low(S.DUKA_NAME.format(x=DUKA_X["Āsavavippayuttasāsava"]))),
    ("4-07-dukatika-ganthaduka.md", f"({cap(BOTH_PANHA)} đều {VITTH}.)"),
    ("4-08-dukatika-nivaranaduka.md", f"({cap(SAMP_IN)}, ở mọi chỗ đều có {S.NUMW['nava']}.)"),
    ("3-01-hetugocchaka.md", f"… {gives('sahajāta')}… {gives('upanissaya')}."),   # pañhā chain (= 4-03)
]


def check_cross_book():
    text = PI1_MATIKA.read_text(encoding="utf-8")
    missing = [s for s in CROSS_BOOK if s not in text]
    for s in missing:
        print(f"CROSS-BOOK MISSING in pi-1 1-matika.md: {s}")
    assert not missing, f"{len(missing)} cross-book strings not found"
    miss7 = [(f, s) for f, s in PI7 if s not in (S.OUT_DIR / f).read_text(encoding="utf-8")]
    for f, s in miss7:
        print(f"PI-7 MISSING in {f}: {s}")
    assert not miss7, f"{len(miss7)} pi-7 shared strings not found"
    print(f"4-05 cross-book asserts: {len(CROSS_BOOK)} pi-1 strings, {len(PI7)} pi-7 strings found")


def check_family_b():
    """count lines: where family B's count_line can parse the line (no run of conditions / notes), it must agree."""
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
    print(f"family-B count lines: {same} identical, {len(COUNT_LINES) - same - len(diffs)} not parsable by B")
    return diffs


MODELS = ("4-07-dukatika-ganthaduka.md", "4-08-dukatika-nivaranaduka.md", "4-09-dukatika-paramasaduka.md",
          "4-11-dukatika-upadanaduka.md", "4-12-dukatika-kilesaduka.md", "4-02-dukatika-hetuduka.md",
          "4-03-dukatika-sahetukaduka.md", "4-10-dukatika-sarammanaduka.md", "3-03-asavagocchaka.md")


def check_model(pali, out_lines):
    """identical Pāli lines (IDs aside) in finished chapters must have identical Vietnamese (= 4-03 check_model)"""
    strip = lambda x: S.ID_TAIL.sub("", x)            # noqa: E731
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
        print(f"MODEL DIFF line {i} ({n}):\n  model: {a}\n  4-05:  {b}")
    print(f"lines identical in Pāli with finished chapters: {same}; Vietnamese differs: {len(diff)}")
    return diff


def main():
    debug = "--debug" in sys.argv
    pali, text, errs = build(debug)
    if debug:
        for i, e in errs:
            print(i, e)
        print(len(errs), "errors")
        for p, v in RUN_LINES:
            print("RUN", p, "\n   ->", v)
        return
    check_cross_book()
    assert D.dukatika_noun(PAIR["āsava{E}"], TRI["akusala"]) == "hiện tượng vừa là ô nhiễm vừa bất thiện"
    out_lines = text.splitlines()
    assert len(out_lines) == len(pali)
    assert all(bool(a.strip()) == bool(b.strip()) for a, b in zip(pali, out_lines))
    fb = check_family_b()
    diff = check_model(pali, out_lines)
    probs = S.check_lines(pali, text, CH)
    for p, v in zip([x for x in pali if x.strip()], [x for x in out_lines if x.strip()]):
        if p.count("…pe…") + p.replace("…pe…", "").count("…") != v.count("…"):
            probs.append(f"ellipsis count differs: {v[:90]!r}")
        if p.count("(") != v.count("(") or p.count(")") != v.count(")"):
            probs.append(f"bracket count differs: {v[:90]!r}")
        if re.search(r"\bsinh sinh|sinh khởi sinh khởi|\blà là\b|hòa lẫn lẫn", v):
            probs.append(f"doubled word: {v[:90]!r}")
    for p in probs:
        print("PROBLEM", p)
    print(f"{len(probs)} problems, {len(diff)} model differences, {len(fb)} family-B differences")
    if probs or diff or fb:
        sys.exit(1)
    S._write(S.OUT_DIR / CH, text)
    segs = len(re.findall(r"\^[0-9A-Za-z-]+\s*$", text, flags=re.M))
    print(f"wrote {CH}: {len(out_lines)} lines, {segs} segments; line checks OK")


if __name__ == "__main__":
    main()
