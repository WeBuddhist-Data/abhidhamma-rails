"""Marathi pi-5 plain, rework after the families (rules_mr.py) and before …पे०… (pe.py): the spelling of pi-1 and the items
the families do not reach. FIXES: (scope "^id id…" or "", kind, desc, regex, replacement, expected). Text in brackets
is masked. Written after ../plain-fix/rework_hi.py (copied, not imported)."""
import re, os, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from common import mask

L = "ऀ-ॣॱ-ॿ"
FIXES = [
    ("", "spelling (pi-1)", "इंद्रिय -> इन्द्रिय (pi-1's spelling, also in इंद्रियसुख)", r"इंद्रिय", "इन्द्रिय", 443),
    # agreement items mgswap.py does not reach (read in agrscan_mr.py and by hand)
    ("", "agreement", "nīvaraṇa (n, was अडथळा m): «नीवरणाने वेढलेले नीवरण» -> «वेढलेला» (nivuto, the person)",
     r"नीवरणाने वेढलेले नीवरण", "नीवरणाने वेढलेला नीवरण", 6),
    ("", "agreement", "bhava (m, was अस्तित्व n): «काय, ते पाच समूह असलेला भव» -> «तो …» (the vokāra bhava)",
     r"(काय,? |आणि |हो\. )ते ((?:एक|चार|पाच) (?:समूह|स्कन्ध) (?:असलेला|नसलेला) भव)", r"\1तो \2", 16),
    ("", "agreement", "dhamma (m, was घटना f): «… धम्म फळ देतील असे धरून त्या अस्तित्वात» -> «ते» (the resumptive pronoun)",
     r"(धम्म[^?।]{0,60}असे धरून )त्या( अस्तित्वात)", r"\1ते\2", 4),
    ("", "agreement", "dhamma (m pl): «धम्मांमध्ये पसरलेले, आत शिरलेल्या असतात» -> «शिरलेले»",
     r"(पसरलेले, आत )शिरलेल्या", r"\1शिरलेले", 1),
    ("^5-698", "agreement", "mahābhūta (n pl, was घटक m): «महाभूते … विषय (न) होणारे … असतात?» -> «होणारी» (2 sentences)",
     r"महाभूते आस्रवांचा विषय [^?]*?असतात\?", lambda m: re.sub(r"होणारे", "होणारी", m.group()), 2),
    ("", "typo", "a doubled ellipsis «……» -> «…» (the Pāli has one «…pe…» there; the Hindi has one «…»)", r"……", "…", 3),
]


def apply(data):
    dbg = os.environ.get("RW")
    for sc, kind, desc, rx, rep, exp in FIXES:
        only = set(sc[1:].split()) if sc else None
        rx_ = re.compile(rx, re.S); n = 0; ids = []
        for ch, bl, _ in data:
            for b in bl:
                if only and b[0] not in only:
                    continue
                m, restore = mask(b[1])
                m2, k = rx_.subn(rep, m)
                if k:
                    n += k; ids.append(b[0]); b[1] = restore(m2)
                    if dbg and dbg in desc:
                        for x in rx_.finditer(m): print("  RW", b[0], m[max(0, x.start() - 40):x.end() + 40].replace("\n", " "))
        yield kind, desc, n, exp
