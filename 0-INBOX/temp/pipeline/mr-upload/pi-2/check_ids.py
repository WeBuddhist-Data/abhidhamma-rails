"""Read-only GETs on testing: which of the Marathi pi-2 ids exist, and texts titled exactly like the note."""
import sys, json
from pathlib import Path
from urllib.parse import quote
sys.path.insert(0, str(Path("4-SYSTEM/Skills/library-upload/scripts").resolve()))
from webuddhist import envs
from webuddhist.api import Client

c = Client(envs.get("testing"))
def show(label, path):
    r = c.get_or_none(path)
    if r is None:
        print(f"{label}: {path} -> 404 (not on testing)")
        return None
    keep = {k: r.get(k) for k in ("id", "title", "language", "type", "translation_of", "commentary_of", "editions", "text_id") if isinstance(r, dict) and k in r}
    print(f"{label}: {path} -> exists {json.dumps(keep, ensure_ascii=False)}")
    return r

print("== texts")
show("testing-ledger text_id", "/v2/texts/Ozna0Blil2cdZdTzU2saS")
show("prod/frontmatter text_id", "/v2/texts/CntL7FU0D0Hd2og7CVqjj")
show("root (translation_of)", "/v2/texts/Bkcft6D0nQCPZNb4Kkuf4")
print("== editions (metadata)")
for lab, e in [("testing-ledger edition_id", "vjGX9ztuwc5gZ1iE1Shvb"), ("prod/frontmatter edition_id", "QAEpinV2K6EECx1dzVmYS"), ("root edition (aligned_to)", "KAoqSlcxrqMtx3VRwmnPX")]:
    show(lab, f"/v2/editions/{e}")
print("== title search")
title = "विश्लेषण - सोपी मराठी"
hits, off = [], 0
while True:
    p = c.get(f"/v2/texts?title={quote(title)}&limit=50&offset={off}")
    items = p.get("items", [])
    for t in items:
        tt = [str(v).strip() for v in (t.get("title") or {}).values()]
        print("  candidate", t.get("id"), json.dumps(t.get("title"), ensure_ascii=False), "editions", t.get("editions"), "translation_of", t.get("translation_of"))
        if title in tt:
            hits.append(t["id"])
    if not p.get("has_more") or not items:
        break
    off += len(items)
print("texts titled exactly", repr(title), ":", hits)
