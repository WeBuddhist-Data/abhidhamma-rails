"""Marathi word stems most typical of the blocks whose Pāli matches a regex (count in those blocks, share of the word's
whole count), to find the plain rendering of a term. usage: lift.py PALI_RX [n]"""
import sys, re, collections, pathlib, unicodedata
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from common import load, SRC, pali_index
P = pali_index(); rx = re.compile(sys.argv[1]); n = int(sys.argv[2]) if len(sys.argv) > 2 else 12
H = {b[0]: re.sub(r"\[[^\]]*\]", " ", b[1]) for _, bl, _ in load(SRC) for b in bl}
allc, inc = collections.Counter(), collections.Counter(); nb = 0
for i, t in H.items():
    ws = re.findall(r"[ऀ-ॣॱ-ॿ\-]+", t)
    allc.update(ws)
    if rx.search(P.get(i, "")):
        inc.update(ws); nb += 1
sc = sorted(((inc[w] * inc[w] / allc[w], w) for w in inc if allc[w] >= 3 and len(w) > 2), reverse=True)
print(nb, "blocks:", " ".join(f"{w}:{inc[w]}/{allc[w]}" for _, w in sc[:n]))
