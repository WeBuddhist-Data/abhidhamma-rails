"""Build the studio id-remap files for the Marathi pi-3 subtitle copy from the finished prod
segment map (read only), split into parts of at most 500 entries.

usage: build_studio_map.py <edition_id>
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
EID = sys.argv[1]
SRC = ROOT / f"4-SYSTEM/ledgers/prod/segment-maps/{EID}.json"
OUT = Path(__file__).resolve().parent / "studio-id-map"
NAME = "pi-3-marathi-plain-subtitle"

d = json.loads(SRC.read_text(encoding="utf-8"))
print("map", SRC.name, "| status", d.get("status"), "| method", d.get("method"), "| rows", len(d["rows"]))
if d.get("status") != "done":
    sys.exit("map status is not done: stop")
entries = [{"old_segment_id": r["old_id"], "new_segment_id": r.get("new_id") or "deleted"}
           for r in d["rows"] if r.get("old_ref") is not None]
olds = [e["old_segment_id"] for e in entries]
news = [e["new_segment_id"] for e in entries if e["new_segment_id"] != "deleted"]
print("entries", len(entries), "| missing old ids", sum(1 for o in olds if not o),
      "| deleted", sum(1 for e in entries if e["new_segment_id"] == "deleted"),
      "| old ids distinct", len(set(olds)) == len(olds), "| new ids distinct", len(set(news)) == len(news))
if len(entries) != 1423 or any(not o for o in olds) or len(set(news)) != len(news) or len(set(olds)) != len(olds):
    sys.exit("check failed: stop")
OUT.mkdir(exist_ok=True)
parts = [entries[i:i + 500] for i in range(0, len(entries), 500)]
for n, p in enumerate(parts, 1):
    f = OUT / f"{NAME}.part-{n:02d}.json"
    f.write_text(json.dumps({"segment": p}, ensure_ascii=False, indent=1), encoding="utf-8")
    print("wrote", f.name, len(p))
