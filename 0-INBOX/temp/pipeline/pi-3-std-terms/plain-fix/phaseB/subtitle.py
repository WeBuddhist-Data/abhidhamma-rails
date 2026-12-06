"""Phase B: the subtitle copy of a pi-3 track (one block per ↩️ piece), made with
../../../pi-2-subtitle-markers/make_subtitle_copy.py body() (build_subtitle.py, each piece after a transclusion of the
same piece of 1-SOURCES/Text/pi-3-subtitle.md); the frontmatter (with its library IDs) of the subtitle copy in use kept, termbase_approved and revised as in
the track (as the pi-2 subtitle copies).
usage: subtitle.py <track> <subtitle copy in use> <out>   |   --check <HEAD track> <HEAD subtitle copy>"""
import sys, re, importlib.util
from pathlib import Path
HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("msc", HERE.parents[2] / "pi-2-subtitle-markers/make_subtitle_copy.py")
msc = importlib.util.module_from_spec(spec); spec.loader.exec_module(msc)
ROOT = "1-SOURCES/Text/pi-3-subtitle.md"
sq = lambda s: re.sub(r"\n{2,}", "\n\n", s.strip("\n"))
if sys.argv[1] == "--check":
    mine = msc.body(Path(sys.argv[2]), ROOT)
    theirs = Path(sys.argv[3]).read_text(encoding="utf-8").partition("\n---\n")[2]
    print("same as the copy in use:", sq(mine) == sq(theirs), "| pieces:", len(msc.pieces(mine)), len(msc.pieces(theirs)))
    if sq(mine) != sq(theirs):
        a, b = sq(mine).split("\n\n"), sq(theirs).split("\n\n")
        for k, (x, y) in enumerate(zip(a, b)):
            if x != y:
                print("first difference at block", k, "\n MINE:", x[:200], "\n THEIRS:", y[:200]); break
else:
    track, old, out = map(Path, sys.argv[1:4])
    fm = old.read_text(encoding="utf-8").partition("\n---\n")[0] + "\n---\n"
    # as the pi-2 subtitle copies: termbase_approved and revised as in the track; the subtitle copy's own IDs kept
    tfm = track.read_text(encoding="utf-8").partition("\n---\n")[0].split("\n")
    get = lambda k: next((l for l in tfm if l.startswith(k + ":")), None)
    lines = fm.split("\n")
    lines = [get("termbase_approved") if l.startswith("termbase_approved:") else l for l in lines]
    if get("revised") and not any(l.startswith("revised:") for l in lines):
        k = next(i for i, l in enumerate(lines) if l.startswith("status:")); lines.insert(k, get("revised"))
    fm = "\n".join(lines)
    new = fm + "\n" + msc.body(track, ROOT)
    out.write_text(new, encoding="utf-8", newline="")
    print(out.name, "pieces", len(msc.pieces(msc.body(track, ROOT))))
