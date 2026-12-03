# Brief: Hindi pi-3 (Dhātukathā), steps 2–5 with the approved standard terms

The pi-3 termbase is **approved** (`0-INBOX/temp/pipeline/pi-3-std-terms/APPROVED.md`, sha256 values; check them at
the start and the end; **do not change the approved files**). Carry out **steps 2, 3, 4 and 5** of
`0-INBOX/temp/pipeline/standard-terms-hi-mr-brief.md` for **Hindi pi-3 only**, exactly as they were done for Hindi
pi-2, and include from the start what pi-2 needed afterwards (its step-6 review and fixes). **Do not commit.** On
macOS use `/opt/homebrew/Caskroom/miniconda/base/bin/python3 -I -X utf8`.

**The disk is slow and iCloud-synced:** keep each shell command short, run anything over a minute in the background,
read large files by line ranges, and save notes in `pi-3-std-terms/hi/notes.md` as you go (you may be stopped and
resumed). Never run `git status` / `git diff` on the whole repo (they hang). If a read fails with "Operation timed
out", run `brctl download <path>` and wait until `ls -lO <path>` no longer says `dataless`.

## Read first, in full

- `0-INBOX/temp/pipeline/standard-terms-hi-mr-brief.md` (steps, standing rules).
- `AI_translation/audience_profile/tipitaka-practitioner.md` (governs).
- **The pi-2 Hindi template:** `pi-2-std-terms/hi-brief.md` (the steps in detail), `pi-2-std-terms/hi/report.md`
  (method, pitfalls, step-6 corrections, termbase sync), `pi-2-std-terms/hi/review6-hi.md` (what the reviewer found:
  avoid it here), and the scripts in `pi-2-std-terms/hi/` (`make_std.py`, `rework.py`, `finish.py`, `engine.py`,
  `common.py`, `verify_hi_fn.py`, `fnstrip.py`, `loans.py`, `agrscan.py`, `dhscan2.py`, `leftover.py`, `pe.py`,
  `checks.sh` …) and `pi-2-std-terms/fn_convert.py`. **Copy and adapt** them into `pi-3-std-terms/hi/`; do not edit
  pi-1 / pi-2 files.
- The approved pi-3 inputs in `pi-3-std-terms/`: `pi-3-pali-hindi-termbase-std.md`, `term-list.md`, `brackets.tsv`,
  `footnotes-hi.tsv` (8), `decisions.md` (D30–D34), `summary.md` (gender changes, merged and phrase-long terms, the
  meaning errors, step-3 notes, the review corrections), `review-terms.md`.

## What to change

- The plain Hindi chapters: `AI_translation/hindi/pi-3-hindi-plain-rails_split_chapters/` (15 chapters + preamble).
  **Back them up first**, with `AI_translation/hindi/pi-3-hindi-plain.md` (step 1 already backed up the plain
  termbase in `backup-hi-plain/`; add the chapters and the book there or in `backup-hi-text/`, with SHA256SUMS). The
  build must run from that backup (`finish.py --write` regenerates the chapters).
- At the end, replace `AI_translation/hindi/pi-3-pali-hindi-termbase-plain.md` with the approved std termbase content
  (as pi-2 did), and rebuild `AI_translation/hindi/pi-3-hindi-plain.md` with `merge_rails.py` and `hi/fm.yaml`
  (`audience_profile`, `termbase_approved: 2026-12-02`, a `revised:` note). **Keep the frontmatter `title:`
  unchanged** (the library uses it; D31 is for the chapter heading text only, as D16 was in pi-2). If the text needs
  termbase changes (as pi-2's SYNC stage), propose them in the report; do not edit the approved files.
- **Do not touch** `3-TRANSFORMATIONS/` (step 7, later), `1-SOURCES/`, `4-SYSTEM/`, anything Marathi, anything in
  `pi-1-std-terms/` or `pi-2-std-terms/`. Ignore files that are not ours.

## Step 2: swap (script, count-checked)

Pāli-anchored rules, block by block (`^id`), every rule with an expected count; the script **stops** on a mismatch,
and every mismatch is resolved by reading the Pāli (`1-SOURCES/Text/pi-3.md`) and the Hindi together and logged.

## Step 3: rework (read every changed line yourself, chapter by chapter)

- **The Dhātukathā's formulas, the core of this book** (use the approved forms, consistent in every repetition):
  - counting: «… एक स्कन्ध में, ग्यारह आयतनों में, ग्यारह धातुओं में संगृहीत / असंगृहीत»; «स्कन्धों के संग्रह से»;
  - conjunction: सम्प्रयुक्त / विप्रयुक्त (invariant); positive *kehici* «एक आयतन और एक धातु में से किन्हीं से
    सम्प्रयुक्त / विप्रयुक्त» (212 places: the plain «आंशिक रूप से» is wrong); **the negated *na kehici / na kāhici*
    keep «किसी भी … नहीं»**; *Natthi* «किसी से नहीं»;
  - the mātikā and the dyad / triad titles exactly as pi-1's approved forms; *naya* नय, *nayamukha* नयमुख;
    *Uddeso* रूपरेखा; the chapter heading «धातुकथा (धातुओं पर चर्चा)» (D31);
  - the paṭiccasamuppāda chain: नामरूप, षडायतन (never bare आयतन for *saḷāyatana*), जरामरण **singular** (D: Pāli
    singular), *maccu* मृत्यु (D33), प्रत्ययाकार;
  - the lists the book counts through, with the pi-1 / pi-2 member forms (18 dhātus, 12 āyatanas with the D15b sense
    names, 22 indriyas, satipaṭṭhāna … maggaṅga, jhāna, appamaññā).
- **Agreement**, including at a distance: every gender change in `summary.md`; the tables and long enumerations.
- **Keep the merged terms apart** with the Pāli (*viññāṇa* / *cetanā*, *citta* / *mano*, *hetu* / *mūla* / *paccaya*,
  *āyatana* / *dhātu*, *saṅgaha* / *sampayoga*, *maraṇa* …).
- **Meaning fixes** in `summary.md` and `review-terms.md`, and any you find on reading, each checked against the Pāli
  and, where the sense matters, `1-SOURCES/Commentaries/pi-dhatukatha-atthakatha.md`. Log every one with its ref.
- **First-use Pāli brackets** per chapter from `brackets.tsv` (content lines only; only where that line's Pāli has the
  form). **The 8 footnotes** at first occurrence per chapter, `[^n]` through the book in reading order, definitions at
  the end of each chapter file (pi-2 lessons: हेतु only on the root sense; काम only on bare *kāma*; `footnote_alt`;
  every marker exactly one definition).
- **…pe… → …पे०…**, block-anchored and count-checked (`pe.py`). **Loans** (`loans.py` set, nuqta scan), count-checked
  and logged. **Honorifics** भगवान, तथागत, भिक्षु. **Dashes** only where the Pāli has them.
- Replace-then-rework, not a retranslation. **Do not start other agents.**

## Steps 4 and 5: footnotes and checks (all must pass, or each failure explained)

As in pi-2: footnote-aware `verify_hi_fn.py` / `fnstrip.py`; `fn_convert.py` on the rebuilt book into
`pi-3-std-terms/fn-out/hi/` (8 kinds; marker count). `merge_rails.py` (segment count as the source);
`verify_hi_fn.py` on every chapter and the book body; `0-INBOX/temp/pipeline/check_chapter_ids.py`;
`pi-4-mr/align_check.py --all` and `pi-4-mr/rails/align_hidden.py` on the footnote-aware copies (repeated sentences
identical apart from brackets / footnotes; list them; this matters most in the Dhātukathā's repetitions);
`pi-4-mr/rails/adherence_loose.py` against the std termbase (classify misses); scans (no plain paraphrase left, no
धर्म / कर्म except कर्मान्त, no nuqta loans, no चेतना for *viññāṇa*, no «आंशिक» / «शामिल» / «जुड़ा» for the method terms,
agreement clean with `agrscan.py` / `dhscan2.py`, footnotes paired in order). Confirm the backup and the approved files
are untouched, and nothing in `1-SOURCES/` or `4-SYSTEM/` changed. A `checks.sh` that reruns all of it. **No upload,
no API. Do not rebuild the track copy.**

## Report

`pi-3-std-terms/hi/report.md` (if the harness refuses the write, put the full text in your reply): rules with counts;
mismatches and resolutions; rework by chapter; meaning fixes with refs; brackets, footnotes, …पे०…, loans; converter
output; check results; 12 before/after examples from different chapters; termbase proposals; anything unresolved.
Reply short: counts, checks, unresolved.
