# Marathi pi-3 (Dhātukathā), standard terms, steps 2–5: report (2026-12-03)

The main session saved this from the agent's reply, because the harness refused the agent's write. Progress notes are in `mr/notes.md`. Nothing was committed, uploaded or sent to an API, and no other agent was started. The approved files, `1-SOURCES/`, `4-SYSTEM/`, `3-TRANSFORMATIONS/`, the Hindi files, `pi-1-std-terms/` and `pi-2-std-terms/` are unchanged.

## What changed

- `AI_translation/marathi/pi-3-marathi-plain-rails_split_chapters/` (16 files), built from `backup-mr-text/` by `mr/finish.py --write`.
- `AI_translation/marathi/pi-3-pali-marathi-termbase-plain.md` is now the approved std termbase, byte for byte (b3007da9…).
- `AI_translation/marathi/pi-3-marathi-plain.md`, rebuilt with `merge_rails.py` and `mr/fm.yaml`. The title is unchanged.

## Rules and counts

**Swap.** 104 counted, Pāli-anchored rules made 9,681 changes. The counts are frozen in `expected.py`.

| family | changes |
|---|---|
| dhamma | 1,762 |
| dhātu | 1,236 |
| āyatana | 1,194 |
| khandha | 1,178 |
| titles | 998 |
| asaṅgahita | 781 |
| vippayutta | 505 |
| saṅgahita | 394 |
| sampayutta | 259 |
| saṅgahena | 231 |
| kehici | 212 |
| indriya | 133 |
| paccaya chain | 63 |

**Titles.** `titles.tsv` has 192 rows: pi-1's Marathi mātikā, plus 8 nikkhepa titles, in the direct and oblique forms. The *no …* titles have their own stems.

**Mismatches.** `mismatches.tsv` has 1,498 rows, all resolved and logged.

| kind | rows |
|---|---|
| ZERO | 927 |
| FEWER | 460 |
| MORE | 90 |
| HONLY | 19 |
| manual (*citta* at ^3-227 and ^3-455) | 2 |

## Rework

12 counted rules and 1 raw rule made 949 changes.

| rule | changes |
|---|---|
| D30 locative counting formula | 608 |
| single count in the locative | 32 |
| «किती गोष्टींत असंगृहीत» | 259 |
| singular नामरूप / षडायतन (^3-64, ^3-65) | 6 |
| «असे हे सत्तेचाळीस धम्म» (^3-318, ^3-518) | 2 |
| «प्रत्ययाकारातील पदे» (^3-190) | 1 |
| ninth *pada* (^3-352, ^3-447) | 2 |
| «उपादानाचा विषय» (^3-455) | 1 |
| «उद्भवलेले» (^3-227, ^3-455) | 2 |
| «असलेले» (^3-316) | 1 |
| tika / duka «तिहेरी / दुहेरी गट» | 34 |
| raw rule at ^3-112: «“विभङ्ग” … दुहेरी गटांच्या» | 1 |

Blocks touched, by chapter:

| chapter | blocks |
|---|---|
| 2 | 357 |
| 15 | 140 |
| 13 | 64 |
| 6 | 38 |
| 4 | 14 |
| 3 | 8 |
| 5, 7–11 | 2–3 each |
| 14 | 2 |

The Hindi review's fixes were built in from the start.

## Meaning fixes

- ***kehici***: «अंशतः» became «… एका आयतनातील व एका धातूतील काहींशी सम्प्रयुक्त / काहींपासून विप्रयुक्त» (212; e.g. ^3-319, ^3-345).
- ***viññāṇa***: चेतना became विज्ञान (53).
- ***paṭicca***: «परस्परावलंबी» became प्रतीत्य, and प्रत्ययाकार at ^3-190.
- ***upādāna***: «आसक्ती» became उपादान, and «उपादानाचा विषय» at ^3-455 (as pi-1 ^1-1564).
- **Ninth *pada***: «नवव्या पदाच्या» (^3-352, ^3-447).
- ***saṅgahaṃ gatā***: «संगृहीत आहेत».
- ***saṃkilesika*, *sammatta* / *micchatta***: pi-1's wording, through the titles.

## Titles check

`titles_check.py` is independent of `titles.tsv` and checks the titles against pi-1's text:

| result | titles |
|---|---|
| identical | 174 |
| differ only by D30 (pi-1 has जोडलेले / वेगळे) | 19 |
| found in pi-1's nikkhepa | 8 |
| differ otherwise | 0 |
| not found | 0 |

## Brackets, footnotes, …पे०…, loans, converter

- **Brackets:** 419. The guard confirms all 62 brackets and 10 notes were read.
- **Footnotes:** 76, numbered in reading order.

  | note | count |
  |---|---|
  | paccaya | 12 |
  | gantha | 11 |
  | hetu | 11 |
  | parāmāsa | 11 |
  | yoga | 11 |
  | saṅgaha | 10 |
  | sekkha | 6 |
  | abyākata | 2 |
  | lokiya | 2 |
  | kāma | 0 |

- **…पे०…:** 110, equal to the Pāli. At ^3-357 the Pāli «..» is kept as written.
- **Loans:** none needed.
- **Converter:** `fn_convert` is VALID with 76 notes, written to `fn-out/mr/`.

## Checks (`mr/check-summary.txt`)

- **merge-fn:** OK, 578 segments.
- **Book merge:** FAIL, but only because of the footnote lines, as in the Hindi.
- **verify_fn:** 16/16 chapters and the book are OK.
- **Chapter ids:** OK; the footnote copies are 16/16.
- **text_pe:** 16/16.
- **marks:** 16/16.
- **align:** 11 differences. 6 remain without brackets; the plain baseline had 10. All are legitimate.
- **align hidden:** 0 unmatched.
- **Scans:** 10/10 OK.
- **Approved files:** 6/6 OK at the start and at the end.
- **backup-mr-text:** 17/17.
- **adherence:** 8,441 checked, 358 misses, none of them real:

  | misses | cause |
  |---|---|
  | ≈220 | the *āyatanehi N* entries |
  | 33 | *kehici* alternatives |
  | 22 | *bodhi* / *aṅga* |
  | 22 | *avacara* / *arūpa* |
  | 18 | *vitakka* / *vicāra* |
  | ≈18 | labels and pairs |
  | 16 | title forms in pi-1 wording |

## Before / after (backup → new)

1. **^3-0:** «तत्त्वांवरील चर्चा» → «धातुकथा (धातूंवरील चर्चा)».
2. **^3-1:** «समाविष्ट असणे आणि बाहेर असणे; … जोडलेले असणे आणि वेगळे असणे» → «संग्रह (सङ्गह)[^1] आणि असंग्रह (असङ्गह); … सम्प्रयोग (सम्पयोग) आणि विप्रयोग (विप्पयोग)».
3. **^3-5:** «“घटनांची गणना” …» → «“धम्मसंगणी (धम्मांची गणना)” … “धातुकथा (धातूंवरील चर्चा)” या ग्रंथाची मूळ यादी».
4. **^3-20:** «… किती समूह, किती इंद्रिय-क्षेत्रे आणि किती तत्त्वे यांत समाविष्ट» → «… किती स्कन्धांत, किती आयतनांत, किती धातूंत संगृहीत».
5. **^3-64:** «चेतनेमुळे होणारी मानसिक बाजू आणि भौतिक रूप …» → «विज्ञानाच्या प्रत्ययाने होणारे नामरूप … एका स्कन्धात, एका आयतनात, सात धातूंत असंगृहीत आहे».
6. **^3-94:** pi-1's titles («… हेतूंपासूनही रहित असलेले धम्म… शैक्षही नसलेले व अशैक्षही नसलेले धम्म»).
7. **^3-111/112:** «मुळांशी जोडलेल्याही घटना …» → «हेतूंशीही सम्प्रयुक्त धम्म … [“विभङ्ग” ग्रंथाच्या दुहेरी गटांच्या …]».
8. **^3-174:** «… एक वोकार असलेल्या भवासोबत स्कन्धांच्या संग्रहाने संगृहीत …पे०… चार स्कन्धांत, तीन आयतनांत, नऊ धातूंत असंगृहीत».
9. **^3-245:** «… भव…पे०… सम्प्रयुक्त आहे? … विप्रयुक्त नाही, पण तीन धातूंपासून विप्रयुक्त».
10. **^3-318:** «अशा या सत्तेचाळीस घटना» → «असे हे सत्तेचाळीस धम्म».
11. **^3-352:** «… नवव्या पद्धतीच्या स्पष्टीकरणात समाविष्ट झाली आहेत» → «दुहेरी गटांत … नवव्या पदाच्या स्पष्टीकरणात संगृहीत आहेत».
12. **^3-455:** «मनाशी न मिसळलेले, मनातून उद्भवणारे …» → «चित्ताशी न मिसळलेले, चित्तातून उद्भवलेले … बाह्य आणि उपादाय; … हा नय नीट समजलेला आहे».

## Unresolved

- **Frontmatter title** «तत्त्वांवरील चर्चा - सोपी मराठी» is kept, as the brief requires. It still has the plain तत्त्व.
- **Reading coverage:** mostly the early chapters and the summary verses. Chapters 11–13 and 15 were checked by counts and scans only.
- **^3-94 / ^3-159 *pahātabbahetukā*:** pi-1's titles can be read two ways. Kept as pi-1 has them.
- **«संचय कमी करण्याकडे»** (pi-1 wording): कमी is a plain loan. Noted for the back-port.
- **D30 back-port to pi-1:** 19 titles.
- **Not done:** step 6, step 7, upload, commit.

## Termbase proposals (ready to apply; approved files unchanged)

1. ***āyatanehi N* entries** («आयतन आणि सतरा / अठरा / …»): change to the D30 locative, «N आयतनांत» («एका आयतनात» for *ekena*).
2. ***bodhi* «जागृती» and *aṅgā* / *aṅgehi* «अंग»:** change to «बोध्यंग».
3. ***kehici*:** split into «काहींशी» (with *sampayutt-*) and «काहींपासून» (with *vippayutt-*).
4. ***cittasaṃsaṭṭhasamuṭṭhānānuparivattino* / *-vattīhi*:** use pi-1's «चित्ताशी मिसळलेले, चित्तातून उद्भवलेले व चित्ताला अनुसरणारे».
5. ***dhammasaṅgaṇī*:** «धम्मसंगणी (धम्मांची गणना)». Add *dhātukathā* «धातुकथा (धातूंवरील चर्चा)».
6. **Add** *kāmāvacarā* «कामावचर», *rūpāvacarā* «रूपावचर», *arūpāvacarā* «अरूपावचर».
7. **Add the negated title forms:**
   - *na hetū ahetukā* «स्वतः हेतू नसलेले, हेतू नसलेले»;
   - *no cittasahabhuno* «चित्तासोबत अस्तित्वात नसणारे»;
   - *na pītisahagatā* «प्रीतीसह नसलेले»;
   - *na upekkhāsahagatā* «उपेक्षेसह नसलेले»;
   - *(neva) dassanena (na bhāvanāya) pahātabbahetukā*: pi-1's titles.
8. **Paired keys** (*vitakka / vicāra*, *kāma / āyatanehi*, *aññā / aññātāvī*): list the forms the text uses, or drop them as entries.
9. ***upādā* «उपादाय»:** add a note entry. pi-3's approved list has none, and the Hindi has the same gap.
10. ***mātikā* «मूळ यादी»:** keep.

## Step-6 corrections applied (2026-12-03)

The main session saved this section from the agent's reply. Source: `review6-mr.md`, which found 0 major and 2 minor problems. Both are now `FIX6` rules in `mr/rework.py`, Pāli-anchored and count-checked per block. `finish.py` now passes the Pāli to the rework.

1. **^3-71, *dvīhi khandhehi*:** «जन्म / वार्धक्य दोन स्कन्ध…» → «… दोन स्कन्धांत…» (2/2).
2. ***jīvitaṃ* in the summary verses** (^3-227, 305, 318, 408, 455, 518): «जीवनशक्ती» → «जीवन» (6/6). `scans.py` now flags any leftover «जीवनशक्ती»; there are 0.

**Rebuild:**
- `finish.py --write` from `backup-mr-text` ran cleanly.
- Totals are unchanged: 419 brackets, 76 footnotes, 110 «…पे०…».
- `checks.sh` gives the same results as before. Titles: 174 identical, 19 differ by D30 only, 8 in nikkhepa, 0 otherwise.
- Approved files 6/6; backups OK.
- `fn_convert`: VALID, 76 notes.

## Step 7: track copy rebuilt (2026-12-03)

- **Backup of the old track files:** `backup-mr-track/`, with SHA256SUMS:
  - old book: 76605a25…
  - old plain termbase: 37504c70…
- **`3-TRANSFORMATIONS/Translations/mr-Contemporary-Marathi-Abhidhamma/pi-3-marathi-plain.md`:**
  - the rebuilt book `AI_translation/marathi/pi-3-marathi-plain.md`, after the step-6 corrections;
  - the four library IDs are kept: `text_id` N0YSSNzHWSz8OUVgjrful, `edition_id` PgxpELc9T65ZvLITICAxB, `toc_id` JcfRlTrkY4ucuPOVZqudF, `aligned_to_edition_id` ygJ9vnhenIaGvUeIfRJ9i;
  - `pi-3-4/add_transclusions.py`: 519 inserted, all resolve, every root content block linked once, in order;
  - `verify_transclusions.py`: 519 checked, ALL OK;
  - 76 footnote definitions.
- **`…/pi-3-pali-marathi-termbase-plain.md`:** the approved std termbase (b3007da9…).
- Nothing committed, nothing uploaded.
