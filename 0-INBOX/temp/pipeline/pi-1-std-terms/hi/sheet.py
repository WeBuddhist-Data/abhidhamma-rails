"""Review sheet for step 3: per chapter, the changed sentences (unique across the book so far), new Hindi with its old
plain form, and the block's Pāli. usage: sheet.py CHAPTER [--seen-before] -> prints; stats with --stats"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import re, collections
from common import *
SPL = re.compile(r"(?<=[।?])\s+|(?<=\n)")
old = {b[0]: b[1] for _, bl, _ in load(SRC) for b in bl}
new_dir = pathlib.Path(sys.argv[2]) if len(sys.argv) > 2 and not sys.argv[2].startswith("--") else STAGE2
new = load(new_dir)
Pr = pali_raw()
def sents(t):
    t = PB.IDRE.sub("", t).strip()
    return [s.strip() for s in re.split(r"(?<=[।?])\s+|\n", t) if s.strip()]
seen = set(); stats = collections.Counter(); out = collections.defaultdict(list)
for ch, bl, _ in new:
    for i, c in bl:
        o = old[i]
        if o == c: continue
        os_, ns = sents(o), sents(c)
        pairs = list(zip(os_, ns)) if len(os_) == len(ns) else [(" ".join(os_), " ".join(ns))]
        for a, b in pairs:
            if a == b: continue
            stats[ch, "changed"] += 1
            if b in seen: continue
            seen.add(b); stats[ch, "unique"] += 1; stats[ch, "chars"] += len(b)
            out[ch].append((i, a, b))
if "--stats" in sys.argv:
    for ch in ORDER: print(ch, stats[ch, "changed"], stats[ch, "unique"], stats[ch, "chars"])
    sys.exit()
ch = sys.argv[1]
lastp = None
for i, a, b in out[ch]:
    if i != lastp:
        print(f"\n[{i}] P: {Pr[i]}")
        lastp = i
    print("  H:", b)
