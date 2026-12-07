# Marathi pi-4 (Puggalapaññatti) on the plain profile with pi-1's renderings (the pi-3 way) (Phase A 2026-12-06)

Phase A only: drafts in this folder; nothing in `AI_translation/` or `3-TRANSFORMATIONS/` changed; Phase B (into
`../plain-out/`) waits for the user's approval. Brief: `../plain-brief.md`. Report: `../plain-report.md`. Log: `notes.md`.
There is no Marathi std chain for pi-4: the re-run is built here directly, Pāli-anchored and count-checked, mirroring the
Hindi families and rework (`../plain-fix/`), with the Marathi renderings of pi-1, then pi-2, then pi-3 (`tbl.py`, `tbfam.py`
→ `tbfam.txt`, `tbmap.py` → `tbmap.txt`, `kwm.py` for the forms in context). Python via `./py`.

- Source: `../backup-mr-text/pi-4-marathi-plain-rails_split_chapters/` (the plain chapters in use = HEAD; `SHA256SUMS` OK).
- `rerun_mr.py [--write] [--log] [--show=KEY,…]`: `rules_mr.py` (50 families on `../mr/engine.py`, 889 substitutions, frozen
  `EXP`), then `rework_mr.py` (46 items, 212 substitutions, frozen counts: 7 mātikā blocks rewritten whole from the pi-2 lists
  and the approved pi-3 mātikā, 23 term items, 9 meaning fixes of `../summary.md`, review #11, 5 agreement items, 1 spelling),
  then …पे०… (`pe_mr.py`, = `../mr/pe.py` with the Marathi लेखनभेद label) → `out-pi1/`: 0 errors, …पे०… 51. Logs
  `log-pi1.tsv`, `mismatches.tsv`.
- `fam_mr.py` → `famcmp-mr.tsv` (100 rows: 50 families, 46 rework items, 4 kept; source, frozen count; 15 marked `choice`
  with the alternative).
- Footnotes: `../plain-fix/fn/notes_src.py mr` → `fn/notes-src-mr.tsv` (pi-1, pi-2, pi-3 Marathi notes) → `fn/list_mr.py` →
  `fn/footnote-list-mr.md` (54: 50 with the Marathi pi-1 wording, 4 NEW: वर्णन, कायसाक्षी, ऊर्ध्वस्रोत, स्रोतापन्न; not
  placed: rāga (no Marathi pi-1 / pi-2 note), lokiya (no occurrence)) → `fn/apply_mr.py --write` → `out-pi1-fn/` (all 54 once,
  reading order; definitions after the last block of 11-dasakapuggalapannatti.md).
- Notes: `../plain-fix/fix2/notes_list.py mr` → `fix2/notes-list-mr.tsv` (95); `fix2/notes_mr.py --write` → `out-pi1-final/`
  (Hindi's verdicts: 15 पाठभेद, 78 लेखनभेद; no glosses added in translation; references in Marathi).
- Termbase: `termfix_mr.py` → `tb-draft-mr.md` (2144 entries, 241 changed from the plain termbase in use; 110 citation forms
  not literally in the text, shared plain / std, listed in `termfix-dry.txt`), the title «व्यक्तींचे वर्णन» as in use;
  `../plain-fix/termdiff.py mr` → `termdiff-mr.txt` (241).
- Checks on `out-pi1-final/`: `checks.sh` (chkcopy → `chk-final/`: 54 markers, 54 definitions, …पे०… 51 folded;
  check_chapter_ids 11 OK; align_check: 62 repeated Pāli sentences, 0 with differing Marathi; align_hidden: 0 unmatched),
  `../plain-fix/check2.py out-pi1-final mr` (…पे०… 51; block IDs = the Pāli's; footnotes 54 / 54 paired in order; Pāli
  brackets 0 of 93 forms; धर्म / कर्म 0; leftovers 0: ALL OK), `titles_check_mr.py` → `titles-check.txt` (same 64, different 0),
  agreement read by hand around every gender-changing term (5 fixed in `rework_mr.py`; `../mr/agrscan.py` is Hindi-only).
  Leftover plain words: समूह / क्षमता / इंद्रिय / तत्त्व / हितकारक / हानिकारक / सजगता / कर्म 0; घटना only «अद्भुत घटनांचे
  वर्णन» (abbhutadhamma, kept), शिकवण only ^4-148 «शिकवण उच्चारली» (kept, as Hindi «बात कहे जाते ही»).
- Samples: `../plain-fix/samples.py mr out-pi1-final …` → `samples-mr.txt` (8: plain in use / draft).

Phase B after approval (into `../plain-out/`, never over the files in use): `out-pi1-final/` as the chapters, `tb-draft-mr.md`
as both termbases, the book rebuild, the track (IDs kept) with ↩️ re-placed to the Pāli's 378 pieces, the upload copy, the new
subtitle copy, linter / parser outputs offline.

## Phase B (2026-12-07; scripts in `../plain-fix/phaseB/`, outputs only in `../plain-out/`)

- `write_in.py hi|mr`: chapters (= `out-pi1-final/`), the termbase draft as both termbases, `fm-<lg>.yaml` and the book
  rebuild (`merge_rails.py`, 250 segments, title unchanged).
- `track.py hi|mr` (HEAD track's 4 IDs kept; 226 transclusions, `verify_transclusions` ALL OK) → `build_upload.py`
  (15 durchens, 78 spelling notes dropped, a blank line before the durchen definitions) → ↩️: `add_markers.py`, `anchor.py`,
  refit, `pali_ell.py`, `snap.py`, `pali_punct.py`, then `cutscan.py` and `fix8.py` (cuts moved by hand) → `track-<lg>-8.md`
  = the track in plain-out. 969 markers, the Pāli's count in every segment; verify.py, align_check and midcheck all 0.
- `subtitle.py --new <track> <out>`: the subtitle copy (1195 pieces), no library IDs of its own.
- `run_lint.py lint|parse …`: linter / parser offline into `plain-out/4-SYSTEM/scripts/…/output/`.
