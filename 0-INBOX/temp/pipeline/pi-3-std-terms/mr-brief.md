# Brief: Marathi pi-3 (Dhātukathā), steps 2–5 with the approved standard terms

Do for **Marathi pi-3** what was just done for Hindi pi-3 (steps 2–5, and the step-6 corrections from the start). The
pi-3 termbase is **approved** (`pi-3-std-terms/APPROVED.md`; check the hashes at the start and the end; **do not
change the approved files**). **Do not commit.** Python: `/opt/homebrew/Caskroom/miniconda/base/bin/python3 -I -X utf8`.

**The disk is slow and iCloud-synced:** keep each shell command short, run anything over a minute in the background,
read large files by line ranges (≤150 lines), save notes in `pi-3-std-terms/mr/notes.md` after every few steps (you
may be stopped and resumed). Never run `git status` / `git diff` on the whole repo. If a read fails with "Operation
timed out" or a file reads empty, run `brctl download <path>` and wait until `ls -lO <path>` no longer says
`dataless`. A byte-identical copy of the backup on the session scratch disk (checked against SHA256SUMS) is fine for
development, as the Hindi did (`PI3_DEV`).

## Read first, in full

- `0-INBOX/temp/pipeline/standard-terms-hi-mr-brief.md` and `AI_translation/audience_profile/tipitaka-practitioner.md`
  (governs).
- **The Hindi pi-3 template:** `pi-3-std-terms/hi-brief.md`, `hi/report.md` (method, the D30 formula rules, pitfalls,
  step-6 corrections, titles check, termbase proposals), `hi/review6-hi.md` (avoid all of it here), the scripts in
  `pi-3-std-terms/hi/`.
- **The Marathi pi-2 template:** `pi-2-std-terms/mr-brief.md`, `mr/report.md` (incl. the step-6 corrections and
  "Step 7"), `mr/review6-mr.md` (its main findings: agreement at a distance, vipāka lists, feminine plurals, a swap
  that reached too far), and the scripts in `pi-2-std-terms/mr/` (`make.py`, `rework.py`, `loans.py`, `finish.py`,
  `postfix.py`, `frozen.py`, `checks.sh` …) and `pi-2-std-terms/fn_convert.py`. **Copy and adapt** into
  `pi-3-std-terms/mr/`; do not edit pi-1 / pi-2 / Hindi files.
- The approved pi-3 inputs: `pi-3-pali-marathi-termbase-std.md`, `term-list.md`, `brackets.tsv`, `footnotes-mr.tsv`
  (10), `decisions.md` (D30–D34), `summary.md` (Marathi genders m/f/n, merged / phrase-long terms, meaning fixes,
  step-3 notes, the review corrections), `review-terms.md`.

## What to change

- The plain Marathi chapters `AI_translation/marathi/pi-3-marathi-plain-rails_split_chapters/` (15 + preamble).
  **Back up first**, with `AI_translation/marathi/pi-3-marathi-plain.md`, into `pi-3-std-terms/backup-mr-text/` with
  SHA256SUMS (the plain termbase is already in `backup-mr-plain/`). The build runs from the backup (`mr/finish.py
  --write`).
- At the end, `AI_translation/marathi/pi-3-pali-marathi-termbase-plain.md` becomes the approved std termbase (byte
  for byte), and `AI_translation/marathi/pi-3-marathi-plain.md` is rebuilt with `merge_rails.py` and `mr/fm.yaml`
  (`audience_profile`, `termbase_approved: 2026-12-02`, a `revised:` note); **title unchanged**; D31 only in the
  heading text, as the Hindi.
- **Do not touch** `3-TRANSFORMATIONS/`, `1-SOURCES/`, `4-SYSTEM/`, anything Hindi, `pi-1-std-terms/`,
  `pi-2-std-terms/`.

## Steps

1. **Step 2, swap:** Pāli-anchored (`1-SOURCES/Text/pi-3.md`), block by block, every rule with an expected count, stop
   on mismatch, resolve each by reading the Pāli and the Marathi, log it. Build from the approved Marathi termbase and
   `AI_translation/marathi/pi-3-keywords-by-reference-pali-marathi-plain.md`.
2. **Step 3, rework** (read yourself; no other agents):
   - **The D30 formulas, consistent in every repetition:** counting «एका स्कन्धात, अकरा आयतनांत, अकरा धातूंत
     संगृहीत / असंगृहीत» (locative; the negated form with «किंवा» where the Hindi has «या»); «स्कन्धांच्या संग्रहाने»
     for *khandhasaṅgahena*; सम्प्रयुक्त / विप्रयुक्त (invariant) with the plain's case (-शी / -पासून); positive
     *kehici* «… एका आयतनातील व एका धातूतील काहींशी सम्प्रयुक्त / काहींपासून विप्रयुक्त» (212); **negated *na kehici /
     na kāhici* keep «कोणत्याही … नाही»** (280); *Natthi* «कशाशीही नाही» (44).
   - **Titles:** the mātikā and every bāhiramātikā title follow **pi-1's approved Marathi text** word for word
     (`AI_translation/marathi/pi-1-marathi-plain-rails_split_chapters/`), except D30 terms; check them all by script as
     the Hindi `titles_check.py` does. Include from the start what the Hindi review found: the
     *neva dassanena na bhāvanāya pahātabbahetukā* title (not "having roots"), रूपी in *cittā / no cittā* if pi-1 has
     it, *sappaccayā*, *uppannā*, «धम्मसंगणी (…)», the comma in *anidassanasappaṭighā*, विभङ्ग. *naya* नय, नयमुख;
     *Uddeso* रूपरेषा; heading «धातुकथा (धातूंवरील चर्चा)».
   - **The chain:** नामरूप, षडायतन (never bare आयतन for *saḷāyatana*), जरामरण singular; *maccu* मृत्यू (D33);
     प्रत्ययाकार.
   - **Agreement** m/f/n, number, oblique stems, verbs, **at a distance** (correlatives, participles before the
     noun, the long lists and tables); every gender change in `summary.md` (धातू m, धम्म m …). Read every
     question-and-answer block type at least once per chapter and every scan hit; make agreement rules stop at the
     clause end; compare with the backup so no correct form breaks.
   - **Merged terms** split by the Pāli (*viññāṇa* first: the plain has चेतना; *citta* / *mano*; *hetu* / *mūla* /
     *paccaya*; *āyatana* / *dhātu*; *saṅgaha* / *sampayoga*; *vokāra* वोकार, not समूह).
   - **Meaning fixes** from `summary.md` and `review-terms.md`, each checked against the Pāli and, where the sense
     matters, `1-SOURCES/Commentaries/pi-dhatukatha-atthakatha.md`; log each with its ref.
   - **First-use Pāli brackets** per chapter (content lines; only where the line's Pāli has the form; include संग्रह /
     असंग्रह on the *khandhasaṅgahena* compound); **the 10 footnotes** at the first occurrence per chapter (the संग्रह
     note only on the counting sense, not *saṅgahaṃ gatā* ^3-352; योग also on *ayoganiya*; हेतु root sense only),
     `[^n]` through the book, definitions at each chapter's end, one per marker.
   - **…pe… → …पे०…** (110), **loans** (count-checked; the pi-2 Marathi set: आवाज, सल्ला, नुकसान, जबाबदारी, दारू,
     डाग, जलदपणे, काम "work" → कार्य …; nuqta), honorifics (भगवान, सम्यक्सम्बुद्ध), dashes only where the Pāli has
     them.
3. **Step 4:** footnote-aware check copies in `mr/`; the converter into `fn-out/mr/`, validated. No upload, no API.
4. **Step 5, checks** (a `mr/checks.sh` that reads its inputs first): `merge_rails.py`;
   `0-INBOX/temp/pipeline/check_chapter_ids.py`; `pi-6-mr/check_text_pe.py` (delete its `chk-pe` copies afterwards);
   `pi-4-mr/check_marks.py`; `pi-4-mr/align_check.py --all`; `pi-4-mr/rails/align_hidden.py`;
   `pi-4-mr/rails/adherence_loose.py` against the std termbase (classify misses); scans (no plain paraphrase where the
   Pāli has the term; no धर्म / कर्म except कर्मान्त; no चेतना for *viññāṇa*; no «अंशतः», «समाविष्ट», «जोडलेल्या»,
   «वेगळ्या» for the method terms; no इंद्रिय-क्षेत्र / तत्त्व / समूह leftovers; agreement clean; footnotes paired in
   order). Confirm the backup and the approved hashes unchanged.

## Report

`pi-3-std-terms/mr/report.md` (if the harness refuses, put the full text in your reply): rules and counts;
mismatches; rework by chapter; meaning fixes with refs; titles check; brackets and footnotes; …पे०… and loans;
converter; check results; 12 before/after examples; unresolved; **termbase proposals as a list ready to apply** (do not
change the approved files). Reply short.
