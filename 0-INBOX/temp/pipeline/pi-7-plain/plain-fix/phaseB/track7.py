"""Phase B (pi-7 copy, 2026-12-08: pi-7 paths, the HEAD track via git show; pi-5, 2026-12-07; copied from ../../../pi-4-std-terms/plain-fix/phaseB/track.py), step 2 of the track rebuild (as pi-3's phaseB/track.py): the rebuilt book (../../plain-out/AI_translation)
with the track's four library IDs (text_id, edition_id, toc_id, aligned_to_edition_id) read from the track in use (HEAD)
-> track-<lg>-0.md; then ../../../pi-3-4/add_transclusions.py (on a copy, track-<lg>-1.md) and verify_transclusions.py.
usage: track.py hi|mr"""
import sys, re, shutil, subprocess, pathlib
HERE = pathlib.Path(__file__).resolve().parent
B = HERE.parents[1]; REPO = B.parents[3]; PL = B.parent
lg = sys.argv[1]; L = {"hi": "hindi", "mr": "marathi"}[lg]
T = {"hi": "hi-Contemporary-Hindi-Abhidhamma", "mr": "mr-Contemporary-Marathi-Abhidhamma"}[lg]
book = (B / f"plain-out/AI_translation/{L}/pi-7-{L}-plain.md").read_text(encoding="utf-8")
track = subprocess.run(["git", "-C", str(REPO), "show", f"HEAD:3-TRANSFORMATIONS/Translations/{T}/pi-7-{L}-plain.md"], capture_output=True, check=True).stdout.decode("utf-8")
(HERE / f"head-track-{lg}.md").write_text(track, encoding="utf-8", newline="")
ids = [l for l in track.split("\n---\n", 1)[0].split("\n") if re.match(r"(text_id|edition_id|toc_id|aligned_to_edition_id): ", l)]
assert len(ids) == 4, ids
fm, body = book.split("\n---\n", 1)
out = fm + "\n" + "\n".join(ids) + "\n---\n" + body
(HERE / f"track-{lg}-0.md").write_text(out, encoding="utf-8", newline="")
shutil.copyfile(HERE / f"track-{lg}-0.md", HERE / f"track-{lg}-1.md")
py = [sys.executable, "-I", "-X", "utf8"]
for cmd in ([str(PL / "pi-3-4/add_transclusions.py"), str(HERE / f"track-{lg}-1.md"), "1-SOURCES/Text/pi-7.md", str(REPO)],
            [str(PL / "pi-3-4/verify_transclusions.py"), str(HERE / f"track-{lg}-1.md"), str(REPO)]):
    r = subprocess.run(py + cmd, capture_output=True, text=True); print((r.stdout + r.stderr)[-600:])
print(lg, "ids kept:", "; ".join(ids))
