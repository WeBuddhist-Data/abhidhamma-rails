"""Loans in the Hindi pi-4 (Puggalapaññatti): no Urdu-Persian or English loan where an established word exists
(tipitaka-practitioner.md, "Word stock"). Adapted from ../../pi-3-std-terms/hi/loans.py (copied, not imported).

The set: the pi-1 / pi-2 / pi-3 loan rules that occur in pi-4 (चीज़, शराब, सलाह, दवा, मौज, महल, हज़ार, साफ़-साफ़ …) and the
pi-4 list in summary.md ("Loans replaced", the forms of the approved std termbase), plus every nuqta word the scan of the
stage-2 text found (the std termbase has none). Kept, as the approved std termbase has them: आसान (*sukara*, *sutappaya*,
*suppameyya*), कम (*appa*), «जल्दी विष छोड़ने वाला» (*āgatavisa*), «युद्ध का शोर» (*ussāraṇa*), «याद रखना» (*dhārayato*),
दरबार (*rājakula*); function words तरह, बल्कि, जगह, as in pi-2 / pi-3.

apply(data, P, log): rules (description, Pāli anchor or None, regex, replacement, expected); the anchor restricts a rule
to blocks whose Pāli has it. log rows: (chapter, kind, description, count, expected, block ids). Runs after the rework.
"""
import re
from common import mask

L = "ऀ-ॣॱ-ॿ"
B = r"(?<![" + L + r"])"
N = r"(?![" + L + r"])"
RULES = [
    ("चीज़ / चीज़ें / चीज़ों (Pers.) → वस्तु / वस्तुएँ / वस्तुओं (f, as चीज़; pi-2; std «बिना दी गई वस्तु», «खाने की वस्तु», «नशीली वस्तु»)",
     None, B + r"चीज़(ें|ों)?" + N, lambda m: {"": "वस्तु", "ें": "वस्तुएँ", "ों": "वस्तुओं"}[m.group(1) or ""], 31),
    ("*yāpeti*: «गुज़ारा करता / करती है» (Pers.) → «जीवन चलाता / चलाती है» (std)", None, r"गुज़ारा कर(ता|ती)", r"जीवन चला\1", 8),
    ("*dubbalyaṃ*: कमज़ोरी (Pers.) → दुर्बलता (std; f, as कमज़ोरी)", None, B + r"कमज़ोरी", "दुर्बलता", 7),
    ("*ghosa*: आवाज़ (Pers.) → घोष (std)", None, B + r"आवाज़", "घोष", 6),
    ("*parikkhāra*: «ज़रूरी सामान» (Ar.-Pers.) → «आवश्यक सामग्री» (std)", None, r"ज़रूरी सामान", "आवश्यक सामग्री", 5),
    ("*idamatthitā*: ज़रूरत (Ar.) → आवश्यकता («बस इतने की ही आवश्यकता के भाव»)", None, B + r"ज़रूरत", "आवश्यकता", 6),
    ("*bhiyyoso mattāya*: «और भी ज़्यादा» (Pers.) → «और भी अधिक» (std)", None, r"और भी ज़्यादा", "और भी अधिक", 4),
    ("review #16 *viloketi*: «चारों ओर नज़र डालता है» (Ar.) → «चारों ओर देखता है» (std)", None, r"चारों ओर नज़र डालता है",
     "चारों ओर देखता है", 3),
    ("*pārikkhattiyaṃ*: चालबाज़ी (Pers.) → «चालाकी भरा व्यवहार» (pi-2 approved, the same sāṭheyya list)", None, B + r"चालबाज़ी",
     "चालाकी भरा व्यवहार", 2),
    ("*bhūmi / vatthu*: ज़मीन (Pers.) → भूमि (std)", None, B + r"ज़मीन", "भूमि", 2),
    ("*eḷakamanta*: दहलीज़ (Pers.) → देहली (std)", None, B + r"दहलीज़", "देहली", 1),
    ("*chavadussa*: «मुर्दों के कफ़न» (Ar.) → शव-वस्त्र (std)", None, r"मुर्दों के कफ़न", "शव-वस्त्र", 1),
    ("*kammakarā*: मज़दूर (Pers.) → श्रमिक (std)", None, B + r"मज़दूर", "श्रमिक", 1),
    ("*tulākūṭa*: तराज़ू (Pers.) → तुला (std)", None, B + r"तराज़ू", "तुला", 1),
    ("*sahassa*: हज़ार (Pers.) → सहस्र (std; pi-2)", None, B + r"हज़ार", "सहस्र", 1),
    ("*avasesā*: बाकी (Ar.) → शेष (std)", None, B + r"बाकी" + N, "शेष", 5),
    ("*dovacassatā / sovacassatā*: सलाह (Ar.) → उपदेश (std; pi-1, pi-2; f → m: «उपदेश न मानना» has no agreement to change)",
     None, B + r"सलाह" + N, "उपदेश", 18),
    ("*bhesajja*: दवा / दवाइयाँ (Pers.) → औषधि / औषधियाँ (std; pi-2)", None, B + r"दवा(इयाँ)?" + N,
     lambda m: "औषधियाँ" if m.group(1) else "औषधि", 10),
    ("*purisa*: आदमी (Ar.) → पुरुष (std, only for *purisa*)", r"puris", B + r"आदमी" + N, "पुरुष", 8),
    ("*sakkhi*: गवाह (Pers.) → साक्षी (std)", None, B + r"गवाह" + N, "साक्षी", 2),
    ("*uddhato*: बेचैन (Pers.) → अशांत (std)", None, B + r"बेचैन" + N, "अशांत", 2),
    ("*attā / attanā / sāmaṃ*: खुद (Pers.) → स्वयं (std)", None, B + r"खुद" + N, "स्वयं", 80),
    ("*cora*: डाकू / डाकुओं → चोर / चोरों (std)", None, B + r"डाकू(ओं)?" + N, lambda m: "चोरों" if m.group(1) else "चोर", 1),
    ("*cora*: डाकुओं → चोरों (std)", None, B + r"डाकुओं" + N, "चोरों", 1),
    ("*bandhanāgāriko*: जेलर (Eng.) → कारागार-रक्षक (std)", None, B + r"जेलर" + N, "कारागार-रक्षक", 1),
    ("step 6 (review6 minor 1) *theto paccayiko*: «भरोसेमंद, विश्वसनीय» (Pers. भरोसेमंद) → «दृढ़, विश्वसनीय»: the loan is "
     "replaced, not deleted, so the five members of *saccavādī saccasandho theto paccayiko avisaṃvādako* stay five "
     "(std theto विश्वसनीय → proposal दृढ़)", r"theto", r"भरोसेमंद, विश्वसनीय", "दृढ़, विश्वसनीय", 1),
    ("*ukkoṭana*: रिश्वत (Ar.) → घूस (std)", None, B + r"रिश्वत" + N, "घूस", 1),
    ("*samārambha*: नुकसान (Ar.) → हानि (std «हानि पहुँचाना»)", None, B + r"नुकसान" + N, "हानि", 1),
    ("*surā*: शराब (Ar.) → सुरा (std; pi-2)", None, B + r"शराब" + N, "सुरा", 7),
    ("*davāya*: मौज (Ar.) → क्रीड़ा (std; pi-2)", None, B + r"मौज के लिए", "क्रीड़ा के लिए", 2),
    ("*khippaṃ*: जल्दी → शीघ्र (std; pi-2); *āgatavisa* «जल्दी विष छोड़ने वाला» is the approved std phrase and stays",
     r"khipp", B + r"जल्दी(?! विष)", "शीघ्र", 4),
    ("*samasamo*: «बिलकुल समान» (Ar.) → «ठीक समान» (std samasamo समान)", None, r"बिलकुल समान", "ठीक समान", 4),
    ("*anavakāso*: «इसकी कोई गुंजाइश नहीं» (Pers.) → «इसका कोई अवसर नहीं»", None, r"इसकी कोई गुंजाइश नहीं", "इसका कोई अवसर नहीं", 2),
    # ---- step 6 (review6-hi.md minor 9, fix6-brief.md, 2026-12-04)
    ("step 6 (review6 minor 9) *saṃvijjanti* (^4-191): «आस्रव मौजूद (नहीं) हैं» (Ar. मौजूद) → «विद्यमान» (std saṃvijjanti "
     "मौजूद → proposal विद्यमान)", r"saṃvijj", B + r"मौजूद" + N, "विद्यमान", 4),
    ("step 6 (review6 minor 9) *uṭṭhahato* (^4-167): «उठकर मेहनत करने» (Pers. मेहनत) → «उठकर श्रम करने» (std uṭṭhahato "
     "«उठकर मेहनत करना» → proposal «उठकर श्रम करना»)", r"uṭṭhah", B + r"मेहनत" + N, "श्रम", 2),
]


def apply(data, P, log):
    errors = []
    for desc, anchor, rx, rep, exp in RULES:
        arx = re.compile(anchor) if anchor else None
        n = 0; ids = []
        for ch, bl, _ in data:
            for b in bl:
                if arx and not arx.search(P[b[0]]):
                    continue
                m, restore = mask(b[1])
                m2, k = re.subn(rx, rep, m)
                if k:
                    n += k; ids.append(b[0]); b[1] = restore(m2)
        log.append(("all", "loan", desc, n, exp, ids))
        if exp is not None and n != exp:
            errors.append(f"loan {desc[:50]}: {n} != {exp}")
        if exp is None:
            errors.append(f"loan (count not frozen) {desc[:40]}: {n}")
    return errors
