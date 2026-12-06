"""pi-3 Marathi back to the plain profile with Marathi pi-1's renderings (pi-2's where pi-1 lacks the term), as changes to
the colleague's pi-3 swap rules (../mr/swap_rules.py) and rework (../mr/rework.py), run by rerun_mr.py --pi1 from the
plain chapters (../backup-mr-text/). Model: ../plain-fix/pi1_rules.py (Hindi pi-3, 2026-12-05) and
../../pi-2-std-terms/plain-fix-mr/pi1_rules_mr.py (copied, not imported). Marathi pi-1 / pi-2 = the approved tracks
3-TRANSFORMATIONS/Translations/mr-Contemporary-Marathi-Abhidhamma/pi-{1,2}-marathi-plain.md; famcmp-raw.tsv, lk_mr.py.
DRAFT (Phase A, 2026-12-06): the verdicts marked «choice» in famcmp.tsv wait for the user's approval.

DROP: the family is not run, so the plain wording stays; for these the plain wording IS pi-1's (pi-2's) rendering:
डोळा / कान / नाक / जीभ / शरीर, आवाज (sadda), बळे (bala), आनंद, खिन्नता, विलाप, निराशा, उत्पत्ती, अंत (pi-1 / pi-2);
पद्धत for *naya* (pi-1 *nayo* पद्धत); the book title «तत्त्वांवरील चर्चा» (the title in use, unchanged; no bracket gloss).
REWRITE: the family runs with pi-1's (pi-2's) form instead of the colleague's.
Kept as the colleague has them: every family pi-1 / pi-2 share with the std termbase (विज्ञान, वेदना, संस्कार, स्मृती,
आयतन, धातू, धम्म, कम्म, चित्त, हेतू, आस्रव, बोध्यंगे, सम्यक प्रधान …) and the D30 method terms (the brief).
"""
import re
import swap_rules as SR
from common import W, E, L

SX = SR.SX
DROP = {
    "Dhātukathā (D31)",
    "cakkhu (organ)", "sota (organ)", "ghāna (organ)", "jivhā (organ)", "kāya (organ)",
    "sadda", "bala", "somanassa", "domanassa", "parideva", "upāyāsa", "samudaya", "nirodha", "maggasacca",
}
# (plain oblique stem, pi-1 direct name) for the sense organs and the mind
SENSE = {"cakkhu": ("डोळ्या", "डोळा"), "sota": ("काना", "कान"), "ghāna": ("नाका", "नाक"), "jivhā": ("जिभे", "जीभ"),
         "kāya": ("शरीरा", "शरीर"), "mano": ("मना", "मन")}
# the 22 faculties as Marathi pi-1 / pi-2 («आनंद-इन्द्रिय», «खिन्नता-इन्द्रिय», «वीर्य-इन्द्रिय» …)
IND_PI1 = {"सुखा": "सुख", "दुःखा": "दुःख", "आनंदा": "आनंद", "खिन्नते": "खिन्नता", "समभावा": "उपेक्षा", "श्रद्धे": "श्रद्धा",
           "उत्साहा": "वीर्य", "सजगते": "स्मृती", "एकाग्रते": "समाधी", "प्रज्ञे": "प्रज्ञा", "स्त्रीत्वा": "स्त्रीत्व",
           "पुरुषत्वा": "पुरुषत्व"}
CHANGED = []


def _new(r, subs):
    n = SR.Fam(r.key, r.pali.pos.pattern + "".join(" MINUS " + x.pattern for x in r.pali.neg), subs)
    n.res = r.res; n.auto = r.auto; n.honly = r.honly; n.expected = r.expected
    return n


def patch(rules):
    out = []
    for r in rules:
        k = r.key
        if k in DROP:
            continue
        if k.endswith("viññāṇa") and k[:-len("viññāṇa")] in SENSE:
            # «डोळ्याच्या चेतने-» → «डोळ्याद्वारे होणाऱ्या विज्ञाना-» (pi-1 «डोळ्याद्वारे होणाऱ्या विज्ञानाचा धातू»)
            po, _ = SENSE[k[:-len("viññāṇa")]]
            r = _new(r, [(W + po + "च्या चेतने" + SX, po + "द्वारे होणाऱ्या विज्ञाना"),
                         (W + po + "ची चेतना" + E, po + "द्वारे होणारे विज्ञान")])
        elif k.endswith("indriya") and k[:-len("indriya")] in SENSE:
            # «डोळ्याची क्षमता» → «डोळा-इन्द्रिय» (pi-1)
            po, pd = SENSE[k[:-len("indriya")]]
            r = _new(r, [(W + po + "ची क्षमता" + E, pd + "-इन्द्रिय"), (W + po + "च्या क्षमते" + SX, pd + "-इन्द्रिया")])
        elif k == "indriya (named)":
            r = _new(r, [(W + "(" + "|".join(IND_PI1) + ")ची क्षमता" + E, lambda m: IND_PI1[m.group(1)] + "-इन्द्रिय"),
                         (W + "(" + "|".join(IND_PI1) + ")च्या क्षमते" + SX, lambda m: IND_PI1[m.group(1)] + "-इन्द्रिया")])
        elif k == "naya (D34)":
            # pi-1 nayo = पद्धत: the headings «पहिली पद्धत» and «ही पद्धत नीट समजलेली आहे» stay; only the nayamātikā title
            # takes pi-1's mātikā «मूळ यादी»
            r = _new(r, [(W + "पद्धतींची यादी", "पद्धतींची मूळ यादी")]); r.expected = None; CHANGED.append(k)
        elif k == "nayamukha (D34)":
            # pi-1 / pi-2 lack nayamukha: the plain «दृष्टिकोन» stays, mātikā = «मूळ यादी» (pi-1)
            r = _new(r, [(W + "दृष्टिकोनांची यादी", "दृष्टिकोनांची मूळ यादी")])
        elif k == "dhammasaṅgaṇī":
            # pi-1's title «धम्मांची गणना», no bracket gloss
            r = _new(r, [("“घटनांची गणना”", "“धम्मांची गणना”")])
        # the bhava compounds as pi-2 ^2-233/234 («कम्माचा भव», «नव्या जन्माचा भव», «इन्द्रियसुखांच्या लोकातील भव»,
        # «नैवसंज्ञानासंज्ञा भव», «एक / चार / पाच समूह असलेला भव»); rūpa / arūpa, saññā, asaññā = the colleague's (= pi-2)
        elif k == "kammabhava":
            r = _new(r, [("कर्माच्या रूपातील अस्तित्व" + SX, "कम्माच्या भव"), ("कर्माच्या रूपातील अस्तित्व" + E, "कम्माचा भव")])
        elif k == "upapattibhava":
            r = _new(r, [("पुनर्जन्माच्या रूपातील अस्तित्व" + SX, "नव्या जन्माच्या भव"),
                         ("पुनर्जन्माच्या रूपातील अस्तित्व" + E, "नव्या जन्माचा भव")])
        elif k == "kāmabhava":
            r = _new(r, [("इंद्रियसुखांच्या लोकातील अस्तित्व", "इन्द्रियसुखांच्या लोकातील भव")])
        elif k == "nevasaññānāsaññābhava":
            # all six blocks (the colleague's row took two; the other four went piecemeal through saññā / bhava)
            r = _new(r, [("ओळखही नसलेल्या आणि ओळखीचा अभावही नसलेल्या अस्तित्व" + SX, "नैवसंज्ञानासंज्ञा भव"),
                         ("ओळखही नसलेले आणि ओळखीचा अभावही नसलेले अस्तित्व" + E, "नैवसंज्ञानासंज्ञा भव")])
            r.expected = None; CHANGED.extend([k, "saññā", "bhava"])
        elif k == "vokāra (review #7)":
            r = _new(r, [(W + "(एक|चार|पाच) समूह असलेले अस्तित्व" + E, r"\1 समूह असलेला भव"),
                         (W + "(एक|चार|पाच) समूह असलेल्या अस्तित्वा" + SX, r"\1 समूह असलेल्या भवा")])
        elif k == "khandha":
            # pi-2's vokāra «एक समूह असलेला भव» (made by the vokāra row above) is not khandha
            r.subs = [(re.compile(rx.pattern + "(?! असलेल(?:ा|्या) भव)"), rep) for rx, rep in r.subs]
        # the chain as pi-2 («विज्ञानाच्या प्रत्ययाने होणारी नाम आणि रूप», «नाम आणि रूप यांच्या प्रत्ययाने होणारी सहा आयतने»,
        # «सहा आयतनांच्या प्रत्ययाने होणारा स्पर्श»); nāmarūpa «नाम आणि रूप», saḷāyatana «सहा आयतने» (pi-1, pi-2)
        elif k == "paccaya (the chain)":
            NEW = {"विज्ञानाच्या प्रत्ययाने होणारे नामरूप": "विज्ञानाच्या प्रत्ययाने होणारी नाम आणि रूप",
                   "विज्ञानाच्या प्रत्ययाने होणाऱ्या नामरूप": "विज्ञानाच्या प्रत्ययाने होणाऱ्या नाम आणि रूप",
                   "नामरूपाच्या प्रत्ययाने होणारे षडायतन": "नाम आणि रूप यांच्या प्रत्ययाने होणारी सहा आयतने",
                   "नामरूपाच्या प्रत्ययाने होणाऱ्या षडायतना": "नाम आणि रूप यांच्या प्रत्ययाने होणाऱ्या सहा आयतनां",
                   "षडायतनाच्या प्रत्ययाने होणारा स्पर्श": "सहा आयतनांच्या प्रत्ययाने होणारा स्पर्श",
                   "षडायतनाच्या प्रत्ययाने होणाऱ्या स्पर्शा": "सहा आयतनांच्या प्रत्ययाने होणाऱ्या स्पर्शा"}
            r.subs = [(rx, NEW.get(rep, rep)) for rx, rep in r.subs]
        elif k == "saḷāyatana":
            r = _new(r, [(W + "सहा इंद्रिय-क्षेत्रे(?=,)", "सहा आयतने")])
        elif k == "nāmarūpa":
            r = _new(r, [("मानसिक बाजू आणि भौतिक रूप", "नाम आणि रूप")])
        elif k == "dhātu":
            # the book title «तत्त्वांवरील चर्चा» (Dhātukathā) is kept as in use: the family leaves it
            r.subs = [(re.compile(rx.pattern + "(?!ं?वरील चर्चा)"), rep) for rx, rep in r.subs]
        out.append(r)
    for r in out:
        if r.key in CHANGED:
            r.expected = None
    return out


REWORK_DROP = (
    "नामरूप and षडायतन are singular",   # pi-1 / pi-2 «नाम आणि रूप», «सहा आयतने» are plural: «… आहेत» stays
)


def patch_rework(rework):
    out = []
    for ch, kind, desc, rx, rep, exp in rework.FIXES:
        if desc.startswith(REWORK_DROP):
            continue
        out.append((ch, kind, desc, rx, rep, exp))
    # the truth names as pi-2 (samudaya- / nirodha- / maggasacca: «उत्पत्तीचे सत्य», «अंताचे सत्य», «मार्गाचे सत्य»)
    out.append((None, "term", "pi-2 2026-12-06: «दुःखाच्या उत्पत्तीच्या / दुःखाच्या अंताच्या / दुःखाच्या अंताकडे नेणाऱ्या "
                "मार्गाच्या सत्या-» → «उत्पत्तीच्या / अंताच्या / मार्गाच्या सत्या-» (the Pāli samudaya- / nirodha- / "
                "maggasacca, as pi-2)",
                r"दुःखाच्या (?:अंताकडे नेणाऱ्या )?(?=(?:उत्पत्ती|अंता|मार्गा)(?:चे|च्या) सत्य)", "", None))
    # pi-1 aṭṭhaṅgika «आठ अंगांचा मार्ग» (the plain pi-3 had अष्टांगिक)
    out.append((None, "term", "pi-1 2026-12-06: «अष्टांगिक मार्ग» → «आठ अंगांचा मार्ग», oblique «आठ अंगांच्या मार्गा-» (pi-1)",
                r"(?<![" + L + r"])अष्टांगिक मार्ग(?=([" + L + r"])?)",
                lambda m: "आठ अंगांच्या मार्ग" if m.group(1) else "आठ अंगांचा मार्ग", None))
    # pi-1's mātikā as approved now (1-matika.md changed 2026-12-03 17:34, after the colleague's titles check): the three
    # «no citta… dhammā» titles have the oblique «चित्ताशी मिसळलेल्या, चित्तातून उद्भवलेल्या व …पैकी नसलेले धम्म»
    out.append(("^3-146", "term", "pi-1 2026-12-06: ^3-146 «चित्ताशी मिसळलेले, चित्तातून उद्भवलेले व …ऱ्यांपैकी नसलेले धम्म» → "
                "«मिसळलेल्या, … उद्भवलेल्या व …» (pi-1's mātikā, titles_check)",
                r"(मिसळलेल|उद्भवलेल)े(?=,? (?:व )?चित्ता)", r"\1्या", None))
    rework.FIXES[:] = out
    # ^3-112 variant note: the book keeps pi-2's Marathi title «“विश्लेषण”» (pi-2 Vibhaṅga); only pi-1's duka label
    rework.RAW[:] = [(ids, desc + " [pi-1/pi-2 2026-12-06: the title «“विश्लेषण”» kept, pi-2's Vibhaṅga]", rx,
                      "“विश्लेषण” ग्रंथाच्या दुहेरी गटांच्या", exp) for ids, desc, rx, rep, exp in rework.RAW]
