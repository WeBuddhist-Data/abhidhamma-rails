"""Hindi pi-4 inline notes, DRAFT proposal (2026-12-06; pi-2's / pi-3's way), out-pi1-fn/ -> out-pi1-final/.
Copied from ../../../pi-3-std-terms/plain-fix/fix2/notes.py and adapted. The list: notes-list-hi.tsv (notes_list.py).
 A. reading variants: पाठभेद stays only where the reading differs in sense (pi-2 kept 7 of 33, pi-3 4 of 6); an ending,
    a sandhi, a synonym or a shorter / longer wording of the same sense → वर्तनी-भेद (23 of 38; pi-2 made the identical
    «kakkhaḷatā kakkhaḷiyaṃ» and «makkhiyanā makkhiyitattaṃ» वर्तनी-भेद and kept «samaggatā» पाठभेद). The 57 वर्तनी-भेद stay.
 B. added in translation (round brackets, no Pāli behind them): ^4-131 the two glosses after शाश्वतवादी / उच्छेदवादी
    removed (the sentence already says it); ^4-121–123 «(अपने से)» / «(अपने)» and ^4-166 «(किसी के बारे में)» ×4 removed
    with their words (the user, plain-approval.md 4).
 C. the references in Hindi, as pi-2: a. ni. / ma. ni. / dī. ni. → अंगुत्तर / मज्झिम / दीघ निकाय, vibha. → विस्तृत
    विश्लेषण (pi-2's title, as pi-3), (सर्वत्र) → (सभी संस्करणों में), खुद्दक-विभङ्ग → pi-2's chapter «छोटे विषयों का
    विश्लेषण», «देखें अंगुत्तर निकाय» → «अंगुत्तर निकाय देखें».
usage: notes.py [--write]"""
import re, sys, pathlib
FIX = pathlib.Path(__file__).resolve().parents[1]
IN, OUT = FIX / "out-pi1-fn", FIX / "out-pi1-final"
BID = re.compile(r"\^([\w-]+)[ \t]*$", re.M)
# A: (block, the variant reading the note starts with, count in the block)
A = [("4-M-7", "paccekabuddho", 1), ("4-M-7", "arahattāya", 1), ("4-M-10", "appasāvajjo", 1), ("4-M-12", "anāgantvā", 1),
     ("4-13", "paññavantā", 1), ("4-51", "kakkhaḷatā kakkhaḷiyaṃ", 1), ("4-90", "paccekabuddho", 1), ("4-98", "ehi bho", 1),
     ("4-101", "kathalāya", 1), ("4-107", "gato", 1), ("4-115", "… ceva", 3), ("4-117", "yesaṃ kho pana", 1),
     ("4-162", "sagavacaṇḍo", 1), ("4-171", "paravaṇṇahāriyā", 1), ("4-176", "muddhābhisitto", 1), ("4-179", "… sāviyogā", 1),
     ("4-192", "ayaṃ pana", 1), ("4-195", "sāmaṃyeva", 1), ("4-199", "appicchaṃyeva", 1), ("4-199", "nonītaṃ", 1),
     ("4-207", "arahattāya", 1)]
# B / C: (kind, block or None for the whole book, find, replace, count)
SUBS = [
    ("B", "4-131", " (आत्मा को नित्य मानने वाला)", "", 1),
    ("B", "4-131", " (मृत्यु के साथ आत्मा का नाश मानने वाला)", "", 1),
    # the user (plain-approval.md 4, 2026-12-06): the words go as well as the brackets, as at ^4-131
    ("B", "4-121", "(अपने से) ", "", 1), ("B", "4-123", "(अपने से) ", "", 1),
    ("B", "4-122", "(अपने) ", "", 1), ("B", "4-166", "(किसी के बारे में) ", "", 4),
    ("C", "4-182", "देखें ma. ni. 2 कन्दरक सुत्त; और a. ni. 1 अत्तन्तप सुत्त",
     "देखें मज्झिम निकाय 2, कन्दरक सुत्त; और अंगुत्तर निकाय 1, अत्तन्तप सुत्त", 1),
    ("C", "4-51", "खुद्दक-विभङ्ग के दो-दो प्रकारों की व्याख्या में भी",
     "विस्तृत विश्लेषण के “छोटे विषयों का विश्लेषण” में दो-दो प्रकारों की व्याख्या में भी", 1),
    ("C", "4-168", "देखें अंगुत्तर निकाय]", "अंगुत्तर निकाय देखें]", 1),
    ("C", None, "(सर्वत्र)", "(सभी संस्करणों में)", 2),
    ("C", None, "ma. ni. ", "मज्झिम निकाय ", 4), ("C", None, "a. ni. ", "अंगुत्तर निकाय ", 25),  # ma. first
    ("C", None, "dī. ni. ", "दीघ निकाय ", 1), ("C", None, "vibha. ", "विस्तृत विश्लेषण ", 2),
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
    n = per_block(bid, lambda s: rx.subn(lambda m: "[वर्तनी-भेद " + m.group(1) + var, s))
    print("OK " if n == exp else "BAD", "A", "^" + bid, n, var); bad += n != exp
for kind, bid, a, b, exp in SUBS:
    n = per_block(bid, lambda s: (s.replace(a, b), s.count(a)))
    print("OK " if n == exp else "BAD", kind, "^" + str(bid), n, exp, a[:50]); bad += n != exp
allt = "".join(text.values())
print("पाठभेद", allt.count("[पाठभेद"), "वर्तनी-भेद", allt.count("[वर्तनी-भेद"),
      "left latin refs", len(re.findall(r"\b(?:a|ma|dī|saṃ)\. ni\.|vibha\.", allt)))
if "--write" in sys.argv and not bad:
    OUT.mkdir(exist_ok=True)
    for f in files:
        (OUT / f.name).write_text(text[f.name], encoding="utf-8", newline="")
    print("written", OUT)
