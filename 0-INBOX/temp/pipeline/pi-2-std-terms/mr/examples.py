"""12 before / after examples (the backup against the written chapters), one per chapter, first content line of the block."""
import sys, pathlib, re
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from common import *
IDS = ["2-27", "2-155", "2-187", "2-206", "2-220", "2-225", "2-355", "2-431", "2-467", "2-643", "2-801", "2-915"]
old = blockmap(load(SRC)); new = blockmap(load(OUT)); P = pali_raw()
for i in IDS:
    ch = new[i][0]
    o = [l for l in old[i][1][1].split("\n") if l.strip() and not l.startswith("#")][0]
    n = [l for l in new[i][1][1].split("\n") if l.strip() and not l.startswith("#") and not l.startswith("[^")][0]
    if i == "2-915":
        o = [l for l in old[i][1][1].split("\n") if "सत्काय" in l or "स्वत्वाची" in l][0]; n = [l for l in new[i][1][1].split("\n") if "सत्काय" in l][0]
    print(f"- **{ch} ^{i}**\n  - Pāli: {P[i].split(chr(10))[0][:200]}…\n  - before: {o[:230]}…\n  - after: {n[:230]}…")
