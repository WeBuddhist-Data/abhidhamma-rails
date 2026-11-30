"""usage: blk.py ID... [--old] -- print Pāli and the stage2 (or DIR via env D) Hindi of blocks"""
import sys, os, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from common import *
d = pathlib.Path(os.environ["D"]) if "D" in os.environ else STAGE2
o = {b[0]: b[1] for _, bl, _ in load(SRC) for b in bl}; n = {b[0]: b[1] for _, bl, _ in load(d) for b in bl}; P = pali_raw()
for i in [a for a in sys.argv[1:] if not a.startswith("--")]:
    print(f"[{i}] P: {P[i]}")
    if "--old" in sys.argv: print(" O:", o[i].strip())
    print(" N:", n[i].strip())
