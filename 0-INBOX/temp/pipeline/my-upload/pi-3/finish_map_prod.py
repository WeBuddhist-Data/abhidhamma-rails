"""Finish the unfinished prod segment map of the Burmese pi-3 subtitle copy.

The prod re-segment (replace --dev --map-by-reference --no-map) stopped at the 504 on
POST segmentation. Once the segments have landed, this runs exactly the tool's own next
two steps, on prod only:
  1. _map_new_ids: the server's new segment ids written into the saved map (matched by span)
  2. _map_alignments: the alignment re-sent through the map, read back, map marked done
--no-map: no report, the ledger copy only. (Same as ru-upload/pi-2/finish_map_prod.py.)

usage: finish_map_prod.py [--send]
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
sys.path.insert(0, str(ROOT / "4-SYSTEM/Skills/library-upload/scripts"))
from webuddhist import envs, text as T          # noqa: E402
from webuddhist.api import Client               # noqa: E402
from webuddhist.ledger import Ledger             # noqa: E402

NOTE = ROOT / "3-TRANSFORMATIONS/Translations/my-Contemporary-Burmese-Abhidhamma/pi-3-burmese-plain-subtitle.md"

env = envs.get("prod")
ctx = T.Ctx(env=env, client=Client(env), ledger=Ledger(env.name, "texts"), dev=True,
            seg_map=False, by_reference=True)
states = T.assess_all("translation", [str(NOTE)], ctx, keep_edits=False)
it = states[0]
doc = T._load_map(ctx, it)
print("edition", it.edition_id, "| map status", doc.get("status"), "| rows", len(doc.get("rows", [])),
      "| new ids filled", sum(1 for r in doc.get("rows", []) if r.get("new_id")),
      "| live segments", len(it.live_segs or []))
if "--send" not in sys.argv:
    print("dry run: add --send")
    sys.exit()
if doc.get("status") == "snapshot":
    print("1.", T._map_new_ids(it, ctx))
doc = T._load_map(ctx, it)
if doc.get("status") == "segments posted":
    print("2.", T._map_alignments(it, ctx))
doc = T._load_map(ctx, it)
print("map status now", doc.get("status"), "| new ids filled", sum(1 for r in doc.get("rows", []) if r.get("new_id")))
