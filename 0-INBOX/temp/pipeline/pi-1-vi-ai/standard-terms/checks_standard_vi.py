"""Checks for the standard-terms pass on pi-1 Vietnamese plain rails (read only).

Per chapter: number of variant-reading brackets (any [...] holding an edition siglum or «?»), and the
identical-Pāli → identical-Vietnamese divergence groups of find_divergences_vi.py (a1 segments, a2 lines,
a3 clauses, a4 items, a5 string words), run on the folder given.

usage: python -I -X utf8 -B checks_standard_vi.py [vietnamese_split_dir]   (default: the live rails folder)
"""
import os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
import vi_common
import find_divergences_vi as F

VDIR = sys.argv[1] if len(sys.argv) > 1 else os.path.join(
    vi_common.ROOT, r"AI_translation\vietnamese\pi-1-vietnamese-plain-rails_split_chapters")
vi_common.CUR["vdir"] = VDIR
SIG = re.compile(r"\[[^\]]*(?:Sī\.|Syā\.|Ka\.|Kaṃ\.|Pī\.|Bahūsu|Sabbattha|\?)[^\]]*\]")
ALLB = re.compile(r"\[[^\]]*\]")


def diverging(groups):
    return sum(1 for v in groups.values() if len(v) > 1)


tot = 0
for part in vi_common.PARTS:
    t = open(os.path.join(VDIR, part + ".md"), encoding="utf-8-sig").read()
    n = len(SIG.findall(t))
    tot += n
    print(f"brackets {part}: {n} (all [..]: {len(re.findall(ALLB, t))})")
print("brackets total:", tot)
seg, line, clause = F.scan_a()
item, word = F.scan_items(), F.scan_words()
print("divergence groups: a1 %d, a2 %d, a3 %d, a4 %d, a5 %d" % tuple(
    diverging(g) for g in (seg, line, clause, item, word)))
