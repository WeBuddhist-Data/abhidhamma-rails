"""review.py [chapter] : unique token windows where agree.py changed words (stage2 → after agree), for reading."""
import sys, pathlib, re, difflib, collections
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from common import *
import agree
STRIP = re.compile("[-]")
data = load(STAGE2)
before = {b[0]: STRIP.sub("", b[1]) for _, bl, _ in data for b in bl}
agree.run(data)
chs = sys.argv[1:] or ORDER
c = collections.Counter(); first = {}
for ch, bl, _ in data:
    if ch not in chs: continue
    for i, t in bl:
        a, b = before[i].split(" "), t.split(" ")
        sm = difflib.SequenceMatcher(a=a, b=b, autojunk=False)
        for op, i1, i2, j1, j2 in sm.get_opcodes():
            if op == "equal": continue
            lo, hi = max(0, j1 - 4), min(len(b), j2 + 3)
            w = " ".join(b[lo:j1]) + " ⟦" + " ".join(a[i1:i2]) + " → " + " ".join(b[j1:j2]) + "⟧ " + " ".join(b[j2:hi])
            w = w.replace("\n", " / ")
            c[w] += 1; first.setdefault(w, i)
for w, v in sorted(c.items(), key=lambda x: (ORDER.index(next(ch for ch, bl, _ in data if any(x_[0] == first[x[0]] for x_ in bl))), -x[1])):
    print(v, first[w], w)
