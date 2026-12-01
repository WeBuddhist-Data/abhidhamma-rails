"""Reviewer: pi-2 keys that match a pi-1 key only case-insensitively, where the renderings differ from pi-1 approved."""
import sys
sys.path.insert(0, '/Users/lobsangtseten/Desktop/Abhidhamma-rails/abhidhamma-rails/0-INBOX/temp/pipeline/pi-2-std-terms/review')
from tb import FILES, load

for lang in ('hi', 'mr'):
    plain, std, p1 = FILES[lang]
    S = [(i, k, s) for i, k, s, l in load(std) if k]
    P1 = {}
    for i, k, s, l in load(p1):
        if k:
            P1.setdefault(k, s)
    P1low = {}
    for k, s in P1.items():
        P1low.setdefault(k.lower(), (k, s))
    n = 0
    for i, k, s in S:
        if k in P1:
            continue
        if k.lower() in P1low:
            k1, s1 = P1low[k.lower()]
            r2 = [r for g, r in s]
            r1 = [r for g, r in s1]
            if r2[0] != r1[0]:
                n += 1
                print(f'{lang}\t{i}\t{k}\t{" | ".join(r2)}\tpi-1 {k1}: {" | ".join(r1)}')
    print(lang, 'case-only matches with different first rendering:', n)
