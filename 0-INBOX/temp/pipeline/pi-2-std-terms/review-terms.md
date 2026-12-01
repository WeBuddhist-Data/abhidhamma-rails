# pi-2 (Vibhaṅga) standard-term draft, Hindi and Marathi: review (2026-11-30)

I reviewed the step-1 draft in this folder against `review-brief.md`, the audience profile
(`AI_translation/audience_profile/tipitaka-practitioner.md`), the approved pi-1 work (`../pi-1-std-terms/`), the Pāli
(`1-SOURCES/Text/pi-2.md`), the aṭṭhakathā (`1-SOURCES/Commentaries/pi-vibhanga-atthakatha.md`) and the free books.
This is a report only. No draft file was changed and nothing was committed. Counts from the copyrighted check texts
are the draft's own (I quote nothing from them). My scratch scripts are in `review/`: `tb.py`, `show.py`,
`leftover.py`, `collide.py`, `agree.py`, `case_carry.py`, `sense.py`.

## 1. Verdict

**Ready after corrections.**
- The 17 new terms are the right established words, with correct gender and Chaṭṭha Saṅgāyana brackets. Most carried
  pi-1 forms, brackets and footnotes are exact.
- Carry-over and the rules miss some cases:
  - **Pāli keys are matched case-sensitively**, so pi-1's *cetaso* चित्त is lost on *Cetaso* and *Atimāno* keeps
    अहंकार.
  - Some leftovers slip past the draft's own check: *bhavataṇhā* अस्तित्व, *kenaci* चेतना, and the Marathi
    *samuppādavāro* «परस्परावलंबी».
  - The Hindi *vipākadhamma* entries regress from pi-1 to «विपाक-धम्म», which reads as "resultant".
- Three Marathi meaning errors from the plain were not found: *vītarāgo* आसक्ती, *pīta* "drunk" and *kāmacchandassa
  uppādo*.
- Four decisions are missing: the paṭiccasamuppāda link names, the Marathi राग for *kodha*, the adjective forms
  (*sato*, *satimā*, *samāhita*) and *dhammavicaya*. *vibhava* needs a footnote if adopted.

**Count: 9 major, 33 minor.**

## 2. Problems

Line numbers are the Hindi termbase's. The Marathi numbers are the same, or up to 4 higher after line 2000.

| # | Pāli | where | what | severity | current | suggested | reason |
|---|---|---|---|---|---|---|---|
| 1 | *vipākadhammadhamma* (-ṃ 705, -o 773, -ā 924), *nevavipākanavipākadhammadhamma* (-ā 1163, -o 4857) | HI termbase | The "productive of result" triad member reads as "resultant" | major | विपाक-धम्म; न विपाक न विपाक-धम्म | विपाक उत्पन्न करने वाला धम्म; न विपाक न विपाक उत्पन्न करने वाला धम्म | *vipākā dhammā* (2098) is also «विपाक (धम्म)», so only a hyphen separates the two triad members. The pi-1 approved form is «विपाक उत्पन्न करने वाला धम्म» (pi-1 1328; `pi1-differences-hi.tsv` 924). MR «विपाक देणाऱ्या स्वभावाचा» is right. |
| 2 | *ceto / cetas* (Cetaso 308, Cetaso ca līnattaṃ 310, cetaso vikkhepo 441, ceto 469, cetasā 2514, vigatābhijjhena cetasā 2515, mettā- 3038, karuṇā- 3064, muditā-sahagatena cetasā 3068) | HI + MR | pi-1 D15 / review #33 (*cetaso* = चित्त) is not carried. The key is capitalised (*Cetaso*) and the carry-over is case-sensitive. The appamaññā formula then has «मैत्री के साथ होने वाला मन» beside «मैत्री द्वारा चित्त की विमुक्ति». | major | मन / मनाने | चित्त (MR चित्ताने, चित्ताचे); *cetosamphassa* keeps मन, as in pi-1 | Breaks *citta* / *mano*, and pi-2 is inconsistent with pi-1 (pi-1 246 *cetaso*: चित्त). |
| 3 | *māna* family: Atimāno 322, Omāno 325, Adhimāno 326, Asmimāno 327, omānaṃ jappeti 4113 | HI + MR | D20 adopts मान and term row 104 lists अतिमान, yet these keep अहंकार. Mānātimāno (324) is मानातिमान, so ch. 17 has two words for one Pāli term. | major | अति-अहंकार / अतिअहंकार; हीनता का अहंकार; उपलब्धि का झूठा अहंकार; मैं हूँ का अहंकार | अतिमान; ओमान (हीन-मान); अधिमान; अस्मिमान; ओमान पालना | One rendering per sense. Free books: अतिमान Rahul 4, ND 1, MR 6; अस्मिमान ND 6, Rahul 2; ओमान MR Ketkar 4. |
| 4 | *bhavataṇhā* (348) | HI + MR | *bhava* is left plain. Row 51 makes it भव, and *bhavo*, *bhavāsava* and *bhavesanā* are भव. This is the second-truth formula (*kāmataṇhā bhavataṇhā vibhavataṇhā*). | major | अस्तित्व की तृष्णा / अस्तित्वाची तृष्णा | भव-तृष्णा (भव की तृष्णा) / भवाची तृष्णा | Leftover of a pi-1 term in a chanted formula. Decide together with D23 *vibhava*. |
| 5 | *kenaci* (825; "by some one kind of consciousness") | HI + MR | *viññāṇa* is still चेतना | major | किसी एक प्रकार की चेतना / कोणत्यातरी चेतनेने | किसी एक प्रकार के विज्ञान से / कोणत्यातरी विज्ञानाने | The brief: "*viññāṇa* nowhere चेतना". *kenaci viññeyyo* (816) is already fixed. |
| 6 | *samuppādavāro* (247; the heading after *Paṭicca*) | MR (HI too) | MR keeps "mutual". HI drops समुत्पाद. | major | MR परस्परावलंबी उत्पत्तीचा विभाग; HI उत्पत्ति का खंड | MR समुत्पादाचा विभाग; HI समुत्पाद का खंड | The brief: "*paṭicca* nowhere mutual". pi-1 *samuppāda* is समुत्पाद, and uppāda's उत्पत्ति must not stand for *samuppāda*. |
| 7 | *vītarāgo* (3512, MR 3514) | MR | Meaning reversed: "free from lust" is rendered "lust" (plain error, not found) | major | आसक्ती | आसक्तीरहित (HI «राग से रहित») | *kāmesu vītarāgo hoti* (Ñāṇavibhaṅga, `pi-2.md` line 3401) |
| 8 | *pīta* (yellow, the kasiṇa) | MR | Wrong sense: "drunk" | major | प्यायलेला | पिवळा (as pi-1 MR) | Plain error, listed in `pi1-differences-mr.tsv` 1279 but left unfixed |
| 9 | *kodha* (Kodho 339, kodha 4239; *kujjhanā*, *kupito* रागावणे) | MR (both books) | Collision. In Marathi राग is *kodha*, but the text's bracket for *rāga* is «आसक्ती (राग)», and Hindi राग is *rāga*. The profile's reader reads both side by side. | major (user decision, both books; pi-1 approved MR राग) | राग | क्रोध (= Hindi क्रोध); the verbs may stay रागावणे | No two Pāli terms with one word, across the one term list. New decision D27. |
| 10 | *dhammavicayasambojjhaṅga* (1768, 2087, 2262, 2426) | HI + MR | HI is an ungrammatical hybrid: a genitive phrase hyphened onto -सम्बोध्यंग. MR breaks its own pattern (X-सम्बोध्यंग). | minor | HI धम्मों की छानबीन-सम्बोध्यंग; MR धम्मांची छाननी हे सम्बोध्यंग | धम्मविचय-सम्बोध्यंग, with bracket धम्मविचय (धम्मविचय), as the other six members | The chanted name. Rahul धर्म-विचय 6, ND धर्मविचय 2. pi-1 *dhammavicayo* «धम्मों की छानबीन» can stay for the bare factor. Decision D29. |
| 11 | *sambojjhaṅgaṃ bhāveti* (2403) | MR | Plain leftover | minor | जागृतीच्या अंगाची साधना करणे | सम्बोध्यंगाची साधना करणे | HI is already सम्बोध्यंग |
| 12 | *vipariyāsa* (member, 1998) | HI | Leftover. MR has विपर्यास (`backport-mr.tsv`); HI 461 and 4897 have विपर्यास. | minor | उलटा | विपर्यास | Term row 105; HI and MR should match |
| 13 | *Rūpī* (3795), *arūpī* (4588) | HI + MR | *rūpa* left as «भौतिक रूप» | minor | भौतिक रूप वाला / से रहित; MR भौतिक, भौतिक रूप नसलेला | रूप वाला / रूप से रहित; MR रूप असलेला / नसलेला | pi-1 *rūpī* «रूप वाला» (row 11) |
| 14 | *asamāhitaṃ*, *asamāhitaṃ vā cittaṃ*, *asamāhito* (2232, 2233, 3982) | HI + MR | *samāhita* (samādhi) is given *ekaggatā*'s word | minor | एकाग्रता से रहित / एकाग्र नसलेले | असमाहित / समाधी नसलेले | Keeps *samādhi* / *ekaggatā* apart (profile) |
| 15 | *gāmī* (687), *gāminiṃ* (3303), *apacayagāminī* (3167), *ācayagāminī* (3240) | HI | Masculine participle for feminine *paṭipadā* / *paññā* | minor | … की ओर ले जाने वाला | … की ओर ले जाने वाली (f. keys) | Agreement. The MR नेणारी is right. |
| 16 | *ārabbha* (3422; *yaṃ yaṃ vā panārabbha*) | HI | Not pi-1's approved form; MR has आलम्बन करून | minor | लेकर | आलम्बन बनाकर | Same formula as pi-1 (Paṭisambhidāvibhaṅga ^2-725 …) |
| 17 | *chandatā* 3926; *maññanā* 3897, *maññitattaṃ* 3902; *āghāto* 1443, *āghāto jāyati* 4307 | HI | pi-1 differences that should match pi-1 (same sense, no new context) | minor | लगन; मान लेना / मान चुका होना; आक्रोश | चाह; अपने को कुछ मानना / … मान बैठना; रोष (all pi-1) | मान लेना ("assume") also loses the conceit sense and echoes मान = *māna* |
| 18 | *Natthi* (4267; *natthi dinnaṃ*) | HI | Wrong sense: "futile" for "there is not" | minor | व्यर्थ | नहीं (pi-1) | Listed in the summary. It is a meaning fix, not an option. |
| 19 | *micchācāra* (1719, 4411) | MR (HI) | Loan (Persian गैर-), and HI and MR differ | minor | MR गैरवर्तन; HI दुराचार | मिथ्याचार (both) | ND 4, Rahul 5, Kosambi 1. *micchā* is मिथ्या (row 89). |
| 20 | *abhijjhādomanassa* 2184; *sato sampajānakārī* 2766; *samannāgataṃ iddhipādaṃ* 2337; *vīmaṃsādhipateyyaṃ* 3094; *uppannassa satisambojjhaṅgassa* 2245; *upekkhā-* / *satisambojjhaṅgassa uppādo* 2260, 2269 | MR | Plain omissions carried: a member is lost (domanassa, sato, ऋद्धिपाद, investigation, "arisen", "arising") | minor | अभिध्या; स्पष्ट जाणिवेने वागणारा; युक्त; प्रमुख असलेला; स्मृती-सम्बोध्यंग … | add the missing member, as in HI | Plain paraphrase or leftover where the Pāli has the term |
| 21 | *kāmacchandassa uppādo* (2252) | MR | Mis-segmented and negated | minor | उत्पन्न न झालेली इन्द्रियसुखांची इच्छा | इन्द्रियसुखांची इच्छा उत्पन्न होणे | Gloss "the arising of sensual desire". HI is right. |
| 22 | *kāyānupassī* 2127, *dhammānupassī* 2126, *cittānupassī viharati* 2218 | MR | Inconsistent forms in one formula: करणे / करणारा, and राहणे missing | minor | … अनुपश्यना करणे; चित्ताची अनुपश्यना करणारा | … अनुपश्यना करणारा; … अनुपश्यना करत राहणे | Identical Pāli, identical translation (profile) |
| 23 | *muditāyanā* 3071, *muditāyitattaṃ* 3070; *muditāsahagatena* / *-gataṃ* 3023, 3079; *mettā- / karuṇā- / muditā- / upekkhācetovimutti* | MR | «मुदिता घेणे» is unidiomatic (HI keeps the plain verb); «असलेली» (f) against «असलेला» for mettā and karuṇā; a double genitive | minor | मुदिता घेणे; मुदितेसह असलेली; मैत्रीची चित्ताची विमुक्ती | मुदित होणे / मुदितायुक्त स्थिती; मुदितेसह असलेला; मैत्रीद्वारे चित्ताची विमुक्ती | Agreement and idiom; parallel to HI «मैत्री द्वारा» |
| 24 | *kiriyā* (207, 2nd sense, *pāpakiriyā*) | HI | Collision: *kiriyā* rendered कम्म | minor | कम्म | करना / कृत्य (MR करणे) | The धम्म / कम्म rule turned the plain कर्म into कम्म mechanically. *kiriyā* ≠ *kamma*. |
| 25 | *kusalākusalānaṃ dhammānaṃ vipākā* (1791) | HI | Adds कम्म; the Pāli has *dhammānaṃ* | minor | कुशल और अकुशल कम्म के विपाक रूपी धम्म | कुशल और अकुशल धम्मों के विपाक | MR is right |
| 26 | *saddhammaṃ* (MR 433) | MR | Agreement after f→m | minor | खरी धम्म | खरा धम्म | धम्म is m |
| 27 | *Sammappadhānavibhaṅgo* (146) | HI | Singular, against «स्मृतिप्रस्थानों का विश्लेषण» and MR plural | minor | सम्यक प्रधान का विश्लेषण | सम्यक प्रधानों का विश्लेषण | Consistency |
| 28 | *kusalato* 3163, *bhūmīsu kusalābyākate paññā* 3399, *rūpāvacarārūpāvacarakusalābyākate* 3446 | HI | मन is added for an implicit *citta* | minor | … कुशल मन | … कुशल चित्त | *citta* / *mano* |
| 29 | *cuti* 1570, *cavanatā* 1558, *cuto* 3806 | HI + MR | One word, four wordings, and HI and MR differ | minor | HI च्युत होना / च्युत होने की अवस्था / जीवन पूरा करना; MR मृत्यू / निघून गेलेली स्थिती / मृत्यू पावणे | च्युति (MR च्युती) throughout, or मृत्यु throughout; back-port to pi-1 (मरना) | One term list. Summary item 15 only fixed MR *cuti*. |
| 30 | footnote प्रतिसम्भिदा | `footnotes-*.tsv` | *nirutti* is narrower than the aṭṭhakathā (*tasmiṃ atthe ca dhamme ca yā sabhāvanirutti*, line 3752) | minor | उन धम्मों की भाषा का ज्ञान / त्या धम्मांच्या भाषेचे ज्ञान | उस अर्थ और धम्म की भाषा का ज्ञान / त्या अर्थाच्या व धम्माच्या भाषेचे ज्ञान | Accuracy for the Vibhaṅga's sense |
| 31 | footnote मात्सर्य (pi-1 text) | `footnotes-*.tsv` | Does not fit pi-2: the Khuddakavatthu has five *macchariya* (āvāsa, kula, lābha, **vaṇṇa**, **dhamma**). Praise and the Dhamma are not «वस्तु». | minor (changes an approved text: user) | अपनी वस्तु दूसरों के साथ न बाँटना / आपली वस्तू इतरांना न देणे | अपने निवास, कुल, लाभ, प्रशंसा या धम्म में दूसरों की भागीदारी न सह पाना / आपल्या निवास, कुळ, लाभ, प्रशंसा किंवा धम्म यांत इतरांचा वाटा सहन न होणे | "Do carried footnotes still fit every pi-2 context" |
| 32 | *paṭisambhidā* form | term row 108 | प्रतिसम्भिदा is a back-formation. The Sanskrit is प्रतिसंविद्, and the attested Hindi form is the Pāli पटिसम्भिदा (check 22 against 4; ND 1 against 0). | minor (user's choice) | प्रतिसम्भिदा | keep, or पटिसम्भिदा as a third Pāli-form exception beside धम्म / कम्म | Evidence |
| 33 | *diṭṭhigata* (1749, 1803, 2009, 3891) | MR (both books) | The approved pi-1 «चुकीचे मत» against HI «दृष्टियों में फँसना». चुकीचा is the word मिथ्या replaced. | minor | चुकीचे मत / चुकीची मते | दृष्टीत अडकणे (as HI), at both books' next pass | One term list |
| 34 | *manosañcetanā(hāro)* (4650) | HI + MR (both books) | *sañcetanā* has its own word, संचेतना (row 90), but here it is चेतना (pi-1 approved) | minor | मानसिक चेतना (रूपी आहार) | मनःसंचेतना (रूपी आहार) / मनाची संचेतना | *cetanā* / *sañcetanā* |
| 35 | *agati* (D25; *chandāgati* …) | HI + MR | मार्ग is *magga*'s word (and *patho*'s) | minor | अनुचित मार्ग / अयोग्य मार्ग | अनुचित गति / अयोग्य गती | Avoid a third Pāli word on मार्ग |
| 36 | *asaññasattānaṃ* (4706) | MR (HI) | Plain paraphrase of a technical name | minor | संज्ञा नसलेला | असंज्ञसत्त्व (ND असंज्ञ 60) | Established term |
| 37 | *aṭṭhaṅgiko maggo* (1694) | HI + MR | The paraphrase stays | minor (optional) | आठ अंगों वाला मार्ग | अष्टांगिक मार्ग | Rahul 9, ND 1 |
| 38 | brackets ऋद्धि (इद्धि), प्रधान (पधान) | `brackets.tsv` | Only the compounds are bracketed; *iddhi* and *padhāna* also occur alone | minor | – | add both | First use per chapter |
| 39 | *sato*, *satimā*, *sampajāno*, *sato sampajānakārī* (2516, 1717, 1677, 2766) | HI + MR (both books) | The adjectives stay plain while the nouns are स्मृति / सम्प्रजन्य | minor (decision D28) | सजग; स्पष्ट समझ रखते हुए | स्मृतिमान् / सम्प्रजान (or «स्मृति से युक्त», «सम्प्रजन्य से युक्त») | Kosambi स्मृतिमान 10, Rahul सम्प्रजान 1 |
| 40 | *jīvitindriyassupacchedo* (1566) | MR | Leftover «जीवनशक्तीच्या इन्द्रियाचा» | minor | जीवनशक्तीच्या इन्द्रियाचा विच्छेद | जीवितेन्द्रियाचा विच्छेद | Row 27 |
| 41 | *abbhutadhammaṃ* (3131), *asaddhammā* (502) | MR | The plain घटना / शिकवण for *dhamma* is left | minor | अद्भुत घटनांचे वर्णन; खऱ्या शिकवणीच्या विरुद्ध … | अद्भुत धम्म (one of the nine aṅgas); असद्धम्म / वाईट गुण | धम्म in every sense (profile) |
| 42 | *apariyāpannā* / *-meva* | pi-1 HI (note) | pi-2's «न समाया हुआ» is right with धम्म m. pi-1's approved «न समाई हुई» is an agreement slip in pi-1. | minor (pi-1 back-port) | pi-1 न समाई हुई | न समाया हुआ | Seen in `pi1-differences-hi.tsv` 970 / 3350 |

(Rows 10–42 are the 33 minor ones.)

## 3. Collisions

- **Found:**
  - *vipāka* / *vipākadhamma*: HI «विपाक» / «विपाक-धम्म» (#1).
  - *citta* / *mano*:
    - *ceto*, *cetasā* left as मन (#2);
    - an added मन for an implicit *citta* (#28).
  - *samādhi* / *ekaggatā*: *asamāhita* «एकाग्रता से रहित» (#14).
  - One term, two words:
    - *māna* is मान and अहंकार (#3);
    - *bhava* is भव and अस्तित्व (#4);
    - *cuti* (#29).
  - Two terms, one word:
    - MR राग for *kodha* against the bracket «आसक्ती (राग)» (#9);
    - *kiriyā* / *kamma* कम्म (#24);
    - *sañcetanā* / *cetanā* चेतना in *manosañcetanā* (#34);
    - मार्ग for *magga*, *patho* and *agati* (#35);
    - HI उत्पत्ति for *samuppāda* in *samuppādavāro* (#6).
- **Checked and clean** (scan of every entry by Pāli stem against standard word, `review/collide.py`):
  - *vedanā* / *vedayita*: वेदना / अनुभव. अनुभव also appears only as the verb for *muta* and *paccanubhoti*.
  - *taṇhā* / *rāga* / *lobha*: तृष्णा / राग (MR आसक्ती) / लोभ.
  - *ñāṇa* / *paññā* / *vijjā*: ज्ञान / प्रज्ञा / विद्या. *abhiññā* «उच्च ज्ञान» awaits D15a.
  - *viññāṇa* / *cetanā*, apart from #5.
  - *hetu* / *mūla* / *paccaya*: हेतु / मूल / प्रत्यय.
  - *khandha* / *rāsi*: no *rāsi* entry; *dukkhakkhandha* is पुंज.
  - *āyatana* / *dhātu*.
  - *nirodha* / *nibbāna*. *nirodhataṇhā* «निरोध की तृष्णा» follows the Pāli's own word.
  - *samudaya* / *uppāda*, apart from #6.
- **A placement risk, not a collision:** *upādānaṃ taṇhāhetukaṃ* «जिसका हेतु तृष्णा है» (ch. 6) and *hetumhi
  ñāṇaṃ* (ch. 16) use हेतु in the cause sense. The हेतु footnote (root sense) must not be placed on them.

## 4. Decisions

- **D5b** (*sasaṅkhāra*; *saṅkhata* / *asaṅkhata*): **agree.**
  - ससंस्कारिक has 0 free-book attestations (manuals only), but it is the Abhidhamma term.
  - Keep निर्मित / अनिर्मित, although असंस्कृत has ND 80. *asaṅkhatā dhātu* (1147) is the most visible spot.
- **D15a** (*paṭipadā*, *abhiññā*): **agree**, प्रतिपदा with a footnote and अभिज्ञा (Rahul 37, ND 33).
  - The fourth truth reads badly as «… की ओर ले जाने वाला प्रगति».
  - With प्रतिपदा, the *gāminī* entries must become feminine (#15).
- **D15b** (sense names): **partly disagree.** The hybrids in the Āyatana-, Dhātu- and Indriyavibhaṅga read poorly
  («आँख-इन्द्रिय», «शरीर-इन्द्रिय», «कान से होने वाले विज्ञान की धातु»), and the manuals use चक्षु (ND 533,
  Rahul 116), श्रोत्र and चक्षुरिन्द्रिय (ND 45). Decide **before step 2, once for both books**; do not defer past
  pi-2. Recommend चक्षु, श्रोत्र, घ्राण, जिह्वा, काय.
- **D16** (title spelling): **agree**, विभङ्ग where the Pāli title is given. The termbase heading keys (3, 4, 4859)
  should then follow pi-1's title pattern «विभङ्ग (विस्तृत विश्लेषण)», not the bare paraphrase.
- **D17** (*vāyāma*): **agree**, व्यायाम (Rahul 10, ND 10), also in Marathi (सम्यक व्यायाम).
- **D19** (Marathi conjuncts): **agree**, keep for consistency with pi-1. Ketkar writes स्कंध 3 and Kosambi स्कन्ध 3,
  so a Marathi reader should still confirm.
- **D20** (new terms): **agree (a)**, adopt and back-port.
  - अप्रमाण (ND 22, Rahul 10) is right for *appamaññā*. ब्रह्मविहार (ND 12) translates another Pāli word.
  - स्मृतिप्रस्थान is acceptable (check 30). The free books prefer स्मृत्युपस्थान (ND 17).
  - Complete the *māna* family (#3).
  - Option for *cetovimutti*: चेतोविमुक्ति (Rahul 17, ND 3) as the fixed term.
- **D21** (*chanda*, *kāma*): **agree for छन्द, कामच्छन्द, कामराग** (ND 72, Rahul 34; कामच्छन्द 10).
  - Bare काम ("work" in everyday Hindi and Marathi, as in *vivicceva kāmehi* «कामों से अलग होकर») needs a footnote
    under the profile's rule.
  - Otherwise keep इन्द्रिय-सुख for the bare noun.
- **D22** (*somanassa* / *domanassa*): **agree**, सौमनस्य / दौर्मनस्य (ND 101 / 39, Rahul 4 / 5), including the
  faculties and the elements.
- **D23** (*vibhava*): **agree only with a footnote.** Hindi विभव everyday means "wealth, splendour", so
  विभव-तृष्णा would mislead. Change *bhavataṇhā* (#4) in the same pass.
- **D24** (new footnotes): **agree on both.**
  - अनुशय: the "remorse" sense is real (Sanskrit lexicons), so the note is borderline but defensible.
  - प्रतिसम्भिदा: correct the *nirutti* clause (#30).
- **D25** (*agati*): **agree to avoid मिथ्या.** Prefer «अनुचित गति / अयोग्य गती» over «… मार्ग» (#35).
- **Missing decisions:**
  - **D26 paṭiccasamuppāda link names** (pi-2 ch. 6, the Saccavibhaṅga *dukkha* definition, the Paṭisambhidā chapter).
    These are chanted by these readers. Recommend, for both books:
    - नामरूप (ND 68), षडायतन (ND 35), जरामरण (ND 77, Rahul 7), परिदेव, उपायास (Rahul 31) for the current «नाम और रूप»,
      «छह आयतन», «बुढ़ापा और मृत्यु», विलाप, निराशा;
    - keep जन्म for *jāti*, because जाति = caste for the Ambedkarite readers.
  - **D27 MR *kodha***: क्रोध instead of राग (#9), both books.
  - **D28 adjective forms**: *sato* / *satimā* / *sampajāno* / *samāhita* (#14, #39); also अष्टांगिक मार्ग (#37).
  - **D29 *dhammavicaya***: धम्मविचय in the bojjhaṅga name (#10).
  - **Also needs the user:** the मात्सर्य footnote text for pi-2's five kinds (#31).

## 5. Checked and fine

- **Sampled entries:**
  - Hindi: 153 changed entries, every 10th of the 1,525 (`review/ch-hi.tsv`), spread over the whole termbase, so
    over all 18 chapters.
  - Marathi: 153 changed entries, every 10th from the 5th, of the 1,528 (`review/ch-mr.tsv`).
  - All sampled entries are fine apart from the rows above.
- **Formula families, searched in full:**
  - paṭiccasamuppāda (प्रत्यय chain), satipaṭṭhāna, sammappadhāna, iddhipāda, bojjhaṅga, maggaṅga, jhāna,
    appamaññā, sacca, paṭisambhidā, āyatana, dhātu, indriya, khandha / upādānakkhandha;
  - the problems found are only those listed above.
- **The 17 new terms:** right established forms, gender and CS brackets. *samudaya*, *nirodha* and *samāpatti* rightly
  have no Hindi bracket.
- **Carried pi-1 forms:** 1,195 Hindi and 1,227 Marathi senses match pi-1 exactly. The case-insensitive pass found the
  8 / 7 further keys behind #2, #3 and #13.
- **Footnotes:** the carried texts are identical to the approved pi-1 files, including the MR `footnote_alt`.
- **Meaning fixes:** 16 of the summary's 17 are present and right (*viññāṇa* apart from #5, *upādinnā* with its second
  sense, *siyā*, *saṃkilesika*, *dhammapaṭisambhidā*, *amanussa*, *assutavā*, *anāsevanā*, *khandhassa* पुंज, *Sīla*,
  *Sakkāya* …). Items 2 (#6) and 15 (#29) are incomplete.
- **Leftovers:**
  - no धर्म, no कर्म (except कर्मान्त) in either termbase;
  - the nuqta loans left are the ones the summary lists, none of them term words;
  - honorifics, सम्यक्सम्बुद्ध and the Marathi *diṭṭhigata* note are as stated.
- **Agreement:** a scan of participles before every gender-changed term found one error (#26). The new Marathi
  masculine धातू and neuter विज्ञान / इन्द्रिय / आलम्बन agree everywhere I looked.
