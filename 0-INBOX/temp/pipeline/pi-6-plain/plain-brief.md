# Brief: Hindi and Marathi pi-6 (Yamaka) on the plain profile, as pi-3, pi-4 and pi-5

The user (2026-12-07): "commit and push … after that continue with pi6". pi-5 was pushed as 9e3e622b. The senior's direction
(2026-12-06) is "continue as you are doing, but put the translation in inbox". The user (2026-12-07): "dont worry about the
subtitle for now, senior will do it". So do for pi-6 what was done for pi-5, with no subtitle work.

## Read first

- **The pi-5 template, in full:** `pi-5-plain/plain-brief.md`, `plain-approval.md`, `plain-report.md` (Phase A and Phase B,
  including the review leftovers and the second scan), the READMEs and notes in `pi-5-plain/plain-fix/` and `plain-fix-mr/`,
  and the scripts there and in `plain-fix/phaseB/`. Also skim `pi-4-std-terms/plain-report.md` for the pitfalls. **Copy the
  scripts and adapt them into `0-INBOX/temp/pipeline/pi-6-plain/plain-fix/` (Hindi) and `plain-fix-mr/` (Marathi). Never edit
  the pi-3, pi-4 or pi-5 files.**
- The plain books to match, most authoritative first: pi-1, pi-2, pi-3, pi-4, pi-5. pi-1 and pi-2 are the tracks and
  termbases in `3-TRANSFORMATIONS/Translations/{hi,mr}-…/`; pi-3, pi-4 and pi-5 are the inbox copies in
  `pi-{3,4}-std-terms/plain-out/` and `pi-5-plain/plain-out/`. The profile is `AI_translation/audience_profile/plain.md`.
- **The senior's new Pāli footnotes** (commits c20219a2 and 2abf7468, 2026-12-07):
  `0-INBOX/temp/pipeline/pali-footnotes/decisions.md`. The Pāli roots, pi-6 included, now carry editor's notes, citations
  and speaker labels as `[^fN]` footnotes, and a few durchens became footnotes. The senior applied this to English only.
  **Do not apply it to Hindi or Marathi.** Our own term footnotes stay as in pi-5. For bracket and durchen counts, compare
  against the Pāli as it was before the change: `git show d9dfb515:1-SOURCES/Text/pi-6.md` into `pi-6-plain/pali-before.md`
  (read only). In the report, say what the senior's change would touch in pi-6 Hindi / Marathi (counts only).

## pi-6 now

- Hindi and Marathi chapters: `AI_translation/{hindi,marathi}/pi-6-*-plain-rails_split_chapters/` (44 files each, about 6 MB
  per book; two and a half times pi-5). Many are iCloud-evicted: run `brctl download` on the folders and wait until the
  sizes are real. **Back them up first** into `pi-6-plain/backup-{hi,mr}-text/` with SHA256SUMS, and start from those copies.
  Put any iCloud «… 2.md» duplicates aside, as pi-5 did.
- Tracks: `3-TRANSFORMATIONS/…/pi-6-{hindi,marathi}-plain.md`. Take the counts yourself (blocks, ↩️, inline notes,
  …पे०…, brackets) and put them in notes.md first.
- **No standard-terms chain exists for pi-6.** Build both re-runs directly: Pāli-anchored, count-checked, counts frozen, as
  pi-5 did.
- No subtitle work: do not fix ↩️ counts, re-place cuts, run the cut checks or make subtitle copies. In Phase B carry the
  existing markers over as they are, and list any that cannot be carried.
- The old Marathi work folder `pi-6-mr/` may help with alignment checks. Read it only.

## Where the results go

Nothing is written into `AI_translation/` or `3-TRANSFORMATIONS/`. Every finished file goes into
`0-INBOX/temp/pipeline/pi-6-plain/plain-out/`, keeping the repo-relative path below it, as pi-5 did: the chapters, the book,
both termbases per language, the track with its IDs kept, and the linter and parser outputs (offline, scripts unchanged).
Point the transclusion check at the inbox copies.

## Phase A: drafts only

1. **Re-run** from the plain chapters. Term families take **pi-1's** renderings; where pi-1 lacks a term, pi-2's, then
   pi-3's, pi-4's, pi-5's, as approved. Write `out-pi1/` with 0 count errors. Everyday words stay where pi-1 / pi-2 keep them.
2. **Pāli-anchored rules from the start.** pi-5's review found plain wording left in emphatic (-च / ही), truncated
   («…पे०…») and title / closing-line forms, and in compounds. Build those forms into the families from the start, and
   run the leftover scan (pi-5's second scan) before reporting. Headings and their closing lines must agree.
3. **Meaning check:** read the recurring Yamaka frames against the Pāli once each, in both languages:
   - the three sections *paṇṇattivāra / pavattivāra / pariññāvāra*, and *uddesa / niddesa*;
   - *anuloma / paccanīka* questions and the *padasodhana* and *padasodhanamūlacakka* rounds;
   - *yassa … tassa …*, *yattha … tattha …*, *yassa yattha …*;
   - the tenses *uppajjati / uppajjittha / uppajjissati*, *nirujjhati …*, and *uppajjamāna / nirujjhamāna*;
   - the answers *āmantā*, *no*, and the qualified answers (*… na … , … ca …*).

   Also read the term families you change. Fix clear meaning errors as count-checked rules, in both languages alike where
   both have the fault; log each one and mark it for the user. Report the doubtful ones without applying them.
4. **Term verdicts:** `famcmp.tsv`, one row per family, with the plain pi-6 form, the pi-1 … pi-5 forms, the proposed form,
   the count and a sample. Mark every family where you had to choose, including the ten yamaka names (*mūla, khandha,
   āyatana, dhātu, sacca, saṅkhāra, anusaya, citta, dhamma, indriya*), the seven *anusaya*, the truths, the *saṅkhāra* triad,
   the 22 *indriya*, and the chapter titles.
5. **Termbase draft** in line with the text. The book title stays as in use, with no bracket gloss. Run the titles check.
6. **Footnotes:** each term once in the book, at its first use in running text, as `[^fN]` in reading order. Reuse the
   pi-1 … pi-5 wording and cite the source note. Mark NEW ones.
7. **Notes:** list all variant notes per language with their block; propose पाठभेद or वर्तनी-भेद / लेखनभेद as pi-5 was
   approved: the same split in both languages, the Marathi commentary names (अट्ठकथा / टीका) in both, one note form, the
   edition names as pi-5, «Ka.» and «?» unchanged. Mark doubtful ones. Flag anything added in translation. Make sure notes
   with a «;» inside their references are not missed (pi-5 missed ^5-868).
8. **Checks** on the drafts, as in pi-5: `check_chapter_ids`, `align_check --all`, `align_hidden`; the agreement scans, plus
   the Marathi read by hand around every term whose gender changes; the …पे०… count; footnotes paired and in order; no Pāli
   brackets in running text; no धर्म / कर्म except कर्मान्त; the titles check; the leftover scan.

**Then stop and report.** The user approves the term verdicts, the meaning fixes, the NEW footnotes and the notes split.

## Phase B: after the user's approval (do not start before)

As pi-5's Phase B, into `pi-6-plain/plain-out/` only: chapters, both termbases, book and track rebuilds with IDs and the
transclusion check; the ↩️ markers carried over unchanged; the upload copy with durchens `[^dN]`, spelling notes dropped, a
blank line before the durchen definitions; linter and parser outputs offline (language list set from the local cache
before the first run). If you translate durchen readings yourself, list the thin ones. No subtitle copies, no upload, no
API calls.

## Standing rules

- No commit, stash, reset or branch switch. Do not start other agents.
- Do not change `1-SOURCES/`, `4-SYSTEM/`, `AI_translation/`, `3-TRANSFORMATIONS/`, the pi-1 to pi-5 files, `pi-6-mr/` or
  `pali-footnotes/`.
- Never write the word "seed". Copyrighted references: give counts only.
- Python: `/opt/homebrew/Caskroom/miniconda/base/bin/python3 -I -X utf8`. In zsh, use arrays for file lists, never use `path`
  as a variable name, and write `${C}:refs`, not `$C:refs`.
- The disk is slow and synced to iCloud: short commands; anything over a minute in the background; read files by line ranges
  of at most 150 lines; `brctl download` for files not on disk; never run `git status` or `git diff` on the whole repo.
- The book is large: work chapter by chapter and keep a progress line per chapter in `notes.md`, so you can be stopped and
  resumed.

## Report

Write `pi-6-plain/plain-report.md` (Phase A now, Phase B appended later) and the two READMEs, as pi-5 did: counts; the
families changed with their source; the meaning fixes; **the decisions for the user, as short numbered lists**; checks;
8 before / after samples per language; the senior's footnote change as it touches pi-6; anything unresolved. Keep your reply
short.
