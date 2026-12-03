"""Place the approved Hindi pi-2 footnotes (fn/footnote-list-hi.md; the user: "Drop the 2 optional", 2026-12-02: 88 notes; + upādinna, "Yes, add it": 89)
in the split chapters: the marker right after the listed word, at its first use in a running-text line of the listed block;
labels [^fN] numbered in reading order; the definitions at the end of the book (end of 18-dhammahadayavibhango.md, after a
blank line), as pi-1. Every note must be placed exactly once. usage: apply.py [--write]"""
import sys, re, pathlib
FN = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(FN.parents[1] / "hi"))
from common import load, save, mask, L
REPO = FN.parents[5]
CH = REPO / "AI_translation/hindi/pi-2-hindi-plain-rails_split_chapters"
rows = []
for line in (FN / "footnote-list-hi.md").read_text(encoding="utf-8").split("\n"):
    m = re.match(r"\| f\d+ \| \^(\S+) \| (.+?) \| (.+?) \| (.+) \|$", line)
    if m and "optional" not in m.group(3):
        rows.append((m.group(1), m.group(2), m.group(4)))
assert len(rows) == 89, len(rows)
data = load(CH)
if "--strip" in sys.argv:   # take the placed markers and the definitions out first (re-placing after a list change)
    for _, bl, _ in data:
        for b in bl:
            b[1] = re.sub(r"\n\n(?:\[\^f\d+\]: [^\n]*\n?)+", "\n", b[1]); b[1] = re.sub(r"\[\^f\d+\](?!:)", "", b[1])
    ch_, bl_, tail_ = data[-1]   # the definitions after the last block's ID line load as the chapter's tail
    assert not re.sub(r"(?:\[\^f\d+\]: [^\n]*\n?)+", "", tail_).strip(), tail_[:80]
    data[-1] = (ch_, bl_, "")
assert not any("[^f" in c for _, bl, _ in data for _, c in bl), "markers already present"
where = {b[0]: b for _, bl, _ in data for b in bl}
for k, (bid, word, _) in enumerate(rows):
    b = where[bid]
    m, restore = mask(b[1])
    lines = m.split("\n"); done = False
    rx = re.compile(r"(?<![" + L + r"-])" + re.escape(word) + r"(?![" + L + r"])")
    for i, ln in enumerate(lines):
        if ln.lstrip().startswith(("#", "![[")):
            continue
        x = rx.search(ln)
        if x:
            lines[i] = ln[:x.end()] + f"[^K{k}]" + ln[x.end():]; done = True; break
    assert done, (bid, word)
    b[1] = restore("\n".join(lines))
# number in reading order
n = 0; order = []
for ch, bl, _ in data:
    for b in bl:
        def num(x):
            global n
            n += 1; order.append(int(x.group(1))); return f"[^f{n}]"
        b[1] = re.sub(r"\[\^K(\d+)\]", num, b[1])
assert n == 89 and sorted(order) == list(range(89))
defs = "\n".join(f"[^f{i}]: {rows[k][2]}" for i, k in enumerate(order, 1))
ch, bl, tail = data[-1]
assert ch == "18-dhammahadayavibhango" and not tail.strip()
bl[-1][1] = bl[-1][1].rstrip("\n") + "\n\n" + defs + "\n"
print("placed", n, "; first", rows[order[0]][:2], "; last", rows[order[-1]][:2])
if "--write" in sys.argv:
    save(data, CH); print("written", CH)
