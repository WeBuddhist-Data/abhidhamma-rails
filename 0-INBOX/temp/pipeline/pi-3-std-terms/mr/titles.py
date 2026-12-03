"""The bāhiramātikā titles as a swap family (step 2): titles.tsv (make_titles.py) gives, per Pāli title, the plain Marathi
stem and pi-1's approved title (D30 applied). In a block, the Pāli count is the number of title occurrences (any case:
«kusalā dhammā», «kusalehi dhammehi» …, the longest title wins where two overlap); the Marathi count is the number of
plain stems replaced. «<stem> घटना» → pi-1's title (direct case); «<stem> घटनां…» → its oblique stem + «धम्मां…».
"""
import re, csv, pathlib
from common import L

HERE = pathlib.Path(__file__).resolve().parent
ROWS = list(csv.DictReader(open(HERE / "titles.tsv", encoding="utf-8"), delimiter="\t"))
if len(ROWS) != 192:
    raise SystemExit(f"titles.tsv not read in full ({len(ROWS)}): brctl download and retry")
PL = "a-zāīūṃñṅṇṭḍḷ"
FIXED = {"ceva", "ca", "na", "no", "neva", "kho", "pana"}
END = r"(?:ā|o|aṃ|ehi|ānaṃ|esu|e|ena|assa|ū|ūhi|ūnaṃ|ūsu|ino|īhi|īnaṃ|īsu|uno|i|ī|u)?"


def _word(w):
    if w in FIXED:
        return re.escape(w)
    for suf in ("ino", "uno", "ā", "o", "ū"):
        if w.endswith(suf) and len(w) > len(suf) + 2:
            return re.escape(w[:-len(suf)]) + END
    return re.escape(w)


def pali_rx(key):
    return re.compile(r"(?<![" + PL + r"])" + r"\s+".join(_word(w) for w in key.split()) + r"(?![" + PL + r"])")


PRX = [(r["pali"], pali_rx(r["pali"])) for r in ROWS]


def pali_titles(t):
    """-> list of (start, key) of the title occurrences in a Pāli block (lower-case, brackets removed)"""
    hits = []
    for k, rx in PRX:
        for m in rx.finditer(t):
            hits.append((m.start(), m.end(), k))
    hits.sort(key=lambda h: (h[0], -(h[1] - h[0])))
    out, end = [], -1
    for s, e, k in hits:
        if s >= end:
            out.append((s, k)); end = e
    return out


class PaliTitles:
    """engine.Pali-like counter"""
    pos = re.compile(r"dhamm")   # only for the mismatch window display

    def count(self, t):
        return len(pali_titles(t))


STEMS = sorted(ROWS, key=lambda r: len(r["plain_stem"]), reverse=True)
MRX = re.compile(r"(?<![" + L + r"])(" + "|".join(re.escape(r["plain_stem"]) for r in STEMS) + r")((?: \ue000\d+\ue001)*) घटना(ं[" + L + r"]*)?(?![" + L + r"])")   # a masked bracket may stand before घटना
BY = {r["plain_stem"]: r for r in ROWS}


def func(m_text):
    """whole-block transform for engine.Family: -> (text, n, log)"""
    log = {}

    def rep(x):
        r = BY[x.group(1)]
        log[r["pali"]] = log.get(r["pali"], 0) + 1
        if x.group(3):
            return r["std_oblique_stem"] + x.group(2) + " धम्मां" + x.group(3)[1:]
        assert r["std"].endswith(" धम्म")
        return r["std"][:-5] + x.group(2) + " धम्म"
    t, n = MRX.subn(rep, m_text)
    return t, n, log
