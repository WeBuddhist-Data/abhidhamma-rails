# pi-5 (Kathāvatthu) on the plain profile, Hindi and Marathi: Phase A report (2026-12-07)

Brief: `plain-brief.md`. Phase A only: drafts in `plain-fix/` (Hindi) and `plain-fix-mr/` (Marathi), each with its README
and notes.md. Nothing in `AI_translation/`, `3-TRANSFORMATIONS/`, `1-SOURCES/` or `4-SYSTEM/` changed; no commit, no upload,
no network. Phase B (into `plain-out/`) waits for the user's approval of the term verdicts, the meaning fixes, the NEW
footnotes and the notes split.

**Brief change (the user, 2026-12-07): no subtitle work.** "dont worry about the subtitle for now, senior will do it". So:
- the ↩️ counts are not fixed (Hindi 2416, Marathi 2415, Pāli 2418);
- no cuts re-placed; itemcheck, barecheck, align_check_strict and the mid-phrase cut scan not run;
- no subtitle copies. There is also no Pāli `pi-5-subtitle.md`, so none could be made; none was created in `1-SOURCES/`;
- in Phase B the existing ↩️ markers are carried over where the text keeps their place, and any that cannot be carried
  are listed for the senior.

## Counts

| | Hindi | Marathi |
|---|---|---|
| source | `backup-hi-text/` (32 files = HEAD, SHA256SUMS) | `backup-mr-text/` (32 tracked files = HEAD; 8 iCloud «… 2.md» duplicates moved to `icloud-dups-mr/`, not used) |
| chain | built directly (no std chain for pi-5), Pāli-anchored, counts frozen | the same |
| term families | 86 (12,994 substitutions) | 85 (12,210; one, vedayita pi-1, has no substitution of its own) |
| rework items | 18 (spelling इंद्रिय → इन्द्रिय 406, agreement 11 / 63, chains 5 / 85, …पे०… 1) | 7 (spelling 443, agreement 5 / 29, typo «……» 1 / 3) |
| count errors | 0 | 0 |
| blocks changed | 976 of 1400 | 965 of 1400 |
| …पे०… | 4108 (= the Pāli, pe.py) | 4108 |
| footnotes | 73 (1 NEW, 1 pi-3, 6 pi-4, the rest pi-1 / pi-2) | 72 (0 NEW, 1 pi-3, 4 pi-4, the rest pi-1 / pi-2) |
| inline notes | 193 variant readings in 111 blocks (the brief's 137 = the lines that carry them); now 96 पाठभेद / 97 वर्तनी-भेद; proposed 92 / 101 | the same 193; now 114 पाठभेद / 79 लेखनभेद; proposed 92 / 101 |
| termbase draft | 5449 entries, 1299 changed (1099 renderings found in the text, 212 compound / inflected forms not verbatim) | 5444 entries, 1225 changed (846 found, 389 not verbatim) |
| decisions marked (famcmp) | 41 (26 families + 15 kept-plain decisions) | 44 (25 families + 19 kept-plain decisions) |

## Families changed and their source

Full tables with the pi-1 … pi-4 forms and a sample per family: `plain-fix/famcmp-hi.tsv`, `plain-fix-mr/famcmp-mr.tsv`.
Sources, Hindi (86): pi-1 64, pi-2 10, pi-4 6 (kāyasakkhī as approved in pi-4), pi-2 + pi-3 2 (the spheres), pi-1 as
pi-4 2, pi-1 / pi-2 with pi-4's approval 1 (brahmacariya), the profile (कम्म) 1. Marathi (84 with substitutions): pi-1 68,
pi-1 / pi-2 3, pi-2 6, pi-2 + pi-4 2, pi-4 2, pi-1 as pi-4 2, the profile (कम्म) 1. "count" = substitutions in `out-pi1/`.

### Hindi

| family | plain in use | proposed | source | count | mark |
|---|---|---|---|---|---|
| sammāsambuddha | पूर्ण रूप से जागृत बुद्ध | सम्यक्सम्बुद्ध | pi-1 | 27 |  |
| sotāpatti (pi-4) | धारा-प्रवेश | स्रोतापत्ति | pi-4 | 232 | choice |
| sotāpanna (pi-4) | धारा में प्रवेश कर चुक(ा/े/ी) | स्रोतापन्न | pi-4 | 162 | choice |
| sakadāgāmī (pi-4) | एक बार लौटने वाल(ा/े/ी) | सकृदागामी | pi-4 | 313 | choice |
| anāgāmī (pi-4) | फिर न लौटने वाल(ा/े/ी) | अनागामी | pi-4 | 355 | choice |
| uddhaṃsota (pi-4) | ऊपर की धारा में जाकर अकनिष्ठ लोक (तक/में) पहुँचने  | ऊर्ध्वस्रोत, अकनिष्ठ लोक तक पहुँचने वाल | pi-4 | 15 | choice |
| puthujjana | साधारण व्यक्ति | पृथग्जन | pi-1 | 127 |  |
| sakkāyadiṭṭhi (pi-1) | स्थायी आत्मा की ग़लत दृष्टि | सत्कायदृष्टि | pi-1 | 76 |  |
| sīlabbataparāmāsa (pi-1) | कर्मकांडों और व्रतों से चिपकाव | शीलव्रतपरामर्श | pi-1 | 35 |  |
| sīlabbata (pi-1) | कर्मकांड(ों) और व्रत(ों) | शीलव्रत | pi-1 | 6 |  |
| paṭiccasamuppāda (pi-1) | परस्पर-आश्रित उत्पत्ति | प्रतीत्यसमुत्पाद | pi-1 | 19 |  |
| paṭiccasamuppanna (pi-1) | परस्पर-आश्रित रूप से उत्पन्न | प्रतीत्यसमुत्पन्न | pi-1 | 47 |  |
| jarāmaraṇa (pi-2) | बुढ़ापा और मृत्यु | जरामरण | pi-2 | 46 | choice |
| saḷāyatana (pi-2) | छह इंद्रिय-क्षेत्रों | षडायतन | pi-2 | 15 | choice |
| nāmarūpa (pi-2) | मन और भौतिक रूप | नामरूप | pi-2 | 8 | choice |
| satipaṭṭhāna (pi-2) | सजगता (के/का) आधार | स्मृतिप्रस्थान | pi-2 | 59 | choice |
| bojjhaṅga (pi-1) | जागृति के अंग | बोध्यंग | pi-1 | 92 |  |
| abyākata (pi-1) | नैतिक रूप से अनिर्धारित | अव्याकृत | pi-1 | 150 |  |
| alobha / adosa / amoha (pi-1) | लोभ / द्वेष / मोह का अभाव | अलोभ / अद्वेष / अमोह | pi-1 | 39 | choice |
| muditā (pi-1) | दूसरों के सुख पर प्रसन्नता | मुदिता | pi-1 | 4 | choice |
| cetasika (pi-1) | मानसिक कारक | चेतसिक | pi-1 | 77 | choice |
| vitakka (pi-1) | आरंभिक विचार | वितर्क | pi-1 | 98 |  |
| vicāra (pi-1) | सतत विचार | विचार | pi-1 | 71 |  |
| anottappa (pi-1) | बुराई से न डरने | अनपत्राप्य | pi-1 | 110 |  |
| viññatti (pi-1) | प्रकट अभिव्यक्ति | विज्ञप्ति | pi-1 | 12 |  |
| brahmacariya (pi-1 / pi-2; pi-4 approved) | आध्यात्मिक जीवन | पवित्र जीवन | pi-1 / pi-2; pi-4 approved | 123 | choice |
| vipāka (pi-1) | कर्म-फल | विपाक | pi-1 | 358 |  |
| āsava (pi-1) | मन (के/का) मैल | आस्रव | pi-1 | 172 |  |
| kilesa (pi-1) | मन (के/का) क्लेश | क्लेश | pi-1 | 113 |  |
| khandha (pi-1) | समूह | स्कन्ध | pi-1 | 343 |  |
| āyatana (pi-1) | इंद्रिय-क्षेत्र | आयतन | pi-1 | 454 |  |
| dhātu (pi-1) | तत्व | धातु | pi-1 | 281 |  |
| kāmadhātu (pi-2) | इंद्रिय-सुखों का तत्व | इंद्रिय-सुखों का लोक | pi-2 | 7 | choice |
| rūpa: the fine-material sphere (pi-2, pi-3) | रूप-(लोक/तत्व) | सूक्ष्म भौतिक लोक | pi-2, pi-3 | 127 | choice |
| arūpa: the immaterial sphere (pi-2, pi-3) | अरूप-(लोक/तत्व) | अभौतिक लोक | pi-2, pi-3 | 128 | choice |
| ākāsānañcāyatana (pi-2) | अनंत आकाश का क्षेत्र | आकाशानन्त्यायतन | pi-2 | 37 | choice |
| viññāṇañcāyatana (pi-1) | अनंत चेतना का क्षेत्र | विज्ञानानन्त्यायतन | pi-1 | 16 |  |
| ākiñcaññāyatana (pi-2) | कुछ भी न होने का क्षेत्र | आकिंचन्यायतन | pi-2 | 18 | choice |
| nevasaññānāsaññāyatana (pi-2) | न पहचान न अ-पहचान का क्षेत्र | नैवसंज्ञानासंज्ञायतन | pi-2 | 44 | choice |
| saṃyojana (pi-1) | बंधन | संयोजन | pi-1 | 168 |  |
| gantha (pi-1) | गाँठ | ग्रन्थ | pi-1 | 10 |  |
| nīvaraṇa (pi-1; nīvuta «नीवरणों से घिरा») | बाधाएँ | नीवरण | pi-1; nīvuta «नीवरणों से घिरा» | 62 |  |
| vedayita: saññāvedayitanirodha (pi-2) | अनुभूति | अनुभव | pi-2 | 54 | choice |
| vedayita (pi-1) | अनुभूति | अनुभव | pi-1 | 4 |  |
| phoṭṭhabba (pi-1) | स्पर्श | स्प्रष्टव्य | pi-1 | 117 |  |
| viññāṇa (pi-1) | चेतनाएँ | विज्ञान | pi-1 | 621 |  |
| vedanā (pi-1) | अनुभूति | वेदना | pi-1 | 415 |  |
| saññā (pi-1) | पहचान | संज्ञा | pi-1 | 493 |  |
| saṅkhāra: abhisaṅkhāra and the three saṅkhāras (pi-2) | पुण्य / अपुण्य की कर्म-रचना; शरीर की रचना | पुण्य का अभिसंस्कार; शरीर का संस्कार | pi-2 | 26 | choice |
| saṅkhāra (pi-1) | मानसिक रचनाएँ | संस्कार | pi-1 | 287 |  |
| phassa (pi-1) | संपर्क | स्पर्श | pi-1 | 218 |  |
| kusala (pi-1) | हितकर | कुशल | pi-1 | 336 |  |
| akusala (pi-1) | हानिकर | अकुशल | pi-1 | 304 |  |
| sīla (pi-1) | सदाचार | शील | pi-1 | 115 |  |
| sati (pi-1) | सजगता | स्मृति | pi-1 | 121 |  |
| samādhi (pi-1) | एकाग्रता | समाधि | pi-1 | 149 |  |
| avijjā (pi-1) | अज्ञान | अविद्या | pi-1 | 151 |  |
| indriya (pi-1) | (X) की क्षमता | -इन्द्रिय | pi-1 | 374 |  |
| upekkhā (pi-1) | समभाव | उपेक्षा | pi-1 | 19 |  |
| cetanā (pi-1; sañcetanā too, as pi-1's manosañcetanā) | इरादे | चेतना | pi-1; sañcetanā too, as pi-1's manosañcetanā | 119 |  |
| manasikāra (pi-1) | मनोयोग | मनस्कार | pi-1 | 99 |  |
| pīti (pi-1) | उल्लास | प्रीति | pi-1 | 24 |  |
| passaddhi (pi-1) | प्रशांति | प्रश्रब्धि | pi-1 | 1 |  |
| vicikicchā (pi-1) | संशय | विचिकित्सा | pi-1 | 140 |  |
| thina (pi-1) | सुस्ती | स्त्यान | pi-1 | 14 |  |
| uddhacca (pi-1) | बेचैनी | औद्धत्य | pi-1 | 22 |  |
| kukkucca (pi-1) | पछतावे | कौकृत्य | pi-1 | 7 |  |
| ogha (pi-1) | बाढ़ | ओघ | pi-1 | 37 |  |
| yoga (pi-1) | जकड़न | योग | pi-1 | 34 |  |
| paṭigha (pi-1) | चिढ़ | प्रतिघ | pi-1 | 35 |  |
| upādāna (pi-1) | आसक्ति | उपादान | pi-1 | 17 |  |
| hetu (pi-1) | मूल | हेतु | pi-1 | 78 |  |
| paccaya (pi-1) | सहायक कारण | प्रत्यय | pi-1 | 68 |  |
| ārammaṇa (pi-1) | विषय | आलम्बन | pi-1 | 493 |  |
| rūpa: matter (pi-1) | भौतिक रूप | रूप | pi-1 | 704 |  |
| micchā (pi-1; the debate frame's «… ग़लत» stays) | ग़लत | मिथ्या | pi-1; the debate frame's «… ग़लत» stays | 25 | choice |
| diṭṭhi (pi-1; after micchā) | ग़लत दृष्टि (bare diṭṭhi) | दृष्टि | pi-1; after micchā | 76 |  |
| sammā (pi-1) | सही | सम्यक | pi-1 | 182 |  |
| kamma (the profile: कम्म, also inside a word) | कर्म | कम्म | the profile (कम्म) | 556 | choice |
| bhava (pi-1) | अस्तित्व | भव | pi-1 | 245 |  |
| citta (pi-1) | मन(?! (का मुड़ना/का जुड़ना/का जुड़ाव/के जुड़ाव/को  | चित्त | pi-1 | 778 |  |
| dhamma: the mind-object (pi-1) | मन (के/का) विषय | धम्म | pi-1 | 121 | choice |
| dhamma (pi-1) | परिघटनाएँ | धम्म | pi-1 | 422 |  |
| dhamma: the Teaching (pi-1, as pi-4) | शिक्षाएँ | धम्म | pi-1, as pi-4 | 129 | choice |
| byāpāda (pi-1, as pi-4) | दुर्भावना | व्यापाद | pi-1, as pi-4 | 106 |  |
| kāyasakkhī (pi-4 approved) | शरीर से साक्षी | कायसाक्षी | pi-4 approved | 2 | choice |

### Marathi

| family | plain in use | proposed | source | count | mark |
|---|---|---|---|---|---|
| sammāsambuddha | पूर्णपणे जागृत बुद्ध | सम्यक्सम्बुद्ध | pi-1 | 27 |  |
| sotāpatti (pi-2, pi-4) | प्रवाहात प्रवेशा | स्रोतापत्ती | pi-2, pi-4 | 232 | choice |
| sotāpanna (pi-2, pi-4) | प्रवाहात प्रवेश केलेल(ा/ी/े/्या) | स्रोतापन्न | pi-2, pi-4 | 159 | choice |
| uddhaṃsota (pi-4) | वरच्या प्रवाहात जाऊन अकनिष्ठापर्यंत पोहोचणार(ा/ी/े | ऊर्ध्वस्रोत, अकनिष्ठापर्यंत पोहोचणार | pi-4 | 15 | choice |
| puthujjana (pi-1) | सामान्य व्यक्ती(ही)? | पृथग्जन | pi-1 | 128 |  |
| kāyasakkhī (pi-4 approved) | शरीराने साक्षी असलेला | कायसाक्षी | pi-4 approved | 2 | choice |
| sakkāyadiṭṭhi (pi-1) | स्वत्वाची चुकीची दृष्टी | सत्कायदृष्टी | pi-1 | 76 |  |
| sīlabbataparāmāsa (pi-1) | कर्मकांड आणि व्रतांना चिकटून राहण्याची वृत्ती | शीलव्रतपरामर्श | pi-1 | 6 |  |
| sīlabbataparāmāsa (pi-1; «… चिकटून राहणे») | कर्मकांड आणि व्रतांना चिकटून( राहणे) | शीलव्रतपरामर्श | pi-1; «… चिकटून राहणे» | 32 |  |
| sīlabbata (pi-1) | कर्मकांड व व्रते | शीलव्रते | pi-1 | 3 |  |
| paṭiccasamuppanna (pi-1) | परस्परावलंबी उत्पत्तीने निर्माण झालेल(ा/ी/े/्या) | प्रतीत्यसमुत्पन्न | pi-1 | 47 |  |
| paṭiccasamuppāda (pi-1) | परस्परावलंबी उत्पत्ती(ही)? | प्रतीत्यसमुत्पाद | pi-1 | 19 |  |
| jarāmaraṇa (pi-2) | म्हातारपण आणि मृत्यू | वार्धक्य आणि मृत्यू | pi-2 | 40 | choice |
| satipaṭṭhāna (pi-2) | सजगतेच(ा/े) आधार | स्मृतिप्रस्थान | pi-2 | 57 | choice |
| bojjhaṅga (pi-1) | जागृतीचे अंग | बोध्यंग | pi-1 | 114 |  |
| abyākata (pi-1) | नैतिकदृष्ट्या अनिर्धारित | अव्याकृत | pi-1 | 150 |  |
| alobha / adosa / amoha (pi-1) | लोभाचा / द्वेषाचा / मोहाचा अभाव | अलोभ / अद्वेष / अमोह | pi-1 | 39 | choice |
| muditā (pi-1) | इतरांच्या सुखातील आनंद | मुदिता | pi-1 | 4 | choice |
| lokuttara (pi-1) | जगाच्या पलीकडील | लोकोत्तर | pi-1 | 110 | choice |
| lokiya (pi-1) | (या )जगाशी संबंधित | लौकिक | pi-1 | 147 | choice |
| mahābhūta (pi-1; all plural here) | मूळ भौतिक घटकां | महाभूतां | pi-1; all plural here | 14 | choice |
| paṭigha (pi-1) | तिटकारा | प्रतिघ | pi-1 | 35 | choice |
| passaddhi (pi-1) | प्रशांती | प्रश्रब्धी | pi-1 | 1 |  |
| nāmarūpa (pi-2) | मानसिक बाजू आणि (भौतिक )रूप | नाम आणि रूप | pi-2 | 8 | choice |
| paccaya (pi-1 / pi-2; «आधार») | आधार | प्रत्यय | pi-1 / pi-2; «आधार» | 53 | choice |
| paccaya (pi-1 / pi-2; «कारण» in the āsevana debate) | कोणतेही कारण | कोणताही प्रत्यय | pi-1 / pi-2; «कारण» in the āsevana debate | 15 | choice |
| kiriya (pi-1 «क्रिया अव्याकृत») | क्रियात्मक | क्रिया | pi-1 «क्रिया अव्याकृत» | 20 | choice |
| cetasika (pi-1 / pi-2: चेतसिक धम्म) | मनाच्या सहचर घटना(ही)? | चेतसिक धम्म | pi-1 / pi-2: चेतसिक धम्म | 77 | choice |
| vitakka (pi-1) | आरंभिक विचार | वितर्क | pi-1 | 87 |  |
| vicāra (pi-1) | सततच(ा/्या/े) विचार | विचार | pi-1 | 70 |  |
| anottappa (pi-1) | वाईट कृत्याची भीती नसण्याची वृत्ती | अनपत्राप्य | pi-1 | 100 |  |
| viññatti (pi-1) | अभिव्यक्ती | विज्ञप्ती | pi-1 | 12 |  |
| vipāka (pi-1) | परिणाम | विपाक | pi-1 | 362 |  |
| āsava (pi-1) | मनाच(ा/े) मळ | आस्रव | pi-1 | 170 |  |
| kilesa (pi-1) | मनाचे क्लेश | क्लेश | pi-1 | 137 |  |
| ākāsānañcāyatana (pi-2) | अनंत आकाशाच(े/्या) क्षेत्र | आकाशानन्त्यायतन | pi-2 | 37 | choice |
| viññāṇañcāyatana (pi-1) | अनंत चेतनेच(े/्या) क्षेत्र | विज्ञानानन्त्यायतन | pi-1 | 16 |  |
| ākiñcaññāyatana (pi-2) | काहीही नसण्याच(े/्या) क्षेत्र | आकिंचन्यायतन | pi-2 | 18 | choice |
| nevasaññānāsaññāyatana (pi-1) | ओळख आणि ओळखीचा अभाव या दोन्हींच्या पलीकडील क्षेत्र | नैवसंज्ञानासंज्ञायतन | pi-1 | 44 |  |
| vedayita: saññāvedayitanirodha (pi-2) | ओळख आणि अनुभूती | संज्ञा आणि अनुभव | pi-2 | 43 | choice |
| khandha (pi-1) | समूह | स्कन्ध | pi-1 | 342 |  |
| āyatana (pi-1) | इंद्रिय-क्षेत्र | आयतन | pi-1 | 469 |  |
| dhātu (pi-1) | तत्त्व | धातू | pi-1 | 281 |  |
| saṃyojana (pi-1) | बंधन | संयोजन | pi-1 | 155 |  |
| gantha (pi-1) | गाठ | ग्रन्थ | pi-1 | 10 |  |
| nīvaraṇa (pi-1) | अडथळा | नीवरण | pi-1 | 62 |  |
| phoṭṭhabba (pi-1) | स्पर्श | स्प्रष्टव्य | pi-1 | 125 |  |
| viññāṇa (pi-1; cakkhuviññāṇa … as pi-2) | चेतना | विज्ञान | pi-1; cakkhuviññāṇa … as pi-2 | 646 |  |
| vedanā (pi-1) | अनुभूती | वेदने | pi-1 | 416 |  |
| saññā (pi-1) | ओळख | संज्ञा | pi-1 | 444 |  |
| saṅkhāra (pi-1) | मानसिक रचना(ही)? | संस्कार | pi-1 | 289 |  |
| phassa (pi-1) | संपर्क | स्पर्श | pi-1 | 234 |  |
| kusala (pi-1) | हितकारक | कुशल | pi-1 | 335 |  |
| akusala (pi-1) | हानिकारक | अकुशल | pi-1 | 304 |  |
| sīla (pi-1) | सदाचार(ही)? | शील | pi-1 | 115 |  |
| sati (pi-1) | सजगता | स्मृती | pi-1 | 121 |  |
| samādhi (pi-1) | एकाग्रता | समाधी | pi-1 | 149 |  |
| avijjā (pi-1) | अज्ञाना | अविद्ये | pi-1 | 151 |  |
| jīvitindriya (pi-1) | जीवनशक्तीची क्षमता | जीवितेन्द्रिय | pi-1 | 43 |  |
| indriya (pi-1) | क्षमता | इन्द्रिय | pi-1 | 332 |  |
| upekkhā (pi-1) | समभावा | उपेक्षे | pi-1 | 19 |  |
| cetanā (pi-1; after viññāṇa) | इरादे(ही)? | चेतना | pi-1; after viññāṇa | 119 |  |
| manasikāra (pi-1) | मनोयोग | मनस्कार | pi-1 | 87 |  |
| pīti (pi-1) | उल्हास | प्रीती | pi-1 | 24 |  |
| vicikicchā (pi-1) | संशय | विचिकित्सा | pi-1 | 140 |  |
| thina (pi-1) | आळस | स्त्यान | pi-1 | 14 |  |
| uddhacca (pi-1) | अस्वस्थता | औद्धत्य | pi-1 | 22 |  |
| kukkucca (pi-1) | पश्चात्ताप | कौकृत्य | pi-1 | 7 |  |
| ogha (pi-1) | पूर | ओघ | pi-1 | 4 |  |
| yoga (pi-1) | जोखड | योग | pi-1 | 32 |  |
| upādāna (pi-1; upādāniya as pi-2 «उपादानाचा विषय होणारा») | धरून ठेवणे | उपादान | pi-1; upādāniya as pi-2 «उपादानाचा विषय होणारा» | 17 | choice |
| hetu (pi-1) | मूळ | हेतू | pi-1 | 64 |  |
| dhamma: the mind-object (pi-1) | मनाच(ा/े) विषय | धम्म | pi-1 | 132 | choice |
| ārammaṇa (pi-1) | विषय | आलम्बन | pi-1 | 496 |  |
| rūpa: matter (pi-1) | भौतिक रूप | रूप | pi-1 | 693 |  |
| micchā (pi-1) | चुकीच(ी/े/ा/्या) | मिथ्या | pi-1 | 24 | choice |
| diṭṭhi (pi-1; after micchā) | चुकीची दृष्टी (bare diṭṭhi) | दृष्टी | pi-1; after micchā | 53 |  |
| sammā (pi-1) | योग्य | सम्यक | pi-1 | 178 |  |
| kamma (the profile: कम्म, also inside a word) | कर्म | कम्म | the profile (कम्म) | 598 | choice |
| bhava (pi-1) | अस्तित्व(ही)? | भव | pi-1 | 251 |  |
| citta (pi-1) | मन(ही)? | चित्त | pi-1 | 777 |  |
| dhamma (pi-1) | घटना(ही)? | धम्म | pi-1 | 444 |  |
| dhamma: the Teaching (pi-1, as pi-4) | शिकवण(ही)? | धम्म | pi-1, as pi-4 | 145 | choice |
| byāpāda (pi-1, as pi-4) | दुर्भावना(ही)? | व्यापाद | pi-1, as pi-4 | 116 |  |

## Meaning check and meaning fixes

The debate frames were read once each against the Pāli, in both languages. They are:
- *puggalo upalabbhati saccikaṭṭhaparamatthena*: «सच्ची और परम वास्तविकता के रूप में पाया जाता है» / «खऱ्या आणि परम अर्थाने आढळते»;
- *ājānāhi niggahaṃ*;
- *hañci … tena vata re vattabbe*;
- the five / four steps (anuloma, paṭikamma, niggaha, upanayana, niggamana);
- *sakavādī / paravādī* (in the bracketed remarks);
- *na hevaṃ vattabbe*;
- *āmantā*.

All are rendered correctly in both languages, so no meaning fix was applied to the plain text.

The re-run itself would have brought in a few wrong changes. The alignment check and the titles check caught them, and Pāli-anchored rules now prevent them:
1. Both languages: *virajaṃ vītamalaṃ dhammacakkhuṃ*. The āsava family had turned «मैल-रहित» / «मळरहित» into आस्रव. Both are now guarded.
2. Hindi and Marathi ^5-296: the closing «सब कुछ के अस्तित्व …» is *sabbam atthi* (the title), not *bhava*. It is now skipped.
3. Marathi ^5-122, ^5-463, ^5-467, ^5-469: *rūpadhātu* here is the element of visible form, so «दृश्य रूपाचा धातू» is applied (as in the Hindi).
4. Marathi ^5-605, ^5-706: «अव्याकृत घटना» → «अव्याकृत धम्म», in line with the repeated sentence elsewhere.
5. Marathi ^5-698: *mahābhūta* is neuter plural, so «होणारे» → «होणारी» (2).

Doubtful (not applied): none in the frames. The doubtful note labels are under C below.

## Decisions for the user

### A. Term verdicts

Each choice is marked `choice` in famcmp. Everything else follows pi-1 / pi-2 / pi-3 / pi-4 of the same language.

**Hindi: 26 families changed by choice**
1. sotāpatti → स्रोतापत्ति (pi-4)
2. sotāpanna → स्रोतापन्न (pi-4)
3. sakadāgāmī → सकृदागामी (pi-4)
4. anāgāmī → अनागामी (pi-4)
5. uddhaṃsota → ऊर्ध्वस्रोत (pi-4)
6. kāyasakkhī → कायसाक्षी (pi-4 approved)
7. jarāmaraṇa → जरामरण (pi-2)
8. saḷāyatana → षडायतन (pi-2)
9. nāmarūpa → नामरूप (pi-2)
10. satipaṭṭhāna → स्मृतिप्रस्थान (pi-2)
11. alobha / adosa / amoha → अलोभ / अद्वेष / अमोह (pi-1)
12. muditā → मुदिता (pi-1)
13. cetasika → चेतसिक (pi-1 / pi-2 «चेतसिक धम्म»)
14. brahmacariya → पवित्र जीवन (pi-1 / pi-2 differ; pi-4 approved)
15. kāmadhātu → इंद्रिय-सुखों का लोक (pi-2)
16. the fine-material sphere → सूक्ष्म भौतिक लोक (pi-2 / pi-3; pi-1 writes रूपावचर)
17. the immaterial sphere → अभौतिक लोक (pi-2 / pi-3; pi-1 writes अरूपावचर)
18. ākāsānañcāyatana → आकाशानन्त्यायतन (pi-2)
19. ākiñcaññāyatana → आकिंचन्यायतन (pi-2)
20. nevasaññānāsaññāyatana → नैवसंज्ञानासंज्ञायतन (pi-2)
21. vedayita in saññāvedayitanirodha → अनुभव (pi-2)
22. abhisaṅkhāra and the three saṅkhāras → अभिसंस्कार / संस्कार (pi-2)
23. micchā → मिथ्या (pi-1). The debate frame's «… वह ग़लत है» stays.
24. kamma → कम्म everywhere, inside compounds too (the profile; 556)
25. dhamma as mind-object → धम्म (pi-1, sense split)
26. dhamma as the Teaching → धम्म (pi-1, as pi-4)

**Hindi: 15 terms kept as they are**
1. the book title «चर्चा के विषय» (in use, no bracket gloss)
2. vāda «वाद / कथन»
3. sakavāda / paravāda «हमारे / दूसरे मत के पक्षधर» (only in the notes)
4. niggaha «खंडन»
5. paṭikamma «जवाबी खंडन»
6. laddhi (1, in a note)
7. the schools' names (none in the root text or the plain)
8. paññatti «नामकरण», as pi-1 / pi-2 (pi-4 had विवरण)
9. the kathā titles «… के विषय में चर्चा (समाप्त)»
10. diṭṭhippatta / saddhāvimutta … (plain, 2 blocks)
11. nirodha «समाप्ति»
12. sāsana «शिक्षा»
13. vibhavataṇhā «अनस्तित्व की तृष्णा»
14. abhijjhālu «लोभी»
15. the verb cetanā «इरादा करना»

The vāda, niggaha and paṭikamma terms have no precedent in pi-1 to pi-4.

**Marathi: 25 families changed by choice**
1. sotāpatti → स्रोतापत्ती
2. sotāpanna → स्रोतापन्न
3. uddhaṃsota → ऊर्ध्वस्रोत
4. kāyasakkhī → कायसाक्षी (pi-4)
5. jarāmaraṇa → वार्धक्य आणि मृत्यू (pi-2)
6. satipaṭṭhāna → स्मृतिप्रस्थान (pi-2)
7. alobha / adosa / amoha → अलोभ / अद्वेष / अमोह
8. muditā → मुदिता (m → f)
9. lokuttara → लोकोत्तर (110)
10. lokiya → लौकिक (147)
11. mahābhūta → महाभूते
12. paṭigha → प्रतिघ (35)
13. nāmarūpa → «नाम आणि रूप» (pi-2)
14. paccaya «आधार» → प्रत्यय (53)
15. paccaya «कारण» → प्रत्यय in the āsevana debate (15, n → m)
16. kiriya «क्रियात्मक» → क्रिया (20)
17. cetasika → चेतसिक धम्म
18. ākāsānañcāyatana → आकाशानन्त्यायतन
19. ākiñcaññāyatana → आकिंचन्यायतन
20. vedayita → «संज्ञा आणि अनुभव»
21. upādāna «धरून ठेवणे» → उपादान
22. dhamma as mind-object → धम्म
23. micchā → मिथ्या (the frame's «ते चुकीचे आहे» stays)
24. kamma → कम्म (also inside a word; 598)
25. dhamma as the Teaching → धम्म

Notes on this list:
- Items 9 to 16 were added after the footnote check showed that pi-1 terms were still in plain wording.
- For paccaya (items 14 and 15), only the places where the Hindi has प्रत्यय were changed.

**Marathi: 19 terms kept as they are**
1. the book title «चर्चेचे विषय»
2. vāda
3. sakavāda / paravāda
4. niggaha «खंडन»
5. paṭikamma «उलट खंडन»
6. laddhi
7. the schools' names
8. paññatti «वर्णन» (pi-1, pi-2, pi-4)
9. the kathā titles
10. sakadāgāmī / anāgāmī «एकदा परतणारा / पुन्हा न परतणारा», as Marathi pi-1 / pi-2 / pi-4 (the Hindi uses the loans)
11. diṭṭhippatta / saddhāvimutta …
12. brahmacariya «पवित्र जीवन»
13. ahirika «निर्लज्जपणा»
14. the spheres «सूक्ष्म भौतिक लोक / अभौतिक लोक»
15. vokāra «समूह असलेला भव»
16. parāmāsa «चुकीची धारणा»
17. vibhavataṇhā «अस्तित्वाच्या अभावाची तृष्णा»
18. the -iya adjectives «X चा विषय होणारा» (pi-2)
19. rāga «आसक्ती» (Marathi pi-1 termbase)

Where Marathi and Hindi differ (items 10, 12, 14 and 19), Marathi follows its own pi-1 to pi-4.

### B. NEW footnotes

1. Hindi has 1 NEW footnote, f14 at ^5-68, «नामकरण» (paññatti). It rewords pi-4 f1 (विवरण) for pi-1's word नामकरण.
2. Marathi has none: «वर्णन» reuses pi-4 f1.

All other footnotes reuse the pi-1 / pi-2 wording, or pi-3 f2 and pi-4 f20 to f24, with the source cited in `fn/footnote-list-<lg>.md`.

### C. Notes split

The full list is in `notes-hi.md`, `notes-mr.md` and `notes-split.tsv`. Every note is proposed the same way in both languages: 92 पाठभेद and 101 वर्तनी-भेद / लेखनभेद.
1. Relabelled: Hindi 8, Marathi 26. The two languages labelled 34 readings differently; each was decided by hand. A further 35 labels on which both languages agree are kept, even though the crude test disagrees.
2. Doubtful, proposed without applying:
   - ^5-325 *kañci / kiñci*: Hindi वर्तनी-भेद, Marathi पाठभेद; proposed spelling.
   - ^5-476 *phassikā / phassasikā* and *anottappikā*: Hindi पाठभेद, Marathi लेखनभेद; proposed spelling.
   - ^5-539 *Potaliputta / Pāṭaliputta*: Hindi पाठभेद, Marathi लेखनभेद; proposed पाठभेद (another name).
3. Edition names in the language:
   - Sī. = श्रीलंकाई संस्करण / श्रीलंकन आवृत्ती
   - Syā. = थाई
   - Kaṃ. = कंबोडियाई / कंबोडियन
   - Pī. = «पी.टी.एस. संस्करण» / «पी.टी.एस. आवृत्ती»
   
   **Ka.** and **«?»** have no name in pi-1 to pi-4. Should they keep their form?
4. Commentary names: the Hindi has टीका for *aṭṭhakathā* and उपटीका for *ṭīkā*; the Marathi has अट्ठकथा / टीका. Proposed: the Marathi scheme in both (Hindi 11 changes).
5. The Hindi uses a grouped form «पाठभेद (A): r1; (B): r2» in 19 notes. Proposed: one form, as the Marathi.
6. Nothing was added in translation. Bracket counts equal the Pāli in every block (354 per language). The prose remarks translate the Pāli's own. There are 0 Latin references outside the edition labels.

## Checks (on `out-pi1-fn/`)

| check | Hindi | Marathi |
|---|---|---|
| chkcopy: footnote markers / definitions | 73 / 73 | 72 / 72 |
| …पे०… | 4108 | 4108 |
| check_chapter_ids | 31 OK, 0 other | 31 OK, 0 other |
| align_check --all (repeated Pāli sentences / differing) | 42 / 5 by line; split at «।»: 706 / 15 = source | 704 / 97 = source |
| align_hidden (unmatched) | 0 | 13 = source |
| footnotes in order, definitions only at the end, 0 in headings | yes | yes |
| Pāli / Latin in round brackets | 0 | 0 |
| धर्म / कर्म (कर्मान्त excepted) | 0 / 0 | 0 / 0 |
| titles: T-1, ^0, book title vs pi-1 / in use | SAME | SAME |
| titles: old wording left in 481 headings | 0 | 0 |
| kathā headings without the same title in a closing line | 14 of 224 (as the source) | 19 of 232 (as the source) |
| agreement scan | agrscan 354 / 248 distinct, agrsent 250 / 152 | agrscan 148 / 25 (unchanged) |

Not run, per the brief change: itemcheck, barecheck, align_check_strict, and the cut scan.

- Agreement, Hindi: the patterns were read when the scans were first run (list predicates agreeing with a nearer noun, «वाला» heads). The only hit on the terms added later is a false positive: «… धम्म की आँख उत्पन्न होती है» (^5-278, ^5-346).
- Agreement, Marathi: read by hand around every gender change, and all agree:
  - muditā «मुदिता उत्पन्न होते»
  - paccaya «कोणताही प्रत्यय नसतो»
  - mahābhūta «महाभूते … असतात»
  - dhātu «दृश्य रूपाचा धातू आहे»
  - the earlier m ↔ f / n changes (see `plain-fix-mr/notes.md`)
- Fixed during the checks: the Marathi footnote f1 (रूप, ^5-17) had picked pi-1's रूपावचर note («सूक्ष्म भौतिक लोकाशी संबंधित»). It now has pi-1 f33 = pi-2 f2 «… भौतिक पदार्थ».

## Samples (before = the plain in use, after = the draft)

### Hindi

- ^5-87
  - before: …पर क्या यह सच नहीं कि धारा में प्रवेश कर चुका व्यक्ति मनुष्य-लोक से च्युत होकर देवताओं के लोक में जन्म लेने पर वहाँ भी धारा में प्रवेश कर चुका ही होता है? हाँ।…
  - after: …पर क्या यह सच नहीं कि स्रोतापन्न[^f18] व्यक्ति मनुष्य-लोक से च्युत होकर देवताओं के लोक में जन्म लेने पर वहाँ भी स्रोतापन्न ही होता है? हाँ। यदि स्रोतापन्न व्यक्ति मनुष्य-लोक…
- ^5-202
  - before: …पर क्या यह सच नहीं कि एक बार लौटने वाला मौजूद है… फिर न लौटने वाला मौजूद है… अर्हत् मौजूद है… दोनों प्रकार से मुक्त मौजूद है… प्रज्ञा से मुक्त मौजूद है… शरीर से…
  - after: …पर क्या यह सच नहीं कि सकृदागामी[^f25] मौजूद है…पे०… अनागामी[^f26] मौजूद है… अर्हत् मौजूद है… दोनों प्रकार से मुक्त मौजूद है… प्रज्ञा से मुक्त मौजूद है… कायसाक्षी[^f27] [वर्तनी-भेद (Syā.): kāyasakkhī] मौजूद है……
- ^5-296
  - before: …है – “भिक्षुओ, जो कुछ भी भौतिक रूप है, चाहे अतीत, भावी या वर्तमान, भीतरी या बाहरी, स्थूल या सूक्ष्म, हीन या उत्तम, दूर या पास – उसे भौतिक रूप का समूह कहा जाता…
  - after: …है – “भिक्षुओ, जो कुछ भी रूप है, चाहे अतीत, भावी या वर्तमान, भीतरी या बाहरी, स्थूल या सूक्ष्म, हीन या उत्तम, दूर या पास…
- ^5-338
  - before: …क्या सभी निर्मित परिघटनाएँ बिना किसी अपवाद के दहकती राख हैं? हाँ। पर क्या यह सच नहीं कि सुखद अनुभूति, शारीरिक सुख, मानसिक सुख, दिव्य सुख, मानवीय सुख, लाभ का सुख, सम्मान का सुख,…
  - after: …क्या सभी संस्कार बिना किसी अपवाद के दहकती राख हैं? हाँ। पर क्या यह सच नहीं कि सुखद वेदना, शारीरिक सुख, मानसिक सुख, दिव्य सुख, मानवीय सुख,…
- ^5-605
  - before: …क्या सुप्त प्रवृत्तियाँ नैतिक रूप से अनिर्धारित हैं? हाँ। क्या वे कर्म-फल रूपी नैतिक रूप से अनिर्धारित, केवल क्रिया के रूप में नैतिक रूप से अनिर्धारित, भौतिक रूप, निर्वाण, आँख का इंद्रिय-क्षेत्र… स्पर्श का…
  - after: …क्या सुप्त प्रवृत्तियाँ अव्याकृत हैं? हाँ। क्या वे विपाक रूपी अव्याकृत, केवल क्रिया के रूप में अव्याकृत, रूप,…
- ^5-711
  - before: …क्या सहायक कारण होने के प्रकार कड़ाई से अलग-अलग बँटे हुए हैं? हाँ। पर क्या यह सच नहीं कि जाँच-परख मूल है, और वह प्रधानता भी है? हाँ। यदि जाँच-परख मूल है, और वह…
  - after: …क्या प्रत्यय होने के प्रकार कड़ाई से अलग-अलग बँटे हुए हैं? हाँ। पर क्या यह सच नहीं कि जाँच-परख हेतु है, और वह प्रधानता भी है? हाँ। यदि जाँच-परख हेतु है, और…
- ^5-735
  - before: …क्या पहचान और अनुभूति की समाप्ति की ध्यान-अवस्था पहचान-रहित प्राणियों में जन्म दिलाने वाली है? हाँ। क्या पहचान और अनुभूति की समाप्ति की ध्यान-अवस्था में लीन व्यक्ति में लोभ का अभाव रूपी हितकर मूल,…
  - after: …क्या संज्ञा और अनुभव की समाप्ति की ध्यान-अवस्था संज्ञा-रहित प्राणियों में जन्म दिलाने वाली है? हाँ। क्या संज्ञा और अनुभव की समाप्ति की ध्यान-अवस्था में लीन व्यक्ति में अलोभ रूपी…
- ^5-687
  - before: …क्या हानिकर मूल हितकर मूल से सीधे जुड़ जाता है? हाँ। क्या ग़लत ढंग से मनोयोग करने वाले में हानिकर मूल उत्पन्न होता है? हाँ। क्या ग़लत ढंग से मनोयोग करने वाले में हितकर…
  - after: …क्या अकुशल मूल कुशल मूल से सीधे जुड़ जाता है? हाँ। क्या ग़लत ढंग से मनस्कार करने वाले में अकुशल मूल उत्पन्न होता है? हाँ। क्या ग़लत ढंग से मनस्कार करने वाले में…

### Marathi

- ^5-87
  - before: …या लोकात जन्मांच्या फेऱ्या करते”? हो. प्रवाहात प्रवेश केलेली व्यक्ती मनुष्यलोकातून मृत्यू पावून देवलोकात जन्म घेतल्यावर तिथेही प्रवाहात प्रवेश केलेलीच असते, नाही का? हो. जर प्रवाहात प्रवेश केलेली व्यक्ती मनुष्यलोकातून मृत्यू पावून देवलोकात जन्म…
  - after: …या लोकात जन्मांच्या फेऱ्या करते”? हो. स्रोतापन्न[^f18] व्यक्ती मनुष्यलोकातून मृत्यू पावून देवलोकात जन्म घेतल्यावर तिथेही प्रवाहात प्रवेश केलेलीच असते, नाही का? हो. जर स्रोतापन्न व्यक्ती मनुष्यलोकातून मृत्यू पावून देवलोकात जन्म घेतल्यावर तिथेही प्रवाहात…
- ^5-202
  - before: …अर्थाने आढळते”? हो. एकदा परतणारा अस्तित्वात आहे… पुन्हा न परतणारा अस्तित्वात आहे… अर्हत अस्तित्वात आहे… दोन्ही प्रकारे मुक्त अस्तित्वात आहे… प्रज्ञेने मुक्त अस्तित्वात आहे… शरीराने साक्षी असलेला [लेखनभेद (Syā.): kāyasakkhī] अस्तित्वात आहे… दृष्टी प्राप्त…
  - after: …अर्थाने आढळते”? हो. एकदा परतणारा अस्तित्वात आहे…पे०… पुन्हा न परतणारा अस्तित्वात आहे… अर्हत अस्तित्वात आहे… दोन्ही प्रकारे मुक्त अस्तित्वात आहे… प्रज्ञेने मुक्त अस्तित्वात आहे… कायसाक्षी[^f24] [लेखनभेद (Syā.): kāyasakkhī] अस्तित्वात आहे… दृष्टी प्राप्त केलेला…
- ^5-296
  - before: …नाही का – “भिक्षूंनो, जे काही भौतिक रूप भूतकाळातील, भविष्यकाळातील किंवा वर्तमानकाळातील असो, आतून किंवा बाहेर, स्थूल किंवा सूक्ष्म, हीन किंवा उत्तम, दूर किंवा जवळ असो – याला भौतिक रूपाचा समूह म्हणतात. जी काही…
  - after: …नाही का – “भिक्षूंनो, जे काही रूप भूतकाळातील, भविष्यकाळातील किंवा वर्तमानकाळातील असो, आतून किंवा बाहेर, स्थूल किंवा सूक्ष्म, हीन किंवा उत्तम, दूर किंवा जवळ असो – याला रूपाचा स्कन्ध म्हणतात.…
- ^5-338
  - before: …काय सर्व निर्मित घटना कोणताही अपवाद न करता धगधगते निखारे आहेत? हो. सुखद अनुभूती, शारीरिक सुख, मानसिक सुख, दिव्य सुख, मानवी सुख, लाभाचे सुख, सत्काराचे सुख, वाहनाचे सुख, शय्येचे सुख, सामर्थ्याचे सुख, सत्तेचे सुख,…
  - after: …काय सर्व संस्कार कोणताही अपवाद न करता धगधगते निखारे आहेत? हो. सुखद वेदना, शारीरिक सुख, मानसिक सुख, दिव्य सुख, मानवी सुख, लाभाचे सुख, सत्काराचे सुख, वाहनाचे सुख, शय्येचे…
- ^5-605
  - before: …काय सुप्त प्रवृत्ती नैतिकदृष्ट्या अनिर्धारित असतात? हो. काय, म्हणजे परिणामरूप नैतिकदृष्ट्या अनिर्धारित घटना, क्रियात्मक नैतिकदृष्ट्या अनिर्धारित घटना, भौतिक रूप, निर्वाण, डोळ्याचे इंद्रिय-क्षेत्र… स्पर्शाचे इंद्रिय-क्षेत्र? असे म्हणू नये… काय इंद्रियसुखांच्या आसक्तीची सुप्त प्रवृत्ती नैतिकदृष्ट्या अनिर्धारित…
  - after: …काय सुप्त प्रवृत्ती अव्याकृत असतात? हो. काय, म्हणजे विपाकरूप अव्याकृत धम्म, क्रिया अव्याकृत धम्म, रूप, निर्वाण, डोळ्याचे आयतन…पे०… स्प्रष्टव्याचे आयतन? असे म्हणू नये…पे०… काय इन्द्रियसुखांच्या आसक्तीची…
- ^5-711
  - before: …काय आधार असणे काटेकोरपणे ठरलेले असते? हो. परीक्षण हे मूळ आहे, आणि ते प्रमुखही आहे, नाही का? हो. जर परीक्षण हे मूळ आहे, आणि ते प्रमुखही आहे, तर नक्कीच असे म्हणायला हवे – “मुळाच्या…
  - after: …काय प्रत्यय असणे काटेकोरपणे ठरलेले असते? हो. परीक्षण हे हेतू आहे, आणि ते प्रमुखही आहे, नाही का? हो. जर परीक्षण हे हेतू आहे, आणि ते प्रमुखही आहे, तर नक्कीच असे म्हणायला हवे – “हेतूच्या…
- ^5-735
  - before: …काय ओळख आणि अनुभूती यांच्या अंताची अवस्था ओळख नसलेल्या प्राण्यांमध्ये जन्माला नेणारी असते? हो. काय, ओळख आणि अनुभूती यांच्या अंताच्या अवस्थेत प्रवेश केलेल्या व्यक्तीला लोभाचा अभाव हे हितकारकाचे मूळ, द्वेषाचा अभाव हे हितकारकाचे मूळ,…
  - after: …काय संज्ञा आणि अनुभव यांच्या अंताची अवस्था संज्ञा नसलेल्या प्राण्यांमध्ये जन्माला नेणारी असते? हो. काय, संज्ञा आणि अनुभव यांच्या अंताच्या अवस्थेत प्रवेश केलेल्या व्यक्तीला अलोभ हे कुशलाचे मूळ, अद्वेष हे कुशलाचे मूळ,…
- ^5-687
  - before: …काय हानिकारकाचे मूळ हितकारकाच्या मुळाशी जोडले जाते? हो. काय, अयोग्य रीतीने मनोयोग करणाऱ्याला हानिकारकाचे मूळ उत्पन्न होते? हो. काय, अयोग्य रीतीने मनोयोग करणाऱ्याला हितकारक मन उत्पन्न होते? असे म्हणू नये… योग्य रीतीने मनोयोग करणाऱ्याला…
  - after: …काय अकुशलाचे मूळ कुशलाच्या मुळाशी जोडले जाते? हो. काय, अयोग्य रीतीने मनस्कार करणाऱ्याला अकुशलाचे मूळ उत्पन्न होते? हो. काय, अयोग्य रीतीने मनस्कार करणाऱ्याला कुशल मन उत्पन्न होते? असे म्हणू नये…पे०… योग्य रीतीने मनस्कार…

## Unresolved

1. ↩️ markers are not touched (brief change): Hindi 2416 and Marathi 2415, against the Pāli's 2418. They are left for the senior.
2. Kathā headings without a matching closing line: Hindi 14, Marathi 19, the same as in the source. Both the heading and the closing line follow the plain in use. Listed in `titles-check-<lg>.txt`.
3. Marathi align_check: 97 repeated sentences differ, and align_hidden finds 13 unmatched. These are as in the source, not made by the re-run, and are not fixed in Phase A.
4. Termbase draft: these renderings were not found verbatim in the text, because they are compounds or inflected forms that the text words differently. Listed in `termdiff-<lg>.txt`; to be read in Phase B.
   - Hindi: 212
   - Marathi: 389
5. Footnote table terms with no use in pi-5's running text (not placed):
   - Hindi: 27
   - Marathi: 11 (pi-1 f14 शैक्ष, f26, f37, f45, f46, f47, f54, f69, f78, f80, and राग, which has no note)
6. Inline notes: the split and the language names are proposals only. `out-pi1-fn/` still has the labels and abbreviations in use. Phase B applies them after approval.

---

# Phase B (2026-12-07): written into `plain-out/` only

The user's answers are in `plain-approval.md`. There was no subtitle work, and nothing was committed, uploaded or sent over
the network.

## Decisions applied
- **Term verdicts:** all approved, as in § A.
- **paññatti:** Hindi uses «नामकरण», as pi-1, with the NEW footnote f14 at ^5-68. Marathi keeps «वर्णन».
- **Notes:** `phaseB/notes_apply.py` applies the split, 92 पाठभेद and 101 वर्तनी-भेद / लेखनभेद in both languages. It also
  applies one note form and the commentary names अट्ठकथा / टीका in both languages. «Ka.» and «?» stay as they are.
  Brackets rewritten: Hindi 29 + 7 (commentary name only), Marathi 43. The number of brackets is unchanged (354).
- **Marathi typo:** the ^5-871 note read «(?.)»; it is fixed to «(?)», as in the Pāli.

## Leftovers from the review: fixed with Pāli-anchored rules and frozen counts
- **Hindi ^5-663, ^5-810, ^5-811:** the sakadāgāmī / anāgāmī rules now also match before «…» (the «…पे०…» stage). This added
  3 + 1, giving 316 / 356.
- **Marathi ^5-87, ^5-88:** «प्रवाहात प्रवेश केलेलीच» → स्रोतापन्नच (3). sotāpanna is now 162.
- **Marathi ^5-234:** «जी … अनुभूती उत्पन्न होते, तीही» → «जो … अनुभव उत्पन्न होतो, तोही» (2). vedayita is now 4.
- **Marathi kathā titles (151)–(153):** in the headings and closing lines, «ओळख आणि अनुभूती यांविषयी» → «संज्ञा आणि अनुभव …» (6).
  saññāvedayita is now 49.

## The scan for plain wording that is left
`leftover2.py` relaxes each family's patterns and lists hits in blocks whose Pāli has the term. It covers the emphatic
and «…पे०…» forms.

**Fixed:**
- **Hindi:**
  - pañca viññāṇā «पाँचों इंद्रिय-चेतनाएँ» → «पाँच प्रकार के विज्ञान» (27). The plural agreement is carried through (9 + 3).
  - phoṭṭhabba «स्पर्श-योग्य वस्तु» → स्प्रष्टव्य (8).
  - phassa compounds «संपर्क-युक्त / रहित / सहित / संबंधी / अंतराल» → स्पर्श-… (18).
  - vokārabhava «… वाले अस्तित्व में» → भव (4), plus 1 more.
  - sammatta / micchatta-niyata and -niyāma: «सही / ग़लत की ओर नियत», «सही / ग़लत निश्चित मार्ग» → «सम्यक्त्व / मिथ्यात्व में
    निश्चित», «… का / के निश्चित मार्ग» (pi-1).
  - «ग़लत कम्म» → «मिथ्या कम्म».
  - ārammaṇa: 2 cases, including the title and closing line of kathā (86).
- **Marathi:**
  - The same niyata / niyāma family: «योग्य / चुकीच्या दिशेने …» → «सम्यक्त्वात / मिथ्यात्वात …».
  - sammā / micchā before «उपजीविके-».
  - «योग्य / चुकीच्या शब्दांचा आधार» → «सम्यक / मिथ्या वाणीचा आधार».
  - bhava «अस्तित्वातून अस्तित्वात जातो» → «भवातून भवात» (1).
  - sammā now counts 211 against the Pāli's 210. The extra hit is two renderings in one block, read and accepted.

**Listed, not fixed (unclear, or excluded on purpose in Phase A):**
- **paccaya:** «कारण» / «आधार» at ^5-439 (hetupaccayataṃ jānāti) and ^5-502 (aññamaññapaccayā), in both languages.
- **diṭṭhigatasampayutta:** «दृष्टियों में फँसने से जुड़ा» / «चुकीच्या मताशी जोडलेला» (pi-1 has «मिथ्या दृष्टि»). Bare diṭṭhigata
  follows pi-1.
- **Marathi ^5-261 / 262:** «बंधनातून सुटलेला» (visaññutto). It was excluded in Phase A; the Hindi has संयोजन.
- **Hindi:** «सही प्रयत्न» (sammappadhāna, ^5-663), «ग़लत आचरण» (kāmesumicchācāra), ^5-369 «ग़लत रास्ते», and byāpanna «दुर्भावना
  भरे चित्त» (an adjective).
- **Marathi:** «मनाचे क्लेशही» at ^5-273.
- **Deliberate exclusions, as in Phase A:**
  - bhava: «व्यक्तिगत अस्तित्व» and «अस्तित्व में»;
  - ārammaṇa: «विषय बनाकर» and «के विषय में»;
  - the cetanā verb;
  - the -iya adjectives.
- The full lists are in `leftover2-hi.txt` (317 hits / 10 families) and `leftover2-mr.txt` (1382 / 16; mostly the
  exclusions).

## Checks after the fixes (out-pi1-final/; all the same as at the end of Phase A)
- chkcopy: Hindi 73 / 73, Marathi 72 / 72.
- «…पे०…»: 4108.
- Chapter IDs: 31 OK.
- align_check:
  - Hindi 42 / 5 (danda 706 / 15);
  - Marathi 704 / 97, with align_hidden 13.
- scan_misc: clean.
- titles: 0 diffs.
- agrscan: Hindi 354 / 248, Marathi 148 / 25.

## Files written (sha1)
| File | Hindi | Marathi |
|---|---|---|
| `plain-out/AI_translation/<lang>/pi-5-<lang>-plain-rails_split_chapters/` (32 files; notes inline) | written | written |
| `plain-out/AI_translation/<lang>/pi-5-<lang>-plain.md` (book; merge 1400 segments, dashes 1801 = HEAD) | 5e61d977 | 9eea5bb8 |
| termbase, AI_translation and 3-TRANSFORMATIONS (identical) | 68a03857 | 3f69f4a4 |
| `plain-out/3-TRANSFORMATIONS/Translations/<T>/pi-5-<lang>-plain.md` (track = upload copy) | 85a6c9bb | a9f80c6a |
| lint.json / alignment.json in `plain-out/4-SYSTEM/scripts/{linter,parser}-root-text/output/` | written | written |

The merge check's only FAIL is "trailing lines after last ID". These are the footnote definitions, as in pi-4.

## Track
- **IDs kept from HEAD:**
  - Hindi: Po2JgAdicUq6k36OZ72cK / SoIclmuy8133DsmDPNIO1 / A28BHr1OaT6eJmRSCkTeA / WjnE60LMIzQETFlXoh9Hd.
  - Marathi: JEAbOQsRoBXfED9d4cqrX / v8dZnha1SsRI40G50orIF / BNNto8BaVjtSsD1HMvSLD / WjnE60LMIzQETFlXoh9Hd.
- **Transclusions:** 919, ALL OK on both inbox copies.
- **Durchens:** 83 per language, from 93 reading segments.
  - The 92 approved segments, plus karonti at ^5-868. Its edition group «(मज्झिम निकाय 3.250; अंगुत्तर निकाय 3.36)» holds a «;»,
    so the split table missed it; it was already a पाठभेद in both drafts.
  - The 101 spelling segments are dropped (88 spelling-only brackets). The 183 reference notes stay inline.
  - Each durchen has the form «lemma ༼editions in the language༽ the reading in the language». The rest of the note follows
    after «;». A blank line comes before the durchen definitions.
  - Edition names are as pi-2 to pi-4. «Ka.» and «?» are unchanged. bahūsu is कई संस्करण / अनेक आवृत्त्या, and sabbattha is
    सभी संस्करण / सर्व आवृत्त्या. Canon references stay as written.
  - The D table is in `plain-fix/phaseB/build_upload.py`.
- **↩️ markers:** carried from the HEAD tracks as they are, 5523 / 5523 in each language (Pāli 5523).
  - Per segment, the count equals the Pāli in every segment, and none were left uncarried. So item 1 of "Unresolved" above
    is settled: the 2416 / 2415 / 2418 figures there were lines, not markers.
  - Six markers per language sit inside a reference bracket, as in HEAD; see `phaseB/markers-<lg>.md`.
  - The Marathi D50 lemma was shortened to «वाजवीन», because a carried marker sat inside the longer lemma.
- **Linter and parser:** run offline with the cached language list, with 0 network attempts.
  - Both OK: durchens 83 / 83; footnotes 73 / 73 (Hindi) and 72 / 72 (Marathi); 919 alignments.
  - Warnings, as pi-4: definitions not grouped d…f; alt_titles missing.
  - `git status` on 4-SYSTEM, 1-SOURCES/Text/pi-5.md, AI_translation and the two 3-TRANSFORMATIONS folders: clean.

## Still open (for the user)
1. **Durchens to read:** the readings are translated by me, and a few are thin.
   - D30 ^5-306 (uddāna): the Hindi text already follows the Syā. reading «अतीत और भविष्य में से कुछ भाग». The main reading
     (subhaṅgo, "well divided") is not in the Hindi text; the Marathi follows the main reading.
   - These variants have no meaning difference in the language, so they show the Pāli form in brackets:
     - D35 vihessati / viharissati;
     - D45 kapiñjalaṃ;
     - D48 na aññā;
     - D65 asabyākato (meaning unclear);
     - D66 bhinditvā;
     - D36 (Marathi) lohita;
     - D67 / D70 (Marathi) padakkhiṇaṃ.
   - D4 (Marathi) and D39 (Hindi) explain their reading in brackets.
   - āvajjanā / anāvajjantassa (D54, D55, D61, D69) are rendered «आवर्जन», a term not otherwise used in the text.
2. Kathā headings without a matching closing line: Hindi 14, Marathi 19, as the source.
3. Marathi: align_check 97 and align_hidden 13, as the source.
4. The listed scan leftovers above.
5. No itemcheck, barecheck, cut scans or subtitle copies were made (brief change).
