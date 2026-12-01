"""cores.py [CH ...] [--dir=stage4] [--min=1]: the unique change cores «[old → new]» (no context) over the chapters,
with counts and a first block id, sorted by count: the pattern list to read."""
import sys, pathlib, re, collections, difflib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from common import *
opts = dict((a[2:].split("=", 1) + [""])[:2] for a in sys.argv[1:] if a.startswith("--"))
chs = [a for a in sys.argv[1:] if not a.startswith("--")]
d = HERE / opts.get("dir", "stage4")
old = {b[0]: b[1] for _, bl, _ in load(SRC) for b in bl}
cnt = collections.Counter(); first = {}
for ch, bl, _ in load(d):
    if chs and not any(ch.startswith(c + "-") or ch == c for c in chs): continue
    for b in bl:
        a = re.sub(r"\[\^\d+\]", "", old[b[0]]).split(); n = re.sub(r"\n\[\^\d+\]: .*", "", re.sub(r"\[\^\d+\]", "", b[1])).split()
        a = [re.sub(r"[,.;?“”‘’–]+$|^[“‘(]", "", x) for x in a]; n = [re.sub(r"[,.;?“”‘’–]+$|^[“‘(]", "", x) for x in n]
        sm = difflib.SequenceMatcher(a=a, b=n, autojunk=False)
        for op, a1, a2, b1, b2 in sm.get_opcodes():
            if op == "equal": continue
            s = " ".join(a[a1:a2]) + " → " + " ".join(n[b1:b2])
            cnt[s] += 1; first.setdefault(s, b[0])
mn = int(opts.get("min", 1))
for s, k in cnt.most_common():
    if k >= mn: print(f"{k:4d} {first[s]:>7} {s[:200]}")
print(len(cnt), "unique", file=sys.stderr)
