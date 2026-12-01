"""Contexts of a Hindi regex in the plain backup (or --dir=DIR), with the block's Pāli match of an optional --p=RX.
usage: ctx.py RX [--n=N] [--w=W] [--p=PALIRX] [--dir=stage2|out]"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import re, collections
from common import *
opts = dict((a[2:].split("=", 1) + [""])[:2] for a in sys.argv[1:] if a.startswith("--"))
args = [a for a in sys.argv[1:] if not a.startswith("--")]
d = {"stage2": STAGE2, "out": OUT, "stage3": HERE / "stage3", "stage4": HERE / "stage4"}.get(opts.get("dir"), SRC)
rx = re.compile(args[0]); n = int(opts.get("n", 20)); w = int(opts.get("w", 50))
prx = re.compile(opts["p"]) if opts.get("p") else None
P = pali_index() if prx else {}
k = 0; seen = collections.Counter()
for ch, bl, _ in load(d):
    for i, t in bl:
        m, _ = mask(t)
        for x in rx.finditer(m):
            s = m[max(0, x.start() - w):x.end() + w].replace("\n", " / ")
            seen[s] += 1
            if seen[s] > 1: continue
            k += 1
            if k <= n:
                ps = ""
                if prx:
                    ps = " ‖P: " + " ".join(sorted(set(y.group(0) for y in re.finditer(r"[a-zāīūṃñṅṇṭḍḷ]*(?:" + opts["p"] + r")[a-zāīūṃñṅṇṭḍḷ]*", P[i]))))
                print(f"{i}: …{s}…{ps}")
print("unique", k, "total", sum(seen.values()))
