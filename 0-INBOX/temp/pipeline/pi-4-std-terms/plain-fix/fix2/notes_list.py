"""Every inline note of the draft (out-pi1-fn/) with its block, next to the Pāli variant brackets of the block (paired by
order when the counts agree). -> fix2/notes-list-hi.tsv. usage: notes_list.py [hi|mr]"""
import re, sys, pathlib
FIX = pathlib.Path(__file__).resolve().parents[1]
R = FIX.parents[4]
lg = sys.argv[1] if len(sys.argv) > 1 else "hi"
H = (FIX if lg == "hi" else FIX.parent / "plain-fix-mr") / "out-pi1-fn"
P = R / "AI_translation/pali/pi-4_split_chapters"
BID = re.compile(r"\^([\w-]+)[ \t]*$", re.M)
def blocks(t):
    out = {}; pos = 0
    for m in BID.finditer(t): out[m.group(1)] = t[pos:m.start()]; pos = m.end()
    return out
NOTE = re.compile(r"\[(?!\^)([^\]]*)\]")
rows = ["n\tblock\tlabel\tpali_word\tpali_note\tnote"]
n = 0
for f in sorted(H.glob("*.md"), key=lambda p: int(p.stem.split("-")[0]) if p.stem[0].isdigit() else 0):
    hb = blocks(f.read_text(encoding="utf-8")); pb = blocks((P / f.name).read_text(encoding="utf-8"))
    for k, v in hb.items():
        hn = NOTE.findall(v); pn = [(m.group(1), m.group(2)) for m in re.finditer(r"(\S+)\s*\[([^\]]+)\]", pb.get(k, ""))]
        for i, x in enumerate(hn):
            n += 1
            lab = x.split(" ")[0].split("(")[0].strip(":")
            pw = pn[i] if len(pn) == len(hn) else ("?", f"counts {len(hn)}/{len(pn)}")
            rows.append(f"{n}\t{k}\t{lab}\t{pw[0]}\t{pw[1]}\t{x}")
(H.parent / "fix2" / f"notes-list-{lg}.tsv").write_text("\n".join(rows) + "\n", encoding="utf-8")
print(n, "notes")
import collections; print(collections.Counter(r.split("\t")[2] for r in rows[1:]))
