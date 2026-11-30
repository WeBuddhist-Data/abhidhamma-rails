"""Step 3, the rework found by reading every changed clause next to its Pāli (gclauses.py, chapter by chapter) and by
the scans (agrscan.py, dhscan2.py): grammar the swap needs that the scripted agreement missed. Each fix is a regex
with an expected count over the whole book (the stage-2 text); apply() stops if a count differs.
Kinds: 'agr' = gender / number agreement.
"""
import re
from common import W, E, L

F_SUBJ = {"दृष्टि", "विचिकित्सा", "निर्लज्जता"}     # the feminine subjects of the kilesa pairs (all others masculine)


def _kilesa(m):
    """«X Y के साथ क्लेश भी है और क्लेशों से जुड़ा/जुड़ी भी»: the participle agrees with the subject X"""
    return m.group(1) + ("जुड़ी" if m.group(2) in F_SUBJ else "जुड़ा")


FIXES = [
    # (chapter or None, kind, description, regex, replacement, expected count)
    ("2-04/2-05", "agr", "kiriya / vipāka dhātu: the relative clause agrees with धातु (f): «जो … के साथ होने वाली है»",
     r"(धातु उत्पन्न होती है, (?:जो क्रिया है, न कुशल, न अकुशल, न ही कम्म-विपाक, )?जो (?:उपेक्षा|प्रसन्नता) के साथ होने )वाला(?= है| और)",
     r"\1वाली", 5),
    ("2-03", "agr", "anaññātaññassāmītindriya: the participles after «जो धम्म» are masculine plural",
     "जो धम्म अब तक जाने नहीं गए हैं, देखी नहीं गई हैं, प्राप्त नहीं की गई हैं, समझी नहीं गई हैं और प्रत्यक्ष अनुभव नहीं की गई हैं",
     "जो धम्म अब तक जाने नहीं गए हैं, देखे नहीं गए हैं, प्राप्त नहीं किए गए हैं, समझे नहीं गए हैं और प्रत्यक्ष अनुभव नहीं किए गए हैं", 1),
    ("2-03", "agr", "aññindriya: the participles after «जो धम्म» are masculine plural",
     "जो धम्म जाने जा चुके हैं, देखी जा चुकी हैं, प्राप्त की जा चुकी हैं, समझी जा चुकी हैं और प्रत्यक्ष अनुभव की जा चुकी हैं",
     "जो धम्म जाने जा चुके हैं, देखे जा चुके हैं, प्राप्त किए जा चुके हैं, समझे जा चुके हैं और प्रत्यक्ष अनुभव किए जा चुके हैं", 1),
    ("4-01", "agr", "atītā dhammā: predicate genitives agree with धम्म (m pl)", "जो धम्म अतीत की, ", "जो धम्म अतीत के, ", 1),
    ("4-01", "agr", "atītā / anāgatā / paccuppannā dhammā: «… के हैं»", r"(?<= )(अतीत|भविष्य|वर्तमान) की हैं और \1 के अंतर्गत",
     r"\1 के हैं और \1 के अंतर्गत", 3),
    ("4-01", "agr", "ajjhattā / bahiddhā dhammā (^1-1050, ^1-1051): the predicate list agrees with धम्म (m pl); dhamma.py had made "
     "«उनकी अपने», «ग्रहण की हुए»; the 2026-11-27 meaning «ग्रहण किए हुए» is kept",
     "के भीतर की, उनकी अपने, उन्हीं से बँधे, हर व्यक्ति की निजी और ग्रहण की हुए हैं",
     "के भीतर के, उनके अपने, उन्हीं से बँधे, हर व्यक्ति के निजी और ग्रहण किए हुए हैं", 2),
    ("4-01", "agr", "maccheraṃ: मात्सर्य is masculine", "इस प्रकार की जो मात्सर्य,", "इस प्रकार का जो मात्सर्य,", 1),
    ("4-01/4-02", "agr", "the nīvaraṇa / gantha / upādāna pairs: the subject (… का नीवरण, … रूपी कायग्रन्थ, … उपादान) is masculine",
     r"(के साथ (?:नीवरण|ग्रन्थ|उपादान) भी है और (?:नीवरणों|ग्रन्थों|उपादान) से )जुड़ी भी", r"\1जुड़ा भी", 34),
    ("4-02", "agr", "the kilesa pairs: the participle agrees with the first kilesa (औद्धत्य, अनपत्राप्य m; दृष्टि, विचिकित्सा, निर्लज्जता f)",
     r"((?<=[,?] )(\S+) \S+ के साथ क्लेश भी है और क्लेशों से )जुड़(?:ी|ा)(?= भी)", None, 72),
    # step-6 corrections (review6-hi.md §2; user "Yes, apply all", 2026-11-30)
    ("4-03", "fix6", "^1-1343 dukkhakkhandhassa: khandha = mass, not aggregate; the approved termbase (khandhassa) gives पुंज",
     "इस पूरे दुःख के स्कन्ध की उत्पत्ति", "इस पूरे दुःख के पुंज की उत्पत्ति", 1),
    ("4-03", "fix6", "^1-1336 āpattikkhandhā: classes of offences; the approved termbase (khandhā) gives श्रेणी",
     r"दोषों के (पाँच|सात) स्कन्ध भी दोष हैं", r"दोषों की \1 श्रेणियाँ भी दोष हैं", 2),
    ("3-01/4-01/4-02", "fix6", "kusalākusalānaṃ dhammānaṃ (avipakkavipākānaṃ) vipākā: the results OF kusala and akusala "
     "dhammas; the backup's «… कर्म के फल रूपी» construction, terms swapped (^1-583, 987, 991, 994, 1022, 1043, 1217)",
     "कुशल और अकुशल विपाक धम्म, जो", "कुशल और अकुशल कम्म के विपाक रूपी धम्म, जो", 7),
    ("2-04/2-05", "fix6", "vipāka jhāna: keep the backup's «… रूपी» so विपाक is not read with पहले (^1-499, 500, 505–553)",
     W + r"विपाक (पहले|पाँचवें) ध्यान", r"विपाक रूपी \1 ध्यान", 35),
    ("2-03", "fix6", "sammākammanta: सम्यक कर्मान्त, not सम्यक कम्म (कर्मान्त is the established term for kammanta, "
     "not the forbidden कर्म); सम्यक as in the other path factors (^1-277, 300, 338)",
     "सम्यक कम्म" + E, "सम्यक कर्मान्त", 5),
    ("5", "agr", "compound subjects (… और …) of «उत्पन्न होता हैं»: plural «उत्पन्न होते हैं» (the practitioner agreement rule "
     "had turned होती हैं into होता हैं)", W + "उत्पन्न होता हैं" + E, "उत्पन्न होते हैं", 3),
]


def apply(data, log):
    """data: chapters as from load(); fixes applied in place on masked blocks; returns errors"""
    from common import mask
    errors = []
    for ch_, kind, desc, rx, rep, exp in FIXES:
        crx = re.compile(rx)
        n = 0; changed = []
        for ch, bl, _ in data:
            for b in bl:
                m, restore = mask(b[1])
                if rep is None:      # the kilesa rule: a function of the subject
                    def f(x):
                        return x.group(1) + ("जुड़ी" if x.group(2) in F_SUBJ else "जुड़ा")
                    m2, k = crx.subn(f, m)
                    k = sum(1 for _ in crx.finditer(m))
                else:
                    m2, k = crx.subn(rep, m)
                if k:
                    n += k; changed.append(b[0])
                    if m2 != m:
                        b[1] = restore(m2)
        log.append((ch_ or "all", kind, desc, n, exp, sorted(set(changed))))
        if n != exp:
            errors.append(f"rework «{desc[:60]}»: {n} != {exp}")
    return errors
