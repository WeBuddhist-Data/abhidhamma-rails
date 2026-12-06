"""Carry-over by ellipsis anchors (after add_markers.py): where the old track's segment and the new one have the same
number of words ending in «…» (the list items «… से…», «…पे०…»), an old cut after the r-th such word goes after the new
r-th one (difflib loses its way in the repeated list items whose words all changed). Other cuts stay. Order kept,
counts kept, text unchanged. usage: anchor.py <old marked track> <new marked> <out>"""
import re, sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from midcheck import segs, M
from ell import cutidx, ellwords
old = segs(sys.argv[1])
t = open(sys.argv[2], encoding="utf-8").read()
head, body = t.split("\n---\n", 1)
paras = body.split("\n\n"); nmov = nseg = nskip = 0; log = []
for n, p in enumerate(paras):
    m = re.search(r" \^([\w-]+)$", p)
    if not m or p.startswith(("#", "![[", "[^")) or M not in p:
        continue
    i = m.group(1)
    oc, otk, ocuts = cutidx(old[i]); oe = ellwords(oc, otk)
    clean, tk, cuts = cutidx(p); ne = ellwords(clean, tk)
    if len(oe) != len(ne) or not oe:
        continue
    new = list(cuts)
    for k, j in enumerate(ocuts):
        if j in oe:
            new[k] = ne[oe.index(j)]
    if new != sorted(set(new)) or new[-1] > len(tk) - 2:
        nskip += 1; log.append(f"skip {i} (order)"); continue
    if new != cuts:
        nseg += 1; nmov += sum(a != b for a, b in zip(new, cuts))
        s = clean
        for j in sorted(new, reverse=True):
            e = tk[j][1]; s = s[:e] + M + s[e:]
        assert s.replace(M, "") == clean and s.count(M) == p.count(M)
        paras[n] = s; log.append(f"{i}: {sum(a != b for a, b in zip(new, cuts))} cuts")
res = head + "\n---\n" + "\n\n".join(paras)
assert res.replace(M, "") == t.replace(M, "") and res.count(M) == t.count(M)
open(sys.argv[3], "w", encoding="utf-8", newline="").write(res)
print(f"segments changed {nseg}, cuts moved {nmov}, skipped {nskip}")
print("\n".join(log), file=open(sys.argv[3] + ".log", "w", encoding="utf-8"))
