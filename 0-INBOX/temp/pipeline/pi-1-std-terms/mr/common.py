"""Shared paths and helpers for the Marathi pi-1 standard-term revision (steps 2-5).

The source is always the backup of the plain chapters (backup-mr-plain/), never the chapters being written.
The block helpers (load, mask, save) and the rule engine are the Hindi practitioner version's
(0-INBOX/temp/pipeline/pi-1-hi-practitioners/), imported read-only; they are language-neutral.
"""
import sys, pathlib, re

HERE = pathlib.Path(__file__).resolve().parent          # .../pi-1-std-terms/mr
STD = HERE.parent                                        # .../pi-1-std-terms
REPO = HERE.parents[4]
PRACT = REPO / "0-INBOX/temp/pipeline/pi-1-hi-practitioners"
sys.path.insert(0, str(PRACT))
import blocks as PB                                       # noqa: E402

SRC = STD / "backup-mr-plain/pi-1-marathi-plain-rails_split_chapters"
OUT = REPO / "AI_translation/marathi/pi-1-marathi-plain-rails_split_chapters"
PALI = REPO / "AI_translation/pali/pi-1_split_chapters"
STAGE2 = HERE / "stage2"
L = PB.L
W = r"(?<![" + L + r"])"
E = r"(?![" + L + r"])"
ORDER = PB.ORDER
load, mask, save = PB.load, PB.mask, PB.save


def pali_index():
    d = {}
    for ch, bl, _ in load(PALI):
        for i, c in bl:
            d[i] = PB.BR.sub(" ", PB.IDRE.sub("", c)).lower()
    return d


def pali_raw():
    return {i: PB.IDRE.sub("", c).strip() for _, bl, _ in load(PALI) for i, c in bl}


def blockmap(data):
    return {b[0]: (ch, b) for ch, bl, _ in data for b in bl}
