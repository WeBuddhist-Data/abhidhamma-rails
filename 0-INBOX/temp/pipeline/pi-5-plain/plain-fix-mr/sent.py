"""Print the sentences of a block (DIR) that match a regex. usage: sent.py DIR BLOCK REGEX [max]"""
import sys, re, pathlib, unicodedata
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from common import load
d, blk, rx = pathlib.Path(sys.argv[1]), sys.argv[2], re.compile(unicodedata.normalize("NFD", sys.argv[3]))
mx = int(sys.argv[4]) if len(sys.argv) > 4 else 20
for _, bl, _ in load(d):
    for i, t in bl:
        if i != blk: continue
        n = 0
        for s in re.split(r"(?<=[?।])", unicodedata.normalize("NFD", t)):
            if rx.search(s) and n < mx: print("-", s.strip()[:400]); n += 1
