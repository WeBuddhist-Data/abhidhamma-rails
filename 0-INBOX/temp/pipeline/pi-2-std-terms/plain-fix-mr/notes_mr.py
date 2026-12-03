"""DRAFT: the Marathi pi-2 notes, the Hindi decisions by analogy (../plain-fix/fix2/notes.py, small.py; user 2026-12-02):
 A. reading variants: only the Hindi 7 stay पाठभेद (^2-165, ^2-175, ^2-354, ^2-754, ^2-861, ^2-893, ^2-971); the other 27
    पाठभेद → लेखनभेद; ^2-971 samaggatā, a लेखनभेद in the Marathi, → पाठभेद (as Hindi and Marathi pi-1's durchen)
 B. understanding-only brackets: none in the Marathi (the Hindi «(अपना मानकर)» has no Marathi counterpart)
 C. ^2-187 «[पाठ में: …]»: no such note in the Marathi
 D. the references in Marathi: (सर्वत्र) → (सर्व आवृत्त्यांमध्ये), दीघनिकाय → दीघ निकाय, a. ni. / dī. ni. / ma. ni. →
    अंगुत्तर / दीघ / मज्झिम निकाय, dha. sa. N and धम्मसंगणी N → धम्मांची गणना N (Marathi pi-1's title)
Reads out-pi1-fn/ (the text with the draft footnotes), writes out-pi1-final/ with --write (a staging copy).
usage: notes_mr.py [--write]"""
import re, sys, pathlib
FIX = pathlib.Path(__file__).resolve().parent
SRC, DST = FIX / "out-pi1-fn", FIX / "out-pi1-final"
KEEP = {"2-165", "2-175", "2-354", "2-754", "2-861", "2-893", "2-971"}
BID = re.compile(r"\^([\w-]+)[ \t]*$", re.M)
files = sorted(SRC.glob("*.md")); text = {f.name: f.read_text(encoding="utf-8") for f in files}
cnt = {"A": 0, "keep": 0}
for n in text:
    t = text[n]; out = []; pos = 0
    for m in BID.finditer(t):
        seg = t[pos:m.end()]
        if m.group(1) in KEEP:
            cnt["keep"] += seg.count("[पाठभेद")
        else:
            cnt["A"] += seg.count("[पाठभेद"); seg = seg.replace("[पाठभेद", "[लेखनभेद")
        out.append(seg); pos = m.end()
    text[n] = "".join(out) + t[pos:]
SUBS = [("A", "सम्यक मार्गाने गेलेले [लेखनभेद (Ka.): samaggatā]", "सम्यक मार्गाने गेलेले [पाठभेद (Ka.): samaggatā]", 1),
        ("D", "(सर्वत्र)", "(सर्व आवृत्त्यांमध्ये)", 3), ("D", "दीघनिकाय पाहा", "दीघ निकाय पाहा", 2),
        ("D", "; a. ni. 6.16;", "; अंगुत्तर निकाय 6.16;", 1), ("D", "; a. ni. 8.14", "; अंगुत्तर निकाय 8.14", 3),
        ("D", "; dī. ni. 3.305", "; दीघ निकाय 3.305", 1), ("D", "; ma. ni. 1.148", "; मज्झिम निकाय 1.148", 1),
        ("D", "dha. sa. ", "धम्मांची गणना ", 3), ("D", "धम्मसंगणी ", "धम्मांची गणना ", 2)]
bad = (cnt["A"] != 27) + (cnt["keep"] != 6)
print("A relabelled", cnt["A"], "/ 27; kept पाठभेद", cnt["keep"], "/ 6 (+ ^2-971 below)")
for k, a, b, exp in SUBS:
    n = sum(t.count(a) for t in text.values())
    for f in text: text[f] = text[f].replace(a, b)
    print("OK " if n == exp else "BAD", k, n, exp, a); bad += n != exp
left = sum(t.count("[पाठभेद") for t in text.values())
print("पाठभेद left", left, "(7)"); bad += left != 7
if "--write" in sys.argv and not bad:
    DST.mkdir(exist_ok=True)
    for n, t in text.items(): (DST / n).write_text(t, encoding="utf-8", newline="\n")
    print("written", DST)
