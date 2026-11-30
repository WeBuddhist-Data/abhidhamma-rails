# pi-1 standard terms: corrections log (2026-11-30)

What `correct-brief.md` asked: apply the 36 problems of `review-terms.md` and the audience profile
`AI_translation/audience_profile/tipitaka-practitioner.md`, which now governs the terminology. Where a review fix and the
profile conflict, the profile wins.

- **Nothing in use changed:** no translation text, no termbase in use, nothing in `3-TRANSFORMATIONS/`, `1-SOURCES/` or
  `4-SYSTEM/`. Nothing committed.
- **Nothing quoted from the copyrighted references;** they appear only as counts ("check").
- **Reproducible:** `terms.py` (term list), `profile_rules.py` (new: the corrections), `build_std.py` (both termbases and
  both footnote files), `make_term_list.py` (`term-list.md`, `brackets.tsv`), `translit.py` (new: Pāli in Chaṭṭha
  Saṅgāyana Devanāgarī), `check_std.py` (new: parse, agreement and leftover checks, `check-results.txt`).
- **The draft before the corrections** is in `backup-before-corrections/`.

## 1. The 36 review problems

"Applied" = the review's suggested fix; "applied differently (profile)" = the profile changed the fix; "dropped" = the
footnote was corrected, then dropped under the profile's footnote rule (§3); the corrected text stays in `terms.py`
and `term-list.md` for the record.

| # | Pāli | result | how |
|---|---|---|---|
| 1 | *phassa* footnote | applied, then dropped | text fixed («हाथ से छूना नहीं, बल्कि मन का विषय को छूना …»); readers know *phassa*, the bracket स्पर्श (फस्स) links it |
| 2 | *jhāna* footnote | applied, then dropped | text fixed (the factors, not «गहरी समाधि»); ध्यान for *jhāna* is known to these readers |
| 3 | *vīriya* footnote | applied, then dropped | text fixed («किसी काम में लगे रहने का प्रयास और शक्ति»); known term |
| 4 | *abhijjhā* / *anabhijjhā*, *byāpāda* / *abyāpāda* | applied, then dropped | the texts split into four; all dropped (known from the hindrances, brackets for all four) |
| 5 | *sakkāyadiṭṭhi* footnote | applied, then dropped | text has the four modes; dropped as a known term (the first fetter). The four modes stay in the text's own definition (^1-1007) and in both glosses (Marathi gloss fixed, #30) |
| 6 | *sīla* in *sīlena suddhi* | applied | Hindi sense back to नियम, Marathi «कर्मकांड → शील» now नियम; the शीलव्रतपरामर्श footnote begins «यहाँ “शील” का अर्थ सदाचार नहीं, बल्कि बाहरी नियम हैं» (kept) |
| 7 | *kusalatā*, *kosalla* (HI) | applied differently (profile) | कौशल, not दक्षता: the Hindi form of the Marathi कौशल्य, so one term list. Gender f→m; «कौशल कहा जाता है» now agrees |
| 8 | *kiriyāhetuka…* (MR) | applied | «हेतू नसलेले / नसलेला क्रिया …» in both entries |
| 9 | *ottappa* (D3) | applied | अपत्राप्य on the recount (ND 8 against 2; check 6 against 2); pairs with अनपत्राप्य. Hindi gender stays m; Marathi f→n |
| 10 | *passaddhi* (D15) | applied, decided by the profile | recount confirmed (प्रश्नब्धि / प्रश्नव्धि / प्रश्रव्धि ≈ 39 in the free books, 36 in the check texts; प्रशांति 0). The profile takes the established term: प्रश्रब्धि / MR प्रश्रब्धी, no footnote |
| 11 | *dhātu* gender | applied | Hindi f (recount: Rahul and the Hindi manuals f, only Narendra Dev's Kośa m); the 10 masculine entries fixed («… होने वाली … धातु», «विज्ञान की … धातु»). Marathi «… सह असलेला … धातू» in 9 entries |
| 12 | *vitakka* footnote | applied, then dropped | «आरंभिक विचार» removed; known term |
| 13 | *sati* footnote | applied, then dropped | «… यानी बात को मन में बनाए रखना और भूलने न देना»; known (सम्यक स्मृति) |
| 14 | *sampajañña* footnote | applied, then dropped | «स्पष्ट समझ, यानी प्रज्ञा»; known term, bracket सम्प्रजन्य (सम्पजञ्ञ) |
| 15 | *dhamma* footnote | applied, then dropped | «भौतिक या अभौतिक»; dropped because the Pāli form धम्म carries no "religion" sense |
| 16 | *lokuttara* footnote | applied, then dropped | now includes निर्वाण itself; known term |
| 17 | *dhātu* footnote | applied, then dropped | «अपना स्वभाव धारण करने वाला मूल तत्त्व»; known term |
| 18 | *āyatana* footnote, D13 | applied differently (profile) | class corrected to "misleading"; no footnote and no second footnote (known term); the formless spheres take their established compound names (विज्ञानानन्त्यायतन, आकिंचन्यायतन) instead of «अनंत विज्ञान का आयतन» |
| 19 | *paṭigha* footnote | applied, then dropped | «मन की चिढ़ या विरोध»; bracket प्रतिघ (पटिघ) |
| 20 | *kiriya* footnote | applied | «यहाँ “क्रिया” का अर्थ है वह चित्त जो …» (kept) |
| 21 | *sekkha* / *asekkha* footnote | applied | the paths-and-fruits wording (kept) |
| 22 | *puggala* | applied | व्यक्ति / व्यक्ती, no footnote; the rule that made पुद्गल is switched off in both languages |
| 23 | *jīvitindriya* | applied | जीवितेन्द्रिय in both languages |
| 24 | Hindi spelling | applied differently (profile) | conjuncts, not anusvāra: स्कन्ध, आलम्बन, इन्द्रिय (all 19 इंद्रिय, also इन्द्रिय-सुख), सम्प्रजन्य, सम्बोध्यंग; and the same in Marathi (§2) |
| 25 | title | applied differently (profile) | «धम्मसंगणी (धम्मों की गणना)» / «(धम्मांची गणना)»: धम्म, not धर्म. The title's own spelling is open (decisions D16) |
| 26 | *issā* (MR) | applied | मत्सर kept (established Marathi form); the ईर्ष्या rule is off |
| 27 | *lokiya* (MR) | applied | लौकिक with a Marathi-only footnote ("not reputation") |
| 28 | *saññā* footnote (MR) | applied, then dropped | «नाव किंवा खूण नव्हे»; known term |
| 29 | MR gender labels | applied | शील m→n; (सम्)बोध्यंग no change (n). No entry needed an agreement fix |
| 30 | *siyā*, *upādiṇṇa*, *bahiddhā*, *sakkāya(diṭṭhi)* (MR) | applied | «काही बाबतींत»; a second sense «ग्रहण केलेला» (^1-967–970, ^1-1050/1051); a third sense «बाहेर» (^1-967–970); the four-modes glosses. Also *kammassa katattā* «कम्म केल्यामुळे» from the same list |
| 31 | *viññāṇañca*, *rāgasaṃyojana* (MR) | applied differently (profile) / applied | viññāṇañca → विज्ञानानन्त्य (the D13 compound, so the member is no longer lost); «आसक्तीचे संयोजन» |
| 32 | *sīlabbatupādāna* | applied | own footnote (kept); neither compound hyphenated: शीलव्रतपरामर्श, शीलव्रतोपादान (the books write शीलव्रतोपादान 4 / check 9, never शीलव्रत-उपादान) |
| 33 | *cetaso* | applied | चित्त in both languages; *cetosamphassaja* keeps मन |
| 34 | *paccavekkhaṇā* | applied differently (profile) | प्रत्यवेक्षण करना / करणे (the established term: ND 11, Rahul 5, check 114; पुनरावलोकन 0), not पुनरावलोकन |
| 35 | *mahābhūta* footnote | not applied | the profile's readers know the Buddhist four elements; text kept in `terms.py` |
| 36 | *dhamma* footnote (MR) | applied, then dropped | «धार्मिक संप्रदाय नव्हे»; dropped with #15 |

**Also found and fixed** (not in the review): the Marathi *parāmāsasaṃyojana* and *parāmāso kāyagantho* still had the
plain «चिकटून राहण्या…» (now परामर्श…); the Marathi «कर्मामुळे निर्माण झालेल्या व …» before धम्म (6 entries, now
«झालेले»); the Marathi bhavadiṭṭhi / vibhavadiṭṭhi «भव … राहते / होते» (भव is m now: «राहतो», «होतो»; कायम → टिकून);
the Marathi mind-object *dhammaṃ* had become धर्म; the Marathi Kusalavipāka headings «कुशल कर्माच्या विपाक» (3, now
«कुशल विपाक»); the Hindi *bahiddhā* third sense had no proper ': rendering' (now parses).

## 2. Changes from the profile

**Term forms**
- ***dhamma*** = **धम्म** in every sense, both languages (Hindi 264 renderings, Marathi 258 by the form change; plus the
  mind-object, Teaching and title entries). Agreement: धम्म is m like the draft's धर्म, so the phenomena entries keep
  their agreement; the senses that were f (शिक्षा, MR शिकवण) were rewritten («इस धम्म», «धम्म के अनुसार», «या
  धम्माबाहेरील», «धम्माला धरून»). Mind-object: «धम्मों का आयतन», «धम्मों की धातु», «धम्म-आलम्बन वाला» (MR «धम्मांचे
  आयतन», «धम्मांचा धातू», «धम्मांना आलम्बन करणारा»). **No clash logged:** the Pāli uses the one word for all these
  senses, and the profile asks for one term per Pāli term. Not *dhamma* in sense, so unchanged: *diṭṭhadhamma* «इसी
  जीवन», *adhamma* «अनैतिक», *vipākadhamma* «विपाक उत्पन्न करने वाला».
- ***kamma*** = **कम्म** everywhere (33 renderings in each termbase), also «कम्म से उत्पन्न» (*upādiṇṇa*, kamma-born in sense though the
  Pāli word is not kamma), कम्म-विपाक, and in the kept footnotes.
- **निर्वाण** stays; no bracket (the profile's table gives none).
- **Sanskrit forms with the Pāli bracket:** `pali_bracket` column in `term-list.md`; `brackets.tsv` has 78 terms (59 from
  term-list rows, 19 standard words without a row or second terms of a row), Pāli in Chaṭṭha Saṅgāyana spelling (thina
  थिन, kiriyā किरिया, hiri हिरि). Marathi-only brackets where the Marathi word differs: आसक्ती (राग), मत्सर (इस्सा).
- **Re-decided by the profile ("the established term"):** D13 formless spheres (compounds); *passaddhi* प्रश्रब्धि;
  *paccavekkhaṇā* प्रत्यवेक्षण; *kusalatā* कौशल; *sammāsambuddha* सम्यक्सम्बुद्ध.
- **Spelling (both termbases):** nasal + stop as a conjunct: स्कन्ध, आलम्बन, इन्द्रिय (and -ेन्द्रिय, इन्द्रिय-सुख), सम्प्रजन्य,
  सम्बोध्यंग, ग्रन्थ / कायग्रन्थ (Marathi). ङ and ञ stay anusvāra in the Sanskrit forms (संस्कार, संज्ञा, बोध्यंग,
  आकिंचन्य), as Hindi writes them and as the profile's own संस्कार; the conjuncts ङ्ख, ञ्ञ appear only in the Pāli
  brackets. Renderings respelt: Hindi इंद्रिय 19, संप्रजन्य 4, संबोध्यंग 4; Marathi स्कंध 18, आलंबन 28, इंद्रिय 40, ग्रंथ 29, संप्रजन्य 4, संबोध्यंग 4. Standard Marathi orthography prefers the
  anusvāra; the brief asks for the profile's spelling in both, so a Marathi reviewer should know.

**Word stock** (loans replaced in changed entries)
- Hindi ग़लत → मिथ्या: *micchā* and its compounds (मिथ्या दृष्टि, मिथ्या संकल्प, मिथ्या समाधि, मिथ्या प्रयास, मिथ्या आजीविका,
  मिथ्या मार्ग), *diṭṭhigata* «मिथ्या दृष्टि», *micchatta* मिथ्यात्व (was ग़लतपन, «ग़लत दिशा»).
- Hindi सही → सम्यक (*sammā*), *sammatta* सम्यक्त्व (was «सही दिशा»); *sammāsambuddhassa* सम्यक्सम्बुद्ध.
- Hindi इरादा → संचेतना (*sañcetanā*), «चेतनायुक्त होना» (*cetayitatta*); the cetanā footnote now says संकल्प.
- Marathi, for one term list: चुकीचा → मिथ्या (*micchā* entries), योग्य → सम्यक, «चुकीचे मत» → «मिथ्या दृष्टी»
  (*diṭṭhigata*, *-vippayutta*), हेतुपूर्वक ठरवणे → संचेतना (हेतु is now *hetu*'s word), कायम → टिकून.
- Kept footnotes avoid loans (मकसद → उद्देश्य, बेचैनी → चंचलता, कंजूसी dropped from the मात्सर्य text, शर्म → लाज).
- **Left, for the user** (in entries the corrections do not otherwise touch, and no term of the list): Hindi सफ़ेद
  (*odāta*), आवाज़ (*ghosa*, *dhosa*), ज़ोर लगाना (*padahati*), बढ़िया चीज़ (*sādhu*), तरह («पूरी तरह»), मदहोशी (*mucchā*),
  बदल (*vipariṇata*), कंजूस / कंजूसी करना (*maccharino*, *maccharāyanā*); Marathi कंजूस, कंजुषी करणे, नुकसान (*anattha*),
  बदलणे. Tatsama options: श्वेत / अवदात, घोष, प्रधान करना, मूर्च्छा; none is a settled term, so nothing was changed.

**Honorifics** (checked): *bhagavato* भगवान, *bhikkhu* भिक्षु / भिक्षू, *arahato* अर्हत् / अर्हत are right; *tathāgata*
has no entry in pi-1. *sammāsambuddhassa* «पूर्ण रूप से जागृत बुद्ध» → सम्यक्सम्बुद्ध (both). The Marathi honorific
plural for the Buddha (भगवानांनी) is a text matter: step 3.

**…pe…**: …पे०… is a text matter; noted for step 3 in `summary.md`, nothing changed.

## 3. Footnotes

Rule (profile): keep a footnote only where these readers still need it: an everyday sense that would mislead them,
or a rare technical term. Every kept footnote is shortened to the meaning in pi-1 and carries the review's fixes.

- **Before:** Hindi 74, Marathi 73. **After:** Hindi 13, Marathi 15 (`footnotes-hi.tsv`, `footnotes-mr.tsv`).
- **Kept, both languages (13):** अव्याकृत (the Vedāntic "unmanifest"), क्रिया (Abhidhamma term; "action" misleads), हेतु
  (the root sense, not "motive"), ग्रन्थ ("book"), योग ("yoga practice"), परामर्श ("advice"), औद्धत्य ("insolence"),
  मात्सर्य ("envy"), शीलव्रतपरामर्श and शीलव्रतोपादान (शील read as "virtue"; one footnote each, #32), उपादाय रूप and
  विज्ञप्ति (technical terms of the analysis of matter), शैक्ष / अशैक्ष (rare; paths and fruits, #21).
- **Kept, Marathi only (2):** लौकिक ("reputation", #27), प्रत्यय (Marathi "experience").
- **Dropped (61 rows; in Hindi also प्रत्यय), and why:**
  - *Known to these readers* (the profile's own list, the suttas, chanting, the Hindi manuals): कुशल, अकुशल, चेतसिक,
    स्कन्ध, रूप, वेदना, संज्ञा, संस्कार, विज्ञान, चेतना, वितर्क, विचार, उपेक्षा, समाधि, स्मृति, वीर्य, इन्द्रिय, मोह, मुदिता,
    विपाक, कामावचर, रूपावचर, अरूपावचर, लोकोत्तर, ध्यान, कसिण, भव, संयोजन, ओघ, नीवरण, उपादान, मिद्ध, राग,
    सत्कायदृष्टि, आयतन, धातु, नाम, प्रतीत्यसमुत्पाद, सम्बोध्यंग.
  - *Known in the Pāli form; the first-use bracket links the Sanskrit form:* स्पर्श, स्प्रष्टव्य, प्रीति, मनस्कार, सम्प्रजन्य,
    लज्जा, अपत्राप्य, अनपत्राप्य, अभिध्या / अनभिध्या, व्यापाद / अव्यापाद, शमथ, आलम्बन, आस्रव, क्लेश, विचिकित्सा, कौकृत्य,
    स्त्यान, प्रतिघ, प्रतीत्यसमुत्पन्न, पृथग्जन; Hindi प्रत्यय (known from *paṭiccasamuppāda*).
  - *The Pāli form removes the misleading sense:* धम्म.
  - *No term change:* पुद्गल → व्यक्ति (#22).
  - *Not added:* महाभूत (#35); no second आयतन footnote (#18).
