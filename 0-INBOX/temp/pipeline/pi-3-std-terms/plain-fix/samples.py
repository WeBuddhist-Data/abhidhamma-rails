"""8 before / after samples: the plain text in use (backup), the std version (local), the draft (out-pi1-final).
usage: samples.py hi|mr ID ID …   -> samples-<lang>.txt"""
import sys, re, pathlib
FIX = pathlib.Path(__file__).resolve().parent
lg = sys.argv[1]; L = {"hi": "hindi", "mr": "marathi"}[lg]
base = FIX if lg == "hi" else FIX.parent / "plain-fix-mr"
def segs(folder):
    d = {}
    for f in sorted(folder.glob("*.md")):
        for c in re.findall(r".*?\^[0-9A-Za-z-]+[ \t]*(?:\n|$)", f.read_text(encoding="utf-8"), re.S):
            m = re.search(r"\^([0-9A-Za-z-]+)[ \t]*\n?$", c); d[m.group(1)] = re.sub(r"\s+", " ", c.strip())
    return d
A = segs(FIX.parent / f"backup-{lg}-text/pi-3-{L}-plain-rails_split_chapters")
S = segs(FIX.parent / f"backup-std-text-local/{L}/pi-3-{L}-plain-rails_split_chapters")
N = segs(base / "out-pi1-final")
out = []
for i in sys.argv[2:]:
    out += [f"## ^{i}", "  plain (in use): " + A[i][:420], "  std (local):    " + S[i][:420], "  draft:          " + N[i][:420], ""]
(base / f"samples-{lg}.txt").write_text("\n".join(out), encoding="utf-8")
print(len(sys.argv) - 2, "samples")
