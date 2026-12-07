# Review notes (pi-4 std terms)

Started 2026-12-03.
- Read: plan brief, profile, pi-3 APPROVED/decisions/review-terms, pi-2/pi-1 APPROVED, pi-4 step1-brief, summary, decisions, notes, check-results.
- Early flags: Pure Abodes list mixes Pāli forms with Sanskrit अकनिष्ठ (summary step-3 notes); D37 says Pāli-form names. Check termbase.
- To check: term-list.md, brackets, footnotes, termbases (diff vs backup).
- diff via review/diff.py -> review/diff-{hi,mr}.txt (405/382 changed, no gloss/struct change); review/all-*.txt all entries
- Read full HI diff. Flags to verify:
  * HI 132 sammā «सम्यक्» (halant) vs «सम्यक» elsewhere; 133/2142 सम्यक्सम्बुद्ध: no bracket row (सम्मासम्बुद्ध); check pi-1/pi-2 form
  * HI 142 प्रत्येकबुद्ध bracket (पच्चेकबुद्ध) vs Pāli paccekasambuddho -> check Pāli spelling
  * missing bracket rows: arahant, paññāvimutta, ubhatobhāgavimutta, diṭṭhippatta, sammāsambuddha, Pure Abodes अकनिष्ठ (अकनिट्ठ)
  * Pure Abodes: Pāli forms अतप्प/सुदस्स + Sanskrit अकनिष्ठ mixed; profile wants Sanskrit forms+bracket; check pi-2 approved
  * 383 चक्षुरिन्द्रिय (sandhi) vs 397 मन-इन्द्रिय (hyphen): check pi-1/2 forms
  * 635/640 «प्रज्ञा द्वारा विमुक्ति» vs चेतोविमुक्ति, persons प्रज्ञाविमुक्त: check pi-2 paññāvimutti
  * 684 dhammavinaya «धम्म और अनुशासन» (vinaya open)
  * 1589 pabbajito «गृहत्यागी» paraphrase; प्रव्रजित
  * 1729 saññī → संज्ञा (noun for adjective; संज्ञी)
  * 1804 HI ekodibhāva «एक बिंदु पर टिकना» vs MR एकरूपता: check pi-2
  * 2049 viloketi «दृष्टि डालना» collides with diṭṭhi दृष्टि
  * 1226 upekkhako «उपेक्षा वाला»: check pi-2 (उपेक्षक?)
  * 96 niyato निश्चित: meaning-fix rationale ('fate' wrong) doubtful; aṭṭhakathā check
  * 507/1216/1223 «सम्यक/मिथ्या ढंग से साधना करने वाला» paṭipanna
  * 473 sīlavipatti HI «शील में विफलता» vs MR हानी
- Read full MR diff. MR flags:
  * MR 505 Natthi «नाही»→«व्यर्थ» (HI kept «व्यर्थ और नहीं»): check Pāli contexts (natthi mātā... = 'does not exist') -> likely meaning error + language split
  * MR 1727 vigatābhijjhena «लोभरहित चित्त» leftover (abhijjhā fix #7); HI has अभिध्या
  * 1722 vigatathinamiddho HI «आलस्य और मिद्ध» / MR «आळस आणि मिद्धाविना»: thina leftover (both) in phrase
  * MR 110 jīvita जीवनशक्ती→जीवन (jīvitindriya जीवितेन्द्रिय) check HI
  * HI 88 sammattaṃ → सम्यक (adj) vs MR सम्यक्त्व: HI wrong?
  * MR 688 sampajāna सम्प्रजन्य vs HI 687 सम्प्रजान
  * HI/MR line numbers offset by 1 in places: align by key
- Checked vs pi-1/2/3 termbases (grep): 
  * Natthi: pi-1 नहीं/नाही (nihilist view), pi-2 व्यर्थ both (approved SYNC), pi-3 other sense. pi-4 HI «व्यर्थ और नहीं» (plain kept), MR व्यर्थ (carried pi-2). Pāli: 10-fold wrong view, natthi ayaṃ loko/mātā/pitā/sattā -> व्यर्थ wrong for 7 of 10. MAJOR (meaning+split)
  * MR patho रस्ता: neither pi-1 मार्ग nor pi-2 वाट (contexts micchāpatho, rajāpatho). minor
  * caritena HI दुराचरण for su-/du-caritena (kāyasucaritena!) plain error, not in 21. minor meaning
  * saññī: approved pi-1/2 «संज्ञा रखना»/«संज्ञा असलेला»; pi-4 bare संज्ञा. minor
  * viloketi: pi-2 «इधर-उधर देखना»/«पाहणे»; pi-4 «दृष्टि डालना»/«नजर टाकणे» (collision + not approved). minor
  * sammattaṃ HI सम्यक = pi-2 approved HI (but term-list row 62 says सम्यक्त्व; MR सम्यक्त्व). minor
  * HI cārī/cāre दुराचार vs micchācārī मिथ्याचार (row 86). minor
  * Kāyiko/vācasiko HI शरीर/वाणी = pi-2 approved; ok. upekkhako, ekodibhāva, cakkhundriya, manindriya, sammāsambuddho, pabbajito HI गृहत्यागी = approved.
- KEY: janā (HI/MR 74) is the member of puthujjanā (bhayūparata def: "ye ca puthujjanā sīlavanto"); jano 2116 likely puthujjano in mātikā. Pāli has no free janā/jano. So the "janā/puggala collision" + option लोग is a misreading; fix = puthu+janā members -> पृथग्जन (puthu «साधारण» leftover). pi-2 HI jano लोग was another context.
- HI uddeso 2139 «सूची» (Ekakauddeso headings) vs D38/pi-3 रूपरेखा; MR रूपरेषा. minor
- person members: patto «पहुँचा हुआ», anusārī «अनुसरण करने वाला», bhāga «प्रकार», gotra/bhū paraphrase; D37 names in step 3 -> members should be प्राप्त/अनुसारी. gotrabhū should be named गोत्रभू (check 82) [disagree D37 on gotrabhū]
- paccekasambuddh 10 vs paccekabuddh 2: bracket (पच्चेकबुद्ध) mismatch. minor
- arahant: no bracket row (अर्हत् (अरहन्त)). minor
- Pure Abodes mix = pi-2 MR approved (अविह, अतप्प, सुदस्स, सुदस्सी, अकनिष्ठ); pi-2 HI paraphrases. OK.
- kāyasakkhī footnote: accurate (^4-58 jhānaphassaṃ paṭhamaṃ phusati; nāmakāya at samayavimutta comm "Kāyenāti vimokkhasahajātena nāmakāyena"). HI «पहले ध्यान के विमोक्षों» ambiguous (first jhāna). first "kāyena phusitvā" is samayavimutta, before kāyasakkhī.
- paññatti footnote accurate (^4-4 paññāpanā/dassanā/pakāsanā + ṭhapanā/nikkhipanā).
- Pāli counts: paccekasambuddh 10, sammāsambuddh 12, diṭṭhippatt 16, dhammānusār 10, paññāvimutt 30, ubhatobhāga 9, gotrabh 3, paṭipann 69, kāyasakkh 11, sekkh 10, vinay 8, satthā 28, pariññ 18, brahmacariy 19, pamād 10, thina 8, vimokkh 13, parinibbāy 25, sallekh 6, titthiy 4
- Formula entries OK (9; no indriya formula entry -> step-3 note). Agreement in प्रज्ञप्ति/प्रतिपदा/विमुक्ति entries fine.
- paññāvimutti never decided earlier; pi-4 «प्रज्ञा द्वारा विमुक्ति» vs चेतोविमुक्ति + persons प्रज्ञाविमुक्त -> minor, प्रज्ञाविमुक्ति.
- Evidence (free books, my counts): प्रज्ञाविमुक्त ND1; दृष्टि-प्राप्त Rahul 10, दृष्टिप्राप्त ND 4; काय-साक्षी Rahul 3; गोत्रभू ND2 Rahul1; प्रत्येकबुद्ध ND19 Rahul14; विनय ND102 Rahul96 Ketkar67; शास्ता Rahul164; परिज्ञा ND21; प्रतिपन्न ND36 Rahul11; प्रमाद ND15 Rahul15; ब्रह्मचर्य Rahul21; अनुकम्पा Rahul4 ND2; सहानुभूति 1/1; स्त्यान ND17.
- Decisions draft views: D35 agree (A); D36 agree; D37 agree + गोत्रभू name, members प्राप्त/अनुसारी; D38 agree + HI uddeso; D39 agree. fit-less-well: sekkha alt footnote yes; vinaya -> विनय; satthā keep; pariññā keep; brahmacariya -> ब्रह्मचर्य both; pamāda -> प्रमाद; Natthi -> नहीं/नाही (major); dibba cakkhu keep; janā misread.
- NEXT: leftover scan on all entries; then write output.
- More: sambodhi «पूर्ण बोध»/«पूर्ण जागृती» (HI/MR differ; सम्बोधि approved pi-1 sambojjha) minor; kukkuccāyati «पछताना»/«पश्चात्ताप» vs kukkuccāyitabbaṃ कौकृत्य: mismatch minor; samā (=sammā) सही/योग्य leftover minor; parikkhīṇā «पूरी तरह नष्ट» (क्षय family) minor-opt.
- niyato: aṭṭhakathā ^4-40 niyatā = fixed destiny (nirayassa atthāya niyatattā); plain «निश्चित नियति वाला» was right; "meaning error #1" mislabelled; «निश्चित व्यक्ति» reads 'a specific person' -> suggest नियत/अनियत (ND नियत 128) or «निश्चित गति वाला» for persons. minor + decision.
- gotrabhū aṭṭhakathā ^4-36 ariyagottaṃ okkamanato.
- manasi karoti pi-4 = attending to a talk (neva ādiṃ manasi karoti): «मन में रखना» ok, other context than pi-2 मनोयोग.
- HI kammanto/kammantā/parikammāni «काम», kammaniye «काम करने योग्य» (pi-1 कार्य-योग्य) collide with काम (kāma, footnote 'not work'); MR uses कार्य. minor
- caritena: kāyasucaritena 3 + duccaritena 3 -> HI दुराचरण inverts sucarita: MAJOR (meaning)
- Counts: vigatathinamiddho 2, vigatābhijjhena 2, natthi 10+1, puthujjanā 1, kammaniye 4
- Severity plan: major = Natthi, caritena. Rest minor.
- NEXT: write review-terms.md
- wrote review-terms.md (2 major, 24 minor)
