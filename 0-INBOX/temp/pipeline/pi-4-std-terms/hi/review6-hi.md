# Step 6: fresh review of the Hindi pi-4 (Puggalapaññatti) with standard terms

Reviewed 2026-12-03/04 against `AI_translation/audience_profile/tipitaka-practitioner.md`, `term-list.md`, `footnotes-hi.tsv`,
`brackets.tsv`, `decisions.md` (D35–D49), `summary.md` and `pi-4-pali-hindi-termbase-std.md`, with the pi-3 and pi-2 step-6
findings as a checklist. Text: `AI_translation/hindi/pi-4-hindi-plain-rails_split_chapters/` (preamble, mātikā, 10 chapters),
compared block by block with `backup-hi-text/` and the Pāli in `AI_translation/pali/pi-4_split_chapters/`. Report only: no
other file was changed. Scratch scripts and notes are in `review6/`. `hi/report.md` was not read. Nothing is quoted from the
copyrighted references.

## 1. Verdict

**Satisfies the profile, with corrections.** The person names (D37) are right at every definition and every repetition
(counts match the Pāli block by block), and so are प्रज्ञप्ति (D35, f), «नियत (निश्चित गति वाला)», *kāyasakkhī* with
«काय से स्पर्श करके», सदाचरण / दुराचरण, अनुकम्पा, पृथग्जन, the …पे०… marks, the agreement (0 errors found) and the footnote
apparatus. One major problem: the right-view formula (^4-82) was not mirrored when D40 changed the wrong view (^4-62), so the
pair now reads differently. The rest are small: a dropped list member, a few unswapped words left beside their new term
(उत्साह, मन), the idiom «ब्रह्मचर्य जीना», one mechanical प्रधान, two misplaced brackets, three loans and some bracket misses.

**Counts:** 1 major, 14 minor (rows that cover a recurring pattern give the count and how to find it).

## 2. Corrections

Finding aid: `review6/kw.py REGEX [hi|pi|bk] [refs] [width]` lists every hit with its block ID (run it with
`/opt/homebrew/Caskroom/miniconda/base/bin/python3 -I -X utf8`, from `review6/`).

### Major

| ref | severity | current | corrected | reason |
|---|---|---|---|---|
| ^4-82 (ch 3), against ^4-62 | major | right view: `दान देना व्यर्थ नहीं है, यज्ञ व्यर्थ नहीं है, आहुति व्यर्थ नहीं है`; wrong view (^4-62): `दान नहीं है, यज्ञ नहीं है, आहुति नहीं है` | ^4-82: `दान है, यज्ञ है, आहुति है` | The Pāli is one formula with *atthi* / *natthi* (*Atthi dinnaṃ … / Natthi dinnaṃ …*). D40 changed the wrong view to «नहीं» but left the right view with the plain's «व्यर्थ नहीं». The two halves now read differently, and «व्यर्थ नहीं» again turns an existence claim into a value judgement, the very thing D40 corrected. pi-2's step-6 review found the same mismatch (^2-793 against ^2-907). The rest of ^4-82 already mirrors ^4-62 («यह लोक है, परलोक है …»). Find: `kw.py 'व्यर्थ नहीं'` (3, all in ^4-82). |

### Minor

| ref | severity | current | corrected | reason |
|---|---|---|---|---|
| ^4-178 (ch 5) | minor | `वह सत्य (सच्च) बोलने वाला, सत्य से जुड़ा रहने वाला, विश्वसनीय और लोगों को धोखा न देने वाला होता है` | `… सत्य से जुड़ा रहने वाला, दृढ़, विश्वसनीय और लोगों को धोखा न देने वाला …` | *saccavādī saccasandho theto paccayiko avisaṃvādako*: five members, now four. The backup had «भरोसेमंद, विश्वसनीय» (*theto*, *paccayiko*). The loan fix deleted भरोसेमंद instead of replacing it, so *theto* is lost. The profile keeps every member of a Pāli list. |
| ^4-203 (ch 8), 2 places | minor | `उसका वह उत्साह न टिकता है …` · `उसका वह उत्साह न घटता है …` | `उसका वह वीर्य …` | *tassa taṃ vīriyaṃ*: the same paragraph says «वीर्य (वीरिय) अच्छा है». The swap changed the 5 quoted *vīriya* and missed these 2, so one Pāli word now has two renderings in one passage. |
| ^4-185 (ch 5), ^4-198 (ch 6) | minor | `मुक्त हो जाने पर ज्ञान होता है कि मन मुक्त हो गया` · ^4-182, ^4-198: `कुशल धम्मों के विषय में दुविधा से रहित मन के साथ रहता है` | `… ज्ञान होता है कि चित्त मुक्त हो गया` · `… दुविधा से रहित होकर रहता है` | Swap misses. The backup used मन for *citta* in these formulas; the swap made the rest of each passage चित्त («उसका चित्त … मुक्त हो जाता है», «अपने चित्त को … शुद्ध करता है») but not these. The Pāli has no *mano* here. 4 places; find `kw.py 'मन मुक्त\|रहित मन के साथ'`. |
| ^4-91 (2), ^4-124 (2), ^4-178, ^4-185, ^4-198 | minor | `ब्रह्मचर्य न जीते हुए भी ब्रह्मचर्य जीने का दावा करने वाला` · `वह ब्रह्मचर्य जीने वाला होता है` · `ब्रह्मचर्य जी लिया गया` | `ब्रह्मचर्य का पालन न करते हुए भी ब्रह्मचर्य-पालन का दावा करने वाला` · `वह ब्रह्मचारी होता है` (*brahmacārī*) · `ब्रह्मचर्य पूरा हो चुका` (*vusitaṃ brahmacariyaṃ*) | D43 swapped «पवित्र जीवन» → ब्रह्मचर्य but kept the verb of «पवित्र जीवन जीना». «ब्रह्मचर्य जीना» is not idiomatic Hindi; the same text says «ब्रह्मचर्य का पालन करता है» at ^4-177 and ^4-188. 7 places; find `kw.py 'ब्रह्मचर्य जी'`. |
| ^4-174 (ch 5) | minor | `उकड़ूँ बैठने के प्रधान में लगा रहता है` | `उकड़ूँ बैठने की साधना में लगा रहता है` (or the backup's `… के प्रयास में …`) | *ukkuṭikappadhānamanuyutto*, an ascetic's self-torment practice, not the Buddhist *padhāna* (*sammappadhāna*). The term rule was applied mechanically (termbase `padhāna` compound member). Without the doctrinal context, Hindi readers take प्रधान as 'chief', so the line becomes obscure. The pi-2 review found the same everyday collision. |
| ^4-156 (ch 5) | minor (bracket) | `उसकी सभा संगत और असंगत को पहचानने में कुशल (कुसल) नहीं होती` | `… पहचानने में कुशल नहीं होती`, and put `कुशल (कुसल)` on the first doctrinal *kusala* of ch 5 | *parisā ca na kusalā hoti yuttāyuttassa*: here *kusala* means 'skilled'. The term-list bracket names the 'wholesome' sense, so it marks the wrong sense, at the chapter's first कुशल. |
| ^4-62 (ch 3) | minor (bracket) | `संसार में ऐसे सम्यक (सम्मा) मार्ग (मग्ग) पर पहुँचे हुए … श्रमण और ब्राह्मण` | `… सम्यक (सम्मा) मार्ग पर पहुँचे हुए …` (no मग्ग bracket) | *sammaggatā* is *sammā* + *gatā* ('rightly gone'). The line has no *magga*, so the bracket suggests a Pāli word that is not there. |
| ^4-7 (ch 2), 2 places | minor | `यदि वह उन्हें बनाए रखने का बार-बार संचेतना करता है` / `… नहीं करता` | `… बनाए रखने की बार-बार संचेतना करता है` | संचेतना is f. The backup had «इरादा» (m) and the swap kept «का». |
| ^4-191 (4), ^4-167 (2), ^4-168 (2) | minor (loan) | `आस्रव मौजूद हैं / नहीं हैं` · `उठकर मेहनत करने` · `वह बदरंग, देखने में अप्रिय …` | `विद्यमान हैं` · `उठकर श्रम करने` · `कुरूप` (as the backup) or `विवर्ण` | Perso-Arabic loans. बदरंग is new in ^4-168: the termbase row `dubbaṇṇo` (line 889) brought it in, while `dubbaṇṇe` (line 1827) is still कुरूप. ^4-116 had बदरंग already (7). The step-2 loan list replaced words of the same kind (बाकी, साफ़, खुद), so these three should go too. |
| ^4-1, ^4-2, ^4-24, ^4-25, ^4-26 (ch 2), ^4-95 (ch 4), ^4-204 (ch 8), ^4-208 ×3 (ch 10) | minor | `आठ विमोक्षों (विमोक्ख) को काय से स्पर्श करके (स्वयं अनुभव करके) रहता है` | `… काय से स्पर्श करके रहता है` | The parenthesis is the plain's own gloss; it is not in the Pāli, and the profile allows no glosses. Beside the new term it looks like a Pāli bracket, and it now competes with the कायसाक्षी footnote (nāmakāya), which says what the phrase means. 10 places; find `kw.py 'स्वयं अनुभव करके'`. |
| ^T-1 (preamble) | minor (title) | `उन भगवान, अर्हत् (अरहन्त), सम्यक्सम्बुद्ध (सम्मासम्बुद्ध) को नमन` | `उन भगवान, अर्हत्, सम्यक्सम्बुद्ध को नमन` | The shared homage line of pi-1, pi-2 and pi-3 has no brackets. The brackets for अर्हत् and सम्यक्सम्बुद्ध come at their first use in the mātikā (^4-M-7) anyway. |
| ^4-M-7 (40)/(50) (ch 1), ^4-34/^4-42 (ch 2), ^4-207 (ch 9) | minor (bracket) | `सकृदागामी (सकदागामी)` … `सकृदागामी (सकदागामि) के फल` in the same chapter | Keep only the first: `सकृदागामी (सकदागामी)`; drop `(सकदागामि)` | `brackets.tsv` has two rows for one Hindi term (*sakadāgāmī* and the compound stem *sakadāgāmi-*), so three chapters show the bracket twice. One bracket per chapter is the rule. |
| ^4-M-10 (ch 1, *sadoso*), ^4-34 (ch 2), ^4-203 (ch 8) (*rāgadosamohānaṃ*); ^4-42 (ch 2, *kāmarāgabyāpāda*); ^4-13 (ch 2, *saddhā*) | minor (bracket) | `द्वेष वाला` · `राग, द्वेष और मोह` · `कामों के प्रति राग और व्यापाद` · `श्रद्धावान` (the bracket comes later, at ^4-30) | `द्वेष (दोस)` · `व्यापाद (ब्यापाद)` · `श्रद्धा (सद्धा)` at the chapter's first occurrence | The first occurrence in the chapter has no bracket, though the line's Pāli has the form (as a compound member, which the text brackets elsewhere, e.g. «दृष्टि (दिट्ठि) में विफल»). Chapters 3, 5 and 6 have (दोस); ch 5 has (ब्यापाद). |
| ^4-51 (ch 3, variant note) | minor | `खुद्दक-विभंग के दो-दो प्रकारों की व्याख्या में भी इसी प्रकार` | `खुद्दक-विभङ्ग …` | D16 spells the title विभङ्ग (pi-3 review, same point at ^3-112). This is the only occurrence. |

## 3. Checked and fine

**Sample: all 250 blocks** (book total, headings included), by two methods:

- **Word diff against the backup, all blocks** (`wd.py`: 1,994 changes, 496 distinct, every one read with its Pāli
  where it was not a plain term swap). This covers all 60 blocks of ch 5 (Catukka) and all 12 of ch 6 (Pañcaka).
- **Full reading of Pāli and Hindi** (about 105 blocks): preamble (3); all 23 headings; the whole mātikā ^4-M-1 – ^4-M-16;
  ch 2: ^4-1 – ^4-3, ^4-7, ^4-9 – ^4-31, ^4-34, ^4-40, ^4-42, ^4-44 (every noble-person definition); ch 3: ^4-49, ^4-50
  (macchariyas), ^4-62, ^4-82; ch 4: ^4-94, ^4-130, ^4-131; ch 5: ^4-156, ^4-157, ^4-158 (similes), ^4-170 (trees),
  ^4-180, ^4-182 (sense restraint, hindrances), ^4-183 (jhāna, pubbenivāsa), ^4-185, ^4-187, ^4-188, ^4-190; ch 6: ^4-191,
  ^4-193, ^4-194 (*rajaggaṃ*), ^4-199 – ^4-201 (dhutaṅgas); ch 7: ^4-202; ch 8: ^4-203 – ^4-206; ch 9: ^4-207; ch 11:
  ^4-209. Further keyword contexts were read with Pāli in ^4-12, ^4-13, ^4-56, ^4-104, ^4-121, ^4-132 – ^4-139,
  ^4-164 – ^4-168, ^4-174 – ^4-179, ^4-181, ^4-198, ^4-208.

Scripted checks over the whole text:

- **Structure.** The same 250 block IDs in the same order, with the same line count per block, as the backup and the Pāli.
- **Person names (D37)**, counted per block against the Pāli (`cnt.py`): स्रोतापन्न 12, सकृदागामी 16, अनागामी 14,
  श्रद्धानुसारी 12, श्रद्धाविमुक्त 14, कायसाक्षी 11, ऊर्ध्वस्रोत 4, प्रज्ञाविमुक्त 30, उभतोभागविमुक्त 9, समयविमुक्त 7,
  धम्मानुसारी 10, दृष्टिप्राप्त 16, गोत्रभू 3, पृथग्जन 4, सम्यक्सम्बुद्ध 12, प्रत्येकबुद्ध, शैक्ष / अशैक्ष 10: all match
  (the only differences are variant readings and brackets). The Pure Abodes read अविह, अतप्प, सुदस्स, सुदस्सी, अकनिष्ठ.
  The kinds kept as plain (kuppadhammo …, parinibbāyī, paṭipanno) are kept everywhere.
- **Meaning terms:** प्रज्ञप्ति 32 / 32 (f: «प्रज्ञप्तियाँ … छह प्रकार की हैं»); नियत «नियत (निश्चित गति वाला)» at all 11,
  अनियत; «काय से स्पर्श करके» 10 / 10; *Natthi* «नहीं» 11 / 11 (D40, ^4-62); सदाचरण 15 / 15, दुराचरण 21 / 21;
  अनुकम्पा 4 / 4 (*anukampā*, *-ānukampī*; करुणा 0); प्रतिपदा 43 / 43; विमोक्ष 13 / 13 (m) apart from विमुक्ति 60;
  समाधि 27 / 27; संलेख 6 / 6; प्रमाद 10 / 10; विनय for *dhammavinaya*; प्रव्रज्या / प्रव्रजित; मैथुन; स्थविर; काँसा
  (*kaṃsa*); विष्ठा; गुरु for *satthā*; *rajaggaṃ* «धूल का बादल» (termbase, the aṭṭhakathā's dust of the army).
- **Agreement** (`agr.py`): no feminine form after धम्म or after any person name; प्रतिपदा, प्रज्ञप्ति, च्युति,
  समापत्ति f; विमोक्ष m. 0 errors.
- **Distinctions:** काम only for *kāma* (the work senses are कार्य: «बाँस का कार्य», «क्रूर कार्य», «दूत का कार्य»,
  «कार्य-योग्य»); *kāya* (body) शरीर, काय for the faculty and the nāmakāya (as the term list's rows 78, 90 and 250); चित्त
  for *citta* (the remaining मन is *mano-* or the idiom «मन में», except the rows in §2); *vimutti* / *vimokkha* apart;
  *karuṇā* 0 against *anukampā* 4.
- **Similes** keep their everyday images: अंधा / एक आँख वाला / दो आँखों वाला, बादल, चूहे, आम, घड़े, तालाब, बैल, साँप,
  पेड़, योद्धा, the milk–ghee simile. Only the doctrinal words in them changed (धम्म, प्रतिपदा, समुदय, निरोध).
- **Profile:** no nukta loan (क़ ख़ ग़ ज़ फ़: 0); no धर्म / कर्म; …पे०… 51 / 51 against *…pe…*; no "…" left where the Pāli has
  *pe*. Brackets: the `br.py` scan of all 87 bracket rows per chapter; apart from §2, the rest of the reported "misses" are
  compound indriyas (no bracket by policy, as pi-3) or lines whose Pāli lacks the form.
- **Footnotes** (`fn.py`): 25 markers, each defined once in its own file, numbered in reading order, none unused. Each is at
  its term's first non-heading occurrence in the chapter: प्रज्ञप्ति ^4-M-1 and ^4-209 (in ch 2–10 the word is only in
  headings); कायसाक्षी ^4-M-7, ^4-26, ^4-95, ^4-205, ^4-208; शैक्ष ^4-M-7, ^4-11 in the person wording (`footnote_alt`);
  मात्सर्य ^4-M-8, ^4-50 (on the noun, just after «मात्सर्ययुक्त» in the same block); काम, प्रतिपदा, औद्धत्य, परामर्श at
  their first use.
- **Consistency** (`ident.py`): 72 repeated Pāli sentences, one Hindi rendering each (apart from §2). The shared mātikā
  lists (khandha, āyatana, dhātu, sacca, the 22 indriyas) agree with pi-3's forms.
- **No retranslation:** the diff shows term swaps, the grammar they force (का/की, वाला/वाली), the D-decision meaning
  fixes, the loans and the …पे०… marks. The plain glosses «तथागत (बुद्ध)» and «अर्हत् (पूरी तरह मुक्त व्यक्ति)» were
  rightly removed. The only change that lost content is ^4-178.

## 4. For the human reviewers

- **^4-131 glosses:** «शाश्वतवादी (आत्मा को नित्य मानने वाला)» and «उच्छेदवादी (मृत्यु के साथ आत्मा का नाश मानने वाला)» are
  the plain's glosses, not in the Pāli (*sassatavādo*, *ucchedavādo*). The profile allows none. Removing them is the same
  question as the «(स्वयं अनुभव करके)» row in §2.
- ***byāpanna* / *byāpāda*:** the termbase keeps «दुर्भावना भरा / रहित चित्त» for *byāpannacitto* (lines 1049–1057), so
  ^4-137 / ^4-139 read «स्वयं भी दुर्भावना भरे चित्त वाला होता है और दूसरे को भी व्यापाद (ब्यापाद) के लिए प्रेरित करता है». One
  family, two words in one sentence. «व्यापन्न चित्त वाला» would keep it together. In ^4-182 / ^4-198 *byāpādapadosaṃ* is «व्यापाद
  और द्वेष (दोस)»: the bracket names *dosa* for the Pāli *padosa*.
- ***dussīla*** is «दुराचारी» (11), next to शीलवान in the same lines and close to दुराचरण (*duccarita*) and मिथ्याचार. «दुःशील» or
  «शीलहीन» would keep the *sīla* pair.
- **Naturalised loans** left as everyday Hindi: हिम्मत (12, the warrior simile), आसान (7), दावा (4), कसाई (3). Decide
  whether the loan rule covers them.
- **«उपलब्धियों» in the kuppadhammo names:** D37 keeps the plain names («अस्थिर / अडिग उपलब्धियों वाला»), while their
  definitions now say समापत्ति. The name and its definition use different words for the same *samāpatti*.
- **सारिपुत्र / मोग्गल्लान** (^4-202): one name in Sanskrit form, the other in Pāli form.
- **Colophon:** «… ग्रंथ पूरा हुआ» as in pi-1; pi-2 and pi-3 have «ग्रंथ समाप्त».
- **Brackets in `brackets.tsv`:** the two *sakadāgāmī / sakadāgāmi* rows (and possibly others with one Hindi term and two
  Pāli stems) should be merged before the Marathi pass, or the same duplicate appears there.
