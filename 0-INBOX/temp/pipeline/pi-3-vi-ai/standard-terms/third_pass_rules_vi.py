"""Third pass (2026-12-05) of the standard terms for the pi-3 Vietnamese plain track: the rule set.

Brief: vi-standard-terms/third-pass-brief.md; the user's decisions of 2026-12-05 (vi-standard-terms/APPROVED.md, last
section: A1 to A8 and C chanda). Same rule format and engine as standard_rules_vi.py / second_pass_rules_vi.py:
a rule = (rid, pali, old, new, rx); it fires on a Vietnamese line only if the Pāli regex `pali` (case-insensitive)
matches the aligned Pāli line (variant brackets stripped); `old` is matched as a whole word sequence; longest `old`
first; a capitalised twin is made for every rule whose `old` starts with a lower-case letter. Text inside [...] and the
block ID are never touched.

What pi-3 has (scan of the aligned Pāli, scratch tp3):
- A1 niddesa: the fourteen «…padaniddeso» headings and closing lines («Giải thích đề mục về …») and «niddese» in the
  summary verses of the ninth and twelfth methods («trong phần giải thích đề mục thứ chín»).
- A2 uddesa: the chapter heading «Uddeso» (^3-1-0).
- A3: the «(Phần xét từng mục một / nhóm hai / nhóm ba / nhóm bốn.)» notes are Eka- / Duka- / Tika- /
  Catukkamūlakaṃ (items taken one, two, three, four at a time): a number series, not the tika / duka of the mātikā;
  kept. The mātikā Tikaṃ / Dukaṃ and tika / duka of the summary verses already read «Tam đề / Nhị đề». No rule.
- A4 to A8 and C chanda: no anuseti, paññatti, ānantarika, sucarita / duccarita or chanda in the pi-3 Pāli;
  aṭṭhaṅgika magga is already «bát chi thánh đạo» (11 lines). No rule.
"""
import re

TEXT = []  # (rid, pali, old, new, rx)


def r(rid, pali, old, new, rx=False):
    TEXT.append((rid, pali, old, new, rx))


# A1 niddesa «xiển minh» (…padaniddeso headings and closing lines; niddese in the summary verses)
r("A1-niddesa", r"niddes", "giải thích đề mục", "xiển minh đề mục")
# A2 uddesa «xiển thuật» (pi-6 «Phần xiển thuật»)
r("A2-uddesa", r"(?<!\w)uddes", "Phần nêu đề mục", "Phần xiển thuật")

# termbase: hand values (headword|index -> (old, new)); the old value is asserted
TB_OV = {
    "Uddeso|0": ("phần nêu đề mục", "phần xiển thuật"),
    "niddeso|0": ("giải thích", "xiển minh"),
    "niddese|0": ("phần giải thích", "phần xiển minh"),
}

LOOK = re.compile(r"\(\?<?[=!](?:[^()]|\([^()]*\))*\)")


def _variants(rules):
    out = []
    for rid, p, o, n, rx in rules:
        out.append((rid, p, o, n, rx))
        if o and o[0].islower() and o[0].upper() != o[0] and n[:1].isalpha():
            out.append((rid, p, o[0].upper() + o[1:], n[0].upper() + n[1:], rx))
    return out


def compiled():
    seen, out = set(), []
    for rid, p, o, n, rx in _variants(TEXT):
        if (p, o) in seen or o == n:
            continue
        seen.add((p, o))
        pat = re.compile(r"(?<!\w)(?:" + (o if rx else re.escape(o)) + r")(?!\w)")
        out.append((rid, re.compile(p, re.I), pat, n, rx, o))
    out.sort(key=lambda t: -(len(LOOK.sub("", t[5])) if t[4] else len(t[5])))
    return out
