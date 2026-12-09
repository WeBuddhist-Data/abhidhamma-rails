"""pi-7 copy (2026-12-08) of ../../../pi-6-plain/plain-fix-mr/fn/list_mr.py: NEW notes for 17 paccaya names, worded from the
book's own paccayaniddesa ^7-1-N, as the Hindi list. Was: pi-6 copy (2026-12-07) of ../../../pi-5-plain/plain-fix-mr/fn/list_mr.py: the bare «नाम» of the mūlayamaka gets pi-1's «नाम» note;
paṇṇatti (the pi-6 spelling) added to the वर्णन anchor; no NEW. Was: pi-5 copy (2026-12-07) of ../../../pi-4-std-terms/plain-fix-mr/fn/list_mr.py: pi-3 / pi-4 notes as sources (T34), no NEW. Was: Marathi pi-4 footnotes, plain profile (as Hindi ../../plain-fix/fn/list.py, copied and adapted): the Marathi pi-1 note
for every term Hindi annotates (pi-2's where pi-1 lacks it), found by the note's word in notes-src-mr.tsv, with pi-1's
«ध्यान» note at the first ध्यान / ध्यान-प्राप्ती (jhāna or samāpatti, as pi-1 places it) and NEW notes for pi-4's own terms (वर्णन,
कायसाक्षी, ऊर्ध्वस्रोत, स्रोतापन्न; not सकृदागामी / अनागामी: Marathi keeps the plain «एकदा परतणारा» / «पुन्हा न परतणारा»).
Each ONCE in the book at the term's first use in running text, in a block whose Pāli has the term. Reads ../out-pi1/.
-> footnote-list-mr.md and rows-mr.tsv (for apply_mr.py). usage: list_mr.py"""
import sys, re, csv, pathlib
FN = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(FN.parent))
from common import load, pali_index, mask
L = r"ऀ-ॣॱ-ॿ"
D = FN.parent / "out-pi1"
P = pali_index()
A = r"(?<![a-zāīūṃñṅṇṭḍḷ])"
SRC = list(csv.DictReader(open(FN / "notes-src-mr.tsv", encoding="utf-8"), delimiter="\t"))
# (Marathi term regex in the text, Pāli anchor, regex for the note's word in pi-1 / pi-2)
T = [
 ("स्कन्ध", "khandh", "स्कन्ध"), ("आयतन", "āyatan", "आयतन"), ("धातू", "dhāt", "धातू"),
 (r"(?:\S+-)?इन्द्रिय|जीवितेन्द्रिय", "ndriy", "इन्द्रिय"), ("रूप", "rūp", "रूप(?!ावचर)"), ("वेदन", "vedan", "वेदन"),
 ("संज्ञ", "saññ", "संज्ञ"), ("संस्कार", "saṅkhār", "संस्कार"), ("विज्ञान", "viññāṇ", "विज्ञान"),
 ("स्प्रष्टव्य", "phoṭṭhabb", "स्प्रष्टव्य"), ("धम्म", "dhamm", "धम्म$|धम्मांच"), ("उपेक्ष", "upekkh", "उपेक्ष"),
 (r"(?:\S+-)?वीर्य|वीर्य", "vīriy|viriy", "वीर्य"), ("स्मृती", r"\bsati\b|satindriy|sammāsati|micchāsati|satipaṭṭhān", "स्मृती$"),
 (r"(?:\S+-)?समाधी", "samādh", "समाधी"), ("चेतन", "(?<!sañ)cetan", "चेतना"), ("पृथग्जन", "puthujjan", "पृथग्जन"),
 ("शैक्ष|अशैक्ष", r"(?<![a-zāīūṃñṅṇṭḍḷ])(?:a|neva)?sekkh", "शैक्ष"), ("संयोजन", "saṃyojan|saññojan", "संयोजन"),
 ("मात्सर्य", "macchar|macchera", "मात्सर्य"), ("आस्रव", "āsav", "आस्रव"),
 ("भव(?![नि])", A + "(?:kāma|rūpa|arūpa|kamma|upapatti)?bhav", "भव"), ("राग", "rāg", "राग"), ("शमथ", "samath", "शमथ"),
 ("विपश्यना", "vipassan", "विपश्यना"), ("अकुशल", "akusal", "अकुशल"), ("क्लेश", "kiles|kiliṭṭh", "क्लेश"),
 ("विपाक", "vipāk", "विपाक"), ("कुशल", A + "kusal", "कुशल"), ("व्यापाद", "byāpād", "अ?व्यापाद"), ("औद्धत्य", "uddhacc", "औद्धत्य"),
 ("लज्जा", "hir[iī]", "लज्जा"), ("अनपत्राप्य", "[aā]nottapp", "अनपत्राप्य"), ("अभिध्य[ाे]", "abhijjh", "अभिध्या|अनभिध्या"),
 ("सम्प्रजन्य", "sampajañ", "सम्प्रजन्य"), ("प्रत्यवेक्षण", "paccavekkh", "प्रत्यवेक्षण"), ("मोह", A + "moh", "मोह"),
 ("ओघ", "ogh", "ओघ"), ("योग(?!्य)", A + "(?:a)?yog|kāmayog|bhavayog|diṭṭhiyog|avijjāyog", "योग"), ("परामर्श", "parāmās|parāmaṭṭh", "परामर्श"),
 ("अपत्राप्य", "(?<![aā]n)ottapp", "अपत्राप्य"), ("कौकृत्य", "kukkucc", "कौकृत्य"), ("स्त्यान", "thīn|thin", "स्त्यान"),
 ("मिद्ध", "middh", "मिद्ध"), ("विचिकित्स", "vicikicch", "विचिकित्स"), ("नीवरण", "nīvaraṇ", "नीवरण"), ("वितर्क", "vitakk", "वितर्क"),
 ("विचार", "vicār", "विचार"), ("प्रीती", "pīti", "प्रीती"), 
 ("लोकोत्तर", "lokuttar", "लोकोत्तर"), ("ध्यान", "jhān|samāpatt", "ध्यान-प्राप्त"), ("लौकिक", "lokiy", "लौकिक"),
 # pi-7 (2026-12-08): the avacara words, now «कामावचर / रूपावचर / अरूपावचर» (pi-1) in the Marathi pi-7 too
 ("उपादाय", "upādā(?!n)", "उपादाय"), ("कामावचर", "kāmāvacar", "कामावचर"), ("रूपावचर", "(?<!a)rūpāvacar", "रूपावचर"), ("अरूपावचर", "arūpāvacar", "अरूपावचर"),
 # pi-5 (2026-12-07): the terms the Marathi pi-5 families bring in, as the Hindi list
 ("अव्याकृत", "[aā]byākat", "अव्याकृत"), ("उपादान", "upādān", "उपादान"), ("हेतू", A + "het[uū]|sahetuk|ahetuk|hetusampayutt", "हेतू"),
 ("आलम्बन", "ārammaṇ", "आलम्बन"), ("प्रत्यय", "paccay", "प्रत्यय"), ("ग्रन्थ", "ganth", "ग्रन्थ"), ("चेतसिक", "cetasik", "चेतसिक"),
 ("नाम", A + "nām", "नाम"), ("मनस्कार", "manasikār|manasi", "मनस्कार"),
 ("प्रतीत्यसमुत्पाद", "paṭiccasamuppād", "प्रतीत्यसमुत्पाद"), ("स्पर्श", "phass", "स्पर्श$"), ("प्रश्रब्धी", "passaddh", "प्रश्रब्धी"),
 ("प्रतीत्यसमुत्पन्न", "paṭiccasamuppann", "प्रतीत्यसमुत्पन्न"), ("मुदित", "mudit", "मुदित"),
 ("आकाशानन्त्यायतन", "ākāsānañcāyatan", "आकाशानन्त्यायतन"), ("विज्ञानानन्त्यायतन", "ṇañcāyatan", "विज्ञानानन्त्यायतन"),
 ("आकिंचन्यायतन", "ākiñc", "आकिंचन्यायतन"), ("नैवसंज्ञानासंज्ञायतन", "nevasaññānāsaññāyatan", "नैवसंज्ञानासंज्ञायतन"),
 (r"(?:\S+-)?सम्बोध्यंग|बोध्यंग", "bojjhaṅg", "सम्बोध्यंग"), ("प्रतिघ", "(?<!p)paṭigh", "प्रतिघ"), ("क्रिया(?!वाद)", "kiriy(?!avād|amay)", "क्रिया"),
 ("महाभूत", "mahābhūt", "महाभूत"), ("विज्ञप्ती", "viññatt", "विज्ञप्ती"), ("सत्कायदृष्टी", "sakkāyadiṭṭh", "सत्कायदृष्टी"),
 ("शीलव्रतपरामर्श", "sīlabbataparāmās", "शीलव्रतपरामर्श"), ("स्मृतिप्रस्थान", "satipaṭṭhān", "स्मृतिप्रस्थान"),
]
# pi-3's and pi-4's own notes (pi-1 / pi-2 lack the term), as the Hindi pi-5: (term regex, Pāli anchor, book, note word regex)
T34 = [("जोडलेल", r"sampayutt|sampayog", "pi-3", "जोडलेल"), ("वर्णन", r"paññatt|paṇṇatt", "pi-4", "वर्णन"),
       ("कायसाक्षी", r"kāyasakkh", "pi-4", "कायसाक्षी"), ("ऊर्ध्वस्रोत", r"uddhaṃsot", "pi-4", "ऊर्ध्वस्रोत"),
       ("स्रोतापन्न", r"sotāpann", "pi-4", "स्रोतापन्न")]
A0 = r"(?<![a-zāīūṃñṅṇṭḍḷ])"
NEW = [  # (term regex, Pāli anchor, text, note on the source): pi-7's own, the paccaya names with no note in pi-1 .. pi-6 (as the Hindi)
 ("प्रमुखतेचा प्रत्यय", "adhipatipaccay", "“प्रमुखतेचा प्रत्यय” म्हणजे प्रमुख बनून प्रत्यय असणे: प्रमुख बनलेली इच्छा, वीर्य, चित्त किंवा परीक्षण; तसेच ज्या धम्माला महत्त्व देऊन चित्त आणि चेतसिक धम्म उत्पन्न होतात तो धम्म.", "adhipati, from ^7-1-3"),
 ("लगेच नंतर येण्याचा प्रत्यय", A0 + "[Aa]nantarapaccay", "“लगेच नंतर येण्याचा प्रत्यय” म्हणजे आधीचे चित्त आणि चेतसिक धम्म त्यांच्या लगेच नंतर उत्पन्न होणाऱ्या धम्मांसाठी प्रत्यय असणे.", "anantara, from ^7-1-4"),
 ("अगदी लगेच नंतर येण्याचा प्रत्यय", "samanantarapaccay", "“अगदी लगेच नंतर येण्याचा प्रत्यय” याचे स्पष्टीकरण लगेच नंतर येण्याच्या प्रत्ययासारखेच आहे; फरक एवढाच की “लगेच नंतर” ऐवजी “अगदी लगेच नंतर” म्हटले आहे.", "samanantara, from ^7-1-5 (= ^7-1-4 but samanantarā)"),
 ("एकत्र उत्पन्न होण्याचा प्रत्यय", "sahajātapaccay", "“एकत्र उत्पन्न होण्याचा प्रत्यय” म्हणजे एकत्र उत्पन्न होऊन प्रत्यय असणे, जसे चार अभौतिक स्कन्ध परस्परांसाठी.", "sahajāta, from ^7-1-6"),
 ("परस्परतेचा प्रत्यय", "aññamaññapaccay", "“परस्परतेचा प्रत्यय” म्हणजे धम्मांनी एकमेकांसाठी प्रत्यय असणे, जसे चार अभौतिक स्कन्ध किंवा चार महाभूते.", "aññamañña, from ^7-1-7"),
 ("आश्रयाचा प्रत्यय", A0 + "nissayapaccay", "“आश्रयाचा प्रत्यय” म्हणजे आधार बनून प्रत्यय असणे, जसे डोळ्याचे आयतन डोळ्याद्वारे होणाऱ्या विज्ञानासाठी.", "nissaya, from ^7-1-8"),
 ("प्रबळ आश्रयाचा प्रत्यय", "upanissayapaccay", "“प्रबळ आश्रयाचा प्रत्यय” म्हणजे प्रबळ आधार बनून प्रत्यय असणे, जसे आधीचे आधीचे कुशल धम्म नंतरच्या नंतरच्या कुशल धम्मांसाठी; हवामान, भोजन, व्यक्ती आणि निवासस्थानही असे प्रत्यय असतात.", "upanissaya, from ^7-1-9"),
 ("आधी उत्पन्न होण्याचा प्रत्यय", "purejātapaccay", "“आधी उत्पन्न होण्याचा प्रत्यय” म्हणजे आधी उत्पन्न होऊन प्रत्यय असणे, जसे डोळ्याचे आयतन आणि दृश्य रूपाचे आयतन डोळ्याद्वारे होणाऱ्या विज्ञानासाठी.", "purejāta, from ^7-1-10"),
 ("नंतर उत्पन्न होण्याचा प्रत्यय", "pacchājātapaccay", "“नंतर उत्पन्न होण्याचा प्रत्यय” म्हणजे नंतर उत्पन्न झालेले चित्त आणि चेतसिक धम्म आधी उत्पन्न झालेल्या या शरीरासाठी प्रत्यय असणे.", "pacchājāta, from ^7-1-11"),
 ("पुनरावृत्तीचा प्रत्यय", "āsevanapaccay", "“पुनरावृत्तीचा प्रत्यय” म्हणजे आधीचे आधीचे धम्म त्याच प्रकारच्या नंतरच्या नंतरच्या धम्मांसाठी प्रत्यय असणे: कुशल कुशलासाठी, अकुशल अकुशलासाठी आणि क्रिया अव्याकृत क्रिया अव्याकृतासाठी.", "āsevana, from ^7-1-12"),
 ("कम्माचा प्रत्यय", "kammapaccay", "“कम्माचा प्रत्यय” म्हणजे कुशल आणि अकुशल कम्म विपाकरूप स्कन्धांसाठी आणि कम्मामुळे निर्माण झालेल्या रूपांसाठी प्रत्यय असणे; चेतनाही तिच्याशी जोडलेल्या धम्मांसाठी आणि त्यांतून उद्भवलेल्या रूपांसाठी असा प्रत्यय असते.", "kamma, from ^7-1-13"),
 ("आहाराचा प्रत्यय", "āhārapaccay", "“आहाराचा प्रत्यय” यात “आहार” म्हणजे केवळ खाल्ले जाणारे अन्न नव्हे, जे या शरीरासाठी प्रत्यय असते; अभौतिक आहारही त्यांच्याशी जोडलेल्या धम्मांसाठी आणि त्यांतून उद्भवलेल्या रूपांसाठी प्रत्यय असतात.", "āhāra, from ^7-1-15"),
 ("वेगळे असण्याचा प्रत्यय", "vippayuttapaccay", "“वेगळे असण्याचा प्रत्यय” म्हणजे जोडलेले नसताना प्रत्यय असणे: भौतिक धम्म अभौतिक धम्मांसाठी आणि अभौतिक धम्म भौतिक धम्मांसाठी.", "vippayutta, from ^7-1-20"),
 ("अस्तित्वाचा प्रत्यय", A0 + "[Aa]tthipaccay", "“अस्तित्वाचा प्रत्यय” म्हणजे अस्तित्वात असताना प्रत्यय असणे, जसे चार अभौतिक स्कन्ध परस्परांसाठी, किंवा डोळ्याचे आयतन डोळ्याद्वारे होणाऱ्या विज्ञानासाठी.", "atthi, from ^7-1-21"),
 ("अभावाचा प्रत्यय", "natthipaccay", "“अभावाचा प्रत्यय” म्हणजे अगदी लगेच आधी लोप पावलेले, आता अस्तित्वात नसलेले, चित्त आणि चेतसिक धम्म सध्याच्या चित्त आणि चेतसिक धम्मांसाठी प्रत्यय असणे.", "natthi, from ^7-1-22"),
 ("निघून जाण्याचा प्रत्यय", A0 + "vigatapaccay", "“निघून जाण्याचा प्रत्यय” म्हणजे अगदी लगेच आधी निघून गेलेले चित्त आणि चेतसिक धम्म सध्याच्या चित्त आणि चेतसिक धम्मांसाठी प्रत्यय असणे.", "vigata, from ^7-1-23"),
 ("निघून न जाण्याचा प्रत्यय", "avigatapaccay", "“निघून न जाण्याचा प्रत्यय” म्हणजे निघून न जाता प्रत्यय असणे; याचे स्पष्टीकरण अस्तित्वाच्या प्रत्ययासारखेच आहे.", "avigata, from ^7-1-24 (= ^7-1-21 but avigata)"),
]


def note(book, wrx):
    for r in SRC:
        if r["book"] == book and re.match(wrx, r["word"]):
            return r
    return None


def first(h, pa):
    rx = re.compile(r"(?<![" + L + r"-])(?:" + h + ")"); prx = re.compile(pa)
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
                        e = x.end() + re.match(r"[" + L + r"]*(?:-[" + L + r"]+)*", line[x.end():]).end()   # after the whole word / compound
                        return (k, pos + e), bid, line[x.start():e], line[max(0, x.start() - 40):e + 25]
                pos += len(line) + 1
    return None


data = load(D)
rows, none = [], []
for h, pa, w in T:
    n1, n2 = note("pi-1", w), note("pi-2", w)
    src = f"pi-1 f{n1['n']}" + (f" = pi-2 f{n2['n']}" if n2 else "") if n1 else (f"pi-2 f{n2['n']}" if n2 else None)
    if not src:
        none.append(f"{h} (no pi-1 / pi-2 note)"); continue
    hit = first(h, pa)
    if not hit:
        none.append(src); continue
    rows.append((*hit, src, (n1 or n2)["text"]))
for h, pa, bk, w in T34:
    r_ = note(bk, w); hit = first(h, pa)
    if hit and r_:
        rows.append((*hit, f"{bk} f{r_['n']}", r_["text"]))
    else:
        none.append(f"{bk} {h}")
for h, pa, text, nt in NEW:
    hit = first(h, pa)
    if hit:
        rows.append((*hit, f"NEW: {nt}", text))
    else:
        none.append("NEW " + h)
rows.sort()
md = ["# Marathi pi-7 footnotes, plain profile, DRAFT for approval (2026-12-08)", "",
      "Once in the book, at the first use in running text (never a heading), labels `[^fN]` in reading order, definitions at the "
      "end of the book (after the last block of 5-20-paccaniyanuloma-dukaduka.md, after a blank line), as pi-1 / pi-2 / pi-3. The "
      "wording is the Marathi pi-1 note's (pi-2's where pi-1 lacks the term; pi-3's or pi-4's where only they have it); NEW = pi-7's own (paccaya names, worded from ^7-1-N).", "",
      "| # | block | marker after | source | note |", "|---|---|---|---|---|"]
tsv = ["n\tblock\tword\tsource\ttext"]
for i, (_, bid, word, ctx, src, text) in enumerate(rows, 1):
    md.append(f"| f{i} | ^{bid} | {word} | {src} | {text} |")
    tsv.append(f"{i}\t{bid}\t{word}\t{src}\t{text}")
md += ["", f"Not placed: {', '.join(none)}."]
(FN / "footnote-list-mr.md").write_text("\n".join(md) + "\n", encoding="utf-8")
(FN / "rows-mr.tsv").write_text("\n".join(tsv) + "\n", encoding="utf-8")
print(len(rows), "notes;", sum(1 for r in rows if r[4].startswith("NEW")), "new; not placed", len(none), none)
