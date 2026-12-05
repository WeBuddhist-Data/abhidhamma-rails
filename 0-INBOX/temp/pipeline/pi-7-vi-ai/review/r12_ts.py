import sys
sys.path.insert(0, r"D:\Work\OpenPecha\abhidhamma-rails\0-INBOX\temp\pipeline\pi-7-vi-ai\review")
from r12_lib import *
# print Tinh Su segments for ids (console only), truncated
ids = sys.argv[2:]; n = int(sys.argv[1])
seg, buf = {}, []
for l in open(T, encoding="utf-8"):
    l = l.rstrip()
    if not l: continue
    buf.append(l)
    m = re.search(r"\^([\w-]+)\s*$", l)
    if m: seg[m.group(1)] = " / ".join(buf); buf = []
print(len(seg))
for i in ids: print(i, "=>", (seg.get(i) or "NONE")[:n]); print()
