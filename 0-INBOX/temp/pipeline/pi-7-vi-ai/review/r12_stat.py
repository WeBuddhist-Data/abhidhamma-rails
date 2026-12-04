import sys
sys.path.insert(0, r"D:\Work\OpenPecha\abhidhamma-rails\0-INBOX\temp\pipeline\pi-7-vi-ai\review")
from r12_lib import *
for ch in CH:
    a, b = pairs(ch)
    d = sum(bid(x) != bid(y) for x, y in zip(a, b))
    print(ch, len(a), len(b), "iddiff", d, "chars", sum(map(len, a)), sum(map(len, b)), bid(a[2]), bid(a[-1]))
