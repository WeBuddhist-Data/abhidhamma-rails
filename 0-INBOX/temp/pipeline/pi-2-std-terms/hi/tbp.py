"""Unique plain → std pairs for keys matching each regex (from tb-diff.txt). usage: tbp.py [-nN] RX [RX ..]"""
import sys, re, collections
n = 12
args = [a for a in sys.argv[1:] if not a.startswith("-n")]
for a in sys.argv[1:]:
    if a.startswith("-n"): n = int(a[2:])
rows = []
for l in open(__file__.rsplit("/", 1)[0] + "/tb-diff.txt", encoding="utf-8"):
    m = re.match(r"(.+?) \[\d+\] (.*?)  →  (.*?)   \(", l)
    rows.append((m.group(1), m.group(2), m.group(3)))
for rx in args:
    r = re.compile(rx, re.I); c = collections.OrderedDict()
    for k, a, b in rows:
        if r.search(k): c.setdefault((a, b), []).append(k)
    print(f"## {rx} ({len(c)})")
    for (a, b), ks in list(c.items())[:n]:
        print(f"  {a} → {b}  [{ks[0]}{' +' + str(len(ks)-1) if len(ks) > 1 else ''}]")
