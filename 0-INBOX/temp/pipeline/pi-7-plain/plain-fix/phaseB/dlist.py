"""Worklist for the durchens (pi-5 Phase B; pi-6 copy 2026-12-08: PI6_PA, pali-before.md, chapter order by all leading numbers): every bracket with a पाठभेद segment, both languages side by side with the
Pāli bracket and the Pāli root durchen. -> dlist.md. usage: dlist.py"""
import re, pathlib, unicodedata, os
HERE = pathlib.Path(__file__).resolve().parent; W = HERE.parents[1]; REPO = W.parents[3]
nfc = lambda s: unicodedata.normalize("NFC", s)
BRK = re.compile(r"\[(?!\^)([^\]]*)\]")
def items(folder, pali=False):
    out = []
    for f in sorted(folder.glob("*.md"), key=lambda p: (p.stem != "preamble", [int(x) for x in re.findall(r"^\d+(?:-\d+)*", p.stem)[0].split("-")] if p.stem[0].isdigit() else [])):
        t = nfc(f.read_text(encoding="utf-8"))
        for blk in re.split(r"\n\n+", t):
            m = re.search(r"\^([\w-]+)\s*$", blk)
            if not m: continue
            for b in BRK.finditer(blk):
                if pali or "पाठभेद" in b.group(1):
                    pre = re.sub(r"\[[^\]]*\]", "", blk[:b.start()]).replace("\n", " ")
                    out.append((m.group(1), b.group(1), " ".join(pre.split()[-9:]), blk[b.end():b.end() + 25].replace("\n", " ")))
    return out
hi = items(W / "plain-fix/out-pi1-final"); mr = items(W / "plain-fix-mr/out-pi1-final")
pa = items(pathlib.Path(os.environ["PI6_PA"]), pali=True)
root = nfc((W / "pali-before.md").read_text(encoding="utf-8"))
dd = dict(re.findall(r"^\[\^(d\d+)\]: (.*)$", root, re.M))
assert len(hi) == len(mr), (len(hi), len(mr))
L = [f"# {len(hi)} brackets with a पाठभेद segment", ""]
for k, ((i, b, pre, post), (i2, b2, pre2, post2)) in enumerate(zip(hi, mr), 1):
    assert i == i2, (i, i2)
    L += [f"## D{k} ^{i}", f"- hi: …{pre} [{b}] {post}…", f"- mr: …{pre2} [{b2}] {post2}…"]
    reads = [x.split(":", 1)[1].strip().split()[0] for x in b.split(";") if "पाठभेद" in x and ":" in x]
    for (pi, pb, ppre, _) in pa:
        if pi == i and any(r in pb for r in reads):
            L.append(f"- pa: …{' '.join(ppre.split()[-6:])} [{pb}]")
    L += [f"- root d: {d}" for d in dd.values() if any(r in d for r in reads)][:2]
    L.append("")
(HERE / "dlist.md").write_text("\n".join(L), encoding="utf-8")
print(len(hi), "brackets")
