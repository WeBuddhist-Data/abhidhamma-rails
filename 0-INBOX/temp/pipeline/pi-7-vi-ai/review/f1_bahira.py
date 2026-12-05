"""F1: catalogue of the «bāhiraṃ … āhārasamuṭṭhānaṃ … utusamuṭṭhānaṃ …» shapes (Pāli clause, count, IDs, Vietnamese clause)."""
import collections
import pathlib
import re
import sys

P = pathlib.Path(r"D:\Work\OpenPecha\abhidhamma-rails\AI_translation\pali\pi-7_split_chapters")
V = pathlib.Path(r"D:\Work\OpenPecha\abhidhamma-rails\AI_translation\vietnamese\pi-7-vietnamese-plain-rails_split_chapters")
fr, to = sys.argv[1:3]
w = int(sys.argv[3]) if len(sys.argv) > 3 else 170


def lines(path):
    return [x for x in path.read_text(encoding="utf-8").split("\n") if x.strip()]


cat = collections.defaultdict(list)
for f in sorted(P.glob("*.md")):
    if f.name[0] == "p" or not (fr <= f.name[:4] <= to):
        continue
    bid, pend = "", []
    for p, v in zip(lines(f), lines(V / f.name)):
        m = re.search(r" (\^\S+)$", p)
        hits = []
        pp = p.replace("…pe…", "…")
        vs = [x.start() for x in re.finditer(r"thuộc phần bên ngoài", v)]
        ms = list(re.finditer(r"[Bb]āhir(?:aṃ|e|ā|ānaṃ|assa)\w*", pp))
        ms = [x for x in ms if "āyatan" not in x.group(0)]
        for k, x in enumerate(ms):
            frag = pp[x.start():x.start() + w]
            frag = re.split(r"\. |; | \(\d", frag)[0]
            vv = v[max(0, vs[k] - 60):vs[k] + w] if k < len(vs) else "?"
            if re.match(r"(?:[Bb]āhir\w+ ?… ?|āhārasamuṭṭhān\w+ ?… ?|utusamuṭṭhān\w+(?: ?… ?| )|asaññasattānaṃ |bāhir\w+ )+"
                        r"(?:\w+ )?(?:ekaṃ )?mahābhūtaṃ", frag) or re.match(r"bāhire mahābhūte", frag):
                continue
            hits.append((frag, vv))
        pend += hits
        if m:
            for a, b in pend:
                cat[a].append((f.name[:4], m.group(1), b))
            pend = []
for a, v in sorted(cat.items(), key=lambda t: (t[1][0][0], t[0])):
    c = collections.Counter(x[0] for x in v)
    print(f"{len(v)}x {dict(c)} {v[0][1]}\n  P {a}\n  V {v[0][2]}")
print(len(cat), sum(map(len, cat.values())))
