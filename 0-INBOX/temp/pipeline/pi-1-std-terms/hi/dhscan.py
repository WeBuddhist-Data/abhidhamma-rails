"""Feminine forms that survived in sentences where परिघटना(एँ) became धम्म (candidates for missed agreement).
usage: dhscan.py [DIR]"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import re, collections
from common import *
d = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else STAGE2
o = {b[0]: b[1] for _, bl, _ in load(SRC) for b in bl}
FEM = re.compile(W + r"(?:की|[ऀ-ॿ]+ी|[ऀ-ॿ]+ीं|[ऀ-ॿ]*ई)(?= (?:हैं|है|होती|जाती|गई|चुकी|हुई|वाली|रहती|सकती)|[,;।?]| और)")
SPL = re.compile(r"(?<=[।?])\s+")
c = collections.Counter(); ids = collections.defaultdict(list)
for ch, bl, _ in load(d):
    for i, t in bl:
        if o[i] == t or "परिघटना" not in o[i]: continue
        os_ = SPL.split(PB.IDRE.sub("", o[i]).strip()); ns = SPL.split(PB.IDRE.sub("", t).strip())
        if len(os_) != len(ns): os_, ns = [" ".join(os_)], [" ".join(ns)]
        for a, b in zip(os_, ns):
            if "परिघटना" not in a: continue
            fa = [x.group(0) for x in FEM.finditer(a)]
            for x in FEM.finditer(b):
                w = x.group(0)
                if w in fa:
                    k = b[max(0, x.start() - 45):x.end() + 15]
                    c[k] += 1; ids[k].append(i)
print("total", sum(c.values()), "unique", len(c))
for k, v in c.most_common(): print(v, k, ids[k][:3])
