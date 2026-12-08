"""List every approved standard term (standard-terms-proposed.tsv) that occurs in the
pi-1 running text, with its first use and count, in reading order.
Output: candidates.tsv in this folder."""
import csv
import sys
sys.path.insert(0, "D:/Work/OpenPecha/abhidhamma-rails/0-INBOX/temp/pipeline/pi-1-vi-std-footnotes")
from vi_text import running_lines, term_re, nfc

BASE = "D:/Work/OpenPecha/abhidhamma-rails/0-INBOX/temp/pipeline/"
rows = list(csv.DictReader(open(BASE + "vi-standard-terms/standard-terms-proposed.tsv", encoding="utf-8"), delimiter="\t"))
lines = running_lines()
res = []
for r in rows:
    term = nfc(r["proposed"].strip())
    if not term:
        continue
    rx = term_re(term)
    first = None
    cnt = 0
    for pos, bid, ln, t in lines:
        k = len(rx.findall(t))
        if k:
            cnt += k
            if first is None:
                m = rx.search(t)
                a = max(0, m.start() - 40)
                first = (pos, bid, ln, t[a:m.end() + 40])
    if first:
        changed = "changed" if nfc(r["ours"]).strip() != term else "same"
        res.append((first[0], r["pali_lemma"], r["sense"], term, first[1], first[2], cnt, changed, first[3]))
res.sort()
with open(BASE + "pi-1-vi-std-footnotes/candidates.tsv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f, delimiter="\t", lineterminator="\n")
    w.writerow(["pos", "pali", "sense", "term_vi", "block", "line", "count", "vs_old", "excerpt"])
    for x in res:
        w.writerow(x)
print(len(lines), "running lines;", len(res), "terms found")
