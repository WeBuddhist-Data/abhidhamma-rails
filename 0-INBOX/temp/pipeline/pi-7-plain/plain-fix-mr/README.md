# Marathi pi-7 (Paṭṭhāna) on the plain profile with pi-1's renderings (Phase A, 2026-12-08)

Phase A only: drafts in this folder. Nothing in `AI_translation/`, `3-TRANSFORMATIONS/`, `1-SOURCES/`, `4-SYSTEM/`, `pi-7-mr/`
or the pi-1 … pi-6 folders changed. Phase B waits for the user's approval.
- Brief: `../plain-brief.md`; report: `../plain-report.md`; log: `notes.md`.
- The scripts are copied from `../../pi-6-plain/plain-fix-mr/` and adapted.
- No subtitle work: the ↩️ markers are untouched. The senior's Pāli footnotes are not applied.

## Source and fast copy
- Source: `../backup-mr-text/pi-7-marathi-plain-rails_split_chapters/` (= HEAD; `SHA256SUMS`).
- Pāli: `../pali-before.md` and the split chapters; `common.py` reads `$PI7_DEV/mr/`, `$PI7_DEV/pa/` if set; `checks.sh`
  takes `PI7_PA`.

## Re-run
- `rules_mr.py`: 72 families (220,360 substitutions), Pāli-anchored, counts frozen (`EXP`); `DROP` removes the pi-6
  families pi-7 does not use.
- `rework_mr.py`: spelling इंद्रिय → इन्द्रिय, the pañhāvāra frame genders, the paccaya list «असतो», «जे जे धम्म», the
  participles, nānākkhaṇikā, the mgswap over-reach items, …; every item count-checked.
- `mgswap.py` (CHAIN for f → m chains of qualifiers), `pe.py` (…पे०… 12912; «..» read as «…» at ^7-9-83).
- `rerun_mr.py [--log] [--nofreeze] [--write]` → `out-pi1/` (0 count errors), `log-pi1.tsv`; `freeze.py`.
- `leftover2.py` → `leftover2-mr.txt` (7641, deliberate or false hits).

## Term verdicts, termbase, titles
- `famcmp.py` → `famcmp-mr.tsv` (113 rows: 72 families, 41 decisions).
- `tbdraft.py` → `tb-draft-mr.md`, `termdiff-mr.txt` (1386 renderings changed, 142 not verbatim).
- Titles: `../plain-fix/titles_check7.py` → `../titles-check.txt` (6 Marathi title pronouns, see the report).

## Footnotes
- `fn/list_mr.py` → `fn/footnote-list-mr.md`, `fn/rows-mr.tsv`: 80 notes (62 pi-1, 1 pi-3, 17 NEW: the paccaya names at
  ^7-U1).
- `fn/apply_mr.py --write` → `out-pi1-fn/`.

## Notes split
- `../plain-fix/notes7.py` → `../notes-mr.md`: the same 23 readings (proposed 5 पाठभेद / 18 लेखनभेद), 5 remarks «टीप: …».

## Checks
- `PI7_PA=… checks.sh [DIR]`; `scan_misc.py out-pi1-fn`; `agrscan_mr.py`; `samples.py` → `samples-mr.txt` (8 samples).

## Run order
1. `export PI7_DEV=…`; `rerun_mr.py --log --nofreeze`; `freeze.py`; `rerun_mr.py --log --write`
2. `fn/list_mr.py`; `fn/apply_mr.py --write`
3. `famcmp.py`, `tbdraft.py`, `leftover2.py`
4. `PI7_PA=… checks.sh`, `scan_misc.py out-pi1-fn`, `agrscan_mr.py`
5. `samples.py`

## Phase B (2026-12-08; no subtitle work)
- `rework_mr.py` gains the approved title wording (161: «पण Xचा विषय», the noun repeated as pi-1's mātikā); `tbdraft.py`
  applies it to the termbase too.
- The Phase B scripts are in `../plain-fix/phaseB/` with `mr` as the first argument (see `../plain-fix/README.md`):
  notes_apply7 → `out-pi1-final/`, write_in7, track7, build_upload7, add_markers + fix_marker7, run_lint; outputs in
  `../plain-out/` only.
