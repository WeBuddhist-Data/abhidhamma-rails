"""Ellipsis anchors: where a segment has as many words ending in «…» as its Pāli, a Pāli cut after the r-th such word
corresponds to a cut after our r-th one. ell.py <track>: how many of the track's cuts agree / differ."""
import re, sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from midcheck import segs, M, pali
LB = re.compile(r"\[\^[^\]]+\]")
def toks(clean):
    return [(x.start(), x.end()) for x in re.finditer(r"[^ \n]+", clean)]
def cutidx(p):
    clean = p.replace(M, ""); tk = toks(clean); ep = {b: k for k, (a, b) in enumerate(tk)}
    c, acc = [], 0
    for part in p.split(M)[:-1]:
        acc += len(part); c.append(ep[acc])
    return clean, tk, c
def ellwords(clean, tk):
    return [k for k, (a, b) in enumerate(tk) if LB.sub("", clean[a:b]).endswith("…") and LB.sub("", clean[a:b]).strip("…")]
def targets(pid, p):
    """{cut index: wanted token index} for the cuts that fall after an ellipsis word in the Pāli, or None"""
    pc, ptk, pcuts = cutidx(pali[pid]); pe = ellwords(pc, ptk)
    clean, tk, cuts = cutidx(p); te = ellwords(clean, tk)
    if len(pe) != len(te) or not pe:
        return None
    out = {}
    for k, j in enumerate(pcuts):
        if j in pe:
            out[k] = te[pe.index(j)]
    return out
if __name__ == "__main__":
    agree = differ = nseg = 0; dl = []
    for i, p in segs(sys.argv[1]).items():
        if M not in p: continue
        t = targets(i, p)
        if t is None: continue
        nseg += 1
        _, _, cuts = cutidx(p)
        for k, j in t.items():
            if cuts[k] == j: agree += 1
            else: differ += 1; dl.append(i)
    print(f"segments with equal ellipsis counts {nseg}; ellipsis cuts agree {agree}, differ {differ}", sorted(set(dl))[:30])
