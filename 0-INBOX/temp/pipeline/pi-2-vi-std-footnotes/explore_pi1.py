"""Scratch: where do pi-1's rows (their regexes) first hit in pi-2 running text, and how often."""
import re, sys, importlib.util
HERE = "D:/Work/OpenPecha/abhidhamma-rails/0-INBOX/temp/pipeline/pi-2-vi-std-footnotes/"
sys.path.insert(0, HERE)
from vi_text import running_lines, headings
spec = importlib.util.spec_from_file_location("b1", HERE + "../pi-1-vi-std-footnotes/build_list.py")
b1 = importlib.util.module_from_spec(spec); spec.loader.exec_module(b1)
lines = running_lines()
ht = set()
for _, h in headings():
    t = re.sub(r"^#+\s*", "", h); t = re.sub(r"\s\^[0-9A-Za-z-]+\s*$", "", t).strip().lower(); ht.add(t)
is_title = lambda t: t.rstrip(".").strip().lower() in ht
for r in b1.R:
    rx = re.compile(r"(?<![\w-])" + r["rx"] + r"(?![\w-])" if not r["rx"].startswith("(?") else r["rx"], re.I)
    excl = re.compile(r["excl"], re.I) if r["excl"] else None
    n = 0; first = None
    for pos, bid, ln, t in lines:
        if is_title(t) and not r["title"]:
            continue
        for m in rx.finditer(t):
            if excl:
                a0 = max(0, m.start() - 20); win = t[a0:m.end() + 20]
                if any(a0 + e.start() < m.end() and a0 + e.end() > m.start() for e in excl.finditer(win)):
                    continue
            n += 1
            if not first:
                a = max(0, m.start() - 45)
                first = (bid, t[a:m.start()] + "«" + m.group(0) + "»" + t[m.end():m.end() + 35])
    print(f"{r['pali'][:22]:22} | {r['term'][:22]:22} | {n:5} | {first[0] if first else '-':8} | {first[1] if first else ''}")
