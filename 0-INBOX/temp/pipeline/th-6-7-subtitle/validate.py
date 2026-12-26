"""Checks of parts/output.json: the Thai rebuilds word for word, every piece is linked, links run forward."""
import json, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from lib import blocks, strip, TH, PSUB, OUT
d = json.loads((OUT / "output.json").read_text(encoding="utf-8"))
T, S = blocks(TH), blocks(PSUB); order = [i for i in S if not S[i].startswith("#")]; pos = {p: k for k, p in enumerate(order)}
norm = lambda s: re.sub(r"\s+", " ", s.replace("↩️", "")).strip(); err = []; last = -1; linked = set(); shared = 0
ids = [i for i in T if not T[i].startswith("#")]
if [b["id"] for b in d["blocks"]] != ids: err.append("block ids or their order differ")
for b in d["blocks"]:
    if norm(strip(T[b["id"]])) != " ".join(norm(p["text"]) for p in b["pieces"]): err.append((b["id"], "text differs, or a cut inside a word"))
    for p in b["pieces"]:
        if not norm(p["text"]) or len(p["pali"]) != 1 or p["pali"][0] not in pos: err.append((b["id"], "empty piece or bad link", p)); continue
        k = pos[p["pali"][0]]
        if k < last: err.append((b["id"], "link goes back", p["pali"]))
        shared += k == last; last = max(last, k); linked.add(p["pali"][0])
        if re.search(r"(^|\s)(ส\.|ป\.|สก\.|\]|สกวาที|ปรวาที)$", p["text"]): err.append((b["id"], "ends in a speaker label", p["text"][-40:]))
        if p["text"].count("**") % 2: err.append((b["id"], "cut inside bold", p["text"][:60]))
un = [p for p in order if p not in linked]
if un != d["unlinked"]: err.append("unlinked list differs")
from collections import Counter
print(len(ids), "blocks", sum(len(b["pieces"]) for b in d["blocks"]), "pieces; Pali", len(order), "linked", len(linked), "not in the Thai", len(un), "; Thai pieces sharing a Pali piece with the one before", shared, "->", "OK" if not err else err[:20])
print("Pali blocks with pieces without Thai:", len(set(re.sub(r"(?<=\d)[a-z]+$", "", u) for u in un)))
sys.exit(bool(err))
