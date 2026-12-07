"""Scratch (pi-5): show d rows with Burmese context before/after the note and Pāli context."""
import csv, re, sys
from pathlib import Path
H = Path(__file__).resolve().parent
R = H.parents[3]
rows = list(csv.DictReader(open(H / "inv-pi-5.tsv", encoding="utf-8", newline=""), delimiter="\t", quoting=csv.QUOTE_NONE))
NOTE = re.compile(r"\[(?!\[|\^)[^\[\]\n]*\]")
my = (R / "AI_translation/burmese/pi-5-burmese-plain.md").read_text(encoding="utf-8")
pl = (R / "1-SOURCES/Text/pi-5.md").read_text(encoding="utf-8")
def seg(t, bid):
    lines = t.split("\n"); out = []; buf = []
    for l in lines:
        if not l.strip() or l.startswith("![["):
            buf = []; continue
        buf.append(l)
        if re.search(r"\^" + re.escape(bid) + r"\s*$", l):
            return "\n".join(buf)
    return ""
sel = sys.argv[1:]
for i, r in enumerate(rows):
    if "d" not in r["pali_keys"] or r["pali_keys"] == "heading":
        continue
    if sel and str(i) not in sel:
        continue
    s = seg(my, r["block"]); ms = list(NOTE.finditer(s)); m = ms[int(r["idx"]) - 1]
    ps = seg(pl, r["block"])
    keys = r["pali_keys"].split(); d = [k for k in keys if k[0] == "d"][0]
    pm = ps.find("[^" + d + "]")
    print(f"#{i} {r['block']} {r['pali_keys']} | {r['pali_defs']}")
    print("   P:", ps[max(0, pm - 110):pm + 70].replace("\n", " / "))
    print("   M:", s[max(0, m.start() - 160):m.start()].replace("\n", " / "), "⟦", m.group(0), "⟧", s[m.end():m.end() + 70].replace("\n", " / "))
