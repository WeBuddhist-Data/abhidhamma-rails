"""(pi-6) Windows of a family's mismatch blocks of one kind (ZERO / FEWER / MORE / HONLY …) on the source text.
usage: mmview.py MODULE KEY_RX KIND [n] [W]"""
import sys, pathlib, re
HERE = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(HERE))
import importlib, engine
from common import load, pali_index, pali_raw, SRC, mask
mod = importlib.import_module(sys.argv[1]); krx = re.compile(sys.argv[2]); kind = sys.argv[3]
n = int(sys.argv[4]) if len(sys.argv) > 4 else 6; W = int(sys.argv[5]) if len(sys.argv) > 5 else 40
data = load(SRC); P = pali_index(); Pd = pali_raw()
fams = mod.FAMILIES
for f in fams: f.expected = None
idx = next(k for k, f in enumerate(fams) if krx.search(f.key))
engine.run(fams[:idx], data, P)          # the families before it, as in the run
f = fams[idx]; f.expected = None
_, mm, _ = engine.run([f], [(c, [list(b) for b in bl], t) for c, bl, t in data], P)
bm = {b[0]: b[1] for _, bl, _ in data for b in bl}
shown = 0
for k, i, p, h, s, why in mm:
    if kind not in (s + ":" + why) or shown >= n: continue
    shown += 1
    m, _ = mask(bm[i]); prx = re.compile(f.pali.pos.pattern, re.I)
    hx = re.compile("|".join("(?:%s)" % rx.pattern for rx, _ in f.subs))
    print(f"--- {i} P={p} H={h} {s}")
    print("  P:", " ‖ ".join(Pd[i][max(0, x.start()-W):x.end()+W].replace("\n", " / ") for x in list(prx.finditer(Pd[i]))[:4]))
    print("  H:", " ‖ ".join(m[max(0, x.start()-W):x.end()+W].replace("\n", " / ") for x in list(hx.finditer(m))[:4]) or m[:3*W].replace("\n", " / "))
print("shown", shown, "of", sum(1 for r in mm if kind in (r[4] + ":" + r[5])))
