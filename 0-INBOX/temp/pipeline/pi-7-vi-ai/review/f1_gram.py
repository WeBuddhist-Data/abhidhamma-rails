"""F1: distinct Vietnamese fragments matching a regex, with counts. usage: f1_gram.py FROM TO REGEX [N] [--bare]
(--bare: digits / member words not collapsed). Shows count, first id, and the Pāli line start."""
import collections
import pathlib
import re
import sys

P = pathlib.Path(r"D:\Work\OpenPecha\abhidhamma-rails\AI_translation\pali\pi-7_split_chapters")
V = pathlib.Path(r"D:\Work\OpenPecha\abhidhamma-rails\AI_translation\vietnamese\pi-7-vietnamese-plain-rails_split_chapters")
fr, to, rx = sys.argv[1:4]
n = int(sys.argv[4]) if len(sys.argv) > 4 else 30
src = P if "--pali" in sys.argv else V
cnt, first, chs = collections.Counter(), {}, collections.defaultdict(collections.Counter)
for f in sorted(src.glob("*.md")):
    if f.name[0] == "p" or not (fr <= f.name[:4] <= to):
        continue
    pend = []
    for ln in f.read_text(encoding="utf-8").split("\n"):
        for m in re.finditer(rx, ln):
            pend.append(m.group(0))
        b = re.search(r" (\^\S+)$", ln)
        if b:
            for x in pend:
                cnt[x] += 1
                chs[x][f.name[:4]] += 1
                first.setdefault(x, b.group(1))
            pend = []
for x, c in cnt.most_common(n):
    print(c, first[x], dict(chs[x]) if len(chs[x]) < 6 else len(chs[x]), "|", x)
print(len(cnt), sum(cnt.values()))
