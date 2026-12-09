"""Repoint stale testing ledger entries to the ids that are on testing (prod's, after the
testing DB refresh copied prod). Asked for by the person on 2026-12-09 for Hindi, Marathi and Thai pi-4 ("same as pi-3").

For each note: the prod ledger entry's text_id, edition_id and toc_id must equal the note's
frontmatter ids and must exist on testing (text lists the edition, edition has the toc); only
then is the testing entry's text_id / edition_id / toc_id set to them. Other fields are kept.
Run under the shared lock (locked.py), since other library.py runs write the same file.

usage: locked.py python repoint_testing_ledger.py [--apply]
"""
import json
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT / "4-SYSTEM/Skills/library-upload/scripts"))
from webuddhist import envs, frontmatter as FM       # noqa: E402
from webuddhist.api import Client                    # noqa: E402

NOTES = ["3-TRANSFORMATIONS/Translations/mr-Contemporary-Marathi-Abhidhamma/pi-4-marathi-plain.md",
         "3-TRANSFORMATIONS/Translations/hi-Contemporary-Hindi-Abhidhamma/pi-4-hindi-plain.md",
         "1-SOURCES/Translations/Thai/th-4-thai_tipitaka.md"]
TEST = ROOT / "4-SYSTEM/ledgers/testing/texts.json"
PROD = ROOT / "4-SYSTEM/ledgers/prod/texts.json"

t = json.loads(TEST.read_text(encoding="utf-8"))
p = json.loads(PROD.read_text(encoding="utf-8"))
c = Client(envs.get("testing"))
ok_all = True
for k in NOTES:
    fm = FM.read(ROOT / k)
    pe = p[k]
    ids = {f: str(pe.get(f)) for f in ("text_id", "edition_id", "toc_id")}
    same_fm = all(str(fm.get(f)) == v for f, v in ids.items())
    txt = c.get_or_none(f"/v2/texts/{ids['text_id']}")
    eds = [str(e) for e in (txt or {}).get("editions") or []]
    toc = c.get_or_none(f"/v2/editions/{ids['edition_id']}/table-of-contents")
    toc_ids = [str(x.get("id")) for x in (toc if isinstance(toc, list) else (toc or {}).get("items", []) if isinstance(toc, dict) else [])]
    if isinstance(toc, dict) and toc.get("id"):
        toc_ids.append(str(toc["id"]))
    checks = {"prod ids == frontmatter": same_fm, "text on testing": txt is not None,
              "edition is that text's": ids["edition_id"] in eds, "toc on testing": ids["toc_id"] in toc_ids}
    print(k.split("/")[-1], {f: t[k].get(f) for f in ids}, "->", ids, checks, "toc ids on testing:", toc_ids)
    if all(checks.values()):
        t[k].update(ids)
    else:
        ok_all = False
if "--apply" not in sys.argv:
    print("dry run: add --apply")
    sys.exit()
if not ok_all:
    sys.exit("a check failed: nothing written")
tmp = TEST.with_suffix(".json.tmp")
tmp.write_text(json.dumps(t, ensure_ascii=False, indent=2, sort_keys=True), encoding="utf-8")
os.replace(tmp, TEST)
print("testing ledger updated")
