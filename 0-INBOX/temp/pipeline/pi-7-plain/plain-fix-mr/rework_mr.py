"""Marathi pi-7 plain (Paṭṭhāna; copy of ../../pi-6-plain/plain-fix-mr/rework_mr.py, the pi-6 items dropped). (pi-6 header:) Marathi pi-6 plain (Yamaka), rework after the families (rules_mr.py) and before …पे०… (pe.py): the spelling of pi-1 and the
items the families do not reach. FIXES: (scope "^id id…" or "", kind, desc, regex, replacement, expected). Text in brackets
is masked. Copied from ../../pi-5-plain/plain-fix-mr/rework_mr.py (copied, not imported); the pi-5 items dropped."""
import re, os, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from common import mask

L = "ऀ-ॣॱ-ॿ"
# pi-7: one paccaya of a chain in the paccayavāra («X-च्या प्रत्ययाने», «X-चा प्रत्यय नसताना»), then «…», «…पे०…», «,» or a note
PCH = (r"(?: ?\([^)\n]*\))? ?(?:[^ ,.?।;–\n…()]+ ){0,3}?[^ ,.?।;–\n…()]+(?:च्या प्रत्ययाने|चा प्रत्यय नसताना)"
       r"(?: ?\([^)\n]*\))?(?: ?…पे०…| ?…|,)?(?: ?\([^)\n]*\))? ?")
# a clause whose subject (before the first «…साठी») holds a direct noun that changed gender, and whose verb is «प्रत्यय
# असते / असतो»: to m (धम्म was घटना f, धातू was तत्त्व n, हेतू was मूळ n, परामर्श / ग्रन्थ were f, योग n) the verb «असते»
# -> «असतो»; to f / n (चेतना was इरादा m, विचिकित्सा संशय m, उपेक्षा समभाव m, प्रीती उल्हास m, महाभूत (sg) घटक m) «असतो» -> «असते».
# Direct: not followed by «असलेला / नसलेला / सह / रहित …» (the noun inside a modifier), nor by a case ending.
M_NEW = r"धम्म|धातू|हेतू|परामर्श|ग्रन्थ|कायग्रन्थ|योग"   # pi-7: + कायग्रन्थ (the kāyagantha family)
F_NEW = r"चेतना|विचिकित्सा|उपेक्षा|प्रीती|महाभूत"
_DIR = r"(?![%s])(?! (?:न )?(?:असलेल|नसलेल|असणार|नसणार|रहित|युक्त|सहित|हे |ही |हा ))" % L


def HEAD(nouns, other):
    return (r"((?:(?<=[.?।;–\n])|^)(?:(?!साठी)(?!(?<![%s])(?:%s)%s)[^.?।;–\n])*?(?<![%s])(?:%s)%s"
            r"(?:(?!साठी)(?!(?<![%s])(?:%s)%s)[^.?।;–\n])*साठी[^.?।;–\n]*? प्रत्यय )"
            % (L, other, _DIR, L, nouns, _DIR, L, other, _DIR))


FIXES = [
    ("", "spelling (pi-1)", "इंद्रिय -> इन्द्रिय (pi-1's spelling, also in इंद्रियसुख)", r"इंद्रिय", "इन्द्रिय", 111),
    # the pañhāvāra frame «X धम्म Y धम्मासाठी Z-च्या रूपाने प्रत्यय असते»: mgswap stops at the commas of the qualifier chains
    ("", "agreement (frame)", "pañhāvāra: «… धम्म / धातू / हेतू / परामर्श / ग्रन्थ / योग … साठी … प्रत्यय असते» -> «असतो» (the subject's new gender)",
     HEAD(M_NEW, F_NEW) + r"असते(?![%s])" % L, r"\1असतो", 3320),
    ("", "agreement (frame, to f / n)", "pañhāvāra: «… चेतना / विचिकित्सा / उपेक्षा / प्रीती / एक महाभूत … साठी … प्रत्यय असतो» -> «असते»",
     HEAD(F_NEW, M_NEW) + r"असतो(?![%s])" % L, r"\1असते", 264),
    # the same subject through an abbreviated list of paccayas («… प्रत्यय असतो… तीन… एकत्र उत्पन्न होण्याच्या रूपाने प्रत्यय
    # असते» -> «असतो»), as far as the sentence goes and with no new «…साठी» phrase between; one count per sentence
    ("", "agreement (frame, list)", "«… प्रत्यय असतो… Y-च्या रूपाने प्रत्यय असते…» -> «असतो» (every later member of the list)",
     r"प्रत्यय असतो(?: ?…(?:पे०…)?)?(?:(?:(?!साठी)(?:[^.?।;–\n(]|\([^()\n]*\)))*? प्रत्यय असते(?![%s]))+" % L,
     lambda m: m.group(0).replace("प्रत्यय असते", "प्रत्यय असतो"), 577),
    # the paccayavāra frame with a chain of paccayas between the subject and the verb
    # ye ye dhammā uppajjanti (^7-1-2 .. 5): the relative before a direct plural «धम्म» is «जे जे», not the oblique «ज्या ज्या»
    ("", "agreement (relative)", "«ज्या ज्या धम्म उत्पन्न होतात» -> «जे जे धम्म» (ye ye dhammā)", r"ज्या ज्या(?= धम्म उत्पन्न होतात)", "जे जे", 4),
    # pacchājātā / samanantaraniruddhā / samanantaravigatā cittacetasikā dhammā (^7-1-11, 22, 23): participle before a direct plural
    ("", "agreement (participle)", "«… झालेल्या / पावलेल्या / गेलेल्या चित्त आणि चेतसिक धम्म» (direct) -> «…लेले»",
     r"(झालेल|पावलेल|गेलेल)्या(?= चित्त आणि चेतसिक धम्म[ ,])", r"\1े", 3),
    # mgswap's over-reach (2026-12-08): a participle that agrees with a masculine head (स्कन्ध, हेतू, मोह, धम्म) turned feminine
    # with a nearby changed noun (संशय -> विचिकित्सा …)
    ("", "agreement (mgswap over-reach)", "«मार्गाला आलम्बन करणारी स्कन्ध / हेतू» -> «करणारे» (maggārammaṇā khandhā / hetū)",
     r"(?<=आलम्बन )करणारी(?= (?:स्कन्ध|हेतू)(?![ऀ-ॣॱ-ॿ]))", "करणारे", 6),
    ("", "agreement (mgswap over-reach)", "«विचिकित्सेसह असलेली मोह» -> «असलेला मोह» (vicikicchāsahagato moho)",
     r"(?<=विचिकित्सेसह )असलेली(?= मोह(?![ऀ-ॣॱ-ॿ]))", "असलेला", 2),
    ("", "agreement (mgswap over-reach)", "«स्वतः हेतू नसलेली हेतूंसह नसलेला धम्म» -> «नसलेला» (nahetu ahetuko dhammo)",
     r"(?<=स्वतः हेतू )नसलेली(?= हेतूंसह नसलेला धम्म)", "नसलेला", 4),
    ("", "agreement (mgswap over-reach)", "«वितर्क नसलेला, पण विचार असलेली चेतना», «… असलेला, … असलेली चेतना» -> «नसलेली / असलेली» (every modifier of चेतना, was इरादा m)",
     r"(?<![ऀ-ॣॱ-ॿ])[^\s,]+लेला(?=, (?:पण )?(?:[^,।;.\n]{0,40}लेला, )*(?:पण )?[^,।;.\n]{0,40}(?:ली|णारी) चेतना(?![ऀ-ॣॱ-ॿ]))",
     lambda m: m.group(0)[:-1] + "ी", 45),
    ("", "agreement (nānākkhaṇikā)", "«वेगवेगळ्या क्षणी असणारा – … चेतना» -> «असणारी» (nānākkhaṇikā, the label agrees with cetanā; 30 already have «असणारी»)",
     r"(?<=वेगवेगळ्या क्षणी )असणारा(?= –)", "असणारी", 122),
    ("", "agreement (mgswap over-reach)", "«स्वतः हेतू नसलेली “हेतू नसलेले” नसलेला धम्म» -> «नसलेला» (nahetu naahetuko dhammo)",
     r"(?<=स्वतः हेतू )नसलेली(?=,? “हेतू नसलेले” नसलेला धम्म)", "नसलेला", 5),
    ("", "agreement (mgswap over-reach)", "«… स्कन्धांशी मिसळलेला (कुशल) चेतना.», «… असलेला चेतना.» -> «…ली» (the list's last member, after the sentence)",
     r"(मिसळलेल|असलेल)ा(?= (?:(?:कुशल|अकुशल|उन्नत) )?चेतना\.)", r"\1ी", 4),
    ("", "spelling", "«ग्रन्थांला» -> «ग्रन्थांना» (the base's «…ांला»; ganthe ārabbha)", r"ग्रन्थांला", "ग्रन्थांना", 6),
    ("", "agreement (paccaya chain)", "«धम्म X-च्या प्रत्ययाने… Y-च्या प्रत्ययाने उत्पन्न होते» -> «होतो»",
     r"(?<![%s])(धम्म (?:" % L + PCH + r")+उत्पन्न )होते(?![%s])" % L, r"\1होतो", 13),
    ("", "agreement (dhamma m pl)", "«त्या त्या धम्म ते त्या धम्मांसाठी» -> «ते ते धम्म त्या त्या धम्मांसाठी» (te te dhammā tesaṃ tesaṃ)",
     r"त्या त्या धम्म ते त्या धम्मांसाठी", "ते ते धम्म त्या त्या धम्मांसाठी", 4),
    # the counting-method headings Ekamūlakaṃ / Dumūlakādi: the old paccaya word «आधार» (here the «root» paccaya of the count)
    ("", "paccaya (headings)", "«एक / दोन आधार असलेले» -> «प्रत्यय» (Ekamūlakaṃ, Dumūlakādi)", r"(?<![ऀ-ॣॱ-ॿ])(एक|दोन) आधार(?= असलेले)", r"\1 प्रत्यय", 2),
    # the Vitakkattika title (Pāli «Vitakkattikaṃ», no «vicār» to anchor the vicāra family): pi-1 «वितर्क व विचार»
    ("", "vicāra (title)", "«वितर्क व सततचा विचार असलेल्या इत्यादींचा तिहेरी गट» -> «वितर्क व विचार …» (pi-1)", r"(?<=वितर्क व )सततचा (?=विचार असलेल्या इत्यादींच[ाे])", "", 25),
    ("", "agreement (parāmāsa m)", "«परामर्शापासून वेगळा, पण तिचा विषय» -> «त्याचा» (परामर्श m, as pi-1)",
     r"(परामर्शापासून वेगळ(?:्या|ा|े|ी)(?:,? पण| व) )तिचा(?![ऀ-ॣॱ-ॿ])", r"\1त्याचा", 21),
    ("", "title wording (Phase B, approved)", "the six «X-vippayutta X-iya» duka names: «Xपासून वेगळा, पण त्यांचा / त्याचा विषय» -> «पण Xचा विषय» (the noun repeated, as pi-1's mātikā), titles, closing lines and body alike",
     r"((आस्रवां|संयोजनां|ग्रन्थां|नीवरणां|परामर्शा|उपादाना)पासून वेगळ(?:्या|ा|े|ी),? पण )त्यां?चा(?= विषय)", r"\1\2चा", 161),
    ("^7-1-3", "agreement (vīriya n)", "«प्रमुख बनलेला वीर्य … प्रत्यय असतो» -> «बनलेले … असते» (वीर्य n; the plain «उत्साह» m)",
     r"प्रमुख बनलेला (वीर्य वीर्याशी जोडलेल्या धम्मांसाठी आणि त्यांतून उद्भवलेल्या रूपांसाठी प्रमुखतेच्या रूपाने प्रत्यय )असतो", r"प्रमुख बनलेले \1असते", 1),
    # the editor's notes {…} (masked for the families): the terms as in the text around them (pi-7)
    ("^7-69-24 7-66-73 7-66-82", "note (terms)", "{मुळाच्या आधारात आठ?} -> {हेतूच्या प्रत्ययात आठ?} (the line «हेतूच्या प्रत्ययात दहा»)",
     r"\{मुळाच्या आधारात आठ\?\}", "{हेतूच्या प्रत्ययात आठ?}", 3),
    ("^7-61-45", "note (terms)", "the note on the missing akusala / abyākata padas: «विषय असलेल्या», «हानिकारक आणि नैतिकदृष्ट्या अनिर्धारित», «अनुभूतींच्या» -> «आलम्बन असलेल्या», «अकुशल आणि अव्याकृत», «वेदनांच्या» (the titles)",
     r"(?<=\{टीप: इथून “स्वतःमधील )विषय असलेल्या(?= इत्यादींचा तिहेरी गट” पर्यंत सर्व प्रतींमध्ये )|(?<=सर्व प्रतींमध्ये )हानिकारक आणि नैतिकदृष्ट्या अनिर्धारित(?= पदे)|(?<=पदे दिसत नाहीत; )अनुभूतींच्या(?= आणि दिसणाऱ्या)",
     lambda m: {"विषय असलेल्या": "आलम्बन असलेल्या", "हानिकारक आणि नैतिकदृष्ट्या अनिर्धारित": "अकुशल आणि अव्याकृत", "अनुभूतींच्या": "वेदनांच्या"}[m.group(0)], 3),
    ("^7-64-14", "note (terms)", "{… या जगाशी संबंधित नसलेली व जगाच्या पलीकडील नसलेली अशी घटना नसते} -> «लौकिक नसलेला व लोकोत्तर नसलेला असा धम्म नसतो» (nalokiyanalokuttaradhammo)",
     r"या जगाशी संबंधित नसलेली व जगाच्या पलीकडील नसलेली अशी घटना नसते(?=\})", "लौकिक नसलेला व लोकोत्तर नसलेला असा धम्म नसतो", 1),
    # the saṃsaṭṭha / sampayutta frame «X धम्माशी मिसळलेला / जोडलेला Y धम्म» (dhammaṃ saṃsaṭṭho / sampayutto): the participle
    # agrees with the subject dhamma (the plain «… घटनेशी मिसळलेली … घटना»); the oblique «धम्माशी» stops the PRE fix
    ("", "agreement (saṃsaṭṭha / sampayutta)", "«धम्माशी मिसळलेली / जोडलेली … धम्म» -> «मिसळलेला / जोडलेला» (sg)",
     r"(?:(?<=धम्माशी )|(?<=धम्मांशी ))(मिसळलेल|जोडलेल)ी(?=(?:(?!धम्म|साठी|अवलंबून|आधाराने|(?<![ऀ-ॣॱ-ॿ])(?:चेतना|आसक्ती|खिन्नता|विचिकित्सा|दृष्टी|वेदना|प्रीती|उपेक्षा|संज्ञा|अविद्या)(?![ऀ-ॣॱ-ॿ]))[^.?;\n…–])*? धम्म(?![ऀ-ॣॱ-ॿ])(?! (?:उत्पन्न )?होतात))", r"\1ा", 177),
    ("", "agreement (saṃsaṭṭha / sampayutta)", "«धम्माशी मिसळलेल्या … धम्म … होतात» -> «मिसळलेले» (pl)",
     r"(?:(?<=धम्माशी )|(?<=धम्मांशी ))(मिसळलेल|जोडलेल)्या(?=(?:(?!धम्म|साठी|अवलंबून|आधाराने|(?<![ऀ-ॣॱ-ॿ])(?:चेतना|आसक्ती|खिन्नता|विचिकित्सा|दृष्टी|वेदना|प्रीती|उपेक्षा|संज्ञा|अविद्या)(?![ऀ-ॣॱ-ॿ]))[^.?;\n…–])*? धम्म(?![ऀ-ॣॱ-ॿ]))", r"\1े", 6),
    ("^7-10-65", "agreement (saṃsaṭṭha / sampayutta)", "the same, the first member of the plural chain «… हेतू असलेल्या आणि …» -> «असलेले»",
     r"(?<=धम्माशी मिसळलेले सत्याच्या दर्शनाने सोडले जाणारे हेतू )असलेल्या(?= आणि)", "असलेले", 1),
    ("", "agreement (saṃsaṭṭha / sampayutta)", "the same before «प्रीती असलेला धम्म» (the noun list above stops at प्रीती)",
     r"(?<=धम्माशी )मिसळलेली(?= प्रीती असलेला धम्म)", "मिसळलेला", 1),
]


def apply(data):
    dbg = os.environ.get("RW")
    for sc, kind, desc, rx, rep, exp in FIXES:
        only = set(sc[1:].split()) if sc else None
        rx_ = re.compile(rx, re.S); n = 0; ids = []
        for ch, bl, _ in data:
            for b in bl:
                if only and b[0] not in only:
                    continue
                m, restore = (b[1], lambda x: x) if kind.startswith("note") else mask(b[1])   # "note…": inside the {…} notes
                m2, k = rx_.subn(rep, m)
                if k:
                    n += k; ids.append(b[0]); b[1] = restore(m2)
                    if dbg and dbg in desc:
                        for x in rx_.finditer(m): print("  RW", b[0], m[max(0, x.start() - 40):x.end() + 40].replace("\n", " "))
        yield kind, desc, n, exp
