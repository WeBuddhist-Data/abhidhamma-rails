# -*- coding: utf-8 -*-
"""pi-7 Vietnamese zero-shot builder for 4-16-tikaduka-sappaccayaduka.md (Kusalattika with the pairs 7 … 13).

SETTER of the TIKADUKA COMBINED CATEGORIES (triplet member + pair member: kusalaṃ sappaccayaṃ dhammaṃ, kusalo
sappaccayo dhammo, kusalassa sappaccayassa dhammassa …). Other Tikaduka chapters (4-15 … 4-21) import:

    import sys; sys.path.insert(0, r"D:\\Work\\OpenPecha\\abhidhamma-rails\\0-INBOX\\temp\\pipeline\\pi-7-vi-ai")
    import importlib; T = importlib.import_module("build_4-16_vi")
    T.combined_pred(t_vi, d_vi)     -> «vừa <triplet member> vừa <pair member>»
    T.COMBINED_NOUN / T.COMBINED_PL -> «hiện tượng vừa … vừa …» / «các hiện tượng vừa … vừa …»
    T.TIKADUKA_HEAD                 -> «<Bộ ba về X> với <bộ đôi về Y>» (Kusalattika-sappaccayadukaṃ)

Family A (build_1-01A_vi) and the sample (build_sample_vi) are imported; their tables are extended at run time
only (nothing in their files changes). Importing this module writes nothing; run
    python -I -X utf8 -B build_4-16_vi.py
to build the chapter.
"""
import importlib
import re
import sys
import unicodedata

sys.path.insert(0, r"D:\Work\OpenPecha\abhidhamma-rails\0-INBOX\temp\pipeline\pi-7-vi-ai")
import build_sample_vi as S  # noqa: E402

A = importlib.import_module("build_1-01A_vi")
CH = "4-16-tikaduka-sappaccayaduka.md"
cap, low, join_and = S.cap, S.low, S.join_and

# ================================================================ combined categories (Tikaduka setter)
# The two members are joined by «vừa … vừa …» (pi-1 ^1-M2-4 «vừa là gốc rễ vừa có gốc rễ»: one phenomenon that is
# both). Plain stacking («hiện tượng thiện có điều kiện») is ambiguous for long members (cảm giác dễ chịu là gốc rễ)
# and wrong in the Dukatika mirror («hiện tượng có đối tượng thiện» = having a wholesome object); «và» clashes with
# the «và» of the ca … ca lists and of the members themselves. «vừa … vừa …» keeps every member verbatim from pi-1.
COMBINED_PRED = "vừa {t} vừa {d}"            # triplet member first, then pair member (Pāli order)
COMBINED_NOUN = S.CAT_NOUN                   # «hiện tượng {a}» (kusalo sappaccayo dhammo, kusalassa … dhammassa)
COMBINED_PL = S.CAT_PL                       # «các hiện tượng {a}» (plural)


def combined_pred(t, d):
    """«vừa thiện vừa có điều kiện». A pair member that is itself «vừa X vừa Y» (pi-1 «X ceva Y ca») is merged:
    «vừa bất thiện, vừa là ô nhiễm, vừa là đối tượng của ô nhiễm»."""
    if d.startswith("vừa "):
        return f"vừa {t}, " + d.replace(" vừa ", ", vừa ")
    return COMBINED_PRED.format(t=t, d=d)


# triplet members (sample CAT = pi-1 ^1-M1-1)
TRI = dict(S.CAT)
# pair members of this chapter (pi-1 matrix ^1-M2-7 … ^1-M2-13, after «Các hiện tượng »)
PAIR = {
    "sappaccaya": "có điều kiện", "appaccaya": "không có điều kiện",
    "saṅkhata": "do điều kiện tạo thành", "asaṅkhata": "không do điều kiện tạo thành",
    "sanidassana": "thấy được", "anidassana": "không thấy được",
    "sappaṭigha": "có tính va chạm", "appaṭigha": "không có tính va chạm",
    "rūpī": "thuộc vật chất", "arūpī": "phi vật chất",
    "lokiya": "thuộc thế gian", "lokuttara": "vượt thế gian",
    # pi-1 «mà một loại thức nào đó có thể / không thể nhận biết» is a relative clause; inside «vừa … vừa …» and
    # the frame «Tùy thuộc vào A mà B …» it becomes the same words as a predicate:
    "kenaci viññeyya": "có thể được một loại thức nào đó nhận biết",
    "nakenaci viññeyya": "không thể được một loại thức nào đó nhận biết",
}
# case forms: acc, nom, gen/dat, acc + ca
A_FORMS = ("aṃ", "o", "assa", "añca")
I_FORMS = {"rūpī": ("rūpiṃ", "rūpī", "rūpissa", "rūpiñca"), "arūpī": ("arūpiṃ", "arūpī", "arūpissa", "arūpiñca")}
CASES = ("acc", "nom", "gen", "acc")


def _forms(stem):
    if stem in I_FORMS:
        return I_FORMS[stem]
    return tuple(stem + f for f in A_FORMS)


TRI_FORM = {}
for _c in TRI:
    for _f, _case in zip(_forms(_c[:-1] if _c.endswith("a") else _c), CASES):
        TRI_FORM[_f] = (_c, _case)
PAIR_FORM = {}
for _p in PAIR:
    _words = _p.split()
    _last = _words[-1]
    _st = _last if _last in I_FORMS else _last[:-1]
    for _f, _case in zip(_forms(_st), CASES):
        PAIR_FORM[" ".join(_words[:-1] + [_f])] = (_p, _case)


def comb_list(text, case):
    """'Kusalaṃ sappaccayañca abyākataṃ sappaccayañca' / 'kusalo kenaci viññeyyo ca abyākato kenaci viññeyyo ca'
    -> «hiện tượng vừa … vừa … và hiện tượng vừa … vừa …»"""
    toks = text.split()
    items, i = [], 0
    while i < len(toks):
        t = low(toks[i])
        if t == "ca":
            i += 1
            continue
        if t not in TRI_FORM or TRI_FORM[t][1] != case:
            raise ValueError(f"unknown triplet word {toks[i]!r} ({case}) in {text!r}")
        tri = TRI_FORM[t][0]
        j = i + 1
        while j < len(toks) and low(toks[j]) != "ca" and low(toks[j]) not in TRI_FORM:
            j += 1
        pw = " ".join(toks[i + 1:j])
        if pw not in PAIR_FORM or PAIR_FORM[pw][1] != case:
            raise ValueError(f"unknown pair words {pw!r} ({case}) in {text!r}")
        items.append(COMBINED_NOUN.format(a=combined_pred(TRI[tri], PAIR[PAIR_FORM[pw][0]])))
        i = j
    return join_and(items)


# ================================================================ headings
TIKADUKA_HEAD = "{t} với {d}"                  # Kusalattika-sappaccayadukaṃ (terms: X-Ydukaṃ «… với …»)
DUKA_X = {   # matrix pair word for «Bộ đôi về …» (pi-1 member wording as «những gì …», as the sample's TIKA_X)
    "sappaccaya": "những gì có điều kiện", "saṅkhata": "những gì do điều kiện tạo thành",
    "sanidassana": "những gì thấy được", "sappaṭigha": "những gì có tính va chạm",
    "rūpī": "những gì thuộc vật chất",
    "lokiya": "thế gian",                      # pi-2 ^2-18-10-7-0 Lokiyadukaṃ «Bộ đôi về thế gian»
    "kenaciviññeyya": "những gì một loại thức nào đó có thể nhận biết",
}
PADA_X = {"Lokuttara": PAIR["lokuttara"]}      # Lokuttarapadaṃ = «Thuật ngữ vượt thế gian» (sample PADA)


def duka_name(x):
    return S.DUKA_NAME.format(x=DUKA_X[x])


def tikaduka_name(text):
    """'Kusalattika-sappaccayadukaṃ' -> «Bộ ba về thiện với bộ đôi về những gì có điều kiện»"""
    m = re.fullmatch(r"(?P<t>\S+?)t?tika-(?P<d>\S+)dukaṃ", text)
    if not m:
        return None
    return TIKADUKA_HEAD.format(t=S.translate_heading_text(m["t"] + "ttikaṃ"), d=low(duka_name(m["d"])))


def heading(text):
    if text.startswith("*") and text.endswith("*"):
        return "*" + heading(text[1:-1]) + "*"
    m = re.fullmatch(r"(?P<num>\d+-\d+\. )(?P<t>.+)", text)            # «1-7. …» digits stay
    if m:
        return m["num"] + heading(m["t"])
    if text == "Paṭiccavārādi":
        return S.ADI.format(x=S.SECTION["Paṭiccavāro"])             # terms «Mục về sự tùy thuộc và các mục khác»
    if text == "Hetuārammaṇapaccayādi":
        return S.ADI.format(x=cap(S.cond_name("hetu")) + ", " + S.cond_name("ārammaṇa"))
        # «Điều kiện gốc rễ, điều kiện đối tượng và các mục khác» (comma, so that «và» stays single)
    t = tikaduka_name(text)
    if t:
        return t
    m = re.fullmatch(r"(?P<x>\S+)padaṃ", text)
    if m and m["x"] in PADA_X:
        return S.PADA.format(x=PADA_X[m["x"]])
    text = re.sub(r" –(?=\S)", " – ", text)                          # «Paccanīyaṃ –nahetupaccayo»: space slip
    return A.translate_heading(text)


# ================================================================ notes (extend family A at run time)
SAHAJATA_ADI = (f"Cả {low(S.SECTION['Sahajātavāro'])}… lẫn {low(S.SECTION['Sampayuttavāro'])} đều giống như "
                f"{low(S.SECTION['Paṭiccavāro'])}")
# (Sahajātavārampi…pe… sampayuttavārampi paṭiccavārasadisaṃ) (= family A «(Cả … lẫn … đều giống như …)»)
SABBATTHA_IN = (f"Cả trong {low(S.SECTION['Sahajātavāro'])}… lẫn trong {low(S.SECTION['Pañhāvāro'])}, "
                f"{A.SABBATTHA_EKAM}")
# (Sahajātavārepi…pe… pañhāvārepi sabbattha ekaṃ.)
YATHA_KUSALA_PANHA = A.YATHA.format(x=f"{low(S.SECTION['Pañhāvāro'])} trong "
                                      f"{low(S.translate_heading_text('Kusalattikaṃ'))}", s="")[1:-2]
# (Yathā kusalattike pañhāvāraṃ, evaṃ vitthāretabbaṃ.) (= family A YATHA)
SAMKHITTA_LOW = low(A.SAMKHITTA[:-1])          # (saṃkhittaṃ) inside a line = «(đã được tóm lược)»
NOTES = {
    "saṃkhittaṃ": SAMKHITTA_LOW, "saṃkhittaṃ.": SAMKHITTA_LOW + ".",
    "Sahajātavārampi…pe… sampayuttavārampi paṭiccavārasadisaṃ.": SAHAJATA_ADI + ".",
    "Sahajātavārampi…pe… sampayuttavārampi paṭiccavārasadisaṃ": SAHAJATA_ADI,
    "Sahajātavārepi…pe… pañhāvārepi sabbattha ekaṃ.": SABBATTHA_IN + ".",
    "Yathā kusalattike pañhāvāraṃ, evaṃ vitthāretabbaṃ.": YATHA_KUSALA_PANHA + ".",
    "Yathā kusalattike pañhāvāraṃ, evaṃ vitthāretabbaṃ": YATHA_KUSALA_PANHA,
    "sappaccayadukasadisaṃ": f"giống như {low(duka_name('sappaccaya'))}",
    "kenaciviññeyyasadisaṃ": f"giống như phần về {DUKA_X['kenaciviññeyya']}",
}
A.NOTE_INNER_EXACT.update(NOTES)
A.NUM.update({"dasa", "terasa", "pannarasa"})   # count words of this chapter (A.NUM stops at nava)
S.NUMW.setdefault("pannarasa", "mười lăm")      # 15 (S.NUMW stops at terasa)

# ================================================================ body sentences
SLIPS = [
    # ^7-50-30: full stop after «hetupaccayā» missing, «(saṃkhittaṃ.)» lower-case: rendered as meant
    ("uppajjati hetupaccayā (1) (saṃkhittaṃ.)", "uppajjati hetupaccayā. (1) (Saṃkhittaṃ.)"),
]
FRAME_RE = re.compile(r"(?P<a>.+?) dhammaṃ paṭicca (?P<b>.+?) (?:dhammo|dhammā) (?:uppajjati|uppajjanti) "
                      r"(?P<c>\S+paccayā…?)")
PANHA_RE = re.compile(r"(?P<s>.+?) dhammo (?P<o>.+?) dhammassa (?P<k>\S+)paccayena paccayo(?P<ell>…)?")
NOTE_TAIL = re.compile(r"(?P<body>.+?) \((?P<n>[^()]+)\)")


def body_sentence(s):
    s = s.strip()
    if re.fullmatch(r"\(\d+\)", s):
        return s
    if s.startswith("("):
        return A.note(s)
    core = s[:-1] if s.endswith(".") else s
    tail = ""
    m = NOTE_TAIL.fullmatch(core)
    if m:                                                   # «… hetupaccayā (saṃkhittaṃ)» / «… tīṇi (saṃkhittaṃ)»
        core, tail = m["body"], " (" + A.note_inner(m["n"]) + ")"
    count = ""
    m = re.fullmatch(r"(?P<c>.+…) (?P<n>\S+)", core)        # «…paccayā… tīṇi» / «…paccayo… tīṇi»
    if m and m["n"] in S.NUMW:
        core, count = m["c"], " " + S.NUMW[m["n"]] + " trường hợp"     # = A.TINI / 2-09 COUNT_CASES
    m = FRAME_RE.fullmatch(core)
    if m:
        out = S.FRAME.format(a=comb_list(m["a"], "acc"), b=comb_list(m["b"], "nom"), c=A.cond_chain(m["c"]))
    else:
        m = PANHA_RE.fullmatch(core)
        if not m:
            raise ValueError(f"unmatched sentence: {s!r}")
        k = low(m["k"])
        out = cap(S.GIVES.format(s=comb_list(m["s"], "nom"), x=S.COND[k],
                                 o=S._dat([comb_list(m["o"], "gen")]))) + (m["ell"] or "")
    return out + count + tail + "."


def body_line(t):
    for a, b in SLIPS:
        t = t.replace(a, b)
    return " ".join(body_sentence(x) for x in A.split_sents(t.strip()))


CLOSE = "{x} " + S.NITTHITA + "."               # Kusalattikacūḷantaradukaṃ niṭṭhitaṃ.
CLOSE_X = {"Kusalattikacūḷantaradukaṃ":
           TIKADUKA_HEAD.format(t=S.translate_heading_text("Kusalattikaṃ"),
                                d=low(S.translate_heading_text("Cūḷantaradukaṃ")))}


def text_line(t):
    m = re.fullmatch(r"(?P<x>\S+) niṭṭhitaṃ\.", t)
    if m:
        return CLOSE.format(x=CLOSE_X[m["x"]])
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


# ================================================================ cross-book asserts
CROSS_BOOK = [
    ("Các hiện tượng có điều kiện.", 1), ("Các hiện tượng không có điều kiện.", 1),
    ("Các hiện tượng do điều kiện tạo thành.", 1), ("Các hiện tượng không do điều kiện tạo thành.", 1),
    ("Các hiện tượng thấy được.", 1), ("Các hiện tượng không thấy được.", 1),
    ("Các hiện tượng có tính va chạm.", 1), ("Các hiện tượng không có tính va chạm.", 1),
    ("Các hiện tượng thuộc vật chất.", 1), ("Các hiện tượng phi vật chất.", 1),
    ("Các hiện tượng thuộc thế gian.", 1), ("Các hiện tượng vượt thế gian.", 1),
    ("mà một loại thức nào đó có thể nhận biết", 1), ("mà một loại thức nào đó không thể nhận biết", 1),
    ("vừa là gốc rễ vừa có gốc rễ", 1), ("Bộ đôi về thế gian", 2), ("Bộ đôi xen giữa nhỏ", 1),
    ("đã hoàn tất", 1), ("giống như", 6),
]


def check_cross_book():
    texts = {b: "\n".join(p.read_text(encoding="utf-8") for p in sorted(S.RAILS_DIR[b].glob("*.md")))
             for b in {b for _, b in CROSS_BOOK}}
    missing = [(s, b) for s, b in CROSS_BOOK if s not in texts[b]]
    for s, b in missing:
        print(f"CROSS-BOOK MISSING in pi-{b}: {s}")
    assert not missing, f"{len(missing)} cross-book strings not found"
    print(f"4-16 cross-book asserts: {len(CROSS_BOOK)} strings found")


def main():
    S.check_cross_book()
    A.check_cross_book()
    check_cross_book()
    pali, text = build()
    assert len(text.split("\n")) == len(pali)
    probs = S.check_lines(pali, text, CH)
    for p, v in zip([x for x in pali if x.strip()], [x for x in text.split("\n") if x.strip()]):
        if p.count("…pe…") + p.replace("…pe…", "").count("…") != v.count("…"):
            probs.append(f"ellipsis count differs: {v[:70]!r}")
    for p in probs:
        print("PROBLEM", p)
    assert not probs, f"{len(probs)} problems"
    S._write(S.OUT_DIR / CH, text)
    segs = len(re.findall(r"\^[0-9A-Za-z-]+\s*$", text, flags=re.M))
    print(f"wrote {CH}: {len(text.splitlines())} lines, {segs} segments; line checks OK")


if __name__ == "__main__":
    main()
