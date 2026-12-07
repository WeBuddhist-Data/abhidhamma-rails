# Brief: Marathi pi-4 (Puggalapaññatti), steps 2–5 with the approved standard terms

Do for **Marathi pi-4** what was done for Hindi pi-4 (steps 2–5, with its step-6 review corrections from the start).
The pi-4 termbase is **approved** (`pi-4-std-terms/APPROVED.md`; current hashes in `APPROVED-current.sha256`; check
them at the start and the end; **do not change the approved files**). **Do not commit. Do not start other agents.**
Python: `/opt/homebrew/Caskroom/miniconda/base/bin/python3 -I -X utf8`.

**The disk is slow and iCloud-synced:** keep each shell command short, run anything over a minute in the background,
read large files by line ranges (≤150 lines), save notes in `pi-4-std-terms/mr/notes.md` after every few steps (you
may be stopped and resumed). Never run `git status` / `git diff` on the whole repo. If a read fails with "Operation
timed out" or a file reads empty, run `brctl download <path>` and wait until `ls -lO <path>` no longer says
`dataless`. A byte-identical copy of the backup on the session scratch disk (checked against SHA256SUMS) is fine for
development, as the Hindi did (`PI4_DEV`).

## Read first, in full

- `0-INBOX/temp/pipeline/standard-terms-hi-mr-brief.md` and `AI_translation/audience_profile/tipitaka-practitioner.md`
  (governs).
- **The Hindi pi-4 template:** `pi-4-std-terms/hi-brief.md`, `hi/report.md` (method, person names, similes, formulas,
  pitfalls, titles check, termbase proposals), `hi/review6-hi.md` and the step-6 corrections section of
  `hi/report.md` (avoid all of it here), the scripts in `pi-4-std-terms/hi/`.
- **The Marathi pi-3 template:** `pi-3-std-terms/mr-brief.md`, `mr/report.md` (incl. the step-6 corrections and
  "Step 7"), `mr/review6-mr.md`, and the scripts in `pi-3-std-terms/mr/` (`make_std.py`, `rework.py`, `loans.py`,
  `pe.py`, `finish.py`, `make_titles.py`, `fn_convert.py`, `checks.sh` …). Also `pi-2-std-terms/mr/review6-mr.md` for
  the Marathi error kinds (agreement at a distance, feminine plurals, a swap that reached too far). **Copy and adapt**
  into `pi-4-std-terms/mr/`; do not edit pi-1 / pi-2 / pi-3 files or anything Hindi.
- The approved pi-4 inputs: `pi-4-pali-marathi-termbase-std.md`, `term-list.md`, `brackets.tsv` (93),
  `footnotes-mr.tsv` (8, with the *sekkha* `footnote_alt`), `decisions.md` (D35–D49), `summary.md` (Marathi genders
  m/f/n, merged and phrase-long terms, the meaning errors, step-3 notes, the review corrections), `review-terms.md`.

## What to change

- The plain Marathi chapters `AI_translation/marathi/pi-4-marathi-plain-rails_split_chapters/` (mātikā, 10 chapters
  + preamble). **Back up first**, with `AI_translation/marathi/pi-4-marathi-plain.md`, into
  `pi-4-std-terms/backup-mr-text/` with SHA256SUMS (the plain termbase is already in `backup-mr-plain/`). The build
  runs from the backup (`mr/finish.py --write`).
- At the end, `AI_translation/marathi/pi-4-pali-marathi-termbase-plain.md` becomes the approved std termbase (byte
  for byte), and `AI_translation/marathi/pi-4-marathi-plain.md` is rebuilt with `merge_rails.py` and `mr/fm.yaml`
  (`audience_profile`, `termbase_approved: 2026-12-03`, a `revised:` note); **title unchanged**; D35 only in the
  heading text, as the Hindi.
- **Do not touch** `3-TRANSFORMATIONS/` (step 7, later), `1-SOURCES/`, `4-SYSTEM/`, anything Hindi,
  `pi-1-std-terms/`, `pi-2-std-terms/`, `pi-3-std-terms/`.

## Steps

1. **Step 2, swap:** Pāli-anchored (`1-SOURCES/Text/pi-4.md`; it carries ↩️ subtitle markers: strip " ↩️" before
   matching), block by block (`^id`), every rule with an expected count, stop on mismatch, resolve each by reading the
   Pāli and the Marathi, log it. Build from the approved Marathi termbase and
   `AI_translation/marathi/pi-4-keywords-by-reference-pali-marathi-plain.md`.
2. **Step 3, rework** (read the changed lines yourself, chapter by chapter):
   - **The person definitions, the core of this book:** each person type with its D37 Marathi name at the definition
     and in every repetition (the Marathi forms of स्रोतापन्न, सकृदागामी, अनागामी, अर्हत्, the anusārī / vimutta /
     patta types, कायसाक्षी, उभतोभागविमुक्त, प्रज्ञाविमुक्त, गोत्रभू, प्रत्येकबुद्ध, सम्यक्सम्बुद्ध, the anāgāmī
     kinds …, as the approved termbase has them); the path-and-fruit formula keeps the plain's "on the path" wording;
     descriptive types stay as the plain has them; *niyata* «नियत (निश्चित गती असलेला)» (fixed destiny, not "a particular
     person"); *puthujjana* पृथग्जन and its members rendered consistently.
   - **The formulas and lists:** the six paññattis with प्रज्ञप्ती as the approved termbase has them; the mātikā and chapter titles (D35, D38); the five
     macchariyas; the Pure Abodes; the dhutaṅgas; the faults and qualities in the dyads and triads, with the pi-1 / pi-2
     Marathi forms; D40 *Natthi* «नाही» in the nihilist view; *duccarita* / *sucarita* split as approved.
   - **Similes:** everyday words for the images (clouds, mice, mangoes, pots, pools, bulls, elephants, horses; the eye
     in the blind / one-eyed / two-eyed simile keeps the everyday word); only doctrinal terms become standard terms.
     Watch the ascetic-practice compounds (the Hindi review found *ukkuṭikappadhāna* turned into "chief"): *padhāna*
     as effort, not प्रधान "chief", wherever the sense is effort.
   - **Agreement** m/f/n, number, oblique stems, verbs, **at a distance** (correlatives, participles before the noun,
     the long lists): प्रज्ञप्ती, प्रतिपदा, च्युती f; विमोक्ष m; धम्म m pl; person names as m nouns (participles →
     nouns: check the verbs and adjectives around them); every gender change in `summary.md`. Make agreement rules stop
     at the clause end; compare with the backup so no correct form breaks.
   - **Keep apart** with the Pāli: *kāya* / nāmakāya (*kāyena phusitvā* keeps काय with «स्पर्श करून», as the approved termbase has it);
     *vimutti* / *vimokkha*; *anukampā* अनुकम्पा / *karuṇā*; *citta* / *mano*; *hetu* / *mūla* / *paccaya*; काम
     (*kāma*) / कार्य (work).
   - **Meaning fixes** from `summary.md` and `review-terms.md`, and any you find on reading, each checked against the
     Pāli and, where the sense matters, `1-SOURCES/Commentaries/pi-puggalapannatti-atthakatha.md`; log each with its
     ref.
   - **First-use Pāli brackets** per chapter from `brackets.tsv` (content lines; only where the line's Pāli has the
     form; one row per Pāli lemma, so no duplicate brackets from spelling variants, as the Hindi review found for
     sakadāgāmī; include dosa, byāpāda, akusala where the line has them). **The 8 footnotes** at first occurrence per
     chapter (कायसाक्षी at its first appearance, not at *samayavimutta*; the *sekkha* note in its person wording via
     `footnote_alt` where the context is persons), `[^n]` through the book in reading order, definitions at each
     chapter's end, one per marker.
   - **Titles check:** the mātikā titles and any titles shared with pi-1 follow **pi-1's approved Marathi text**
     (`AI_translation/marathi/pi-1-marathi-plain-rails_split_chapters/`) where the Pāli is the same, and match the
     Hindi pi-4 title choices in meaning; check them all by script; list differences and why.
   - **…pe… → …पे०…**, block-anchored and count-checked. **Loans** (the pi-3 Marathi set: आवाज, सल्ला, नुकसान,
     जबाबदारी, दारू, डाग, जलदपणे, काम "work" → कार्य …, plus the pi-4 list in `summary.md`; nuqta scan),
     count-checked and logged. **Honorifics** भगवान, तथागत, भिक्षु. **Dashes** only where the Pāli has them.
   - Replace-then-rework, not a retranslation.
3. **Step 4:** footnote-aware check copies in `mr/`; the converter into `fn-out/mr/`, validated. No upload, no API.
4. **Step 5, checks** (a `mr/checks.sh` that reads its inputs first, including `APPROVED-current.sha256`):
   `merge_rails.py`; `0-INBOX/temp/pipeline/check_chapter_ids.py`; `pi-6-mr/check_text_pe.py` (delete its `chk-pe`
   copies afterwards); `pi-4-mr/check_marks.py`; `pi-4-mr/align_check.py --all`; `pi-4-mr/rails/align_hidden.py`;
   `pi-4-mr/rails/adherence_loose.py` against the std termbase (classify misses; propose termbase entries for real
   gaps); scans (no plain paraphrase where the Pāli has the term; no धर्म / कर्म except कर्मान्त; no nuqta loans; no
   phrase-long person paraphrases where the name applies; agreement clean; footnotes paired in order). Confirm the
   backup and the approved hashes unchanged, and nothing in `1-SOURCES/` or `4-SYSTEM/` changed. **Do not rebuild the
   track copy.**

## Report

`pi-4-std-terms/mr/report.md` (if the harness refuses, put the full text in your reply): rules and counts;
mismatches; rework by chapter; meaning fixes with refs; titles check; brackets and footnotes; …पे०… and loans;
converter; check results; 12 before/after examples from different chapters; unresolved, including how much you read
by eye; **termbase proposals as a list ready to apply** (do not change the approved files). Reply short: counts,
checks, unresolved.
