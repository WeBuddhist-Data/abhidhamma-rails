"""Hindi pi-2 footnotes, plain profile (2026-12-02): pi-1's notes plus new ones, each ONCE in the book at the term's first
use in running text (no heading, no transclusion, no variant note), in a block whose Pāli has the term.
This step only plans: prints term, block, context. usage: place.py"""
import sys, re, pathlib
FN = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(FN.parents[1] / "hi"))
from common import load, pali_index, mask, L
REPO = FN.parents[5]
CH = REPO / "AI_translation/hindi/pi-2-hindi-plain-rails_split_chapters"
P = pali_index()
A = r"(?<![a-zāīūṃñṅṇṭḍḷ])"
SUF = r"(?:ों|ओं|एँ|ें|ाएँ|ाओं|याँ|यों)?"
# (label, Hindi term regex, Pāli anchor)
T = [
 ("p1-f1 कुशल", "कुशल", A + "kusal"), ("p1-f2 धम्म", "धम्म", "dhamm"), ("p1-f3 अकुशल", "अकुशल", "akusal"),
 ("p1-f4 अव्याकृत", "अव्याकृत", "byākat"), ("p1-f5 वेदना", "वेदना", "vedan"), ("p1-f6 विपाक", "विपाक", "vipāk"),
 ("p1-f7 उपादान", "उपादान", "upādān"), ("p1-f8 क्लेश", "क्लेश", "kiles|kiliṭṭh"), ("p1-f9 वितर्क", "वितर्क", "vitakk"),
 ("p1-f10 विचार", "विचार", "vicār"), ("p1-f11 प्रीति", "प्रीति", "pīti"), ("p1-f12 उपेक्षा", "उपेक्षा", "upekkh"),
 ("p1-f13 हेतु", "हेतु", A + "het[uū]|sahetuk|ahetuk|hetusampayutt"), ("p1-f14 शैक्ष/अशैक्ष", "अशैक्ष|शैक्ष", "sekkh"),
 ("p1-f15 आलम्बन", "आलम्बन", "ārammaṇ"), ("p1-f16 प्रत्यय", "प्रत्यय", "paccay"), ("p1-f17 लोकोत्तर", "लोकोत्तर", "lokuttar"),
 ("p1-f18 विज्ञान", "विज्ञान", "viññāṇ"), ("p1-f19 आस्रव", "आस्रव", "āsav"), ("p1-f20 संयोजन", "संयोजन", "saṃyojan|saññojan"),
 ("p1-f21 ग्रन्थ", "ग्रन्थ", "ganth"), ("p1-f22 ओघ", "ओघ", "ogh"), ("p1-f23 योग", "योग", A + "(?:a)?yog|kāmayog|bhavayog|diṭṭhiyog|avijjāyog"),
 ("p1-f24 नीवरण", "नीवरण", "nīvaraṇ"), ("p1-f25 परामर्श", "परामर्श", "parāmās|parāmaṭṭh"), ("p1-f26 चेतसिक", "चेतसिक", "cetasik"),
 ("p1-f27 उपादाय", "उपादाय", "upādā(?!n)"), ("p1-f28 कामावचर", "कामावचर", "kāmāvacar"), ("p1-f29 रूपावचर", "रूपावचर", "rūpāvacar"),
 ("p1-f30 अरूपावचर", "अरूपावचर", "arūpāvacar"), ("p1-f31 नाम", "नाम", A + "nām"), ("p1-f32 रूप", "रूप", "rūp"),
 ("p1-f33 भव", "भव", A + "(?:kāma|rūpa|arūpa)?bhav"), ("p1-f34 अनपत्राप्य", "अनपत्राप्य", "[aā]nottapp"), ("p1-f35 लज्जा", "लज्जा", "hir[iī]"),
 ("p1-f36 अपत्राप्य", "अपत्राप्य", "(?<![aā]n)ottapp"), ("p1-f37 ध्यान", "ध्यान", "jhān"), ("p1-f38 धातु", "धातु", "dhāt"),
 ("p1-f39 मनस्कार", "मनस्कार", "manasikār|manasikar"), ("p1-f40 आयतन", "आयतन", "āyatan"),
 ("p1-f41 प्रतीत्यसमुत्पाद", "प्रतीत्यसमुत्पाद", "paṭiccasamuppād"), ("p1-f42 इन्द्रिय", "इन्द्रिय", "ndriy"),
 ("p1-f43 स्मृति", "स्मृति", r"\bsati\b|satindriy|sammāsati|micchāsati|satipaṭṭhān|satisambojjh"), ("p1-f44 सम्प्रजन्य", "सम्प्रजन्य", "sampajañ"),
 ("p1-f45 शमथ", "शमथ", "samath"), ("p1-f46 विपश्यना", "विपश्यना", "vipassan"), ("p1-f47 स्प्रष्टव्य", "स्प्रष्टव्य", "phoṭṭhabb"),
 ("p1-f48 स्पर्श", "स्पर्श", "phass"), ("p1-f49 संज्ञा", "संज्ञा", "saññ"), ("p1-f50 चेतना", "चेतना", "(?<!sañ)cetan"),
 ("p1-f51 वीर्य", "वीर्य", "vīriy|viriy"), ("p1-f52 समाधि", "समाधि", "samādh"), ("p1-f53 अभिध्या/अनभिध्या", "अनभिध्या|अभिध्या", "abhijjh"),
 ("p1-f54 व्यापाद/अव्यापाद", "अव्यापाद|व्यापाद", "byāpād"), ("p1-f55 प्रश्रब्धि", "प्रश्रब्धि", "passaddh"),
 ("p1-f56 प्रतीत्यसमुत्पन्न", "प्रतीत्यसमुत्पन्न", "paṭiccasamuppann"), ("p1-f57 स्कन्ध", "स्कन्ध", "khandh"), ("p1-f58 राग", "राग", "rāg"),
 ("p1-f59 संस्कार", "संस्कार", "saṅkhār"), ("p1-f60 कसिण", "कसिण", "kasiṇ"), ("p1-f61 मुदिता", "मुदिता", "mudit"),
 ("p1-f62 आकाशानन्त्यायतन", "आकाशानन्त्यायतन", "ākāsānañcāyatan"), ("p1-f63 विज्ञानानन्त्यायतन", "विज्ञानानन्त्यायतन", "ṇañcāyatan"),
 ("p1-f64 आकिंचन्यायतन", "आकिंचन्यायतन", "ākiñc"), ("p1-f65 नैवसंज्ञानासंज्ञायतन", "नैवसंज्ञानासंज्ञायतन", "nevasaññānāsaññāyatan"),
 ("p1-f66 सम्बोध्यंग", r"(?:\S+-)?सम्बोध्यंग|बोध्यंग", "bojjhaṅg"), ("p1-f67 औद्धत्य", "औद्धत्य", "uddhacc"), ("p1-f68 मोह", "मोह", A + "moh"),
 ("p1-f69 प्रत्यवेक्षण", "प्रत्यवेक्षण", "paccavekkh"), ("p1-f70 प्रतिघ", "प्रतिघ", "paṭigh"), ("p1-f71 विचिकित्सा", "विचिकित्सा", "vicikicch"),
 ("p1-f72 क्रिया", "क्रिया", "kiriy"), ("p1-f73 महाभूत", "महाभूत", "mahābhūt"), ("p1-f74 विज्ञप्ति", "विज्ञप्ति", "viññatt"),
 ("p1-f75 सत्कायदृष्टि", "सत्कायदृष्टि", "sakkāyadiṭṭh"), ("p1-f76 शीलव्रतपरामर्श", "शीलव्रतपरामर्श", "sīlabbataparāmās"),
 ("p1-f77 पृथग्जन", "पृथग्जन", "puthujjan"), ("p1-f78 मात्सर्य", "मात्सर्य", "macchar|macchera"), ("p1-f79 स्त्यान", "स्त्यान", "thīn|thin"),
 ("p1-f80 मिद्ध", "मिद्ध", "middh"), ("p1-f81 कौकृत्य", "कौकृत्य", "kukkucc"),
 # new for pi-2 (pi-1 does not have these terms)
 ("NEW प्रतिसम्भिदा", r"(?:\S+-)?प्रतिसम्भिदा", "paṭisambhid"), ("NEW स्मृतिप्रस्थान", "स्मृतिप्रस्थान", "satipaṭṭhān"),
 ("NEW प्रधान", r"सम्यक प्रधान|प्रधान", A + "padhān|sammappadhān"), ("NEW ऋद्धिपाद", r"(?:\S+ रूपी )?ऋद्धिपाद|ऋद्धि", "iddh"),
 ("NEW अनुपश्यना", "अनुपश्यना", "[aā]nupass"), ("NEW अप्रमाण", "अप्रमाण", "appamaññ"), ("NEW शिक्षापद", "शिक्षापद", "sikkhāpad"),
 ("NEW नैष्क्रम्य", "नैष्क्रम्य", "nekkhamm"), ("NEW ससंस्कारिक", "ससंस्कारिक|असंस्कारिक", "sasaṅkhār|asaṅkhār"),
 ("NEW अभिसंस्कार", "अभिसंस्कार", "bhisaṅkhār"), ("NEW चेतोविमुक्ति", r"(?:\S+-)?चेतोविमुक्ति", "cetovimutt"),
]
data = load(CH)
for label, h, pa in T:
    rx = re.compile(r"(?<![" + L + r"-])(?:" + h + ")" + SUF + r"(?![" + L + r"])")
    prx = re.compile(pa)
    hit = None
    for ch, bl, _ in data:
        for bid, c in bl:
            if not prx.search(P.get(bid, "")):
                continue
            m, _r = mask(c)
            for line in m.split("\n"):
                if line.lstrip().startswith(("#", "![[")):
                    continue
                x = rx.search(line)
                if x:
                    hit = (ch, bid, x.group(0), line[max(0, x.start() - 50):x.end() + 30]); break
            if hit: break
        if hit: break
    first = None
    for ch, bl, _ in data:
        for bid, c in bl:
            m, _r = mask(c)
            for line in m.split(chr(10)):
                if line.lstrip().startswith(("#", "![[")): continue
                x = rx.search(line)
                if x: first = (bid, line[max(0, x.start() - 40):x.end() + 25]); break
            if first: break
        if first: break
    if hit and first and first[0] != hit[1]:
        print(f"   EARLIER {label}: ^{first[0]} …{first[1]}…")
    total = sum(len(rx.findall(c)) for _, bl, _ in data for _, c in bl)
    print(f"{label:28} {('^' + hit[1]) if hit else 'NONE':14} {hit[2] if hit else '':22} n={total:5}  …{hit[3] if hit else ''}…")
