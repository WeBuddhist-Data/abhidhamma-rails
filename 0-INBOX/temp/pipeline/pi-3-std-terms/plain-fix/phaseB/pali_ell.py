"""Pieces end where the Pāli pieces end, by the list items: where a segment has as many words ending in «…» as its
Pāli (a bare «…» not counted), a cut that follows the Pāli's r-th such word goes after our r-th one (ell.targets).
Other cuts stay; a segment whose cuts would fall out of order is left as it is. usage: pali_ell.py <in> <out>"""
import re, sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from midcheck import M
from ell import cutidx, targets
t = open(sys.argv[1], encoding="utf-8").read()
head, body = t.split("\n---\n", 1)
paras = body.split("\n\n"); nseg = nmov = 0; skip = []; log = []
for n, p in enumerate(paras):
    m = re.search(r" \^([\w-]+)$", p)
    if not m or p.startswith(("#", "![[", "[^")) or M not in p:
        continue
    i = m.group(1)
    tg = targets(i, p)
    if not tg:
        continue
    clean, tk, cuts = cutidx(p)
    new = list(cuts)
    for k, j in tg.items():
        new[k] = j
    if new == cuts:
        continue
    if new != sorted(set(new)) or new[-1] > len(tk) - 2:
        skip.append(i); continue
    s = clean
    for j in sorted(new, reverse=True):
        e = tk[j][1]; s = s[:e] + M + s[e:]
    assert s.replace(M, "") == clean and s.count(M) == p.count(M)
    paras[n] = s; nseg += 1; k = sum(a != b for a, b in zip(new, cuts)); nmov += k; log.append(f"{i}: {k}")
res = head + "\n---\n" + "\n\n".join(paras)
assert res.replace(M, "") == t.replace(M, "") and res.count(M) == t.count(M)
open(sys.argv[2], "w", encoding="utf-8", newline="").write(res)
print(f"segments changed {nseg}, cuts moved {nmov}, left (order) {skip}")
open(sys.argv[2] + ".log", "w", encoding="utf-8").write("\n".join(log) + "\n")
