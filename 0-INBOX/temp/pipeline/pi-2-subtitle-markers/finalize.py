"""Put the refitted markers (refit.py → re/<lang>-x/pi-N.md) into the upload copies, with the cuts set by hand on top.
Hand-set: Hindi ^2-953 (fix_2-953.py), the opening list of ^2-751 in Hindi and Marathi (fix_align.py MANUAL), Marathi
^2-957. Only the markers may differ from the file in place. usage: finalize.py [--write]"""
import ast, re, sys
from pathlib import Path
W = Path(__file__).resolve().parent
sys.path.insert(0, str(W))
import fix_align as F
from refit import cut_positions
M = F.M
REPO = W.parents[3]
T = "3-TRANSFORMATIONS/Translations/"
FILES = [("hi", "pi-2", T + "hi-Contemporary-Hindi-Abhidhamma/pi-2-hindi-plain.md"),
         ("mr", "pi-2", T + "mr-Contemporary-Marathi-Abhidhamma/pi-2-marathi-plain.md"),
         ("hi", "pi-1", T + "hi-Contemporary-Hindi-Abhidhamma/pi-1-hindi-plain.md"),
         ("mr", "pi-1", T + "mr-Contemporary-Marathi-Abhidhamma/pi-1-marathi-plain.md"),
         ("en", "pi-1", T + "en-Contemporary-English-Abhidhamma/en-dhammasangani-ai.md")]
src = (W / "fix_2-953.py").read_text(encoding="utf-8")
anchors953 = ast.literal_eval(re.search(r"ANCHORS = (\[.*?\n\])", src, re.S).group(1))
HAND = {("hi", "^2-953"): dict(enumerate(anchors953)),
        ("hi", "^2-751"): dict(enumerate(F.MANUAL[("hi", "^2-751")])),
        ("mr", "^2-751"): dict(enumerate(F.MANUAL[("mr", "^2-751")])),
        # «…pe…edible food», «…pe…body base»: no break near the Pāli's, so the earlier cut stays
        ("en", "^1-163"): {1: "of which the noble ones declare:"},
        ("en", "^1-783"): {0: "and not a basis"}, ("en", "^1-785"): {0: "and not a basis"},
        ("mr", "^2-957"): {3: "अनुभव नसलेल्याच्या बोलण्याने काय होणार!"}}


def hand(seg, cuts):
    clean, pos = seg.replace(M, ""), cut_positions(seg)
    for k, phrase in sorted(cuts.items()):
        at = pos[k - 1] if k else 0
        pos[k] = clean.index(phrase, at) + len(phrase)
    assert pos == sorted(set(pos)) and all(clean[p] in " \n" for p in pos), pos
    out = clean
    for p in reversed(pos):
        out = out[:p] + M + out[p:]
    return out


for lang, book, f in FILES:
    new = (W / "re" / f"{lang}-x" / f"{book}.md").read_text(encoding="utf-8")
    cur = (REPO / f).read_text(encoding="utf-8")
    paras = new.split("\n\n")
    for i, p in enumerate(paras):
        m = re.search(r" (\^\S+)$", p)
        if m and (lang, m.group(1)) in HAND and not p.startswith(("#", "![[")):
            paras[i] = hand(p, HAND[(lang, m.group(1))])
    res = "\n\n".join(paras)
    assert res.replace(M, "") == cur.replace(M, ""), (f, "text differs")
    assert res.count(M) == cur.count(M)
    segs = sum(a != b for a, b in zip(res.split("\n\n"), cur.split("\n\n")))
    print(f"{Path(f).name}: {segs} segments with other marker positions than now")
    if "--write" in sys.argv:
        (REPO / f).write_text(res, encoding="utf-8", newline="")
