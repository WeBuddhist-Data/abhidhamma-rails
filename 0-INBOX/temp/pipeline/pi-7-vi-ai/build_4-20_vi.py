# -*- coding: utf-8 -*-
"""pi-7 Vietnamese zero-shot builder for 4-20-tikaduka-dassanenapahatabbaduka.md (Kusalattika with the pairs of the
Piṭṭhiduka 83 … 98).

Imports build_sample_vi (S), family A (build_1-01A_vi), family B (build_1-01B_vi: the pañhā frame «A làm điều kiện
bằng điều kiện X cho B»), family C (build_1-01C_vi: «evaṃ vitthāretabbaṃ»), the Tikaduka setter (build_4-16_vi:
«hiện tượng vừa <triplet member> vừa <pair member>»), 4-17 (case-form helpers, heading pattern) and 4-10 (bare
«vitthāretabbaṃ», «phần về những gì …» references). Their tables are used as they are or extended at run time;
nothing in their files changes. Pair members = pi-1 wording (matrix ^1-M2-83 … ^1-M2-98 after «Các hiện tượng »).

Importing this module writes nothing; run
    python -I -X utf8 -B build_4-20_vi.py
to build the chapter.
"""
import importlib
import re
import sys
import unicodedata

sys.path.insert(0, r"D:\Work\OpenPecha\abhidhamma-rails\0-INBOX\temp\pipeline\pi-7-vi-ai")
T = importlib.import_module("build_4-16_vi")          # Tikaduka setter (imports S and A)
T17 = importlib.import_module("build_4-17_vi")        # Tikaduka āsava chapter (case forms, heading pattern)
C = importlib.import_module("build_1-01C_vi")         # family C
D = importlib.import_module("build_4-10_vi")          # «vitthāretabbaṃ» = «nên được trình bày chi tiết»
B = importlib.import_module("build_1-01B_vi")         # family B
A, S = T.A, T.S
CH = "4-20-tikaduka-dassanenapahatabbaduka.md"
cap, low, join_and = S.cap, S.low, S.join_and

# ================================================================ categories
TRI = dict(S.CAT)                                     # kusala / akusala / abyākata (pi-1 ^1-M1-1)
PAIR = {   # pi-1 matrix, after «Các hiện tượng »; {E} marks the case ending of an a-stem (4-17 notation)
    "dassanena pahātabba{E}": "cần dứt bỏ bằng sự thấy chân lý",                       # ^1-M2-83 (a)
    "nadassanena pahātabba{E}": "không cần dứt bỏ bằng sự thấy chân lý",               # ^1-M2-83 (b)
    "bhāvanāya pahātabba{E}": "cần dứt bỏ bằng sự tu tập",                             # ^1-M2-84 (a)
    "nabhāvanāya pahātabba{E}": "không cần dứt bỏ bằng sự tu tập",                     # ^1-M2-84 (b)
    "dassanena pahātabbahetuka{E}": "có gốc rễ cần dứt bỏ bằng sự thấy chân lý",       # ^1-M2-85 (a)
    "nadassanena pahātabbahetuka{E}": "không có gốc rễ nào cần dứt bỏ bằng sự thấy chân lý",   # ^1-M2-85 (b)
    "bhāvanāya pahātabbahetuka{E}": "có gốc rễ cần dứt bỏ bằng sự tu tập",             # ^1-M2-86 (a)
    "nabhāvanāya pahātabbahetuka{E}": "không có gốc rễ nào cần dứt bỏ bằng sự tu tập",  # ^1-M2-86 (b)
    "savitakka{E}": "có sự hướng tâm", "avitakka{E}": "không có sự hướng tâm",           # ^1-M2-87
    "savicāra{E}": "có sự duy trì tâm", "avicāra{E}": "không có sự duy trì tâm",         # ^1-M2-88
    "sappītika{E}": "có sự hân hoan", "appītika{E}": "không có sự hân hoan",             # ^1-M2-89
    "pītisahagata{E}": "có sự hân hoan đi kèm", "napītisahagata{E}": "không có sự hân hoan đi kèm",   # ^1-M2-90
    "sukhasahagata{E}": "có hạnh phúc đi kèm", "nasukhasahagata{E}": "không có hạnh phúc đi kèm",     # ^1-M2-91
    "upekkhāsahagata{E}": "có sự bình thản đi kèm",                                     # ^1-M2-92 (a)
    "naupekkhāsahagata{E}": "không có sự bình thản đi kèm",                             # ^1-M2-92 (b)
    "kāmāvacara{E}": "thuộc cõi dục lạc", "nakāmāvacara{E}": "không thuộc cõi dục lạc",   # ^1-M2-93
    "rūpāvacara{E}": "thuộc cõi hình sắc", "narūpāvacara{E}": "không thuộc cõi hình sắc",  # ^1-M2-94
    "arūpāvacara{E}": "thuộc cõi không hình sắc",                                       # ^1-M2-95 (a)
    "naarūpāvacara{E}": "không thuộc cõi không hình sắc",                               # ^1-M2-95 (b)
    "pariyāpanna{E}": "nằm trong các cõi tồn tại",                                      # ^1-M2-96 (a)
    "apariyāpanna{E}": "không nằm trong các cõi tồn tại",                               # ^1-M2-96 (b)
    "niyyānika{E}": "dẫn đến giải thoát", "aniyyānika{E}": "không dẫn đến giải thoát",   # ^1-M2-97
    "niyata{E}": "cố định", "aniyata{E}": "không cố định",                              # ^1-M2-98
}


def pair_vi(stem):
    return PAIR[stem + "{E}"]


ITEMS = {"acc": {}, "nom": {}, "gen": {}}            # Pāli item -> Vietnamese noun phrase (= 4-17 / 4-19 ITEMS)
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
    """'Kusalaṃ nadassanena pahātabbañca abyākataṃ nadassanena pahātabbañca'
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
DUKA_X = {   # coordinator pair-heading rule: no «là N» member here -> «những gì <pi-1 (a) member>» (= 5-04 DUKA_X)
    "dassanenapahātabba": "những gì " + pair_vi("dassanena pahātabba"),
    "bhāvanāyapahātabba": "những gì " + pair_vi("bhāvanāya pahātabba"),
    "dassanenapahātabbahetuka": "những gì " + pair_vi("dassanena pahātabbahetuka"),
    "bhāvanāyapahātabbahetuka": "những gì " + pair_vi("bhāvanāya pahātabbahetuka"),
    "savitakka": "những gì " + pair_vi("savitakka"),
    "savicāra": "những gì " + pair_vi("savicāra"),
    "sappītika": "những gì " + pair_vi("sappītika"),
    "pītisahagata": "những gì " + pair_vi("pītisahagata"),
    "kāmāvacara": "những gì " + pair_vi("kāmāvacara"),
    "rūpāvacara": "những gì " + pair_vi("rūpāvacara"),
    "arūpāvacara": "những gì " + pair_vi("arūpāvacara"),
    "pariyāpanna": "những gì " + pair_vi("pariyāpanna"),
    "niyyānika": "những gì " + pair_vi("niyyānika"),
    "niyata": "những gì " + pair_vi("niyata"),
}
PADA_X = {   # Xpadaṃ = «Thuật ngữ <pi-1 (b) member>» (4-16 Lokuttarapadaṃ, 4-17 Anāsavapadaṃ)
    "Avitakka": pair_vi("avitakka"), "Appītika": pair_vi("appītika"),
    "Nakāmāvacara": pair_vi("nakāmāvacara"), "Apariyāpanna": pair_vi("apariyāpanna"),
}


def duka_name(x):
    return S.DUKA_NAME.format(x=DUKA_X[x])


def heading(text):
    if text.startswith("*") and text.endswith("*"):
        return "*" + heading(text[1:-1]) + "*"
    m = re.fullmatch(r"(?P<num>\d+(?:-\d+)+\. )(?P<t>.+)", text)       # «1-83.» «1-90-92.»: digits stay
    if m:
        return m["num"] + heading(m["t"])
    m = re.fullmatch(r"Kusalattika-(?P<d>\S+?)ādidukāni", text)          # pītisahagat-ādi (a + ā sandhi, = 4-17)
    if m:
        d = "các " + low(S.ADI.format(x=duka_name(m["d"] + "a")))
        return T.TIKADUKA_HEAD.format(t=KUSALATTIKA, d=d)
    m = re.fullmatch(r"Kusalattika-(?P<d>\S+)dukaṃ", text)
    if m:
        return T.TIKADUKA_HEAD.format(t=KUSALATTIKA, d=low(duka_name(m["d"])))
    m = re.fullmatch(r"(?P<x>\S+)padaṃ", text)
    if m and m["x"] in PADA_X:
        return S.PADA.format(x=PADA_X[m["x"]])
    return T.heading(text)


# ================================================================ notes (extend family A at run time)
SAHA = low(S.SECTION["Sahajātavāro"])
PANHAV = low(S.SECTION["Pañhāvāro"])
VITTH = D.VITTHARETABBA                               # «nên được trình bày chi tiết» (bare, no evaṃ)
EVAM_V = C.VERB_EVAM["vitthāretabbaṃ"]                # «nên được trình bày chi tiết như vậy»
BOTH_PANHA_VITTH = f"Cả {SAHA}… lẫn {PANHAV} đều {VITTH}"           # (Sahajātavārampi…pe… pañhāvārampi vitthāretabbaṃ)
BOTH_PANHA_EVAM = f"Cả {SAHA}… lẫn {PANHAV} đều {EVAM_V}"           # … pañhāvārampi evaṃ vitthāretabbaṃ (= 4-18)
BOTH_IN_VITTH = f"Cả trong {SAHA}… lẫn trong {PANHAV} đều {VITTH}"  # (Sahajātavārepi…pe… pañhāvārepi vitthāretabbaṃ.)
SAVITAKKA_REF = f"giống như {D.REF_CAT.format(p=T.combined_pred(TRI['kusala'], pair_vi('savitakka')))}"
# (kusalasavitakkasadisaṃ) = «(giống như phần về những gì vừa thiện vừa có sự hướng tâm)» (4-10 REF_CAT pattern)
RUPAVACARA_SADISA = f"giống như {low(duka_name('rūpāvacara'))}"
# (rūpāvacaradukasadisaṃ) = «(giống như bộ đôi về những gì thuộc cõi hình sắc)» (4-16 sappaccayadukasadisaṃ)
A.NOTE_INNER_EXACT.update({
    "Sahajātavārampi…pe… pañhāvārampi vitthāretabbaṃ": BOTH_PANHA_VITTH,
    "Sahajātavārampi…pe… pañhāvārampi vitthāretabbaṃ.": BOTH_PANHA_VITTH + ".",
    "Sahajātavārampi…pe… pañhāvārampi evaṃ vitthāretabbaṃ": BOTH_PANHA_EVAM,
    "Sahajātavārampi…pe… pañhāvārampi evaṃ vitthāretabbaṃ.": BOTH_PANHA_EVAM + ".",
    "Sahajātavārepi…pe… pañhāvārepi vitthāretabbaṃ.": BOTH_IN_VITTH + ".",
    # ^7-54-48 «(Sahajātavārepi…pe… pañhāvārepi sabbattha ekaṃ).»: full stop outside the bracket, kept as written
    "Sahajātavārepi…pe… pañhāvārepi sabbattha ekaṃ": T.SABBATTHA_IN,
    "kusalasavitakkasadisaṃ": SAVITAKKA_REF,
    "rūpāvacaradukasadisaṃ": RUPAVACARA_SADISA,
})

# ================================================================ body sentences
SLIPS = [
    # ^7-54-9 / ^7-54-13: a space before «…pe…» (spacing slip; elsewhere «Sahajātavārampi…pe…»): rendered as meant
    ("Sahajātavārampi …pe…", "Sahajātavārampi…pe…"),
]
FRAG_PIECE = re.compile(r"(?P<a>.+?) dhammaṃ paṭicca(?:…| \((?P<n>[^()]+)\))*")


def frag_sentence(s):
    """^7-54-27 «Kusalaṃ napītisahagataṃ dhammaṃ paṭicca…pe… kusalaṃ … dhammaṃ paṭicca… (saṃkhittaṃ).»
    = family A fragment «Tùy thuộc vào A…» for each cut piece (4-18 frag_line)."""
    dot = s.endswith(".")
    core = s[:-1] if dot else s
    tail = ""
    m = T.NOTE_TAIL.fullmatch(core)
    if m:
        core, tail = m["body"], " (" + A.note_inner(m["n"]) + ")"
    out = []
    for p in core.split("…pe… "):
        p = p.strip()
        if not p.endswith(" dhammaṃ paṭicca…") and not p.endswith(" dhammaṃ paṭicca"):
            raise ValueError(f"unmatched fragment: {p!r} in {s!r}")
        a = p.rsplit(" dhammaṃ paṭicca", 1)[0]
        out.append(S.PATICCA.format(a=comb_list(a, "acc")) + "…")
    return cap(" ".join(out)) + tail + ("." if dot else "")


def body_sentence(s):
    s = s.strip()
    if re.fullmatch(r"\(\d+\)", s):
        return s
    if s.startswith("("):
        return A.note(s)
    if "dhammaṃ paṭicca…" in s:
        return frag_sentence(s)
    dot = s.endswith(".")
    core = s[:-1] if dot else s
    tail = ""
    m = T.NOTE_TAIL.fullmatch(core)
    if m:                                             # «… hetupaccayā (saṃkhittaṃ)» / «… (kusalasavitakkasadisaṃ)»
        core, tail = m["body"], " (" + A.note_inner(m["n"]) + ")"
    count = ""
    m = re.fullmatch(r"(?P<c>.+…) (?P<n>\S+)", core)  # «…paccayā… tīṇi» / «…paccayo… tīṇi»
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


def text_line(t):
    for a, b in SLIPS:
        t = t.replace(a, b)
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
CROSS_BOOK = [(f"Các hiện tượng {v}.", 1) for v in PAIR.values()]


def check_cross_book():
    texts = {b: "\n".join(p.read_text(encoding="utf-8") for p in sorted(S.RAILS_DIR[b].glob("*.md")))
             for b in {b for _, b in CROSS_BOOK}}
    missing = [(s, b) for s, b in CROSS_BOOK if s not in texts[b]]
    for s, b in missing:
        print(f"CROSS-BOOK MISSING in pi-{b}: {s}")
    assert not missing, f"{len(missing)} cross-book strings not found"
    print(f"4-20 cross-book asserts: {len(CROSS_BOOK)} strings found")


def main():
    S.check_cross_book()
    A.check_cross_book()
    T.check_cross_book()
    T17.check_cross_book()
    D.check_cross_book()
    check_cross_book()
    # family B frame = the sample / 4-16 frame for a simple pañhā sentence
    for _s, _o in (("Kusalo savitakko", "kusalassa savitakkassa"),
                   ("Akusalo nadassanena pahātabbo", "akusalassa nadassanena pahātabbassa"),
                   ("Abyākato apariyāpanno", "kusalassa apariyāpannassa")):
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
        if " là là " in v or "sinh khởi sinh khởi" in v or "sinh sinh" in v:
            probs.append(f"doubled word: {v[:70]!r}")
    for p in probs:
        print("PROBLEM", p)
    assert not probs, f"{len(probs)} problems"
    S._write(S.OUT_DIR / CH, text)
    segs = len(re.findall(r"\^[0-9A-Za-z-]+\s*$", text, flags=re.M))
    print(f"wrote {CH}: {len(text.splitlines())} lines, {segs} segments; line checks OK")


if __name__ == "__main__":
    main()
