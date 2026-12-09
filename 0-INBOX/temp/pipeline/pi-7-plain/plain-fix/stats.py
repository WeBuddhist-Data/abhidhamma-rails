"""Quick per-block statistics for a family candidate: Pāli regex count vs Hindi/Marathi regex count over the dev copy.
usage: stats.py LG PALI_RX TARGET_RX   -> blocks with p>0, totals, EQUAL / FEWER / ZERO / MORE / HONLY counts and samples"""
import sys, re, os, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from lk import segs_dir, S
lg, prx, hrx = sys.argv[1], re.compile(sys.argv[2], re.I), re.compile(sys.argv[3])
T, P = segs_dir(S / "pi6dev" / lg), segs_dir(S / "pi6dev" / "pa")
st = {}; ex = {}
for i, p in P.items():
    pl = re.sub(r"\[[^\]]*\]", " ", p).lower(); t = re.sub(r"\[[^\]]*\]", " ", T.get(i, ""))
    a, b = len(prx.findall(pl)), len(hrx.findall(t))
    if not a and not b: continue
    k = "EQUAL" if a == b else "ZERO" if b == 0 else "HONLY" if a == 0 else "FEWER" if b < a else "MORE"
    st[k] = st.get(k, 0) + 1; ex.setdefault(k, []).append(f"{i}({a}/{b})")
print(st)
for k, v in ex.items(): print(k, " ".join(v[:12]))
