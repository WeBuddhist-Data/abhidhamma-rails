"""book-wide regex counts in our Vietnamese: r5_book.py p|v regex [ctx]"""
import sys, re, os, collections
R = r"D:\Work\OpenPecha\abhidhamma-rails"
P = R + r"\AI_translation\pali\pi-7_split_chapters"
V = R + r"\AI_translation\vietnamese\pi-7-vietnamese-plain-rails_split_chapters"
side, rx = sys.argv[1], re.compile(sys.argv[2])
n = int(sys.argv[3]) if len(sys.argv) > 3 else 90
maxn = int(sys.argv[4]) if len(sys.argv) > 4 else 15
tot = collections.Counter()
shown = 0
for ch in sorted(os.listdir(V)):
    if not ch.endswith(".md"): continue
    a = [l.rstrip("\n") for l in open(os.path.join(P, ch), encoding="utf-8") if l.strip()]
    b = [l.rstrip("\n") for l in open(os.path.join(V, ch), encoding="utf-8") if l.strip()]
    nid = None
    ids = []
    for l in reversed(a):
        m = re.search(r"\^([\w-]+)\s*$", l)
        if m: nid = m.group(1)
        ids.append(nid)
    ids.reverse()
    for x, y, i in zip(a, b, ids):
        s = x if side == "p" else y
        for m in rx.finditer(s):
            tot[ch] += 1
            if shown < maxn:
                shown += 1
                o = y if side == "p" else x
                print(f"[{ch[:5]} {i}] …{s[max(0, m.start()-n):m.end()+n]}")
                k = int(m.start() / max(1, len(s)) * len(o))
                print(f"      ~ {o[max(0, k-n-40):k+n+80]}")
print(sum(tot.values()), dict(tot))
