"""Pāli survey: count word forms matching a regex in the pi-2 Pāli (bracket-free, lower-cased). usage: psurvey.py RX [RX ..]"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import re, collections
from common import *
P = pali_index()
for w in sys.argv[1:]:
    rx = re.compile(w)
    c = collections.Counter(m.group(0) for t in P.values() for m in re.finditer(r"[a-zāīūṃñṅṇṭḍḷ]*(?:" + w + r")[a-zāīūṃñṅṇṭḍḷ]*", t))
    print(f"{sum(c.values()):6d} {w}  ", ", ".join(f"{k}:{v}" for k, v in c.most_common(25)))
