import sys
sys.path.insert(0, r"D:\Work\OpenPecha\abhidhamma-rails\0-INBOX\temp\pipeline\pi-7-vi-ai\review")
from r5_show import *
k, s, e = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
a, b = load(CH[k])
for x, y in list(zip(a, b))[s:e]:
    m = BID.search(x)
    i = m.group(1).replace("7-", "", 1) if m else ""
    print(f"[{i}] {BID.sub('', x)}\n    {BID.sub('', y)}")
