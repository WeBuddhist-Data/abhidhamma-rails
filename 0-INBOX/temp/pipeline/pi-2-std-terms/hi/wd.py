"""word diff of stage3 (or --new=DIR) against the current chapters (or --old=out|src) for blocks. usage: wd.py ID [ID ..] [--ctx=3]"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import difflib, re
from common import *
opts = dict((a[2:].split("=", 1) + [""])[:2] for a in sys.argv[1:] if a.startswith("--"))
ids = [a for a in sys.argv[1:] if not a.startswith("--")]
new = {b[0]: mask(b[1])[0] for _, bl, _ in load(HERE / opts.get("new", "stage3")) for b in bl}
old = {b[0]: mask(b[1])[0] for _, bl, _ in load({"src": SRC}.get(opts.get("old"), OUT)) for b in bl}
c = int(opts.get("ctx", 3))
for i in ids:
    a, b = old[i].split(), new[i].split()
    for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if tag != "equal":
            print(f"{i}: …{' '.join(a[max(0,i1-c):i1])} [{' '.join(a[i1:i2])} → {' '.join(b[j1:j2])}] {' '.join(a[i2:i2+2])}…")
