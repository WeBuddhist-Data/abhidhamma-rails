# pi-4 (Puggalapaññatti) standard terms: step-1 summary (draft, 2026-12-03)

The main session saved this from the agent's reply (the harness refused the agent's write). It follows `step1-brief.md` and builds on the approved pi-1 and the re-approved pi-2 and pi-3. Nothing outside this folder changed.

## Files

- **Std termbases:** 2,144 entries each, with the same Pāli sense list and order as the plain. The plain backups are checksum-verified.
- **`term-list.md`:** 98 rows (64 pi-1, 22 pi-2, 0 pi-3, 12 new).
- **Brackets:** 87.
- **Footnotes:** 8 per language.
- **Reproducible:** `build_std.py --write` + `make_term_list.py` regenerate everything byte for byte (two runs). sha256 (first 16):

  | file | sha256 |
  |---|---|
  | Hindi std | 27c11bc5fce08a0d |
  | Marathi std | 8b1873caf145460b |
  | footnotes-hi | dc47cf32d4b20513 |
  | footnotes-mr | 9e58d95c5f6386dc |
  | brackets | 28e9f3bd0901a617 |
  | term-list | 203b74b8d17a7619 |

## Changed entries

| | Hindi | Marathi |
|---|---|---|
| entries changed (of 2,144) | 405 | 382 |
| carried with an approved rendering (pi-3 / pi-2 / pi-1) | 32 / 83 / 2 | 37 / 82 / 2 |
| plain kept by an approved book (pi-3 / pi-2 / pi-1) | 27 / 260 / 23 | 27 / 234 / 16 |
| senses changed by a pi-4 rule (term rules and loans) | 168 | 130 |
| back-port items | 0 | 0 |

### Build order

1. **Carry-over:** pi-3 first, then pi-2, then pi-1. A carried sense is frozen.
2. **Term rules:** the pi-4 rules, then pi-3's, pi-2's and pi-1's. Each is Pāli-anchored.
3. **Profile stage:** loans, धम्म / कम्म (also कर्म inside a word, e.g. पापकर्म), conjuncts. *pāpakiriyā* is «पाप करना» / «पाप करणे», as in pi-2.

### Approved forms applied where the pi-4 plain had other wording

- **Paths and persons:** विमोक्ष, समापत्ति, शैक्ष / अशैक्ष, निश्चित, प्रतिपदा (f), च्युति / च्युत, क्षय, लोकोत्तर.
- **Mental qualities:** सम्प्रजान / सम्प्रजन्य, समाहित / असमाहित, अभिध्या…, अनुकंपा / सहानुभूति, मिथ्यात्व, मात्सर्य…, क्रोधी, अपत्राप्य, स्मृति.
- **धम्म** with its agreement.
- **Other pi-1 / pi-2 forms:** उपायास, परामर्श, दुराचरण, विवाद, मलिनता / मनाचा कलंक, एकरूपता, सोया रहना / सुप्त राहणे, मध्यम, ज्ञान, गुरु, पुरुष, उत्पन्न, जीवन चलाना, संचेतना.
- **Marathi only:** बळ, दीप, त्यागी, प्रत्यवेक्षण, शारीरिक / वाचिक, अप्रसन्नता, आदर / गौरव, आस्रवरहित.

### Loans replaced

**Hindi:**
- बाकी → शेष, रवैया → वृत्ति, चालबाज़ी → धूर्तता, साफ़ → स्पष्ट, सलाह → उपदेश;
- चीज़ → वस्तु, दवाइयाँ → औषधियाँ, आदमी → पुरुष, गवाह → साक्षी, ज़रूरी सामान → आवश्यक सामग्री;
- बेचैन → अशांत, ज़्यादा → अधिक, खुद → स्वयं, आवाज़ → घोष, कफ़न → शव-वस्त्र;
- दहलीज़ → देहली, जेलर → कारागार-रक्षक, डाकू → चोर, ज़मीन → भूमि, मज़दूर → श्रमिक;
- भरोसेमंद → विश्वसनीय, रिश्वत → घूस, नुकसान → हानि, तराज़ू → तुला, कमज़ोरी → दुर्बलता, नज़र → दृष्टि.

**Marathi:**
- गैरवर्तन → मिथ्याचार, नाराजी → असंतोष, कदर → जाण;
- माणूस → पुरुष (only for *purisa*), आवाज → घोष, जमीन → भूमी, मजूर → कामगार, तराजू → तुला.

## Gender changes (for step 3)

| term | Hindi | Marathi |
|---|---|---|
| प्रज्ञप्ति / प्रज्ञप्ती | m → f | n → f |
| प्रतिपदा | m → f | m → f |
| विमोक्ष | f → m | f → m |
| च्युति / च्युती | verb → f | m → f |
| धम्म (states) | f pl → m pl | f → m pl |
| अभिध्या | n.a. | m → f |
| गौरव / आदर | n.a. | आदर m → गौरव m; मान → आदर |
| person names | participles → m nouns | participles → m nouns |

## Merged and phrase-long terms

- **Now kept apart:**
  - *kāya* (body) / the nāmakāya of *kāyasakkhī*;
  - *vimutti* / *vimokkha*;
  - *ekodibhāva* / *ekaggatā* (MR);
  - *abhijjhā* / *lobha* (MR);
  - *anukampā* / *karuṇā*;
  - *kaṃsa* / *dhātu*;
  - *gūtha* / *mala*;
  - *titthiya* / *satthā* (MR).
- **Not a merge:** *janā* / *jano* / *puthu* are members of *puthujjana*, now पृथग्जन (review #3).
- **Phrase-long renderings that are now names:**
  - «धारा में प्रवेश कर चुका» → स्रोतापन्न;
  - «एक बार लौटने वाला» → सकृदागामी;
  - «फिर न लौटने वाला» → अनागामी;
  - «श्रद्धा का अनुसरण करने वाला» → श्रद्धानुसारी;
  - «एकट्याने जागृत झालेले बुद्ध» → प्रत्येकबुद्ध;
  - MR उच्छेदवादी / शाश्वतवादी.
- **Phrase-long renderings kept:** parihānadhamma, ānantarika, the dhutaṅga holders.
- **Formula entries** use the agreed form: «स्कन्धों की प्रज्ञप्ति में क्या-क्या आता है» / «स्कन्धांच्या प्रज्ञप्तीत काय काय येते»; «कुशल धम्मों के विषय में …».

## Meaning errors (for step 3; the texts likely have them too)

21 are listed. Numbers 1 to 20 are fixed in the std termbases; 21 is a step-3 note.

1. *niyato*: the approved word निश्चित could read as 'a particular person' (relabelled, review #22; 'fate' itself was not wrong, aṭṭhakathā ^4-40) → «नियत (निश्चित गति वाला)» / «नियत (निश्चित गती असलेला)» (D47).
2. *kāyasakkhī* 'with the body' → कायसाक्षी, with a footnote (the aṭṭhakathā's nāmakāya, ^4-19).
3. *uddhaṃsota* 'upper stream' → ऊर्ध्वस्रोत.
4. MR *bījī / bījissa* «जन्म» → जन्म-बीज.
5. MR *titthiya* «गुरू» → अनुयायी.
6. MR *ekodibhāva* «एकाग्रता» → एकरूपता.
7. MR *abhijjhā* «लोभ» → अभिध्या.
8. *anukampā* «करुणा» (the *karuṇā* word) → अनुकम्पा in both (D48).
9. MR *bahulo* «सहज» → पुष्कळ.
10. MR *sīsaṃ* «रणभूमी» → आघाडी.
11. *kaṃsa* «धातु» → काँसा / कासे.
12. HI *gūtha* «मल» → विष्ठा.
13. *dhamma* «अवस्थाएँ / शिक्षाएँ / चीज़ें / घटना» → धम्म.
14. *paññatti* «विवरण / वर्णन» (technical sense lost) → D35.
15. *cuto* «जीवन पूरा करके / मरण पावणे» → च्युत.
16. *khaya* «नाश / नष्ट करणे» → क्षय.
17. HI *saddho* «श्रद्धा» (a noun for an adjective) → श्रद्धावान.
18. HI *sampajāno* (phrase-long) → सम्प्रजान.
19. *sucaritena* «दुराचरण» (HI) / «आचरण» (MR): the key *caritena* had one sense for *duccaritena* and *sucaritena*, so 'good conduct' read as 'misconduct' → split: *duccaritena* दुराचरण, *sucaritena* सदाचरण (review major 2). (The step-1 item *janā* is dropped: a misreading, review #3.)
20. MR *sallekha* «वासना छाटणे» ('trimming lust') → संलेख in both (D49).
21. The variant-note keys *siddhi / mokkho* («रूप», «प्रमुख»): not fixed. They should not be translated as text.

## Decisions (see decisions.md)

- **D35** *paññatti* (34): प्रज्ञप्ति (f), with a footnote. Title «पुग्गलपञ्ञत्ति (व्यक्तियों की प्रज्ञप्ति)». Open: pi-1 / pi-2's «नामकरण» / «वर्णन» are kept there, as another sense.
- **D36** *puggala* (1014): व्यक्ति, as in pi-1.
- **D37** person names:

  | name | count |
  |---|---|
  | स्रोतापन्न | 13 |
  | सकृदागामी | 17 |
  | अनागामी | 14 |
  | श्रद्धानुसारी | 12 |
  | श्रद्धाविमुक्त | 14 |
  | कायसाक्षी | 11 |
  | प्रत्येकबुद्ध | 10 |
  | ऊर्ध्वस्रोत | 4 |

  The Pure Abodes (29) use the pi-2 Marathi Pāli forms in both languages. Descriptive types stay as the plain has them. Open: प्रतिपन्न for *paṭipanno*; footnotes for गोत्रभू / दृष्टिप्राप्त (recommended: none).
- **D38** chapter titles (11): keep «एकल / दो-दो … प्रकार». *uddeso* (12) is रूपरेखा / रूपरेषा.
- **D39** smaller terms: स्थविर (5), मैथुन, HI प्रव्रज्या, काँसा / कासे, विष्ठा, श्रद्धावान, समर्थ.
- **Approved forms that fit pi-4 less well** (kept, listed for the user):
  - the sekkha footnote (10): its text is about dhammas;
  - vinaya (8) अनुशासन / शिस्त;
  - satthā (25) गुरु;
  - pariññā (18): the plain is kept;
  - brahmacariya (19): the two languages differ;
  - pamāda (10) «लापरवाही», a loan;
  - Natthi (11): corrected to नहीं / नाही (D40);
  - dibbena cakkhunā दृष्टि;
- **Open from earlier books:**
  - D19 (स्कन्ध 7, इन्द्रिय 12, सम्प्र- 6): keep.
  - D30 / D33 / D34 back-port: 0 occurrences in pi-4; *maraṇā* (6) is मृत्यु, as D33.
  - अप्रमाण: 0 occurrences.
  - pi-1 back-port: a later book's form wins over pi-1's in 19 Hindi / 22 Marathi senses; recommended: approve.

## Step-3 notes

- **Persons:** the D37 name at the definition, and in every repetition (धम्मानुसारी, दृष्टिप्राप्त, उभतोभागविमुक्त, प्रज्ञाविमुक्त included). Descriptive types stay as the plain has them. The path-and-fruit formula keeps «मार्ग पर चल रहा».
- **Similes:** everyday words for the images. The eye in the blind / one-eyed / two-eyed simile keeps आँख / डोळा.
- **Lists:** the six paññattis, the five macchariyas, the Pure Abodes (अविह, अतप्प, सुदस्स, सुदस्सी, अकनिष्ठ), the dhutaṅgas.
- **Agreement:** प्रतिपदा, प्रज्ञप्ति and च्युति are f; the धम्म phrases are m pl.
- **Footnotes:** first use per chapter. प्रज्ञप्ति goes in the mātikā and title; कायसाक्षी in Ekaka and Sattaka.
- **`collisions-*.tsv`** (to read):
  - Hindi: काम 6, संचेतना 1, मान 1;
  - Marathi: काय 6, मिथ्याचार 2, संचेतना 1.

## Step-1 review corrections applied (2026-12-03)

`review-terms.md` (2 major, 24 minor) is applied in full, as Pāli-anchored, counted rules: `DEC_HR4` / `DEC_MR4` and the
term rules in `build_std.py`, `PI4_FIX` (exact edits on the final line, each must apply once) and two loan changes in
`profile_rules.py`, rows / brackets / `footnote_alt` in `terms.py`. No hand edits. Draft only; nothing outside
`pi-4-std-terms/` changed.

| Review item | Entries changed (HI / MR) |
|---|---|
| Major 1 *Natthi* → नहीं / नाही (D40) | 1 / 1 |
| Major 2 *caritena* split: *duccaritena* दुराचरण, *sucaritena* सदाचरण (meaning error #19) | 1 / 1 |
| #3 *puthu*, *janā*, *jano* → पृथग्जन; *janā* / *puggala* and लोग dropped | 3 / 3 |
| #4 स्त्यान in the phrase | 1 / 1 |
| #5 MR अभिध्यारहित | 0 / 1 |
| #6 HI *uddeso* रूपरेखा | 1 / 0 |
| #7 D37 members प्राप्त, अनुसारी, भाग; *gotrabhū* गोत्रभू | 6 / 6 |
| #8 प्रज्ञाविमुक्ति / प्रज्ञाविमुक्ती | 2 / 2 |
| #9, #10 brackets: पच्चेकसम्बुद्ध; new rows अर्हत् (अरहन्त), प्रज्ञाविमुक्त, उभतोभागविमुक्त, दृष्टिप्राप्त, सम्यक्सम्बुद्ध, अकनिष्ठ | brackets 87 → 93 |
| #11 HI कायसाक्षी note reworded; placed at the first कायसाक्षी; *kāyena* gloss is the nāmakāya | footnote + 1 / 1 |
| #12 *sekkha* person-wording `footnote_alt` | footnotes |
| #13 MR *patho* मार्ग | 0 / 1 |
| #14 *cārī* / *cāre* मिथ्याचार | 2 / 3 (with the earlier micchācāra rule) |
| #15 *saññī* «संज्ञा रखने वाला» / «संज्ञा असलेला» | 1 / 1 |
| #16 *viloketi* «चारों ओर देखना» / «चहूकडे पाहणे» (no दृष्टि, no नजर) | 1 / 1 |
| #17 *sambodhi* सम्बोधि / सम्बोधी | 1 / 1 |
| #18 *kukkuccāyati* «कौकृत्य करना» / «कौकृत्य करणे» | 1 / 1 |
| #19 HI 'work' कार्य, «कार्य-योग्य» (also *vena*) | 6 / 0 |
| #20 *samā* सम्यक | 1 / 1 |
| #21 HI *sammatta* सम्यक्त्व (D45) | 1 / 0 |
| #22 *niyato* «नियत (निश्चित गति वाला)» / «नियत (निश्चित गती असलेला)» (D47) | 1 / 1 |
| #23 HI *pabbajito* प्रव्रजित (D46); MR the approved «प्रव्रज्या घेतलेला» | 1 / 1 |
| #24 *sallekha* संलेख (D49) | 2 / 2 |
| #25 HI *akkodhano* अक्रोधी | 1 / 0 |
| #26 check coverage: `check_std.py` scans the term words of every review item in any key (phrase entries too), and lists same-key differences "to justify" | check |
| Fit less well: विनय (D41) | 4 / 4 |
| सम्बुद्ध (D42) | 3 / 3 |
| ब्रह्मचर्य, अब्रह्मचर्य (D43) | 4 / 4 |
| प्रमाद (D44) | 2 / 2 |
| *anukampā* अनुकम्पा (D48) | 2 / 2 |
| *sekkha* person wording; *satthā* गुरु, *pariññā*, *dibbena cakkhunā* kept | footnote / none |

- **New decisions:** D40 to D49 (`decisions.md`). Back-port recommendations for pi-2 (D40 to D46, D48) are in
  `pi1-pi2-pi3-backport-proposal.md`; nothing applied.
- **Changed entries:** Hindi 443 (was 405), Marathi 411 (was 382), of 2,144. Senses that change a carried pi-2
  approved form: HI 3, MR 4 (`decided-backport-*.tsv`). pi-1 / pi-3 approved forms changed: 0.
- **Term list:** 106 rows (64 pi-1, 22 pi-2, 0 pi-3, 20 new); the new sammatta and pabbajita rows are merged into
  the existing micchatta / sammatta and pabbajjā rows. Brackets 93; footnotes 8 per language, plus the *sekkha*
  `footnote_alt`.
- **Checks (`check-results.txt`):** parse 0 errors; agreement 0 flagged; leftovers 0; plain words left 0; NOT the
  approved form 0 (pi-1, pi-2, pi-3); review leftovers 0 (with the new pi-4 scan; *asambodho* keeps pi-2's «पूर्ण बोध»,
  a moha synonym, listed as intended); gāminī 0; review collisions 0; term-list duplicates 0. To read:
  `collisions-*.tsv` (HI मिथ्याचार 2, संचेतना 1, गति 1, मान 1; MR काय 6, मिथ्याचार 2, संचेतना 1, गति 1).
- **Reproducible:** two `build_std.py --write` + `make_term_list.py` runs, identical. sha256 (first 16):

  | file | sha256 |
  |---|---|
  | Hindi std | b5c588427d8670ff |
  | Marathi std | 7b1a535ce3b93f79 |
  | footnotes-hi | ac7744a7f0a44055 |
  | footnotes-mr | 2b61091c8494b14a |
  | brackets | 3fd5f9452cfe7eb0 |
  | term-list | 967d7afac6cda91a |
