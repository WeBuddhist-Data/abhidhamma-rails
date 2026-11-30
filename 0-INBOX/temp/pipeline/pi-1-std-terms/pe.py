"""Finish brief item 2 (2026-11-30): the source's abbreviation «…pe…» (and «…Pe…») is kept and marked as the Devanāgarī
editions mark it, «…पे०…» (tipitaka-practitioner.md, "Source apparatus"). Shared by hi/finish.py and mr/finish.py as
their last stage, after the brackets and footnotes.

Anchored block by block: in every block, the number of «…» in the translation (footnote definition lines left out) must
equal the number of «…pe…» / «…Pe…» in the Pāli block; each such «…» becomes «…पे०…». A block whose counts differ
stops the build unless RESOLVE names it (none needed in pi-1: all 1,930 blocks match). The book total is frozen.
mark(data, pali_raw, log) changes data in place and returns the errors.
"""
import re

PE_PALI = re.compile(r"…[pP]e…")
MARK = "…पे०…"
FN_DEF = re.compile(r"(^\[\^\d+\]: .*$)", re.M)
EXPECTED = 2130          # «…pe…» in the pi-1 Pāli (2,130 blocks-wise, all matched by a «…» in Hindi and Marathi)
RESOLVE = {}             # block -> reason, for a block whose «…» count differs from its «…pe…» count (none)


def mark(data, pali_raw, log):
    errors = []; n = 0
    for ch, bl, _ in data:
        for b in bl:
            p = len(PE_PALI.findall(pali_raw[b[0]]))
            if MARK in b[1]:
                errors.append(f"{b[0]}: already marked")
                continue
            # leave the footnote definitions alone: split them out, mark the rest, put them back
            parts = FN_DEF.split(b[1])
            t = sum(x.count("…") for i, x in enumerate(parts) if i % 2 == 0)
            if t != p and b[0] not in RESOLVE:
                errors.append(f"{b[0]}: «…» {t} vs «…pe…» {p}")
                continue
            if t:
                b[1] = "".join(x.replace("…", MARK) if i % 2 == 0 else x for i, x in enumerate(parts))
                n += t; log.append((ch, b[0], t))
    if n != EXPECTED:
        errors.append(f"…पे०…: {n} marked, expected {EXPECTED}")
    left = sum(b[1].replace(MARK, "").count("…") for _, bl, _ in data for b in bl)
    if left:
        errors.append(f"{left} «…» left unmarked")
    return errors, n
