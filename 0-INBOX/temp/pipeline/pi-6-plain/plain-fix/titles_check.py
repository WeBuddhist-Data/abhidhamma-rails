"""Titles check for pi-6 (brief step 5): pi-6 copy (2026-12-07) of ../../pi-5-plain/plain-fix/titles_check.py. Same file in
../plain-fix-mr/ (the language from common.LG).
  1. the headings pi-6 shares with pi-1 (the homage line T-1 and «# … ^0») against pi-1's approved chapters;
  2. the book title as in use, no bracket gloss: ^6-0 and the closing line of ^6-10-482;
  3. every heading of the draft: a family's old (plain) wording left in a heading whose Pāli has the family's term;
  4. every yamaka title «### X …» against its closing line in the body (the same title: «X पर प्रश्नों के जोड़े पूरे हुए» /
     «“X” समाप्त»).
usage: titles_check.py [DIR]   (default out-pi1/) -> titles-check-<lg>.txt"""
import sys, re, pathlib, unicodedata
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from common import LG, REPO, load, chunks, IDRE, pali_index   # noqa
rules = __import__("rules_" + LG)
NAME = {"hi": "hindi", "mr": "marathi"}[LG]
TITLE = {"hi": "प्रश्नों के जोड़े", "mr": "जोड्या"}[LG]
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
t0, tend = B.get("6-0", ""), B.get("6-10-482", "")
ok = t0.lstrip("# ").strip() == TITLE and f"“{TITLE}”" in tend and "(" not in t0
bad += not ok
out.append(f"{'SAME' if ok else 'DIFF'} book title | ^6-0 «{t0}» | ^6-10-482 «…{tend[-80:]}»")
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
END = {"hi": r"^### (.+? पर प्रश्नों के जोड़े)$", "mr": r"^### (.+? जोड्या)$"}[LG]
CLOSE = {"hi": "{} पूरे हुए", "mr": "“{}” समाप्त"}[LG]
body = " ".join(t for i, t in B.items() if not t.startswith("#"))
kh = [(i, m.group(1)) for i, t in heads if (m := re.match(END, t))]
miss = [f"  ^{i} «{CLOSE.format(x)}» not in the body" for i, x in kh if CLOSE.format(x) not in body]
out.append(f"yamaka titles: {len(kh)}; with the same title in a closing line: {len(kh) - len(miss)}; without: {len(miss)}")
out += miss
(HERE / f"titles-check-{LG}.txt").write_text("\n".join(out) + "\n", encoding="utf-8")
print(f"titles-check-{LG}.txt: shared / title DIFF {bad}; headings {len(heads)}, old wording left {len(left)}; yamaka {len(kh)}, "
      f"closing differs {len(miss)}")
