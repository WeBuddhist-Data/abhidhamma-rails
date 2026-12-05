"""loc -> block id, args like 4-15#36"""
import sys, re
sys.path.insert(0, r'D:\Work\OpenPecha\abhidhamma-rails\0-INBOX\temp\pipeline\pi-7-vi-ai\review')
from r10_show import load
cache = {}
for a in sys.argv[1:]:
    c, i = a.split('#'); i = int(i)
    if c not in cache:
        cache[c] = load(c)[1]
    rows = cache[c]
    j = i
    while not re.search(r'\^\S+$', rows[j][0]):
        j += 1
    print(a, re.search(r'\^\S+$', rows[j][0])[0], rows[i][1][:60])
if len(sys.argv) == 1:
    # ids of nahetu sahetuko / ahetuko with nhung / va in 5-02
    rows = load('5-02')[1]; out = []
    for i, (p, v) in enumerate(rows):
        if re.search(r'không phải là gốc rễ (nhưng|và không) có', v) and i < 66:
            j = i
            while not re.search(r'\^\S+$', rows[j][0]):
                j += 1
            x = re.search(r'\^\S+$', rows[j][0])[0]
            if x not in out: out.append(x)
    print(out)
