"""Titles check for pi-5 (brief step 4), written for pi-5 (2026-12-07; the pi-4 titles_check.py checked mātikā lists that
pi-5 lacks). Same file in ../plain-fix-mr/ (the language from common.LG).
  1. the headings pi-5 shares with pi-1 (the homage line T-1 and «# … ^0») against pi-1's approved chapters;
  2. the book title as in use, no bracket gloss: ^5-0 and the closing lines of ^5-918;
  3. every heading of the draft: a family's old (plain) wording left in a heading whose Pāli has the family's term;
  4. every kathā heading «… चर्चा» / «…चर्चा» against its closing line «… चर्चा समाप्त» in the body (the same title).
usage: titles_check.py [DIR]   (default out-pi1/) -> titles-check-<lg>.txt"""
import sys, re, pathlib, unicodedata
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from common import LG, REPO, load, chunks, IDRE, pali_index   # noqa
rules = __import__("rules_" + LG)
NAME = {"hi": "hindi", "mr": "marathi"}[LG]
TITLE = {"hi": "चर्चा के विषय", "mr": "चर्चेचे विषय"}[LG]
nfc = lambda s: unicodedata.normalize("NFC", s)
nfd = lambda s: unicodedata.normalize("NFD", s)


def clean(s):
    s = re.sub(r"\[\^\w+\]", "", s); s = re.sub(r"\[[^\]]*\]", "", s)
    s = IDRE.sub("", s.rstrip()); s = s.replace("↩️", "")
    return nfc(re.sub(r"\s+", " ", s).strip())


d = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else HERE / "out-pi1"
B = {b[0]: clean(b[1]) for _, bl, _ in load(d) for b in bl}
P = pali_index()
P1 = {}
for f in sorted((REPO / f"AI_translation/{NAME}/pi-1-{NAME}-plain-rails_split_chapters").glob("*.md")):
    for c in chunks(f.read_text(encoding="utf-8"))[0]:
        m = IDRE.search(c)
        if m and m.group(1) in ("T-1", "0"):
            P1[m.group(1)] = clean(c)
out, bad = [], 0
for i in ("T-1", "0"):
    ok = B.get(i) == P1.get(i)
    bad += not ok
    out.append(f"{'SAME' if ok else 'DIFF'} {i} | {B.get(i)} | pi-1 | {P1.get(i)}")
t0, tend = B.get("5-0", ""), B.get("5-918", "")
ok = t0.lstrip("# ").strip() == TITLE and f"“{TITLE}”" in tend and "(" not in t0
bad += not ok
out.append(f"{'SAME' if ok else 'DIFF'} book title | ^5-0 «{t0}» | ^5-918 «…{tend[-80:]}»")
heads = [(i, t) for i, t in B.items() if t.startswith("#")]
left = []
for i, t in heads:
    pt = P.get(i, "")
    tt = nfd(t) if LG == "hi" else t
    for f in rules.FAMILIES:
        if not f.subs or not f.pali.count(pt):
            continue
        for rx, _ in f.subs:
            m = rx.search(tt)
            if m:
                left.append(f"  ^{i} [{f.key}] «{nfc(m.group())}» in «{t}»")
                break
out.append(f"headings: {len(heads)}; old wording left in a heading whose Pāli has the term: {len(left)}")
out += left
END = {"hi": r"^#+ (?:\(\d+\) )?(?:\d+\. )?(.+? के विषय में चर्चा)$", "mr": r"^#+ (?:\(\d+\) )?(?:\d+\. )?(.+?चर्चा)$"}[LG]
body = " ".join(t for i, t in B.items() if not t.startswith("#"))
kh = [(i, m.group(1)) for i, t in heads if (m := re.match(END, t))]
miss = [f"  ^{i} «{x} समाप्त» not in the body" for i, x in kh if f"{x} समाप्त" not in body]
out.append(f"kathā headings: {len(kh)}; with the same title in a closing line «… समाप्त»: {len(kh) - len(miss)}; without: {len(miss)}")
out += miss
(HERE / f"titles-check-{LG}.txt").write_text("\n".join(out) + "\n", encoding="utf-8")
print(f"titles-check-{LG}.txt: shared / title DIFF {bad}; headings {len(heads)}, old wording left {len(left)}; kathā {len(kh)}, "
      f"closing differs {len(miss)}")
