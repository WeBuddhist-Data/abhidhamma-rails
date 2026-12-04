# -*- coding: utf-8 -*-
"""pi-7 Vietnamese zero-shot builder for 2-09-hinattika.md (Hīnattikaṃ).

Frames: build_sample_vi (approved sample + 1-01 preview), used verbatim. Triplet members from pi-1
(^1-M1-14: hīnā / majjhimā / paṇītā dhammā = Các hiện tượng thấp kém / trung bình / ưu việt).
New frames of this chapter are listed in notes-2-09.md.

Importing writes nothing; run  python -I -X utf8 -B build_2-09_vi.py  to build the chapter.
"""
import re
import sys
import unicodedata

sys.path.insert(0, r"D:\Work\OpenPecha\abhidhamma-rails\0-INBOX\temp\pipeline\pi-7-vi-ai")
import build_sample_vi as S  # noqa: E402

CH = "2-09-hinattika.md"

# ---------------------------------------------------------------- triplet members (pi-1 ^1-M1-14)
CAT = {"hīna": "thấp kém", "majjhima": "trung bình", "paṇīta": "ưu việt"}
ACC = {"hīnaṃ": "hīna", "majjhimaṃ": "majjhima", "paṇītaṃ": "paṇīta",
       "hīnañca": "hīna", "majjhimañca": "majjhima", "paṇītañca": "paṇīta"}
NOM = {"hīno": "hīna", "majjhimo": "majjhima", "paṇīto": "paṇīta"}
X_ADJ = {"hīnaṃ": CAT["hīna"], "hīne": CAT["hīna"], "majjhimaṃ": CAT["majjhima"], "majjhime": CAT["majjhima"],
         "paṇītaṃ": CAT["paṇīta"], "paṇīte": CAT["paṇīta"]}

# ---------------------------------------------------------------- new frames (notes-2-09.md)
COUNT_CASES = "{n} trường hợp"            # "…pe… tīṇi." (count after an abbreviated frame) -> «… ba trường hợp.»
TIKA_SADISA = "({x} nên được trình bày chi tiết{full}, giống như {y}.)"
# (Xttikaṃ Yttikasadisaṃ vitthāretabbaṃ paripuṇṇaṃ.)
PARIPUNNA = " đầy đủ"                     # paripuṇṇaṃ (pi-2 / pi-4 «đầy đủ»)
TIKA_END = "{x} " + S.NITTHITA + "."      # Xttikaṃ niṭṭhitaṃ.

CROSS_BOOK = [
    ("Các hiện tượng thấp kém", 1), ("Các hiện tượng trung bình", 1), ("Các hiện tượng ưu việt", 1),
    ("những hiện tượng này thấp kém", 1), ("những hiện tượng này trung bình", 1),
    ("những hiện tượng này ưu việt", 1), ("đầy đủ", 2), ("đầy đủ", 4), ("đã hoàn tất", 1),
    ("bị phiền não làm vẩn đục", 1),
]


def cats_vi(words, table):
    cats = [table[S.low(w)] for w in words if w != "ca"]
    return S.join_and(S.CAT_NOUN.format(a=CAT[c]) for c in cats)


def x_phrase(text):
    text = text.strip()
    if text.endswith(" ca") and " ca " in text:                # A ca B ca
        return S.join_and(x_phrase(p) for p in text[:-3].split(" ca "))
    for adj in sorted(X_ADJ, key=len, reverse=True):
        if text.startswith(adj + " "):
            return f"{S.X_NP[text[len(adj) + 1:]]} {X_ADJ[adj]}"
    if text in S.X_NP:
        return S.X_NP[text]
    raise ValueError(f"unknown dependency phrase: {text!r}")


def dist_item(item):
    """'X paṭicca Y' -> S.DIST; bare accusative 'X' (paṭicca left out by …pe…) -> S.PATICCA; a bare
    'paṭisandhikkhaṇe' -> S.PATISANDHI."""
    item = item.strip()
    if item in S.PRE:
        return S.PRE[item]
    m = re.fullmatch(r"(?P<x>.+?) paṭicca (?P<y>.+)", item)
    if m:
        return S.DIST.format(y=S.y_phrase(m["y"]), x=x_phrase(m["x"]))
    return S.PATICCA.format(a=x_phrase(item))


def piece(text):
    return ", ".join(dist_item(i) for i in text.split(", "))


def group(text):
    """Pieces cut by '…pe…' -> '…' at the same spot, spacing kept as in the Pāli."""
    out = []
    for i, p in enumerate(text.split("…pe…")):
        s = ("…" if i else "") + (" " if p.startswith(" ") else "")
        out.append(s + (piece(p.strip()) if p.strip() else ""))
    return "".join(out)


def distribution(text):
    return "; ".join(group(g) for g in text.split("; "))


FRAME_RE = re.compile(r"(?P<a>.+?) dhammaṃ paṭicca (?P<b>.+?) (?:dhammo|dhammā) (?:uppajjati|uppajjanti) "
                      r"(?P<c>\S+paccayā)(?P<rest>.*)")


def frame_sentence(s):
    m = FRAME_RE.fullmatch(s)
    if not m:
        raise ValueError(f"unmatched frame: {s!r}")
    head = S.FRAME.format(a=cats_vi(m["a"].split(), ACC), b=cats_vi(m["b"].split(), NOM),
                          c=S.cond_chain(m["c"]))
    rest = m["rest"]
    m2 = re.fullmatch(r"… (?P<n>\S+)\.", rest)                  # hetupaccayā… tīṇi.
    if m2:
        return head + "… " + COUNT_CASES.format(n=S.NUMW[m2["n"]]) + "."
    m2 = re.fullmatch(r" – (?P<d>.+)", rest)
    if not m2:
        raise ValueError(f"unmatched frame rest: {rest!r}")
    d = m2["d"]
    if d.endswith("…pe…."):
        return head + " – " + distribution(d[:-1])               # ends in «…», no full stop
    assert d.endswith("."), d
    return head + " – " + distribution(d[:-1]) + "."


def tika_vi(word):
    return S.translate_heading_text(S.cap(word))


def body_line(t):
    m = re.fullmatch(r"\((?P<x>\S+) (?P<y>\S+)sadisaṃ vitthāretabbaṃ(?P<p> paripuṇṇaṃ)?\.\)", t)
    if m:
        return TIKA_SADISA.format(x=tika_vi(m["x"]), full=PARIPUNNA if m["p"] else "",
                                  y=S.low(tika_vi(m["y"] + "ṃ")))
    m = re.fullmatch(r"(?P<x>\S+ttikaṃ) niṭṭhitaṃ\.", t)
    if m:
        return TIKA_END.format(x=tika_vi(m["x"]))
    m = re.fullmatch(r"(?P<s>.+?)(?P<n> \(\d+\))?", t)
    return frame_sentence(m["s"]) + (m["n"] or "")


def translate_line(line):
    m = S.LINE_RE.match(line)
    h, t, sid = m["h"] or "", m["t"], m["id"] or ""
    if h:
        return h + S.translate_heading_text(t) + sid
    return body_line(t) + sid


def build():
    lines = S.read_pali(CH).splitlines()
    out = [translate_line(l) if l.strip() else "" for l in lines]
    text = "\n".join(out).rstrip("\n") + "\n"
    return lines, unicodedata.normalize("NFC", re.sub(r"\n{3,}", "\n\n", text))


def check_cross_book():
    texts = {b: "\n".join(p.read_text(encoding="utf-8") for p in sorted(S.RAILS_DIR[b].glob("*.md")))
             for b in {b for _, b in CROSS_BOOK}}
    missing = [(s, b) for s, b in CROSS_BOOK if s not in texts[b]]
    for s, b in missing:
        print(f"CROSS-BOOK MISSING in pi-{b}: {s}")
    assert not missing, f"{len(missing)} cross-book strings not found"
    print(f"cross-book asserts: {len(CROSS_BOOK)} strings found")


def main():
    S.check_cross_book()
    check_cross_book()
    pali, text = build()
    probs = S.check_lines(pali, text, CH)
    # the abbreviated frame (^7-15-3) must keep its Pāli ellipsis count
    for p, v in zip([l for l in pali if l.strip()], [l for l in text.splitlines() if l.strip()]):
        if p.count("…pe…") + p.replace("…pe…", "").count("…") != v.count("…"):
            probs.append(f"ellipsis count differs: {v[:60]!r}")
    for p in probs:
        print("PROBLEM", p)
    assert not probs, f"{len(probs)} problems"
    S._write(S.OUT_DIR / CH, text)
    segs = len(re.findall(r"\^[0-9A-Za-z-]+\s*$", text, flags=re.M))
    print(f"wrote {CH}: {len(text.splitlines())} lines, {segs} segments; line checks OK")


if __name__ == "__main__":
    main()
