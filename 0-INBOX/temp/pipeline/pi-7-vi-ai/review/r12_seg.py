import sys
sys.path.insert(0, r"D:\Work\OpenPecha\abhidhamma-rails\0-INBOX\temp\pipeline\pi-7-vi-ai\review")
from r12_lib import *
ids = set(sys.argv[1:])
for ch in CH:
    a, b = pairs(ch)
    buf = []
    for x, y in zip(a, b):
        buf.append((x, y))
        if bid(x):
            if bid(x) in ids:
                for p, v in buf: print("P", p); print("V", v)
                print()
            buf = []
