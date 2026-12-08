"""Run the pi-3 rows on the AI_translation copy as well: same first block and same matched words as on the
track copy? Also where the AI copy's [^f1] sits among the term notes. Scratch check."""
import re, sys
sys.path.insert(0, "D:/Work/OpenPecha/abhidhamma-rails/0-INBOX/temp/pipeline/pi-3-vi-std-footnotes")
import build_list as B
import vi_text as V
AI = "D:/Work/OpenPecha/abhidhamma-rails/AI_translation/vietnamese/pi-3-vietnamese-plain.md"
lines_t, is_title, order_t = B.setup()
lines_a = V.running_lines(AI)
order_a = {}
for pos, bid, ln, t in lines_a:
    order_a.setdefault(bid, pos)
diff = 0
res_a = []
for r in B.R:
    ht = B.find(lines_t, is_title, order_t, r)
    ha = B.find(lines_a, is_title, order_a, r)
    if not ha or ht[2] != ha[2] or ht[5].group(0) != ha[5].group(0):
        diff += 1
        print("DIFF", r["term"], ht[2], ha and ha[2])
    else:
        res_a.append((ha[3], len(re.sub(r"\[\^[df]\d+\]", "", ha[4][:ha[5].end()])), ha[2], r["term"]))
print(diff, "rows differ between track and AI copy")
raw = open(AI, encoding="utf-8").read().split("\n")
for i, s in enumerate(raw):
    for m in re.finditer(r"\[\^(f\d+)\](?!:)", s):
        pre = re.sub(r"\[\^[df]\d+\]", "", s[:m.start()]).replace("↩️", "").strip()
        # position in the stripped running line: running_lines strips the same way
        n_before = sum(1 for ln, end, bid, term in res_a if (ln, end) <= (i + 1, len(pre)))
        print(m.group(1), "line", i + 1, "term notes before it:", n_before, "| after:", [t for ln, e, b, t in sorted(res_a) if ln == i + 1])
