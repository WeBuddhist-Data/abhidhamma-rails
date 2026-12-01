"""kw.py REGEX [--bak] [--w=40] [--max=50] [--ch=prefix] : KWIC over blocks"""
import sys, re; sys.path.insert(0, __import__('os').path.dirname(__file__))
from rv import *
opts = dict((a[2:].split("=", 1) + [""])[:2] for a in sys.argv[1:] if a.startswith("--"))
rx = re.compile([a for a in sys.argv[1:] if not a.startswith("--")][0])
d, o = load(BAK if "bak" in opts else (PALI if "pali" in opts else NOW))
w = int(opts.get("w", 40)); mx = int(opts.get("max", 50)); cnt = 0
from collections import Counter
C = Counter()
for i in o:
    ch, c = d[i]
    if "ch" in opts and not ch.startswith(opts["ch"] + "-"): continue
    for m in rx.finditer(c):
        cnt += 1; C[m.group(0)] += 1
        if cnt <= mx:
            print(f"^{i} [{ch.split('-')[0]}] …{c[max(0,m.start()-w):m.start()]}【{m.group(0)}】{c[m.end():m.end()+w]}…".replace("\n", " / "))
print("TOTAL", cnt, C.most_common(15))
