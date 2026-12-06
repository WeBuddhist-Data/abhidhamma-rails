"""Phase B, step 1 of the track rebuild (as the std Step 7, hi/report.md): the rebuilt book (AI_translation) with the
track's four library IDs (text_id, edition_id, toc_id, aligned_to_edition_id) added to its frontmatter, read from the
track in use; then ../../pi-3-4/add_transclusions.py and verify_transclusions.py are run on the result.
Writes phaseB/track-<lg>-0.md (no transclusions yet). usage: track.py hi|mr"""
import sys, re, pathlib
HERE = pathlib.Path(__file__).resolve().parent
REPO = HERE.parents[5]
lg = sys.argv[1]; L = {"hi": "hindi", "mr": "marathi"}[lg]
T = {"hi": "hi-Contemporary-Hindi-Abhidhamma", "mr": "mr-Contemporary-Marathi-Abhidhamma"}[lg]
book = (REPO / f"AI_translation/{L}/pi-3-{L}-plain.md").read_text(encoding="utf-8")
track = (REPO / f"3-TRANSFORMATIONS/Translations/{T}/pi-3-{L}-plain.md").read_text(encoding="utf-8")
tfm = track.split("\n---\n", 1)[0]
ids = [l for l in tfm.split("\n") if re.match(r"(text_id|edition_id|toc_id|aligned_to_edition_id): ", l)]
assert len(ids) == 4, ids
fm, body = book.split("\n---\n", 1)
assert not any(l.startswith(("text_id", "edition_id", "toc_id")) for l in fm.split("\n"))
out = fm + "\n" + "\n".join(ids) + "\n---\n" + body
(HERE / f"track-{lg}-0.md").write_text(out, encoding="utf-8", newline="")
print(lg, "ids kept:", "; ".join(ids))
