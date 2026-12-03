"""pi-2 Marathi back to Marathi pi-1's renderings (the Hindi pi-2 way, user 2026-12-02), as changes to the colleague's
swap rules (../mr/swap.py), run by rerun_mr.py from the pre-commit plain chapters (../backup-mr-plain/).
Model: ../plain-fix/pi1_rules.py (Hindi). Marathi pi-1 = the approved track
3-TRANSFORMATIONS/Translations/mr-Contemporary-Marathi-Abhidhamma/pi-1-marathi-plain.md (bd35ac40); famcmp.tsv / pi1.py.

DROP: the family is not run, so the plain wording stays; for these the plain wording IS Marathi pi-1's rendering
(डोळा / कान / नाक / जीभ / शरीर; इन्द्रियसुख (respelled by the colleague's respell rule); उत्पत्ती, अंत (lopa), मुक्ती,
ध्यान-प्राप्ती, सुप्त प्रवृत्ती, अहंकार, अर्हतपद, प्रयासासह, «कष्टमय वाटचालीची, मंद उच्च ज्ञानाची», उच्च ज्ञान, वाटचाल,
प्रयत्न, इच्छा, आनंद, खिन्नता, «वार्धक्य आणि मृत्यू», विलाप, निराशा, «आठ अंगांचा», राग (kodha), «चुकीची मते»
(diṭṭhigata)), or the Hindi verdict kept the plain (vihiṃsā, cuti), or Hindi dropped it and Marathi pi-1 has no use
(fourth truth, nirodhagāminī, chandarāga, sato / satimā, sampajāno).
REWRITE: the family runs with Marathi pi-1's form instead of the colleague's.
Kept as the colleague has them (the Hindi verdict): padhāna प्रधान, sammappadhāna, paṭisambhidā, paṭigha, paccaya, and
every family Marathi pi-1 shares (वेदना, संस्कार, विज्ञान, स्मृती, कुशल, आयतन, धातू …).
"""
import re
import swap as SR
from common import W, E, L

DROP = {
    "cakkhu (organ)", "sota (organ)", "ghāna (organ)", "jivhā (organ)", "kāya (organ)",
    "fourth truth", "samudaya", "nirodhagāminī (other)", "nirodha",
    "vimutti", "samāpatti", "anusaya", "māna", "vihiṃsā", "arahatta", "sasaṅkhārika",
    "paṭipadā formula", "abhiññā", "paṭipadā", "vāyāma", "chandarāga", "chanda", "somanassa", "domanassa",
    "jarāmaraṇa", "parideva", "upāyāsa", "aṭṭhaṅgika", "cuti", "kodha", "diṭṭhigata",
    "sato / satimā", "sampajāno",
}
# (plain oblique stem, pi-1 direct name) for the sense organs and the mind
SENSE = {"cakkhu": ("डोळ्या", "डोळा"), "sota": ("काना", "कान"), "ghāna": ("नाका", "नाक"), "jivhā": ("जिभे", "जीभ"),
         "kāya": ("शरीरा", "शरीर"), "mano": ("मना", "मन")}
CHANGED = []   # families whose count may differ from the colleague's frozen count (expected None, reported)
# agree.py works on one tagged token; a multi-word replacement whose head is the last word would leave the words before it
# out of the PRE chain. So the words before the head are a placeholder glued to the tagged head, put back by restore()
# right after agree.run (a plural head «विज्ञाने» gets the plural participle).
PH = {}


def _ph(words):
    """a one-character placeholder for «words » (the words before the head noun)"""
    for k, v in PH.items():
        if v == words:
            return k
    k = chr(0xE0C0 + len(PH)); PH[k] = words
    return k


def compact(data):
    """the oblique «डोळ्याद्वारे होणाऱ्या विज्ञाना-» as one token too, so that the colleague's subject finder (subjfix: «X-चा
    धातू …») and the rework patterns («(\\S+चा) धातू») see one genitive word; put back by restore()"""
    n = 0
    rx = re.compile("(?<![" + L + "])(" + "|".join(po for po, _ in SENSE.values()) + ")द्वारे होणाऱ्या (?=विज्ञाना)")
    for _, bl, _ in data:
        for b in bl:
            b[1], k = rx.subn(lambda m: _ph(m.group(1) + "द्वारे होणाऱ्या "), b[1]); n += k
    return n


def restore(data):
    n = 0
    for _, bl, _ in data:
        for b in bl:
            if any(k in b[1] for k in PH):
                def put(m):
                    w = PH[m.group(1)]
                    if m.group(2).startswith("विज्ञाने"):
                        w = w.replace("होणारे ", "होणारी ")
                    return w + m.group(2)
                b[1], k = re.subn("([" + "".join(PH) + r"])(\S+)", put, b[1]); n += k
    return n


def _new(r, subs, tagless=False):
    """a family with r's Pāli spec, resolutions, auto and honly, but new substitutions"""
    n = SR.F(r.key, "x", subs, None, res=r.res, auto=r.auto, honly=r.honly)
    n.pali = r.pali; n.expected = r.expected
    return n


def patch(rules):
    out = []
    for r in rules:
        k = r.key
        if r.kind == "family" and k in DROP:
            continue
        if k == "kāma compounds":
            # Marathi pi-1: «इन्द्रियसुखांची इच्छा / आसक्ती / तृष्णा», «इन्द्रियसुखांचा आस्रव», «इन्द्रियसुखांचे उपादान»; the
            # members follow their own pi-1 families (ओघ, योग, संज्ञा, धातू); लोक, विषय, विचार, सुप्त प्रवृत्ती stay (as Hindi)
            NEWF = {"कामरागाचा अनुशय": "इन्द्रियसुखांच्या आसक्तीची सुप्त प्रवृत्ती",
                    "कामच्छन्दा": "इन्द्रियसुखांच्या इच्छे", "कामच्छन्द": "इन्द्रियसुखांची इच्छा",
                    "कामरागा": "इन्द्रियसुखांच्या आसक्ती", "कामराग": "इन्द्रियसुखांची आसक्ती",
                    "कामास्रवा": "इन्द्रियसुखांच्या आस्रवा", "कामास्रव": "इन्द्रियसुखांचा आस्रव",
                    "कामोपादाना": "इन्द्रियसुखांच्या उपादाना", "कामोपादान": "इन्द्रियसुखांचे उपादान",
                    "कामतृष्णे": "इन्द्रियसुखांच्या तृष्णे", "कामतृष्णा": "इन्द्रियसुखांची तृष्णा",
                    "कामगुणां": "इन्द्रियसुखांच्या विषयां", r"\1कामगुण": r"इन्द्रियसुखांचे \1विषय",
                    "कामवितर्का": "इन्द्रियसुखांच्या विचारा", "कामवितर्क": "इन्द्रियसुखांचा विचार",
                    "कामसंज्ञे": "इन्द्रियसुखांच्या संज्ञे", "कामसंज्ञा": "इन्द्रियसुखांची संज्ञा",
                    "कामोघा": "इन्द्रियसुखांच्या ओघा", "कामोघ": "इन्द्रियसुखांचा ओघ",
                    "कामयोगा": "इन्द्रियसुखांच्या योगा", SR.t("nm", "कामयोग"): SR.t("nm", _ph("इन्द्रियसुखांचा ") + "योग"),
                    SR.t("fm", "कामच्छन्द"): "इन्द्रियसुखांची इच्छा", SR.t("fm", "कामराग"): "इन्द्रियसुखांची आसक्ती",
                    SR.t("nm", "कामधातू"): SR.t("nm", _ph("इन्द्रियसुखांचा ") + "धातू")}
            subs = []
            for rx, rep in r.subs:
                if rep == "कामधातू":    # the world (लोक) stays; the element (तत्त्व) is धातू (as Hindi «इन्द्रिय-सुखों का लोक / की धातु»)
                    rep = ("च्या तत्त्वा" in rx.pattern and "इन्द्रियसुखांच्या धातू") or (
                        "लोका" in rx.pattern and "इन्द्रियसुखांच्या लोका") or "इन्द्रियसुखांचा लोक"
                else:
                    assert rep in NEWF, rep
                    rep = NEWF[rep]
                subs.append((rx, rep))
            r.subs = subs; out.append(r); continue
        if k == "kāma":
            # Marathi pi-1 «इन्द्रियसुख» (the plain, respelled)
            r.subs = [(rx, {"कामां": "इन्द्रियसुखां", "कामा": "इन्द्रियसुखा", SR.t("nm", "काम"): "इन्द्रियसुखे", "काम": "इन्द्रियसुख"}[rep])
                      for rx, rep in r.subs]
            out.append(r); continue
        if k.endswith("viññāṇa") and k[:-len("viññāṇa")] in SENSE:
            # «डोळ्याची चेतना» → «डोळ्याद्वारे होणारे विज्ञान» (n), oblique «डोळ्याद्वारे होणाऱ्या विज्ञाना-», as Marathi pi-1
            po, _ = SENSE[k[:-len("viññāṇa")]]
            r = _new(r, [(W + po + "च्या चेतने" + SR.SUFX, po + "द्वारे होणाऱ्या विज्ञाना"),
                         (W + po + "ची चेतना" + SR.DIR, SR.t("fn", _ph(po + "द्वारे होणारे ") + "विज्ञान"))])
        elif k.endswith("indriya") and k[:-len("indriya")] in SENSE and k != "manindriya":
            # «डोळ्याची क्षमता» → «डोळा-इन्द्रिय», as Marathi pi-1 («डोळा-इन्द्रिय, … शरीर-इन्द्रिय»)
            po, pd = SENSE[k[:-len("indriya")]]
            r = _new(r, [(W + po + "च्या (?:क्षमते|इंद्रिया)" + SR.SUFX, pd + "-इन्द्रिया"),
                         (W + po + "ची क्षमता" + SR.DIR, SR.t("fn", pd + "-इन्द्रिय")), (W + po + "चे इंद्रिय" + SR.DIRN, pd + "-इन्द्रिय")])
        elif k == "indriya":
            # somanassa / domanassa stay आनंद / खिन्नता (Marathi pi-1 «आनंद-इन्द्रिय»)
            M = {"श्रद्धे": "श्रद्धा", "उत्साहा": "वीर्य", "सजगते": "स्मृती", "एकाग्रते": "समाधी", "प्रज्ञे": "प्रज्ञा", "आनंदा": "आनंद",
                 "खिन्नते": "खिन्नता", "समभावा": "उपेक्षा", "सुखा": "सुख", "दुःखा": "दुःख", "स्त्रीत्वा": "स्त्रीत्व", "पुरुषत्वा": "पुरुषत्व"}
            subs = []
            for rx, rep in r.subs:
                if "(श्रद्धे|" in rx.pattern and "ची क्षमता" in rx.pattern:
                    rep = lambda m, M=M: SR.t("fn", M[m.group(1)] + "-इन्द्रिय")
                elif "(श्रद्धे|" in rx.pattern:
                    rep = lambda m, M=M: M[m.group(1)] + "-इन्द्रिया"
                subs.append((rx, rep))
            r.subs = subs
        elif k == "iddhipāda":
            rx, _ = r.subs[0]   # chanda stays इच्छा (Marathi pi-1); vīriya, citta as the colleague
            r.subs[0] = (rx, lambda m: {"उत्साह": "वीर्य", "मन": "चित्त"}.get(m.group(1), m.group(1)) + " हा ऋद्धिपाद")
        elif k == "nāmarūpa":
            # Marathi pi-1 «नाम आणि रूप» (plural, as the plain: no gender tag)
            r = _new(r, [("मानसिक बाजू आणि भौतिक रूप यां(?=[" + L + "])", "नाम आणि रूप यां"),
                         ("मानसिक बाजू आणि भौतिक रूपा" + SR.SUFX, "नाम आणि रूपा"), ("मानसिक बाजू आणि भौतिक रूप" + SR.DIR, "नाम आणि रूप")])
        elif k == "saḷāyatana":
            # Marathi pi-1 «सहा आयतने»
            r = _new(r, [("सहा इंद्रिय-क्षेत्रां" + SR.SUFX, "सहा आयतनां"), ("सहा इंद्रिय-क्षेत्रे" + SR.DIR, "सहा आयतने")])
        elif k == "manosañcetanā":
            # Marathi pi-1 «मानसिक चेतनेचा आहार»
            r = _new(r, [("मानसिक इराद्या" + SR.SUFX, "मानसिक चेतने"), ("मानसिक इरादा" + SR.DIR, SR.t("mf", _ph("मानसिक ") + "चेतना"))])
        elif k == "kammavipāka":
            # Marathi pi-1 «कम्माचा विपाक»
            r = _new(r, [("कर्माच्या परिणामां" + SR.SUFX, "कम्माच्या विपाकां"), ("कर्माचे परिणाम", "कम्माचे विपाक"), ("कर्माचा परिणाम", "कम्माचा विपाक")])
        elif k == "vibhavataṇhā / bhavataṇhā":
            # Marathi pi-1 «भवाची तृष्णा, भव नष्ट होण्याची तृष्णा»
            NEWF = {"विभवतृष्णे": "भव नष्ट होण्याच्या तृष्णे", "विभवतृष्णा": "भव नष्ट होण्याची तृष्णा",
                    "भवतृष्णे": "भवाच्या तृष्णे", "भवतृष्णा": "भवाची तृष्णा"}
            r.subs = [(rx, NEWF[rep]) for rx, rep in r.subs]
        elif k == "vibhava":
            # Marathi pi-1 «भव नष्ट होतो ही दृष्टी»
            r = _new(r, [("अस्तित्व नष्ट होते ही दृष्टी", "भव नष्ट होतो ही दृष्टी"), ("अस्तित्व नष्ट होण्या" + SR.SUFX, "भव नष्ट होण्या"),
                         ("अस्तित्व नष्ट होणे", "भव नष्ट होणे")])
        elif k == "upādā rūpa":
            # Marathi pi-1: the absolutive «चार महाभूतांवर आधारलेले रूप»; उपादाय only for the category (upādā rūpa)
            subs = []
            for rx, rep in r.subs:
                if rx.pattern.startswith("चार मूळ भौतिक घटकांवर आधारले"):
                    rep = (lambda m: "चार महाभूतांवर " + m.group(0)[len("चार मूळ भौतिक घटकांवर "):])
                subs.append((rx, rep))
            r.subs = subs; CHANGED.append(k)
        elif k == "macchariya":
            # Marathi pi-1 keeps «कंजुषी करणे» and has no «मात्सर्ययुक्त»: only the noun
            r.subs = [(rx, rep) for rx, rep in r.subs if not rx.pattern.startswith(("कंजुषी करणे", W + "कंजूस" + E))]
            r.expected = None; CHANGED.append(k)
        out.append(r)
    for r in out:
        if r.kind == "agr" and r.key.startswith("respell"):
            r.expected = None; CHANGED.append(r.key)
    return out
