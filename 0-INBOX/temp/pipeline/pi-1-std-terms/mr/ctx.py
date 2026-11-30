"""ctx.py REGEX [before_words] [after_words]: counts of the word-window around each match."""
import sys, re, collections, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import SRC, ORDER
rx = re.compile(sys.argv[1]); b = int(sys.argv[2]) if len(sys.argv) > 2 else 2; a = int(sys.argv[3]) if len(sys.argv) > 3 else 2
c = collections.Counter()
for ch in ORDER:
    t = (SRC / f"{ch}.md").read_text(encoding="utf-8")
    for m in rx.finditer(t):
        pre = t[:m.start()].split(" ")[-(b+1):] if b else [""]
        post = t[m.end():].split(" ")[:a+1] if a else [""]
        c[" ".join(pre[1:] if b else []) + " [" + pre[0].split(" ")[-1] + m.group(0) + post[0] + "] " + " ".join(post[1:])] += 1
for k, v in c.most_common(int(os.environ.get("N", "80"))):
    print(v, k)
