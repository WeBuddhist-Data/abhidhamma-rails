"""Hindi pi-3 termbase draft in line with the draft text (out-pi1-final/, else out-pi1/): the approved std termbase
(../pi-3-pali-hindi-termbase-std.md = AI_translation's, 9dd425ec…) gets the same changes the text got (pi1_rules.py): the
dropped std terms back to the plain / pi-1 words, the rewritten families to pi-1's (pi-2's) forms, the one loan back to
the plain word, the book titles without a bracket gloss. Then every rendering of every entry is looked up in the draft
text (… = an elided span). Adapted from ../../pi-2-std-terms/plain-fix/termfix.py. DRAFT: writes tb-draft-hi.md only.
usage: termfix.py [--write]"""
import re, sys, pathlib
FIX = pathlib.Path(__file__).resolve().parent
REPO = FIX.parents[4]
L = "ऀ-ॣॱ-ॿ"
W, E = f"(?<![{L}])", f"(?![{L}])"
SRC = FIX.parent / "pi-3-pali-hindi-termbase-std.md"
TD = FIX / "out-pi1-final" if (FIX / "out-pi1-final").exists() else FIX / "out-pi1"
TEXT = re.sub(r"\s+", " ", "".join(p.read_text(encoding="utf-8") for p in sorted(TD.glob("*.md"))))
STDTEXT = re.sub(r"\s+", " ", "".join(p.read_text(encoding="utf-8") for p in sorted((FIX.parent / "backup-std-text-local/hindi/pi-3-hindi-plain-rails_split_chapters").glob("*.md"))))
ORG = {"चक्षु": "आँख", "श्रोत्र": "कान", "घ्राण": "नाक", "जिह्वा": "जीभ", "काय": "शरीर", "मनो": "मन"}
IND = {"चक्षुरिन्द्रिय": "आँख-इन्द्रिय", "श्रोत्रेन्द्रिय": "कान-इन्द्रिय", "घ्राणेन्द्रिय": "नाक-इन्द्रिय", "जिह्वेन्द्रिय": "जीभ-इन्द्रिय",
       "कायेन्द्रिय": "शरीर-इन्द्रिय", "सौमनस्य-इन्द्रिय": "प्रसन्नता-इन्द्रिय", "दौर्मनस्य-इन्द्रिय": "उदासी-इन्द्रिय"}


def vinn(m):
    obl = re.match(r" (?:की|का|के|से|में|को)" + E, m.string[m.end():]) or m.group(2)
    return ORG[m.group(1)] + " से होने वाले विज्ञान" + (m.group(2) or "") if obl else ORG[m.group(1)] + " से होने वाला विज्ञान"


TERMS = [  # (Pāli key guard, pattern, replacement): a mapping applies only to entries whose key has the term
    (r"viññāṇ", W + "(चक्षु|श्रोत्र|घ्राण|जिह्वा|काय|मनो)विज्ञान(ों)?" + E, vinn),
    (r"ndriy", W + "(" + "|".join(IND) + ")" + E, lambda m: IND[m.group(1)]),
    (r"cakkh|sot|ghān|j[iī]vh|kāy", W + "(चक्षु|श्रोत्र|घ्राण|जिह्वा|काय)" + E, lambda m: ORG[m.group(1)]),
    (r"somanass", W + "सौमनस्य" + E, "प्रसन्नता"), (r"domanass", W + "दौर्मनस्य" + E, "उदासी"),
    (r"paridev", W + "परिदेव" + E, "विलाप"), (r"upāyās", W + "उपायास" + E, "निराशा"),
    (r"maggasacc", "दुःख के (?:निरोध|अंत) के मार्ग", "मार्ग"),
    (r"samuday", W + "(?:का|के) समुदय" + E, "की उत्पत्ति"), (r"samuday", W + "समुदय" + E, "उत्पत्ति"),
    (r"nirodh", W + "निरोध" + E, "अंत"),
    (r"aṭṭhaṅgik", "अष्टांगिक", "आठ अंगों वाला"),
    (r"dhātukath", r"धातुकथा \(धातुओं पर चर्चा\)", "तत्वों पर चर्चा"),
    (r"dhammasaṅgaṇ", r"धम्मसंगणी \(धम्मों की गणना\)", "धम्मों की गणना"),
    (r"nayamukh", W + "नयमुखों" + E, "दृष्टिकोणों"), (r"nayamukh", W + "नयमुख" + E, "दृष्टिकोण"),
    (r"naya|nayo", W + "नयों" + E, "विधियों"), (r"naya|nayo", W + "नय" + E, "विधि"),
    (r"vokār", W + "वोकार" + E, "समूह"),
    (r"kāmabhav", "कामलोक में भव", "इन्द्रिय-सुखों के लोक का भव"),
    (r"rūpabhav", r"(सूक्ष्म भौतिक|अभौतिक) लोक में भव", r"\1 लोक का भव"),
    (r"matthak", "सबसे अंत में", "बिल्कुल अंत में"),
    # the D30 method words back to pi-1 / pi-2 (user 2026-12-06, plain-approval.md item 1; the text: d30.py)
    (r"saṅgah", W + "संग्रह और असंग्रह" + E, "वर्गीकृत होना और अवर्गीकृत होना"),
    (r"saṅgah", W + "के संग्रह से" + E, "के हिसाब से"),
    (r"saṅgah", W + "असंग्रह" + E, "अवर्गीकृत होना"), (r"saṅgah", W + "संग्रह" + E, "वर्गीकृत होना"),
    (r"saṅgah", W + "असंगृहीत" + E, "अवर्गीकृत"), (r"saṅgah", W + "संगृहीत" + E, "वर्गीकृत"),
    (r"vippayog", W + "विप्रयोग" + E, "अलग होना"), (r"sampayog", W + "सम्प्रयोग" + E, "जुड़ा होना"),
    (r"vippayutt", W + "विप्रयुक्त" + E, "अलग"),
    (r"yutt", W + "सम्प्रयुक्त" + E, lambda m: "जुड़े" if re.search(r"(?:ā|ehi)$", CUR["key"].split()[0]) else "जुड़ा"),
]
CUR = {"key": ""}   # the entry being mapped (sampayutta's agreement: -ā / -ehi plural → जुड़े)
MANUAL = {}   # key -> whole entry
AS_TEXT = {   # key -> (rendering after the maps, the draft text's wording): agreement and the text's own phrasing
    "sabbā": ("पूरा", "पूरी"),                       # ^3-5 «पूरी “धम्मों की गणना”» (the book, f)
    "buddho": ("समझा गया", "समझी गई"),              # ^3-170 «यह विधि भली-भाँति समझी गई है» (विधि f, pi-1 nayo)
    "nāsaññā": ("न संज्ञा से रहित", "न असंज्ञा"),     # pi-2 ^2-234 «न संज्ञा, न असंज्ञा वाला भव»
    "antara": ("बीच वाला", "बीच का"),                 # pi-1 antara «बीच का» («बीच के बड़े / छोटे दो-दो के वर्गीकरण»)
}
ENTRY = re.compile(r"^([^:{]+): \{(.*)\}\s*$")


def senses(body):
    return [s.rsplit(": ", 1) for s in body.split("; ")]


def found(r, text):
    parts = [x.strip() for x in re.split(r"…", r) if x.strip()]
    return all(x in text for x in parts)


src = SRC.read_text(encoding="utf-8")
out, changes, miss, miss_std = [], [], [], 0
for line in src.split("\n"):
    m = ENTRY.match(line)
    if not m:
        out.append(line); continue
    key = m.group(1); CUR["key"] = key
    if key in MANUAL:
        new = MANUAL[key]
    else:
        ss = senses(m.group(2))
        for s in ss:
            if len(s) != 2:
                continue
            r = s[1]
            for g, a, b in TERMS:
                if re.search(g, key.lower()):
                    r = re.sub(a, b, r)
            s[1] = r
        new = f"{key}: {{" + "; ".join(": ".join(s) for s in ss) + "}"
        if key in AS_TEXT:
            a, b = AS_TEXT[key]; assert ": " + a + "}" in new or ": " + a + ";" in new, key; new = new.replace(": " + a, ": " + b)
    if new != line:
        changes.append((key, line, new))
    out.append(new)
    for so, sn in zip(senses(m.group(2)), senses(ENTRY.match(new).group(2))):
        if len(sn) == 2 and not found(sn[1], TEXT):
            miss.append((key, sn[1], found(so[-1], STDTEXT)))
for key, old, new in changes:
    o = ENTRY.match(old).group(2); n = ENTRY.match(new).group(2)
    print(f"{key}: {' ; '.join(x[-1] for x in senses(o))}  →  {' ; '.join(x[-1] for x in senses(n))}")
print(f"\nentries {sum(1 for l in out if ENTRY.match(l))}; changed {len(changes)}; renderings not found in the draft text {len(miss)} "
      f"(of them found in the std text with the std rendering: {sum(1 for x in miss if x[2])})")
for k, r, s in miss:
    print("  NOT IN TEXT", "(std found)" if s else "(std too)", k, "|", r)
if "--write" in sys.argv:
    (FIX / "tb-draft-hi.md").write_text("\n".join(out), encoding="utf-8", newline="")
    print("written", FIX / "tb-draft-hi.md")
