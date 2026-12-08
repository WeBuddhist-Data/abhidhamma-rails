"""Print the running text of the given pi-2 blocks: python show.py 2-33 2-34 ... [maxchars]"""
import sys
sys.path.insert(0, "D:/Work/OpenPecha/abhidhamma-rails/0-INBOX/temp/pipeline/pi-2-vi-std-footnotes")
from vi_text import running_lines
mx = 100000
args = sys.argv[1:]
if args and args[-1].isdigit():
    mx = int(args.pop())
L = running_lines()
for b in args:
    print("##", b)
    for pos, bid, ln, t in L:
        if bid == b:
            print(f"  L{ln}: {t[:mx]}")
