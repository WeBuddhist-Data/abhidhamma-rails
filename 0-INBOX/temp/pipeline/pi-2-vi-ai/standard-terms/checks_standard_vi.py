"""Checks for the standard-terms pass on pi-2 Vietnamese plain rails (read only).

Per chapter: number of variant-reading brackets (any [...] holding an edition siglum or «?») and of all [...];
then the identical-Pāli → identical-Vietnamese divergence groups of ../find_divergences_vi.py: a1-a4 within pi-2
(segments, lines, clauses, items) and b1-b4 against pi-1 (pi-2 strings whose Pāli is identical to a pi-1 string
but whose Vietnamese differs from pi-1's), run on the folder given. vi_common.ensure_backup() is not called.

usage: python -I -X utf8 -B checks_standard_vi.py [vietnamese_split_dir]   (default: the live rails folder)
"""
import os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
import vi_common
import find_divergences_vi as F

VDIR = sys.argv[1] if len(sys.argv) > 1 else os.path.join(
    vi_common.ROOT, r"AI_translation\vietnamese\pi-2-vietnamese-plain-rails_split_chapters")
vi_common.CUR["vdir"] = VDIR
SIG = re.compile(r"\[[^\]]*(?:Sī\.|Syā\.|Ka\.|Kaṃ\.|Pī\.|Bahūsu|Sabbattha|\?)[^\]]*\]")
ALLB = re.compile(r"\[[^\]]*\]")

tot = 0
for part in vi_common.PARTS:
    t = open(os.path.join(VDIR, part + ".md"), encoding="utf-8-sig").read()
    n = len(SIG.findall(t))
    tot += n
    print(f"brackets {part}: {n} (all [..]: {len(ALLB.findall(t))})")
print("brackets total:", tot)
s2, l2, c2, i2 = F.collect(vi_common.segments, vi_common.PARTS, vi_common.short)
s1, l1, c1, i1 = F.collect(vi_common.segments1, vi_common.P1_PARTS, F.short1)
n = [F.report(s2, "a1")[1], F.report(l2, "a2", minlen=12)[1], F.report(c2, "a3", minlen=12)[1],
     F.report(i2, "a4", minlen=8, cross_only=True)[1]]
m = [F.report_b(s2, s1, "b1")[1], F.report_b(l2, l1, "b2", minlen=12)[1], F.report_b(c2, c1, "b3", minlen=12)[1],
     F.report_b(i2, i1, "b4", minlen=8)[1]]
print("divergence groups: a1 %d, a2 %d, a3 %d, a4 %d | b1 %d, b2 %d, b3 %d, b4 %d" % tuple(n + m))
