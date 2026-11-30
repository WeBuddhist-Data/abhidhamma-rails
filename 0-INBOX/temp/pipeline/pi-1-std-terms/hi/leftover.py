"""Leftover scan: plain wordings from the swap list still in the text, in blocks whose Pāli has the term, and the
banned forms anywhere (धर्म, कर्म, ग़लत, परिघटना). usage: leftover.py [DIR]"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import re, collections
from common import *
from engine import Pali
d = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else STAGE2
data = load(d); P = pali_index()
FN = re.compile(r"\[\^\d+\]")
OLD = [  # term, Pāli spec, plain wording (regex)
 ("kusala", r"kusal MINUS \bakusal|(?<!mah)ākusal|kusalatā", W + "हितकर"), ("akusala", r"\bakusal|(?<!mah)ākusal", W + "हानिकर"),
 ("abyākata", r"byākat", "अनिर्धारित"), ("khandha", r"khandh MINUS khandharas", W + "समूह"), ("vedanā", r"vedan", W + "अनुभूति"),
 ("saññā", r"saññ MINUS saññit|sañjān", W + "पहचान" + E + "(?! चुक| ले)"), ("saṅkhāra", r"saṅkhār", "मानसिक रचना"),
 ("phassa", r"phass", "संपर्क"), ("cetanā", r"cetan", W + "इराद"), ("vitakka", r"vitakk", "आरंभिक विचार"),
 ("vicāra", r"vicār", "सतत विचार"), ("pīti", r"pīti", "उल्लास"), ("upekkhā", r"upekkh MINUS anupekkh", "समभाव"),
 ("samādhi", r"samādh", W + "एकाग्रता"), ("sati", r"\bsati\b|satindriy|sammāsati|micchāsati|satibal|satisambojjh|satipaṭṭhān", "सजगता"),
 ("vīriya", r"vīriy|viriy", W + "उत्साह"), ("indriya", r"ndriy", "क्षमता"), ("vipāka", r"vipāk", "कर्म-फल|कर्म के फल|कम्म-फल|कम्म के फल"),
 ("kiriya", r"kiriy", "केवल क्रिया"), ("ārammaṇa", r"ārammaṇ MINUS dhammārammaṇ", W + "विषय" + E + "(?! में| की ओर| से जुड़े| बनने| न बनने)"),
 ("āsava", r"āsav", W + "मैल"), ("saṃyojana", r"saṃyojan", "बंधन"), ("gantha", r"ganth", "गाँठ"), ("ogha", r"ogh", "बाढ़"),
 ("yoga", r"yog", "जकड़न"), ("nīvaraṇa", r"nīvaraṇ", W + "बाधा"), ("upādāna", r"upādān", "आसक्ति"), ("parāmāsa", r"parāmās", "धारणा"),
 ("hetu", r"het[uū]", W + "मूल" + E + "(?!-| सूची)"), ("dhātu", r"dhāt", W + "तत्व"), ("samatha", r"samath", "शांति"),
 ("vipassanā", r"vipassan", "अंतर्दृष्टि"), ("avijjā", r"avijj", "अज्ञान"), ("vicikicchā", r"vicikicch", W + "संशय" + E + "(?! करता)"),
 ("uddhacca", r"uddhacc", "बेचैनी"), ("kukkucca", r"kukkucc", W + "पछताव"), ("thīna", r"thīn|\bthin", "आलस्य"), ("middha", r"middh", "तंद्रा"),
 ("dhamma", r"dhamm", "परिघटना"), ("citta", r"citt MINUS citt(?:ass)?ekaggat", W + "मन(?=ों|" + E + ")(?! से होने| का आयतन| के आयतन| के स्पर्श| का स्पर्श| की इन्द्रिय|-इन्द्रिय| का (?:एक )?धातु| की (?:एक )?धातु| के धातु| से जान| से धम्म)"),
 ("āyatana", r"āyatan", "क्षेत्र"), ("kāmāvacara", r"kāmāvacar", "इन्द्रिय-सुखों के लोक"), ("paṭiccasamuppanna", r"paṭicc", "आश्रित"),
 ("paccaya", r"paccay", W + "कारण"), ("passaddhi", r"passaddh", "प्रशांत"), ("micchā", r"micch", "ग़लत|ग़लत"),
 ("manasikāra", r"manasikār", "मनोयोग"), ("sampajañña", r"sampajañ", "स्पष्ट समझ"), ("abhijjhā", r"abhijjh", W + "लालच"),
 ("byāpāda", r"byāpād", "दुर्भावना का अभाव|दुर्भावना की|दुर्भावना रूपी"), ("macchariya", r"macchar", "कंजूसी" + E + "(?! करना| से भरा)"),
 ("bhava", r"bhav MINUS vibhav", W + "अस्तित्व" + E + "(?! के लोकों)"), ("bojjhaṅga", r"bojjh", "जागृति"), ("viññatti", r"viññatt", "प्रकट अभिव्यक्ति"),
 ("puthujjana", r"puthujjan", "साधारण व्यक्ति"), ("sekkha", r"sekkh", "सीखने|सीखना पूरा"), ("nāma", r"nāmarūp", "अभौतिक पक्ष"),
 ("upādā", r"upādā(?!n|y?iṇ)|upādāya", "व्युत्पन्न"), ("paṭigha", r"paṭigh(?!āt)", "चिढ़"), ("kasiṇa", r"kasiṇ", "ध्यान-मंडल"),
 ("sīla", r"\bsīl", "सदाचार"), ("sakkāya", r"sakkāy", "पाँच (?:समूहों|स्कन्धों) के संबंध"), ("kusalatā", r"kusalatā|kosall", "कुशलता"),
 ("sañcetanā", r"sañcetan", "इरादा करना"), ("cetayitatta", r"cetayit", "इरादा कर चुका"), ("paccavekkhaṇā", r"paccavekkh", "पुनः विचार"),
 ("formless", r"ānañcāyatan|ṇañcāyatan|ākiñcaññāyatan|nevasaññānāsaññāyatan", "अनंत आकाश|अनंत विज्ञान|कुछ भी न होने|न संज्ञा के अभाव"),
 ("cetaso", r"cetaso", "मन को विषय की ओर|मन के एक बिंदु|मन का भटकाव|मन की ग्लानि"),
 ("dhamma mind-object", r"dhamm", "मन के विषयों|मन का विषय(?! से)"), ("dhamma Teaching", r"dhamm", "शिक्षा"),
 ("mānasa", r"mānas", "मानसिक क्रिया"), ("mano", r"\bmano\b", W + "मानस" + E),
]
BAN = [("धर्म", W + "धर्म"), ("कर्म", W + "कर्म"), ("ग़लत", "ग़लत|ग़लत"), ("परिघटना", "परिघटना"), ("इंद्रिय", "इंद्रिय")]
tot = collections.Counter(); ctx = collections.defaultdict(collections.Counter)
for t, pp, hh in OLD:
    pr, hr = Pali(pp), re.compile(hh)
    for ch, bl, _ in data:
        for i, c in bl:
            if pr.count(P[i]) == 0: continue
            m, _ = mask(c); m = FN.sub("", m)
            for x in hr.finditer(m):
                tot[t] += 1; ctx[t][m[max(0, x.start()-25):x.end()+20].replace("\n", " / ") + f" [{i}]"] += 1
for name, hh in BAN:
    hr = re.compile(hh)
    for ch, bl, _ in data:
        for i, c in bl:
            m, _ = mask(c)
            for x in hr.finditer(m):
                tot["BAN " + name] += 1; ctx["BAN " + name][m[max(0, x.start()-25):x.end()+20].replace("\n", " / ") + f" [{i}]"] += 1
for k, n in tot.most_common():
    print(f"== {k}: {n}")
    for c, v in ctx[k].most_common(int(__import__('os').environ.get('N', '6'))):
        print(f"   {v} {c}")
