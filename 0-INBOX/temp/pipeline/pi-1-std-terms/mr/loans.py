"""Finish brief item 3 (2026-11-30): the remaining Urdu-Persian loans in the Marathi pi-1, replaced with the established
literary word that fits the Pāli of the block (the profile's word-stock rule, tipitaka-practitioner.md); where the
Hindi has a tatsama for the same Pāli word, the Marathi takes the same one (one term list: ध्वनी, उपदेश, उत्साह, शक्ती,
अहित, शेष, समान, चाटुकारिता, भेरी, मात्सर्य, अल्पश्रुत).

Each rule: (kind, description, pattern, replacement, Pāli anchor, expected count over the book), applied to the masked
block text after the rework and before the brackets and footnotes (finish.py). A block where the pattern matches but
whose Pāli lacks the anchor stops the build; so does a count that differs from the frozen one.
LEFT (common Marathi, no better established word, or a native word): see report.md "Missing items done".
"""
import re
from common import L, mask
from engine import Pali

W = r"(?<![" + L + r"])"
E = r"(?![" + L + r"])"

RULES = [
    # kind, description, pattern, replacement, Pāli anchor, expected
    ("loan", "paṇavasaddo: «डफाचा» (Ar.) → «ढोलकीचा»", W + "डफाचा" + E, "ढोलकीचा", r"paṇava", 4),
    ("loan", "bherisaddo: «नगाऱ्याचा» (Ar.) → «भेरीचा» (as the Hindi)", W + "नगाऱ्याचा" + E, "भेरीचा", r"bherisadd", 4),
    ("loan", "sadda: आवाज (Pers., m) → ध्वनी (m), the Hindi ध्वनि; oblique «आवाजा-» → «ध्वनी-»",
     W + "आवाजा(?=[" + L + "])", "ध्वनी", r"sadd(?!h)", 92),
    ("loan", "sadda: आवाज (direct) → ध्वनी", W + "आवाज" + E, "ध्वनी", r"sadd(?!h)", 74),
    ("loan", "dovacassatā / sovacassatā family: सल्ला (Ar.) → उपदेश (m, as सल्ला)", W + "सल्ला" + E, "उपदेश", r"vacass", 12),
    ("loan", "maccheraṃ maccharāyanā maccharāyitattaṃ (^1-1127): कंजुषी → मात्सर्य (n): «अशा प्रकारची जी कंजुषी, कंजुषी करणे, "
     "कंजुषी केलेली स्थिती» → «अशा प्रकारचे जे मात्सर्य, मात्सर्य करणे, मात्सर्य केलेली स्थिती» (the Hindi «इस प्रकार का जो मात्सर्य»)",
     "अशा प्रकारची जी कंजुषी, कंजुषी करणे, कंजुषी केलेली स्थिती", "अशा प्रकारचे जे मात्सर्य, मात्सर्य करणे, मात्सर्य केलेली स्थिती",
     r"maccharāy", 1),
    ("loan", "maccharino: कंजूस → मात्सर्ययुक्त (मत्सरी would be issā, मत्सर in Marathi)", W + "कंजूस" + E, "मात्सर्ययुक्त",
     r"maccharin", 1),
    ("loan", "appassutā: «कमी शिकलेल्या» (कमी, Pers.) → अल्पश्रुत", "कमी शिकलेल्या", "अल्पश्रुत", r"appassut", 1),
    ("pair", "bahussutā (^1-1335), the pair of appassutā: «खूप शिकलेल्या» → बहुश्रुत, so the two stay parallel",
     "खूप शिकलेल्या", "बहुश्रुत", r"bahussut", 1),
    ("loan", "bhavadiṭṭhi (^1-M2-111, 1-1320): «भव कायम राहतो» (Ar.) → «भव टिकून राहतो»", "भव कायम राहतो", "भव टिकून राहतो",
     r"bhavadiṭṭh", 3),
    ("loan", "anikkhittadhuratā / dhurasampaggāho: जबाबदारी (Ar., f) → धुरा (f)", W + "जबाबदारी" + E, "धुरा", r"dhur", 33),
    ("loan", "khippābhiññā: «जलद उच्च ज्ञानाची» (Pers.) → «शीघ्र उच्च ज्ञानाची»", W + "जलद उच्च ज्ञानाची", "शीघ्र उच्च ज्ञानाची",
     r"khipp", 104),
    ("loan", "thāmo: ताकद (Ar., f) → शक्ती (f, the Hindi शक्ति)", W + "ताकद" + E, "शक्ती", r"thām", 16),
    ("loan", "ussāho: हुरूप → उत्साह (m, as हुरूप; the Hindi उत्साह)", W + "हुरूप" + E, "उत्साह", r"ussāh", 16),
    ("loan", "etasmiṃ antare: «या दरम्यान» (Pers.) → «या अंतरात»", "या दरम्यान", "या अंतरात", r"antare", 3),
    ("loan", "anatthaṃ: नुकसान (Ar., n) → अहित (n, the Hindi अहित)", W + "नुकसान" + E, "अहित", r"anatth", 30),
    ("loan", "moghamaññaṃ: «बाकी सर्व खोटे» (बाकी, Ar.) → «शेष सर्व खोटे»", "बाकी सर्व खोटे", "शेष सर्व खोटे", r"moghamañ", 10),
    ("loan", "lahupariṇāmatā: «हलकेपणाने बदलणे» (बदल, Ar.) → «हलकेपणाने परिवर्तित होणे»", "हलकेपणाने बदलणे",
     "हलकेपणाने परिवर्तित होणे", r"lahupariṇām", 7),
    ("loan", "vipariṇatā: «बदलून गेलेले» → «परिवर्तित झालेले»", "बदलून गेलेले", "परिवर्तित झालेले", r"vipariṇat", 1),
    ("loan", "sadiso: «बरोबरीचा आहे» (Pers.) → «समान आहे»", "बरोबरीचा आहे", "समान आहे", r"sadis", 2),
    ("loan", "davāya: मौजेसाठी (Ar.) → क्रीडेसाठी (the Hindi क्रीड़ा)", W + "मौजेसाठी" + E, "क्रीडेसाठी", r"davāya", 2),
    ("loan", "madāya: मस्तीसाठी (Pers.) → मदासाठी (the Hindi «मद के लिए»)", W + "मस्तीसाठी" + E, "मदासाठी", r"madāya", 2),
    ("loan", "sādhukamyatā / bhiyyokamyatā / ketukamyatā: हौस (Ar., f) → कामना (f)", W + "हौस" + E, "कामना", r"kamyat", 6),
    ("loan", "anavasesa: «शिल्लक न ठेवता» (Ar.) → «शेष न ठेवता»", "शिल्लक न ठेवता", "शेष न ठेवता", r"avases", 4),
    ("loan", "vīriyaṃ ārabhati: «वीर्य सुरू करतो» (Ar.) → «वीर्याचा आरंभ करतो»", "वीर्य सुरू करतो", "वीर्याचा आरंभ करतो",
     r"ārabhati", 4),
    ("loan", "pucchañjikatā: लाचारी (Pers., f) → चाटुकारिता (f, as the Hindi)", W + "लाचारी" + E, "चाटुकारिता",
     r"pu[cñ]c[hi]?[aik]", 3),
    ("loan", "asādu: बेचव (Pers. be-) → अरुचकर (sādu is रुचकर)", W + "बेचव" + E, "अरुचकर", r"asādu", 4),
    ("loan", "diṭṭhivisūkāyikaṃ: «मतांची कसरत» (Ar., f) → «मतांची विकृती» (f)", "मतांची कसरत", "मतांची विकृती", r"visūk", 14),
    ("loan", "ādāsamaṇḍalassa: «तबकडीची झळाळी» (Ar.) → «मंडलाची झळाळी» (the Hindi दर्पण-मंडल)", "तबकडीची झळाळी",
     "मंडलाची झळाळी", r"ādāsamaṇḍal", 4),
    ("loan", "mañjiṭṭhakaṃ: किरमिजी (Pers.) → «मंजिष्ठ रंगाचे»", W + "किरमिजी" + E, "मंजिष्ठ रंगाचे", r"mañj[ie]ṭṭh", 4),
    ("loan", "byādhi: आजार (Pers., m) → व्याधी (f; in a list and before «-चे भय», no agreement change)", W + "आजार",
     "व्याधी", r"byādhi", 2),
    ("loan", "pavicayo / upalakkhaṇā: बारकाईने (Pers.) → सूक्ष्मपणे", W + "बारकाईने" + E, "सूक्ष्मपणे", r"pavicay|upalakkhaṇ", 44),
    ("loan", "anubyañjanaggāhī: बारकावे (Pers.) → अनुव्यंजने (the Pāli word's Sanskrit form)", W + "बारकावे" + E, "अनुव्यंजने",
     r"anubyañjan", 4),
]

LOANS_LEFT = re.compile(W + r"(?:आवाज|सल्ला|कंजु|कंजूस|कायम|जबाबदारी|जलद|ताकद|हुरूप|दरम्यान|नुकसान|बाकी|बदल|बरोबरी|मौज|मस्ती|हौस|"
                        r"शिल्लक|सुरू|लाचारी|बेचव|कसरत|तबकडी|डफ|नगाऱ|किरमिजी|आजार|बारका)")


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
