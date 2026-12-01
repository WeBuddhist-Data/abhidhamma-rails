"""word diff now vs backup: writes pairs.tsv (old -> new, count, example refs)"""
import sys, re, difflib; sys.path.insert(0, __import__('os').path.dirname(__file__))
from rv import *
from collections import Counter, defaultdict
n, on = load(NOW); b, ob = load(BAK)
C = Counter(); EX = defaultdict(list); total = 0
tok = lambda s: re.findall(r"\S+", s)
for i in on:
    x, y = tok(b[i][1]), tok(n[i][1])
    sm = difflib.SequenceMatcher(None, x, y, autojunk=False)
    for op, a1, a2, b1, b2 in sm.get_opcodes():
        if op == "equal": continue
        total += 1
        k = (" ".join(x[a1:a2]), " ".join(y[b1:b2]))
        C[k] += 1
        if len(EX[k]) < 4: EX[k].append(i)
with open(HERE / "pairs.tsv", "w", encoding="utf8") as f:
    for k, v in C.most_common():
        f.write(f"{v}\t{k[0]}\t{k[1]}\t{' '.join(EX[k])}\n")
print("segments", total, "distinct", len(C))
