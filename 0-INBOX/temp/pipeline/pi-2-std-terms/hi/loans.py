"""Urdu-Persian and English loans in the Hindi pi-2, replaced with the established literary word that fits the Pāli of
the block (the profile's word-stock rule, tipitaka-practitioner.md): the pi-1 set (../../pi-1-std-terms/hi/loans.py)
where it occurs in pi-2, plus the pi-2 words summary.md lists, plus a nuqta scan. Each rule: (kind, description,
pattern, replacement, Pāli anchor, expected count). Applied after the rework, before the brackets and footnotes
(finish.py). A block where the pattern matches but whose Pāli lacks the anchor stops the build; so does a count that
differs from the frozen one. LEFT (common Hindi, no better established word, or a native word): see report.md.
"""
import re
from common import L, mask
from engine import Pali

W = r"(?<![" + L + r"])"
E = r"(?![" + L + r"])"

RULES = [
    # kind, description, pattern, replacement, Pāli anchor, expected   (the pi-1 choices where pi-1 had the word)
    ("loan", "padahati: «पूरा ज़ोर लगाता है» (Pers.) → «पूरा बल लगाता है» (pi-1)", "पूरा ज़ोर लगा", "पूरा बल लगा", r"padah", 56),
    ("loan", "nibbatta / abhinibbatta: «पैदा हुआ / हुई / हुए» (Pers.) → «निष्पन्न …» (pi-1)", W + "पैदा (हु[आईए])", r"निष्पन्न \1", r"nibbatt", 28),
    ("loan", "nibbatti / abhinibbatti (the jāti definition): «पैदा होना» → «निष्पन्न होना»", W + "पैदा होना", "निष्पन्न होना", r"nibbatt", 8),
    ("loan", "janeti / sañjaneti / nibbatteti (sammappadhāna): «पैदा करता है» → «उत्पन्न करता है»", W + "पैदा करता है", "उत्पन्न करता है", r"jane|sañjan|nibbatte", 8),
    ("loan", "sadiso: «मैं बराबर हूँ» (Pers.) → «मैं समान हूँ» (pi-1); बराबरी → समानता", W + "बराबर(ी)?" + E, lambda m: "समानता" if m.group(1) else "समान", r".", 49),
    ("loan", "चीज़ / चीज़ें / चीज़ों (Pers.) → वस्तु / वस्तुएँ / वस्तुओं (f, as चीज़; pi-1); the Pāli varies (kiñci, bhaṇḍa, nimmita …)",
     W + "चीज़(ें|ों)?" + E, lambda m: {"ें": "वस्तुएँ", "ों": "वस्तुओं"}.get(m.group(1) or "", "वस्तु"), r".", 51),
    ("loan", "surā: शराब (Ar.) → सुरा (f, as शराब; मदिरा already renders meraya in the same list)", W + "शराब" + E, "सुरा", r"sur[āa]", 34),
    ("loan", "dovacassatā: सलाह (Ar.) → उपदेश (pi-1)", W + "सलाह" + E, "उपदेश", r"vacass", 22),
    ("loan", "vipariṇata: «बदल चुका / चुकी / चुके» (Ar.) → «परिवर्तित हो चुका …» (pi-1)", W + "बदल (चुक[ाीे])", r"परिवर्तित हो \1", r"vipariṇat", 5),
    ("loan", "appassutā: «कम सुने-सीखे» (कम, Pers.) → अल्पश्रुत (pi-1)", "कम सुने-सीखे", "अल्पश्रुत", r"appassut", 3),
    ("pair", "bahussutā, the pair of appassutā: «बहुत सुने-सीखे» → बहुश्रुत (pi-1)", "बहुत सुने-सीखे", "बहुश्रुत", r"bahussut", 0),
    ("loan", "sahassa: हज़ार (Pers.) → सहस्र", W + "हज़ार" + E, "सहस्र", r"sahass", 15),
    ("loan", "paṭibhāna (-mada): हाज़िरजवाबी (Ar.-Pers.) → प्रतिभान (the std term of paṭibhāna, as in प्रतिभान-प्रतिसम्भिदा)", W + "हाज़िरजवाबी" + E, "प्रतिभान", r"paṭibhān", 11),
    ("loan", "aṅgaṇa: «दाग़» (Pers.) → «मल»", W + "दाग़" + E, "मल", r"aṅgaṇ", 7),
    ("loan", "khippaṃ: जल्दी → शीघ्र (as the paṭipadā formula «शीघ्र अभिज्ञा»)", W + "जल्दी" + E, "शीघ्र", r"khipp|sīgh", 6),
    ("loan", "nemittikatā: इशारेबाज़ी (Pers.) → «संकेत करना»", W + "इशारेबाज़ी" + E, "संकेत करना", r"nemitt", 4),
    ("loan", "bhesajja: दवा (Pers.) → औषधि", W + "दवा" + E, "औषधि", r"bhesajj", 4),
    ("loan", "ārohamada: «ऊँचे क़द» (Ar.) → «ऊँची देह»", "ऊँचे क़द", "ऊँची देह", r"āroh", 2),
    ("loan", "pantāni senāsanāni: «दूर-दराज़ के» (Pers.) → «दूरस्थ»", "दूर-दराज़ के", "दूरस्थ", r"pant", 2),
    ("loan", "avivaraṇā: «साफ़-साफ़ न बताना» (Ar.) → «स्पष्ट न बताना»", "साफ़-साफ़ न बताना", "स्पष्ट न बताना", r".", 1),
    ("loan", "vātā (the wind element): «तेज़ हवाएँ» (Pers.) → «प्रचंड हवाएँ»", "तेज़ हवाएँ", "प्रचंड हवाएँ", r"vāt", 1),
    ("loan", "adhobhāgā: «नीचे के हिस्से से» (Ar.) → «नीचे के भाग से»", "नीचे के हिस्से से", "नीचे के भाग से", r"bhāg", 1),
    ("loan", "vaggagamana (agati): «गुटबाज़ी में पड़कर» (Pers.) → «पक्षपात में पड़कर»", "गुटबाज़ी में पड़कर", "पक्षपात में पड़कर", r"vagg", 1),
    ("loan", "saraṇatā / asaraṇatā: «याद (न) रखना» (Pers.) → «स्मरण (न) रखना» (pi-1)", W + r"याद (न )?रखना", r"स्मरण \1रखना", r"saraṇat", 4),
    ("loan", "sineha: नमी (Pers.) → आर्द्रता (pi-1)", W + "नमी" + E, "आर्द्रता", r"sineh", 8),
    ("loan", "lohita: खून (Pers.) → रक्त (pi-1)", W + "खून" + E, "रक्त", r"lohit", 8),
    ("loan", "usmā / tejo: गरमी (Pers.) → उष्णता (pi-1)", W + "गरमी" + E, "उष्णता", r"usm|uṇh|tej", 8),
    ("loan", "orimaṃ tīraṃ: «इस पार का किनारा» (Pers.) → «इस पार का तट» (pi-1)", "इस पार का किनारा", "इस पार का तट", r"tīr", 5),
    ("loan", "nigghosa / ghosa: शोर (Pers.) → कोलाहल (pi-1)", W + "शोर" + E, "कोलाहल", r"ghos|sadd", 5),
    ("loan", "cāṭukamyatā: चापलूसी (Pers.) → चाटुकारिता (pi-1)", W + "चापलूसी" + E, "चाटुकारिता", r".", 4),
    ("loan", "maccharāyanā: «कंजूसी करना / से भरा होना» → «मात्सर्य …» (pi-1)", r"कंजूसी (करना|से भरा होना)", r"मात्सर्य \1", r"maccharāy", 4),
    ("loan", "davāya: मौज (Ar.) → क्रीड़ा (pi-1)", W + "मौज के लिए", "क्रीड़ा के लिए", r"davāya", 3),
    ("loan", "ussāha: जोश (Pers.) → उत्साह (pi-1)", W + "जोश" + E, "उत्साह", r"ussāh", 2),
    ("loan", "pāsāda: महल (Ar.) → प्रासाद (pi-1)", W + "महल" + E, "प्रासाद", r"pāsād", 2),
    ("loan", "odāta: सफ़ेद (Pers.) → श्वेत (pi-1)", W + "सफ़ेद" + E, "श्वेत", r"odāt", 1),
    ("loan", "loṇika: नमकीन (Pers.) → लवणीय (pi-1)", W + "नमकीन" + E, "लवणीय", r"loṇik", 1),
    ("loan", "asādu: बेस्वाद → स्वादहीन (pi-1)", W + "बेस्वाद" + E, "स्वादहीन", r"asād", 1),
    ("loan", "muduka: मुलायम (Ar.) → मृदु (pi-1)", W + "मुलायम" + E, "मृदु", r"muduk", 1),
    ("loan", "madhu: शहद (Pers.) → मधु (pi-1)", W + "शहद" + E, "मधु", r"madhu", 1),
    ("loan", "paccupalakkhaṇā: «हर पहलू को» (Pers.) → «प्रत्येक पक्ष को» (pi-1)", "हर पहलू को", "प्रत्येक पक्ष को", r"paccupalakkhaṇ", 1),
    ("loan", "«खुशामद करना» (Pers.) → «चाटुकारिता करना»", "खुशामद करना", "चाटुकारिता करना", r".", 1),
    ("loan", "chādana / paṭicchādana: पर्दा (Pers.) → आच्छादन (pi-1)", W + "पर्दा" + E, "आच्छादन", r".", 1),
    ("loan", "laṅghana / kamma (^2-953): «काम के लायक़ नहीं» (Ar.) → «काम के योग्य नहीं»", "लायक़", "योग्य", r".", 3),
    ("loan", "«ख़तरा देखने वाला» (Ar.) → «संकट देखने वाला»", "ख़तरा", "संकट", r".", 1),
    ("loan", "parikkhāra / nahāna: सामान (Pers.) → सामग्री (fix6b: «स्नान की सामग्री», सामग्री is f)", W + "(का )?सामान" + E, lambda m: "की सामग्री" if m.group(1) else "सामग्री", r".", 8),   # fix6b: सामग्री is f («स्नान की सामग्री»)
]
LOANS_LEFT = re.compile(W + r"(?:सलाह|मदहोशी|सफ़ेद|आवाज़|मुलायम|चीज़|ज़ोर|कंजूस(?!ी (?:करना|से भरा))|मौज|लाश|खून|जानवर|गरमी|जोश|पैदा|"
                        r"चापलूसी|बेस्वाद|नगाड़|पहलू|महल|शहद|शोर|नमी|नमकीन|बराबर|पर्दा|किनारा|हज़ार|दाग़|क़द|साफ़|ख़तरा|लायक़|शराब|दवा|हाज़िरजवाबी)"
                        + E)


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
        if exp is not None and n != exp:
            errors.append(f"loan «{desc[:60]}»: {n} != {exp}")
    left = sorted({x.group(0) for _, bl, _ in data for b in bl for x in LOANS_LEFT.finditer(mask(b[1])[0])})
    if left:
        errors.append(f"loans left: {left}")
    return errors
