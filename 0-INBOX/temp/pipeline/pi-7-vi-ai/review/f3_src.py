"""F3: search strings (regex) in the rails builders build_rails_*_vi.py. usage: f3_src.py RE [RE ...] [--w N]. console only"""
import pathlib, re, sys
R = pathlib.Path(__file__).resolve().parents[1] / "rails"
a = sys.argv[1:]
w = 230
if "--w" in a:
    k = a.index("--w"); w = int(a[k + 1]); del a[k:k + 2]
for rx in a:
    print("##", rx)
    for p in sorted(R.glob("build_rails_*_vi.py")):
        for i, l in enumerate(p.read_text(encoding="utf-8").split("\n"), 1):
            if re.search(rx, l):
                print(f"{p.name[12:-6]}:{i}: {l.strip()[:w]}")
