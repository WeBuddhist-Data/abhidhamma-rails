# pi-6 (Yamaka) on the plain profile, Hindi and Marathi: Phase A report (2026-12-07)

Brief: `plain-brief.md`. Phase A only: drafts in `plain-fix/` (Hindi) and `plain-fix-mr/` (Marathi), each with its README
and notes.md. Nothing in `AI_translation/`, `3-TRANSFORMATIONS/`, `1-SOURCES/`, `4-SYSTEM/`, `pi-6-mr/`, `pali-footnotes/`
or the pi-1 … pi-5 folders changed; no commit, no upload, no network. Phase B waits for the user's approval of the term
verdicts, the meaning flags, the footnotes and the notes split.

No subtitle work (as pi-5): the ↩️ markers are untouched (13525 per language); itemcheck, barecheck, align_check_strict and
the cut scan were not run. The senior's new Pāli footnotes are not applied (see the last section but one).

All Pāli anchors and counts use `pali-before.md` (= `git show d9dfb515:1-SOURCES/Text/pi-6.md`, before the senior's change).

## Counts

| | Hindi | Marathi |
|---|---|---|
| source | `backup-hi-text/` (44 files = HEAD, SHA256SUMS) | `backup-mr-text/` (44 files = HEAD, SHA256SUMS) |
| chain | built directly as pi-5 (Pāli-anchored, counts frozen) | the same |
| term families | 35 (44,576 substitutions) | 36 (44,186) |
| rework items | 4: spelling इंद्रिय → इन्द्रिय 3425; agreement 3 items / 105 (mūlayamaka «मूल वाली हैं» → «वाले» 80, «नाम की हैं» → «नाम के» 24, «जुड़ा सभी धम्म» 1) | 18: spelling 3425; 17 agreement / plural items / 903 (इन्द्रिये 403 + 170, dhamma m 139, indriya n 64, dhātu 40 + 1, पृथग्जन m 29, saṅkhāra / dhamma / dhātu pl 19, upekkhā f 12 + 4, …) |
| count errors | 0 | 0 |
| blocks changed | 2120 of 3128 | 2110 of 3128 |
| …पे०… | 1330 (= the Pāli «…pe…», pe.py) | 1330 |
| footnotes | 31 (0 NEW; 28 pi-1 / pi-2, pi-3 f2, pi-4 f22 अनागामी, pi-5 f14 नामकरण) | 29 (0 NEW; 27 pi-1 / pi-2, pi-3 f2, pi-4 f1 वर्णन) |
| inline notes | 39 brackets, 41 variant readings in 33 blocks; now 27 पाठभेद / 14 वर्तनी-भेद; proposed 27 / 14 | the same 41; now 40 पाठभेद / 1 लेखनभेद; proposed 27 / 14 |
| termbase draft | 1126 entries, 591 changed (457 found in the text, 134 compound / inflected forms not verbatim) | 1126 entries, 570 changed (436 found, 135 not verbatim) |
| decisions marked (famcmp) | 29 (12 families + 17 kept-plain decisions) | 29 (13 families + 16 kept-plain decisions) |
| leftover2 (relaxed patterns) | 575, all deliberate (apariyāpanna «अस्तित्व के लोकों» 303; vokāra «… समूहों वाले भव» 272) | 1838, all deliberate (mano «मन» 878; pariyāpanna «अस्तित्वात समाविष्ट» 612; vokāra 348) |

## Families changed and their source

Full rows (plain in use, proposed, pi-1 … pi-5 counts, source, Pāli count, mark, note, sample): `plain-fix/famcmp-hi.tsv`,
`plain-fix-mr/famcmp-mr.tsv`. Sources: Hindi pi-1 29 (with sammāsambuddha and
puthujjana), pi-1 / pi-2 2 (nāma; paṇṇatti «नामकरण», as approved in pi-5), pi-2 1 (the three saṅkhāras), pi-2 + pi-5 1
(vokāra), pi-4 1 (anāgāmī), pi-1 as pi-4 1 (dhamma = the Teaching). Marathi pi-1 32 (with sammāsambuddha, diṭṭhi after
micchā, and cakkhuviññāṇa … as pi-2), pi-2 2 (nāma; the three saṅkhāras), pi-5 1 (vokāra), pi-1 as pi-4 1. Every family has the emphatic (-च / ही), the «…पे०…»
truncation, the heading / closing-line and the compound forms built in. "count" = substitutions in `out-pi1/`; "Pāli" =
the Pāli anchor count (a family can be fewer where the plain words it otherwise, or apply where the plain adds the noun).

### Hindi (35 families, 44576 substitutions)

| family | plain in use | proposed | count / Pāli | mark |
|---|---|---|---|---|
| sammāsambuddha | पूर्ण रूप से जागृत बुद्ध | सम्यक्सम्बुद्ध | 8 / 8 |  |
| anāgāmī (pi-4) | फिर न लौटने वाल(ा/े/ी) | अनागामी | 228 / 228 | choice |
| puthujjana | साधारण व्यक्ति | पृथग्जन | 194 / 194 |  |
| abyākata (pi-1) | नैतिक रूप से अनिर्धारित | अव्याकृत | 890 / 890 |  |
| vitakka (pi-1) | आरंभिक विचार | वितर्क | 171 / 171 |  |
| vicāra (pi-1) | सतत विचार | विचार | 171 / 171 |  |
| nāma (pi-1, pi-2) | मानसिक पक्ष | नाम | 186 / 190 | choice |
| paṇṇatti (pi-1, pi-2; pi-5 approved) | शब्दावली | नामकरण | 28 / 28 | choice |
| khandha (pi-1) | समूह | स्कन्ध | 2241 / 2241 |  |
| vokāra (pi-2, pi-5: «… समूहों वाला भव») | अस्तित्व | भव | 658 / 846 | choice |
| āyatana (pi-1) | इंद्रिय-क्षेत्र | आयतन | 4942 / 4941 |  |
| dhātu (pi-1) | आँख का तत्व; तत्व | आँख की धातु; धातु | 408 / 397 |  |
| phoṭṭhabba (pi-1) | स्पर्श-योग्य वस्तु | स्प्रष्टव्य | 31 / 31 |  |
| viññāṇa (pi-1) | आँख की चेतना; चेतना | आँख से होने वाला विज्ञान; विज्ञान | 240 / 240 |  |
| vedanā (pi-1) | अनुभूति | वेदना | 1692 / 1691 |  |
| saññā (pi-1) | पहचान | संज्ञा | 1260 / 1260 |  |
| saṅkhāra: the three saṅkhāras (pi-2) | शरीर / वाणी / मन की रचना | शरीर / वाणी / चित्त का संस्कार | 1591 / 1591 | choice |
| saṅkhāra (pi-1) | मानसिक रचनाएँ | संस्कार | 211 / 211 | choice |
| kusala (pi-1) | हितकर | कुशल | 1092 / 1104 |  |
| akusala (pi-1) | हानिकर | अकुशल | 1059 / 1055 |  |
| sīla (pi-1) | सदाचार | शील | 4 / 4 |  |
| sati (pi-1) | सजगता | स्मृति | 70 / 71 |  |
| samādhi (pi-1) | एकाग्रता | समाधि | 74 / 74 |  |
| vīriya (pi-1) | उत्साह | वीर्य | 70 / 70 |  |
| avijjā (pi-1) | अज्ञान | अविद्या | 1188 / 1188 |  |
| upekkhā (pi-1) | समभाव | उपेक्षा | 1270 / 1270 |  |
| indriya (pi-1) | X की क्षमता; पूर्ण ज्ञान की क्षमता | X-इन्द्रिय; पूर्ण ज्ञान की इन्द्रिय | 11600 / 11600 | choice |
| vicikicchā (pi-1) | संशय | विचिकित्सा | 1548 / 1548 |  |
| paṭigha (pi-1) | चिढ़ | प्रतिघ | 2072 / 2072 |  |
| rūpa: matter (pi-1) | भौतिक रूप | रूप | 659 / 4526 |  |
| bhava (pi-1) | अस्तित्व | भव | 1112 / 1112 | choice |
| citta (pi-1) | मन(?! (का मुड़ना/का जुड़ना/का जुड़ाव/के जुड़ाव/को लगाना/ल… | चित्त | 3600 / 3600 | choice |
| dhamma: the mind-object (pi-1) | मन (के/का) विषय | धम्म | 936 / 3587 | choice |
| dhamma (pi-1) | परिघटनाएँ | धम्म | 3068 / 3587 | choice |
| dhamma: the Teaching (pi-1, as pi-4) | शिक्षाएँ | धम्म | 4 / 3587 | choice |

### Marathi (36 families, 44186 substitutions)

| family | plain in use | proposed | count / Pāli | mark |
|---|---|---|---|---|
| sammāsambuddha | पूर्णपणे जागृत बुद्ध | सम्यक्सम्बुद्ध | 8 / 8 |  |
| puthujjana (pi-1) | सामान्य व्यक्ती(ही/च)? | पृथग्जन | 194 / 194 |  |
| abyākata (pi-1) | नैतिकदृष्ट्या अनिर्धारित | अव्याकृत | 890 / 890 |  |
| paṭigha (pi-1) | तिटकारा | प्रतिघ | 2072 / 2072 |  |
| vitakka (pi-1) | आरंभिक विचार | वितर्क | 171 / 171 |  |
| vicāra (pi-1) | सततच(ा/्या/े) विचार | विचार | 171 / 171 |  |
| nāma (pi-2) | मानसिक घटना; मानसिक मुळे | नाम; नामाची मुळे | 186 / 190 | choice |
| hetu: the hetuvāra (pi-1) | कारणे | हेतू | 9 / 9 | choice |
| vokāra (pi-5: «पाच समूह असलेला भव») | अस्तित्वा | भवा | 658 / 846 | choice |
| khandha (pi-1) | समूह | स्कन्ध | 2241 / 2241 |  |
| āyatana (pi-1) | इंद्रिय-क्षेत्र | आयतन | 4942 / 4941 |  |
| dhātu (pi-1) | तत्त्व | धातू | 408 / 397 |  |
| phoṭṭhabba (pi-1) | स्पर्श | स्प्रष्टव्य | 31 / 31 |  |
| viññāṇa (pi-1; cakkhuviññāṇa … as pi-2) | डोळ्याची चेतना; चेतना | डोळ्याद्वारे होणारे विज्ञान; विज्ञान | 240 / 240 |  |
| vedanā (pi-1) | अनुभूती | वेदने | 1692 / 1691 |  |
| saññā (pi-1) | ओळख | संज्ञा | 1260 / 1260 |  |
| saṅkhāra: the three saṅkhāras (pi-2 संस्कार; the plain's sense kept) | शरीराला / वाणीला / मनाला घडवणारी रचना | शरीराला / वाणीला / चित्ताला घडवणारा संस्कार | 1591 / 1591 | choice |
| saṅkhāra (pi-1) | मानसिक रचना(ही/च)? | संस्कार | 211 / 211 | choice |
| kusala (pi-1) | हितकारक | कुशल | 1092 / 1104 |  |
| akusala (pi-1) | हानिकारक | अकुशल | 1059 / 1055 |  |
| sīla (pi-1) | सदाचार(ही/च)? | शील | 4 / 4 |  |
| sati (pi-1) | सजगता | स्मृती | 70 / 70 |  |
| samādhi (pi-1) | एकाग्रता | समाधी | 74 / 74 |  |
| avijjā (pi-1) | अज्ञाना | अविद्ये | 1188 / 1188 |  |
| jīvitindriya (pi-1) | जीवनशक्तीची क्षमता | जीवितेन्द्रिय | 815 / 815 | choice |
| vīriya (pi-1) | उत्साह(ही/च)? | वीर्य | 70 / 70 |  |
| indriya (pi-1) | डोळ्याची क्षमता; पूर्ण ज्ञानाची क्षमता | डोळा-इन्द्रिय; पूर्ण ज्ञानाचे इन्द्रिय | 10785 / 11600 | choice |
| upekkhā (pi-1) | समभावा | उपेक्षे | 352 / 1270 |  |
| vicikicchā (pi-1) | संशय | विचिकित्सा | 1548 / 1548 |  |
| dhamma: the mind-object (pi-1) | मनाच(ा/े) विषय(ही/च)? | धम्म | 1013 / 3587 | choice |
| rūpa: matter (pi-1) | भौतिक रूप | रूप | 659 / 4526 |  |
| diṭṭhi (pi-1; after micchā) | चुकीची दृष्टी (bare diṭṭhi) | दृष्टी | 805 / 811 | choice |
| bhava (pi-1) | अस्तित्वे(ही/च)? | भव | 1112 / 1112 | choice |
| citta (pi-1) | मन(ही/च)? | चित्त | 3596 / 3600 | choice |
| dhamma (pi-1) | घटना(ही/च)? | धम्म | 2965 / 3587 | choice |
| dhamma: the Teaching (pi-1, as pi-4) | शिकवण(ही/च)? | धम्म | 4 / 3587 | choice |

## Meaning check and meaning fixes

The recurring Yamaka frames were read once each against the Pāli, in both languages:
- the sections *paṇṇattivāra / pavattivāra / pariññāvāra* and *uddesa / niddesa*;
- *anuloma / paccanīka* and the *padasodhana* / *padasodhanamūlacakka* rounds;
- *yassa … tassa …*, *yattha … tattha …*, *yassa yattha …*;
- the tenses *uppajjati / uppajjittha / uppajjissati*, *nirujjhati …*, *uppajjamāna / nirujjhamāna*;
- the answers: *Āmantā* (2457 after «?» in the Pāli; Hindi «हाँ।» 2461, Marathi «हो.» 2457, both as the source) and
  *No* (316; «नहीं।» 316, «नाही.» 316), and the qualified answers.

The frames are rendered correctly in both languages; no meaning fix of the plain wording was needed. One flag (decision A15).

The re-run itself would have brought in wrong grammar; these are fixed by count-checked rules (all frozen):
1. Hindi, gswap: the gender swap reached across a locative noun phrase («पाँच समूहों वाले भव में उपेक्षा…» → «वाली भव»;
   «उपेक्षा से जुड़े अंतिम चित्त» → «जुड़ी»): 36 wrong agreements. PRE now stops at «में» / «पर»; all gone.
2. Hindi, mūlayamaka: the predicate after the comma («मूल वाली हैं», «नाम की हैं») now agrees with धम्म / नाम (m): 80 + 24.
3. Marathi, the nouns that change gender or number: dhamma (m), indriya (n, plural «इन्द्रिये»), dhātu (m), upekkhā (f),
   phoṭṭhabba (n), nāma (n), saṅkhāra (m), puthujjana (m: «असते / नसते» → «असतो / नसतो», 29 sentences); every change read
   by hand around the swap (mgdiff), 17 items.
4. Marathi: citta must not take mano («मनाचे आयतन», «मनाचा धातू», «मन म्हणजे» stay मन); hetu runs after nāma (it had broken
   «मानसिक कारणे»); nāma sg «मानसिक घटना» = nāmaṃ → «नाम».

## Decisions for the user

### A. Term verdicts (famcmp `choice`)
1. anuloma / paccanīka: kept «सकारात्मक / नकारात्मक», «होकारार्थी / नकारार्थी» (the Yamaka sense; pi-5's «सीधा / उलटा
   क्रम» was the Kathāvatthu sense).
2. paṭiloma (anusaya): Hindi «विपरीत», Marathi «नकारार्थी» (= its paccanīka) kept; the two differ.
3. paṇṇatti: Hindi «शब्दावली» → «नामकरण» (pi-1, approved in pi-5; 28); Marathi keeps «वर्णन» (pi-1 … pi-5).
4. The three saṅkhāras (1591): Hindi «शरीर / वाणी / चित्त का संस्कार» (pi-2); Marathi «शरीराला / वाणीला / चित्ताला घडवणारा
   संस्कार» (the plain's sense with pi-2's संस्कार; alternative pi-2's «शरीराद्वारे घडणारा संस्कार»).
5. saṅkhāra (bare, 211): «संस्कार», including the bare «रचना» of the saṅkhārayamaka.
6. indriya (11600): «X-इन्द्रिय»; the three lokuttara indriyas «… की इन्द्रिय» / «…चे इन्द्रिय» (pi-1 / pi-2); Marathi
   jīvitindriya «जीवितेन्द्रिय» (815) and the plural «इन्द्रिये» (pi-1 / pi-2).
7. nāma (186): «नाम»; Marathi «नामाचे / नामाच्या …» for the adjective.
8. hetu (Marathi, 9): «कारण» → «हेतू» (pi-1; the Hindi plain already has «हेतु»). mūla stays «मूल / मूळ».
9. bhava (1112): «भव»; katici bhave «कुछ भव» / «काही भव» (142 each); pariyāpanna / apariyāpanna «अस्तित्व के लोकों में (न)
   समाए» / «अस्तित्वात समाविष्ट» kept (as pi-2).
10. vokāra (658): pi-5's approved «… समूहों वाला भव» / «… समूह असलेला भव» (khandha stays «समूह» there).
11. anāgāmī: Hindi «अनागामी» (pi-4, 228); Marathi keeps «पुन्हा न परतणारा» (Marathi pi-1 / pi-2 / pi-4), so no footnote.
12. rāga: Marathi keeps «आसक्ती» (Marathi pi-1 termbase), so no footnote; Hindi «राग» (footnote f23).
13. Kept: sacca (the four truths, pi-2), anusaya / anuseti (pi-2), māna «अहंकार», kāmarāga, pariññā, uddesa / niddesa,
    padasodhana, mūla.
14. asaññasatta goes via saññā («संज्ञा-रहित प्राणी» / «संज्ञा नसलेले प्राणी»).
15. Meaning flag, Marathi: uppajjittha «उत्पन्न झाले आहे» vs uppanna «उत्पन्न झालेले आहे» are close (the Hindi «हुआ था / हो
    चुका है» keeps them apart). Kept; decide whether to change.
16. Book title as in use, no gloss: «प्रश्नों के जोड़े» / «जोड्या»; the ten yamaka titles keep their frame with the family
    terms.

### B. NEW footnotes
None in either language. All wording is reused: Hindi 31 (pi-1 / pi-2 28, pi-3 f2 जुड़ा, pi-4 f22 अनागामी, pi-5 f14
नामकरण); Marathi 29 (pi-1 / pi-2 27, pi-3 f2 जोडलेले, pi-4 f1 वर्णन). Lists with sources: `plain-fix/fn/footnote-list-hi.md`,
`plain-fix-mr/fn/footnote-list-mr.md`.

### C. Notes split (`notes-split.tsv`, `notes-hi.md`, `notes-mr.md`)
1. 41 variant readings in 33 blocks (39 brackets; two hold a second reading after «;», ^6-3-23 and ^6-3-26, both caught).
2. Proposed, the same in both: 27 पाठभेद / 14 वर्तनी-भेद (Hindi) = लेखनभेद (Marathi). Hindi relabels 2, Marathi 13.
3. Read by hand (pi-4's rule): spelling = an ending, vowel length, a / e, k / y: ^6-1-49, ^6-3-11 (×3), ^6-3-26 Syā., ^6-3-132,
   ^6-3-229, ^6-4-4, ^6-5-153, ^6-7-270, ^6-10-94; पाठभेद = another word: ^6-5-61 (uppatti / upapatti).
4. One reading, one label: atītenānāgatā (^6-3-248, ^6-5-164) and paccuppannenātītā (^6-5-153) are case endings →
   spelling; ^6-3-248 was पाठभेद in both.
5. One form «LABEL (eds): reading» in both (Hindi has no grouped notes); proposed: write the label for each reading after
   «;» (needed in Marathi ^6-3-26, where the Syā. reading becomes लेखनभेद).
6. Editions in the language as pi-5 (Sī., Syā., Kaṃ. (once, ^6-6-10), Pī.); «Ka.» unchanged; no «?» in pi-6.
7. No commentary names (अट्ठकथा / टीका) occur in the pi-6 notes.

## Checks (on `out-pi1-fn/`)

| check | Hindi | Marathi |
|---|---|---|
| chkcopy: footnote markers / definitions | 31 / 31 | 29 / 29 |
| …पे०… | 1330 | 1330 |
| check_chapter_ids | 43 OK + 10-13 (the footnote definitions after the last ID), 0 other | the same |
| align_check --all (repeated Pāli sentences / differing) | 524 / 0 | 659 / 0 |
| align_hidden (unmatched) | 0 | 0 |
| footnotes in order, definitions only at the end, 0 in headings | yes | yes |
| Pāli / Latin in round brackets in running text | 0 | 0 |
| धर्म / कर्म (कर्मान्त excepted) | 0 / 0 | 0 / 0 |
| titles: T-1, ^0, book title (^6-0, ^6-10-482) | SAME | SAME |
| titles: old wording left in 1039 headings | 0 | 0 |
| yamaka titles with the same title in a closing line | 10 of 10 | 10 of 10 |
| agreement scan | agrsent 26 / agrscan read: all false positives (genitive heads) | agrscan_mr 11, read: correct; Marathi read by hand around every gender change |
| leftover2 | 575, deliberate | 1838, deliberate |

Not run (no subtitle work): itemcheck, barecheck, align_check_strict, the cut scan.

## Samples (before = the plain in use, after = the draft)

### Hindi

- ^6-1-49
  - before: …जो भी हितकर परिघटनाएँ हैं, क्या वे सब हितकर हेतु हैं… हितकर स्रोत… हितकर उद्भव… हितकर उद्गम… हितकर उत्पादक… हितकर आहार… हितकर विषय… हितकर कारण… हितकर उत्पत्ति…? मूल, हेतु और स्रोत, उद्भव और उद्गम;…
  - after: …जो भी कुशल धम्म हैं, क्या वे सब कुशल हेतु[^f6] हैं…पे०… कुशल स्रोत…पे०… कुशल उद्भव…पे०… कुशल उद्गम…पे०… कुशल उत्पादक…पे०… कुशल आहार…पे०… कुशल विषय…पे०… कुशल कारण…पे०… कुशल उत्पत्ति…पे०…? मूल, हेतु और स्रोत, उद्भव और उद्गम;…
- ^6-2-7
  - before: …(क) क्या रचनाएँ, मानसिक रचनाओं का समूह हैं? (ख) क्या समूह, भौतिक रूप का समूह हैं? (क) क्या रचनाएँ, मानसिक रचनाओं का समूह हैं? (ख) क्या समूह, अनुभूति का समूह हैं? (क) क्या रचनाएँ,…
  - after: …(क) क्या संस्कार, संस्कारों का स्कन्ध हैं? (ख) क्या स्कन्ध, रूप का स्कन्ध हैं? (क) क्या संस्कार, संस्कारों का स्कन्ध हैं? (ख) क्या स्कन्ध, वेदना का स्कन्ध हैं? (क) क्या संस्कार, संस्कारों…
- ^6-3-186
  - before: …जिस व्यक्ति में दृश्य रूप का इंद्रिय-क्षेत्र समाप्त हुआ था, क्या उसमें मन का इंद्रिय-क्षेत्र… मन के विषयों का इंद्रिय-क्षेत्र समाप्त होगा? पूर्ण निर्वाण पाने वालों में दृश्य रूप का इंद्रिय-क्षेत्र समाप्त हुआ था,…
  - after: …जिस व्यक्ति में दृश्य रूप का आयतन समाप्त हुआ था, क्या उसमें मन का आयतन…पे०… धम्मों का आयतन समाप्त होगा? पूर्ण निर्वाण पाने वालों में दृश्य रूप का आयतन समाप्त हुआ था,…
- ^6-5-148
  - before: …लोगों में, अर्हतों में, जो इस मन के ठीक बाद सर्वोच्च मार्ग प्राप्त करेंगे, उनमें और पहचान-रहित प्राणियों में वहाँ… बाकी चार या पाँच समूहों वाले अस्तित्व के प्राणियों में वहाँ…। (व्यक्ति वाला भाग…
  - after: …लोगों में, अर्हतों में, जो इस चित्त के ठीक बाद सर्वोच्च मार्ग प्राप्त करेंगे, उनमें और संज्ञा-रहित प्राणियों में वहाँ…पे०… बाकी चार या पाँच समूहों वाले भव के प्राणियों में वहाँ…पे०…। (व्यक्ति वाला भाग…
- ^6-6-1
  - before: …तीन रचनाएँ – शरीर की रचना, वाणी की रचना, मन की रचना। साँस लेना और छोड़ना शरीर की रचना है, आरंभिक विचार और सतत विचार वाणी की रचना हैं, पहचान और अनुभूति मन की…
  - after: …तीन संस्कार – शरीर का संस्कार, वाणी का संस्कार, चित्त का संस्कार। साँस लेना और छोड़ना शरीर का संस्कार है, वितर्क[^f19] और विचार[^f20] वाणी का संस्कार हैं, संज्ञा और वेदना चित्त का संस्कार…
- ^6-7-136
  - before: …जो व्यक्ति संशय की सुप्त प्रवृत्ति को छोड़ता है, क्या वह अस्तित्व के राग की सुप्त प्रवृत्ति… अज्ञान की सुप्त प्रवृत्ति को छोड़ता है? उसके साथ रहने वाली सुप्त प्रवृत्ति को छोड़ता है। और…
  - after: …जो व्यक्ति विचिकित्सा की सुप्त प्रवृत्ति को छोड़ता है, क्या वह भव के राग की सुप्त प्रवृत्ति…पे०… अविद्या की सुप्त प्रवृत्ति को छोड़ता है? उसके साथ रहने वाली सुप्त प्रवृत्ति को छोड़ता है। और…
- ^6-9-19
  - before: …(क) क्या हितकर, हितकर परिघटनाएँ हैं? हाँ। (ख) क्या परिघटनाएँ, हानिकर परिघटनाएँ हैं? हानिकर परिघटनाएँ, परिघटनाएँ भी हैं और हानिकर परिघटनाएँ भी। शेष परिघटनाएँ, हानिकर परिघटनाएँ नहीं हैं। (क) क्या हितकर, हितकर परिघटनाएँ हैं?…
  - after: …(क) क्या कुशल, कुशल धम्म हैं? हाँ। (ख) क्या धम्म, अकुशल धम्म हैं? अकुशल धम्म, धम्म भी हैं और अकुशल धम्म भी। शेष धम्म, अकुशल धम्म नहीं हैं। (क) क्या कुशल,…
- ^6-10-241
  - before: …जिस व्यक्ति में नाक की क्षमता… स्त्रीत्व की क्षमता… पुरुषत्व की क्षमता… जीवन-क्षमता… प्रसन्नता की क्षमता… समभाव की क्षमता… श्रद्धा की क्षमता… प्रज्ञा की क्षमता उत्पन्न हुई थी, क्या उसमें मन की क्षमता उत्पन्न…
  - after: …जिस व्यक्ति में नाक-इन्द्रिय…पे०… स्त्रीत्व-इन्द्रिय… पुरुषत्व-इन्द्रिय… जीवितेन्द्रिय… प्रसन्नता-इन्द्रिय… उपेक्षा-इन्द्रिय… श्रद्धा-इन्द्रिय… प्रज्ञा-इन्द्रिय उत्पन्न हुई थी, क्या उसमें मन-इन्द्रिय उत्पन्न हुई थी? हाँ। और जिस व्यक्ति में मन-इन्द्रिय उत्पन्न हुई थी,…

### Marathi

- ^6-1-49
  - before: …ज्या काही घटना हितकारक आहेत, त्या सर्व हितकारक कारणे… हितकारक उगम… हितकारक जन्मस्थाने… हितकारक स्रोत… हितकारक उद्भवस्थाने… हितकारक पोषण… हितकारक विषय… हितकारक आधार… हितकारक उत्पत्ती…. मूळ, कारण आणि उगम, जन्मस्थान आणि स्रोत; उद्भवस्थान आणि…
  - after: …जे काही धम्म कुशल आहेत, ते सर्व कुशल हेतू[^f6]…पे०… कुशल उगम…पे०… कुशल जन्मस्थाने…पे०… कुशल स्रोत…पे०… कुशल उद्भवस्थाने…पे०… कुशल पोषण…पे०… कुशल विषय…पे०… कुशल आधार…पे०… कुशल उत्पत्ती…पे०…. मूळ, हेतू आणि उगम, जन्मस्थान आणि स्रोत; उद्भवस्थान आणि…
- ^6-2-7
  - before: …(क) मानसिक रचना म्हणजे मानसिक रचनांचा समूह आहेत का? (ख) समूह म्हणजे भौतिक रूपाचा समूह आहेत का? (क) मानसिक रचना म्हणजे मानसिक रचनांचा समूह आहेत का? (ख) समूह म्हणजे अनुभूतीचा समूह आहेत का? (क)…
  - after: …(क) संस्कार म्हणजे संस्कारांचा स्कन्ध आहेत का? (ख) स्कन्ध म्हणजे रूपाचा स्कन्ध आहेत का? (क) संस्कार म्हणजे संस्कारांचा स्कन्ध आहेत का? (ख) स्कन्ध म्हणजे वेदनेचा स्कन्ध आहेत का? (क) संस्कार म्हणजे…
- ^6-3-186
  - before: …ज्याच्या बाबतीत दृश्य रूपाचे इंद्रिय-क्षेत्र लोप पावले आहे, त्याच्या बाबतीत मनाचे इंद्रिय-क्षेत्र… मनाच्या विषयांचे इंद्रिय-क्षेत्र लोप पावेल का? पूर्ण निर्वाण पावणाऱ्यांच्या बाबतीत दृश्य रूपाचे इंद्रिय-क्षेत्र लोप पावले आहे, पण त्यांच्या बाबतीत मनाच्या विषयांचे इंद्रिय-क्षेत्र…
  - after: …ज्याच्या बाबतीत दृश्य रूपाचे आयतन लोप पावले आहे, त्याच्या बाबतीत मनाचे आयतन…पे०… धम्मांचे आयतन लोप पावेल का? पूर्ण निर्वाण पावणाऱ्यांच्या बाबतीत दृश्य रूपाचे आयतन लोप पावले आहे, पण त्यांच्या बाबतीत धम्मांचे आयतन लोप…
- ^6-5-148
  - before: …सर्वोच्च मार्गाने युक्त असलेल्यांच्या, अर्हतांच्या, ज्या मनानंतर लगेच सर्वोच्च मार्ग प्राप्त करतील, त्यांच्या आणि ओळख नसलेल्या प्राण्यांच्या बाबतीत तिथे … चार समूह असलेल्या आणि पाच समूह असलेल्या अस्तित्वातील इतर प्राण्यांच्या बाबतीत तिथे…. (“ज्याच्या बाबतीत”…
  - after: …सर्वोच्च मार्गाने युक्त असलेल्यांच्या, अर्हतांच्या, ज्या चित्तानंतर लगेच सर्वोच्च मार्ग प्राप्त करतील, त्यांच्या आणि संज्ञा नसलेल्या प्राण्यांच्या बाबतीत तिथे …पे०… चार समूह असलेल्या आणि पाच समूह असलेल्या भवातील इतर प्राण्यांच्या बाबतीत तिथे…पे०…. (“ज्याच्या बाबतीत”…
- ^6-6-1
  - before: …तीन रचना – शरीराला घडवणारी रचना, वाणीला घडवणारी रचना, मनाला घडवणारी रचना. श्वासोच्छ्वास ही शरीराला घडवणारी रचना आहे, आरंभिक विचार आणि सततचा विचार ही वाणीला घडवणारी रचना आहे, ओळख आणि अनुभूती ही मनाला घडवणारी…
  - after: …तीन संस्कार – शरीराला घडवणारा संस्कार, वाणीला घडवणारा संस्कार, चित्ताला घडवणारा संस्कार. श्वासोच्छ्वास हा शरीराला घडवणारा संस्कार आहे, वितर्क[^f19] आणि विचार[^f20] हा वाणीला घडवणारा संस्कार आहे, संज्ञा आणि वेदना हा चित्ताला घडवणारा संस्कार…
- ^6-7-136
  - before: …जो संशयाची सुप्त प्रवृत्ती सोडतो, तो अस्तित्वाच्या आसक्तीची सुप्त प्रवृत्ती… अज्ञानाची सुप्त प्रवृत्ती सोडतो का? त्याच्याशी एकत्र असलेले सोडतो. किंवा जो अज्ञानाची सुप्त प्रवृत्ती सोडतो, तो संशयाची सुप्त प्रवृत्ती सोडतो का? नाही. ^6-7-136…
  - after: …जो विचिकित्सेची सुप्त प्रवृत्ती सोडतो, तो भवाच्या आसक्तीची सुप्त प्रवृत्ती…पे०… अविद्येची सुप्त प्रवृत्ती सोडतो का? त्याच्याशी एकत्र असलेले सोडतो. किंवा जो अविद्येची सुप्त प्रवृत्ती सोडतो, तो विचिकित्सेची सुप्त प्रवृत्ती सोडतो का? नाही. ^6-7-136…
- ^6-9-19
  - before: …(क) हितकारक म्हणजे हितकारक घटना आहेत का? हो. (ख) घटना म्हणजे हानिकारक घटना आहेत का? हानिकारक घटना ह्या घटनाही आहेत आणि हानिकारक घटनाही आहेत. उरलेल्या घटना ह्या हानिकारक घटना नाहीत. (क) हितकारक म्हणजे हितकारक…
  - after: …(क) कुशल म्हणजे कुशल धम्म आहेत का? हो. (ख) धम्म म्हणजे अकुशल धम्म आहेत का? अकुशल धम्म हे धम्मही आहेत आणि अकुशल धम्मही आहेत. उरलेले धम्म हे अकुशल धम्म नाहीत. (क) कुशल म्हणजे…
- ^6-10-241
  - before: …ज्याच्या बाबतीत नाकाची क्षमता… स्त्रीत्वाची क्षमता… पुरुषत्वाची क्षमता… जीवनशक्तीची क्षमता… आनंदाची क्षमता… समभावाची क्षमता… श्रद्धेची क्षमता… प्रज्ञेची क्षमता उत्पन्न झाली आहे, त्याच्या बाबतीत मनाची क्षमता उत्पन्न झाली आहे का? हो. किंवा ज्याच्या बाबतीत मनाची…
  - after: …ज्याच्या बाबतीत नाक-इन्द्रिय…पे०… स्त्रीत्व-इन्द्रिय… पुरुषत्व-इन्द्रिय… जीवितेन्द्रिय… आनंद-इन्द्रिय… उपेक्षा-इन्द्रिय… श्रद्धा-इन्द्रिय… प्रज्ञा-इन्द्रिय उत्पन्न झाले आहे, त्याच्या बाबतीत मन-इन्द्रिय उत्पन्न झाले आहे का? हो. किंवा ज्याच्या बाबतीत मन-इन्द्रिय उत्पन्न झाले आहे, त्याच्या बाबतीत प्रज्ञा-इन्द्रिय…

## The senior's Pāli footnotes (not applied)

The senior's change (commits c20219a2, 2abf7468; `pali-footnotes/decisions.md`, read only) turns 8 pi-6 durchens into
`[^fN]` footnotes: d3, d13, d18, d19, d21, d23, d25, d32. All 8 are remark tails (the edition's comment after the reading:
«evamuparipi», «aññehi yamakehi saṃsanditabbaṃ», «… pana na sameti», …). The other 31 durchens are unchanged.

In pi-6 Hindi and Marathi this would touch 8 inline notes per language (the 8 notes with a remark after «;»: ^6-2-28,
^6-4-4, ^6-5-10, ^6-5-11, ^6-5-33, ^6-5-69, ^6-5-97, ^6-7-270). Applied: 0. The 39 brackets per language are as in the
source.

## Unresolved

1. The decisions in A, B (none) and C above wait for the user.
2. A15: Marathi uppajjittha / uppanna forms are close; kept.
3. A4: the Marathi three-saṅkhāra wording is a choice (the plain's sense with संस्कार); pi-2's form is the alternative.
4. C5: one note form with a label per reading (Marathi ^6-3-26).
5. The senior's 8 footnote tails: not applied; whether Hindi / Marathi follow later is for the user.
6. Termbase drafts: 134 (Hindi) / 135 (Marathi) changed entries are compound or inflected forms that the text words
   differently; to be read in Phase B.
7. Not ours, noted: the pi-6 table-of-contents order on the server (`pali-footnotes/decisions.md`, "we will fix this later").

# Phase B (2026-12-08): written into `plain-out/` only

The user's answers are in `plain-approval.md`. No subtitle work; nothing committed, uploaded or sent over the network; no
other agents.

## Decisions applied
- **Term verdicts:** all approved as in § A (Hindi 35 families, Marathi 36); the text is the Phase A text, unchanged.
- **Marathi three saṅkhāras:** «शरीराला / वाणीला / चित्ताला घडवणारा संस्कार», as in Phase A.
- **Meaning:** no fixes; the Marathi uppajjittha / uppanna forms stay.
- **Notes:** `plain-fix/phaseB/notes_apply.py` applies the split, 27 पाठभेद / 14 वर्तनी-भेद or लेखनभेद in both languages,
  with the label written out for each reading after «;» (^6-3-23 in both; ^6-3-26 in Marathi). Brackets rewritten: Hindi 3,
  Marathi 14; 39 brackets per language before and after. Edition abbreviations stay inline; «Ka.» unchanged.
- **The senior's 8 Pāli footnote tails:** left to the senior; the 8 notes stay as they are (inline, and as the rest of the
  note after «;» in the durchens D2, D10, D11, D13, D15, D17; the two spelling-only ones, ^6-4-4 and ^6-7-270, are
  dropped from the upload copy with their bracket, as pi-5 drops every spelling-only bracket).

## Files written (sha1, first 8)
| File | Hindi | Marathi |
|---|---|---|
| `plain-out/AI_translation/<lang>/pi-6-<lang>-plain-rails_split_chapters/` (44 files = `out-pi1-final/`; notes inline) | written | written |
| `plain-out/AI_translation/<lang>/pi-6-<lang>-plain.md` (book; merge 3128 segments, dashes 7 = HEAD) | 7cf71171 | 5d2490db |
| termbase, AI_translation and 3-TRANSFORMATIONS (identical; 1126 entries) | a57bd824 | 86d4c01c |
| `plain-out/3-TRANSFORMATIONS/Translations/<T>/pi-6-<lang>-plain.md` (track = upload copy) | bacc6550 | 9d5e42a8 |
| lint.json / alignment.json in `plain-out/4-SYSTEM/scripts/{linter,parser}-root-text/output/` | written | written |

The merge check's only FAIL is "trailing lines after last ID": the footnote definitions, as in pi-4 and pi-5.

## Track
- **IDs kept from HEAD:**
  - Hindi: XqSTk9o1UJuTUdq5RoJPX / 58bXCpdOMP3rAjMBO7EmI / H4pn1S9HlLD0jFClff2Ki / vYtNelE9z5AWQ0jAv82cC.
  - Marathi: dyNjgxOvKLqYpgelI07rh / TMN7zTwn6G7SzrUO9ZMsq / 3OlaFJpa1Jbr2ZGUg8N3D / vYtNelE9z5AWQ0jAv82cC.
- **Transclusions:** 2089 (= HEAD), ALL OK on both inbox copies (verify_transclusions against `1-SOURCES/Text/pi-6.md`).
- **Durchens:** 26 per language from 27 reading segments (^6-3-23 holds two). The 14 spelling segments are dropped (13
  spelling-only brackets, and the Syā. reading inside ^6-3-26). No other inline notes are left. Form: «lemma ༼editions in
  the language༽ the reading in the language», the rest of the note after «;», a blank line before the definitions; edition
  names as pi-5 (Kaṃ. once, D21), «Ka.» unchanged. Every lemma sits right before its label (checked with the ↩️ in place).
  The D table is in `plain-fix/phaseB/build_upload.py`; the worklist in `plain-fix/phaseB/dlist.md`.
- **↩️ markers:** carried from the HEAD tracks as they are: 13525 / 13525 in each language (Pāli 13525). Per segment the
  count equals the Pāli in every segment; none left uncarried; none inside a bracket. Lists: `plain-fix/phaseB/markers-<lg>.md`.
- **Linter and parser:** run offline with the cached language list, 0 network attempts. Both OK: durchens 26 / 26;
  footnotes 31 / 31 (Hindi), 29 / 29 (Marathi); 1039 toc nodes; 2089 alignments. Warnings, as pi-4 / pi-5: definitions not
  grouped d…f; alt_titles missing.

## Leftover scan, once more
`leftover2.py` now also reads a chapter folder or a track (transclusions, ↩️, labels and definitions removed). Hindi 575
hits (2 families) and Marathi 1838 (3 families) on `out-pi1/`, `out-pi1-final/` and the track alike: the same hit lists
(0 differences), all the deliberate exclusions of Phase A. Files: `leftover2-<lg>-out-pi1-final.txt`, `leftover2-<lg>-track.txt`.

## Checks after the build (`out-pi1-final/`; all as at the end of Phase A)
- chkcopy: Hindi 31 / 31, Marathi 29 / 29; …पे०… 1330.
- Chapter IDs: 43 OK + 10-13 (the footnote definitions).
- align_check: Hindi 524 / 0, Marathi 659 / 0; align_hidden 0 / 0.
- scan_misc: clean (footnotes in order, 0 in headings, 0 Pāli brackets, 0 धर्म / कर्म).

## Files in use unchanged
`git hash-object` against the HEAD blobs: all 236 tracked pi-6 files in `AI_translation/{hindi,marathi,pali}/` and the two
`3-TRANSFORMATIONS/Translations/{hi,mr}-…/` folders are the same as HEAD (236 SAME, 0 DIFF). Evicted files were downloaded
with brctl and hashed again; there were no timeouts left.

## Still open (for the user)
1. **Durchens to read:** I translated the readings; some are thin.
   - D4 ^6-3-23 (uparivāre saṅkhepo / saṅkhepaṃ): no difference in either language, so the two readings show the Pāli
     form in brackets.
   - D15 ^6-5-69, Marathi: the text places the note after the second clause («जे इतर मार्ग प्राप्त करतील, त्यांच्या»); the
     added words (tassa cittassa uppādakkhaṇe) belong after the first «प्राप्त करतील». The reading puts them before the
     lemma.
   - D23 ^6-10-441 aṭṭhamaka «आठवें व्यक्ति» / «आठवी व्यक्ती» (the eighth person, the one on the stream-entry path), not
     glossed.
   - D14 ^6-5-61 uppatti- / upapatti-citta: «उत्पत्ति के चित्त» / «उत्पत्तीच्या चित्ताच्या» against the text's «जन्म के /
     जन्म घेतानाच्या».
   - D1, D2, D6, D9, D10, D12, D21 (the doubled noun, «avasesā X X»): rendered «शेष X, X हैं» / «उरलेले X हे X».
2. **The two spelling-only brackets with a remark** (^6-4-4 «… मिलान करना चाहिए», ^6-7-270 «… मेल नहीं खाता»): kept
   inline in the chapters and the book; dropped from the upload copy with their bracket, as pi-5 drops every spelling-only
   bracket. Both are among the senior's 8 tails (d13, d32), left to the senior.
3. The listed Phase A points: the leftover exclusions (575 / 1838, deliberate); about 135 termbase entries per language
   that the text words differently.
4. No itemcheck, barecheck, cut scans or subtitle copies (brief).
