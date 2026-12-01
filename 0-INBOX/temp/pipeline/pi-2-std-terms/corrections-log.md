# pi-2 step-1 corrections log (2026-11-30)

Applied as `correct-brief.md` asks ("Yes, apply all": the 42 problems of `review-terms.md` and its recommendation on every
decision). Rebuilt with `build_std.py --write` (reproducible: two runs, identical hashes), `make_term_list.py`,
`check_std.py` (extended); counts for pi-1 by `backport_count.py`. The step-1 draft is kept in
`backup-before-corrections/`. Nothing outside this folder changed; nothing committed; nothing quoted from the copyrighted
references.

**Totals.** Changed entries against the plain: Hindi 1,525 → **1,656** of 4,969, Marathi 1,528 → **1,661** of 4,971
(against the draft: 311 / 317 entries changed). Footnotes: Hindi 15 → **18**, Marathi 17 → **20** (new प्रतिपदा, काम,
विभव; मात्सर्य rewritten; प्रतिसम्भिदा corrected). Term list 109 → 126 rows; brackets 94 → 111.

## The 42 problems

| # | status | what was done |
|---|---|---|
| 1 | applied | HI *vipākadhammadhamma* (5 entries) «विपाक उत्पन्न करने वाला धम्म» / «न विपाक न विपाक उत्पन्न करने वाला धम्म», as pi-1 (the *vipāka* rule) |
| 2 | applied | root cause fixed: the carry-over matches Pāli keys case-insensitively (42 / 47 more senses carried; only *Cetaso*, HI *Rūpī* and MR *Sīla* changed the result); a *ceto* / *cetas-* rule makes the rest चित्त (10 senses each: *ceto*, *cetasā*, *cetaso vikkhepo*, *cetaso utrāso*, the appamaññā formula …); *cetosamphassa* keeps मन |
| 3 | applied | the *māna* rule now covers *atimāna*, *omāna*, *adhimāna*, *asmimāna*: अतिमान, हीनमान, अधिमान, अस्मिमान, «हीनमान पालना / बाळगणे»; MR *ātimāno* अतिमान. हीनमान, not ओमान: by count (ND 1, check 5; ओमान 0, and reads as the country) |
| 4 | applied | *bhavataṇhā* भवतृष्णा (both), with *vibhavataṇhā* विभवतृष्णा and *kāmataṇhā* कामतृष्णा (D23) |
| 5 | applied | *kenaci* «किसी एक प्रकार के विज्ञान से» / «कोणत्यातरी विज्ञानाने» |
| 6 | applied | *samuppādavāro* «समुत्पाद का खंड» / «समुत्पादाचा विभाग» |
| 7 | applied | MR *vītarāgo* «आसक्तीरहित» |
| 8 | applied | MR *pīta* पिवळा (the Hindi entry's own gloss is "drunk, in asitapīta", left) |
| 9 | applied | MR *kodha* क्रोध (D27); the verbs रागावणे stay |
| 10 | applied | «धम्मविचय-सम्बोध्यंग» both languages, compound member धम्मविचय (D29); no bracket, since the Pāli form is the same |
| 11 | applied | MR «सम्बोध्यंगाची साधना करणे» |
| 12 | applied | HI *vipariyāsa* विपर्यास (rule; now also a pi-1 back-port item, `backport-hi.tsv`) |
| 13 | applied | *Rūpī* «रूप वाला» (HI, by the case-insensitive carry) / «रूप असलेला»; *arūpī* «रूप से रहित» / «रूप नसलेला». pi-1 MR *rūpī* «भौतिक» has the same slip: back-port |
| 14 | applied | *asamāhita* असमाहित, also *samāhita* समाहित (the same root cause), both languages (D28). Marathi असमाहित, not «समाधी नसलेले»: one term list |
| 15 | applied | HI *gāminiṃ*, *apacayagāminī*, *ācayagāminī* «… वाली»; *gāmī* gains a feminine sense «गामिनी» for «दुःखनिरोधगामिनी प्रतिपदा» (both languages, D15a) |
| 16 | applied | HI *ārabbha* «आलम्बन बनाकर» |
| 17 | applied | *maññanā*, *maññitattaṃ*, *āghāto*, *āghāto jāyati* as pi-1; *chandatā* छन्द (D21 replaces pi-1's चाह) |
| 18 | applied | HI *Natthi* «नहीं» |
| 19 | applied | मिथ्याचार both (*micchācāra* rule on every sense), «कामों में मिथ्याचार» |
| 20 | applied | MR members restored: *abhijjhādomanassa*, *sato sampajānakārī*, *samannāgataṃ iddhipādaṃ*, *vīmaṃsādhipateyyaṃ* «परीक्षण प्रमुख असलेला», *uppannassa satisambojjhaṅgassa*, *upekkhā-* / *satisambojjhaṅgassa uppādo*; the same kind also fixed in *paṭipadaṃ dandhābhiññaṃ* and the four *agati* entries |
| 21 | applied | MR *kāmacchandassa uppādo* «कामच्छन्द उत्पन्न होणे» |
| 22 | applied | MR *kāyānupassī*, *dhammānupassī* «… अनुपश्यना करणारा»; *cittānupassī viharati* «… करत राहणे» |
| 23 | applied | MR «मुदित होणे», «मुदितायुक्त स्थिती», «मुदितेसह असलेला»; the double genitive ended by D20 «मैत्री-चेतोविमुक्ती» … |
| 24 | applied | HI *kiriyā* (*pāpakiriyā*) «करना» |
| 25 | applied | HI «कुशल और अकुशल धम्मों के विपाक» |
| 26 | applied | MR «खरा धम्म»; the Hindi had the same slip, «सच्चा धम्म» |
| 27 | applied | HI «सम्यक प्रधानों का विश्लेषण» |
| 28 | applied | HI «कुशल चित्त», «… अव्याकृत चित्त (में प्रज्ञा)» in the three keys, and *Kāmāvacarakusalābyākate paññā* (the same slip). pi-1 *kusalato*, *akusalato* «… मन»: back-port |
| 29 | applied | च्युति / च्युती for *cuti*, *cavanatā*; च्युत for *cuto*; both languages. Back-port pi-1 *cuti* मरना / मृत्यू |
| 30 | applied | the प्रतिसम्भिदा note: «उस अर्थ और धम्म की भाषा का ज्ञान (निरुक्ति)» / «त्या अर्थाच्या व धम्माच्या भाषेचे ज्ञान (निरुक्ती)» |
| 31 | applied | the मात्सर्य note rewritten for the five kinds, the same in both books (`footnotes-*.tsv`); pi-1 untouched, listed as a back-port proposal |
| 32 | applied (keep) | प्रतिसम्भिदा kept, the review's first option: the profile allows only धम्म and कम्म in the Pāli form; पटिसम्भिदा stays open for the user |
| 33 | applied | MR *diṭṭhigatānaṃ (pahānāya)*, *diṭṭhigataṃ*, and *gatāni* (the same) «दृष्टींमध्ये अडकणे (सोडणे)», as the Hindi. pi-1's approved «चुकीचे मत» (3 entries): back-port |
| 34 | applied | *manosañcetanāhāro* «मनःसंचेतना रूपी आहार» / «मनःसंचेतनेचा आहार» (one term list rather than the MR «मनाची संचेतना»). pi-1 *manosañcetanā*: back-port |
| 35 | applied | «अनुचित गति» / «अयोग्य गती» (D25), «अनुचित गति में जाना» / «अयोग्य गतीने जाणे» |
| 36 | applied | *asaññasattānaṃ* असंज्ञसत्त्व, both |
| 37 | applied | अष्टांगिक, «अष्टांगिक मार्ग» (D28) |
| 38 | applied | brackets ऋद्धि (इद्धि), प्रधान (पधान) added |
| 39 | applied | *sato*, *satimā* स्मृतिमान; *sampajāno*, *sampajāna* सम्प्रजान; *sampajānakārī* «सम्प्रजन्य के साथ आचरण करना» (not «काम करना»: काम is *kāma* now) / «सम्प्रजन्याने वागणारा» (D28) |
| 40 | applied | MR «जीवितेन्द्रियाचा विच्छेद» |
| 41 | applied | *abbhutadhammaṃ* «अद्भुत धम्म», *asaddhammā* असद्धम्म, both languages (the Hindi had the same plain words) |
| 42 | applied (pi-1 only) | nothing to change in pi-2; pi-1 HI *apariyāpannā*, *apariyāpannameva* «न समाई हुई» listed in `pi1-backport-proposal.md` |

Not applied: none. Applied differently: #3 (हीनमान instead of ओमान), #14 (Marathi असमाहित), #34 (Marathi मनःसंचेतना),
#39 (*sampajānakārī* «… आचरण करना»); all logged above.

Also found by the extended checks and fixed: MR *mānana* «मान» (reverence) → आदर and *appatisso* «आदर न ठेवणारा» (मान
is *māna*'s word); MR *vigatābhijjhena* (हव्यास); MR *guṇesu*, *guṇehi* कामगुण and *pātabyataṃ āpajjati* (इन्द्रियसुख);
MR *rūpataṇhā* «सूक्ष्म भौतिक लोकाची तृष्णा» (अस्तित्व); the *abhijānanta* participle अभिज्ञा; *Cakkhāyatana* keys (the
sense-name rule now also matches *cakkh-*).

## The decisions as applied

- **D5b:** ससंस्कारिक for *sasaṅkhārena* (1 sense each); निर्मित / अनिर्मित kept; the samādhi formula's
  *sasaṅkhāraniggayhavāritagata* is another sense and keeps बलपूर्वक / प्रयासाने.
- **D15a:** प्रतिपदा (new footnote), «दुःखनिरोधगामिनी प्रतिपदा», «कष्टदायक प्रतिपदा»; अभिज्ञा (f).
- **D15b:** the chosen set: चक्षुविज्ञान … कायविज्ञान, मनोविज्ञान (one word, the manuals' form); चक्षुरिन्द्रिय,
  श्रोत्रेन्द्रिय, घ्राणेन्द्रिय, जिह्वेन्द्रिय, कायेन्द्रिय (sandhi; मन-इन्द्रिय stays); «चक्षु का आयतन», «चक्षु की धातु»,
  «चक्षुविज्ञान की धातु», «चक्षु का स्पर्श» (the genitive of the 12- and 18-member lists); the bare organ चक्षु … काय;
  Marathi चक्षू, श्रोत्र, घ्राण, जिह्वा, काय («चक्षूचे आयतन», «चक्षूचा धातू»). By the profile, *kāya* as the physical body
  in plain narrative (satipaṭṭhāna, the body parts) and the body door (*kāyakamma* …) keeps शरीर; the mental body काया.
  101 / 99 senses; about 1,000 occurrences in about 225 lines of each pi-2 text for step 3.
- **D16:** «विभङ्ग (विस्तृत विश्लेषण)» / «विभङ्ग (विश्लेषण)» on the three title keys.
- **D17:** व्यायाम, «सम्यक व्यायाम»; the verb stays.
- **D19:** conjuncts kept; a Marathi reader to confirm.
- **D20:** the new terms adopted (back-port: `backport-*.tsv`); the *māna* family completed; चेतोविमुक्ति fixed,
  «मैत्री-चेतोविमुक्ति» ….
- **D21:** छन्द, कामच्छन्द, कामराग; bare *kāma* काम with a footnote; the *kāma* compounds कामास्रव, कामोपादान, कामधातु,
  कामगुण, कामवितर्क, कामसंज्ञा; Marathi «छन्द-आसक्ती».
- **D22:** सौमनस्य / दौर्मनस्य, «सौमनस्य-इन्द्रिय», «सौमनस्य की धातु».
- **D23:** विभव with a footnote; भवतृष्णा, विभवतृष्णा, कामतृष्णा; «विभव की दृष्टि» / «विभवाची दृष्टी», MR «भवाची दृष्टी».
- **D24:** both footnotes kept, *nirutti* corrected.
- **D25:** «अनुचित गति» / «अयोग्य गती».
- **D26:** नामरूप, षडायतन, जरामरण, परिदेव, उपायास; जन्म kept.
- **D27:** MR क्रोध.
- **D28:** स्मृतिमान, सम्प्रजान, समाहित / असमाहित, अष्टांगिक.
- **D29:** धम्मविचय-सम्बोध्यंग.
- **मात्सर्य note:** rewritten (pi-2), back-port proposal (pi-1).

## Check results (`check-results.txt`)

- Parse check (build_std, the Hindi adherence parser, adherence_loose): Hindi 4,969, Marathi 4,971 lines, **0 errors**.
- Agreement scan: 1,456 / 1,066 term occurrences in changed senses, **0 flagged**.
- Removed forms, any key (now also परस्पर, उच्च ज्ञान, अनस्तित्व, «अस्तित्व की तृष्णा», विपाक-धम्म, प्रगति / वाटचाल,
  इन्द्रिय-सुख, «चित्त की विमुक्ति», the plain link names, «से होने वाला विज्ञान», आँख / डोळ, गैरवर्तन, «चुकीचे मत»,
  अहंकार): **none** (exceptions recorded: the narrative eye of *apparajakkha*, परस्पर for *aññamañña*).
- Plain words of the term list in entries whose Pāli has the term: **0 / 0**.
- pi-1 forms, keys matched case-insensitively: approved pi-1 rendering 1,201 / 1,229 senses (72 / 79 under a key that
  differs from pi-1's only in case); changed from the approved pi-1 form by a decision or review fix 67 / 92 (all listed in
  `decided-backport-*.tsv`); new pi-2 terms in senses pi-1 left plain 13 / 12; **not the approved form otherwise: 0 / 0**.
- Review leftovers, Pāli-anchored, every sense (अहंकार in *māna*, «अस्तित्व की तृष्णा», चेतना in a *viññāṇa* entry, परस्पर,
  मन in *ceto* keys, आँख / कान / नाक / जीभ in sense-faculty keys, प्रगति, प्रयास for *vāyāma*, अनस्तित्व and the plain
  words of every decided term): **0 / 0**.
- Feminine *gāminī* agreement: **0 / 0** masculine.
- Collisions the review found (MR राग for *kodha*, कम्म for *kiriyā*, चेतना for *sañcetanā*, मार्ग for *agati*, उत्पत्ति for
  *samuppāda*, विपाक / विपाक-धम्म, ज्ञान for *abhiññā*): **0 / 0**. The term list: **0** standard words that are the
  standard of two rows. The scan of standard words in entries whose Pāli lacks the term (`collisions-*.tsv`): Hindi 6
  (3 everyday काम 'work': *vattati*, *asakkaccakiriyatā*, *akammañño*, for step 3), Marathi 8 (implicit चित्त, गती as
  destination): none is a second Pāli term.

## pi-1 back-port

`pi1-backport-proposal.md`: 22 items (15 decision items, 6 review fixes, the मात्सर्य note), about 161 Hindi and 165
Marathi pi-1 entries; pi-1 untouched.
