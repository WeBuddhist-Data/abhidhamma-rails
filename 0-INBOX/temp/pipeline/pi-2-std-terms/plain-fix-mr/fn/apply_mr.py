"""DRY RUN of the Marathi pi-2 footnotes (footnote-list-mr.md, draft): the marker right after the listed word at its first
running-text line in the listed block, labels [^fN] in reading order, the definitions at the end of the book (the last block
of 18-dhammahadayavibhango.md, after a blank line), as the Hindi apply.py. Every note must be placed exactly once.
Writes ../out-pi1-fn/ (a staging copy; never the chapters in use). usage: apply_mr.py [--write]"""
import sys, re, pathlib
FN = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(FN.parents[1] / "mr"))
from common import load, save, mask, L
SRC, DST = FN.parent / "out-pi1", FN.parent / "out-pi1-fn"
rows = []
for line in (FN / "footnote-list-mr.md").read_text(encoding="utf-8").split("\n"):
    m = re.match(r"\| f\d+ \| \^(\S+) \| (.+?) \| (.+?) \| (.+) \|$", line)
    if m:
        rows.append((m.group(1), m.group(2), m.group(4)))
N = len(rows)
data = load(SRC)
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
assert n == N and sorted(order) == list(range(N))
defs = "\n".join(f"[^f{i}]: {rows[k][2]}" for i, k in enumerate(order, 1))
ch, bl, tail = data[-1]
assert ch == "18-dhammahadayavibhango" and not tail.strip()
bl[-1][1] = bl[-1][1].rstrip("\n") + "\n\n" + defs + "\n"
print("placed", n, "; first", rows[order[0]][:2], "; last", rows[order[-1]][:2])
if "--write" in sys.argv:
    save(data, DST); print("written", DST)
