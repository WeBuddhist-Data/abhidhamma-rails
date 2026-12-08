"""Scratch: Vietnamese renderings in the pi-2 termbase that occur in pi-2 running text but not in pi-1's.
Output: termbase-new.tsv (pos, block, count, term, pali, gloss)."""
import re, sys, csv
HERE = "D:/Work/OpenPecha/abhidhamma-rails/0-INBOX/temp/pipeline/pi-2-vi-std-footnotes/"
sys.path.insert(0, HERE)
from vi_text import running_lines, term_re, nfc
P1 = ("D:/Work/OpenPecha/abhidhamma-rails/3-TRANSFORMATIONS/Translations/"
      "vi-Contemporary-Vietnamese-Abhidhamma/pi-1-vietnamese-plain.md")
TB = "D:/Work/OpenPecha/abhidhamma-rails/AI_translation/vietnamese/pi-2-pali-vietnamese-termbase-plain.md"
L2 = running_lines()
T2 = "\n".join(t for _, _, _, t in L2)
T1 = "\n".join(t for _, _, _, t in running_lines(P1))
seen = {}
for line in open(TB, encoding="utf-8"):
    m = re.match(r"^(.+?):\s*\{(.*)\}\s*$", line.strip())
    if not m:
        continue
    pali, body = m.group(1), m.group(2)
    for sense in body.split("; "):
        if ": " not in sense:
            continue
        gloss, vi = sense.rsplit(": ", 1)
        vi = nfc(vi.strip())
        if not vi or len(vi) < 2 or "…" in vi:
            continue
        seen.setdefault(vi.lower(), (vi, pali, gloss[:70]))
out = []
for k, (vi, pali, gloss) in seen.items():
    rx = term_re(vi)
    if rx.search(T1):
        continue
    first = None; n = 0
    for pos, bid, ln, t in L2:
        k2 = len(rx.findall(t))
        if k2:
            n += k2
            if first is None:
                first = (pos, bid)
    if first:
        out.append((first[0], first[1], n, vi, pali, gloss))
out.sort()
with open(HERE + "termbase-new.tsv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f, delimiter="\t", lineterminator="\n")
    w.writerow(["pos", "block", "count", "term_vi", "pali", "gloss"])
    w.writerows(out)
print(len(out))
