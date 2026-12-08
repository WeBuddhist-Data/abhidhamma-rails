"""Show the first N running-text uses of a Vietnamese term: python kwic.py N term [term ...]"""
import sys
sys.path.insert(0, "D:/Work/OpenPecha/abhidhamma-rails/0-INBOX/temp/pipeline/pi-1-vi-std-footnotes")
from vi_text import running_lines, term_re

n = int(sys.argv[1])
lines = running_lines()
for term in sys.argv[2:]:
    rx = term_re(term)
    k = 0
    print("==", term)
    for pos, bid, ln, t in lines:
        for m in rx.finditer(t):
            a = max(0, m.start() - 45)
            print(f"  {bid:10} L{ln:<5} …{t[a:m.start()]}[{m.group(0)}]{t[m.end():m.end()+45]}…")
            k += 1
            if k >= n:
                break
        if k >= n:
            break
