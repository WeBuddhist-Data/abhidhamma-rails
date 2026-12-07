"""Marathi pi-4 inline notes, DRAFT proposal (2026-12-06), out-pi1-fn/ -> out-pi1-final/. Copied from the Hindi
../../plain-fix/fix2/notes.py and adapted; the list: notes-list-mr.tsv (../../plain-fix/fix2/notes_list.py mr).
 A. reading variants: the Hindi verdicts (same readings, same sense test); the Marathi plain labels 64 notes लेखनभेद already
    (Hindi's वर्तनी-भेद): of its 29 पाठभेद, the 16 that Hindi made वर्तनी-भेद -> लेखनभेद, 13 stay पाठभेद. Hindi's two other
    kept पाठभेद (^4-163 neva kho, ^4-176 khurājinaṃ) are लेखनभेद in the Marathi plain: made पाठभेद, as Hindi: 15 पाठभेद, 78 लेखनभेद (= Hindi's 15 / 78).
 B. added in translation: none in the Marathi (the one round bracket, ^4-176, is the Pāli's own, with its note).
 C. the references in Marathi: a. ni. / ma. ni. / dī. ni. -> अंगुत्तर / मज्झिम / दीघ निकाय, vibha. -> विश्लेषण (the Marathi
    pi-2 title), (सर्वत्र) -> (सर्व आवृत्त्यांमध्ये); ^4-182 «पाहा: मज्झिम निकाय 2, कन्दरक सुत्त; आणि अंगुत्तर निकाय 1, अत्तन्तप सुत्त».
usage: notes_mr.py [--write]"""
import re, sys, pathlib
FIX = pathlib.Path(__file__).resolve().parents[1]
IN, OUT = FIX / "out-pi1-fn", FIX / "out-pi1-final"
BID = re.compile(r"\^([\w-]+)[ \t]*$", re.M)
# A: (block, the variant reading the note starts with, count in the block)
A = [("4-M-7", "paccekabuddho", 1), ("4-M-7", "arahattāya", 1), ("4-M-10", "appasāvajjo", 1), ("4-M-12", "anāgantvā", 1),
     ("4-51", "kakkhaḷatā kakkhaḷiyaṃ", 1), ("4-90", "paccekabuddho", 1), ("4-107", "gato", 1), ("4-115", "… ceva", 3),
     ("4-117", "yesaṃ kho pana", 1), ("4-162", "sagavacaṇḍo", 1), ("4-176", "muddhābhisitto", 1), ("4-192", "ayaṃ pana", 1),
     ("4-195", "sāmaṃyeva", 1), ("4-207", "arahattāya", 1)]
# A2: लेखनभेद -> पाठभेद (Hindi kept them पाठभेद)
A2 = [("4-163", "neva kho", 1), ("4-176", "khurājinaṃ", 1)]
# C: (kind, block or None for the whole book, find, replace, count)
SUBS = [
    ("C", "4-182", "पाहा: ma. ni. 2 मधील कन्दरक सुत्त; आणि a. ni. 1 मधील अत्तन्तप सुत्त",
     "पाहा: मज्झिम निकाय 2, कन्दरक सुत्त; आणि अंगुत्तर निकाय 1, अत्तन्तप सुत्त", 1),
    ("C", None, "(सर्वत्र)", "(सर्व आवृत्त्यांमध्ये)", 2),
    ("C", None, "ma. ni. ", "मज्झिम निकाय ", 4), ("C", None, "a. ni. ", "अंगुत्तर निकाय ", 25),  # ma. first
    ("C", None, "dī. ni. ", "दीघ निकाय ", 1), ("C", None, "vibha. ", "विश्लेषण ", 2),
]
files = sorted(IN.glob("*.md")); text = {f.name: f.read_text(encoding="utf-8") for f in files}


def per_block(bid, fn):
    n = 0
    for name, t in text.items():
        out = []; pos = 0
        for m in BID.finditer(t):
            seg = t[pos:m.end()]
            if bid is None or m.group(1) == bid:
                seg, k = fn(seg); n += k
            out.append(seg); pos = m.end()
        text[name] = "".join(out) + t[pos:]
    return n


bad = 0
for bid, var, exp in A:
    rx = re.compile(r"\[पाठभेद (\([^)]*\): )" + re.escape(var))
    n = per_block(bid, lambda s: rx.subn(lambda m: "[लेखनभेद " + m.group(1) + var, s))
    print("OK " if n == exp else "BAD", "A", "^" + bid, n, var); bad += n != exp
for bid, var, exp in A2:
    rx = re.compile(r"\[लेखनभेद (\([^)]*\): )" + re.escape(var))
    n = per_block(bid, lambda s: rx.subn(lambda m: "[पाठभेद " + m.group(1) + var, s))
    print("OK " if n == exp else "BAD", "A2", "^" + bid, n, var); bad += n != exp
for kind, bid, a, b, exp in SUBS:
    n = per_block(bid, lambda s: (s.replace(a, b), s.count(a)))
    print("OK " if exp is None or n == exp else "BAD", kind, "^" + str(bid), n, exp, a[:50]); bad += exp is not None and n != exp
allt = "".join(text.values())
print("पाठभेद", allt.count("[पाठभेद"), "लेखनभेद", allt.count("[लेखनभेद"),
      "left latin refs", len(re.findall(r"\b(?:a|ma|dī|saṃ)\. ni\.|vibha\.", allt)))
if "--write" in sys.argv and not bad:
    OUT.mkdir(exist_ok=True)
    for f in files:
        (OUT / f.name).write_text(text[f.name], encoding="utf-8", newline="")
    print("written", OUT)
