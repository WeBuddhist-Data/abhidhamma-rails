"""Compare two marked copies of a note: how many cuts moved, how many fall mid-phrase, and (--list) each moved cut
next to the Pāli's. usage: moved.py <before> <after> --pali <root> [--list]"""
import sys, re
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import align_check as A
from refit import cut_positions
M = A.M
old = {i[-1]: p for i, p in A.units(Path(sys.argv[1]))}; new = {i[-1]: p for i, p in A.units(Path(sys.argv[2]))}
pali = {i[-1]: p for i, p in A.units(A.PALI)}
cl = lambda s: re.sub(r"\s+", " ", re.sub(r"\[\^[^\]]+\]", "", s.replace("\n", " / "))).strip()
natural = lambda T, c: re.sub(r"\[\^[^\]]+\]$", "", T[:c])[-1:] in ",;.?।–”’\"'…:" or T[c] == "\n"
moved = mid_old = mid_new = segs = 0; out = []
for u in new:
    if new[u] == old[u]:
        continue
    segs += 1
    T = new[u].replace(M, ""); co, cn = cut_positions(old[u]), cut_positions(new[u])
    P = pali[u].replace(M, ""); cp = cut_positions(pali[u])
    for k, (a, b) in enumerate(zip(co, cn)):
        if a == b:
            continue
        moved += 1; mid_old += not natural(T, a); mid_new += not natural(T, b)
        out.append(f"{u} {k + 1}{'' if natural(T, b) else '  MID'}\n  P   {cl(P[:cp[k]][-60:])[-42:]} | {cl(P[cp[k]:cp[k] + 50])[:28]}\n"
                   f"  new {cl(T[:b][-70:])[-46:]} | {cl(T[b:b + 60])[:30]}")
print(f"{Path(sys.argv[2]).parent.name}/{Path(sys.argv[2]).name}: segments {segs}, cuts moved {moved}; mid-phrase among them: before {mid_old}, after {mid_new}")
if "--list" in sys.argv:
    print("\n".join(out))
