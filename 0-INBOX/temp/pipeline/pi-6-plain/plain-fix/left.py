"""Leftover look-up in a draft folder: every match of a regex with its window (and the counts per form).
usage: left.py DIR REGEX [n]   (W=width)"""
import sys, re, os, pathlib, collections, unicodedata
d = pathlib.Path(sys.argv[1]); rx = re.compile(unicodedata.normalize("NFD", sys.argv[2])); n = int(sys.argv[3]) if len(sys.argv) > 3 else 10
w = int(os.environ.get("W", "50")); c = collections.Counter(); k = 0
for f in sorted(d.glob("*.md")):
    t = f.read_text(encoding="utf-8")
    for m in rx.finditer(t):
        c[m.group(0)] += 1
        if k < n:
            k += 1; bid = re.search(r"\^([\w-]+)", t[m.end():]); print(f"^{bid.group(1) if bid else '?'} …{t[max(0, m.start()-w):m.end()+w]}…".replace("\n", " ⏎ "))
print(sum(c.values()), c.most_common(12))
