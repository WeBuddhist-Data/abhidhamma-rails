"""Every cut that fix_align.py moved, next to its Pāli cut: the words before and after. usage: show_changed.py <note> <fixed> --pali <root>"""
import sys, re
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import align_check as A
M = A.M
pali = {ids[-1]: p for ids, p in A.units(A.PALI)}
b = {ids[-1]: p for ids, p in A.units(Path(sys.argv[1]))}
a = {ids[-1]: p for ids, p in A.units(Path(sys.argv[2]))}
cl = lambda s: re.sub(r"\s+", " ", s.replace("\n", " / ")).strip()
for i in a:
    if a[i] == b[i]:
        continue
    P, O, N = pali[i].split(M), b[i].split(M), a[i].split(M)
    for k in range(len(N) - 1):
        if O[:k + 1] != N[:k + 1] and len("".join(O[:k + 1])) != len("".join(N[:k + 1])):
            print(f"{i} cut {k + 1}/{len(N) - 1}\n  P   {cl(P[k])[-48:]} | {cl(P[k + 1])[:36]}\n  old {cl(O[k])[-48:]} | {cl(O[k + 1])[:36]}\n  new {cl(N[k])[-48:]} | {cl(N[k + 1])[:36]}")
