# Hindi pi-4 (Puggalapaññatti) on the plain profile with pi-1's renderings (the pi-3 way) (Phase A 2026-12-06)

Phase A only: drafts in this folder; nothing in `AI_translation/` or `3-TRANSFORMATIONS/` changed; Phase B (into
`../plain-out/`) waits for the user's approval. Brief: `../plain-brief.md`. Report: `../plain-report.md`. Log: `notes.md`.
Scripts copied from `../../pi-3-std-terms/plain-fix/` and adapted (the pi-3 files unchanged); Python via `./py`.

- Source: `../backup-hi-text/pi-4-hindi-plain-rails_split_chapters/` (the plain chapters in use = HEAD; `SHA256SUMS` OK).
- `rerun.py [--pi1] [--write] [--log]`: the std chain (`../hi`: swap, rework with the meaning fixes and fix6, …पे०…) without
  loans, brackets and footnotes. `out-same/` = std renderings (99 families, 117 rework items); `out-pi1/` = pi-1's (pi-2's,
  then pi-3's where pi-1 lacks the term): 70 families, 81 rework items, …पे०… 51, 0 count errors both. Changes to the std rules:
  `pi1_rules.py` (families dropped / rewritten / guarded; rework: `REWORK_DROP` 52 with reasons, 16 added items with frozen
  counts), logs `log-pi1.tsv`, `log-same.tsv`.
- References: pi-1 / pi-2 = the Hindi tracks in `3-TRANSFORMATIONS/`; pi-3 = `../../pi-3-std-terms/plain-out/` (the plain pi-3
  is only there since 42bb536b). `famcmp.py` → `famcmp-raw.tsv`; `famcmp_build.py` → `famcmp.tsv` (99 families: proposed form,
  source, count; 25 marked `choice`); `famsub.py` → `famsub.tsv`; `reworkcmp.py` → `rework-pi1.tsv` (kept 64, dropped 38,
  replaced 14, added 16; 16 `choice`); `lk.py`, `kw.py` (look-ups); `vocab.py` (draft words absent from pi-1 / 2 / 3: everyday
  and simile words, खुद 80 since there is no loans stage).
- Footnotes: `fn/notes_src.py` (pi-1 81, pi-2 89, pi-3 56 notes) → `fn/list.py` → `fn/footnote-list-hi.md` (57: 51 with pi-1 /
  pi-2 wording, 6 NEW: विवरण, कायसाक्षी, सकृदागामी, अनागामी, ऊर्ध्वस्रोत, स्रोतापन्न; pi-3's own 3 do not occur) →
  `fn/apply.py --write` → `out-pi1-fn/` (all 57 placed once, reading order, definitions after the last block of
  11-dasakapuggalapannatti.md).
- Notes: `fix2/notes_list.py` → `fix2/notes-list-hi.tsv` (95 inline notes); `fix2/notes.py --write` → `out-pi1-final/`
  (15 पाठभेद, 78 वर्तनी-भेद; 6 glosses added in translation; references in Hindi).
- Termbase: `termfix.py` → `tb-draft-hi.md` (2144 entries, 181 changed from the std termbase, 17 citation forms not literally in
  the text; `termfix-dry.txt`), the title «व्यक्तियों का विवरण» without a bracket gloss; `termdiff.py hi` → `termdiff-hi.txt`
  (280 entries differ from the plain termbase in use).
- Checks on `out-pi1-final/`: `checks.sh` (chkcopy → `chk-final/`; check_chapter_ids 11 OK + the 57 definitions after the last ID
  in 11-dasaka (expected); align_check --all: 2 repeated, 0 differing; align_hidden: 0 unmatched), `check2.py` (…पे०… 51 = std;
  block IDs = the Pāli's; footnotes 57 / 57 paired in order; Pāli brackets 0 of 91 forms; धर्म / कर्म 0; leftovers 0: ALL OK),
  `../hi/agrscan.py` → `check-agrscan.txt` (64 unique, all read: «X वाला» of a person, none real), `../hi/dhscan2.py` →
  `check-dhscan2.txt` (1: «पूरी तरह», adverbial), `titles_check.py` → `titles-check.txt` (same 64, different 0).
- Samples: `samples.py hi out-pi1-final …` → `samples-hi.txt` (8: plain in use / std / draft).

Phase B after approval (into `../plain-out/`, never over the files in use): `out-pi1-final/` as the chapters, `tb-draft-hi.md`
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
