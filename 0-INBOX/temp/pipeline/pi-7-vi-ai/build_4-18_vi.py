# -*- coding: utf-8 -*-
"""pi-7 Vietnamese zero-shot builder for 4-18-tikaduka-sarammanaduka.md (Kusalattika with the pairs 55 … 68 of the
Mahantaraduka, then the upādāna pairs abbreviated).

Imports build_sample_vi (S), family A (build_1-01A_vi), family B (build_1-01B_vi: the pañhā frame «A làm điều kiện
bằng điều kiện X cho B», chained conditions «… cho B… làm điều kiện bằng điều kiện Y»), family C (build_1-01C_vi:
«evaṃ vitthāretabbaṃ» = «nên được trình bày chi tiết như vậy»), the Tikaduka setter (build_4-16_vi: «hiện tượng vừa
<triplet member> vừa <pair member>»), 4-17 (Tikaduka heading pattern) and 4-10 (the same pair members, pi-1 wording,
and its count runs). Their tables are used as they are or extended at run time; nothing in their files changes.

Importing this module writes nothing; run
    python -I -X utf8 -B build_4-18_vi.py
to build the chapter.
"""
import importlib
import re
import sys
import unicodedata

sys.path.insert(0, r"D:\Work\OpenPecha\abhidhamma-rails\0-INBOX\temp\pipeline\pi-7-vi-ai")
T = importlib.import_module("build_4-16_vi")          # Tikaduka setter (imports S and A)
T17 = importlib.import_module("build_4-17_vi")        # Tikaduka āsava chapter (notes, heading pattern)
C = importlib.import_module("build_1-01C_vi")         # family C
D = importlib.import_module("build_4-10_vi")          # Dukatika mirror: pair members of this chapter (pi-1)
B = importlib.import_module("build_1-01B_vi")         # family B
A, S = T.A, T.S
CH = "4-18-tikaduka-sarammanaduka.md"
cap, low, join_and = S.cap, S.low, S.join_and

# ================================================================ categories
TRI = dict(S.CAT)                                     # kusala / akusala / abyākata (pi-1 ^1-M1-1)
PAIR_KEYS = ["sārammaṇa", "anārammaṇa", "citta", "nocitta", "cetasika", "acetasika", "cittasampayutta",
             "cittasaṃsaṭṭha", "cittasamuṭṭhāna", "cittasahabhū", "cittānuparivatti", "cittasaṃsaṭṭhasamuṭṭhāna",
             "cittasaṃsaṭṭhasamuṭṭhānasahabhū", "cittasaṃsaṭṭhasamuṭṭhānānuparivatti", "ajjhattika", "bāhira",
             "upādā", "noupādā", "upādinna", "anupādinna"]
PAIR = {k: D.PAIR[k] for k in PAIR_KEYS}               # pi-1 ^1-M2-55 … ^1-M2-68 after «Các hiện tượng » (= 4-10)
PAIR["upādāna"] = "là sự bám víu"                      # pi-1 ^1-M2-69 (a) «Các hiện tượng là sự bám víu.»

PAIR_WORD = {}                                         # Pāli pair word (any case, + ca) -> key
for _k in PAIR:
    _acc, _nom, _gen = D._pair_forms(_k)
    for _f in (_acc, _nom, _gen):
        PAIR_WORD[_f] = _k
    if _acc.endswith("aṃ"):
        PAIR_WORD[_acc[:-1] + "ñca"] = _k               # nocittañca, acetasikañca, anupādinnañca
    if _k.endswith("vatti"):
        PAIR_WORD[_k] = _k                              # ^7-52-17 nom. «…ānuparivatti dhammo» (short i, as written)


def tikaduka_noun(tri, key):
    return T.COMBINED_NOUN.format(a=T.combined_pred(TRI[tri], PAIR[key]))


def comb_list(text, case):
    """'Kusalaṃ nocittañca abyākataṃ nocittañca' / 'kusalaṃ noupādā ca abyākataṃ noupādā ca'
    -> «hiện tượng vừa … vừa … và hiện tượng vừa … vừa …» (4-16 rule, triplet member first)"""
    toks = [low(t) for t in text.split() if t != "ca"]
    if len(toks) % 2:
        raise ValueError(f"odd category words in {text!r}")
    items = []
    for tw, pw in zip(toks[::2], toks[1::2]):
        if tw not in T.TRI_FORM or T.TRI_FORM[tw][1] != case:
            raise ValueError(f"unknown triplet word {tw!r} ({case}) in {text!r}")
        if pw not in PAIR_WORD:
            raise ValueError(f"unknown pair word {pw!r} in {text!r}")
        items.append(tikaduka_noun(T.TRI_FORM[tw][0], PAIR_WORD[pw]))
    return join_and(items)


# family B lexicon: the combined nouns of this chapter as subjects (nom) and objects (dat)
for _t in TRI:
    _st = _t[:-1]
    for _k in PAIR:
        _acc, _nom, _gen = D._pair_forms(_k)
        B.nom(f"{_st}o {_nom} dhammo", tikaduka_noun(_t, _k), True)
        B.dat(f"{_st}assa {_gen} dhammassa", tikaduka_noun(_t, _k))
B.LEX_KEYS = sorted(B.LEX, key=len, reverse=True)

# ================================================================ headings
KUSALATTIKA = S.translate_heading_text("Kusalattikaṃ")   # «Bộ ba về thiện»
DUKA_X = {k: D.duka_x(k) for k in ("sārammaṇa", "citta", "cetasika", "cittasampayutta", "ajjhattika", "upādā",
                                   "upādinna")}
DUKA_X["upādāna"] = PAIR["upādāna"][len("là "):]      # «sự bám víu»
# = 4-10 duka_x: «là N» member -> N (citta «tâm», upādāna «sự bám víu»), else «những gì <member>»


def heading(text):
    if text.startswith("*") and text.endswith("*"):
        return "*" + heading(text[1:-1]) + "*"
    m = re.fullmatch(r"(?P<num>\d+(?:-\d+)+\. )(?P<t>.+)", text)       # «1-55.» «1-58-65.»: digits stay
    if m:
        return m["num"] + heading(m["t"])
    m = re.fullmatch(r"Kusalattika-(?P<d>\S+?)ādidukāni", text)          # cittasampayutt-ādi / upādān-ādi (= 4-17)
    if m:
        d = "các " + low(S.ADI.format(x=S.DUKA_NAME.format(x=DUKA_X[m["d"] + "a"])))
        return T.TIKADUKA_HEAD.format(t=KUSALATTIKA, d=d)
    m = re.fullmatch(r"Kusalattika-(?P<d>\S+)dukaṃ", text)
    if m:
        return T.TIKADUKA_HEAD.format(t=KUSALATTIKA, d=low(S.DUKA_NAME.format(x=DUKA_X[m["d"]])))
    if text == "Hetusahajātapaccayādi":                                 # as 4-16 Hetuārammaṇapaccayādi
        return S.ADI.format(x=cap(S.cond_name("hetu")) + ", " + S.cond_name("sahajāta"))
    return T.heading(text)


# ================================================================ notes (extend family A at run time)
SAHA = low(S.SECTION["Sahajātavāro"])
SAMPAY = low(S.SECTION["Sampayuttavāro"])
PANHAV = low(S.SECTION["Pañhāvāro"])
EVAM_V = C.VERB_EVAM["vitthāretabbaṃ"]                # «nên được trình bày chi tiết như vậy»
BOTH_EVAM = f"Cả {SAHA}… lẫn {PANHAV} đều {EVAM_V}"                  # (Sahajātavārampi…pe… pañhāvārampi evaṃ …)
THREE_EVAM = f"Cả {SAHA}… {SAMPAY} lẫn {PANHAV} đều {EVAM_V}"        # … sampayuttavārampi pañhāvārampi evaṃ …
UPADANA_G = low(S.translate_heading_text("Upādānagocchakaṃ"))        # «nhóm về sự bám víu» (pi-1)
A.NOTE_INNER_EXACT.update({
    "Sahajātavārampi…pe… pañhāvārampi evaṃ vitthāretabbaṃ.": BOTH_EVAM + ".",
    "Sahajātavārampi…pe… sampayuttavārampi pañhāvārampi evaṃ vitthāretabbaṃ": THREE_EVAM,
    "upādānagocchakaṃ vitthāretabbaṃ": f"{UPADANA_G} {D.VITTHARETABBA}",
})
A.NUM.add("ekādasa")                                   # count word of this chapter (S.NUMW «mười một»)

# ================================================================ body sentences
NOTE_TAIL = re.compile(r"(?P<body>.+?) \((?P<n>[^()]+)\)")
SINH_END = " sinh"                                    # a subject ending in «… phái sinh» before «sinh khởi»


def body_sentence(s):
    s = s.strip()
    if re.fullmatch(r"\(\d+\)", s):
        return s
    if s.startswith("("):
        return A.note(s)
    dot = s.endswith(".")
    core = s[:-1] if dot else s
    tail = ""
    m = NOTE_TAIL.fullmatch(core)
    if m:                                             # «… hetupaccayā (saṃkhittaṃ)» / «… paccayo (sabbattha ekaṃ. …)»
        core, tail = m["body"], " (" + A.note_inner(m["n"]) + ")"
    count = ""
    m = re.fullmatch(r"(?P<c>.+…) (?P<n>\S+)", core)  # «…paccayā… tīṇi» / «…paccayo… tīṇi»
    if m and m["n"] in S.NUMW:
        core, count = m["c"], " " + S.NUMW[m["n"]] + " trường hợp"      # = 4-16 / A.TINI
    m = T.FRAME_RE.fullmatch(core)
    if m:
        b = comb_list(m["b"], "nom")
        if b.endswith(SINH_END):                      # «… phái sinh, sinh khởi» (5-03 comma rule, no «sinh sinh»)
            b += ","
        out = S.FRAME.format(a=comb_list(m["a"], "acc"), b=b, c=A.cond_chain(m["c"]))
    else:
        if "paccayena paccayo" not in core:
            raise ValueError(f"unmatched sentence: {s!r}")
        out = B.gives_sentence(core)                  # family B pañhā frame (and its «… Ypaccayena paccayo» chain)
    return out + count + tail + ("." if dot else "")


FRAG_SPLIT = "…pe… "


def frag_line(t):
    """^7-52-17 «Kusalaṃ cittasampayuttaṃ dhammaṃ paṭicca…pe… kusalaṃ … dhammaṃ paṭicca kusalo … uppajjati …»
    = family A fragment «Tùy thuộc vào A…» for each cut piece, then the full frame (lower-case inside the line)."""
    parts = t.split(FRAG_SPLIT)
    out = []
    for p in parts[:-1]:
        m = re.fullmatch(r"(?P<a>\S+ \S+) dhammaṃ paṭicca", p)
        out.append(S.PATICCA.format(a=comb_list(m["a"], "acc")) + "…")
    last = body_sentence(parts[-1])
    out.append(low(last))
    return cap(" ".join(out))


def body_line(t):
    if "dhammaṃ paṭicca…pe…" in t:
        return frag_line(t.strip())
    return " ".join(body_sentence(x) for x in A.split_sents(t.strip()))


def count_line(t):
    try:
        return A.translate_count_line(t)
    except ValueError:                                # a run of conditions with one count (4-10 rule)
        return D.translate_count_line(A.normalize(t))


CLOSE_X = {
    "Kusalattikamahantaradukaṃ niṭṭhitaṃ.":           # «Bộ ba về thiện với bộ đôi xen giữa lớn đã hoàn tất.»
        T.CLOSE.format(x=T.TIKADUKA_HEAD.format(t=KUSALATTIKA, d=low(S.translate_heading_text("Mahantaradukaṃ")))),
    "Kusalattikaupādānagocchakaṃ niṭṭhitaṃ.":         # «Bộ ba về thiện với nhóm về sự bám víu đã hoàn tất.» (= 4-17)
        T.CLOSE.format(x=T.TIKADUKA_HEAD.format(t=KUSALATTIKA, d=UPADANA_G)),
}


def text_line(t):
    if t in CLOSE_X:
        return CLOSE_X[t]
    if "dhammaṃ paṭicca" in t or "paccayena paccayo" in t:
        return body_line(t)
    return count_line(t)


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
    ("Các hiện tượng là sự bám víu.", 1), ("Nhóm về sự bám víu", 1), ("Bộ đôi xen giữa lớn", 1),
]


def check_cross_book():
    texts = {b: "\n".join(p.read_text(encoding="utf-8") for p in sorted(S.RAILS_DIR[b].glob("*.md")))
             for b in {b for _, b in CROSS_BOOK}}
    missing = [(s, b) for s, b in CROSS_BOOK if s not in texts[b]]
    for s, b in missing:
        print(f"CROSS-BOOK MISSING in pi-{b}: {s}")
    assert not missing, f"{len(missing)} cross-book strings not found"
    print(f"4-18 cross-book asserts: {len(CROSS_BOOK)} strings found")


def main():
    S.check_cross_book()
    A.check_cross_book()
    T.check_cross_book()
    D.check_cross_book()                              # the pair members (pi-1 matrix)
    check_cross_book()
    # family B frame = the sample / 4-16 frame for a simple pañhā sentence
    assert B.gives_sentence("Kusalo sārammaṇo dhammo kusalassa sārammaṇassa dhammassa hetupaccayena paccayo") == \
        cap(S.GIVES.format(s=comb_list("kusalo sārammaṇo", "nom"), x=S.COND["hetu"],
                           o=S._dat([comb_list("kusalassa sārammaṇassa", "gen")])))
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
