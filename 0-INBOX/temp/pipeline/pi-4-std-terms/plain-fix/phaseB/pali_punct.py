"""Pieces end where the Pāli pieces end, by sentence ends: for «?» and then for the full stop (Pāli «.», Hindi «।»,
Marathi «.»; «…» excluded), where a segment has as many such words as its Pāli, a cut that follows the Pāli's r-th one
goes after our r-th one. Other cuts stay; a segment whose cuts would fall out of order is left as it is.
usage: pali_punct.py <in> <out>"""
import re, sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from midcheck import M, pali
from ell import cutidx, LB
KINDS = [("?", lambda w: w.endswith("?")),
         (".", lambda w: (w.endswith(".") and not w.endswith("…")) or w.endswith("।"))]
t = open(sys.argv[1], encoding="utf-8").read()
head, body = t.split("\n---\n", 1)
paras = body.split("\n\n"); log = []; skip = []; nmov = 0
for n, p in enumerate(paras):
    m = re.search(r" \^([\w-]+)$", p)
    if not m or p.startswith(("#", "![[", "[^")) or M not in p:
        continue
    i = m.group(1)
    pc, ptk, pcuts = cutidx(pali[i])
    clean, tk, cuts = cutidx(p)
    new = list(cuts)
    for name, f in KINDS:
        pw = [k for k, (a, b) in enumerate(ptk) if f(LB.sub("", pc[a:b]).rstrip("”’\"'"))]
        tw = [k for k, (a, b) in enumerate(tk) if f(LB.sub("", clean[a:b]).rstrip("”’\"'"))]
        if len(pw) != len(tw) or not pw:
            continue
        for k, j in enumerate(pcuts):
            if j in pw:
                new[k] = tw[pw.index(j)]
    if new == cuts:
        continue
    if new != sorted(set(new)) or new[-1] > len(tk) - 2:
        skip.append(i); continue
    s = clean
    for j in sorted(new, reverse=True):
        e = tk[j][1]; s = s[:e] + M + s[e:]
    assert s.replace(M, "") == clean and s.count(M) == p.count(M)
    paras[n] = s; k = sum(a != b for a, b in zip(new, cuts)); nmov += k; log.append(f"{i}: {k}")
res = head + "\n---\n" + "\n\n".join(paras)
assert res.replace(M, "") == t.replace(M, "") and res.count(M) == t.count(M)
open(sys.argv[2], "w", encoding="utf-8", newline="").write(res)
print(f"segments changed {len(log)}, cuts moved {nmov}, left (order) {skip}")
open(sys.argv[2] + ".log", "w", encoding="utf-8").write("\n".join(log) + "\n")
