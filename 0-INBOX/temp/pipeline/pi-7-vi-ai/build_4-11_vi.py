# -*- coding: utf-8 -*-
"""pi-7 Vietnamese zero-shot builder for 4-11-dukatika-upadanaduka.md (the upādāna pairs 69 … 74 of the matrix with
the Kusalattika).

Imports build_sample_vi (S), family A (build_1-01A_vi), family B (build_1-01B_vi: pañhā frame «A làm điều kiện bằng
điều kiện X cho B», labels such as sahajātādhipati «chủ đạo theo sự cùng sinh»), family C (build_1-01C_vi, checked
only), the Dukatika setter (build_4-10_vi: «hiện tượng vừa <pair member> vừa <triplet member>», headings, notes and
count lines) and 4-07 (the gocchaka Dukatika chapter: same frames for the gantha pairs; importing it extends 4-10's
clause table at run time). Their tables are extended at run time only; nothing in their files changes.
Pair members = pi-1 wording (matrix ^1-M2-69 … ^1-M2-73 after «Các hiện tượng »; the upādānavippayutta pairs from
pi-1 ^1-1233 / ^1-1234, where the matrix ^1-M2-74 has a sentence form), as 4-07 / 4-17 / 4-18 do.

Importing this module writes nothing; run
    python -I -X utf8 -B build_4-11_vi.py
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
CH = "4-11-dukatika-upadanaduka.md"
cap, low, join_and = S.cap, S.low, S.join_and

# ================================================================ categories
TRI = dict(S.CAT)                                     # kusala / akusala / abyākata (pi-1 ^1-M1-1)
UP = "sự bám víu"                                     # upādāna (pi-1 / core)
PAIR = {   # pi-1, after «Các hiện tượng »; {E} marks the case ending of an a-stem
    "upādāna{E}": f"là {UP}",                                                     # ^1-M2-69 (a)
    "noupādāna{E}": f"không phải là {UP}",                                        # ^1-M2-69 (b)
    "upādāniya{E}": f"là đối tượng của {UP}",                                     # ^1-M2-70 (a)
    "anupādāniya{E}": f"không phải là đối tượng của {UP}",                        # ^1-M2-70 (b)
    "upādānasampayutta{E}": f"gắn liền với {UP}",                                 # ^1-M2-71 (a)
    "upādānavippayutta{E}": f"không gắn liền với {UP}",                           # ^1-M2-71 (b)
    "upādāna{E} ceva upādāniya{E} ca": f"vừa là {UP} vừa là đối tượng của {UP}",                  # ^1-M2-72 (a)
    "upādāniya{E} ceva no ca upādāna{E}": f"là đối tượng của {UP} nhưng không phải là {UP}",        # ^1-M2-72 (b)
    "upādāna{E} ceva upādānasampayutta{E} ca": f"vừa là {UP} vừa gắn liền với {UP}",               # ^1-M2-73 (a)
    "upādānasampayutta{E} ceva no ca upādāna{E}": f"gắn liền với {UP} nhưng không phải là {UP}",   # ^1-M2-73 (b)
    # ^1-M2-74 is a sentence in the matrix; the member wording is pi-1 ^1-1233 / ^1-1234:
    "upādānavippayutta{E} upādāniya{E}": f"không gắn liền với {UP} nhưng là đối tượng của {UP}",
    "upādānavippayutta{E} anupādāniya{E}": f"không gắn liền với {UP} và không phải là đối tượng của {UP}",
}

ITEMS = {"acc": {}, "nom": {}, "gen": {}}             # Pāli item -> Vietnamese noun phrase
for _case in ITEMS:
    for _t, _tv in TRI.items():
        for _p, _pv in PAIR.items():
            _noun = D.dukatika_noun(_pv, _tv)
            for _pf in G.pair_variants(_p, _case):
                for _tf in G.tri_variants(_t, _case):
                    ITEMS[_case].setdefault(f"{_pf} {_tf}", _noun)


def comb_list(text, case):
    """'Upādānaṃ akusalañca noupādānaṃ akusalañca' -> «hiện tượng vừa … vừa … và hiện tượng vừa … vừa …»"""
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


def pair_noun(key):
    """pair member alone (notes): «hiện tượng không phải là sự bám víu» (= 4-10 pair_noun)"""
    return D.COMBINED_NOUN.format(a=PAIR[key])


# ================================================================ headings
KUSALATTIKA = S.translate_heading_text("Kusalattikaṃ")      # «Bộ ba về thiện»
DUKA_X = {   # coordinator pair-heading rule: a «là N» member bare (upādāna «sự bám víu»), other pairs «những gì …»
    "Upādāna": PAIR["upādāna{E}"][len("là "):],
    "Upādāniya": "những gì " + PAIR["upādāniya{E}"],
    "Upādānasampayutta": "những gì " + PAIR["upādānasampayutta{E}"],
    "Upādānaupādāniya": "những gì " + PAIR["upādāna{E} ceva upādāniya{E} ca"],
    "Upādānaupādānasampayutta": "những gì " + PAIR["upādāna{E} ceva upādānasampayutta{E} ca"],
    "Upādānavippayuttaupādāniya": "những gì " + PAIR["upādānavippayutta{E} upādāniya{E}"],
}


def heading(text):
    if text.startswith("*") and text.endswith("*"):
        return "*" + heading(text[1:-1]) + "*"
    m = re.fullmatch(r"(?P<num>\d+-\d+\. )(?P<t>.+)", text)            # «69-1. …», «1-7. …»: digits stay
    if m:
        return m["num"] + heading(m["t"])
    m = re.fullmatch(r"(?P<d>\S+?)duka-kusalattikaṃ", text)
    if m and m["d"] in DUKA_X:
        return D.DUKATIKA_HEAD.format(d=S.DUKA_NAME.format(x=DUKA_X[m["d"]]), t=low(KUSALATTIKA))
    return D.heading(text)


UPADANA_G = S.translate_heading_text("Upādānagocchakaṃ")    # «Nhóm về sự bám víu» (pi-1 ^1-M2-74)
CLOSE_X = {   # «Nhóm về sự bám víu với bộ ba về thiện đã hoàn tất.» (= 4-07 Ganthagocchakakusalattikaṃ)
    "Upādānagocchakakusalattikaṃ niṭṭhitaṃ.": D.CLOSE.format(x=D.DUKATIKA_HEAD.format(d=UPADANA_G,
                                                                                     t=low(KUSALATTIKA))),
}

# ================================================================ notes (extend 4-10's clause table at run time)
LOKIYA, LOKUTTARA = G.LOKIYA, G.LOKUTTARA             # pi-1 ^1-M2-12 «thuộc thế gian» / «vượt thế gian»
LOKIYA_D = low(S.DUKA_NAME.format(x="thế gian"))   # harmonise: pi-2 exception «bộ đôi về thế gian» (= 4-12 / 4-13 / 4-06)
LOKIYALOKUTTARA_D = low(S.DUKA_NAME.format(x=f"những gì {LOKIYA} và {LOKUTTARA}"))   # = 4-07 «… thuộc thế gian và vượt thế gian»
UPADANA_D = low(S.DUKA_NAME.format(x=DUKA_X["Upādāna"]))                      # «bộ đôi về sự bám víu»


def ref_pada(t, d):
    """XdukaTsadisaṃ: «thuật ngữ T của bộ đôi về X» (4-10 rule)"""
    return f"{low(S.PADA.format(x=S.CAT[t]))} của {d}"


SAHA_ADHI = B.LABELS["sahajātādhipati"]               # «chủ đạo theo sự cùng sinh» (family B)
MULA = "trong " + low(S.CHAIN_FROM.format(c="{c}"))   # Xmūlake: «trong chuỗi khởi đầu bằng …» (= 4-10)
NANA = C.NANAKARANA                                   # nānaṃ (family C nānākaraṇaṃ «sự khác biệt»)
BOTH_IN = D.BOTH_IN                                   # «cả trong mục về sự cùng sinh… lẫn trong mục hỏi đáp»
NEW_CLAUSE = {
    "lokiyalokuttaradukakusalasadisaṃ": f"giống như {ref_pada('kusala', LOKIYALOKUTTARA_D)}",
    "lokiyadukaabyākatasadisaṃ": f"giống như {ref_pada('abyākata', LOKIYA_D)}",
    "lokiyadukakusalasadisaṃ": f"giống như {ref_pada('kusala', LOKIYA_D)}",
    "imaṃ gamanaṃ upādānadukaakusalasadisaṃ": f"{D.GAMANA} này giống như {ref_pada('akusala', UPADANA_D)}",
    "idha pana hetupaccayā idaṃ nānaṃ": f"nhưng ở đây, ở {S.cond_name('hetu')}, đây là {NANA}",   # = family C form
    "sahajātavārepi…pe… pañhāvārepi sabbattha nava": f"{BOTH_IN}, ở mọi chỗ đều có {S.NUMW['nava']}",
    "sahajātavārampi…pe… pañhāvārampi sabbattha vitthāretabbaṃ":
        D.CLAUSE["sahajātavāropi…pe… pañhāvāropi sabbattha vitthāretabbā"],   # = 4-07
    "noupādānamūlake tīṇi": f"{MULA.format(c=pair_noun('noupādāna{E}'))} có {S.NUMW['tīṇi']}",
    "noupādānamūlake": MULA.format(c=pair_noun("noupādāna{E}")),
    "upādānasampayuttamūlake tīṇi": f"{MULA.format(c=pair_noun('upādānasampayutta{E}'))} có {S.NUMW['tīṇi']}",
    "upādānavippayutte ekaṃ": f"ở {pair_noun('upādānavippayutta{E}')} có {S.NUMW['ekaṃ']}",
    "sahajātādhipati": SAHA_ADHI,
}
for _k, _v in NEW_CLAUSE.items():
    assert _k not in D.CLAUSE or D.CLAUSE[_k] == _v, _k
D.CLAUSE.update(NEW_CLAUSE)

# ================================================================ body sentences
PANHA_RE = re.compile(r"(?P<s>.+?) (?:dhammo|dhammā) (?P<o>.+?) dhammassa (?P<k>\S+)paccayena paccayo")
SINH_END = re.compile(r"(?:sinh khởi|sinh ra|sinh)$")   # comma rule (5-03 / 4-18): no «sinh sinh»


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
        # family B: «S làm điều kiện bằng điều kiện X cho O» (one dative here)
        out = cap(f"{comb_list(m['s'], 'nom')} {B.VERB_GIVES.format(x=S.COND[low(m['k'])])} "
                  f"{B.CHO.format(o=comb_list(m['o'], 'gen'))}")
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
CROSS_BOOK = [(f"Các hiện tượng {v}.", 1) for k, v in PAIR.items() if not k.startswith("upādānavippayutta{E} ")] + [
    (f"những hiện tượng này không gắn liền với {UP} nhưng là đối tượng của {UP}", 1),        # ^1-1233
    (f"những hiện tượng này không gắn liền với {UP} và không phải là đối tượng của {UP}", 1),  # ^1-1234
    ("Nhóm về sự bám víu", 1), (f"Các hiện tượng {LOKIYA}.", 1), (f"Các hiện tượng {LOKUTTARA}.", 1),
]
# strings shared with finished pi-7 files (identical Pāli = identical Vietnamese)
PI7 = [
    ("4-07-dukatika-ganthaduka.md", f"({cap(BOTH_IN)}, {A.SABBATTHA_EKAM}.)"),
    ("4-07-dukatika-ganthaduka.md", f"({cap(BOTH_IN)}, {A.SABBATTHA_EKAM})."),
    ("4-07-dukatika-ganthaduka.md", f"({cap(G.BOTH_PANHA)}, ở mọi chỗ đều {D.VITTHARETABBA}.)"),
    ("4-07-dukatika-ganthaduka.md", f"({cap(G.BOTH_PANHA)} đều {D.VITTHARETABBA}.)"),
    ("4-07-dukatika-ganthaduka.md", "Trường hợp điều kiện gốc rễ có một, trường hợp điều kiện đối tượng có một… "
                                    "trường hợp điều kiện chưa mất đi có một (đã được tóm lược)."),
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
    print(f"4-11 cross-book asserts: {len(CROSS_BOOK)} pi-1 strings, {len(PI7)} pi-7 strings found")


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
    print(f"family-B count lines: {same} identical, {len(COUNT_LINES) - same} not parsable by B (notes)")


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
        if re.search(r"\bsinh sinh|sinh khởi sinh khởi|\blà là\b", v):
            probs.append(f"doubled word: {v[:70]!r}")
    for p in probs:
        print("PROBLEM", p)
    assert not probs, f"{len(probs)} problems"
    assert len(text.splitlines()) == len(pali)
    S._write(S.OUT_DIR / CH, text)
    segs = len(re.findall(r"\^[0-9A-Za-z-]+\s*$", text, flags=re.M))
    print(f"wrote {CH}: {len(text.splitlines())} lines, {segs} segments; line checks OK")


if __name__ == "__main__":
    main()
