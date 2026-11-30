"""peek.py REGEX [WIN]: windows of REGEX in the text after agree.py (stage2 + agreement), with block ids."""
import sys, pathlib, re, os
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from common import *
import agree
data = load(STAGE2); agree.run(data)
rx = re.compile(sys.argv[1]); W_ = int(sys.argv[2]) if len(sys.argv) > 2 else 60
for ch, bl, _ in data:
    for i, t in bl:
        for m in rx.finditer(t):
            print(i, "|", t[max(0, m.start()-W_):m.end()+W_].replace("\n", " / "))
