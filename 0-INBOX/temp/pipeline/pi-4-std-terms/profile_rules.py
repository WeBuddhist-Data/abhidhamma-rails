"""pi-2 corrections after the term rules (2026-11-30), run by build_std.py on every entry after the carry-over and the
term rules. The audience profile (AI_translation/audience_profile/tipitaka-practitioner.md) governs. Four kinds, in
this order:

  FIX    (language, key) -> [(old, new)]: exact edits of one entry line (rendering or gloss); each must apply.
         The pi-1 FIX decisions that recur in pi-2 with a different plain wording, and the pi-2 meaning fixes.
  KEYRX  (language, Pāli pattern on the key, [(regex, repl)]): edits of the renderings of entries whose key matches.
  LOANS  (language, Pāli anchor, regex, repl): the pi-1 loan replacements (pi-1-std-terms/hi/loans.py, mr/loans.py),
         Pāli-anchored as there, plus the same kind of word in pi-2 entries.
  GLOBAL language -> [(regex, repl)]: every rendering (धम्म / कम्म, spelling with conjuncts, ग़लत → मिथ्या).
  SYNC   (language, key) -> [(old, new)]: 2026-12-01, exact edits of the finished entry line that bring the termbase in
         line with the corrected Hindi text (termbase-fix-brief.md), applied to every sense, the carried ones too.

Senses carried over from the approved pi-1 termbase (frozen) are touched only by FIX. Glosses only by FIX.
"""
import re

L = r"ऀ-ॣॱ-ॿ"
W = r"(?<![" + L + r"])"
E = r"(?![" + L + r"])"
NUK = "़"
GALAT = "(?:ग" + NUK + "लत|ग़लत)"   # ग़लत, decomposed or precomposed

# ---------------------------------------------------------------- exact edits of single entries
FIX = {}   # pi-3 exact edits: PI3_FIX at the end of this file

# ---------------------------------------------------------------- renderings of entries whose key matches
KEYRX = [
    # micchā / sammā (pi-1 row 89): the loans ग़लत / सही and the Marathi चुकीचा / योग्य
    ("hi", r"micchatt", [(GALAT + "पन", "मिथ्यात्व"), (GALAT + " दिशा", "मिथ्यात्व")]),
    ("hi", r"sammatt", [("सही दिशा", "सम्यक्त्व")]),
    ("hi", r"^sammā|sammāsaṅkapp|sammāvācā|sammākammant|sammāājīv|sammāvāyām|sammāsati|sammāsamādh|sammādiṭṭh|sammappadhān",
     [(W + "सही" + E, "सम्यक")]),
    ("mr", r"micchatt", [("चुकीच्या अवस्था", "मिथ्यात्वे"), ("चुकीची अवस्था", "मिथ्यात्व"), ("चुकीच्या दिशेने", "मिथ्यात्वात"),
                         ("विपरीतता", "मिथ्यात्व")]),
    ("mr", r"sammatt", [("योग्य दिशेने", "सम्यक्त्वात"), ("योग्यता", "सम्यक्त्व")]),
    ("mr", r"micch|diṭṭhigat|diṭṭhānusay", [("चुकीच्या (?=[" + L + "]+ीपासून)", "मिथ्या "), ("चुकीच्या (?=[" + L + "]+ेने)", "मिथ्या "),
                                (W + "चुकीच(?:ा|ी|े|्या)" + E, "मिथ्या"), ("चुकीचे मत", "मिथ्या दृष्टी")]),
    ("mr", r"^sammā|sammāsaṅkapp|sammāvācā|sammākammant|sammāājīv|sammāvāyām|sammāsati|sammāsamādh|sammādiṭṭh|sammappadhān",
     [(W + "योग्य" + E, "सम्यक")]),
    # pi-1 meaning fixes that recur in pi-2 (pi-1 summary: siyā is modal, saṃkilesika «क्लेशांचा विषय होणारा»)
    ("hi", r" siyā$", [(W + "कभी" + E, "कुछ स्थितियों में")]),
    ("mr", r" siyā$", [(W + "कधी" + E, "काही बाबतींत")]),
    ("mr", r"saṃkilesik", [("क्लेशांकडेही न नेणारा", "क्लेशांचा विषयही न होणारा"),
                           ("क्लेशांकडे न नेणार(ा|ी)", r"क्लेशांचा विषय न होणार\1"), ("क्लेशांकडे नेणार(ा|ी)", r"क्लेशांचा विषय होणार\1")]),
    # the approved pi-1 forms of the same Pāli word where the pi-2 plain has another wording (check_std.py, pi-1 forms)
    ("hi", r"^amanuss", [("अमानवीय प्राणी", "मनुष्येतर")]),                        # pi-1 meaning fix
    ("hi", r"^assutav", [(W + "अशिक्षित" + E, "उपदेश से अनजान")]),               # pi-1 meaning fix
    ("hi", r"^mucch", [(W + "मूर्छा" + E, "मुग्धता")]),                           # pi-1 loan list: not मूर्च्छा (fainting)
    ("hi", r"paccavekkhaṇ", [("पुनः विचार", "प्रत्यवेक्षण")]),                    # pi-1 row 91
    ("mr", r"paccavekkhaṇ", [("आढाव्याचे ज्ञान", "प्रत्यवेक्षणाचे ज्ञान")]),       # pi-1 row 91
    ("hi", r"dukkhapaṭipad", [("दुःखद प्रतिपदा", "कष्टदायक प्रतिपदा")]),          # pi-1 dukkhapaṭipadaṃ (D15a: प्रतिपदा)
    # the honorific title, as pi-1 sammāsambuddhassa (profile honorifics)
    ("hi", r"sammāsambuddh", [("पूर्ण रूप से जागृत बुद्ध", "सम्यक्सम्बुद्ध")]),
    ("mr", r"sammāsambuddh", [("पूर्णपणे जागृत बुद्ध", "सम्यक्सम्बुद्ध")]),
    # agati: ग़लत राह would become «मिथ्या राह» (मिथ्या is micchā's word): अनुचित मार्ग (the pi-1 ayoniso अनुचित)
    # (D25, review #35: गति / गती, not मार्ग, which is magga's and patho's word)
    ("hi", r"[aā]gati", [(GALAT + " राह पर जाना", "अनुचित गति में जाना"), (GALAT + " राह", "अनुचित गति")]),
    ("mr", r"[aā]gati", [("चुकीच्या वाटेने", "अयोग्य गतीने"), ("चुकीच्या वाटे", "अयोग्य गती"), ("चुकीची वाट", "अयोग्य गती")]),
    # Marathi ग्रन्थ with the conjunct (profile spelling) for gantha only: «ग्रंथ» as 'book' (pakaraṇa) stays
    ("mr", r"ganth", [(W + "ग्रंथ", "ग्रन्थ"), (W + "कायग्रंथ", "कायग्रन्थ")]),
    # sañcetanā / cetayitatta (pi-1 row 90)
    ("hi", r"sañcetan", [("इरादा करना", "संचेतना"), (W + "इरादा" + E, "चेतना")]),
    ("mr", r"sañcetan", [("हेतुपूर्वक ठरवणे", "संचेतना")]),
    ("hi", r"sañcetayitatt", [("इरादा कर चुका होना", "चेतनायुक्त होना")]),     # as pi-1 cetayitattaṃ
    ("mr", r"sañcetayitatt", [("ठरवलेली स्थिती", "चेतनायुक्त स्थिती")]),
    # passaddhi (pi-1 row 88)
    ("hi", r"passaddh", [(W + "प्रशांति" + E, "प्रश्रब्धि")]),
    ("mr", r"passaddh", [(W + "प्रशांती" + E, "प्रश्रब्धी")]),
    # kusalatā / kosalla (pi-1 row 92): Hindi कौशल (m)
    ("hi", r"kusalatā|kosall", [(W + "कुशलता" + E, "कौशल")]),
]

# ---------------------------------------------------------------- loans (Pāli-anchored)
LOANS = [
    # pi-1 hi/loans.py, the ones that occur in pi-2
    ("hi", r"vacass", W + "सलाह" + E, "उपदेश"),
    ("hi", r"mucch", W + "मदहोशी" + E, "मुग्धता"),
    ("hi", r"odāt", W + "सफ़ेद" + E, "श्वेत"),
    ("hi", r"muduk", W + "मुलायम" + E, "मृदु"),
    ("hi", r"sādhu|paranimmit|aññataraññatar|majj", W + "चीज़ों" + E, "वस्तुओं"),
    ("hi", r"sādhu|aññataraññatar|adinnādān|majj", W + "चीज़" + E, "वस्तु"),
    ("hi", r"padahati|padahat", "पूरा ज़ोर लगाना", "पूरा बल लगाना"),
    ("hi", r"maccharāy", r"कंजूसी (करना|से भरा होना)", r"मात्सर्य \1"),
    ("hi", r"maccharin", W + "कंजूस" + E, "मात्सर्ययुक्त"),
    ("hi", r"appassut", "कम सुना-सीखा", "अल्पश्रुत"),
    ("hi", r"appassut", "कम सुने-सीखे", "अल्पश्रुत"),
    ("hi", r"bahussut", "बहुत सुना-सीखा", "बहुश्रुत"),
    ("hi", r"davāya", W + "मौज" + E, "क्रीड़ा"),
    ("hi", r"usum", W + "गरमी" + E, "उष्णता"),
    ("hi", r"ussāh", W + "जोश" + E, "उत्साह"),
    ("hi", r"saraṇat|anussar", W + r"याद (न )?(रखना|करने|करना)", r"स्मरण \1\2"),
    ("hi", r"nibbatt", W + "पैदा हुआ", "निष्पन्न हुआ"),
    ("hi", r"nibbatt", W + "पैदा हुए", "निष्पन्न हुए"),
    ("hi", r"lahupariṇām", "जल्दी बदल पाना", "शीघ्र परिवर्तित हो पाना"),
    ("hi", r"vipariṇat", W + "बदल चुका", "परिवर्तित हो चुका"),
    ("hi", r"pu[cñ]c[hi]?[aik]|cāṭukamy", W + "चापलूसी" + E, "चाटुकारिता"),
    ("hi", r"asādu", W + "बेस्वाद" + E, "स्वादहीन"),
    ("hi", r"bheri", W + "नगाड़ा" + E, "भेरी"),
    ("hi", r"bherisadd", "नगाड़े की ध्वनि", "भेरी की ध्वनि"),
    ("hi", r"paccupalakkhaṇ", "हर पहलू को पहचानना", "प्रत्येक पक्ष को पहचानना"),
    ("hi", r"pāsād", W + "महल" + E, "प्रासाद"),
    ("hi", r"madhu", W + "शहद" + E, "मधु"),
    ("hi", r"nigghos", W + "शोर" + E, "कोलाहल"),
    ("hi", r"sineh", W + "नमी" + E, "आर्द्रता"),
    ("hi", r"loṇik", W + "नमकीन" + E, "लवणीय"),
    ("hi", r"sadis", W + "बराबर" + E, "समान"),
    ("hi", r"tīr", W + "किनारा" + E, "तट"),
    ("hi", r"lohit", W + "खून" + E, "रक्त"),
    ("hi", r"^cuti$|cavanat", "गुज़र जाने", "च्युत होने"),
    ("hi", r"^cuti$|cavanat", "गुज़र जाना", "च्युत होना"),
    # pi-2: the same kind of word (khippa as the Marathi pi-1 जलद → शीघ्र; paṭibhāna in the paṭisambhidā row)
    ("hi", r"khipp", W + "तेज़" + E, "शीघ्र"),
    ("hi", r"khipp", W + "जल्दी" + E, "शीघ्र"),
    ("hi", r"paṭibhān", W + "हाज़िरजवाबी" + E, "प्रतिभान"),
    # pi-1 mr/loans.py, the ones that occur in pi-2
    ("mr", r"paṇava", W + "डफ" + E, "ढोलकी"),
    ("mr", r"bheri", W + "नगारा" + E, "भेरी"),
    ("mr", r"sadd(?!h)", W + "आवाजा(?=[" + L + "])", "ध्वनी"),
    ("mr", r"sadd(?!h)", W + "आवाज" + E, "ध्वनी"),
    ("mr", r"nigghos", W + "आवाज" + E, "कोलाहल"),                 # as the Hindi शोर → कोलाहल
    ("mr", r"vacass", W + "सल्ला" + E, "उपदेश"),
    ("mr", r"appassut", "कमी शिकलेला", "अल्पश्रुत"),
    ("mr", r"maccharāy", "कंजुषी करणे", "मात्सर्य करणे"),
    ("mr", r"maccharin", W + "कंजूस" + E, "मात्सर्ययुक्त"),
    ("mr", r"bhavadiṭṭh", "कायम राहते", "टिकून राहतो"),
    ("mr", r"dhur", W + "जबाबदारी" + E, "धुरा"),
    ("mr", r"khipp", W + "जलद" + E, "शीघ्र"),
    ("mr", r"thām", W + "ताकद" + E, "शक्ती"),
    ("mr", r"ussāh", W + "हुरूप" + E, "उत्साह"),
    ("mr", r"anatth", W + "नुकसान" + E, "अहित"),
    ("mr", r"vipariṇat", "बदलून गेलेला", "परिवर्तित झालेला"),
    ("mr", r"sadis", W + "बरोबरीचा" + E, "समान"),
    ("mr", r"davāya", W + "मौज" + E, "क्रीडा"),
    ("mr", r"madāya", W + "मस्ती" + E, "मद"),
    ("mr", r"kamyat", W + "हौस" + E, "कामना"),
    ("mr", r"nisses|avases", "शिल्लक न ठेवता", "शेष न ठेवता"),
    ("mr", r"pucchañjik", W + "लाचारी" + E, "चाटुकारिता"),
    ("mr", r"visūk", W + "कसरत" + E, "विकृती"),
    ("mr", r"mañj[ie]ṭṭh", W + "किरमिजी" + E, "मंजिष्ठ रंगाचे"),
    ("mr", r"byādhi", W + "आजार" + E, "व्याधी"),
    ("mr", r"pavicay|upalakkhaṇ", W + "बारकाईने" + E, "सूक्ष्मपणे"),
    ("mr", r"ārabhat|ārambh", "वीर्य सुरू करणे", "वीर्याचा आरंभ करणे"),
    ("mr", r"ārabhat|ārambh", "वीर्याला सुरू करतो", "वीर्याचा आरंभ करतो"),
]

# ---------------------------------------------------------------- every rendering
_RESPELL = [("स्कंध", "स्कन्ध"), ("आलंबन", "आलम्बन"), ("इंद्रिय", "इन्द्रिय"), ("ेंद्रिय", "ेन्द्रिय"), ("संप्रजन्य", "सम्प्रजन्य"),
            ("संबोध्यंग", "सम्बोध्यंग")]
COMMON = [(a, b) for a, b in _RESPELL] + [
    ("जीवन-इन्द्रिय", "जीवितेन्द्रिय"),
    (W + "धर्म", "धम्म"),                               # profile: धम्म in every sense
    (W + "कर्म(?!ान्त|कांड)", "कम्म"),               # profile: कम्म; not कर्मान्त (sammākammanta, pi-1 re-approval)
    ("(?<=[" + L + "])कर्म(?!ान्त|कांड|चारी)", "कम्म"),   # pi-4: also inside a word (पापकर्म → पापकम्म)
    ("शीलव्रत-उपादान", "शीलव्रतोपादान"),
]
GLOBAL = {
    "hi": COMMON + [(GALAT, "मिथ्या")],
    "mr": COMMON,
}

# ---------------------------------------------------------------- 2026-12-01: after every other rule (the final line)
SYNC = {}   # pi-2's SYNC edits are in the approved pi-2 termbase the carry-over reads; for pi-3 see LESSONS and
            # PI3_SYNC / SYNC_ADD at the end of this file (2026-12-03, the termbase in line with the pi-3 texts)

# ---------------------------------------------------------------- the pi-2 lessons found after its approval (step1-brief.md)
# (language, Pāli pattern on the key, regex, repl): on EVERY sense, the carried ones too; each change is logged
LESSONS = [
    ("hi", r"sur[aā]", W + "शराब" + E, "सुरा"), ("hi", r"bhesajj", W + "दवा" + E, "औषधि"),
    ("hi", r"nibbatt", "पैदा (होना|करना|हुआ|हुए)", r"निष्पन्न \1"), ("hi", r"sahass", W + "हज़ार" + E, "सहस्र"),
    ("hi", r"aṅgaṇ", W + "दाग़" + E, "मल"), ("hi", r"pant", "दूर-दराज़", "दूरस्थ"),
    ("hi", r"paḷās|yugaggāh", W + "बराबरी" + E, "समानता"), ("hi", r".", W + "लायक़" + E, "योग्य"),
    ("hi", r"maccu|maraṇ", W + "मौत" + E, "मरण"), ("hi", r"ādīnav", W + "ख़तरा" + E, "संकट"),
    ("hi", r"paṭibhān", W + "हाज़िरजवाबी" + E, "प्रतिभान"),
    ("mr", r"sadd(?!h)", W + "आवाज" + E, "ध्वनी"), ("mr", r".", W + "सल्ला" + E, "उपदेश"),
    ("mr", r"anatth", W + "नुकसान" + E, "अहित"), ("mr", r"dhur", W + "जबाबदारी" + E, "धुरा"),
    ("mr", r"sur[aā]", W + "दारू" + E, "सुरा"), ("mr", r"aṅgaṇ", W + "डाग" + E, "मल"),
    ("mr", r"khipp", W + "जलदपणे" + E, "शीघ्रपणे"), ("mr", r"pant", W + "बाबतीत" + E, "एकांतातील"),
    ("mr", r"kamm|kiriy|kicc", W + "काम(ा|ात|ाच्या|ासाठी)?" + E, r"कार्य\1"),   # everyday 'work', not kāma
    ("mr", r"\bomān", W + "हीनपणाचा अहंकार" + E, "हीनमान"), ("mr", r"asmimān", "“मी आहे” हा अहंकार", "अस्मिमान"),
]
LESSONS_C = [(lang, re.compile(k), re.compile(a), b) for lang, k, a, b in LESSONS]

# ---------------------------------------------------------------- pi-4 (Puggalapaññatti): loans in the plain, Pāli-anchored
# (profile: no Urdu-Persian or English loans where an established literary word exists; the simile images keep everyday
# native words). Nuqta letters match decomposed or precomposed.
_NQ = {"ज़": "ज\u093C", "ख़": "ख\u093C", "फ़": "फ\u093C", "ग़": "ग\u093C", "क़": "क\u093C"}


def _nq(w):
    for pre, dec in _NQ.items():
        w = w.replace(pre, "(?:" + pre + "|" + dec + ")")
    return w


PI4_LOANS = [
    ("hi", r"^avases", W + "बाकी" + E, "शेष"),
    ("hi", r"^āhāro$", W + "रवैया" + E, "वृत्ति"),
    ("hi", r"pārikkhattiy", W + _nq("चालबाज़ी") + E, "धूर्तता"),
    ("hi", r"^uttānī$", W + _nq("साफ़") + E, "स्पष्ट"),
    ("hi", r"(?:va|ba)co$", W + "सलाह" + E, "उपदेश"),
    ("hi", r"laddhaṃ|khajjak", W + _nq("चीज़") + E, "वस्तु"),
    ("hi", r"bhesajj", W + "दवाइयाँ" + E, "औषधियाँ"),
    ("hi", r"^purisa", W + "आदमी" + E, "पुरुष"),
    ("hi", r"^sakkhi", W + "गवाह" + E, "साक्षी"),
    ("hi", r"parikkhār", _nq("ज़रूरी सामान"), "आवश्यक सामग्री"),
    ("hi", r"^uddhato$", W + "बेचैन" + E, "अशांत"),
    ("hi", r"bhiyyoso", W + _nq("ज़्यादा") + E, "अधिक"),
    ("hi", r"^atta(?:nā)?$|attantapo", W + _nq("खुद") + E, "स्वयं"),
    ("hi", r"^ghosa", W + _nq("आवाज़") + E, "घोष"),
    ("hi", r"^dussāni$", W + _nq("कफ़न") + E, "शव-वस्त्र"),
    ("hi", r"^eḷaka$", W + _nq("दहलीज़") + E, "देहली"),
    ("hi", r"bandhanāgārik", W + "जेलर" + E, "कारागार-रक्षक"),
    ("hi", r"^cor[ao]$", W + "डाकू" + E, "चोर"),
    ("hi", r"^bhūmiyā$|^vatthu$", W + _nq("ज़मीन") + E, "भूमि"),
    ("hi", r"kammakar", W + _nq("मज़दूर") + E, "श्रमिक"),
    ("hi", r"^theto$", W + "भरोसेमंद" + E, "विश्वसनीय"),
    ("hi", r"ukkoṭan", W + "रिश्वत" + E, "घूस"),
    ("hi", r"samārambh", W + "नुकसान" + E, "हानि"),
    ("hi", r"^tulā$", W + _nq("तराज़ू") + E, "तुला"),
    ("hi", r"dubbaly", W + _nq("कमज़ोरी") + E, "दुर्बलता"),
    ("hi", r"^viloketi$", _nq("नज़र डालना"), "देखना"),     # review #16: not दृष्टि (diṭṭhi)
    ("mr", r"^cār[īe]$", W + "गैरवर्तन" + E, "मिथ्याचार"),
    ("mr", r"^appaccay", W + "नाराजी" + E, "असंतोष"),
    ("mr", r"^vedī$", W + "कदर करणारा" + E, "जाण ठेवणारा"),
    ("mr", r"^purisa", W + "माणूस" + E, "पुरुष"),
    ("mr", r"^ghosa", W + "आवाज" + E, "घोष"),
    ("mr", r"^bhūmiyā$|^vatthu$", W + "जमीन" + E, "भूमी"),
    ("mr", r"kammakar", W + "मजूर" + E, "कामगार"),
    ("mr", r"^tulā$", W + "तराजू" + E, "तुला"),
    ("mr", r"^viloketi$", "नजर टाकणे", "पाहणे"),             # review #16
]
LOANS += PI4_LOANS

KEYRX_C = [(lang, re.compile(p), [(re.compile(a), b) for a, b in subs]) for lang, p, subs in KEYRX]
LOANS_C = [(lang, re.compile(p), re.compile(a), b) for lang, p, a, b in LOANS]
GLOBAL_C = {lang: [(re.compile(a), b) for a, b in subs] for lang, subs in GLOBAL.items()}


def apply(lang, key, line, split_senses, join_senses, LINE, log, frozen=frozenset()):
    """one entry line -> corrected line; senses whose index is in frozen keep their rendering"""
    for a, b in FIX.get((lang, key), []):
        assert a in line, (lang, key, a)
        line = line.replace(a, b, 1); log["FIX " + key] += 1
    body = LINE.match(line.rstrip("\n")).group(2)
    senses = []
    k = key.lower()
    for j, (g, h) in enumerate(split_senses(body)):
        if h is not None and j not in frozen:
            for lg, kp, subs in KEYRX_C:
                if lg == lang and kp.search(k):
                    before = h
                    for rx, rep in subs:
                        h = rx.sub(rep, h)
                    if h != before:
                        log["KEYRX " + kp.pattern[:20]] += 1
            for lg, kp, rx, rep in LOANS_C:
                if lg == lang and kp.search(k):
                    h2 = rx.sub(rep, h)
                    if h2 != h:
                        log["LOAN " + rep] += 1
                    h = h2
            for rx, rep in GLOBAL_C[lang]:
                h2 = rx.sub(rep, h)
                if h2 != h:
                    log["GLOBAL " + rep] += 1
                h = h2
        if h is not None:
            for lg, kp, rx, rep in LESSONS_C:
                if lg == lang and kp.search(k):
                    h2 = rx.sub(rep, h)
                    if h2 != h:
                        log["LESSON " + rep] += 1
                    h = h2
        senses.append((g, h))
    line = join_senses(key, senses)
    for a, b in SYNC.get((lang, key), []):     # the termbase in line with the corrected text (exact, each must apply once)
        assert line.count(a) == 1, (lang, key, a)
        line = line.replace(a, b); log["PI4_FIX " + key] += 1
    return line


# ---------------------------------------------------------------- pi-3 exact edits (each must apply once)
PI3_FIX = {
    # the approved pi-1 forms of the same key where the pi-3 plain differs (pi-1 Hindi; the Marathi carried them already)
    ("hi", "nāsaññā"): [(": न संज्ञा-रहित}", ": न संज्ञा का अभाव}")],
    ("hi", "adhipatino"): [(": प्रधानता}", ": प्रधानता वाला}")],
    ("hi", "adhipatīhi"): [(": प्रधानता}", ": प्रधानता वाला}")],
    ("hi", "pītikā"): [(": प्रीति}", ": प्रीति वाला}")],
    ("hi", "pītikehi"): [(": प्रीति}", ": प्रीति वाला}")],
    ("mr", "pītikehi"): [(": प्रीती}", ": प्रीती असलेला}")],     # as pi-1 Sappītikā «प्रीती असलेले»; MR pītikā carried प्रीती
    ("hi", "aññā / aññātāvī"): [("पूर्ण ज्ञान पा चुका व्यक्ति}", "पूर्ण ज्ञान पा चुका}")],   # pi-1 aññātāvī; no added word
    # the homage line: sambuddha as in sammāsambuddhassa «सम्यक्सम्बुद्ध» (pi-1, carried)
    ("hi", "sambuddha"): [(": जागृत बुद्ध}", ": सम्बुद्ध}")],
    ("mr", "sambuddha"): [(": जागृत बुद्ध}", ": सम्बुद्ध}")],
    # D30 in the summary verse (yuttā for sampayuttā)
    ("hi", "yuttā"): [(": जुड़ा}", ": सम्प्रयुक्त}")],
    ("mr", "yuttā"): [(": जोडलेला}", ": सम्प्रयुक्त}")],
    # meaning fix: the positive kehici is 'with / from some' (of the states in that one base and element), not 'partly':
    # «…ekenāyatanena ekāya dhātuyā kehici sampayutt- / vippayutt-» (aṭṭhakathā ^3-62, ^3-87). The entry is for the positive
    # kehici only; na kehici / na kāhici keep «किसी भी … नहीं» / «कोणत्याही … नाही» (the plain text already has them).
    # Marathi has two cases (review-terms.md #1): -शी with सम्प्रयुक्त, -पासून with विप्रयुक्त.
    ("hi", "kehici"): [(": आंशिक रूप से}", ": किन्हीं से}")],
    ("mr", "kehici"): [(": अंशतः}", ": काहींशी / काहींपासून}")],
    # review #5: the sixfold base of nāmarūpapaccayā saḷāyatanaṃ (D26), not bare आयतन
    ("hi", "paccayā āyatanena"): [(": के प्रत्यय से … आयतन}", ": के प्रत्यय से … षडायतन}")],
    ("mr", "paccayā āyatanena"): [(": च्या प्रत्ययाने … आयतन}", ": च्या प्रत्ययाने … षडायतन}")],
    # review #8: pi-1's Marathi nāsaññā (in the frame «न संज्ञा, न संज्ञेचा अभाव»)
    ("mr", "nāsaññā"): [(": संज्ञेचा अभाव नसलेला}", ": संज्ञेचा अभाव}")],
    # agreement the dhamma swap left (घटना f pl. → धम्म m pl.)
    ("mr", "saṃsaṭṭha dhammā"): [(": मिसळलेल्या … धम्म}", ": मिसळलेले … धम्म}")],
    ("mr", "no saṃsaṭṭha dhammā"): [(": मिसळलेल्या … नसलेले धम्म}", ": मिसळलेले … नसलेले धम्म}")],
}
# pi-4: PI3_FIX lives in the carried pi-3 termbase (kept here for reference, not applied)


# ---------------------------------------------------------------- 2026-12-03: the termbase in line with the pi-3 texts
# termbase-sync-brief.md: the user approved ("Yes, apply them") the termbase proposals of hi/report.md (§ "Termbase
# proposals" and § "Termbase proposals: list ready to apply") and mr/report.md (§ "Termbase proposals"). Exact edits of the
# finished entry line (after every other rule, on every sense, the carried ones too); each must apply once (apply() above
# asserts it) and build_std.py asserts that every SYNC key exists. Numbers in the comments: hi/report.md list (H1–H10),
# mr/report.md list (M1–M10).
PI3_SYNC = {}


def _sync(lang, key, old, new):
    PI3_SYNC.setdefault((lang, key), []).append((old, new))


# H1 / M1: the āyatanehi N phrase entries. In every occurrence (466) the number counts the elements (N dhātūhi) that follow
# the bases in the counting formula, so the entry takes the D30 locative as both texts have it: HI «… आयतनों में, N धातुओं
# में», MR «… आयतनांत, N धातूंत» (the MR report's «N आयतनांत» would put the number on the bases). The gloss said 'N sense
# bases', which no occurrence has.
_NUM = [("ekādasahi", "eleven", "ग्यारह", "अकरा"), ("sattarasahi", "seventeen", "सत्रह", "सतरा"),
        ("aṭṭhārasahi", "eighteen", "अठारह", "अठरा"), ("soḷasahi", "sixteen", "सोलह", "सोळा"), ("dasahi", "ten", "दस", "दहा"),
        ("terasahi", "thirteen", "तेरह", "तेरा"), ("dvādasahi", "twelve", "बारह", "बारा"),
        ("pannarasahi", "fifteen", "पंद्रह", "पंधरा")]
for _p, _e, _h, _m in _NUM:
    _g_old = f"{{phrase counting {_e} sense bases (instrumental pl.): "
    _g_new = f"{{the counting formula, the sense bases and then {_e} elements (instrumental pl.): "
    _sync("hi", f"āyatanehi {_p}", f"{_g_old}आयतन और {_h}}}", f"{_g_new}… आयतनों में, {_h} धातुओं में}}")
    _sync("mr", f"āyatanehi {_p}", f"{_g_old}आयतन आणि {_m}}}", f"{_g_new}… आयतनांत, {_m} धातूंत}}")

# H2 / M2: bodhi and aṅgā / aṅgehi (the bojjhaṅga keywords) → बोध्यंग (term-list row 53, brackets.tsv)
_sync("hi", "bodhi", ": जागृति}", ": बोध्यंग}")
_sync("mr", "bodhi", ": जागृती}", ": बोध्यंग}")
for _l in ("hi", "mr"):
    for _k in ("aṅgā", "aṅgehi"):
        _sync(_l, _k, ": अंग}", ": बोध्यंग}")

# H3: the uppannā family as pi-1's text and the Hindi text have it (the Marathi «उत्पन्न झालेला» is the text's form already)
for _k in ("uppannā", "uppannehi"):
    _sync("hi", _k, ": उत्पन्न}", ": उत्पन्न हो चुके}")
for _k in ("Uppannā dhammā", "Uppannehi dhammehi"):
    _sync("hi", _k, ": उत्पन्न धम्म}", ": उत्पन्न हो चुके धम्म}")

# H4: Cittā / cittehi as the Hindi text has it (no cittā: SYNC_ADD)
for _k in ("Cittā", "cittehi"):
    _sync("hi", _k, ": चित्त}", ": चित्त रूपी}")

# H8 / M5: the title of the first book, as the texts give it (^3-5)
_sync("hi", "dhammasaṅgaṇī", ": धम्मों की गणना}", ": धम्मसंगणी (धम्मों की गणना)}")
_sync("mr", "dhammasaṅgaṇī", ": धम्मांची गणना}", ": धम्मसंगणी (धम्मांची गणना)}")

# H10: nāsaññā as the Hindi text has it (pi-2's «न संज्ञा से रहित»; ^3-69 «न संज्ञा वाला, न संज्ञा से रहित भव»)
_sync("hi", "nāsaññā", ": न संज्ञा का अभाव}", ": न संज्ञा से रहित}")

# M3: Marathi kehici, two senses: «काहींशी» with sampayutt-, «काहींपासून» with vippayutt- (the termbase format and the
# parsers take a second sense in the same line: build_std split_senses, check_std, adherence_loose)
_sync("mr", "kehici", '{"with or from some", marking partial association or dissociation: काहींशी / काहींपासून}',
      '{"with some", with sampayutt- (partial association): काहींशी; '
      '"from some", with vippayutt- (partial dissociation): काहींपासून}')

# M4: Marathi cittasaṃsaṭṭhasamuṭṭhānānuparivattino / -vattīhi: pi-1's form (pi-1 std termbase, same key)
for _k in ("cittasaṃsaṭṭhasamuṭṭhānānuparivattino", "cittasaṃsaṭṭhasamuṭṭhānānuparivattīhi"):
    _sync("mr", _k, ": चित्ताशी मिसळलेला आणि चित्तातून उद्भवणारा आणि चित्ताला अनुसरणारा}",
          ": चित्ताशी मिसळलेला, चित्तातून उद्भवलेला व चित्ताला अनुसरणारा}")

# M8 (and the brief for both): paired keys, the forms the texts use: the two terms stand apart in the passage, so «X … Y»
for _l, _and in (("hi", " और "), ("mr", " आणि ")):
    for _k, _a, _b in (("āyatanāni / pādā", "आयतन", "पाद"),
                       ("aññā / aññātāvī", "पूर्ण ज्ञान",
                        "पूर्ण ज्ञान पा चुका" if _l == "hi" else "पूर्ण ज्ञान प्राप्त झालेला"),
                       ("kāma / āyatanehi", "काम", "आयतन"), ("kāma / āyatana", "काम", "आयतन"),
                       ("vitakka / vicārā", "वितर्क", "विचार"), ("vitakka / vicāra", "वितर्क", "विचार"),
                       ("vitakkā / vicārā", "वितर्क", "विचार"), ("vitakka / vicārehi", "वितर्क", "विचार"),
                       ("vitakkehi / vicārehi", "वितर्क", "विचार"), ("vitakka / vicāraṇā", "वितर्क", "विचार")):
        _sync(_l, _k, f": {_a}{_and}{_b}}}", f": {_a} … {_b}}}")

# pi-4: PI3_SYNC lives in the carried pi-3 termbase (kept here for reference, not applied)

# New entries (language, key, gloss, rendering), appended by build_std.py after the last entry, in this order; each key
# must be new in that termbase (case-insensitive, as the parsers read keys). No new footnote (the approved list stays).
PI3_SYNC_ADD = [
    # H4: no cittā, as the Hindi text has it (^3-138)
    ("hi", "no cittā", "not consciousness, the negative of the citta class (nominative pl. title)", "चित्त रूपी न होने वाले धम्म"),
    # H5–H7: titles the Hindi text takes from pi-1
    ("hi", "sappaccayā", "conditioned, having conditions (pl. adjective, title)", "प्रत्ययों पर निर्भर रहने वाले"),
    ("hi", "neva dassanena na bhāvanāya pahātabbahetukā",
     "having no roots to be abandoned by seeing or by development (nominative pl. title)",
     "सत्य-दर्शन से छोड़े जाने वाले हेतुओं से भी रहित और मानसिक अभ्यास से छोड़े जाने वाले हेतुओं से भी रहित"),
    ("hi", "anidassanasappaṭighā", "invisible but impinging (pl. adjective, title)", "दिखाई न देने वाले, पर टकराव वाले"),
    # H9: the forms the Hindi text takes from pi-2
    ("hi", "kammabhava", "kamma-process existence (compound)", "कम्म रूपी भव"),
    ("hi", "upapattibhava", "rebirth-process existence (compound)", "पुनर्जन्म रूपी भव"),
    ("hi", "kāmabhava", "existence in the sensual realm (compound)", "कामलोक में भव"),
    ("hi", "saññābhava", "percipient existence (compound)", "संज्ञा वाला भव"),
    ("hi", "asaññābhava", "non-percipient existence (compound)", "संज्ञा से रहित भव"),
    ("hi", "mahābhavā", "the four great kinds of existence (pl.)", "भव के चार बड़े प्रकार"),
    ("hi", "vipākā dhammā", "resultant states (nominative pl. phrase)", "विपाक धम्म"),
    ("hi", "maggahetuka", "having the path as root (compound)", "मार्ग को हेतु बनाने वाले"),
    # M6 (and Hindi, whose text has the same and lacks the entries; kāmāvacarā is in both termbases already)
    ("hi", "rūpāvacarā", "belonging to the fine-material sphere (pl. adjective)", "रूपावचर"),
    ("hi", "arūpāvacarā", "belonging to the immaterial sphere (pl. adjective)", "अरूपावचर"),
    ("mr", "rūpāvacarā", "belonging to the fine-material sphere (pl. adjective)", "रूपावचर"),
    ("mr", "arūpāvacarā", "belonging to the immaterial sphere (pl. adjective)", "अरूपावचर"),
    # M7: the negated titles as the Marathi text has them (the pahātabbahetukā titles as pi-1's)
    ("mr", "na hetū ahetukā", "not roots and rootless (nominative pl. title)", "स्वतः हेतू नसलेले, हेतू नसलेले"),
    ("mr", "no cittasahabhuno", "not coexisting with consciousness (nominative pl. title)", "चित्तासोबत अस्तित्वात नसणारे"),
    ("mr", "na pītisahagatā", "not accompanied by rapture (nominative pl. title)", "प्रीतीसह नसलेले"),
    ("mr", "na upekkhāsahagatā", "not accompanied by equanimity (nominative pl. title)", "उपेक्षेसह नसलेले"),
    ("mr", "neva dassanena na bhāvanāya pahātabbahetukā",
     "having no roots to be abandoned by seeing or by development (nominative pl. title)",
     "सत्याच्या दर्शनाने सोडल्या जाणाऱ्या हेतूंपासूनही रहित आणि मानसिक साधनेने सोडल्या जाणाऱ्या हेतूंपासूनही रहित असलेले"),
    ("mr", "na dassanena pahātabbahetukā", "not having roots to be abandoned by seeing (nominative pl. title)",
     "सत्याच्या दर्शनाने सोडले जाणारे हेतू नसलेले"),
    ("mr", "na bhāvanāya pahātabbahetukā", "not having roots to be abandoned by development (nominative pl. title)",
     "मानसिक साधनेने सोडले जाणारे हेतू नसलेले"),
]

SYNC_ADD = []   # pi-4: no added entries


# ---------------------------------------------------------------- pi-4 fix1 (review-terms.md, 2026-12-03): exact edits of the
# finished entry line, after every other rule (the SYNC stage of apply(); each must apply once, and build_std.py asserts
# that the key exists). Only what the rules cannot express: a sense split and a gloss that contradicts the aṭṭhakathā.
PI4_FIX = {
    # review #2 (major): caritena covers kāya-/vacī-/mano-duccaritena (3) and -sucaritena (3); the approved pi-2 forms
    # duccaritena दुराचरण, sucaritena सदाचरण (both languages)
    ("hi", "caritena"): [("{behaviour (instrumental): दुराचरण}",
                          "{misconduct, in kāya-, vacī-, manoduccaritena (instrumental): दुराचरण; "
                          "good conduct, in kāya-, vacī-, manosucaritena (instrumental): सदाचरण}")],
    ("mr", "caritena"): [("{behaviour (instrumental): आचरण}",
                          "{misconduct, in kāya-, vacī-, manoduccaritena (instrumental): दुराचरण; "
                          "good conduct, in kāya-, vacī-, manosucaritena (instrumental): सदाचरण}")],
    # review #11: kāyena in «aṭṭha vimokkhe kāyena phusitvā» is the nāmakāya (aṭṭhakathā ^4-19), not the physical body
    ("hi", "kāyena"): [("{by one's own physical person (instrumental): काय}",
                        "{with the body, in kāyena phusitvā, the mental body (nāmakāya) born with the deliverance (instrumental): काय}")],
    ("mr", "kāyena"): [("{by one's own physical person (instrumental): काय}",
                        "{with the body, in kāyena phusitvā, the mental body (nāmakāya) born with the deliverance (instrumental): काय}")],
}
SYNC.update(PI4_FIX)
