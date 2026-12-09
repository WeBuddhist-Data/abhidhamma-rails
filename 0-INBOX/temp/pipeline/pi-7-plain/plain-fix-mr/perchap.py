"""Per chapter: blocks, blocks changed between the plain source (SRC) and a draft folder, and the count of …पे०….
usage: perchap.py [DIR]"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from common import load, SRC
d = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else pathlib.Path(__file__).resolve().parent / "out-pi1"
a = {ch: bl for ch, bl, _ in load(SRC)}; b = {ch: bl for ch, bl, _ in load(d)}
for ch in a:
    x, y = a[ch], b[ch]
    print(f"{ch}\tblocks {len(x)}\tchanged {sum(1 for p, q in zip(x, y) if p[1] != q[1])}\tपे० {sum(q[1].count('…पे०…') for q in y)}")
