"""Trial (pi-6 Phase A): run a rules module on the plain chapters with no res and no frozen counts; per family the applied
count, the Pāli total, and the unresolved blocks (MORE without only=True, HONLY etc.). usage: try.py MODULE [KEY_RX] [--show]"""
import sys, pathlib, re, collections, importlib
HERE = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(HERE))
from common import load, pali_index, pali_raw, SRC
import engine
mod = importlib.import_module(sys.argv[1]); krx = re.compile(sys.argv[2]) if len(sys.argv) > 2 and not sys.argv[2].startswith("--") else None
fams = [f for f in mod.FAMILIES if not krx or krx.search(f.key)]
keep = "--keepres" in sys.argv
for f in fams:
    f.expected = None
    if not keep: f.res = {}
data = load(SRC); P = pali_index(); Pd = pali_raw()
rows, mm, errors = engine.run(fams, data, P, show=(["ALL"] if "--show" in sys.argv else []), Pd=Pd, W=40)
st = collections.defaultdict(collections.Counter)
for k, i, p, h, s, why in mm: st[k][(s or "?") + ":" + why.split(":")[0]] += 1
for _, k, n, e, tp, ok in rows:
    un = [e_ for e_ in errors if e_.startswith(k + " ")]
    print(f"{k}: applied {n} / Pāli {tp}; {dict(st[k])}; UNRES {len(un)} {' '.join(x.split(' ')[-5] for x in un[:8]) if un else ''}")
