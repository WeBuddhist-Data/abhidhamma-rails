"""Dry run (never sends) of the subtitle copies' line patch on testing, with the edition ids read from the testing
text «Dhammasaṅgaṇīpāḷi (subtitles)» and its translations; the local ledger is not touched."""
import sys
from pathlib import Path
sys.path.insert(0, "4-SYSTEM/Skills/library-upload/scripts")
import line_patch as LP
from webuddhist import envs
from webuddhist.api import Client
T = "3-TRANSFORMATIONS/Translations/"
NOTES = {"hi": T + "hi-Contemporary-Hindi-Abhidhamma/pi-1-hindi-plain-subtitle.md",
         "mr": T + "mr-Contemporary-Marathi-Abhidhamma/pi-1-marathi-plain-subtitle.md",
         "en": T + "en-Contemporary-English-Abhidhamma/en-dhammasangani-ai-subtitle.md"}
c = Client(envs.get("testing"))
ids = {}
for tid in c.get("/v2/texts/ERRLnO43KWnZaLy9fHUdc")["translations"]:
    t = c.get(f"/v2/texts/{tid}")
    ids[t["language"]] = (tid, t["editions"]); print(t["language"], tid, t["editions"], list(t["title"].values())[0])
for lang, note in NOTES.items():
    tid, eds = ids[lang]
    assert len(eds) == 1
    class L:
        def __init__(self, *a): pass
        def get(self, key, default=None): return {"edition_id": eds[0]}
    LP.Ledger = L
    LP.main([note, "--kind", "translation", "--env", "testing"])
