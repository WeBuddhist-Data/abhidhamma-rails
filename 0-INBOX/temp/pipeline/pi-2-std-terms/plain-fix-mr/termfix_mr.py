"""DRAFT: the Marathi pi-2 termbase in line with the text after Marathi pi-1's renderings (out-pi1/), the Hindi way
(../plain-fix/termfix.py). Each sense rendering of the termbase in use (the colleague's std termbase) gets the changes the
text got (pi1_rules_mr.py): the dropped std terms back to the plain / pi-1 words. Pāli-key guards keep a mapping to the
entries of its term. Every changed rendering is then looked up in out-pi1/ (NOTFOUND rows are read by hand).
Writes tb-draft-mr.md and termdiff-mr.txt here; never the termbases in use. usage: termfix_mr.py"""
import re, pathlib
FIX = pathlib.Path(__file__).resolve().parent
REPO = FIX.parents[4]
L = "ऀ-ॣॱ-ॿ"
W, E = f"(?<![{L}])", f"(?![{L}])"
TB = REPO / "AI_translation/marathi/pi-2-pali-marathi-termbase-plain.md"
TEXT = "".join(p.read_text(encoding="utf-8") for p in sorted((FIX / "out-pi1").glob("*.md")))
ORG_O = {"चक्षु": "डोळ्या", "श्रोत्र": "काना", "घ्राण": "नाका", "जिह्वा": "जिभे", "काय": "शरीरा", "मनो": "मना"}
ORG = {"चक्षू": "डोळा", "चक्षु": "डोळा", "श्रोत्र": "कान", "घ्राण": "नाक", "जिह्वा": "जीभ", "काय": "शरीर"}
IND = {"चक्षुरिन्द्रिय": "डोळा-इन्द्रिय", "श्रोत्रेन्द्रिय": "कान-इन्द्रिय", "घ्राणेन्द्रिय": "नाक-इन्द्रिय", "जिह्वेन्द्रिय": "जीभ-इन्द्रिय",
       "कायेन्द्रिय": "शरीर-इन्द्रिय"}


def vinn(m):
    org, tail = m.group(1), m.group(2) or ""
    if tail.startswith("ा") or tail.startswith("ां"):          # oblique: «मनोविज्ञानाचा धातू» → «मनाद्वारे होणाऱ्या विज्ञानाचा धातू»
        return ORG_O[org] + "द्वारे होणाऱ्या विज्ञान" + tail
    if tail == "े":
        return ORG_O[org] + "द्वारे होणारी विज्ञाने"
    return ORG_O[org] + "द्वारे होणारे विज्ञान"


K_KAMA = r"(?<![a-zāīūṃñṅṇṭḍḷ])kām|[a-zāīūṃñṅṇṭḍḷ]kām(?!avacar)"
TERMS = [  # (Pāli key guard, pattern, replacement)
    (r"viññāṇ", W + "(चक्षु|श्रोत्र|घ्राण|जिह्वा|काय|मनो)विज्ञान(ां|ा|े)?", vinn),
    (r"ndriy", W + "(" + "|".join(IND) + ")" + E, lambda m: IND[m.group(1)]),
    (r"ndriy", "सौमनस्य-इन्द्रिय", "आनंद-इन्द्रिय"), (r"ndriy", "दौर्मनस्य-इन्द्रिय", "खिन्नता-इन्द्रिय"),
    (r"cakkh|sot|ghān|j[iī]vh|kāy", W + "(चक्षू|चक्षु|श्रोत्र|घ्राण|जिह्वा|काय)" + E, lambda m: ORG[m.group(1)]),
    (r"nirodhagāmin", "दुःखनिरोधगामिनी प्रतिपदा", "दुःखाच्या अंताकडे नेणारा मार्ग"),
    (r"nirodhagāmin", "निरोधाकडे नेणारी प्रतिपदा", "अंताकडे नेणारा मार्ग"),
    (K_KAMA, "कामरागाचा अनुशय", "इन्द्रियसुखांच्या आसक्तीची सुप्त प्रवृत्ती"),
    (K_KAMA, "(झालेला|सोडलेला) कामच्छन्द", lambda m: m.group(1)[:-1] + "ी इन्द्रियसुखांची इच्छा"),
    (K_KAMA, "कामधातूत", "इन्द्रियसुखांच्या लोकात"), (K_KAMA, "कामच्छन्द", "इन्द्रियसुखांची इच्छा"), (K_KAMA, "कामराग", "इन्द्रियसुखांची आसक्ती"), (K_KAMA, "कामास्रव", "इन्द्रियसुखांचा आस्रव"),
    (K_KAMA, "कामोपादान", "इन्द्रियसुखांचे उपादान"), (K_KAMA, "कामधातू", "इन्द्रियसुखांचा लोक"), (K_KAMA, "कामतृष्णा", "इन्द्रियसुखांची तृष्णा"),
    (K_KAMA, "कामगुणां", "इन्द्रियसुखांच्या विषयां"), (K_KAMA, "कामगुण", "इन्द्रियसुखांचे विषय"), (K_KAMA, "कामवितर्क", "इन्द्रियसुखांचा विचार"),
    (K_KAMA, "कामसंज्ञा", "इन्द्रियसुखांची संज्ञा"), (K_KAMA, "कामोघ", "इन्द्रियसुखांचा ओघ"), (K_KAMA, "कामयोग", "इन्द्रियसुखांचा योग"),
    (K_KAMA, W + "कामां" + E, "इन्द्रियसुखां"), (K_KAMA, W + "कामे" + E, "इन्द्रियसुखे"), (K_KAMA, W + "काम" + E, "इन्द्रियसुख"),
    (r"bhav", "विभवतृष्णा", "भव नष्ट होण्याची तृष्णा"), (r"bhav", "भवतृष्णा", "भवाची तृष्णा"),
    (r"vibhav", "विभवाची दृष्टी", "भव नष्ट होतो ही दृष्टी"), (r"vibhav", W + "विभव" + E, "भव नष्ट होणे"),
    (r"mān", "अधिमान", "प्राप्त झाल्याचा अहंकार"), (r"mān", "अस्मिमान", "मी आहे हा अहंकार"), (r"mān", "मानातिमान", "अहंकारावर अहंकार"),
    (r"mān", "हीनमान", "स्वतःला हीन मानण्याचा अहंकार"), (r"mān", W + "अतिमान" + E, "अतिअहंकार"), (r"mān", W + "मानां" + E, "अहंकारां"),
    (r"mān", W + "मान" + E, "अहंकार"), (r"mān", W + "माना(?=च|ला|त|ने)", "अहंकारा"),
    (r"domanass", "जोडलेले दौर्मनस्य", "जोडलेल्या खिन्नता"), (r"paridev", "शोक-परिदेव-दुःख-दौर्मनस्य-उपायास", "शोक, विलाप, दुःख, खिन्नता आणि निराशा"),
    (r"samāpatt", "रूपावचर व अरूपावचर समापत्ती", "सूक्ष्म भौतिक व अभौतिक ध्यान-प्राप्ती"),
    (r"somanass", W + "सौमनस्या(?=[" + L + "])", "आनंदा"), (r"domanass", W + "दौर्मनस्या(?=[" + L + "])", "खिन्नते"),
    (r"somanass", W + "सौमनस्य" + E, "आनंद"), (r"domanass", W + "दौर्मनस्य" + E, "खिन्नता"),
    (r"samuday", "चा समुदय" + E, "ची उत्पत्ती"), (r"samuday", W + "समुदय" + E, "उत्पत्ती"),
    (r"nirodh", W + "निरोधा(?=[" + L + "])", "अंता"), (r"nirodh", W + "निरोध" + E, "अंत"),
    (r"paṭipad", "(कष्टमय|सुखकर) प्रतिपदेची (मंद|शीघ्र) अभिज्ञेची", lambda m: m.group(1) + " वाटचालीची, " + {"मंद": "मंद", "शीघ्र": "जलद"}[m.group(2)] + " उच्च ज्ञानाची"),
    (r"bhiññ|abhijān", "शीघ्र अभिज्ञ", "जलद अभिज्ञ"), (r"bhiññ|abhijān", W + "अभिज्ञेची" + E, "उच्च ज्ञानाची"),
    (r"bhiññ|abhijān", W + "अभिज्ञां" + E, "उच्च ज्ञानां"), (r"bhiññ|abhijān", W + "अभिज्ञा" + E, "उच्च ज्ञान"),
    (r"paṭipad", W + "प्रतिपदेची" + E, "वाटचालीची"), (r"paṭipad", W + "प्रतिपदा" + E, "वाटचाल"),
    (r"chand", "छन्द-आसक्ती", "इच्छा-आसक्ती"), (r"chand", "विषयीचा छन्द", "विषयीची इच्छा"), (r"chand", W + "छन्दा(?=[" + L + "])", "इच्छे"), (r"chand", W + "छन्द" + E, "इच्छा"), (r"vāyām", W + "व्यायाम" + E, "प्रयत्न"),
    (r"sato|satimā", W + "स्मृतिमान" + E, "सजग"), (r"sampajān(?!akār)", W + "सम्प्रजान" + E, "स्पष्ट जाणीव असलेला"),
    (r"vimutt(?!.*cetovimutt)", W + "विमुक्ती" + E, "मुक्ती"), (r"samāpatt|samāpajj|samāpann", W + "समापत्तीं" + E, "ध्यान-प्राप्तीं"),
    (r"samāpatt|samāpajj|samāpann", W + "समापत्ती" + E, "ध्यान-प्राप्ती"),
    (r"nusay", "चा अनुशय" + E, "ची सुप्त प्रवृत्ती"), (r"nusay", W + "अनुशयां" + E, "सुप्त प्रवृत्तीं"), (r"nusay", W + "अनुशय" + E, "सुप्त प्रवृत्ती"),
    (r"vihiṃs", W + "अविहिंस", "अहिंस"), (r"vihiṃs", W + "विहिंस", "हिंस"), (r"arahatt", W + "अर्हत्त्व" + E, "अर्हतपद"),
    (r"sasaṅkhār|asaṅkhār", W + "ससंस्कारिक" + E, "प्रयासासह"), (r"sasaṅkhār|asaṅkhār", W + "असंस्कारिक" + E, "प्रयासाशिवाय"),
    (r"jarāmaraṇ", W + "जरामरणा(?=[" + L + "])", "वार्धक्य आणि मृत्यू"), (r"jarāmaraṇ", W + "जरामरण" + E, "वार्धक्य आणि मृत्यू"), (r"nāmarūp", W + "नामरूपा(?=[" + L + "])", "नाम आणि रूप यां"),
    (r"nāmarūp", W + "नामरूप" + E, "नाम आणि रूप"), (r"saḷāyatana", W + "षडायतना(?=[" + L + "])", "सहा आयतनां"),
    (r"saḷāyatan", W + "षडायतन" + E, "सहा आयतने"), (r"manosañcetan", "मनःसंचेतना", "मानसिक चेतना"),
    (r"kammavipāk", "कम्म-विपाक", "कम्माचा विपाक"),
    (r"paridev", W + "परिदेव" + E, "विलाप"), (r"upāyās", W + "उपायास" + E, "निराशा"), (r"aṭṭhaṅgik", "अष्टांगिक", "आठ अंगांचा"),
    (r"(?<![a-zāīūṃñṅṇṭḍḷ])cut[io]|cavan", W + "च्युत होणे" + E, "मृत्यू पावणे"), (r"(?<![a-zāīūṃñṅṇṭḍḷ])cut[io]|cavan", W + "च्युती" + E, "निघून जाणे"),
    (r"kodh", W + "क्रोध" + E, "राग"),
    (r"diṭṭhigat", "दृष्टींमध्ये अडकणे", "चुकीची मते"),
    (r"macchar", W + "मात्सर्ययुक्त" + E, "कंजूस"), (r"macchar", "मात्सर्य करणे", "कंजुषी करणे"),
    (r"upādā(?!n)", "चार महाभूतांचे उपादाय", "चार महाभूतांवर आधारलेले"),
]


def rendering_parts(body):
    """'{sense: rendering; sense: rendering}' -> list of (sense, rendering)"""
    return [tuple(x.rsplit(": ", 1)) if ": " in x else ("", x) for x in body.split("; ")]


ENTRY = re.compile(r"^(.+?): \{(.*)\}\s*$")
PLAIN = {}
for l_ in (FIX.parent / "backup-mr-plain/pi-2-pali-marathi-termbase-plain.md").read_text(encoding="utf-8").split("\n"):
    m_ = ENTRY.match(l_)
    if m_:
        PLAIN[m_.group(1)] = [x.rpartition(": ") for x in re.split(r"; (?=[^;]*: )", m_.group(2))]
# the plain word back where the text has it and not the termbase's word (the loans stage was not run; the swap left the
# plain there): read in loancand.txt; these keys keep the draft (the text has the draft's wording in another form)
KEEP_DRAFT = {"paṭipadaṃ dandhābhiññaṃ", "samannāgataṃ iddhipādaṃ", "vīmaṃsādhipateyyaṃ", "Vibhaṅgapakaraṇaṃ", "jarāmaraṇanirodhe"}
REVERTED = []


def plain_back(key, i, sense, rend):
    ps = PLAIN.get(key)
    if not ps or key in KEEP_DRAFT or rend.split(" … ")[0] in TEXT:
        return rend
    pr = next((x[2] for x in ps if x[0] == sense), ps[i][2] if i < len(ps) else None)
    if pr and pr != rend and pr.split(" … ")[0] in TEXT:
        REVERTED.append(f"{key}: {rend} -> {pr}")
        return pr
    return rend


lines = TB.read_text(encoding="utf-8").split("\n")
out, diff, notfound = [], [], []
for line in lines:
    m = re.match(r"^(.+?): \{(.*)\}$", line)
    if not m:
        out.append(line); continue
    key, body = m.group(1), m.group(2)
    new = body
    # only the renderings (after the last ': ' of each sense), never the English sense text
    parts = re.split(r"(; (?=[^;]*: ))", body)
    res = []
    si = -1
    for p in parts:
        if p.startswith("; "):
            res.append(p); continue
        si += 1
        sense, _, rend = p.rpartition(": ")
        r0 = rend
        for guard, pat, rep in TERMS:
            if re.search(guard, key.lower()):
                rend = re.sub(pat, rep, rend)
        rend = plain_back(key, si, sense, rend)
        if rend != r0:
            if rend.split(" … ")[0] not in TEXT:
                notfound.append(f"{key}: {r0} -> {rend}")
        res.append((sense + ": " if sense or _ else "") + rend)
    new = "".join(res)
    if new != body:
        diff.append(f"- {key}: {{{body}}}\n+ {key}: {{{new}}}")
    out.append(f"{key}: {{{new}}}")
(FIX / "tb-draft-mr.md").write_text("\n".join(out), encoding="utf-8")
(FIX / "termdiff-mr.txt").write_text(f"{len(diff)} entries changed\n\n" + "\n".join(diff) + "\n\nNOT FOUND in out-pi1 (read by hand):\n"
                                     + "\n".join(notfound) + "\n", encoding="utf-8")
print(len(diff), "entries changed;", len(notfound), "changed renderings not found in the text;", len(REVERTED), "plain words back")
