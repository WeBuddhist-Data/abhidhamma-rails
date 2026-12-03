import sys, re, pathlib
d = pathlib.Path(sys.argv[1]); pat = re.compile(sys.argv[2]); w = int(sys.argv[3]) if len(sys.argv) > 3 else 60
for f in sorted(d.glob("*.md")):
    t = f.read_text(encoding="utf-8")
    for m in pat.finditer(t):
        bid = re.search(r"\^([\w-]+)", t[m.end():]); print(f.stem[:6], bid.group(1) if bid else "?", "|", t[max(0, m.start()-w):m.end()+w].replace("\n", " / "))
