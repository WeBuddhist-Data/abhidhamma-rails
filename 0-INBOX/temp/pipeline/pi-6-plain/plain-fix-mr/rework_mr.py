"""Marathi pi-6 plain (Yamaka), rework after the families (rules_mr.py) and before …पे०… (pe.py): the spelling of pi-1 and the
items the families do not reach. FIXES: (scope "^id id…" or "", kind, desc, regex, replacement, expected). Text in brackets
is masked. Copied from ../../pi-5-plain/plain-fix-mr/rework_mr.py (copied, not imported); the pi-5 items dropped."""
import re, os, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from common import mask

L = "ऀ-ॣॱ-ॿ"
FIXES = [
    ("", "spelling (pi-1)", "इंद्रिय -> इन्द्रिय (pi-1's spelling, also in इंद्रियसुख)", r"इंद्रिय", "इन्द्रिय", 3425),
    # agreement items mgswap.py does not reach (read in agrscan_mr.py and by hand)
    ("", "agreement (nāma n, was मानसिक घटना f)", "«(नसलेले / असलेले) नाम … असलेली(ही) (आहे / नाही)» -> «असलेले(ही)» (nāmaṃ, sg)",
     r"((?:नसलेले|असलेले) नाम|\. नाम) ([^.?]*?)असलेली(ही)? (आहे|नाही)", r"\1 \2असलेले\3 \4", 6),
    ("", "agreement (puthujjana m, was सामान्य व्यक्ती f)", "«पृथग्जन … युक्त / मुक्त असते / नसते» -> «असतो / नसतो» past «आणि» (mgswap stops there; count = sentences)",
     r"पृथग्जन[^.?]*?(?:युक्त|मुक्त) [अन]सते(?![%s])[^.?]*" % L, lambda m: re.sub(r"(युक्त|मुक्त) (अ|न)सते(?![%s])" % L, r"\1 \2सतो", m.group()), 29),
    ("", "agreement (dhātu m, was तत्त्व n)", "«जो धातू नाहीत» -> «जे धातू नाहीत» (pl; mgswap read the plain «जे» as n sg)",
     r"जो धातू नाहीत", "जे धातू नाहीत", 29),
    ("", "agreement (dhātu m, was तत्त्व n)", "«… वगळून उरलेला हे … नाहीत» -> «उरलेले» (avasesā, pl)", r"वगळून उरलेला हे", "वगळून उरलेले हे", 11),
    # mūlayamaka: «जे काही धम्म …, त्या सर्व … असलेल्या आहेत» (the subject is धम्म, was घटना f; past the comma, so mgswap
    # does not reach it; as the Hindi «वाली हैं» -> «वाले हैं»)
    ("", "agreement (dhamma f->m)", "mūlayamaka: «, त्या सर्व» -> «, ते सर्व» (sabbe te, the subject धम्म)", r", त्या सर्व(?![%s])" % L, ", ते सर्व", 99),
    ("", "agreement (dhamma f->m)", "mūlayamaka: «… मूळ असलेल्या आहेत / नाहीत» -> «असलेले»", r"मूळ असलेल्या (आहेत|नाहीत)(?![%s])" % L, r"मूळ असलेले \1", 40),
    ("", "agreement (indriya n, was क्षमता f)", "«इन्द्रिय(ही) प्रत्यक्ष अनुभवली» -> «अनुभवले» (sacchikataṃ)",
     r"(इन्द्रिय(?:ही)? प्रत्यक्ष अनुभव)ली(?![%s])" % L, r"\1ले", 64),
    ("", "plural (indriya n pl, pi-1 / pi-2 «इन्द्रिये»)", "bare «इन्द्रिय(ही) नाहीत / आहेत» -> «इन्द्रिये(ही)» (not the lokuttara «…चे इन्द्रिय», sg)",
     r"(?<![%s\-])(?<!चे )इन्द्रिय(ही)?(?= (?:नाहीत|आहेत)(?![%s]))" % (L, L), r"इन्द्रिये\1", 403),
    ("", "plural (indriya n pl)", "«उरलेली / बावीस इन्द्रिय» -> «इन्द्रिये»", r"(उरलेली|बावीस) इन्द्रिय(?![%s\-])" % L, r"\1 इन्द्रिये", 170),
    ("", "agreement (dhātu m pl)", "«… वगळून उरलेले ही … नाही» -> «उरलेले हे» (avasesā, m pl)", r"वगळून उरलेले ही(?![%s])" % L, "वगळून उरलेले हे", 1),
    ("", "agreement (saṅkhāra / dhamma / dhātu m pl)", "«उरलेले संस्कार / धम्म / धातू ह्या / ही …» -> «हे» (also past a masked note)",
     r"(उरलेले (?:संस्कार|धम्म|धातू))( [\ue000-\uf8ff]+)? (?:ह्या|ही)(?![%s])" % L, r"\1\2 हे", 19),
    ("", "agreement (saṅkhāra m pl)", "«उरलेल्या ह्या संस्कार» -> «उरलेले हे संस्कार»", r"उरलेल्या ह्या संस्कार(?![%s])" % L, "उरलेले हे संस्कार", 5),
    ("", "agreement (upekkhā f)", "«उरलेला हा उपेक्षा» -> «उरलेली ही उपेक्षा»", r"उरलेला हा उपेक्षा(?![%s])" % L, "उरलेली ही उपेक्षा", 4),
    ("", "agreement (saṅkhāra m)", "«X ही …ला घडवणारा संस्कार आहे» -> «हा» (the copula pronoun agrees with the predicate, as the plain's «ही … रचना»)",
     r"(?<![%s])ही (?=(?:शरीरा|वाणी|चित्ता)ला घडवणारा संस्कार)" % L, "हा ", 5),
    ("", "agreement (dhamma m pl)", "«चित्ताशी जोडलेल्या सर्वच धम्म» -> «जोडलेले»", r"जोडलेल्या (सर्वच धम्म)(?![%s])" % L, r"जोडलेले \1", 1),
    ("", "agreement (upekkhā f, was समभाव m)", "«ज्या / त्या उपेक्षा नाही» -> «जी / ती उपेक्षा नाही» (sg; the plain «जे / ते» read as pl)",
     r"(?<![%s])(ज्या|त्या) उपेक्षा नाही(?![%s])" % (L, L), lambda m: {"ज्या": "जी", "त्या": "ती"}[m.group(1)] + " उपेक्षा नाही", 12),
    ("", "agreement (phoṭṭhabba n, was स्पर्श m)", "«जी / ती स्प्रष्टव्य नाही» -> «जे / ते स्प्रष्टव्य नाही» (sg)",
     r"(?<![%s])(जी|ती) स्प्रष्टव्य नाही(?![%s])" % (L, L), lambda m: {"जी": "जे", "ती": "ते"}[m.group(1)] + " स्प्रष्टव्य नाही", 5),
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
