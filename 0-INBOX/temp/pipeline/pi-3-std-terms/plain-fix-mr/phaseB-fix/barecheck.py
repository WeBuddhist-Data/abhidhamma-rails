"""A cut right after a bare item number or label: «(N) ↩️» / «(क) ↩️» / «(Ka) ↩️» (the piece ends on the number, its item
starts in the next piece). usage: barecheck.py <track>..."""
import re, sys
RX = re.compile(r"\((?:\d+|[क-ह]|[A-Z][a-zṅñṭḍṇ]{0,2})\)\s*↩️")
for f in sys.argv[1:]:
    t = open(f, encoding="utf-8").read().partition("\n---\n")[2]
    hits = []
    for b in re.split(r"\n\s*\n", t):
        m = re.search(r" \^([\w-]+)\s*$", b)
        for h in RX.finditer(b):
            hits.append((m.group(1) if m else "?", b[max(0, h.start() - 30):h.end() + 30].replace("\n", " ")))
    print(f.split("/")[-1], "bare-number cuts:", len(hits))
    for h in hits: print("  ^" + h[0], "…" + h[1] + "…")
