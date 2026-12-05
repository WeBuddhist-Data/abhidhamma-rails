import sys
sys.path.insert(0, r"D:\Work\OpenPecha\abhidhamma-rails\0-INBOX\temp\pipeline\pi-7-vi-ai\review")
from r12_lib import *
ci, s, e = map(int, sys.argv[1:4])
SP = re.compile(r"(?<=[.?!])\s+")
SQ = re.compile(r"(?<=[.?!])\s+|(?<=…)(?!\.)\s*")
def sents(l, pali):
    l = IDR.sub("", l).strip()
    if pali:
        l = l.replace("…pe…", "…")
    return l
seen = {}
for k, ch in enumerate(CH):
    a, b = pairs(ch)
    for i, (x, y) in enumerate(zip(a, b)):
        x1, y1 = sents(x, 1), sents(y, 0)
        sx, sy = SQ.split(x1), SQ.split(y1)
        if len(sx) != len(sy):
            sx, sy = SP.split(x1), SP.split(y1)
        out = []
        if len(sx) == len(sy):
            for p, v in zip(sx, sy):
                if re.fullmatch(r"\(\d+\)\.?|\.", p) and p.rstrip('.') == v.rstrip('.'): continue
                kk = p.rstrip("…. ").lower()
                vv = v.rstrip("…. ").lower()
                if seen.get(kk) == vv:
                    continue
                flag = "!!INC " if kk in seen else ""
                seen[kk] = vv
                out.append(f"{flag}{p}\n > {v}")
        else:
            out.append(f"##{len(sx)}/{len(sy)} {x1}\n > {y1}")
        if k == ci and s <= i < e and out:
            print(f"[{bid(x)}]" + (f"{len(out)}/{len(sx)}" if len(out) != len(sx) else ""))
            print("\n".join(out))
    if k == ci:
        break
