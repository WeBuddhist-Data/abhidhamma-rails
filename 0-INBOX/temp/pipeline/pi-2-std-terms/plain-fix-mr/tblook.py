"""tblook.py: for each NOT FOUND row of termdiff-mr.txt, the out-pi1 text of the first pi-2 block whose Pāli has the key"""
import re, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from pi1 import segs_dir, REPO
P = segs_dir(REPO / "AI_translation/pali/pi-2_split_chapters")
T = segs_dir(pathlib.Path(__file__).parent / "out-pi1")
rows = pathlib.Path(__file__).with_name("termdiff-mr.txt").read_text(encoding="utf-8").split("NOT FOUND in out-pi1 (read by hand):\n")[1].strip().split("\n")
for r in rows:
    key, rest = r.split(": ", 1); old, new = rest.split(" -> ")
    k = key.lower().rstrip("ti").rstrip("ī")[:max(6, len(key) - 2)]
    hit = next((i for i, p in P.items() if k in re.sub(r"\[[^\]]*\]", " ", p).lower() and i in T), None)
    stem = new.split(" ")[-1][:4] if new.split(" ") else ""
    ctx = ""
    if hit:
        t = T[hit]; w = new.split(" ")[0][:4]
        x = t.find(w)
        ctx = t[max(0, x - 40):x + 90].replace("\n", " ") if x >= 0 else "(no «" + w + "»)"
    print(f"{key} | {new}\n     ^{hit}: …{ctx}…")
