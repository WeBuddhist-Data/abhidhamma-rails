"""Marathi pi-7: copied (2026-12-08) from ../plain-fix/pe.py (the Hindi pi-7 copy), one change: the Marathi also mirrors the Pāli «..» (TR_ANY, ^7-9-83); the Marathi variant notes are «{…}» (FN_DEF has them). (Hindi header:)
pi-7 copy (2026-12-08) of ../../pi-6-plain/plain-fix/pe.py (FN_DEF also takes the Marathi «{…}» notes), which was the pi-6 copy of ../../pi-5-plain/plain-fix/pe.py, which was the pi-5 copy of ../../pi-4-std-terms/hi/pe.py: every inline note «[…]» (पाठभेद, वर्तनी-भेद and the
unlabeled notes) is apparatus, left alone like the footnote definitions; EXPECTED frozen for pi-5 below.
Finish brief item 2 (2026-11-30): the source's abbreviation «…pe…» (and «…Pe…») is kept and marked as the Devanāgarī
editions mark it, «…पे०…» (tipitaka-practitioner.md, "Source apparatus"). Copied for the Hindi pi-2 (hi/pe.py), then for the Hindi pi-3 and extended with BY_ORDER; the last stage, after the brackets and footnotes. Copied for the Hindi pi-4 (Puggalapaññatti) from ../../pi-3-std-terms/hi/pe.py, 2026-12-03 (EXPECTED set for pi-4).

Anchored block by block: in every block, the number of «…» in the translation (footnote definition lines left out) must
equal the number of «…pe…» / «…Pe…» in the Pāli block; each such «…» becomes «…पे०…». A block whose counts differ
stops the build unless RESOLVE names it (none needed in pi-1: all 1,930 blocks match). The book total is frozen.
mark(data, pali_raw, log) changes data in place and returns the errors.
"""
import re

PE_PALI = re.compile(r"…[pP]e…")
MARK = "…पे०…"
# pi-4: the variant brackets the Hindi mirrors from the Pāli split chapters («[पाठभेद (Syā.): … ceva; …]», 4 «…» in ^4-115 and
# ^4-179) are apparatus, not «…pe…» (the 1-SOURCES Pāli has them as [^dN] notes, removed): left alone like the footnote definitions
FN_DEF = re.compile(r"(^\[\^\w+\]: .*$|\[(?!\^)[^\]]*\]|\{[^}]*\})", re.M)
EXPECTED = 12912         # pi-7: the Pāli «…pe…» count 12911 (pali-before.md; «pe…» 12984 counts also 73 «rūpe…» and the like) + ^7-49-178 (RESOLVE)
# Marathi pi-7: the Marathi writes «पाच…. …» for the Pāli «pañca…pe. …»: the first «…» is marked, the second kept (bare)
RESOLVE_FIRST = {"7-49-178"}
RESOLVE = {"7-49-178": "the Pāli writes «adhipatiyā pañca…pe. … avigate tīṇi», a slip for «…pe…»; the one Hindi «…» marks it"}   # block -> reason
# pi-2 (2026-12-01): in 31 blocks the Pāli also has a bare «…» (cakkhu loke… sotaṃ loke…); there the Hindi «…» count equals
# the Pāli's «…pe…» + «…» and each Hindi «…» is marked by the Pāli ellipsis in the same order (BY_ORDER, logged as such)
# pi-3: the Pāli of ^3-357 has «..» (a slip for «…», «kāyindriyena ye dhammā.. itthindriyena»): read as a bare ellipsis
PE_ANY = re.compile(r"…[pP]e…|…|(?<![.…])\.\.(?![.…])")
# Marathi pi-7: the translation also mirrors the Pāli «..» (^7-9-83 «आसक्तीसाठी..», Pāli «rāgassa..»): counted as a bare ellipsis
TR_ANY = re.compile(r"…|(?<![.…])\.\.(?![.…])")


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
            t = sum(len(TR_ANY.findall(x)) for i, x in enumerate(parts) if i % 2 == 0)
            seq = [PE_PALI.fullmatch(x) is not None for x in PE_ANY.findall(pali_raw[b[0]])]      # True = «…pe…», False = a bare «…»
            if t != p and t == len(seq) and b[0] not in RESOLVE:
                it = iter(seq)
                def one(_m):
                    return MARK if next(it) else _m.group(0) + "\ue010"    # a bare ellipsis: kept, marked temporarily
                b[1] = "".join(TR_ANY.sub(one, x) if i % 2 == 0 else x for i, x in enumerate(parts)).replace("\ue010", "")
                n += p; log.append((ch, b[0], f"{p} by order ({t - p} bare «…» as in the Pāli)"))
                continue
            if t != p and b[0] not in RESOLVE:
                errors.append(f"{b[0]}: «…» {t} vs «…pe…» {p}")
                continue
            if t and b[0] in RESOLVE_FIRST:     # Marathi pi-7: only the first «…» is the «…pe.»; the second is the Pāli's bare «…»
                b[1] = "".join(x.replace("…", MARK, 1) if i == 0 else x for i, x in enumerate(parts))
                n += 1; log.append((ch, b[0], 1)); continue
            if t:
                b[1] = "".join(x.replace("…", MARK) if i % 2 == 0 else x for i, x in enumerate(parts))
                n += t; log.append((ch, b[0], t))
    if EXPECTED is not None and n != EXPECTED:
        errors.append(f"…पे०…: {n} marked, expected {EXPECTED}")
    left = sum(len(TR_ANY.findall(FN_DEF.sub("", b[1]).replace(MARK, ""))) for _, bl, _ in data for b in bl)
    bare = sum(len([x for x in PE_ANY.findall(v) if not PE_PALI.fullmatch(x)]) for k, v in pali_raw.items() if k not in RESOLVE)   # pi-7: RESOLVE blocks apart
    left -= bare + len(RESOLVE_FIRST)   # the bare Pāli ellipses stay «…» in the Hindi, one for one (+ the one in RESOLVE_FIRST)
    if left:
        errors.append(f"{left} «…» left unmarked")
    return errors, n
