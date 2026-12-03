"""Loans in the Hindi pi-3 (Dhātukathā): no Urdu-Persian or English loan where an established word exists
(tipitaka-practitioner.md, "Word stock"). Adapted from ../../pi-2-std-terms/hi/loans.py (copied, not imported).

Scan of the whole pi-3 plain text (every distinct word, 400 after the swap; nuqta letters): the pi-1 / pi-2 loan set does not
occur in pi-3, except one. The nuqta words left are native (छोड़, बड़े, बुढ़ापा: ड़ / ढ़ are Hindi letters, not loans).
Left, as in pi-2: तरह (function word, «तीन तरह से» tīhi), यानी (only inside the editorial variant brackets).

apply(data, P, log): rules (description, Pāli anchor or None, regex, replacement, expected); the anchor restricts a rule
to blocks whose Pāli has it. log rows: (chapter, kind, description, count, expected, block ids).
"""
import re
from common import mask

L = "ऀ-ॣॱ-ॿ"
RULES = [
    ("बिल्कुल (Arabic bilkul) → सबसे: the summary verses «… और बिल्कुल अंत में छह» (*cha ca matthake*, ^3-170 group)",
     r"matthake", r"(?<![" + L + r"])बिल्कुल अंत में", "सबसे अंत में", 2),
]


def apply(data, P, log):
    errors = []
    for desc, anchor, rx, rep, exp in RULES:
        arx = re.compile(anchor) if anchor else None
        n = 0; ids = []
        for ch, bl, _ in data:
            for b in bl:
                if arx and not arx.search(P[b[0]]):
                    continue
                m, restore = mask(b[1])
                m2, k = re.subn(rx, rep, m)
                if k:
                    n += k; ids.append(b[0]); b[1] = restore(m2)
        log.append(("all", "loan", desc, n, exp, ids))
        if n != exp:
            errors.append(f"loan {desc[:50]}: {n} != {exp}")
    return errors
