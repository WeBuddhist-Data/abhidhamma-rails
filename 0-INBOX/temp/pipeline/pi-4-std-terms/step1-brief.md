# Step 1 brief: the standard-term termbases for pi-4 (Puggalapaññatti), Hindi and Marathi

The user asked (2026-12-03): "do the same for pi4 hindi and marathi", i.e. the work done for pi-1, pi-2 and pi-3. This
is **step 1** of `0-INBOX/temp/pipeline/standard-terms-hi-mr-brief.md` for pi-4. **Read that brief in full first**;
its standing rules apply. Run on macOS: ignore its Windows git path and `$env:` notes; use
`/opt/homebrew/Caskroom/miniconda/base/bin/python3 -I -X utf8`. **Do not commit.**

**The disk is slow and iCloud-synced**: keep each shell command short, run anything over a minute in the background,
read large files by line ranges (≤150 lines), save notes in `pi-4-std-terms/notes.md` after every few steps (you may be
stopped and resumed). Do not run `git status` / `git diff` on the whole repo (they hang). If a read fails with
"Operation timed out" or a file reads empty, run `brctl download <path>` and wait until `ls -lO <path>` no longer says
`dataless`.

## Read first

1. `0-INBOX/temp/pipeline/standard-terms-hi-mr-brief.md` (steps, standing rules).
2. `AI_translation/audience_profile/tipitaka-practitioner.md`: it **governs**.
3. **The pi-3 work, the latest and best template** (`0-INBOX/temp/pipeline/pi-3-std-terms/`): `step1-brief.md`,
   `summary.md` (incl. "Step-1 review corrections applied" and "Termbase sync applied (2026-12-03)"), `decisions.md`
   (D30–D34 and the open items), `term-list.md`, `APPROVED.md` (both sections) and `APPROVED-current.sha256`,
   `review-terms.md` (what a fresh reviewer found in the pi-3 draft: avoid it here from the start, above all a
   formula built with the wrong case, a bracket row on the wrong word, plain words left in phrase entries, titles
   that drift from pi-1's approved text), `footnotes-{hi,mr}.tsv`, `brackets.tsv`, the termbases
   `pi-3-pali-{hindi,marathi}-termbase-std.md`, the scripts (`terms.py`, `build_std.py`, `profile_rules.py` with its
   `PI3_FIX` / `PI3_SYNC` stages, `make_term_list.py`, `check_std.py`, `translit.py`), and the termbase proposals that
   the texts needed (`hi/report.md`, `mr/report.md` § "Termbase proposals"): build them in from the start.
4. pi-2 and pi-1 where pi-3 points back to them (`pi-2-std-terms/`, `pi-1-std-terms/`: `term-list.md`,
   `decisions.md`, `APPROVED.md`).
5. `0-INBOX/temp/pipeline/hindi-style.md`, `marathi-style.md`, section "Standard Buddhist terms".

## The rule for pi-4: build on the approved pi-1, pi-2 and pi-3, profile from the start

- **Every term pi-1, pi-2 or pi-3 decided keeps its latest approved form** (pi-3's re-approved state wins, then
  pi-2's, then pi-1's): same standard word, Pāli bracket, footnote text, gender. Do not re-decide them; note any whose
  form does not fit a pi-4 context as a decision for the user.
- **New pi-4 terms** follow the profile directly: Sanskrit-form standard terms; धम्म / कम्म in every sense; निर्वाण;
  conjunct spelling as before (स्कन्ध, आलम्बन, इन्द्रिय; the संग्रह anusvāra exception); the Pāli form for the
  first-use bracket where the forms differ (`translit.py`); no Urdu-Persian or English loans where an established
  literary word exists; honorifics भगवान, तथागत, भिक्षु / MR भिक्षू; मिथ्या / सम्यक.
- **The Puggalapaññatti's own vocabulary** needs care. Decide once, consistently, and check against
  `1-SOURCES/Text/pi-4.md` and `1-SOURCES/Commentaries/pi-puggalapannatti-atthakatha.md`:
  - *puggala* and *paññatti* (the book's title and the "designation of persons" formula; the six paññattis of the
    mātikā: khandha-, āyatana-, dhātu-, sacca-, indriya-, puggala-paññatti);
  - the noble persons and the seven / eight types: sotāpanna, sakadāgāmī, anāgāmī, arahant, the path / fruit
    stages (*sotāpattiphalasacchikiriyāya paṭipanna* …), saddhānusārī, dhammānusārī, saddhāvimutta, diṭṭhippatta,
    kāyasakkhī, ubhatobhāgavimutta, paññāvimutta; samayavimutta / asamayavimutta, kuppadhamma / akuppadhamma,
    parihānadhamma, cetanābhabba, anurakkhanābhabba, puthujjana, gotrabhū, bhayūparata / abhayūparata, bhabbāgamana,
    niyata / aniyata, sekha / asekha (pi-1 footnote), the anāgāmī kinds (antarāparinibbāyī …), kolaṃkola,
    ekabījī, sattakkhattuparama, sammāsambuddha / paccekasambuddha;
  - the faults and qualities in the dyads and triads (kodha, upanāha, makkha, paḷāsa, issā, macchariya, māyā,
    sāṭheyya, ahirika, anottappa, dovacassatā, pāpamittatā … and their opposites), with the pi-1 / pi-2 forms where
    those books have them;
  - the similes (rain clouds, mice, mangoes, pots, pools, bulls, elephants, horses …): keep everyday words for the
    simile images; only the doctrinal terms become standard terms;
  - the mātikā and chapter titles (ekaka- … dasaka-puggalapaññatti).
- **Footnotes:** the pi-1/pi-2/pi-3 policy (readers know the standard terms): footnote only where an everyday sense
  would mislead or the term is rare and technical; carried footnotes keep their text; new ones only if they meet that
  bar (some person types may, e.g. *kāyasakkhī*, *diṭṭhippatta*, *gotrabhū*); expect few.
- **Keep apart** what the plain merged, as before (*viññāṇa* / *cetanā*, *citta* / *mano*, *hetu* / *mūla* /
  *paccaya*, *kāma* / work …), plus whatever pi-4 merges (check the person types against each other, *vimutti* /
  *vimokkha*, *sīla* / *vata*, *samādhi* / *samāpatti*, *paññā* / *ñāṇa*).
- **Meaning:** the pi-4 plain was never meaning-checked. Apply the earlier term-level meaning fixes wherever pi-4 has
  them, and list any other meaning errors in the plain pi-4 termbase entries (check doubtful ones against the Pāli and
  the aṭṭhakathā), for the step-3 rework. Phrase entries that carry a formula must use the formula's agreed form (the
  pi-3 lesson).

## Decisions

The decisions the user made in pi-1 to pi-3 are settled. List the still-open ones with their **pi-4 counts**, options
and a recommendation (D19 Marathi conjuncts; the D30 / D33 / D34 back-port; D33 मृत्यु / मरण; अप्रमाण …), but draft
with the current approved state. Add the genuinely new pi-4 decisions (the person types and the title, at least).
Short.

## Scope

- **Draft only:** **do not change any translation text**, termbase in use, track copy, `1-SOURCES/` or `4-SYSTEM/`,
  or anything in `pi-1-std-terms/`, `pi-2-std-terms/`, `pi-3-std-terms/`. Everything goes in
  `0-INBOX/temp/pipeline/pi-4-std-terms/`.
- **No commits. Do not start other agents.** Never write "seed".
- The copyrighted references (`0-INBOX/temp/language-priority/copyrighted-reference/`, git-excluded) may be used
  **only to check**, as counts; **never quote them**. Evidence comes from the free books in
  `0-INBOX/temp/language-priority/free-books-text/` and the count tables in `marathi-hindi-terms-*.md` there.
- Files: create with Write/Edit at full paths. If the harness refuses a `.md` write, put that file's text in your reply.

## Inputs

- Plain termbases: `AI_translation/hindi/pi-4-pali-hindi-termbase-plain.md`,
  `AI_translation/marathi/pi-4-pali-marathi-termbase-plain.md` (2,144 lines each). **Back them up first** into
  `backup-{hi,mr}-plain/` with `backup-plain-SHA256SUMS`; the build reads the backup.
- Keyword maps: `AI_translation/{hindi,marathi}/pi-4-keywords-by-reference-pali-{hindi,marathi}-plain.md`.
- Text (to count and check context only): `AI_translation/{hindi,marathi}/pi-4-{hindi,marathi}-plain-rails_split_chapters/`
  (mātikā, 10 chapters, preamble), Pāli `1-SOURCES/Text/pi-4.md` and `AI_translation/pali/pi-4_split_chapters/`.

## Deliverables (in `0-INBOX/temp/pipeline/pi-4-std-terms/`)

1. **Scripts**, adapted copies of the pi-3 ones (do not edit pi-1/2/3 files): `terms.py` (pi-1 / pi-2 / pi-3 rows
   carried as they are, plus the new pi-4 rows, each marked `pi-1`, `pi-2`, `pi-3` or `new`), `build_std.py`
   (Pāli-anchored rules: a rule touches an entry only when its Pāli key has the term), `profile_rules.py`,
   `make_term_list.py`, `check_std.py`. Reproducible: `build_std.py --write` regenerates every output.
2. **`term-list.md`** (same columns as pi-3, with `pali_bracket` and `from`), only terms that occur in pi-4.
3. **`brackets.tsv`**, **`footnotes-hi.tsv`**, **`footnotes-mr.tsv`** (pi-3 format).
4. **`pi-4-pali-hindi-termbase-std.md`** and **`pi-4-pali-marathi-termbase-std.md`**: copies of the plain termbases,
   same Pāli sense list and order; renderings changed to the standard terms, inflected for each entry; everything else
   unchanged. Fix any "; " inside a gloss that breaks the adherence parser.
5. **`decisions.md`**, **`summary.md`**: changed-entry counts per termbase; gender changes (Marathi m/f/n); merged /
   phrase-long terms; the meaning errors found for step 3; step-3 notes (the person-type definitions, the similes, the
   lists).
6. **Checks** (`check_std.py` → `check-results.txt`): every line parses (also as `adherence_loose.py` and the Hindi
   adherence parser read it); agreement scan around every changed term; no removed form left (धर्म, कर्म except
   कर्मान्त, ग़लत, anusvāra spellings, nuqta loans …); every carried pi-1/2/3 term has its approved form.

## Reply

Short: number of terms (pi-1 / pi-2 / pi-3 carried / new); the footnoted terms (one line); new decisions and the open
ones with pi-4 counts (one line each); changed-entry counts for both termbases; check results; meaning errors found
(count, top few).
