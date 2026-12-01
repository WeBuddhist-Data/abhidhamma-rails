"""show.py ID... [--rx=REGEX on now-line] [--nob] : prints P / B / N per line"""
import sys, re; sys.path.insert(0, __import__('os').path.dirname(__file__))
from rv import *
n, on = load(NOW); b, ob = load(BAK); p, op = load(PALI)
opts = dict((a[2:].split("=", 1) + [""])[:2] for a in sys.argv[1:] if a.startswith("--"))
ids = [a for a in sys.argv[1:] if not a.startswith("--")]
if ids and ids[0].endswith(".."):
    pass
for i in ids:
    pl, bl, nl = lines(p[i][1]), lines(b[i][1]), lines(n[i][1])
    for k, (x, y, z) in enumerate(zip(pl, bl, nl)):
        if "rx" in opts and not re.search(opts["rx"], z) and not re.search(opts["rx"], x, re.I): continue
        print(f"[{i}.{k}] P: {x}")
        if "nob" not in opts: print(f"      B: {y}")
        print(f"      N: {z}")
