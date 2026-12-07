"""Show a Hindi regex in a draft folder with its block's Pāli window. usage: kw.py <hindi rx> [dir] [n] [pali rx]  (W=width)"""
import sys, re, os, pathlib
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "hi"))
from common import load, pali_raw
d = pathlib.Path(sys.argv[2]) if len(sys.argv) > 2 and sys.argv[2] else HERE / "out-pi1"
n = int(sys.argv[3]) if len(sys.argv) > 3 else 8
prx = re.compile(sys.argv[4]) if len(sys.argv) > 4 else None
w = int(os.environ.get("W", "60"))
rx = re.compile(sys.argv[1]); P = pali_raw(); k = tot = 0
for ch, bl, _ in load(d):
    for i, c in bl:
        for m in rx.finditer(c):
            tot += 1
            if k >= n: continue
            k += 1
            print(f"^{i} H …{c[max(0, m.start()-w):m.end()+w]}…".replace("\n", " ⏎ "))
            if prx:
                pm = prx.search(P[i].lower())
                if pm: print(f"     P …{P[i][max(0, pm.start()-w):pm.end()+w]}…".replace("\n", " "))
print("shown", k, "of", tot)
