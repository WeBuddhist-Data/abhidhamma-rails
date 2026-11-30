"""ctx2.py REGEX [nb] [na]: counts of 'nb words before | match | na words after' (masked brackets)."""
import sys, re, collections, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import SRC, ORDER
import pathlib
folder = pathlib.Path(os.environ["DIR"]) if os.environ.get("DIR") else SRC
rx = re.compile(sys.argv[1]); b = int(sys.argv[2]) if len(sys.argv) > 2 else 2; a = int(sys.argv[3]) if len(sys.argv) > 3 else 2
c = collections.Counter()
for ch in ORDER:
    t = re.sub(r"\[[^\]]*\]", "[]", (folder / f"{ch}.md").read_text(encoding="utf-8")).replace("\n", " ⏎ ")
    for m in rx.finditer(t):
        pre = t[:m.start()].split(" "); post = t[m.end():].split(" ")
        c[" ".join(pre[-b-1:]) + "‹" + m.group(0) + "›" + " ".join(post[:a+1])] += 1
for k, v in c.most_common(int(os.environ.get("N", "80"))):
    print(v, k)
