"""print named segments of the reference (console only): r5_ts.py id[:substr]..."""
import sys, re
F = r"D:\Work\OpenPecha\abhidhamma-rails\1-SOURCES\Translations\Vietnamese\vi-7-tinh_su.md"
d, cur = {}, []
for l in open(F, encoding="utf-8"):
    l = l.rstrip("\n")
    if not l.strip(): continue
    m = re.search(r"\s*\^([\w-]+)\s*$", l)
    cur.append(re.sub(r"\s*\^[\w-]+\s*$", "", l))
    if m:
        d[m.group(1)] = cur
        cur = []
if len(sys.argv) < 2:
    print(len(d), list(d)[:5])
for a in sys.argv[1:]:
    i, _, n = a.partition(":")
    ls = d.get("7-" + i, ["MISSING"])
    if n: ls = [l for k, l in enumerate(ls) if str(k) in n.split(",")]
    print(f"[{i}] " + "\n    ".join(ls))
