"""Words of a draft (default out-pi1/) not found in the Hindi pi-1 / pi-2 / pi-3 plain tracks (famcmp.track), with counts: the
forms no approved book uses (the plain pi-4's own words, std leftovers). usage: vocab.py [DIR] [min]   (LANG_=mr: Marathi)"""
import sys, re, pathlib, collections
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from famcmp import track
WRD = re.compile(r"[ऀ-ॣॱ-ॿ]+(?:-[ऀ-ॣॱ-ॿ]+)*")
ref = collections.Counter()
for k in ("1", "2", "3"):
    ref.update(WRD.findall(re.sub(r"\[[^\]]*\]", " ", track(k).read_text(encoding="utf-8"))))
d = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else HERE / "out-pi1"
mn = int(sys.argv[2]) if len(sys.argv) > 2 else 1
c = collections.Counter()
for f in sorted(d.glob("*.md")):
    c.update(WRD.findall(re.sub(r"\[[^\]]*\]", " ", f.read_text(encoding="utf-8"))))
new = [(w, n) for w, n in c.most_common() if w not in ref and n >= mn]
print(len(new), "word forms not in pi-1 / pi-2 / pi-3")
for w, n in new: print(n, w)
