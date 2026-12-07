"""^4-M-7 (the Ekaka mātikā list): the ↩️ cuts put after the Pāli's items (5)(12)(21)(29)(36)(42)(47)(51) (they were
one item off, as in HEAD; the item-strict check align_check_strict.py / itemcheck.py found it). A cut is « ↩️» at the end
of an item line. track-<lg>-8.md -> track-<lg>-9.md"""
import re, sys
lg = sys.argv[1]
WANT = [5, 12, 21, 29, 36, 42, 47, 51]
t = open(f"track-{lg}-8.md", encoding="utf-8").read()
blocks = re.split(r"(\n\s*\n)", t)
i = next(k for k, b in enumerate(blocks) if re.search(r" \^4-M-7\s*$", b))
L = blocks[i].split("\n")
before = sum(l.count(" ↩️") for l in L)
was = [int(re.match(r"\((\d+)\)", l).group(1)) for l in L if l.endswith(" ↩️")]
L = [l[:-3] if l.endswith(" ↩️") else l for l in L]
assert all("↩️" not in l for l in L)
for n in WANT:
    k = [j for j, l in enumerate(L) if l.startswith(f"({n}) ")]
    assert len(k) == 1, n
    L[k[0]] += " ↩️"
assert sum(l.count(" ↩️") for l in L) == before
blocks[i] = "\n".join(L)
open(f"track-{lg}-9.md", "w", encoding="utf-8").write("".join(blocks))
print(lg, "^4-M-7 cuts after", was, "->", WANT)
