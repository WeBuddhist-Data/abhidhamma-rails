import sys; sys.path.insert(0, __import__('os').path.dirname(__file__))
from rv import *
n, on, fn = load(NOW, True); b, ob = load(BAK); p, op = load(PALI)
print(len(on), len(ob), len(op), on == ob, on == op)
bad = [i for i in on if len(lines(n[i][1])) != len(lines(p[i][1]))]
print("line-count mismatch vs pali:", len(bad), bad[:20])
badb = [i for i in on if len(lines(n[i][1])) != len(lines(b[i][1]))]
print("line-count mismatch vs backup:", len(badb), badb[:20])
from collections import Counter
print(Counter(n[i][0] for i in on))
for ch in ORDER: print(ch, repr(fn[ch][:300]))
