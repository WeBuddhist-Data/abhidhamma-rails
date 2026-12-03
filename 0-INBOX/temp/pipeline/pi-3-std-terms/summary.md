# pi-3 standard-term termbases: summary of step 1 (draft, 2026-12-02, awaiting approval)

Step 1 of `0-INBOX/temp/pipeline/standard-terms-hi-mr-brief.md` for pi-3 (Dhātukathā), as `step1-brief.md` asks: built on the approved pi-1 and the re-approved pi-2 work, new terms by `AI_translation/audience_profile/tipitaka-practitioner.md`. **Nothing in use changed:** no translation text, no termbase in use, no track copy, nothing in `1-SOURCES/`, `4-SYSTEM/`, `../pi-1-std-terms/` or `../pi-2-std-terms/`. Nothing committed. Nothing quoted from the copyrighted references. (Written by the step-1 agent; the harness refused its write, so the main session saved the text.)

- **Corrected after `review-terms.md`** (3 major, 13 minor; `fix1-brief.md`): see "Step-1 review corrections applied (2026-12-02)" below. The figures in this summary are the corrected ones.
- **Term list:** 69 rows that occur in pi-3: **54 pi-1**, **10 pi-2** (carried as approved), **5 new** (D30 *saṅgaha*, D30 *sampayutta*, D31 title, D33 *maccu*, D34 *naya*); 62 bracket forms in `brackets.tsv`.
- **Footnotes:** Hindi **8**, Marathi **10**: the approved ones whose term occurs in pi-3 (अव्याकृत, हेतु, ग्रन्थ, योग, परामर्श, शैक्ष / अशैक्ष, काम; Marathi also लौकिक, प्रत्यय), same texts, plus **one new: संग्रह** (D30).
- **Changed entries against the plain:** Hindi **432 of 661**, Marathi **442 of 660** (step-1 draft: 421 / 427). Same keys, order and sense lists; no gloss edited. Carried senses: Hindi 100 approved pi-2 renderings + 68 pi-2-kept plain + 12 pi-1 + 12 pi-1-kept plain; Marathi 99 + 59 + 11 + 7 (`carried-*.tsv`).
- **Decisions:** `decisions.md` (D30 method terms, D31 title, D32 forms that do not fit, D33 *maccu*, D34 *naya*, the bāhiramātikā titles; the open pi-2 items with pi-3 counts and the review's view). Back-port: `pi1-pi2-backport-proposal.md` (a proposal).

## How the termbases are made (`build_std.py --write`, then `make_term_list.py`, `check_std.py`; reproducible)

Input: the plain pi-3 termbases, copied to `backup-*-plain/` (sha256 equal to the files in use, `backup-plain-SHA256SUMS`). Per sense:
1. **Carry-over**, the re-approved pi-2 first, then the approved pi-1 (same key case-insensitively, same plain rendering, similar gloss).
2. **Term rules:** `HR3` / `MR3` (the pi-3 plain wordings of pi-1 / pi-2 terms: ध्यान, प्रधान, प्रस्थान, समुत्पाद, शैक्ष, «क्लेशों का विषय बनने वाला», «के प्रत्यय से», भव, मूल सूची, मनस्कार, वोकार, प्रत्ययाकार, pi-1's mātikā titles; Marathi also उपादान, चेतसिक, वार्धक्य, जीवन, सम्यक्त्व / मिथ्यात्व, प्रतीत्य, अप्रमाण), then pi-2's `HR` / `MR`.
3. **Decisions** on every sense: pi-2's `DEC_HR` / `DEC_MR` (D26's pattern widened to *paridev-*, so *Paridevena* is caught) and pi-3's `DEC_HR3` / `DEC_MR3` (D30, D31, D34).
4. **Profile** (`profile_rules.py`): KEYRX, LOANS, GLOBAL as pi-2; pi-2's FIX / SYNC dropped (they live in the carried pi-2 termbase); **LESSONS**, the pi-2 lessons found after approval (Hindi शराब, दवा, हज़ार …; Marathi आवाज, सल्ला, नुकसान, जबाबदारी, दारू, डाग, जलदपणे, everyday काम → कार्य, *Pantesu*, हीनमान / अस्मिमान), on every sense: **none occurs in pi-3**; `PI3_FIX`, 18 exact edits.

## Gender changes (step-3 agreement rework)

Plain word → standard term, for the terms that occur in pi-3 (`term-list.md`):
- **Hindi f→m:** धम्म, संस्कार, विज्ञान, ग्रन्थ, ओघ, योग, नीवरण, उपादान, परामर्श, प्रतीत्यसमुत्पाद, समुदय, सौमनस्य, दौर्मनस्य, चक्षु (आँख), उपायास, समुत्पाद (उत्पत्ति); new: संग्रह / असंग्रह (from the infinitive «शामिल होना»).
- **Hindi m→f:** चेतना, प्रीति, उपेक्षा, अविद्या, धातु.
- **Marathi to m:** धम्म, संस्कार, ग्रन्थ, योग, परामर्श, प्रतीत्यसमुत्पाद, समुदय, भव, हेतू, धातू, उपायास, समुत्पाद; new: संग्रह / असंग्रह, विप्रयोग (from n).
- **Marathi to f:** चेतना, प्रीती, उपेक्षा, अविद्या.
- **Marathi to n:** विज्ञान, इन्द्रिय (and the X-इन्द्रिय), वीर्य, आलम्बन, नीवरण, नाम, स्मृतिप्रस्थान, प्रधान, चक्षू, श्रोत्र, सौमनस्य, दौर्मनस्य, नामरूप (D19, a Marathi reader to confirm).
- **Participles that become invariant (new, D30):** जुड़ा / जुड़ी / जुड़े → सम्प्रयुक्त, अलग → विप्रयुक्त; Marathi जोडलेला / -ली / -ले / -ल्या → सम्प्रयुक्त, वेगळा / -ळी / -ळे / -ळ्या → विप्रयुक्त, समाविष्ट → संगृहीत, बाहेर → असंगृहीत. Every agreement with these words in the text goes.

## Not a simple swap (step 3)

**Merged in the plain:**
- *viññāṇa* / *cetanā*: both plains have चेतना / इरादा for both (12 entries each): swap *viññāṇa* first.
- *citta* / *mano*: both मन; the dyad class «मन रूपी» becomes चित्त.
- *saṅgaha* / *sampayoga* (two methods): शामिल / जुड़ा in Hindi, समाविष्ट / जोडलेला in Marathi; never one word.
- *āyatana* / *dhātu*: इंद्रिय-क्षेत्र / तत्व; separate counts in every formula. धातु is f in Hindi, धातू m in Marathi.
- *upādāna* / *rāga* (Marathi): both आसक्ती in the pi-3 Marathi plain; *upādāna* now उपादान (6 entries, text आसक्ती 37).
- *khandha* (aggregate) / mass: only the aggregate occurs.

**Phrase-long:**
- **The counting formula** (most of the book): «X एक समूह, ग्यारह इंद्रिय-क्षेत्रों, ग्यारह तत्वों में शामिल» → «X एक स्कन्ध में, ग्यारह आयतनों में, ग्यारह धातुओं में संगृहीत»; «… बाहर» → «… असंगृहीत»; Marathi «X एका स्कन्धात, अकरा आयतनांत, अकरा धातूंत संगृहीत / असंगृहीत» (the locative, review #2) (शामिल 400, बाहर 786 / समाविष्ट 563, बाहेर 622 in the text, not all the method's).
- **The conjunction formula:** «X … से जुड़ा / अलग» → «… से सम्प्रयुक्त / विप्रयुक्त» (जुड़- 459, अलग 675; Marathi जोडलेल- 459, वेगळ- 675).
- **kehici** (meaning fix below): «आंशिक रूप से» / «अंशतः» 212 / 212 times, all positive: «एक आयतन और एक धातु में से किन्हीं से सम्प्रयुक्त / विप्रयुक्त» / «एका आयतनातील व एका धातूतील काहींशी सम्प्रयुक्त / काहींपासून विप्रयुक्त» (Marathi: two cases, -शी with सम्प्रयुक्त, -पासून with विप्रयुक्त). The entry is for the positive *kehici* only; *na kehici / na kāhici* (about 280) keep the plain «किसी भी … नहीं» / «कोणत्याही … नाही».
- the 18 dhātus, 12 āyatanas, 22 indriyas in the sense names of D15b (चक्षु का आयतन, चक्षु की धातु, चक्षुविज्ञान, चक्षुरिन्द्रिय …); the paṭiccasamuppāda chain «अविद्या के प्रत्यय से संस्कार», with नामरूप and **षडायतन (no termbase entry; text «छह इंद्रिय-क्षेत्र» 25 / «सहा इंद्रिय-क्षेत्र» 25)**; *jarā*, *maraṇa* stay बुढ़ापा / वार्धक्य, मृत्यु / मृत्यू (only apart in pi-3), and *maccu* is मृत्यु / मृत्यू too (D33); नामरूप, षडायतन singular in both languages («नामरूप होता है»);
- the dyad and triad titles of the Dhammasaṅgaṇī mātikā (bāhiramātikā): pi-1's forms (कुशल धम्म, «आस्रवों का विषय बनने वाला धम्म», «क्लेशों का विषय बनने वाला धम्म», शैक्ष / अशैक्ष, «प्रधानता वाला» …), carried or fixed to them;
- the lists the book counts through: स्मृतिप्रस्थान, सम्यक प्रधान, ऋद्धिपाद (the member *pādā* पाद), ध्यान, अप्रमाण, सम्बोध्यंग, मार्ग के अंग, the phassa-pentad (स्पर्श, वेदना, संज्ञा, चेतना, चित्त), as pi-2.

## Meaning errors in the plain pi-3 termbases (fixed in the std termbases, for step 3)

8 found:
1. ***kehici* «आंशिक रूप से» / «अंशतः» ('partly')**: the positive *kehici* is 'with / from some' (of the states in that one base and element): «…ekenāyatanena ekāya dhātuyā kehici sampayutt- / vippayutt-» (aṭṭhakathā ^3-62, ^3-87). Now «किन्हीं से» / «काहींशी / काहींपासून»; **text 212 / 212**, the largest. (The negated *na kehici*, e.g. ^3-13, is already right in the plain.)
2. ***viññāṇa* = चेतना** (both, 12 entries each), as in pi-1 and pi-2.
3. ***paṭicca* «परस्पर-आश्रित» / «परस्परावलंबी»** ('mutual'): प्रतीत्य (pi-1); text परस्पर 7 / 8.
4. ***saṃkilesika* «क्लेशों की ओर ले जाने वाला» / «क्लेशांकडे नेणारा»**: pi-1's meaning fix «क्लेशों का विषय बनने वाला» / «क्लेशांचा विषय होणारा» (4 / 3 entries; text 42).
5. **Marathi *upādāna* «आसक्ती»** (rāga's word): उपादान, «उपादानाचा विषय होणारा» (6 entries).
6. **Marathi *sammatta* / *micchatta* «योग्य दिशा» / «मिथ्या दिशा»** ('direction'): सम्यक्त्व / मिथ्यात्व (pi-1).
7. **Hindi *samuppāda* «उत्पत्ति»** (samudaya's plain word): समुत्पाद (pi-1).
8. **Hindi कर्म** in the plain (2 entries; text 48): कम्म (profile).

Fixed after the review: *ākāre* «शृंखला» / «साखळी» ('chain') → प्रत्ययाकार (*paccayākāra*, the mode of conditions, aṭṭhakathā ^3-34; review #11); *nayamukha* «दृष्टिकोण» / «दृष्टिकोन» ('viewpoint') → नयमुख (^3-3 *nayānaṃ mukhāni*; review #12, D34). Kept (the review agrees): *Samucchede* «विश्लेषण» (summary verse); *upapatti* «पुनर्जन्म» (as pi-2's «पुनर्जन्म रूपी भव»); *yuttā* (summary verse) सम्प्रयुक्त, as D30.

## Notes for step 3 (the text)

- **pi-1 / pi-2 consistency:** every carried sense has its approved form; where pi-1 and pi-2 differ, pi-2's (later) form stands (17 Hindi, 26 Marathi senses: D15b, D20 *iddhi*, D22). `check_std.py` finds no other deviation.
- **Brackets and footnotes:** first use per chapter (`brackets.tsv`, `footnotes-*.tsv`). The pi-2 lessons: हेतु only on the root sense (*sahetuka*, *hetū dhammā*), never on the cause sense; काम only on bare *kāma* (pi-3 has it mostly in *kāmabhava* / *kāmāvacara*, so the note will rarely be placed); the new संग्रह note on the first संग्रह or संगृहीत of each chapter; no bracket where the line's Pāli lacks the word.
- **Agreement at a distance** will matter most here. The Dhātukathā is tables and counting formulas: the subject (a धम्म, a धातु, a list of स्कन्ध …) stands at the head of a long question and answer, and its participle comes many words later («… कितने स्कन्धों से … संगृहीत हैं?»). With D30 the participles become invariant (संगृहीत, सम्प्रयुक्त …), which removes most of it; the rest is the gender of धम्म (m), धातु (Hindi f, Marathi m), the plural of the lists, and the auxiliary (है / हैं, आहे / आहेत) after a long subject.
- **The questions and answers** repeat thousands of times: identical Pāli sentences get identical translations (profile); a counted, Pāli-anchored swap (step 2) should do the bulk, then a reading pass.
- **Honorifics:** भगवान, तथागत, सम्यक्सम्बुद्ध (*sambuddha* member now सम्बुद्ध). **…pe…** becomes «…पे०…».
- **Title:** «धातुकथा (धातुओं पर चर्चा)» / «धातुकथा (धातूंवरील चर्चा)» where the Pāli title is given (D31).

## Step-1 review corrections applied (2026-12-02)

`review-terms.md` (3 major, 13 minor), applied as `fix1-brief.md` directs, as Pāli-anchored, count-checked rules in
`build_std.py` (HR3 / MR3, DEC_HR3 / DEC_MR3) and `profile_rules.py` (PI3_FIX); no hand edits. Changed entries now Hindi
432, Marathi 442 (were 421 / 427).

| # | what changed | count (HI / MR entries) |
|---|---|---|
| 1 (major) | Marathi *kehici* «काहींशी / काहींपासून» (-शी with सम्प्रयुक्त, -पासून with विप्रयुक्त; was «काहींनी»); step-3 note above | 0 / 1 (text 212) |
| 2 (major) | the counting formula in the locative «… में संगृहीत» / «…त संगृहीत» in D30, the term-list note and this summary; *khandhasaṅgahena* «स्कन्धों के संग्रह से» stays | docs (no entry renders the formula) |
| 3 (major) | `brackets.tsv` / term-list row: «सम्प्रयुक्त (सम्पयुत्त)» (was «सम्प्रयोग (सम्पयुत्त)»); सम्प्रयोग keeps «सम्प्रयोग (सम्पयोग)» | 1 bracket row |
| 4 | Hindi *kehici* «किन्हीं से» kept, formula «एक आयतन और एक धातु में से किन्हीं से …»; the summary example corrected (^3-13 is negated); the entry is for the positive *kehici* only | docs |
| 5 | *paccayā āyatanena* «… षडायतन» (was «… आयतन») | 1 / 1 |
| 6 | *manasi* मनस्कार (was मनोयोग) | 1 / 1 |
| 7 | *vokāra* «वोकार» in both (was घटक / समूह) | 1 / 1 |
| 8 | Marathi *nāsaññā* pi-1's «संज्ञेचा अभाव» | 0 / 1 |
| 9 | bāhiramātikā titles as pi-1 approved them: HI *duka* / *tika* «दो-दो / तीन-तीन के वर्गीकरण», *uppanna* «उत्पन्न», *ārammaṇā* «आलम्बन वाला»; MR «दुहेरी गट», «तिहेरी गट», «चार», *samuṭṭhāna* «उद्भवलेला», *sahagata* «सह असलेला» | 10 / 15 |
| 10 | *maccu* मृत्यु / मृत्यू (the pi-3 rule to मरण dropped); **D33**, diverges from pi-2's मरण, back-port recommended | 1 / 1 |
| 11 | *ākāre* प्रत्ययाकार (was शृंखला / साखळी) | 1 / 1 |
| 12 | *nayamukha* «नयमुख»; **D34** नय for *naya* in both (नय ND 66, check 185; विधि ND 29, check 24; पद्धत everyday) | 3 / 3 |
| 13 | Marathi संग्रह note «… कोणत्या गणनेत येत नाही (असंगृहीत)»; the duplicate «kept:» removed | 1 footnote |
| 14 | `decided-backport-*.tsv` filled by Pāli key (D30, D33, D34; other-sense keys marked); `pi1-pi2-backport-proposal.md` | 20 / 19 rows |
| 15 | Marathi *saṅgahaṃ gatā* «संगृहीत» (invariant, as the Hindi) | 0 / 1 |
| 16 | the anusvāra exception संग्रह / संगृहीत named in the term-list header and under D19 | docs |
| open | singular नामरूप / षडायतन / जरामरण in Hindi too (the pi-3 Hindi entries carry no verb: nothing to change; step-3 rule); अप्रमाण m; *Uddeso* रूपरेखा / रूपरेषा kept (Marathi back-port to pi-1 proposed); the pi-1 back-port approved in the recommendation | decisions.md |

`check_std.py` also checks each item now (review leftovers: 0). `build_std.py --write` run twice: all outputs identical.

## Checks (`check-results.txt`)

Parse 0 errors (661 / 660 lines; build_std, the Hindi adherence parser and `adherence_loose.py` readings); agreement scan 420 / 355 term occurrences, 0 flagged; removed forms (धर्म, कर्म, ग़लत, anusvāra spellings, nuqta and pi-2 lesson loans) none; plain words of the term list left 0; pi-2 forms 178 / 172 senses as approved, pi-1 forms 138 / 132 (plus 17 / 26 with pi-2's later form), **0 not as approved**; review, pi-3 and fix1 leftovers 0; collisions 0; term list: no word the standard of two rows.

## Termbase sync applied (2026-12-03)

Following `termbase-sync-brief.md` (the user approved the proposals of `hi/report.md` and `mr/report.md`). Before any change,
`build_std.py --write` reproduced the six approved files byte for byte; they and the scripts are kept in
`backup-before-termbase-sync/` (SHA256SUMS). The change is a counted final stage in `profile_rules.py`: `PI3_SYNC` (exact
edits of the finished entry line, each asserted to apply once; `build_std.py` asserts every key exists) and `SYNC_ADD` (new
entries after the last one, each key asserted new, case-insensitive). `check_std.py` now expects the added entries and
checks for duplicate keys.

| Proposal | Hindi | Marathi |
|---|---|---|
| *āyatanehi N* → D30 locative (the N always counts the elements: HI «… आयतनों में, N धातुओं में», MR «… आयतनांत, N धातूंत»; gloss corrected) | 8 | 8 |
| *bodhi*, *aṅgā*, *aṅgehi* → बोध्यंग | 3 | 3 |
| *uppannā* family → «उत्पन्न हो चुके (धम्म)» | 4 | 0 (already «उत्पन्न झालेला», the text's form) |
| *Cittā* / *cittehi* «चित्त रूपी»; *no cittā* added | 2 + 1 added | – |
| *dhammasaṅgaṇī* «धम्मसंगणी (…)» | 1 | 1 |
| *nāsaññā* «न संज्ञा से रहित» | 1 | – |
| *kehici*: two senses, «काहींशी» / «काहींपासून» | – | 1 |
| *cittasaṃsaṭṭhasamuṭṭhānānuparivattino* / *-vattīhi*: pi-1's form | – | 2 |
| paired keys «X … Y» (the forms the texts use) | 10 | 10 |
| added: *sappaccayā*, *neva dassanena na bhāvanāya pahātabbahetukā*, *anidassanasappaṭighā* | 3 | – |
| added: pi-2 bhava forms, *vipākā dhammā*, *maggahetuka* | 8 | – |
| added: *rūpāvacarā*, *arūpāvacarā* (*kāmāvacarā* was there) | 2 | 2 |
| added: negated titles (*na hetū ahetukā*, *no cittasahabhuno*, *na pītisahagatā*, *na upekkhāsahagatā*, three *pahātabbahetukā* titles) | – | 7 |
| no change needed: *upādā* «उपादाय» (present), *mātikā* (kept), MR *dhātukathā* (present as *Dhātukathā*) | | |

Totals: Hindi 29 edits + 14 new entries (675 entries), Marathi 25 edits + 9 new entries (669). `footnotes-*.tsv`,
`brackets.tsv` and `term-list.md` are unchanged (same sha256). `check_std.py`: all clean (review #9 no longer lists
*uppanna*, which H3 now sets). Two runs of `build_std.py --write` give identical hashes:

    9dd425ec4513eb73aad8ea39994a1cd5d3f481162d0e9b7ff928720d14bb82a0  pi-3-pali-hindi-termbase-std.md
    093520dd0403aa879f2973758295ad558d27abb1367d50b646ef32000523730b  pi-3-pali-marathi-termbase-std.md

Adherence (`adherence_loose.py`, the texts' `chk-fn` copies): Hindi 262 → 42 misses, Marathi 358 → 45
(`adherence-after-sync-{hi,mr}.txt`). What remains, all with the texts right:
- *arūpa*, *avacarā* / *avacarehi* (HI 23, MR 22): the keyword list splits *(a)rūpāvacarā* into *arūpa* + *avacarā*; the
  texts have रूपावचर / अरूपावचर, the entries «अभौतिक लोक» / «लोक से संबंधित». Not among the proposals; a possible next sync item.
- *duka* / *tika* (7 each): the *Dukamūlakaṃ* notes read «(दो-दो लेकर।)» / «(दोन-दोन घेऊन.)», not the title form.
- *indriya* (8 each): sandhi compounds (चक्षुरिन्द्रिय, जीवितेन्द्रिय) the loose matcher cannot see.
- negations the keyword list folds into the positive key: HI *anuppannā* «उत्पन्न न हुए» (3, new with H3), *anārammaṇā* (1);
  MR *na …sahagatā*, *no cittasahabhuno*, *na … pahātabbahetukā* / *na hetuahetukehi* (8; the new title entries are under
  the full title keys, which the keyword list does not use).
