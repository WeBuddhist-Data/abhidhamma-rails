"""Piece ends of one segment beside the Pāli's. usage: ends.py <note> <id> <from> <to> --pali <root>"""
import sys, re
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import align_check as A
M = A.M
cl = lambda s: re.sub(r"\s+", " ", re.sub(r"\[\^[^\]]+\]", "", s)).strip()
P = {i[-1]: p for i, p in A.units(A.PALI)}; T = {i[-1]: p for i, p in A.units(Path(sys.argv[1]))}
u = sys.argv[2]; a, b = int(sys.argv[3]), int(sys.argv[4])
p, t = P[u].split(M), T[u].split(M)
for k in range(a, min(b, len(p) - 1) + 1):
    print(f"{u} {k:2} {cl(p[k])[-44:]:44} | {cl(t[k])[-52:]}")
