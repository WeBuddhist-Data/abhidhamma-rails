"""Marathi copy of ../plain-fix/titles_check.py (2026-12-06): LANG_=mr fixed, the list split on « आणि ». Titles check (hi-brief.md, step 3): the pi-4 titles and mātikā lists that pi-1 / pi-2 also have follow their approved
Hindi where the Pāli is the same. Adapted from ../../pi-3-std-terms/hi/titles_check.py (copied, not imported): pi-4 has no
Dhs mātikā titles, so it checks (1) the headings shared with pi-1 (the homage line T-1, «# … ^0», the mātikā heading
^…-M-0) against pi-1's approved chapters, and (2) every member of the khandha / āyatana / dhātu / sacca / indriya lists of
the mātikā (^4-M-2 … ^4-M-6) against the approved pi-3 Hindi (the std-terms book with the same lists: the Dhātukathā
mātikā), and, for information, the approved pi-1 / pi-2 (their std back-port is still pending, so «आँख» etc. differ there).
usage: titles_check.py [DIR]   (default: the chapters in AI_translation/hindi/)
plain-fix copy (2026-12-06, not imported): «approved pi-3» is the plain-profile pi-3 in ../../pi-3-std-terms/plain-out/ (the
std pi-3 is no longer in use), and every list member is also looked for in pi-1 / pi-2 (approved plain books); LANG_=mr for
Marathi (pi-1 chapters, books and pi-3 of ../../pi-3-std-terms/plain-out/AI_translation/marathi/)."""
import sys, pathlib, re
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "hi"))  # load / chunks / IDRE only (language-free)
import os
from common import *
LG = "marathi"
if LG == "marathi":
    pass


R = REPO / f"AI_translation/{LG}"
R3 = pathlib.Path(__file__).resolve().parents[2] / f"pi-3-std-terms/plain-out/AI_translation/{LG}"


def clean(s):
    s = re.sub(r"\[\^\w+\]", "", s); s = re.sub(r"\[[^\]]*\]", "", s); s = re.sub(r" \([^)]*\)", "", s)
    s = IDRE.sub("", s)
    return re.sub(r"\s+", " ", s).strip()


d = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else OUT
B = {b[0]: clean(b[1]) for _, bl, _ in load(d) for b in bl}
P1 = {}
for f in sorted((R / f"pi-1-{LG}-plain-rails_split_chapters").glob("*.md")):
    for c in chunks(f.read_text(encoding="utf-8"))[0]:
        P1[IDRE.search(c).group(1)] = clean(c)
APPROVED = clean(open(R3 / f"pi-3-{LG}-plain.md", encoding="utf-8").read())
OLD = " ".join(clean(open(R / f"pi-{n}-{LG}-plain.md", encoding="utf-8").read()) for n in (1, 2))
same = diff = 0
for mine, theirs in (("T-1", "T-1"), ("0", "0"), ("4-M-0", "1-M-0")):
    a, b = B.get(mine, ""), P1.get(theirs, "")
    ok = a == b
    same += ok; diff += not ok
    print("SAME" if ok else "DIFF", mine, "|", a, "|", "pi-1", theirs, "|", b)
for i in ("4-M-2", "4-M-3", "4-M-4", "4-M-5", "4-M-6"):
    lst = B[i].split(" – ", 1)[1].split(";")[0]
    for m in re.split(r", | आणि ", lst):
        m = m.strip()
        ok = m in APPROVED
        same += ok; diff += not ok
        print("SAME" if ok else "DIFF", i, "|", m, "| pi-1/2:", "same" if m in OLD else "differs")
print(f"same {same}, different {diff}")
