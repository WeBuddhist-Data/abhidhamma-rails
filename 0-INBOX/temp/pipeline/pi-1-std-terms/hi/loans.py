"""Finish brief item 3 (2026-11-30): the remaining Urdu-Persian loans in the Hindi pi-1, replaced with the established
literary word that fits the Pāli of the block (the profile's word-stock rule, tipitaka-practitioner.md).

Each rule: (kind, description, pattern, replacement, Pāli anchor, expected count over the book). The pattern is applied
to the masked block text (variant brackets and IDs untouched), after the rework and before the brackets and
footnotes (finish.py). A block where the pattern matches but whose Pāli lacks the anchor stops the build; so does a
count that differs from the frozen one. apply(data, P, log) changes data in place and returns the errors.
LEFT (common Hindi, no better established word, or a native word): see report.md "Missing items done".
"""
import re
from common import L, mask
from engine import Pali

W = r"(?<![" + L + r"])"
E = r"(?![" + L + r"])"

RULES = [
    # kind, description, pattern, replacement, Pāli anchor, expected
    ("loan", "dovacassatā / sovacassatā family: सलाह (Ar.) → उपदेश (the parāmāsa footnote's «सलाह नहीं» names the everyday sense of परामर्श and stays)", W + "सलाह" + E, "उपदेश", r"vacass", 12),
    ("loan", "mucchā: मदहोशी (Pers.) → मुग्धता (f, as मदहोशी); not मोह…, which is the term for moha, nor मूर्च्छा (fainting)",
     W + "मदहोशी" + E, "मुग्धता", r"mucch", 9),
    ("loan", "odāta: सफ़ेद (Pers.) → श्वेत", W + "सफ़ेद" + E, "श्वेत", r"odāt", 9),
    ("loan", "ghoso ghosakammaṃ (^1-850 has the misprint dhoso): «आवाज़, आवाज़ निकालना» → «घोष, घोष करना» (घोष is the "
     "Pāli word's own Sanskrit form; ध्वनि is sadda)", "आवाज़, आवाज़ निकालना", "घोष, घोष करना", r"[gd]hoso ghosakamm", 3),
    ("loan", "muduka: मुलायम (Ar.) → मृदु", W + "मुलायम" + E, "मृदु", r"muduk", 4),
    ("loan", "sādhukamyatā / paranimmita…: चीज़ों (Pers.) → वस्तुओं (f pl, as चीज़ों)", W + "चीज़ों" + E, "वस्तुओं",
     r"sādhukamyat|paranimmit", 4),
    ("loan", "padahati: «पूरा ज़ोर लगाता है» (Pers.) → «पूरा बल लगाता है»", "पूरा ज़ोर लगाता है", "पूरा बल लगाता है",
     r"padahati", 4),
    ("loan", "maccharāyanā / maccharāyitattaṃ: कंजूसी → मात्सर्य (the term of maccheraṃ, as the line's first word)",
     r"कंजूसी (करना|से भरा होना)", r"मात्सर्य \1", r"maccharāy", 2),
    ("loan", "maccharino: कंजूस → मात्सर्ययुक्त (the term's adjective; मत्सरी would read as 'envious')",
     W + "कंजूस" + E, "मात्सर्ययुक्त", r"maccharin", 1),
    ("loan", "appassutā: «कम सुने-सीखे» (कम, Pers.) → अल्पश्रुत", "कम सुने-सीखे", "अल्पश्रुत", r"appassut", 1),
    ("pair", "bahussutā (^1-1335), the pair of appassutā: «बहुत सुने-सीखे» → बहुश्रुत, so the two stay parallel",
     "बहुत सुने-सीखे", "बहुश्रुत", r"bahussut", 1),
    ("loan", "davāya: मौज (Ar.) → क्रीड़ा (f, as मौज)", W + "मौज के लिए", "क्रीड़ा के लिए", r"davāya", 2),
    ("loan", "moghamaññaṃ: «बाकी सब झूठ» (बाकी, Ar.) → «शेष सब झूठ»", "बाकी सब झूठ", "शेष सब झूठ", r"moghamañ", 10),
    # asubha corpses (^1-263, 1-264): लाश (Pers., f) → शव (m); the adjectives become masculine oblique before «की संज्ञा»
    ("loan", "uddhumātaka: «फूली हुई लाश» → «फूले हुए शव»", "फूली हुई लाश", "फूले हुए शव", r"uddhumātak", 1),
    ("loan", "vinīlaka: «नीली पड़ चुकी लाश» → «नीले पड़ चुके शव»", "नीली पड़ चुकी लाश", "नीले पड़ चुके शव", r"vinīlak", 1),
    ("loan", "vipubbaka: «पीप से भरी लाश» → «पीप से भरे शव»", "पीप से भरी लाश", "पीप से भरे शव", r"vipubbak", 1),
    ("loan", "vicchiddaka: «बीच से कटी लाश» → «बीच से कटे शव»", "बीच से कटी लाश", "बीच से कटे शव", r"vicchiddak", 1),
    ("loan", "vikkhāyitaka: «जानवरों द्वारा नोची गई लाश» (जानवर, Pers.) → «पशुओं द्वारा नोचे गए शव»",
     "जानवरों द्वारा नोची गई लाश", "पशुओं द्वारा नोचे गए शव", r"vikkhāyitak", 1),
    ("loan", "vikkhittaka / hatavikkhittaka: «बिखरी हुई लाश» → «बिखरे हुए शव»", "बिखरी हुई लाश", "बिखरे हुए शव",
     r"vikkhittak", 2),
    ("loan", "lohitaka: «खून से सनी लाश» (खून, Pers.) → «रक्त से सने शव»", "खून से सनी लाश", "रक्त से सने शव",
     r"lohitakasaññ", 1),
    ("loan", "puḷavaka: «कीड़ों से भरी लाश» → «कीड़ों से भरे शव»", "कीड़ों से भरी लाश", "कीड़ों से भरे शव", r"puḷ[au]vak", 1),
    ("loan", "usumaṃ usumagataṃ: गरमी (Pers.) → उष्णता (f, as गरमी)", W + "गरमी" + E, "उष्णता", r"usum", 2),
    ("loan", "ussāho: जोश (Pers.) → उत्साह (m, as जोश)", W + "जोश" + E, "उत्साह", r"ussāh", 16),
    ("loan", "saraṇatā / asaraṇatā: «याद (न) रखना» (याद, Pers.) → «स्मरण (न) रखना»", W + r"याद (न )?रखना", r"स्मरण \1रखना",
     r"saraṇat", 13),
    ("loan", "nibbattā / abhinibbattā: «पैदा हुए» (पैदा, Pers.) → «निष्पन्न हुए»", W + "पैदा हुए", "निष्पन्न हुए", r"nibbatt", 8),
    ("loan", "lahupariṇāmatā: «जल्दी बदल पाना» (Pers. / Ar.) → «शीघ्र परिवर्तित हो पाना»", "जल्दी बदल पाना",
     "शीघ्र परिवर्तित हो पाना", r"lahupariṇām", 7),
    ("loan", "vipariṇatā: «बदल चुके» (Ar.) → «परिवर्तित हो चुके»", W + "बदल चुके", "परिवर्तित हो चुके", r"vipariṇat", 1),
    ("loan", "pucchañjikatā: चापलूसी (Pers.) → चाटुकारिता (f, as चापलूसी)", W + "चापलूसी" + E, "चाटुकारिता",
     r"pu[cñ]c[hi]?[aik]", 3),
    ("loan", "asādu: बेस्वाद (Pers. be-) → स्वादहीन", W + "बेस्वाद" + E, "स्वादहीन", r"asādu", 4),
    ("loan", "bherisaddo: «नगाड़े की ध्वनि» (Ar.) → «भेरी की ध्वनि»", "नगाड़े की ध्वनि", "भेरी की ध्वनि", r"bherisadd", 4),
    ("loan", "paccupalakkhaṇā: «हर पहलू को पहचानना» (Pers.) → «प्रत्येक पक्ष को पहचानना»", "हर पहलू को पहचानना",
     "प्रत्येक पक्ष को पहचानना", r"paccupalakkhaṇ", 22),
    ("loan", "pāṭipuggalikā: «हर व्यक्ति के» (हर, Pers.) → «प्रत्येक व्यक्ति के»", "हर व्यक्ति के", "प्रत्येक व्यक्ति के",
     r"pāṭipuggalik", 2),
    ("loan", "paññāpāsādo: «प्रज्ञा रूपी महल» (Ar.) → «प्रज्ञा रूपी प्रासाद»", "प्रज्ञा रूपी महल", "प्रज्ञा रूपी प्रासाद",
     r"paññāpāsād", 22),
    ("loan", "madhu: शहद (Pers.) → मधु", W + "शहद" + E, "मधु", r"madhu", 3),
    ("loan", "sattānaṃ nigghosasaddo: «प्राणियों का शोर» (Pers.) → «प्राणियों का कोलाहल»", "प्राणियों का शोर",
     "प्राणियों का कोलाहल", r"nigghos", 4),
    ("loan", "sineho sinehagataṃ (water element): नमी (Pers.) → आर्द्रता (f, as नमी)", W + "नमी" + E, "आर्द्रता", r"sineh", 8),
    ("loan", "loṇikaṃ: नमकीन (Pers.) → लवणीय", W + "नमकीन" + E, "लवणीय", r"loṇik", 4),
    ("loan", "sadiso: «मैं बराबर हूँ» (Pers.) → «मैं समान हूँ»", "मैं बराबर हूँ", "मैं समान हूँ", r"sadis", 2),
    ("loan", "chādanaṃ: पर्दा (Pers.) → आच्छादन (m, as पर्दा)", W + "पर्दा" + E, "आच्छादन", r"chādan", 3),
    ("loan", "orimaṃ tīraṃ: «इस पार का किनारा» (Pers.) → «इस पार का तट»", "इस पार का किनारा", "इस पार का तट", r"orimaṃ tīr", 20),
]

LOANS_LEFT = re.compile(W + r"(?:सलाह|मदहोशी|सफ़ेद|आवाज़|मुलायम|चीज़|ज़ोर|कंजूस|मौज|बाकी|लाश|खून|जानवर|गरमी|जोश|याद|पैदा|बदल|"
                        r"जल्दी|चापलूसी|बेस्वाद|नगाड़|पहलू|महल|शहद|शोर|नमी|नमकीन|बराबर|पर्दा|किनारा)")


def apply(data, P, log):
    errors = []
    for kind, desc, rx, rep, anchor, exp in RULES:
        crx, pa = re.compile(rx), Pali(anchor)
        n = 0; ids = []
        for ch, bl, _ in data:
            for b in bl:
                m, restore = mask(b[1])
                m2, k = crx.subn(rep, m)
                if not k:
                    continue
                if pa.count(P[b[0]]) == 0:
                    errors.append(f"loan «{desc[:50]}»: {b[0]} has no Pāli anchor {anchor}")
                n += k; ids.append(b[0]); b[1] = restore(m2)
        log.append(("all", kind, desc, n, exp, ids))
        if n != exp:
            errors.append(f"loan «{desc[:60]}»: {n} != {exp}")
    left = sorted({x.group(0) for _, bl, _ in data for b in bl for x in LOANS_LEFT.finditer(mask(b[1])[0])})
    if left:
        errors.append(f"loans left: {left}")
    return errors
