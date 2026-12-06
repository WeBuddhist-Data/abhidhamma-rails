"""Words of a draft (default out-pi1/) not found in the Marathi pi-1 / pi-2 tracks (approved), with counts: the forms that
neither approved book uses (std leftovers, pi-3's own words). usage: vocab_mr.py [DIR] [min]"""
import sys, re, pathlib, collections
HERE = pathlib.Path(__file__).resolve().parent
REPO = HERE.parents[4]
TR = REPO / "3-TRANSFORMATIONS/Translations/mr-Contemporary-Marathi-Abhidhamma"
WRD = re.compile(r"[ऀ-ॣॱ-ॿ]+(?:-[ऀ-ॣॱ-ॿ]+)*")
ref = collections.Counter()
for k in ("1", "2"):
    ref.update(WRD.findall(re.sub(r"\[[^\]]*\]", " ", (TR / f"pi-{k}-marathi-plain.md").read_text(encoding="utf-8"))))
d = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else HERE / "out-pi1"
mn = int(sys.argv[2]) if len(sys.argv) > 2 else 1
c = collections.Counter()
for f in sorted(d.glob("*.md")):
    c.update(WRD.findall(re.sub(r"\[[^\]]*\]", " ", f.read_text(encoding="utf-8"))))
new = [(w, n) for w, n in c.most_common() if w not in ref and n >= mn]
print(len(new), "word forms not in pi-1 / pi-2")
for w, n in new: print(n, w)
