# pi-3 (Dhātukathā) standard-term draft, Hindi and Marathi: review (2026-12-02)

Fresh review of the step-1 draft in `0-INBOX/temp/pipeline/pi-3-std-terms/`, as `review-brief.md` asks. Report only; no
draft file changed. Evidence: `1-SOURCES/Text/pi-3.md`, `1-SOURCES/Commentaries/pi-dhatukatha-atthakatha.md`, the free
books (counts), the plain pi-3 chapter texts (counts), the approved pi-1 / pi-2 termbases. Nothing quoted from the
copyrighted references. "HI n" / "MR n" = line n of `pi-3-pali-{hindi,marathi}-termbase-std.md`.

## 1. Verdict

**Ready after corrections.** The carry-over from pi-1 / pi-2 is clean (sense names, D20/D22/D26, footnotes, brackets,
genders), the agreement and leftover scans hold up, and the new terms संग्रह / असंग्रह / संगृहीत / असंगृहीत and
सम्प्रयोग / विप्रयोग / सम्प्रयुक्त / विप्रयुक्त are the right established words. Three things must be fixed before
approval: the Marathi *kehici* rendering is in the wrong case everywhere it is used; the drafted counting formula
«… से संगृहीत» / «…ने संगृहीत» is unattested and unidiomatic (the books and the plain use the locative); and the bracket
row for *sampayutta* pairs the wrong word. The rest are minor.

## 2. Problems

| # | Pāli | where | what | severity | current | suggested | reason |
|---|---|---|---|---|---|---|---|
| 1 | *kehici* | MR 574; summary.md meaning fix 1 | Wrong case for every use. All the positive uses (the 212 «अंशतः» / «आंशिक» lines) are «…ekenāyatanena ekāya dhātuyā **kehici** sampayutt- / vippayutt-». Marathi takes -शी with सम्प्रयुक्त and -पासून with विप्रयुक्त (the plain has «…शी अंशतः जोडलेल्या», «…पासून अंशतः वेगळ्या»). «काहींनी» is the instrumental 'by some', which fits neither. | major | काहींनी | «काहींशी» (with सम्प्रयुक्त), «काहींपासून» (with विप्रयुक्त); as a formula «एका आयतनातील व एका धातूतील काहींशी सम्प्रयुक्त / काहींपासून विप्रयुक्त» | aṭṭhakathā ^3-62 «Kehici sampayuttoti vedanākkhandho saññāsaṅkhārehi», ^3-87 «ekasmiṃ dhammāyatane dhammadhātuyā ca, kehici …»: 'with some (of the states in that one base and element)' |
| 2 | *saṅgahita / asaṅgahita* + instrumental (the counting formula) | decisions.md D30; summary.md "Phrase-long"; term-list row 65 | The draft's formula «एक स्कन्ध से, ग्यारह आयतनों से, ग्यारह धातुओं से संगृहीत» / «एका स्कन्धाने … धातूंनी संगृहीत» is unattested. With «से» or «-ने» the participle reads 'collected from / by'. The formula covers most of the book. | major | «… से संगृहीत / असंगृहीत»; «…ने / …नी संगृहीत» | «… एक स्कन्ध में, ग्यारह आयतनों में, ग्यारह धातुओं में संगृहीत / असंगृहीत»; MR «एका स्कन्धात, अकरा आयतनांत, अकरा धातूंत संगृहीत / असंगृहीत». *khandhasaṅgahena* «स्कन्धों के संग्रह से» stays | ND «में संगृहीत» 44, «से संगृहीत» 0; plain text «में शामिल» 307 against «से शामिल» 57, MR «यांत समाविष्ट» 302; aṭṭhakathā ^3-8 «gaṇanaṃ gacchati» (goes into the count); pi-2's own *atītaṃsena saṅgahitaṃ* is «अतीत के अंतर्गत» |
| 3 | *sampayutta* | brackets.tsv row 41; term-list row 66 pali_bracket | The row pairs the noun सम्प्रयोग with the participle's Pāli: «सम्प्रयोग (सम्पयुत्त)». सम्प्रयोग already has its own correct row (62, «सम्प्रयोग (सम्पयोग)»). This leaves सम्प्रयुक्त, the most frequent new word (Pāli 452), with no bracket row at all. | major | term सम्प्रयोग, «सम्प्रयोग (सम्पयुत्त)» | term सम्प्रयुक्त, «सम्प्रयुक्त (सम्पयुत्त)» | profile "Term forms"; step 3 places brackets by term |
| 4 | *kehici* (Hindi) and *na kehici / na kāhici* | HI 575; summary.md meaning fix 1 | «किन्हीं से» is right: 'with some', not 'partly'. In the formula, though, it stands next to another «से»: «एक आयतन और एक धातु से किन्हीं से …». Separately, the summary's example (^3-13, «na kehici … asaṅgahitā») is a negated line, and the plain already renders those correctly («किसी भी … नहीं» / «कोणत्याही … नाही»). Only the positive *kehici* (212) had «आंशिक». *kāhici* has no entry. | minor | «किन्हीं से» | formula «एक आयतन और एक धातु में से किन्हीं से सम्प्रयुक्त / विप्रयुक्त»; step-3 note: the entry applies only to the positive *kehici*; *na kehici / na kāhici* keep «किसी भी … नहीं» / «कोणत्याही … नाही» | aṭṭhakathā ^3-87; Pāli: about 280 negated against 212 positive |
| 5 | *saḷāyatana* (in *nāmarūpapaccayā saḷāyatanena*) | HI 497, MR 496 *paccayā āyatanena* | The entry's sense is the sixfold base, but its rendering is bare आयतन. This collides with *āyatana*, against D26. | minor | «के प्रत्यय से … आयतन» / «च्या प्रत्ययाने … आयतन» | «के प्रत्यय से … षडायतन» / «च्या प्रत्ययाने … षडायतन» | D26 (pi-2); Pāli has saḷāyatan- 17 times and no termbase key |
| 6 | *manasi* (= *manasikāra*, summary verse) | HI 588, MR 587 | The plain paraphrase is left in place. The same term is मनस्कार everywhere else. | minor | मनोयोग | मनस्कार | term-list row 26 |
| 7 | *vokāra* (*ekavokāra*, *catuvokāra*, *pañcavokāra*) | HI 225, MR 225 | Hindi and Marathi differ, against the one-term-list rule. The Marathi word is the old plain word for *khandha*, so it brings समूह back. | minor | HI घटक, MR समूह | one form in both, «वोकार» (ND 5, Ketkar 7, Kosambi 1; «पञ्चवोकार भव») or घटक | profile "One term list"; *khandha* / mass kept apart |
| 8 | *nāsaññā* (*nevasaññānāsaññā*) | MR 230 | Differs from pi-1 Marathi and from the Hindi. | minor | संज्ञेचा अभाव नसलेला | pi-1's «संज्ञेचा अभाव» in the frame «न संज्ञा, न संज्ञेचा अभाव», as HI «न संज्ञा का अभाव» | carried pi-1 form; check_std misses it because the plain wording differs |
| 9 | the bāhiramātikā titles (pi-1's dyads / triads) | HI 303/304 *uppannā*, HI/MR 291, 511 *ārammaṇā*, MR 352/353 *samuṭṭhānā*, MR 266/268 *sahagatā*, HI/MR 112/118/120 *duka / tika / catukka* | The Pāli titles are identical to pi-1's, but the renderings differ from pi-1's approved ones. *ārammaṇā* is a bahuvrīhi and loses its «वाला». | minor | «उत्पन्न हो चुका»; «आलम्बन»; «उद्भवणारा»; «सह असणारा»; «दो-दो» | pi-1: «उत्पन्न»; «आलम्बन वाला» / MR as pi-1; «उद्भवलेला»; «सह असलेला»; «दो-दो के वर्गीकरण» / «दुहेरी गट» (or note them as decided pi-3 forms) | profile: identical Pāli, identical translation; `pi-1-differences-*.tsv` lists them but no reason fits |
| 10 | *maccu*, *maraṇa*, *mataṃ* | HI/MR 552/551 *maccu*, 233, 431 *maraṇa*, HI 598 *mataṃ* | The two words are crossed: *maccu* is मरण, *maraṇa* is मृत्यु. The summary verses then use two words for the same link (*jarāmaccu* «… मरण», *jātijarāmataṃ* «… मृत्यु»). This is carried from pi-2 and D26, so it is the user's call. | minor | मरण / मृत्यु | *maccu* मृत्यु (MR मृत्यू), so the death link has one word in pi-3; or D26 reopened for मरण | collision *jarā / maraṇa* (brief §3) |
| 11 | *ākāre* (*paccayākāra*) | HI 473, MR 472 (listed only) | 'Chain' is not the sense. *paccayākāra* is the mode of conditions (= paṭiccasamuppāda, aṭṭhakathā ^3-34 «Padāni paccayākāre»). | minor | शृंखला / साखळी | प्रत्ययाकार (ND 2, Ketkar 1), or «आकार» | meaning |
| 12 | *nayamukha*, *naya* | HI/MR 14, 17, 52 (listed only) | 'Viewpoint' does not match the sense: aṭṭhakathā ^3-3 «nayānaṃ mukhāni», the openings of the methods. The word for *naya* also differs between the languages (विधि / पद्धत). | minor | दृष्टिकोण / दृष्टिकोन; विधि / पद्धत | «नयमुख» / «नयांचे मुख» (or «विधियों के मुख» / «पद्धतींची मुखे»); one word for *naya* in both | meaning; one term list |
| 13 | *saṅgaha* footnote | footnotes-hi/mr.tsv; term-list row 65 | The footnote is needed and accurate (^3-8 «gaṇanasaṅgaho … ayamidha adhippeto»; «Gaṇanūpagamattañhi saṅgahaṭṭho»), and it says the same in both languages. Two flaws: the Marathi «कोणत्याच्या गणनेत» is clumsy, and the row's column reads «kept: kept:». It is also the longest footnote. | minor | as drafted | MR «… गणनेत येतो (संगृहीत) आणि कोणत्या गणनेत येत नाही (असंगृहीत)»; drop the duplicate «kept:» | style |
| 14 | D30 back-port record | decided-backport-hi/mr.tsv (empty); check-results 5–6 | D30 changes keys that pi-1 / pi-2 approved: *sampayuttā / -o / -ṃ*, *vippayutta*, *vippayuttā dhammā* (जुड़ा / अलग), pi-1 *saṅgaho* वर्गीकरण (another sense, rightly kept). The check matches by gloss, so it reports "0 changed by a decision". | minor | 0 rows | list them in decided-backport-*.tsv, the input for the D30 back-port (HI: 24 pi-2 / 50 pi-1 same-key differences, MR: 35 / 67, mostly D15b and D30) | traceability |
| 15 | *saṅgahaṃ gatā* | MR 608 | Agreement: the subject is *padāni* (n. pl.), but the entry is masculine singular. Hindi has the invariant संगृहीत. | minor | संगृहीत झालेला | «संगृहीत» (invariant, as Hindi), or «संगृहीत झाली» | agreement |
| 16 | spelling of संग्रह family | term-list header ("conjuncts for nasal + stop … सम्प्रयुक्त") | The stated rule would give सङ्ग्रह / सङ्गृहीत, but the draft rightly keeps the anusvāra (as in सम्बोध्यंग, अष्टांगिक). | minor | rule stated without exception | keep संग्रह / संगृहीत (ND संग्रह 72, सङ्ग्रह 0) and name the exception in the term list (and under D19 for Marathi) | consistency of the stated rule |

Count: **3 major, 13 minor.**

## 3. Collisions

- *kehici* rendering against the *na kehici* formula: one Pāli key covers two constructions. Only the positive one may get «किन्हीं से» / «काहींशी»/«काहींपासून» (#1, #4).
- *saḷāyatana* / *āyatana*: HI 497, MR 496 render the sixfold base as आयतन (#5).
- *maraṇa* / *maccu* (/ *mataṃ*): crossed मृत्यु / मरण (#10). *jarā* is बुढ़ापा in Hindi and वार्धक्य in Marathi; that is the settled D26, but it is one of the few Hindi/Marathi splits in the list.
- *vokāra* / *khandha* (Marathi): समूह, the old *khandha* word (#7).
- *manasi* / *manasikāra*: मनोयोग / मनस्कार (#6).
- *sampayoga* / *sampayutta* in brackets.tsv: one bracket row for both (#3).
- Checked and kept apart: *saṅgaha* / *sampayoga* (संग्रह, सम्प्रयोग; never one word); *āyatana* / *dhātu* (आयतन m; धातु HI f, MR धातू m, the D15b forms «चक्षु की धातु» / «चक्षूचा धातू»); *viññāṇa* / *cetanā* (no चेतना left for *viññāṇa*); *citta* / *mano*; *hetu* / *mūla* / *paccaya* (हेतु, प्रत्यय; no मूल left for *hetu*); *upādāna* / *rāga* (Marathi उपादान); *appamaññā* / *appamāṇa* (अप्रमाण / अपरिमित, MR अमर्याद); pi-2 *vippayogo* वियोग and *saṅgaha* सारांश are other senses, rightly not changed.

## 4. Decisions

- **D30 (a) संग्रह / असंग्रह / संगृहीत / असंगृहीत; सम्प्रयोग / विप्रयोग / सम्प्रयुक्त / विप्रयुक्त:** agree. These are the manuals' words, all attested (ND संप्रयुक्त / सम्प्रयुक्त 194, विप्रयुक्त 64, «में संगृहीत» 44), and the participles are invariant. But build the formula with the locative «में / -त संगृहीत», not «से / -ने» (#2). Fix the Marathi *kehici* case (#1). Back-port to pi-1 / pi-2 at their next pass: the mātikā titles «वेदना से सम्प्रयुक्त» are shared Pāli, and pi-2 *saṅgahitaṃ* «वर्गीकृत» becomes «… में संगृहीत».
- **संग्रह footnote:** agree. The sense is rare and technical, the everyday 'collection' misleads, and these readers know संग्रह as 'compendium'. Trim the Marathi (#13). No footnote for सम्प्रयुक्त: agree.
- **D31 title «धातुकथा (धातुओं पर चर्चा)» / «धातुकथा (धातूंवरील चर्चा)»:** agree. It follows the D16 pattern and needs no bracket.
- **D32 *Natthi* «किसी से नहीं» / «कशाशीही नाही»:** agree. All 44 uses answer "conjoined with how many?", so pi-2's «व्यर्थ» (the wrong-view sense) does not apply.
- **D32 *Uddeso* रूपरेखा / रूपरेषा:** agree, keep. The aṭṭhakathā ^3-1 has «mātikā uddeso», and उद्देश would read as 'purpose'. Back-port the Marathi to pi-1, which has «संक्षिप्त निवेदन».
- **D32 *saḷāyatana* → षडायतन in step 3:** agree. Also fix HI 497 / MR 496 now (#5).
- **D19 Marathi conjuncts and neuters:** agree, keep pending a Marathi reader. Add the संग्रह exception (#16).
- **नामरूप / षडायतन / जरामरण singular:** agree, singular in Hindi too. The Pāli is singular (*nāmarūpaṃ*, *saḷāyatanaṃ*), and Marathi pi-2 already is.
- **अप्रमाण m:** agree. It is the Sanskrit neuter noun, which becomes m in Hindi; Marathi pi-2 text treats it as m.
- ***ārabbha*, पटिसम्भिदा:** agree, not in pi-3 (Pāli 0).
- **No मनोविज्ञान footnote:** agree, as pi-2. The readers know it from the manuals, and in pi-3 it appears only in the dhātu / āyatana lists.
- **pi-1 back-port:** agree, approve it. Otherwise pi-3 differs from pi-1 in 17 Hindi / 26 Marathi senses (D15b, D20, D22), and once D30 is in, more on top of those.
- **Missing decision:** *maccu* / *maraṇa* (#10), and whether the bāhiramātikā titles follow pi-1 exactly (#9).

## 5. Checked and fine

- All 661 / 660 entries read against the plain backups. Same keys, order and sense lists; glosses unchanged.
- An independent scan of the std renderings found no agreement slips (feminine or masculine modifiers on terms whose gender changed, in either language).
- No धर्म or कर्म (only कर्मान्त), no Urdu-Persian or English loans, and no plain term words left, apart from #6 and #7.
- All carried pi-1 / pi-2 forms are as approved, with pi-2's later forms winning. The `pi-1-` / `pi-2-differences` rows are justified by a different pi-3 context (sense names, *paccayā*, *dukkha* with two senses, *Natthi*, *upapatti* in *upapattibhava*), except #8 and #9.
- The 8 meaning fixes in summary.md: right in substance. On *kehici*, 'partly' was wrong; with some was right, see #1 and #4. *paṭicca* प्रतीत्य, *saṃkilesika*, Marathi *upādāna*, *sammatta* / *micchatta*, *samuppāda*, कम्म are all correct.
- Listed-only items: *upapatti* पुनर्जन्म matches pi-2's «पुनर्जन्म रूपी भव», keep. *Samucchede* «विश्लेषण» is acceptable. *yuttā* सम्प्रयुक्त is right.
- Footnotes: Hindi 8, Marathi 10, with the approved texts. हेतु only on the root sense, काम only on bare *kāma*.
- Brackets: all rows checked against the Chaṭṭha Saṅgāyana forms, except #3.
- Genders of the new terms (संग्रह, सम्प्रयोग, विप्रयोग m; participles invariant) and the summary's Pāli counts (saḷāyatan- 17, nāmarūp- 11) verified.
