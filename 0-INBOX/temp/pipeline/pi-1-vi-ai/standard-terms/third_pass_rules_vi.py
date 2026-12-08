"""Third pass (2026-12-05) of the standard terms for the pi-1 Vietnamese plain track: the rule set.

Brief: vi-standard-terms/third-pass-brief.md; the user's decisions of 2026-12-05 (vi-standard-terms/APPROVED.md, last
section: A1 to A8 and C chanda). Same rule format and engine as standard_rules_vi.py / second_pass_rules_vi.py:
a rule = (rid, pali, old, new, rx); it fires on a Vietnamese line only if the Pāli regex `pali` (case-insensitive)
matches the aligned Pāli line (variant brackets stripped); `old` is matched as a whole word sequence; longest `old`
first; a capitalised twin is made for every rule whose `old` starts with a lower-case letter. Text inside [...] and the
block ID are never touched.

What pi-1 has (scan of the aligned Pāli, scratch tp1):
- A1 niddesa: only the rūpa headings Ekaka- / Duka- / Tikaniddeso (heading + closing line). «nhóm một / hai / ba» stays
  (number series of rūpa, A3); «Phần giải thích» (Aṭṭhakathākaṇḍa) and «Giải thích ý nghĩa» (atthuddhāra) are not
  niddesa and stay.
- A2 uddesa: the rūpa heading «Uddeso».
- A3: every «Phân loại theo nhóm …» of pi-1 is the rūpa number series (Ekakaṃ … Ekādasakaṃ, ekavidhena … rūpasaṅgaho);
  the matrix triads and dyads already read «Tam đề / Nhị đề». No rule.
- A4 anuseti: not in pi-1 (anusayo is «tùy miên» already). A7: the one aṭṭhaṅgiko maggo (^1-337) has no ariya in the
  Pāli; «bát chi đạo» kept.
- A5 paññatti «khái niệm» -> «chế định» (^1-M2-108, ^1-1313 … ^1-1315; «sự định danh» there is saṅkhā and stays).
- A6 ānantarika, A8 sucarita, C chanda (anikkhittachandatā, chandaṃ janeti; chandādhipateyya, kāmacchanda and
  bhavachanda are the term and stay).
"""
import re

TEXT = []  # (rid, pali, old, new, rx)


def r(rid, pali, old, new, rx=False):
    TEXT.append((rid, pali, old, new, rx))


# A1 niddesa «xiển minh» (headings of the rūpa number series: Ekaka- / Duka- / Tikaniddeso)
r("A1-niddesa", r"niddes", "Giải thích phân loại theo nhóm", "Xiển minh phân loại theo nhóm")
# A2 uddesa «xiển thuật» (pi-6 «Phần xiển thuật»)
r("A2-uddesa", r"(?<!\w)uddes", "Phần nêu đề mục", "Phần xiển thuật")
# A5 paññatti «chế định»
r("A5-pannatti", r"paññatti", "khái niệm", "chế định")
# A6 ānantarika «vô gián»
r("A6-anantarika", r"ānantarik", "có quả không gián đoạn", "vô gián")
# A8 sucarita «thiện hạnh» (as ^1-1311 «Thân ác hạnh, khẩu ác hạnh, ý ác hạnh» and pi-2 «thân / khẩu / ý thiện hạnh»)
r("A8-sucarita", r"kāyasucarit", "Hành vi tốt bằng thân, hành vi tốt bằng lời nói, hành vi tốt bằng ý",
  "Thân thiện hạnh, khẩu thiện hạnh, ý thiện hạnh")
# C chanda in plain narrative (zeal, wish): «ý muốn» (wording-review B1; the pre-standard wording)
r("C-chanda", r"anikkhittachandat", "sự không buông bỏ dục", "sự không buông bỏ ý muốn")
r("C-chanda", r"chandaṃ janeti", "khởi lên dục", "khởi lên ý muốn")

# termbase: hand values (headword|index -> (old, new)); the old value is asserted
TB_OV = {
    "Uddeso|0": ("phần nêu đề mục", "phần xiển thuật"),
    "niddeso|0": ("giải thích", "xiển minh"),
    "paññatti|0": ("khái niệm", "chế định"),
    "dhammā paññattipathā|0": ("pháp … phạm vi của khái niệm", "pháp … phạm vi của chế định"),
    "ānantarikāni|0": ("có quả không gián đoạn", "vô gián"),
    "caritaṃ|0": ("hành vi", "thiện hạnh"),  # sense «conduct, in sucaritaṃ 'good conduct'»
    "chandatā|0": ("dục", "ý muốn"),  # anikkhittachandatā
    "chandaṃ|0": ("dục", "ý muốn"),  # chandaṃ janeti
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
