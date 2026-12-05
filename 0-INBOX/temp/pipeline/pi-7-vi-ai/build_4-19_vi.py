# -*- coding: utf-8 -*-
"""pi-7 Vietnamese zero-shot builder for 4-19-tikaduka-kilesaduka.md (Kusalattika with the kilesa pairs 75 … 82).

Imports build_sample_vi (S), family A (build_1-01A_vi), family B (build_1-01B_vi: the pañhā frame «A làm điều kiện
bằng điều kiện X cho B»), family C (build_1-01C_vi), the Tikaduka setter (build_4-16_vi: «hiện tượng vừa <triplet
member> vừa <pair member>»), 4-17 (the āsava gocchaka: same structure, its case-form helpers) and 4-10 (the bare
«vitthāretabbaṃ»). Their tables are used as they are or extended at run time; nothing in their files changes.
Pair members = pi-1 wording (matrix ^1-M2-75 … ^1-M2-81 after «Các hiện tượng »; the kilesavippayutta pairs from
pi-1 ^1-1259 / ^1-1260 / ^1-1579 / ^1-1580, where the matrix ^1-M2-82 has a sentence form).

Importing this module writes nothing; run
    python -I -X utf8 -B build_4-19_vi.py
to build the chapter.
"""
import importlib
import re
import sys
import unicodedata

sys.path.insert(0, r"D:\Work\OpenPecha\abhidhamma-rails\0-INBOX\temp\pipeline\pi-7-vi-ai")
T = importlib.import_module("build_4-16_vi")          # Tikaduka setter (imports S and A)
T17 = importlib.import_module("build_4-17_vi")        # Tikaduka āsava chapter (same gocchaka shape)
C = importlib.import_module("build_1-01C_vi")         # family C
D = importlib.import_module("build_4-10_vi")          # «vitthāretabbaṃ» = «nên được trình bày chi tiết»
B = importlib.import_module("build_1-01B_vi")         # family B
A, S = T.A, T.S
CH = "4-19-tikaduka-kilesaduka.md"
cap, low, join_and = S.cap, S.low, S.join_and

# ================================================================ categories
TRI = dict(S.CAT)                                     # kusala / akusala / abyākata (pi-1 ^1-M1-1)
KILESA = "phiền não"                                  # kilesa (pi-1 core term; matrix ^1-M2-75)
PAIR = {   # pi-1, after «Các hiện tượng »; {E} marks the case ending of an a-stem (4-17 notation)
    "kilesa{E}": f"là {KILESA}",                                                     # ^1-M2-75 (a)
    "nokilesa{E}": f"không phải là {KILESA}",                                        # ^1-M2-75 (b)
    "saṃkilesika{E}": f"là đối tượng của {KILESA}",                                  # ^1-M2-76 (a)
    "asaṃkilesika{E}": f"không phải là đối tượng của {KILESA}",                      # ^1-M2-76 (b)
    "saṃkiliṭṭha{E}": f"bị {KILESA} làm vẩn đục",                                    # ^1-M2-77 (a)
    "asaṃkiliṭṭha{E}": f"không bị {KILESA} làm vẩn đục",                             # ^1-M2-77 (b)
    "kilesasampayutta{E}": f"gắn liền với {KILESA}",                                 # ^1-M2-78 (a)
    "kilesavippayutta{E}": f"không gắn liền với {KILESA}",                           # ^1-M2-78 (b)
    "kilesa{E} ceva saṃkilesika{E} ca": f"vừa là {KILESA} vừa là đối tượng của {KILESA}",            # ^1-M2-79 (a)
    "saṃkilesika{E} ceva no ca kilesa{E}": f"là đối tượng của {KILESA} nhưng không phải là {KILESA}",  # ^1-M2-79 (b)
    "kilesa{E} ceva saṃkiliṭṭha{E} ca": f"vừa là {KILESA} vừa bị {KILESA} làm vẩn đục",              # ^1-M2-80 (a)
    "saṃkiliṭṭha{E} ceva no ca kilesa{E}": f"bị {KILESA} làm vẩn đục nhưng không phải là {KILESA}",    # ^1-M2-80 (b)
    "kilesa{E} ceva kilesasampayutta{E} ca": f"vừa là {KILESA} vừa gắn liền với {KILESA}",           # ^1-M2-81 (a)
    "kilesasampayutta{E} ceva no ca kilesa{E}": f"gắn liền với {KILESA} nhưng không phải là {KILESA}",  # ^1-M2-81 (b)
    # ^1-M2-82 is a sentence in the matrix; the member wording is pi-1 ^1-1259 / ^1-1579 and ^1-1260 / ^1-1580:
    "kilesavippayutta{E} saṃkilesika{E}": f"không gắn liền với {KILESA} nhưng là đối tượng của {KILESA}",
    "kilesavippayutta{E} asaṃkilesika{E}":
        f"không gắn liền với {KILESA} và không phải là đối tượng của {KILESA}",
}

ITEMS = {"acc": {}, "nom": {}, "gen": {}}            # Pāli item -> Vietnamese noun phrase (= 4-17 ITEMS)
for _case in ITEMS:
    for _t, _tv in TRI.items():
        _tf = T17.form(_t[:-1] + "a{E}", _case)
        for _p, _pv in PAIR.items():
            _noun = T.COMBINED_NOUN.format(a=T.combined_pred(_tv, _pv))
            _full = f"{_tf} {T17.form(_p, _case)}"
            ITEMS[_case][_full] = _noun
            _ca = T17.ca_form(_full, _case)
            if _ca:
                ITEMS[_case].setdefault(_ca, _noun)
_KEYS = {c: sorted(ITEMS[c], key=len, reverse=True) for c in ITEMS}


def comb_list(text, case):
    """'Kusalaṃ saṃkilesikañceva no ca kilesañca abyākataṃ saṃkilesikañceva no ca kilesañca'
    -> «hiện tượng vừa … vừa … và hiện tượng vừa … vừa …» (4-16 rule, triplet member first)"""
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


# family B lexicon: the combined nouns of this chapter as subjects (nom) and objects (dat)
for _full, _noun in ITEMS["nom"].items():
    B.nom(f"{_full} dhammo", _noun, True)
for _full, _noun in ITEMS["gen"].items():
    B.dat(f"{_full} dhammassa", _noun)
B.LEX_KEYS = sorted(B.LEX, key=len, reverse=True)

# ================================================================ headings
KUSALATTIKA = S.translate_heading_text("Kusalattikaṃ")   # «Bộ ba về thiện»
DUKA_X = {   # coordinator pair-heading rule: «là N» member -> bare N; else «những gì <pi-1 (a) member>» (= 4-17)
    "kilesa": KILESA,
    "saṃkilesika": "những gì " + PAIR["saṃkilesika{E}"],
    "saṃkiliṭṭha": "những gì " + PAIR["saṃkiliṭṭha{E}"],
    "kilesasampayutta": "những gì " + PAIR["kilesasampayutta{E}"],
    "kilesasaṃkilesika": "những gì " + PAIR["kilesa{E} ceva saṃkilesika{E} ca"],
    "kilesasaṃkiliṭṭha": "những gì " + PAIR["kilesa{E} ceva saṃkiliṭṭha{E} ca"],
    "kilesakilesasampayutta": "những gì " + PAIR["kilesa{E} ceva kilesasampayutta{E} ca"],
    "kilesavippayuttasaṃkilesika": "những gì " + PAIR["kilesavippayutta{E} saṃkilesika{E}"],
}


def duka_name(x):
    return S.DUKA_NAME.format(x=DUKA_X[x])


def heading(text):
    if text.startswith("*") and text.endswith("*"):
        return "*" + heading(text[1:-1]) + "*"
    m = re.fullmatch(r"(?P<num>\d+(?:-\d+)+\. )(?P<t>.+)", text)       # «1-75.» «1-7.»: digits stay
    if m:
        return m["num"] + heading(m["t"])
    m = re.fullmatch(r"Kusalattika-(?P<d>\S+)dukaṃ", text)
    if m:
        return T.TIKADUKA_HEAD.format(t=KUSALATTIKA, d=low(duka_name(m["d"])))
    return T.heading(text)


# ================================================================ notes (extend family A at run time)
SAHA = low(S.SECTION["Sahajātavāro"])
SAMPAY = low(S.SECTION["Sampayuttavāro"])
BOTH_VITTH = f"Cả {SAHA}… lẫn {SAMPAY} đều {D.VITTHARETABBA}"
# (Sahajātavārampi…pe… sampayuttavārampi vitthāretabbaṃ) (no evaṃ: 4-10 bare «nên được trình bày chi tiết»)
SAMKILITTHA_SADISA = f"giống như {low(duka_name('saṃkiliṭṭha'))}"
# (saṃkiliṭṭhadukasadisaṃ) = «(giống như bộ đôi về những gì bị phiền não làm vẩn đục)» (4-16 sappaccayadukasadisaṃ)
A.NOTE_INNER_EXACT.update({
    "Sahajātavārampi…pe… sampayuttavārampi vitthāretabbaṃ": BOTH_VITTH,
    "Sahajātavārampi…pe… sampayuttavārampi vitthāretabbaṃ.": BOTH_VITTH + ".",
    "saṃkiliṭṭhadukasadisaṃ": SAMKILITTHA_SADISA,
    # ^7-53-26 «(Sahajātavārepi…pe… pañhāvārepi sabbattha ekaṃ).»: full stop outside the bracket, kept as written
    "Sahajātavārepi…pe… pañhāvārepi sabbattha ekaṃ": T.SABBATTHA_IN,
})

# ================================================================ body sentences
SLIPS = [
    # ^7-53-3 / ^7-53-34: a space before «…pe…» (spacing slip; elsewhere «Sahajātavārampi…pe…»): rendered as meant
    ("Sahajātavārampi …pe…", "Sahajātavārampi…pe…"),
]


def body_sentence(s):
    s = s.strip()
    if re.fullmatch(r"\(\d+\)", s):
        return s
    if s.startswith("("):
        return A.note(s)
    dot = s.endswith(".")
    core = s[:-1] if dot else s
    tail = ""
    m = T.NOTE_TAIL.fullmatch(core)
    if m:                                             # «… hetupaccayā (saṃkhittaṃ)» / «… (saṃkiliṭṭhadukasadisaṃ)»
        core, tail = m["body"], " (" + A.note_inner(m["n"]) + ")"
    count = ""
    m = re.fullmatch(r"(?P<c>.+…) (?P<n>\S+)", core)  # «…paccayā… tīṇi» / «…paccayo… dve»
    if m and m["n"] in S.NUMW:
        core, count = m["c"], " " + S.NUMW[m["n"]] + " trường hợp"      # = 4-16 / A.TINI
    m = T.FRAME_RE.fullmatch(core)
    if m:
        out = S.FRAME.format(a=comb_list(m["a"], "acc"), b=comb_list(m["b"], "nom"), c=A.cond_chain(m["c"]))
    else:
        if "paccayena paccayo" not in core:
            raise ValueError(f"unmatched sentence: {s!r}")
        out = B.gives_sentence(core)                  # family B pañhā frame
    return out + count + tail + ("." if dot else "")


def body_line(t):
    return " ".join(body_sentence(x) for x in A.split_sents(t.strip()))


CLOSE_X = {
    "Kusalattikakilesagocchakaṃ niṭṭhitaṃ.":          # «Bộ ba về thiện với nhóm về phiền não đã hoàn tất.» (= 4-17)
        T.CLOSE.format(x=T.TIKADUKA_HEAD.format(t=KUSALATTIKA, d=low(S.translate_heading_text("Kilesagocchakaṃ")))),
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
    ("Các hiện tượng là phiền não.", 1), ("Các hiện tượng không phải là phiền não.", 1),
    ("Các hiện tượng là đối tượng của phiền não.", 1), ("Các hiện tượng không phải là đối tượng của phiền não.", 1),
    ("Các hiện tượng bị phiền não làm vẩn đục.", 1), ("Các hiện tượng không bị phiền não làm vẩn đục.", 1),
    ("Các hiện tượng gắn liền với phiền não.", 1), ("Các hiện tượng không gắn liền với phiền não.", 1),
    ("Các hiện tượng vừa là phiền não vừa là đối tượng của phiền não.", 1),
    ("Các hiện tượng là đối tượng của phiền não nhưng không phải là phiền não.", 1),
    ("Các hiện tượng vừa là phiền não vừa bị phiền não làm vẩn đục.", 1),
    ("Các hiện tượng bị phiền não làm vẩn đục nhưng không phải là phiền não.", 1),
    ("Các hiện tượng vừa là phiền não vừa gắn liền với phiền não.", 1),
    ("Các hiện tượng gắn liền với phiền não nhưng không phải là phiền não.", 1),
    ("không gắn liền với phiền não nhưng là đối tượng của phiền não", 1),
    ("không gắn liền với phiền não và không phải là đối tượng của phiền não", 1),
    ("Nhóm về phiền não", 1),
]


def check_cross_book():
    texts = {b: "\n".join(p.read_text(encoding="utf-8") for p in sorted(S.RAILS_DIR[b].glob("*.md")))
             for b in {b for _, b in CROSS_BOOK}}
    missing = [(s, b) for s, b in CROSS_BOOK if s not in texts[b]]
    for s, b in missing:
        print(f"CROSS-BOOK MISSING in pi-{b}: {s}")
    assert not missing, f"{len(missing)} cross-book strings not found"
    print(f"4-19 cross-book asserts: {len(CROSS_BOOK)} strings found")


def main():
    S.check_cross_book()
    A.check_cross_book()
    T.check_cross_book()
    T17.check_cross_book()
    D.check_cross_book()
    check_cross_book()
    # family B frame = the sample / 4-16 frame for a simple pañhā sentence
    for _s, _o in (("Kusalo nokileso", "kusalassa nokilesassa"),
                   ("Kusalo saṃkilesiko ceva no ca kileso", "kusalassa saṃkilesikassa ceva no ca kilesassa"),
                   ("Abyākato kilesavippayutto asaṃkilesiko", "kusalassa kilesavippayuttassa asaṃkilesikassa")):
        assert B.gives_sentence(f"{_s} dhammo {_o} dhammassa hetupaccayena paccayo") == \
            cap(S.GIVES.format(s=comb_list(_s, "nom"), x=S.COND["hetu"], o=S._dat([comb_list(_o, "gen")]))), _s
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
