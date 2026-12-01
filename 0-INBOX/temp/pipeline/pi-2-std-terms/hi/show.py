"""Show a block's Pāli and plain Hindi, optionally only the lines matching a regex. usage: show.py ID [--h=RX] [--p=RX] [--dir=stage2|out]"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import re
from common import *
opts = dict((a[2:].split("=", 1) + [""])[:2] for a in sys.argv[1:] if a.startswith("--"))
d = {"stage2": STAGE2, "out": OUT, "stage3": HERE / "stage3", "stage4": HERE / "stage4"}.get(opts.get("dir"), SRC)
H = {b[0]: b[1] for _, bl, _ in load(d) for b in bl}
Pr = pali_raw()
for i in [a for a in sys.argv[1:] if not a.startswith("--")]:
    pl = [l for l in Pr[i].split("\n") if l.strip()]; hl = [l for l in H[i].split("\n") if l.strip()]
    for k, (a, b) in enumerate(zip(pl, hl)):
        if ("h" in opts and not re.search(opts["h"], b)) and ("p" not in opts or not re.search(opts["p"], a, re.I)):
            continue
        if "h" not in opts and "p" in opts and not re.search(opts["p"], a, re.I):
            continue
        print(f"[{i}.{k}] P: {a}\n         H: {b}")
