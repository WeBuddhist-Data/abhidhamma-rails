# Brief: Hindi and Marathi pi-7 (Paṭṭhāna) on the plain profile, as pi-5 and pi-6

The user (2026-12-08): "dont commit anything for now, start with pi7". pi-5 is pushed (9e3e622b); pi-6 is done in the inbox
and not committed. The senior's direction (2026-12-06) is "continue as you are doing, but put the translation in inbox", and
the user (2026-12-07): "dont worry about the subtitle for now, senior will do it". So do for pi-7 what was done for pi-6, with
no subtitle work.

## Read first

- **The pi-6 template, in full:** `pi-6-plain/plain-brief.md`, `plain-approval.md`, `plain-report.md` (Phase A and Phase B),
  the READMEs and notes in `pi-6-plain/plain-fix/` and `plain-fix-mr/`, and their scripts (and `plain-fix/phaseB/`). Also
  read `pi-5-plain/plain-approval.md` and the pi-5 review leftovers in `pi-5-plain/plain-report.md`. **Copy the scripts and
  adapt them into `0-INBOX/temp/pipeline/pi-7-plain/plain-fix/` (Hindi) and `plain-fix-mr/` (Marathi). Never edit the pi-3 to
  pi-6 files.**
- The plain books to match, most authoritative first: pi-1, pi-2, pi-3, pi-4, pi-5, pi-6. pi-1 and pi-2 are the tracks and
  termbases in `3-TRANSFORMATIONS/Translations/{hi,mr}-…/`; pi-3 to pi-6 are the inbox copies in
  `pi-{3,4}-std-terms/plain-out/`, `pi-5-plain/plain-out/` and `pi-6-plain/plain-out/`. The profile is
  `AI_translation/audience_profile/plain.md`.
- **The tika and duka names** (the chapter titles: kusalattika, vedanāttika, hetuduka …) are the Dhammasaṅgaṇī mātikā. Their
  wording follows **pi-1's mātikā headings** where the Pāli matches. Run the titles check against pi-1.
- **The senior's new Pāli footnotes** (`0-INBOX/temp/pipeline/pali-footnotes/decisions.md`): **do not apply them to Hindi or
  Marathi.** Compare brackets and durchens against the Pāli before that change: `git show d9dfb515:1-SOURCES/Text/pi-7.md`
  into `pi-7-plain/pali-before.md` (read only). In the report, give counts of what the change would touch in pi-7 (the Pāli
  now has 8 footnotes and 22 durchens).

## pi-7 now

- Hindi and Marathi chapters: `AI_translation/{hindi,marathi}/pi-7-*-plain-rails_split_chapters/` (75 files each, about
  14 MB per book: 2.4 times pi-6, the largest book). Many will be iCloud-evicted: run `brctl download` on the folders and wait
  until the sizes are real. **Back them up first** into `pi-7-plain/backup-{hi,mr}-text/` with SHA256SUMS, and start from those
  copies. Put any iCloud «… 2.md» duplicates aside.
- Tracks: `3-TRANSFORMATIONS/…/pi-7-{hindi,marathi}-plain.md`. Take the counts yourself (blocks, ↩️ (the Pāli has 27464),
  inline notes, …पे०… (the Pāli has 12984 «pe…»), brackets) and put them in notes.md first.
- **No standard-terms chain exists for pi-7.** Build both re-runs directly: Pāli-anchored, count-checked, counts frozen.
- No subtitle work: do not fix ↩️ counts, re-place cuts, run the cut checks or make subtitle copies. In Phase B carry the
  existing markers over as they are, and list any that cannot be carried.
- Old work folders `pi-7-mr/` and `pi-7-en/` may help with alignment checks. Read them only.

## Where the results go

Nothing is written into `AI_translation/` or `3-TRANSFORMATIONS/`. Every finished file goes into
`0-INBOX/temp/pipeline/pi-7-plain/plain-out/`, keeping the repo-relative path below it, as pi-6 did: chapters, book, both
termbases per language, the track with its IDs kept, and linter and parser outputs (offline, scripts unchanged). Point the
transclusion check at the inbox copies.

## Phase A: drafts only

1. **Re-run** from the plain chapters. Term families take **pi-1's** renderings; where pi-1 lacks a term, pi-2's, then pi-3's
   to pi-6's, as approved. Write `out-pi1/` with 0 count errors. Everyday words stay where pi-1 / pi-2 keep them.
2. **Pāli-anchored rules from the start**, with the emphatic (-च / ही), truncated («…पे०…»), heading / closing-line and compound
   forms built into every family, as pi-6 did. Run the leftover scan before reporting.
3. **Meaning check:** read the recurring Paṭṭhāna frames against the Pāli once each, in both languages:
   - the 24 paccaya names (hetu, ārammaṇa, adhipati, anantara, samanantara, sahajāta, aññamañña, nissaya, upanissaya, purejāta,
     pacchājāta, āsevana, kamma, vipāka, āhāra, indriya, jhāna, magga, sampayutta, vippayutta, atthi, natthi, vigata, avigata),
     and the instrumental *hetupaccayena paccayo* / locative *hetuyā* forms;
   - the seven vāras (*paṭicca, sahajāta, paccaya, nissaya, saṃsaṭṭha, sampayutta, pañhā*);
   - *anuloma / paccanīya / anulomapaccanīya / paccanīyānuloma*;
   - *X dhammaṃ paṭicca Y dhammo uppajjati hetupaccayā*, and *na hetupaccayā*;
   - the number lines (*hetuyā nava, ārammaṇe tīṇi …*);
   - *ārabbha*, *garuṃ katvā*, *assādeti abhinandati*, *upanissāya*.

   Also read the term families you change. Fix clear meaning errors as count-checked rules, in both languages alike where both
   have the fault; log each one and mark it for the user. Report doubtful ones without applying them.
4. **Term verdicts:** `famcmp.tsv`, one row per family, with the plain pi-7 form, the pi-1 … pi-6 forms, the proposed form, the
   count and a sample. Mark every family where you had to choose, including the 24 paccaya names, the vāra names, the tika /
   duka names, and the chapter titles.
5. **Termbase draft** in line with the text. The book title stays as in use, with no bracket gloss. Run the titles check.
6. **Footnotes:** each term once in the book, at its first use in running text, as `[^fN]` in reading order. Reuse the
   pi-1 … pi-6 wording and cite the source note. Mark NEW ones (the paccaya names are likely to need some).
7. **Notes:** list all variant notes per language with their block; propose पाठभेद or वर्तनी-भेद / लेखनभेद as pi-5 and pi-6 were
   approved (the same split in both languages, the Marathi commentary names in both, one note form with the label written
   out for each reading after «;», the edition names as pi-5, «Ka.» and «?» unchanged). Mark doubtful ones. Flag anything
   added in translation.
8. **Checks** on the drafts, as in pi-6: `check_chapter_ids`, `align_check --all`, `align_hidden`; the agreement scans, plus the
   Marathi read by hand around every term whose gender changes; the …पे०… count; footnotes paired and in order; no Pāli
   brackets in running text; no धर्म / कर्म except कर्मान्त; the titles check; the leftover scan.

**Then stop and report.** The user approves the term verdicts, the meaning fixes, the NEW footnotes and the notes split.

## Phase B: after the user's approval (do not start before)

As pi-6's Phase B, into `pi-7-plain/plain-out/` only: chapters, both termbases, book and track rebuilds with IDs and the
transclusion check; the ↩️ markers carried over unchanged; the upload copy with durchens `[^dN]`, spelling notes dropped, a
blank line before the durchen definitions; linter and parser outputs offline. If you translate durchen readings yourself, list
the thin ones. Then confirm with `git hash-object` that the pi-7 files in `AI_translation/` and `3-TRANSFORMATIONS/` still
match HEAD (iCloud «mmap failed» timeouts are not differences: download and retry). No subtitle copies, no upload, no API calls.

## Standing rules

- No commit, stash, reset or branch switch. Do not start other agents.
- Do not change `1-SOURCES/`, `4-SYSTEM/`, `AI_translation/`, `3-TRANSFORMATIONS/`, the pi-1 to pi-6 files, `pi-7-mr/`,
  `pi-7-en/` or `pali-footnotes/`.
- Never write the word "seed". Copyrighted references: give counts only.
- Python: `/opt/homebrew/Caskroom/miniconda/base/bin/python3 -I -X utf8`. In zsh, use arrays for file lists, never use `path`
  as a variable name, and write `${C}:refs`, not `$C:refs`.
- The disk is slow and synced to iCloud: short commands; anything over a minute in the background; read files by line ranges
  of at most 150 lines; `brctl download` for files not on disk; never run `git status` or `git diff` on the whole repo.
- The book is very large: work chapter by chapter, keep a progress line per chapter in `notes.md`, and save intermediate
  results to disk, so you can be stopped and resumed without losing work.

## Report

Write `pi-7-plain/plain-report.md` (Phase A now, Phase B appended later) and the two READMEs, as pi-6 did: counts; the families
changed with their source; the meaning fixes; **the decisions for the user, as short numbered lists**; checks; 8 before / after
samples per language; the senior's footnote change as it touches pi-7; anything unresolved. Keep your reply short.
