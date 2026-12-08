# Hindi pi-6 (Yamaka) on the plain profile with pi-1's renderings (Phase A, 2026-12-07)

Phase A only: drafts in this folder. Nothing in `AI_translation/`, `3-TRANSFORMATIONS/`, `1-SOURCES/`, `4-SYSTEM/` or the
pi-1 … pi-5 folders changed. Phase B waits for the user's approval.
- Brief: `../plain-brief.md`; report: `../plain-report.md`; log: `notes.md`.
- The scripts are copied from `../../pi-5-plain/plain-fix/` and adapted; the pi-5 files are unchanged. `phaseB/` is the
  pi-5 copy, not yet adapted or run.
- No subtitle work: the ↩️ markers are untouched. The senior's Pāli footnotes are not applied.

## Source and fast copy
- Source: `../backup-hi-text/pi-6-hindi-plain-rails_split_chapters/` (44 files = HEAD; `SHA256SUMS`).
- Pāli: `../pali-before.md` (= `git show d9dfb515:1-SOURCES/Text/pi-6.md`) and the split chapters.
- `common.py` reads a fast copy from `$PI6_DEV/hi/`, `$PI6_DEV/pa/` and `$PI6_DEV/pi-6.md` if set, checked against
  `SHA256SUMS`. `checks.sh` takes `PI6_PA` for the Pāli chapters.

## Re-run
- `rules_hi.py`: 35 families (44,576 substitutions), Pāli-anchored, counts frozen (`EXP`). Emphatic, «…पे०…», heading /
  closing-line and compound forms built in.
- `rework_hi.py`: 4 items (इंद्रिय → इन्द्रिय 3425; agreement 80 + 24 + 1).
- `gswap.py`: gender swaps; PRE stops at «में» / «पर» (pi-6).
- `pe.py`: …पे०… 1330 = the Pāli.
- `rerun.py [--log] [--nofreeze] [--write]` → `out-pi1/` (0 count errors), `log-pi1.tsv`; `freeze.py`.
- `leftover2.py` → `leftover2-hi.txt` (575, all deliberate).

## Term verdicts, termbase, titles
- `famcmp.py` → `famcmp-hi.tsv`: 29 rows marked `choice` (12 families, 17 kept-plain decisions).
- `tbdraft.py` → `tb-draft-hi.md`, `termdiff-hi.txt` (1126 entries, 591 changed). Book title «प्रश्नों के जोड़े» as in use.
- `titles_check.py` → `titles-check-hi.txt` (T-1, ^0, book title SAME; 0 old wording in 1039 headings; 10 / 10 closings).

## Footnotes
- `fn/notes_src.py` → `fn/notes-src-hi.tsv` (pi-1 … pi-5 notes).
- `fn/list.py` → `fn/footnote-list-hi.md`, `fn/rows-hi.tsv`: 31 footnotes, 0 NEW.
- `fn/apply.py --write` → `out-pi1-fn/` (once each, first use in reading order; definitions after the last block of
  10-13-indriyayamaka.md).

## Notes split
- `notes_list.py` (both languages) → `../notes-split.tsv`, `../notes-hi.md`, `../notes-mr.md`, `../notes-unmatched.txt` (0).
  41 variant readings in 33 blocks; proposed 27 पाठभेद / 14 वर्तनी-भेद; `MANUAL` holds the pi-6 hand readings.

## Checks
- `checks.sh [DIR]` (default `out-pi1-fn`): chkcopy → `chk-pi1/`, check_chapter_ids, align_check --all, align_hidden →
  `check-*.txt`.
- `scan_misc.py out-pi1-fn`: footnote order / pairing, markers in headings, Pāli brackets, धर्म / कर्म, …पे०….
- `agrscan.py`, `agrsent.py`: agreement scans.
- `samples.py` → `samples-hi.txt` (8 samples).

## Run order
1. `export PI6_DEV=…` (optional), `rerun.py --log --nofreeze`, `freeze.py`, `rerun.py --write`
2. `fn/list.py`, `fn/apply.py --write`
3. `famcmp.py`, `tbdraft.py`, `titles_check.py`, `leftover2.py`
4. `PI6_PA=… checks.sh`, `scan_misc.py out-pi1-fn`, `agrscan.py`, `agrsent.py`
5. `notes_list.py`, `samples.py`

## Phase B (2026-12-08; no subtitle work)
Scripts in `phaseB/` (both languages: `hi|mr` as the first argument; adapted from pi-5). Outputs go to `../plain-out/` only.
1. `phaseB/notes_apply.py hi --write`: `out-pi1-fn/` → `out-pi1-final/` with the approved labels (27 / 14), a label per
   reading after «;».
2. `PI6_PA=… phaseB/write_in.py hi`: the chapters, both termbases and the book (HEAD book fm via `git show`, merge_rails).
3. `phaseB/track.py hi`: `head-track-hi.md` (HEAD via `git show`), `track-hi-0.md` (IDs kept), `track-hi-1.md`
   (transclusions, verified).
4. `phaseB/dlist.py` → `phaseB/dlist.md` (worklist); `phaseB/build_upload.py hi track-hi-1.md track-hi-2.md`: 26 durchens
   (the pi-6 D table), spelling notes dropped.
5. `phaseB/add_markers.py head-track-hi.md track-hi-2.md ../../pali-before.md track-hi-3.md markers-hi.md`: the ↩️ from HEAD.
6. Copy `track-hi-3.md` to `plain-out/3-TRANSFORMATIONS/Translations/hi-…/pi-6-hindi-plain.md`; verify_transclusions.
7. From the repo root: `phaseB/run_lint.py lint <track>`, `phaseB/run_lint.py parse <track> <lint.json>` (offline).
8. `leftover2.py out-pi1-final`, `leftover2.py <track> track`; `PI6_PA=… checks.sh out-pi1-final chk-final`,
   `scan_misc.py out-pi1-final`.
