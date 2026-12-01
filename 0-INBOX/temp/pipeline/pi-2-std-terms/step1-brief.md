# Step 1 brief: the standard-term termbases for pi-2 (Vibhaṅga), Hindi and Marathi

The user asked (2026-11-30): "do the same for pi2 hindi and marathi", i.e. the work done for pi-1. This is **step 1**
of `0-INBOX/temp/pipeline/standard-terms-hi-mr-brief.md` for pi-2. **Read that brief in full first**; its standing
rules apply. Run on macOS: ignore its Windows git path and `$env:` notes; use `git` and
`/opt/homebrew/Caskroom/miniconda/base/bin/python3 -I -X utf8`.

## Read first

1. `0-INBOX/temp/pipeline/standard-terms-hi-mr-brief.md` (steps, standing rules).
2. `AI_translation/audience_profile/tipitaka-practitioner.md`: it **governs** (in use since 2026-11-30).
3. The approved pi-1 work in `0-INBOX/temp/pipeline/pi-1-std-terms/`: `term-list.md`, `decisions.md`,
   `corrections-log.md`, `summary.md`, `APPROVED.md` (all its re-approval sections), `footnotes-hi.tsv`,
   `footnotes-mr.tsv`, `brackets.tsv`, the approved termbases `pi-1-pali-{hindi,marathi}-termbase-std.md`, the
   scripts (`terms.py`, `build_std.py`, `profile_rules.py`, `make_term_list.py`, `check_std.py`, `translit.py`,
   `termbase_loans.py`), and the step-6 reviews `hi/review6-hi.md`, `mr/review6-mr.md`.
4. `0-INBOX/temp/pipeline/hindi-style.md`, `marathi-style.md`, section "Standard Buddhist terms (2026-11-30, pi-1 onwards)".

## The rule for pi-2: build on the approved pi-1, profile from the start

- **Every term pi-1 decided keeps its approved pi-1 form** (the latest approved state, after the step-6 corrections and
  the loans section of `APPROVED.md`): same standard word, same Pāli bracket, same footnote text, same gender. Do not
  re-decide them. Note any pi-1 term whose pi-1 form does not fit a pi-2 context, as a decision for the user.
- **New pi-2 terms** follow the profile directly (no first draft to correct): Sanskrit-form standard terms; धम्म / कम्म
  in every sense; निर्वाण; spelling with conjuncts as in pi-1 (स्कन्ध, आलम्बन, इन्द्रिय); the Pāli form for the first-use
  bracket where the forms differ (Chaṭṭha Saṅgāyana spelling, via `translit.py`); no Urdu-Persian or English loans
  where an established literary word exists (the pi-1 loan replacements apply: श्वेत, ध्वनि / शब्द, बल, मृदु, वस्तु …);
  honorifics भगवान, तथागत, भिक्षु / MR भिक्षू; मिथ्या / सम्यक.
- **Footnotes:** the pi-1 policy (profile: the readers know the standard terms). Keep a footnote only where an everyday
  sense would mislead these readers or the term is rare and technical. The pi-1 footnoted terms keep their footnotes
  (same text) where they occur in pi-2. New ones only if they meet that bar; expect few.
- **Keep apart** what the plain merged, as in pi-1 (*citta* / *mano*, *samādhi* / *ekaggatā*, *phassa* / *phoṭṭhabba*,
  *hetu* / *mūla* / *paccaya*, *viññāṇa* / *cetanā*), plus whatever pi-2 merges (check e.g. *vedanā* / *vedayita*,
  *taṇhā* / *rāga* / *lobha*, *ñāṇa* / *paññā* / *vijjā*, *sacca*, *dukkha* senses).
- **Meaning:** the pi-2 plain was never meaning-checked like the pi-1 Hindi (2026-11-27). The plain Hindi pi-2
  termbase still has चेतना for *viññāṇa*; Marathi likely too. Apply the pi-1 term-level meaning fixes (*viññāṇa*
  विज्ञान, *paṭicca*, *sakkāyadiṭṭhi*, *sīlabbataparāmāsa*, *upādiṇṇa*, *siyā* …) wherever pi-2 has them, and list any
  other meaning errors you find in the plain pi-2 termbase entries (check doubtful ones against
  `1-SOURCES/Text/pi-2.md` and `1-SOURCES/Commentaries/pi-vibhanga-atthakatha.md`), for the step-3 rework.

## The pi-1 decisions still open matter more in pi-2

pi-1 left these open (`pi-1-std-terms/decisions.md`): D5b (*sasaṅkhāra*, *saṅkhata* / *asaṅkhata*), D15a (*paṭipadā*),
D15b (sense names आँख … vs चक्षु …), D16 (title spelling), D17 (*vāyāma*), D19 (Marathi conjunct spelling). The
Vibhaṅga uses several of them heavily (the Sacca-, Magga-, Sammappadhāna-, Āyatana- and Dhātuvibhaṅga).
- **Draft** with the current approved pi-1 state for each (so pi-1 and pi-2 stay consistent).
- In `decisions.md`, give each of them its **pi-2 count** (entries and text occurrences), the options and a
  recommendation, so the user can decide them once for both books. Do not change pi-1.

## Scope

- **Draft only:** **do not change any translation text**, termbase in use, track copy, `1-SOURCES/` or `4-SYSTEM/`,
  or anything in `pi-1-std-terms/`. Everything goes in `0-INBOX/temp/pipeline/pi-2-std-terms/`.
- **No commits. Do not start other agents** (the brief says ask before parallel agents). Never write "seed".
- The copyrighted references (`0-INBOX/temp/language-priority/copyrighted-reference/`, git-excluded) may be used
  **only to check**, as counts; **never quote them**. Evidence comes from the free books in
  `0-INBOX/temp/language-priority/free-books-text/` and the count tables in `marathi-hindi-terms-*.md` there.
- Files: create with Write/Edit at full paths. If the harness refuses a `.md` write, put that file's text in your reply.

## Inputs

- Plain termbases: `AI_translation/hindi/pi-2-pali-hindi-termbase-plain.md`,
  `AI_translation/marathi/pi-2-pali-marathi-termbase-plain.md` (≈ 4,970 entries each).
- Keyword maps: `AI_translation/{hindi,marathi}/pi-2-keywords-by-reference-pali-{hindi,marathi}-plain.md`.
- Text (to count and to check context only): `AI_translation/{hindi,marathi}/pi-2-{hindi,marathi}-plain-rails_split_chapters/` (18 chapters + preamble), Pāli `1-SOURCES/Text/pi-2.md`.

## Deliverables (in `0-INBOX/temp/pipeline/pi-2-std-terms/`)

1. **Scripts**, adapted copies of the pi-1 ones (do not edit the pi-1 files): `terms.py` (pi-1 rows carried over as
   they are, plus the new pi-2 rows, each marked `pi-1` or `new`), `build_std.py` (Hindi and Marathi with their own
   Pāli-anchored rules: a rule touches an entry only when its Pāli key has the term; no dependence on the pi-1
   practitioner engine unless you copy what you need), `profile_rules.py`, `make_term_list.py`, `check_std.py`.
   The build must be reproducible: `build_std.py --write` regenerates every output.
2. **`term-list.md`**: the one term list, same columns as pi-1 (with `pali_bracket` and a `from` column pi-1 / new).
   Only the terms that occur in pi-2.
3. **`brackets.tsv`**, **`footnotes-hi.tsv`**, **`footnotes-mr.tsv`** (pi-1 format; the pi-1 rows that occur in pi-2
   plus any new).
4. **`pi-2-pali-hindi-termbase-std.md`** and **`pi-2-pali-marathi-termbase-std.md`**: copies of the plain termbases,
   same Pāli sense list and order; renderings changed to the standard terms, inflected for each entry; everything else
   unchanged. Fix any "; " inside a gloss that breaks the adherence parser (as pi-1's *indriyabaddha*).
5. **`decisions.md`**: only what is genuinely new or open for pi-2, plus the carried-over open pi-1 decisions with their
   pi-2 counts (above). Each with options and a recommendation. Short.
6. **`summary.md`**: changed-entry counts per termbase; terms with a gender change (need step-3 rework); the
   merged / phrase-long terms that a simple swap cannot do; the meaning errors found for step 3; step-3 notes.
7. **Checks** (`check_std.py` → `check-results.txt`): every line parses (also as `adherence_loose.py` and the Hindi
   adherence parser read it); an agreement scan around every changed term; no removed form left (धर्म, कर्म except
   कर्मान्त, ग़लत, the anusvāra spellings, nuqta loans …); every pi-1 carried term has its approved pi-1 form.

## Reply

Short: number of terms (pi-1 carried / new); the footnoted terms (one line); new decisions and the carried-over open
ones with pi-2 counts (one line each); changed-entry counts for both termbases; check results; meaning errors found
(count, top few).
