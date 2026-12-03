"""candidates: senses whose draft rendering (tb-draft-mr.md) is not in out-pi1 while the pre-commit plain termbase's rendering
for the same key and sense is -> loancand.txt"""
import re, pathlib
FIX = pathlib.Path(__file__).resolve().parent
TEXT = "".join(p.read_text(encoding="utf-8") for p in sorted((FIX / "out-pi1").glob("*.md")))
ENTRY = re.compile(r"^(.+?): \{(.*)\}\s*$")
def load(p):
    d = {}
    for l in p.read_text(encoding="utf-8").split("\n"):
        m = ENTRY.match(l)
        if m: d[m.group(1)] = [x.rpartition(": ") for x in re.split(r"; (?=[^;]*: )", m.group(2))]
    return d
D, Pl = load(FIX / "tb-draft-mr.md"), load(FIX.parent / "backup-mr-plain/pi-2-pali-marathi-termbase-plain.md")
out = []
for k, ss in D.items():
    ps = Pl.get(k)
    if not ps: continue
    for i, (sense, _, r) in enumerate(ss):
        pr = next((x[2] for x in ps if x[0] == sense), ps[i][2] if i < len(ps) else None)
        if pr and r != pr and r.split(" … ")[0] not in TEXT and pr.split(" … ")[0] in TEXT:
            out.append(f"{k} | {sense[:50]} | draft «{r}» | plain «{pr}»")
(FIX / "loancand.txt").write_text("\n".join(out) + "\n", encoding="utf-8")
print(len(out))
