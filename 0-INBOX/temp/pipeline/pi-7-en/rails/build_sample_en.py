"""Builds the English sample of pi-7 from frames_en.py: preamble, 1-00-paccaya and the opening of 1-01.

usage: python -I -X utf8 -B build_sample_en.py
"""
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import frames_en as F  # noqa: E402

ROOT = HERE.parents[4]
PALI = ROOT / "AI_translation/pali/pi-7_split_chapters"
ENG = ROOT / "AI_translation/english/pi-7-english-plain-rails_split_chapters"


def build(src, out, last=None):
    blocks, buf = [], []
    for raw in (PALI / src).read_text(encoding="utf-8-sig").splitlines():
        if not raw.strip():
            continue
        m = re.search(r" (\^[0-9A-Za-z-]+)\s*$", raw)
        buf.append(F.line(raw[: m.start()] if m else raw) + (" " + m[1] if m else ""))
        if m:
            blocks.append("\n".join(buf))
            buf = []
            if m[1] == last:
                break
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("\n\n".join(blocks) + "\n", encoding="utf-8", newline="\n")
    print(out.name, len(blocks), "blocks")


build("preamble.md", ENG / "preamble.md")
build("1-00-paccaya.md", ENG / "1-00-paccaya.md")
build("1-01-kusalattika.md", HERE / "preview-1-01.md", "^7-2-60")
