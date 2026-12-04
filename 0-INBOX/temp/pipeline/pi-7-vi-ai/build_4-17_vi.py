# -*- coding: utf-8 -*-
"""pi-7 Vietnamese zero-shot builder for 4-17-tikaduka-asavaduka.md (Kusalattika with the āsava pairs 14 … 19,
then the saññojana … parāmāsa pairs abbreviated).

Imports build_sample_vi (S), family A (build_1-01A_vi) and the Tikaduka setter (build_4-16_vi: «hiện tượng vừa
<triplet member> vừa <pair member>»). Their tables are used as they are (4-16 extends A at import time); nothing in
their files changes. Pair members = pi-1 wording (matrix ^1-M2-14 … ^1-M2-19 after «Các hiện tượng »; the
āsavavippayutta pairs from pi-1 ^1-1116 / ^1-1475 / ^1-1476, where the matrix has a sentence form).

Importing this module writes nothing; run
    python -I -X utf8 -B build_4-17_vi.py
to build the chapter.
"""
import importlib
import re
import sys
import unicodedata

sys.path.insert(0, r"D:\Work\OpenPecha\abhidhamma-rails\0-INBOX\temp\pipeline\pi-7-vi-ai")
T = importlib.import_module("build_4-16_vi")
A, S = T.A, T.S
CH = "4-17-tikaduka-asavaduka.md"
cap, low, join_and = S.cap, S.low, S.join_and

# ================================================================ categories
TRI = dict(S.CAT)                                   # kusala / akusala / abyākata (pi-1)
# pair members (pi-1, after «Các hiện tượng »); {E} marks the case ending of an a-stem
PAIR = {
    "āsava{E}": "là ô nhiễm",                                         # ^1-M2-14 (a)
    "noāsava{E}": "không phải là ô nhiễm",                            # ^1-M2-14 (b)
    "sāsava{E}": "là đối tượng của ô nhiễm",                          # ^1-M2-15 (a)
    "anāsava{E}": "không phải là đối tượng của ô nhiễm",              # ^1-M2-15 (b)
    "āsavasampayutta{E}": "gắn liền với ô nhiễm",                     # ^1-M2-16 (a)
    "āsavavippayutta{E}": "không gắn liền với ô nhiễm",               # ^1-M2-16 (b)
    "āsava{E} ceva sāsava{E} ca": "vừa là ô nhiễm vừa là đối tượng của ô nhiễm",              # ^1-M2-17 (a)
    "sāsava{E} ceva no ca āsava{E}": "là đối tượng của ô nhiễm nhưng không phải là ô nhiễm",   # ^1-M2-17 (b)
    "āsava{E} ceva āsavasampayutta{E} ca": "vừa là ô nhiễm vừa gắn liền với ô nhiễm",          # ^1-M2-18 (a)
    "āsavasampayutta{E} ceva no ca āsava{E}": "gắn liền với ô nhiễm nhưng không phải là ô nhiễm",  # ^1-M2-18 (b)
    # ^1-M2-19 is a sentence in the matrix; the member wording is pi-1 ^1-1116 / ^1-1476:
    "āsavavippayutta{E} sāsava{E}": "không gắn liền với ô nhiễm nhưng là đối tượng của ô nhiễm",
    "āsavavippayutta{E} anāsava{E}": "không gắn liền với ô nhiễm và không phải là đối tượng của ô nhiễm",
    # the abbreviated gocchakas of ^7-51-34 (pi-1 ^1-M2-20 / 26 / 32 / 38 / 44 / 50)
    "saññojana{E}": "là xiềng xích", "gantha{E}": "là nút thắt", "ogha{E}": "là dòng lũ", "yoga{E}": "là ách",
    "nīvaraṇa{E}": "là chướng ngại", "noparāmāsa{E}": "không phải là sự hiểu sai lệch",
}
ENDS = {"acc": ("añceva", "añca", "aṃ"), "nom": ("o ceva", "o ca", "o"), "gen": ("assa ceva", "assa ca", "assa")}


def form(tpl, case):
    """'āsava{E} ceva sāsava{E} ca' -> acc 'āsavañceva sāsavañca' / nom 'āsavo ceva sāsavo ca'"""
    e = ENDS[case]
    s = tpl.replace("a{E} ceva", e[0])
    s = re.sub(r"a\{E\} ca$", e[1], s)
    return s.replace("a{E}", e[2])


def ca_form(f, case):
    """list member with ca: acc '…aṃ' -> '…añca'; nom / gen '…' -> '… ca'"""
    if case == "acc":
        return f[:-2] + "añca" if f.endswith("aṃ") else None
    return f + " ca"


ITEMS = {"acc": {}, "nom": {}, "gen": {}}           # Pāli item -> Vietnamese noun phrase
for _case in ITEMS:
    for _t, _tv in TRI.items():
        _tf = form(_t[:-1] + "a{E}", _case)
        for _p, _pv in PAIR.items():
            _noun = T.COMBINED_NOUN.format(a=T.combined_pred(_tv, _pv))
            _full = f"{_tf} {form(_p, _case)}"
            ITEMS[_case][_full] = _noun
            _ca = ca_form(_full, _case)
            if _ca:
                ITEMS[_case].setdefault(_ca, _noun)
BARE_ACC = {form(p, "acc"): v for p, v in PAIR.items()}   # «oghaṃ…» (the pair word alone) -> «là dòng lũ…»


def comb_list(text, case):
    """'Kusalaṃ sāsavañceva no ca āsavañca abyākataṃ sāsavañceva no ca āsavañca' -> «hiện tượng … và hiện tượng …»"""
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
DUKA_X = {   # matrix pair for «Bộ đôi về …» (4-16 rule: pi-1 member as «những gì …»; a gocchaka word bare, as 3-06)
    "āsava": "ô nhiễm",
    "sāsava": "những gì " + PAIR["sāsava{E}"],
    "āsavasampayutta": "những gì " + PAIR["āsavasampayutta{E}"],
    "āsavasāsava": "những gì " + PAIR["āsava{E} ceva sāsava{E} ca"],
    "āsavaāsavasampayutta": "những gì " + PAIR["āsava{E} ceva āsavasampayutta{E} ca"],
    "āsavavippayuttasāsava": "những gì " + PAIR["āsavavippayutta{E} sāsava{E}"],
    "saññojana": "xiềng xích",                        # pi-1 «Nhóm về xiềng xích»
}
PADA_X = {"Anāsava": PAIR["anāsava{E}"]}            # Anāsavapadaṃ = «Thuật ngữ không phải là đối tượng của ô nhiễm»
KUSALATTIKA = S.translate_heading_text("Kusalattikaṃ")   # «Bộ ba về thiện»


def heading(text):
    if text.startswith("*") and text.endswith("*"):
        return "*" + heading(text[1:-1]) + "*"
    m = re.fullmatch(r"(?P<num>\d+(?:-\d+)+\. )(?P<t>.+)", text)       # «1-14.» «1-20-54.»: digits stay
    if m:
        return m["num"] + heading(m["t"])
    m = re.fullmatch(r"Kusalattika-(?P<d>\S+)dukaṃ", text)
    if m:
        return T.TIKADUKA_HEAD.format(t=KUSALATTIKA, d=low(S.DUKA_NAME.format(x=DUKA_X[m["d"]])))
    m = re.fullmatch(r"Kusalattika-(?P<d>\S+?)ādidukāni", text)          # saññojan-ādi (a + ā sandhi)
    if m:
        d = "các " + low(S.ADI.format(x=S.DUKA_NAME.format(x=DUKA_X[m["d"] + "a"])))   # = 3-06 «Các bộ đôi về X …»
        return T.TIKADUKA_HEAD.format(t=KUSALATTIKA, d=d)
    m = re.fullmatch(r"(?P<x>\S+)padaṃ", text)
    if m and m["x"] in PADA_X:
        return S.PADA.format(x=PADA_X[m["x"]])
    return T.heading(text)


# ================================================================ notes (extend family A at run time)
SABBATTHA_IN3 = (f"Cả trong {low(S.SECTION['Sahajātavāro'])}… trong {low(S.SECTION['Sampayuttavāro'])} lẫn trong "
                 f"{low(S.SECTION['Pañhāvāro'])}, {A.SABBATTHA_EKAM}")
# (Sahajātavārepi…pe… sampayuttavārepi pañhāvārepi sabbattha ekaṃ) (4-16 SABBATTHA_IN with the third member)
GOCCHAKA_SADISA = S.SADISA_ONLY.format(y=low(S.translate_heading_text("Āsavagocchakaṃ")))[1:-1]
# (Āsavagocchakasadisaṃ.) = «(Giống như nhóm về ô nhiễm.)» (sample SADISA_ONLY; 3-06 «giống như nhóm về X»)
A.NOTE_INNER_EXACT.update({
    "Sahajātavārepi…pe… sampayuttavārepi pañhāvārepi sabbattha ekaṃ": SABBATTHA_IN3,
    "Sahajātavārepi…pe… sampayuttavārepi pañhāvārepi sabbattha ekaṃ.": SABBATTHA_IN3 + ".",
    "Āsavagocchakasadisaṃ.": GOCCHAKA_SADISA,
})

# ================================================================ body sentences
SLIPS = [
    ("āmammaṇe", "ārammaṇe"),     # ^7-51-14: spelling slip for «ārammaṇe», rendered as meant
]
DITTHI = "quan điểm"                                  # diṭṭhi (pi-1 core term; ^1-381 «… là quan điểm, …»)
EXACT_SENT = {
    "Diṭṭhiṃ paṭicca diṭṭhi na uppajjati.": f"Tùy thuộc vào {DITTHI} mà {DITTHI} không {S.UPPAJJATI}.",
}
FRAG_LINE = re.compile(r"(?P<a>\S+ \S+) dhammaṃ paṭicca…pe… (?P<b>\S+ \S+)…(?P<rest>(?: \S+…)+)\.")


def frag_line(t):
    """^7-51-34 «Akusalaṃ saññojanaṃ dhammaṃ paṭicca…pe… akusalaṃ ganthaṃ… oghaṃ… yogaṃ… nīvaraṇaṃ….»
    = family A fragment «Tùy thuộc vào A…» + 2-09 bare accusative «tùy thuộc vào B…» + the pair words alone."""
    m = FRAG_LINE.fullmatch(t)
    out = cap(S.PATICCA.format(a=comb_list(m["a"], "acc"))) + "… "
    out += S.PATICCA.format(a=comb_list(m["b"], "acc")) + "…"
    for w in m["rest"].split():
        out += " " + BARE_ACC[w[:-1]] + "…"
    return out                                        # «….» at line end = «…» (3-06)


def body_sentence(s):
    s = s.strip()
    if s in EXACT_SENT:
        return EXACT_SENT[s]
    if re.fullmatch(r"\(\d+\)", s):
        return s
    if s.startswith("("):
        return A.note(s)
    core = s[:-1] if s.endswith(".") else s
    tail = ""
    m = T.NOTE_TAIL.fullmatch(core)
    if m:                                             # «… hetupaccayā (saṃkhittaṃ)»
        core, tail = m["body"], " (" + A.note_inner(m["n"]) + ")"
    count = ""
    m = re.fullmatch(r"(?P<c>.+…) (?P<n>\S+)", core)  # «…paccayā… tīṇi» / «…paccayo… tīṇi»
    if m and m["n"] in S.NUMW:
        core, count = m["c"], " " + S.NUMW[m["n"]] + " trường hợp"      # = 4-16 / A.TINI
    m = T.FRAME_RE.fullmatch(core)
    if m:
        out = S.FRAME.format(a=comb_list(m["a"], "acc"), b=comb_list(m["b"], "nom"), c=A.cond_chain(m["c"]))
    else:
        m = T.PANHA_RE.fullmatch(core)
        if not m:
            raise ValueError(f"unmatched sentence: {s!r}")
        out = cap(S.GIVES.format(s=comb_list(m["s"], "nom"), x=S.COND[low(m["k"])],
                                 o=S._dat([comb_list(m["o"], "gen")]))) + (m["ell"] or "")
    return out + count + tail + "."


def body_line(t):
    if FRAG_LINE.fullmatch(t):
        return frag_line(t)
    return " ".join(body_sentence(x) for x in A.split_sents(t.strip()))


CLOSE_X = {
    "Kusalattikaāsavagocchakaṃ niṭṭhitaṃ.":           # «Bộ ba về thiện với nhóm về ô nhiễm đã hoàn tất.» (4-16 CLOSE)
        T.CLOSE.format(x=T.TIKADUKA_HEAD.format(t=KUSALATTIKA, d=low(S.translate_heading_text("Āsavagocchakaṃ")))),
    "Kusalattike cha gocchakaṃ niṭṭhitaṃ.":
        f"{cap(S.NUMW['cha'])} nhóm trong {low(KUSALATTIKA)} {S.NITTHITA}.",   # «Sáu nhóm trong bộ ba về thiện …»
}


def text_line(t):
    for a, b in SLIPS:
        t = t.replace(a, b)
    if t in CLOSE_X:
        return CLOSE_X[t]
    if "dhammaṃ paṭicca" in t or "paccayena paccayo" in t:
        return body_line(t)
    return A.translate_count_line(t)


def translate_line(line):
    m = S.LINE_RE.match(line)
    h, t, sid = m["h"] or "", m["t"], m["id"] or ""
    if h:
        return h + heading(t) + sid
    return text_line(t) + sid


def build():
    lines = S.read_pali(CH).split("\n")
    out = [translate_line(x) if x.strip() else "" for x in lines]
    return lines, unicodedata.normalize("NFC", "\n".join(out))


# ================================================================ cross-book asserts (strings new in this chapter)
CROSS_BOOK = [
    ("Các hiện tượng là ô nhiễm.", 1), ("Các hiện tượng không phải là ô nhiễm.", 1),
    ("Các hiện tượng là đối tượng của ô nhiễm.", 1), ("Các hiện tượng không phải là đối tượng của ô nhiễm.", 1),
    ("Các hiện tượng gắn liền với ô nhiễm.", 1), ("Các hiện tượng không gắn liền với ô nhiễm.", 1),
    ("Các hiện tượng vừa là ô nhiễm vừa là đối tượng của ô nhiễm.", 1),
    ("Các hiện tượng là đối tượng của ô nhiễm nhưng không phải là ô nhiễm.", 1),
    ("Các hiện tượng vừa là ô nhiễm vừa gắn liền với ô nhiễm.", 1),
    ("Các hiện tượng gắn liền với ô nhiễm nhưng không phải là ô nhiễm.", 1),
    ("không gắn liền với ô nhiễm nhưng là đối tượng của ô nhiễm", 1),
    ("không gắn liền với ô nhiễm và không phải là đối tượng của ô nhiễm", 1),
    ("Các hiện tượng là xiềng xích.", 1), ("Các hiện tượng là nút thắt.", 1), ("Các hiện tượng là dòng lũ.", 1),
    ("Các hiện tượng là ách.", 1), ("Các hiện tượng là chướng ngại.", 1),
    ("Các hiện tượng không phải là sự hiểu sai lệch.", 1),
    ("Nhóm về ô nhiễm", 1), ("Nhóm về xiềng xích", 1), ("là quan điểm, sự mắc kẹt trong các quan điểm", 1),
]


def check_cross_book():
    texts = {b: "\n".join(p.read_text(encoding="utf-8") for p in sorted(S.RAILS_DIR[b].glob("*.md")))
             for b in {b for _, b in CROSS_BOOK}}
    missing = [(s, b) for s, b in CROSS_BOOK if s not in texts[b]]
    for s, b in missing:
        print(f"CROSS-BOOK MISSING in pi-{b}: {s}")
    assert not missing, f"{len(missing)} cross-book strings not found"
    print(f"4-17 cross-book asserts: {len(CROSS_BOOK)} strings found")


def main():
    S.check_cross_book()
    A.check_cross_book()
    T.check_cross_book()
    check_cross_book()
    pali, text = build()
    assert len(text.split("\n")) == len(pali)
    probs = S.check_lines(pali, text, CH)
    for p, v in zip([x for x in pali if x.strip()], [x for x in text.split("\n") if x.strip()]):
        if p.count("…pe…") + p.replace("…pe…", "").count("…") != v.count("…"):
            probs.append(f"ellipsis count differs: {v[:70]!r}")
        if p.count("(") != v.count("(") or p.count(")") != v.count(")"):
            probs.append(f"bracket count differs: {v[:70]!r}")
    for p in probs:
        print("PROBLEM", p)
    assert not probs, f"{len(probs)} problems"
    S._write(S.OUT_DIR / CH, text)
    segs = len(re.findall(r"\^[0-9A-Za-z-]+\s*$", text, flags=re.M))
    print(f"wrote {CH}: {len(text.splitlines())} lines, {segs} segments; line checks OK")


if __name__ == "__main__":
    main()
