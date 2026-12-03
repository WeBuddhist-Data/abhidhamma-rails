"""The bāhiramātikā titles of the Marathi pi-3 (^3-77 … ^3-170, the nominative «… dhammā» titles) against pi-1's approved
Marathi text, Pāli title by Pāli title. Adapted from ../hi/titles_check.py; independent of titles.tsv / make_titles.py
(it reads the built chapters, not the swap's table). pi-1's mātikā lines are split into their titles (", " in the Pāli and
the Marathi, when both give the same number); a title not in pi-1's mātikā in that form is looked up in pi-1's whole
Marathi text (the nikkhepa, ^1-1116 …). pi-1 still has the plain जोडलेले / वेगळे for *sampayutta* / *vippayutta* (D30
back-port pending): a title that differs only there counts as "D30 only".
usage: titles_check.py [DIR]   (default: the chapters in AI_translation/marathi/)"""
import sys, pathlib, re
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from common import *

R = REPO / "AI_translation"
P1D = R / "pali/pi-1_split_chapters"; M1D = R / "marathi/pi-1-marathi-plain-rails_split_chapters"
P1 = [l for l in open(P1D / "1-matika.md", encoding="utf-8") if l.startswith("(")]
M1 = [l for l in open(M1D / "1-matika.md", encoding="utf-8") if l.startswith("(")]
if len(P1) != 350 or len(M1) != 350:
    sys.exit(f"pi-1 mātikā not read in full ({len(P1)} / {len(M1)}): brctl download and retry")


def strip_p(s):
    s = re.sub(r"^\([^)]*\)\s*", "", s); s = re.sub(r"\s*\^[\w-]+\s*$", "", s); s = re.sub(r"\[[^\]]*\]", "", s)
    return re.sub(r"[.\s]+$", "", s).strip()


def strip_m(s):
    s = re.sub(r"^\([^)]*\)\s*", "", s); s = re.sub(r"\s*\^[\w-]+\s*$", "", s); s = re.sub(r"\[\^\w+\]", "", s)
    s = re.sub(r"\[[^\]]*\]", "", s); s = re.sub(r"\s*\([^)]*\)", "", s)
    return re.sub(r"\s+", " ", re.sub(r"[.\s]+$", "", s)).strip()


def key(p):
    p = re.sub(r"\s+", " ", p.lower().replace("ṇṇ", "nn")).strip()
    m = re.match(r"(.+?) dhammā (.+)$", p)          # «hetū ceva dhammā sahetukā ca» → «hetū ceva sahetukā ca dhammā»
    if m and not p.endswith(" dhammā") and "kho pana" not in p:
        p = m.group(1) + " " + m.group(2) + " dhammā"
    return p


M = {}
for p, h in zip(P1, M1):
    p, h = strip_p(p), strip_m(h)
    M[key(p)] = h
    ps = [x for x in re.split(r",\s*", p) if x.strip()]
    hs = [x for x in re.split(r"(?<=धम्म), ", h) if x.strip()]
    if len(ps) == len(hs) > 1:
        for a, b in zip(ps, hs):
            M[key(a)] = b.strip()
M1ALL = re.sub(r"\s+", " ", " ".join(strip_m(l) for f in sorted(M1D.glob("*.md")) for l in open(f, encoding="utf-8")))


def back30(s):
    return re.sub(r"(?<![ऀ-ॿ])सम्प्रयुक्त", "जोडलेले", re.sub(r"(?<![ऀ-ॿ])विप्रयुक्त", "वेगळे", s))


d = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else OUT
B = {b[0]: b[1] for _, bl, _ in load(d) for b in bl}
Pp = {b[0]: b[1] for _, bl, _ in load(PALI) for b in bl}
ids = [i for _, bl, _ in load(PALI) for i, _ in bl]
same = diff = nf = d30 = text = 0
for k in ids[ids.index("3-77"):ids.index("3-170") + 1]:
    ps = [s.strip() for s in re.split(r"…(?:pe…)?", re.sub(r"\[[^\]]*\]", "", Pp[k].strip().split("\n")[0])) if s.strip()]
    hs = [s.strip() for s in re.split(r"…(?:पे०…)?", B[k].strip().split("\n")[0]) if s.strip()]
    if len(ps) != len(hs):
        print("SEGMENTS", k, len(ps), len(hs)); diff += 1
        continue
    for p, h in zip(ps, hs):
        m = re.match(r"(.*?dhammā)(?![a-zāīūṃñṅṇṭḍḷ])", p)
        if not m:
            continue
        pt = key(m.group(1))
        ht = strip_m(h)
        x = re.search(r" धम्म(?![ऀ-ॿ])", ht)
        ht = ht[:x.end()] if x else ht
        ref = M.get(pt)
        if ref == ht:
            same += 1
        elif ref is not None and back30(ht) == ref:
            d30 += 1
        elif ref is None and (ht in M1ALL or back30(ht) in M1ALL or back30(ht)[:-5] in M1ALL):
            text += 1; print("FOUND-IN-PI1-TEXT", k, pt, "|", ht)
        elif ref is None:
            nf += 1; print("NOTFOUND", k, pt, "|", ht)
        else:
            diff += 1; print("DIFF", k, pt, "\n   pi1:", ref, "\n   pi3:", ht)
print("same", same, "D30 only", d30, "pi-1 nikkhepa text", text, "diff", diff, "notfound", nf)
