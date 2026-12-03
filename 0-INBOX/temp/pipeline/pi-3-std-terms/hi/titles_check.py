"""Step 6 (fix6-brief.md): the bāhiramātikā titles of pi-3 (^3-77 … ^3-170, the nominative «… dhammā» titles) against
pi-1's approved Hindi text (AI_translation/hindi/pi-1-hindi-plain-rails_split_chapters/1-matika.md), Pāli title by Pāli
title. Adapted from the reviewer's review6/titles.py: pi-1's mātikā lines are split into their titles (", " in the Pāli
and the Hindi, when both give the same number), so a line with two or three titles is matched too.
usage: titles_check.py [DIR]   (default: the chapters in AI_translation/hindi/)"""
import sys, pathlib, re
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from common import *

R = REPO / "AI_translation"
P1 = [l for l in open(R / "pali/pi-1_split_chapters/1-matika.md", encoding="utf-8") if l.startswith("(")]
H1 = [l for l in open(R / "hindi/pi-1-hindi-plain-rails_split_chapters/1-matika.md", encoding="utf-8") if l.startswith("(")]


def strip_p(s):
    s = re.sub(r"^\([^)]*\)\s*", "", s); s = re.sub(r"\s*\^[\w-]+\s*$", "", s); s = re.sub(r"\[[^\]]*\]", "", s)
    return re.sub(r"[.\s]+$", "", s).strip()


def strip_h(s):
    s = re.sub(r"^\([^)]*\)\s*", "", s); s = re.sub(r"\s*\^[\w-]+\s*$", "", s); s = re.sub(r"\[\^\w+\]", "", s)
    s = re.sub(r"\[[^\]]*\]", "", s); s = re.sub(r"\s*\([^)]*\)", "", s)
    return re.sub(r"[।.\s]+$", "", s).strip()


key = lambda p: re.sub(r"\s+", " ", p.lower()).strip()
M = {}
for p, h in zip(P1, H1):
    p, h = strip_p(p), strip_h(h)
    M[key(p)] = h
    ps = [x for x in re.split(r",\s*", p) if x.strip()]
    hs = [x for x in re.split(r"(?<=धम्म), ", h) if x.strip()]
    if len(ps) == len(hs) > 1:
        for a, b in zip(ps, hs):
            M[key(a)] = b.strip()

d = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else OUT
B = {b[0]: b[1] for _, bl, _ in load(d) for b in bl}
Pp = {b[0]: b[1] for _, bl, _ in load(PALI) for b in bl}
ids = [i for _, bl, _ in load(PALI) for i, _ in bl]
same = diff = nf = d30 = 0
H1ALL = re.sub(r"\s+", " ", " ".join(strip_h(h) for h in H1))


def back30(s):
    """pi-1 has the plain जुड़े / अलग for *sampayutta* / *vippayutta* (D30 back-port pending): compare without that difference"""
    return s.replace("सम्प्रयुक्त", "जुड़े").replace("विप्रयुक्त", "अलग")


for k in ids[ids.index("3-77"):ids.index("3-170") + 1]:
    ps = [s.strip() for s in re.split(r"…(?:pe…)?", Pp[k].strip().split("\n")[0]) if s.strip()]
    hs = [s.strip() for s in re.split(r"…(?:पे०…)?", B[k].strip().split("\n")[0]) if s.strip()]
    if len(ps) != len(hs):
        continue
    for p, h in zip(ps, hs):
        m = re.match(r"(.*?\bdhammā)\b", p)
        if not m:
            continue
        pt = key(re.sub(r"\[[^\]]*\]", "", m.group(1)))
        ht = strip_h(h)
        ht = re.split(r" धम्म\b", ht)[0] + " धम्म" if not ht.startswith("ऐसे धम्म") else re.split(r"(?<=हैं)", ht)[0]
        ht = re.sub(r"\s+", " ", ht).strip()
        ref = re.sub(r"\s+", " ", M[pt]).rstrip("।").strip() if pt in M else None
        if ref == ht:
            same += 1
        elif ref is not None and back30(ht) in (ref, ref.replace("जुड़ा", "जुड़े")):
            d30 += 1; print("D30", k, pt, "|", ht)
        elif ref is None and (ht in H1ALL or back30(ht) in H1ALL):
            same += ht in H1ALL; d30 += ht not in H1ALL; print("FOUND-IN-TEXT" + ("" if ht in H1ALL else " D30"), k, pt, "|", ht)
        elif ref is None:
            nf += 1; print("NOTFOUND", k, pt, "|", ht)
        else:
            diff += 1; print("DIFF", k, pt, "\n   pi1:", ref, "\n   pi3:", ht)
print("same", same, "D30 only", d30, "diff", diff, "notfound", nf)
