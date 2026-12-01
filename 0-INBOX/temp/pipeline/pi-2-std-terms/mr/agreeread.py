"""reading list of the agree.py changes: distinct (noun, change set) with the clause around the noun in the result.
usage: agreeread.py [--verbs] [--noun=X]"""
import sys, pathlib, re, collections
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from common import *
import make, agree
opts = dict((a[2:].split("=", 1) + [""])[:2] for a in sys.argv[1:] if a.startswith("--"))
data, *_ = make.build()
TAG = re.compile("[-]([^]*)")
# remember the position of each tagged noun: process block by block and record the windows
seen = collections.Counter(); ex = {}
for ch, bl, _ in data:
    for b in bl:
        n0 = len(agree.LOG)
        m, restore = mask(b[1])
        new = agree.process(m, b[0])
        for r in agree.LOG[n0:]:
            bid, gg, noun, num, changes = r
            if "verbs" in opts and not re.search(r"(?:अस|नस|हो|जा|राह)त[ोे]→", changes): continue
            if "noun" in opts and noun != opts["noun"]: continue
            key = (noun, re.sub(r"\S+?→", "", changes))
            seen[key] += 1
            if key not in ex:
                w = changes.split("; ")[-1].split("→")[-1]
                i = new.find(w)
                ex[key] = (bid, new[max(0, i - 120):i + 40].replace("\n", " / "))
for (noun, ch), n in seen.most_common():
    bid, ctx = ex[(noun, ch)]
    print(f"{n:4d} [{bid}] {noun}: {ch[:80]}\n        …{ctx}")
