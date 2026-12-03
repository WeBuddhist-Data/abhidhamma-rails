"""Finish brief item 2 (2026-11-30): the source's abbreviation «…pe…» (and «…Pe…») is kept and marked as the Devanāgarī
editions mark it, «…पे०…» (tipitaka-practitioner.md, "Source apparatus"). Copied for the Hindi pi-2 (hi/pe.py), the Hindi pi-3 (../hi/pe.py), then for the Marathi pi-3 and extended with BY_ORDER; the last stage, after the brackets and footnotes.

Anchored block by block: in every block, the number of «…» in the translation (footnote definition lines left out) must
equal the number of «…pe…» / «…Pe…» in the Pāli block; each such «…» becomes «…पे०…». A block whose counts differ
stops the build unless RESOLVE names it (none needed in pi-1: all 1,930 blocks match). The book total is frozen.
mark(data, pali_raw, log) changes data in place and returns the errors.
"""
import re

PE_PALI = re.compile(r"…[pP]e…")
MARK = "…पे०…"
FN_DEF = re.compile(r"(^\[\^\d+\]: .*$)", re.M)
EXPECTED = 110           # pi-3: «…pe…» in the Pāli (1-SOURCES pi-3 split chapters), every one matched by a «…» in the Marathi
RESOLVE = {}             # block -> reason (none needed: see BY_ORDER)
# pi-2 (2026-12-01): in 31 blocks the Pāli also has a bare «…» (cakkhu loke… sotaṃ loke…); there the translation «…» count equals
# the Pāli's «…pe…» + «…» and each «…» is marked by the Pāli ellipsis in the same order (BY_ORDER, logged as such)
# pi-3: the Pāli of ^3-357 has «..» (a slip for «…», «kāyindriyena ye dhammā.. itthindriyena»): read as a bare ellipsis
PE_ANY = re.compile(r"…[pP]e…|…|(?<![.…])\.\.(?![.…])")
# Marathi pi-3: the plain keeps that «..» as the Pāli has it (check_text_pe.py compares the «…» per line with the Pāli), so
# the translation's ellipses are counted the same way: «…» and a bare «..»; a «..» is never a «…pe…» and stays as it is
ELL = re.compile(r"…|(?<![.…])\.\.(?![.…])")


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
            t = sum(len(ELL.findall(x)) for i, x in enumerate(parts) if i % 2 == 0)
            seq = [PE_PALI.fullmatch(x) is not None for x in PE_ANY.findall(pali_raw[b[0]])]      # True = «…pe…», False = a bare «…»
            if t != p and t == len(seq) and b[0] not in RESOLVE:
                it = iter(seq)
                def one(m_):
                    pe_ = next(it)
                    if pe_ and m_.group(0) != "…":
                        raise SystemExit(f"{b[0]}: a «..» where the Pāli has «…pe…»")
                    return MARK if pe_ else m_.group(0) + "\ue010"      # a bare ellipsis: kept, marked temporarily
                b[1] = "".join(ELL.sub(one, x) if i % 2 == 0 else x for i, x in enumerate(parts)).replace("\ue010", "")
                n += p; log.append((ch, b[0], f"{p} by order ({t - p} bare «…» as in the Pāli)"))
                continue
            if t != p and b[0] not in RESOLVE:
                errors.append(f"{b[0]}: «…» {t} vs «…pe…» {p}")
                continue
            if t:
                b[1] = "".join(x.replace("…", MARK) if i % 2 == 0 else x for i, x in enumerate(parts))
                n += t; log.append((ch, b[0], t))
    if EXPECTED is not None and n != EXPECTED:
        errors.append(f"…पे०…: {n} marked, expected {EXPECTED}")
    left = sum(len(ELL.findall(b[1].replace(MARK, ""))) for _, bl, _ in data for b in bl)
    bare = sum(len([x for x in PE_ANY.findall(v) if not PE_PALI.fullmatch(x)]) for v in pali_raw.values())
    left -= bare                     # the bare Pāli ellipses stay «…» in the Marathi, one for one
    if left:
        errors.append(f"{left} «…» left unmarked")
    return errors, n
