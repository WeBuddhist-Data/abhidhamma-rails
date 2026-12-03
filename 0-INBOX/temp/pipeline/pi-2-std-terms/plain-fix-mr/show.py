"""show.py <dir> <regex> [width] [max]: matches in the chapters of <dir> with block ids"""
import sys, re, pathlib
d = pathlib.Path(sys.argv[1]); rx = re.compile(sys.argv[2]); w = int(sys.argv[3]) if len(sys.argv) > 3 else 60; mx = int(sys.argv[4]) if len(sys.argv) > 4 else 12
k = 0
for f in sorted(d.glob("*.md")):
    for c in re.findall(r".*?\^[0-9A-Za-z-]+[ \t]*(?:\n|$)", f.read_text(encoding="utf-8"), re.S):
        i = re.search(r"\^([0-9A-Za-z-]+)[ \t]*\n?$", c).group(1)
        for m in rx.finditer(c):
            print(f"^{i}: …" + c[max(0, m.start()-w):m.end()+w].replace("\n", " / ") + "…"); k += 1
            if k >= mx: print("(more)"); sys.exit()
print("total", k)
