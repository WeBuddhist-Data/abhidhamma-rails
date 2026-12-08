"""pi-6 plain (2026-12-07; copy of ../../../pi-5-plain/plain-fix/fn/notes_src.py with pi-5's approved plain book added): the footnotes of the approved plain books pi-1, pi-2 (3-TRANSFORMATIONS tracks), pi-3, pi-4 and pi-5
(the inbox copies ../../../pi-{3,4}-std-terms/plain-out/): number, the word the marker follows, the block, the text.
-> notes-src-<lg>.tsv (Hindi here, Marathi in ../../plain-fix-mr/fn/). Written after
../../../pi-4-std-terms/plain-fix/fn/notes_src.py (copied, not imported). usage: notes_src.py [hi|mr]"""
import re, sys, pathlib
FN = pathlib.Path(__file__).resolve().parent
R = FN.parents[5]
lg = sys.argv[1] if len(sys.argv) > 1 else "hi"
LN, TR = {"hi": ("hindi", "hi-Contemporary-Hindi-Abhidhamma"), "mr": ("marathi", "mr-Contemporary-Marathi-Abhidhamma")}[lg]
BOOKS = {"1": R / f"3-TRANSFORMATIONS/Translations/{TR}/pi-1-{LN}-plain.md",
         "2": R / f"3-TRANSFORMATIONS/Translations/{TR}/pi-2-{LN}-plain.md",
         "3": R / f"0-INBOX/temp/pipeline/pi-3-std-terms/plain-out/3-TRANSFORMATIONS/Translations/{TR}/pi-3-{LN}-plain.md",
         "4": R / f"0-INBOX/temp/pipeline/pi-4-std-terms/plain-out/3-TRANSFORMATIONS/Translations/{TR}/pi-4-{LN}-plain.md",
         "5": R / f"0-INBOX/temp/pipeline/pi-5-plain/plain-out/3-TRANSFORMATIONS/Translations/{TR}/pi-5-{LN}-plain.md"}
out = ["book\tn\tword\tblock\ttext"]
for k, p in BOOKS.items():
    t = p.read_text(encoding="utf-8")
    defs = dict(re.findall(r"^\[\^f(\d+)\]: (.*)$", t, re.M))
    for m in re.finditer(r"([^\s(“]+)\[\^f(\d+)\](?!:)", t):
        bid = re.search(r"\^([\w-]+)\s*$", t[m.end():t.find("\n", m.end())] or "") or re.search(r"\^([\w-]+)", t[m.end():])
        out.append(f"pi-{k}\t{m.group(2)}\t{m.group(1)}\t{bid.group(1) if bid else ''}\t{defs[m.group(2)]}")
dest = FN / f"notes-src-{lg}.tsv" if lg == "hi" else FN.parents[1] / "plain-fix-mr/fn/notes-src-mr.tsv"
dest.write_text("\n".join(out) + "\n", encoding="utf-8")
print(len(out) - 1, dest.name, {k: sum(1 for x in out if x.startswith(f"pi-{k}\t")) for k in BOOKS})
