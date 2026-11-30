"""tok.py REGEX [folder]: distinct whitespace tokens (with one neighbour each side) matching REGEX in the Marathi source, with counts."""
import sys, re, collections, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import SRC, OUT, ORDER
import pathlib
folder = pathlib.Path(sys.argv[2]) if len(sys.argv) > 2 else SRC
rx = re.compile(sys.argv[1])
c = collections.Counter()
for ch in ORDER:
    t = (folder / f"{ch}.md").read_text(encoding="utf-8")
    for m in rx.finditer(t):
        s = t[max(0, m.start()-25):m.end()+25].replace("\n", " ")
        c[m.group(0) if len(sys.argv) <= 3 else s] += 1
for k, v in c.most_common(200):
    print(v, k)
