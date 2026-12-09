"""Shared readers for the Thai th-4 subtitle work (read-only helpers)."""
import re
from pathlib import Path
R = Path(__file__).resolve().parents[4]
TH = "1-SOURCES/Translations/Thai/th-4-thai_tipitaka.md"
PALI, PSUB = "1-SOURCES/Text/pi-4.md", "1-SOURCES/Text/pi-4-subtitle.md"
rd = lambda p: (R / p).read_bytes().decode("utf-8").replace("\r\n", "\n")
ID = re.compile(r" \^([A-Za-z0-9]+(?:-[A-Za-z0-9]+)*)\s*$")


def blocks(path):
    """ordered {id: text} of paragraphs ending in a block id, transclusion lines removed."""
    o = {}
    for p in rd(path).partition("\n---\n")[2].split("\n\n"):
        q = "\n".join(l for l in p.strip("\n").split("\n") if not l.startswith("![["))
        m = ID.search(q)
        if m:
            o[m.group(1)] = q
    return o


def strip(t):
    return ID.sub("", t).strip()
