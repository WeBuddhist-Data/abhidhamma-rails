"""F1: show Pāli / Vietnamese line pairs (disk). usage: f1_pair.py [--ch a,b | --from --to] [--id ^7-..] [--p RE] [--v RE]
[-n MAX] [-w WIDTH around the match, 0 = whole] [--count]"""
import argparse
import pathlib
import re

P = pathlib.Path(r"D:\Work\OpenPecha\abhidhamma-rails\AI_translation\pali\pi-7_split_chapters")
V = pathlib.Path(r"D:\Work\OpenPecha\abhidhamma-rails\AI_translation\vietnamese\pi-7-vietnamese-plain-rails_split_chapters")


def lines(path):
    out, seg = [], []
    for ln in path.read_text(encoding="utf-8").split("\n"):
        if ln.strip():
            seg.append(ln)
            m = re.search(r" (\^\S+)$", ln)
            if m:
                out += [(m.group(1), x) for x in seg]
                seg = []
    return out + [("?", x) for x in seg]


ap = argparse.ArgumentParser()
ap.add_argument("--ch")
ap.add_argument("--from", dest="fr", default="1-00")
ap.add_argument("--to", default="5-20")
ap.add_argument("--id")
ap.add_argument("--p")
ap.add_argument("--v")
ap.add_argument("-n", type=int, default=30)
ap.add_argument("-w", type=int, default=0)
ap.add_argument("--count", action="store_true")
o = ap.parse_args()
ids = set(o.id.split(",")) if o.id else None
c = 0
per = {}
for f in sorted(P.glob("*.md")):
    num = f.name[:4]
    if num == "prea" or (o.ch and num not in o.ch.split(",")) or not (o.fr <= num <= o.to):
        continue
    for (b, p), (b2, v) in zip(lines(f), lines(V / f.name)):
        if ids and b.lstrip("^") not in ids:
            continue
        mp = re.search(o.p, p) if o.p else None
        mv = re.search(o.v, v) if o.v else None
        if (o.p and not mp) or (o.v and not mv):
            continue
        per[num] = per.get(num, 0) + 1
        c += 1
        if c <= o.n and not o.count:
            if o.w and mp:
                p = p[max(0, mp.start() - o.w):mp.end() + o.w]
            if o.w and mv:
                v = v[max(0, mv.start() - o.w):mv.end() + o.w]
            print(num, b, "\n  P", p, "\n  V", v)
print(c, "lines", per)
