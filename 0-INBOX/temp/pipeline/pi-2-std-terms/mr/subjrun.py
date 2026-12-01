"""dry run of subjfix on a folder; prints the changed sentences (new form) for the blocks given, or the distinct patterns"""
import sys, pathlib, re, collections
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from common import *
import subjfix
d = HERE / (sys.argv[1] if len(sys.argv) > 1 else "stage4"); ids = set(sys.argv[2:])
data = load(d)
for ch, bl, _ in data:
    for b in bl:
        m, restore = mask(b[1])
        new = "\n".join(subjfix.fix_line(l, b[0]) if not l.startswith("#") and not re.match(r"\[\^\d+\]:", l) else l for l in m.split("\n"))
        if b[0] in ids:
            for a, c in zip(m.split("\n"), new.split("\n")):
                if a != c:
                    for sa, sc in zip(re.split(r"(?<=[.?;])\s+", a), re.split(r"(?<=[.?;])\s+", c)):
                        if sa != sc: print(b[0], "OLD:", sa[:300]); print(b[0], "NEW:", sc[:300])
print(len(subjfix.LOG), sum(len(x[3].split("; ")) for x in subjfix.LOG))
