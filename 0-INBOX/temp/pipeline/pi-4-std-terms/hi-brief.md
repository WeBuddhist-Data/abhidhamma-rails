# Brief: Hindi pi-4 (Puggalapaññatti), steps 2–5 with the approved standard terms

The pi-4 termbase is **approved** (`0-INBOX/temp/pipeline/pi-4-std-terms/APPROVED.md`; current hashes in
`APPROVED-current.sha256`; check them at the start and the end; **do not change the approved files**). Carry out
**steps 2, 3, 4 and 5** of `0-INBOX/temp/pipeline/standard-terms-hi-mr-brief.md` for **Hindi pi-4 only**, exactly as
they were done for Hindi pi-3, and include from the start what pi-3 needed afterwards (its step-6 review, fixes and
termbase sync). **Do not commit.** Python: `/opt/homebrew/Caskroom/miniconda/base/bin/python3 -I -X utf8`.

**The disk is slow and iCloud-synced:** create `pi-4-std-terms/hi/notes.md` first and save progress there after every
few steps (you may be stopped and resumed); keep each shell command short, run anything over a minute in the
background, read large files by line ranges (≤150 lines). Never run `git status` / `git diff` on the whole repo. If a
read fails with "Operation timed out" or a file reads empty, run `brctl download <path>` and wait until `ls -lO <path>`
no longer says `dataless`. A byte-identical copy of the backup on the session scratch disk (checked against
SHA256SUMS) is fine for development, as pi-3 did (`PI3_DEV`; call yours `PI4_DEV`).

## Read first, in full

- `0-INBOX/temp/pipeline/standard-terms-hi-mr-brief.md` (steps, standing rules) and
  `AI_translation/audience_profile/tipitaka-practitioner.md` (governs).
- **The pi-3 Hindi template:** `pi-3-std-terms/hi-brief.md`, `pi-3-std-terms/hi/report.md` (method, pitfalls, step-6
  corrections, titles check, termbase proposals, step 7), `pi-3-std-terms/hi/review6-hi.md` (avoid all of it here), and
  the scripts in `pi-3-std-terms/hi/` (`common.py`, `engine.py`, `gswap.py`, `swap_rules.py`, `extra_res.py`,
  `expected.py`, `make_std.py`, `rework.py` with its `fix6` rules, `loans.py`, `pe.py`, `finish.py` with its guards,
  `verify_hi_fn.py`, `fnstrip.py`, `agrscan.py`, `dhscan2.py`, `leftover.py`, `titles_check.py`, `checks.sh` that reads
  its inputs first) and `pi-3-std-terms/hi/fn_convert.py`. **Copy and adapt** them into `pi-4-std-terms/hi/`; do not
  edit pi-1 / pi-2 / pi-3 files.
- The approved pi-4 inputs in `pi-4-std-terms/`: `pi-4-pali-hindi-termbase-std.md`, `term-list.md`, `brackets.tsv`
  (93), `footnotes-hi.tsv` (8, with the *sekkha* `footnote_alt`), `decisions.md` (D35–D49), `summary.md` (gender
  changes, merged and phrase-long terms, the 19+ meaning errors, step-3 notes, the review corrections),
  `review-terms.md`.

## What to change

- The plain Hindi chapters: `AI_translation/hindi/pi-4-hindi-plain-rails_split_chapters/` (mātikā, 10 chapters +
  preamble). **Back them up first**, with `AI_translation/hindi/pi-4-hindi-plain.md`, into
  `pi-4-std-terms/backup-hi-text/` with SHA256SUMS (the plain termbase is already in `backup-hi-plain/`). The build
  runs from the backup (`finish.py --write`).
- At the end, `AI_translation/hindi/pi-4-pali-hindi-termbase-plain.md` becomes the approved std termbase (byte for
  byte), and `AI_translation/hindi/pi-4-hindi-plain.md` is rebuilt with `merge_rails.py` and `hi/fm.yaml`
  (`audience_profile`, `termbase_approved: 2026-12-03`, a `revised:` note). **Keep the frontmatter `title:`
  unchanged**; D35's title is for the heading text only. If the text needs termbase changes, list them in the report
  as proposals ready to apply; do not edit the approved files.
- **Do not touch** `3-TRANSFORMATIONS/` (step 7, later), `1-SOURCES/`, `4-SYSTEM/`, anything Marathi, anything in
  `pi-1-std-terms/`, `pi-2-std-terms/`, `pi-3-std-terms/`.

## Step 2: swap (script, count-checked)

Pāli-anchored rules (`1-SOURCES/Text/pi-4.md`; note it now carries ↩️ subtitle markers: strip " ↩️" before matching),
block by block (`^id`), every rule with an expected count; the script **stops** on a mismatch, and every mismatch is
resolved by reading the Pāli and the Hindi together and logged.

## Step 3: rework (read the changed lines yourself, chapter by chapter)

- **The person definitions, the core of this book:** each person type with its D37 name at the definition and in every
  repetition (स्रोतापन्न, सकृदागामी, अनागामी, अर्हत्, श्रद्धानुसारी, धम्मानुसारी, श्रद्धाविमुक्त, दृष्टिप्राप्त,
  कायसाक्षी, उभतोभागविमुक्त, प्रज्ञाविमुक्त, गोत्रभू, प्रत्येकबुद्ध, सम्यक्सम्बुद्ध, ऊर्ध्वस्रोत …); the
  path-and-fruit formula keeps «मार्ग पर चल रहा»; descriptive types stay as the plain has them; *niyata* «नियत
  (निश्चित गति वाला)»; *puthujjana* पृथग्जन.
- **The formulas and lists:** the six paññattis «… की प्रज्ञप्ति»; the mātikā and chapter titles (D35, D38); the five
  macchariyas; the Pure Abodes; the dhutaṅgas; the anāgāmī kinds; the faults and qualities in the dyads and triads,
  with the pi-1 / pi-2 forms; D40 *Natthi* «नहीं» in the nihilist view; सदाचरण / दुराचरण.
- **Similes:** everyday words for the images (clouds, mice, mangoes, pots, pools, bulls, elephants, horses; the eye in
  the blind / one-eyed / two-eyed simile keeps आँख); only doctrinal terms become standard terms.
- **Agreement**, including at a distance: प्रज्ञप्ति, प्रतिपदा, च्युति f; विमोक्ष m; धम्म m pl; person names as m
  nouns (participles → nouns: check the verbs and adjectives around them).
- **Keep apart** with the Pāli: *kāya* / nāmakāya; *vimutti* / *vimokkha*; *anukampā* अनुकम्पा / *karuṇā*;
  *citta* / *mano*; *hetu* / *mūla* / *paccaya*; काम (*kāma*) / कार्य (work).
- **Meaning fixes** in `summary.md` and `review-terms.md`, and any you find on reading, each checked against the Pāli
  and, where the sense matters, `1-SOURCES/Commentaries/pi-puggalapannatti-atthakatha.md`. Log every one with its ref.
- **First-use Pāli brackets** per chapter from `brackets.tsv` (content lines only; only where that line's Pāli has the
  form). **The 8 footnotes** at first occurrence per chapter (कायसाक्षी at its first appearance, not at
  *samayavimutta*; the *sekkha* note in its person wording via `footnote_alt` where the context is persons; the
  carried notes for kiriya, hetu, upādāya and paccaya are NOT used in pi-4), `[^n]` through the book in reading order,
  definitions at the end of each chapter file, one per marker.
- **Titles check:** the mātikā titles and any titles shared with pi-1 follow pi-1's approved text where the Pāli is the
  same (adapt `titles_check.py`; list differences and why).
- **…pe… → …पे०…**, block-anchored and count-checked. **Loans** (the pi-3 `loans.py` set plus the pi-4 list in
  `summary.md`; nuqta scan), count-checked and logged. **Honorifics** भगवान, तथागत, भिक्षु. **Dashes** only where the
  Pāli has them.
- Replace-then-rework, not a retranslation. **Do not start other agents.**

## Steps 4 and 5: footnotes and checks (all must pass, or each failure explained)

As in pi-3: footnote-aware `verify_hi_fn.py` / `fnstrip.py`; `fn_convert.py` into `pi-4-std-terms/fn-out/hi/`
(validated); `merge_rails.py`; `verify_hi_fn.py` on every chapter and the book body;
`0-INBOX/temp/pipeline/check_chapter_ids.py`; `pi-4-mr/align_check.py --all` and `pi-4-mr/rails/align_hidden.py` on the
footnote-aware copies; `pi-4-mr/rails/adherence_loose.py` against the std termbase (classify misses; propose termbase
entries for real gaps); scans (no plain paraphrase left where the Pāli has the term, no धर्म / कर्म except कर्मान्त, no
nuqta loans, no चेतना for *viññāṇa*, no phrase-long person paraphrases where the name applies, agreement clean,
footnotes paired in order). Confirm the backup and the approved hashes unchanged, and nothing in `1-SOURCES/` or
`4-SYSTEM/` changed. A `hi/checks.sh` that reruns all of it and reads `APPROVED-current.sha256`. **No upload, no API.
Do not rebuild the track copy.**

## Report

`pi-4-std-terms/hi/report.md` (if the harness refuses the write, put the full text in your reply): rules with counts;
mismatches and resolutions; rework by chapter; meaning fixes with refs; titles check; brackets, footnotes, …पे०…,
loans; converter output; check results; 12 before/after examples from different chapters; termbase proposals as a list
ready to apply; anything unresolved, including how much you read by eye. Reply short: counts, checks, unresolved.
