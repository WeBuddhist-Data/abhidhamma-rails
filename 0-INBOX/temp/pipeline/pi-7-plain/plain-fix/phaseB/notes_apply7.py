"""Phase B (pi-7, 2026-12-08; replaces the pi-6 notes_apply.py): the approved notes split (plain-approval.md 6) applied to
out-pi1-fn/ -> out-pi1-final/, both languages. usage: notes_apply7.py hi|mr [--write]
  - the 27 inline notes per language (Hindi [..], Marathi {..}) are rewritten, in book order, with the approved text of
    ../../notes-split.tsv (text_hi / text_mr): 5 पाठभेद, 18 वर्तनी-भेद / लेखनभेद, one form «LABEL (editions): reading», the
    label written out for each reading after «;» (^7-12-1 holds two readings in one bracket); the edition's remark tails after
    «;»; editions as pi-5 (sabbattha सभी संस्करण / सर्व आवृत्त्या), «Ka.» and «?» unchanged; the 5 editor's remarks
    «टिप्पणी: …» / «टीप: …»;
  - the Marathi {..} become [..], the note form of Hindi and of pi-5 / pi-6 Marathi (one note form in both languages).
Only the notes are touched; the block of every note is checked against the tsv."""
import sys, re, csv, pathlib, collections
HERE = pathlib.Path(__file__).resolve().parent
WORK = HERE.parents[1]
lg = sys.argv[1]; WRITE = "--write" in sys.argv
FIX = WORK / ("plain-fix" if lg == "hi" else "plain-fix-mr")
IN, OUT = FIX / "out-pi1-fn", FIX / "out-pi1-final"
BRK = re.compile(r"\[(?!\^)([^\]]*)\]") if lg == "hi" else re.compile(r"\{([^}]*)\}")
BID = re.compile(r"\^([\w-]+)[ \t]*$")
rows = list(csv.DictReader(open(WORK / "notes-split.tsv", encoding="utf-8"), delimiter="\t"))
by_block = collections.OrderedDict()
for r in rows:
    by_block.setdefault(r["block"], []).append(r["text_" + lg])


def order(name):
    return (name != "preamble", [int(x) for x in re.findall(r"\d+", name)[:2]])


files = sorted(IN.glob("*.md"), key=lambda p: order(p.stem))
found = []   # (file, line, match)
texts = {f.name: f.read_text(encoding="utf-8").split("\n") for f in files}
for f in files:
    lines = texts[f.name]
    ids, cur = [None] * len(lines), None
    for k in range(len(lines) - 1, -1, -1):
        m = BID.search(lines[k])
        if m: cur = m.group(1)
        ids[k] = cur
    for k, l in enumerate(lines):
        for m in BRK.finditer(l):
            found.append((f.name, k, ids[k], m.group(0)))
per_block = collections.OrderedDict()
for x in found:
    per_block.setdefault(x[2], []).append(x)
assert list(per_block) == list(by_block), (list(per_block)[:5], list(by_block)[:5])
new = {}
for b, xs in per_block.items():
    want = by_block[b]
    if len(xs) == len(want):
        reps = want
    else:
        assert len(xs) == 1, (b, len(xs), len(want))
        reps = ["; ".join(want)]
    for (fn, k, _, old), rep in zip(xs, reps):
        new.setdefault((fn, k), []).append((old, "[" + rep + "]"))
n = 0
for (fn, k), pairs in new.items():
    l = texts[fn][k]
    for old, rep in pairs:
        assert l.count(old) >= 1; l = l.replace(old, rep, 1); n += 1
    texts[fn][k] = l
labs = collections.Counter()
for t in texts.values():
    for m in re.finditer(r"\[(?!\^)([^\]]*)\]", "\n".join(t)):
        for s in m.group(1).split("; "):
            x = re.match(r"(पाठभेद|वर्तनी-भेद|लेखनभेद|टिप्पणी|टीप)", s)
            if x: labs[x.group(1)] += 1
print(lg, "notes rewritten", n, "| labels", dict(labs))
spl = "वर्तनी-भेद" if lg == "hi" else "लेखनभेद"
rem = "टिप्पणी" if lg == "hi" else "टीप"
assert n == 27 and labs["पाठभेद"] == 5 and labs[spl] == 18 and labs[rem] == 5
assert not any(re.search(r"\{[^}]*\}", "\n".join(t)) for t in texts.values()) or lg == "hi"
if WRITE:
    OUT.mkdir(exist_ok=True)
    for f in OUT.glob("*.md"): f.unlink()
    for name, t in texts.items(): (OUT / name).write_text("\n".join(t), encoding="utf-8")
    print("written", OUT)
