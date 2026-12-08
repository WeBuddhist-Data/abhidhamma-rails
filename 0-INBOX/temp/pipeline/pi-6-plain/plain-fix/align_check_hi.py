"""pi-5 copy (2026-12-07) of ../../pi-4-mr/align_check.py for Hindi: sentences also end at «।» (the Marathi script splits at «.?» only, so Hindi lines were compared whole). Cross-chapter alignment: identical Pāli sentences must have identical Marathi.
Sentences are compared only on lines where Pāli and Marathi split into the same
number of sentences. usage: align_check.py <pali_dir> <mr_dir> [--all]"""
import re, sys, pathlib, collections
pd, md = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
ID = re.compile(r"\s*\^[0-9A-Za-z-]+\s*$")
SPLIT = re.compile(r"(?<=[.?।])\s+")
f = lambda p: [ID.sub("", l) for l in p.read_text(encoding="utf-8").splitlines() if l.strip()]
seen = collections.defaultdict(lambda: collections.defaultdict(list))
skipped = 0
for p in sorted(pd.glob("*.md")):
    a, b = f(p), f(md / p.name)
    for i, (x, y) in enumerate(zip(a, b), 1):
        xs, ys = SPLIT.split(x.strip()), SPLIT.split(y.strip())
        if len(xs) != len(ys):
            skipped += 1
            xs, ys = [x.strip()], [y.strip()]
        for s, t in zip(xs, ys):
            if len(s) > 25:
                seen[s][t].append(f"{p.name.split('-')[0]}:{i}")
bad = {s: v for s, v in seen.items() if len(v) > 1}
print(f"repeated Pāli sentences: {sum(1 for v in seen.values() if sum(map(len, v.values())) > 1)}; "
      f"with differing Marathi: {len(bad)}; lines compared whole: {skipped}")
for s, v in list(bad.items())[: (10**6 if '--all' in sys.argv else 15)]:
    print("\nPĀLI:", s[:150])
    for t, locs in v.items():
        print("  ", locs[:6], t[:150])
