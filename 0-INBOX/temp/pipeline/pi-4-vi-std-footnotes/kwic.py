"""Show the first N running-text uses of a Vietnamese term in pi-4: python kwic.py N term [term ...]
(a term starting with 're:' is taken as a regex)"""
import re, sys
sys.path.insert(0, "D:/Work/OpenPecha/abhidhamma-rails/0-INBOX/temp/pipeline/pi-4-vi-std-footnotes")
from vi_text import running_lines, term_re

n = int(sys.argv[1])
lines = running_lines()
for term in sys.argv[2:]:
    rx = re.compile(term[3:], re.I) if term.startswith("re:") else term_re(term)
    k = 0
    tot = sum(len(rx.findall(t)) for _, _, _, t in lines)
    print("==", term, tot)
    for pos, bid, ln, t in lines:
        for m in rx.finditer(t):
            a = max(0, m.start() - 50)
            print(f"  {bid:10} L{ln:<5} …{t[a:m.start()]}[{m.group(0)}]{t[m.end():m.end()+50]}…")
            k += 1
            if k >= n:
                break
        if k >= n:
            break
