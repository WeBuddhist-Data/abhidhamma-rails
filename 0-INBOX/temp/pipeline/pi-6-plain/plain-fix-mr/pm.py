"""Pāli / Marathi side by side: for blocks whose Pāli matches PALI_RX, the Pāli windows and the Marathi windows of MR_RX.
usage: pm.py PALI_RX MR_RX [n blocks] [W]"""
import sys, re, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from common import load, SRC, pali_index
P = pali_index(); prx = re.compile(sys.argv[1]); mrx = re.compile(sys.argv[2])
n = int(sys.argv[3]) if len(sys.argv) > 3 else 6; W = int(sys.argv[4]) if len(sys.argv) > 4 else 40
k = 0
for _, bl, _ in load(SRC):
    for i, t in bl:
        p = P.get(i, "")
        if not prx.search(p): continue
        t = re.sub(r"\[[^\]]*\]", " ", t)
        print(f"## {i}  P{len(prx.findall(p))} M{len(mrx.findall(t))}")
        for x in list(prx.finditer(p))[:3]: print("  P:", p[max(0, x.start()-W):x.end()+W].replace("\n", " "))
        for x in list(mrx.finditer(t))[:3]: print("  M:", t[max(0, x.start()-W):x.end()+W].replace("\n", " "))
        k += 1
        if k >= n: sys.exit()
