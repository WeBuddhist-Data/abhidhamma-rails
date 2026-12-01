"""usage: show.py ID [ID...] [--n=CHARS] [--dir=src|out|stage2|stage3] [--pali]  -- print Marathi (and Pāli) of blocks"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from common import *
opts = dict((a[2:].split("=", 1) + [""])[:2] for a in sys.argv[1:] if a.startswith("--"))
ids = [a for a in sys.argv[1:] if not a.startswith("--")]
d = {"src": SRC, "out": OUT}.get(opts.get("dir", "src"), HERE / opts.get("dir", "src"))
B = blockmap(load(d)); P = pali_raw() if "pali" in opts else {}
n = int(opts.get("n", 100000))
for i in ids:
    if "pali" in opts: print("P", i, P.get(i, "")[:n])
    print("M", i, B[i][1][1][:n] if i in B else "(none)")
