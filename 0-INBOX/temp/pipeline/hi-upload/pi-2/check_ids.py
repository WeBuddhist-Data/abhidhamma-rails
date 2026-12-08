"""Read-only: which pi-2 Hindi ids exist on an environment (GETs only)."""
import json, sys
from pathlib import Path
from urllib.parse import quote
sys.path.insert(0, "4-SYSTEM/Skills/library-upload/scripts")
from webuddhist import envs
from webuddhist.api import Client

env = sys.argv[1] if len(sys.argv) > 1 else "testing"
c = Client(envs.get(env))
def short(x):
    if not isinstance(x, dict): return x
    keep = {k: x[k] for k in ("id","title","language","translation_of","commentary_of","editions","text_id","type") if k in x}
    return keep
for label, tid, eid, toc in [
    ("testing ledger", "3MD5B0yXfCzG6r2vcXAl8", "MeAuhqe9iKexJWaKR1Uce", "jIB7bs6ss1uZHLFZUsYbz"),
    ("prod ledger / frontmatter", "7q51ZzwViK5YrBaOrjI0i", "3LISDA7YdayuKcgk4rsdI", "ecqdULzVbHc3vjHZSkYMc"),
]:
    print(f"== {label}")
    print("  text", tid, "->", json.dumps(short(c.get_or_none(f"/v2/texts/{tid}")), ensure_ascii=False))
    e = c.get_or_none(f"/v2/editions/{eid}")
    print("  edition", eid, "->", "None" if e is None else json.dumps(short(e) if isinstance(e, dict) else str(e)[:200], ensure_ascii=False))
    t = c.get_or_none(f"/v2/editions/{eid}/table-of-contents") if e is not None else None
    if t is not None:
        ids = [x.get("id") for x in (t if isinstance(t, list) else t.get("items", []))]
        print("  tocs of edition:", ids, "| expected", toc, "present" if toc in ids else "absent")
title = "विस्तृत विश्लेषण - सरल हिंदी"
hits, off = [], 0
while True:
    p = c.get(f"/v2/texts?title={quote(title)}&limit=50&offset={off}")
    items = p.get("items", [])
    hits += items
    if not p.get("has_more") or not items: break
    off += len(items)
print(f"== title search {title!r}: {len(hits)} result(s)")
for h in hits:
    exact = title in [str(v).strip() for v in (h.get("title") or {}).values()]
    print("  ", "EXACT" if exact else "partial", json.dumps(short(h), ensure_ascii=False))
