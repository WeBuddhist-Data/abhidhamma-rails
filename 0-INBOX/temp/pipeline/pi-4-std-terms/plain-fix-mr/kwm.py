"""Marathi plain pi-4 (backup, or DIR=…) phrase forms: for a Marathi regex, each distinct match with a few words of context and
counts; with a Pāli regex, only blocks whose Pāli has it, and the count of blocks without. usage: kwm.py MR_REGEX [PALI_REGEX] [--ctx]"""
import sys, re, os, pathlib, collections
H = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(H / "mr"))
from common import load, pali_index, mask
D = pathlib.Path(os.environ["DIR"]) if os.environ.get("DIR") else H / "backup-mr-text/pi-4-marathi-plain-rails_split_chapters"
P = pali_index()
a = [x for x in sys.argv[1:] if not x.startswith("--")]
rx = re.compile(a[0]); prx = re.compile(a[1]) if len(a) > 1 else None
c = collections.Counter(); blocks = collections.defaultdict(list); nop = collections.Counter()
for ch, bl, _ in load(D):
    for i, t in bl:
        m, _r = mask(t)
        for x in rx.finditer(m):
            k = m[max(0, x.start() - 25):x.end() + 25].replace("\n", " ") if "--ctx" in sys.argv else x.group(0)
            if prx and not prx.search(P.get(i, "")):
                nop[x.group(0)] += 1; continue
            c[k] += 1; blocks[k].append(i)
for k, v in c.most_common(60):
    print(v, k, blocks[k][:4])
if nop: print("no Pāli:", dict(nop))
