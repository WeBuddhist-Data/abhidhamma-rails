# Brief: Marathi pi-2 (Vibhaṅga), steps 2–5 with the approved standard terms

Do for **Marathi pi-2** what was just done for Hindi pi-2. The user said "now dont ask me anything, keep going, but
dont commit" (2026-12-01). **Do not commit.** On macOS use `git` and
`/opt/homebrew/Caskroom/miniconda/base/bin/python3 -I -X utf8`.

## Read first, in full

- `0-INBOX/temp/pipeline/standard-terms-hi-mr-brief.md` (steps, standing rules) and
  `AI_translation/audience_profile/tipitaka-practitioner.md` (governs).
- **The Hindi pi-2 template:** `pi-2-std-terms/hi-brief.md`, `hi/report.md` (method, pitfalls, step-6 corrections,
  the termbase pass), `hi/review6-hi.md` (what the reviewer found: avoid all of it here, above all the half-done
  agreement in the question-and-answer and list passages, and rules that reach too far and break correct text).
- **The Marathi pi-1 template:** `pi-1-std-terms/mr-brief.md`, `pi-1-std-terms/mr/report.md`, `mr/review6-mr.md`
  (its main finding: agreement at a distance), and the scripts in `pi-1-std-terms/mr/` (`common.py`, `swap.py`,
  `res.py`, `expected.py`, `swapbuild.py`, `agree.py`, `rework.py`, `finish.py`, `fnstrip.py`, `farscan.py`,
  `loans.py`) plus `pi-1-std-terms/{pe.py, fn_convert.py}`. **Copy and adapt** into `pi-2-std-terms/mr/`; also reuse
  what fits from `pi-2-std-terms/hi/`. Do not edit pi-1 or Hindi files.
- The approved pi-2 inputs (`APPROVED.md`, latest section; check the hashes at the start and the end; **do not change
  them**): `pi-2-pali-marathi-termbase-std.md`, `term-list.md`, `brackets.tsv`, `footnotes-mr.tsv` (20, with
  `footnote_alt`), `summary.md` (Marathi genders m/f/n, merged and phrase-long terms, sense names D15b with the
  Marathi forms चक्षू …, the meaning fixes incl. the Marathi-only ones), `decisions.md`.

## What to change

- The plain Marathi chapters `AI_translation/marathi/pi-2-marathi-plain-rails_split_chapters/` (18 + preamble).
  **Back up first**, with `AI_translation/marathi/pi-2-marathi-plain.md` and
  `AI_translation/marathi/pi-2-pali-marathi-termbase-plain.md`, into `pi-2-std-terms/backup-mr-plain/` with
  SHA256SUMS. The build runs from the backup (`mr/finish.py --write`).
- At the end, the Marathi plain termbase becomes the approved std termbase (byte for byte), and
  `AI_translation/marathi/pi-2-marathi-plain.md` is rebuilt with `merge_rails.py` and `mr/fm.yaml`
  (`audience_profile: AI_translation/audience_profile/tipitaka-practitioner.md`, `termbase_approved: 2026-11-30`, a
  `revised:` note); **title unchanged**.
- **Do not touch** `3-TRANSFORMATIONS/` (step 7 later), `1-SOURCES/`, `4-SYSTEM/`, anything Hindi, `pi-1-std-terms/`.
  Ignore the two stray `… 2.md` files in the Marathi pi-5 folder.

## Steps

1. **Step 2, swap:** Pāli-anchored, block by block, every rule with an expected count, stop on mismatch, resolve each
   mismatch by reading the Pāli and the Marathi, log it. Build the rules from the approved Marathi termbase and
   `AI_translation/marathi/pi-2-keywords-by-reference-pali-marathi-plain.md`.
2. **Step 3, rework, read yourself, chapter by chapter** (no other agents):
   - **Agreement** m/f/n, number, oblique stems, verbs, **at a distance** (correlatives त्या / ते, ही / हे, the
     definition formula, participles several words before the noun), every gender change in `summary.md`. Read
     **every** question-and-answer and list block (the Dhātu-, Indriya-, Paṭisambhidā-, Ñāṇa- and
     Dhammahadayavibhaṅga, the pañhāpucchaka sections), not a sample. Make agreement rules stop at the clause end;
     compare against the backup so no correct form is broken.
   - **Merged terms** split by the Pāli (*viññāṇa* first: the Marathi plain has चेतना for it; *citta* / *mano* incl.
     *cittānupassanā*; *samādhi* / *ekaggatā*; *phassa* / *phoṭṭhabba*; *hetu* / *mūla* / *paccaya*; *vedanā* /
     *vedayita*; *khandha* / mass; *kāma* / work; *adhipati* not प्रधान).
   - **Sense names (D15b)** in the Marathi forms of the approved termbase; शरीर for the physical body, body parts,
     body door; काया for the mental body.
   - **Formula families** and **meaning fixes** as in `summary.md` and the Hindi step-6 list (*sampajānakārī*
     «सम्प्रजन्यपूर्वक आचरण …», «सम्यक कर्मान्त», परिदेव, the *māna* family, «व्यर्थ / निष्फळ» in both view lines as
     the termbase has it, the Marathi-only fixes *vītarāgo*, *pīta*, *kodha* क्रोध, *bhikkhā*, *mudito*, the members
     the plain dropped …), each checked against the Pāli and, where the sense matters,
     `1-SOURCES/Commentaries/pi-vibhanga-atthakatha.md`; log each with its ref.
   - **First-use Pāli brackets** per chapter (content lines; only where the line's Pāli has that form), **the 20
     footnotes** at the first occurrence per chapter, `[^n]` through the book in reading order, definitions at the end
     of each chapter file, with the step-6 lessons (हेतु root sense only; काम only on bare *kāma*; the शीलव्रतोपादान
     alt text; one definition per marker).
   - **…pe… → …पे०…** (block-anchored, count-checked), **loans** (count-checked, Pāli-anchored; Marathi has few, but
     check सुरू, बदल-, आजार-, बरोबरी- and nuqta), honorifics (भगवान, भगवानांनी, भिक्षू, सम्यक्सम्बुद्ध), dashes only
     where the Pāli has them; Marathi has no danda.
3. **Step 4, footnote-aware checks:** copies in `mr/` where a check breaks on `[^n]` or definitions; originals
   unchanged. Run the converter (`fn_convert.py` copy) into `fn-out/mr/` and validate. No upload, no API.
4. **Step 5, checks:** `merge_rails.py`; `0-INBOX/temp/pipeline/check_chapter_ids.py`;
   `pi-6-mr/check_text_pe.py` (delete its `chk-pe` copies afterwards); `pi-4-mr/check_marks.py`;
   `pi-4-mr/align_check.py --all`; `pi-4-mr/rails/align_hidden.py`; `pi-4-mr/rails/adherence_loose.py` against the std
   termbase; scans: no plain paraphrase left where the Pāli has the term, no धर्म / कर्म (except कर्मान्त), no चुकीचा
   where मिथ्या applies, no चेतना for *viññāṇa*, no डोळा / कान / नाक / जीभ in a sense-faculty use, agreement clean,
   footnote pairs in order. Confirm the backup and the approved hashes are unchanged.

## Report

`pi-2-std-terms/mr/report.md` (if the harness refuses, put the full text in your reply): rules and counts;
mismatches; rework by chapter; meaning fixes with refs; brackets and footnotes; …पे०… and loans; converter; check
results; 12 before/after examples; unresolved items; proposals for the approved Marathi files (do not change them).

Reply with a short summary.
