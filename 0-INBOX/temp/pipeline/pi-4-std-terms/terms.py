"""The one standard-term list for the pi-4 (Puggalapaññatti) Hindi and Marathi, step 1 draft (2026-12-03).

Adapted from pi-3-std-terms/terms.py: the pi-1, pi-2 and pi-3 rows as approved (src 'pi-1', 'pi-2', 'pi-3'), then the new
pi-4 rows (src 'new', at the end). OCC now reads 1-SOURCES/Text/pi-4.md. The pi-3 docstring follows.


Adapted from pi-2-std-terms/terms.py: the pi-1 rows (src 'pi-1') and the pi-2 rows (src 'pi-2') as approved and
re-approved, then the new pi-3 rows (src 'new', PI3 section at the end). OCC now reads 1-SOURCES/Text/pi-3.md.
The pi-2 docstring follows.


Builds on the approved pi-1 list (0-INBOX/temp/pipeline/pi-1-std-terms/terms.py, APPROVED.md): its 92 rows are carried
over as they are (src 'pi-1'), with the pi-2 plain wording where it differs (P2PLAIN), and the new pi-2 rows follow
the audience profile AI_translation/audience_profile/tipitaka-practitioner.md directly (src 'new').
Fields as in pi-1:
  p   Pāli term(s)                      hp / mp  current plain Hindi / Marathi (pi-1 rows: the pi-1 plain)
  hs / ms  standard Hindi / Marathi     gh / gm  gender change (old→new) or ''
  fn  original footnote class: 'M' misleading everyday sense, 'N' no meaning to a first-timer, '' none
  fh / fm  footnote text (pi-1 rows: the approved texts are in pi-1-std-terms/footnotes-*.tsv, which win)
  fk  footnote kept for the practitioner readers: 'hm' both, 'h' Hindi only, 'm' Marathi only, '' dropped / none
  fr  why the footnote is kept, or why it is dropped
  pc  Pāli stem for the first-use bracket (Roman, converted to Chaṭṭha Saṅgāyana Devanāgarī by translit.py);
      None = no bracket (same form, or the profile gives none)
  eh / em  forms counted as evidence (Hindi books / Marathi books)
  note     anything a reviewer or step 2/3 needs
  src      'pi-1' (approved pi-1 row, carried) or 'new' (pi-2)
OCC (row or footnote name -> Pāli pattern) decides which rows occur in pi-2 (1-SOURCES/Text/pi-2.md).
Read by build_std.py and make_term_list.py; nothing here is quoted from the copyrighted references.
"""
import re, pathlib

R = []

# reasons for dropping a footnote (profile: the readers know the standard Buddhist terms)
KNOWN = "known to these readers (standard Buddhist term)"
BRK = "known in its Pāli form; the first-use bracket links the Sanskrit form to it"
PALI = "the Pāli form धम्म carries no 'religion' sense"
_SRC = ["pi-1"]


def row(p, hp, mp, hs, ms, gh="", gm="", fn="", fh="", fm="", eh=None, em=None, note="", pc=None, fk="", fr="", fp="", fth="",
        ftm=""):
    """fp / fth / ftm: the footnote's Pāli name and Hindi / Marathi term, where the footnote is on one term of a row"""
    R.append(dict(p=p, hp=hp, mp=mp, hs=hs, ms=ms, gh=gh, gm=gm, fn=fn, fh=fh, fm=fm, fk=fk, fr=fr, pc=pc,
                  eh=eh if eh is not None else [hs], em=em if em is not None else [ms], note=note, src=_SRC[0],
                  fp=fp, fth=fth, ftm=ftm))


# ================================================================ the approved pi-1 rows, as they are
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
         "cetosamphassaja keeps मन. pi-2 (review #2): every ceto / cetas- key is चित्त (Cetaso, ceto, cetasā, the appamaññā "
         "formula «मैत्री के साथ होने वाला चित्त»), and an implicit citta too (review #28, «कुशल चित्त»); cetovimutti is "
         "चेतोविमुक्ति (D20).")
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
         "जीवितेन्द्रिय (जीवितिन्द्रिय); the hyphenated ones are transparent. Multi-word X keeps the genitive. pi-2 (D15b): "
         "the five sense faculties in the manuals' sandhi forms चक्षुरिन्द्रिय, श्रोत्रेन्द्रिय, घ्राणेन्द्रिय, जिह्वेन्द्रिय, "
         "कायेन्द्रिय; मन-इन्द्रिय, सौमनस्य-इन्द्रिय, दौर्मनस्य-इन्द्रिय stay hyphenated (D22).")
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
                      "आसक्ती (राग) links it to the Pāli. rāgasaṃyojana MR «आसक्तीचे संयोजन» (review #31). pi-2: Marathi kodha "
                      "is now क्रोध (D27), so राग no longer names two Pāli terms; the compounds कामराग (D21) and Hindi छन्दराग.")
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
    note="Profile word stock: इरादा is a loan, and संचेतना is the established term; the Marathi हेतुपूर्वक also used हेतु, now hetu's word. "
         "pi-2 (review #34): manosañcetanā «मनःसंचेतना», not «मानसिक चेतना» (pi-1's approved form: back-port).")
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

# ================================================================ pi-2
_SRC[0] = "pi-2"   # the pi-2 rows (approved 2026-11-30, re-approved 2026-12-01)

# ---- the Four Truths (Saccavibhaṅga): the established names of the second and third truth
row("samudaya", "उत्पत्ति", "उत्पत्ती", "समुदय", "समुदय", gh="f→m", gm="f→m", pc=None, eh=["समुदय"], em=["समुदय"],
    note="The second truth, dukkhasamudaya «दुःख-समुदय». Same form as the Pāli, so no bracket. pi-1 has it in 2 entries "
         "(samudaye, with dukkhasamudaye) still as उत्पत्ति: a back-port item (decisions.md). Agreement: उत्पत्ति f → समुदय m "
         "(«दुःख का समुदय»).")
row("nirodha", "अंत", "अंत (pi-1 MR लोप)", "निरोध", "निरोध", pc=None, eh=["निरोध"], em=["निरोध"],
    note="The third truth, dukkhanirodha «दुःख-निरोध»; also saṅkhāranirodha «संस्कारों का निरोध» in the paṭiccasamuppāda "
         "reverse order, nirodhataṇhā. pi-1 has it in 3 entries (अंत / MR लोप, nirodha समाप्ति): back-port item.")
# ---- the 37 bodhipakkhiyā dhammā (Satipaṭṭhāna-, Sammappadhāna-, Iddhipādavibhaṅga)
row("satipaṭṭhāna", "सजगता का आधार", "सजगतेचा आधार", "स्मृतिप्रस्थान", "स्मृतिप्रस्थान", gm="m→n", pc="satipaṭṭhāna",
    eh=["स्मृतिप्रस्थान", "स्मृति-प्रस्थान", "स्मृत्युपस्थान"], em=["स्मृतिप्रस्थान"],
    note="One word, as the Hindi manuals write it (check 30; Rahul hyphenates स्मृति-प्रस्थान 5). pi-1: 2 entries, plain.")
row("sammappadhāna; padhāna", "सही प्रयत्न; प्रयत्न", "योग्य प्रयत्न; प्रयत्न", "सम्यक प्रधान; प्रधान", "सम्यक प्रधान; प्रधान",
    gm="m→n", pc="sammappadhāna", eh=["प्रधान", "सम्यक्-प्रधान", "सम्यक्प्रधान"], em=["प्रधान"],
    note="सम्यक as in the path factors (pi-1 row 89), without virama, as pi-1 writes «सम्यक कर्मान्त». padhānasaṅkhāra "
         "«प्रयत्न की रचना» → «प्रधान-संस्कार». pi-1 padhānaṃ is प्रयास (H) / प्रयत्न (M), 4 entries: back-port item. "
         "Marathi gender n (Skt. neuter) to be confirmed by a Marathi reader. vāyāma is व्यायाम (D17), the verb vāyamati stays.")
row("iddhipāda; iddhi", "सिद्धि का आधार; सिद्धि", "सिद्धीचा आधार; सिद्धी", "ऋद्धिपाद; ऋद्धि", "ऋद्धिपाद; ऋद्धी", pc="iddhipāda",
    eh=["ऋद्धिपाद", "ऋद्धि-पाद", "ऋद्धि"], em=["ऋद्धिपाद", "ऋद्धी"],
    note="सिद्धि is the yogic siddhi (a Brahmanical sense the profile excludes); ऋद्धि is the Buddhist term. Chandiddhipāda "
         "«छन्द रूपी ऋद्धिपाद» / «छन्द हा ऋद्धिपाद» (D21). Brackets ऋद्धिपाद (इद्धिपाद) and, alone, ऋद्धि (इद्धि), review #38. iddhi in the sense 'prosperity' (samiddhi, "
         "iddhiṃ in Khuddakavatthu) keeps समृद्धि / सिद्धि.")
row("anupassanā (kāyānupassanā …)", "अवलोकन", "निरीक्षण", "अनुपश्यना", "अनुपश्यना", gh="m→f", gm="n→f", pc="anupassanā",
    eh=["अनुपश्यना", "कायानुपश्यना", "अनुपस्सना"], em=["अनुपश्यना"],
    note="The satipaṭṭhāna word the Vipassana teachers use (with विपश्यना, pi-1 row 40). «शरीर का अवलोकन करते हुए» → «शरीर की "
         "अनुपश्यना करते हुए»; the phrase kāye kāyānupassī wants step-3 rework. samanupassati «देखना» (regards as) is another "
         "word and stays.")
# ---- the divine abidings, deliverance, attainments
row("appamaññā", "असीम भाव", "अमर्याद", "अप्रमाण", "अप्रमाण", pc="appamaññā", eh=["अप्रमाण", "अप्रमाण्य", "ब्रह्मविहार"],
    em=["अप्रमाण"],
    note="The four (mettā, karuṇā, muditā, upekkhā). appamāṇa 'boundless' as an object keeps pi-1's अपरिमित / अमर्याद.")
row("cetovimutti; vimutti", "मन की मुक्ति; मुक्ति", "मनाची मुक्ती; मुक्ती", "चेतोविमुक्ति; विमुक्ति", "चेतोविमुक्ती; विमुक्ती",
    pc="vimutti", eh=["विमुक्ति", "चेतोविमुक्ति"], em=["विमुक्ती"],
    note="D20 (user, 2026-11-30): चेतोविमुक्ति as the fixed term (Rahul 17, ND 3), «मैत्री-चेतोविमुक्ति» … «उपेक्षा-चेतोविमुक्ति» "
         "(MR «मैत्री-चेतोविमुक्ती»; this also ends the Marathi double genitive, review #23). Bracket on विमुक्ति (विमुत्ति). "
         "मोक्ष is excluded by the profile, and विमुक्ति is the established term. pi-1 has "
         "vimutti मुक्ति in 3 entries: back-port item. vimutta (participle) keeps मुक्त.")
row("vimokkha", "मुक्ति की अवस्था", "मुक्तीची अवस्था", "विमोक्ष", "विमोक्ष", gh="f→m", gm="f→m", pc="vimokkha",
    eh=["विमोक्ष"], em=["विमोक्ष"], note="The eight deliverances. pi-1 vimokkhāni «मुक्ति-अवस्था» (1 heading): back-port item.")
row("samāpatti", "ध्यान-अवस्था", "ध्यान-प्राप्ती", "समापत्ति", "समापत्ती", pc="samāpatti", eh=["समापत्ति"], em=["समापत्ती"],
    note="The meditative attainment (also samāpanna «समापत्ति में लीन»). samāpattiyā 'entering upon (good or bad states)' keeps अपनाना / गुंतणे, as pi-1. "
         "Formless attainments: «विज्ञानानन्त्यायतन की समापत्ति» (D13 names).")
# ---- the fetters, latent tendencies, conceit
row("anusaya", "सुप्त प्रवृत्ति", "सुप्त प्रवृत्ती", "अनुशय", "अनुशय", gh="f→m", gm="f→m", fn="M", pc="anusaya",
    fh="यहाँ “अनुशय” का अर्थ पछतावा नहीं, बल्कि चित्त में सोई पड़ी प्रवृत्ति है, जो छोड़ी न जाने तक बलवती होकर बनी रहती है।",
    fm="येथे “अनुशय” म्हणजे पश्चात्ताप नव्हे, तर चित्तात सुप्त असलेली प्रवृत्ती, जी सोडली जाईपर्यंत बळावून टिकून राहते.",
    fk="hm", fr="kept: in Hindi and Marathi अनुशय is also 'remorse', the everyday sense that misleads; text after VibhA 949 "
                "(thāmagataṭṭhena appahīnaṭṭhena ca anusentīti anusayā)",
    eh=["अनुशय", "अनुसय"], em=["अनुशय"], note="The seven (kāmarāgānusaya …). pi-1: 1 entry, plain: back-port item.")
row("māna; atimāna, mānātimāna, omāna, adhimāna, asmimāna", "अहंकार; पर अहंकार, अहंकार पर अहंकार, हीनता का अहंकार, उपलब्धि का "
    "झूठा अहंकार, मैं हूँ का अहंकार", "अहंकार; अहंकारावर अहंकार, स्वतःला हीन मानण्याचा अहंकार, प्राप्त झाल्याचा अहंकार, “मी आहे” हा अहंकार",
    "मान; अतिमान, मानातिमान, हीनमान, अधिमान, अस्मिमान", "मान; अतिमान, मानातिमान, हीनमान, अधिमान, अस्मिमान", pc=None,
    eh=["मान", "अतिमान", "हीनमान", "अधिमान", "अस्मिमान"], em=["मान", "अतिमान"],
    fr="no footnote: known as a fetter and a latent tendency (मान-संयोजन, मानानुशय)",
    note="अहंकार also names the Sāṃkhya ahaṃkāra (a Brahmanical sense the profile excludes); मान is the Pāli word itself. "
         "Not mānana 'reverence' (आदर / मान stays). pi-1 māna अहंकार, 3 entries: back-port item. The family completed (D20, "
         "review #3): omāna हीनमान (ND 1, check 5; ओमान has 0 and reads as the country), adhimāna अधिमान, asmimāna अस्मिमान "
         "(ND 6, Rahul 2).")
row("vipariyāsa (vipallāsa)", "उलटापन", "विपर्यास (already)", "विपर्यास", "विपर्यास", pc="vipariyāsa", eh=["विपर्यास"], em=["विपर्यास"],
    note="The Marathi plain already has it. vipariyāsaggāho «उलटी पकड़» → «विपर्यास-ग्राह» left to step 3 (phrase).")
row("vihiṃsā / avihiṃsā; nekkhamma", "हिंसा / अहिंसा; त्याग", "हिंसा / अहिंसा; त्याग", "विहिंसा / अविहिंसा; नैष्क्रम्य",
    "विहिंसा / अविहिंसा; नैष्क्रम्य", gm="m→n", pc="nekkhamma", eh=["विहिंसा", "नैष्क्रम्य"], em=["विहिंसा", "नैष्क्रम्य"],
    note="The three thoughts / elements (nekkhamma-, abyāpāda-, avihiṃsā-). अहिंसा carries the Jaina and Gandhian sense; "
         "विहिंसा is the Pāli word's Sanskrit form. vihesā / vihiṃsanā (verbal nouns) stay plain.")
# ---- the Sikkhāpada- and Paṭisambhidāvibhaṅga, the noble persons
row("sikkhāpada", "प्रशिक्षण-नियम", "प्रशिक्षणाचा नियम", "शिक्षापद", "शिक्षापद", gm="m→n", pc="sikkhāpada", eh=["शिक्षापद"],
    em=["शिक्षापद"], note="The five precepts, as chanted (पञ्चशील, the शिक्षापद formula).")
row("paṭisambhidā (attha-, dhamma-, nirutti-, paṭibhāna-)", "विश्लेषणात्मक ज्ञान (अर्थ / परिघटनाओं / भाषा / सूझ-बूझ का)",
    "विश्लेषणात्मक ज्ञान (अर्थाचे / शिकवणीचे / भाषेचे / प्रतिभेचे)", "प्रतिसम्भिदा (अर्थ-, धम्म-, निरुक्ति-, प्रतिभान-प्रतिसम्भिदा)",
    "प्रतिसम्भिदा (अर्थ-, धम्म-, निरुक्ति-, प्रतिभान-प्रतिसम्भिदा)", gh="m→f", gm="n→f", fn="N", pc="paṭisambhidā",
    fh="प्रतिसम्भिदा: विश्लेषण करने वाला ज्ञान, चार प्रकार का: अर्थ का ज्ञान, धम्म का ज्ञान, उस अर्थ और धम्म की भाषा का ज्ञान "
       "(निरुक्ति) और इन ज्ञानों का ज्ञान (प्रतिभान)।",
    fm="प्रतिसम्भिदा: विश्लेषण करणारे ज्ञान, चार प्रकारचे: अर्थाचे ज्ञान, धम्माचे ज्ञान, त्या अर्थाच्या व धम्माच्या भाषेचे ज्ञान "
       "(निरुक्ती) आणि या ज्ञानांचे ज्ञान (प्रतिभान).",
    fk="hm", fr="kept: a rare technical term; the text follows the chapter's own definition (^2-718); the nirutti clause after "
                "the aṭṭhakathā (tasmiṃ atthe ca dhamme ca yā sabhāvanirutti), review #30",
    eh=["प्रतिसम्भिदा", "पटिसम्भिदा", "निरुक्ति", "प्रतिभान"], em=["प्रतिसम्भिदा"],
    note="The Pāli form's Sanskrit spelling with the conjunct (profile: nasal + stop), as Hindi Theravāda writing has it. "
         "The four members hyphenated like the X-इन्द्रिय compounds (D6). nirutti «भाषा» and paṭibhāna «सूझ-बूझ / प्रतिभा» "
         "become निरुक्ति, प्रतिभान in the paṭisambhidā entries only; paṭibhānamada (Khuddakavatthu, 'quick wit') keeps a "
         "plain word (Hindi हाज़िरजवाबी → प्रतिभान is a loan fix there).")
row("sotāpatti / sakadāgāmi / anāgāmi / arahatta", "धारा में प्रवेश / एक बार लौटना / फिर न लौटना / अर्हत्-पद",
    "प्रवाहात प्रवेश / एकदा परतणे / पुन्हा न परतणे / अर्हतपद", "स्रोतापत्ति / सकृदागामी / अनागामी / अर्हत्त्व",
    "स्रोतापत्ती / सकृदागामी / अनागामी / अर्हत्त्व", pc="sotāpatti", eh=["स्रोतापत्ति", "सकृदागामी", "अनागामी"],
    em=["स्रोतापत्ती", "अनागामी"],
    note="The four paths and fruits, in the Ñāṇavibhaṅga (one entry each). The plain glosses read as narratives; the "
         "readers know the names. अर्हत् stays for arahant (pi-1).")

# ---- the decisions of 2026-11-30 (decisions.md; the user: "Yes, apply all", review-terms.md §4) and the review rows. Each
# changes a form pi-1 has (plain or approved): a pi-1 back-port item (pi1-backport-proposal.md).
PATIPADA_H = "यहाँ “प्रतिपदा” का अर्थ पक्ष की पहली तिथि नहीं, बल्कि मार्ग, यानी साधना की विधि है।"
PATIPADA_M = "येथे “प्रतिपदा” म्हणजे पंधरवड्याची पहिली तिथी नव्हे, तर मार्ग, म्हणजे साधनेची पद्धत."
KAMA_H = "यहाँ “काम” का अर्थ कार्य नहीं, बल्कि इन्द्रियों के विषयों का सुख और उसकी कामना है।"
KAMA_M = "येथे “काम” म्हणजे कार्य नव्हे, तर इन्द्रियांच्या विषयांचे सुख आणि त्याची कामना."
VIBHAVA_H = "यहाँ “विभव” का अर्थ धन-वैभव नहीं, बल्कि अस्तित्व का न रहना, यानी उच्छेद है।"
VIBHAVA_M = "येथे “विभव” म्हणजे धन-वैभव नव्हे, तर अस्तित्व न उरणे, म्हणजे उच्छेद."
# the approved pi-1 मात्सर्य note does not fit pi-2's five kinds (review #31); the new text, the same in both books (back-port)
FOOTNOTE_OVERRIDE = {
    "macchariya": ("यहाँ “मात्सर्य” का अर्थ ईर्ष्या नहीं, बल्कि अपने निवास, कुल, लाभ, प्रशंसा या धम्म में दूसरों की भागीदारी न सह पाना है।",
                   "येथे “मात्सर्य” म्हणजे मत्सर नव्हे, तर आपल्या निवास, कुळ, लाभ, प्रशंसा किंवा धम्म यांत इतरांचा वाटा सहन न होणे."),
}
row("sasaṅkhārika (sasaṅkhāra / asaṅkhāra, prompted)", "प्रेरणा सहित", "प्रयासासह", "ससंस्कारिक / असंस्कारिक", "ससंस्कारिक / असंस्कारिक",
    pc="sasaṅkhārika", eh=["ससंस्कारिक", "असंस्कारिक"], em=["ससंस्कारिक"],
    note="D5b: the Abhidhamma manuals' term (check 24 / 27; none in the free books). pi-2 has one entry, sasaṅkhārena 'with "
         "prompting' (Pāli 67). The samādhi formula's sasaṅkhāraniggayhavāritagata 'held by forcible suppression' is another "
         "sense ('with exertion') and keeps बलपूर्वक / प्रयासाने. saṅkhata / asaṅkhata keep निर्मित / अनिर्मित (D5b).")
row("paṭipadā", "प्रगति (का ढंग)", "वाटचाल", "प्रतिपदा", "प्रतिपदा", fn="M", pc="paṭipadā", fh=PATIPADA_H, fm=PATIPADA_M, fk="hm",
    fr="kept: in Hindi and Marathi प्रतिपदा is also the first day of the lunar fortnight (D15a)", eh=["प्रतिपदा"], em=["प्रतिपदा"],
    note="D15a: the fourth truth «दुःखनिरोधगामिनी प्रतिपदा» in both languages (gāmī gains that feminine sense; the feminine "
         "gāminī entries agree, review #15); dukkhapaṭipadā «कष्टदायक प्रतिपदा» / «कष्टमय प्रतिपदा» (pi-1's dukkha words), "
         "sukhapaṭipadā «सुखद प्रतिपदा» / «सुखकर प्रतिपदा».")
row("abhiññā", "उच्च ज्ञान", "उच्च ज्ञान", "अभिज्ञा", "अभिज्ञा", gh="m→f", gm="n→f", pc="abhiññā", eh=["अभिज्ञा"], em=["अभिज्ञा"],
    note="D15a: «कष्टदायक प्रतिपदा और धीमी अभिज्ञा वाला» / «कष्टमय प्रतिपदेची मंद अभिज्ञेची». The gerundive abhiññeyya keeps "
         "«प्रत्यक्ष जानने योग्य» / «थेट जाणायचा».")
row("cakkhu, sota, ghāna, jivhā, kāya (the sense faculties)", "आँख, कान, नाक, जीभ, शरीर", "डोळा, कान, नाक, जीभ, शरीर",
    "चक्षु, श्रोत्र, घ्राण, जिह्वा, काय", "चक्षू, श्रोत्र, घ्राण, जिह्वा, काय", gh="f→m (आँख)", gm="m→n (डोळा, कान)", pc="cakkhu",
    eh=["चक्षु", "श्रोत्र", "घ्राण", "जिह्वा", "चक्षुविज्ञान", "चक्षुरिन्द्रिय"], em=["चक्षु", "श्रोत्र"],
    note="D15b, the set chosen: viññāṇa as one word, चक्षुविज्ञान, श्रोत्रविज्ञान, घ्राणविज्ञान, जिह्वाविज्ञान, कायविज्ञान, "
         "मनोविज्ञान (चक्षुविज्ञान Rahul 11, ND 110, check 145, against चक्षुर्विज्ञान ND 1); the faculties in sandhi as the "
         "manuals, चक्षुरिन्द्रिय (ND 44, check 7), श्रोत्रेन्द्रिय, घ्राणेन्द्रिय, जिह्वेन्द्रिय, कायेन्द्रिय (मन-इन्द्रिय stays, "
         "ND 55); base, element and contact keep the genitive of the other members of the 12 āyatana and 18 dhātu lists, "
         "«चक्षु का आयतन», «चक्षु की धातु», «चक्षुविज्ञान की धातु», «चक्षु का स्पर्श» (MR «चक्षूचे आयतन», «चक्षूचा धातू», "
         "«चक्षुविज्ञानाचा धातू», «चक्षूचा स्पर्श»), as pi-1's «धम्मों का आयतन», «धम्मों की धातु»; viññeyya «चक्षु से जाना जा "
         "सकने वाला» / «चक्षुविज्ञानाने जाणता येणारा»; the bare organ in the sense lists and the restraint formula "
         "(cakkhunā rūpaṃ disvā … kāyena phoṭṭhabbaṃ phusitvā): चक्षु … काय. Marathi चक्षू (oblique चक्षू-), श्रोत्र, घ्राण, "
         "जिह्वा (f), काय. Not changed (profile: one rendering per sense; the plain meaning, not a paraphrase): kāya as the "
         "physical body of the satipaṭṭhāna and the body parts, and the body door (kāyakamma, kāyaduccarita, kāyasaṅkhāra, "
         "kāyika): शरीर, शारीरिक; the mental body: काया. मनोविज्ञान is also everyday 'psychology'; no footnote proposed (known "
         "from the manuals, ND 156), the user may want one.")
row("vāyāma", "प्रयास", "प्रयत्न", "व्यायाम", "व्यायाम", pc="vāyāma", eh=["व्यायाम"], em=["व्यायाम"],
    note="D17: «सम्यक व्यायाम» (Rahul 9, ND 7, check 19; Kosambi 4). The verb vāyamati keeps प्रयास करना / प्रयत्न करणे "
         "(व्यायाम करना is everyday 'to exercise').")
row("chanda; kāmacchanda; kāmarāga; kāma", "चाह; इन्द्रिय-सुखों की चाह; इन्द्रिय-सुखों का राग; इन्द्रिय-सुख",
    "इच्छा; इन्द्रियसुखांची इच्छा; इन्द्रियसुखांची आसक्ती; इन्द्रियसुख", "छन्द; कामच्छन्द; कामराग; काम", "छन्द; कामच्छन्द; कामराग; काम",
    gh="f→m", gm="f→m", fn="M", fh=KAMA_H, fm=KAMA_M, fk="hm", fp="kāma", fth="काम", ftm="काम",
    fr="kept for काम only: everyday 'work' (D21)", eh=["छन्द", "कामच्छन्द", "कामराग", "कामगुण"], em=["छन्द", "कामराग"],
    note="D21: the compounds as the manuals name them, कामास्रव, कामोपादान, कामतृष्णा (D23), कामधातु (the sense-sphere realm; "
         "the element of sensual thought «काम की धातु»), कामगुण, कामवितर्क, कामसंज्ञा; otherwise «काम / कामों का X»; "
         "kāmesu micchācārā «कामों में मिथ्याचार». Hindi chandarāga छन्दराग; Marathi keeps आसक्ती for rāga: «छन्द-आसक्ती». Not "
         "kāma: the 'wishing' compounds (atthakāmā, hitakāmā, yenakāmaṃ …) and kāmāvacara. The verbal chandika, chandikatā "
         "keep चाह / इच्छा. Same form as the Pāli, so no bracket.")
row("somanassa / domanassa", "प्रसन्नता / उदासी", "आनंद / खिन्नता", "सौमनस्य / दौर्मनस्य", "सौमनस्य / दौर्मनस्य", gh="f→m",
    gm="m→n / f→n", pc="somanassa", eh=["सौमनस्य", "दौर्मनस्य"], em=["सौमनस्य", "दौर्मनस्य"],
    note="D22: also the faculties «सौमनस्य-इन्द्रिय», «दौर्मनस्य-इन्द्रिय», hyphenated like सुख-इन्द्रिय and उपेक्षा-इन्द्रिय in the "
         "same list (D6; ND writes the sandhi सौमनस्येन्द्रिय 17), and the elements «सौमनस्य की धातु» / «सौमनस्याचा धातू». "
         "Brackets सौमनस्य (सोमनस्स), दौर्मनस्य (दोमनस्स).")
row("vibhava; bhavataṇhā, vibhavataṇhā, kāmataṇhā", "अनस्तित्व; अस्तित्व की तृष्णा, अनस्तित्व की तृष्णा, इन्द्रिय-सुखों की तृष्णा",
    "भव नष्ट होणे; अस्तित्वाची तृष्णा, अस्तित्व नष्ट होण्याची तृष्णा, इन्द्रियसुखांची तृष्णा", "विभव; भवतृष्णा, विभवतृष्णा, कामतृष्णा",
    "विभव; भवतृष्णा, विभवतृष्णा, कामतृष्णा", gm="n→m", fn="M", fh=VIBHAVA_H, fm=VIBHAVA_M, fk="hm", fp="vibhava", fth="विभव",
    ftm="विभव", fr="kept: everyday विभव is 'wealth, splendour' (D23)", eh=["विभव", "भवतृष्णा", "विभवतृष्णा", "कामतृष्णा"],
    em=["विभव", "कामतृष्णा"],
    note="D23 with review #4: the three cravings of the second truth as one-word compounds (the unhyphenated forms 30 against "
         "16 hyphenated, ND and check). vibhavadiṭṭhi «विभव की दृष्टि» / «विभवाची दृष्टी», and the Marathi bhavadiṭṭhi "
         "«भवाची दृष्टी» to match. Same form as the Pāli, so no bracket (तृष्णा (तण्हा) has its own).")
row("agati", "ग़लत राह", "चुकीची वाट", "अनुचित गति", "अयोग्य गती", eh=["अनुचित"], em=["अयोग्य"],
    note="D25 with review #35: गति / गती, not मार्ग (magga's and patho's word) and not मिथ्या (micchā's); अनुचित / अयोग्य are "
         "pi-1's ayoniso words. «छन्द के कारण अनुचित गति» / «छन्दामुळे अयोग्य गती» (the Marathi plain had lost the cause in "
         "all four); agatigamana «अनुचित गति में जाना» / «अयोग्य गतीने जाणे».")
row("nāmarūpa; saḷāyatana; jarāmaraṇa; parideva; upāyāsa", "नाम और रूप; छह आयतन; बुढ़ापा और मृत्यु; विलाप; निराशा",
    "नाम आणि रूप; सहा आयतने; वार्धक्य व मृत्यू; विलाप; निराशा", "नामरूप; षडायतन; जरामरण; परिदेव; उपायास",
    "नामरूप; षडायतन; जरामरण; परिदेव; उपायास", gh="f→m (उपायास)", gm="f→m (उपायास)", pc="saḷāyatana",
    eh=["नामरूप", "षडायतन", "जरामरण", "परिदेव", "उपायास"], em=["नामरूप", "षडायतन", "जरामरण", "परिदेव", "उपायास"],
    note="D26: the paṭiccasamuppāda link names, as chanted (नामरूप ND 68, षडायतन ND 34, जरामरण ND 32, उपायास Rahul 31), and the "
         "first truth's «शोक परिदेव दुःख दौर्मनस्य और उपायास». jāti keeps जन्म (जाति is 'caste' to the Ambedkarite readers); "
         "bare jarā and maraṇa keep बुढ़ापा / वार्धक्य and मृत्यु / मृत्यू.")
row("kodha", "क्रोध", "राग", "क्रोध", "क्रोध", eh=["क्रोध"], em=["क्रोध"],
    note="D27 with review #9: Marathi राग is 'anger', but in this one term list राग is rāga (the Hindi word, and the Marathi "
         "bracket «आसक्ती (राग)»); क्रोध as the Hindi. The verbs kujjhati, kupita keep रागावणे / रागावलेला.")
row("sato, satimā; sampajāno; samāhita / asamāhita; aṭṭhaṅgika", "सजग; स्पष्ट समझ रखते हुए; एकाग्र / एकाग्रता से रहित; आठ अंगों वाला",
    "सजग; स्पष्ट जाणीव असलेला; एकाग्र / एकाग्र नसलेला; आठ अंगांचा", "स्मृतिमान; सम्प्रजान; समाहित / असमाहित; अष्टांगिक",
    "स्मृतिमान; सम्प्रजान; समाहित / असमाहित; अष्टांगिक", pc="aṭṭhaṅgika",
    eh=["स्मृतिमान", "सम्प्रजान", "संप्रजान", "समाहित", "असमाहित", "अष्टांगिक"], em=["स्मृतिमान", "समाहित", "अष्टांगिक"],
    note="D28 with review #14, #37, #39: the adjectives of स्मृति, सम्प्रजन्य and समाधि (एकाग्र is ekaggatā's word); "
         "sampajānakārī «सम्प्रजन्य के साथ आचरण करना» (not काम करना: काम is kāma now) / «सम्प्रजन्याने वागणारा»; Marathi असमाहित (not «समाधी नसलेले»: one term "
         "list); «अष्टांगिक मार्ग» (Rahul 9, Kosambi 9).")
row("dhammavicaya (in the sambojjhaṅga)", "धम्मों की छानबीन", "धम्मांची छाननी", "धम्मविचय (-सम्बोध्यंग)", "धम्मविचय (-सम्बोध्यंग)",
    eh=["धम्मविचय", "धर्मविचय"], em=["धम्मविचय"],
    note="D29 with review #10: the chanted name «धम्मविचय-सम्बोध्यंग», like the other six members; same form as the Pāli, so no "
         "bracket. The bare factor dhammavicayo keeps pi-1's «धम्मों की छानबीन» / «धम्मांची छाननी».")
row("Vibhaṅga (the title)", "विस्तृत विश्लेषण", "विश्लेषण", "विभङ्ग (विस्तृत विश्लेषण)", "विभङ्ग (विश्लेषण)", eh=["विभङ्ग", "विभंग"],
    em=["विभंग"],
    note="D16: the Chaṭṭha Saṅgāyana spelling where the Pāli title is given, with the explanation in brackets as pi-1's "
         "«धम्मसंगणी (धम्मों की गणना)»; Vibhaṅgapakaraṇaṃ «… ग्रंथ» (the Marathi plain had dropped the name). The chapter-title "
         "word vibhaṅgo keeps विश्लेषण («स्कन्धों का विश्लेषण»).")
row("cuti, cavanatā, cuta", "गुज़र जाना …; जीवन पूरा करना", "निघून जाणे …; मृत्यू पावणे", "च्युति; च्युत", "च्युती; च्युत", pc="cuti",
    eh=["च्युति"], em=["च्युती"],
    note="Review #29: one word for passing away (cutūpapāta): च्युति / च्युती for cuti and cavanatā, च्युत for cuta "
         "(Rahul 11, ND 8, check 96). cavamāna keeps मरता हुआ / मृत्यू पावणे.")
row("micchācāra", "दुराचार", "गैरवर्तन", "मिथ्याचार", "मिथ्याचार", pc="micchācāra", eh=["मिथ्याचार"], em=["मिथ्याचार"],
    note="Review #19: Rahul 4, ND 3, check 15; गैर- is a Persian loan; मिथ्या is micchā's word. «कामों में मिथ्याचार».")
row("asaññasatta", "संज्ञा-रहित", "संज्ञा नसलेला", "असंज्ञसत्त्व", "असंज्ञसत्त्व", pc="asaññasatta", eh=["असंज्ञ"], em=["असंज्ञ"],
    note="Review #36: the established name (असंज्ञ ND 60, check 82).")

# ---- pi-2 plain wording where it differs from the pi-1 plain (the term list shows the pi-2 plain)
P2PLAIN = {
    "viññāṇa": ("चेतना (as the pi-1 Hindi before 2026-11-27)", "चेतना", "f→m", "f→n",
                "MEANING FIX, both languages: the pi-2 plain renders viññāṇa as चेतना (cetanā's word), the error the pi-1 Hindi "
                "had until 2026-11-27 (also kenaci, review #5). With the sense names (D15b): चक्षुविज्ञान … मनोविज्ञान "
                "(pi-1 «आँख से होने वाला विज्ञान» / «डोळ्याद्वारे होणारे विज्ञान»: back-port)."),
    "vipāka": ("कर्म-फल (रूपी)", "परिणाम (रूप)", "", "", "pi-2 Hindi has कर्म-फल where pi-1 had «कर्म के फल रूपी»; «कर्म-फल रूपी» → "
               "विपाक, and the genitive construction «… कम्म के विपाक रूपी धम्म» is kept (pi-1 review ^1-583)."),
    "paccaya": ("कारण («X के कारण»)", "आधार / मुळे («Xमुळे»)", "", "", "The paṭiccasamuppāda chain of the Paccayākāravibhaṅga: «अविद्या "
                "के प्रत्यय से संस्कार» / «अविद्येच्या प्रत्ययाने संस्कार», as the approved pi-1 text (4-03)."),
    "paṭiccasamuppanna": ("परस्पर-आश्रित (रूप से) उत्पन्न", "परस्परावलंबनाने उत्पन्न झालेला", "", "",
                          "MEANING FIX (Hindi too now): परस्पर ('mutual') is wrong for paṭicca; pi-1 fixed the Marathi."),
    "paṭiccasamuppāda": ("परस्पर-आश्रित उत्पत्ति", "परस्परावलंबी उत्पत्ती", "f→m", "f→m", ""),
    "sakkāyadiṭṭhi": ("स्थायी आत्मा (sakkāya)", "स्वत्व (sakkāya)", "", "", "Only sakkāya in pi-2 (1 entry)."),
}
for _r in R:
    _p = _r["p"].split(" (")[0].split(";")[0].strip()
    if _r["src"] == "pi-1" and _p in P2PLAIN:
        hp, mp, gh, gm, nt = P2PLAIN[_p]
        _r.update(hp=hp, mp=mp, gh=gh or _r["gh"], gm=gm or _r["gm"])
        if nt:
            _r["note"] = nt + " " + _r["note"]

EXTRA_BRACKETS += [("sacca", "सत्य", "सत्य"), ("jhāna", "ध्यान", "ध्यान"),
                   ("vipassanā", "विपश्यना", "विपश्यना"), ("samatha", "शमथ", "शमथ"), ("arahatta", "अर्हत्त्व", "अर्हत्त्व"),
                   ("anupassanā", "अनुपश्यना", "अनुपश्यना"), ("sakadāgāmi", "सकृदागामी", "सकृदागामी"),
                   # review #38: iddhi and padhāna also alone; D15b, D22: the other sense names and domanassa
                   ("iddhi", "ऋद्धि", "ऋद्धी"), ("padhāna", "प्रधान", "प्रधान"), ("sota", "श्रोत्र", "श्रोत्र"),
                   ("ghāna", "घ्राण", "घ्राण"), ("jivhā", "जिह्वा", "जिह्वा"), ("domanassa", "दौर्मनस्य", "दौर्मनस्य")]

# ================================================================ pi-3 (Dhātukathā): new rows (decisions.md D30, D31)
_SRC[0] = "pi-3"   # the pi-3 rows (approved 2026-12-02, re-approved 2026-12-03), carried as they are
SANGAHA_H = ("यहाँ “संग्रह” का अर्थ संकलन नहीं, बल्कि गणना में आना है: कोई धम्म किस स्कन्ध, आयतन या धातु की गणना में आता है "
             "(संगृहीत) और किसकी गणना में नहीं आता (असंगृहीत)।")
SANGAHA_M = ("येथे “संग्रह” म्हणजे संकलन नव्हे, तर गणनेत येणे: एखादा धम्म कोणत्या स्कन्धाच्या, आयतनाच्या किंवा धातूच्या "
             "गणनेत येतो (संगृहीत) आणि कोणत्या गणनेत येत नाही (असंगृहीत).")   # review #13
row("saṅgaha / asaṅgaha; saṅgahita / asaṅgahita (the first method)", "शामिल होना / बाहर होना; शामिल / बाहर",
    "समाविष्ट असणे / बाहेर असणे; समाविष्ट / बाहेर", "संग्रह / असंग्रह; संगृहीत / असंगृहीत", "संग्रह / असंग्रह; संगृहीत / असंगृहीत",
    gh="(infinitive) → m; participles now invariant", gm="n → m; participles now invariant", fn="M", fh=SANGAHA_H, fm=SANGAHA_M,
    fk="hm", fp="saṅgaha", fth="संग्रह", ftm="संग्रह", pc="saṅgaha",
    fr="everyday संग्रह / संगृहीत is 'collection, collected'; here gaṇanasaṅgaha, inclusion in the count "
       "(aṭṭhakathā ^3-8); the readers have not studied this method (profile)",
    eh=["संग्रह", "संगृहीत", "असंगृहीत"], em=["संग्रह", "संगृहीत"],
    note="D30. The counting formula in the locative (review #2; ND «में संगृहीत» 44, «से संगृहीत» 0): «… एक स्कन्ध में, "
         "ग्यारह आयतनों में, ग्यारह धातुओं में संगृहीत / असंगृहीत» / «… एका स्कन्धात, अकरा आयतनांत, अकरा धातूंत संगृहीत / "
         "असंगृहीत»; khandhasaṅgahena «स्कन्धों के संग्रह से» / «स्कन्धांच्या संग्रहाने»; saṅgahaṃ gatā «संगृहीत» (invariant, "
         "both languages, review #15). Spelt with the anusvāra, संग्रह / संगृहीत (ND संग्रह 72, सङ्ग्रह 0), an exception to the "
         "conjunct rule, like सम्बोध्यंग and अष्टांगिक (review #16). The note goes on the first संग्रह or संगृहीत of each chapter. pi-1 saṅgaho «वर्गीकरण» "
         "(rūpasaṅgaho, another sense: the grouping) and pi-2 saṅgahitaṃ «वर्गीकृत» (atītaṃsena saṅgahitaṃ, the same sense) "
         "are back-port questions (decisions.md).")
row("sampayoga / vippayoga; sampayutta / vippayutta (the fourth method)", "(जुड़ना) / अलग होना; जुड़ा / अलग",
    "(जोडले जाणे) / वेगळे असणे; जोडलेला / वेगळा", "सम्प्रयोग / विप्रयोग; सम्प्रयुक्त / विप्रयुक्त",
    "सम्प्रयोग / विप्रयोग; सम्प्रयुक्त / विप्रयुक्त", gh="participles now invariant (जुड़ा / जुड़ी / जुड़े)",
    gm="n → m (विप्रयोग); participles now invariant (जोडलेला …, वेगळा …)", pc="sampayutta",
    eh=["सम्प्रयुक्त", "संप्रयुक्त", "विप्रयुक्त", "सम्प्रयोग", "संप्रयोग", "विप्रयोग"], em=["सम्प्रयुक्त", "विप्रयुक्त"],
    note="D30: the manuals' terms (सम्प्रयुक्त ND 99, check 674; विप्रयुक्त ND 64, check 175; सम्प्रयोग ND 47, check 107), spelt "
         "with the conjunct as सम्प्रजन्य, सम्बोध्यंग. The aṭṭhakathā (^3-8): sampayoga is arising together, ceasing together, "
         "one base, one object. No footnote (the readers know सम्प्रयुक्त from the manuals: चित्त-सम्प्रयुक्त). pi-1 and pi-2 "
         "keep the plain जुड़ा / अलग (never a decided term): a back-port question (decisions.md D30).")
row("Dhātukathā (the title)", "तत्वों पर चर्चा", "तत्त्वांवरील चर्चा", "धातुकथा (धातुओं पर चर्चा)", "धातुकथा (धातूंवरील चर्चा)",
    eh=["धातुकथा"], em=["धातुकथा"],
    note="D31, as D16 «विभङ्ग (विस्तृत विश्लेषण)»: the Pāli title, then the explanation. Same form as the Pāli, so no bracket.")
row("naya, nayamukha (the methods)", "विधि; दृष्टिकोण", "पद्धत; दृष्टिकोन", "नय; नयमुख", "नय; नयमुख",
    gh="f→m (विधि)", gm="f→m (पद्धत)", eh=["नय"], em=["नय"],
    note="D34 (review #12): one word for naya in both languages, the manuals' word (whole word नय ND 66, check 185; विधि ND "
         "29, check 24, an everyday word; पद्धत in Marathi is everyday 'method'); nayamukha «नयमुख», the openings of the "
         "methods (aṭṭhakathā ^3-3 nayānaṃ mukhāni). Same form as the Pāli, so no bracket. pi-1 nayo «विधि» / «पद्धत» "
         "(Catukkanayo …): back-port proposal.")
row("maccu (in jarāmaccu, the summary verses)", "मृत्यु", "मृत्यू", "मृत्यु", "मृत्यू", eh=["मृत्यु"], em=["मृत्यू"],
    note="D33 (review #10): मृत्यु / मृत्यू, so the death link has one word in pi-3 (maraṇa मृत्यु / मृत्यू, mataṃ मृत्यु). "
         "It diverges from pi-2's maccu «मरण» (one entry): back-port recommended. No bracket (the plain everyday word, "
         "kept as the plain has it).")
EXTRA_BRACKETS += [("asaṅgaha", "असंग्रह", "असंग्रह"), ("saṅgahita", "संगृहीत", "संगृहीत"), ("asaṅgahita", "असंगृहीत", "असंगृहीत"),
                   ("vippayutta", "विप्रयुक्त", "विप्रयुक्त"), ("sampayoga", "सम्प्रयोग", "सम्प्रयोग"),
                   ("vippayoga", "विप्रयोग", "विप्रयोग")]

# ================================================================ pi-4 (Puggalapaññatti): the new rows (decisions.md D35-D38)
_SRC[0] = "new"
PANNATTI_H = ("प्रज्ञप्ति: नाम देकर जताना, दिखाना, प्रकट करना और स्थापित करना। इस ग्रंथ में स्कन्ध, आयतन, धातु, सत्य, इन्द्रिय "
              "और व्यक्ति इसी रीति से बताए गए हैं।")
PANNATTI_M = ("प्रज्ञप्ती: नाव देऊन जाणवून देणे, दाखवणे, प्रकट करणे आणि स्थापित करणे. या ग्रंथात स्कन्ध, आयतन, धातू, सत्य, इन्द्रिय "
              "आणि व्यक्ती याच रीतीने सांगितले आहेत.")
row("paññatti (the six paññattis of the mātikā)", "विवरण", "वर्णन", "प्रज्ञप्ति", "प्रज्ञप्ती", gh="n.a. (विवरण m) → f",
    gm="n → f", fn="M", fh=PANNATTI_H, fm=PANNATTI_M, fk="hm", pc="paññatti", fp="paññatti", fth="प्रज्ञप्ति", ftm="प्रज्ञप्ती",
    fr="kept: everyday प्रज्ञप्ति is an official 'notification'; the aṭṭhakathā (^4-4: paññāpanā dassanā pakāsanā, "
       "ṭhapanā nikkhipanā, 'idha ubhayampi vaṭṭati') gives both senses, which the note follows",
    eh=["प्रज्ञप्ति"], em=["प्रज्ञप्ती"],
    note="D35. The six: स्कन्ध-, आयतन-, धातु-, सत्य-, इन्द्रिय-, व्यक्ति-प्रज्ञप्ति; Kittāvatā X-ānaṃ «X की प्रज्ञप्ति में क्या-क्या "
         "आता है» / «X-च्या प्रज्ञप्तीत काय काय येते». pi-1 / pi-2 paññatti «नामकरण» / «वर्णन» (approved) is the synonym in "
         "a list (paññattipatha; dhammānaṃ paññatti), kept there; D35 asks whether to align them.")
row("Puggalapaññatti (the title)", "व्यक्तियों का विवरण", "व्यक्तींचे वर्णन", "पुग्गलपञ्ञत्ति (व्यक्तियों की प्रज्ञप्ति)",
    "पुग्गलपञ्ञत्ति (व्यक्तींची प्रज्ञप्ती)", eh=["पुग्गलपञ्ञत्ति", "पुद्गलप्रज्ञप्ति"], em=["पुग्गलपञ्ञत्ति"],
    note="D35, as D16 «विभङ्ग (विस्तृत विश्लेषण)» and D31: the Pāli title, then the explanation with the approved व्यक्ति "
         "(D36). Same form as the Pāli, so no bracket.")
row("sotāpanna / sakadāgāmī / anāgāmī (the persons)", "धारा में प्रवेश कर चुका / एक बार लौटने वाला / फिर न लौटने वाला",
    "प्रवाहात प्रवेश केलेला / एकदा परतणारा / पुन्हा न परतणारा", "स्रोतापन्न / सकृदागामी / अनागामी",
    "स्रोतापन्न / सकृदागामी / अनागामी", pc="sotāpanna", eh=["स्रोतापन्न", "सकृदागामी", "अनागामी"],
    em=["स्रोतापन्न", "अनागामी"],
    note="D37: the persons of the pi-2 path names (स्रोतापत्ति, सकृदागामी, अनागामी, अर्हत्त्व; अर्हत् from pi-1). Evidence "
         "(Rahul / ND / check): सकृदागामी 2 / 3 / 47, अनागामी 4 / 9 / 106, स्रोतापन्न check 53. No footnote (the readers "
         "know the names; the book defines each). Bracket स्रोतापन्न (सोतापन्न).")
KAYASAKKHI_H = ("कायसाक्षी: जो ध्यान के विमोक्षों का पहले स्पर्श करता है और बाद में निर्वाण का साक्षात्कार करता है। “काय” यहाँ शरीर नहीं, "
                "बल्कि विमोक्ष के साथ उत्पन्न मानसिक धम्मों का समूह (नाम-काय) है।")
KAYASAKKHI_M = ("कायसाक्षी: जो आधी ध्यानाच्या विमोक्षांना स्पर्श करतो आणि नंतर निर्वाणाचा साक्षात्कार करतो. “काय” येथे शरीर नव्हे, "
                "तर विमोक्षासह उत्पन्न होणाऱ्या मानसिक धम्मांचा समूह (नाम-काय) आहे.")
row("kāyasakkhī", "शरीर से साक्षी", "शरीराने साक्षी असलेला", "कायसाक्षी", "कायसाक्षी", fn="M", fh=KAYASAKKHI_H,
    fm=KAYASAKKHI_M, fk="hm", pc="kāyasakkhī",
    fr="kept: the plain's 'body' misleads; the aṭṭhakathā: kāyenāti vimokkhasahajātena nāmakāyena (^4-19); jhānaphassaṃ "
       "paṭhamaṃ phusati, pacchā nirodhaṃ nibbānaṃ sacchikaroti (^4-58)",
    note="D37 (meaning fix: «शरीर से साक्षी» / «शरीराने साक्षी» reads 'witness with the body'). kāyena in the formula "
         "(aṭṭha vimokkhe kāyena phusitvā) keeps «काय»; its gloss now names the nāmakāya (review #11). Hindi wording «विमोक्षों का "
         "पहले स्पर्श» (review #11: not 'the first jhāna'). Placement (fix1): the note goes where कायसाक्षी first appears in "
         "the chapter; the earlier «काय से स्पर्श करके» of samayavimutta / ubhatobhāgavimutta keeps काय, the nāmakāya, without "
         "a note.")
row("saddhānusārī / saddhāvimutta (with dhammānusārī, diṭṭhippatta, paññāvimutta, ubhatobhāgavimutta)",
    "श्रद्धा का अनुसरण करने वाला / श्रद्धा द्वारा मुक्त", "श्रद्धेचे अनुसरण करणारा / श्रद्धेद्वारे मुक्त",
    "श्रद्धानुसारी / श्रद्धाविमुक्त", "श्रद्धानुसारी / श्रद्धाविमुक्त", pc="saddhānusārī",
    eh=["श्रद्धानुसारी", "श्रद्धाविमुक्त", "दृष्टिप्राप्त"], em=["श्रद्धानुसारी"],
    note="D37: the seven noble persons by their established names (ND दृष्टिप्राप्त 4, श्रद्धानुसारी 3). The termbase has "
         "only these two as whole keys; the others are members, now set to the names' parts (review #7): anusārī «अनुसारी», "
         "patto «प्राप्त», bhāga «भाग», vimutto «विमुक्त», and gotra / bhū both «गोत्रभू» (as puthu / janā «पृथग्जन», review "
         "#3). Step 3 writes धम्मानुसारी, दृष्टिप्राप्त, प्रज्ञाविमुक्त, उभतोभागविमुक्त, गोत्रभू, each defined by the book; "
         "anāsavaṃ cetovimuttiṃ paññāvimuttiṃ «… चेतोविमुक्ति, प्रज्ञाविमुक्ति» (review #8).")
row("paccekasambuddha", "एकाकी बुद्ध", "एकट्याने जागृत झालेले बुद्ध", "प्रत्येकबुद्ध", "प्रत्येकबुद्ध", pc="paccekasambuddha",
    eh=["प्रत्येकबुद्ध"], em=["प्रत्येकबुद्ध"],
    note="D37: the established name (Rahul 14, ND 19, plus 20 hyphenated). sammāsambuddha «सम्यक्सम्बुद्ध» and sambuddho "
         "«जागृत बुद्ध» are carried (approved).")
row("uddhaṃsota (akaniṭṭhagāmī)", "ऊपर की धारा", "वरचा प्रवाह", "ऊर्ध्वस्रोत", "ऊर्ध्वस्रोत", pc="uddhaṃsota",
    eh=["ऊर्ध्वस्रोत"], em=["ऊर्ध्वस्रोत"],
    note="D37 (meaning fix: the plain names a stream, the Pāli a person 'whose stream goes upward'). The other anāgāmī "
         "kinds keep their plain descriptive parts (antarā, upahacca, asaṅkhāra / sasaṅkhāra parinibbāyī; parinibbāyī "
         "«पूर्ण निर्वाण पाने वाला» as pi-2's parinibbanti).")
row("Pure Abodes (avihā, atappā, sudassā, sudassī, akaniṭṭhā)", "अविह, अतप, सुदर्श, …, अकनिष्ठ लोक",
    "अविह, अतप्प, सुदस्स, …, अकनिष्ठ लोक", "अविह, अतप्प, सुदस्स, …, अकनिष्ठ लोक", "अविह, अतप्प, सुदस्स, …, अकनिष्ठ लोक",
    note="D37: one list in both languages, the Pāli names as the approved pi-2 Marathi (अतप्प, सुदस्स, सुदस्सी; अकनिष्ठ both).")
row("thera", "वरिष्ठ", "ज्येष्ठ", "स्थविर", "स्थविर", pc="thera", eh=["स्थविर"], em=["स्थविर"],
    note="New (ND 172). Majjhimo, navo keep «मध्यम», «नया» (pi-2 majjhimo «मध्यम»).")
row("methuna", "संभोग", "लैंगिक संबंध", "मैथुन", "मैथुन", eh=["मैथुन"], em=["मैथुन"],
    note="New: the Vinaya term (methunadhamma), as the brahmacariya passages; no bracket (same form).")
row("pabbajjā; pabbajito", "बेघर जीवन; बेघर जीवन में प्रवेश करना", "प्रव्रज्या; प्रव्रज्या घेणे", "प्रव्रज्या; प्रव्रजित",
    "प्रव्रज्या; प्रव्रज्या घेतलेला", pc="pabbajjā", eh=["प्रव्रज्या", "प्रव्रजित"], em=["प्रव्रज्या"],
    note="D39 HI प्रव्रज्या (Marathi had it); D46 (review #23) HI pabbajito प्रव्रजित, one family (pi-2 approved HI «गृहत्यागी»: back-port); MR pabbajito keeps pi-2's «प्रव्रज्या घेतलेला».")
row("ekaka- … dasaka-puggalapaññatti (chapter and mātikā titles)", "एकल / दो-दो … दस-दस प्रकार", "एकेक / दोन-दोन … दहा-दहा प्रकार",
    "एकल / दो-दो … दस-दस प्रकार", "एकेक / दोन-दोन … दहा-दहा प्रकार",
    note="D38: kept as the plain has them (the pi-1 / pi-2 «दो-दो के वर्गीकरण» / «दुहेरी गट» are the Dhs / Vibh mātikā "
         "classes, another thing). uddeso «रूपरेखा» / «रूपरेषा» (D32).")
EXTRA_BRACKETS += [("sakadāgāmī", "सकृदागामी", "सकृदागामी"), ("anāgāmī", "अनागामी", "अनागामी"),
                   ("saddhāvimutta", "श्रद्धाविमुक्त", "श्रद्धाविमुक्त")]
# fix1 (review-terms.md #10): the missing bracket rows
EXTRA_BRACKETS += [("arahanta", "अर्हत्", "अर्हत"), ("paññāvimutta", "प्रज्ञाविमुक्त", "प्रज्ञाविमुक्त"),
                   ("ubhatobhāgavimutta", "उभतोभागविमुक्त", "उभतोभागविमुक्त"), ("diṭṭhippatta", "दृष्टिप्राप्त", "दृष्टिप्राप्त"),
                   ("sammāsambuddha", "सम्यक्सम्बुद्ध", "सम्यक्सम्बुद्ध"), ("akaniṭṭha", "अकनिष्ठ", "अकनिष्ठ")]
# fix1 (review-terms.md #12): the sekkha note in a person wording, for pi-4 (footnote_alt; the approved text stays)
FOOTNOTE_ALT = {"hi": {"sekkha / asekkha": "शैक्ष: मार्ग या फल में स्थित वह आर्य जो अभी सीख रहा है; अशैक्ष: अर्हत्, जिसका सीखना पूरा हो चुका।"},
                "mr": {"sekkha / asekkha": "शैक्ष: मार्गात किंवा फळात स्थित, अजून शिकत असलेला आर्य; अशैक्ष: अर्हत, ज्याचे शिकणे पूर्ण झाले आहे."}}

# ---- fix1 decisions (decisions.md D40-D49): forms that change a pi-1 / pi-2 approved form, or new review terms
row("natthi (the nihilist view)", "व्यर्थ और नहीं", "व्यर्थ", "नहीं", "नाही",
    note="D40 (review #1, major): pi-1's approved form for this same line; each member «… नहीं है» / «… नाही». pi-2's «व्यर्थ» "
         "fits only the first three members: back-port (pi1-pi2-pi3-backport-proposal.md).")
row("vinaya", "अनुशासन", "शिस्त", "विनय", "विनय", gh="n.a. (m → m)", gm="f → m", eh=["विनय"], em=["विनय"],
    note="D41: every pi-4 use is the Buddha's discipline (dhammavinaya, pavedito vinayo); evidence ND 102, Rahul 96, Ketkar 67. "
         "pi-2 approved अनुशासन / शिस्त (vinaye): back-port. Same form as the Pāli, no bracket.")
row("sambuddha", "जागृत बुद्ध; बुद्ध", "जागृत बुद्ध; जागृत झालेले बुद्ध", "सम्बुद्ध", "सम्बुद्ध", eh=["सम्बुद्ध"], em=["सम्बुद्ध"],
    note="D42: one form for sambuddho / sambuddhā / sambuddha (the review); pi-2 approved sambuddho «जागृत बुद्ध»: back-port.")
row("brahmacariya / abrahmacariya", "पवित्र जीवन / अपवित्र जीवन", "पवित्र जीवन / अपवित्र जीवन", "ब्रह्मचर्य / अब्रह्मचर्य",
    "ब्रह्मचर्य / अब्रह्मचर्य", gh="n.a. (n.a. → n)", gm="n.a. → n", eh=["ब्रह्मचर्य"], em=["ब्रह्मचर्य"],
    note="D43: pi-4 uses it with abrahmacariya and methuna, 'celibacy' (Rahul 21). pi-2 approved HI «पवित्र जीवन», MR "
         "ब्रह्मचर्य: back-port the Hindi.")
row("pamāda", "लापरवाही", "निष्काळजीपणा", "प्रमाद", "प्रमाद", gh="f → m", gm="m → m", eh=["प्रमाद"], em=["प्रमाद"],
    note="D44: the Hindi plain is a Persian loan (ND 15, Rahul 15 for प्रमाद). pi-2 approved HI «लापरवाही»: back-port.")
# D45 (review #21): sammatta सम्यक्त्व is the existing micchatta / sammatta row; no second row
row("niyata / aniyata (persons)", "निश्चित नियति वाला", "निश्चित भवितव्य असलेला", "नियत (निश्चित गति वाला)",
    "नियत (निश्चित गती असलेला)", eh=["नियत", "अनियत"], em=["नियत"],
    note="D47 (review #22, fix1): the aṭṭhakathā ^4-40 reads niyata as fixed destiny (nirayassa atthāya niyatattā niyatā; the "
         "rest anibaddhagatikā), so the plain's 'fate' was not wrong; «निश्चित व्यक्ति» would read 'a particular person'. ND "
         "नियत 128, अनियत 42. aniyato (no pi-4 entry) «अनियत (अनिश्चित गति वाला)». pi-2 approved «निश्चित» / «अनिश्चित»: back-port.")
row("anukampā", "करुणा", "करुणा", "अनुकम्पा", "अनुकम्पा", eh=["अनुकम्पा", "अनुकंपा"], em=["अनुकम्पा", "अनुकंपा"],
    note="D48 (review, missing decision): one word in both languages, kept apart from karuṇā करुणा; Rahul 4, ND 2 (सहानुभूति "
         "1 / 1). pi-1 approved HI सहानुभूति, MR अनुकंपा: back-port to every book (conjunct spelling, profile).")
row("sallekha", "त्याग-वृत्ति", "वासना छाटणे", "संलेख", "संलेख", note="D49 (review #24): one form in both; effacement of the "
    "defilements, not only of lust (the Marathi plain narrowed it). No approved form.")


# ---- where a row (or a footnote name of pi-1-std-terms/footnotes-*.tsv) occurs in pi-2: a pattern on the Pāli text
OCC = {
    "dhamma (phenomena; also the mind-object, the Teaching, the title)": r"dhamm",
    "mano (and mana- in compounds)": r"\bmano|manindriy|manodhāt|manoviññ|manasā\b",
    "mānasa": r"\bmānas",
    "ekaggatā (cittassekaggatā)": r"ekaggat",
    "rūpa (matter)": r"rūp",
    "sati": r"\bsati\b|satindriy|sammāsati|satipaṭṭhān|satisambojjh|satimā",
    "indriya (the 22 faculties)": r"ndriy",
    "X-indriya compounds (saddhindriya …); jīvitindriya": r"saddhindriy|vīriyindriy|jīvitindriy",
    "hiri": r"(?<!a)hir[iī]", "ottappa": r"(?<!an)ottapp",
    "alobha / adosa / amoha": r"\balobh|\bados|\bamoh",
    "abhijjhā / anabhijjhā": r"abhijjh", "byāpāda / abyāpāda": r"byāpād",
    "bhava": r"bhava(?![tn])|bhavo|bhavaṃ", "hetu": r"het[uū]",
    "gantha (kāyagantha)": r"ganth", "yoga": r"\byog|ayog", "thīna (CS thina)": r"thīn|\bthin",
    "issā": r"\bissā|issuk", "paṭigha (aversion)": r"paṭighānusay|paṭighasaṃyojan|\bpaṭigh[aoā]",
    "sīla; sīlabbataparāmāsa; sīlabbatupādāna; sīlena suddhi": r"sīl",
    "viññāṇañcāyatana, ākiñcaññāyatana (the formless spheres)": r"viññāṇañc|ākiñcañ",
    "upādā(ya) rūpa": r"upādā rūp|upādāya", "nāma (nāmarūpa)": r"\bnāma\b|nāmarūp",
    "sekkha / asekkha": r"sekkh", "(sam)bojjhaṅga": r"bojjhaṅg",
    "micchā / sammā; micchatta / sammatta": r"micch|sammā",
    "sañcetanā, cetayitatta": r"sañcetan|cetayitatt", "kusalatā, kosalla (skill)": r"kusalat|kosall",
    "paccavekkhaṇā": r"paccavekkh",
    # footnote names (pi-1-std-terms/footnotes-*.tsv, column pali)
    "sīlabbataparāmāsa": r"sīlabbataparāmās", "sīlabbatupādāna": r"sīlabbatupādān", "sekkha / asekkha ": r"sekkh",
    # new rows
    "anupassanā (kāyānupassanā …)": r"anupass(?:an|ī)", "cetovimutti; vimutti": r"vimutti", "māna; atimāna, mānātimāna":
        r"\bmān(?:o|ā|aṃ|a)\b|ātimān|mānānusay", "vipariyāsa (vipallāsa)": r"vipariyās|vipallās",
    "vihiṃsā / avihiṃsā; nekkhamma": r"vihiṃs|nekkhamm", "sammappadhāna; padhāna": r"padhān",
    "iddhipāda; iddhi": r"iddhipād", "sotāpatti / sakadāgāmi / anāgāmi / arahatta": r"sotāpatt|sakadāgām|anāgām|arahatt",
    "paṭisambhidā (attha-, dhamma-, nirutti-, paṭibhāna-)": r"paṭisambhid",
    # 2026-11-30 rows
    "cakkhu, sota, ghāna, jivhā, kāya (the sense faculties)": r"cakkhu|\bsot(?!āpatt|āpann)|ghān|jivh|kāy",
    "Vibhaṅga (the title)": r"vibhaṅg", "dhammavicaya (in the sambojjhaṅga)": r"dhammavicay",
    "sato, satimā; sampajāno; samāhita / asamāhita; aṭṭhaṅgika": r"\bsato\b|satimā|sampajān|samāhit|aṭṭhaṅgik",
    "cuti, cavanatā, cuta": r"\bcut[io]\b|cavanat", "agati": r"[aā]gati",
    "sasaṅkhārika (sasaṅkhāra / asaṅkhāra, prompted)": r"\b(?:a|sa)saṅkhār",
    # pi-3 rows
    "saṅgaha / asaṅgaha; saṅgahita / asaṅgahita (the first method)": r"saṅgah",
    "sampayoga / vippayoga; sampayutta / vippayutta (the fourth method)": r"sampayo|sampayut|vippayo|vippayut",
    "Dhātukathā (the title)": r"dhātukath", "saṅgaha": r"saṅgah",
    "naya, nayamukha (the methods)": r"\bnay[ao]|nayamukh", "maccu (in jarāmaccu, the summary verses)": r"maccu",
}
# pi-4: footnote names whose plain pattern meets another word in pi-4 (sacchikiriyā, kissa hetu, upādāya 'with reference
# to', appaccaya, gilānapaccaya): only the technical sense counts
OCC.update({"kiriya": r"kiriyābyākat|kiriyāhetuk|kiriyamanodhāt|\bkiriyā\b", "hetu": r"\bhetupaccay|sahetuk|ahetuk|\bhetū\b|hetuyo",
            "upādā(ya) rūpa": r"upādā rūp|upādārūp|upādāya rūp", "paccaya": r"paccayo\b|paccayena|paccayā\b|paccayānaṃ|paccayat",
            "paññatti (the six paññattis of the mātikā)": r"paññatti", "Puggalapaññatti (the title)": r"puggalapaññatti",
            "sotāpanna / sakadāgāmī / anāgāmī (the persons)": r"sotāpann|sakadāgām|anāgām",
            "kāyasakkhī": r"kāyasakkh", "paññatti": r"paññatti", "uddhaṃsota (akaniṭṭhagāmī)": r"uddhaṃsot",
            "Pure Abodes (avihā, atappā, sudassā, sudassī, akaniṭṭhā)": r"avih|atapp|sudass|akaniṭṭh",
            "pabbajjā; pabbajito": r"pabbaj", "ekaka- … dasaka-puggalapaññatti (chapter and mātikā titles)": r"puggalapaññatti",
            "saddhānusārī / saddhāvimutta (with dhammānusārī, diṭṭhippatta, paññāvimutta, ubhatobhāgavimutta)": r"saddhānusār|saddhāvimutt",
            "paccekasambuddha": r"paccekasambuddh|paccekabuddh"})
_PALI = None


def _text():
    global _PALI
    if _PALI is None:
        here = pathlib.Path(__file__).resolve().parent
        _PALI = (here.parents[3] / "1-SOURCES/Text/pi-4.md").read_text(encoding="utf-8").lower()
    return _PALI


def occ_rx(name):
    if name in OCC:
        return OCC[name]
    first = re.split(r"[ ,;/(]", name.strip())[0]
    return re.escape(first[:-1] if len(first) > 4 else first)


def occurrences(name):
    """occurrences of the row's (or footnote name's) Pāli in the pi-2 text"""
    return len(re.findall(occ_rx(name), _text()))


def occurs(name):
    return occurrences(name) > 0
