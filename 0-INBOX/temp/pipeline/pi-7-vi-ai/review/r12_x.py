import sys, os
sys.path.insert(0, r"D:\Work\OpenPecha\abhidhamma-rails\0-INBOX\temp\pipeline\pi-7-vi-ai\review")
from r12_lib import *
# cross-book: find Pali clauses with a phrase and print our Vietnamese clause (first n per chapter)
pat, n, w = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
for f in sorted(os.listdir(P)):
    if not f.endswith(".md"): continue
    a, b = lines(P + f), lines(V + f)
    c = 0
    for x, y in zip(a, b):
        m = re.search(pat, x)
        if m and c < n:
            c += 1
            r = m.start() / len(x)
            s = max(0, int(r * len(y)) - w)
            print(f[:4], bid(x), "|", x[max(0, m.start() - 40):m.end() + 60], "|", y[s:s + 2 * w])
