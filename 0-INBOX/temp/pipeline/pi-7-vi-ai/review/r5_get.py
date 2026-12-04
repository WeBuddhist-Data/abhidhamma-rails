"""r5_get.py  id[:substr] ...   print lines of segment 7-<id> whose Pali contains substr; arg 'all:substr' searches my chapters"""
import sys
sys.path.insert(0, r"D:\Work\OpenPecha\abhidhamma-rails\0-INBOX\temp\pipeline\pi-7-vi-ai\review")
from r5_show import *
for arg in sys.argv[1:]:
    i, _, s = arg.partition(":")
    for ch in CH:
        a, b = load(ch)
        for (p, pl), (v, vl) in zip(segs(a), segs(b)):
            if i != "all" and p != "7-" + i: continue
            for x, y in zip(pl, vl):
                if s in x:
                    print(f"[{p}] {BID.sub('', x)}\n   {BID.sub('', y)}")
