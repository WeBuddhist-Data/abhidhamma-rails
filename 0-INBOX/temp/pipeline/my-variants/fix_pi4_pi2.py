import csv
def load(p):
    with open(p, encoding="utf-8", newline="") as f:
        r = list(csv.reader(f, delimiter="\t", quoting=csv.QUOTE_NONE))
    return r[0], r[1:]
def save(p, h, rows):
    with open(p, "w", encoding="utf-8", newline="") as f:
        f.write("\t".join(h) + "\n")
        for r in rows: f.write("\t".join(r) + "\n")
h, rows = load("inv-pi-4.tsv"); ix = {c: i for i, c in enumerate(h)}
a, b = [r for r in rows if r[0] == "4-107" and r[1] in ("1", "2")]
for c in ("pali_keys", "pali_old_bracket", "pali_defs", "pali_before"):
    a[ix[c]], b[ix[c]] = b[ix[c]], a[ix[c]]
# a = Burmese note «dhammassavanāya» -> d37; b = Burmese note «gato / gantvā» -> d36
a[ix["my_lemma"]] = "တရား နာကြားရန်"; a[ix["my_other"]] = "တရား နာကြားရန်"; a[ix["same_in_my"]] = "yes"
a[ix["reason"]] = "Spelling only (ṇ / n). Burmese order puts this note first; numbered by the Pāli (d37)."
b[ix["my_lemma"]] = "ကျောင်းသို့ ခဏခဏ သွားသူ"; b[ix["my_other"]] = "ကျောင်းသို့ ခဏခဏ သွားသူ ; ကျောင်းသို့ ခဏခဏ သွားသူ"
b[ix["same_in_my"]] = "yes"; b[ix["reason"]] = "gantā / gato / gantvā: the same in Burmese (as English). Numbered by the Pāli (d36)."
for r in rows:
    if r[ix["pali_keys"]] in ("f19", "f22", "f36"):
        r[ix["same_in_my"]] = "yes"; r[ix["reason"]] += " Footnote-only reading that reads the same in Burmese: dropped from the track copy (decisions 13a / 7, as English)."
save("inv-pi-4.tsv", h, rows)
h, rows = load("inv-pi-2.tsv"); ix = {c: i for i, c in enumerate(h)}
for r in rows:
    if r[ix["pali_keys"]] == "f22":
        r[ix["same_in_my"]] = "yes"; r[ix["reason"]] += " The former d99 (grammar reading, same meaning): dropped from the track copy as English does."
save("inv-pi-2.tsv", h, rows)
print("ok")
