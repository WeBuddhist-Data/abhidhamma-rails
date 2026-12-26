"""Shared readers for the Thai th-6/th-7 subtitle work (read-only helpers). Book from the environment: BOOK=6 or 7."""
import os, re
from pathlib import Path
R = Path(__file__).resolve().parents[4]; BOOK = os.environ["BOOK"]
TH = f"1-SOURCES/Translations/Thai/th-{BOOK}-thai_tipitaka.md"
PALI, PSUB = f"1-SOURCES/Text/pi-{BOOK}.md", f"1-SOURCES/Text/pi-{BOOK}-subtitle.md"
OUT = Path(__file__).parent / os.environ.get('OUTD', f'parts-{BOOK}')
rd = lambda p: (R / p).read_bytes().decode("utf-8").replace("\r\n", "\n")
ID = re.compile(r" \^([A-Za-z0-9]+(?:-[A-Za-z0-9]+)*)\s*$")
def blocks(path):
    o = {}
    for p in rd(path).partition("\n---\n")[2].split("\n\n"):
        q = "\n".join(l for l in p.strip("\n").split("\n") if not l.startswith("![["))
        m = ID.search(q)
        if m: o[m.group(1)] = q
    return o
def strip(t): return ID.sub("", t).strip()
def th_links():
    """{Thai block id: [Pali block ids linked before it]}"""
    o = {}; l = []
    for p in rd(TH).partition("\n---\n")[2].split("\n\n"):
        l += re.findall(r"!\[\[[^#\]]*#\^([\w-]+)\]\]", p)
        m = ID.search(p) if not p.strip().startswith("![[") or "\n" in p.strip() else None
        if m: o[m.group(1)] = l; l = []
    return o
