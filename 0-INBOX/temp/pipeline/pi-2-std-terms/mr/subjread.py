"""print every sentence subjfix changes, deduplicated by its shape (numerals and the subject noun masked), with a count:
the reading list for the subjfix changes. usage: subjread.py [stage]"""
import sys, pathlib, re, collections
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from common import *
import make, agree, subjfix
data, *_ = make.build(); agree.run(data)
seen = collections.Counter(); ex = {}
for ch, bl, _ in data:
    for b in bl:
        m, _ = mask(b[1])
        for k, l in enumerate(m.split("\n")):
            if l.startswith("#"): continue
            new = subjfix.fix_line(l, b[0], k)
            if new == l: continue
            for sa, sc in zip(re.split(r"(?<=[.?;])\s+", l), re.split(r"(?<=[.?;])\s+", new)):
                if sa == sc: continue
                diff = [f"{x}→{y}" for x, y in zip(sa.split(" "), sc.split(" ")) if x != y]
                shape = re.sub(r"\d+", "N", " ".join(diff))
                key = (ch[:6], shape)
                seen[key] += 1; ex.setdefault(key, (b[0], sc))
for (ch, shape), n in sorted(seen.items(), key=lambda kv: (kv[0][0], -kv[1])):
    bid, sc = ex[(ch, shape)]
    print(f"{n:3d} [{bid}] {shape[:160]}\n      {sc[:330]}")
