"""The footnotes of the approved Marathi pi-1 and pi-2 tracks: number, the word the marker follows, the block, the text.
-> notes-src-mr.tsv"""
import re, pathlib
FN = pathlib.Path(__file__).resolve().parent
REPO = FN.parents[5]
TR = REPO / "3-TRANSFORMATIONS/Translations/mr-Contemporary-Marathi-Abhidhamma"
out = ["book\tn\tword\tblock\ttext"]
for k in ("1", "2"):
    t = (TR / f"pi-{k}-marathi-plain.md").read_text(encoding="utf-8")
    defs = dict(re.findall(r"^\[\^f(\d+)\]: (.*)$", t, re.M))
    for m in re.finditer(r"([^\s(“]+)\[\^f(\d+)\](?!:)", t):
        bid = re.search(r"\^([\w-]+)\s*$", t[m.end():t.find("\n", m.end())] or "") or re.search(r"\^([\w-]+)", t[m.end():])
        out.append(f"pi-{k}\t{m.group(2)}\t{m.group(1)}\t{bid.group(1) if bid else ''}\t{defs[m.group(2)]}")
(FN / "notes-src-mr.tsv").write_text("\n".join(out) + "\n", encoding="utf-8")
print(len(out) - 1)
