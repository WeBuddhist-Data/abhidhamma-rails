# Hindi pi-5 (Kathāvatthu) on the plain profile with pi-1's renderings (Phase A, 2026-12-07)

Phase A only: drafts in this folder. Nothing in `AI_translation/`, `3-TRANSFORMATIONS/`, `1-SOURCES/` or `4-SYSTEM/` changed. Phase B (into `../plain-out/`) waits for the user's approval.
- Brief: `../plain-brief.md`
- Report: `../plain-report.md`
- Log: `notes.md`

There is no std chain for pi-5, so the re-run is built directly: Pāli-anchored and count-checked, with the counts frozen (the pi-4 Marathi way). The scripts are copied from pi-3 / pi-4 and adapted; the pi-3 and pi-4 files are unchanged. Run Python via `./py`.

No subtitle work (brief change): the ↩️ markers are untouched, and itemcheck, barecheck and align_check_strict were not run.

## Source and fast copy
- Source: `../backup-hi-text/pi-5-hindi-plain-rails_split_chapters/` (32 files = HEAD; `SHA256SUMS`).
- `common.py` reads a fast copy of it from `$PI5_DEV/hi/` if set, and checks it against `SHA256SUMS`. `PI5_PA` points to the Pāli chapters.

## Re-run
- `rules_hi.py`: 86 families.
  - Each family has a Pāli anchor, subs, `res` per block (ok / skip / apply / custom) and `EXP` frozen counts.
  - `gswap.py` handles the gender swaps.
- `rework_hi.py`: 18 items (इंद्रिय → इन्द्रिय, agreement chains, ^5-904 «…»).
- `pe.py`: …पे०… 4108 = the Pāli.
- `engine.py`.
- `rerun.py [--log] [--nofreeze] [--write]` writes `out-pi1/`, 0 count errors, with the log in `log-pi1.tsv`.
- `freeze.py` freezes the counts.

Helpers:
- `tb.py`, `tbcmp.py` → `tbcmp-hi.tsv`
- `lk.py`, `pm.py`, `readmm.py`, `sent.py`, `vocab.py`
- `stats.py`, `perchap.py`
- `left.py`, `leftover.py` → `check-leftover.txt`

## Term verdicts
- `famcmp.py` → `famcmp-hi.tsv`. It has one row per family: plain in use, proposed, pi-1/2/3/4 counts, source, count, Pāli, mark, note, sample. 41 rows are marked `choice`: 26 families and 15 kept-plain decisions.

## Termbase
- `tbdraft.py` → `tb-draft-hi.md` and `termdiff-hi.txt`. It works from the plain termbase in use (read only): 5449 entries, 1299 changed. The book title «चर्चा के विषय» is unchanged, with no bracket gloss.
- `titles_check.py` → `titles-check-hi.txt`:
  - T-1, ^0 and the book title are SAME;
  - old wording is left in 0 of the 481 headings;
  - 14 of 224 kathā headings have no matching closing line, as in the source.

## Footnotes
- `fn/notes_src.py` reads the notes of pi-1, pi-2, pi-3 and pi-4.
- `fn/list.py` → `fn/footnote-list-hi.md` and `fn/rows-hi.tsv`: 73 footnotes. 1 is NEW, f14 नामकरण.
- `fn/apply.py --write` → `out-pi1-fn/`: each footnote placed once, at its first use in running text, in reading order, with the definitions after the last block.

## Notes
- `notes_list.py` (it does both languages) → `../notes-split.tsv`, `../notes-hi.md`, `../notes-mr.md` and `../notes-unmatched.txt` (0).
- 193 variant readings in 111 blocks, proposed as 92 पाठभेद and 101 वर्तनी-भेद.

## Checks
- `checks.sh` runs chkcopy → `chk-pi1/`, check_chapter_ids, `pi-4-mr/align_check.py --all` and `align_hidden`, writing to `check-*.txt`.
- `align_check_hi.py` does the same as align_check, but splits at «।» → `check-align-hi-danda.txt`.
- `scan_misc.py out-pi1-fn` → `check-misc.txt`. It covers footnote order, markers in headings, Pāli brackets, धर्म / कर्म and …पे०….
- `agrscan.py` and `agrsent.py` → `check-agrscan.txt` and `check-agrsent.txt`.
- `samples.py` → `samples-hi.txt`, with 8 samples, before and after.

## Run order
1. `rerun.py --log --nofreeze`
2. `freeze.py`
3. `rerun.py --write`
4. `fn/list.py`, then `fn/apply.py --write`
5. `famcmp.py`, `tbdraft.py` and `titles_check.py`
6. `checks.sh`, `align_check_hi.py`, `scan_misc.py out-pi1-fn`, `agrscan.py` and `agrsent.py`
7. `notes_list.py`, then `samples.py`

## Phase B (2026-12-07; no subtitle work)
Scripts in `phaseB/` (both languages: `hi|mr` as the first argument). Outputs go to `../plain-out/` only.
1. `rerun.py --write` again after the leftover fixes (rules_hi.py, rework_hi.py), then `fn/apply.py --write`.
2. `leftover2.py hi` → `leftover2-hi.txt`: the scan for plain wording that is left (relaxed family patterns).
3. `phaseB/notes_apply.py hi --write`: `out-pi1-fn/` → `out-pi1-final/`, with the approved note labels (92 / 101), one form,
   and the commentary names.
4. `phaseB/write_in.py hi`: the chapters, both termbases and the book go to `plain-out/AI_translation/` and to
   `plain-out/3-TRANSFORMATIONS/`.
5. `phaseB/track.py hi`: `head-track-hi.md`, then `track-hi-0.md` (IDs kept) and `track-hi-1.md` (transclusions,
   then verify).
6. `phaseB/build_upload.py hi track-hi-1.md track-hi-2.md`: the durchens (the D table), with the spelling notes dropped.
7. `phaseB/add_markers.py head-track-hi.md track-hi-2.md 1-SOURCES/Text/pi-5.md track-hi-3.md markers-hi.md`: the ↩️ from
   HEAD.
8. Copy `track-hi-3.md` to `plain-out/3-TRANSFORMATIONS/Translations/hi-…/pi-5-hindi-plain.md`, then run
   verify_transclusions on it.
9. From the repo root: `phaseB/run_lint.py lint <track>` and `phaseB/run_lint.py parse <track> <lint.json>`. Both run
   offline; output goes to `plain-out/4-SYSTEM/scripts/`.

Helpers:
- `phaseB/dlist.py` writes `dlist.md` and `dlist2.md`: the durchen worklist, with Hindi, Marathi and Pāli side by side.
- `phaseB/pre.py` shows the text before a given bracket.
