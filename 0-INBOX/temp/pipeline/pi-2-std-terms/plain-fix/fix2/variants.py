"""List the Hindi pi-2 variant notes labelled पाठभेद next to the Pāli reading they annotate (pairing by order within the block)."""
import re, pathlib
R = pathlib.Path(__file__).resolve().parents[6]
H = R / "AI_translation/hindi/pi-2-hindi-plain-rails_split_chapters"; P = R / "AI_translation/pali/pi-2_split_chapters"
BID = re.compile(r"\^([\w-]+)[ \t]*$", re.M)
def blocks(t):
    out = {}; pos = 0
    for m in BID.finditer(t): out[m.group(1)] = t[pos:m.start()]; pos = m.end()
    return out
NOTE = re.compile(r"\[((?:वर्तनी-भेद|पाठभेद|लेखनभेद)[^\]]*)\]")
n = 0
for f in sorted(H.glob("*.md"), key=lambda p: int(p.stem.split("-")[0]) if p.stem[0].isdigit() else 0):
    hb = blocks(f.read_text(encoding="utf-8")); pb = blocks((P / f.name).read_text(encoding="utf-8"))
    for k, v in hb.items():
        hn = NOTE.findall(v); pn = [(m.group(1), m.group(2)) for m in re.finditer(r"(\S+)\s*\[([^\]]+)\]", pb.get(k, ""))]
        for i, x in enumerate(hn):
            if x.startswith("पाठभेद"):
                n += 1
                pw = pn[i] if len(pn) == len(hn) else ("?", f"counts {len(hn)}/{len(pn)}")
                print(f"{n:2} ^{k:8} PĀLI {pw[0]} [{pw[1]}]   HI [{x}]")
