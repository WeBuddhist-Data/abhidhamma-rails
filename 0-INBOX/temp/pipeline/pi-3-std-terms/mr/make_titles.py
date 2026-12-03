"""The bāhiramātikā titles of the Marathi pi-3 as pi-1's approved Marathi text has them (mr-brief: "the mātikā and every
bāhiramātikā title follow pi-1's approved Marathi text word for word, except D30 terms").

Inputs: pi-1's Pāli and Marathi mātikā (AI_translation/{pali,marathi/...}/1-matika.md, aligned line by line), the pi-3
Pāli and the Marathi plain backup (ch 2, ^3-77 … ^3-170, where every title stands in the nominative). For each pi-3
title: the Pāli key, the plain Marathi stem (the words before «घटना»; the plain stem is the same in every case, as the
f pl adjective is), the pi-1 title (D30: जोडलेले / वेगळे → सम्प्रयुक्त / विप्रयुक्त), and its oblique stem (the words
that agree with धम्म, from the right, -ले → -ल्या, -णारे → -णाऱ्या, -चे → -च्या, up to the first bare noun of each
conjunct). Eight titles (*āsava- / parāmāsa- / kilesavippayuttā (a)sāsavā …*, *na hetū (a)sahetukā*) are not in pi-1's mātikā in this form; their
wording is pi-1's own nikkhepa text (^1-1116 …: «आस्रवांपासून वेगळे, आस्रवांचा विषय होणारे धम्म», «स्वतः हेतू नसलेले, हेतूंसह असलेले धम्म»).
usage: make_titles.py  → titles.tsv (read by swap_rules.py)
"""
import sys, pathlib, re, csv
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from common import *

R = REPO / "AI_translation"
P1 = [l for l in open(R / "pali/pi-1_split_chapters/1-matika.md", encoding="utf-8") if l.startswith("(")]
M1 = [l for l in open(R / "marathi/pi-1-marathi-plain-rails_split_chapters/1-matika.md", encoding="utf-8") if l.startswith("(")]
if len(P1) != 350 or len(M1) != 350:
    sys.exit(f"pi-1 mātikā not read in full ({len(P1)} / {len(M1)}): brctl download and retry")


def sp(s):
    s = re.sub(r"^\([^)]*\)\s*", "", s); s = re.sub(r"\s*\^[\w-]+\s*$", "", s); s = re.sub(r"\[[^\]]*\]", "", s)
    return re.sub(r"[.\s]+$", "", s).strip()


def sm(s):
    s = sp(s); s = re.sub(r"\[\^\w+\]", "", s); s = re.sub(r"\s*\([^)]*\)", "", s)
    return re.sub(r"\s+", " ", s).strip()


def norm(p):
    p = re.sub(r"\s+", " ", p.lower().replace("ṇṇ", "nn")).strip()
    m = re.match(r"(.+?) dhammā (.+)$", p)          # «hetū ceva dhammā sahetukā ca» → «hetū ceva sahetukā ca dhammā»
    if m and not p.endswith(" dhammā") and "kho pana" not in p:
        p = m.group(1) + " " + m.group(2) + " dhammā"
    return p


def d30(t):
    t = re.sub(r"(?<![ऀ-ॿ])जोडलेले", "सम्प्रयुक्त", t)
    return re.sub(r"(?<![ऀ-ॿ])वेगळे", "विप्रयुक्त", t)


T = {}
for p, m in zip(P1, M1):
    T[norm(sp(p))] = d30(sm(m))
NIKKHEPA = {   # pi-1's own text (^1-1116, ^1-1117, ^1-1191 …, ^1-1257 …), D30 applied
    "āsavavippayuttā sāsavā dhammā": "आस्रवांपासून विप्रयुक्त, आस्रवांचा विषय होणारे धम्म",
    "āsavavippayuttā anāsavā dhammā": "आस्रवांपासून विप्रयुक्त, आस्रवांचा विषय न होणारे धम्म",
    "parāmāsavippayuttā parāmaṭṭhā dhammā": "परामर्शापासून विप्रयुक्त, परामर्शाचा विषय होणारे धम्म",
    "parāmāsavippayuttā aparāmaṭṭhā dhammā": "परामर्शापासून विप्रयुक्त, परामर्शाचा विषय न होणारे धम्म",
    "kilesavippayuttā saṃkilesikā dhammā": "क्लेशांपासून विप्रयुक्त, क्लेशांचा विषय होणारे धम्म",
    "kilesavippayuttā asaṃkilesikā dhammā": "क्लेशांपासून विप्रयुक्त, क्लेशांचा विषय न होणारे धम्म",
    "na hetū sahetukā dhammā": "स्वतः हेतू नसलेले, हेतूंसह असलेले धम्म",
    "na hetū ahetukā dhammā": "स्वतः हेतू नसलेले, हेतू नसलेले धम्म",
}
T.update(NIKKHEPA)

NOUNS = {"हेतू", "आलम्बन", "आस्रव", "संयोजन", "ग्रन्थ", "ओघ", "योग", "नीवरण", "परामर्श", "क्लेश", "प्रत्यय", "विषय",
         "विषयही", "उपादान", "मार्ग", "प्रमुख", "धम्म"}
CONJ = {"व", "आणि", "पण", "किंवा"}


def oblique(title):
    """«… होणारे धम्म» → «… होणाऱ्या» (the stem before धम्मां-)"""
    w = title.split(" ")
    assert w[-1] == "धम्म", title
    w = w[:-1]
    stop = False
    for k in range(len(w) - 1, -1, -1):
        x = w[k]; bare = x.rstrip(",")
        if bare in CONJ or x.endswith(","):
            stop = False
            if bare in CONJ:
                continue
        if stop:
            continue
        core, cl = (bare[:-2], "ही") if bare.endswith("ही") and len(bare) > 3 else (bare, "")
        new = None
        if core.endswith("णारे"): new = core[:-4] + "णाऱ्या"
        elif core.endswith("ले"): new = core[:-2] + "ल्या"
        elif core.endswith("चे"): new = core[:-2] + "च्या"; stop = True
        elif core in NOUNS: stop = True
        if new:
            w[k] = new + cl + ("," if x.endswith(",") else "")
    return " ".join(w)


def main():
    Pp = {i: c for _, bl, _ in load(PALI) for i, c in bl}; Mm = {i: c for _, bl, _ in load(SRC) for i, c in bl}
    ids = [i for _, bl, _ in load(PALI) for i, _ in bl]
    rows, seen, nf = [], {}, []
    for k in ids[ids.index("3-77"):ids.index("3-170") + 1]:
        p0 = BR.sub("", Pp[k].strip().split("\n")[0]); m0 = BR.sub("", Mm[k].strip().split("\n")[0])
        ps = [s.strip() for s in re.split(r"…(?:pe…)?", p0) if s.strip()]
        ms = [s.strip() for s in re.split(r"…", m0) if s.strip()]
        if len(ps) != len(ms):
            sys.exit(f"title segments differ in {k}")
        for p, m in zip(ps, ms):
            x = re.match(r"(.*?dhammā)(?![a-zāīūṃñṅṇṭḍḷ])", p)   # also «vipākadhammadhammā» (one word)
            if not x:
                continue
            pk = norm(x.group(1)); y = re.match(r"(.*?) ?घटना(?!ं)", m)   # «X घटनांपैकी नसलेल्या घटना» (no …): the stem runs to the last घटना
            if pk not in T:
                nf.append((k, pk)); continue
            stem = y.group(1).strip()
            if pk in seen:
                if seen[pk] != stem:
                    sys.exit(f"two plain stems for {pk}: {seen[pk]} / {stem}")
                continue
            seen[pk] = stem
            nom = T[pk]
            rows.append((pk, stem, nom, oblique(nom), "nikkhepa" if pk in NIKKHEPA else "pi-1 mātikā", k))
    if nf:
        sys.exit(f"not found in pi-1: {nf}")
    st = [r[1] for r in rows]
    if len(set(st)) != len(st):
        sys.exit(f"one plain stem for two titles: {sorted(x for x in st if st.count(x) > 1)}")
    with open(HERE / "titles.tsv", "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, delimiter="\t", lineterminator="\n")
        w.writerow(["pali", "plain_stem", "std", "std_oblique_stem", "source", "first"])
        w.writerows(rows)
    print(len(rows), "titles")


if __name__ == "__main__":
    main()
