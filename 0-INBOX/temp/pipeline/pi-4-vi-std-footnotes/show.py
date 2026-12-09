"""Print running-text lines of pi-4 between two block ids: python show.py FROM TO [width]"""
import sys
sys.path.insert(0, "D:/Work/OpenPecha/abhidhamma-rails/0-INBOX/temp/pipeline/pi-4-vi-std-footnotes")
from vi_text import running_lines
a, b = sys.argv[1], sys.argv[2]
w = int(sys.argv[3]) if len(sys.argv) > 3 else 400
on = False
for pos, bid, ln, t in running_lines():
    if bid == a: on = True
    if on: print(f"{bid:7} L{ln:<5} {t[:w]}")
    if on and bid == b and False: pass
    if bid == b: on = "end"
    elif on == "end": break
