"""Step 3, the rework for the Hindi pi-3 (Dhātukathā), on the stage-2 text (after the swap): the D30 formulas, the
agreement the swap's gswap left, number (नामरूप, षडायतन singular), the meaning fixes and the forms found on reading the
changed sentences next to their Pāli (show.py, clauses.py) and in the scans (agrscan.py, leftover.py). Each fix is a regex
with an expected count over the whole book; apply() stops if a count differs. Adapted from ../../pi-2-std-terms/hi/rework.py.
Kinds: 'formula' = a formula family (D30 and the term list); 'agr' = gender / number agreement; 'meaning' = a meaning fix
(summary.md, review-terms.md, with its ref); 'term' = a term rendering the swap left.
"""
import re
from common import W, E, L, mask

NUMW = "एक|दो|तीन|चार|पाँच|छह|सात|आठ|नौ|दस|ग्यारह|बारह|तेरह|चौदह|पंद्रह|सोलह|सत्रह|अठारह"
ITEM = r"(?:(?:" + NUMW + r"|कितने|कितनी|किसी भी) (?:स्कन्धों|स्कन्ध|आयतनों|आयतन|धातुओं|धातु))(?![" + L + r"])"
LIST = re.compile(r"(?<![" + L + r"])(" + ITEM + r"(?:, " + ITEM + r")*)(?:,? (और|या) (" + ITEM + r"))? (में संगृहीत|से असंगृहीत)(?![" + L + r"])")


def _count_formula(m):
    """D30 (review #2): the counting formula in the locative, each count with its own «में», commas between them (the
    Pāli has no «ca»), «या» kept in the negated form: «एक स्कन्ध में, ग्यारह आयतनों में, ग्यारह धातुओं में संगृहीत»"""
    items = m.group(1).split(", ")
    if m.group(3):
        items.append(m.group(3))
    loc = [x + " में" for x in items]
    if m.group(2) == "या":
        s = ", ".join(loc[:-1]) + " या " + loc[-1]
    else:
        s = ", ".join(loc)
    return s + (" संगृहीत" if m.group(4) == "में संगृहीत" else " असंगृहीत")


# (chapter, «^id id …» (those blocks only) or None, kind, description, regex, replacement, expected count over the book)
FIXES = [
    (None, "formula", "D30: «कितने धातुओं» → «कितनी धातुओं» (धातु f) in every question", r"(?<![" + L + r"])कितने धातुओं", "कितनी धातुओं", 54),
    (None, "formula", "D30: the counting formula in the locative («… एक स्कन्ध में, ग्यारह आयतनों में, ग्यारह धातुओं में "
     "संगृहीत / असंगृहीत»; «किसी भी स्कन्ध में, किसी भी आयतन में या किसी भी धातु में असंगृहीत नहीं»)", LIST, _count_formula, 643),
    (None, "formula", "D30: «कितनों से असंगृहीत» → «कितनों में असंगृहीत» (katihi asaṅgahito)", r"कितनों से असंगृहीत", "कितनों में असंगृहीत", 259),
    (None, "formula", "D30: the elided count «जन्म दो स्कन्धों… बुढ़ापा दो स्कन्धों…» takes its «में» too (saṅgahita, the list "
     "abbreviated)", r"(?<![" + L + r"])((?:" + NUMW + r") स्कन्धों)(?=…)", r"\1 में", 2),
    (None, "formula", "D30: «… आयतनों के संग्रह से उनसे / उससे असंगृहीत» → «उनके / उसके साथ असंगृहीत» (the Pāli instrumental "
     "«tehi … asaṅgahitā», as «उनके साथ संगृहीत»)", r"के संग्रह से (उन|उस)से असंगृहीत", r"के संग्रह से \1के साथ असंगृहीत", 8),
    (None, "agr", "an adjective coordinated with a following धम्म («X वाली, पर / और Y वाले धम्म»; «चित्त से घुली-मिली और … धम्म»): "
     "the swap's gswap stops at the comma or «और»; it agrees with धम्म (m)",
     r"(?<![" + L + r"])(वाली|घुली-मिली)(?=(?:,| और)[^।?;…\n]*? धम्म(?:ों)?(?![" + L + r"]))",
     lambda m: {"वाली": "वाले", "घुली-मिली": "घुले-मिले"}[m.group(1)], 20),
    (None, "agr", "«ऐसे धम्म जो … होने / करने वाली नहीं हैं» → «वाले» (the subject ऐसे धम्म)", r"(?<=ने )वाली नहीं हैं", "वाले नहीं हैं", 2),
    (None, "agr", "summary verse ^3-170 group: «ये सैंतालीस धम्म … लागू नहीं होतीं» → «होते»", r"लागू नहीं होतीं", "लागू नहीं होते", 2),
    (None, "agr", "summary verse ^3-316 (*upekkhakāya*, the dyads: padā / dhammā m): «उपेक्षा के साथ होने वाली भी» → «वाले भी»",
     r"उपेक्षा के साथ होने वाली भी", "उपेक्षा के साथ होने वाले भी", 1),
    (None, "agr", "the nominative plural of धातु: «अठारह / सत्रह / सात धातु» → «… धातुएँ» (mātikā ^3-2, ^3-40, the summary verses "
     "*viññāṇadhātuyo satta*)", r"(?<![" + L + r"])(सात|सत्रह|अठारह) धातु(?=[ ,])", r"\1 धातुएँ", 6),
    (None, "agr", "summary verses: «विज्ञान के सात धातुएँ» → «विज्ञान की सात धातुएँ» (*viññāṇadhātuyo*)", r"विज्ञान के सात धातुएँ", "विज्ञान की सात धातुएँ", 2),
    ("^3-64 3-65", "agr", "D (step 3): नामरूप and षडायतन are singular (Pāli *nāmarūpaṃ*, *saḷāyatanaṃ*): ^3-64, ^3-65 «… संगृहीत हैं / "
     "असंगृहीत हैं» → «है»", r"(?<![" + L + r"])हैं(?=[।?])", "है", 6),
    # ---- step 6 (review6-hi.md, fix6-brief.md, 2026-12-02): kind fix6
    (None, "fix6", "major ^3-94, ^3-486: *neva dassanena na bhāvanāya pahātabbahetukā* as pi-1's approved title «सत्य-दर्शन से छोड़े जाने "
     "वाले हेतुओं से भी रहित और मानसिक अभ्यास से छोड़े जाने वाले हेतुओं से भी रहित धम्म» (the plain said they have roots)",
     r"न सत्य-दर्शन से, न मानसिक अभ्यास से छोड़े जाने वाले हेतुओं वाले धम्म",
     "सत्य-दर्शन से छोड़े जाने वाले हेतुओं से भी रहित और मानसिक अभ्यास से छोड़े जाने वाले हेतुओं से भी रहित धम्म", 2),
    (None, "fix6", "minor 1: *cittā / no cittā dhammā* as pi-1 «चित्त रूपी (न होने वाले) धम्म» (the summary verses «चित्त न होने वाला» stay)",
     r"(?<![" + L + r"])चित्त (?=धम्म|न होने वाले धम्म)", "चित्त रूपी ", 11),
    (None, "fix6", "minor 2: *sappaccayā* as pi-1 «प्रत्ययों पर निर्भर रहने वाले धम्म» (^3-114)", r"प्रत्ययों पर निर्भर धम्म",
     "प्रत्ययों पर निर्भर रहने वाले धम्म", 1),
    ("^3-5", "fix6", "minor 6: ^3-5 *Sabbāpi dhammasaṅgaṇī* names the book, as pi-1's title: «धम्मसंगणी (धम्मों की गणना)»",
     r"“धम्मों की गणना”", "“धम्मसंगणी (धम्मों की गणना)”", 1),
    (None, "fix6", "minor 7: *anidassanasappaṭighā* as pi-1 «दिखाई न देने वाले, पर टकराव वाले» (the comma)",
     r"दिखाई न देने वाले पर टकराव वाले", "दिखाई न देने वाले, पर टकराव वाले", 6),
]
# raw rules (inside the editorial variant brackets, which apply() masks): (block ids, description, regex, replacement, expected)
RAW = [("3-112", "fix6 minor 8: ^3-112 variant note «विभंग» → «विभङ्ग» (D16 spelling)", r"विभंग", "विभङ्ग", 1)]


def apply(data, log):
    errors = []
    for ch_, kind, desc, rx, rep, exp in FIXES:
        rx_ = re.compile(rx) if isinstance(rx, str) else rx
        n = 0; ids = []
        only = set(ch_[1:].split()) if ch_ and ch_.startswith("^") else None
        for ch, bl, _ in data:
            if ch_ and not only and not ch.startswith(ch_ + "-") and ch != ch_:
                continue
            for b in bl:
                if only and b[0] not in only:
                    continue
                m, restore = mask(b[1])
                m2, k = rx_.subn(rep, m)
                if k:
                    n += k; ids.append(b[0]); b[1] = restore(m2)
        log.append((ch_ or "all", kind, desc, n, exp, ids))
        if exp is not None and n != exp:
            errors.append(f"rework {desc[:60]}: {n} != {exp}")
    for ids_, desc, rx, rep, exp in RAW:
        n = 0; ids = []
        for ch, bl, _ in data:
            for b in bl:
                if b[0] in ids_.split():
                    b[1], k = re.subn(rx, rep, b[1])
                    if k: n += k; ids.append(b[0])
        log.append(("raw", "fix6", desc, n, exp, ids))
        if n != exp:
            errors.append(f"rework raw {desc[:50]}: {n} != {exp}")
    return errors
