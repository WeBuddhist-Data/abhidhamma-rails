import csv
p = "inv-pi-5.tsv"
with open(p, encoding="utf-8", newline="") as f:
    r = list(csv.reader(f, delimiter="\t", quoting=csv.QUOTE_NONE))
h, rows = r[0], r[1:]; ix = {c: i for i, c in enumerate(h)}
same = {"f21", "f85", "f141", "f142", "f143", "f173", "f174"}
n = 0
for x in rows:
    if x[ix["pali_keys"]] in same:
        x[ix["same_in_my"]] = "yes"; n += 1
        x[ix["reason"]] += " Sutta reading that reads the same in Burmese: dropped from the track copy (decisions case 6)."
with open(p, "w", encoding="utf-8", newline="") as f:
    f.write("\t".join(h) + "\n")
    for x in rows: f.write("\t".join(x) + "\n")
print(n)
