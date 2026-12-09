"""(pi-7 copy of ../../pi-6-plain/plain-fix/vocab.py) Words of the pi-7 plain (dev copy of the chapters) with their count, and their count in the approved plain pi-1 / pi-2 /
pi-3 / pi-4 tracks (scratch copies): words frequent in pi-5 and rare or absent in the earlier books are where the plain
pi-5 differs. usage: vocab.py [hi|mr] [min] [ratio]"""
import sys, re, os, pathlib, collections
lg = sys.argv[1] if len(sys.argv) > 1 else "hi"; mn = int(sys.argv[2]) if len(sys.argv) > 2 else 30
REF = pathlib.Path("/private/tmp/claude-501/s/842602543702/scratchpad"); nm = {"hi": "hindi", "mr": "marathi"}[lg]
WRD = re.compile(r"[ऀ-ॣॱ-ॿ]+(?:-[ऀ-ॣॱ-ॿ]+)*")
def cnt(t):
    t = re.sub(r"\[[^\]]*\]", " ", t); t = re.sub(r"(?m)^!\[\[.*$", "", t)
    return collections.Counter(WRD.findall(t))
c5 = collections.Counter()
for p in (pathlib.Path(os.environ["DIR"]) if os.environ.get("DIR") else REF / "pi7dev" / lg).glob("*.md"): c5 += cnt(p.read_text(encoding="utf-8"))
old = collections.Counter()
for k in "123456": old += cnt((REF / "ref7" / lg / f"pi-{k}-{nm}-plain.md").read_text(encoding="utf-8"))
tot5, toto = sum(c5.values()), sum(old.values())
rows = [(w, n, old[w]) for w, n in c5.items() if n >= mn and old[w] * tot5 < n * toto * float(sys.argv[3] if len(sys.argv) > 3 else 0.1)]
rows.sort(key=lambda r: -r[1])
for w, n, o in rows: print(f"{n}\t{o}\t{w}")
