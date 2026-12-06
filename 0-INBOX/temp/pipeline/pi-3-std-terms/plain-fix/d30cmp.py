"""compare the जुड़ा / जुड़ी / जुड़े forms (and अवर्गीकृत/बाहर, वर्गीकृत/शामिल counts) per block: the plain backup vs out-pi1.
usage: d30cmp.py hi|mr"""
import re, sys, glob, unicodedata
from pathlib import Path
lg = sys.argv[1]
B = Path(__file__).parent.parent
bk = B / ("backup-hi-text" if lg == "hi" else "backup-mr-text")
out = B / ("plain-fix" if lg == "hi" else "plain-fix-mr") / "out-pi1"
FORM = r"जुड़[ाीे]" if lg == "hi" else r"(?:जोडलेल|वेगळ)(?:्या|ा|ी|े)"
def blocks(d):
    res = {}
    for f in sorted(d.glob("*.md")):
        cur = []
        for line in unicodedata.normalize("NFC", f.read_text(encoding="utf-8")).split("\n"):
            cur.append(line)
            m = re.search(r"\^([\d-]+)\s*$", line)
            if m:
                res[m.group(1)] = "\n".join(cur); cur = []
    return res
a, b = blocks(bk), blocks(out)
nd = 0; tot = 0
for k in b:
    fa = re.findall(FORM, a.get(k, "")); fb = re.findall(FORM, b[k])
    tot += len(fb)
    if fa != fb:
        nd += 1
        print(k, "plain:", " ".join(fa), "| new:", " ".join(fb))
print("blocks differing", nd, "forms new", tot)
