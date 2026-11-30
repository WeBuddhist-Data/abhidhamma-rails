"""Corrections after review-terms.md and the audience profile (tipitaka-practitioner.md), run by build_std.py on the
draft termbases after the term rules (2026-11-30). Three kinds, applied in this order to every entry:

  FIX    (language, key) -> [(old, new)]: exact edits of one entry line (rendering or gloss); each must apply.
  KEYRX  (language, Pāli pattern on the key, [(regex, repl)]): edits of the renderings of entries whose key matches.
  GLOBAL language -> [(regex, repl)]: edits of every rendering (spelling, धम्म / कम्म, word stock).

Glosses (the English before ': ') are touched only by FIX. Every rule logs how many entries it changed.
"""
import re

L = r"ऀ-ॣॱ-ॿ"
W = r"(?<![" + L + r"])"
E = r"(?![" + L + r"])"
NUK = "़"
GALAT = "(?:ग" + NUK + "लत|ग़लत)"   # ग़लत, decomposed or precomposed

# ---------------------------------------------------------------- exact edits of single entries
FIX = {
    # dhamma: every sense धम्म (profile); the title keeps its Hindi meaning, now with धम्म
    ("hi", "Dhammasaṅgaṇī"): [(": परिघटनाओं की गणना}", ": धम्मों की गणना}")],
    ("mr", "Dhammasaṅgaṇī"): [(": घटनांची गणना}", ": धम्मांची गणना}")],
    ("hi", "Dhamma"): [("dhammārammaṇa): मन का विषय;", "dhammārammaṇa): धम्म;"), ("Dhammasaṅgaṇī: परिघटना;", "Dhammasaṅgaṇī: धम्म;"),
                       ("dhammapaṭisanthāra: शिक्षा}", "dhammapaṭisanthāra: धम्म}")],
    ("mr", "Dhamma"): [("dhammārammaṇa): मनाचे विषय;", "dhammārammaṇa): धम्म;"), ("Dhammasaṅgaṇī: घटना;", "Dhammasaṅgaṇī: धम्म;"),
                       ("dhammapaṭisanthāra: शिकवण}", "dhammapaṭisanthāra: धम्म}")],
    ("hi", "dhammāyatanaṃ"): [(": मन के विषयों का आयतन}", ": धम्मों का आयतन}")],
    ("hi", "dhammāyatana"): [(": मन के विषयों का आयतन}", ": धम्मों का आयतन}")],
    ("hi", "dhammadhātu"): [(": मन के विषयों की धातु}", ": धम्मों की धातु}")],
    ("hi", "dhammārammaṇaṃ"): [(": मन का विषय}", ": धम्म-आलम्बन वाला}")],
    ("hi", "dhammārammaṇā"): [(": मन का विषय}", ": धम्म-आलम्बन वाला}")],
    ("hi", "dhammaṃ"): [(": मन का विषय}", ": धम्म}")],
    ("hi", "dhammassa"): [(": शिक्षा}", ": धम्म}")],
    ("hi", "dhamme"): [("the training' (locative): शिक्षा;", "the training' (locative): धम्म;")],
    ("hi", "Ito"): [(": इस शिक्षा}", ": इस धम्म}")],
    ("hi", "Sahadhammike"): [(": शिक्षा के अनुसार}", ": धम्म के अनुसार}")],
    ("mr", "dhammāyatanaṃ"): [(": मनाच्या विषयांचे आयतन}", ": धम्मांचे आयतन}")],
    ("mr", "dhammāyatana"): [(": मनाच्या विषयांचे आयतन}", ": धम्मांचे आयतन}")],
    ("mr", "dhammadhātu"): [(": मनाच्या विषयांचा धातू}", ": धम्मांचा धातू}")],
    ("mr", "dhammārammaṇaṃ"): [(": मनाच्या विषयांना विषय करणारा}", ": धम्मांना आलम्बन करणारा}")],
    ("mr", "dhammārammaṇā"): [(": मनाच्या विषयांना विषय करणारा}", ": धम्मांना आलम्बन करणारा}")],
    ("mr", "dhammassa"): [("(genitive sg.): शिकवण;", "(genitive sg.): धम्म;")],
    ("mr", "dhamme"): [("the training' (locative): शिकवण;", "the training' (locative): धम्म;")],
    ("mr", "Ito"): [(": या शिकवणीबाहेरील}", ": या धम्माबाहेरील}")],
    ("mr", "Sahadhammike"): [(": शिकवणीला धरून}", ": धम्माला धरून}")],
    # cetaso = of the citta (review #33)
    ("hi", "cetaso"): [(": मन}", ": चित्त}")],
    ("mr", "cetaso"): [(": मन}", ": चित्त}")],
    # the formless spheres (D13, profile)
    ("hi", "viññāṇañca"): [(": अनंत विज्ञान}", ": विज्ञानानन्त्य}")],
    ("hi", "viññāṇañcāyatanaṃ"): [(": अनंत विज्ञान का आयतन}", ": विज्ञानानन्त्यायतन}")],
    ("hi", "ākiñcañña"): [(": कुछ भी न होना}", ": आकिंचन्य}")],
    ("mr", "viññāṇañca"): [(": विज्ञान}", ": विज्ञानानन्त्य}")],
    ("mr", "viññāṇañcāyatanaṃ"): [(": अनंत विज्ञानाचे आयतन}", ": विज्ञानानन्त्यायतन}")],
    ("mr", "ākiñcañña"): [(": काहीही नसणे}", ": आकिंचन्य}")],
    # paccavekkhaṇā (review #34, with the established term)
    ("hi", "paccavekkhanā"): [(": पुनः विचार करना}", ": प्रत्यवेक्षण करना}")],
    ("hi", "paccavekkhaṇā"): [(": पुनः विचार करना}", ": प्रत्यवेक्षण करना}")],
    ("mr", "paccavekkhanā"): [(": पुन्हा तपासून पाहणे}", ": प्रत्यवेक्षण करणे}")],
    ("mr", "paccavekkhaṇā"): [(": पुन्हा तपासून पाहणे}", ": प्रत्यवेक्षण करणे}")],
    # word stock: इरादा, हेतुपूर्वक (profile)
    ("hi", "sañcetanā"): [(": इरादा करना}", ": संचेतना}")],
    ("hi", "cetayitattaṃ"): [(": इरादा कर चुका होना}", ": चेतनायुक्त होना}")],
    ("mr", "sañcetanā"): [(": हेतुपूर्वक ठरवणे}", ": संचेतना}")],
    ("mr", "cetayitattaṃ"): [(": ठरवलेली स्थिती}", ": चेतनायुक्त स्थिती}")],
    # sammā / micchā (profile word stock); honorific title line
    ("hi", "sammā"): [(": सही;", ": सम्यक;"), ("(title line): पूर्ण रूप से}", "(title line): सम्यक्}")],
    ("mr", "sammā"): [(": योग्य;", ": सम्यक;"), ("(title line): पूर्णपणे}", "(title line): सम्यक्}")],
    ("hi", "sammāsambuddhassa"): [(": पूर्ण रूप से जागृत बुद्ध}", ": सम्यक्सम्बुद्ध}")],
    ("mr", "sammāsambuddhassa"): [(": पूर्णपणे जागृत बुद्ध}", ": सम्यक्सम्बुद्ध}")],
    ("hi", "sammatta"): [(": सही दिशा}", ": सम्यक्त्व}")],
    ("hi", "dhammā sammattaniyatā"): [(": सही दिशा में निश्चित धर्म}", ": सम्यक्त्व में निश्चित धर्म}")],
    ("hi", "micchatta"): [(": ग़लत दिशा}", ": मिथ्यात्व}")],
    ("hi", "dhammā micchattaniyatā"): [(": ग़लत दिशा में निश्चित धर्म}", ": मिथ्यात्व में निश्चित धर्म}")],
    ("hi", "micchattaṃ"): [(": ग़लतपन}", ": मिथ्यात्व}")],
    ("hi", "micchāpatho"): [(": ग़लत रास्ता}", ": मिथ्या मार्ग}")],
    ("mr", "sammatta"): [(": योग्य दिशेने}", ": सम्यक्त्व}")],
    ("mr", "dhammā sammattaniyatā"): [(": योग्य दिशेने निश्चित झालेले धर्म}", ": सम्यक्त्वात निश्चित झालेले धर्म}")],
    ("mr", "micchatta"): [(": चुकीच्या दिशेने}", ": मिथ्यात्व}")],
    ("mr", "dhammā micchattaniyatā"): [(": चुकीच्या दिशेने निश्चित झालेले धर्म}", ": मिथ्यात्वात निश्चित झालेले धर्म}")],
    ("mr", "micchattaṃ"): [(": विपरीतता}", ": मिथ्यात्व}")],
    ("mr", "micchā"): [(": चुकीचा}", ": मिथ्या}")],
    ("mr", "micchāsamādhi"): [(": चुकीची समाधी}", ": मिथ्या समाधी}")],
    ("mr", "micchāvāyāmo"): [(": चुकीचा प्रयत्न}", ": मिथ्या प्रयत्न}")],
    ("mr", "micchāsaṅkappo"): [(": चुकीचा संकल्प}", ": मिथ्या संकल्प}")],
    ("mr", "micchāpatho"): [(": चुकीची वाट}", ": मिथ्या मार्ग}")],
    ("mr", "micchādiṭṭhi"): [(": चुकीची दृष्टी}", ": मिथ्या दृष्टी}")],
    ("mr", "samaye micchāājīvā ārati"): [("चुकीच्या उपजीविकेपासून", "मिथ्या उपजीविकेपासून")],
    ("mr", "diṭṭhigata"): [(": चुकीचे मत}", ": मिथ्या दृष्टी}")],
    ("mr", "diṭṭhigatavippayuttaṃ"): [(": चुकीच्या मतापासून वेगळा}", ": मिथ्या दृष्टीपासून वेगळा}")],
    ("mr", "diṭṭhigatavippayuttā"): [(": चुकीच्या मतापासून वेगळा}", ": मिथ्या दृष्टीपासून वेगळा}")],
    ("mr", "diṭṭhigatavippayutta"): [(": चुकीच्या मतापासून वेगळा}", ": मिथ्या दृष्टीपासून वेगळा}")],
    # bhava is m in Marathi now (agreement), and कायम is a loan
    ("mr", "vuccati bhavadiṭṭhi"): [(": भव कायम राहते ही दृष्टी म्हणतात}", ": भव टिकून राहतो ही दृष्टी म्हणतात}")],
    ("mr", "vuccati vibhavadiṭṭhi"): [(": भव नष्ट होते ही दृष्टी म्हणतात}", ": भव नष्ट होतो ही दृष्टी म्हणतात}")],
    # kiriyāhetuka: a-hetuka = rootless (review #8); Hindi धातु f (review #11)
    ("mr", "kiriyāhetukamanoviññāṇa"): [(": क्रिया हेतू असलेले मनाद्वारे होणारे विज्ञान}", ": हेतू नसलेले क्रिया मनाद्वारे होणारे विज्ञान}")],
    ("mr", "kiriyāhetukamanoviññāṇadhātu"): [(": क्रिया हेतू असलेले मनाद्वारे होणाऱ्या विज्ञानाचा धातू}",
                                            ": हेतू नसलेला क्रिया मनाद्वारे होणाऱ्या विज्ञानाचा धातू}")],
    ("hi", "kiriyāhetukamanoviññāṇadhātu"): [("विज्ञान का … धातु}", "विज्ञान की … धातु}")],
    # the Marathi Kusalavipāka headings (ungrammatical «कुशल कर्माच्या विपाक»), as the Hindi
    ("mr", "Kusalavipāka"): [(": कुशल कर्माच्या विपाक}", ": कुशल विपाक}")],
    ("mr", "Kusalavipākāni"): [(": कुशल कर्माच्या विपाक}", ": कुशल विपाक}")],
    ("mr", "Kusalavipākā"): [(": कुशल कर्माच्या विपाक}", ": कुशल विपाक}")],
    # sīla: the 'rules' sense of sīlena suddhi keeps नियम (review #6)
    ("hi", "sīla"): [("rules and observances, in sīlabbata and sīlena suddhi (compound member): शील}",
                      "rules and observances, in sīlena suddhi, vatena suddhi, sīlabbatena suddhi (the compound sīlabbata is "
                      "शीलव्रत) (compound member): नियम}")],
    ("mr", "sīla"): [("{precepts and rites, in sīlabbata 'adherence to rites and rituals' (compound member): शील;",
                      "{rules and observances, in sīlena suddhi, vatena suddhi, sīlabbatena suddhi (the compound sīlabbata is "
                      "शीलव्रत) (compound member): नियम;")],
    # Marathi entries that still contradict the Hindi fixes (review #30, #31)
    ("mr", "siyā"): [(": कधी}", ": काही बाबतींत}")],
    ("mr", "bahiddhā"): [("external, belonging to others, in 'ajjhattaṃ vā bahiddhā vā' and the internal and external triad "
                          "(adverb): इतरांमधील}",
                          "external, belonging to others, in the internal and external triad (adverb): इतरांमधील; external, in "
                          "'ajjhattaṃ vā bahiddhā vā' of the four elements ^1-967–970 (aṭṭhakathā bāhiraṃ) (adverb): बाहेर}")],
    ("hi", "bahiddhā"): [("; in 'ajjhattaṃ vā bahiddhā vā' of the four elements ^1-967–970 the sense is 'external' "
                          "(aṭṭhakathā: bāhiraṃ), rendered बाहर}",
                          "; external, in 'ajjhattaṃ vā bahiddhā vā' of the four elements ^1-967–970 (aṭṭhakathā bāhiraṃ) "
                          "(adverb): बाहर}")],
    ("mr", "upādiṇṇaṃ"): [("(neuter sg. participle): कर्मामुळे निर्माण झालेला}",
                           "(neuter sg. participle): कर्मामुळे निर्माण झालेला; taken up, grasped, kamma-born or not, in the element "
                           "definitions ^1-967–970 (aṭṭhakathā) (neuter sg. participle): ग्रहण केलेला}")],
    ("mr", "upādiṇṇā"): [("(nominative pl. participle): कर्मामुळे निर्माण झालेला}",
                          "(nominative pl. participle): कर्मामुळे निर्माण झालेला; taken up, grasped as one's own, kamma-born or "
                          "not, in ^1-1050/1-1051 (aṭṭhakathā) (nominative pl. participle): ग्रहण केलेला}")],
    ("mr", "sakkāya"): [("{the existing body, the personality taken as a lasting self (compound member):",
                         "{the existing personality, the five groups regarded in terms of a self (compound member):")],
    ("mr", "sakkāyadiṭṭhi"): [("{personality view, the wrong view of a lasting self (nominative sg.):",
                               "{personality view, regarding the five groups in terms of a self in four ways (nominative sg.):")],
    ("mr", "rāgasaṃyojanaṃ"): [(": आसक्ती}", ": आसक्तीचे संयोजन}")],
    ("mr", "kammassa katattā"): [(": कर्म करणे}", ": कर्म केल्यामुळे}")],   # as the Hindi «… किए जाने के कारण» (fixes-log)
    # Marathi parāmāsa leftovers (plain wording the term rule missed)
    ("mr", "parāmāsasaṃyojanaṃ"): [(": चिकटून राहण्याचे संयोजन}", ": परामर्शाचे संयोजन}")],
    ("mr", "parāmāso kāyagantho"): [(": चिकटून राहण्याचा कायग्रंथ}", ": परामर्शाचा कायग्रंथ}")],
}

# ---------------------------------------------------------------- renderings of entries whose key matches
KEYRX = [
    # passaddhi (D15, recount)
    ("hi", r"passaddh", [(W + "प्रशांति" + E, "प्रश्रब्धि")]),
    ("mr", r"passaddh", [(W + "प्रशांती" + E, "प्रश्रब्धी")]),
    # kusalatā / kosalla (review #7, with the Hindi form of the Marathi कौशल्य); कौशल is m
    ("hi", r"kusalatā|kosall", [(W + "कुशलता" + E, "कौशल")]),
    # Hindi धातु is feminine (review #11): the adjective before it
    ("hi", r"dhātu", [("के साथ होने वाला (?=(?:… )?(?:मन से होने वाले विज्ञान की )?धातु)", "के साथ होने वाली ")]),
    # Marathi धातू is masculine (review #11)
    ("mr", r"dhātu", [("सह असलेले (?=(?:मनाद्वारे होणाऱ्या विज्ञानाचा )?धातू)", "सह असलेला ")]),
    # Marathi participles before धम्म (m pl) left feminine / oblique by the draft
    ("mr", r"dhamm", [("झालेल्या(?= (?:व|पण) .*धर्म$)", "झालेले")]),
]

# ---------------------------------------------------------------- every rendering
_RESPELL = [("स्कंध", "स्कन्ध"), ("आलंबन", "आलम्बन"), ("इंद्रिय", "इन्द्रिय"), ("ेंद्रिय", "ेन्द्रिय"), ("संप्रजन्य", "सम्प्रजन्य"),
            ("संबोध्यंग", "सम्बोध्यंग")]
COMMON = [(a, b) for a, b in _RESPELL] + [
    ("जीवन-इन्द्रिय", "जीवितेन्द्रिय"),                         # review #23 (after the respelling)
    (W + "धर्म", "धम्म"),                                        # profile: धम्म in every sense
    (W + "कर्म", "कम्म"),                                        # profile: कम्म (also «कम्म से उत्पन्न», कम्म-विपाक)
    ("शीलव्रत-उपादान", "शीलव्रतोपादान"),                         # review #32: neither compound hyphenated
]
GLOBAL = {
    "hi": COMMON + [(GALAT, "मिथ्या")],                         # profile word stock: ग़लत → मिथ्या
    "mr": COMMON + [(W + "ग्रंथ", "ग्रन्थ"), (W + "कायग्रंथ", "कायग्रन्थ")],
}

FIX_RX = {k: v for k, v in FIX.items()}
KEYRX_C = [(lang, re.compile(p), [(re.compile(a), b) for a, b in subs]) for lang, p, subs in KEYRX]
GLOBAL_C = {lang: [(re.compile(a), b) for a, b in subs] for lang, subs in GLOBAL.items()}


def apply(lang, key, line, split_senses, join_senses, LINE, log):
    """one entry line -> corrected line"""
    for a, b in FIX.get((lang, key), []):
        assert a in line, (lang, key, a)
        line = line.replace(a, b, 1); log["FIX " + key] += 1
    body = LINE.match(line.rstrip("\n")).group(2)
    senses = []
    for g, h in split_senses(body):
        if h is not None:
            for lg, kp, subs in KEYRX_C:
                if lg == lang and kp.search(key.lower()):
                    before = h
                    for rx, rep in subs:
                        h = rx.sub(rep, h)
                    if h != before:
                        log["KEYRX " + kp.pattern] += 1
            for rx, rep in GLOBAL_C[lang]:
                h2 = rx.sub(rep, h)
                if h2 != h:
                    log["GLOBAL " + rx.pattern[-12:]] += 1
                h = h2
        senses.append((g, h))
    return join_senses(key, senses)
