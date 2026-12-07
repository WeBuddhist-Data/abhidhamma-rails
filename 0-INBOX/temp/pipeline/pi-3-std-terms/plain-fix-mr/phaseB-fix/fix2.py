"""pi-3 Hindi plain track (inbox copy), ^3-2: the cut after the bare item number «(7) ↩️ चार स्मृतिप्रस्थान[^f8] (8)» moved
to after the item «(7) चार स्मृतिप्रस्थान[^f8] ↩️ (8)», as (13) «पाँच बल ↩️». Marker only. usage: fix2.py IN OUT"""
import re, sys
M = " ↩️"
old, new = "(7) ↩️ चार स्मृतिप्रस्थान[^f8] (8)", "(7) चार स्मृतिप्रस्थान[^f8] ↩️ (8)"
src, dst = sys.argv[1:3]
B = re.split(r"(\n\s*\n)", open(src, encoding="utf-8").read())
i = [j for j, b in enumerate(B) if re.search(r" \^3-2\s*$", b)]
assert len(i) == 1
b = B[i[0]]; c, w = b.count(M), b.replace(M, "").split()
assert b.count(old) == 1; b = b.replace(old, new)
assert b.count(M) == c and b.replace(M, "").split() == w
B[i[0]] = b
open(dst, "w", encoding="utf-8").write("".join(B))
print("^3-2 markers", c, "kept; words unchanged")
