"""Loans in the Marathi pi-3 (Dhātukathā): no Persian-Arabic or English loan where an established word exists
(tipitaka-practitioner.md, "Word stock"). Adapted from ../hi/loans.py and ../../pi-2-std-terms/mr/loans.py (copied, not imported).

Scan of the whole pi-3 text after the swap and rework (every distinct word, about 600; see report.md): the pi-2 Marathi loan
set (आवाज, सल्ला, नुकसान, जबाबदारी, दारू, डाग, जलदपणे, काम 'work', कायम, जमीन, ताकद, बदल, बरोबर, हजार, आजार, सुरू, …)
does not occur; आवाज (*sadda*) is already ध्वनी by the swap (swap_rules.py, the sense objects, as pi-2). No nuqta letters.
Left: कमी in «संचय कमी करण्याकडे नेणारे» (*apacayagāmino*), because it is pi-1's approved title wording, which the titles
follow word for word (mr-brief); listed as a termbase / back-port proposal in the report. काम occurs only as *kāma*
(कामावचर, कामलोकातील).

apply(data, P, log): rules (description, Pāli anchor or None, regex, replacement, expected); none needed.
"""
import re
from common import mask

RULES = []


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
