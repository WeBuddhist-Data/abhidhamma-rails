"""A cut that the carry-over (add_markers.py, proportional) put mid-phrase where the Pāli piece of the same index ends a
clause moves to the nearest clause end of the same segment (the word before it ends in punctuation or «…»; one with the Pāli piece's own final punctuation
first), between the neighbouring cuts; ties go to the later word. Nothing else changes; marker counts kept.
usage: snap.py <in> <out>"""
import re, sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from midcheck import segs, ends, clause, M, pali   # noqa: E402  (midcheck prints nothing on import without argv[1])
src, dst = sys.argv[1], sys.argv[2]
t = open(src, encoding="utf-8").read()
head, body = t.split("\n---\n", 1)
paras = body.split("\n\n"); moved = []
for n, p in enumerate(paras):
    m = re.search(r" \^([\w-]+)$", p)
    if not m or p.startswith(("#", "![[", "[^")) or M not in p:
        continue
    i = m.group(1)
    clean = p.replace(M, "")
    toks = [(x.start(), x.end()) for x in re.finditer(r"[^ \n]+", clean)]
    endpos = {b: k for k, (a, b) in enumerate(toks)}
    cuts, acc = [], 0
    for part in p.split(M)[:-1]:
        acc += len(part); cuts.append(endpos[acc])
    pe = ends(pali[i]); changed = False
    for k in range(len(cuts)):
        w = re.sub(r"\[\^[^\]]+\]", "", clean[toks[cuts[k]][0]:toks[cuts[k]][1]])
        if not (clause(pe[k]) and not clause(w)):
            continue
        lo = cuts[k - 1] + 1 if k else 0
        hi = cuts[k + 1] - 1 if k + 1 < len(cuts) else len(toks) - 2
        cand = [j for j in range(lo, hi + 1) if clause(re.sub(r"\[\^[^\]]+\]", "", clean[toks[j][0]:toks[j][1]]))]
        if not cand:
            continue
        same = [j for j in cand if re.sub(r"\[\^[^\]]+\]", "", clean[toks[j][0]:toks[j][1]])[-1:] == pe[k][-1:]]
        j = min(same or cand, key=lambda j: (abs(j - cuts[k]), -j))   # the Pāli's own punctuation first
        moved.append((i, k, w, clean[toks[j][0]:toks[j][1]], j - cuts[k])); cuts[k] = j; changed = True
    if changed:
        s = clean
        for j in sorted(cuts, reverse=True):
            e = toks[j][1]; s = s[:e] + M + s[e:]
        assert s.replace(M, "") == clean and s.count(M) == p.count(M)
        paras[n] = s
res = head + "\n---\n" + "\n\n".join(paras)
assert res.replace(M, "") == t.replace(M, "") and res.count(M) == t.count(M)
open(dst, "w", encoding="utf-8", newline="").write(res)
print("moved", len(moved))
for x in moved:
    print("  ", *x)
