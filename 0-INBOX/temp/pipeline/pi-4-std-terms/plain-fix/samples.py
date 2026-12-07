"""pi-4 copy of ../../pi-3-std-terms/plain-fix/samples.py. 8 before / after samples: the plain text in use (backup), the std version (local), the draft (out-pi1-final).
usage: samples.py hi|mr [DIR] ID ID …   -> samples-<lang>.txt (DIR default out-pi1-final; Marathi has no std version)"""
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
A = segs(FIX.parent / f"backup-{lg}-text/pi-4-{L}-plain-rails_split_chapters")
S = segs(FIX.parent / f"backup-std-text-local/{L}/pi-4-{L}-plain-rails_split_chapters") if lg == "hi" else {}
args = sys.argv[2:]
d = args.pop(0) if args and not args[0][0].isdigit() and not args[0].startswith("4") else "out-pi1-final"
N = segs(base / d)
out = []
for i in args:
    out += [f"## ^{i}", "  plain (in use): " + A[i][:420], "  std (local):    " + S.get(i, "–")[:420], "  draft:          " + N[i][:420], ""]
(base / f"samples-{lg}.txt").write_text("\n".join(out), encoding="utf-8")
print(len(args), "samples")
