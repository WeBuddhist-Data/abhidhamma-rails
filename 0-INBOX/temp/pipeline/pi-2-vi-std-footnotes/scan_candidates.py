"""List every approved standard term (vi-standard-terms/standard-terms-proposed.tsv) that occurs in the
pi-2 running text, with its first use, its count, and its count in pi-1 running text (0 = new in pi-2).
Output: candidates.tsv in this folder."""
import csv, sys
HERE = "D:/Work/OpenPecha/abhidhamma-rails/0-INBOX/temp/pipeline/pi-2-vi-std-footnotes/"
sys.path.insert(0, HERE)
from vi_text import running_lines, term_re, nfc
P1 = ("D:/Work/OpenPecha/abhidhamma-rails/3-TRANSFORMATIONS/Translations/"
      "vi-Contemporary-Vietnamese-Abhidhamma/pi-1-vietnamese-plain.md")
BASE = "D:/Work/OpenPecha/abhidhamma-rails/0-INBOX/temp/pipeline/"
rows = list(csv.DictReader(open(BASE + "vi-standard-terms/standard-terms-proposed.tsv", encoding="utf-8"), delimiter="\t"))
lines = running_lines()
import re
p1 = [re.sub(r"\[\^[df]\d+\]", "", t) for _, _, _, t in running_lines(P1)]
res, seen = [], set()
for r in rows:
    term = nfc(r["proposed"].strip())
    if not term or term.lower() in seen:
        continue
    seen.add(term.lower())
    rx = term_re(term)
    first, cnt = None, 0
    for pos, bid, ln, t in lines:
        k = len(rx.findall(t))
        if k:
            cnt += k
            if first is None:
                m = rx.search(t)
                a = max(0, m.start() - 40)
                first = (pos, bid, ln, t[a:m.end() + 40])
    if first:
        c1 = sum(len(rx.findall(t)) for t in p1)
        res.append((first[0], r["pali_lemma"], r["sense"][:50], term, first[1], first[2], cnt, c1, first[3]))
res.sort()
with open(HERE + "candidates.tsv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f, delimiter="\t", lineterminator="\n")
    w.writerow(["pos", "pali", "sense", "term_vi", "block", "line", "count", "count_pi1", "excerpt"])
    for x in res:
        w.writerow(x)
print(len(lines), "running lines;", len(res), "terms found;", sum(1 for x in res if x[7] == 0), "new in pi-2")
