"""Step 1 (draft): the standard-term termbases for pi-4 (Puggalapaññatti), Hindi and Marathi, and the footnote files.
Adapted from pi-3-std-terms/build_std.py (2026-12-03). Carry-over: the re-approved pi-3 files first, then the re-approved
pi-2, then the approved pi-1 (CARRY_SRC; never written). Term rules: HR4 / MR4 (pi-4: the pi-1 / pi-2 / pi-3 forms where
the pi-4 plain has another wording, and the new pi-4 terms, decisions.md D35-D38) + HR3 / MR3 (pi-3) + HR / MR (pi-1,
pi-2); decisions: DEC_HR / DEC_MR (pi-2's) + DEC_HR3 / DEC_MR3 (D30, D31) + DEC_HR4 / DEC_MR4, on every sense.
Reads the plain pi-4 termbases (copies in backup-*-plain/, never writes them). Writes, with --write, only into this folder:
  pi-4-pali-hindi-termbase-std.md, pi-4-pali-marathi-termbase-std.md, footnotes-hi.tsv, footnotes-mr.tsv,
  leftovers-*.tsv, carried-*.tsv, backport-*.tsv, decided-backport-*.tsv, counts.txt

Three stages, per sense (gloss: rendering) of every entry:
  1. CARRY  the sense keeps the approved pi-1 rendering where pi-1 has the same key, the pi-2 plain rendering is the
            pi-1 plain rendering (backup-*-plain/), and the glosses agree; such a sense is not touched again.
  2. RULES  Pāli-anchored term rules, one list per language (HR, MR below): a rule touches a rendering only when the
            entry's Pāli key has the term (Pali spec, 'pattern MINUS pattern …'); each rule fixes the agreement it causes.
  3. PROFILE profile_rules.py: exact entry fixes (meaning fixes, the pi-1 FIX decisions that recur in pi-2), धम्म /
            कम्म, spelling with conjuncts, the pi-1 loan replacements.
No dependence on the pi-1 practitioner engine (0-INBOX/temp/pipeline/pi-1-hi-practitioners/).

usage: python3 -I -X utf8 build_std.py [--write]
"""
import re, sys, pathlib, collections
HERE = pathlib.Path(__file__).resolve().parent
REPO = HERE.parents[3]
sys.path.insert(0, str(HERE))
import terms as TL
import profile_rules as PF

L = r"ऀ-ॣॱ-ॿ"
W = r"(?<![" + L + r"])"     # no Devanāgarī letter before
E = r"(?![" + L + r"])"      # no Devanāgarī letter after
LINE = re.compile(r"^(.*?): \{(.*)\}\s*$")
HI_SRC = HERE / "backup-hi-plain/pi-4-pali-hindi-termbase-plain.md"       # copy of the plain in use (same sha256, backup-plain-SHA256SUMS)
MR_SRC = HERE / "backup-mr-plain/pi-4-pali-marathi-termbase-plain.md"   # copy of the plain in use (same sha256)
P1 = REPO / "0-INBOX/temp/pipeline/pi-1-std-terms"
P2 = REPO / "0-INBOX/temp/pipeline/pi-2-std-terms"
P3 = REPO / "0-INBOX/temp/pipeline/pi-3-std-terms"
# the carry-over sources, latest first: the re-approved pi-2 (2026-12-01; it built on pi-1 and holds every decision), then
# the approved pi-1 (the decisions DEC_HR / DEC_MR still run on what comes from pi-1)
CARRY_SRC = {"hi": [("pi-3", P3 / "backup-hi-plain/pi-3-pali-hindi-termbase-plain.md", P3 / "pi-3-pali-hindi-termbase-std.md"),
                    ("pi-2", P2 / "backup-hi-plain/pi-2-pali-hindi-termbase-plain.md", P2 / "pi-2-pali-hindi-termbase-std.md"),
                    ("pi-1", P1 / "backup-hi-plain/pi-1-pali-hindi-termbase-plain.md", P1 / "pi-1-pali-hindi-termbase-std.md")],
             "mr": [("pi-3", P3 / "backup-mr-plain/pi-3-pali-marathi-termbase-plain.md", P3 / "pi-3-pali-marathi-termbase-std.md"),
                    ("pi-2", P2 / "backup-mr-plain/pi-2-pali-marathi-termbase-plain.md", P2 / "pi-2-pali-marathi-termbase-std.md"),
                    ("pi-1", P1 / "backup-mr-plain/pi-1-pali-marathi-termbase-plain.md", P1 / "pi-1-pali-marathi-termbase-std.md")]}


class Pali:
    """'pos MINUS neg MINUS neg': matches when pos is found more often than the negatives"""
    def __init__(self, spec):
        parts = spec.split(" MINUS ")
        self.pos = re.compile(parts[0]); self.neg = [re.compile(x) for x in parts[1:]]

    def count(self, t):
        return max(len(self.pos.findall(t)) - sum(len(r.findall(t)) for r in self.neg), 0)


def split_senses(body):
    """'gloss: rendering; gloss: rendering' -> [(gloss, rendering) or (text, None)]"""
    out = []
    for s in body.split("; "):
        if ": " in s:
            g, h = s.rsplit(": ", 1)
            out.append((g, h))
        else:
            out.append((s, None))
    return out


def join_senses(key, senses):
    return f"{key}: {{{'; '.join(g if h is None else g + ': ' + h for g, h in senses)}}}\n"


def load(path):
    out = []
    for line in path.read_text(encoding="utf-8").splitlines(keepends=True):
        m = LINE.match(line.rstrip("\n"))
        out.append((line, m.group(1) if m else None))
    return out


# ---------------------------------------------------------------- 1. carry-over from the approved pi-1
STOPW = set("the a an of in to and or as by with for from that is are be its it this which their his her one".split())


def gwords(g):
    g = re.sub(r"\([^)]*\)", " ", g)
    return {w for w in re.findall(r"[a-zāīūṛṝḷṅñṭḍṇṃśṣ]+", g.lower()) if w not in STOPW and len(w) > 2}


def carry_map(lang, plain, std):
    """(key lowercased, plain rendering) -> (approved pi-1 rendering, gloss words of the pi-1 plain and approved glosses);
    also the senses pi-1 left as they were (approved == plain). The Pāli key is matched case-insensitively (review #2:
    pi-2's capitalised 'Cetaso', 'Atimāno', 'Rūpī' … missed pi-1's 'cetaso' …)."""
    s1 = {}
    for line, key in load(std):
        if key:
            s1[key] = split_senses(LINE.match(line.rstrip("\n")).group(2))
    mp = {}
    for line, key in load(plain):
        if not key or key not in s1:
            continue
        ps = split_senses(LINE.match(line.rstrip("\n")).group(2))
        ss = s1[key]
        if len(ps) != len(ss):
            continue
        for (g, h), (g2, h2) in zip(ps, ss):
            if h is None or h2 is None:
                continue
            mp.setdefault((key.lower(), h), set()).add((h2, frozenset(gwords(g) | gwords(g2))))
    return {k: list(v)[0] for k, v in mp.items() if len(v) == 1}


def similar(a, b):
    if not a or not b:
        return False
    return len(a & b) / min(len(a), len(b)) >= 0.5


# ---------------------------------------------------------------- 2. agreement helpers
# Hindi: feminine and masculine forms of the words that agree with a noun (participles, adjectives, pronouns)
HI_FM = {"वाली": "वाला", "हुई": "हुआ", "गई": "गया", "चुकी": "चुका", "जुड़ी": "जुड़ा", "समाई": "समाया", "पड़ी": "पड़ा",
         "रही": "रहा", "बनी": "बना", "भरी": "भरा", "उपजी": "उपजा", "मिली": "मिला", "घुली-मिली": "घुला-मिला", "छोड़ी": "छोड़ा",
         "उठी": "उठा", "आई": "आया", "लगी": "लगा", "अपनी": "अपना", "बुरी": "बुरा", "अच्छी": "अच्छा", "पहली": "पहला",
         "दूसरी": "दूसरा", "तीसरी": "तीसरा", "चौथी": "चौथा", "पाँचवीं": "पाँचवाँ", "छठी": "छठा", "सारी": "सारा",
         "पूरी": "पूरा", "ऐसी": "ऐसा", "कैसी": "कैसा", "कौन-सी": "कौन-सा", "नई": "नया", "बड़ी": "बड़ा", "छोटी": "छोटा",
         "जाती": "जाता", "होती": "होता", "सकी": "सका", "दी": "दिया", "ली": "लिया", "की": "का", "उसकी": "उसका",
         "इसकी": "इसका", "जिसकी": "जिसका", "उनकी": "उनका", "इनकी": "इनका", "जिनकी": "जिनका", "थी": "था", "रहती": "रहता",
         "करती": "करता", "देती": "देता", "लेती": "लेता", "बनती": "बनता", "उत्पन्न होती": "उत्पन्न होता"}
HI_MF = {v: k for k, v in HI_FM.items() if k not in ("दी", "ली")}
HI_MF.update({"धीमे": "धीमी", "धीमा": "धीमी", "तेज़": "तेज़", "शीघ्र": "शीघ्र", "के": "की", "उसके": "उसकी", "इसके": "इसकी", "जिसके": "जिसकी", "उनके": "उनकी", "इनके": "इनकी", "जिनके": "जिनकी",
              "अपने": "अपनी"})
# words a walk back from the noun may pass (invariant adjectives, particles, oblique infinitives before वाला)
HI_PASS = set("न हो जा भी ही उत्पन्न अनुत्पन्न कुशल अकुशल अव्याकृत कामावचर रूपावचर अरूपावचर लोकोत्तर लौकिक शेष सांसारिक "
              "बाह्य आंतरिक स्थूल सूक्ष्म हीन उत्तम विपाक क्रिया और या … मिथ्या सम्यक दुःखद सुखद अपरिमित सीमित उन्नत "
              "प्रतीत्यसमुत्पन्न निर्मित अनिर्मित असुहावनी सुहावनी केवल".split())
HI_POSTP = r"(?:का|के|की|से|में|को|पर|तक|द्वारा|वाला|वाले|वाली|रूपी)" + E
HI_TAIL = {"m": {"वाली": "वाला", "हुई": "हुआ", "गई": "गया", "जुड़ी": "जुड़ा", "समाई": "समाया", "घुली-मिली": "घुला-मिला",
                 "होती": "होता", "जाती": "जाता", "चुकी": "चुका", "बनी": "बना"},
           "f": {"वाला": "वाली", "हुआ": "हुई", "गया": "गई", "जुड़ा": "जुड़ी", "समाया": "समाई", "घुला-मिला": "घुली-मिली",
                 "होता": "होती", "जाता": "जाती", "चुका": "चुकी", "बना": "बनी"}}


def hi_agree(h, term, g):
    """after a swap to TERM of gender g ('m' or 'f'): the genitive just before it, the participles and adjectives before
    it (walking back over invariant words only, never across a noun or a genitive), the participles that close the
    phrase when TERM is its subject, and the passive verb after it"""
    mp = HI_FM if g == "m" else HI_MF
    out, last = [], 0
    for m in re.finditer(W + "(" + term + ")" + E, h):
        toks = h[last:m.start()].split(" ")
        i = len(toks) - 2   # toks[-1] is '' (the space before the term)
        first = True
        while i >= 0:
            t = toks[i]
            if t in ("का", "के", "की"):
                if first:
                    nxt = h[m.end():]
                    toks[i] = ("के" if re.match(r"^ " + HI_POSTP, nxt) else "का") if g == "m" else "की"
                break
            if t in mp:
                toks[i] = mp[t]
            elif not (t in HI_PASS or t.endswith("ने")):
                break
            first = False
            i -= 1
        out.append(" ".join(toks) + m.group(0))
        last = m.end()
    h = "".join(out) + h[last:]
    # TERM as the subject at the start (after a numeral or pronoun at most): the closing participles agree
    if re.match(r"^(?:\S+ )?" + term + " (?!(?:का|के|की|से|में|को|पर|द्वारा|और|या|तथा|रूपी|वाला|वाली|वाले)" + E + ")", h):
        toks = h.split(" ")
        j = len(toks) - 1
        while j > 0 and toks[j] in HI_TAIL[g] | {"है": "है", "हैं": "हैं"}:
            toks[j] = HI_TAIL[g].get(toks[j], toks[j]); j -= 1
        h = " ".join(toks)
    if g == "m":
        h = re.sub(W + "(" + term + r") कही जाती है", r"\1 कहा जाता है", h)
        h = re.sub(W + "(" + term + r") कही जाती हैं", r"\1 कहे जाते हैं", h)
        h = re.sub(W + "(" + term + r")( उत्पन्न)? होती है", r"\1\2 होता है", h)
        h = re.sub(W + "(" + term + r")( उत्पन्न)? होती हैं", r"\1\2 होते हैं", h)
    else:
        h = re.sub(W + "(" + term + r") कहा जाता है", r"\1 कही जाती है", h)
        h = re.sub(W + "(" + term + r") कहे जाते हैं", r"\1 कही जाती हैं", h)
        h = re.sub(W + "(" + term + r")( उत्पन्न)? होता है", r"\1\2 होती है", h)
    return h


# Marathi: the endings of words that agree (singular): m -ा, f -ी, n -े; genitive -चा / -ची / -चे
MR_SG = {"m": ("ा", "चा", "णारा", "लेला", "ला"), "f": ("ी", "ची", "णारी", "लेली", "ली"), "n": ("े", "चे", "णारे", "लेले", "ले")}
MR_PL = {"m": ("े", "चे", "णारे", "लेले", "ले"), "f": ("्या", "च्या", "णाऱ्या", "लेल्या", "ल्या"),
         "n": ("ी", "ची", "णारी", "लेली", "ली")}
MR_STOP = {"व", "आणि", "किंवा", "पण"}


def mr_agree(h, term, old, new, plural=False):
    """after a swap to TERM: the genitive just before it and the participles before it (not across a genitive)"""
    tab = MR_PL if plural else MR_SG
    o, n = tab[old], tab[new]
    out, last = [], 0
    for m in re.finditer(W + "(" + term + ")" + E, h):
        toks = h[last:m.start()].split(" ")
        i = len(toks) - 2
        first = True
        while i >= 0:
            t = toks[i]
            if first and t.endswith(o[1]) and len(t) > len(o[1]):
                toks[i] = t[:-len(o[1])] + n[1]
                break
            if re.search("(?:चा|ची|चे|च्या)$", t) or not re.search("[" + L + "]", t) or t.endswith(","):
                break
            if t in ("हे", "हा", "ही"):
                break
            for oe, ne in ((o[3], n[3]), (o[2], n[2])):
                if t.endswith(oe):
                    toks[i] = t[:-len(oe)] + ne
                    break
            first = False
            i -= 1
        out.append(" ".join(toks) + m.group(0))
        last = m.end()
    return "".join(out) + h[last:]


# ---------------------------------------------------------------- 3. the term rules
# A rule: (name, Pāli spec, [(regex, replacement)], [agreement calls]); the agreement call is
#   ("hi", term, gender) or ("mr", term, old, new, plural)
SENSE_HI = "आँख|कान|नाक|जीभ|शरीर|मन"
# the māna family (D20, review #3): atimāna, omāna, adhimāna, asmimāna too (the draft's pattern missed them)
MANA = r"\bmān(?:o|ā|aṃ|a)\b|ātimān|\batimān|\bomān|\badhimān|\basmimān|mānānusay|micchāmān"
# ceto / cetas = citta (pi-1 D15, review #2); cetosamphassa keeps मन, cetovimutti is चेतोविमुक्ति (D20)
CETO = r"\bcetas(?!ik)|\bceto(?!samphass|vimutt)"
SENSE_MR = "डोळ्या|काना|नाका|जिभे|शरीरा|मना"


# ---------------------------------------------------------------- 3a. pi-3 (Dhātukathā): the pi-1 / pi-2 forms where the pi-3
# plain has another wording (the same Pāli sense), run before the pi-1 / pi-2 term rules (HR3 + HR, MR3 + MR)
HR3 = [
    ("pi-3 jhāna", r"jhān", [("ध्यान की अवस्था", "ध्यान")], []),
    ("pi-3 padhāna", r"padhān MINUS sammappadhān", [(W + "प्रयास" + E, "प्रधान")], []),
    ("pi-3 upaṭṭhāna", r"upaṭṭhān", [(W + "आधार" + E, "प्रस्थान")], []),
    ("pi-3 iddhipāda member", r"pādā", [(W + "आधार" + E, "पाद")], []),
    ("pi-3 samuppāda", r"^samuppād", [(W + "उत्पत्ति" + E, "समुत्पाद")], []),
    ("pi-3 sekkha", r"sekkh", [("सीखना पूरा होने के चरण की परिघटना", "अशैक्ष"), ("सीखने के चरण की परिघटना", "शैक्ष")], []),
    ("pi-3 saṃkilesika", r"saṃkilesik", [("क्लेशों की ओर ले जाने वाल(ा|ी|े)", r"क्लेशों का विषय बनने वाल\1")], []),
    ("pi-3 citta (class of the dyads)", r"^citt", [("मन रूपी", "चित्त")], []),
    ("pi-3 paccayā", r"^paccayā", [("के कारण होने वाला", "के प्रत्यय से")], []),
    ("pi-3 bhava (noun)", r"^bhav(?:ena|ā)\b", [(W + "अस्तित्व" + E, "भव")], []),
    ("pi-3 mātikā", r"mātik", [("^सूची$", "मूल सूची"), ("बाहरी सूची", "बाहरी मूल सूची")], []),
    # review-terms.md (2026-12-02): #6 manasi, #7 vokāra, #11 paccayākāra, #9 the bāhiramātikā titles as pi-1 approved them
    ("review #6 manasi", r"^manasi$", [(W + "मनोयोग" + E, "मनस्कार")], []),
    ("review #7 vokāra", r"vokār", [(W + "घटक" + E, "वोकार")], []),
    ("review #11 paccayākāra", r"^ākāre$", [(W + "शृंखला" + E, "प्रत्ययाकार")], []),
    ("review #9 duka / tika (pi-1, pi-2)", r"^duk[aāe]$|^tika$", [("^दो-दो(?: का वर्गीकरण)?$", "दो-दो के वर्गीकरण"),
                                                                ("^तीन-तीन$", "तीन-तीन के वर्गीकरण")], []),
    ("review #9 ārammaṇā (pi-1)", r"^ārammaṇ(?:ā|ehi)$", [("^(?:आलम्बन|विषय)$", "आलम्बन वाला")], []),
    # 2026-12-03: the termbase sync (profile_rules PI3_SYNC, H3) sets «उत्पन्न हो चुके (धम्म)» again, as the Hindi text has it
    ("review #9 uppanna (pi-1)", r"^uppann(?:ā|ehi)(?: dhamm(?:ā|ehi))?$", [("उत्पन्न हो चुक(?:ा|ी|े)", "उत्पन्न")], []),
]
MR3 = [
    ("pi-3 jhāna", r"jhān", [("ध्यानाची अवस्था", "ध्यान")], []),
    ("pi-3 upaṭṭhāna", r"upaṭṭhān", [(W + "आधार" + E, "प्रस्थान")], []),
    ("pi-3 iddhipāda member", r"pādā", [(W + "आधार" + E, "पाद")], []),
    ("pi-3 samuppāda", r"^samuppād", [(W + "उत्पत्ती" + E, "समुत्पाद")], []),
    ("pi-3 paṭicca", r"^paṭicca$", [(W + "परस्परावलंबी" + E, "प्रतीत्य")], []),
    ("pi-3 saṃkilesika", r"saṃkilesik", [("क्लेशांकडे नेणार(े|ा|ी)", r"क्लेशांचा विषय होणार\1"), ("क्लेशांकडे नेणाऱ्या", "क्लेशांचा विषय होणाऱ्या")], []),
    ("pi-3 paccayā", r"^paccayā", [("^मुळे होणारा", "च्या प्रत्ययाने")], []),
    ("pi-3 bhava (noun)", r"^bhav(?:ena|ā)\b", [("अस्तित्वाचा प्रकार", "भव"), (W + "अस्तित्व" + E, "भव")], []),
    ("pi-3 mātikā", r"mātik", [("^यादी$", "मूळ यादी"), ("बाह्य यादी", "बाह्य मूळ यादी")], []),
    ("pi-3 upādāna", r"upādān", [("आसक्तीचा विषय", "उपादानाचा विषय"), (W + "आसक्ती" + E, "उपादान")], []),
    ("pi-3 cetasika", r"cetasik", [("मनाचा सहचर", "चेतसिक")], []),
    ("pi-3 jarā", r"^jar[āa]", [(W + "म्हातारपण" + E, "वार्धक्य")], []),
    ("pi-3 jīvita", r"^jīvit", [(W + "जीवनशक्ती" + E, "जीवन")], []),
    ("pi-3 sammatta / micchatta", r"sammatt|micchatt", [("योग्य दिशा", "सम्यक्त्व"), ("मिथ्या दिशा", "मिथ्यात्व"),
                                                        ("चुकीची दिशा", "मिथ्यात्व")], []),
    ("pi-3 appamaññā", r"appamañ", [("अमर्याद भाव", "अप्रमाण")], []),
    ("review #6 manasi", r"^manasi$", [(W + "मनोयोग" + E, "मनस्कार")], []),
    ("review #7 vokāra", r"vokār", [(W + "समूह" + E, "वोकार")], []),
    ("review #11 paccayākāra", r"^ākāre$", [(W + "साखळी" + E, "प्रत्ययाकार")], []),
    ("review #9 duka / tika / catukka (pi-1, pi-2)", r"^duk[aāe]$|^tika$|^catukka$",
     [("^दोन-दोन(?: गटांचे वर्गीकरण)?$", "दुहेरी गट"), ("^तीन-तीन$", "तिहेरी गट"), ("^चार-चार$", "चार")], []),
    ("review #9 samuṭṭhāna (pi-1)", r"^samuṭṭhān(?:ā|a|ehi)(?: dhamm(?:ā|ehi))?$", [("उद्भवणार(ा|े)", r"उद्भवलेल\1"), ("उद्भवणाऱ्या", "उद्भवलेल्या")], []),
    ("review #9 sahagata (pi-1)", r"sahagat", [("सह असणार(ा|े)", r"सह असलेल\1"), ("सह नसणार(ा|े)", r"सह नसलेल\1"), ("सह असणाऱ्या", "सह असलेल्या"), ("सह नसणाऱ्या", "सह नसलेल्या")], []),
]
PI3_TERM = {n for n, *_ in HR3 + MR3}

# ---------------------------------------------------------------- 3b. pi-4 (Puggalapaññatti): the pi-1 / pi-2 / pi-3 forms where
# the pi-4 plain has another wording, and the new pi-4 terms (decisions.md D35 ...), run first (HR4 + HR3 + HR, MR4 + MR3 + MR)
CHIZ = "ची(?:ज़|ज़)"   # चीज़, decomposed or precomposed
HR4 = [
    # D35 paññatti (new): प्रज्ञप्ति (f); the title as D16 / D31: the Pāli title, then the explanation
    ("pi-4 D35 title", r"^puggalapaññatti$", [("^व्यक्तियों का विवरण$", "पुग्गलपञ्ञत्ति (व्यक्तियों की प्रज्ञप्ति)")], []),
    ("pi-4 D35 paññatti", r"^paññatti(?:yo)?$", [(W + "विवरण" + E, "प्रज्ञप्ति")], []),
    ("pi-4 D35 kittāvatā X-ānaṃ", r"^(?:kittāvatā|ettāvatā) \S+naṃ$", [("के विवरण में", "की प्रज्ञप्ति में")], []),
    # D37 the noble persons: the established names
    ("pi-4 D37 sotāpanna", r"^sotāpann", [("^धारा में प्रवेश कर चुका$", "स्रोतापन्न")], []),
    ("pi-4 sotāpatti (pi-2)", r"^sotāpatti", [("धारा-प्रवेश", "स्रोतापत्ति")], []),
    ("pi-4 D37 sakadāgāmī", r"^sakadāgām(?:ī|ino|issa)$", [("^एक बार लौटने वाला$", "सकृदागामी")], []),
    ("pi-4 D37 anāgāmī", r"^anāgāmī$", [("^फिर न लौटने वाला$", "अनागामी")], []),
    ("pi-4 D37 paccekasambuddha", r"^paccekasambuddh", [("^एकाकी बुद्ध$", "प्रत्येकबुद्ध")], []),
    ("pi-4 D37 kāyasakkhī", r"^kāyasakkh", [("^शरीर से साक्षी$", "कायसाक्षी")], []),
    ("pi-4 D37 saddhāvimutta", r"^saddhāvimutt", [("^श्रद्धा द्वारा मुक्त$", "श्रद्धाविमुक्त")], []),
    ("pi-4 D37 saddhānusārī", r"^saddhānusār", [("^श्रद्धा का अनुसरण करने वाला$", "श्रद्धानुसारी")], []),
    ("pi-4 D37 uddhaṃsota", r"^uddhaṃsot", [("^ऊपर की धारा$", "ऊर्ध्वस्रोत")], []),
    ("pi-4 D37 Pure Abodes (as pi-2 MR)", r"^atappaṃ$|^sudassaṃ$", [("^अतप लोक$", "अतप्प लोक"), ("^सुदर्श लोक$", "सुदस्स लोक")], []),
    ("pi-4 vimutta (participle)", r"^vimutt(?:o|assa)$", [("^मुक्त$", "विमुक्त")], []),
    ("pi-4 vimokkha (pi-2)", r"vimokkh", [("मुक्ति-अवस्था", "विमोक्ष")], []),
    ("pi-4 samāpatti (pi-2)", r"samāpatt", [("ध्यान-उपलब्धियाँ", "समापत्तियाँ"), ("ध्यान-उपलब्धि", "समापत्ति")], []),
    ("pi-4 sekkha (pi-1)", r"sekkh", [("सीखना पूरा कर चुका व्यक्ति", "अशैक्ष"), ("अभी सीख रहा व्यक्ति", "शैक्ष")], []),
    ("pi-4 D47 niyata", r"^niyato$", [("^निश्चित नियति वाला$", "नियत (निश्चित गति वाला)")], []),
    ("pi-4 paṭipadā (D15a)", r"paṭipad", [("ओर ले जाने वाला मार्ग", "ओर ले जाने वाली प्रतिपदा"), ("बुरा साधना-मार्ग", "बुरी प्रतिपदा"),
                                         ("^मार्ग$", "प्रतिपदा")], []),
    ("pi-4 cuti (pi-2)", r"^cut[io]$", [("^मरना$", "च्युति"), ("^जीवन पूरा करके$", "च्युत")], []),
    ("pi-4 khaya (pi-2)", r"khay", [("^पूरी तरह नष्ट होना$", "पूर्ण क्षय"), ("^नष्ट होना$", "क्षय"), (W + "नाश" + E, "क्षय")], []),
    ("pi-4 lokuttara (pi-1)", r"lokuttar", [("संसार से परे का मार्ग", "लोकोत्तर मार्ग"), ("^संसार से परे$", "लोकोत्तर")], []),
    ("pi-4 sampajāna (pi-2)", r"^sampajāno$", [("^स्पष्ट समझ रखने वाला$", "सम्प्रजान")], []),
    ("pi-4 samāhita (pi-2)", r"^a?samāhito$", [("^अस्थिर$", "असमाहित"), ("^स्थिर$", "समाहित")], []),
    ("pi-4 abhijjhā (pi-1)", r"abhijjh", [("^लालच न करना$", "अनभिध्या"), ("^लालची$", "अभिध्यालु")], []),
    ("pi-4 D48 anukampā", r"anukamp", [(W + "करुणा" + E, "अनुकम्पा")], []),
    ("pi-4 D45 sammatta", r"^sammattaṃ$", [("^सही$", "सम्यक्त्व")], []),
    ("pi-4 macchariya (pi-1)", r"macchar", [("^कंजूस होना$", "मात्सर्ययुक्त होना"), ("^कंजूस$", "मात्सर्ययुक्त")], []),
    ("pi-4 kujjhitatta (pi-2)", r"^kujjhitattaṃ$", [("^क्रुद्ध होना$", "क्रोध से भरा होना")], []),
    ("pi-4 dhamma (states, teachings)", r"dhamm|kusales", [("न सुनी गई शिक्षाएँ", "न सुने गए धम्म"), ("बताई गई शिक्षाएँ", "बताए गए धम्म"),
                                                         ("उजली अवस्थाएँ", "उजले धम्म"), ("अवस्थाओं", "धम्मों"),
                                                         (W + "अवस्थाएँ" + E, "धम्म"), (CHIZ + "ों", "धम्मों"),
                                                         (CHIZ + "ें", "धम्म"), ("अद्भुत घटनाओं के वर्णन", "अद्भुत धम्म")], []),
    ("pi-4 ottappa (pi-1)", r"^ottappaṃ kusalesu$", [("बुराई का डर", "अपत्राप्य")], []),
    ("pi-4 sati (satisammosa)", r"^satisammos", [("सजगता", "स्मृति")], []),
    ("pi-4 upāyāsa (pi-2, pi-3)", r"^upāyās", [("^झुँझलाना$", "उपायास")], []),
    ("pi-4 parāmāsa (pi-1)", r"^parāmāso$", [("^चिपके रहना$", "परामर्श")], []),
    ("pi-4 duccarita (pi-1)", r"^duccaritaṃ$", [("^बुरा आचरण$", "दुराचरण")], []),
    ("pi-4 vivāda (pi-2)", r"^vivāda$", [("^झगड़ा$", "विवाद")], []),
    ("pi-4 upakkilesa (pi-2)", r"^upakkilese$", [("^मैल$", "मलिनता")], []),
    ("pi-4 ekodibhāva (pi-1)", r"^ekodibhāv", [("^मन का एक बिंदु पर टिकना$", "एक बिंदु पर टिकना")], []),
    ("pi-4 vītarāga (pi-2)", r"^vītarāgo$", [("^राग से मुक्त$", "राग से रहित")], []),
    ("pi-4 anuseti (pi-2)", r"^anuseti$", [("^मन में बना रहना$", "सोया रहना")], []),
    ("pi-4 majjhima (pi-1)", r"^majjhim(?:o|aṃ)$", [("^बीच की अवस्था का$", "मध्यम")], []),
    ("pi-4 ñāṇa (pi-1)", r"^ñāṇaṃ$", [("^जानना$", "ज्ञान")], []),
    ("pi-4 satthā (pi-2)", r"^satthā(?:ro)?(?: paññapeti)?$", [(W + "शिक्षक" + E, "गुरु")], []),
    ("pi-4 thera (new)", r"^thero$", [("^वरिष्ठ$", "स्थविर")], []),
    ("pi-4 pabbajjā (new; D46 pabbajito)", r"^pabbaj", [("^बेघर जीवन$", "प्रव्रज्या"), ("^बेघर जीवन में प्रवेश करना$", "प्रव्रजित")], []),
    ("pi-4 methuna (new)", r"^methun", [("^संभोग$", "मैथुन")], []),
    ("pi-4 puriso (pi-2)", r"^puriso$", [("^जन$", "पुरुष")], []),
    ("pi-4 uppannā (pi-1, pi-3)", r"^uppannā$", [("^उठा हुआ$", "उत्पन्न")], []),
    ("pi-4 yāpeti (pi-2)", r"yāpeti", [("गुज़ारा करता है", "जीवन चलाता है"), ("गुज़ारा करना", "जीवन चलाना"),
                                        ("गुज़ारा करता है", "जीवन चलाता है"), ("गुज़ारा करना", "जीवन चलाना")], []),
    ("pi-4 sīla (compound member)", r"^sīlā$", [("^आचार$", "शील")], []),
    ("pi-4 sañcetanā (pi-1)", r"^anusañceteti$", [("इरादा करना", "संचेतना करना")], []),
    ("pi-4 kaṃsa (meaning: not dhātu)", r"^kaṃsa$", [("^धातु$", "काँसा")], []),
    ("pi-4 gūtha (keep apart from mala)", r"^gūth", [(W + "मल" + E, "विष्ठा")], []),
    ("pi-4 bhabba (as MR)", r"^bhabba$", [("^सक्षम$", "समर्थ")], []),
    ("pi-4 saddha (adjective)", r"^saddho$", [("^श्रद्धा$", "श्रद्धावान")], []),
    ("pi-4 kiriyā (pi-2; pi-1 review #24)", r"^pāpakiriyā$", [("^पाप-कर्म$", "पाप करना")], []),
]
MR4 = [
    ("pi-4 D35 title", r"^puggalapaññatti$", [("^व्यक्तींचे वर्णन$", "पुग्गलपञ्ञत्ति (व्यक्तींची प्रज्ञप्ती)")], []),
    ("pi-4 D35 paññatti", r"^paññatti(?:yo)?$", [(W + "वर्णन" + E, "प्रज्ञप्ती")], []),
    ("pi-4 D35 kittāvatā X-ānaṃ", r"^(?:kittāvatā|ettāvatā) \S+naṃ$",
     [("^समूह … (काय काय|इतकेच)$", r"स्कन्धांच्या प्रज्ञप्तीत \1 येते"),
      ("^इंद्रिय-क्षेत्र … (काय काय|इतकेच)$", r"आयतनांच्या प्रज्ञप्तीत \1 येते"),
      ("^तत्त्व … (काय काय|इतकेच)$", r"धातूंच्या प्रज्ञप्तीत \1 येते"),
      ("^सत्य … (काय काय|इतकेच)$", r"सत्यांच्या प्रज्ञप्तीत \1 येते"),
      ("^व्यक्ती … (काय काय|इतकेच)$", r"व्यक्तींच्या प्रज्ञप्तीत \1 येते")], []),
    ("pi-4 D37 sotāpanna", r"^sotāpann", [("^प्रवाहात प्रवेश केलेला$", "स्रोतापन्न")], []),
    ("pi-4 sotāpatti (pi-2)", r"^sotāpatti", [("प्रवाहात प्रवेशाचे", "स्रोतापत्तीचे"), ("^प्रवाहात प्रवेश$", "स्रोतापत्ती")], []),
    ("pi-4 D37 sakadāgāmī", r"^sakadāgām(?:ī|ino|issa)$", [("^एकदा परतणारा$", "सकृदागामी")], []),
    ("pi-4 D37 anāgāmī", r"^anāgāmī$", [("^पुन्हा न परतणारा$", "अनागामी")], []),
    ("pi-4 D37 paccekasambuddha", r"^paccekasambuddh", [("^एकट्याने जागृत झालेले बुद्ध$", "प्रत्येकबुद्ध")], []),
    ("pi-4 D37 kāyasakkhī", r"^kāyasakkh", [("^शरीराने साक्षी असलेला$", "कायसाक्षी")], []),
    ("pi-4 D37 saddhāvimutta", r"^saddhāvimutt", [("^श्रद्धेद्वारे मुक्त$", "श्रद्धाविमुक्त")], []),
    ("pi-4 D37 saddhānusārī", r"^saddhānusār", [("^श्रद्धेचे अनुसरण करणारा$", "श्रद्धानुसारी")], []),
    ("pi-4 D37 uddhaṃsota", r"^uddhaṃsot", [("^वरचा प्रवाह$", "ऊर्ध्वस्रोत")], []),
    ("pi-4 D37 ekabījī (meaning)", r"^bīj(?:ī|issa)$", [("^जन्म$", "जन्म-बीज")], []),
    ("pi-4 vimutta (participle)", r"^vimutt(?:o|assa)$", [("^मुक्त$", "विमुक्त")], []),
    ("pi-4 vimutti (pi-2)", r"vimutti", [(W + "मुक्ती(?=ने|ची|चे)", "विमुक्ती")], []),
    ("pi-4 vimokkha (pi-2)", r"vimokkh", [("मुक्ती-अवस्था", "विमोक्ष")], []),
    ("pi-4 D47 niyata", r"^niyato$", [("^निश्चित भवितव्य असलेला$", "नियत (निश्चित गती असलेला)")], []),
    ("pi-4 paṭipadā (D15a)", r"paṭipad", [("^नेणारा मार्ग$", "नेणारी प्रतिपदा"), ("^वाईट मार्ग$", "वाईट प्रतिपदा"), ("^मार्ग$", "प्रतिपदा")], []),
    ("pi-4 cuti (pi-2)", r"^cut[io]$", [("^मृत्यू$", "च्युती"), ("^मरण पावणे$", "च्युत")], []),
    ("pi-4 khaya (pi-2)", r"khay", [("^पूर्णपणे नष्ट होणे$", "पूर्ण क्षय"), ("^नष्ट (?:होणे|करणे)$", "क्षय"), ("^अंत$", "क्षय")], []),
    ("pi-4 sampajañña (pi-2)", r"sampajān|sampajañ", [("स्पष्ट समजेचा", "सम्प्रजन्याचा"), ("स्पष्ट समजेने", "सम्प्रजन्याने"),
                                                     ("^स्पष्ट समज असलेला$", "सम्प्रजान"), (W + "स्पष्ट समज" + E, "सम्प्रजन्य")], []),
    ("pi-4 samāhita (pi-2)", r"^samāhito$", [("^स्थिर चित्ताचा$", "समाहित")], []),
    ("pi-4 abhijjhā (pi-1)", r"abhijjh", [("^लोभ न करणे$", "अनभिध्या"), ("^लोभी$", "अभिध्यालू"), ("लोभरहित", "अभिध्यारहित"),
                                          (W + "लोभ" + E, "अभिध्या")], []),
    ("pi-4 D48 anukampā", r"anukamp", [(W + "करुणा" + E, "अनुकम्पा")], []),
    ("pi-4 micchatta (pi-1)", r"^micchattaṃ$", [("^चुकीचेपणा$", "मिथ्यात्व")], []),
    ("pi-4 macchariya (pi-1)", r"macchar", [("कंजूसीचा भाव", "मात्सर्याचा भाव"), ("^कंजूस नसलेला$", "मात्सर्य नसलेला"),
                                            ("कंजूसी करणे", "मात्सर्य करणे"), ("^कंजूस$", "मात्सर्ययुक्त")], []),
    ("pi-4 kodha (D27)", r"kodhano$", [("^न रागावणारा$", "अक्रोधी"), (W + "रागीट" + E, "क्रोधी")], []),
    ("pi-4 kujjhitatta (pi-2)", r"^kujjhitattaṃ$", [("^रागावलेपण$", "रागावलेली स्थिती")], []),
    ("pi-4 dhamma (mind-object)", r"^dhammaṃ$", [("^मनाचा विषय$", "धम्म")], []),
    ("pi-4 dhamma (states)", r"kusales", [("घटनांच्या", "धम्मांच्या")], []),
    ("pi-4 ottappa (pi-1)", r"^ottappaṃ kusalesu$", [("वाईट कृत्याची भीती", "अपत्राप्य")], []),
    ("pi-4 abbhutadhamma", r"^abbhutadhammaṃ$", [("^अद्भुत घटनांचे वर्णन$", "अद्भुत धम्म")], []),
    ("pi-4 sati (satisammosa)", r"^satisammos", [("सजगता", "स्मृती")], []),
    ("pi-4 upāyāsa (pi-2, pi-3)", r"^upāyās", [("^क्षुब्ध होणे$", "उपायास")], []),
    ("pi-4 anāsava (pi-2)", r"^anāsavaṃ$", [("^मळरहित$", "आस्रवरहित")], []),
    ("pi-4 upakkilesa (pi-2)", r"^upakkilese$", [("^मलिन करणारा$", "मनाचा कलंक")], []),
    ("pi-4 ekodibhāva (pi-1)", r"^ekodibhāv", [("^एकाग्रता$", "एकरूपता")], []),
    ("pi-4 vītarāga (pi-2)", r"^vītarāgo$", [("^आसक्तीमुक्त$", "आसक्तीरहित")], []),
    ("pi-4 anuseti (pi-2)", r"^anuseti$", [("^मनात टिकून राहणे$", "सुप्त राहणे")], []),
    ("pi-4 ñāṇa (pi-1)", r"^ñāṇaṃ$", [("^जाणणे$", "ज्ञान")], []),
    ("pi-4 thera (new)", r"^thero$", [("^ज्येष्ठ$", "स्थविर")], []),
    ("pi-4 methuna (new)", r"^methun", [("^लैंगिक संबंध$", "मैथुन")], []),
    ("pi-4 puriso (pi-2)", r"^puriso$", [("^जन$", "पुरुष")], []),
    ("pi-4 bala (pi-1)", r"^bal(?:aṃ|esu)$", [("^सामर्थ्य$", "बळ")], []),
    ("pi-4 pajjota (pi-1)", r"^pajjoto$", [("^दिवा$", "दीप")], []),
    ("pi-4 cāga (pi-1)", r"^cāgavanto$", [("^उदार$", "त्यागी")], []),
    ("pi-4 paccavekkhaṇā (pi-1)", r"^paccavekkhaṇā$", [("^पुन्हा विचार करणे$", "प्रत्यवेक्षण करणे")], []),
    ("pi-4 kāyika / vācasika (pi-1)", r"^kāyiko$|^vācasiko$", [("^शरीराने केलेला$", "शारीरिक"), ("^वाणीने केलेला$", "वाचिक")], []),
    ("pi-4 anattamana (pi-1)", r"^anattaman", [("^नाराजी$", "अप्रसन्नता"), ("^नाराज$", "अप्रसन्न")], []),
    ("pi-4 mānana (pi-2)", r"^mānana$", [("^मान$", "आदर")], []),
    ("pi-4 garukāra (pi-1, pi-2)", r"^garukāra$|^garuṃ katvā$", [("^आदर$", "गौरव"), ("^मान देऊन$", "गौरव करून")], []),
    ("pi-4 ucchedavāda / sassatavāda (HI)", r"^(?:uccheda|sassata)vādo$", [("^मृत्यूनंतर आत्मा नष्ट होतो असे मानणारा$", "उच्छेदवादी"),
                                                                          ("^आत्मा शाश्वत मानणारा$", "शाश्वतवादी")], []),
    ("pi-4 titthiya (meaning)", r"titthiy", [("इतर पंथांचे गुरू", "इतर पंथांचे अनुयायी")], []),
    ("pi-4 bahula (meaning)", r"^bahulo$", [("^सहज$", "पुष्कळ")], []),
    ("pi-4 sīsa (meaning)", r"^sīsaṃ$", [("^रणभूमी$", "आघाडी")], []),
    ("pi-4 sañcetanā (pi-1)", r"^anusañceteti$", [("इरादा करणे", "संचेतना करणे")], []),
    ("pi-4 kaṃsa (meaning: not dhātu)", r"^kaṃsa$", [("^धातू$", "कासे")], []),
    ("pi-4 kiriyā (pi-2; pi-1 review #24)", r"^pāpakiriyā$", [("^पापकर्म$", "पाप करणे")], []),
]
# the agreement after the pi-1 dhamma rule (धम्म m): run with the decisions, on the finished sense
DEC_MR4 = [("pi-4 dhamma agreement", r"dhamm", [("ऐकलेली धम्म", "ऐकलेले धम्म"), ("सांगितलेली धम्म", "सांगितलेले धम्म"),
                                                ("पांढऱ्या … धम्म", "पांढरे … धम्म")], [])]
# ---------------------------------------------------------------- fix1 (review-terms.md, 2026-12-03): every sense, carried ones
# too (a changed carried sense is logged in decided-backport-*.tsv); "review #n" = the review's problem number
DEC_HR4 = [
    ("review #1 D40 Natthi", r"^natthi$", [("^व्यर्थ और नहीं$", "नहीं"), ("^व्यर्थ$", "नहीं")], []),
    ("review #3 puthujjana members", r"^puthu$|^jan[āo]$", [("^साधारण$", "पृथग्जन"), ("^व्यक्ति$", "पृथग्जन")], []),
    ("review #4 thina in the phrase", r"thinamiddh", [("आलस्य और मिद्ध", "स्त्यान और मिद्ध")], []),
    ("review #6 uddeso", r"^uddeso$", [("^सूची$", "रूपरेखा")], []),
    ("review #7 D37 members", r"^patt(?:o|assa)$|^anusārī$|^bhāga$|^gotra$|^bhū$",
     [("^पहुँचा हुआ$", "प्राप्त"), ("^अनुसरण करने वाला$", "अनुसारी"), ("^प्रकार$", "भाग"), ("^गोत्र$", "गोत्रभू"),
      ("^प्रवेश करने वाला$", "गोत्रभू")], []),
    ("review #8 paññāvimutti", r"paññāvimutti", [("प्रज्ञा द्वारा विमुक्ति", "प्रज्ञाविमुक्ति")], []),
    ("review #14 micchācāra members", r"^cār[īe]$", [("दुराचार", "मिथ्याचार")], []),
    ("review #15 saññī", r"^saññī$", [("^संज्ञा$", "संज्ञा रखने वाला")], []),
    ("review #17 sambodhi", r"^sambodhi$", [("^पूर्ण बोध$", "सम्बोधि")], []),
    ("review #18 kukkuccāyati", r"^kukkuccāyati$", [("^पछताना$", "कौकृत्य करना")], []),
    ("review #19 kamma 'work'", r"^kammant[oā]$|^parikammāni$|^kammaniye$|^dūteyya$|^vena$",
     [("^काम$", "कार्य"), ("^काम करने योग्य$", "कार्य-योग्य"), ("^दूत का काम$", "दूत का कार्य"),
      ("^बाँस का काम करने वाला$", "बाँस का कार्य करने वाला")], []),
    ("review #20 samā", r"^samā$", [("^सही$", "सम्यक")], []),
    ("review #24 D49 sallekha", r"^sallekh", [("त्याग-वृत्ति", "संलेख")], []),
    ("review #25 akkodhano", r"^akkodhano$", [("^क्रोध न करने वाला$", "अक्रोधी")], []),
    ("D41 vinaya", r"vinay", [(W + "अनुशासन" + E, "विनय")], []),
    ("D42 sambuddha", r"^sambuddh(?:o|ā|a)$", [("^जागृत बुद्ध$", "सम्बुद्ध"), ("^बुद्ध$", "सम्बुद्ध")], []),
    ("D43 brahmacariya", r"brahmacariy", [("अपवित्र जीवन", "अब्रह्मचर्य"), ("पवित्र जीवन", "ब्रह्मचर्य")], []),
    ("D44 pamāda", r"^pamād", [(W + "लापरवाही" + E, "प्रमाद")], []),
]
DEC_MR4 += [
    ("review #1 D40 Natthi", r"^natthi$", [("^व्यर्थ$", "नाही")], []),
    ("review #3 puthujjana members", r"^puthu$|^jan[āo]$", [("^सामान्य$", "पृथग्जन"), ("^व्यक्ती$", "पृथग्जन")], []),
    ("review #4 thina in the phrase", r"thinamiddh", [("आळस आणि मिद्ध", "स्त्यान आणि मिद्ध")], []),
    ("review #5 abhijjhā in the phrase", r"ābhijjh", [("लोभरहित", "अभिध्यारहित")], []),
    ("review #7 D37 members", r"^patt(?:o|assa)$|^anusārī$|^bhāga$|^gotra$|^bhū$",
     [("^पोहोचलेला$", "प्राप्त"), ("^अनुसरण करणारा$", "अनुसारी"), ("^प्रकार$", "भाग"), ("^कूळ$", "गोत्रभू"),
      ("^प्रवेश करणारा$", "गोत्रभू")], []),
    ("review #8 paññāvimutti", r"paññāvimutti", [("प्रज्ञेद्वारे होणारी विमुक्ती", "प्रज्ञाविमुक्ती")], []),
    ("review #13 patho", r"^patho$", [("^रस्ता$", "मार्ग")], []),
    ("review #23 pabbajito (pi-2 approved MR)", r"^pabbajito$", [("^प्रव्रज्या घेणे$", "प्रव्रज्या घेतलेला")], []),
    ("review #15 saññī", r"^saññī$", [("^संज्ञा$", "संज्ञा असलेला")], []),
    ("review #17 sambodhi", r"^sambodhi$", [("^पूर्ण जागृती$", "सम्बोधी")], []),
    ("review #18 kukkuccāyati", r"^kukkuccāyati$", [("^पश्चात्ताप करणे$", "कौकृत्य करणे")], []),
    ("review #20 samā", r"^samā$", [("^योग्य$", "सम्यक")], []),
    ("review #24 D49 sallekha", r"^sallekh", [("^वासना छाटणे$", "संलेख"), ("^वासना छाटण्यासाठी$", "संलेखामुळे")], []),
    ("D41 vinaya", r"vinay", [("सांगितलेली … शिस्त", "सांगितलेला … विनय"), (W + "शिस्त" + E, "विनय")], []),
    ("D42 sambuddha", r"^sambuddh(?:o|ā|a)$", [("^जागृत बुद्ध$", "सम्बुद्ध"), ("^जागृत झालेले बुद्ध$", "सम्बुद्ध")], []),
    ("D43 brahmacariya", r"brahmacariy", [("अपवित्र जीवन", "अब्रह्मचर्य"), ("पवित्र जीवन", "ब्रह्मचर्य")], []),
    ("D44 pamāda", r"^pamād", [(W + "निष्काळजीपणा" + E, "प्रमाद")], []),
]
PI4_TERM = {n for n, *_ in HR4 + MR4}

HR = [
    # ---- new pi-2 terms that must run before the pi-1 term rules (their plain words contain सजगता, एकाग्रता …)
    ("satipaṭṭhāna", r"satipaṭṭhān", [("सजगता के आधारों", "स्मृतिप्रस्थानों"), ("सजगता (?:का|के) आधार", "स्मृतिप्रस्थान")], []),
    ("paṭisambhidā", r"paṭisambhid", [("भाषा का विश्लेषणात्मक ज्ञान", "निरुक्ति-प्रतिसम्भिदा"),
                                       ("अर्थ का विश्लेषणात्मक ज्ञान", "अर्थ-प्रतिसम्भिदा"),
                                       ("परिघटनाओं का विश्लेषणात्मक ज्ञान", "धम्म-प्रतिसम्भिदा"),
                                       ("सूझ-बूझ का विश्लेषणात्मक ज्ञान", "प्रतिभान-प्रतिसम्भिदा"),
                                       ("विश्लेषणात्मक ज्ञान", "प्रतिसम्भिदा")], [("hi", "प्रतिसम्भिदा", "f")]),
    ("nirutti / paṭibhāna (paṭisambhidā members)", r"^nirutti$|^paṭibhāna$", [("^भाषा$", "निरुक्ति"), ("^सूझ-बूझ$", "प्रतिभान")], []),
    ("samāpatti", r"samāpatt|samāpann", [("ध्यान-अवस्था", "समापत्ति")], []),
    ("vimokkha", r"vimokkh", [("मुक्ति की अवस्था", "विमोक्ष")], []),
    # the formless spheres (D13, pi-1 approved compounds) before āyatana, viññāṇa, saññā
    ("ākāsānañcāyatana", r"ākāsānañc", [("अनंत आकाश (?:का|के) क्षेत्र", "आकाशानन्त्यायतन"), ("अनंत आकाश", "आकाशानन्त्य")], []),
    ("viññāṇañcāyatana", r"viññāṇañc", [("अनंत चेतना (?:का|के) क्षेत्र", "विज्ञानानन्त्यायतन"), ("अनंत चेतना", "विज्ञानानन्त्य")], []),
    ("ākiñcaññāyatana", r"ākiñcañ", [("कुछ भी न होने (?:का|के) क्षेत्र", "आकिंचन्यायतन"), ("कुछ भी न होना", "आकिंचन्य")], []),
    ("nevasaññānāsaññāyatana", r"nevasaññ",
     [("न पहचान न अ-पहचान (?:का|के) क्षेत्र", "नैवसंज्ञानासंज्ञायतन"), ("न पहचान न अ-पहचान", "नैवसंज्ञानासंज्ञा")], []),
    ("kusala", r"kusal MINUS \bakusal|(?<!mah)ākusal|kusalat", [(W + "हितकर" + E, "कुशल")], []),
    ("akusala", r"\bakusal|(?<!mah)ākusal", [(W + "हानिकर" + E, "अकुशल"), (W + "हितकर" + E, "कुशल")], []),
    ("abyākata", r"byākat", [("नैतिक रूप से अनिर्धारित", "अव्याकृत")], []),
    ("phoṭṭhabba", r"phoṭṭhabb", [(W + "स्पर्शों" + E, "स्प्रष्टव्यों"), (W + "स्पर्श" + E, "स्प्रष्टव्य")], []),
    ("viññāṇa", r"viññāṇ|viññeyy", [
        ("(" + SENSE_HI + ") की चेतना (?=का|के|की|से|में|को)", r"\1 से होने वाले विज्ञान "),
        ("(" + SENSE_HI + ") की चेतना" + E, r"\1 से होने वाला विज्ञान"),
        (W + "चेतनाओं" + E, "विज्ञानों"), (W + "चेतनाएँ" + E, "विज्ञान"), (W + "चेतना" + E, "विज्ञान")],
     [("hi", "विज्ञान", "m")]),
    ("cetanā", r"cetan", [(W + "इरादे" + E, "चेतना"), (W + "इरादा" + E, "चेतना")], [("hi", "चेतना", "f")]),
    ("khandha", r"khandh MINUS khandharas|dukkhakkhandh|āpattikkhandh",
     [(W + "समूहों" + E, "स्कन्धों"), (W + "समूह" + E, "स्कन्ध")], []),
    ("dukkhakkhandha", r"dukkhakkhandh", [(W + "समूह" + E, "पुंज")], []),
    ("rūpa", r"rūp MINUS \barūp|rūpāvacar|rūpūpapatt|rūpārammaṇ|rūpāyatan|rūpadhāt|rūpabhav|rūparāg|rūpī|rūpino",
     [("भौतिक रूप", "रूप")], []),
    ("vedayita", r"vedayit", [(W + "अनुभूति" + E, "अनुभव")], []),
    ("vedanā", r"vedan", [(W + "अनुभूतियों" + E, "वेदनाओं"), (W + "अनुभूतियाँ" + E, "वेदनाएँ"), (W + "अनुभूति" + E, "वेदना")], []),
    ("saññā", r"saññ MINUS saññit|nevasaññ", [(W + "पहचानों" + E, "संज्ञाओं"), (W + "पहचानें" + E, "संज्ञाएँ"), (W + "पहचान" + E + "(?! करना| लेना|ना)", "संज्ञा")],
     []),
    ("abhisaṅkhāra", r"bhisaṅkhār", [(W + "कर्म-रचना" + E, "अभिसंस्कार")], [("hi", "अभिसंस्कार", "m")]),
    ("saṅkhāra", r"saṅkhār MINUS \b(?:a|sa)saṅkhār|padhānasaṅkhār|bhisaṅkhār",
     [("मानसिक रचनाओं", "संस्कारों"), ("मानसिक रचनाएँ", "संस्कार"), ("मानसिक रचना" + E, "संस्कार"), (W + "रचना" + E, "संस्कार")], [("hi", "संस्कार", "m")]),
    ("phassa", r"phass", [(W + "संपर्कों" + E, "स्पर्शों"), (W + "संपर्क" + E, "स्पर्श")], []),
    ("vitakka", r"vitakk", [("आरंभिक विचार", "वितर्क")], []),
    ("vicāra", r"vicār", [("सतत विचार", "विचार")], []),
    ("pīti", r"pīti", [(W + "उल्लास" + E, "प्रीति")], [("hi", "प्रीति", "f")]),
    ("upekkhā", r"upekkh MINUS anupekkh", [(W + "समभाव" + E, "उपेक्षा")], [("hi", "उपेक्षा", "f")]),
    ("samādhi", r"samādh", [(W + "एकाग्रता" + E, "समाधि")], []),
    ("ekaggatā", r"ekaggat", [("मन की एकाग्रता", "चित्त की एकाग्रता")], []),
    ("sati", r"\bsati\b|\bsatiṃ|\bsatiyā|satindriy|sammāsati|micchāsati|satibal|satisambojjh|satipaṭṭhān|satimā|upekkhāsati"
             r"|\basati\b|\bassati\b|muṭṭhass|appamussanat|sarati",
     [(W + "सजगता" + E, "स्मृति")], []),
    ("vīriya", r"vīriy|viriy", [(W + "उत्साह" + E, "वीर्य")], []),
    ("indriya", r"ndriy", [
        (W + "जीवन-क्षमता" + E, "जीवितेन्द्रिय"),
        ("(" + SENSE_HI + "|समभाव|प्रसन्नता|उदासी|दुःख|सुख|श्रद्धा|उत्साह|सजगता|एकाग्रता|प्रज्ञा|स्त्रीत्व|पुरुषत्व|उपेक्षा|वीर्य|स्मृति"
         "|समाधि|स्त्री|पुरुष)" + " की क्षमता" + E, r"\1-इन्द्रिय"),
        (W + "क्षमताओं" + E, "इन्द्रियों"), (W + "क्षमताएँ" + E, "इन्द्रियाँ"), (W + "क्षमता" + E, "इन्द्रिय"),
        (W + "इंद्रिय" + E, "इन्द्रिय")], []),
    ("manasikāra", r"manasikār", [(W + "मनोयोग" + E, "मनस्कार")], []),
    ("sampajañña", r"sampajañ", [("स्पष्ट समझ", "सम्प्रजन्य")], [("hi", "सम्प्रजन्य", "m")]),
    ("anottappa", r"anottapp", [("बुराई के प्रति निडरता", "अनपत्राप्य"), ("बुराई के प्रति निडर" + E, "अनपत्राप्य वाला")], []),
    ("alobha", r"\balobh", [("लोभ का अभाव", "अलोभ")], []),
    ("adosa", r"\bados", [("द्वेष का अभाव", "अद्वेष")], []),
    ("amoha", r"\bamoh", [("मोह का अभाव", "अमोह")], []),
    ("anabhijjhā", r"anabhijjh", [("लालच का अभाव", "अनभिध्या")], []),
    ("abhijjhā", r"(?<!an)[aā]bhijjh", [(W + "लालच" + E, "अभिध्या")], [("hi", "अभिध्या", "f")]),
    ("abyāpāda", r"abyāpād", [("दुर्भावना के अभाव", "अव्यापाद"), ("दुर्भावना का अभाव", "अव्यापाद")], [("hi", "अव्यापाद", "m")]),
    ("byāpāda", r"(?<!a)byāpād", [(W + "दुर्भावनाओं" + E, "व्यापादों"), (W + "दुर्भावना" + E, "व्यापाद")], [("hi", "व्यापाद", "m")]),
    ("muditā", r"mudit MINUS \bmudito\b", [("दूसरों के सुख पर प्रसन्नता", "मुदिता")], []),
    ("samatha", r"samath", [(W + "शांति" + E, "शमथ")], [("hi", "शमथ", "m")]),
    ("vipassanā", r"vipassan", [(W + "अंतर्दृष्टि" + E, "विपश्यना")], []),
    ("vipāka", r"vipāk", [
        ("कर्म के फल रूपी", "कम्म के विपाक रूपी"),
        ("न कर्म-फल रूपी न कर्म-फल उत्पन्न करने वाला", "न विपाक न विपाक उत्पन्न करने वाला धम्म"),   # review #1, pi-1 1328
        ("कर्म-फल उत्पन्न करने वाला", "विपाक उत्पन्न करने वाला धम्म"),
        ("कर्म-फल रूपी", "विपाक"), (W + "कर्म-फल" + E, "विपाक")], []),
    ("kiriya", r"kiriy", [("केवल क्रिया रूपी", "क्रिया"), ("केवल क्रिया" + E, "क्रिया")], []),
    ("ārammaṇa", r"ārammaṇ|ārabbh", [
        (r"(?<!मन का )(?<!मन के )" + W + "विषयों" + E + r"(?! (?:का|के) विषय)", "आलम्बनों"),
        (r"(?<!मन का )(?<!मन के )" + W + "विषय" + E + r"(?! बनने| न बनने)", "आलम्बन")], []),
    ("kāmāvacara", r"kāmāvacar", [("इंद्रिय-सुखों के लोक से संबंधित", "कामावचर")], []),
    ("rūpāvacara", r"(?<!a)rūpāvacar",
     [("सूक्ष्म भौतिक लोक और अभौतिक लोक से संबंधित", "रूपावचर और अरूपावचर"),
      ("सूक्ष्म भौतिक और अभौतिक लोक से संबंधित", "रूपावचर और अरूपावचर"),
      ("सूक्ष्म भौतिक लोक से संबंधित", "रूपावचर")], []),
    ("arūpāvacara", r"arūpāvacar", [(W + "अभौतिक लोक से संबंधित", "अरूपावचर")], []),
    ("kasiṇa", r"kasiṇ", [("ध्यान-मंडल", "कसिण")], []),
    ("bhava", r"bhav(?!at|ant|eyy|issa|ena|ati|anti|issanti|iss)|\bbhav$", [(W + "अस्तित्व" + E, "भव")], []),
    ("hetu", r"het[uū]", [(W + "मूलों" + E, "हेतुओं"), (W + "मूल" + E, "हेतु")], []),
    ("āsava", r"(?<!parām)āsav MINUS koṭṭhāsav", [
        ("मन के मैल रूपी", "आस्रव रूपी"), ("मन के मैलों", "आस्रवों"), ("मन के मैल", "आस्रव"),
        (W + "मैलों" + E, "आस्रवों"), (W + "मैल" + E, "आस्रव")], []),
    ("saṃyojana", r"saṃyojan|saññojan", [(W + "बंधनों" + E, "संयोजनों"), (W + "बंधन" + E, "संयोजन")], []),
    ("gantha", r"ganth", [(W + "गाँठों" + E, "ग्रन्थों"), (W + "गाँठ" + E, "ग्रन्थ")], [("hi", "ग्रन्थ", "m")]),
    ("ogha", r"ogh", [(W + "बाढ़ों" + E, "ओघों"), (W + "बाढ़" + E, "ओघ")], [("hi", "ओघ", "m")]),
    ("yoga", r"(?<!ā)(?<!pa)(?<!vi)yog(?!akkhem|ic)", [(W + "जकड़नों" + E, "योगों"), (W + "जकड़न" + E, "योग")], [("hi", "योग", "m")]),
    ("nīvaraṇa", r"nīvaraṇ", [(W + "बाधाओं" + E, "नीवरणों"), (W + "बाधा" + E, "नीवरण")], [("hi", "नीवरण", "m")]),
    ("sīlabbatupādāna", r"sīlabbatupādān", [("सदाचार और व्रतों के प्रति आसक्ति", "शीलव्रतोपादान")], []),
    ("upādāna", r"upādān", [(W + "आसक्ति" + E, "उपादान")], [("hi", "उपादान", "m")]),
    ("parāmāsa", r"parāmās|parāmaṭṭh", [("ग़लत धारणा", "परामर्श")], [("hi", "परामर्श", "m")]),
    ("kilesa", r"kiles|kiliṭṭh", [("मन के क्लेश रूपी", "क्लेश रूपी"), ("मन के क्लेशों", "क्लेशों"), ("मन के क्लेश", "क्लेश")], []),
    ("avijjā", r"avijj", [(W + "अज्ञान" + E, "अविद्या")], [("hi", "अविद्या", "f")]),
    ("vicikicchā", r"vicikicch", [(W + "संशय" + E + "(?! करना)", "विचिकित्सा")], [("hi", "विचिकित्सा", "f")]),
    ("uddhacca", r"uddhacc", [(W + "बेचैनी" + E, "औद्धत्य")], [("hi", "औद्धत्य", "m")]),
    ("kukkucca", r"kukkucc", [(W + "पछतावे" + E, "कौकृत्य"), (W + "पछतावा" + E, "कौकृत्य")], []),
    ("thīna", r"thīn|\bthin(?!at)", [(W + "आलस्य" + E, "स्त्यान")], []),
    ("middha", r"middh", [(W + "तंद्रा" + E, "मिद्ध")], [("hi", "मिद्ध", "m")]),
    ("macchariya", r"macchar", [(W + "कंजूसी" + E + "(?! करना)", "मात्सर्य")], [("hi", "मात्सर्य", "m")]),
    ("paṭigha", r"(?<!p)paṭigh(?!āt) MINUS sappaṭigh|appaṭigh", [(W + "चिढ़" + E, "प्रतिघ")], [("hi", "प्रतिघ", "m")]),
    ("sīla", r"(?<!dus)(?<!a)sīl(?!abbat)", [(W + "सदाचारी" + E, "शीलवान"), (W + "सदाचार" + E, "शील")], []),
    ("sīlabbata", r"sīlabbat(?!upādān|aparāmās)", [("सदाचार और व्रत", "शीलव्रत")], []),
    ("sakkāya", r"sakkāy", [("स्थायी आत्मा", "सत्काय")], []),
    ("āyatana", r"āyatan|^chaṭṭh MINUS sippāyatan|kammāyatan", [(W + "इंद्रिय-क्षेत्रों" + E, "आयतनों"), (W + "इंद्रिय-क्षेत्र" + E, "आयतन"),
                                    (r"(?<![" + L + r"-])क्षेत्रों" + E, "आयतनों"), (r"(?<![" + L + r"-])क्षेत्र" + E, "आयतन")], []),
    ("dhātu", r"dhāt", [(W + "तत्वों" + E, "धातुओं"), (W + "तत्व" + E, "धातु")], [("hi", "धातु", "f")]),
    ("mahābhūta", r"mahābhūt", [], []),
    ("upādā rūpa", r"upādā(?!n|y?iṇ)|upādāya", [(W + "व्युत्पन्न" + E, "उपादाय")], []),
    ("viññatti", r"viññatt", [("प्रकट अभिव्यक्ति", "विज्ञप्ति")], []),
    ("nāma", r"^nām(?:a|aṃ|añca)$|nāmarūp|^nāmapaccay", [("मानसिक पक्ष", "नाम")], [("hi", "नाम", "m")]),
    ("paṭiccasamuppanna", r"paṭiccasamuppann", [("परस्पर-आश्रित रूप से उत्पन्न", "प्रतीत्यसमुत्पन्न")], []),
    ("paṭiccasamuppāda", r"paṭiccasamuppād", [("परस्पर-आश्रित उत्पत्ति", "प्रतीत्यसमुत्पाद")], [("hi", "प्रतीत्यसमुत्पाद", "m")]),
    ("paṭicca", r"^paṭicca$", [(W + "परस्पर-आश्रित" + E, "प्रतीत्य")], []),
    ("paccaya", r"paccay MINUS idappaccayat|^paccayatā$", [(r"के कारण$", "के प्रत्यय से"), (W + "कारणों" + E, "प्रत्ययों"),
                                               (W + "कारण" + E, "प्रत्यय")], []),
    ("puthujjana", r"puthujjan", [("साधारण व्यक्ति", "पृथग्जन")], []),
    ("sekkha", r"sekkh", [("सीखना पूरा होने के चरण का", "अशैक्ष"), ("सीखने के चरण का", "शैक्ष")], []),
    ("sambojjhaṅga", r"sambojjhaṅg", [("(\\S+) नामक जागृति (?:का|के) अंग", r"\1-सम्बोध्यंग"),
                                      ("नामक जागृति (?:का|के) अंग", "सम्बोध्यंग"), ("जागृति (?:का|के) अंग", "सम्बोध्यंग")], []),
    ("bojjhaṅga", r"(?<!sam)bojjhaṅg", [("जागृति (?:का|के) अंग", "बोध्यंग")], []),
    ("passaddhi", r"passaddh", [(W + "प्रशांति" + E, "प्रश्रब्धि")], []),
    ("cetasika", r"cetasik", [("मन का सहचर", "चेतसिक")], []),
    ("citta", r"citt MINUS citt(?:ass)?ekaggat",
     [(W + "मन" + E + r"(?! (?:का|के) (?:विषय|आयतन|संपर्क|धातु|तत्व|दुराचरण|सदाचरण)| से होने| की धातु| की चेतना|-इन्द्रिय)", "चित्त")], []),
    ("ceto", CETO, [(W + "मन" + E, "चित्त")], []),   # review #2
    ("mano", r"\bmano\b|^mano|manaso\b|manasā\b", [(W + "अंतःकरण" + E, "मन")], []),
    ("mānasa", r"\bmānasaṃ\b", [("मानसिक क्रिया", "मानस")], [("hi", "मानस", "m")]),
    # ---- new pi-2 terms (profile)
    ("samudaya", r"samuday", [(W + "उत्पत्ति" + E, "समुदय")], [("hi", "समुदय", "m")]),
    ("nirodha", r"nirodh", [(W + "अंत" + E, "निरोध"), (W + "समाप्ति" + E, "निरोध")], []),
    ("sammappadhāna", r"sammappadhān", [("सही प्रयत्नों", "सम्यक प्रधानों"), ("सही प्रयत्न", "सम्यक प्रधान")], []),
    ("padhāna", r"padhān MINUS sammappadhān", [("प्रयत्न की रचनाओं", "प्रधान-संस्कारों"), ("प्रयत्न की रचना", "प्रधान-संस्कार"),
                                               (W + "प्रयत्न" + E, "प्रधान")], []),
    ("iddhipāda", r"iddhipād", [("सिद्धि के आधार", "ऋद्धिपाद"), ("सिद्धि का आधार", "ऋद्धिपाद")], []),
    ("iddhi", r"^iddhi$", [(W + "सिद्धि" + E, "ऋद्धि")], []),
    ("anupassanā", r"nupass(?:an|ī)", [(W + "अवलोकनों" + E, "अनुपश्यनाओं"), (W + "अवलोकन" + E, "अनुपश्यना")],
     [("hi", "अनुपश्यना", "f")]),
    ("appamaññā", r"appamañ", [("असीम भाव", "अप्रमाण")], []),
    ("vimutti", r"vimutti|vimuttī", [("मन की मुक्ति", "चित्त की विमुक्ति"), (W + "मुक्ति" + E, "विमुक्ति")], []),
    ("anusaya", r"nusay", [("सुप्त प्रवृत्तियों", "अनुशयों"), ("सुप्त प्रवृत्ति", "अनुशय")], [("hi", "अनुशय", "m")]),
    ("māna", MANA, [("अहंकार पर अहंकार", "मानातिमान"), ("^पर अहंकार$", "अतिमान"), ("^अति-अहंकार$", "अतिमान"),
                    ("हीनता का अहंकार", "हीनमान"), ("उपलब्धि का झूठा अहंकार", "अधिमान"), ("मैं हूँ का अहंकार", "अस्मिमान"),
                    (W + "अहंकार" + E, "मान")], []),
    ("vipariyāsa", r"vipariyās", [(W + "उलटापन" + E, "विपर्यास"), ("^उलटा$", "विपर्यास")], []),   # review #12
    ("vihiṃsā", r"vihiṃs(?!an|ūparat)", [(W + "अहिंसा" + E, "अविहिंसा"), (W + "हिंसा" + E, "विहिंसा")], []),
    ("nekkhamma", r"nekkhamm", [(W + "त्याग" + E, "नैष्क्रम्य")], []),
    ("sikkhāpada", r"sikkhāpad", [("प्रशिक्षण के नियम", "शिक्षापद"), ("प्रशिक्षण-नियम", "शिक्षापद")], []),
    ("ariya puggala (paths)", r"^sotāpatti$|^sakadāgāmi$|^anāgāmi$|^arahatta$",
     [("धारा में प्रवेश", "स्रोतापत्ति"), ("एक बार लौटना", "सकृदागामी"), ("फिर न लौटना", "अनागामी"), ("अर्हत्-पद", "अर्हत्त्व")], []),
    # dhamma last (परिघटना f -> धम्म m; the mind-object and the Teaching too)
    ("dhamma", r"dhamm MINUS bhidhamm|diṭṭhadhamm|diṭṭheva dhamm|\badhamm|vipākadhamm|vipariṇāmadhamm|abbhutadhamm|anudhamm",
     [("मन के विषयों (?:का|के) इंद्रिय-क्षेत्र", "धम्मों का आयतन"), ("मन के विषयों (?:का|की) तत्व", "धम्मों की धातु"),
      ("मन के विषयों", "धम्मों"), ("मन (?:का|के) विषय", "धम्म"),
      (W + "परिघटनाओं" + E, "धम्मों"), (W + "परिघटनाएँ" + E, "धम्म"), (W + "परिघटना" + E, "धम्म"),
      (W + "शिक्षा" + E, "धम्म")], [("hi", "धम्म", "m")]),
]

# Marathi oblique stems before -ची / -चे and their direct forms (X-इन्द्रिय compounds, D6)
MR_OBL = {"मना": "मन", "वीर्या": "वीर्य", "उपेक्षे": "उपेक्षा", "स्मृती": "स्मृती", "समाधी": "समाधी", "श्रद्धे": "श्रद्धा",
          "प्रज्ञे": "प्रज्ञा", "स्त्रीत्वा": "स्त्रीत्व", "पुरुषत्वा": "पुरुषत्व", "दुःखा": "दुःख", "सुखा": "सुख", "आनंदा": "आनंद",
          "खिन्नते": "खिन्नता", "डोळ्या": "डोळा", "काना": "कान", "नाका": "नाक", "जिभे": "जीभ", "शरीरा": "शरीर", "प्रीती": "प्रीती"}

MR = [
    # ---- new pi-2 terms that must run before the pi-1 term rules
    ("satipaṭṭhāna", r"satipaṭṭhān", [("सजगतेच्या आधारां", "स्मृतिप्रस्थानां"), ("सजगतेचा आधार", "स्मृतिप्रस्थान")], []),
    ("paṭisambhidā", r"paṭisambhid", [("भाषेचे विश्लेषणात्मक ज्ञान", "निरुक्ति-प्रतिसम्भिदा"),
                                       ("अर्थाचे विश्लेषणात्मक ज्ञान", "अर्थ-प्रतिसम्भिदा"),
                                       ("शिकवणीचे विश्लेषणात्मक ज्ञान", "धम्म-प्रतिसम्भिदा"),
                                       ("प्रतिभेचे विश्लेषणात्मक ज्ञान", "प्रतिभान-प्रतिसम्भिदा"),
                                       ("विश्लेषणात्मक ज्ञाना(?=[" + L + "])", "प्रतिसम्भिदे"), ("विश्लेषणात्मक ज्ञान", "प्रतिसम्भिदा")],
     [("mr", "प्रतिसम्भिदा", "n", "f")]),
    ("nirutti (paṭisambhidā member)", r"^nirutti$", [("^भाषा$", "निरुक्ती")], []),
    ("samāpatti", r"samāpatt|samāpann", [("ध्यान-प्राप्ती", "समापत्ती"), (W + "प्राप्ती(?=[" + L + "])", "समापत्ती")], []),
    ("vimokkha", r"vimokkh", [("मुक्तीची अवस्था", "विमोक्ष")], []),
    ("ākāsānañcāyatana", r"ākāsānañc", [("अनंत आकाशाच्या क्षेत्रा", "आकाशानन्त्यायतना"), ("अनंत आकाशाचे क्षेत्र", "आकाशानन्त्यायतन"),
                                       ("अनंत आकाश", "आकाशानन्त्य")], []),
    ("viññāṇañcāyatana", r"viññāṇañc", [("अनंत चेतनेच्या क्षेत्रा", "विज्ञानानन्त्यायतना"), ("अनंत चेतनेचे क्षेत्र", "विज्ञानानन्त्यायतन"),
                                       ("अनंत चेतना", "विज्ञानानन्त्य")], []),
    ("ākiñcaññāyatana", r"ākiñcañ", [("काहीही नसण्याच्या क्षेत्रा", "आकिंचन्यायतना"), ("काहीही नसण्याचे क्षेत्र", "आकिंचन्यायतन"),
                                     ("काहीही नसणे", "आकिंचन्य")], []),
    ("nevasaññānāsaññāyatana", r"nevasaññ",
     [("ओळख आणि ओळखीचा अभाव या दोन्हींच्या पलीकडील क्षेत्रा", "नैवसंज्ञानासंज्ञायतना"),
      ("ना ओळख ना ओळखीचा अभाव या क्षेत्रा", "नैवसंज्ञानासंज्ञायतना"),
      ("ओळख आणि ओळखीचा अभाव या दोन्हींच्या पलीकडील क्षेत्र", "नैवसंज्ञानासंज्ञायतन"),
      ("ना ओळख ना ओळखीचा अभाव", "नैवसंज्ञानासंज्ञा"), ("ओळख आणि ओळखीचा अभाव या दोन्हींच्या पलीकडील", "नैवसंज्ञानासंज्ञा")], []),
    ("kāmāvacara", r"kāmāvacar", [("इंद्रियसुखांच्या लोकाशी संबंधित", "कामावचर"), ("इंद्रियसुखांच्या लोकातील", "कामावचर")], []),
    ("rūpāvacara", r"(?<!a)rūpāvacar", [("सूक्ष्म भौतिक व अभौतिक लोकाशी संबंधित", "रूपावचर व अरूपावचर"),
                                        ("सूक्ष्म भौतिक व अभौतिक (?=ध्यान-प्राप्ती|समापत्ती)", "रूपावचर व अरूपावचर "),
                                        ("सूक्ष्म भौतिक लोकाशी संबंधित", "रूपावचर")], []),
    ("arūpāvacara", r"arūpāvacar", [(W + "अभौतिक लोकाशी संबंधित", "अरूपावचर")], []),
    ("kusala", r"kusal MINUS \bakusal|(?<!mah)ākusal|kusalat", [(W + "हितकारक" + E, "कुशल")], []),
    ("akusala", r"\bakusal|(?<!mah)ākusal", [(W + "हानिकारक" + E, "अकुशल"), (W + "हितकारक" + E, "कुशल")], []),
    ("abyākata", r"byākat", [("नैतिकदृष्ट्या अनिर्धारित", "अव्याकृत")], []),
    ("āyatana", r"āyatan|^chaṭṭh MINUS sippāyatan|kammāyatan", [("इंद्रिय-क्षेत्रां", "आयतनां"), ("इंद्रिय-क्षेत्रे", "आयतने"), ("इंद्रिय-क्षेत्र", "आयतन"),
                                    (r"(?<![" + L + r"-])क्षेत्रां", "आयतनां"), (r"(?<![" + L + r"-])क्षेत्रे", "आयतने"),
                                    (r"(?<![" + L + r"-])क्षेत्र", "आयतन")], []),
    ("cetasika", r"cetasik", [("मनाचे सहचर असलेलेच", "चेतसिकच"), ("मनाचे सहचर असलेल(?:ा|े|ी)", "चेतसिक"),
                              ("मनाचे सहचर नसलेले", "चेतसिक नसलेले"), ("मनाचे सहचर नसलेला", "चेतसिक नसलेला"), ("मनाचे सहचर", "चेतसिक")], []),
    ("āsava", r"(?<!parām)āsav MINUS koṭṭhāsav", [("मनाच्या मळां", "आस्रवां"), ("मनाच(?:ा|े) मळ" + E, "आस्रव"),
                                                  (W + "मळां", "आस्रवां"), (W + "मळा(?=[" + L + "])", "आस्रवा"), (W + "मळ" + E, "आस्रव")], []),
    ("kilesa", r"kiles|kiliṭṭh", [("मनाच्या क्लेशां", "क्लेशां"), ("मनाचे क्लेश", "क्लेश"), ("मनाचा क्लेश", "क्लेश")], []),
    ("ekaggatā", r"ekaggat", [("मनाची एकाग्रता", "चित्ताची एकाग्रता")], []),
    ("citta", r"citt MINUS citt(?:ass)?ekaggat",
     [(W + "मन(?=[ाे]|(?![" + L + "]))(?!ाच्या विषय|ाचे विषय|ाचे आयतन|ाचा धातू|ाचे तत्त्व|ाच्या चेतन|ाचे दुराचरण|ाचे सदाचरण|ाच्या संपर्क|ाचा संपर्क)",
       "चित्त")], []),
    ("ceto", CETO, [(W + "मन(?=[ाे]|(?![" + L + "]))", "चित्त")], []),   # review #2
    ("mano", r"\bmano\b|^mano|manaso\b|manasā\b", [(W + "अंतःकरण", "मन")], []),
    ("khandha", r"khandh MINUS khandharas|dukkhakkhandh|āpattikkhandh",
     [(W + "समूहां", "स्कन्धां"), (W + "समूहा(?=[" + L + "])", "स्कन्धा"), (W + "समूह" + E, "स्कन्ध")], []),
    ("dukkhakkhandha", r"dukkhakkhandh", [(W + "समूहा(?=[" + L + "])", "पुंजा"), (W + "समूह" + E, "पुंज")], []),
    ("rūpa", r"rūp MINUS \barūp|rūpāvacar|rūpūpapatt|rūpārammaṇ|rūpāyatan|rūpadhāt|rūpabhav|rūparāg|rūpī|rūpino",
     [("भौतिक रूप", "रूप")], []),
    ("upādā rūpa", r"upādā(?!n|y?iṇ)|upādāya", [("मूळ भौतिक घटकांवर आधारलेल(?:ा|ी|े|्या) रूप", "उपादाय रूप"),
                                                ("मूळ भौतिक घटकांवर आधारलेल(?:ा|ी|े|्या)", "उपादाय")], []),
    ("mahābhūta", r"mahābhūt", [("मूळ भौतिक घटकां", "महाभूतां"), ("मूळ भौतिक घटक", "महाभूत")], []),
    ("vedanā (implied)", r"^(?:nir|s)āmisaṃ (?:dukkhaṃ|sukhaṃ|adukkhamasukhaṃ)$", [(W + "अनुभूती" + E, "वेदना")], []),
    ("dhātu (implied)", r"^(?:bāhirā|ajjhattikā) (?:tejo|vāyo|āpo|ākāsa|pathavī)", [("चे तत्त्व" + E, "चा धातू")], []),
    ("vedanā", r"vedan", [(W + "अनुभूतीं", "वेदनां"), (W + "अनुभूती(?=[" + L + "])", "वेदने"), (W + "अनुभूती" + E, "वेदना")], []),
    ("saññā", r"saññ MINUS saññit|nevasaññ", [(W + "ओळखीं", "संज्ञां"), (W + "ओळखी(?=[" + L + "])", "संज्ञे"),
                                              (W + "ओळखी" + E, "संज्ञा"),
                                              (W + "ओळख" + E + "(?! पटव| करून)", "संज्ञा")], []),
    ("abhisaṅkhāra", r"bhisaṅkhār", [("घडवणारी मानसिक रचना", "घडवणारा अभिसंस्कार"), ("^मानसिक रचना$", "अभिसंस्कार")], []),
    ("saṅkhāra", r"saṅkhār MINUS \b(?:a|sa)saṅkhār|padhānasaṅkhār|bhisaṅkhār",
     [("मानसिक रचनां", "संस्कारां"), ("मानसिक रचने", "संस्कारा"), ("मानसिक रचना" + E, "संस्कार"), (W + "रचना" + E, "संस्कार")],
     [("mr", "संस्कार", "f", "m"), ("mr", "संस्कार", "f", "m", True)]),
    ("phoṭṭhabba", r"phoṭṭhabb", [(W + "स्पर्शा(?=[" + L + "])", "स्प्रष्टव्या"), (W + "स्पर्श" + E, "स्प्रष्टव्य")], []),
    ("viññāṇa", r"viññāṇ|viññeyy", [
        ("(" + SENSE_MR + ")च्या चेतनां", r"\1द्वारे होणाऱ्या विज्ञानां"),
        ("(" + SENSE_MR + ")च्या चेतने(?=[" + L + "])", r"\1द्वारे होणाऱ्या विज्ञाना"),
        ("(" + SENSE_MR + ")ची चेतना" + E, r"\1द्वारे होणारे विज्ञान"),
        (W + "चेतनां", "विज्ञानां"), (W + "चेतने(?=[" + L + "])", "विज्ञाना"), (W + "चेतना" + E, "विज्ञान")],
     [("mr", "विज्ञान", "f", "n")]),
    ("phassa", r"phass", [(W + "संपर्का(?=[" + L + "])", "स्पर्शा"), (W + "संपर्क" + E, "स्पर्श")], []),
    ("cetanā", r"cetan", [(W + "इराद्यां", "चेतनां"), (W + "इराद्या(?=[" + L + "])", "चेतने"), (W + "इरादा" + E, "चेतना"),
                          ("हेतुपूर्वक ठरवणे", "संचेतना")], [("mr", "चेतना", "m", "f")]),
    ("vitakka", r"vitakk", [("आरंभिक विचार", "वितर्क")], []),
    ("vicāra", r"vicār", [("सततच्या विचार", "विचार"), ("सततचा विचार", "विचार")], []),
    ("pīti", r"pīti", [(W + "उल्हासा(?=[" + L + "])", "प्रीती"), (W + "उल्हास" + E, "प्रीती"), ("उल्हासित मनाचा", "प्रीतियुक्त मनाचा")],
     [("mr", "प्रीती", "m", "f")]),
    ("upekkhā", r"upekkh MINUS anupekkh", [(W + "समभावा(?=[" + L + "])", "उपेक्षे"), (W + "समभाव" + E, "उपेक्षा")],
     [("mr", "उपेक्षा", "m", "f")]),
    ("samādhi", r"samādh", [(W + "एकाग्रते(?=[" + L + "])", "समाधी"), (W + "एकाग्रता" + E, "समाधी")], []),
    ("sati", r"\bsati\b|\bsatiṃ|\bsatiyā|satindriy|sammāsati|micchāsati|satibal|satisambojjh|satipaṭṭhān|satimā|upekkhāsati"
             r"|\basati\b|\bassati\b|muṭṭhass|appamussanat|sarati",
     [(W + "सजगते(?=[" + L + "])", "स्मृती"), (W + "सजगता" + E, "स्मृती")], []),
    ("vīriya", r"vīriy|viriy", [(W + "उत्साहा(?=[" + L + "])", "वीर्या"), (W + "उत्साह" + E, "वीर्य")], [("mr", "वीर्य", "m", "n")]),
    ("vipāka", r"vipāk", [("परिणाम देणाऱ्या स्वभावाचा", "विपाक देणाऱ्या स्वभावाचा"), ("परिणामरूप", "विपाक"),
                          ("कर्माचा परिणाम", "कम्म-विपाक"), (W + "परिणामां", "विपाकां"), (W + "परिणामा(?=[" + L + "])", "विपाका"),
                          (W + "परिणाम" + E, "विपाक")], []),
    ("kiriya", r"kiriy", [("क्रियात्मक", "क्रिया")], []),
    ("ārammaṇa", r"ārammaṇ|ārabbh", [
        (r"(?<!मनाच्या )(?<!मनाचे )" + W + "विषयां(?!चा विषय)", "आलम्बनां"),
        (r"(?<!मनाच्या )(?<!मनाचे )" + W + "विषया(?=[" + L + "])(?!ला विषय)", "आलम्बना"),
        (r"(?<!मनाच्या )(?<!मनाचे )" + W + "विषय" + E + r"(?! होणा| न होणा)", "आलम्बन"),
        ("ला विषय करणार", "ला आलम्बन करणार")],
     [("mr", "आलम्बन", "m", "n")]),
    ("lokiya", r"lokiy", [("या जगाशी संबंधित", "लौकिक")], []),
    ("lokuttara", r"lokuttar", [("जगाच्या पलीकडील", "लोकोत्तर")], []),
    ("kasiṇa", r"kasiṇ", [("ध्यान-साधनावर आधारित", "कसिण"), ("ध्यान-साधन", "कसिण")], []),
    ("bhava", r"bhav(?!at|ant|eyy|issa|ena|ati|anti|issanti|iss)|\bbhav$",
     [(W + "अस्तित्वा(?=[" + L + "])", "भवा"), (W + "अस्तित्व" + E, "भव"), ("भव नष्ट होते", "भव नष्ट होतो")], [("mr", "भव", "n", "m")]),
    ("hetu", r"het[uū]", [(W + "मुळां", "हेतूं"), (W + "मुळा(?=[" + L + "])", "हेतू"), (W + "मुळे" + E, "हेतू"), (W + "मूळ" + E, "हेतू"), (W + "मूळच" + E, "हेतूच"),
],
     [("mr", "हेतू", "n", "m")]),
    ("saṃyojana", r"saṃyojan|saññojan", [(W + "बंधनां", "संयोजनां"), (W + "बंधने" + E, "संयोजने"), (W + "बंधन" + E, "संयोजन")], []),
    ("gantha", r"ganth", [(W + "गाठीं", "ग्रन्थां"), (W + "गाठी(?=[" + L + "])", "ग्रन्था"), (W + "गाठी" + E, "ग्रन्थ"),
                          (W + "गाठ" + E, "ग्रन्थ")], [("mr", "ग्रन्थ", "f", "m")]),
    ("ogha", r"ogh", [(W + "पुरां", "ओघां"), (W + "पुरा(?=[" + L + "])", "ओघा"), (W + "पूर" + E, "ओघ")], []),
    ("yoga", r"(?<!ā)(?<!pa)(?<!vi)yog(?!akkhem|ic)", [(W + "जोखडां", "योगां"), (W + "जोखडा(?=[" + L + "])", "योगा"),
                                                      (W + "जोखडे" + E, "योग"), (W + "जोखड" + E, "योग")], [("mr", "योग", "n", "m")]),
    ("nīvaraṇa", r"nīvaraṇ", [(W + "अडथळ्यां", "नीवरणां"), (W + "अडथळ्या(?=[" + L + "])", "नीवरणा"), (W + "अडथळे" + E, "नीवरणे"),
                              (W + "अडथळा" + E, "नीवरण")], [("mr", "नीवरण", "m", "n")]),
    ("sīlabbatupādāna", r"sīlabbatupādān", [("कर्मकांड आणि व्रतांना धरून ठेवणे", "शीलव्रतोपादान")], []),
    ("upādāna", r"upādān", [("स्वतः धरून ठेवण्याचा प्रकार असलेला", "स्वतः उपादान असलेला"),
                            (r"([" + L + r"]+)ांना धरून ठेवणे", r"\1ांचे उपादान"), (r"([" + L + r"]+)ीला धरून ठेवणे", r"\1ीचे उपादान"),
                            (r"([" + L + r"]+)ाला धरून ठेवणे", r"\1ाचे उपादान"),
                            ("धरून ठेवण्या", "उपादाना"), ("धरून ठेवणे", "उपादान")], []),
    ("parāmāsa", r"parāmās|parāmaṭṭh", [("चुकीच्या धारणां", "परामर्शां"), ("चुकीच्या धारणे", "परामर्शा"), ("चुकीची धारणा", "परामर्श")],
     [("mr", "परामर्श", "f", "m")]),
    ("paṭiccasamuppanna", r"paṭiccasamuppann", [("परस्परावलंबनाने उत्पन्न झालेल(?:ा|े|ी|्या)", "प्रतीत्यसमुत्पन्न")], []),
    ("paṭicca", r"^paṭicca$", [(W + "परस्परावलंबन" + E, "प्रतीत्य")], []),
    ("paccaya", r"paccay MINUS idappaccayat|^paccayatā$", [(r"^(.+)मुळे$", r"\1च्या प्रत्ययाने"), (W + "आधारां", "प्रत्ययां"),
                                               (W + "आधारा(?=[" + L + "])", "प्रत्यया"), (W + "आधार" + E, "प्रत्यय"), (r"^मुळे$", "प्रत्ययाने")], []),
    ("dhātu", r"dhāt", [(W + "तत्त्वां", "धातूं"), (W + "तत्त्वा(?=[" + L + "])", "धातू"), (W + "तत्त्वे" + E, "धातू"),
                        (W + "तत्त्व" + E, "धातू"), ("वेगळी धातू", "वेगळे धातू")],
     [("mr", "धातू", "n", "m"), ("mr", "धातू", "n", "m", True)]),
    ("puthujjana", r"puthujjan", [("सामान्य व्यक्ती", "पृथग्जन")], []),
    ("sekkha", r"sekkh", [("अजून शिकत असलेला", "शैक्ष"), ("शिकणे पूर्ण झालेला", "अशैक्ष")], []),
    ("nāma", r"^nām(?:a|aṃ|añca)$|nāmarūp|^nāmapaccay", [("मानसिक बाजू", "नाम")], []),
    ("samatha", r"samath", [(W + "शांती(?=[" + L + "])", "शमथा"), (W + "शांती" + E, "शमथ")], [("mr", "शमथ", "f", "m")]),
    ("vipassanā", r"vipassan", [(W + "अंतर्दृष्टी(?=[" + L + "])", "विपश्यने"), (W + "अंतर्दृष्टी" + E, "विपश्यना")], []),
    ("anottappa", r"anottapp", [("वाईट कृत्याची भीती नसण्याची वृत्ती", "अनपत्राप्य"), ("वाईट कृत्याची भीती नसणे", "अनपत्राप्य")], []),
    ("alobha", r"\balobh", [("लोभाचा अभाव", "अलोभ")], []),
    ("adosa", r"\bados", [("द्वेषाचा अभाव", "अद्वेष")], []),
    ("amoha", r"\bamoh", [("मोहाचा अभाव", "अमोह")], []),
    ("anabhijjhā", r"anabhijjh", [("हव्यासाचा अभाव", "अनभिध्या")], []),
    ("abhijjhā", r"(?<!an)[aā]bhijjh", [(W + "हव्यासा(?=[" + L + "])", "अभिध्ये"), (W + "हव्यास" + E, "अभिध्या")], [("mr", "अभिध्या", "m", "f")]),
    ("abyāpāda", r"abyāpād", [("दुर्भावनेच्या अभावा", "अव्यापादा"), ("दुर्भावनेचा अभाव", "अव्यापाद")], []),
    ("byāpāda", r"(?<!a)byāpād", [(W + "दुर्भावने(?=[" + L + "])", "व्यापादा"), (W + "दुर्भावना" + E, "व्यापाद")], [("mr", "व्यापाद", "f", "m")]),
    ("avijjā", r"avijj", [(W + "अज्ञाना(?=[" + L + "])", "अविद्ये"), (W + "अज्ञान" + E, "अविद्या")], [("mr", "अविद्या", "n", "f")]),
    ("vicikicchā", r"vicikicch", [(W + "संशया(?=[" + L + "])", "विचिकित्से"), (W + "संशय" + E + "(?! घेणे)", "विचिकित्सा")],
     [("mr", "विचिकित्सा", "m", "f")]),
    ("uddhacca", r"uddhacc", [(W + "अस्वस्थते(?=[" + L + "])", "औद्धत्या"), (W + "अस्वस्थता" + E, "औद्धत्य")], [("mr", "औद्धत्य", "f", "n")]),
    ("kukkucca", r"kukkucc", [(W + "पश्चात्तापा(?=[" + L + "])", "कौकृत्या"), (W + "पश्चात्ताप" + E + "(?! करणे)", "कौकृत्य")],
     [("mr", "कौकृत्य", "m", "n")]),
    ("thīna", r"thīn|\bthin(?!at)", [(W + "आळसा(?=[" + L + "])", "स्त्याना"), (W + "आळस" + E, "स्त्यान")], [("mr", "स्त्यान", "m", "n")]),
    ("middha", r"middh", [(W + "सुस्ती(?=[" + L + "])", "मिद्धा"), (W + "सुस्ती" + E, "मिद्ध")], [("mr", "मिद्ध", "f", "n")]),
    ("macchariya", r"macchar", [(W + "कंजूसपणा(?=[" + L + "])", "मात्सर्या"), (W + "कंजूसपणा" + E, "मात्सर्य")], [("mr", "मात्सर्य", "m", "n")]),
    ("muditā", r"mudit MINUS \bmudito\b", [("इतरांच्या सुखातील आनंदा(?=[" + L + "])", "मुदिते"), ("इतरांच्या सुखातील आनंद", "मुदिता")], []),
    ("manasikāra", r"manasikār", [(W + "मनोयोगा(?=[" + L + "])", "मनस्कारा"), (W + "मनोयोग" + E, "मनस्कार")], []),
    ("sampajañña", r"sampajañ", [("स्पष्ट जाणिवे", "सम्प्रजन्या"), ("स्पष्ट जाणीव", "सम्प्रजन्य")], []),
    ("sambojjhaṅga", r"sambojjhaṅg", [(r"(\S+(?:ची|चा|चे|च्या) \S+) हे जागृतीचे अंग", r"\1 हे सम्बोध्यंग"),
                                      (W + r"([" + L + r"]+) हे जागृतीचे अंग", r"\1-सम्बोध्यंग"), ("जागृतीचे अंग", "सम्बोध्यंग")], []),
    ("bojjhaṅga", r"(?<!sam)bojjhaṅg", [("जागृतीचे अंग", "बोध्यंग")], []),
    ("viññatti", r"viññatt", [("प्रकट अभिव्यक्ती", "विज्ञप्ती")], []),
    ("paṭigha", r"(?<!p)paṭigh(?!āt) MINUS sappaṭigh|appaṭigh", [(W + "तिटकाऱ्या(?=[" + L + "])", "प्रतिघा"), (W + "तिटकारा" + E, "प्रतिघ")], []),
    ("passaddhi", r"passaddh", [(W + "प्रशांती" + E, "प्रश्रब्धी")], []),
    ("sīla", r"(?<!dus)(?<!a)sīl(?!abbat)", [(W + "सदाचारी" + E, "शीलवान"), (W + "सदाचारा(?=[" + L + "])", "शीला"),
                                           (W + "सदाचार" + E, "शील")], []),
    ("sīlabbata", r"sīlabbat(?!upādān|aparāmās)", [(W + "व्रत" + E, "शीलव्रत")], []),
    ("sakkāya", r"sakkāy", [(W + "स्वत्व" + E, "सत्काय")], []),
    # ---- new pi-2 terms (profile)
    ("samudaya", r"samuday", [(W + "उत्पत्ती" + E, "समुदय")], [("mr", "समुदय", "f", "m")]),
    ("nirodha", r"nirodh", [("च्या अंत" + E, "चा निरोध"), ("लोप पावण्याची तृष्णा", "निरोधाची तृष्णा"), (W + "अंता(?=[" + L + "])", "निरोधा"),
                            (W + "अंत" + E, "निरोध"), (W + "लोप" + E, "निरोध")], []),
    ("sammappadhāna", r"sammappadhān", [("योग्य प्रयत्नां", "सम्यक प्रधानां"), ("योग्य प्रयत्न", "सम्यक प्रधान")],
     [("mr", "सम्यक प्रधान", "m", "n")]),
    ("padhāna", r"padhān MINUS sammappadhān", [("निकराच्या प्रयत्नाची रचना", "प्रधान-संस्कार"), (W + "प्रयत्नां", "प्रधानां"),
                                               (W + "प्रयत्ना(?=[" + L + "])", "प्रधाना"), (W + "प्रयत्न" + E, "प्रधान")], []),
    ("iddhipāda", r"iddhipād", [("सिद्धीच्या आधारा", "ऋद्धिपादा"), ("सिद्धीचा आधार", "ऋद्धिपाद")], []),
    ("iddhi", r"^iddhi$", [(W + "सिद्धी" + E, "ऋद्धी")], []),
    ("anupassanā", r"nupass(?:an|ī)", [(W + "निरीक्षणा(?=[" + L + "])", "अनुपश्यने"), (W + "निरीक्षण" + E, "अनुपश्यना")],
     [("mr", "अनुपश्यना", "n", "f")]),
    ("appamaññā", r"appamañ", [(W + "अमर्याद" + E, "अप्रमाण")], []),
    ("vimutti", r"vimutti|vimuttī", [("मनाची मुक्ती", "चित्ताची विमुक्ती"), (W + "मुक्ती" + E, "विमुक्ती")], []),
    ("anusaya", r"nusay", [("सुप्त प्रवृत्तीं", "अनुशयां"), ("सुप्त प्रवृत्ती", "अनुशय")], [("mr", "अनुशय", "f", "m")]),
    ("māna", MANA, [("अहंकारावर अहंकार", "मानातिमान"), ("^अतिअहंकार$", "अतिमान"), ("स्वतःला हीन मानण्याचा अहंकार", "हीनमान"),
                    ("प्राप्त झाल्याचा अहंकार", "अधिमान"), ("“मी आहे” हा अहंकार", "अस्मिमान"),
                    (W + "अहंकारा(?=[" + L + "])", "माना"), (W + "अहंकार" + E, "मान")], []),
    ("vipariyāsa", r"vipariyās", [(W + "उलटा" + E, "विपर्यास")], []),
    ("vihiṃsā", r"vihiṃs(?!an|ūparat)", [(W + "अहिंसे(?=[" + L + "])", "अविहिंसे"), (W + "अहिंसा" + E, "अविहिंसा"),
                                         (W + "हिंसे(?=[" + L + "])", "विहिंसे"), (W + "हिंसा" + E, "विहिंसा")], []),
    ("nekkhamma", r"nekkhamm", [(W + "त्यागा(?=[" + L + "])", "नैष्क्रम्या"), (W + "त्याग" + E, "नैष्क्रम्य")], []),
    ("sikkhāpada", r"sikkhāpad", [("प्रशिक्षणाचा नियम", "शिक्षापद")], [("mr", "शिक्षापद", "m", "n")]),
    ("ariya puggala (paths)", r"^sotāpatti$|^sakadāgāmi$|^anāgāmi$|^arahatta$",
     [("प्रवाहात प्रवेश", "स्रोतापत्ती"), ("एकदा परतणे", "सकृदागामी"), ("पुन्हा न परतणे", "अनागामी"), ("अर्हतपद", "अर्हत्त्व")], []),
    ("indriya", r"ndriy", [
        (W + "(" + "|".join(MR_OBL) + ")(?:ची क्षमता|चे इंद्रिय)" + E, lambda m: MR_OBL[m.group(1)] + "-इंद्रिय"),
        (W + "जीवनशक्तीची क्षमता" + E, "जीवितेन्द्रिय"),
        (W + "क्षमतां", "इंद्रियां"), (W + "क्षमते", "इंद्रिया"), (W + "क्षमता" + E, "इंद्रिय")],
     [("mr", "इंद्रिय", "f", "n"), ("mr", "इन्द्रिय", "f", "n", True), ("mr", "इंद्रिय", "f", "n", True)]),
    ("dhamma", r"dhamm MINUS bhidhamm|diṭṭhadhamm|diṭṭheva dhamm|\badhamm|vipākadhamm|vipariṇāmadhamm|abbhutadhamm|anudhamm|asaddhamm",
     [("मनाच्या विषयांचे इंद्रिय-क्षेत्र", "धम्मांचे आयतन"), ("मनाच्या विषयांचे तत्त्व", "धम्मांचा धातू"),
      ("मनाच्या विषयांना विषय करणारा", "धम्मांना आलम्बन करणारा"), ("मनाच्या विषयां", "धम्मां"), ("मनाचे विषय", "धम्म"),
      (W + "घटनां", "धम्मां"), (W + "घटने(?=[" + L + "])", "धम्मा"), (W + "घटना" + E, "धम्म"),
      (W + "शिकवणी(?=[" + L + "])", "धम्मा"), (W + "शिकवण" + E, "धम्म")],
     [("mr", "धम्म", "f", "m", True)]),
    # after the swaps: «Xचा उपादानाचा स्कन्ध» → «उपादानाचा विषय होणारा Xचा स्कन्ध» (as the Hindi and pi-1 upādāniya)
    ("upādānakkhandha", r"upādānakkhandh", [(r"^(\S+) उपादानाचा स्कन्ध$", r"उपादानाचा विषय होणारा \1 स्कन्ध")], []),
]


# ---------------------------------------------------------------- 2b. the decisions of 2026-11-30 and the review fixes that
# change an approved pi-1 form. The user resolved every open decision as review-terms.md §4 recommends ("Yes, apply all",
# correct-brief.md): D5b, D15a, D15b, D16, D17, D20 (cetovimutti), D21, D22, D23, D26, D27, D28, D29, and review #19.
# They run after the term rules on EVERY sense, the senses carried from the approved pi-1 termbase too; a carried sense
# they change is a pi-1 back-port item (decided-backport-*.tsv, pi1-backport-proposal.md). Same rule format as HR / MR.
SNH = "आँख|कान|नाक|जीभ|शरीर"
SN_HI = {"आँख": "चक्षु", "कान": "श्रोत्र", "नाक": "घ्राण", "जीभ": "जिह्वा", "शरीर": "काय"}
SN_HI_V = dict(SN_HI, **{"मन": "मनो"})     # viññāṇa: चक्षुविज्ञान … कायविज्ञान, मनोविज्ञान (the manuals' forms)
SN_HI_I = {"आँख": "चक्षुरिन्द्रिय", "कान": "श्रोत्रेन्द्रिय", "नाक": "घ्राणेन्द्रिय", "जीभ": "जिह्वेन्द्रिय", "शरीर": "कायेन्द्रिय"}
SNM = "डोळ्या|काना|नाका|जिभे|शरीरा"
SN_MR_O = {"डोळ्या": "चक्षू", "काना": "श्रोत्रा", "नाका": "घ्राणा", "जिभे": "जिह्वे", "शरीरा": "काया"}   # oblique stems
SN_MR_V = {"डोळ्या": "चक्षु", "काना": "श्रोत्र", "नाका": "घ्राण", "जिभे": "जिह्वा", "शरीरा": "काय", "मना": "मनो"}
SN_MR_I = {"डोळा": "चक्षुरिन्द्रिय", "कान": "श्रोत्रेन्द्रिय", "नाक": "घ्राणेन्द्रिय", "जीभ": "जिह्वेन्द्रिय", "शरीर": "कायेन्द्रिय"}
# the sense faculty, base, element, consciousness, contact (technical); kāya as the physical body of the satipaṭṭhāna and
# the body parts, and the body door of action (kāyakamma, kāyaduccarita, kāyasaṅkhāra, kāyika) keep शरीर (decisions.md D15b)
SENSES_P = r"cakkh|\bsot(?!āpatt|āpann)|ghān|jivh|kāy|manoviññ|manindriy"
BARE_P = r"^(?:cakkhuṃ|cakkhu|cakkhunā|sotaṃ|sota|sotena|ghānaṃ|ghāna|ghānena|jivhā|jivhāya|kāyo|kāyena|kāya)$"

DEC_HR = [
    ("D15b sense names", SENSES_P, [
        (W + "(" + SNH + "|मन) से होने वाल[ाे] विज्ञान", lambda m: SN_HI_V[m.group(1)] + "विज्ञान"),
        (W + "(" + SNH + ")(?:-इ(?:ं|न्)द्रिय| की इ(?:ं|न्)द्रिय)", lambda m: SN_HI_I[m.group(1)]),
        (W + "मन की इ(?:ं|न्)द्रिय", "मन-इन्द्रिय"),
        (W + "(" + SNH + ") (का आयतन|की धातु|का स्पर्श|के स्पर्श|से जाना)", lambda m: SN_HI[m.group(1)] + " " + m.group(2))], []),
    ("D15b bare sense organs", BARE_P, [("^आँख$", "चक्षु"), ("^कान$", "श्रोत्र"), ("^नाक$", "घ्राण"), ("^जीभ$", "जिह्वा"),
                                       ("^शरीर$", "काय")], []),
    ("D5b sasaṅkhāra", r"^(?:a|sa)saṅkhār(?:ena|ik)", [("प्रेरणा सहित", "ससंस्कारिक")], []),
    ("D15a paṭipadā", r"paṭipad", [("प्रगति का ढंग", "प्रतिपदा"), (W + "प्रगति" + E, "प्रतिपदा")], []),
    ("D15a abhiññā", r"[aā]bhiññ(?!eyy)|abhijān", [("धीमे उच्च ज्ञान", "धीमी अभिज्ञा"), ("उच्च ज्ञान", "अभिज्ञा")], []),
    ("D16 title", r"^vibhaṅga$|^vibhaṅgapāḷi$|^vibhaṅgapakaraṇaṃ$",
     [("^विस्तृत विश्लेषण$", "विभङ्ग (विस्तृत विश्लेषण)"), ("^विस्तृत विश्लेषण ग्रंथ$", "विभङ्ग (विस्तृत विश्लेषण) ग्रंथ")], []),
    ("D17 vāyāma", r"vāyām", [("सम्यक प्रयास", "सम्यक व्यायाम"), (W + "प्रयास" + E, "व्यायाम")], []),
    ("D20 cetovimutti", r"cetovimutt", [("(मैत्री|करुणा|मुदिता|उपेक्षा) द्वारा चित्त की विमुक्ति", r"\1-चेतोविमुक्ति"),
                                         ("चित्त की विमुक्ति", "चेतोविमुक्ति")], []),
    ("D21 kāma", r"kām", [
        ("इ(?:ं|न्)द्रिय-सुखों के राग का अनुशय", "कामराग का अनुशय"), ("इ(?:ं|न्)द्रिय-सुखों (?:का|के) राग", "कामराग"),
        ("इ(?:ं|न्)द्रिय-सुखों की चाह", "कामच्छन्द"), ("इ(?:ं|न्)द्रिय-सुखों की तृष्णा", "कामतृष्णा"), ("इ(?:ं|न्)द्रिय-सुखों का आस्रव", "कामास्रव"),
        ("इ(?:ं|न्)द्रिय-सुखों के प्रति उपादान", "कामोपादान"), ("इ(?:ं|न्)द्रिय-सुखों (?:का|के) लोक", "कामधातु"),
        ("इ(?:ं|न्)द्रिय-सुखों की धातु", "काम की धातु"), ("इ(?:ं|न्)द्रिय-सुखों का भोग", "कामगुण"), ("इ(?:ं|न्)द्रिय-सुखों का विचार", "कामवितर्क"),
        ("इ(?:ं|न्)द्रिय-सुखों की संज्ञा", "कामसंज्ञा"), ("इ(?:ं|न्)द्रिय-सुखों में दुराचार", "कामों में मिथ्याचार"),
        (W + "इ(?:ं|न्)द्रिय-सुखों" + E, "कामों"), (W + "इ(?:ं|न्)द्रिय-सुख" + E, "काम")], [("hi", "कामच्छन्द", "m")]),
    ("D21 chanda", r"chand(?!ik)", [("चाह भरा राग", "छन्दराग"), (W + "चाह" + E, "छन्द")], [("hi", "छन्द", "m")]),
    ("D22 somanassa", r"somanass", [(W + "प्रसन्नता" + E, "सौमनस्य")], [("hi", "सौमनस्य", "m")]),
    ("D22 domanassa", r"domanass", [(W + "उदासी" + E, "दौर्मनस्य")], [("hi", "दौर्मनस्य", "m")]),
    ("D23 bhavataṇhā", r"bhavataṇh", [("अनस्तित्व की तृष्णा", "विभवतृष्णा"), ("अस्तित्व की तृष्णा", "भवतृष्णा")], []),
    ("D23 vibhava", r"vibhav", [(W + "अनस्तित्व" + E, "विभव"), ("^मिट जाना$", "विभव")], []),
    ("D26 paṭiccasamuppāda links", r"nāmarūp|saḷāyatan|jarāmaraṇ|paridev|upāyās", [
        ("नाम और रूप", "नामरूप"), ("छह आयतनों", "षडायतन"), ("छह आयतन", "षडायतन"), ("बुढ़ाप[ाे] और मृत्यु", "जरामरण"),
        (W + "विलाप" + E, "परिदेव"), (W + "निराशा" + E, "उपायास")], []),
    ("D28 sato, satimā", r"^sato$|^satimā$", [("^सजग$", "स्मृतिमान")], []),
    ("D28 sato sampajānakārī", r"^sato sampajānakārī$", [("सजग रहकर स्पष्ट समझ के साथ काम", "स्मृतिमान होकर सम्प्रजन्य के साथ आचरण")], []),
    ("D28 sampajāno", r"^sampajāno$|^sampajāna$", [("^स्पष्ट समझ रखते हुए$", "सम्प्रजान"), ("^स्पष्ट समझ$", "सम्प्रजान")], []),
    ("D28 sampajānakārī", r"sampajānakār", [("स्पष्ट समझ के साथ काम", "सम्प्रजन्य के साथ आचरण")], []),   # not काम: kāma's word now
    ("D28 samāhita", r"samāhit", [("^अनेकाग्र चित्त$", "असमाहित चित्त"), ("एकाग्रता से रहित", "असमाहित"), (W + "एकाग्र" + E, "समाहित")], []),
    ("D28 aṭṭhaṅgika", r"aṭṭhaṅgik", [("आठ अंगों वाला", "अष्टांगिक")], []),
    ("D29 dhammavicaya", r"dhammavicayasambojjh|^dhammavicaya$",
     [("धम्मों की छानबीन-सम्बोध्यंग", "धम्मविचय-सम्बोध्यंग"), ("^धम्मों की छानबीन$", "धम्मविचय")], []),
    ("review #19 micchācāra", r"micchācār", [(W + "दुराचार" + E, "मिथ्याचार")], []),
]

DEC_MR = [
    ("D15b sense names", SENSES_P, [
        (W + "(" + SNM + "|मना)द्वारे होणाऱ्या विज्ञाना", lambda m: SN_MR_V[m.group(1)] + "विज्ञाना"),
        (W + "(" + SNM + "|मना)द्वारे होणारे विज्ञान", lambda m: SN_MR_V[m.group(1)] + "विज्ञान"),
        (W + "(डोळा|कान|नाक|जीभ|शरीर)-इ(?:ं|न्)द्रिय", lambda m: SN_MR_I[m.group(1)]),
        (W + "(" + SNM + ")(चा धातू|चे आयतन|चा स्पर्श|च्या स्पर्श)", lambda m: SN_MR_O[m.group(1)] + m.group(2))], []),
    ("D15b bare sense organs", BARE_P, [("^डोळा$", "चक्षू"), ("^कान$", "श्रोत्र"), ("^नाक$", "घ्राण"), ("^जीभ$", "जिह्वा"),
                                       ("^शरीर$", "काय")], []),
    ("D5b sasaṅkhāra", r"^(?:a|sa)saṅkhār(?:ena|ik)", [("प्रयासासह", "ससंस्कारिक"), ("प्रयत्नपूर्वक", "ससंस्कारिक")], []),
    ("D15a paṭipadā", r"paṭipad", [("वाटचालीची", "प्रतिपदेची"), (W + "वाटचाल" + E, "प्रतिपदा")], []),
    ("D15a abhiññā", r"[aā]bhiññ(?!eyy)|abhijān", [("उच्च ज्ञानाची", "अभिज्ञेची"), ("उच्च ज्ञानाने", "अभिज्ञेने"),
                                                  ("उच्च ज्ञान", "अभिज्ञा")], []),
    ("D16 title", r"^vibhaṅga$|^vibhaṅgapāḷi$|^vibhaṅgapakaraṇaṃ$",
     [("^विश्लेषण$", "विभङ्ग (विश्लेषण)"), ("^ग्रंथ समाप्त$", "विभङ्ग (विश्लेषण) ग्रंथ")], []),
    ("D17 vāyāma", r"vāyām", [("सम्यक प्रयत्न", "सम्यक व्यायाम"), (W + "प्रयत्ना(?=[" + L + "])", "व्यायामा"),
                             (W + "प्रयत्न" + E, "व्यायाम")], []),
    ("D20 cetovimutti", r"cetovimutt", [("मैत्रीची चित्ताची विमुक्ती", "मैत्री-चेतोविमुक्ती"),
                                         ("करुणेची चित्ताची विमुक्ती", "करुणा-चेतोविमुक्ती"),
                                         ("(?:मुदितेची|आनंदाची) चित्ताची विमुक्ती", "मुदिता-चेतोविमुक्ती"),
                                         ("उपेक्षेची चित्ताची विमुक्ती", "उपेक्षा-चेतोविमुक्ती"), ("चित्ताची विमुक्ती", "चेतोविमुक्ती")], []),
    ("D21 kāma", r"kām", [
        ("इ(?:ं|न्)द्रियसुखांच्या आसक्तीचा अनुशय", "कामरागाचा अनुशय"), ("इ(?:ं|न्)द्रियसुखांची आसक्ती", "कामराग"),
        ("इ(?:ं|न्)द्रियसुखांची इच्छा", "कामच्छन्द"), ("इ(?:ं|न्)द्रियसुखांची तृष्णा", "कामतृष्णा"), ("इ(?:ं|न्)द्रियसुखांचा आस्रव", "कामास्रव"),
        ("इ(?:ं|न्)द्रियसुखांचे उपादान", "कामोपादान"), ("इ(?:ं|न्)द्रियसुखांच्या लोकात", "कामधातूत"), ("इ(?:ं|न्)द्रियसुखांचा लोक", "कामधातू"),
        ("इ(?:ं|न्)द्रियसुखांचा धातू", "कामाचा धातू"), ("इ(?:ं|न्)द्रियसुखांचे विषय", "कामगुण"), ("इ(?:ं|न्)द्रियसुखांचा विचार", "कामवितर्क"),
        ("इ(?:ं|न्)द्रियसुखांची संज्ञा", "कामसंज्ञा"), ("इ(?:ं|न्)द्रियसुखांबाबतच्या गैरवर्तना", "कामांबाबतच्या मिथ्याचारा"),
        (W + "इ(?:ं|न्)द्रियसुखां", "कामां"), (W + "इ(?:ं|न्)द्रियसुखा(?=[" + L + "])", "कामा"), (W + "इ(?:ं|न्)द्रियसुख" + E, "काम")],
     [("mr", "कामच्छन्द", "f", "m")]),
    ("D21 chanda", r"chand(?!ik)", [("इच्छा-आसक्ती", "छन्द-आसक्ती"), (W + "इच्छे(?=[" + L + "])", "छन्दा"), (W + "इच्छा" + E, "छन्द")],
     [("mr", "छन्द", "f", "m")]),
    ("D22 somanassa", r"somanass", [(W + "आनंदा(?=[" + L + "])", "सौमनस्या"), (W + "आनंद" + E, "सौमनस्य")], []),
    ("D22 domanassa", r"domanass", [(W + "खिन्नते(?=[" + L + "])", "दौर्मनस्या"), (W + "खिन्नता" + E, "दौर्मनस्य")], []),
    ("D23 bhavataṇhā", r"bhavataṇh", [("अस्तित्व नष्ट होण्याची तृष्णा", "विभवतृष्णा"), ("अस्तित्वाची तृष्णा", "भवतृष्णा")], []),
    ("D23 vibhava", r"vibhav", [("भव नष्ट हो(?:ते|तो) ही दृष्टी", "विभवाची दृष्टी"), ("^भव नष्ट होणे$", "विभव")], []),
    ("D23 bhavadiṭṭhi (parallel)", r"^bhavadiṭṭh", [(r"भव \S+ (?:राहते|राहतो) ही दृष्टी", "भवाची दृष्टी")], []),
    ("D26 paṭiccasamuppāda links", r"nāmarūp|saḷāyatan|jarāmaraṇ|paridev|upāyās", [
        ("नाम आणि रूप यांच्या", "नामरूपाच्या"), ("नाम आणि रूप", "नामरूप"), ("सहा आयतनांच्या", "षडायतनाच्या"),
        ("सहा आयतने", "षडायतन"), ("वार्धक्य आणि मृत्यूचा", "जरामरणाचा"), ("वार्धक्य मृत्यूविषयीचे", "जरामरणाविषयीचे"),
        ("वार्धक्य व मृत्यू", "जरामरण"), (W + "विलाप" + E, "परिदेव"), (W + "निराशा" + E, "उपायास")], []),
    ("D27 kodha", r"kodh", [(W + "राग" + E, "क्रोध")], []),
    ("D28 sato, satimā", r"^sato$|^satimā$", [("^सजग$", "स्मृतिमान")], []),
    ("D28 sato sampajānakārī", r"^sato sampajānakārī$", [("^स्पष्ट जाणिवेने वागणारा$", "स्मृतिमान होऊन सम्प्रजन्याने वागणारा")], []),
    ("D28 sampajāno", r"^sampajāno$|^sampajāna$", [("^स्पष्ट जाणीव असलेला$", "सम्प्रजान")], []),
    ("D28 sampajānakārī", r"sampajānakār", [("स्पष्ट जाणिवेने", "सम्प्रजन्याने")], []),
    ("D28 samāhita", r"samāhit", [("एकाग्र नसलेल(?:ा|े)", "असमाहित"), (W + "एकाग्र" + E, "समाहित")], []),
    ("D28 aṭṭhaṅgika", r"aṭṭhaṅgik", [("आठ अंगांचा", "अष्टांगिक")], []),
    ("D29 dhammavicaya", r"dhammavicayasambojjh|^dhammavicaya$",
     [("धम्मांची छाननी हे सम्बोध्यंग", "धम्मविचय-सम्बोध्यंग"), ("^धम्मांची छाननी$", "धम्मविचय")], []),
    ("review #19 micchācāra", r"micchācār", [(W + "गैरवर्तना(?=[" + L + "])", "मिथ्याचारा"), (W + "गैरवर्तन" + E, "मिथ्याचार")], []),
]


# ---------------------------------------------------------------- 2c. the new pi-3 decisions (decisions.md D30, D31), on every
# sense like the decisions above: the Dhātukathā's method terms, and its title
DEC_HR3 = [
    ("D30 saṅgaha / asaṅgaha (method)", r"^(?:a)?saṅgah(?:o|a)$|saṅgahāsaṅgah|^saṅgaho asaṅgaho$",
     [("शामिल होना और बाहर होना", "संग्रह और असंग्रह"), ("^शामिल होना$", "संग्रह"), ("^बाहर होना$", "असंग्रह")], []),
    ("D30 saṅgahena", r"saṅgahena", [(r"(\S+) के हिसाब से", r"\1 के संग्रह से")], []),
    ("D30 saṅgahaṃ gatā", r"^saṅgahaṃ gatā$", [("^शामिल होना$", "संगृहीत")], []),
    ("D30 saṅgahita / asaṅgahita", r"saṅgahit", [(W + "शामिल" + E, "संगृहीत"), (W + "बाहर" + E, "असंगृहीत")], []),
    ("D30 sampayutta", r"sampayutt", [(W + "जुड़(?:ा|े|ी)" + E, "सम्प्रयुक्त")], []),
    ("D30 vippayutta", r"vippayutt", [(W + "अलग" + E, "विप्रयुक्त")], []),
    ("D30 vippayoga", r"vippayog", [("^अलग होना$", "विप्रयोग")], []),
    ("D31 title", r"^dhātukathā", [("^धातुओं पर चर्चा$", "धातुकथा (धातुओं पर चर्चा)")], []),
    ("D34 naya", r"^nay(?:a|o)$|^nayamukh", [("^दृष्टिकोण$", "नयमुख"), ("^विधि$", "नय")], []),
]
DEC_MR3 = [
    ("D30 saṅgaha / asaṅgaha (method)", r"^(?:a)?saṅgah(?:o|a)$|saṅgahāsaṅgah|^saṅgaho asaṅgaho$",
     [("समाविष्ट असणे आणि बाहेर असणे", "संग्रह आणि असंग्रह"), ("^समाविष्ट असणे$", "संग्रह"), ("^बाहेर असणे$", "असंग्रह")], []),
    ("D30 saṅgahena", r"saṅgahena", [(r"(\S+)च्या दृष्टीने", r"\1च्या संग्रहाने")], []),
    ("D30 saṅgahaṃ gatā", r"^saṅgahaṃ gatā$", [("^समाविष्ट झालेला$", "संगृहीत")], []),   # review #15: invariant, as the Hindi
    ("D30 saṅgahita / asaṅgahita", r"saṅgahit", [(W + "समाविष्ट" + E, "संगृहीत"), (W + "बाहेर" + E, "असंगृहीत")], []),
    ("D30 sampayutta", r"sampayutt", [(W + "जोडलेल(?:ा|े|ी|्या)" + E, "सम्प्रयुक्त")], []),
    ("D30 vippayutta", r"vippayutt", [(W + "वेगळ(?:ा|े|ी|्या)" + E, "विप्रयुक्त")], []),
    ("D30 vippayoga", r"vippayog", [("^वेगळे असणे$", "विप्रयोग")], []),
    ("D31 title", r"^dhātukathā", [("^धातूंवरील चर्चा$", "धातुकथा (धातूंवरील चर्चा)")], []),
    ("D34 naya", r"^nay(?:a|o)$|^nayamukh", [("^दृष्टिकोन$", "नयमुख"), ("^पद्धत$", "नय")], []),
]
DEC_HR = DEC_HR + DEC_HR3 + DEC_HR4
DEC_MR = DEC_MR + DEC_MR3 + DEC_MR4

KEYFIX = {}   # single entries the rules cannot reach: (lang, key) -> [(old, new)] (kept empty; see profile_rules.FIX)


def compile_rules(rules):
    out = []
    for n, p, subs, agr in rules:
        out.append((n, Pali(p), [(re.compile(a), b) for a, b in subs], agr))
    return out


HR_C, MR_C = compile_rules(HR4 + HR3 + HR), compile_rules(MR4 + MR3 + MR)
DEC_HR_C, DEC_MR_C = compile_rules(DEC_HR), compile_rules(DEC_MR)


def convert(lang, key, h, log, fired=None, dec=False):
    k = key.lower()
    rules = (DEC_HR_C if lang == "hi" else DEC_MR_C) if dec else (HR_C if lang == "hi" else MR_C)
    for n, pal, subs, agr in rules:
        if pal.count(k) == 0:
            continue
        before = h
        for rx, rep in subs:
            h = rx.sub(rep, h)
        if h != before:
            log[n] += 1
            if fired is not None:
                fired.add(n)
            for a in agr:
                if a[0] == "hi":
                    h = hi_agree(h, a[1], a[2])
                else:
                    h = mr_agree(h, a[1], a[2], a[3], a[4] if len(a) > 4 else False)
    return h


def build(lang):
    src = HI_SRC if lang == "hi" else MR_SRC
    cms = [(name, carry_map(lang, pl, st)) for name, pl, st in CARRY_SRC[lang]]
    out, log, carried = [], collections.Counter(), []
    backport, decided = [], []
    for line, key in load(src):
        if key is None:
            out.append((line, line, key, set())); continue
        body = LINE.match(line.rstrip("\n")).group(2)
        senses, frozen, origin = [], set(), {}
        for j, (g, h) in enumerate(split_senses(body)):
            if h is None:
                senses.append((g, h)); continue
            hit = None
            for name, cm in cms:              # pi-2 (latest approved) first, then pi-1
                c = cm.get((key.lower(), h))
                if c and similar(gwords(g), c[1]):
                    hit = (name, c); break
            if hit:
                name, c = hit
                origin[j] = name
                if c[0] != h:
                    senses.append((g, c[0])); frozen.add(j); log[f"CARRY (approved {name} rendering)"] += 1
                    carried.append(f"{key}\t{g}\t{h}\t{c[0]}\t{name}")
                    continue
                # the approved book kept this plain rendering: keep it too, unless a new pi-3 term rule changes it
                fired = set()
                h2 = convert(lang, key, h, collections.Counter(), fired)
                if h2 != h and fired <= NEW_RULES_BY[name]:
                    for n in fired:
                        log[n] += 1
                    log[f"NEW TERM in a sense {name} left plain (back-port item)"] += 1
                    backport.append(f"{key}\t{g}\t{h}\t{h2}\t{name}")
                    senses.append((g, h2)); continue
                senses.append((g, h)); frozen.add(j); log[f"CARRY ({name} kept the plain rendering)"] += 1
                continue
            senses.append((g, convert(lang, key, h, log)))
        # 2b. the decisions (every sense; a carried pi-1 sense they change is what pi-2 decided after pi-1's approval)
        before, why = {j: h for j, (g, h) in enumerate(senses) if j in frozen}, {}
        for j, (g, h) in enumerate(senses):
            if h is None:
                continue
            fired = set()
            h2 = convert(lang, key, h, log, fired, dec=True)
            if h2 != h:
                senses[j] = (g, h2)
                why[j] = sorted(fired)
        new = join_senses(key, senses)
        new = PF.apply(lang, key, new, split_senses, join_senses, LINE, log, frozen)
        # a carried sense that the decisions, a pi-2 lesson or a FIX changed
        fin = split_senses(LINE.match(new.rstrip("\n")).group(2))
        if len(fin) == len(senses):
            for j, h1 in before.items():
                g2, h2 = fin[j]
                if h2 != h1:
                    rules = why.get(j, []) + (["pi-3 FIX / pi-2 lesson (profile_rules)"] if h2 != senses[j][1] else [])
                    decided.append(f"{key}\t{g2}\t{h1}\t{h2}\t{origin.get(j, '')}\t{', '.join(rules)}")
        out.append((line, new, key, frozen))
    for (lg, key) in list(PF.FIX) + list(PF.SYNC):
        if lg == lang:
            assert any(k == key for _, _, k, _ in out), (lang, key)
    # 2026-12-03 termbase sync (termbase-sync-brief.md): the new entries, after the last entry, each key new (case-insensitive)
    have = {k.lower() for _, _, k, _ in out if k}
    for lg, key, g, h in PF.SYNC_ADD:
        if lg != lang:
            continue
        assert key.lower() not in have, (lang, key)
        have.add(key.lower())
        out.append(("", join_senses(key, [(g, h)]), key, set()))
        log["SYNC ADD " + key] += 1
    BACKPORT[lang] = backport
    DECIDED[lang] = decided
    return out, log, carried


BACKPORT, DECIDED = {}, {}
PI2_NEW_RULES = {"samudaya", "nirodha", "satipaṭṭhāna", "sammappadhāna", "padhāna", "iddhipāda", "iddhi", "anupassanā",
             "appamaññā", "vimutti", "vimokkha", "samāpatti", "anusaya", "māna", "vipariyāsa", "vihiṃsā",
             "nekkhamma", "sikkhāpada", "paṭisambhidā", "nirutti / paṭibhāna (paṭisambhidā members)",
             "nirutti (paṭisambhidā member)", "ariya puggala (paths)"}
PI3_NEW_RULES = set(PI3_TERM)   # the pi-3 term rules (HR3 / MR3); the D30 / D31 decisions run on every sense
PI4_NEW_RULES = set(PI4_TERM)   # the pi-4 term rules (HR4 / MR4)
NEW_RULES_BY = {"pi-1": PI2_NEW_RULES | PI3_NEW_RULES | PI4_NEW_RULES, "pi-2": PI3_NEW_RULES | PI4_NEW_RULES,
                "pi-3": PI4_NEW_RULES}


# ---------------------------------------------------------------- the pi-3 decisions against the same Pāli key in pi-1 / pi-2
# (review-terms.md #14): matched by the Pāli key (case-insensitive), not by gloss; the input for the back-port proposal
KEY_DEC = [("D30", r"saṅgah|sampayut|vippayut|vippayog|^yuttā$"), ("D33", r"^maccu$"), ("D34", r"^nay(?:a|o)$|^nayamukh")]
# same key, another sense in that book (review-terms.md §3): listed, but no back-port
OTHER_SENSE = {("pi-2", "vippayogo"): "pi-2: separation from the loved (piyehi vippayogo)",
               ("pi-2", "saṅgaha"): "pi-2: the summary section (Saṅgahavāro)",
               ("pi-1", "saṅgaho"): "pi-1: rūpasaṅgaho, the grouping"}


def backport_by_key(lang, out):
    rows = []
    for name, _pl, st in CARRY_SRC[lang]:
        ap = {}
        for line, key in load(st):
            if key:
                ap.setdefault(key.lower(), [h for _, h in split_senses(LINE.match(line.rstrip("\n")).group(2)) if h])
        for _, new, key, _ in out:
            if key is None or key.lower() not in ap:
                continue
            dec = [d for d, rx in KEY_DEC if re.search(rx, key.lower())]
            if not dec or any(r.startswith(key + "\t") and f"\t{name}\t" in r for r in DECIDED[lang]):
                continue
            why = f"{', '.join(dec)} (by Pāli key)"
            if (name, key.lower()) in OTHER_SENSE:
                why = f"another sense, no back-port: {OTHER_SENSE[(name, key.lower())]}"
            for g, h in split_senses(LINE.match(new.rstrip("\n")).group(2)):
                if h is not None and h not in ap[key.lower()]:
                    rows.append(f"{key}\t{g}\t{' ; '.join(ap[key.lower()])}\t{h}\t{name}\t{why}")
    return rows


# ---------------------------------------------------------------- leftovers: plain wording still there
HI_OLD = {"kusala": "हितकर", "akusala": "हानिकर", "abyākata": "नैतिक रूप से अनिर्धारित", "khandha": "समूह", "vedanā": "अनुभूति",
          "saññā": "पहचान", "saṅkhāra": "मानसिक रचना", "viññāṇa": "चेतना", "phassa": "संपर्क", "cetanā": "इरादा",
          "vitakka": "आरंभिक विचार", "vicāra": "सतत विचार", "pīti": "उल्लास", "upekkhā": "समभाव", "samādhi": "एकाग्रता",
          "sati": "सजगता", "vīriya": "उत्साह", "indriya": "क्षमता|इंद्रिय", "vipāka": "कर्म-फल|कर्म के फल", "kiriya": "केवल क्रिया",
          "ārammaṇa": "विषय", "āsava": "मैल", "saṃyojana": "बंधन", "gantha": "गाँठ", "ogha": "बाढ़", "yoga": "जकड़न",
          "nīvaraṇa": "बाधा", "upādāna": "आसक्ति", "parāmāsa": "ग़लत धारणा", "hetu": "मूल", "dhātu": "तत्व",
          "samatha": "शांति", "vipassanā": "अंतर्दृष्टि", "avijjā": "अज्ञान", "vicikicchā": "संशय", "uddhacca": "बेचैनी",
          "kukkucca": "पछताव", "thīna": "आलस्य", "middha": "तंद्रा", "dhamma": "परिघटना|मन के विषय|मन का विषय", "citta": "मन",
          "āyatana": "क्षेत्र", "kāmāvacara": "इंद्रिय-सुखों के लोक", "paṭiccasamuppanna": "आश्रित", "paccaya": "कारण",
          "passaddhi": "प्रशांत", "micchā": "ग़लत|सही", "sīla": "सदाचार", "abhijjhā": "लालच", "byāpāda": "दुर्भावना",
          "macchariya": "कंजूस", "cetasika": "सहचर", "rūpāvacara": "सूक्ष्म भौतिक", "arūpāvacara": "अभौतिक लोक",
          "bojjhaṅga": "जागृति", "manasikāra": "मनोयोग", "sampajañña": "स्पष्ट समझ", "rūpa": "भौतिक रूप"}
MR_OLD = {"kusala": "हितकारक", "akusala": "हानिकारक", "abyākata": "अनिर्धारित", "khandha": "समूह", "vedanā": "अनुभूत",
          "saññā": "ओळख", "saṅkhāra": "रचन", "viññāṇa": "चेतन", "phassa": "संपर्क", "cetanā": "इराद", "vitakka": "आरंभिक",
          "vicāra": "सततच", "pīti": "उल्हास", "upekkhā": "समभाव", "samādhi": "एकाग्रत", "sati": "सजगत", "vīriya": "उत्साह",
          "indriya": "क्षमत|इंद्रिय", "vipāka": "परिणाम", "kiriya": "क्रियात्मक", "ārammaṇa": "विषय", "āsava": "मळ",
          "saṃyojana": "बंधन", "gantha": "गाठ", "ogha": "पूर|पुर", "yoga": "जोखड", "nīvaraṇa": "अडथळ", "upādāna": "धरून",
          "parāmāsa": "धारण", "hetu": "मूळ|मुळ", "dhātu": "तत्त्व", "samatha": "शांत", "vipassanā": "अंतर्दृष्ट",
          "avijjā": "अज्ञान", "vicikicchā": "संशय", "uddhacca": "अस्वस्थ", "kukkucca": "पश्चात्ताप", "thīna": "आळस",
          "middha": "सुस्त", "dhamma": "घटन|मनाच्या विषय|मनाचे विषय|शिकवण", "citta": "मन", "āyatana": "क्षेत्र",
          "kāmāvacara": "इंद्रियसुख", "paṭiccasamuppanna": "परस्पर", "paccaya": "आधार|मुळे", "rūpa": "भौतिक रूप",
          "mano": "अंतःकरण", "macchariya": "कंजूस", "passaddhi": "प्रशांत", "micchā": "चुकीच", "lokuttara": "पलीकडील",
          "lokiya": "या जगाशी", "abhijjhā": "हव्यास", "byāpāda": "दुर्भावन", "sīla": "सदाचार", "cetasika": "सहचर",
          "bojjhaṅga": "जागृती", "manasikāra": "मनोयोग", "sampajañña": "स्पष्ट जाण", "mahābhūta": "मूळ भौतिक"}


# plain words left on purpose: verbs and adjectives of the term's family (as pi-1 left the verbal forms), and a
# standard word that is another term's (चेतना in a cetanā entry whose key also has viññāṇa)
LEFT_ON_PURPOSE = {("vicikicchā", "vicikicchati"), ("vīriya", "āraddhavīriyoti"),
                   ("viññāṇa", "Manoviññāṇadhātusamphassajā cetanā"), ("kukkucca", "kukkuccāyati")}   # pi-4: the verb


def leftovers(out, old, lang):
    rows = []
    pats = {n: p for n, p, _, _ in (HR_C if lang == "hi" else MR_C)}
    pats.update({"micchā": Pali(r"micch|^sammā"), "sīla": Pali(r"(?<!dus)(?<!a)sīl")})
    for orig, new, key, frozen in out:
        if key is None:
            continue
        ss = split_senses(LINE.match(new.rstrip("\n")).group(2))
        rend = " ; ".join(h for j, (g, h) in enumerate(ss) if h is not None and j not in frozen)
        for t, w in old.items():
            if (t, key) in LEFT_ON_PURPOSE:
                continue
            if t in pats and pats[t].count(key.lower()) and re.search(r"(?<![" + L + "])(?:" + w + ")", rend):
                rows.append(f"{t}\t{key}\t{rend}")
    return rows


def footnotes(lang):
    """the footnotes for these readers: the approved pi-1 / pi-2 / pi-3 rows whose term occurs in pi-4 (same text), plus the new ones"""
    lines = []
    # the approved rows, latest wins: pi-2's file (the pi-1 rows, मात्सर्य rewritten, + pi-2's new), then pi-3's (saṅgaha;
    # its other rows are pi-2's, filtered by occurrence in pi-3)
    p2 = (P2 / f"footnotes-{lang}.tsv").read_text(encoding="utf-8").splitlines()
    p3 = (P3 / f"footnotes-{lang}.tsv").read_text(encoding="utf-8").splitlines()
    head = p2[0]
    rows = {}
    for l in p2[1:] + p3[1:]:
        rows[l.split("\t")[0]] = l
    p1 = [head] + list(rows.values())
    for l in p1[1:]:
        if TL.occurs(l.split("\t")[0]):
            c = l.split("\t")
            lines.append("\t".join(c))
    ncol = len(head.split("\t"))
    for r in TL.R:
        if r["src"] != "new":
            continue
        col, termcol, ftcol, flag = ("fh", "hs", "fth", "h") if lang == "hi" else ("fm", "ms", "ftm", "m")
        if flag in r["fk"] and r[col]:
            lines.append("\t".join([r["fp"] or r["p"], r[ftcol] or r[termcol], r[col]] + [""] * (ncol - 3)))
    # fix1 (review #12): a pi-4 alternative wording (footnote_alt) where the approved text does not fit pi-4's sense
    alt = TL.FOOTNOTE_ALT.get(lang, {})
    if alt:
        if "footnote_alt" not in head.split("\t"):
            head += "\tfootnote_alt"
        n = len(head.split("\t"))
        out = []
        for l in lines:
            c = l.split("\t") + [""] * (n - len(l.split("\t")))
            if c[0] in alt:
                c[3] = alt[c[0]]
            out.append("\t".join(c[:n]))
        lines = out
    return [head] + lines


def main():
    res = {}
    rep = []
    for lang, name in (("hi", "Hindi"), ("mr", "Marathi")):
        out, log, carried = build(lang)
        res[lang] = (out, carried)
        n = sum(1 for *_, k, _ in out if k)
        ch = sum(1 for o, nw, k, _ in out if k and o != nw)
        rep.append(f"{name}: entries {n}, changed {ch}")
        rep += [f"  {k}: {v}" for k, v in sorted(log.items(), key=lambda x: -x[1])]
    lh = leftovers(res["hi"][0], HI_OLD, "hi")
    lm = leftovers(res["mr"][0], MR_OLD, "mr")
    rep.append(f"leftovers (entries whose key has the term and whose rendering still has a plain word): hi {len(lh)}, mr {len(lm)}")
    print("\n".join(rep))
    if "--write" in sys.argv:
        for lang, nm in (("hi", "hindi"), ("mr", "marathi")):
            out, carried = res[lang]
            (HERE / f"pi-4-pali-{nm}-termbase-std.md").write_text("".join(n for _, n, _, _ in out), encoding="utf-8", newline="\n")
            (HERE / f"footnotes-{lang}.tsv").write_text("\n".join(footnotes(lang)) + "\n", encoding="utf-8", newline="\n")
            (HERE / f"carried-{lang}.tsv").write_text("key\tgloss\tplain\tapproved rendering\tfrom\n" + "\n".join(carried) + "\n",
                                                      encoding="utf-8", newline="\n")
            (HERE / f"decided-backport-{lang}.tsv").write_text("key\tgloss\tcarried (approved)\tpi-4\tfrom\trule\n"
                                                               + "\n".join(DECIDED[lang] + backport_by_key(lang, out)) + "\n",
                                                               encoding="utf-8", newline="\n")
            (HERE / f"backport-{lang}.tsv").write_text("key\tgloss\tcarried (= plain)\tpi-3 term rule\tfrom\n"
                                                       + "\n".join(BACKPORT[lang]) + "\n", encoding="utf-8", newline="\n")
        (HERE / "leftovers-hi.tsv").write_text("term\tkey\trenderings\n" + "\n".join(lh) + "\n", encoding="utf-8", newline="\n")
        (HERE / "leftovers-mr.tsv").write_text("term\tkey\trenderings\n" + "\n".join(lm) + "\n", encoding="utf-8", newline="\n")
        (HERE / "counts.txt").write_text("\n".join(rep) + "\n", encoding="utf-8", newline="\n")
        print("written")


if __name__ == "__main__":
    main()
