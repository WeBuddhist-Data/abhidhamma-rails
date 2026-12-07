"""Hindi pi-4 termbase draft in line with the draft text (out-pi1-final/, else out-pi1/). Adapted from
../../pi-3-std-terms/plain-fix/termfix.py (copied, not imported). Both pi-4 termbases have the same 2144 keys in the same
order: the approved std (../pi-4-pali-hindi-termbase-std.md) and the plain one in use (3-TRANSFORMATIONS = AI_translation
at HEAD, ../backup-hi-plain/). Per sense:
  - the std rendering found in the draft text and the plain one not → std (a family kept);
  - the plain one found and the std one not → the plain sense (a family dropped: the plain / pi-1 word);
  - both found → the std one, unless the key's family was dropped (DROPPED_KEYS, by Pāli pattern) → plain;
  - neither → the std rendering mapped with TERMS (the rewritten families: pi-1's forms), else std kept and listed.
The book titles come out without a bracket gloss (the plain entries). DRAFT: writes tb-draft-hi.md only.
usage: termfix.py [--write]   (LANG_=mr: see ../plain-fix-mr/termfix_mr.py)"""
import re, sys, pathlib
FIX = pathlib.Path(__file__).resolve().parent
REPO = FIX.parents[4]
L = "ऀ-ॣॱ-ॿ"
W, E = f"(?<![{L}])", f"(?![{L}])"
STD = FIX.parent / "pi-4-pali-hindi-termbase-std.md"
PLAIN = FIX.parent / "backup-hi-plain/pi-4-pali-hindi-termbase-plain.md"
TD = FIX / "out-pi1-final" if (FIX / "out-pi1-final").exists() else FIX / "out-pi1"
CLEAN = lambda t: re.sub(r"\s+", " ", re.sub(r"\[\^[fd]\d+\]", "", t))
TEXT = CLEAN("".join(p.read_text(encoding="utf-8") for p in sorted(TD.glob("*.md"))))
ORG = {"चक्षु": "आँख", "श्रोत्र": "कान", "घ्राण": "नाक", "जिह्वा": "जीभ", "काय": "शरीर", "मनो": "मन"}
IND = {"चक्षुरिन्द्रिय": "आँख-इन्द्रिय", "श्रोत्रेन्द्रिय": "कान-इन्द्रिय", "घ्राणेन्द्रिय": "नाक-इन्द्रिय", "जिह्वेन्द्रिय": "जीभ-इन्द्रिय",
       "कायेन्द्रिय": "शरीर-इन्द्रिय", "सौमनस्य-इन्द्रिय": "प्रसन्नता-इन्द्रिय", "दौर्मनस्य-इन्द्रिय": "उदासी-इन्द्रिय"}
# Pāli keys whose family was dropped (pi1_rules.DROP and the dropped rework items): where both renderings are in the text,
# the plain one is the family's
DROPPED_KEYS = re.compile(r"samayavimutt|gotrabh|ubhatobhāg|paññāvimutt|saddhāvimutt|diṭṭhippatt|dhammānusār|saddhānusār|"
                          r"pacceka|arahatt|niyat|vimokkh|samuday|nirodh|\bkām|abhiññ|pamād|domanass|somanass|vimutti|anusay|"
                          r"sampajān(?!ak)|vītarāg|paññatt|brahmacar|\bther|majjhim|pabbaj|methun|akkodh|sallekh|vinay|upāyās|"
                          r"kukkuccāy|paṭipad|anuset|cut|cavam|maccharī|maccharin|abhijjhālu|paḷās|palās|yugaggāh|pāsād|saraṇ|anussar|"
                          r"\bvena|kammant|parikamm|dūteyy|atapp|sudass|avivaraṇ|kāyakamm|vimutt(?!i)|^bhāga$|^patto$|^pattassa$|"
                          # the loans stage is not run: its words stay (std entries changed only for a loan)
                          r"^āhāro$|^pārikkhattiyaṃ$|^uttānī$|^yāpeti$|^theto$|^viloketi$")
# key -> rendering (all senses), where the rules above cannot tell
MANUAL = {
    "gāminī paṭipadā": "ओर ले जाने वाला प्रगति का ढंग",          # dukkhanirodhagāminī paṭipadā (pi-1 / pi-2)
    "sampajānakārī": "सम्प्रजन्य के साथ काम करना",               # the text «सम्प्रजन्य के साथ काम करता है» (the «आचरण» rework dropped)
}


def vinn(m):
    obl = re.match(r" (?:की|का|के|से|में|को)" + E, m.string[m.end():]) or m.group(2)
    return ORG[m.group(1)] + " से होने वाले विज्ञान" + (m.group(2) or "") if obl else ORG[m.group(1)] + " से होने वाला विज्ञान"


TERMS = [  # (Pāli key guard, pattern, replacement) on the std rendering, when neither rendering is in the text
    (r"viññāṇ", W + "(चक्षु|श्रोत्र|घ्राण|जिह्वा|काय|मनो)विज्ञान(ों)?" + E, vinn),
    (r"ndriy", W + "(" + "|".join(IND) + ")" + E, lambda m: IND[m.group(1)]),
    (r"cakkh|sot|ghān|j[iī]vh", W + "(चक्षु|श्रोत्र|घ्राण|जिह्वा)" + E, lambda m: ORG[m.group(1)]),
    (r"samāpatt", W + "समापत्ति(यों|याँ)?" + E, lambda m: "ध्यान-अवस्था" + {"यों": "ओं", "याँ": "एँ"}.get(m.group(1) or "", "")),
    (r"paṭipad", "निरोध की ओर ले जाने वाली प्रतिपदा", "अंत की ओर ले जाने वाला प्रगति का ढंग"),
    (r"somanass", W + "सौमनस्य" + E, "प्रसन्नता"), (r"domanass", W + "दौर्मनस्य" + E, "उदासी"),
    (r"upāyās", W + "उपायास" + E, "निराशा"),
    (r"samuday", W + "समुदय" + E, "उत्पत्ति"), (r"nirodh", W + "निरोध" + E, "अंत"),
    (r"aṭṭhaṅgik", "अष्टांगिक", "आठ अंगों वाला"),
    (r".", W + "इंद्रिय", "इन्द्रिय"),
    (r"kittāvat|ettāvat", "की प्रज्ञप्ति में", "के विवरण में"),     # paññatti stays विवरण (m)
]
# the kept families' words, for a plain rendering taken in the fallback (key guard, pattern, replacement)
PLAIN_FIX = [
    (r"micch", W + "ग(?:़|)लत" + E, "मिथ्या"), (r"sīl", W + "सदाचार" + E, "शील"), (r"sat", W + "सजगता" + E, "स्मृति"),
    (r"khandh", W + "समूह" + E, "स्कन्ध"), (r"dhamm", W + "शिक्षा" + E, "धम्म"), (r"saṃyojan", W + "बंधन" + E, "संयोजन"),
    (r"micchācār|cārī", W + "दुराचार" + E, "मिथ्याचार"), (r"cetovimutt", "मन की मुक्ति", "चेतोविमुक्ति"),
    (r"paccavekkh", "पुनः विचार", "प्रत्यवेक्षण"), (r"ānantarik", "कर्म", "कम्म"), (r".", W + "इंद्रिय", "इन्द्रिय"),
]
VERB = re.compile(r"\s+(?:करना|होना|रहना|जाना|देना|लेना|रखना|पाना|आना)$")
ENTRY = re.compile(r"^([^:{]+): \{(.*)\}\s*$")


def senses(body):
    return [s.rsplit(": ", 1) for s in body.split("; ")]


def found(r, text=None):
    text = TEXT if text is None else text
    parts = [x.strip() for x in re.split(r"…", r) if x.strip()]
    return bool(parts) and all(x in text for x in parts)


def found_loose(r):
    """found, or found without a trailing infinitive (the termbase's citation form; the text has «करता है» …)"""
    if found(r) or (VERB.search(r) is not None and found(VERB.sub("", r))):
        return True
    w = r.rsplit(" ", 1)
    return len(w) == 2 and w[1].endswith("ना") and found(w[0])       # any trailing infinitive («पहुँचाना», «सुनना» …)


def entries(path):
    d, order = {}, []
    for line in path.read_text(encoding="utf-8").split("\n"):
        m = ENTRY.match(line)
        if m:
            d.setdefault(m.group(1), m.group(2)); order.append(m.group(1))
    return d, order


PL, _ = entries(PLAIN)
BOTH = []
# block-level look-up for the both-found case: the draft blocks whose Pāli has the key
sys.path.insert(0, str(FIX.parent / "hi"))
from common import load as _load, pali_raw as _pr
_PR = {i: re.sub(r"\[[^\]]*\]", " ", x).lower() for i, x in _pr().items()}
_DB = {i: CLEAN(c) for _, bl, _ in _load(TD) for i, c in bl}


def in_blocks(key, r):
    """(blocks whose Pāli has the key, of them those whose draft text has the rendering r)"""
    kx = re.compile(r"(?<![a-zāīūṃñṅṇṭḍḷ])" + re.escape(key.lower()))
    ids = [i for i, x in _PR.items() if kx.search(x)]
    return len(ids), sum(1 for i in ids if found(r, _DB.get(i, "")))
src = STD.read_text(encoding="utf-8")
out, changes, miss, stats = [], [], [], {"std": 0, "plain": 0, "map": 0, "none": 0, "both-std": 0, "both-plain": 0, "same": 0}
for line in src.split("\n"):
    m = ENTRY.match(line)
    if not m:
        out.append(line); continue
    key = m.group(1)
    ss = senses(m.group(2)); pp = senses(PL.get(key, m.group(2)))
    new_ss = []
    for j, s in enumerate(ss):
        if len(s) != 2:
            new_ss.append(s); continue
        p = pp[j] if j < len(pp) and len(pp[j]) == 2 else None
        if key in MANUAL:
            new_ss.append([s[0], MANUAL[key]]); stats["manual"] = stats.get("manual", 0) + 1; continue
        fs, fp = found_loose(s[1]), (found_loose(p[1]) if p else False)
        if p and p[1] == s[1]:
            stats["same"] += 1; new_ss.append(s)
        elif fs and not fp:
            stats["std"] += 1; new_ss.append(s)
        elif fp and not fs:
            stats["plain"] += 1; new_ss.append(p)
        elif fs and fp and (s[1] in p[1] or p[1] in s[1]):
            q = p if len(p[1]) > len(s[1]) else s                 # one contains the other: the longer is the text's
            stats["both-longer"] = stats.get("both-longer", 0) + 1; new_ss.append(q)
        elif fs and fp:
            nb, hs = in_blocks(key, s[1]); _, hp = in_blocks(key, p[1])
            if hp > hs:
                stats["both-plain"] += 1; new_ss.append(p); continue
            if hs > hp:
                stats["both-std"] += 1; new_ss.append(s); BOTH.append((key, s[1], p[1] + f" [blocks {nb}: std {hs} / plain {hp}]")); continue
            if DROPPED_KEYS.search(key.lower()):
                stats["both-plain"] += 1; new_ss.append(p)
            else:
                stats["both-std"] += 1; new_ss.append(s); BOTH.append((key, s[1], p[1]))
        else:
            r = s[1]
            for g, a, b in TERMS:
                if re.search(g, key.lower()):
                    r = re.sub(a, b, r)
            if r != s[1] and found_loose(r):
                stats["map"] += 1; new_ss.append([s[0], r])
            elif p and DROPPED_KEYS.search(key.lower()):
                q = p[1]
                for g, a, b in PLAIN_FIX:
                    if re.search(g, key.lower()):
                        q = re.sub(a, b, q)
                stats["none-plain"] = stats.get("none-plain", 0) + 1; new_ss.append([p[0], q])
                if not found_loose(q): miss.append((key, q, "(plain, family dropped)"))
            else:
                stats["none"] += 1; new_ss.append([s[0], r]); miss.append((key, r, p[1] if p else ""))
    new = f"{key}: {{" + "; ".join(": ".join(x) for x in new_ss) + "}"
    if new != line:
        changes.append((key, line, new))
    out.append(new)
print("per sense:", stats)
for key, old, new in changes:
    o = ENTRY.match(old).group(2); n = ENTRY.match(new).group(2)
    print(f"CHG {key}: {' ; '.join(x[-1] for x in senses(o))}  →  {' ; '.join(x[-1] for x in senses(n))}")
print(f"\nentries {sum(1 for l in out if ENTRY.match(l))}; changed from std {len(changes)}; renderings not found in the draft "
      f"text {len(miss)}")
for k, r, p in miss:
    print("  NOT IN TEXT", k, "|", r, "| plain:", p)
for k, s, p in BOTH:
    print("  BOTH (std taken)", k, "|", s, "| plain:", p)
if "--write" in sys.argv:
    (FIX / "tb-draft-hi.md").write_text("\n".join(out), encoding="utf-8", newline="")
    print("written", FIX / "tb-draft-hi.md")
