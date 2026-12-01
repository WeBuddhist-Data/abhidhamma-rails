"""Survey: count Hindi wordings in the plain pi-2 chapters (backup). usage: survey.py WORD [WORD ...] (regexes)"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import re, collections
from common import *
data = load(SRC)
txt = {b[0]: mask(b[1])[0] for _, bl, _ in data for b in bl}
for w in sys.argv[1:]:
    rx = re.compile(w)
    n = sum(len(rx.findall(t)) for t in txt.values())
    forms = collections.Counter(m.group(0) for t in txt.values() for m in re.finditer(r"[" + L + r"\-]*(?:" + w + r")[" + L + r"\-]*", t))
    print(f"{n:6d} {w}  ", ", ".join(f"{k}:{v}" for k, v in forms.most_common(12)))
