"""Hindi pi-2 termbase in line with the text after the pi-1 renderings (user: "Yes, termbase next", 2026-12-02).
Each sense rendering of the termbase in use (the colleague's std termbase) gets the same changes the text got
(pi1_rules.py): the dropped std terms back to pi-1's words, and the loans back to the plain word, the latter only where
the pre-commit plain termbase (tb-plain-hi.md, 657a326f) had the plain word in that sense. Then every changed rendering is
looked up in the text. usage: termfix.py [--write]"""
import re, sys, pathlib
FIX = pathlib.Path(__file__).resolve().parent
REPO = FIX.parents[4]
L = "ऀ-ॣॱ-ॿ"
W, E = f"(?<![{L}])", f"(?![{L}])"
TB = [REPO / "AI_translation/hindi/pi-2-pali-hindi-termbase-plain.md",
      REPO / "3-TRANSFORMATIONS/Translations/hi-Contemporary-Hindi-Abhidhamma/pi-2-pali-hindi-termbase-plain.md"]
OLDTEXT = "".join(p.read_text(encoding="utf-8") for p in sorted((FIX / "before-pi1").glob("*.md")))
TEXT = "".join(p.read_text(encoding="utf-8") for p in sorted((REPO / "AI_translation/hindi/pi-2-hindi-plain-rails_split_chapters").glob("*.md")))
ORG = {"चक्षु": "आँख", "श्रोत्र": "कान", "घ्राण": "नाक", "जिह्वा": "जीभ", "काय": "शरीर", "मनो": "मन"}
IND = {"चक्षुरिन्द्रिय": "आँख-इन्द्रिय", "श्रोत्रेन्द्रिय": "कान-इन्द्रिय", "घ्राणेन्द्रिय": "नाक-इन्द्रिय", "जिह्वेन्द्रिय": "जीभ-इन्द्रिय",
       "कायेन्द्रिय": "शरीर-इन्द्रिय"}


def vinn(m):
    obl = re.match(r" (?:की|का|के|से|में|को)" + E, m.string[m.end():]) or m.group(2)
    return ORG[m.group(1)] + " से होने वाले विज्ञान" + (m.group(2) or "") if obl else ORG[m.group(1)] + " से होने वाला विज्ञान"


K_KAMA = r"(?<![a-zāīūṃñṅṇṭḍḷ])kām|[a-zāīūṃñṅṇṭḍḷ]kām(?!avacar)"
TERMS = [  # (Pāli key guard, pattern, replacement): a mapping applies only to entries whose key has the term
    (r"viññāṇ", W + "(चक्षु|श्रोत्र|घ्राण|जिह्वा|काय|मनो)विज्ञान(ों)?" + E, vinn),
    (r"ndriy", W + "(" + "|".join(IND) + ")" + E, lambda m: IND[m.group(1)]),
    (r"cakkh|sot|ghān|j[iī]vh|kāy", W + "(चक्षु|श्रोत्र|घ्राण|जिह्वा|काय)(ों)?" + E, lambda m: ORG[m.group(1)] + (m.group(2) or "")),
    (r"nirodhagāmin", "दुःखनिरोधगामिनी प्रतिपदा", "दुःख के अंत की ओर ले जाने वाला प्रगति का ढंग"),
    (K_KAMA, "कामराग का अनुशय", "इन्द्रिय-सुखों के राग की सुप्त प्रवृत्ति"), (K_KAMA, "कामास्रव", "इन्द्रिय-सुखों का आस्रव"),
    (K_KAMA, "कामोपादान", "इन्द्रिय-सुखों के प्रति उपादान"), (K_KAMA, "कामधातु", "इन्द्रिय-सुखों का लोक"),
    (K_KAMA, "काम की धातु", "इन्द्रिय-सुखों की धातु"), (K_KAMA, "कामतृष्णा", "इन्द्रिय-सुखों की तृष्णा"),
    (K_KAMA, "कामच्छन्द", "इन्द्रिय-सुखों की चाह"), (K_KAMA, "कामराग", "इन्द्रिय-सुखों का राग"),
    (K_KAMA, "कामगुणों", "इन्द्रिय-सुखों के भोगों"), (K_KAMA, "कामगुण", "इन्द्रिय-सुखों का भोग"), (K_KAMA, "कामवितर्क", "इन्द्रिय-सुखों का विचार"),
    (K_KAMA, "कामसंज्ञा", "इन्द्रिय-सुखों की संज्ञा"), (K_KAMA, W + "कामों" + E, "इन्द्रिय-सुखों"), (K_KAMA, W + "काम" + E, "इन्द्रिय-सुख"),
    (r"bhav", "विभवतृष्णा", "अनस्तित्व की तृष्णा"), (r"bhav", "भवतृष्णा", "भव की तृष्णा"), (r"vibhav", W + "विभव" + E, "अनस्तित्व"),
    (r"mān", "अधिमान", "उपलब्धि का झूठा अहंकार"), (r"mān", "अस्मिमान", "“मैं हूँ” का अहंकार"), (r"mān", "मानातिमान", "अहंकार पर अहंकार"),
    (r"mān", "हीनमान", "हीनता का अहंकार"), (r"mān", W + "अतिमान" + E, "अति-अहंकार"), (r"mān", W + "मानों" + E, "अहंकारों"),
    (r"mān", W + "मान" + E, "अहंकार"),
    (r"somanass", W + "सौमनस्य" + E, "प्रसन्नता"), (r"domanass", W + "दौर्मनस्य" + E, "उदासी"),
    (r"samuday", W + "(?:का|के) समुदय" + E, "की उत्पत्ति"), (r"samuday", W + "समुदयों" + E, "उत्पत्तियों"), (r"samuday", W + "समुदय" + E, "उत्पत्ति"),
    (r"nirodh", W + "निरोध" + E, "अंत"),
    (r"bhiññ|abhijān", W + "अभिज्ञाओं" + E, "उच्च ज्ञानों"), (r"bhiññ|abhijān", "धीमी अभिज्ञा", "धीमे उच्च ज्ञान"),
    (r"bhiññ|abhijān", W + "अभिज्ञा" + E, "उच्च ज्ञान"),
    (r"paṭipad", W + "चार प्रतिपदाएँ" + E, "प्रगति के चार ढंग"), (r"paṭipad", W + "प्रतिपदा" + E, "प्रगति"),
    (r"chand", "छन्दराग", "चाह भरा राग"), (r"chand", W + "छन्द" + E, "चाह"), (r"vāyām", W + "व्यायाम" + E, "प्रयास"),
    (r"sato|satimā", W + "स्मृतिमान" + E, "सजग"), (r"sampajān", W + "सम्प्रजान" + E, "स्पष्ट समझ रखते हुए"),
    (r"vimutt", W + "विमुक्ति" + E, "मुक्ति"), (r"samāpatt|samāpajj|samāpann", W + "समापत्तियों" + E, "ध्यान-अवस्थाओं"),
    (r"samāpatt|samāpajj|samāpann", W + "समापत्ति" + E, "ध्यान-अवस्था"),
    (r"nusay", W + "(?:का|के) अनुशय" + E, "की सुप्त प्रवृत्ति"), (r"nusay", W + "अनुशयों" + E, "सुप्त प्रवृत्तियों"),
    (r"nusay", W + "अनुशय" + E, "सुप्त प्रवृत्ति"),
    (r"vipariyās|vipallās", W + "विपर्यासों" + E, "उलटेपन"), (r"vipariyās|vipallās", W + "विपर्यास" + E, "उलटापन"),
    (r"vihiṃs", W + "अविहिंसा" + E, "अहिंसा"), (r"vihiṃs", W + "विहिंसा" + E, "हिंसा"), (r"arahatt", W + "अर्हत्त्व" + E, "अर्हत्-पद"),
    (r"parideva", W + "परिदेव" + E, "विलाप"), (r"upāyās", W + "उपायास" + E, "निराशा"), (r"aṭṭhaṅgik", "अष्टांगिक", "आठ अंगों वाला"),
    (r"(?<![a-zāīūṃñṅṇṭḍḷ])cuti", W + "च्युति" + E, "गुज़र जाना"), (r"macchar", W + "मात्सर्ययुक्त" + E, "कंजूस"),
    (r"macchar", W + "मात्सर्य करना" + E, "कंजूसी करना"), (r"mucch", W + "मुग्धता" + E, "मदहोशी"),
    (r"khārik", W + "खारा" + E, "क्षारीय"), (r"phāṇit", W + "राब" + E, "गुड़"),
]
LOANS = [  # (colleague's word, plain word): only where the plain termbase had the plain word in that sense
    ("पूरा बल लगा", "पूरा ज़ोर लगा"), ("निष्पन्न", "पैदा"), ("परिवर्तित हो", "बदल"), ("प्रत्येक पक्ष", "हर पहलू"), ("प्रत्येक", "हर"),
    ("श्वेत", "सफ़ेद"), ("भेरी", "नगाड़ा"), ("लवणीय", "नमकीन"), ("मृदु", "मुलायम"), ("मधु", "शहद"), ("आर्द्रता", "नमी"),
    ("उष्णता", "गरमी"), ("क्रीड़ा", "मौज"), ("स्मरण", "याद"), ("प्रासाद", "महल"), ("समानता", "बराबरी"), ("समान", "बराबर"),
    ("चाटुकारिता", "चापलूसी"), ("वस्तुएँ", "चीज़ें"), ("वस्तुओं", "चीज़ों"), ("वस्तु", "चीज़"), ("उपदेश न मान", "सलाह न मान"),
    ("सुरा", "शराब"), ("सहस्र", "हज़ार"), ("अल्पश्रुत", "कम सुने-सीखे"), ("बहुश्रुत", "बहुत सुने-सीखे"), ("उत्साह", "जोश"),
]
MANUAL = {   # whole entries (pi-1's senses where pi-1 has the key)
    "upādāya": "upādāya: {derived matter, the category name in upādāya rūpaṃ and upādā dhammā: उपादाय; derived from, depending on, "
               "in catunnaṃ mahābhūtānaṃ upādāya (absolutive): व्युत्पन्न; with reference to, relative to, as in the heading "
               "ajjhattikassa upādāya (absolutive): आधार बनाकर}",
}
AS_TEXT = {   # key -> (rendering after the maps, the text's wording): agreement and the text's own phrasing
    "pahīnassa kāmacchandassa": ("छोड़ा जा चुका इन्द्रिय-सुखों की चाह", "छोड़ी जा चुकी इन्द्रिय-सुखों की चाह"),
    "anuppannassa kāmacchandassa": ("उत्पन्न न हुआ इन्द्रिय-सुखों की चाह", "उत्पन्न न हुई इन्द्रिय-सुखों की चाह"),
    "cakkhundriyaṃ asaṃvutaṃ": ("आँख-इन्द्रिय को असंयमित", "आँख की इन्द्रिय को असंयमित"),
    "kāmaguṇesu": ("इन्द्रिय-सुखों का भोग", "इन्द्रिय-सुखों के पाँच भोग"),
    "kāmaguṇehi": ("इन्द्रिय-सुखों का भोग", "इन्द्रिय-सुखों के पाँच भोग"),
    "nirodhataṇhā": ("अंत की तृष्णा", "समाप्ति की तृष्णा"),
}
ENTRY = re.compile(r"^([^:{]+): \{(.*)\}\s*$")


def senses(body):
    return [s.rsplit(": ", 1) for s in body.split("; ")]


plain = {}
for line in (FIX / "tb-plain-hi.md").read_text(encoding="utf-8").split("\n"):
    m = ENTRY.match(line)
    if m:
        plain[m.group(1)] = senses(m.group(2))

src = TB[0].read_text(encoding="utf-8")
out, changes = [], []
for line in src.split("\n"):
    m = ENTRY.match(line)
    if not m:
        out.append(line); continue
    key = m.group(1)
    if key in MANUAL:
        new = MANUAL[key]
    else:
        ss = senses(m.group(2)); ps = plain.get(key, [])
        for i, s in enumerate(ss):
            if len(s) != 2:
                continue
            r = s[1]
            for g, a, b in TERMS:
                if re.search(g, key.lower()):
                    r = re.sub(a, b, r)
            pr = ps[i][1] if i < len(ps) and len(ps[i]) == 2 else ""
            for a, b in LOANS:
                if re.search(W + re.escape(a), r) and b in pr:
                    r = re.sub(W + re.escape(a), b, r)
            s[1] = r
        new = f"{key}: {{" + "; ".join(": ".join(s) for s in ss) + "}"
        if key in AS_TEXT:
            a, b = AS_TEXT[key]; assert ": " + a in new, key; new = new.replace(": " + a, ": " + b)
    if new != line:
        changes.append((key, line, new))
    out.append(new)

missing = []   # a rendering the old text had and the new text lacks
for key, old, new in changes:
    for so, sn in zip(senses(ENTRY.match(old).group(2)), senses(ENTRY.match(new).group(2))):
        if len(sn) == 2 and so[-1] != sn[1] and so[-1] in OLDTEXT and sn[1] not in TEXT:
            missing.append((key, so[-1] + " → " + sn[1]))
for key, old, new in changes:
    o = ENTRY.match(old).group(2); n = ENTRY.match(new).group(2)
    print(f"{key}: {' ; '.join(x[-1] for x in senses(o))}  →  {' ; '.join(x[-1] for x in senses(n))}")
print(f"\nchanged entries {len(changes)}; new renderings not found in the text {len(missing)}")
for k, r in missing:
    print("  NOT IN TEXT", k, "|", r)
if "--write" in sys.argv:
    for p in TB:
        p.write_text("\n".join(out), encoding="utf-8", newline="")
    print("written", *TB)
