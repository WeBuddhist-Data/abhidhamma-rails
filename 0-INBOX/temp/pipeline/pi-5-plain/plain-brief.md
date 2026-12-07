# Brief: Hindi and Marathi pi-5 (Kathāvatthu) on the plain profile, as pi-3 and pi-4

The user (2026-12-07): "after that start your work with pi5", following pi-3 and pi-4. The senior's direction (2026-12-06)
is "continue as you are doing, but put the translation in inbox". So do for pi-5 what was done for pi-4 (commit d9dfb515)
and pi-3, which followed pi-1 and pi-2.

## Read first

- **The pi-4 template, in full:** `pi-4-std-terms/plain-brief.md`, `plain-approval.md`, and `plain-report.md` (Phase A, Phase
  B and the later fixes, including the pitfalls). Also `plain-fix/README.md`, `plain-fix-mr/README.md`, and the scripts in
  `pi-4-std-terms/plain-fix/`, `plain-fix-mr/` and `plain-fix/phaseB/`: `itemcheck.py`, `align_check_strict.py`, the
  offline linter runner, and `pi-3-std-terms/plain-fix-mr/phaseB-fix/barecheck.py`. Also read `pi-3-std-terms/plain-report.md`.
  **Copy them and adapt them into `0-INBOX/temp/pipeline/pi-5-plain/plain-fix/` (Hindi) and `plain-fix-mr/` (Marathi). Never
  edit the pi-3 or pi-4 files.**
- The plain books to match, most authoritative first: pi-1, pi-2, pi-3, pi-4. pi-1 and pi-2 are the Hindi and Marathi tracks
  and termbases in `3-TRANSFORMATIONS/Translations/{hi,mr}-…/`. pi-3 and pi-4 are the inbox copies in
  `pi-{3,4}-std-terms/plain-out/`. The profile is `AI_translation/audience_profile/plain.md`.

## pi-5 now

- Hindi and Marathi chapters: `AI_translation/{hindi,marathi}/pi-5-*-plain-rails_split_chapters/` (preamble + 31 files,
  1400 blocks, about 2.3 MB per book; five times pi-4). **Back them up first** into `pi-5-plain/backup-{hi,mr}-text/` with
  SHA256SUMS, and start from those copies.
- The tracks `3-TRANSFORMATIONS/…/pi-5-{hindi,marathi}-plain.md` have:
  - ↩️ markers: Hindi 2416, Marathi 2415, against 2418 in the Pāli `1-SOURCES/Text/pi-5.md`. Fix the difference so the
    per-segment counts equal the Pāli's.
  - 137 inline notes each.
  - No footnotes.
- **No standard-terms chain exists for pi-5** in either language. Build both re-runs directly: Pāli-anchored, count-checked,
  with counts frozen (as the pi-4 Marathi was built).
- **No Pāli subtitle copy `pi-5-subtitle.md` exists**, so make no Hindi or Marathi subtitle copies. Do not create one in
  `1-SOURCES/`. Say so in the report.
- The old Marathi pi-5 work folder `pi-5-mr/` may help with alignment checks. Read it only; do not change it.

## Where the results go

Nothing is written into `AI_translation/` or `3-TRANSFORMATIONS/`; they stay as HEAD has them. Every finished file goes into
`0-INBOX/temp/pipeline/pi-5-plain/plain-out/`, keeping the repo-relative path below it, as pi-4 did:
- the chapters;
- the book `pi-5-{hindi,marathi}-plain.md`;
- both termbases per language;
- the track, with its IDs kept (`text_id`, `edition_id`, the source IDs);
- linter and parser outputs in `plain-out/4-SYSTEM/scripts/…/output/`, run **offline**, with the scripts unchanged.

Point the transclusion check at the inbox copies.

## Phase A: drafts only

1. **Re-run** from the plain chapters, without loans, brackets or footnotes stages. Set the term families to **pi-1's**
   renderings; where pi-1 lacks a term, use pi-2's, then pi-3's, then pi-4's (all as approved on the plain profile). Write
   `out-pi1/` with 0 count errors. Everyday words stay where pi-1 / pi-2 keep them. Ignore `out-same/` (there is no std
   chain to mirror).
2. **Meaning check:** there is no std review of pi-5, so read the recurring debate frames against the Pāli, each one once:
   - *puggalo upalabbhati saccikaṭṭhaparamaṭṭhenā*;
   - *ājānāhi niggahaṃ*;
   - *hañci … tena vata re vattabbe*;
   - *anulomapañcaka / paṭikamma / niggaha / upanayana / niggamana*;
   - *sakavādī / paravādī*;
   - *na hevaṃ vattabbe*;
   - *āmantā*.

   Also read the term families you change. Fix clear meaning errors as Pāli-anchored, count-checked rules, in both languages
   alike where both have the fault. Log each fix and mark it for the user. Report the doubtful ones without applying them.
3. **Term verdicts:** write `famcmp.tsv` with one row per family: the plain pi-5 form, the pi-1 / pi-2 / pi-3 / pi-4 forms,
   the proposed form, and the count. Add samples. **Mark every family where you had to choose**, including the debate
   vocabulary (*vāda*, *sakavāda / paravāda*, *niggaha*, *paṭikamma*, *laddhi*), the schools' names, the person and path
   terms already settled in pi-4, *paññatti*, and the chapter titles (*kathā*).
4. **Termbase draft** in line with the text. The book title stays as it is in use (no bracket gloss in the heading, the
   closing line or the termbase). Section titles follow pi-1's wording where the Pāli matches; run the titles check.
5. **Footnotes list:** each term once in the book, at its first use in running text (never in a heading), as `[^fN]` in
   reading order. Reuse the pi-1 / pi-2 / pi-3 / pi-4 wording for every shared term and cite the source note. Mark NEW ones.
6. **Notes:** list all 137 notes per language with their block. Propose पाठभेद (a real reading difference) or वर्तनी-भेद /
   लेखनभेद (spelling only), as pi-1 to pi-4 decided. Write references in the language, and give the Pī. edition the name
   pi-4 used. Flag anything added in translation. Split both languages the same way.
7. **Checks** on the drafts, as in pi-4:
   - `check_chapter_ids`, `align_check --all`, `align_check_strict`, `itemcheck`, `barecheck`, `align_hidden`;
   - agreement scans, plus Marathi read by hand around every term whose gender changes;
   - the …पे०… count;
   - footnotes paired and in order;
   - no Pāli brackets, and no धर्म / कर्म except कर्मान्त;
   - the titles check.

**Then stop and report.** The user approves the term verdicts, the meaning fixes, the NEW footnotes and the notes split.

## Phase B: after the user's approval (do not start before)

Do it as pi-4 did, but write **into `pi-5-plain/plain-out/`** only:
- the chapters, both termbases, the book rebuild and the track rebuild, with its IDs and the transclusion check;
- the ↩️ markers carried over and re-placed so each piece ends where its Pāli piece ends. Each segment's piece count must
  equal the Pāli's. Run `itemcheck`, `barecheck` and the scan for cuts inside a phrase or a durchen lemma;
- the upload copy, with durchens `[^dN]`, spelling notes dropped, and a blank line before the durchen definitions;
- linter and parser outputs, **offline**, with the language list set from the local cache before the first run.

No subtitle copies (see above), no upload and no API calls.

## Standing rules

- No commit, stash, reset or branch switch. Do not start other agents.
- Do not change `1-SOURCES/`, `4-SYSTEM/`, `AI_translation/`, `3-TRANSFORMATIONS/`, the pi-1 to pi-4 files, or `pi-5-mr/`.
- Never write the word "seed". Copyrighted references: give counts only.
- Python: `/opt/homebrew/Caskroom/miniconda/base/bin/python3 -I -X utf8`. In zsh, use arrays for file lists, and never use
  `path` as a variable name.
- In zsh, write `${C}:refs`, not `$C:refs` (the `:r` modifier).
- The disk is slow and synced to iCloud:
  - use short commands, and run anything over a minute in the background;
  - read files by line ranges of at most 150 lines;
  - write notes in `plain-fix/notes.md` and `plain-fix-mr/notes.md` as you go, since you may be stopped and resumed;
  - use `brctl download` for files that are not on disk;
  - never run `git status` or `git diff` on the whole repo.
- The book is large, so work chapter by chapter and keep a progress line per chapter in `notes.md`.

## Report

Write `pi-5-plain/plain-report.md` (Phase A now, Phase B appended later) and the two READMEs, as pi-4 did:
- counts, and the families changed with their source;
- the meaning fixes;
- **the decisions for the user, as short numbered lists**;
- checks;
- 8 before / after samples per language;
- anything unresolved.

Keep your reply short.

## Change (the user, 2026-12-07): no subtitle work

"dont worry about the subtitle for now, senior will do it". For pi-5, do no subtitle work:
- do not fix the ↩️ counts;
- do not re-place cuts or run the cut checks;
- make no subtitle copies.

In Phase B, carry the existing ↩️ markers over as they are, and list any that cannot be carried. The senior does the
subtitle markers.
