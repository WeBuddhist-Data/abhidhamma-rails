# -*- coding: utf-8 -*-
"""pi-7 Vietnamese zero-shot builder for 4-04-dukatika-sappaccayaduka.md (the Cūḷantaraduka pairs 7 … 13 of the
matrix with the Kusalattika: Sappaccaya-, Saṅkhata-, Sanidassana-, Sappaṭigha-, Rūpī-, Lokiya-,
Kenaciviññeyyaduka-kusalattikaṃ; closes with Cūḷantaradukaṃ niṭṭhitaṃ).

Modelled on build_4-03_vi (imported: its run-time additions to 4-10's clause table are reused). Imports
build_sample_vi (S), family A (build_1-01A_vi), family B (build_1-01B_vi: pañhā frame «A làm điều kiện bằng điều kiện
X cho B», labels, count lines compared at build time), family C (build_1-01C_vi, checked only), the Dukatika setter
(build_4-10_vi: «hiện tượng vừa <pair member> vừa <triplet member>», headings, notes, count lines), 4-07 (tri_variants)
and 4-16 (the pair members and pair-heading words of these seven pairs, = 3-02 MEM). Their tables are extended at
run time only; nothing in their files changes.
Pair members = pi-1 matrix ^1-M2-7 … ^1-M2-13 after «Các hiện tượng » (kenaci viññeyya as a predicate, = 4-16 / 3-02);
Lokiyadukaṃ = pi-2 «Bộ đôi về thế gian». Two members joined by ca on one dhammassa: «cho A và B» (= build_1-01B_vi; harmonise 2026-11-27).

Importing this module writes nothing; run
    python -I -X utf8 -B build_4-04_vi.py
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
C = importlib.import_module("build_1-01C_vi")
G = importlib.import_module("build_4-07_vi")          # tri_variants (extends D.CLAUSE on import)
M = importlib.import_module("build_4-03_vi")          # closest model (extends D.CLAUSE on import)
T = importlib.import_module("build_4-16_vi")          # pair members / pair-heading words of the seven pairs
CH = "4-04-dukatika-sappaccayaduka.md"
cap, low, join_and = S.cap, S.low, S.join_and

# ================================================================ categories
TRI = dict(S.CAT)                                     # kusala / akusala / abyākata (pi-1 ^1-M1-1)
PAIR = {   # key -> pi-1 wording after «Các hiện tượng » (= 4-16 PAIR = 3-02 MEM)
    "sappaccaya": T.PAIR["sappaccaya"], "appaccaya": T.PAIR["appaccaya"],
    "saṅkhata": T.PAIR["saṅkhata"], "asaṅkhata": T.PAIR["asaṅkhata"],
    "sanidassana": T.PAIR["sanidassana"], "anidassana": T.PAIR["anidassana"],
    "sappaṭigha": T.PAIR["sappaṭigha"], "appaṭigha": T.PAIR["appaṭigha"],
    "rūpī": T.PAIR["rūpī"], "arūpī": T.PAIR["arūpī"],
    "lokiya": T.PAIR["lokiya"], "lokuttara": T.PAIR["lokuttara"],
    "kenaci viññeyya": T.PAIR["kenaci viññeyya"], "kenaci naviññeyya": T.PAIR["nakenaci viññeyya"],
}


def _pair_forms(key):
    """(accusative, nominative, genitive) of a pair member"""
    if key.endswith("ī"):                             # rūpī / arūpī
        st = key[:-1]
        return (st + "iṃ", key, st + "issa")
    st = key[:-1]
    return (st + "aṃ", st + "o", st + "assa")


ITEMS = {"acc": {}, "nom": {}, "gen": {}}             # Pāli item -> Vietnamese noun phrase
for _t, _tv in TRI.items():
    for _p, _pv in PAIR.items():
        _noun = D.dukatika_noun(_pv, _tv)
        for _case, _pf in zip(("acc", "nom", "gen"), _pair_forms(_p)):
            for _tf in G.tri_variants(_t, _case):     # kusalaṃ / kusalañca, kusalo / kusalo ca, kusalassa (ca)
                ITEMS[_case].setdefault(f"{_pf} {_tf}", _noun)


def comb_items(text, case):
    """'Rūpiṃ abyākatañca arūpiṃ abyākatañca' -> [«hiện tượng vừa … vừa …», «hiện tượng vừa … vừa …»]"""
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
    return out


def comb_list(text, case):
    return join_and(comb_items(text, case))


# ================================================================ headings
KUSALATTIKA = M.KUSALATTIKA                           # «Bộ ba về thiện»
DUKA_X = {   # «Bộ đôi về …» words of 4-16 (= 3-02 DUKA_HEAD; Lokiya = pi-2 «Bộ đôi về thế gian»)
    "Sappaccaya": T.DUKA_X["sappaccaya"], "Saṅkhata": T.DUKA_X["saṅkhata"],
    "Sanidassana": T.DUKA_X["sanidassana"], "Sappaṭigha": T.DUKA_X["sappaṭigha"], "Rūpī": T.DUKA_X["rūpī"],
    "Lokiya": T.DUKA_X["lokiya"], "Kenaciviññeyya": T.DUKA_X["kenaciviññeyya"],
}


def dukatika_head(d):
    return D.DUKATIKA_HEAD.format(d=S.DUKA_NAME.format(x=DUKA_X[d]), t=low(KUSALATTIKA))


HEAD_04 = {
    # «Hetu-ārammaṇapaccayā» (two conditions; = 4-10's «Hetu-ārammaṇa-adhipatipaccayā» rule)
    "Hetu-ārammaṇapaccayā": cap(join_and(S._cond_noun(x + "paccayo") for x in ("hetu", "ārammaṇa"))),
}


def heading(text):
    if text.startswith("*") and text.endswith("*"):
        return "*" + heading(text[1:-1]) + "*"
    m = re.fullmatch(r"(?P<num>\d+-\d+\. )(?P<t>.+)", text)            # «7-1. …», «1-7. …»: digits stay
    if m:
        return m["num"] + heading(m["t"])
    if text in HEAD_04:
        return HEAD_04[text]
    m = re.fullmatch(r"(?P<d>\S+?)duka-kusalattikaṃ", text)
    if m and m["d"] in DUKA_X:
        return dukatika_head(m["d"])
    return M.heading(text)


CLOSE_X = {f"{_d}dukakusalattikaṃ niṭṭhitaṃ.": D.CLOSE.format(x=dukatika_head(_d)) for _d in DUKA_X}
CLOSE_X["Cūḷantaradukaṃ niṭṭhitaṃ."] = D.CLOSE.format(x=S.ANTARADUKA["Cūḷantaradukaṃ"])   # = 3-02

# ================================================================ notes (extend 4-10's clause table at run time)
REF = D.REF_CAT                                       # «phần về những gì {p}» (4-10 / 3-02 REF)


def ref_comb(p, t):
    return REF.format(p=D.dukatika_pred(PAIR[p], TRI[t]))


NEW_CLAUSE = {
    "anulomaṃ": low(S.PACCAYA_MODE["Anulomaṃ"]),       # (saṃkhittaṃ, anulomaṃ) «chiều thuận» (family A)
    "paccanīyaṃ": low(S.PACCAYA_MODE["Paccanīyaṃ"]),   # (saṃkhittaṃ, paccanīyaṃ) «chiều nghịch»
    "sappaccayasadisaṃ vitthāretabbaṃ": f"{D.VITTHARETABBA} giống như {REF.format(p=PAIR['sappaccaya'])}",
    # = 4-02 «Ajjhattabahiddhā na labbhanti.» «Không thể có những gì …» (-pi list as 4-02's «Imamhi dukatike …»)
    "appaccayampi asaṅkhatampi sanidassanampi na labbhati":
        "không thể có " + join_and("những gì " + PAIR[k] for k in ("appaccaya", "asaṅkhata", "sanidassana")),
    "sahajātavāropi…pe… pañhāvāropi sabbattha sadisā": f"{G.BOTH_PANHA}, ở mọi chỗ đều giống nhau",
    "kenaci viññeyyaṃ akusalampi kenaci viññeyyaṃ abyākatampi kenaci viññeyyakusalasadisaṃ vitthāretabbaṃ":
        (f"cả {ref_comb('kenaci viññeyya', 'akusala')} lẫn {ref_comb('kenaci viññeyya', 'abyākata')} đều "
         f"{D.VITTHARETABBA} giống như {ref_comb('kenaci viññeyya', 'kusala')}"),
}
NEW_CLAUSE["appaccayampi asaṅkhatampi sanidassanampi nalabbhati"] = \
    NEW_CLAUSE["appaccayampi asaṅkhatampi sanidassanampi na labbhati"]   # family A normalize joins «na labbhati»
for _k, _v in NEW_CLAUSE.items():
    assert _k not in D.CLAUSE or D.CLAUSE[_k] == _v, _k
D.CLAUSE.update(NEW_CLAUSE)

# ================================================================ body sentences
PANHA_RE = M.PANHA_RE
CHAIN_ITEM = M.CHAIN_ITEM
SINH_END = M.SINH_END
gives = M.gives
assert B.CHO.format(o="X") == S._dat(["X"]).strip()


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
    if m and m["n"] in S.NUMW:                        # «…paccayā… nava» / «…paccayo… tīṇi»
        core, count = m["c"], "… " + D.CASES.format(n=S.NUMW[m["n"]])
    ell = ""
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
        # family B: «S làm điều kiện bằng điều kiện X cho O»; two members on one dhammassa «cho A và B» (= 1-01-B); a chain of
        # further conditions «… làm điều kiện bằng điều kiện Y…» (= 4-03 / 3-01)
        out = cap(f"{comb_list(m['s'], 'nom')} {gives(m['k'])}{S._dat([S.join_and(comb_items(m['o'], 'gen'))])}")
        for c in CHAIN_ITEM.finditer(m["chain"]):
            out += "… " + gives(c["k"])
        if m["d"]:                                    # «– ārammaṇūpanissayo, …, pakatūpanissayo…pe…»
            d = m["d"]
            if d.endswith("…pe…"):
                d, ell = d[:-len("…pe…")], "…"
            out += " – " + ", ".join(B.LABELS[x] for x in d.split(", ")) + ell
    if ell and dot and not count and not tail:        # «…pe….» -> «…» (family B; no «….»)
        dot = False
    return out + count + tail + ("." if dot else "")


def body_line(t):
    return " ".join(body_sentence(x) for x in A.split_sents(t.strip()))


COUNT_LINES = []                                      # (pali, vietnamese) for the family-B comparison


def text_line(t):
    t = A.normalize(t)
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
CROSS_BOOK = [(f"Các hiện tượng {PAIR[k]}.", 1) for k in PAIR if not k.startswith("kenaci")] + [
    ("Các hiện tượng mà một loại thức nào đó có thể nhận biết.", 1),
    ("Các hiện tượng mà một loại thức nào đó không thể nhận biết.", 1),
    (S.ANTARADUKA["Cūḷantaradukaṃ"], 1),
    (S.DUKA_NAME.format(x=DUKA_X["Lokiya"]), 2),       # pi-2 ^2-18-10-7-0
]
# strings shared with finished pi-7 files (identical Pāli = identical Vietnamese)
PI7 = [("3-02-culantaraduka.md", S.DUKA_NAME.format(x=x)) for x in DUKA_X.values()] + [
    ("3-02-culantaraduka.md", D.CLOSE.format(x=S.ANTARADUKA["Cūḷantaradukaṃ"])),
    ("4-16-tikaduka-sappaccayaduka.md", f"vừa thiện vừa {PAIR['kenaci viññeyya']}"),
    ("4-16-tikaduka-sappaccayaduka.md", f"vừa thiện vừa {PAIR['kenaci naviññeyya']}"),
    ("4-16-tikaduka-sappaccayaduka.md", f"vừa không xác định về mặt đạo đức vừa {PAIR['rūpī']}"),
    ("4-03-dukatika-sahetukaduka.md", f"({cap(M.VARA5_SAME_V)}.)"),
    ("3-01-hetugocchaka.md", f"– {B.LABELS['ārammaṇādhipati']}, {B.LABELS['sahajātādhipati']}."),
    ("4-07-dukatika-ganthaduka.md", "(" + cap(D.CLAUSE[
        "yathā kusalattike pañhāvārassa anulomampi paccanīyampi anulomapaccanīyampi paccanīyānulomampi gaṇitaṃ, "
        "evaṃ gaṇetabbaṃ"]) + ".)"),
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
    print(f"4-04 cross-book asserts: {len(CROSS_BOOK)} pi-1 / pi-2 strings, {len(PI7)} pi-7 strings found")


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
    assert not diffs, f"{len(diffs)} count lines differ from family B"
    print(f"family-B count lines: {same} identical, {len(COUNT_LINES) - same} not parsable by B (runs / notes)")


MODELS = ("4-02-dukatika-hetuduka.md", "4-03-dukatika-sahetukaduka.md","4-07-dukatika-ganthaduka.md", "4-08-dukatika-nivaranaduka.md",
          "4-09-dukatika-paramasaduka.md", "4-10-dukatika-sarammanaduka.md", "4-11-dukatika-upadanaduka.md",
          "4-12-dukatika-kilesaduka.md", "4-16-tikaduka-sappaccayaduka.md", "3-02-culantaraduka.md")


def check_model(pali, out_lines):
    """identical Pāli lines (IDs aside) in finished chapters must have identical Vietnamese (= 4-03 check_model)"""
    strip = lambda x: S.ID_TAIL.sub("", x)            # noqa: E731
    model = {}
    for name in MODELS:
        pv = S.OUT_DIR / name
        if not pv.exists():
            continue
        mp = (S.PALI_DIR / name).read_text(encoding="utf-8").split("\n")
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
        print(f"MODEL DIFF line {i} ({n}):\n  model: {a}\n  4-04:  {b}")
    print(f"lines identical in Pāli with finished chapters: {same}; Vietnamese differs: {len(diff)}")
    return diff


def main():
    S.check_cross_book()
    A.check_cross_book()
    D.check_cross_book()
    G.check_cross_book()
    M.check_cross_book()
    check_cross_book()
    assert S.GIVES.format(s="A", x="X", o=S._dat(["B"])) == f"A {B.VERB_GIVES.format(x='X')} {B.CHO.format(o='B')}"
    pali, text = build()
    check_family_b()
    out_lines = text.splitlines()
    diff = check_model(pali, out_lines)
    probs = S.check_lines(pali, text, CH)
    for p, v in zip([x for x in pali if x.strip()], [x for x in out_lines if x.strip()]):
        pe = p.count("…pe…")
        if pe + p.replace("…pe…", "").count("…") != v.count("…"):
            probs.append(f"ellipsis count differs: {v[:70]!r}")
        if p.count("(") != v.count("(") or p.count(")") != v.count(")"):
            probs.append(f"bracket count differs: {v[:70]!r}")
        if re.search(r"\bsinh sinh|sinh khởi sinh khởi|\blà là\b|hòa lẫn lẫn|…\.", v):
            probs.append(f"doubled word / «….»: {v[:70]!r}")
        if re.search(r"cho hiện tượng [^.]* và cho hiện tượng", v):    # one dhammassa: «cho A và B» (1-01-B)
            probs.append(f"two members on one dhammassa with «và cho»: {v[:70]!r}")
    for p in probs:
        print("PROBLEM", p)
    assert not probs, f"{len(probs)} problems"
    assert not diff, f"{len(diff)} model differences"
    assert len(out_lines) == len(pali)
    S._write(S.OUT_DIR / CH, text)
    segs = len(re.findall(r"\^[0-9A-Za-z-]+\s*$", text, flags=re.M))
    print(f"wrote {CH}: {len(out_lines)} lines, {segs} segments; line checks OK")


if __name__ == "__main__":
    main()
