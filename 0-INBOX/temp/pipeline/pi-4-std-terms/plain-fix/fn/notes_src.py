"""The footnotes of the approved plain Hindi pi-1 / pi-2 tracks and the plain-profile pi-3 track (../../../pi-3-std-terms/
plain-out/): number, the word the marker follows, the block, the text. -> notes-src-<lg>.tsv. Adapted from
../../../pi-3-std-terms/plain-fix/fn/notes_src.py (copied, not imported). usage: notes_src.py [hi|mr]"""
import re, sys, pathlib
FN = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(FN.parent))
import os
lg = sys.argv[1] if len(sys.argv) > 1 else "hi"
os.environ["LANG_"] = lg
from famcmp import track
out = ["book\tn\tword\tblock\ttext"]
for k in ("1", "2", "3"):
    t = track(k).read_text(encoding="utf-8")
    defs = dict(re.findall(r"^\[\^f(\d+)\]: (.*)$", t, re.M))
    for m in re.finditer(r"([^\s(“]+)\[\^f(\d+)\](?!:)", t):
        bid = re.search(r"\^([\w-]+)\s*$", t[m.end():t.find("\n", m.end())] or "") or re.search(r"\^([\w-]+)", t[m.end():])
        out.append(f"pi-{k}\t{m.group(2)}\t{m.group(1)}\t{bid.group(1) if bid else ''}\t{defs[m.group(2)]}")
dest = FN / f"notes-src-{lg}.tsv" if lg == "hi" else FN.parents[1] / "plain-fix-mr/fn/notes-src-mr.tsv"
dest.parent.mkdir(parents=True, exist_ok=True)
dest.write_text("\n".join(out) + "\n", encoding="utf-8")
print(len(out) - 1, dest)
