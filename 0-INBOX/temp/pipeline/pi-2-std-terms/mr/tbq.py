"""usage: tbq.py KEY_REGEX [N] -- unique plain -> std rendering pairs (per sense) for termbase keys matching the regex"""
import re, sys, pathlib, collections
HERE = pathlib.Path(__file__).resolve().parent
def parse(p):
    return [(m.group(1), m.group(2)) for m in (re.match(r"^(.*?): \{(.*)\}\s*$", l) for l in open(p, encoding="utf-8")) if m]
pl = parse(HERE.parent / "backup-mr-plain/pi-2-pali-marathi-termbase-plain.md")
sd = parse(HERE.parent / "pi-2-pali-marathi-termbase-std.md")
rend = lambda v: [x.rsplit(": ", 1)[-1] for x in re.split(r"; (?=[^;]*?: )", v)]
rx = re.compile(sys.argv[1]); c = collections.Counter(); ex = {}
for (k, a), (_, b) in zip(pl, sd):
    if not rx.search(k): continue
    ra, rb = rend(a), rend(b)
    for x, y in (zip(ra, rb) if len(ra) == len(rb) else [(" ; ".join(ra), " ; ".join(rb))]):
        c[(x, y)] += 1; ex.setdefault((x, y), k)
for (x, y), n in c.most_common(int(sys.argv[2]) if len(sys.argv) > 2 else 30):
    print(n, ex[(x, y)], "|", x, "=>", y if y != x else "=")
