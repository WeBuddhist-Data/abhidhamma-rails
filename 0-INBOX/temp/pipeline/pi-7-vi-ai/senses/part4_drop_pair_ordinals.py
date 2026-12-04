import re
import sys

path = sys.argv[1]
with open(path, encoding="utf-8", newline="") as f:
    lines = f.read().split("\n")

ords = (r"(?:the hundredth and last|(?:twenty|thirty|forty|fifty|sixty|seventy|eighty|ninety)-"
        r"(?:first|second|third|fourth|fifth|sixth|seventh|eighth|ninth)|first|second|third|fourth|fifth|"
        r"sixth|seventh|eighth|ninth|tenth|eleventh|twelfth|thirteenth|fourteenth|fifteenth|sixteenth|"
        r"seventeenth|eighteenth|nineteenth|twentieth|thirtieth|fortieth|fiftieth|sixtieth|seventieth|"
        r"eightieth|ninetieth)")
pat = re.compile(r", " + ords + r" pair of the matrix")
changed = 0
for i, line in enumerate(lines):
    if line.startswith("#"):
        continue
    new = pat.sub(", a pair of the matrix", line)
    if new != line:
        lines[i] = new
        changed += 1
left = [l for l in lines if not l.startswith("#") and re.search(ords + r" pair of the matrix", l)]
with open(path, "w", encoding="utf-8", newline="") as f:
    f.write("\n".join(lines))
print("lines changed:", changed, "| ordinal pair tags left:", len(left))
