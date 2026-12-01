# pi-2 standard-term termbases: summary of step 1 (draft, corrected 2026-11-30, awaiting approval)

Step 1 of `0-INBOX/temp/pipeline/standard-terms-hi-mr-brief.md` for pi-2 (Vibhaṅga), as `step1-brief.md` asks: built on the approved pi-1 work (`../pi-1-std-terms/`, all re-approvals in `APPROVED.md`), new terms by `AI_translation/audience_profile/tipitaka-practitioner.md`. **Corrected** after `review-terms.md` (9 major, 33 minor problems) with every decision as the review recommends (the user: "Yes, apply all"; `correct-brief.md`, `corrections-log.md`). The step-1 draft is kept in `backup-before-corrections/`.

- **Term list:** 126 terms that occur in pi-2: **92 pi-1** (carried as approved) and **34 new** (17 of the draft, 17 from the decisions and the review: ससंस्कारिक, प्रतिपदा, अभिज्ञा, the sense names, व्यायाम, छन्द / कामच्छन्द / कामराग / काम, सौमनस्य / दौर्मनस्य, विभव and the three cravings, अनुचित गति, the link names, क्रोध, the adjectives, धम्मविचय, the title, च्युति, मिथ्याचार, असंज्ञसत्त्व); 111 bracket forms in `brackets.tsv` (was 94).
- **Footnotes:** Hindi **18**, Marathi **20** (was 15 / 17): the 13 / 15 approved pi-1 notes (same texts, the Marathi `footnote_alt` kept), **except मात्सर्य**, rewritten for pi-2's five kinds (review #31; a pi-1 back-port proposal); and 5 new: अनुशय, प्रतिसम्भिदा (its *nirutti* clause corrected, review #30), **प्रतिपदा** (D15a), **काम** (D21), **विभव** (D23).
- **Changed entries against the plain termbases:** Hindi **1,656 of 4,969** (was 1,525); Marathi **1,661 of 4,971** (was 1,528). Against the step-1 draft, 311 Hindi and 317 Marathi entries changed. Same keys, same order, same sense lists, except *upādinnā* (a second sense) and *gāmī* (a second, feminine sense «गामिनी» for the fourth truth), both languages. Glosses are edited in 5 keys only: *upādinnā*, *Sakkāya*, *gāmī* (both languages), Marathi *khandhassa* and *Sīla*.
- **Decisions:** all resolved (`decisions.md`); still open: a Marathi reader for D19 and the new Marathi genders, the optional पटिसम्भिदा and मनोविज्ञान footnote, the pi-1 back-port (`pi1-backport-proposal.md`: 22 items, about 161 Hindi and 165 Marathi pi-1 entries).
- **Nothing in use changed:** no translation text, no termbase in use, no track copy, nothing in `1-SOURCES/`, `4-SYSTEM/` or `../pi-1-std-terms/`. Nothing committed. Nothing quoted from the copyrighted references (counts only).

## How the termbases are made (`build_std.py --write`, then `make_term_list.py`, `check_std.py`; reproducible)

Per sense (gloss: rendering), in this order:
1. **Carry-over from pi-1**, where pi-1 has the same key (**now matched case-insensitively**, review #2), the same plain rendering (`../pi-1-std-terms/backup-*-plain/`) and a similar gloss.
   - The sense takes the approved pi-1 rendering: Hindi 409, Marathi 472 senses (`carried-*.tsv`; 367 / 425 before the case fix).
   - Where pi-1 kept the plain rendering, pi-2 keeps it too: Hindi 827, Marathi 844.
   - The exception is a new pi-2 term that changes it: 13 / 12 senses (`backport-*.tsv`, D20).
   - The case-insensitive recheck: 42 / 47 more senses carried, under 72 / 79 keys that differ from pi-1's only in case. Only 3 changed the result: *Cetaso* (pi-1 चित्त), Hindi *Rūpī* (pi-1 «रूप वाला») and Marathi *Sīla* (the same result). The draft's misses behind #2, #3 and #13 were rules and fixes, now added.
2. **Term rules**, one list per language. Each rule touches only entries whose Pāli key has the term, and fixes the agreement the swap causes. Added: *ceto* / *cetas-* चित्त, the *māna* family, *vipariyāsa* «उलटा», the *vipākadhamma* triad member.
3. **The decisions** (`DEC_HR` / `DEC_MR`, new): on every sense, the carried ones too; a carried sense they change is listed in `decided-backport-*.tsv` (69 Hindi, 92 Marathi senses).
4. **Profile rules** (`profile_rules.py`): exact entry fixes (now also the review's single-entry fixes), Pāli-keyed edits (*agati* now «अनुचित गति» / «अयोग्य गती»), the pi-1 loan replacements, धम्म / कम्म, conjunct spellings.

## Sense names (D15b)

- **Consciousness, one word:** चक्षुविज्ञान, श्रोत्रविज्ञान, घ्राणविज्ञान, जिह्वाविज्ञान, कायविज्ञान, मनोविज्ञान (चक्षुविज्ञान: Rahul 11, ND 110, check 145; चक्षुर्विज्ञान ND 1).
- **Faculties, in sandhi:** चक्षुरिन्द्रिय (ND 44), श्रोत्रेन्द्रिय, घ्राणेन्द्रिय, जिह्वेन्द्रिय, कायेन्द्रिय; मन-इन्द्रिय stays (ND 55).
- **Base, element, contact:** the genitive of the other members of the 12- and 18-item lists, as pi-1's «धम्मों का आयतन»: «चक्षु का आयतन», «चक्षु की धातु», «चक्षुविज्ञान की धातु», «चक्षु का स्पर्श».
- **Bare organs:** चक्षु, श्रोत्र, घ्राण, जिह्वा, काय. **Marathi:** चक्षू (oblique चक्षू-), श्रोत्र, घ्राण, जिह्वा (f), काय; «चक्षूचे आयतन», «चक्षूचा धातू».
- **Left as शरीर (profile):** *kāya* as the physical body in narrative (the satipaṭṭhāna body, the body parts) and as the body door (*kāyakamma*, *kāyaduccarita*, *kāyasaṅkhāra*). The mental body stays काया.

## Gender changes (step-3 agreement rework)

From the pi-2 plain word to the standard term; * marks a new pi-2 term, † a term the corrections added.
- **Hindi f→m:** धम्म, संस्कार, **विज्ञान**, मानस, सम्प्रजन्य, अनपत्राप्य, व्यापाद, शमथ, ग्रन्थ, ओघ, योग, नीवरण, उपादान, परामर्श, औद्धत्य, मिद्ध, मात्सर्य, प्रतिघ, the *sīlabbata* compounds, प्रतीत्यसमुत्पाद, कौशल; समुदय*, विमोक्ष*, अनुशय*, अभिसंस्कार*; †छन्द and कामच्छन्द (चाह), †सौमनस्य, †दौर्मनस्य, †उपायास (निराशा), †चक्षु (आँख).
- **Hindi m→f:** चेतना, संचेतना, प्रीति, उपेक्षा, अभिध्या, अविद्या, विचिकित्सा, धातु; अनुपश्यना*, प्रतिसम्भिदा*; †अभिज्ञा (उच्च ज्ञान); †कामधातु (इन्द्रिय-सुखों का लोक).
- **Marathi to m:** धम्म, संस्कार, व्यापाद, शमथ, ग्रन्थ, परामर्श, प्रतीत्यसमुत्पाद, पृथग्जन, भव, हेतू, योग, धातू; समुदय*, विमोक्ष*, अनुशय*; †छन्द and कामच्छन्द (इच्छा), †उपायास, †काय (शरीर n), †विभव, †कामधातू, †मिथ्याचार (गैरवर्तन n).
- **Marathi to f:** चेतना, संचेतना, प्रीती, उपेक्षा, अभिध्या, मुदिता, विचिकित्सा, अविद्या; अनुपश्यना*, प्रतिसम्भिदा*; †अभिज्ञा (उच्च ज्ञान n), †च्युती (मृत्यू m).
- **Marathi to n:** विज्ञान, इन्द्रिय, सम्प्रजन्य, अपत्राप्य, अनपत्राप्य, औद्धत्य, मिद्ध, नाम, वीर्य, आलम्बन, नीवरण, कौकृत्य, स्त्यान, मात्सर्य, शील, महाभूत; स्मृतिप्रस्थान*, सम्यक प्रधान*, शिक्षापद*, नैष्क्रम्य*; †चक्षू (डोळा m), †श्रोत्र (कान m), †सौमनस्य (आनंद m), †दौर्मनस्य (खिन्नता f), †नामरूप, †षडायतन, †जरामरण. A Marathi reader should confirm the neuters (D19).

## Not a simple swap (step 3)

**Merged in the plain:**
- *viññāṇa* / *cetanā*: both plains have चेतना / इरादा; swap *viññāṇa* first (now also *kenaci*).
- *citta* / *mano*: both are मन; every *ceto* / *cetas-* is चित्त, and an implicit *citta* too («कुशल चित्त»).
- *samādhi* / *ekaggatā*, also the adjectives (*samāhita* समाहित, not एकाग्र); *phassa* / *phoṭṭhabba*.
- *cetanā* / *sañcetanā*: *manosañcetanā* «मनःसंचेतना».
- *hetu* / *mūla* / *paccaya*: मूल, कारण.
- *vedanā* / *vedayita*: the Hindi has अनुभूति for both; *vedayita* becomes अनुभव, as in pi-1.
- *khandha* as aggregate / mass: both are समूह; *dukkhakkhandha* becomes पुंज.
- *saṅkhāra* / *abhisaṅkhāra* / *padhānasaṅkhāra*.
- the mind-object and Teaching senses of *dhamma*: मन के विषय and शिक्षा / शिकवण become धम्म, with gender and case changes (also *abbhutadhamma*, *asaddhamma*, *saddhamma* «सच्चा धम्म»).
- *kāma* / 'work': the plain's इन्द्रिय-सुख becomes काम (footnoted); three Hindi entries keep काम 'work' (*vattati*, *asakkaccakiriyatā*, *akammañño*: `collisions-hi.tsv`); step 3 may prefer कार्य there.

**Phrase-long:**
- **the sense names (D15b), the largest change in step 3:** in the pi-2 plain text about **820 Hindi and 819 Marathi occurrences** of आँख / कान / नाक / जीभ (MR डोळा / कान / नाक / जीभ), and **190 / 163** of शरीर in a sense use, in about **225 / 218 lines** (of 4,970): «आँख से होने वाला विज्ञान» → चक्षुविज्ञान, «आँख-इन्द्रिय» → चक्षुरिन्द्रिय, «आँख का इंद्रिय-क्षेत्र» → «चक्षु का आयतन», «आँख का तत्व» → «चक्षु की धातु»; MR «डोळ्याची चेतना» → चक्षुविज्ञान, «डोळ्याचे तत्त्व» → «चक्षूचा धातू». Not the narrative body, the body parts, the body door or the mental body (शरीर, काया stay).
- the four formless spheres and their attainments: «अनंत चेतना के क्षेत्र की ध्यान-अवस्था» → «विज्ञानानन्त्यायतन की समापत्ति»;
- the paṭiccasamuppāda chain: «अज्ञान के कारण मानसिक रचनाएँ» → «अविद्या के प्रत्यय से संस्कार» (MR «…च्या प्रत्ययाने»), with the link names नामरूप, षडायतन, जरामरण (D26);
- the first truth's list «शोक परिदेव दुःख दौर्मनस्य और उपायास»; the second truth's «कामतृष्णा, भवतृष्णा, विभवतृष्णा»; the fourth «दुःखनिरोधगामिनी प्रतिपदा» (feminine);
- the satipaṭṭhāna formula *kāye kāyānupassī viharati … ātāpī sampajāno satimā*: «… की अनुपश्यना करते हुए», सम्प्रजान, स्मृतिमान; *abhijjhādomanassa* «अभिध्या और दौर्मनस्य»;
- the iddhipāda formula, *chandasamādhipadhānasaṅkhārasamannāgata*: «छन्द से प्राप्त समाधि और प्रधान-संस्कारों से युक्त»;
- the sammappadhāna formula: *chandaṃ janeti vāyamati vīriyaṃ ārabhati cittaṃ paggaṇhāti padahati* («छन्द जगाना»; the verb *vāyamati* stays प्रयास करना, the noun is व्यायाम);
- the modes of practice: «कष्टदायक प्रतिपदा और धीमी अभिज्ञा वाला» / «कष्टमय प्रतिपदेची मंद अभिज्ञेची»;
- the four *paṭisambhidā*;
- the sambojjhaṅga names: «X नामक जागृति का अंग» → X-सम्बोध्यंग, «धम्मविचय-सम्बोध्यंग»;
- the appamaññā formula: «मैत्री के साथ होने वाला चित्त», «मैत्री-चेतोविमुक्ति»;
- *upādānakkhandha*: MR «उपादानाचा विषय होणारा X स्कन्ध»;
- the *kāma* compounds: कामास्रव, कामोपादान, कामधातु, कामगुण, कामवितर्क, कामसंज्ञा, «कामों से अलग होकर»;
- *kāmāvacara* / *rūpāvacara* / *arūpāvacara*; *āsava*, *kilesa*; the *-niya* adjectives; *anusaya* «X का अनुशय»; the *agati* entries «X के कारण अनुचित गति».

**Verbal forms left plain on purpose** (as pi-1): *vicikicchati*, *kukkuccāyanā*, *āraddhavīriyo* «उत्साही», *anuseti* «सोया रहना / सुप्त राहणे», *paccavekkhati*, *muditāyanā* (MR now «मुदित होणे»), *vāyamati*, *chandika*, *abhiññeyya* «प्रत्यक्ष जानने योग्य».

## Meaning errors in the plain pi-2 termbases

Fixed in the std termbases, to be carried into the text in step 3: the draft's 17, completed, and 9 the review found.
1. ***viññāṇa* = चेतना** in both plains: Hindi 65, Marathi about 50 senses; also *kenaci* (review #5). Now विज्ञान, with the sense names चक्षुविज्ञान … (D15b); the paṭiccasamuppāda link reads «संस्कारों के प्रत्यय से विज्ञान».
2. ***paṭicca(samuppanna)* «परस्पर-आश्रित»** ("mutual"): प्रतीत्य, प्रतीत्यसमुत्पन्न, प्रतीत्यसमुत्पाद; now also *samuppādavāro* «समुत्पाद का खंड» / «समुत्पादाचा विभाग» (review #6).
3. ***upādinnā*** was only «कम्म से उत्पन्न»; a second sense «ग्रहण किया हुआ / ग्रहण केलेला» for the ajjhatta and element definitions (aṭṭhakathā ^2-190).
4. ***siyā* «कभी / कधी»**: now «कुछ स्थितियों में / काही बाबतींत» (4 entries each).
5. MR ***saṃkilesika*** (6 entries): «क्लेशांचा विषय (न) होणारा».
6. MR ***upādānakkhandha*** (5 entries): «उपादानाचा विषय होणारा …चा स्कन्ध».
7. MR ***saṅkapparāgo***: «संकल्प व आसक्ती».
8. MR ***mudito*** "glad": «आनंदित».
9. MR ***bhikkhā*** "alms": भिक्षा.
10. ***dhammapaṭisambhidā***: धम्म-प्रतिसम्भिदा.
11. Hindi ***amanussa***, ***assutavā***: मनुष्येतर, «उपदेश से अनजान».
12. ***anāsevanā***: «निरंतर / सतत आचरण न …».
13. *khandhassa*: पुंज.
14. Hindi *mucchā* मुग्धता; MR *anuseti* «सुप्त राहणे».
15. ***cuti***: now च्युति / च्युती throughout (*cuti*, *cavanatā*; *cuto* च्युत), both languages (review #29; the draft fixed only the Marathi *cuti*).
16. *Sakkāya* gloss.
17. MR *Sīla* second sense नियम.
18. Hindi ***vipākadhammadhamma*** «विपाक-धम्म» read as "resultant": «विपाक उत्पन्न करने वाला धम्म», as pi-1 (review #1).
19. MR ***vītarāgo*** «आसक्ती» ("lust" for "free from lust"): «आसक्तीरहित» (#7).
20. MR ***pīta*** "drunk" for "yellow": पिवळा (#8).
21. ~~Hindi ***Natthi*** «व्यर्थ»: «नहीं», as pi-1 (#18).~~ **Withdrawn 2026-12-01:** «व्यर्थ» kept in both view lines (the user's choice at step 6, major #7); the termbase *Natthi* is now «व्यर्थ» (Marathi too).
22. MR ***kāmacchandassa uppādo*** negated: «कामच्छन्द उत्पन्न होणे» (#21).
23. Hindi ***kiriyā*** (*pāpakiriyā*) कम्म: «करना» (#24); *kusalākusalānaṃ dhammānaṃ vipākā* added कम्म: «कुशल और अकुशल धम्मों के विपाक» (#25).
24. Marathi members the plain lost: *abhijjhādomanassa*, *sato sampajānakārī*, *samannāgataṃ iddhipādaṃ*, *vīmaṃsādhipateyyaṃ*, *uppannassa satisambojjhaṅgassa*, the two *-sambojjhaṅgassa uppādo* (#20), *paṭipadaṃ dandhābhiññaṃ*, and the cause in the four *agati* entries.
25. MR *Vibhaṅgapakaraṇaṃ* «ग्रंथ समाप्त» dropped the book's name: «विभङ्ग (विश्लेषण) ग्रंथ» (D16).
26. MR *mānana* «मान» (reverence) collided with *māna*: «आदर», as the Hindi (found by the extended collision check).

Listed only (for step 3, or the user):
- *katattā* «किया जाना / करणे» drops the causal ("because done"); pi-1 kept the same rendering.
- *vipariyāsaggāho* «उलटी पकड़», as in pi-1.
- The Hindi everyday काम 'work' in *vattati*, *asakkaccakiriyatā*, *akammañño*.

## Notes for step 3 (the text)

- **pi-1 consistency:** every pi-1 term keeps its approved pi-1 form, except where a 2026-11-30 decision or review fix changes it (`decided-backport-*.tsv`, 69 / 92 senses) or a new pi-2 term does (`backport-*.tsv`, 13 / 12). `check_std.py` finds no other deviation. The same changes are proposed for pi-1 (`pi1-backport-proposal.md`); until approved, the two books differ there.
- **Brackets and footnotes:** as in pi-1 (first use per chapter, `brackets.tsv`, `footnotes-*.tsv`). Lessons from the pi-1 step-6 reviews:
  - the हेतु note goes only on a root-sense हेतु (*sahetuka*, *hetū dhammā*), never on the cause sense (*hetu paccaya*, *hetumhi ñāṇaṃ*, *upādānaṃ taṇhāhetukaṃ*, *cittahetuka*);
  - the शीलव्रतोपादान note's «यहाँ भी» only after the शीलव्रतपरामर्श note; otherwise the Marathi `footnote_alt` text, and the same wording in Hindi;
  - no bracket where the Pāli of the line lacks the word (*upādāya rūpaṃ*, *micchāpatho*);
  - the new notes: प्रतिपदा at its first use per chapter (the Sacca-, Magga-, Ñāṇavibhaṅga …), काम only on the bare *kāma* (not on कामावचर or the compounds), विभव on *vibhava* / *vibhavataṇhā*.
- **Agreement at a distance** (the pi-1 Marathi review's main finding): correlatives (त्या / ते, ही / हे), the definition formula, and participles several words before धम्म, धातू, विज्ञान, संस्कार, इन्द्रिय, अनुशय, and now छन्द, कामच्छन्द, सौमनस्य, दौर्मनस्य, अभिज्ञा, प्रतिपदा, चक्षू.
- **Honorifics:** भगवान, तथागत, भिक्षु / भिक्षू, सम्यक्सम्बुद्ध. *sammākammanta* (no entry): «सम्यक कर्मान्त», MR m.
- **Title:** «विभङ्ग (विस्तृत विश्लेषण)» / «विभङ्ग (विश्लेषण)» (D16). **…pe…** becomes «…पे०…».
- **Loans left** (no pi-1 rule, not term words): Hindi हज़ार 5, दाग़ 2, क़द 2, साफ़ 2, ख़तरा, इशारेबाज़ी, गुटबाज़ी, दराज़, लायक़; Marathi सुरू 5, बदल- 5, आजार- 4, बरोबरी- 2.

(Written by the main session from the corrections agent's reply; the harness refused the agent's own write.)

**2026-12-01, termbase brought in line with the corrected Hindi text** (`termbase-fix-brief.md`; the user: "keep going"): 36 Hindi and 17 Marathi entries changed by the `SYNC` rules in `profile_rules.py` (loans the text replaced, D15b जिह्वेन्द्रिय, D26 परिदेव, सम्यक for *sammā* / *sammatta*, *Natthi* «व्यर्थ», *adhipati*); footnotes, brackets and the term list unchanged; see `hi/report.md` and `APPROVED.md`.
