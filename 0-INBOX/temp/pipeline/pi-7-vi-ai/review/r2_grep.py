import sys, glob
sys.path.insert(0, r'D:\Work\OpenPecha\abhidhamma-rails\0-INBOX\temp\pipeline\pi-7-vi-ai\review')
from r2_show import *
pat = re.compile(sys.argv[1], re.I)
mx = int(sys.argv[2]) if len(sys.argv) > 2 else 12
k = 0
for f in sorted(os.listdir(P)):
    if not f.endswith('.md'):
        continue
    try:
        p, v = load(P, f), load(V, f)
    except FileNotFoundError:
        continue
    for i, ((a, b), (c, d)) in enumerate(zip(p, v)):
        m = pat.search(b)
        if m:
            k += 1
            if k <= mx:
                s = b[max(0, m.start() - 60):m.end() + 60]
                r = m.start() / max(1, len(b))
                q = int(r * len(d))
                print(f'{f}/{i}|{a}\n P {s}\n V {d[max(0, q - 130):q + 170]}')
print('total', k)
