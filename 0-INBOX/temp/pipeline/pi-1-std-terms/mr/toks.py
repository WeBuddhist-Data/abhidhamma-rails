"""toks.py STEM...: for each stem, distinct tokens containing it (counts)."""
import sys, re, collections, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import SRC, ORDER
T = "".join((SRC / f"{ch}.md").read_text(encoding="utf-8") for ch in ORDER)
T = re.sub(r"\[[^\]]*\]", " ", T)
N = int(os.environ.get("N", "30"))
for s in sys.argv[1:]:
    c = collections.Counter(re.findall(r"[^\s,.?;:()–“”…‘’\"]*" + s + r"[^\s,.?;:()–“”…‘’\"]*", T))
    print("==", s, sum(c.values()), " ".join(f"{k}:{v}" for k, v in c.most_common(N)))
