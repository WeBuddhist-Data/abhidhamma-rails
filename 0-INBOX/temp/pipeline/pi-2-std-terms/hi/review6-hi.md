# Step 6: fresh review of the Hindi pi-2 (Vibhaṅga) with standard terms

Reviewed 2026-12-01 against `AI_translation/audience_profile/tipitaka-practitioner.md`, `term-list.md`, `footnotes-hi.tsv`,
`brackets.tsv`, `decisions.md` and `summary.md`, with the pi-1 step-6 findings (`../../pi-1-std-terms/hi/review6-hi.md`) as a
checklist. Text: `AI_translation/hindi/pi-2-hindi-plain-rails_split_chapters/` (18 chapters + preamble), compared with
`backup-hi-plain/`, the Pāli in `AI_translation/pali/pi-2_split_chapters/`, and `pi-vibhanga-atthakatha` where meaning was in
doubt. Report only: no other file was changed; scratch scripts are in `review6/`. `hi/report.md` was not read. Nothing is
quoted from the copyrighted references.

## 1. Verdict

**Does not yet satisfy the profile: it needs corrections before release.** The term swaps, the sense names (D15b), the
*siyā* fix, the …पे०… marks, the loans and the footnote apparatus are sound across the book. But the step-3 agreement
rework is unfinished in exactly the passages the brief feared, the question-and-answer and list passages: whole passages
keep the backup's gender (Ñāṇavibhaṅga ekaka, the Paṭisambhidā and Dhammahadaya pañhāpucchaka) or were wrongly
"corrected" (^2-732 group, ^2-752/767). There are also a wrong footnote sense (काम on *sampajānakārī*), a *citta*/मन
distinction failure in the cittānupassanā (^2-365, 48×), a wrong bracket (^2-432), and the right/wrong-view pair now
reads differently (^2-793 against ^2-907 etc.).

**Counts:** 8 major, 28 minor (most rows cover a recurring pattern: the counts are in each row).

## 2. Corrections

Finding aids: the scripts in `review6/` (`subjF.py`, `mixed.py`, `adjpair.py`, `defn.py`, `gscan.py`, `kw.py REGEX`) list
every hit; the counts below are theirs.

### Major

| ref | severity | current | corrected | reason |
|---|---|---|---|---|
| ^2-508 (7×), ^2-523 (14×), ^2-525 (3×) (ch 12); footnote `[^96]` | major | `सम्प्रजन्य (सम्पजञ्ञ) के साथ काम[^96] करता है` / `सम्प्रजन्य के साथ काम करने वाला` (24×) | `सम्प्रजन्य के साथ आचरण करता है` / `… आचरण करने वाला` (D28). Move `[^96]` to the first bare *kāma* of the chapter, `कामों से अलग होकर` later in ^2-508. Drop the bracket here (the Pāli has *sampajānakārī*, not *sampajañña*) and put `सम्प्रजन्य (सम्पजञ्ञ)` on the first bare *sampajañña* of ch 12 | D28 decided «सम्प्रजन्य के साथ आचरण करना» to avoid the everyday काम. The text still says काम करना, and the काम note ("not work, but sense pleasures") now sits on the *work* sense. That tells the reader the bhikkhu "acts with clear comprehension in sense pleasure". |
| ^2-751 lines 0–11, ^2-761, ^2-762, ^2-763, ^2-764, ^2-765 (ch 16, the ekaka mātikā and its explanation) | major | `पाँच प्रकार के विज्ञान हेतु रूपी न होने वाले, हेतु से रहित, …, प्रत्ययों पर निर्भर रहने वाली, …, आस्रवों का विषय बनने वाली, …` · `(7) … अनुभव नहीं करतीं` · `(8)–(12) … उत्पन्न नहीं होतीं` · `उत्पन्न आलम्बन वाली हैं … उत्पन्न होती हैं` · `अनुभव श्रोत्रविज्ञान नहीं करती` | Masculine throughout: `…निर्भर रहने वाले, …विषय बनने वाले, …` · `अनुभव नहीं करते` · `उत्पन्न नहीं होते` · `उत्पन्न आधार वाले और उत्पन्न आलम्बन वाले हैं … उत्पन्न होते हैं` · `श्रोत्रविज्ञान नहीं करता` (about 95 forms in these 6 blocks) | Only the first adjective was changed when चेतनाएँ (f) became विज्ञान (m). The passage reads as ungrammatical Hindi throughout. This is the least-read area. |
| ^2-749, ^2-750 (ch 15, pañhāpucchaka), and ^2-746 | major | `अर्थ-प्रतिसम्भिदा कुछ स्थितियों में विपाक होती है, कुछ स्थितियों में विपाक उत्पन्न करने वाला होता है …` · `… कामावचर होती है, कुछ स्थितियों में कामावचर नहीं होता` · `तीन प्रतिसम्भिदा … उत्पन्न होते हैं` | Feminine in every clause: `… विपाक उत्पन्न करने वाली होती है`, `… नहीं होती`, `… उत्पन्न होती हैं` (about 46 clauses) | प्रतिसम्भिदा is f (term list). The rework changed the first predicate of each sentence and left the rest masculine (from the backup's ज्ञान). |
| ^2-1031, ^2-1035, ^2-1037–^2-1044, ^2-998–^2-1006 (ch 18, pañhāpucchaka); ^2-978 | major | `मनोविज्ञान की धातु … छोड़ा जाने वाला होता है` · `मन की धातु वितर्क और विचार वाला है` · `धम्मों की धातु … वितर्क और विचार वाला होता है` · `दृश्य रूप की धातु देखी हुई, न सुना हुआ, न अनुभव किया हुआ, पर जाना हुआ है` · `तेरह धातुएँ न देखी हुई हैं, न सुने हुए …` · `… कुशल होती है, कुछ स्थितियों में अकुशल होता है` · `कितने धातु` | `… छोड़ी जाने वाली होती है`, `… वाली है`, `देखी हुई, न सुनी हुई, न अनुभव की हुई, पर जानी हुई है`, `न सुनी हुई, न अनुभव की हुई, पर जानी हुई हैं`, `अकुशल होती है`, `कितनी धातुएँ` (about 45 forms) | धातु is f; the backup's तत्व was m. Half-reworked like ch 15. Also `सात वेदनाएँ… सात संज्ञाएँ… सात चेतनाएँ… सात चित्त न देखी हुई हैं` (^2-1037): with चित्त last, `न देखे हुए हैं` (as ^2-1031.8 does). |
| ^2-732, ^2-733, ^2-741 (ch 15) | major | `उस समय स्पर्श होता है, वेदना होता है, संज्ञा होता है, चेतना होता है, चित्त होता है, उपेक्षा होता है, चित्त की एकाग्रता (एकग्गता) होता है, मन-इन्द्रिय होता है, उपेक्षा-इन्द्रिय होता है, जीवितेन्द्रिय (जीवितिन्द्रिय) होता है` | `… वेदना होती है, संज्ञा होती है, चेतना होती है, चित्त होता है, उपेक्षा होती है, चित्त की एकाग्रता होती है, मन-इन्द्रिय होती है, उपेक्षा-इन्द्रिय (सुख-, दुःख-इन्द्रिय) होती है, जीवितेन्द्रिय होती है` (24 verbs) | A regression. The backup had the right होती for every feminine noun (अनुभूति, पहचान, क्षमता); the rework set all of them to होता. |
| ^2-365 (ch 7, cittānupassanā), lines 0–2 | major | `राग-युक्त मन को जानता है कि “मेरा चित्त राग-युक्त है”` (and the 15 other states, in all 3 lines) | `राग-युक्त चित्त को जानता है कि “मेरा चित्त राग-युक्त है”` (48 places) | *sarāgaṃ vā cittaṃ "sarāgaṃ me cittan"ti*: both are *citta*. The swap changed only the quoted word, so one Pāli word now has two renderings in the same clause. This breaks the profile's first distinction (मन for *citta*), in the satipaṭṭhāna passage that practitioners quote. ^2-796 already has it right: `समाहित चित्त को “समाहित चित्त” जानता है`. |
| ^2-907, ^2-U9, ^2-U37, ^2-971 (ch 17) against ^2-793 (ch 16) | major (needs a decision) | wrong view: `दान देना नहीं है, यज्ञ नहीं है, आहुति नहीं है`; right view (^2-793): `दान व्यर्थ नहीं है, यज्ञ व्यर्थ नहीं है, आहुति व्यर्थ नहीं है` | Make the pair mirror. Preferred: restore `दान देना व्यर्थ है, यज्ञ व्यर्थ है, आहुति व्यर्थ है` in the four wrong-view blocks, as the pi-1 text (4-02, 4-03) still has. Otherwise, change ^2-793 to `दान है, यज्ञ है, आहुति है` | Summary fix #21 (*Natthi* «नहीं») was applied to the wrong view only. Now the two halves of one formula read differently, and identical pi-1 lines differ. «दान देना नहीं है» can be read as "one should not give". The aṭṭhakathā on ^2-793 reads *atthi dinnaṃ* as *dinnapaccayā phalaṃ atthi* ("giving has its fruit"), which is what «व्यर्थ (नहीं) है» says. |
| ^2-432 (ch 9); also ^2-435, ^2-438, ^2-441, ^2-783 | major (bracket) | `यदि भिक्षु छन्द को प्रधान (पधान) बनाकर समाधि प्राप्त करता है` | `यदि भिक्षु छन्द को अधिपति (or प्रमुख) बनाकर …` with no bracket. Put `प्रधान (पधान)` on the first bare *padhāna* of ch 9, if there is one | The Pāli is *chandaṃ adhipatiṃ karitvā*. The new bracket names *padhāna*, which is not in the line, at the very spot where padhāna (striving) is the next term (प्रधान-संस्कार). It makes the reader take 'dominant' for 'striving'. The everyday प्रधान in the other four lines collides the same way. |

### Minor

| ref | severity | current | corrected | reason |
|---|---|---|---|---|
| ^2-538, ^2-557, ^2-583 (ch 12) | minor | `यह अभिध्या … शांत हो चुकी, थम चुका, पूरी तरह शांत हो चुका, … समाप्त हो चुका होता है` (likewise विचिकित्सा, प्रीति) | `… थम चुकी, पूरी तरह शांत हो चुकी, … समाप्त हो चुकी होती है` | Only the first participle of the chain was changed (about 10 each). |
| ^2-561, ^2-595 (ch 12) | minor | `ये पाँच नीवरण शांत हो चुके, थम चुकी, …, समाप्त हो चुकी होती हैं` · `यह सौमनस्य और यह दौर्मनस्य पहले ही शांत हो चुका, थम चुकी, … समाप्त हो चुकी होती हैं` | `… थम चुके, … समाप्त हो चुके होते हैं` (both) | नीवरण, सौमनस्य, दौर्मनस्य are now m; same half-swap. |
| ^2-203, ^2-204 (ch 4) | minor | `चक्षु प्रिय लगने वाला, सुहावनी लगने वाली है` · `चक्षुविज्ञान/मनोविज्ञान प्रिय लगने वाला, सुहावनी लगने वाली है` · `संचेतना प्रिय लगने वाली, सुहावना लगने वाला है` (7) | `… सुहावना लगने वाला है` / `संचेतना … सुहावनी लगने वाली है` | Each pair should agree with its own noun. |
| ^2-257–^2-269, ^2-263 (ch 6) | minor | `यह “अविद्या के प्रत्यय से संस्कार, जिसका हेतु अविद्या है / जो अविद्या से जुड़ा है” कही जाती है`; likewise `… से विज्ञान …` (8) and `… तृष्णा के प्रत्यय से उपादान …` (3); 19 in all | `… कहा जाता है` | The head is संस्कार / विज्ञान / उपादान (m): *ayaṃ vuccati avijjāpaccayā saṅkhāro*. |
| ^2-226 (ch 6) | minor | `कामावचर और रूपावचर कुशल (कुसल) चेतना, जो दान से, शील से और मानसिक अभ्यास से बना होता है – यह “पुण्य का अभिसंस्कार” कही जाती है` (also अपुण्य, अविचल अवस्था) | `… से बनी होती है – यह “पुण्य का अभिसंस्कार” कहा जाता है` (×3) | चेतना f, अभिसंस्कार m. |
| ^2-313, ^2-315, ^2-317, ^2-326 (ch 6) | minor | `जन्म के प्रत्यय से जरामरण होती हैं` | `… जरामरण होता है` | A regression: the rework changed होते to होती. For the 78 `जरामरण होते हैं` see §4. |
| ^2-182, ^2-368, ^2-U36 | minor | `यह काम की धातु कहा जाता है` · `यह अनुपश्यना कहा जाता है` · `यह “कामोपादान” कही जाती है` | `कही जाती है` · `कही जाती है` · `कहा जाता है` | धातु, अनुपश्यना f; उपादान m. |
| ^2-701, ^2-702 (ch 13) | minor | `उपेक्षा न दुःखद, न सुखद वेदना से जुड़ा है` · `उपेक्षा उपेक्षा के साथ होने वाला है` (×2) | `… से जुड़ी है` · `… होने वाली है` | The fourth appamaññā, उपेक्षा, is f. |
| ^2-154 (ch 2) | minor | `चक्षु अनित्य, दुःख रूपी, आत्मा से रहित और बदल जाने वाली है` · `घ्राण … बदल जाने वाली है` | `… बदल जाने वाला है` (both) | Left over from आँख, नाक (f). |
| ^2-508, ^2-563 (×2) (ch 12) | minor | `पाँच नीवरणों को छोड़कर, जो … प्रज्ञा को दुर्बल करने वाली हैं` · `इसीलिए “प्रज्ञा को दुर्बल करने वाली” कहा जाता है` | `… दुर्बल करने वाले हैं` · `“प्रज्ञा को दुर्बल करने वाले”` | नीवरण m (was बाधाएँ f). |
| ^2-187 (ch 3, 5×) and ^2-223/^2-224 parallels | minor | `सत्य-दर्शन से छोड़ी जानी वाली हेतुओं वाली होती हैं` · `धम्मों की धातु कुछ स्थितियों में अतीत का होती है` · ^2-188 `वे … विज्ञान से जाने जा सकने वाली हैं` · ^2-224 `वे … जाना जा सकने वाला हैं` (×2) | `… छोड़े जाने वाले हेतुओं वाली होती हैं` · `अतीत की होती है` · `जानी जा सकने वाली हैं` (both) | हेतु m; धातु, इन्द्रिय f. |
| ^2-752 (×2), ^2-767.1, ^2-771, ^2-767 (ch 16) | minor | `विज्ञान से जाना जा सकने वाला प्रज्ञा` · `(2) सारा प्रज्ञा … जाना जा सकने वाला है` · `उपाय के रूप में होने वाला सारा प्रज्ञा` · `अभिज्ञा उत्पन्न करने वाली, समापत्ति उत्पन्न करने वाले अर्हत्` | `जानी जा सकने वाली प्रज्ञा` · `सारी प्रज्ञा … जानी जा सकने वाली है` · `होने वाली सारी प्रज्ञा` · `अभिज्ञा उत्पन्न करने वाले, …` | All regressions: the backup had सारी / जानी / वाले. |
| ^2-704, ^2-706, ^2-709, ^2-711, ^2-712, ^2-726, ^2-731 (×2), ^2-737, ^2-745 | minor | `कामावचर कुशल चित्त …, उपेक्षा के साथ होने वाला और ज्ञान से जुड़ी…पे०…` (10) | `… और ज्ञान (मिथ्या दृष्टि / विचिकित्सा) से जुड़ा…पे०…` | A regression. The subject is चित्त (m); the rework made the participle agree with the next noun after …पे०…. |
| ^2-206–^2-214 (9), ^2-1020 | minor | `आस्रवों का विषय बनने वाली, कुशल और अकुशल धम्मों के विपाक` · `आस्रवों का विषय बनने वाली कुशल, अकुशल और अव्याकृत धम्म` | `… बनने वाले …` | विपाक, धम्म m (the backup had परिघटनाएँ f). |
| ^2-205, ^2-390, ^2-403 (2), ^2-408, ^2-417 (2), ^2-432, ^2-487 | minor | `उत्पन्न न हुआ कुशल (कुसल) धम्मों की उत्पत्ति के लिए` (9) | `उत्पन्न न हुए कुशल धम्मों …` | Oblique plural (*anuppannānaṃ kusalānaṃ dhammānaṃ*). |
| ^2-796, ^2-U26, ^2-884 | minor | `इस जानी हुई, देखी हुई, प्राप्त की हुई, विदित, गहराई से समझे हुए धम्म के द्वारा` · `इस सच्चा धम्म को` · `बुरी प्रतिभान` | `इस जाने हुए, देखे हुए, प्राप्त किए हुए, विदित, गहराई से समझे हुए धम्म के द्वारा` · `इस सच्चे धम्म को` · `बुरे प्रतिभान` | धम्म, प्रतिभान m; the oblique case. |
| ^2-432, ^2-435, ^2-438, ^2-441 (ch 9) | minor | `ये “प्रधान की रचनाएँ” कही जाती हैं … ये प्रधान की रचनाएँ हैं` (8) | `ये “प्रधान-संस्कार” कहे जाते हैं … ये प्रधान-संस्कार हैं` | The plain word «रचनाएँ» was left for *padhānasaṅkhārā*, against the term list and the same block's `प्रधान-संस्कारों से युक्त`. |
| ^2-205, ^2-206 and parallels (16×; find with `सम्यक कम्म`) | minor | `सम्यक कम्म` (*sammākammanta*) | `सम्यक कर्मान्त` | `summary.md` (notes for step 3) prescribes «सम्यक कर्मान्त». The pi-1 review found the same blanket-कम्म result. |
| ^2-195, ^2-238 (ch 4, ch 6) | minor | `यहाँ विलाप क्या है? … यह “विलाप” कहा जाता है` | `यहाँ परिदेव क्या है? … यह “परिदेव” कहा जाता है` (keep the synonym list's verbal forms) | D26 परिदेव, as in the truth list `शोक, परिदेव, दुःख …`; the defined head was not swapped. |
| ^2-U51, ^2-U52, ^2-U70 (ch 17) | minor | `अहंकार का लगाव / काँटा / आवेश` | `मान का …` | D20: *māna* = मान (*mānasaṅga*, *mānasalla*, *mānapariyuṭṭhāna*). |
| ^2-15.1, ^2-19.1, ^2-828.5 | minor | `जो पहचान न जन्मी हुई …` · `… वेदना से जुड़ी पहचान` · `स्वयं में रूप की पहचान न रखने वाला` | `जो संज्ञा …` · `… जुड़ी संज्ञा` · `रूप की संज्ञा न रखने वाला` | *saññā* = संज्ञा; plain leftovers. |
| ^2-799.3, ^2-808, ^2-828 (×2) | minor | `संज्ञा और अनुभूति के निरोध (की समापत्ति)` · ^2-799 `न दुःखद, न सुखद अनुभूति के साथ होने वाली संज्ञा` | `संज्ञा और अनुभव का निरोध` (*vedayita* = अनुभव, as pi-1) · `उपेक्षा के साथ होने वाली संज्ञा` (*upekkhāsahagatā*) | Plain अनुभूति left (4). |
| ^2-916 lines 4–5 (ch 17) | minor | `[(यहाँ अस्तित्व की तृष्णा क्या है?)]` · `[(यहाँ अनस्तित्व की तृष्णा क्या है?) (?)]` | `[(यहाँ भवतृष्णा क्या है?)]` · `[(यहाँ विभवतृष्णा क्या है?) (?)]` | The editorial brackets kept the old terms (D23). |
| ^2-953 (7×), ^2-166 | minor | `मेरा काय थक जाएगा / थक गया / थका हुआ है / दुर्बल है` · ^2-166 `टकराव वाले शरीर से छू …` | `मेरा शरीर …` · `टकराव वाले काय से …` | D15b: the physical body in narrative (the grounds of laziness) is शरीर. The sense faculty touching the tangible is काय, as ^2-160 has it. |
| ^2-767 (lines 16, 31, 32, 35), ^2-772, ^2-773, ^2-776, ^2-777, ^2-784 | minor | `चार/तीन स्तरों के विपाक मन में प्रज्ञा` (about 9) | `… विपाक चित्त में प्रज्ञा` | An implicit *citta* is चित्त (summary). The same lines have `कुशल चित्त में`, `अव्याकृत चित्त में`. |
| Footnotes ^2-514 `[^99]`, ^2-978 `[^160]` | minor | `[^99]` on the second `योगों` of ^2-514 · `[^160]` on `नौ हेतु` | On the first `योगों` (`योगों से सुरक्षा न चाहने वाले`) · on `कितने हेतु` | Not at the first occurrence in the chapter. Both are the same sense, so moving them is safe. |
| Brackets on a form not in the line: ^2-885 `आलम्बन (आरम्मण)` (*ārabbha*); ^2-33, ^2-751 `परामर्श (परामास)` (*parāmaṭṭha*); ^2-205, ^2-355, ^2-487 `अनुपश्यना (अनुपस्सना)` (*anupassī*); ^2-280, ^2-704, ^2-726 `ससंस्कारिक (ससङ्खारिक)` (*sasaṅkhārena*); ^2-175 `सम्यक (सम्मा) रूप से पचता है` (adverbial *sammā*) | minor | as listed | Move each bracket to the chapter's first line whose Pāli has the form, or drop it where none does. At ^2-885 render *ārabbha* as before (`रिश्तेदारों को लेकर`) | The pi-1 lesson (*micchāpatho*, *upādāya rūpaṃ*). ^2-885: the swap «लेकर → आलम्बन बनाकर» turned *ārabbha* into *ārammaṇa*; check the 23 `आलम्बन बनाकर` lines at ^2-779ff against the Pāli. |
| Loans and plain words left | minor | ^2-957 `लायक`; ^2-193, ^2-236 `मौत` (*maccu*); ^2-851 `“लोग मुझे सजग जानें”` (*satimā*); ^2-1023 `सभी इन्द्रिय-सुखों से भरपूर` (*sabbakāmasamiddhino*) | `योग्य`; `मृत्यु` (or `मरण`, keeping *maraṇa*'s word distinct); `स्मृतिमान`; `सभी कामों से समृद्ध` | Persian-Arabic loans the nukta sweep missed, and terms the swap missed. |

## 3. Checked and fine

**Sample: 272 blocks, all 19 files** (refs also in `review6/sample-refs.txt`). Reading covered the Pāli, the backup and
the current text (by word diff, then the full line where anything looked off). It includes the first lines of every
chapter, every footnote and bracket block, the pañhāpucchaka of chapters 1–15 and 18, and the blocks densest in the
gender-changed terms.

- `preamble.md` (3, all): ^T-1, ^0, ^2-0
- `1` (14): ^2-1, ^2-2, ^2-3, ^2-11, ^2-28, ^2-33, ^2-36, ^2-54, ^2-78, ^2-102, ^2-126, ^2-150, ^2-152, ^2-153
- `2` (12): ^2-154–^2-163, ^2-170, ^2-171
- `3` (14): ^2-172–^2-182, ^2-184, ^2-187, ^2-188
- `4` (12): ^2-189, ^2-194, ^2-195, ^2-198, ^2-201, ^2-203, ^2-204, ^2-205, ^2-206, ^2-210, ^2-217, ^2-218
- `5` (11, all): ^2-5-0, ^2-5-1-0, ^2-219, ^2-220, ^2-5-2-0, ^2-221, ^2-222, ^2-5-2-1-0, ^2-223, ^2-5-2-2-0, ^2-224
- `6` (16): ^2-225, ^2-226, ^2-228, ^2-233, ^2-243, ^2-244, ^2-245, ^2-249, ^2-257, ^2-280, ^2-290, ^2-293, ^2-300, ^2-306, ^2-313, ^2-330
- `7` (12): ^2-355, ^2-357, ^2-362, ^2-365, ^2-366, ^2-367, ^2-368, ^2-375, ^2-377, ^2-387, ^2-388, ^2-389
- `8` (12): ^2-390, ^2-392, ^2-396, ^2-397, ^2-402, ^2-407, ^2-409, ^2-413, ^2-418, ^2-428, ^2-429, ^2-430
- `9` (12): ^2-431, ^2-432, ^2-436, ^2-440, ^2-444, ^2-445, ^2-449, ^2-453, ^2-457, ^2-463, ^2-464, ^2-465
- `10` (12): ^2-466, ^2-467, ^2-469, ^2-470, ^2-472, ^2-473, ^2-474, ^2-476, ^2-478, ^2-483, ^2-484, ^2-485
- `11` (12): ^2-487, ^2-488, ^2-490, ^2-492, ^2-494, ^2-496, ^2-498, ^2-500, ^2-502, ^2-505, ^2-506, ^2-507
- `12` (16): ^2-508, ^2-510, ^2-514, ^2-523, ^2-538, ^2-552, ^2-557, ^2-561, ^2-583, ^2-595, ^2-596, ^2-628, ^2-636, ^2-639, ^2-640, ^2-641
- `13` (12): ^2-642, ^2-649, ^2-656, ^2-663, ^2-670, ^2-677, ^2-684, ^2-685, ^2-697, ^2-700, ^2-701, ^2-702
- `14` (12): ^2-703–^2-710, ^2-713, ^2-715, ^2-716, ^2-717
- `15` (16): ^2-718, ^2-719, ^2-720, ^2-724, ^2-726, ^2-727, ^2-731, ^2-732, ^2-733, ^2-735, ^2-740, ^2-741, ^2-743, ^2-746, ^2-749, ^2-750
- `16` (24): ^2-751, ^2-752, ^2-753, ^2-754, ^2-760–^2-765, ^2-767, ^2-773, ^2-784, ^2-786, ^2-793, ^2-796, ^2-798, ^2-801, ^2-802, ^2-814, ^2-815, ^2-816, ^2-819, ^2-828
- `17` (30): ^2-832, ^2-833, ^2-834, ^2-835, ^2-838, ^2-843, ^2-866, ^2-884, ^2-891, ^2-893, ^2-895, ^2-900, ^2-907, ^2-909, ^2-914, ^2-915, ^2-916, ^2-919, ^2-U9, ^2-929, ^2-U26, ^2-938, ^2-U36, ^2-U37, ^2-939, ^2-U51, ^2-951, ^2-953, ^2-957, ^2-971
- `18` (20): ^2-978, ^2-979, ^2-984, ^2-998, ^2-999, ^2-1000, ^2-1014, ^2-1020, ^2-1023, ^2-1029, ^2-1031, ^2-1035, ^2-1037–^2-1044

Whole-text scripted checks, besides the sample:

- **Structure.** 1,543 blocks, with the same IDs, the same order and the same line count per block as the backup and the
  Pāli.
- ***siyā*.** «कुछ स्थितियों में» occurs exactly where *siyā* does: 2,292 against 2,292, line by line. No «कभी» is left.
- **…पे०….** 1,569 against 1,569 Pāli *…pe…*, line by line; none is added.
- **Distinctions.** These were checked line by line against the Pāli, with no mismatch:
  - समाधि / समाहित, स्पर्श / स्प्रष्टव्य, चेतना, विज्ञान (the extra विज्ञान lines are the approved *kenaci viññeyya*);
  - हेतु (root) / कारण (cause: *hetumhi ñāṇaṃ*, *ṭhānaso hetuso*) / मूल (*kusalamūla*; जड़ for the tree roots);
  - *ekodibhāva* is not एकाग्रता. The only एकाग्रता without *ekaggatā* is ^2-828 (see §4).
  - चित्त / मन is right everywhere except ^2-365 and the «विपाक मन» row; the citta list at ^2-184 and ^2-249 is as pi-1.
- **Sense names (D15b).**
  - चक्षुविज्ञान … मनोविज्ञान, चक्षुरिन्द्रिय … कायेन्द्रिय, मन-इन्द्रिय, «चक्षु का आयतन / की धातु / का (के) स्पर्श» are used
    throughout. No आँख / कान / नाक / जीभ is left in a sense use.
  - The leftovers are body parts or idioms: नाक का मैल, कान का छेद, आँखों में धूल, बात पर कान न देना.
  - शरीर is used for the satipaṭṭhāna body, the body parts, the body door (शरीर का दुराचरण, शरीर का संस्कार) and the
    narrative. काया is used for the mental body (मानसिक काया). The exceptions are the two rows above.
- **Meaning fixes in `summary.md`.** All are in the text:
  - विज्ञान for *viññāṇa*; प्रतीत्य- (no «परस्पर-आश्रित» left);
  - *upādinna* «ग्रहण किया हुआ» (^2-4, ^2-173–^2-177);
  - पुंज; च्युति; मनुष्येतर; «विपाक उत्पन्न करने वाला»; «कुशल और अकुशल धम्मों के विपाक» (^2-206ff);
  - अनुचित गति; «समुत्पाद का खंड»; विभव / भवतृष्णा / विभवतृष्णा / कामतृष्णा; the four *paṭisambhidā*;
  - दुःखनिरोधगामिनी प्रतिपदा (f), «कष्टदायक प्रतिपदा और धीमी अभिज्ञा वाला»; व्यायाम (the verb stays प्रयास करना);
  - नामरूप, षडायतन, जरामरण, उपायास; स्मृतिमान, सम्प्रजान, समाहित;
  - धम्मविचय-सम्बोध्यंग; «मैत्री-चेतोविमुक्ति»; the *māna* family (except the ^2-U51 row).
  - The title: «विभङ्ग (विस्तृत विश्लेषण)» (^2-0) and «“विभङ्ग (विस्तृत विश्लेषण)” ग्रंथ समाप्त» (^2-1044).
  - *bodhipakkhikā* «जागृति के पक्ष के धम्म» (^2-508, ^2-522) matches the termbase entry and agrees.
  - ^2-469 *abhiññāya … saṃvattati* «अभिज्ञा …की ओर ले जाता है» is the noun sense.
- **Grammar.**
  - Adjacent agreement around every gender-changed term is clean apart from the rows in §2. That covers धम्म, संस्कार,
    विज्ञान, छन्द, सौमनस्य, चक्षु, नीवरण, उपादान, अनुशय, विमोक्ष (m) and चेतना, धातु, प्रीति, उपेक्षा, अभिज्ञा, प्रतिपदा,
    अनुपश्यना (f).
  - Examples checked: «कुशल धम्म कौन-से हैं», «धातुएँ … कही जाती हैं», «छन्द … कहा जाता है», «चार प्रतिपदाएँ»,
    «बोध्यंग कहे जाते हैं», «स्कन्ध कुछ स्थितियों में प्रीति वाले होते हैं».
  - The definition formula «यह “X” कहा/कही जाता/जाती है» was checked for all 228 head words; errors are only the rows
    listed. Chapters 1, 2, 4 (except ^2-203/204), 7 (except ^2-365/368), 8, 10, 11, 13 (except ^2-701/702), 14 and 17 read
    cleanly.
- **Footnotes.**
  - 162 markers, each with one definition in its own file and none unused. They are numbered in reading order, continuous
    across the book. Each note's text is the `footnotes-hi.tsv` text, except ch 6 `[^44]`: there the शीलव्रतोपादान note
    correctly uses the stand-alone wording, because no शीलव्रतपरामर्श note precedes it. In ch 17, «यहाँ भी» `[^159]` follows
    `[^158]`.
  - Every हेतु note is on a root-sense हेतु (*na hetu*, *pahātabbahetuka*, *nava hetū*). The cause-sense chapters (6, 15)
    have none. The उपादाय note sits on *upādāyarūpaṃ* with no bracket (the pi-1 lesson applied).
  - Each काम note is on a bare *kāma* (*kāmehi*, *kāmesu*), except ^2-508. The विभव notes are on *vibhava* / *vibhavataṇhā*,
    and प्रतिपदा, प्रतिसम्भिदा, मात्सर्य and अनुशय each sit at the first use in their chapter.
- **Brackets.** Each `brackets.tsv` form appears at most once per chapter, at the first body occurrence whose Pāli line has
  the form. Where the first occurrence is inside a compound (X-इन्द्रिय, X-सम्बोध्यंग, प्रधान-संस्कार, *diṭṭhibyasana* →
  «सम्यक दृष्टि की हानि»), the bracket goes to the next bare use, as in pi-1. The exceptions are the rows above.
- **Loans.** The text has no nukta letter left (the backup had 518, including ग़लत / ग़लतपन 351, ज़ोर 56, चीज़ 50, हज़ार 15). The
  replacements are literary (बल, वस्तु, सहस्र, मल, रक्त, मधु, तट, श्वेत, कोलाहल, प्रतिभान for *paṭibhāna*). There are no
  English loans.
- **No retranslation.** A word diff of all 1,543 blocks gives 26,881 changed segments, 2,715 distinct. Every one checked
  is a term, the agreement it forces, a meaning fix, a loan replacement, …पे०… or a bracket or footnote. Two further
  changes are justified:
  - ^2-843ff: «मान, अपने को कुछ मानना, अपने को कुछ मान बैठना», reworded so that *māna* = मान does not run into the verb.
  - The apparatus «परिघटनाओं की गणना 1121» became «धम्मसंगणी 1121», which corrects a calque.

## 4. For the human reviewers

1. **The ^2-793 / ^2-907 pair** (major row): choose between the aṭṭhakathā-and-pi-1 reading («व्यर्थ») and the
   summary's literal «नहीं». Then fix the summary's *Natthi* note and pi-1 to match.
2. **The agreement rework needs a second pass** over the pañhāpucchaka and the list passages of chapters 3, 5, 15, 16 and 18,
   by script plus reading. The `review6/subjF.py` and `mixed.py` hits are a good start. Several errors were introduced by
   the rework itself (^2-732, ^2-752/767/771, ^2-704ff, ^2-313), so check every automated "agreement fix" against its
   subject, not against the nearest noun.
3. **`जरामरण होते हैं`** (78×, ch 6): a dvandva can take the plural. But *jarāmaraṇaṃ* is singular and «जरामरण» is now one
   word, so «जरामरण होता है» is the better standard Hindi. Decide, and make the 4 «होती हैं» match.
4. **काम 'work' still in the text** (none of these is *kāma*), all in chapters that have the काम note:
   - ^2-253–^2-279 (ch 6): «मनोविज्ञान की धातु काम करती है» (*vattati*), 10×;
   - ^2-953 (ch 17): «मुझे काम करना होगा» (*kammaṃ kātabbaṃ*);
   - ^2-846, ^2-U14, ^2-U15, ^2-U19, ^2-U23: «लापरवाही से काम करना» (*asakkaccakiriyatā*).

   Consider कार्य or प्रवृत्त होना / वर्तती है (the `collisions-hi.tsv` item).
5. **`(a)yogakkhemakāmā`**: «कुशल-क्षेम (न) चाहने वाले» at ^2-199 (ch 4), but «योगों से सुरक्षा (न) चाहने वाले» at ^2-514
   (ch 12). Identical Pāli should read alike. The ch 12 form keeps योग's sense and its note.
6. ***manosañcetanā*** at ^2-226 is «मन से संचेतना», while `summary.md` says «मनःसंचेतना». *kāyasañcetanā* «शरीर से संचेतना»
   matches it. Confirm.
7. ***samādhikusala*** at ^2-828: «समाधि में एकाग्र होने में कुशल» brings एकाग्र into a line with no *ekaggatā*. Consider
   «समाधि में कुशल».
8. ***sayaṃ abhiññā sacchikatvā*** (^2-793, ^2-907ff) has «स्वयं अभिज्ञा (अभिञ्ञा) से …». Here *abhiññā* is the absolutive.
   The reading is defensible ("having directly known"), but the first-use bracket of ch 17 now sits on it.
9. **काम notes and *kāma* compounds.** By rule, the note skips compounds. So in ch 3, «काम की धातु» (*kāmadhātu*, sensual
   thought) has no note in the whole chapter. In ch 4, 11 and 14, the reader meets «कामों में मिथ्याचार» before the note.
   Decide whether these should carry it.
10. **^2-750** apparatus «तत्वों के विश्लेषण में पाठभेद नहीं» still names the Dhātuvibhaṅga by its old title. Consider
    «धातुओं के विश्लेषण में».
11. The pi-1 back-port questions (`decisions.md`, «Still open») are unchanged by this review.
