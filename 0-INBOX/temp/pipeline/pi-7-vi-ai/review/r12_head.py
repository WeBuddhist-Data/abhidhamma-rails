import sys, os
sys.path.insert(0, r"D:\Work\OpenPecha\abhidhamma-rails\0-INBOX\temp\pipeline\pi-7-vi-ai\review")
from r12_lib import *
from collections import defaultdict
pats = sys.argv[1:]
d = defaultdict(lambda: defaultdict(list))
for f in sorted(os.listdir(P)):
    if not f.endswith(".md"): continue
    a, b = lines(P + f), lines(V + f)
    if len(a) != len(b): print("LEN", f); continue
    for x, y in zip(a, b):
        if x.startswith("#"):
            if len(x) - len(x.lstrip("#")) != len(y) - len(y.lstrip("#")): print("LEVEL", f, x)
            k = re.sub(r"^#+\s*[\d\-., ]*", "", IDR.sub("", x)).strip()
            v = re.sub(r"^#+\s*[\d\-., ]*", "", IDR.sub("", y)).strip()
            d[k][v].append(f[:4])
if pats == ["multi"]:
    for k in d:
        if len(d[k]) > 1: print(k, {v: (len(l), sorted(set(l))[:6]) for v, l in d[k].items()})
else:
    for k in sorted(d):
        if any(p in k for p in pats): print(k, {v: sorted(set(l))[:6] for v, l in d[k].items()})
