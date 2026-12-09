"""Write one input file per part for the Thai th-4 marker work: the Pali subtitle pieces and the Thai blocks
(existing markers removed) of that part's range. usage (repo root): python -I -X utf8 -B .../prep.py"""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from lib import blocks, strip, PALI, PSUB, TH  # noqa: E402

H = Path(__file__).parent
# (part, Thai blocks first..last, Pali blocks first..last); the bounds are where both texts start the same topic
PARTS = [(1, "4-M-1", "4-44", "T-1", "4-44"), (2, "4-45", "4-94", "4-45", "4-94"),
         (3, "4-95", "4-131", "4-95", "4-131"), (4, "4-132", "4-171", "4-132", "4-163"),
         (5, "4-172", "4-185", "4-164", "4-185"), (6, "4-186", "4-209", "4-186", "4-209")]
pb, tb, ps = blocks(PALI), blocks(TH), blocks(PSUB)
pkeys, tkeys = [b for b in pb if not pb[b].startswith("#")], [b for b in tb if not tb[b].startswith("#")]
parent = lambda i: i if i in pb else __import__("re").sub(r"[a-z]+$", "", i)
pieces = [(i, strip(t)) for i, t in ps.items() if not t.startswith("#")]
rng = lambda keys, a, b: keys[keys.index(a): keys.index(b) + 1]
spec = {}
for n, ta, tz, pa, pz in PARTS:
    tbl, pbl = rng(tkeys, ta, tz), set(rng(pkeys, pa, pz))
    pp = [(i, t) for i, t in pieces if parent(i) in pbl]
    spec[n] = {"thai": tbl, "pali": [i for i, _ in pp]}
    out = [f"# Part {n}: Thai blocks ^{ta}..^{tz}, Pali blocks ^{pa}..^{pz}", "",
           f"## Pali subtitle pieces ({len(pp)}), in order", ""]
    out += [f"{i}\t{t}" for i, t in pp]
    out += ["", f"## Thai blocks ({len(tbl)}), existing markers removed", ""]
    for b in tbl:
        out += [f"### {b}", strip(tb[b]).replace(" ↩️", "").replace("↩️", ""), ""]
    (H / "parts").mkdir(exist_ok=True)
    (H / "parts" / f"part-{n}-input.md").write_text("\n".join(out), encoding="utf-8", newline="\n")
    print(n, len(tbl), "Thai blocks,", len(pp), "Pali pieces,", sum(len(strip(tb[b])) for b in tbl), "Thai chars")
(H / "parts" / "spec.json").write_text(json.dumps(spec, ensure_ascii=False, indent=1), encoding="utf-8")
print("Thai text blocks not in any part:", [b for b in tkeys if not any(b in s["thai"] for s in spec.values())])
print("Pali pieces not in any part:", [i for i, _ in pieces if not any(i in s["pali"] for s in spec.values())][:10])
