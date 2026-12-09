"""Hindi pi-7 footnotes (pi-7 copy, 2026-12-08, of ../../../pi-6-plain/plain-fix/fn/list.py: the marker after the whole
hyphen compound, as the Marathi list; NEW notes for 17 paccaya names, worded from the book's own paccayaniddesa ^7-1-N).
Was: Hindi pi-6 footnotes (pi-6 copy, 2026-12-07, of ../../../pi-5-plain/plain-fix/fn/list.py: pi-5's approved notes as a source (T5),
pi-1's «नाम» note (f31, for नामरूप) placed at the bare «नाम» of the mūlayamaka, no NEW). Was: Hindi pi-5 footnotes (copied from ../../../pi-4-std-terms/plain-fix/fn/list.py and adapted 2026-12-07: pi-4's notes as a source, NEW = pi-5's own). Was: Hindi pi-4 footnotes, plain profile (as pi-3, ../../../pi-3-std-terms/plain-fix/fn/list.py, copied and adapted): pi-1's and
pi-2's notes for every shared term, with their wording (notes-src-hi.tsv), pi-3's own notes where pi-1 / pi-2 lack the term,
plus NEW ones for pi-4's own terms; each ONCE in the book at the term's first use in running text (no heading, no
transclusion, no inline note), in a block whose Pāli has the term. Reads the draft out-pi1/.
-> footnote-list-hi.md (for approval) and rows-hi.tsv (for apply.py). usage: list.py"""
import sys, re, csv, pathlib
FN = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(FN.parent))
from common import load, pali_index, mask, L
D = FN.parent / "out-pi1"
P = pali_index()
A = r"(?<![a-zāīūṃñṅṇṭḍḷ])"
SUF = r"(?:ों|ओं|एँ|ें|ाएँ|ाओं|याँ|यों|ाँ)?"
SRC = list(csv.DictReader(open(FN / "notes-src-hi.tsv", encoding="utf-8"), delimiter="\t"))
TXT = {(r["book"], r["n"]): r["text"] for r in SRC}
N3 = {r["word"]: r["n"] for r in SRC if r["book"] == "pi-3"}
# (pi-1 n, pi-2 n, Hindi term regex, Pāli anchor): the pi-3 list as is
T = [
 ("1", "13", "कुशल", A + "kusal"), ("2", "43", "धम्म", "dhamm"), ("3", "12", "अकुशल", "akusal"), ("4", "14", "अव्याकृत", "byākat"),
 ("5", "3", "वेदना", "vedan"), ("6", "31", "विपाक", "vipāk"), ("7", "27", "उपादान", "upādān"), ("8", "28", "क्लेश", "kiles|kiliṭṭh"),
 ("9", "32", "वितर्क", "vitakk"), ("10", "33", "विचार", "vicār"), ("11", "34", "प्रीति", "pīti"), ("12", "35", "उपेक्षा", "upekkh"),
 ("13", "19", "हेतु", A + "het[uū]|sahetuk|ahetuk|hetusampayutt"), ("14", "36", "अशैक्ष|शैक्ष", "sekkh"),
 ("15", "29", "आलम्बन", "ārammaṇ"), ("16", "20", "प्रत्यय", "paccay"), ("17", "44", "लोकोत्तर", "lokuttar"),
 ("18", "6", "विज्ञान", "viññāṇ"), ("19", "16", "आस्रव", "āsav"), ("20", "21", "संयोजन", "saṃyojan|saññojan"),
 ("21", "22", "ग्रन्थ", "ganth"), ("22", "23", "ओघ", "ogh"), ("23", "24", "योग", A + "(?:a)?yog|kāmayog|bhavayog|diṭṭhiyog|avijjāyog"),
 ("24", "25", "नीवरण", "nīvaraṇ"), ("25", "26", "परामर्श", "parāmās|parāmaṭṭh"), ("26", "30", "चेतसिक", "cetasik"),
 ("27", "40", "उपादाय", "upādā(?!n)"), ("28", "37", "कामावचर", "kāmāvacar"), ("29", "38", "रूपावचर", "rūpāvacar"),
 ("30", "39", "अरूपावचर", "arūpāvacar"), ("31", "60", "नामरूप|नाम", A + "nām"), ("32", "2", "रूप", "rūp"),
 ("33", "51", "भव", A + "(?:kāma|rūpa|arūpa|kamma|upapatti|saññā|asaññā|nevasaññānāsaññā|ekavokāra|catuvokāra|pañcavokāra)?bhav"),
 ("34", "85", "अनपत्राप्य", "[aā]nottapp"), ("35", "87", "लज्जा", "hir[iī]"), ("36", "", "अपत्राप्य", "(?<![aā]n)ottapp"),
 ("37", "15", "ध्यान", "jhān"), ("38", "42", "धातु", "dhāt"), ("39", "76", "मनस्कार", "manasikār|manasikar|manasi"),
 ("40", "9", "आयतन", "āyatan"), ("41", "67", "प्रतीत्यसमुत्पाद", "paṭiccasamuppād"), ("42", "11", r"(?:\S+-)?इन्द्रिय|जीवितेन्द्रिय", "ndriy"),
 ("43", "52", "स्मृति", r"\bsati\b|satindriy|sammāsati|micchāsati|satipaṭṭhān|satisambojjh"), ("44", "47", "सम्प्रजन्य", "sampajañ"),
 ("45", "59", "शमथ", "samath"), ("46", "79", "विपश्यना", "vipassan"), ("47", "10", "स्प्रष्टव्य", "phoṭṭhabb"),
 ("48", "17", "स्पर्श", "phass"), ("49", "4", "संज्ञा", "saññ"), ("50", "18", "चेतना", "(?<!sañ)cetan"),
 ("51", "54", r"(?:\S+-)?वीर्य|वीर्य", "vīriy|viriy"), ("52", "53", r"(?:\S+-)?समाधि", "samādh"), ("53", "56", "अनभिध्या|अभिध्या", "abhijjh"),
 ("54", "48", "अव्यापाद|व्यापाद", "byāpād"), ("55", "72", "प्रश्रब्धि", "passaddh"),
 ("56", "83", "प्रतीत्यसमुत्पन्न", "paṭiccasamuppann"), ("57", "1", "स्कन्ध", "khandh"), ("58", "45", "राग", "rāg"),
 ("59", "5", "संस्कार", "saṅkhār"), ("60", "64", "कसिण", "kasiṇ"), ("61", "81", "मुदिता", "mudit"),
 ("62", "77", "आकाशानन्त्यायतन", "ākāsānañcāyatan"), ("63", "78", "विज्ञानानन्त्यायतन", "ṇañcāyatan"),
 ("64", "65", "आकिंचन्यायतन", "ākiñc"), ("65", "66", "नैवसंज्ञानासंज्ञायतन", "nevasaññānāsaññāyatan"),
 ("66", "58", r"(?:\S+-)?सम्बोध्यंग|बोध्यंग", "bojjhaṅg"), ("67", "63", "औद्धत्य", "uddhacc"), ("68", "46", "मोह", A + "moh"),
 ("69", "", "प्रत्यवेक्षण", "paccavekkh"), ("70", "50", "प्रतिघ", "paṭigh"), ("71", "62", "विचिकित्सा", "vicikicch"),
 ("72", "57", "क्रिया", "kiriy"), ("73", "7", "महाभूत", "mahābhūt"), ("74", "41", "विज्ञप्ति", "viññatt"),
 ("75", "88", "सत्कायदृष्टि", "sakkāyadiṭṭh"), ("76", "89", "शीलव्रतपरामर्श", "sīlabbataparāmās"),
 ("77", "84", "पृथग्जन", "puthujjan"), ("78", "86", "मात्सर्य", "macchar|macchera"), ("79", "69", "स्त्यान", "thīn|thin"),
 ("80", "70", "मिद्ध", "middh"), ("81", "71", "कौकृत्य", "kukkucc"),
 # pi-2's own notes (pi-1 lacks the term)
 ("", "8", "ग्रहण किया हुआ", "upādinn"), ("", "49", "नैष्क्रम्य", "nekkhamm"), ("", "55", "अनुपश्यना", "[aā]nupass"),
 ("", "61", "ससंस्कारिक|असंस्कारिक", "sasaṅkhār|asaṅkhār"), ("", "68", "स्मृतिप्रस्थान", "satipaṭṭhān"),
 ("", "73", r"सम्यक प्रधान|प्रधान", A + "padhān|sammappadhān"), ("", "74", r"(?:\S+ रूपी )?ऋद्धिपाद", "iddhipād"),
 ("", "75", "शिक्षापद", "sikkhāpad"), ("", "80", "अप्रमाण", "appamaññ"), ("", "82", r"(?:\S+-)?प्रतिसम्भिदा", "paṭisambhid"),
]
# pi-3's own notes (pi-1 / pi-2 lack the term): (pi-3 word, Hindi regex, Pāli anchor)
T3 = [("वर्गीकृत", "वर्गीकृत|अवर्गीकृत", r"saṅgah"), ("जुड़ा", r"जुड़[ाीे]", r"sampayutt|sampayog"),
      ("प्रत्ययाकार", "प्रत्ययाकार", r"paccayākār")]
# pi-4's own notes (pi-1 / pi-2 / pi-3 lack the term): (Hindi regex, Pāli anchor); the wording of the approved pi-4
T4 = [("कायसाक्षी", r"kāyasakkh"), ("सकृदागामी", r"sakadāgām"), ("अनागामी", r"anāgām"), ("ऊर्ध्वस्रोत", r"uddhaṃsot"),
      ("स्रोतापन्न", r"sotāpann")]
N4 = {}
for r in SRC:
    if r["book"] == "pi-4":
        for w, _ in T4:
            if r["word"].startswith(w): N4.setdefault(w, r["n"])
# pi-5's own notes (pi-1 .. pi-4 lack the term): (Hindi regex, Pāli anchor); the wording of the approved pi-5
T5 = [("नामकरण", r"paññatt|paṇṇatt")]
N5 = {}
for r in SRC:
    if r["book"] == "pi-5":
        for w, _ in T5:
            if r["word"].startswith(w): N5.setdefault(w, r["n"])
A0 = r"(?<![a-zāīūṃñṅṇṭḍḷ])"
NEW = [  # (term regex, Pāli anchor, text, note on the source): pi-7's own, the paccaya names with no note in pi-1 .. pi-6
 ("प्रधानता-प्रत्यय", "adhipatipaccay", "“प्रधानता-प्रत्यय” का अर्थ है प्रधान बनकर प्रत्यय होना: प्रधान बनी हुई चाह, वीर्य, चित्त या जाँच-परख; और वह धम्म भी जिसे महत्व देकर चित्त और चेतसिक धम्म उत्पन्न होते हैं।", "adhipati, from ^7-1-3"),
 ("निकटता-प्रत्यय", A0 + "[Aa]nantarapaccay", "“निकटता-प्रत्यय” का अर्थ है पहले वाले चित्त और चेतसिक धम्मों का उन धम्मों के लिए प्रत्यय होना जो उनके ठीक बाद उत्पन्न होते हैं।", "anantara, from ^7-1-4"),
 ("पूर्ण निकटता-प्रत्यय", "samanantarapaccay", "“पूर्ण निकटता-प्रत्यय” की व्याख्या निकटता-प्रत्यय वाली ही है; अंतर केवल इतना है कि “ठीक बाद” की जगह “बिलकुल ठीक बाद” कहा गया है।", "samanantara, from ^7-1-5 (= ^7-1-4 but samanantarā)"),
 ("सह-उत्पत्ति-प्रत्यय", "sahajātapaccay", "“सह-उत्पत्ति-प्रत्यय” का अर्थ है साथ-साथ उत्पन्न होकर प्रत्यय होना, जैसे चार अभौतिक स्कन्ध एक-दूसरे के लिए।", "sahajāta, from ^7-1-6"),
 ("परस्पर-प्रत्यय", "aññamaññapaccay", "“परस्पर-प्रत्यय” का अर्थ है धम्मों का एक-दूसरे के लिए प्रत्यय होना, जैसे चार अभौतिक स्कन्ध या चार महाभूत।", "aññamañña, from ^7-1-7"),
 ("आश्रय-प्रत्यय", A0 + "nissayapaccay", "“आश्रय-प्रत्यय” का अर्थ है सहारा बनकर प्रत्यय होना, जैसे आँख का आयतन आँख से होने वाले विज्ञान के लिए।", "nissaya, from ^7-1-8"),
 ("प्रबल आश्रय-प्रत्यय", "upanissayapaccay", "“प्रबल आश्रय-प्रत्यय” का अर्थ है प्रबल सहारा बनकर प्रत्यय होना, जैसे पहले-पहले के कुशल धम्म बाद-बाद के कुशल धम्मों के लिए; तापमान, भोजन, व्यक्ति और निवास-स्थान भी ऐसे प्रत्यय होते हैं।", "upanissaya, from ^7-1-9"),
 ("पूर्व-उत्पत्ति-प्रत्यय", "purejātapaccay", "“पूर्व-उत्पत्ति-प्रत्यय” का अर्थ है पहले उत्पन्न होकर प्रत्यय होना, जैसे आँख का आयतन और दृश्य रूप का आयतन आँख से होने वाले विज्ञान के लिए।", "purejāta, from ^7-1-10"),
 ("पश्चात्-उत्पत्ति-प्रत्यय", "pacchājātapaccay", "“पश्चात्-उत्पत्ति-प्रत्यय” का अर्थ है बाद में उत्पन्न चित्त और चेतसिक धम्मों का पहले उत्पन्न इस शरीर के लिए प्रत्यय होना।", "pacchājāta, from ^7-1-11"),
 ("पुनरावृत्ति-प्रत्यय", "āsevanapaccay", "“पुनरावृत्ति-प्रत्यय” का अर्थ है पहले-पहले के धम्मों का उसी प्रकार के बाद-बाद के धम्मों के लिए प्रत्यय होना: कुशल का कुशल के लिए, अकुशल का अकुशल के लिए और क्रिया अव्याकृत का क्रिया अव्याकृत के लिए।", "āsevana, from ^7-1-12"),
 ("कम्म-प्रत्यय", "kammapaccay", "“कम्म-प्रत्यय” का अर्थ है कुशल और अकुशल कम्म का विपाक स्कन्धों और किए गए कम्म से उत्पन्न रूपों के लिए प्रत्यय होना; चेतना भी अपने से जुड़े धम्मों और उनसे उत्पन्न रूपों के लिए यह प्रत्यय होती है।", "kamma, from ^7-1-13"),
 ("आहार-प्रत्यय", "āhārapaccay", "“आहार-प्रत्यय” में “आहार” केवल खाया जाने वाला भोजन नहीं, जो इस शरीर के लिए प्रत्यय है; अभौतिक आहार भी अपने से जुड़े धम्मों और उनसे उत्पन्न रूपों के लिए प्रत्यय होते हैं।", "āhāra, from ^7-1-15"),
 ("अलगाव-प्रत्यय", "vippayuttapaccay", "“अलगाव-प्रत्यय” का अर्थ है जुड़े न होकर प्रत्यय होना: भौतिक धम्म अभौतिक धम्मों के लिए, और अभौतिक धम्म भौतिक धम्मों के लिए।", "vippayutta, from ^7-1-20"),
 ("उपस्थिति-प्रत्यय", A0 + "[Aa]tthipaccay", "“उपस्थिति-प्रत्यय” का अर्थ है मौजूद रहते हुए प्रत्यय होना, जैसे चार अभौतिक स्कन्ध एक-दूसरे के लिए, या आँख का आयतन आँख से होने वाले विज्ञान के लिए।", "atthi, from ^7-1-21"),
 ("अनुपस्थिति-प्रत्यय", "natthipaccay", "“अनुपस्थिति-प्रत्यय” का अर्थ है बिलकुल ठीक पहले समाप्त हो चुके, अब मौजूद न रहे, चित्त और चेतसिक धम्मों का वर्तमान चित्त और चेतसिक धम्मों के लिए प्रत्यय होना।", "natthi, from ^7-1-22"),
 ("विलीनता-प्रत्यय", A0 + "vigatapaccay", "“विलीनता-प्रत्यय” का अर्थ है बिलकुल ठीक पहले विलीन हो चुके चित्त और चेतसिक धम्मों का वर्तमान चित्त और चेतसिक धम्मों के लिए प्रत्यय होना।", "vigata, from ^7-1-23"),
 ("अविलीनता-प्रत्यय", "avigatapaccay", "“अविलीनता-प्रत्यय” का अर्थ है विलीन हुए बिना प्रत्यय होना; इसकी व्याख्या उपस्थिति-प्रत्यय वाली ही है।", "avigata, from ^7-1-24 (= ^7-1-21 but avigata)"),
]


def first(h, pa):
    rx = re.compile(r"(?<![" + L + r"-])(?:" + h + ")" + SUF + r"(?:-[" + L + r"]+)*(?![" + L + r"-])"); prx = re.compile(pa)
    k = 0
    for ch, bl, _ in data:
        for bid, c in bl:
            k += 1
            if not prx.search(P.get(bid, "")):
                continue
            m, _r = mask(c)
            pos = 0
            for line in m.split("\n"):
                if not (line.lstrip().startswith(("#", "![[")) or not line.strip()):
                    x = rx.search(line)
                    if x:
                        return (k, pos + x.start()), bid, x.group(0), line[max(0, x.start() - 40):x.end() + 25]
                pos += len(line) + 1
    return None


data = load(D)
rows, none = [], []
for n1, n2, h, pa in T:
    hit = first(h, pa)
    if not hit:
        none.append(f"pi-1 f{n1}" if n1 else f"pi-2 f{n2}"); continue
    if n1 == "78" or not n1:
        src = f"pi-2 f{n2}" + (" (pi-1 f78, pi-2 wording)" if n1 else ""); text = TXT[("pi-2", n2)]
    else:
        src = f"pi-1 f{n1}" + (f" = pi-2 f{n2}" if n2 else ""); text = TXT[("pi-1", n1)]
    rows.append((*hit, src, text))
for w, h, pa in T3:
    hit = first(h, pa)
    if hit:
        rows.append((*hit, f"pi-3 f{N3[w]}", TXT[("pi-3", N3[w])]))
    else:
        none.append(f"pi-3 f{N3[w]}")
for w, pa in T4:
    hit = first(w, pa)
    if hit and w in N4:
        rows.append((*hit, f"pi-4 f{N4[w]}", TXT[("pi-4", N4[w])]))
    else:
        none.append(f"pi-4 {w}")
for w, pa in T5:
    hit = first(w, pa)
    if hit and w in N5:
        rows.append((*hit, f"pi-5 f{N5[w]}", TXT[("pi-5", N5[w])]))
    else:
        none.append(f"pi-5 {w}")
for h, pa, text, note in NEW:
    hit = first(h, pa)
    if hit:
        rows.append((*hit, f"NEW: {note}", text))
    else:
        none.append("NEW " + h)
rows.sort()
md = ["# Hindi pi-7 footnotes, plain profile, DRAFT for approval (2026-12-08)", "",
      "Once in the book, at the first use in running text (never a heading), labels `[^fN]` in reading order, definitions at the "
      "end of the book (after the last block of 5-20-paccaniyanuloma-dukaduka.md, after a blank line), as pi-1 / pi-2 / pi-3. The "
      "wording is pi-1's (pi-2's where pi-1 lacks the term or pi-2 changed it; pi-3's, pi-4's or pi-5's where only they have it); NEW = pi-7's own (paccaya names, worded from ^7-1-N).", "",
      "| # | block | marker after | source | note |", "|---|---|---|---|---|"]
tsv = ["n\tblock\tword\tsource\ttext"]
for i, (_, bid, word, ctx, src, text) in enumerate(rows, 1):
    md.append(f"| f{i} | ^{bid} | {word} | {src} | {text} |")
    tsv.append(f"{i}\t{bid}\t{word}\t{src}\t{text}")
md += ["", f"Not placed (the term does not occur in pi-7's running text with its Pāli): {', '.join(none)}."]
(FN / "footnote-list-hi.md").write_text("\n".join(md) + "\n", encoding="utf-8")
(FN / "rows-hi.tsv").write_text("\n".join(tsv) + "\n", encoding="utf-8")
print(len(rows), "notes;", sum(1 for r in rows if r[4].startswith("NEW")), "new;",
      sum(1 for r in rows if r[4].startswith("pi-3")), "pi-3; not placed", len(none))
