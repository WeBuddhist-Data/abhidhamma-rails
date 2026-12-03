"""Changes to the colleague's rework (../mr/rework.py: FIXES, FIX6) and final-scan fixes (../mr/postfix.py) for Marathi pi-1's
renderings (pi1_rules_mr.py), the Hindi pi-2 way (../plain-fix/pi1_rules.py: REWORK_DROP, the adapted fixes).
The rework runs while the oblique sense-consciousness phrases are compacted (pi1_rules_mr.compact), so patterns written
here for them produce the plain text directly."""
import re
import postfix_rules

# fixes for wording the dropped families made; with pi-1's wording there is nothing to fix
REWORK_DROP = (
    "D16 the title", "D16 / fix 25: the colophon",     # the title is the translated name only (user, 2026-12-02): «विश्लेषण»
    "kāmesu kāmacchando / bhavesu bhavacchando",       # chanda stays इच्छा (f): «जी इन्द्रियसुखांविषयीची इच्छा», «जी भवाविषयीची इच्छा»
)
FIX6_DROP = (
    "^2-796 (ख)",                       # samudaya / fourth truth: the plain «उत्पत्ती» f, «… नेणारा मार्ग» m already agree
    "^2-816: «प्राण्यांची आसक्तीचा", "^2-816: anuseti",   # anusaya stays सुप्त प्रवृत्ती (f): «प्राण्यांची आसक्तीची सुप्त प्रवृत्ती जडून राहते»
    "number of नामरूप, षडायतन, जरामरण", "number of जरामरण",   # pi-1 «नाम आणि रूप», «सहा आयतने», «वार्धक्य आणि मृत्यू» (plural, as the plain)
    "^2-953 (D15b)",                    # kāya (organ) stays शरीर
    "^2-166 (D15b)",                    # «आघात करणाऱ्या शरीराने», as pi-1 ^1-612 (Hindi dropped its ^2-166 fix too)
    "^2-832 … (D20", "^2-U51 … (D20", "^2-U51, ^2-U52, ^2-U70",   # māna stays अहंकार (as Hindi D20)
)
POSTFIX_SKIP = {
    "चुकीच्या दृष्टीचा अनुशय", "संज्ञा व अनुभूतीचा निरोध", "संज्ञा व अनुभूतीच्या निरोध",   # replaced below (pi-1 forms)
    "सर्व इन्द्रियसुखांनी समृद्ध",          # kāma stays इन्द्रियसुख (Hindi: «सभी इन्द्रिय-सुखों से समृद्ध»)
}
POSTFIX_NEW = [
    ("*", "चुकीच्या दृष्टीची सुप्त प्रवृत्ती", "मिथ्या दृष्टीची सुप्त प्रवृत्ती", 2, "diṭṭhānusayo: micchā = मिथ्या (pi-1 «मिथ्या दृष्टी»), anusaya = सुप्त प्रवृत्ती"),
    ("16-*", "संज्ञा व अनुभूतीचा लोप", "संज्ञा व अनुभवाचा लोप", 1, "saññāvedayitanirodha; vedayita = अनुभव (as Hindi «संज्ञा और अनुभव के अंत»)"),
    ("*", "विज्ञानाचा धातू चालते", "विज्ञानाचा धातू चालतो", 10, "manoviññāṇadhātu pavattati: धातू m (the colleague's agreement slip, kept from the plain «तत्त्व चालते»)"),
    ("16-*", "संज्ञा व अनुभूतीच्या लोपा", "संज्ञा व अनुभवाच्या लोपा", 2, "the same, oblique"),
]


def patch(rework):
    # subjfix: 9 fewer forms than the colleague's 1593, read (subjcmp.py): ^2-811 «… नेणारा मार्ग» stays m (the plain; not प्रतिपदा f);
    # ^2-121, ^2-161 «होणारे विज्ञान … दुःखासह असलेली असते» is made n by the adapted ^2-121 fix6 rule below (6 forms)
    rework.SUBJ_EXPECTED = 1584
    out = []
    for f in rework.FIXES:
        kind, desc, rx, rep, exp, blocks = f
        if desc.startswith(REWORK_DROP):
            continue
        if desc.startswith("D25 agati"):                       # chanda stays इच्छा: «इच्छेमुळे अयोग्य गतीने जातो»
            rx = r"(इच्छे|छन्दा|द्वेषा|मोहा|भीती)च्या अयोग्य गतीने"; exp = 4
        elif desc.startswith("D15b consciousness in one word"):   # pi-1 «डोळ्याद्वारे होणाऱ्या विज्ञानाने जाणता येणारे रूप»
            rx = r"(?<![ऀ-ॿ])(डोळ्या|काना|नाका|जिभे|शरीरा)च्या विज्ञानाने"; rep = r"\1द्वारे होणाऱ्या विज्ञानाने"; exp = 15
        elif desc.startswith("the kāma definition"):           # «X हे इन्द्रियसुख» agrees already; label «“इन्द्रियसुखे”» stays; fix 7 only
            rx = r"संकल्प-आसक्ती हे इन्द्रियसुख"; rep = "संकल्प व आसक्ती हे इन्द्रियसुख"; exp = 1
        elif desc.startswith("^2-367: «कामच्छन्द"):             # «इन्द्रियसुखांची इच्छा कशी …» (f) agrees already: only विचिकित्सा
            exp = 9
        elif desc.startswith("sotadhātuvisuddhi"):             # pi-1 «कानाचा धातू»
            rep = "कानाच्या धातूच्या शुद्धीचे"
        out.append((kind, desc, rx, rep, exp, blocks))
    # bhavadiṭṭhi / vibhavadiṭṭhi, as Marathi pi-1 «भव कायम राहतो ही दृष्टी», «भव नष्ट होतो ही दृष्टी» (the vibhava rewrite reaches
    # only «… होते ही दृष्टी»; the plain «अस्तित्व» stayed in the bhavadiṭṭhi and the oblique «… या दृष्टीवर»)
    out.append(("meaning", "pi-1 2026-12-02: «अस्तित्व कायम राहते / नष्ट होते ही (या) दृष्टी» → «भव कायम राहतो / नष्ट होतो …» (bhavadiṭṭhi, vibhavadiṭṭhi)",
                r"अस्तित्व (कायम राह|नष्ट हो)ते (ही|या) दृष्टी", lambda m: "भव " + m.group(1) + "तो " + m.group(2) + " दृष्टी", 7, None))
    rework.FIXES[:] = out
    out = []
    for f in rework.FIX6:
        desc, pat, rep, exp, blocks, prx, raw = f
        if desc.startswith(FIX6_DROP):
            continue
        if desc.startswith("major 4, ^2-1031: a singular इन्द्रिय"):
            pat = pat.replace("दौर्मनस्य-इन्द्रिय", "खिन्नता-इन्द्रिय"); exp = 18
        elif desc.startswith("^2-121, ^2-220 (×2)"):          # «डोळ्याद्वारे … शरीराद्वारे होणारे विज्ञान काही सुखासह असलेले असते, काही दुःखासह असलेली असते»
            pat = r"(?<=विज्ञान काही सुखासह असलेले असते, काही दुःखासह )असलेली असते"; exp = 6
        elif desc.startswith("^2-546, ^2-552, ^2-595"):       # दौर्मनस्य → खिन्नता (f), «ही खिन्नता» is right already
            exp = 5
        elif desc.startswith("^2-U68, ^2-947"):               # सौमनस्य / दौर्मनस्य → आनंद / खिन्नता agree already; उपेक्षा only
            exp = 1
        elif desc.startswith("^2-546 (D15b, the mental body of middha)"):   # pi-1 «मानसिक कायेचे सुदृढ नसणे» (middha)
            rep = "जे मानसिक कायेचे सुदृढ नसणे"; exp = 2
        elif desc.startswith("^2-916 (editorial brackets, D23)"):   # pi-1 «भवाची तृष्णा», «भव नष्ट होण्याची तृष्णा»
            rep = lambda m: "[(त्यांपैकी " + ("भव नष्ट होण्याची तृष्णा" if "नष्ट" in m.group(0) else "भवाची तृष्णा") + " म्हणजे काय)"
        out.append((desc, pat, rep, exp, blocks, prx, raw))
    rework.FIX6[:] = out
    postfix_rules.SKIP |= POSTFIX_SKIP
    postfix_rules.NEW[:] = POSTFIX_NEW
