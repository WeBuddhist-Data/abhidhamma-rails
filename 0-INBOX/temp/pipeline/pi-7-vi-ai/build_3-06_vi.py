# -*- coding: utf-8 -*-
"""pi-7 Vietnamese zero-shot: chapter 3-06-oghayogagocchaka.md (Oghayogagocchakaṃ, pairs 32-43).

Imports build_sample_vi (approved sample) for every shared constant and the per-line checks.
Importing writes nothing; run  python -I -X utf8 -B build_3-06_vi.py  to build the chapter file.
"""
import re
import sys
import unicodedata

sys.path.insert(0, r"D:\Work\OpenPecha\abhidhamma-rails\0-INBOX\temp\pipeline\pi-7-vi-ai")
import build_sample_vi as B  # noqa: E402

NAME = "3-06-oghayogagocchaka.md"
OUT = B.OUT_DIR / NAME

# ---------------------------------------------------------------- categories of the two gocchakas (pi-1 matrix)
# pi-1 ^1-M2-32 «Các hiện tượng là dòng lũ», ^1-M2-38 «Các hiện tượng là ách»
OGHA = "là dòng lũ"                       # ogha (pi-1)
YOGA = "là ách"                           # yoga (pi-1)
GCAT = {"oghaṃ": OGHA, "ogho": OGHA, "yogaṃ": YOGA, "yogo": YOGA}


def gcat_noun(word):
    """Oghaṃ dhammaṃ / ogho dhammo -> «hiện tượng là dòng lũ» (sample CAT_NOUN)"""
    return B.CAT_NOUN.format(a=GCAT[B.low(word)])


# ---------------------------------------------------------------- headings
DUKA_X = {"Ogha": "dòng lũ"}              # matrix pair word (pi-1 «Nhóm về dòng lũ»)
ADI_DUKANI = "Các " + "{x}"               # <X>ādidukāni -> «Các bộ đôi về X và các mục khác»


def heading(text):
    """'6-7. Oghayogagocchakaṃ' / '32-43. Oghādidukāni' (the digits stay)"""
    m = re.fullmatch(r"(?P<num>\d+(?:-\d+)?\. )(?P<t>.+)", text)
    num, t = (m["num"], m["t"]) if m else ("", text)
    m = re.fullmatch(r"(?P<x>\S+?)ādidukāni", t)       # Ogh-ādi (a + ā sandhi): stem = x + "a"
    if m and m["x"] + "a" in DUKA_X:
        x = DUKA_X[m["x"] + "a"]
        return num + ADI_DUKANI.format(x=B.low(B.ADI.format(x=B.DUKA_NAME.format(x=x))))
    return num + B.translate_heading_text(t)


# ---------------------------------------------------------------- body
BODY_RE = re.compile(r"(?P<a>\S+) dhammaṃ paṭicca (?P<b>\S+) dhammo uppajjati (?P<c>\S+?paccayā)…pe…")
ELL = "…"                                 # …pe… -> … (sample rule; «…pe….» at line end -> «…»)
# (dvepi gocchakā āsavagocchakasadisā ninnānākaraṇā)
BOTH_GOCCHAKA = "cả hai nhóm"             # dvepi gocchakā (new)
SADISA_GOCCHAKA = "đều giống như {g}"     # Xgocchakasadisā (sample «giống như»)
NINNANAKARANA = "không có sự khác biệt"   # ninnānākaraṇā (pi-6 natthi nānākaraṇaṃ «không có sự khác biệt»)
NOTE_EXACT = {
    "(dvepi gocchakā āsavagocchakasadisā ninnānākaraṇā)":
        "(" + BOTH_GOCCHAKA + " " + SADISA_GOCCHAKA.format(g=B.low(B.translate_heading_text("Āsavagocchakaṃ")))
        + ", " + NINNANAKARANA + ")",
}
CLOSE = "{x} " + B.NITTHITA + "."        # <X>gocchakaṃ niṭṭhitaṃ. (pi-1 «Phần về vật chất đã hoàn tất.»)


def body_line(t):
    m = BODY_RE.match(t)
    if m:
        out = B.FRAME.format(a=gcat_noun(m["a"]), b=gcat_noun(m["b"]), c=B.parse_abl(m["c"])) + ELL
        rest = t[m.end():]
        if rest == ".":                    # «…pe….» at line end
            return out
        m2 = re.fullmatch(r" (?P<n>\(.+\))\.", rest)
        if m2 and m2["n"] in NOTE_EXACT:
            return out + " " + NOTE_EXACT[m2["n"]] + "."
        raise ValueError(f"unknown tail: {rest!r}")
    m = re.fullmatch(r"(?P<x>\S+gocchakaṃ) niṭṭhitaṃ\.", t)
    if m:
        return CLOSE.format(x=B.translate_heading_text(m["x"]))
    raise ValueError(f"unknown line: {t!r}")


def translate_line(line):
    m = B.LINE_RE.match(line)
    h, t, sid = m["h"] or "", m["t"], m["id"] or ""
    if h:
        return h + heading(t) + sid
    return body_line(t) + sid


def build():
    lines = B.read_pali(NAME).splitlines()
    out = [translate_line(l) if l.strip() else "" for l in lines]
    text = "\n".join(out).rstrip("\n") + "\n"
    return unicodedata.normalize("NFC", re.sub(r"\n{3,}", "\n\n", text)), lines


# ---------------------------------------------------------------- cross-book asserts (strings taken from pi-1 … pi-6)
CROSS_BOOK_3_06 = [
    ("Các hiện tượng là dòng lũ", 1), ("Các hiện tượng là ách", 1),
    ("Nhóm về dòng lũ", 1), ("Nhóm về ách", 1), ("Nhóm về ô nhiễm", 1),
    ("Bộ đôi về", 2), ("mục khác", 3), ("không có sự khác biệt", 6), ("giống như", 6),
    ("đã hoàn tất.", 1), ("Tùy thuộc vào", 2),
]


def check_cross_book():
    texts = {b: "\n".join(p.read_text(encoding="utf-8") for p in sorted(B.RAILS_DIR[b].glob("*.md")))
             for b in {b for _, b in CROSS_BOOK_3_06}}
    missing = [(s, b) for s, b in CROSS_BOOK_3_06 if s not in texts[b]]
    for s, b in missing:
        print(f"CROSS-BOOK MISSING in pi-{b}: {s}")
    assert not missing, f"{len(missing)} cross-book strings not found"
    print(f"3-06 cross-book asserts: {len(CROSS_BOOK_3_06)} strings found")


def main():
    B.check_cross_book()
    check_cross_book()
    text, pali_lines = build()
    # identical Pāli frame = identical Vietnamese: both body lines share FRAME and ELL
    assert B.GOCCHAKA_X["Oghayoga"] == "dòng lũ và ách"
    probs = B.check_lines(pali_lines, text, NAME)
    for p in probs:
        print("PROBLEM", p)
    assert not probs, f"{len(probs)} line problems"
    assert len(text.splitlines()) == len(pali_lines), "line count differs"
    B._write(OUT, text)
    segs = len(re.findall(r"\^[0-9A-Za-z-]+\s*$", text, flags=re.M))
    print(f"wrote {OUT.name}: {len([l for l in text.splitlines() if l.strip()])} non-empty lines, "
          f"{len(text.splitlines())} lines, {segs} segments")
    print("line checks: OK")


if __name__ == "__main__":
    main()
