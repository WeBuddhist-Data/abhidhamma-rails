# Hindi pi-7 (Paṭṭhāna) on the plain profile with pi-1's renderings (Phase A, 2026-12-08)

Phase A only: drafts in this folder. Nothing in `AI_translation/`, `3-TRANSFORMATIONS/`, `1-SOURCES/`, `4-SYSTEM/` or the
pi-1 … pi-6 folders changed. Phase B waits for the user's approval.
- Brief: `../plain-brief.md`; report: `../plain-report.md`; log: `notes.md`.
- The scripts are copied from `../../pi-6-plain/plain-fix/` and adapted. `phaseB/` is the pi-6 copy, not yet adapted or run.
- No subtitle work: the ↩️ markers are untouched. The senior's Pāli footnotes are not applied.

## Source and fast copy
- Source: `../backup-hi-text/pi-7-hindi-plain-rails_split_chapters/` (= HEAD; `SHA256SUMS`).
- Pāli: `../pali-before.md` (before the senior's change) and the split chapters.
- `common.py` reads a fast copy from `$PI7_DEV/hi/`, `$PI7_DEV/pa/`, `$PI7_DEV/pi-7.md` if set (checked against SHA256SUMS);
  `checks.sh` takes `PI7_PA` for the Pāli chapters.

## Re-run
- `rules_hi.py`: 66 families (240,990 substitutions), Pāli-anchored, counts frozen (`EXP`).
- `rework_hi.py`: spelling इंद्रिय → इन्द्रिय, the pañhāvāra frame genders, the paccaya chains, the counting headings, the
  time qualifiers, purima / pacchima, the modifier chain before स्कन्ध / महाभूत / हेतु (`_mchain`), …; every item count-checked.
- `gswap.py` (COORD for chains of adjectives), `pe.py` (…पे०… 12912 = the Pāli).
- `rerun.py [--log] [--nofreeze] [--write]` → `out-pi1/` (0 count errors), `log-pi1.tsv`; `freeze.py` fills unset EXP only.
- `leftover2.py` → `leftover2-hi.txt` (8735, all deliberate).

## Term verdicts, termbase, titles
- `famcmp.py` → `famcmp-hi.tsv` (107 rows: 66 families, 41 decisions).
- `tbdraft.py` → `tb-draft-hi.md`, `termdiff-hi.txt` (1424 renderings changed, 37 not verbatim).
- `titles_check7.py` (both languages) → `../titles-check.txt`, `../titles-check.miss.txt` (22 tikas, 88 dukas vs pi-1's mātikā).

## Footnotes
- `fn/list.py` → `fn/footnote-list-hi.md`, `fn/rows-hi.tsv`: 80 notes (62 pi-1, 1 pi-3, 17 NEW: the paccaya names at ^7-U1,
  worded from ^7-1-N).
- `fn/apply.py --write` → `out-pi1-fn/` (once each, first use in reading order; definitions after the last block of
  5-20-paccaniyanuloma-dukaduka.md).

## Notes split
- `notes7.py` (both languages) → `../notes-split.tsv`, `../notes-hi.md`, `../notes-mr.md`: 23 variant readings, proposed
  5 पाठभेद / 18 वर्तनी-भेद (2 doubtful); 5 editor's remarks, proposed «टिप्पणी: …».

## Checks
- `PI7_PA=… checks.sh [DIR]` (default `out-pi1-fn`): chkcopy, check_chapter_ids, align_check --all, align_hidden → `check-*.txt`.
- `scan_misc.py out-pi1-fn`; `agrscan.py`, `agrsent.py`; `samples.py` → `samples-hi.txt` (8 samples).

## Run order
1. `export PI7_DEV=…`; `rerun.py --log --nofreeze`; `freeze.py`; `rerun.py --log --write`
2. `fn/list.py`; `fn/apply.py --write`
3. `famcmp.py`, `tbdraft.py`, `titles_check7.py`, `leftover2.py`
4. `PI7_PA=… checks.sh`, `scan_misc.py out-pi1-fn`, `agrscan.py`, `agrsent.py`
5. `notes7.py`, `samples.py`

## Phase B (2026-12-08; no subtitle work)
Scripts in `phaseB/` (both languages, `hi|mr` as the first argument). Outputs go to `../plain-out/` only.
1. `phaseB/notes_apply7.py hi --write`: `out-pi1-fn/` → `out-pi1-final/` with the approved notes text (5 / 18 / 5 remarks).
2. `PI7_PA=… phaseB/write_in7.py hi`: the chapters, both termbases and the book (HEAD book fm via `git show`, merge_rails).
3. `phaseB/track7.py hi`: `head-track-hi.md` (HEAD), `track-hi-0.md` (IDs kept), `track-hi-1.md` (transclusions, verified).
4. `phaseB/build_upload7.py hi track-hi-1.md track-hi-2.md`: 5 durchens, spelling notes dropped.
5. `phaseB/add_markers.py head-track-hi.md track-hi-2.md ../../pali-before.md track-hi-3.md markers-hi.md`, then
   `phaseB/fix_marker7.py hi`: the HEAD track's ↩️ carried (27464).
6. Copy `track-hi-3.md` to `plain-out/3-TRANSFORMATIONS/Translations/hi-…/pi-7-hindi-plain.md`; verify_transclusions.
7. From the repo root: `phaseB/run_lint.py lint <track>`, `phaseB/run_lint.py parse <track> <lint.json>` (offline).
8. `PI7_PA=… checks.sh out-pi1-final chk-final`, `scan_misc.py out-pi1-final`, `titles_check7.py out-pi1-final
   ../plain-fix-mr/out-pi1-final OUT`, `leftover2.py out-pi1-final`; last `phaseB/hashcheck7.py` (files in use vs HEAD).
