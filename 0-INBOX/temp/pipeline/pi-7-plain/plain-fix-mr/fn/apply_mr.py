"""(pi-7 copy, 2026-12-08: last chapter 5-20-paccaniyanuloma-dukaduka.) (pi-6 copy, 2026-12-07: last chapter 10-13-indriyayamaka.) pi-5 copy (2026-12-07) of ../../../pi-4-std-terms/plain-fix-mr/fn/apply_mr.py (last chapter 10-13-indriyayamaka). Place the Marathi footnotes (rows-mr.tsv from list_mr.py; the optional ones only with --optional) in a copy of the draft:
out-pi1/ -> out-pi1-fn/. The marker right after the listed word, at its first use in a running-text line of the listed
block; labels [^fN] numbered in reading order; the definitions at the end of the book (end of 11-dasakapuggalapannatti.md, after
a blank line), as pi-1 / pi-2. Every note must be placed exactly once. Copied from ../../plain-fix/fn/apply.py (Hindi) and adapted:
the word may be a hyphenated compound, the marker after the whole compound.
usage: apply.py [--optional] [--write]"""
import sys, re, csv, pathlib
FN = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(FN.parent))
from common import load, save, mask
L = r"ऀ-ॣॱ-ॿ"
IN, OUT = FN.parent / "out-pi1", FN.parent / "out-pi1-fn"
rows = [(r["block"], r["word"], r["text"]) for r in csv.DictReader(open(FN / "rows-mr.tsv", encoding="utf-8"), delimiter="\t")
        if "optional" not in r["source"] or "--optional" in sys.argv]
N = len(rows)
data = load(IN)
assert not any("[^f" in c for _, bl, _ in data for _, c in bl), "markers already present"
where = {b[0]: b for _, bl, _ in data for b in bl}
for k, (bid, word, _) in enumerate(rows):
    b = where[bid]
    m, restore = mask(b[1])
    lines = m.split("\n"); done = False
    rx = re.compile(r"(?<![" + L + r"-])" + re.escape(word) + r"(?![" + L + r"-])")
    for i, ln in enumerate(lines):
        if ln.lstrip().startswith(("#", "![[")):
            continue
        x = rx.search(ln)
        if x:
            lines[i] = ln[:x.end()] + f"[^K{k}]" + ln[x.end():]; done = True; break
    assert done, (bid, word)
    b[1] = restore("\n".join(lines))
n = 0; order = []
for ch, bl, _ in data:
    for b in bl:
        def num(x):
            global n
            n += 1; order.append(int(x.group(1))); return f"[^f{n}]"
        b[1] = re.sub(r"\[\^K(\d+)\]", num, b[1])
assert n == N and sorted(order) == list(range(N)), (n, N)
defs = "\n".join(f"[^f{i}]: {rows[k][2]}" for i, k in enumerate(order, 1))
ch, bl, tail = data[-1]
assert ch == "5-20-paccaniyanuloma-dukaduka" and not tail.strip(), (ch, tail[:40])
bl[-1][1] = bl[-1][1].rstrip("\n") + "\n\n" + defs + "\n"
print("placed", n, "; first", rows[order[0]][:2], "; last", rows[order[-1]][:2],
      "; list order kept" if order == list(range(N)) else "; ORDER differs from the list")
if "--write" in sys.argv:
    save(data, OUT); print("written", OUT)
