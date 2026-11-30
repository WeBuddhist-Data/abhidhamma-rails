"""Step-3 reading aid: every changed clause (between , ; ? । – : and line ends), old → new, deduplicated across the
book, per chapter in reading order, with the block id and (with --pali) the block's Pāli.
usage: clauses.py CHAPTER|--stats [NEW_DIR] [--pali]"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import re, collections, difflib
from common import *
args = [a for a in sys.argv[1:] if not a.startswith("--")]
new_dir = pathlib.Path(args[1]) if len(args) > 1 else STAGE2
old = {b[0]: b[1] for _, bl, _ in load(SRC) for b in bl}
new = load(new_dir); Pr = pali_raw()
CL = re.compile(r"[^,;?।–:\n]+[,;?।–:]?")
def clauses(t):
    t = PB.IDRE.sub("", t)
    return [x.group(0).strip() for x in CL.finditer(t) if x.group(0).strip()]
seen = set(); stats = collections.Counter(); out = collections.defaultdict(list)
for ch, bl, _ in new:
    for i, c in bl:
        o = old[i]
        if o == c: continue
        a, b = clauses(o), clauses(c)
        sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
        for tag, i1, i2, j1, j2 in sm.get_opcodes():
            if tag == "equal": continue
            oo, nn = " ".join(a[i1:i2]), " ".join(b[j1:j2])
            stats[ch, "changed"] += 1
            if nn in seen: continue
            seen.add(nn); stats[ch, "unique"] += 1; stats[ch, "chars"] += len(nn)
            out[ch].append((i, oo, nn))
if "--stats" in sys.argv:
    for ch in ORDER: print(ch, stats[ch, "changed"], stats[ch, "unique"], stats[ch, "chars"])
    print(sum(stats[c, "unique"] for c in ORDER), sum(stats[c, "chars"] for c in ORDER)); sys.exit()
last = None
for i, oo, nn in out[args[0]]:
    if "--pali" in sys.argv and i != last:
        print(f"[{i}] P: {Pr[i]}"); last = i
    print(f"{i} | {nn}   ⟸ {oo}" if "--old" in sys.argv else f"{i} | {nn}")
