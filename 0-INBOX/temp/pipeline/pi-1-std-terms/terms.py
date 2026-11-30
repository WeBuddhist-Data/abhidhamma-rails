"""The one standard-term list for the pi-1 Hindi and Marathi (step 1 draft, corrected 2026-11-30 after review-terms.md
and the audience profile AI_translation/audience_profile/tipitaka-practitioner.md).

One row per Pāli technical term that the plain version paraphrases (plus a few that keep their word). Fields:
  p   Pāli term(s)                      hp / mp  current plain Hindi / Marathi
  hs / ms  standard Hindi / Marathi     gh / gm  gender change (old→new) or ''
  fn  original footnote class: 'M' misleading everyday sense, 'N' no meaning to a first-timer, '' none
  fh / fm  footnote text (corrected after the review; kept for the record also where the footnote is dropped)
  fk  footnote kept for the practitioner readers: 'hm' both, 'h' Hindi only, 'm' Marathi only, '' dropped / none
  fr  why the footnote is kept, or why it is dropped
  pc  Pāli stem for the first-use bracket (Roman, converted to Chaṭṭha Saṅgāyana Devanāgarī by translit.py);
      None = no bracket (same form, or the profile gives none)
  eh / em  forms counted as evidence (Hindi books / Marathi books)
  note     anything a reviewer or step 2/3 needs
Read by build_std.py and make_term_list.py; nothing here is quoted from the copyrighted references.
"""

R = []

# reasons for dropping a footnote (profile: the readers know the standard Buddhist terms)
KNOWN = "known to these readers (standard Buddhist term)"
BRK = "known in its Pāli form; the first-use bracket links the Sanskrit form to it"
PALI = "the Pāli form धम्म carries no 'religion' sense"


def row(p, hp, mp, hs, ms, gh="", gm="", fn="", fh="", fm="", eh=None, em=None, note="", pc=None, fk="", fr=""):
    R.append(dict(p=p, hp=hp, mp=mp, hs=hs, ms=ms, gh=gh, gm=gm, fn=fn, fh=fh, fm=fm, fk=fk, fr=fr, pc=pc,
                  eh=eh if eh is not None else [hs], em=em if em is not None else [ms], note=note))


# --- A. the ethical triad and dhamma
row("kusala", "हितकर", "हितकारक", "कुशल", "कुशल", fn="M", pc="kusala",
    fh="यहाँ “कुशल” का अर्थ निपुण नहीं, बल्कि नैतिक रूप से हितकर है, जो अच्छा फल देता है।",
    fm="येथे “कुशल” म्हणजे निपुण नव्हे, तर नैतिकदृष्ट्या हितकारक, म्हणजे चांगले फळ देणारे.", fr=KNOWN + " (profile)")
row("akusala", "हानिकर", "हानिकारक", "अकुशल", "अकुशल", fn="M", pc="akusala",
    fh="यहाँ “अकुशल” का अर्थ अनाड़ी नहीं, बल्कि नैतिक रूप से हानिकर है, जो बुरा फल देता है।",
    fm="येथे “अकुशल” म्हणजे अनाडी नव्हे, तर नैतिकदृष्ट्या हानिकारक, म्हणजे वाईट फळ देणारे.", fr=KNOWN)
row("abyākata", "नैतिक रूप से अनिर्धारित", "नैतिकदृष्ट्या अनिर्धारित", "अव्याकृत", "अव्याकृत", fn="N", pc="abyākata",
    fh="यहाँ “अव्याकृत” का अर्थ अप्रकट नहीं, बल्कि वह है जो न कुशल है, न अकुशल।",
    fm="येथे “अव्याकृत” म्हणजे अप्रकट नव्हे, तर जे कुशलही नाही आणि अकुशलही नाही ते.", fk="hm",
    fr="अव्याकृत also has the Vedāntic sense 'the unmanifest', a Brahmanical sense the profile excludes")
row("dhamma (phenomena; also the mind-object, the Teaching, the title)", "परिघटना (मन का विषय; शिक्षा)",
    "घटना (मनाचे विषय; शिकवण)", "धम्म", "धम्म", gh="f→m", gm="f→m", fn="M",
    fh="यहाँ “धम्म” का अर्थ मज़हब नहीं, बल्कि अस्तित्व की कोई भी इकाई है, चाहे भौतिक हो या अभौतिक।",
    fm="येथे “धम्म” म्हणजे धार्मिक संप्रदाय नव्हे, तर अस्तित्वाचे कोणतेही भौतिक किंवा अभौतिक एकक.", fr=PALI,
    eh=["धम्म", "धर्म"], em=["धम्म", "धर्म"],
    note="Profile: धम्म in every sense. The mind-object (dhammāyatana «धम्मों का आयतन», dhammadhātu «धम्मों की धातु», "
         "dhammārammaṇa «धम्म-आलम्बन वाला»), the Teaching (dhammassa, dhamme, ito, sahadhammika: धम्म) and the title "
         "(Dhammasaṅgaṇī «धम्मों की गणना» / «धम्मांची गणना») follow. No clash: the Pāli itself uses one word. Not dhamma: "
         "diṭṭhadhamma «इसी जीवन», adhamma «अनैतिक», vipākadhamma «विपाक उत्पन्न करने वाला».")

# --- B. mind
row("citta", "मन", "मन", "चित्त", "चित्त",
    note="Merged in the plain with mano: split by the Pāli. cetaso (genitive of ceto = citta) is चित्त (review #33); "
         "cetosamphassaja keeps मन.")
row("mano (and mana- in compounds)", "मन (bare mano in the citta list: मानस)", "मन (bare mano in the citta list: अंतःकरण)",
    "मन", "मन", note="Only the bare mano of the synonym lists changes (मानस / अंतःकरण → मन).")
row("mānasa", "मानसिक क्रिया", "मानस", "मानस", "मानस", gh="f→m", eh=["मानस"], em=["मानस"])
row("cetasika", "मन का सहचर", "मनाचे सहचर असलेला", "चेतसिक", "चेतसिक", fn="N",
    fh="चित्त के साथ उत्पन्न होने वाली कोई मानसिक अवस्था या गुण।",
    fm="चित्तासोबत उत्पन्न होणारी एखादी मानसिक अवस्था किंवा गुण.", fr=KNOWN + " (the Hindi Abhidhamma manuals)",
    eh=["चेतसिक", "चैतसिक"], em=["चेतसिक", "चैतसिक"])
row("ekaggatā (cittassekaggatā)", "मन की एकाग्रता", "मनाची एकाग्रता", "चित्त की एकाग्रता", "चित्ताची एकाग्रता", pc="ekaggatā",
    eh=["एकाग्रता"], em=["एकाग्रता"], note="Merged in the plain with samādhi (both एकाग्रता): keep एकाग्रता for ekaggatā only. "
                                        "Bracket on एकाग्रता (profile).")

# --- C. the aggregates
row("khandha", "समूह", "समूह", "स्कन्ध", "स्कन्ध", fn="N", pc="khandha",
    fh="स्कन्ध का अर्थ है समूह; पाँच स्कन्ध हैं: रूप, वेदना, संज्ञा, संस्कार और विज्ञान।",
    fm="स्कन्ध म्हणजे समूह; पाच स्कन्ध आहेत: रूप, वेदना, संज्ञा, संस्कार आणि विज्ञान.", fr=KNOWN + " (profile)",
    eh=["स्कन्ध", "स्कंध"], em=["स्कन्ध", "स्कंध"], note="Not khandharasa (a plant's stem). Marathi respelt स्कंध → स्कन्ध (profile).")
row("rūpa (matter)", "भौतिक रूप", "भौतिक रूप", "रूप", "रूप", fn="M",
    fh="यहाँ “रूप” का अर्थ सुंदरता या आकार नहीं, बल्कि भौतिक पदार्थ है।",
    fm="येथे “रूप” म्हणजे सौंदर्य किंवा आकार नव्हे, तर भौतिक पदार्थ.", fr=KNOWN,
    note="rūpa as the visible object keeps «दृश्य रूप» (D10).")
row("vedanā", "अनुभूति", "अनुभूती", "वेदना", "वेदना", fn="M",
    fh="यहाँ “वेदना” का अर्थ केवल पीड़ा नहीं, बल्कि हर अनुभव का सुखद, दुःखद या न सुखद न दुःखद होना है।",
    fm="येथे “वेदना” म्हणजे केवळ दुखणे नव्हे, तर प्रत्येक अनुभवाचे सुखद, दुःखद किंवा तटस्थ असणे.", fr=KNOWN + " (profile)")
row("saññā", "पहचान", "ओळख", "संज्ञा", "संज्ञा", fn="M", pc="saññā",
    fh="यहाँ “संज्ञा” का अर्थ व्याकरण की संज्ञा नहीं, बल्कि पहचानना है, जैसे किसी रंग को नीला पहचानना।",
    fm="येथे “संज्ञा” म्हणजे नाव किंवा खूण नव्हे, तर ओळखणे, जसे एखाद्या रंगाला निळा म्हणून ओळखणे.", fr=KNOWN + " (profile)",
    note="The verbs of the synonym list (sañjānanā «पहचानना», saññitatta) stay plain.")
row("saṅkhāra", "मानसिक रचनाएँ", "मानसिक रचना", "संस्कार", "संस्कार", gh="f→m", gm="f→m", fn="M", pc="saṅkhāra",
    fh="यहाँ “संस्कार” का अर्थ रीति-रिवाज या परवरिश नहीं, बल्कि मन की रचनाएँ हैं, जैसे चेतना।",
    fm="येथे “संस्कार” म्हणजे धार्मिक विधी किंवा संगोपन नव्हे, तर मनाच्या रचना, जसे चेतना.", fr=KNOWN + " (profile)",
    note="Not sasaṅkhārena «प्रेरणा / प्रयास» (exertion), not saṅkhata (D5, open).")
row("viññāṇa", "विज्ञान", "चेतना", "विज्ञान", "विज्ञान", gm="f→n", fn="M", pc="viññāṇa",
    fh="यहाँ “विज्ञान” का अर्थ साइंस नहीं, बल्कि किसी विषय को जानना है, जैसे आँख से देखना या कान से सुनना।",
    fm="येथे “विज्ञान” म्हणजे शास्त्र नव्हे, तर एखाद्या विषयाला जाणणे, जसे डोळ्याने पाहणे किंवा कानाने ऐकणे.",
    fr=KNOWN + " (profile)",
    note="Hindi: unchanged (fixed 2026-11-27, «X से होने वाला विज्ञान»). Marathi: MEANING FIX, चेतना is cetanā; "
         "«डोळ्याची चेतना» → «डोळ्याद्वारे होणारे विज्ञान», parallel to the Hindi (D11).")

# --- D. contact, factors, faculties
row("phassa", "संपर्क", "संपर्क", "स्पर्श", "स्पर्श", fn="M", pc="phassa",
    fh="यहाँ “स्पर्श” का अर्थ हाथ से छूना नहीं, बल्कि मन का विषय को छूना, यानी इन्द्रिय, विषय और विज्ञान का मिलना है।",
    fm="येथे “स्पर्श” म्हणजे हाताने स्पर्श करणे नव्हे, तर मनाने विषयाला स्पर्श करणे, म्हणजे इन्द्रिय, विषय आणि विज्ञान यांची भेट.",
    fr=BRK + " (phassa, as in paṭiccasamuppāda)", note="Takes the plain word of phoṭṭhabba: swap phoṭṭhabba first (D4).")
row("phoṭṭhabba", "स्पर्श", "स्पर्श", "स्प्रष्टव्य", "स्प्रष्टव्य", fn="N", pc="phoṭṭhabba",
    fh="शरीर से जाना जाने वाला विषय, जैसे कड़ापन, गर्मी या ठंड।",
    fm="शरीराला जाणवणारा विषय, जसे कठीणपणा, उष्णता किंवा थंडी.", fr=BRK)
row("cetanā", "इरादा", "इरादा", "चेतना", "चेतना", gh="m→f", gm="m→f", fn="M",
    fh="यहाँ “चेतना” का अर्थ होश नहीं, बल्कि वह संकल्प है जो कम्म को प्रेरित करता है।",
    fm="येथे “चेतना” म्हणजे शुद्धी किंवा जाणीव नव्हे, तर कम्माला प्रेरणा देणारा संकल्प.", fr=KNOWN,
    note="Word stock (profile): the verbal nouns lose the loan इरादा too: sañcetanā संचेतना, cetayitatta «चेतनायुक्त होना» / "
         "«चेतनायुक्त स्थिती» (see the sañcetanā row).")
row("vitakka", "आरंभिक विचार", "आरंभिक विचार", "वितर्क", "वितर्क", fn="M", pc="vitakka",
    fh="यहाँ “वितर्क” का अर्थ बहस नहीं, बल्कि मन को विषय पर लगाना है।",
    fm="येथे “वितर्क” म्हणजे वादविवाद नव्हे, तर मनाला विषयावर लावणे.", fr=KNOWN + " (the jhāna factors)")
row("vicāra", "सतत विचार", "सततचा विचार", "विचार", "विचार", fn="M",
    fh="यहाँ “विचार” का अर्थ राय नहीं, बल्कि मन का विषय पर टिके रहकर उसे परखते रहना है।",
    fm="येथे “विचार” म्हणजे मत नव्हे, तर मनाने विषयावर टिकून त्याला सतत तपासत राहणे.", fr=KNOWN + " (the jhāna factors)")
row("pīti", "उल्लास", "उल्हास", "प्रीति", "प्रीती", gh="m→f", gm="m→f", fn="M", pc="pīti",
    fh="यहाँ “प्रीति” का अर्थ प्रेम नहीं, बल्कि मन का उल्लास और ताज़गी है।",
    fm="येथे “प्रीती” म्हणजे प्रेम नव्हे, तर मनाचा उल्हास आणि टवटवी.", fr=BRK, eh=["प्रीति"], em=["प्रीति", "प्रीती"])
row("upekkhā", "समभाव", "समभाव", "उपेक्षा", "उपेक्षा", gh="m→f", gm="m→f", fn="M", pc="upekkhā",
    fh="यहाँ “उपेक्षा” का अर्थ अनदेखी नहीं, बल्कि न सुखद न दुःखद वेदना या मन का संतुलन है।",
    fm="येथे “उपेक्षा” म्हणजे दुर्लक्ष नव्हे, तर सुखद किंवा दुःखद नसलेली वेदना किंवा मनाचा समतोल.", fr=KNOWN + " (brahmavihāra, bojjhaṅga)")
row("samādhi", "एकाग्रता", "एकाग्रता", "समाधि", "समाधी", fn="M",
    fh="यहाँ “समाधि” का अर्थ संत की समाधि या बेहोशी नहीं, बल्कि मन का एक विषय पर स्थिर होना है।",
    fm="येथे “समाधी” म्हणजे संतांची समाधी किंवा बेशुद्धी नव्हे, तर मन एका विषयावर स्थिर होणे.", fr=KNOWN + " (profile)",
    eh=["समाधि"], em=["समाधि", "समाधी"], note="Keep apart from ekaggatā (एकाग्रता).")
row("sati", "सजगता", "सजगता", "स्मृति", "स्मृती", fn="M", pc="sati",
    fh="यहाँ “स्मृति” का अर्थ केवल याददाश्त नहीं, बल्कि सजगता, यानी बात को मन में बनाए रखना और भूलने न देना है।",
    fm="येथे “स्मृती” म्हणजे केवळ आठवण नव्हे, तर सजगता, म्हणजे गोष्ट मनात धरून ठेवणे आणि विसरू न देणे.",
    fr=KNOWN + " (सम्यक स्मृति, the path factor)", eh=["स्मृति"], em=["स्मृति", "स्मृती"], note="The adjective sato «सजग» stays.")
row("vīriya", "उत्साह", "उत्साह", "वीर्य", "वीर्य", gm="m→n", fn="M", pc="vīriya",
    fh="यहाँ “वीर्य” का अर्थ है उत्साह, यानी किसी काम में लगे रहने का प्रयास और शक्ति।",
    fm="येथे “वीर्य” म्हणजे उत्साह, म्हणजे एखाद्या कामात टिकून राहण्याचा प्रयत्न आणि शक्ती.", fr=KNOWN + " (pāramī, bojjhaṅga)")
row("indriya (the 22 faculties)", "क्षमता", "क्षमता", "इन्द्रिय", "इन्द्रिय", gm="f→n", fn="M",
    fh="यहाँ “इन्द्रिय” का अर्थ केवल आँख-कान जैसी ज्ञानेन्द्रिय नहीं, बल्कि वह शक्ति है जो अपने क्षेत्र में प्रमुख होती है।",
    fm="येथे “इन्द्रिय” म्हणजे केवळ डोळे-कान अशी ज्ञानेन्द्रिये नव्हेत, तर आपल्या क्षेत्रात प्रमुख असणारी शक्ती.",
    fr=KNOWN + " (the five faculties)", eh=["इन्द्रिय", "इंद्रिय"], em=["इन्द्रिय", "इंद्रिय"],
    note="Spelt इन्द्रिय in both languages and in every word (also इन्द्रिय-सुख, ज्ञानेन्द्रिय): profile.")
row("X-indriya compounds (saddhindriya …); jīvitindriya", "श्रद्धा की क्षमता …; जीवन-शक्ति की क्षमता",
    "श्रद्धेची क्षमता …; जीवनशक्तीची क्षमता", "श्रद्धा-इन्द्रिय …; जीवितेन्द्रिय", "श्रद्धा-इन्द्रिय …; जीवितेन्द्रिय", gm="f→n",
    pc="jīvitindriya", eh=["श्रद्धेन्द्रिय", "जीवितेन्द्रिय", "चक्षुरिन्द्रिय"], em=["इन्द्रिय"],
    note="Hyphenated (D6); jīvitindriya is the one sandhi compound, जीवितेन्द्रिय (review #23). Bracket only for "
         "जीवितेन्द्रिय (जीवितिन्द्रिय); the hyphenated ones are transparent. Multi-word X keeps the genitive.")
row("manasikāra", "मनोयोग", "मनोयोग", "मनस्कार", "मनस्कार", fn="N", pc="manasikāra",
    fh="मन को विषय की ओर मोड़ना।", fm="मनाला विषयाकडे वळवणे.", fr=BRK + " (yoniso manasikāra)",
    eh=["मनस्कार", "मनसिकार"], em=["मनस्कार", "मनसिकार"])
row("sampajañña", "स्पष्ट समझ", "स्पष्ट जाणीव", "सम्प्रजन्य", "सम्प्रजन्य", gh="f→m", gm="f→n", fn="N", pc="sampajañña",
    fh="स्पष्ट समझ, यानी प्रज्ञा।", fm="स्पष्ट जाण, म्हणजे प्रज्ञा.", fr=BRK,
    eh=["सम्प्रजन्य", "संप्रजन्य"], em=["सम्प्रजन्य", "संप्रजन्य"], note="Respelt संप्रजन्य → सम्प्रजन्य (profile).")
row("hiri", "लज्जा", "लज्जा", "लज्जा", "लज्जा", fn="M", pc="hiri",
    fh="यहाँ “लज्जा” का अर्थ शर्मीलापन नहीं, बल्कि बुरे काम पर भीतर की नैतिक लाज है।",
    fm="येथे “लज्जा” म्हणजे लाजाळूपणा नव्हे, तर वाईट कृत्याबद्दल मनातली नैतिक लाज.", fr=BRK + " (hiri-ottappa)",
    eh=["लज्जा", "ह्री", "हिरी", "हिरि"], em=["लज्जा"], note="Word unchanged (D3).")
row("ottappa", "बुराई का डर", "वाईट कृत्याची भीती", "अपत्राप्य", "अपत्राप्य", gm="f→n", fn="N", pc="ottappa",
    fh="बुरे काम के परिणाम का डर, जो बुराई से रोकता है।", fm="वाईट कृत्याच्या परिणामांची भीती, जी वाईटापासून रोखते.",
    fr=BRK + " (hiri-ottappa)", eh=["अपत्राप्य", "अपत्रपा", "ओत्तप्प"], em=["अपत्राप्य"],
    note="D3 re-decided on the review's recount (#9): अपत्राप्य, which pairs with अनपत्राप्य. Hindi gender unchanged (m). "
         "The verbs ottappati, ottappitabba («डरना») stay plain.")
row("ahirika", "निर्लज्जता", "निर्लज्जपणा", "निर्लज्जता", "निर्लज्जपणा", pc="ahirika",
    eh=["निर्लज्ज", "अहिरिक", "आह्रीक्य"], em=["निर्लज्ज"], note="Unchanged (D3).")
row("anottappa", "बुराई से न डरने की वृत्ति", "वाईट कृत्याची भीती नसण्याची वृत्ती", "अनपत्राप्य", "अनपत्राप्य",
    gh="f→m", gm="f→n", fn="N", pc="anottappa", fh="बुरे काम से न डरना।", fm="वाईट कृत्याची भीती नसणे.", fr=BRK,
    eh=["अनपत्राप्य", "अनोत्तप्प"], em=["अनपत्राप्य"])
row("alobha / adosa / amoha", "लोभ / द्वेष / मोह का अभाव", "लोभाचा / द्वेषाचा / मोहाचा अभाव", "अलोभ / अद्वेष / अमोह",
    "अलोभ / अद्वेष / अमोह", pc="adosa", eh=["अलोभ", "अद्वेष", "अमोह"], em=["अलोभ", "अद्वेष", "अमोह"],
    note="Bracket only for अद्वेष (अदोस).")
row("moha", "मोह", "मोह", "मोह", "मोह", fn="M",
    fh="यहाँ “मोह” का अर्थ लगाव नहीं, बल्कि मूढ़ता है, यानी सच्चाई को न देख पाना।",
    fm="येथे “मोह” म्हणजे ओढ नव्हे, तर मूढता, म्हणजे सत्य न दिसणे.", fr=KNOWN + " (lobha, dosa, moha)", note="Word unchanged.")
row("abhijjhā / anabhijjhā", "लालच / लालच का अभाव", "हव्यास / हव्यासाचा अभाव", "अभिध्या / अनभिध्या", "अभिध्या / अनभिध्या",
    gh="m→f", gm="m→f", fn="N", pc="abhijjhā",
    fh="अभिध्या: दूसरों की चीज़ें पाने का लालच। अनभिध्या: दूसरों की चीज़ें पाने के लालच का अभाव।",
    fm="अभिध्या: इतरांच्या वस्तू मिळवण्याचा हव्यास. अनभिध्या: इतरांच्या वस्तू मिळवण्याच्या हव्यासाचा अभाव.",
    fr=BRK + " (abhijjhā-domanassa)", eh=["अभिध्या", "अनभिध्या"], em=["अभिध्या"],
    note="Bracket अभिध्या (अभिज्झा), अनभिध्या (अनभिज्झा). Before the akusala chapter pi-1 has only anabhijjhā (review #4).")
row("byāpāda / abyāpāda", "दुर्भावना / दुर्भावना का अभाव", "दुर्भावना / दुर्भावनेचा अभाव", "व्यापाद / अव्यापाद",
    "व्यापाद / अव्यापाद", gh="f→m", gm="f→m", fn="N", pc="byāpāda",
    fh="व्यापाद: दूसरों का बुरा चाहना। अव्यापाद: दूसरों का बुरा न चाहना।",
    fm="व्यापाद: इतरांचे वाईट चिंतणे. अव्यापाद: इतरांचे वाईट न चिंतणे.", fr=BRK + " (the hindrances)",
    eh=["व्यापाद", "अव्यापाद"], em=["व्यापाद"], note="Bracket व्यापाद (ब्यापाद), अव्यापाद (अब्यापाद).")
row("muditā", "दूसरों के सुख पर प्रसन्नता", "इतरांच्या सुखातील आनंद", "मुदिता", "मुदिता", gm="m→f", fn="N",
    fh="दूसरों के सुख पर प्रसन्न होना।", fm="इतरांच्या सुखाने आनंदित होणे.", fr=KNOWN + " (brahmavihāra)")
row("samatha", "शांति", "शांती", "शमथ", "शमथ", gh="f→m", gm="f→m", fn="N", pc="samatha",
    fh="मन की शांति और स्थिरता।", fm="मनाची शांती आणि स्थिरता.", fr=BRK + " (samatha-vipassanā)",
    eh=["शमथ", "समथ"], em=["शमथ", "समथ"])
row("vipassanā", "अंतर्दृष्टि", "अंतर्दृष्टी", "विपश्यना", "विपश्यना", pc="vipassanā",
    eh=["विपश्यना", "विपस्सना"], em=["विपश्यना"])

# --- E. kinds of mind, object, planes
row("vipāka", "कर्म के फल रूपी / कर्म-फल", "परिणामरूप", "विपाक", "विपाक", fn="N",
    fh="पहले किए गए कम्म का फल।", fm="पूर्वी केलेल्या कम्माचे फळ.", fr=KNOWN + " (profile)",
    note="kammavipāka कम्म-विपाक. Marathi Kusalavipāka «कुशल कर्माच्या विपाक» (ungrammatical) → «कुशल विपाक», as the Hindi.")
row("kiriya", "केवल क्रिया रूपी", "क्रियात्मक", "क्रिया", "क्रिया", fn="N", pc="kiriyā",
    fh="यहाँ “क्रिया” का अर्थ है वह चित्त जो केवल कार्य करता है: न वह कम्म है, न किसी कम्म का विपाक।",
    fm="येथे “क्रिया” म्हणजे केवळ कार्य करणारे चित्त: ते कम्मही नाही आणि कम्माचा विपाकही नाही.", fk="hm",
    fr="a technical term of the Abhidhamma method, and the everyday 'action' sense misleads",
    note="Not sacchikiriyā, akiriyā, -kiriyatā (doing).")
row("ārammaṇa", "विषय", "विषय", "आलम्बन", "आलम्बन", gm="m→n", fn="N", pc="ārammaṇa",
    fh="वह विषय जिसे चित्त पकड़ता या जानता है।", fm="चित्त ज्या विषयाला धरते किंवा जाणते तो विषय.",
    fr=BRK + " (profile; the manuals)", eh=["आलम्बन", "आलंबन", "आरम्मण"], em=["आलम्बन", "आलंबन", "आरम्मण"],
    note="Only where the Pāli has ārammaṇa / ārabbha. «X का विषय बनने वाला» (-niya) and «के विषय में» stay. Marathi "
         "respelt आलंबन → आलम्बन (profile).")
row("kāmāvacara", "इंद्रिय-सुखों के लोक से संबंधित", "इंद्रियसुखांच्या लोकाशी संबंधित", "कामावचर", "कामावचर", fn="N",
    fh="इन्द्रिय-सुखों के लोक से संबंधित।", fm="इन्द्रियसुखांच्या लोकाशी संबंधित.", fr=KNOWN + " (profile; the manuals)")
row("rūpāvacara", "सूक्ष्म भौतिक लोक से संबंधित", "सूक्ष्म भौतिक लोकाशी संबंधित", "रूपावचर", "रूपावचर", fn="N",
    fh="सूक्ष्म भौतिक लोक से संबंधित।", fm="सूक्ष्म भौतिक लोकाशी संबंधित.", fr=KNOWN + " (the manuals)")
row("arūpāvacara", "अभौतिक लोक से संबंधित", "अभौतिक लोकाशी संबंधित", "अरूपावचर", "अरूपावचर", fn="N",
    fh="अभौतिक लोक से संबंधित।", fm="अभौतिक लोकाशी संबंधित.", fr=KNOWN + " (the manuals)")
row("lokiya", "लौकिक", "या जगाशी संबंधित", "लौकिक", "लौकिक", pc="lokiya", fk="m",
    fh="", fm="येथे “लौकिक” म्हणजे कीर्ती नव्हे, तर या जगाशी, म्हणजे संसाराशी संबंधित.",
    fr="in Marathi लौकिक also means 'reputation' (review #27); Hindi has no such sense",
    note="Hindi unchanged.")
row("lokuttara", "लोकोत्तर", "जगाच्या पलीकडील", "लोकोत्तर", "लोकोत्तर", fn="M", pc="lokuttara",
    fh="यहाँ “लोकोत्तर” का अर्थ असाधारण नहीं, बल्कि संसार से परे है, यानी निर्वाण, और उस तक ले जाने वाले मार्ग और फल।",
    fm="येथे “लोकोत्तर” म्हणजे असामान्य नव्हे, तर जगाच्या पलीकडील, म्हणजे निर्वाण आणि त्याकडे नेणारे मार्ग व फळ.",
    fr=KNOWN, note="Hindi word unchanged.")
row("jhāna", "ध्यान", "ध्यान", "ध्यान", "ध्यान", fn="M", pc="jhāna",
    fh="यहाँ “ध्यान” का अर्थ केवल ध्यान देना नहीं, बल्कि मन को विषय में गहराई से लगाने वाले गुणों का समूह है, जैसे वितर्क और विचार।",
    fm="येथे “ध्यान” म्हणजे केवळ लक्ष देणे नव्हे, तर मनाला विषयात खोलवर लावणाऱ्या गुणांचा समूह, जसे वितर्क आणि विचार.",
    fr=KNOWN, note="Word unchanged.")
row("kasiṇa", "ध्यान-मंडल", "ध्यान-साधनावर आधारित", "कसिण", "कसिण", fn="N",
    fh="ध्यान के आधार के रूप में ली गई कोई वस्तु, जैसे मिट्टी का गोल मंडल।",
    fm="ध्यानासाठी आधार म्हणून घेतलेली वस्तू, जसे मातीचे वर्तुळ.", fr=KNOWN + " (the Pāli form itself)",
    eh=["कसिण", "कृत्स्न"], em=["कसिण"], note="Marathi: MEANING FIX (the plain says «based on meditation practice»).")
row("bhava", "अस्तित्व", "अस्तित्व", "भव", "भव", gm="n→m", fn="N",
    fh="अस्तित्व, यानी किसी लोक में होना या जन्म लेना।", fm="अस्तित्व, म्हणजे एखाद्या लोकात असणे किंवा जन्म घेणे.", fr=KNOWN,
    note="Marathi agreement fixed in bhavadiṭṭhi / vibhavadiṭṭhi (भव m: राहतो, होतो).")

# --- F. the clusters
row("hetu", "मूल", "मूळ / मुळे", "हेतु", "हेतू", gm="n→m", fn="M",
    fh="यहाँ “हेतु” का अर्थ उद्देश्य नहीं, बल्कि चित्त का मूल है: लोभ, द्वेष, मोह या उनका अभाव।",
    fm="येथे “हेतू” म्हणजे उद्देश नव्हे, तर चित्ताचे मूळ: लोभ, द्वेष, मोह किंवा त्यांचा अभाव.", fk="hm",
    fr="the Abhidhamma sense 'root' is not the everyday 'reason, motive', and the readers know hetu mostly as 'cause'",
    eh=["हेतु"], em=["हेतु", "हेतू"], note="Merged in the plain with mūla: mūla keeps मूल / मूळ.")
row("āsava", "मन के मैल", "मनाचा मळ", "आस्रव", "आस्रव", fn="N", pc="āsava",
    fh="मन में रिसने वाले मैल, जो मन को दूषित करते हैं।", fm="मनात झिरपणारे मळ, जे मनाला दूषित करतात.",
    fr=BRK + " (profile; āsavakkhaya)", eh=["आस्रव", "आसव", "आश्रव"], em=["आस्रव", "आसव", "आश्रव"])
row("saṃyojana", "बंधन", "बंधन", "संयोजन", "संयोजन", fn="M",
    fh="यहाँ “संयोजन” का अर्थ जोड़ना नहीं, बल्कि वह बंधन है जो प्राणी को जन्म-मरण के चक्र से बाँधे रखता है।",
    fm="येथे “संयोजन” म्हणजे जुळवणी नव्हे, तर जीवाला जन्म-मृत्यूच्या चक्राशी बांधून ठेवणारे बंधन.", fr=KNOWN + " (the ten fetters)")
row("gantha (kāyagantha)", "गाँठ (काया की गाँठ)", "गाठ", "ग्रन्थ (कायग्रन्थ)", "ग्रन्थ (कायग्रन्थ)", gh="f→m", gm="f→m", fn="M",
    pc="gantha", fh="यहाँ “ग्रन्थ” का अर्थ पुस्तक नहीं, बल्कि गाँठ है, जो प्राणी को बाँधे रखती है।",
    fm="येथे “ग्रन्थ” म्हणजे पुस्तक नव्हे, तर गाठ, जी जीवाला बांधून ठेवते.", fk="hm",
    fr="the everyday 'book' sense misleads, and gantha is not a word of the suttas these readers chant",
    eh=["कायग्रन्थ", "ग्रन्थ"], em=["ग्रंथ", "ग्रन्थ"], note="D8. Marathi respelt ग्रंथ → ग्रन्थ (profile). Bracket कायग्रन्थ (कायगन्थ).")
row("ogha", "बाढ़", "पूर", "ओघ", "ओघ", gh="f→m", fn="N",
    fh="बाढ़, जो प्राणी को संसार में बहा ले जाती है।", fm="पूर, जो जीवाला संसारात वाहून नेतो.", fr=KNOWN + " (the Pāli form itself)")
row("yoga", "जकड़न", "जोखड", "योग", "योग", gh="f→m", gm="n→m", fn="M",
    fh="यहाँ “योग” का अर्थ योगाभ्यास नहीं, बल्कि जकड़न है, जो प्राणी को संसार से जोड़े रखती है।",
    fm="येथे “योग” म्हणजे योगासने नव्हे, तर जोखड, जे जीवाला संसाराशी जखडून ठेवते.", fk="hm",
    fr="the everyday 'yoga practice' sense misleads (a Brahmanical sense the profile excludes)")
row("nīvaraṇa", "बाधा", "अडथळा", "नीवरण", "नीवरण", gh="f→m", gm="m→n", fn="N",
    fh="मन की वे बाधाएँ जो अच्छे गुणों और समाधि को रोकती हैं।", fm="चांगल्या गुणांना आणि समाधीला अडवणारे मनाचे अडथळे.",
    fr=KNOWN + " (the five hindrances)")
row("upādāna", "आसक्ति", "धरून ठेवणे", "उपादान", "उपादान", gh="f→m", fn="N",
    fh="किसी चीज़ को कसकर पकड़े रहना।", fm="एखाद्या गोष्टीला घट्ट धरून ठेवणे.", fr=KNOWN + " (paṭiccasamuppāda)")
row("parāmāsa", "ग़लत धारणा", "चुकीची धारणा", "परामर्श", "परामर्श", gh="f→m", gm="f→m", fn="M", pc="parāmāsa",
    fh="यहाँ “परामर्श” का अर्थ सलाह नहीं, बल्कि किसी मिथ्या धारणा को पकड़े रहना है।",
    fm="येथे “परामर्श” म्हणजे सल्ला नव्हे, तर मिथ्या धारणा घट्ट धरून ठेवणे.", fk="hm",
    fr="the everyday 'advice, consultation' sense misleads", eh=["परामर्श", "परामास"], em=["परामर्श"],
    note="D9. Marathi leftovers fixed: parāmāsasaṃyojana «चिकटून राहण्याचे संयोजन» → «परामर्शाचे संयोजन», parāmāso kāyagantho → «परामर्शाचा कायग्रन्थ».")
row("kilesa", "मन के क्लेश", "मनाचे क्लेश", "क्लेश", "क्लेश", fn="M", pc="kilesa",
    fh="यहाँ “क्लेश” का अर्थ कष्ट नहीं, बल्कि मन को मैला करने वाले दोष हैं, जैसे लोभ, द्वेष और मोह।",
    fm="येथे “क्लेश” म्हणजे त्रास नव्हे, तर मनाला मलिन करणारे दोष, जसे लोभ, द्वेष आणि मोह.", fr=BRK)

# --- G. defilements
row("avijjā", "अज्ञान", "अज्ञान", "अविद्या", "अविद्या", gh="m→f", gm="n→f", pc="avijjā")
row("vicikicchā", "संशय", "संशय", "विचिकित्सा", "विचिकित्सा", gh="m→f", gm="m→f", fn="M", pc="vicikicchā",
    fh="यहाँ “विचिकित्सा” का अर्थ इलाज नहीं, बल्कि संदेह, यानी अनिर्णय की अवस्था है।",
    fm="येथे “विचिकित्सा” म्हणजे उपचार नव्हे, तर संशय, म्हणजे अनिश्चिततेची अवस्था.", fr=BRK + " (the hindrances, the fetters)",
    note="The verb vicikicchati («संशय करता है / संशय घेणे») stays plain.")
row("uddhacca", "बेचैनी", "अस्वस्थता", "औद्धत्य", "औद्धत्य", gh="f→m", gm="f→n", fn="M", pc="uddhacca",
    fh="यहाँ “औद्धत्य” का अर्थ उद्दंडता नहीं, बल्कि मन की चंचलता है।",
    fm="येथे “औद्धत्य” म्हणजे उद्धटपणा नव्हे, तर मनाची चंचलता.", fk="hm",
    fr="the everyday 'insolence' sense of औद्धत्य is strong in both languages",
    note="Marathi: also a meaning fix (अस्वस्थता reads as 'unwell').")
row("kukkucca", "पछतावा", "पश्चात्ताप", "कौकृत्य", "कौकृत्य", gm="m→n", fn="N", pc="kukkucca",
    fh="किए हुए या न किए हुए काम पर पछतावा और चिंता।", fm="केलेल्या किंवा न केलेल्या कृत्याबद्दलचा पश्चात्ताप आणि चिंता.",
    fr=BRK + " (uddhacca-kukkucca)", note="The verbal nouns kukkuccāyanā («पछताना») stay plain.")
row("thīna (CS thina)", "आलस्य", "आळस", "स्त्यान", "स्त्यान", gm="m→n", fn="N", pc="thina",
    fh="मन की सुस्ती और भारीपन।", fm="मनाचा आळस आणि जडपणा.", fr=BRK + " (thina-middha)")
row("middha", "तंद्रा", "सुस्ती", "मिद्ध", "मिद्ध", gh="f→m", gm="f→n", fn="N",
    fh="उनींदापन और जड़ता।", fm="पेंग आणि जडता.", fr=KNOWN + " (the Pāli form itself)")
row("issā", "ईर्ष्या", "मत्सर", "ईर्ष्या", "मत्सर", pc="issā",
    note="Marathi keeps मत्सर (review #26: in Marathi ईर्ष्या often means competitive zeal; established Marathi form, "
         "allowed by the profile). The मात्सर्य footnote («मत्सर नव्हे») then marks the difference.")
row("macchariya", "कंजूसी", "कंजूसपणा", "मात्सर्य", "मात्सर्य", gh="f→m", gm="m→n", fn="M", pc="macchariya",
    fh="यहाँ “मात्सर्य” का अर्थ ईर्ष्या नहीं, बल्कि अपनी वस्तु दूसरों के साथ न बाँटना है।",
    fm="येथे “मात्सर्य” म्हणजे मत्सर नव्हे, तर आपली वस्तू इतरांना न देणे.", fk="hm",
    fr="in everyday Hindi and Marathi मात्सर्य means envy, the opposite pair (issā)",
    eh=["मात्सर्य", "मच्छरिय"], em=["मात्सर्य"], note="D9. The verbal noun maccharāyanā and maccharino keep the plain "
                                                  "कंजूसी / कंजूस (loans listed in corrections-log.md, left for the user).")
row("rāga", "राग", "आसक्ती", "राग", "आसक्ती", fn="M", pc="rāga",
    fh="यहाँ “राग” का अर्थ संगीत का राग नहीं, बल्कि आसक्ति है।", fm="", fr=KNOWN,
    em=["राग"], note="Marathi keeps आसक्ती (in Marathi राग means anger; the Marathi plain uses राग for kodha). The Marathi bracket "
                      "आसक्ती (राग) links it to the Pāli. rāgasaṃyojana MR «आसक्तीचे संयोजन» (review #31).")
row("paṭigha (aversion)", "चिढ़", "तिटकारा", "प्रतिघ", "प्रतिघ", gh="f→m", fn="N", pc="paṭigha",
    fh="मन की चिढ़ या विरोध।", fm="मनाची चीड किंवा विरोध.", fr=BRK + " (paṭighānusaya; the manuals)",
    note="Not sappaṭigha / appaṭigha (impingement, «टकराव वाला»).")
row("sakkāyadiṭṭhi", "पाँच समूहों के संबंध में आत्मा की ग़लत दृष्टि", "स्वत्वाची चुकीची दृष्टी", "सत्कायदृष्टि", "सत्कायदृष्टी",
    fn="N", pc="sakkāyadiṭṭhi",
    fh="पाँच स्कन्धों के संबंध में आत्मा की मिथ्या दृष्टि: किसी स्कन्ध को आत्मा, आत्मा का, आत्मा में, या आत्मा को उसमें मानना।",
    fm="पाच स्कन्धांच्या संदर्भात आत्म्याची मिथ्या दृष्टी: एखाद्या स्कन्धाला आत्मा, आत्म्याचा, आत्म्यात किंवा आत्मा त्याच्यात मानणे.",
    fr=KNOWN + " (the first fetter); the four modes are in the text's own definition (^1-1007) and in the termbase gloss",
    eh=["सत्काय"], em=["सत्काय"],
    note="D12. Marathi: MEANING FIX (स्वत्व loses the five khandhas); the Marathi glosses now carry the four modes (review #30).")
row("sīla; sīlabbataparāmāsa; sīlabbatupādāna; sīlena suddhi", "सदाचार / नियम; नियमों और व्रतों को ही शुद्धि का मार्ग मानने की ग़लत धारणा; "
    "नियमों और व्रतों के प्रति आसक्ति", "सदाचार / कर्मकांड; कर्मकांड आणि व्रतांना चिकटून राहणे; … धरून ठेवणे",
    "शील (rules: नियम); शीलव्रतपरामर्श; शीलव्रतोपादान", "शील (rules: नियम); शीलव्रतपरामर्श; शीलव्रतोपादान", gh="f→m", gm="m→n", fn="N",
    pc="sīlabbataparāmāsa",
    fh="शीलव्रतपरामर्श: यहाँ “शील” का अर्थ सदाचार नहीं, बल्कि बाहरी नियम हैं: यह धारणा कि नियमों और व्रतों से ही शुद्धि होती है। "
       "शीलव्रतोपादान: यहाँ भी “शील” का अर्थ बाहरी नियम है: नियमों और व्रतों को ही शुद्धि का मार्ग मानकर उन्हें कसकर पकड़े रहना।",
    fm="शीलव्रतपरामर्श: येथे “शील” म्हणजे सदाचार नव्हे, तर बाह्य नियम: नियम आणि व्रतांनीच शुद्धी होते ही धारणा. "
       "शीलव्रतोपादान: येथेही “शील” म्हणजे बाह्य नियम: नियम आणि व्रतांनाच शुद्धीचा मार्ग मानून त्यांना घट्ट धरून ठेवणे.", fk="hm",
    fr="these readers know शील as moral conduct (pañcasīla), so 'clinging to sīla' would read as 'clinging to virtue'; "
       "two footnotes, one per term (review #32)",
    eh=["शील", "शीलब्रत", "व्रतोपादान"], em=["शील"],
    note="D12. sīla: virtue शील; the 'rules' sense of sīlena suddhi keeps नियम (^1-1009, 1124, 1143, 1222, 1264, 1271; review #6): "
         "«शुद्धि नियमों से होती है, व्रतों से होती है, नियमों और व्रतों से होती है» / MR «नियमांनी …, व्रतांनी …». "
         "Neither compound hyphenated: शीलव्रतपरामर्श, शीलव्रतोपादान (review #32; the books write शीलव्रतोपादान, never "
         "शीलव्रत-उपादान). Brackets शीलव्रतपरामर्श (सीलब्बतपरामास), शीलव्रतोपादान (सीलब्बतुपादान). Marathi शील n (review #29).")

# --- H. matter, elements, conditions
row("āyatana", "इंद्रिय-क्षेत्र / क्षेत्र", "इंद्रिय-क्षेत्र / क्षेत्र", "आयतन", "आयतन", fn="M",
    fh="अनुभव का क्षेत्र, यानी कोई इन्द्रिय या उसका विषय, जैसे आँख या दृश्य रूप।",
    fm="अनुभवाचे क्षेत्र, म्हणजे एखादे इन्द्रिय किंवा त्याचा विषय, जसे डोळा किंवा दृश्य रूप.",
    fr=KNOWN + " (saḷāyatana, the formless spheres); so also no second footnote for the formless spheres (review #18)",
    note="Footnote class corrected to 'misleading' (school आयतन 'volume', review #18). The formless spheres take their "
         "compound names (see their row).")
row("viññāṇañcāyatana, ākiñcaññāyatana (the formless spheres)", "अनंत विज्ञान का आयतन; कुछ भी न होना (का आयतन)",
    "अनंत विज्ञानाचे आयतन; काहीही नसणे", "विज्ञानानन्त्यायतन; आकिंचन्यायतन", "विज्ञानानन्त्यायतन; आकिंचन्यायतन",
    pc="viññāṇañcāyatana", eh=["विज्ञानानन्त्य", "आकाशानन्त्य", "आकिंचन्य", "आकिञ्चन्य"], em=["विज्ञानानन्त्य"],
    note="D13 re-decided by the profile (established term, not a paraphrase). Compound members viññāṇañca विज्ञानानन्त्य "
         "(this also restores the member the Marathi had lost, review #31), ākiñcañña आकिंचन्य. Brackets "
         "विज्ञानानन्त्यायतन (विञ्ञाणञ्चायतन), आकिंचन्यायतन (आकिञ्चञ्ञायतन). Step 3: ākāsānañcāyatana आकाशानन्त्यायतन "
         "(आकासानञ्चायतन) and nevasaññānāsaññāyatana नैवसंज्ञानासंज्ञायतन (नेवसञ्ञानासञ्ञायतन) the same way; they have no "
         "termbase entry.")
row("dhātu", "तत्व", "तत्त्व", "धातु", "धातू", gh="m→f", gm="n→m", fn="M",
    fh="यहाँ “धातु” का अर्थ लोहा-ताँबा जैसी धातु नहीं, बल्कि अपना स्वभाव धारण करने वाला मूल तत्त्व है।",
    fm="येथे “धातू” म्हणजे लोखंड-तांबे असा धातू नव्हे, तर आपला स्वभाव धारण करणारा मूलभूत घटक.",
    fr=KNOWN + " (the four elements, as taught in Vipassana)", eh=["धातु"], em=["धातु", "धातू"],
    note="Hindi gender: feminine (review #11, decided on the recount: Rahul and the Hindi Abhidhamma manuals the readers use "
         "have f; only Narendra Dev's Kośa has m). The 10 entries that agreed with a masculine धातु are fixed. Marathi धातू m; "
         "the 9 «…सह असलेले … धातू» entries now «असलेला».")
row("mahābhūta", "महाभूत", "मूळ भौतिक घटक", "महाभूत", "महाभूत", gm="m→n",
    fh="चार मूल भौतिक तत्त्व: पृथ्वी, जल, अग्नि और वायु।", fm="चार मूलभूत भौतिक घटक: पृथ्वी, जल, अग्नी आणि वायू.",
    fr="not added (review #35 not applied): these readers know the Buddhist four elements", note="Hindi unchanged.")
row("upādā(ya) rūpa", "व्युत्पन्न भौतिक रूप", "मूळ भौतिक घटकांवर आधारलेले भौतिक रूप", "उपादाय रूप", "उपादाय रूप", fn="N",
    pc="upādā rūpa", fh="चार महाभूतों पर आश्रित रूप।", fm="चार महाभूतांवर आधारलेले रूप.", fk="hm",
    fr="a technical term of the Abhidhamma analysis of matter", eh=["उपादाय", "उपादायरूप"], em=["उपादाय"])
row("viññatti", "प्रकट अभिव्यक्ति", "प्रकट अभिव्यक्ती", "विज्ञप्ति", "विज्ञप्ती", fn="N", pc="viññatti",
    fh="शरीर की वह हलचल या वह वाणी जिससे मन का भाव दूसरों पर प्रकट होता है।",
    fm="शरीराची हालचाल किंवा वाणी, जिच्यामुळे मनातील भाव इतरांना कळतो.", fk="hm",
    fr="a technical term of the Abhidhamma analysis of matter", eh=["विज्ञप्ति"], em=["विज्ञप्ति", "विज्ञप्ती"])
row("nāma (nāmarūpa)", "अभौतिक पक्ष", "मानसिक बाजू", "नाम", "नाम", gm="f→n", fn="M",
    fh="यहाँ “नाम” का अर्थ किसी का नाम नहीं, बल्कि अभौतिक पक्ष है।", fm="येथे “नाम” म्हणजे एखाद्याचे नाव नव्हे, तर अभौतिक बाजू.",
    fr=KNOWN + " (nāmarūpa)", eh=["नामरूप"], em=["नामरूप"],
    note="Marathi: MEANING FIX (मानसिक बाजू; nāma also covers nibbāna, as the Hindi fix).")
row("paccaya", "कारण", "आधार / मुळे", "प्रत्यय", "प्रत्यय", fn="M", pc="paccaya",
    fh="यहाँ “प्रत्यय” का अर्थ व्याकरण का प्रत्यय नहीं, बल्कि वह परिस्थिति है जिसके सहारे कोई चीज़ उत्पन्न होती है।",
    fm="येथे “प्रत्यय” म्हणजे अनुभव नव्हे, तर जिच्या आधाराने एखादी गोष्ट उत्पन्न होते ती परिस्थिती.", fk="m",
    fr="Marathi प्रत्यय commonly means 'experience' (प्रत्यय येणे); Hindi readers know it from "
       "paṭiccasamuppāda",
    note="Only where the Pāli has paccaya; the ordinary कारण ('because of') stays. idappaccayatā stays «कार्य-कारण का नियम».")
row("paṭiccasamuppanna", "कारणों पर आश्रित होकर उत्पन्न", "परस्परावलंबनाने उत्पन्न झालेला", "प्रतीत्यसमुत्पन्न",
    "प्रतीत्यसमुत्पन्न", fn="N", pc="paṭiccasamuppanna", fh="कारणों पर आश्रित होकर उत्पन्न।", fm="कारणांवर अवलंबून उत्पन्न झालेले.",
    fr=BRK, note="Marathi: MEANING FIX (परस्पर = mutual, the Hindi fix of 2026-11-27).")
row("paṭiccasamuppāda", "कारणों पर आश्रित उत्पत्ति", "परस्परावलंबी उत्पत्ती", "प्रतीत्यसमुत्पाद", "प्रतीत्यसमुत्पाद",
    gh="f→m", gm="f→m", fn="N", pc="paṭiccasamuppāda", fh="कारणों पर आश्रित उत्पत्ति।", fm="कारणांवर अवलंबून होणारी उत्पत्ती.",
    fr=KNOWN, note="Marathi: MEANING FIX, as above.")

# --- I. persons and the path
row("puggala", "व्यक्ति", "व्यक्ती", "व्यक्ति", "व्यक्ती", fn="N",
    fh="व्यक्ति या प्राणी।", fm="व्यक्ती किंवा प्राणी.", fr="no term change, so no footnote (review #22)",
    note="Reverted (review #22): pi-1 uses puggala only in the everyday sense (^1-1050/1051, ^1-1333, ^1-1335), and Hindi "
         "readers know पुद्गल as the Jain word for matter.")
row("puthujjana", "साधारण व्यक्ति", "सामान्य व्यक्ती", "पृथग्जन", "पृथग्जन", gm="f→m", fn="N", pc="puthujjana",
    fh="साधारण व्यक्ति, जो अभी आर्य मार्ग पर नहीं पहुँचा है।", fm="सामान्य व्यक्ती, जी अजून आर्य मार्गावर पोहोचलेली नाही.", fr=BRK)
row("sekkha / asekkha", "सीखने के चरण का / सीखना पूरा होने के चरण का", "अजून शिकत असलेला / शिकणे पूर्ण झालेला",
    "शैक्ष / अशैक्ष", "शैक्ष / अशैक्ष", fn="N", pc="sekkha",
    fh="शैक्ष: अभी सीख रहे आर्य के मार्ग और फल से संबंधित; अशैक्ष: जिसका सीखना पूरा हो चुका, उसके फल से संबंधित।",
    fm="शैक्ष: अजून शिकत असलेल्या आर्याच्या मार्गाशी आणि फळाशी संबंधित; अशैक्ष: ज्याचे शिकणे पूर्ण झाले आहे, त्याच्या फळाशी संबंधित.",
    fk="hm", fr="rare technical terms; in pi-1 they qualify dhammas, not persons (review #21)",
    eh=["शैक्ष", "अशैक्ष"], em=["शैक्ष"], note="Brackets शैक्ष (सेक्ख), अशैक्ष (असेक्ख).")
row("(sam)bojjhaṅga", "जागृति का अंग", "जागृतीचे अंग", "(सम्)बोध्यंग", "(सम्)बोध्यंग", fn="N", pc="sambojjhaṅga",
    fh="जागृति का अंग; ऐसे सात गुण हैं।", fm="जागृतीचे अंग; असे सात गुण आहेत.", fr=KNOWN + " (the seven bojjhaṅga)",
    eh=["संबोध्यंग", "बोध्यंग"], em=["संबोध्यंग", "बोध्यंग"],
    note="Respelt संबोध्यंग → सम्बोध्यंग (profile: nasal + labial as a conjunct; ङ्ग stays ंग in the Sanskrit form, "
         "as Hindi writes it). Marathi gender n, no change (review #29). Brackets बोध्यंग (बोज्झङ्ग), सम्बोध्यंग (सम्बोज्झङ्ग).")

# --- J. added after the review and the profile
row("passaddhi", "प्रशांति", "प्रशांती", "प्रश्रब्धि", "प्रश्रब्धी", pc="passaddhi",
    eh=["प्रश्रब्धि", "प्रश्नब्धि", "प्रश्नव्धि", "प्रश्रव्धि", "प्रशांति"], em=["प्रश्रब्धी", "प्रशांती"],
    fr="no footnote: known from passaddhi-sambojjhaṅga; the bracket links it to the Pāli",
    note="D15 re-decided on the review's recount (#10): the OCR prints प्रश्रब्धि as प्रश्नब्धि / प्रश्नव्धि / प्रश्रव्धि "
         "(about 39 hits in the free books, 36 in the check texts); प्रशांति has 0. kāya-/cittapassaddhi «काया की / चित्त की "
         "प्रश्रब्धि». The verbal nouns (passambhanā …) stay plain.")
row("micchā / sammā; micchatta / sammatta", "ग़लत / सही; ग़लतपन, ग़लत दिशा / सही दिशा", "चुकीचा / योग्य; विपरीतता, चुकीच्या दिशेने / योग्य दिशेने",
    "मिथ्या / सम्यक; मिथ्यात्व / सम्यक्त्व", "मिथ्या / सम्यक; मिथ्यात्व / सम्यक्त्व", pc="micchā",
    eh=["मिथ्या", "सम्यक", "मिथ्यात्व", "सम्यक्त्व"], em=["मिथ्या", "सम्यक"],
    note="Profile word stock: ग़लत and सही are loans; the established terms are मिथ्या (मिथ्या दृष्टि, मिथ्या संकल्प …) and सम्यक "
         "(the path factors). Marathi follows (one term list). Brackets मिथ्या (मिच्छा), सम्यक (सम्मा). diṭṭhigata «ग़लत दृष्टि» → "
         "«मिथ्या दृष्टि» (MR «चुकीचे मत» → «मिथ्या दृष्टी» in the compound-member and -vippayutta entries).")
row("sañcetanā, cetayitatta", "इरादा करना, इरादा कर चुका होना", "हेतुपूर्वक ठरवणे, ठरवलेली स्थिती", "संचेतना, चेतनायुक्त होना",
    "संचेतना, चेतनायुक्त स्थिती", gh="m→f", gm="n→f", pc="sañcetanā", eh=["संचेतना"], em=["संचेतना"],
    note="Profile word stock: इरादा is a loan, and संचेतना is the established term; the Marathi हेतुपूर्वक also used हेतु, now hetu's word.")
row("paccavekkhaṇā", "पुनः विचार करना", "पुन्हा तपासून पाहणे", "प्रत्यवेक्षण करना", "प्रत्यवेक्षण करणे", pc="paccavekkhaṇā",
    eh=["प्रत्यवेक्षण"], em=["प्रत्यवेक्षण"],
    note="Review #34 (विचार is vicāra's word) applied with the established term प्रत्यवेक्षण (profile) instead of पुनरावलोकन.")
row("kusalatā, kosalla (skill)", "कुशलता", "कौशल्य", "कौशल", "कौशल्य", gh="f→m", pc=None, eh=["कौशल", "दक्षता"], em=["कौशल्य"],
    note="Review #7 (collision with कुशल) applied with कौशल, the Hindi form of the Marathi कौशल्य (profile: one term list) "
         "instead of दक्षता. Hindi gender f→m: «कौशल कहा जाता है» (the draft's «कुशलता कहा जाता है» was also wrong).")

# Pāli forms the first-use brackets need for standard words that have no row (they were already standard)
EXTRA_BRACKETS = [("saddhā", "श्रद्धा", "श्रद्धा"), ("paññā", "प्रज्ञा", "प्रज्ञा"), ("dosa", "द्वेष", "द्वेष"), ("taṇhā", "तृष्णा", "तृष्णा"),
                  ("diṭṭhi", "दृष्टि", "दृष्टी"), ("magga", "मार्ग", "मार्ग"), ("ariya", "आर्य", "आर्य"), ("mettā", "मैत्री", "मैत्री"),
                  ("anabhijjhā", "अनभिध्या", "अनभिध्या"), ("abyāpāda", "अव्यापाद", "अव्यापाद"), ("asekkha", "अशैक्ष", "अशैक्ष"),
                  ("bojjhaṅga", "बोध्यंग", "बोध्यंग"), ("kāyagantha", "कायग्रन्थ", "कायग्रन्थ"),
                  ("sīlabbatupādāna", "शीलव्रतोपादान", "शीलव्रतोपादान"), ("ākiñcaññāyatana", "आकिंचन्यायतन", "आकिंचन्यायतन"),
                  ("ākāsānañcāyatana", "आकाशानन्त्यायतन", "आकाशानन्त्यायतन"),
                  ("nevasaññānāsaññāyatana", "नैवसंज्ञानासंज्ञायतन", "नैवसंज्ञानासंज्ञायतन"), ("sammā", "सम्यक", "सम्यक")]
