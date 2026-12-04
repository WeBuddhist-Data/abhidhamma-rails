"""F1: compact look at one place. usage: f1_edit.py "ch|id|pali regex|vi regex|width|(n)" …  (disk texts, console only)"""
import pathlib
import re
import sys

P = pathlib.Path(r"D:\Work\OpenPecha\abhidhamma-rails\AI_translation\pali\pi-7_split_chapters")
V = pathlib.Path(r"D:\Work\OpenPecha\abhidhamma-rails\AI_translation\vietnamese\pi-7-vietnamese-plain-rails_split_chapters")


def lines(f):
    return [x for x in f.read_text(encoding="utf-8").split("\n") if x.strip()]


for arg in sys.argv[1:]:
    ch, bid, pa, va, w, num = (arg.split("|") + [""] * 6)[:6]
    w = int(w or 150)
    pa, va = pa.replace("/", "|"), va.replace("/", "|")
    f = next(P.glob(ch + "*"))
    seg = []
    for p, v in zip(lines(f), lines(V / f.name)):
        seg.append((p, v))
        m = re.search(r" (\^\S+)$", p)
        if m:
            if m.group(1) == "^" + bid:
                for p2, v2 in seg:
                    if num in p2:
                        a, b = re.search(pa, p2), re.search(va, v2)
                        if a:
                            print(ch, bid, num, "\n P", p2[max(0, a.start() - w // 2):a.start() + w], "\n V",
                                  v2[max(0, b.start() - w // 2):b.start() + int(w * 1.3)] if b else v2[:200])
            seg = []
