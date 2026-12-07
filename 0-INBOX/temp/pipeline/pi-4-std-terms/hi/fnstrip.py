"""Copied for the Hindi pi-4 (2026-12-03) from ../../pi-3-std-terms/hi/fnstrip.py, unchanged in logic. Copy of ../../pi-2-std-terms/hi/fnstrip.py for the Hindi pi-3 (2026-12-02). Footnote-aware copies for the checks (the original check scripts stay unchanged): writes copies of the Hindi
chapters into hi/chk-fn/ with the «[^n]» markers and the «[^n]: …» definition lines removed (and, with --nobr, the
first-use Pāli brackets «(सङ्खार)» too, for the repeated-sentence check). Finish brief item 2 (2026-11-30): «…पे०…» is folded
back to «…» in the copies, because check_text.py counts «…» per line against the Pāli «…pe…» (the build's pe.py stage
checks the marking itself, block by block). usage: fnstrip.py [--nobr]"""
import sys, pathlib, re, csv
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from common import *   # hi/common.py: OUT = the Hindi chapters
dst = HERE / ("chk-fn-nobr" if "--nobr" in sys.argv else "chk-fn"); dst.mkdir(exist_ok=True)
BRS = sorted({" (" + r["bracket_hi"].split(" (", 1)[1] for r in csv.DictReader(open(STD / "brackets.tsv", encoding="utf-8"), delimiter="\t")
              if r["bracket_hi"] != r["term_hi"]} | {" (उपादा)"}, key=len, reverse=True)
n_m = n_d = n_b = n_pe = 0
for p in sorted(OUT.glob("*.md")):
    t = p.read_text(encoding="utf-8")
    t, k = re.subn(r"(?m)^\[\^\d+\]: .*\n?", "", t); n_d += k
    t, k = re.subn(r"\[\^\d+\]", "", t); n_m += k
    n_pe += t.count("…पे०…"); t = t.replace("…पे०…", "…")
    if "--nobr" in sys.argv:
        for b in BRS:
            n_b += t.count(b); t = t.replace(b, "")
    t = re.sub(r"\n{3,}", "\n\n", t).rstrip("\n") + "\n"
    (dst / p.name).write_text(t, encoding="utf-8")
print(dst.name, "markers", n_m, "definitions", n_d, "brackets", n_b, "…पे०… folded", n_pe)
