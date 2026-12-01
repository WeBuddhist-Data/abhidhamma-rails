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
FIX = {
    # agreement the rules cannot see (the participle after a feminine head)
    ("hi", "dhātudvayaṃ"): [(": धातु दो प्रकार का}", ": धातु दो प्रकार की}")],
    # dhamma implied by the plain (no dhamma in the key)
    ("hi", "sārammaṇārammaṇā"): [(": आलम्बन वाली परिघटनाओं को आलम्बन बनाने वाला}", ": आलम्बन वाले धम्मों को आलम्बन बनाने वाला}")],
    ("mr", "pahātabbahetuko"): [(": सोडली जाणारी हेतू असलेला}", ": सोडले जाणारे हेतू असलेला}")],
    ("mr", "sārammaṇārammaṇā"): [(": आलम्बन असलेल्या घटनांना आलम्बन करणारा}", ": आलम्बन असलेल्या धम्मांना आलम्बन करणारा}")],
    ("mr", "anārammaṇārammaṇā"): [(": आलम्बन नसलेल्या घटनांना आलम्बन करणारा}", ": आलम्बन नसलेल्या धम्मांना आलम्बन करणारा}")],
    # two coordinated nouns of different gender: masculine (Hindi) / neuter (Marathi) plural participle
    ("hi", "kāmasahagatā saññāmanasikārā"): [("के साथ होने वाली संज्ञा और मनस्कार}", "के साथ होने वाले संज्ञा और मनस्कार}")],
    ("mr", "kāmasahagatā saññāmanasikārā"): [("सह असलेली संज्ञा व मनस्कार}", "सह असलेले संज्ञा व मनस्कार}")],
    ("hi", "saṅkhāraṃ"): [("any conditioned thing (accusative sg.): निर्मित परिघटना}", "any conditioned thing (accusative sg.): संस्कार}")],
    ("mr", "parihāniyā"): [(": ऱ्हासाकडे नेणाऱ्या घटना}", ": ऱ्हासाकडे नेणारे धम्म}")],
    ("mr", "rūpīnaṃ"): [(": भौतिक घटना}", ": भौतिक धम्म}")],
    ("mr", "dvayaṃ"): [(": दोन तत्त्वे}", ": दोन धातू}")],
    ("mr", "anuseti"): [(": सुप्त प्रवृत्ती जडून राहणे}", ": सुप्त राहणे}")],      # 'lies latent', as the Hindi «सोया रहना»
    ("mr", "cuti"): [(": निघून जाणे}", ": च्युती}")],      # review #29: च्युती throughout (pi-1 मृत्यू: back-port)
    # pi-2 meaning fixes (summary.md, "Meaning errors")
    ("hi", "upādinnā"): [("(feminine or pl. participle): कर्म से उत्पन्न}",
                          "(feminine or pl. participle): कर्म से उत्पन्न; taken up, grasped as one's own, kamma-born or not, in the ajjhatta definitions ^2-4, ^2-10, ^2-16, ^2-22, ^2-28 and the element definitions ^2-173–^2-177 (aṭṭhakathā ^2-190, ādinnaggahitaparāmaṭṭhavasena) (participle): ग्रहण किया हुआ}")],
    ("mr", "upādinnā"): [("(feminine or pl. participle): कर्मामुळे निर्माण झालेला}",
                          "(feminine or pl. participle): कर्मामुळे निर्माण झालेला; taken up, grasped as one's own, kamma-born or not, in the ajjhatta definitions ^2-4, ^2-10, ^2-16, ^2-22, ^2-28 and the element definitions ^2-173–^2-177 (aṭṭhakathā ^2-190, ādinnaggahitaparāmaṭṭhavasena) (participle): ग्रहण केलेला}")],
    ("hi", "khandhassa"): [(": स्कन्ध}", ": पुंज}")],      # only in dukkhakkhandhassa in pi-2 (pi-1 ^1-1343, review6)
    ("mr", "khandhassa"): [("{of an aggregate (genitive sg.): स्कन्ध}",
                            "{of a mass, in dukkhakkhandhassa 'of the whole mass of suffering' (genitive sg.): पुंज}")],
    ("mr", "saṅkapparāgo"): [(": हे इंद्रियसुख}", ": संकल्प व आसक्ती}")],   # 'hē indriyasukh' is not in the Pāli
    ("hi", "Sakkāya"): [("{the existing body, the personality taken as a lasting self (compound member):",
                         "{the existing personality, the five groups regarded in terms of a self (compound member):")],
    ("mr", "Sakkāya"): [("{the existing body, the personality taken as a lasting self (compound member):",
                         "{the existing personality, the five groups regarded in terms of a self (compound member):")],
    ("hi", "anāsevanā"): [(": निरंतर सेवन न करना}", ": निरंतर आचरण न करना}")],   # pi-1 āsevanā «निरंतर आचरण»
    ("mr", "anāsevanā"): [(": सेवन न करणे}", ": सतत आचरण न करणे}")],           # pi-1 āsevanā «सतत आचरण»
    ("mr", "mudito"): [(": इतरांच्या सुखातील आनंद}", ": आनंदित}")],   # 'glad' (the Hindi प्रसन्न), not muditā
    ("mr", "bhikkhā"): [(": भिक्षू}", ": भिक्षा}")],   # alms, not the monk (the Hindi भिक्षा)
    ("mr", "nāmapaccayā"): [(": नामच्या प्रत्ययाने}", ": नामाच्या प्रत्ययाने}")],
    # sīla: the 'rules' sense keeps नियम (pi-1 review #6, the pi-1 FIX of the same entry)
    ("mr", "Sīla"): [("precepts and rites, in sīlabbata 'adherence to rites and rituals' (compound member): नियम}",
                      "rules and observances, in sīlena suddhi, vatena suddhi, sīlabbatena suddhi (the compound sīlabbata is "
                      "शीलव्रत) (compound member): नियम}")],
    ("hi", "anārammaṇārammaṇā"): [(": आलम्बन से रहित परिघटनाओं को आलम्बन बनाने वाला}", ": आलम्बन से रहित धम्मों को आलम्बन बनाने वाला}")],
    # ---------------------------------------------------------------- review-terms.md corrections (2026-11-30, "Yes, apply all")
    # #5 viññāṇa is never चेतना
    ("hi", "kenaci"): [(": किसी एक प्रकार की चेतना}", ": किसी एक प्रकार के विज्ञान से}")],
    ("mr", "kenaci"): [(": कोणत्यातरी चेतनेने}", ": कोणत्यातरी विज्ञानाने}")],
    # #6 samuppāda is समुत्पाद, never 'mutual' or उत्पत्ति
    ("hi", "samuppādavāro"): [(": उत्पत्ति का खंड}", ": समुत्पाद का खंड}")],
    ("mr", "samuppādavāro"): [(": परस्परावलंबी उत्पत्तीचा विभाग}", ": समुत्पादाचा विभाग}")],
    # #7, #8 Marathi meaning errors
    ("mr", "vītarāgo"): [(": आसक्ती}", ": आसक्तीरहित}")],
    ("mr", "pīta"): [(": प्यायलेला}", ": पिवळा}")],
    # #11
    ("mr", "sambojjhaṅgaṃ bhāveti"): [(": जागृतीच्या अंगाची साधना करणे}", ": सम्बोध्यंगाची साधना करणे}")],
    # #13 rūpī «रूप वाला» (pi-1)
    ("hi", "arūpī"): [(": भौतिक रूप से रहित}", ": रूप से रहित}")],
    ("mr", "Rūpī"): [(": भौतिक}", ": रूप असलेला}")],
    ("mr", "arūpī"): [(": भौतिक रूप नसलेला}", ": रूप नसलेला}")],
    # #15 gāminī with paṭipadā / paññā is feminine; the fourth truth «दुःखनिरोधगामिनी प्रतिपदा» (D15a)
    ("hi", "gāminiṃ"): [(": की ओर ले जाने वाला}", ": की ओर ले जाने वाली}")],
    ("hi", "apacayagāminī"): [(": संचय घटाने की ओर ले जाने वाला}", ": संचय घटाने की ओर ले जाने वाली}")],
    ("hi", "ācayagāminī"): [(": संचय की ओर ले जाने वाला}", ": संचय की ओर ले जाने वाली}")],
    ("hi", "gāmī"): [('{leading to, going toward, in ācayagāmi and dukkhanirodhagāminī (compound final): ', '{leading to, going toward, in ācayagāmī and apacayagāmī (compound final, masculine): '), ("की ओर ले जाने वाला}", "की ओर ले जाने वाला; leading to, in dukkhanirodhagāminī paṭipadā, the fourth noble truth (compound final, feminine): गामिनी}")],
    ("mr", "gāmī"): [('{leading to, going toward, in ācayagāmi and dukkhanirodhagāminī (compound final): ', '{leading to, going toward, in ācayagāmī and apacayagāmī (compound final, masculine): '), (": जाणारा}", ": जाणारा; leading to, in dukkhanirodhagāminī paṭipadā, the fourth noble truth (compound final, feminine): गामिनी}")],
    # #16
    ("hi", "ārabbha"): [(": लेकर}", ": आलम्बन बनाकर}")],
    # #17 the approved pi-1 forms (chandatā: D21 छन्द)
    ("hi", "chandatā"): [(": लगन}", ": छन्द}")],
    ("hi", "maññanā"): [(": मान लेना}", ": अपने को कुछ मानना}")],
    ("hi", "maññitattaṃ"): [(": मान चुका होना}", ": अपने को कुछ मान बैठना}")],
    ("hi", "āghāto"): [(": आक्रोश}", ": रोष}")],
    ("hi", "āghāto jāyati"): [(": आक्रोश उत्पन्न होना}", ": रोष उत्पन्न होना}")],
    # #18 'there is not' (pi-1)
    ("hi", "Natthi"): [(": व्यर्थ}", ": नहीं}")],
    # #20 members the Marathi plain lost
    ("mr", "abhijjhādomanassa"): [(": अभिध्या}", ": अभिध्या व दौर्मनस्य}")],
    ("mr", "samannāgataṃ iddhipādaṃ"): [(": युक्त}", ": युक्त ऋद्धिपाद}")],
    ("mr", "vīmaṃsādhipateyyaṃ"): [(": प्रमुख असलेला}", ": परीक्षण प्रमुख असलेला}")],
    ("mr", "uppannassa satisambojjhaṅgassa"): [(": स्मृती-सम्बोध्यंग}", ": उत्पन्न झालेले स्मृती-सम्बोध्यंग}")],
    ("mr", "upekkhāsambojjhaṅgassa uppādo"): [(": उपेक्षा-सम्बोध्यंग}", ": उपेक्षा-सम्बोध्यंग उत्पन्न होणे}")],
    ("mr", "satisambojjhaṅgassa uppādo"): [(": स्मृती-सम्बोध्यंग}", ": स्मृती-सम्बोध्यंग उत्पन्न होणे}")],
    ("mr", "paṭipadaṃ dandhābhiññaṃ"): [(": मंद अभिज्ञेची}", ": मंद अभिज्ञेची प्रतिपदा}")],     # same kind: paṭipadā lost
    # (same kind, review #35: the Marathi agati entries lost the cause, the Hindi has «X के कारण अनुचित गति»)
    ("mr", "Chandāgatiṃ"): [(": चुकीच्या वाटेने जाणे}", ": छन्दामुळे अयोग्य गती}")],
    ("mr", "dosāgatiṃ"): [(": चुकीच्या वाटेने जाणे}", ": द्वेषामुळे अयोग्य गती}")],
    ("mr", "mohāgatiṃ"): [(": चुकीच्या वाटेने जाणे}", ": मोहामुळे अयोग्य गती}")],
    ("mr", "bhayāgatiṃ"): [(": चुकीच्या वाटेने जाणे}", ": भयामुळे अयोग्य गती}")],
    # #21
    ("mr", "kāmacchandassa uppādo"): [(": उत्पन्न न झालेला कामच्छन्द}", ": कामच्छन्द उत्पन्न होणे}")],
    # #22 one formula, one form
    ("mr", "kāyānupassī"): [(": शरीराची अनुपश्यना करणे}", ": शरीराची अनुपश्यना करणारा}")],
    ("mr", "dhammānupassī"): [(": धम्मांची अनुपश्यना करणे}", ": धम्मांची अनुपश्यना करणारा}")],
    ("mr", "cittānupassī viharati"): [(": चित्ताची अनुपश्यना करणारा}", ": चित्ताची अनुपश्यना करत राहणे}")],
    # #23
    ("mr", "muditāyanā"): [(": मुदिता घेणे}", ": मुदित होणे}")],
    ("mr", "muditāyitattaṃ"): [(": मुदिता घेतलेली स्थिती}", ": मुदितायुक्त स्थिती}")],
    ("mr", "muditāsahagatena"): [(": मुदितेसह असलेली}", ": मुदितेसह असलेला}")],
    ("mr", "muditāsahagataṃ"): [(": मुदितेसह असलेली}", ": मुदितेसह असलेला}")],
    # #24 kiriyā is not kamma
    ("hi", "kiriyā"): [("(noun): कर्म}", "(noun): करना}")],
    # #25
    ("hi", "kusalākusalānaṃ dhammānaṃ vipākā"): [(": कुशल और अकुशल कम्म के विपाक रूपी धम्म}", ": कुशल और अकुशल धम्मों के विपाक}")],
    # #26 धम्म m (the Hindi had the same slip)
    ("hi", "saddhammaṃ"): [(": सच्ची धम्म}", ": सच्चा धम्म}")],
    ("mr", "saddhammaṃ"): [(": खरी धम्म}", ": खरा धम्म}")],
    # #27
    ("hi", "Sammappadhānavibhaṅgo"): [(": सम्यक प्रधान का विश्लेषण}", ": सम्यक प्रधानों का विश्लेषण}")],
    # #28 an implicit citta is चित्त, not मन (Kāmāvacarakusalābyākate paññā: the same slip)
    ("hi", "kusalato"): [(": कुशल मन}", ": कुशल चित्त}")],
    ("hi", "bhūmīsu kusalābyākate paññā"): [("अव्याकृत मन में प्रज्ञा}", "अव्याकृत चित्त में प्रज्ञा}")],
    ("hi", "Kāmāvacarakusalābyākate paññā"): [("अव्याकृत मन में प्रज्ञा}", "अव्याकृत चित्त में प्रज्ञा}")],
    ("hi", "rūpāvacarārūpāvacarakusalābyākate"): [("अव्याकृत मन}", "अव्याकृत चित्त}")],
    # #29 cuti: च्युति / च्युती throughout (pi-1 मरना / मृत्यू: back-port)
    ("hi", "cuti"): [(': गुज़र जाना}', ": च्युति}")],
    ("hi", "cavanatā"): [(': गुज़र जाने की अवस्था}', ": च्युति}")],
    ("hi", "cuto"): [(": जीवन पूरा करना}", ": च्युत}")],
    ("mr", "cavanatā"): [(": निघून गेलेली स्थिती}", ": च्युती}")],
    ("mr", "cuto"): [(": मृत्यू पावणे}", ": च्युत}")],
    # #33 diṭṭhigata as the Hindi (pi-1 «चुकीचे मत»: back-port)
    ("mr", "diṭṭhigatānaṃ pahānāya"): [(": चुकीची मते सोडणे}", ": दृष्टींमध्ये अडकणे सोडणे}")],
    ("mr", "diṭṭhigatānaṃ"): [(": चुकीचे मत}", ": दृष्टींमध्ये अडकणे}")],
    ("mr", "diṭṭhigataṃ"): [(": चुकीचे मत}", ": दृष्टींमध्ये अडकणे}")],
    # #34 sañcetanā is संचेतना
    ("hi", "manosañcetanāhāro"): [(": मानसिक चेतना रूपी आहार}", ": मनःसंचेतना रूपी आहार}")],
    ("mr", "manosañcetanāhāro"): [(": मानसिक चेतनेचा आहार}", ": मनःसंचेतनेचा आहार}")],
    # #36
    ("hi", "asaññasattānaṃ"): [(": संज्ञा-रहित}", ": असंज्ञसत्त्व}")],
    ("mr", "asaññasattānaṃ"): [(": संज्ञा नसलेला}", ": असंज्ञसत्त्व}")],
    # #40
    ("mr", "jīvitindriyassupacchedo"): [(": जीवनशक्तीच्या इंद्रियाचा विच्छेद}", ": जीवितेन्द्रियाचा विच्छेद}")],
    # #41 धम्म in every sense (the Hindi had the same plain words)
    ("hi", "abbhutadhammaṃ"): [(": अद्भुत घटनाओं के वर्णन}", ": अद्भुत धम्म}")],
    ("mr", "abbhutadhammaṃ"): [(": अद्भुत घटनांचे वर्णन}", ": अद्भुत धम्म}")],
    ("hi", "asaddhammā"): [(": बुरा गुण}", ": असद्धम्म}")],
    ("mr", "asaddhammā"): [(": खऱ्या शिकवणीच्या विरुद्ध असलेल्या गोष्टी}", ": असद्धम्म}")],
    # #3 (Marathi compound final of mānātimāna)
    ("mr", "ātimāno"): [(": मानातिमान}", ": अतिमान}")],
    # D21 / D22 agreement and leftovers the rules cannot reach
    ("mr", "kāmo"): [(": इच्छा}", ": काम}")],
    ("mr", "gehasitāni domanassāni"): [(": गृहस्थजीवनाशी जोडलेल्या दौर्मनस्य}", ": गृहस्थजीवनाशी जोडलेले दौर्मनस्य}")],
    ("mr", "vigatābhijjhena cetasā"): [(": हव्यासरहित चित्ताने}", ": अभिध्यारहित चित्ताने}")],
    ("mr", "vigatābhijjhena"): [(": हव्यासरहित}", ": अभिध्यारहित}")],
    # found by the extended check_std.py (leftovers and collisions)
    ("mr", "gatāni"): [(": चुकीची मते}", ": दृष्टींमध्ये अडकणे}")],                     # #33, as diṭṭhigataṃ
    ("mr", "guṇesu"): [(": इंद्रियसुखांचे विषय}", ": कामगुण}")],                          # D21
    ("mr", "guṇehi"): [(": इंद्रियसुखांचे विषय}", ": कामगुण}")],
    ("mr", "pātabyataṃ āpajjati"): [(": इंद्रियसुखांच्या उपभोगात गुंततो}", ": कामांच्या उपभोगात गुंततो}")],
    ("mr", "rūpataṇhā"): [("सूक्ष्म भौतिक अस्तित्वाची तृष्णा", "सूक्ष्म भौतिक लोकाची तृष्णा")],      # as the Hindi; bhava is भव
    ("mr", "mānana"): [(": मान}", ": आदर}")],             # मान is māna's word (one term list; the Hindi आदर)
    ("mr", "appatisso"): [(": मान न ठेवणारा}", ": आदर न ठेवणारा}")],
}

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
    ("शीलव्रत-उपादान", "शीलव्रतोपादान"),
]
GLOBAL = {
    "hi": COMMON + [(GALAT, "मिथ्या")],
    "mr": COMMON,
}

# ---------------------------------------------------------------- 2026-12-01: after every other rule (the final line)
SYNC = {
    # ---- 2026-12-01: the termbase brought in line with the corrected Hindi text (termbase-fix-brief.md; the user: "keep going");
    # the loans the text replaced (hi/loans.py), D15b, D26, sammā, the Natthi choice of step-6 major #7, adhipati (step-6 major #8);
    # the same decisions in the Marathi where its entry has the same lag (Natthi «व्यर्थ», the tatsama also current in Marathi)
    ("hi", "surā"): [(": शराब}", ": सुरा}")],
    ("hi", "surāmerayamajjapamādaṭṭhānā veramaṇī"): [(": लापरवाही का कारण बनने वाली शराब मदिरा और नशीली वस्तुओं से दूर रहना}", ": लापरवाही का कारण बनने वाली सुरा मदिरा और नशीली वस्तुओं से दूर रहना}")],
    ("hi", "bhesajja"): [(": दवा}", ": औषधि}")],
    ("hi", "nibbatti"): [(": पैदा होना}", ": निष्पन्न होना}")],
    ("hi", "abhinibbatti"): [(": पूरी तरह पैदा होना}", ": पूरी तरह निष्पन्न होना}")],
    ("hi", "abhinibbati"): [(": पूरी तरह पैदा होना}", ": पूरी तरह निष्पन्न होना}")],
    ("hi", "nibbatteti"): [(": पैदा करना}", ": उत्पन्न करना}")],
    ("hi", "sahassaṃ"): [(": हज़ार}", ": सहस्र}")],
    ("hi", "sahassampi"): [(": हज़ार … भी}", ": सहस्र … भी}")],
    ("hi", "sahassāni"): [(": हज़ार}", ": सहस्र}")],
    ("hi", "kappasahassāni"): [(": हज़ार कल्प}", ": सहस्र कल्प}")],
    ("hi", "Kappasahassaṃ"): [(": हज़ार कल्प}", ": सहस्र कल्प}")],
    ("hi", "aṅgaṇāni"): [(": दाग़}", ": मल}")],
    ("hi", "aṅgaṇaṃ"): [(": दाग़}", ": मल}")],
    ("hi", "Nemittikatā"): [(": इशारेबाज़ी}", ": संकेत करना}")],
    ("hi", "Pantesu"): [(": दूर-दराज़}", ": दूरस्थ}")],
    ("hi", "paḷāso"): [(": बराबरी की होड़}", ": समानता की होड़}")],
    ("hi", "yugaggāho"): [(": बराबरी पर अड़ना}", ": समानता पर अड़ना}")],
    ("hi", "akammañño"): [(": काम के लायक़ नहीं}", ": काम के योग्य नहीं}")],
    ("hi", "maccu"): [(": मौत}", ": मरण}")],
    ("hi", "jīvhindriya"): [(": जीभ-इन्द्रिय}", ": जिह्वेन्द्रिय}")],
    ("hi", "sammattaṃ"): [(": सही}", ": सम्यक}")],
    ("hi", "sammaggatā"): [(": सही मार्ग पर पहुँचा हुआ}", ": सम्यक मार्ग पर पहुँचा हुआ}")],
    ("hi", "diṭṭhisampanno"): [(": सही दृष्टि से संपन्न}", ": सम्यक दृष्टि से संपन्न}")],
    ("hi", "diṭṭhisampanno puggalo"): [(": सही दृष्टि से संपन्न व्यक्ति}", ": सम्यक दृष्टि से संपन्न व्यक्ति}")],
    ("hi", "paridevo"): [(": विलाप}", ": परिदेव}")],
    ("hi", "Natthi"): [(": नहीं}", ": व्यर्थ}")],
    ("hi", "ādīnava"): [(": ख़तरा}", ": संकट}")],
    ("hi", "chadanaṃ"): [(": पर्दा}", ": आच्छादन}")],
    ("hi", "anuttānīkammaṃ"): [(": साफ़-साफ़ न बताना}", ": स्पष्ट न बताना}")],
    ("hi", "pāribhaṭayatā"): [(": आया की तरह खुशामद करना}", ": आया की तरह चाटुकारिता करना}")],
    ("hi", "āroha"): [(": ऊँचा क़द}", ": ऊँची देह}")],
    ("hi", "ārohaṃ"): [(": ऊँचा क़द}", ": ऊँची देह}")],
    ("hi", "parikkhārānaṃ"): [(": सामान}", ": सामग्री}")],
    ("hi", "sināna"): [(": स्नान का सामान}", ": स्नान की सामग्री}")],
    ("hi", "adhipatiṃ"): [(": प्रधान}", ": अधिपति}")],
    ("mr", "jīvhindriya"): [(": जीभ-इन्द्रिय}", ": जिह्वेन्द्रिय}")],
    ("mr", "paridevo"): [(": विलाप}", ": परिदेव}")],
    ("mr", "Natthi"): [(": नाही}", ": व्यर्थ}")],
    ("mr", "sammaggatā"): [(": योग्य मार्गाने गेलेला}", ": सम्यक मार्गाने गेलेला}")],
    ("mr", "diṭṭhisampanno puggalo"): [(": योग्य दृष्टी प्राप्त झालेली व्यक्ती}", ": सम्यक दृष्टी प्राप्त झालेली व्यक्ती}")],
    ("mr", "surā"): [(": दारू}", ": सुरा}")],
    ("mr", "surāmerayamajjapamādaṭṭhānā veramaṇī"): [(": दारू मद्य व मादक पदार्थांपासून दूर राहणे}", ": सुरा मद्य व मादक पदार्थांपासून दूर राहणे}")],
    ("mr", "sahassaṃ"): [(": हजार}", ": सहस्र}")],
    ("mr", "sahassampi"): [(": हजार}", ": सहस्र}")],
    ("mr", "sahassāni"): [(": हजार}", ": सहस्र}")],
    ("mr", "kappasahassāni"): [(": हजार कल्प}", ": सहस्र कल्प}")],
    ("mr", "Kappasahassaṃ"): [(": एक हजार कल्प}", ": एक सहस्र कल्प}")],
    ("mr", "aṅgaṇāni"): [(": डाग}", ": मल}")],
    ("mr", "aṅgaṇaṃ"): [(": डाग}", ": मल}")],
    ("mr", "Nemittikatā"): [(": सूचक इशारे देणे}", ": संकेत करणे}")],
    ("mr", "paḷāso"): [(": बरोबरीची चढाओढ}", ": समानतेची चढाओढ}")],
    ("mr", "yugaggāho"): [(": बरोबरीचा हट्ट धरणे}", ": समानतेचा हट्ट धरणे}")],
}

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
        senses.append((g, h))
    line = join_senses(key, senses)
    for a, b in SYNC.get((lang, key), []):     # the termbase in line with the corrected text (exact, each must apply once)
        assert line.count(a) == 1, (lang, key, a)
        line = line.replace(a, b); log["SYNC " + key] += 1
    return line
