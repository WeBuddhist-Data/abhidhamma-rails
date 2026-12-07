"""pi-4 Hindi (Puggalapaññatti) on the plain profile with pi-1's renderings (pi-2's, then pi-3's where pi-1 lacks the
term), as changes to the std pi-4 swap rules (../hi/swap_rules.py) and rework (../hi/rework.py), run by rerun.py --pi1 from
the plain chapters (../backup-hi-text/). Adapted from ../../pi-3-std-terms/plain-fix/pi1_rules.py (copied, not imported).
pi-3 = its plain-profile version in ../../pi-3-std-terms/plain-out/ (approved 2026-12-06, plain-approval.md).
DRAFT (Phase A, 2026-12-06): the verdicts marked «choice» in famcmp.tsv wait for the user's approval.

Looked up with lk.py / famsub.py (famsub.tsv: per substitution, blocks of pi-1 / pi-2 / pi-3 with the std or the plain word).
DROP: the family is not run, so the plain wording stays (= pi-1's / pi-2's rendering, or no earlier book has the term and the
plain wording is not a meaning error).
REWRITE: the family runs with pi-1's (pi-2's) form instead of the std one.
"""
import re
import swap_rules as SR
from common import W, E, L

DROP = {
    # titles as in use (no bracket gloss); paññatti: the plain विवरण, the word of the title (choice)
    "Puggalapaññatti (D35 title)", "X-puggalapaññatti (D38 chapter headings)", "paññatti (D35)",
    # person types no earlier book has: the plain's descriptions (none a meaning error)
    "samayavimutta (D37)", "asamayavimutta (D37)", "gotrabhū (D37, review #7)", "ubhatobhāgavimutta (D37)",
    "paññāvimutta (D37)", "saddhāvimutta (D37)", "diṭṭhippatta (D37)", "dhammānusārī (D37)", "saddhānusārī (D37)",
    "paccekasambuddha",
    # pi-1 / pi-2 keep the plain word
    "arahatta",                    # pi-1 / pi-2 «अर्हत्-पद»
    "niyata (D47)", "aniyata (D47)",   # pi-1 निश्चित / अनिश्चित (dhammas); the plain «निश्चित नियति वाला» for persons (choice)
    "vimokkha",                    # pi-1 «मुक्ति-अवस्था» (pi-2 विमोक्ष; choice)
    "paññāvimutti (review #8)",    # pi-2 «प्रज्ञा द्वारा मुक्ति» (beside «चेतोविमुक्ति», as pi-2)
    "samudaya", "nirodha",         # pi-1 / pi-2 / pi-3 उत्पत्ति, अंत
    "kāma",                        # pi-1 / pi-2 «इन्द्रिय-सुख» (the spelling इन्द्रिय: rework)
    "abhiññā",                     # pi-1 / pi-2 «उच्च ज्ञान»
    "pamāda (D44)",                # pi-2 लापरवाही
    "domanassa", "somanassa",      # pi-1 / pi-2 / pi-3 उदासी, प्रसन्नता
    "vimutti",                     # pi-1 मुक्ति (pi-2 विमुक्ति; choice)
    "anusaya",                     # pi-1 / pi-2 «सुप्त प्रवृत्ति»
    "sampajāna",                   # pi-1 / pi-2 «स्पष्ट समझ रखते हुए»
    "vītarāga",                    # pi-2 both «राग से मुक्त» and «राग से रहित»; the plain kept (choice)
}
CHANGED = []
# families whose count differs from the std frozen count (expected.py) because of a verdict here
FAM_EXP = {
    "sati": 28,                    # the «सजग» sub not run (−5)
    "abhijjhā": 14,                # «लालची» kept (−4)
    "dhamma (Teaching)": 90,       # +10: dhammānusārī kept plain, its «शिक्षा का अनुसरण» now «धम्म का अनुसरण» (pi-1 dhamma)
}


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
        if k == "samāpatti":            # pi-1 «ध्यान-अवस्था» (pi-1 f37), not the std समापत्ति
            r = _new(r, [("ध्यान-उपलब्धियों", "ध्यान-अवस्थाओं"), ("ध्यान-उपलब्धियाँ", "ध्यान-अवस्थाएँ"), ("ध्यान-उपलब्धि", "ध्यान-अवस्था")])
        elif k == "cakkhundriya":       # pi-1 / pi-3 «आँख-इन्द्रिय»
            r = _new(r, [("आँख की इंद्रिय", "आँख-इन्द्रिय")])
        elif k == "dukkhanirodhagāminī paṭipadā":   # pi-1 / pi-2 «दुःख के अंत की ओर ले जाने वाला प्रगति का ढंग»
            r = _new(r, [("(दुःख|आस्रवों|मैलों) के अंत की ओर ले जाने वाला मार्ग", r"\1 के अंत की ओर ले जाने वाला प्रगति का ढंग")])
        elif k == "sati":               # pi-2 keeps सजग for *sato / satimā*: only the noun स्मृति (pi-1)
            r = _new(r, [r.subs[0]])
        elif k == "abhijjhā":           # the noun अभिध्या (pi-1); *abhijjhālu* «लालची» kept (no earlier book has it; choice)
            r = _new(r, [r.subs[0]])
        elif k == "sammā (diṭṭhi)":     # *diṭṭhippatta* (plain «सही दृष्टि तक पहुँचा हुआ», kept) has no *sammā*
            r = _new(r, [(re.compile(r.subs[0][0].pattern.replace("(?= दृष्टि|", "(?= दृष्टि(?! तक)|")), r.subs[0][1])])
        elif k == "sampajañña":         # the plain «स्पष्ट समझ रखने वाला» (*sampajāno*, kept) is not *sampajañña*
            r = _new(r, [(re.compile(r.subs[0][0].pattern + "(?! (?:न )?रख)"), r.subs[0][1])])
        if k in FAM_EXP:
            r.expected = FAM_EXP[k]; CHANGED.append(k)
        out.append(r)
    return out


# the mātikā lists as pi-1 / pi-3 plain (pi-3 plain-out track: «आँख का आयतन …», «आँख से होने वाले विज्ञान की धातु», «आँख-इन्द्रिय»)
M3 = ("आँख का आयतन, दृश्य रूप का आयतन, कान का आयतन, ध्वनि का आयतन, नाक का आयतन, गंध का आयतन, जीभ का आयतन, "
      "स्वाद का आयतन, शरीर का आयतन, स्प्रष्टव्य का आयतन, मन का आयतन, धम्मों का आयतन;")
M4 = ("उसमें अठारह धातुएँ आती हैं – आँख की धातु, दृश्य रूप की धातु, आँख से होने वाले विज्ञान की धातु, कान की धातु, ध्वनि की "
      "धातु, कान से होने वाले विज्ञान की धातु, नाक की धातु, गंध की धातु, नाक से होने वाले विज्ञान की धातु, जीभ की धातु, "
      "स्वाद की धातु, जीभ से होने वाले विज्ञान की धातु, शरीर की धातु, स्प्रष्टव्य की धातु, शरीर से होने वाले विज्ञान की धातु, "
      "मन की धातु, धम्मों की धातु, मन से होने वाले विज्ञान की धातु;")
M6 = ("इन्द्रियों के विवरण में क्या-क्या आता है? उसमें बाईस इन्द्रियाँ आती हैं – आँख-इन्द्रिय, कान-इन्द्रिय, नाक-इन्द्रिय, "
      "जीभ-इन्द्रिय, शरीर-इन्द्रिय, मन-इन्द्रिय, स्त्रीत्व-इन्द्रिय, पुरुषत्व-इन्द्रिय, जीवितेन्द्रिय, सुख-इन्द्रिय, "
      "दुःख-इन्द्रिय, प्रसन्नता-इन्द्रिय, उदासी-इन्द्रिय, उपेक्षा-इन्द्रिय, श्रद्धा-इन्द्रिय, वीर्य-इन्द्रिय, स्मृति-इन्द्रिय, "
      "समाधि-इन्द्रिय, प्रज्ञा-इन्द्रिय, “जो अब तक नहीं जाना उसे मैं जान लूँगा” की इन्द्रिय, पूर्ण ज्ञान की इन्द्रिय, पूर्ण ज्ञान "
      "पा चुके की इन्द्रिय; इन्द्रियों के विवरण में इतना ही आता है।")

# rework items not run (matched by the start of their description), with the reason (famcmp.tsv / the report list them)
REWORK_DROP = {
    "D35 ^4-M-1 *Cha paññattiyo*": "paññatti stays विवरण (m)",
    "the Pure Abodes in the pi-2": "no earlier Hindi book has them; the plain अतप / सुदर्श / सुदर्शी kept (choice)",
    "the Pure Abodes:": "as above",
    "meaning #15 *cuto*": "pi-1 «प्राणियों के मरने और जन्म लेने का ज्ञान» (= the plain); *cuto* stays «जीवन पूरा करके» (choice)",
    "meaning #15 *cutūpapātañāṇāya*": "pi-1 «मरने और जन्म लेने का ज्ञान» = the plain",
    "meaning #15 *cavamāne": "pi-1 मरना",
    "*tato cuto*": "pi-1 मरना; the plain «जीवन पूरा करके»",
    "*paññāpāsādo*": "pi-1 «प्रज्ञा रूपी महल» = the plain",
    "*paḷāso*": "pi-2 «बराबरी की होड़» = the plain",
    "*paḷāsāhāro*": "follows paḷāsa (plain)",
    "*yugaggāho*": "follows paḷāsa (plain बराबरी)",
    "*maccharī / maccharino*": "the person adjective: no earlier book has it; the plain कंजूस kept (choice)",
    "*avivaraṇā*": "a loan change only (साफ़-साफ़); the plain profile has no loans stage",
    "*asaraṇatā / saraṇatā*": "pi-1 / pi-2 «याद रखना» in the sati list = the plain",
    "*sampajānakārī*": "काम no longer collides with *kāma* (इन्द्रिय-सुख); the plain verb kept",
    "*vusitaṃ brahmacariyaṃ* «ब्रह्मचर्य जी लिया गया»": "pi-1 / pi-2 «पवित्र जीवन» (choice)",
    "*thero*": "no earlier book; the plain वरिष्ठ (choice)",
    "*majjhimo*": "no earlier book; the plain «बीच की अवस्था» (choice)",
    "*abbhokāso pabbajjā*": "no earlier book; the plain «बेघर जीवन» (choice)",
    "*evaṃ pabbajito samāno*": "no earlier book; the plain (choice)",
    "*methunā / methunaṃ*": "no earlier book; the plain संभोग (choice)",
    "*abrahmacariyaṃ*": "pi-1 / pi-2 «पवित्र जीवन»: the plain «अपवित्र जीवन»",
    "*brahmacariya* «ब्रह्मचर्य»": "pi-1 / pi-2 «पवित्र जीवन» (choice)",
    "*sallekhaṃ nissāya*": "no earlier book; the Hindi plain «त्याग-वृत्ति» is not the Marathi meaning error (choice)",
    "*dhammavinayaṃ*": "pi-2 «धम्म और अनुशासन» = the plain",
    "*upāyāsabahulo*": "pi-1 upāyāsa निराशा, but *upāyāsabahulo* (an angry man) keeps the plain «बहुत झुँझलाने वाला» (choice)",
    "review #19 *kammanto": "काम no longer collides with *kāma* (इन्द्रिय-सुख)",
    "*kukkuccāyati*": "pi-1 has only the noun कौकृत्य; the verb keeps the plain पछताना (choice)",
    "D37 *akkodhano*": "no earlier book; the plain «क्रोध न करने वाला» (choice)",
    "*duppaṭipadā": "pi-1 paṭipadā «प्रगति का ढंग» only in set phrases; the plain «साधना-मार्ग» kept here (choice)",
    "*kodho … anuseti*": "anusaya stays «सुप्त प्रवृत्ति» (pi-1 / pi-2); the plain «मन में बना रहता»",
    "*abhijjhālu* said of a person": "abhijjhālu stays लालची (see the agreement rule added below)",
    "*kāyakamma*": "pi-2 «शरीर का दुराचरण» (kāya-): the plain «शरीर के … कम्म»",
    "minor 4: *abrahmacārī": "पवित्र जीवन: the plain verb जीना fits (choice)",
    "minor 4: *brahmacārī hoti*": "as above",
    "minor 4: *vusitaṃ": "as above",
    "धम्म m: «… जैसा बुरा": "0 here: domanassa stays उदासी (f), so the line reads «जैसी बुरी …»; replaced below",
    "D35 ^4-M-1 *indriyapaññatti*": "replaced below (विवरण)",
    "*cittaṃ kāmāsavāpi vimuccati*": "replaced below (pi-1's āsava names)",
    "^4-M-3 the twelve": "replaced below (pi-1 list)",
    "^4-M-4 the eighteen": "replaced below (pi-1 list)",
    "^4-M-6 the twenty-two": "replaced below (pi-1 list)",
    "review #11 *aṭṭha vimokkhe": "replaced below (मुक्ति-अवस्था)",
    "third jhāna": "replaced below (pi-1 काया)",
    "*samāhite citte": "replaced below (कार्य-योग्य → the plain «काम करने योग्य»)",
    "the sense-door formula": "replaced below (the organs plain, as pi-1)",
    "*kāmesu micchācāra*": "replaced below (pi-2 «इन्द्रिय-सुखों में मिथ्याचार»)",
    "the moha list (^4-60)": "replaced below (anusaya stays «सुप्त प्रवृत्ति», f)",
    "*tathāgatappaveditaṃ": "replaced below (अनुशासन)",
    "minor 10: *aṭṭha": "replaced below (मुक्ति-अवस्था, काय)",
    "the spelling इन्द्रिय": "replaced below (count with kāma kept plain)",
}
USED = set()
# std rework items kept whose count changes with the verdicts here
REWORK_EXP = {
    "धम्म is m: «बुरी और अकुशल": 19,    # +6: «अभिध्या और उदासी जैसी बुरी और अकुशल धम्म» (^4-182 …), see the item added below
    "*paññindriyaṃ / saddhindriyaṃ": 10,  # +3: the M-6 list now runs after it (the pi-1 list item below)
}


def patch_rework(rework):
    out = []
    for item in rework.FIXES:
        desc = item[2]
        hit = [p for p in REWORK_DROP if desc.startswith(p)]
        if hit:
            USED.add(hit[0]); continue
        ex = [p for p in REWORK_EXP if desc.startswith(p)]
        if ex:
            item = item[:5] + (REWORK_EXP[ex[0]],)
        out.append(item)
    unused = set(REWORK_DROP) - USED
    if unused:
        raise SystemExit(f"REWORK_DROP entries that match no item: {sorted(unused)}")
    N = r"(?![" + L + r"])"
    B = r"(?<![" + L + r"])"
    T, F = "term", "formula"
    new = [
        ("^4-M-1", F, "pi-1 ^4-M-1 *indriyapaññatti*: «इन्द्रियों का विवरण» (pi-1 इन्द्रिय; paññatti stays विवरण)",
         r"क्षमताओं का विवरण", "इन्द्रियों का विवरण", None),
        ("^4-M-3", F, "pi-1 ^4-M-3 the twelve āyatanas as pi-1 / pi-3 plain (आँख, कान …; «धम्मों का आयतन»)",
         r"आँख का आयतन, दृश्य रूप का आयतन, .*?मन के विषयों का आयतन;", M3, None),
        ("^4-M-4", F, "pi-1 ^4-M-4 the eighteen dhātus as pi-3 plain («अठारह धातुएँ आती हैं», «आँख से होने वाले विज्ञान की धातु»)",
         r"उसमें अठारह धातु आते हैं – .*?मन के विज्ञान की धातु;", M4, None),
        ("^4-M-6", F, "pi-1 ^4-M-6 the twenty-two indriyas as pi-3 plain («आँख-इन्द्रिय» …, प्रसन्नता- / उदासी-इन्द्रिय)",
         r"क्षमताओं के विवरण में क्या-क्या आता है\? .*?क्षमताओं के विवरण में इतना ही आता है।", M6, None),
        ("^4-M-5", F, "pi-2 / pi-3 the truth names «उत्पत्ति / अंत / मार्ग का सत्य» (plain «दुःख की उत्पत्ति / दुःख के अंत (के मार्ग) का सत्य»)",
         r"दुःख (?:की उत्पत्ति|के अंत(?: के मार्ग)?) (?=(?:का|के) सत्य)",
         lambda m: "उत्पत्ति " if "उत्पत्ति" in m.group(0) else "मार्ग " if "मार्ग" in m.group(0) else "अंत ", None),
        (None, "meaning", "review #11 *aṭṭha vimokkhe kāyena phusitvā*: «मुक्ति-अवस्थाओं को काय से छूकर» (kāyena = the aṭṭhakathā's "
         "nāmakāya, not the physical body; vimokkha pi-1 «मुक्ति-अवस्था»)", r"मुक्ति-अवस्थाओं को शरीर से छूकर",
         "मुक्ति-अवस्थाओं को काय से छूकर", None),
        (None, "fix6", "minor 10 (plain): the plain's gloss «(स्वयं अनुभव करके)» after «काय से छूकर» goes (not in the Pāli)",
         r"(काय से छूकर(?: \d+)?) \(स्वयं अनुभव करके\)", r"\1", None),
        ("^4-183 4-198", T, "third jhāna *sukhañca kāyena paṭisaṃvedeti*: «काया से सुख का अनुभव» (pi-1 / pi-2)",
         r"शरीर से सुख का अनुभव", "काया से सुख का अनुभव", None),
        (None, T, "*samāhite citte … vigatūpakkilese*: «जब उसका चित्त … मलिनता से रहित …» (citta pi-1; upakkilesa pi-2 मलिनता; "
         "*kammaniye* the plain «काम करने योग्य»)", r"जब उसका मन इस प्रकार समाहित, परिशुद्ध, उजला, निर्दोष, मैल से रहित",
         "जब उसका चित्त इस प्रकार समाहित, परिशुद्ध, उजला, निर्दोष, मलिनता से रहित", None),
        (None, T, "the sense-door formula: *manasā dhammaṃ* «मन से धम्म जानकर» (pi-1 dhamma, the mind-object); the organs "
         "stay आँख / कान / नाक / जीभ / शरीर (pi-1)", r"मन से मन का विषय जानकर", "मन से धम्म जानकर", None),
        (None, T, "*kāmesu micchācāra* «इन्द्रिय-सुखों में मिथ्याचार» (pi-2)", r"इ(?:ं|न्)द्रिय-सुखों में दुराचार",
         "इन्द्रिय-सुखों में मिथ्याचार", None),
        (None, "agr", "the moha list (^4-60): ओघ, योग m (pi-1 «अविद्या का ओघ, अविद्या का योग»); «अविद्या की सुप्त प्रवृत्ति» f",
         r"अविद्या की (ओघ|योग)(?![" + L + "])", r"अविद्या का \1", None),
        ("^4-94", "agr", "*tathāgatappaveditaṃ dhammavinayaṃ savaṇāya* «तथागत द्वारा बताए गए धम्म और अनुशासन को» (oblique)",
         r"बताया गया धम्म और अनुशासन को", "बताए गए धम्म और अनुशासन को", None),
        (None, T, "the spelling इन्द्रिय (pi-1), not इंद्रिय (also in «इन्द्रिय-सुख», kāma, pi-1 / pi-2)", B + r"इंद्रिय",
         "इन्द्रिय", None),
        (None, "agr", "*abhijjhādomanassā pāpakā akusalā dhammā*: «अभिध्या और उदासी जैसे बुरे और अकुशल धम्म» (धम्म m; उदासी pi-1)",
         r"जैसी बुरे और अकुशल धम्म", "जैसे बुरे और अकुशल धम्म", None),
        ("^4-185 4-198", T, "*kāmāsavāpi / bhavāsavāpi / avijjāsavāpi cittaṃ vimuccati*: «उसका चित्त इन्द्रिय-सुखों के आस्रव से …, भव के "
         "आस्रव से …, अविद्या के आस्रव से …» (pi-1 «इन्द्रिय-सुखों का आस्रव, भव का आस्रव, … अविद्या का आस्रव»; citta चित्त)",
         r"उसका मन इन्द्रिय-सुख रूपी आस्रव|(भव|अविद्या) रूपी आस्रव",
         lambda m: (m.group(1) + " के आस्रव") if m.group(1) else "उसका चित्त इन्द्रिय-सुखों के आस्रव", None),
    ]
    # frozen counts of the added items (first run 2026-12-06, every hit read in out-pi1/)
    NEW_EXP = [1, 1, 1, 1, 3, 10, 10, 1, 4, 3, 12, 2, 4, 43, 6, 6]
    assert len(NEW_EXP) == len(new), (len(NEW_EXP), len(new))
    new = [x[:5] + (e,) for x, e in zip(new, NEW_EXP)]
    rework.FIXES[:] = out + new
