"""Step 3, the rework for the Hindi pi-4 (Puggalapaññatti), on the stage-2 text (after the swap): the formulas and lists
(the six paññattis, the mātikā lists, the macchariyas, the Pure Abodes, the faults of the dyads with their pi-1 / pi-2
forms), the person names the swap left, agreement, the meaning fixes of summary.md / review-terms.md, and the forms found
on reading the changed sentences next to their Pāli (show.py) and in the scans (leftover.py, adherence_loose.py).
Each fix is a regex with an expected count over the whole book; apply() stops if a count differs. Adapted from
../../pi-3-std-terms/hi/rework.py (copied, not imported), with pi-3's step-6 lessons in from the start (agreement at a
distance, approved forms of earlier books in shared lists, no gloss left beside a name).
Kinds: 'formula' = a formula or list; 'agr' = gender / number agreement; 'meaning' = a meaning fix (summary.md,
review-terms.md, with its ref); 'term' = a term rendering the swap left; 'name' = a D37 person name.
"""
import re
from common import W, E, L, mask

N = r"(?![" + L + r"])"
B = r"(?<![" + L + r"])"

# M6: the 22 indriyas as the approved pi-3 (Dhātukathā mātikā, std): श्रोत्रेन्द्रिय … कायेन्द्रिय, «“जो अब तक नहीं जाना, उसे मैं
# जान लूँगा” की इन्द्रिय», «पूर्ण ज्ञान पा चुके की इन्द्रिय» (titles_check.py)
M6 = ("इन्द्रियों की प्रज्ञप्ति में क्या-क्या आता है? उसमें बाईस इन्द्रियाँ आती हैं – चक्षुरिन्द्रिय, श्रोत्रेन्द्रिय, "
      "घ्राणेन्द्रिय, जिह्वेन्द्रिय, कायेन्द्रिय, मन-इन्द्रिय, स्त्रीत्व-इन्द्रिय, पुरुषत्व-इन्द्रिय, जीवितेन्द्रिय, "
      "सुख-इन्द्रिय, दुःख-इन्द्रिय, सौमनस्य-इन्द्रिय, दौर्मनस्य-इन्द्रिय, उपेक्षा-इन्द्रिय, श्रद्धा-इन्द्रिय, वीर्य-इन्द्रिय, "
      "स्मृति-इन्द्रिय, समाधि-इन्द्रिय, प्रज्ञा-इन्द्रिय, “जो अब तक नहीं जाना, उसे मैं जान लूँगा” की इन्द्रिय, पूर्ण ज्ञान की "
      "इन्द्रिय, पूर्ण ज्ञान पा चुके की इन्द्रिय; इन्द्रियों की प्रज्ञप्ति में इतना ही आता है।")
M3 = ("चक्षु का आयतन, दृश्य रूप का आयतन, श्रोत्र का आयतन, ध्वनि का आयतन, घ्राण का आयतन, गंध का आयतन, जिह्वा का आयतन, "
      "स्वाद का आयतन, काय का आयतन, स्प्रष्टव्य का आयतन, मन का आयतन, धम्मों का आयतन;")
M4 = ("उसमें अठारह धातुएँ आती हैं – चक्षु की धातु, दृश्य रूप की धातु, चक्षुविज्ञान की धातु, श्रोत्र की धातु, ध्वनि की "
      "धातु, श्रोत्रविज्ञान की धातु, घ्राण की धातु, गंध की धातु, घ्राणविज्ञान की धातु, जिह्वा की धातु, स्वाद की धातु, "
      "जिह्वाविज्ञान की धातु, काय की धातु, स्प्रष्टव्य की धातु, कायविज्ञान की धातु, मन की धातु, धम्मों की धातु, "
      "मनोविज्ञान की धातु;")

# (scope: None = the book, «^id id …» = those blocks only; kind; description; regex; replacement; expected count)
FIXES = [
    # ---- the mātikā: the six paññattis (D35) and the lists of the five paññattis other than persons (pi-2 approved lists, pi-4 std members)
    ("^4-M-1", "formula", "D35 ^4-M-1 *Cha paññattiyo*: प्रज्ञप्ति is f («प्रज्ञप्तियाँ छह प्रकार की हैं»)",
     r"प्रज्ञप्तियाँ छह प्रकार के हैं", "प्रज्ञप्तियाँ छह प्रकार की हैं", 1),
    ("^4-M-1", "formula", "D35 ^4-M-1 *indriyapaññatti*: «इन्द्रियों की प्रज्ञप्ति» (the std member indriya इन्द्रिय; review-terms §5: "
     "build it as the other five)", r"क्षमताओं की प्रज्ञप्ति", "इन्द्रियों की प्रज्ञप्ति", 1),
    ("^4-M-3", "formula", "^4-M-3 the twelve āyatanas with the std members (cakkhu चक्षु, sota श्रोत्र, ghāna घ्राण, jivhā जिह्वा, "
     "kāya काय; *dhammāyatana* «धम्मों का आयतन», the std 'dhamma' sense, as pi-2)",
     r"आँख का आयतन, दृश्य रूप का आयतन, .*?मन के विषयों का आयतन;", M3, 1),
    ("^4-M-4", "formula", "^4-M-4 the eighteen dhātus: धातु f («अठारह धातुएँ आती हैं», as pi-2), the std members and the six "
     "viññāṇas (चक्षुविज्ञान … मनोविज्ञान, std), *dhammadhātu* «धम्मों की धातु»",
     r"उसमें अठारह धातु आते हैं – .*?मन के विज्ञान की धातु;", M4, 1),
    ("^4-M-6", "formula", "^4-M-6 the twenty-two indriyas: इन्द्रिय (std), no «क्षमता»; the std forms चक्षुरिन्द्रिय, मन-इन्द्रिय, "
     "स्त्रीत्व, पुरुषत्व, श्रोत्र, घ्राण, जिह्वा, काय, वीर्य; जीवितेन्द्रिय as pi-1 / pi-2", r"क्षमताओं की प्रज्ञप्ति में क्या-क्या आता है\? .*?क्षमताओं की प्रज्ञप्ति में इतना ही आता है।", M6, 1),
    # ---- names (D37) and the arahant gloss
    (None, "name", "D37 *arahā* अर्हत्: the gloss «(पूरी तरह मुक्त व्यक्ति)» the plain gave the paraphrase is dropped beside the name "
     "(as स्रोतापन्न …, which carry none)", r"अर्हत् \(पूरी तरह मुक्त व्यक्ति\)", "अर्हत्", 7),
    (None, "name", "D37 the path-and-fruit formula: «सकृदागामी के फल / अनागामी के फल के साक्षात्कार के मार्ग पर चल रहा», as "
     "«स्रोतापत्ति के फल», «अर्हत्त्व के फल» (std *phalasacchikiriyāya* «फल का साक्षात्कार»)",
     B + r"(सकृदागामी|अनागामी)-फल के साक्षात्कार", r"\1 के फल के साक्षात्कार", 6),
    (None, "name", "honorific तथागत without the gloss «(बुद्ध)» (4 of 5 *Tathāgata*; ^4-28 has none)", r"तथागत \(बुद्ध\)", "तथागत", 5),
    (None, "term", "review #17 *sambodhiparāyano* «सम्बोधि की ओर अग्रसर» (pi-1 सम्बोधि; the aṭṭhakathā «bujjhanakabhāvaparāyaṇo»); "
     "*asambodho* in the moha list keeps pi-2's «पूर्ण बोध का अभाव», *abhisambujjhati* «सत्यों का पूर्ण बोध»",
     r"पूर्ण बोध की ओर अग्रसर", "सम्बोधि की ओर अग्रसर", 5),
    # ---- the Pure Abodes (^4-40), cuto (meaning #15)
    ("^4-40", "meaning", "meaning #15 *cuto* च्युत (not «जीवन पूरा करके»): «… लोक से च्युत होकर … लोक में जाता है»",
     r"लोक में जीवन पूरा करके", "लोक से च्युत होकर", 4),
    ("^4-40", "formula", "the Pure Abodes in the pi-2 Pāli forms (D37): अतप्प (*atappa*)", B + r"अतप लोक", "अतप्प लोक", 2),
    ("^4-40", "formula", "the Pure Abodes: सुदस्सी (*sudassī*)", B + r"सुदर्शी लोक", "सुदस्सी लोक", 2),
    ("^4-40", "formula", "the Pure Abodes: सुदस्स (*sudassa*, std «सुदस्स लोक»)", B + r"सुदर्श लोक", "सुदस्स लोक", 2),
    # ---- kāya / nāmakāya; vimokkha formula
    (None, "meaning", "review #11 *aṭṭha vimokkhe kāyena phusitvā*: «काय से स्पर्श करके» (std kāyena काय; the aṭṭhakathā's nāmakāya, "
     "the कायसाक्षी note), not the physical body; the plain's gloss «(स्वयं अनुभव करके)» goes in step 6 (fix6 below)",
     r"विमोक्षों को शरीर से छूकर", "विमोक्षों को काय से स्पर्श करके", 10),
    ("^4-183 4-198", "term", "third jhāna *sukhañca kāyena paṭisaṃvedeti*: «काय से सुख का अनुभव» (std kāyena काय; pi-2 «काया से»)",
     r"शरीर से सुख का अनुभव", "काय से सुख का अनुभव", 1),
    # ---- dhamma (states) left by the swap
    ("^4-9", "term", "^4-9 *tesaṃ dhammānaṃ pahānāya*: «उन धम्मों को छोड़ने» (meaning #13)", r"उन अवस्थाओं को", "उन धम्मों को", 1),
    ("^4-10", "term", "^4-10 *gotrabhū*: «जिन धम्मों के ठीक बाद आर्य धम्म में प्रवेश होता है, उन धम्मों से …» (*yesaṃ dhammānaṃ "
     "samanantarā ariyadhammassa avakkanti*; meaning #13)", r"(जिन|उन) अवस्थाओं|आर्य अवस्था(?= में)",
     lambda m: (m.group(1) + " धम्मों") if m.group(1) else "आर्य धम्म", 3),
    (None, "agr", "धम्म is m: «बुरी और अकुशल धम्म(ों)» → «बुरे और अकुशल …» (the swap's gswap stops at «और»)",
     B + r"बुरी और अकुशल धम्म", "बुरे और अकुशल धम्म", 13),
    (None, "agr", "धम्म m: «… जैसा बुरा और अकुशल धम्म मन में घुस सकते हैं» → «जैसे बुरे और अकुशल धम्म» (*pāpakā akusalā dhammā*)",
     r"जैसा बुरा और अकुशल धम्म", "जैसे बुरे और अकुशल धम्म", 6),
    (None, "agr", "*uppannā pāpakā akusalā dhammā* (^4-M-11, ^4-191): «उसके उत्पन्न हुए वे बुरे और अकुशल धम्म» (std uppannā उत्पन्न; धम्म m)",
     r"उसकी उठी हुई वे बुरे और अकुशल धम्म", "उसके उत्पन्न हुए वे बुरे और अकुशल धम्म", 8),
    (None, "agr", "anottappa / ahirika: «बुरे और अकुशल धम्मों को अपनाने» (pi-1)", r"बुरी और अकुशल धम्मों", "बुरे और अकुशल धम्मों", 0),
    (None, "term", "*ananussutesu dhammesu*: «न सुने गए धम्मों» (the swap left «न सुनी गए»)", r"न सुनी गए धम्मों", "न सुने गए धम्मों", 16),
    (None, "term", "*dhammavicayo* in the paññā list: «धम्मों की छानबीन» (pi-1 / pi-2; meaning #13)", r"परिघटनाओं की छानबीन", "धम्मों की छानबीन", 3),
    (None, "term", "*amoho* «अमोह» in the paññā list (std; pi-1 / pi-2)", r"मोह का अभाव, धम्मों की छानबीन", "अमोह, धम्मों की छानबीन", 2),
    (None, "term", "*kosallaṃ* «कौशल» in the paññā list (std; pi-1 / pi-2)", r"पांडित्य, कुशलता", "पांडित्य, कौशल", 1),
    (None, "term", "*paññāpāsādo* «प्रज्ञा रूपी प्रासाद» (std pāsādo प्रासाद)", r"प्रज्ञा रूपी महल", "प्रज्ञा रूपी प्रासाद", 1),
    # ---- indriya
    (None, "term", "*paññindriyaṃ / saddhindriyaṃ / satindriyaṃ*: «प्रज्ञा-इन्द्रिय», «श्रद्धा-इन्द्रिय», «स्मृति-इन्द्रिय» (std indriyaṃ "
     "इन्द्रिय; pi-1 «प्रज्ञा-इन्द्रिय»), not «… की क्षमता»", B + r"(प्रज्ञा|श्रद्धा|स्मृति) की क्षमता", r"\1-इन्द्रिय", 7),
    (None, "term", "the spelling इन्द्रिय (std; pi-1), not इंद्रिय", B + r"इंद्रिय", "इन्द्रिय", 18),
    # ---- sammā / samā / sammatta
    (None, "term", "*sammāsati* «सम्यक स्मृति» (pi-1), the swap's sammā rule covered दृष्टि / ढंग / मार्ग only", B + r"सही स्मृति", "सम्यक स्मृति", 1),
    (None, "term", "review #21 *niyāmaṃ okkamituṃ kusalesu dhammesu sammattaṃ*: «कुशल धम्मों में सम्यक्त्व के निश्चित मार्ग में "
     "प्रवेश» (std sammattaṃ सम्यक्त्व, niyāmaṃ «निश्चित मार्ग»)", r"कुशल धम्मों के सही और निश्चित मार्ग",
     "कुशल धम्मों में सम्यक्त्व के निश्चित मार्ग", 6),
    # ---- the faults and qualities (dyads), pi-1 / pi-2 forms
    (None, "term", "*anattamanatā cittassa* «चित्त की अप्रसन्नता» (pi-1; std cittassa चित्त)", r"मन की अप्रसन्नता", "चित्त की अप्रसन्नता", 2),
    (None, "term", "*kujjhitattaṃ* «क्रोध से भरा होना» (std; pi-1)", r"क्रोध करना, क्रुद्ध होना", "क्रोध करना, क्रोध से भरा होना", 2),
    (None, "term", "*paḷāso* «समानता की होड़», *paḷāsī* «… करने वाला» (std; was बराबरी)", B + r"बराबरी की (यह )?होड़",
     lambda m: "समानता की " + (m.group(1) or "") + "होड़", 14),
    (None, "term", "*paḷāsāhāro* «होड़ की वृत्ति» (std āhāro वृत्ति; रवैया a loan)", r"होड़ का रवैया", "होड़ की वृत्ति", 2),
    (None, "term", "*vivādaṭṭhānaṃ* «विवाद का कारण» (std vivāda विवाद; pi-2)", r"झगड़े का कारण", "विवाद का कारण", 2),
    (None, "term", "*yugaggāho* «समानता पर अड़ना» (std)", r"बराबरी पर अड़ना", "समानता पर अड़ना", 2),
    (None, "formula", "the five macchariyas as pi-1 / pi-2: «मात्सर्य पाँच प्रकार का होता है – निवास-स्थान का मात्सर्य, परिवार का "
     "मात्सर्य, लाभ का मात्सर्य, प्रशंसा का मात्सर्य, धम्म का मात्सर्य»",
     r"मात्सर्य पाँच प्रकार की होता है – निवास-स्थान के बारे में मात्सर्य, परिवारों के बारे में मात्सर्य, लाभ के बारे में मात्सर्य, "
     r"प्रशंसा के बारे में मात्सर्य, धम्म के बारे में मात्सर्य",
     "मात्सर्य पाँच प्रकार का होता है – निवास-स्थान का मात्सर्य, परिवार का मात्सर्य, लाभ का मात्सर्य, प्रशंसा का मात्सर्य, "
     "धम्म का मात्सर्य", 2),
    (None, "term", "*maccharāyitattaṃ* «मात्सर्ययुक्त होना» (std)", r"मात्सर्य करना, कंजूस होना", "मात्सर्य करना, मात्सर्ययुक्त होना", 2),
    (None, "term", "*aggahitattaṃ cittassa* «चित्त का संकुचित होना» (pi-1; citta)", r"मन का संकुचित होना", "चित्त का संकुचित होना", 2),
    (None, "term", "*maccharī / maccharino* «मात्सर्ययुक्त» (std), not the loan-free but plain «कंजूस»", B + r"कंजूस" + N, "मात्सर्ययुक्त", 4),
    (None, "term", "*kāyena / vācāya / manasā duccaritaṃ caritvā* «… से दुराचरण करके» (pi-2; std duccaritaṃ दुराचरण)",
     r"से बुरा आचरण करके", "से दुराचरण करके", 6),
    (None, "term", "*avivaraṇā* (*uttānī*): «स्पष्ट रूप से न बताना» (std स्पष्ट; साफ़ a loan)", r"साफ़-साफ़ न बताना", "स्पष्ट रूप से न बताना", 2),
    (None, "term", "*pāpakiriyā* «पाप करना» (std)", r"पाप-कम्म है", "पाप करना है", 2),
    (None, "term", "*anottappaṃ* «अनपत्राप्य» (std; pi-1), not «बुराई के प्रति निडरता» (m: «इस अनपत्राप्य से युक्त»)",
     r"बुराई के प्रति (इस )?निडरता", lambda m: ("इस " if m.group(1) else "") + "अनपत्राप्य", 3),
    (None, "term", "*ottappaṃ* «अपत्राप्य» (std; pi-1)", r"बुराई का डर", "अपत्राप्य", 10),
    (None, "formula", "D40 *Natthi* «नहीं» in the nihilist view (review major 1): each member «… नहीं है», as the rest of the line",
     r"दान देना व्यर्थ है, यज्ञ व्यर्थ है, आहुति व्यर्थ है", "दान नहीं है, यज्ञ नहीं है, आहुति नहीं है", 1),
    (None, "formula", "the diṭṭhi list as pi-1: *diṭṭhigataṃ* «दृष्टियों में फँसना»", r"दृष्टि में पड़ जाना", "दृष्टियों में फँसना", 1),
    (None, "agr", "the moha list (^4-60): ओघ, योग, अनुशय are m (pi-1 «अविद्या का ओघ, अविद्या का योग»)",
     r"अविद्या की (ओघ|योग|अनुशय)", r"अविद्या का \1", 3),
    (None, "term", "*asaraṇatā / saraṇatā* «स्मरण (न) रखना» (std; pi-2), *anussarati* «स्मरण करना» (std); याद a loan",
     B + r"याद (न रखना|रखना,|करता है)", r"स्मरण \1", 4),
    (None, "term", "*sampajānakārī* «सम्प्रजन्य के साथ आचरण करना» (std)", r"सम्प्रजन्य के साथ काम करता है", "सम्प्रजन्य के साथ आचरण करता है", 7),
    # ---- citta / mano in the nīvaraṇa and jhāna passages (^4-182, ^4-183, ^4-198 …)
    (None, "term", "*vigatābhijjhena cetasā* «अभिध्या से रहित चित्त» (std)", r"अभिध्या से रहित मन", "अभिध्या से रहित चित्त", 2),
    (None, "term", "*cittaṃ parisodheti* «चित्त को शुद्ध करना» (std)", r"अपने मन को (?=(?:अभिध्या|व्यापाद|स्त्यान|औद्धत्य|विचिकित्सा))", "अपने चित्त को ", 10),
    (None, "term", "*abyāpannacitto* «दुर्भावना रहित चित्त वाला» (std)", r"दुर्भावना से रहित मन", "दुर्भावना से रहित चित्त", 2),
    (None, "term", "*vigatathinamiddho viharati* «स्त्यान और मिद्ध से रहित होकर … रहता है» (std; review #4); the Pāli has no citta",
     r"स्त्यान और मिद्ध से रहित मन के साथ,", "स्त्यान और मिद्ध से रहित होकर,", 2),
    (None, "term", "*vūpasantacitto* «शांत चित्त» (std)", r"भीतर से शांत मन", "भीतर से शांत चित्त", 2),
    (None, "term", "D48 *sabbapāṇabhūtahitānukampī* «… अनुकम्पा रखते हुए» (std anukampī; *karuṇā* करुणा kept apart)",
     r"करुणा रखते हुए", "अनुकम्पा रखते हुए", 3),
    (None, "term", "*nīvaraṇe … cetaso upakkilese*: «चित्त को मलिन करने वाले … इन पाँच नीवरणों» (std nīvaraṇe नीवरण m, "
     "upakkilese मलिनता, cetaso चित्त)", r"मन को मैला करने वाली और प्रज्ञा को दुर्बल करने वाली इन पाँच बाधाओं",
     "चित्त को मलिन करने वाले और प्रज्ञा को दुर्बल करने वाले इन पाँच नीवरणों", 2),
    (None, "term", "the jhāna formula as pi-1: *vitakka* वितर्क, *vicāra* विचार (std)", r"आरंभिक विचार और सतत विचार", "वितर्क और विचार", 5),
    (None, "term", "the jhāna formula: *pīti* प्रीति (std; pi-1)", B + r"उल्लास" + N, "प्रीति", 4),
    (None, "term", "*cetaso ekodibhāvaṃ* «चित्त के एक बिंदु पर टिकने» (std ekodibhāva, cetaso चित्त)", r"मन के एक बिंदु पर टिकने",
     "चित्त के एक बिंदु पर टिकने", 1),
    (None, "term", "*samāhite citte … vigatūpakkilese … kammaniye*: «जब उसका चित्त … मलिनता से रहित … कार्य-योग्य» (std; review #19)",
     r"जब उसका मन इस प्रकार समाहित, परिशुद्ध, उजला, निर्दोष, मैल से रहित, कोमल, काम करने योग्य",
     "जब उसका चित्त इस प्रकार समाहित, परिशुद्ध, उजला, निर्दोष, मलिनता से रहित, कोमल, कार्य-योग्य", 4),
    (None, "term", "*cittaṃ abhininnāmeti* «… की ओर अपना चित्त मोड़ता है» (std)", r"की ओर अपना मन मोड़ता है", "की ओर अपना चित्त मोड़ता है", 4),
    (None, "meaning", "meaning #15 *cutūpapātañāṇāya* «प्राणियों की च्युति और जन्म लेने के ज्ञान» (std cuti च्युति, upapāta «जन्म लेना»)",
     r"प्राणियों के मरने और जन्म लेने के ज्ञान", "प्राणियों की च्युति और जन्म लेने के ज्ञान", 1),
    (None, "meaning", "meaning #15 *cavamāne upapajjamāne* «च्युत होते हुए और जन्म लेते हुए» (std cuto च्युत; upapajjamāne «जन्म लेना» stays)",
     r"मरते हुए और जन्म लेते हुए", "च्युत होते हुए और जन्म लेते हुए", 2),
    (None, "term", "*vusitaṃ brahmacariyaṃ* «ब्रह्मचर्य जी लिया गया» (std D43, vusitaṃ)", r"पवित्र जीवन जी लिया गया", "ब्रह्मचर्य जी लिया गया", 2),
    # ---- the sense-door formula (^4-57, ^4-77, ^4-181)
    (None, "term", "the sense-door formula with the std organs: *cakkhunā* चक्षु, *sotena* श्रोत्र, *ghānena* घ्राण, *jivhāya* जिह्वा, "
     "*kāyena* काय; *manasā dhammaṃ* «मन से धम्म» (std dhammaṃ, the mind-object)",
     r"आँख से दृश्य रूप देखकर|कान से ध्वनि सुनकर|नाक से गंध सूँघकर|जीभ से स्वाद चखकर|शरीर से स्प्रष्टव्य|मन से मन का विषय जानकर",
     lambda m: {"आँख से दृश्य रूप देखकर": "चक्षु से दृश्य रूप देखकर", "कान से ध्वनि सुनकर": "श्रोत्र से ध्वनि सुनकर",
                "नाक से गंध सूँघकर": "घ्राण से गंध सूँघकर", "जीभ से स्वाद चखकर": "जिह्वा से स्वाद चखकर",
                "शरीर से स्प्रष्टव्य": "काय से स्प्रष्टव्य", "मन से मन का विषय जानकर": "मन से धम्म जानकर"}[m.group(0)], 18),
    # ---- the remaining std terms the swap had no Pāli-anchored family for (adherence on stage 2, read by eye)
    ("^4-116 4-117", "term", "*thero* «स्थविर» (std), not «वरिष्ठ»", r"वरिष्ठ", "स्थविर", 5),
    ("^4-116 4-117", "term", "*majjhimo* «मध्यम» (std), said of cloth and of a monk: «बीच की अवस्था का» → «मध्यम अवस्था का»",
     r"बीच की अवस्था का", "मध्यम अवस्था का", 4),
    ("^4-177", "term", "*abbhokāso pabbajjā* «प्रव्रज्या खुला आकाश है» (std pabbajjā प्रव्रज्या; anagāriyaṃ «बेघर जीवन» stays)",
     r"बेघर जीवन खुला आकाश है", "प्रव्रज्या खुला आकाश है", 1),
    ("^4-178", "term", "*evaṃ pabbajito samāno* «इस प्रकार प्रव्रजित होकर» (std pabbajito प्रव्रजित)",
     r"इस प्रकार बेघर जीवन में प्रवेश करके", "इस प्रकार प्रव्रजित होकर", 1),
    ("^4-178 4-197", "term", "*methunā / methunaṃ* «मैथुन» (std), not «संभोग»", r"संभोग", "मैथुन", 2),
    (None, "term", "*abrahmacariyaṃ* «अब्रह्मचर्य» (std)", r"अपवित्र जीवन", "अब्रह्मचर्य", 1),
    (None, "term", "*brahmacariya* «ब्रह्मचर्य» (std; «ब्रह्मचर्य को प्रकाशित करना», «ब्रह्मचर्य में सहायता के लिए»), not «पवित्र जीवन»",
     r"पवित्र जीवन", "ब्रह्मचर्य", 21),
    (None, "term", "*kāmesu micchācāra* «कामों में मिथ्याचार» (std kāmesumicchācārī), not «दुराचार» (duccarita is दुराचरण)",
     r"कामों में दुराचार", "कामों में मिथ्याचार", 12),
    ("^4-199 4-201", "term", "*sallekhaṃ nissāya* «संलेख के कारण» (std), not «त्याग-वृत्ति»", r"त्याग-वृत्ति के कारण", "संलेख के कारण", 6),
    (None, "term", "*dhammavinayaṃ* «धम्म और विनय», *vinayavādī* «विनय के अनुसार बोलने वाला» (std vinaya विनय), not «अनुशासन»",
     r"धम्म और अनुशासन|अनुशासन के अनुसार", lambda m: m.group(0).replace("अनुशासन", "विनय"), 6),
    ("^4-M-9 4-98 4-124 4-125", "term", "*gūtha* «विष्ठा» (std; gūthakūpo «विष्ठा का गड्ढा»), not «मल» (*uccāra* «मल-मूत्र» in ^4-182 stays)",
     r"(?<![ऀ-ॿ])मल(?= जैसी| में पड़ा| का गड्ढा)", "विष्ठा", 5),
    ("^4-179", "term", "*kaṃsakūṭa* «काँसे की धोखाधड़ी» (std kaṃsa काँसा)", r"धातु की धोखाधड़ी", "काँसे की धोखाधड़ी", 1),
    ("^4-101 4-125", "term", "*upāyāsabahulo* «बहुत उपायास वाला» (std upāyāsa उपायास, bahulo बहुत), not «बहुत झुँझलाने वाला»",
     r"बहुत झुँझलाने वाला", "बहुत उपायास वाला", 6),
    ("^4-M-10 4-187", "term", "*cetosamatha* «चित्त का शमथ» (std cetosamathassa)", r"मन का शमथ", "चित्त का शमथ", 12),
    ("^4-M-10 4-187", "term", "*adhipaññādhammavipassanā* «उच्च प्रज्ञा से धम्मों की विपश्यना» (std dhammavipassanāya «धम्मों की विपश्यना»)",
     r"उच्च प्रज्ञा से चीज़ों की विपश्यना", "उच्च प्रज्ञा से धम्मों की विपश्यना", 12),
    (None, "term", "review #19 *kammanto / parikammāni / dūteyya / vena* «कार्य» (std), not «काम» (काम is *kāma*)",
     r"छिपकर काम करने|क्रूर काम करने|रोते हुए काम करते|दूत का काम|बाँस का काम करने", lambda m: m.group(0).replace("काम", "कार्य"), 7),
    ("^4-86 4-87", "term", "*kukkuccāyati* «कौकृत्य करना» (std), not «पछताना» (that is *vippaṭisārī*, ^4-M-11, ^4-191)",
     r"पर पछताता है|पर नहीं पछताता", lambda m: {"पर पछताता है": "पर कौकृत्य करता है", "पर नहीं पछताता": "पर कौकृत्य नहीं करता"}[m.group(0)], 4),
    ("^4-M-8 4-65", "term", "D37 *akkodhano* «अक्रोधी» (std), not «क्रोध न करने वाला»", r"क्रोध न करने वाला", "अक्रोधी", 3),
    ("^4-118", "term", "*asamāhito vibbhantacitto* «असमाहित, भटकते चित्त वाला» (std asamāhito, vibbhanta, citta)",
     r"अस्थिर, भटकते मन वाला", "असमाहित, भटकते चित्त वाला", 1),
    ("^4-119", "term", "*samāhito ekaggacitto* «समाहित, एकाग्र चित्त वाला» (std samāhito, ekagga)", r"स्थिर, समाहित मन वाला",
     "समाहित, एकाग्र चित्त वाला", 1),
    ("^4-M-9 4-101 4-102 4-103", "term", "D37 *arukūpamacitto / vijjūpamacitto / vajirūpamacitto* «… जैसे चित्त वाला» (std citta चित्त)",
     r"(घाव|बिजली|वज्र) जैसे मन वाला", r"\1 जैसे चित्त वाला", 9),
    ("^4-185 4-198", "term", "*cittaṃ kāmāsavāpi vimuccati* «उसका चित्त … मुक्त हो जाता है» (std citta)", r"उसका मन काम रूपी आस्रव",
     "उसका चित्त काम रूपी आस्रव", 2),
    ("^4-203", "term", "*vīriyaṃ kusalesu dhammesu* «कुशल धम्मों के विषय में वीर्य» (std), not «उत्साह»",
     r"कुशल धम्मों के विषय में उत्साह", "कुशल धम्मों के विषय में वीर्य", 6),
    # ---- adherence on stage 3 (161 misses): the real ones
    ("^4-164 4-165", "term", "*duppaṭipadā / suppaṭipadā / micchā- / sammāpaṭipadā* «बुरी / अच्छी / मिथ्या / सम्यक प्रतिपदा» (std paṭipadā, "
     "duppaṭipadāya; प्रतिपदा f), not «साधना-मार्ग» / «मार्ग»",
     r"बुरे साधना-मार्ग पर, मिथ्या मार्ग पर|अच्छे साधना-मार्ग पर, सम्यक मार्ग पर|“यह अच्छा साधना-मार्ग है” और “यह सम्यक मार्ग है”|"
     r"“यह बुरा साधना-मार्ग है” और “यह मिथ्या मार्ग है”",
     lambda m: {"बुरे साधना-मार्ग पर, मिथ्या मार्ग पर": "बुरी प्रतिपदा पर, मिथ्या प्रतिपदा पर",
                "अच्छे साधना-मार्ग पर, सम्यक मार्ग पर": "अच्छी प्रतिपदा पर, सम्यक प्रतिपदा पर",
                "“यह अच्छा साधना-मार्ग है” और “यह सम्यक मार्ग है”": "“यह अच्छी प्रतिपदा है” और “यह सम्यक प्रतिपदा है”",
                "“यह बुरा साधना-मार्ग है” और “यह मिथ्या मार्ग है”": "“यह बुरी प्रतिपदा है” और “यह मिथ्या प्रतिपदा है”"}[m.group(0)], 8),
    ("^4-121", "term", "*aññatra anukampā* «सिवाय अनुकम्पा के» (std anukampā; anuddayā दया stays), not «करुणा» (that is *karuṇā*)",
     r"सिवाय करुणा के", "सिवाय अनुकम्पा के", 1),
    ("^4-113 4-114 4-163", "term", "*kodho … anuseti* «क्रोध … मन में सोया रहता है» (std anuseti «सोया रहना»), not «बना रहना»",
     r"मन में बना रहता|मन में नहीं बना रहता|मन में बना नहीं रहता",
     lambda m: {"मन में बना रहता": "मन में सोया रहता", "मन में नहीं बना रहता": "मन में सोया नहीं रहता",
                "मन में बना नहीं रहता": "मन में सोया नहीं रहता"}[m.group(0)], 8),
    ("^4-187", "term", "*lokuttaramaggaṃ vā phalaṃ vā* «लोकोत्तर मार्ग या फल» (std lokuttaramaggassa)", r"संसार से परे का मार्ग",
     "लोकोत्तर मार्ग", 4),
    ("^4-183", "term", "*tato cuto* «वहाँ से च्युत होकर» (std cuto च्युत)", r"वहाँ से जीवन पूरा करके", "वहाँ से च्युत होकर", 2),
    # step 6 (review6 minor 5): the ^4-174 *ukkuṭikappadhāna* rule («प्रयास» → «प्रधान») is removed: an ascetic's practice, not
    # *sammappadhāna*, and प्रधान reads 'chief'; the backup's «उकड़ूँ बैठने के प्रयास में लगा रहता है» stays (the only padhāna swap)
    ("^4-136 4-137 4-138 4-139", "term", "*byāpannacitto / abyāpannacitto* «दुर्भावना भरे / रहित चित्त वाला» (std abyāpannacitto)",
     r"दुर्भावना (भरे|रहित) मन वाला", r"दुर्भावना \1 चित्त वाला", 4),
    ("^4-136 4-137 4-138 4-139", "agr", "*abhijjhālu* said of a person (m): «अभिध्यालु होता है / नहीं होता», not «होती»",
     r"अभिध्यालु (नहीं )?होती", r"अभिध्यालु \1होता", 4),
    ("^4-191", "term", "*cittaṃ paññañca bhāvetu* «चित्त और प्रज्ञा का विकास करें» (std cittaṃ paññaṃ)", r"मन और प्रज्ञा",
     "चित्त और प्रज्ञा", 4),
    ("^4-199 4-201", "term", "*ummādā cittavikkhepā* «पागलपन और चित्त की विक्षिप्तता के कारण» (std citta, vikkhepā)",
     r"मन की विक्षिप्तता", "चित्त की विक्षिप्तता", 2),
    ("^4-144 4-145 4-146 4-147", "term", "*kāyakamma* «काय के … कम्म» (std kāya, compound member)", r"शरीर के (दोषपूर्ण|निर्दोष) कम्म",
     r"काय के \1 कम्म", 4),
    ("^4-182 4-198", "term", "*anuddhato viharati* «अशांत न होकर … रहता है» (std uddhato अशांत), not «औद्धत्य से रहित»",
     r"वह औद्धत्य से रहित, भीतर", "वह अशांत न होकर, भीतर", 2),
    ("^4-94", "agr", "*tathāgatappaveditaṃ dhammavinayaṃ savaṇāya* «तथागत द्वारा बताए गए धम्म और विनय को» (oblique before को)",
     r"बताया गया धम्म और विनय को", "बताए गए धम्म और विनय को", 4),
    # ---- the word diff of ch 5-11 (swap slips) and agrscan.py
    ("^4-156", "agr", "*tathārūpāya parisāya* «ऐसी सभा में» (सभा f; the swap's «ऐसी शिक्षा» → «ऐसे धम्म» rule caught it)",
     r"ऐसे सभा में", "ऐसी सभा में", 4),
    (None, "agr", "*saṃkhittena bhāsitassa* «संक्षेप में कही गई बात» (बात f; a swap slip)", r"कहे गए बात", "कही गई बात", 1),
    ("^4-104 4-105 4-106 4-192 4-203", "agr", "*kaṇhasukkasappaṭibhāge / ekantakāḷakehi … dhammehi* «काले और उजले … धम्मों», «पूरी तरह काले, "
     "अकुशल धम्मों» (धम्म m; the swap left the f of «अवस्थाओं»)",
     r"काली और उजली|पूरी तरह काली, अकुशल", lambda m: m.group(0).replace("काली", "काले").replace("उजली", "उजले"), 5),
    ("^4-191", "agr", "*yatthassa te pāpakā akusalā dhammā* «जिसमें उसके वे बुरे और अकुशल धम्म» (धम्म m; dhscan2.py)", r"उसकी वे बुरे",
     "उसके वे बुरे", 1),
    ("^4-191", "term", "*anupubbena āsavānaṃ khayaṃ pāpuṇanti* «धीरे-धीरे आस्रवों के क्षय तक पहुँच जाते हैं» (std khayaṃ क्षय)",
     r"आस्रवों के नष्ट होने तक", "आस्रवों के क्षय तक", 1),
    # step 6 (review6 minor 9): the ^4-168 *dubbaṇṇo* rule («कुरूप» → «बदरंग», std line 889) is removed: बदरंग is a Persian loan;
    # the backup's «वह कुरूप, देखने में अप्रिय» stays (termbase proposal: dubbaṇṇo कुरूप)
    ("^4-139", "term", "*parañca anabhijjhāya samādapeti* «दूसरे को भी अनभिध्या के लिए प्रेरित करता है» (std anabhijjhāya अनभिध्या)",
     r"दूसरे को भी अभिध्या न करने के लिए", "दूसरे को भी अनभिध्या के लिए", 1),
    # ---- step 6 (review6-hi.md, fix6-brief.md, 2026-12-04): kind fix6
    ("^4-82", "fix6", "major: *Atthi dinnaṃ, atthi yiṭṭhaṃ, atthi hutaṃ* «दान है, यज्ञ है, आहुति है», the counterpart of D40's "
     "«दान नहीं है, यज्ञ नहीं है, आहुति नहीं है» (^4-62); the rest of ^4-82 already mirrors it («यह लोक है, परलोक है …»)",
     r"दान देना व्यर्थ नहीं है, यज्ञ व्यर्थ नहीं है, आहुति व्यर्थ नहीं है", "दान है, यज्ञ है, आहुति है", 1),
    ("^4-203", "fix6", "minor 2: *tassa taṃ vīriyaṃ* «उसका वह वीर्य» (std vīriya; the same paragraph's «वीर्य (वीरिय) अच्छा है»)",
     r"उसका वह उत्साह", "उसका वह वीर्य", 2),
    ("^4-185 4-198", "fix6", "minor 3: *vimuttasmiṃ vimuttamiti ñāṇaṃ* (of *cittaṃ vimuccati*) «ज्ञान होता है कि चित्त मुक्त हो गया» "
     "(std citta; no *mano* in the Pāli)", r"ज्ञान होता है कि मन मुक्त हो गया", "ज्ञान होता है कि चित्त मुक्त हो गया", 2),
    ("^4-182 4-198", "fix6", "minor 3: *tiṇṇavicikiccho viharati akathaṃkathī kusalesu dhammesu* «दुविधा से रहित होकर रहता है» "
     "(no *citta* / *mano* in the Pāli)", r"दुविधा से रहित मन के साथ रहता है", "दुविधा से रहित होकर रहता है", 2),
    ("^4-91 4-124", "fix6", "minor 4: *abrahmacārī brahmacāripaṭiñño* «ब्रह्मचर्य का पालन न करते हुए भी ब्रह्मचर्य-पालन का दावा करने "
     "वाला» (as ^4-177, ^4-188 «ब्रह्मचर्य का पालन करता है»)", r"ब्रह्मचर्य न जीते हुए भी ब्रह्मचर्य जीने का दावा",
     "ब्रह्मचर्य का पालन न करते हुए भी ब्रह्मचर्य-पालन का दावा", 2),
    ("^4-178", "fix6", "minor 4: *brahmacārī hoti* «वह ब्रह्मचारी होता है»", r"वह ब्रह्मचर्य जीने वाला होता है", "वह ब्रह्मचारी होता है", 1),
    ("^4-185 4-198", "fix6", "minor 4: *vusitaṃ brahmacariyaṃ* «ब्रह्मचर्य पूरा हो चुका»", r"ब्रह्मचर्य जी लिया गया",
     "ब्रह्मचर्य पूरा हो चुका", 2),
    ("^4-7", "fix6", "minor 8: *cetayati* «बनाए रखने की बार-बार संचेतना» (संचेतना f)", r"बनाए रखने का बार-बार संचेतना",
     "बनाए रखने की बार-बार संचेतना", 2),
    (None, "fix6", "minor 10: *aṭṭha vimokkhe kāyena phusitvā viharati*: the plain's gloss «(स्वयं अनुभव करके)» after «काय से "
     "स्पर्श करके» goes (not in the Pāli; the कायसाक्षी note says what the phrase means)",
     r"(काय से स्पर्श करके(?: \ue000\d+\ue001)?) \(स्वयं अनुभव करके\)", r"\1", 10),
]
# raw rules (inside the editorial variant brackets, which apply() masks): (block ids, description, regex, replacement, expected)
RAW = [("4-51", "fix6 minor 14: ^4-51 variant note «खुद्दक-विभंग» → «खुद्दक-विभङ्ग» (D16 spelling)", r"विभंग", "विभङ्ग", 1)]


def apply(data, log):
    errors = []
    for ch_, kind, desc, rx, rep, exp in FIXES:
        rx_ = re.compile(rx, re.S) if isinstance(rx, str) else rx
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
        if exp is None:
            errors.append(f"rework (count not frozen) {desc[:50]}: {n}")
    for ids_, desc, rx, rep, exp in RAW:
        n = 0; ids = []
        for ch, bl, _ in data:
            for b in bl:
                if b[0] in ids_.split():
                    b[1], k = re.subn(rx, rep, b[1])
                    if k: n += k; ids.append(b[0])
        log.append(("raw", "fix6" if desc.startswith("fix6") else "raw", desc, n, exp, ids))
        if n != exp:
            errors.append(f"rework raw {desc[:50]}: {n} != {exp}")
    return errors
