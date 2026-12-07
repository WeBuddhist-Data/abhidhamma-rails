# Marathi pi-5 (Kathāvatthu) on the plain profile with pi-1's renderings (Phase A, 2026-12-07)

Phase A only: the drafts are in this folder. Nothing in `AI_translation/`, `3-TRANSFORMATIONS/`, `1-SOURCES/` or `4-SYSTEM/` changed. Phase B (into `../plain-out/`) waits for the user's approval.
- Brief: `../plain-brief.md`
- Report: `../plain-report.md`
- Log: `notes.md`

The tools were copied from `../plain-fix/` with `LG=mr`; the pi-3 and pi-4 files are unchanged. Run Python via `./py`. There is no subtitle work, as the brief change says.

## Source and fast copy
- Source: `../backup-mr-text/pi-5-marathi-plain-rails_split_chapters/`, the 32 tracked files, which equal HEAD; their checksums are in `SHA256SUMS`.
- The 8 iCloud duplicates «… 2.md» were moved to `../icloud-dups-mr/` and are not used.
- `common.py` reads `$PI5_DEV/mr/` and checks it against SHA256SUMS. `PI5_PA` points to the Pāli.

## Re-run
- `rules_mr.py` has 85 families, with Pāli anchors, `res` per block and frozen counts. The gender swaps use `mgswap.py`, which covers the three genders and the PRE / POST agreement.
- `rework_mr.py` has 7 items: इंद्रिय → इन्द्रिय, the agreement items including ^5-698 mahābhūta, and «……».
- `pe.py` gives …पे०… 4108.
- `rerun_mr.py [--log] [--nofreeze] [--write]` writes `out-pi1/` with 0 count errors and logs to `log-pi1.tsv`; `freeze.py` freezes the counts.
- Helpers: `lift.py` and `pm.py` (Pāli-anchored lifts and windows), `readmm.py`, `sent.py`, `perchap.py`, `tbcmp-mr.tsv`, and `check-leftover.txt`.

## Term verdicts
- `famcmp.py` writes `famcmp-mr.tsv`. 44 rows are marked `choice`: 25 families and 19 kept-plain decisions.
- The Marathi keeps pi-1 / pi-2 / pi-4's sakadāgāmī / anāgāmī, brahmacariya, the spheres and rāga.

## Termbase
- `tbdraft.py` writes `tb-draft-mr.md` and `termdiff-mr.txt`: 5444 entries, 1225 changed. The book title «चर्चेचे विषय» is unchanged.
- `titles_check.py` writes `titles-check-mr.txt`:
  - SAME for the shared headings and the book title;
  - 0 headings keep the old wording;
  - 19 of 232 kathā headings have no matching closing line, the same as the source.

## Footnotes
- `fn/list_mr.py` writes `fn/footnote-list-mr.md` and `fn/rows-mr.tsv`: 72 footnotes, 0 NEW. «वर्णन» uses pi-4 f1.
- The note word for रूप is «रूप(?!ावचर)», so that it does not pick the रूपावचर note.
- `fn/apply_mr.py --write` writes `out-pi1-fn/`.

## Notes
- `../plain-fix/notes_list.py` handles both languages and writes `../notes-mr.md`. Of the 193 readings, it proposes 92 पाठभेद and 101 लेखनभेद.

## Checks
- `checks.sh`: chkcopy, check_chapter_ids, align_check --all and align_hidden.
  - align_check: 704 / 97, the same as the source.
  - align_hidden: 13 unmatched, the same as the source.
- `scan_misc.py out-pi1-fn`.
- `agrscan_mr.py` writes `check-agrscan.txt`: 148 hits, 25 distinct, all read.
- The gender changes were also read by hand; see `notes.md`.
- `samples.py` writes `samples-mr.txt`: 8 samples.

## Run order
The run order is the same as for the Hindi, with `rerun_mr.py`, `fn/list_mr.py`, `fn/apply_mr.py` and `agrscan_mr.py`.

## Phase B (2026-12-07; no subtitle work)
Phase B uses the same scripts as the Hindi, in `../plain-fix/phaseB/`, with `mr` as the argument:
- `rerun_mr.py --write`, then `fn/apply_mr.py --write`;
- `leftover2.py mr`;
- notes_apply, write_in, track, build_upload, add_markers and run_lint.

The intermediate tracks (`track-mr-*.md`, `markers-mr.md`) are in `../plain-fix/phaseB/`.

The note typo «(?.)» at ^5-871 was fixed by hand to «(?)», in `out-pi1-final` and in the files copied from it; see `notes.md`.
