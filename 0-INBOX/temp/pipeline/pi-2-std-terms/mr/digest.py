"""digest.py CH [--dir=stage4] [--ctx=3]: the chapter's changes against the backup as unique word-diff snippets
(«… ctx [old → new] ctx …»), deduplicated, with counts and a first block id: the reading list of the rework."""
import sys, pathlib, re, collections, difflib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from common import *
opts = dict((a[2:].split("=", 1) + [""])[:2] for a in sys.argv[1:] if a.startswith("--"))
chs = [a for a in sys.argv[1:] if not a.startswith("--")]
d = HERE / opts.get("dir", "stage4"); C = int(opts.get("ctx", 3))
old = {b[0]: b[1] for _, bl, _ in load(SRC) for b in bl}
cnt = collections.Counter(); first = {}
for ch, bl, _ in load(d):
    if chs and not any(ch.startswith(c + "-") or ch == c for c in chs): continue
    for b in bl:
        a = re.sub(r"\[\^\d+\]", "", old[b[0]]).split(); n = re.sub(r"\n\[\^\d+\]: .*", "", re.sub(r"\[\^\d+\]", "", b[1])).split()
        sm = difflib.SequenceMatcher(a=a, b=n, autojunk=False)
        ops = [o for o in sm.get_opcodes() if o[0] != "equal"]
        # merge nearby ops
        groups = []
        for o in ops:
            if groups and o[1] - groups[-1][-1][2] <= 2: groups[-1].append(o)
            else: groups.append([o])
        for g in groups:
            a1, a2, b1, b2 = g[0][1], g[-1][2], g[0][3], g[-1][4]
            s = " ".join(n[max(0, b1 - C):b1]) + " [" + " ".join(a[a1:a2]) + " → " + " ".join(n[b1:b2]) + "] " + " ".join(n[b2:b2 + C])
            cnt[(ch, s)] += 1; first.setdefault((ch, s), b[0])
for (ch, s), k in sorted(cnt.items(), key=lambda kv: (kv[0][0], first[kv[0]])):
    print(f"{k:3d} {first[(ch, s)]:>7} {s}")
