"""The subtitle copy rebuilt from a track with make_subtitle_copy.py's body() against 1-SOURCES/Text/pi-3-subtitle.md,
the frontmatter of the current copy kept byte for byte. Run from the repo root.
usage: subtitle_keep.py <track> <current subtitle copy> <out>"""
import sys, importlib.util
from pathlib import Path
HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("msc", HERE.parents[2] / "pi-2-subtitle-markers/make_subtitle_copy.py")
msc = importlib.util.module_from_spec(spec); spec.loader.exec_module(msc)
ROOT = "1-SOURCES/Text/pi-3-subtitle.md"
track, cur, out = map(Path, sys.argv[1:4])
fm = cur.read_text(encoding="utf-8").partition("\n---\n")[0] + "\n---\n"
b = msc.body(track, ROOT)
out.write_text(fm + "\n" + b, encoding="utf-8", newline="")
print(out.name, "pieces", len(msc.pieces(b)))
