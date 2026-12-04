# -*- coding: utf-8 -*-
"""pi-7 Vietnamese zero-shot builder for 4-03-dukatika-sahetukaduka.md (the hetu-cluster pairs 2 … 6 of the matrix
with the Kusalattika: Sahetuka-, Hetusampayutta-, Hetusahetuka-, Hetuhetusampayutta-, Nahetusahetukaduka; closes
with Hetugocchakaṃ niṭṭhitaṃ).

Imports build_sample_vi (S), family A (build_1-01A_vi), family B (build_1-01B_vi: pañhā frame «A làm điều kiện bằng
điều kiện X cho B», labels ārammaṇādhipati / sahajātādhipati, count lines compared at build time), family C
(build_1-01C_vi, checked only), the Dukatika setter (build_4-10_vi: «hiện tượng vừa <pair member> vừa <triplet
member>», headings, notes and count lines) and 4-07 (the gocchaka Dukatika chapter; importing it extends 4-10's clause
table at run time). Their tables are extended at run time only; nothing in their files changes.
Pair members = pi-1 wording (matrix ^1-M2-2 … ^1-M2-5 after «Các hiện tượng »; the nahetu pairs from pi-1 ^1-1087 /
^1-1088, where the matrix ^1-M2-6 has a sentence form) = the wording of 3-01 (MEM) and 5-04.
Pañhā chains «…ārammaṇapaccayena paccayo… sahajātapaccayena paccayo…» = 3-01's form («… cho O… làm điều kiện bằng
điều kiện cùng sinh…»).

Importing this module writes nothing; run
    python -I -X utf8 -B build_4-03_vi.py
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
G = importlib.import_module("build_4-07_vi")          # gocchaka Dukatika (extends D.CLAUSE on import)
CH = "4-03-dukatika-sahetukaduka.md"
cap, low, join_and = S.cap, S.low, S.join_and

# ================================================================ categories
TRI = dict(S.CAT)                                     # kusala / akusala / abyākata (pi-1 ^1-M1-1)
H = "gốc rễ"                                          # hetu (pi-1 / core)
PAIR = {   # key -> pi-1 wording after «Các hiện tượng » (= 3-01 MEM)
    "sahetuka": f"có {H}", "ahetuka": f"không có {H}",                                   # ^1-M2-2
    "hetusampayutta": f"gắn liền với {H}", "hetuvippayutta": f"không gắn liền với {H}",   # ^1-M2-3
    "hs": f"vừa là {H} vừa có {H}", "sn": f"có {H} nhưng không phải là {H}",              # ^1-M2-4
    "hh": f"vừa là {H} vừa gắn liền với {H}", "hn": f"gắn liền với {H} nhưng không phải là {H}",   # ^1-M2-5
    "ns": f"không phải là {H} nhưng có {H}",                                              # pi-1 ^1-1087 (^1-M2-6)
    "na": f"không phải là {H} và không có {H}",                                           # pi-1 ^1-1088
}
# Pāli forms of each pair member: (accusative, nominative, genitive)
PAIR_F = {
    "sahetuka": ("sahetukaṃ", "sahetuko", "sahetukassa"),
    "ahetuka": ("ahetukaṃ", "ahetuko", "ahetukassa"),
    "hetusampayutta": ("hetusampayuttaṃ", "hetusampayutto", "hetusampayuttassa"),
    "hetuvippayutta": ("hetuvippayuttaṃ", "hetuvippayutto", "hetuvippayuttassa"),
    "hs": ("hetuñceva sahetukañca", "hetu ceva sahetuko ca", "hetussa ceva sahetukassa ca"),
    "sn": ("sahetukañceva na ca hetuṃ", "sahetuko ceva na ca hetu", "sahetukassa ceva na ca hetussa"),
    "hh": ("hetuñceva hetusampayuttañca", "hetu ceva hetusampayutto ca", "hetussa ceva hetusampayuttassa ca"),
    "hn": ("hetusampayuttañceva na ca hetuṃ", "hetusampayutto ceva na ca hetu",
           "hetusampayuttassa ceva na ca hetussa"),
    "ns": ("nahetuṃ sahetukaṃ", "nahetu sahetuko", "nahetussa sahetukassa"),
    "na": ("nahetuṃ ahetukaṃ", "nahetu ahetuko", "nahetussa ahetukassa"),
}

ITEMS = {"acc": {}, "nom": {}, "gen": {}}             # Pāli item -> Vietnamese noun phrase
for _t, _tv in TRI.items():
    for _p, _pv in PAIR.items():
        _noun = D.dukatika_noun(_pv, _tv)
        for _case, _pf in zip(("acc", "nom", "gen"), PAIR_F[_p]):
            for _tf in G.tri_variants(_t, _case):     # kusalaṃ / kusalañca, kusalo / kusalo ca, kusalassa
                ITEMS[_case].setdefault(f"{_pf} {_tf}", _noun)


def comb_list(text, case):
    """'Sahetukaṃ akusalañca ahetukaṃ akusalañca' -> «hiện tượng vừa … vừa … và hiện tượng vừa … vừa …»"""
    rest, out = re.sub(r"\bnaca ", "na ca ", low(text.strip())), []   # family A normalize joins «na ca»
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
DUKA_X = {   # coordinator pair-heading rule (= 3-01 DUKA_X): «những gì <member>»
    "Sahetuka": "những gì " + PAIR["sahetuka"], "Hetusampayutta": "những gì " + PAIR["hetusampayutta"],
    "Hetusahetuka": "những gì " + PAIR["hs"], "Hetuhetusampayutta": "những gì " + PAIR["hh"],
    "Nahetusahetuka": "những gì " + PAIR["ns"],
}


def dukatika_head(d):
    return D.DUKATIKA_HEAD.format(d=S.DUKA_NAME.format(x=DUKA_X[d]), t=low(KUSALATTIKA))


HEAD_03 = {
    # «Kusalākusalapadaṃ» (one heading for the kusala and akusala lines of 6-1): «Thuật ngữ thiện và bất thiện»
    "Kusalākusalapadaṃ": S.PADA.format(x=join_and([TRI["kusala"], TRI["akusala"]])),
    # «Hetu-ārammaṇapaccayādi» (= 4-10 / 4-16 «Hetuārammaṇapaccayādi»)
    "Hetu-ārammaṇapaccayādi": S.ADI.format(x=cap(S.cond_name("hetu")) + ", " + S.cond_name("ārammaṇa")),
    "Paccanīyuddhāro": B.PACCANIYUDDHARA,             # family B «Phần trích xuất cho chiều nghịch»
}


def heading(text):
    if text.startswith("*") and text.endswith("*"):
        return "*" + heading(text[1:-1]) + "*"
    m = re.fullmatch(r"(?P<num>\d+-\d+\. )(?P<t>.+)", text)            # «2-1. …», «1-6. …»: digits stay
    if m:
        return m["num"] + heading(m["t"])
    if text in HEAD_03:
        return HEAD_03[text]
    m = re.fullmatch(r"(?P<x>\S+)paccayādi", text)       # «Hetupaccayādi» (1-02 Xpaccayādi «Điều kiện X và các mục khác»)
    if m and low(m["x"]) in S.COND:
        return S.ADI.format(x=cap(S.cond_name(low(m["x"]))))
    m = re.fullmatch(r"(?P<d>\S+?)duka-kusalattikaṃ", text)
    if m and m["d"] in DUKA_X:
        return dukatika_head(m["d"])
    return D.heading(text)


CLOSE_X = {f"{_d}dukakusalattikaṃ niṭṭhitaṃ.": D.CLOSE.format(x=dukatika_head(_d)) for _d in DUKA_X}
CLOSE_X["Hetugocchakaṃ niṭṭhitaṃ."] = D.CLOSE.format(x=S.translate_heading_text("Hetugocchakaṃ"))   # = 3-01

# ================================================================ notes (extend 4-10's clause table at run time)
PATICCAV = low(S.SECTION["Paṭiccavāro"])               # «mục về sự tùy thuộc»
VARA5 = [low(S.SECTION[x]) for x in ("Sahajātavāro", "Paccayavāro", "Nissayavāro", "Saṃsaṭṭhavāro",
                                     "Sampayuttavāro")]
VARA5_SAME_V = f"cả {join_and(VARA5)} đều {D.VITTHARETABBA} giống như {PATICCAV}"   # «…, mục về sự hòa lẫn và mục …»
PANHA_TOO = f"trong {D.PANHAV} cũng vậy"               # pañhāvārepi (one vāra + pi)
HETU_NATTHI = f"không có {S.cond_name('hetu')}"         # hetupaccayo natthi (= 3-03 «vipākaṃ natthi»)
NEW_CLAUSE = {
    "sahajātavāropi paccayavāropi nissayavāropi saṃsaṭṭhavāropi sampayuttavāropi paṭiccavārasadisā vitthāretabbā":
        VARA5_SAME_V,
    # ^7-37-66: «saṃsaṭṭhavāro» without «pi» in the list; the same list, the same Vietnamese
    "sahajātavāropi paccayavāropi nissayavāropi saṃsaṭṭhavāro sampayuttavāropi paṭiccavārasadisā vitthāretabbā":
        VARA5_SAME_V,
    "pañhāvārepi sabbattha ekaṃ": f"{PANHA_TOO}, {A.SABBATTHA_EKAM}",
    "hetupaccayo natthi": HETU_NATTHI,
    "pañhāvārepi imesaṃ tiṇṇannaṃ hetupaccayo natthi": f"{PANHA_TOO}, ba trường hợp này {HETU_NATTHI}",
}
for _k, _v in NEW_CLAUSE.items():
    assert _k not in D.CLAUSE or D.CLAUSE[_k] == _v, _k
D.CLAUSE.update(NEW_CLAUSE)

# ================================================================ body sentences
PANHA_RE = re.compile(r"(?P<s>.+?) (?:dhammo|dhammā) (?P<o>.+?) dhammassa (?P<k>\S+)paccayena paccayo"
                      r"(?P<chain>(?:… \S+paccayena paccayo)*)(?: – (?P<d>.+))?")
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
    if m and m["n"] in S.NUMW:                        # «…paccayā… tīṇi» / «…paccayo… dve»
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
        # family B: «S làm điều kiện bằng điều kiện X cho O» (one dative here); a chain of further conditions
        # «… làm điều kiện bằng điều kiện Y…» as 3-01
        out = cap(f"{comb_list(m['s'], 'nom')} {gives(m['k'])} {B.CHO.format(o=comb_list(m['o'], 'gen'))}")
        for c in CHAIN_ITEM.finditer(m["chain"]):
            out += "… " + gives(c["k"])
        if m["d"]:                                    # «– ārammaṇādhipati, sahajātādhipati» (family B labels)
            out += " – " + ", ".join(B.LABELS[x] for x in m["d"].split(", "))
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
CROSS_BOOK = [(f"Các hiện tượng {PAIR[k]}.", 1) for k in ("sahetuka", "ahetuka", "hetusampayutta", "hetuvippayutta",
                                                          "hs", "sn", "hh", "hn")] + [
    (f"những hiện tượng này {PAIR['ns']}", 1),        # ^1-1087
    (f"những hiện tượng này {PAIR['na']}", 1),        # ^1-1088
    ("Nhóm về gốc rễ", 1),
]
# strings shared with finished pi-7 files (identical Pāli = identical Vietnamese)
PI7 = [("3-01-hetugocchaka.md", S.DUKA_NAME.format(x=x)) for x in DUKA_X.values()] + [
    ("3-01-hetugocchaka.md", f"Hiện tượng {PAIR['ns']} làm điều kiện bằng điều kiện đối tượng"),
    ("3-01-hetugocchaka.md", f"cho hiện tượng {PAIR['hs']}… {gives('sahajāta')}… {gives('upanissaya')}. (1)"),
    ("3-01-hetugocchaka.md", D.CLOSE.format(x=S.translate_heading_text("Hetugocchakaṃ"))),
    ("3-03-asavagocchaka.md", join_and(VARA5)),
    ("4-07-dukatika-ganthaduka.md", f"({cap(G.SAME_PATICCA_V)}.)"),
    ("4-07-dukatika-ganthaduka.md", "(" + cap(D.CLAUSE[
        "yathā kusalattike pañhāvārassa anulomampi paccanīyampi anulomapaccanīyampi paccanīyānulomampi gaṇitaṃ, "
        "evaṃ gaṇetabbaṃ"]) + ".)"),
    ("3-01-hetugocchaka.md", f"– {B.LABELS['ārammaṇādhipati']}, {B.LABELS['sahajātādhipati']}."),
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
    print(f"4-03 cross-book asserts: {len(CROSS_BOOK)} pi-1 strings, {len(PI7)} pi-7 strings found")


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


MODELS = ("4-02-dukatika-hetuduka.md", "4-07-dukatika-ganthaduka.md", "4-08-dukatika-nivaranaduka.md",
          "4-09-dukatika-paramasaduka.md", "4-11-dukatika-upadanaduka.md", "4-12-dukatika-kilesaduka.md",
          "3-01-hetugocchaka.md")


def check_model(pali, out_lines):
    """identical Pāli lines (IDs aside) in finished chapters must have identical Vietnamese (= 3-03 check_model)"""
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
        print(f"MODEL DIFF line {i} ({n}):\n  model: {a}\n  4-03:  {b}")
    print(f"lines identical in Pāli with finished chapters: {same}; Vietnamese differs: {len(diff)}")
    return diff


def main():
    S.check_cross_book()
    A.check_cross_book()
    D.check_cross_book()
    G.check_cross_book()
    check_cross_book()
    assert S.GIVES.format(s="A", x="X", o=S._dat(["B"])) == f"A {B.VERB_GIVES.format(x='X')} {B.CHO.format(o='B')}"
    pali, text = build()
    check_family_b()
    out_lines = text.splitlines()
    diff = check_model(pali, out_lines)
    probs = S.check_lines(pali, text, CH)
    for p, v in zip([x for x in pali if x.strip()], [x for x in out_lines if x.strip()]):
        if p.count("…pe…") + p.replace("…pe…", "").count("…") != v.count("…"):
            probs.append(f"ellipsis count differs: {v[:70]!r}")
        if p.count("(") != v.count("(") or p.count(")") != v.count(")"):
            probs.append(f"bracket count differs: {v[:70]!r}")
        if re.search(r"\bsinh sinh|sinh khởi sinh khởi|\blà là\b|hòa lẫn lẫn", v):
            probs.append(f"doubled word: {v[:70]!r}")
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
