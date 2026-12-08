# Marathi pi-6 (Yamaka) on the plain profile with pi-1's renderings (Phase A, 2026-12-07)

Phase A only: drafts in this folder. Nothing in `AI_translation/`, `3-TRANSFORMATIONS/`, `1-SOURCES/`, `4-SYSTEM/`,
`pi-6-mr/` or the pi-1 … pi-5 folders changed. Phase B waits for the user's approval.
- Brief: `../plain-brief.md`; report: `../plain-report.md`; log: `notes.md`.
- The scripts are copied from `../../pi-5-plain/plain-fix-mr/` and adapted; the pi-5 files are unchanged.
- No subtitle work: the ↩️ markers are untouched. The senior's Pāli footnotes are not applied.

## Source and fast copy
- Source: `../backup-mr-text/pi-6-marathi-plain-rails_split_chapters/` (44 files = HEAD; `SHA256SUMS`).
- `common.py` reads `$PI6_DEV/mr/`, `$PI6_DEV/pa/`, `$PI6_DEV/pi-6.md` if set (checked against `SHA256SUMS`); the Pāli is
  `../pali-before.md`.

## Re-run
- `rules_mr.py`: 36 families (44,186 substitutions), Pāli-anchored, counts frozen; pi-5 resolutions dropped. Emphatic
  (-च / ही), «…पे०…», heading / closing-line and compound forms built in. citta excludes mano; hetu runs after nāma.
- `rework_mr.py`: 18 items (spelling 3425; 17 agreement / plural items, 903).
- `mgswap.py`: three-gender swaps (PRE / POST; the genitive -चा in PRE).
- `pe.py`: …पे०… 1330.
- `rerun_mr.py [--log] [--nofreeze] [--write]` → `out-pi1/` (0 count errors), `log-pi1.tsv`; `freeze.py`.
- `leftover2.py` → `leftover2-mr.txt` (1838, all deliberate).
- `agrscan_mr.py`: 11 hits, read, correct. `mmview.py`, `lift.py`, `pm.py`, `readmm.py`, `sent.py`: helpers.

## Term verdicts, termbase, titles
- `famcmp.py` → `famcmp-mr.tsv`: 29 rows marked `choice` (13 families, 16 kept-plain decisions).
- `tbdraft.py` → `tb-draft-mr.md`, `termdiff-mr.txt` (1126 entries, 570 changed). Book title «जोड्या» as in use.
- `titles_check.py` → `titles-check-mr.txt` (SAME; 0 old wording in 1039 headings; 10 / 10 closings).

## Footnotes
- `fn/list_mr.py` → `fn/footnote-list-mr.md`, `fn/rows-mr.tsv`: 29 footnotes, 0 NEW (no anāgāmī / rāga notes: Marathi
  keeps «पुन्हा न परतणारा» and «आसक्ती»).
- `fn/apply_mr.py --write` → `out-pi1-fn/`.

## Notes split
- Done for both languages by `../plain-fix/notes_list.py` (proposed 27 पाठभेद / 14 लेखनभेद; 13 Marathi relabels).

## Checks
- `checks.sh [DIR]`, `scan_misc.py out-pi1-fn`, `samples.py` → `samples-mr.txt`; as the Hindi folder.

## Run order
1. `rerun_mr.py --log --nofreeze`, `freeze.py`, `rerun_mr.py --write`
2. `fn/list_mr.py`, `fn/apply_mr.py --write`
3. `famcmp.py`, `tbdraft.py`, `titles_check.py`, `leftover2.py`
4. `PI6_PA=… checks.sh`, `scan_misc.py out-pi1-fn`, `agrscan_mr.py`
5. `../plain-fix/notes_list.py`, `samples.py`

## Phase B (2026-12-08; no subtitle work)
Run with the scripts in `../plain-fix/phaseB/` and `mr` as the first argument (see `../plain-fix/README.md`):
notes_apply → `out-pi1-final/` (27 / 14), write_in, track, build_upload (26 durchens), add_markers (13525 ↩️), copy to
`../plain-out/3-TRANSFORMATIONS/Translations/mr-…/pi-6-marathi-plain.md`, verify_transclusions, run_lint lint / parse.
Then `leftover2.py out-pi1-final`, `leftover2.py <track> track`, `checks.sh out-pi1-final chk-final`, `scan_misc.py`.
