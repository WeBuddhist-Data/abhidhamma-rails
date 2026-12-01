"""List the plain -> std rendering changes of the Marathi pi-2 termbase (same keys, same order), per sense."""
import re, sys, pathlib, collections
HERE = pathlib.Path(__file__).resolve().parent
REPO = HERE.parents[4]
def parse(p):
    out = []
    for l in open(p, encoding="utf-8"):
        m = re.match(r"^(.*?): \{(.*)\}\s*$", l)
        if not m: continue
        senses = [s.strip() for s in re.split(r"; (?=[^:;]*\([^)]*\): )|; (?=[a-z][^:]*: )", m.group(2))]
        out.append((m.group(1), m.group(2)))
    return out
pl = parse(HERE.parent / "backup-mr-plain/pi-2-pali-marathi-termbase-plain.md")
sd = parse(HERE.parent / "pi-2-pali-marathi-termbase-std.md")
assert [k for k, _ in pl] == [k for k, _ in sd], "keys differ"
def rend(v):
    # renderings: the text after the last ': ' of each sense
    return [x.rsplit(": ", 1)[-1] for x in re.split(r"; (?=[^;]*?: )", v)]
pairs = collections.Counter(); ex = {}
for (k, a), (_, b) in zip(pl, sd):
    if a == b: continue
    ra, rb = rend(a), rend(b)
    if len(ra) != len(rb):
        pairs[(" ; ".join(ra), " ; ".join(rb))] += 1; ex.setdefault((" ; ".join(ra), " ; ".join(rb)), k); continue
    for x, y in zip(ra, rb):
        if x != y:
            pairs[(x, y)] += 1; ex.setdefault((x, y), k)
for (x, y), n in sorted(pairs.items(), key=lambda kv: -kv[1]):
    print(f"{n}\t{ex[(x, y)]}\t{x}\t=>\t{y}")
