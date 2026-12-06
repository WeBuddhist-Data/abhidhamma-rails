"""Marathi pi-3 termbase draft in line with the draft text (out-pi1-final/, else out-pi1/): the approved std termbase
(../pi-3-pali-marathi-termbase-std.md) gets the same changes the text got (pi1_rules_mr.py): the dropped std terms back to
the plain / pi-1 words, the rewritten families to pi-1's (pi-2's) forms, the book titles without a bracket gloss. Then every
rendering of every entry is looked up in the draft text (… = an elided span). Adapted from ../plain-fix/termfix.py (Hindi).
DRAFT: writes tb-draft-mr.md only.
usage: termfix_mr.py [--write]"""
import re, sys, pathlib
FIX = pathlib.Path(__file__).resolve().parent
REPO = FIX.parents[4]
L = "ऀ-ॣॱ-ॿ"
W, E = f"(?<![{L}])", f"(?![{L}])"
SRC = FIX.parent / "pi-3-pali-marathi-termbase-std.md"
TD = FIX / "out-pi1-final" if (FIX / "out-pi1-final").exists() else FIX / "out-pi1"
TEXT = re.sub(r"\s+", " ", "".join(p.read_text(encoding="utf-8") for p in sorted(TD.glob("*.md"))))
STDTEXT = re.sub(r"\s+", " ", "".join(p.read_text(encoding="utf-8") for p in sorted((FIX.parent / "backup-std-text-local/marathi/pi-3-marathi-plain-rails_split_chapters").glob("*.md"))))
ORGO = {"चक्षु": "डोळ्या", "श्रोत्र": "काना", "घ्राण": "नाका", "जिह्वा": "जिभे", "काय": "शरीरा", "मनो": "मना"}
# sense organs: (std direct, std oblique stem) -> (pi-1 direct, pi-1 oblique stem)
ORGD = {"चक्षू": "डोळा", "श्रोत्र": "कान", "घ्राण": "नाक", "जिह्वा": "जीभ", "काय": "शरीर", "ध्वनी": "आवाज"}
ORGS = {"चक्षू": "डोळ्या", "श्रोत्रा": "काना", "घ्राणा": "नाका", "जिह्वे": "जिभे", "काया": "शरीरा", "ध्वनी": "आवाजा"}
IND = {"चक्षुरिन्द्रिय": "डोळा-इन्द्रिय", "श्रोत्रेन्द्रिय": "कान-इन्द्रिय", "घ्राणेन्द्रिय": "नाक-इन्द्रिय", "जिह्वेन्द्रिय": "जीभ-इन्द्रिय",
       "कायेन्द्रिय": "शरीर-इन्द्रिय", "सौमनस्य-इन्द्रिय": "आनंद-इन्द्रिय", "दौर्मनस्य-इन्द्रिय": "खिन्नता-इन्द्रिय"}


def vinn(m):
    return ORGO[m.group(1)] + ("द्वारे होणाऱ्या विज्ञाना" if m.group(2) else "द्वारे होणारे विज्ञान")


TERMS = [  # (Pāli key guard, pattern, replacement): a mapping applies only to entries whose key has the term
    (r"viññāṇ", W + "(चक्षु|श्रोत्र|घ्राण|जिह्वा|काय|मनो)विज्ञान(ा(?=च))?", vinn),
    (r"ndriy", W + "(" + "|".join(IND) + ")" + E, lambda m: IND[m.group(1)]),
    (r"cakkh|sot|ghān|j[iī]vh|kāy|sadd", W + "(" + "|".join(ORGS) + ")(?=च)", lambda m: ORGS[m.group(1)]),
    (r"cakkh|sot|ghān|j[iī]vh|kāy|sadd", W + "(" + "|".join(ORGD) + ")" + E, lambda m: ORGD[m.group(1)]),
    (r"somanass", W + "सौमनस्य" + E, "आनंद"), (r"domanass", W + "दौर्मनस्य" + E, "खिन्नता"),
    (r"paridev", W + "परिदेव" + E, "विलाप"), (r"upāyās", W + "उपायास" + E, "निराशा"),
    (r"samuday", W + "समुदय" + E, "उत्पत्ती"), (r"nirodh", W + "निरोध" + E, "अंत"),
    (r"aṭṭhaṅgik", "अष्टांगिक", "आठ अंगांचा"),
    (r"dhātukath", r"धातुकथा \(धातूंवरील चर्चा\)", "तत्त्वांवरील चर्चा"),
    (r"dhammasaṅgaṇ", r"धम्मसंगणी \(धम्मांची गणना\)", "धम्मांची गणना"),
    (r"nayamukh", W + "नयमुख" + E, "दृष्टिकोन"),
    (r"^naya$|^nayo$", W + "नय" + E, "पद्धत"),
    (r"vokār", W + "वोकार" + E, "समूह"),
    (r"upapatti", W + "पुनर्जन्म" + E, "नवा जन्म"),
    (r"nāmarūp", W + "नामरूप" + E, "नाम आणि रूप"),
    (r"paccayā āyatan", W + "षडायतन" + E, "सहा आयतने"),
    # the D30 method words back to pi-1 / pi-2 (user 2026-12-06, plain-approval.md item 1; the text: ../plain-fix/d30.py)
    (r"saṅgah", W + "संग्रह आणि असंग्रह" + E, "समाविष्ट असणे आणि असमाविष्ट असणे"),
    (r"saṅgah", "(?<=च्या) संग्रहाने" + E, " दृष्टीने"),
    (r"saṅgah", W + "असंग्रह" + E, "असमाविष्ट असणे"), (r"saṅgah", W + "संग्रह" + E, "समाविष्ट असणे"),
    (r"saṅgah", W + "असंगृहीत" + E, "असमाविष्ट"), (r"saṅgah", W + "संगृहीत" + E, "समाविष्ट"),
    (r"vippayog", W + "विप्रयोग" + E, "वेगळे असणे"), (r"sampayog", W + "सम्प्रयोग" + E, "जोडलेले असणे"),
    (r"vippayutt", W + "विप्रयुक्त" + E, lambda m: "वेगळ" + _end()),
    (r"yutt", W + "सम्प्रयुक्त" + E, lambda m: "जोडलेल" + _end()),
]
CUR = {"key": ""}   # the entry being mapped: the agreement from its Pāli ending


def _end():
    k = CUR["key"].split()
    w = next((x for x in k if "yutt" in x), k[0])
    if w == "yuttā":
        return "ी"                       # the verse «मनाशी जोडलेली दोन» (पदे)
    if w.endswith("ehi"):
        return "्या"                     # «… पासून वेगळ्या धम्मांपासून»
    if w.endswith("o"):
        return "ा"
    return "े"                           # -aṃ (n sg, «जे जोडलेले आहे»), -ā (धम्म m pl), the heading stem
MANUAL = {}   # key -> whole entry
AS_TEXT = {   # key -> (rendering after the maps, the draft text's wording): agreement and the text's own phrasing
    "buddho": ("समजलेला", "समजलेली"),               # ^3-170 «ही पद्धत नीट समजलेली आहे» (पद्धत f, pi-1 nayo)
    "nāsaññā": ("संज्ञेचा अभाव", "नैवसंज्ञानासंज्ञा"),  # pi-2 ^2-234 «नैवसंज्ञानासंज्ञा भव»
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
    (FIX / "tb-draft-mr.md").write_text("\n".join(out), encoding="utf-8", newline="")
    print("written", FIX / "tb-draft-mr.md")
