"""usage: var_edit.py <pi-N-vi-ai dir> K col old new [K col old new ...]; backs up variants.tsv once to standard-terms/backup-pre-third-pass/"""
import os, shutil, sys, time
d = sys.argv[1]; f = os.path.join(d, "variants", "variants.tsv")
bak = os.path.join(d, "standard-terms", "backup-pre-third-pass", "variants.tsv")
os.makedirs(os.path.dirname(bak), exist_ok=True)
if not os.path.exists(bak): shutil.copyfile(f, bak)
raw = open(bak, "rb").read().decode("utf-8"); nl = "\r\n" if "\r\n" in raw else "\n"
rows = raw.split(nl); head = rows[0].split("\t")
a = sys.argv[2:]
for i in range(0, len(a), 4):
    k, col, old, new = a[i:i+4]; c = head.index(col); hit = 0
    for j, r in enumerate(rows):
        p = r.split("\t")
        if p and p[0] == k:
            assert old in p[c], (k, col, p[c]); p[c] = p[c].replace(old, new); rows[j] = "\t".join(p); hit += 1
            print(k, col, "->", p[c])
    assert hit == 1, k
for t in range(40):
    try:
        open(f, "w", encoding="utf-8", newline="").write(nl.join(rows)); break
    except OSError:
        time.sleep(0.5)
