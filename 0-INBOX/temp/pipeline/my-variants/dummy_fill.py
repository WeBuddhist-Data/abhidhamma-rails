"""Test only: fill inv-pi-N.tsv with placeholders -> inv-pi-N.tsv.dummy (mechanics check of move_variants_my.py)."""
import csv
import re
import sys
from pathlib import Path

H = Path(__file__).resolve().parent
n = sys.argv[1]
p = H / f"inv-pi-{n}.tsv"
rows = list(csv.DictReader(open(p, encoding="utf-8", newline=""), delimiter="\t", quoting=csv.QUOTE_NONE))
for i, r in enumerate(rows):
    b = r["my_before"].rstrip()
    r["my_lemma"] = b.replace(" ↩️", "").split(" ")[-1] if b else ""
    if any(k.startswith("d") for k in r["pali_keys"].split()):
        n_r = len(re.findall("༼", r["pali_defs"].split(" || ")[0]))
        r["my_other"] = " ; ".join(["X"] * n_r)
        r["same_in_my"] = "no" if i % 3 else "yes"
    if any(k.startswith("f") for k in r["pali_keys"].split()):
        r["my_footnote"] = r["my_bracket"].strip("[]{}")
with open(str(p) + ".dummy", "w", encoding="utf-8", newline="") as f:
    f.write("\t".join(rows[0].keys()) + "\n")
    for r in rows:
        f.write("\t".join(r.values()) + "\n")
print(n, len(rows))
