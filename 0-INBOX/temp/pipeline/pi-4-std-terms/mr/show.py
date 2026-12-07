"""Reading aid (Marathi pi-4, copied from ../hi/show.py): show blocks side by side, or list the hits of a regex with their Pāli.
usage: show.py ID [ID …]                 the Pāli and the Marathi (backup) of each block (--dir=out|stage2|stage3 for another text)
       show.py --kw=REGEX [--pa=REGEX]    every Marathi hit (±40 chars) with its block; --pa: the Pāli count of that anchor
"""
import sys, pathlib, re, collections
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from common import *

opts = dict((a[2:].split("=", 1) + [""])[:2] for a in sys.argv[1:] if a.startswith("--"))
ids = [a.lstrip("^") for a in sys.argv[1:] if not a.startswith("--")]
d = {"out": OUT, "stage2": STAGE2, "stage3": HERE / "stage3", "stage4": HERE / "stage4"}.get(opts.get("dir"), SRC)
H = {b[0]: b[1] for _, bl, _ in load(d) for b in bl}
P = pali_raw()
if "kw" in opts:
    rx = re.compile(opts["kw"]); pa = re.compile(opts["pa"]) if opts.get("pa") else None
    Pi = pali_index(); c = collections.Counter()
    for i, t in H.items():
        m, _ = mask(t)
        for x in rx.finditer(m):
            pc = len(pa.findall(Pi[i])) if pa else ""
            print(f"{i}\t{pc}\t…{m[max(0, x.start()-40):x.end()+40]}…".replace("\n", " / "))
            c[x.group(0)] += 1
    print(sum(c.values()), dict(c.most_common(12)))
else:
    for i in ids:
        print(f"== {i}\nP: {P[i]}\nM: {IDRE.sub('', H[i]).strip()}\n")
