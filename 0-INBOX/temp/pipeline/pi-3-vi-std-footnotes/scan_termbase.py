"""List the pi-3 termbase renderings that occur in the pi-3 running text: first block, count. Scratch helper."""
import re, sys
sys.path.insert(0, "D:/Work/OpenPecha/abhidhamma-rails/0-INBOX/temp/pipeline/pi-3-vi-std-footnotes")
from vi_text import running_lines, term_re, nfc
TB = "D:/Work/OpenPecha/abhidhamma-rails/AI_translation/vietnamese/pi-3-pali-vietnamese-termbase-plain.md"
lines = running_lines()
seen = {}
for s in open(TB, encoding="utf-8"):
    m = re.match(r"^(.*?):\s*\{(.*)\}\s*$", s.strip())
    if not m:
        continue
    pali, body = m.group(1), m.group(2)
    vi = nfc(body.rsplit(":", 1)[-1].strip())
    for v in re.split(r"\s*/\s*|;\s*", vi):
        v = v.strip()
        if not v or v.lower() in seen:
            continue
        rx = term_re(v)
        first, cnt = None, 0
        for pos, bid, ln, t in lines:
            k = len(rx.findall(t))
            if k:
                cnt += k
                if first is None:
                    first = (pos, bid)
        seen[v.lower()] = (first, cnt, pali)
res = sorted((f[0], f[1], c, v, p) for v, (f, c, p) in seen.items() if f)
for pos, bid, c, v, p in res:
    print(f"{bid:8} {c:5}  {v:35} {p}")
print(len(res), "found;", sum(1 for x in seen.values() if not x[0]), "not found")
