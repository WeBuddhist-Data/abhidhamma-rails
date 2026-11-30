"""Shared paths and helpers for the Hindi pi-1 standard-term revision (steps 2-5).

The source is always the backup of the plain chapters (backup-hi-plain/), never the chapters being written.
The block helpers (load, mask, save, pali_index) and the rule engine are the practitioner version's
(0-INBOX/temp/pipeline/pi-1-hi-practitioners/), imported read-only.
"""
import sys, pathlib, re

HERE = pathlib.Path(__file__).resolve().parent          # .../pi-1-std-terms/hi
STD = HERE.parent                                        # .../pi-1-std-terms
REPO = HERE.parents[4]
PRACT = REPO / "0-INBOX/temp/pipeline/pi-1-hi-practitioners"
sys.path.insert(0, str(PRACT))
import blocks as PB                                       # noqa: E402

SRC = STD / "backup-hi-plain/pi-1-hindi-plain-rails_split_chapters"
OUT = REPO / "AI_translation/hindi/pi-1-hindi-plain-rails_split_chapters"
PALI = REPO / "AI_translation/pali/pi-1_split_chapters"
STAGE2 = HERE / "stage2"                                  # after the swap (step 2 + scripted agreement)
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
