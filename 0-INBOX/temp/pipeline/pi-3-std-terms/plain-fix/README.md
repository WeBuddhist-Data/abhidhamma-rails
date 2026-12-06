# Hindi pi-3 (Dhātukathā) back to the plain profile with pi-1's renderings (the pi-2 way) (Phase A 2026-12-05/06, Phase B 2026-12-06)

Phase B (below) wrote the approved drafts into the chapters, termbases, book, track and subtitle copy; nothing uploaded or committed.
Brief: `../plain-brief.md`. Progress log: `notes.md`.

- Source: `../backup-hi-text/pi-3-hindi-plain-rails_split_chapters/` (the plain chapters in use, `SHA256SUMS`).
- `rerun.py [--pi1] [--write] [--log]`: the colleague's chain (`../hi`: swap, rework with the D30 formulas and fix6, …पे०…)
  without loans, brackets and footnotes. `out-same/` = colleague's renderings; `out-pi1/` = pi-1's (pi-2's where pi-1 lacks
  the term). 0 count errors both. Changes to the colleague's rules: `pi1_rules.py` (14 families dropped, 20 rewritten or
  guarded; rework: fix6 minor 6 dropped, 5 new items), log `log-pi1.tsv`.
- Term check: `famcmp.py` → `famcmp-raw.tsv` (each family vs the Hindi pi-1 / pi-2 tracks), `famcmp_build.py` →
  `famcmp.tsv` (proposed form, source, count; 10 marked `choice`, 9 `D30` kept by the brief); `lk.py` (look-ups),
  `vocab.py` (draft words absent from pi-1 / pi-2: only the D30 forms and a few plain words), `samples-hi.txt` (8).
- `../hi/titles_check.py` on the draft: the mātikā titles same as pi-1's 174, D30-only 25, diff 0.
- Termbase: `termfix.py` → `tb-draft-hi.md` (675 entries, 64 changed from the std termbase; `termfix-dry.txt`), the book title
  «तत्वों पर चर्चा» without a bracket gloss; `termdiff.py hi` → `termdiff-hi.txt` (vs the plain termbase in use: 434).
- Footnotes: `fn/notes_src.py` (pi-1 81 + pi-2 89 notes) → `fn/list.py` → `fn/footnote-list-hi.md` (56: 53 with pi-1 / pi-2
  wording, 3 NEW, one of them optional), `fn/apply.py --optional --write` → `out-pi1-fn/` (all 56 placed, in reading order).
- Notes: `fix2/notes_list.py` → `fix2/notes-list-hi.tsv` (11); `fix2/notes.py --write` → `out-pi1-final/` (4 पाठभेद, 7 वर्तनी-भेद).
- Checks: `checks.sh` (check_chapter_ids, align_check --all, align_hidden on `chk-final/`), `check2.py` (…पे०…, footnotes,
  brackets, धर्म / कर्म, block IDs), agrscan / dhscan2 (`check-*.txt`).

To write in after approval (Phase B): `out-pi1-final/*.md` over `AI_translation/hindi/pi-3-hindi-plain-rails_split_chapters/`
(drop f56 first if the optional note is refused: `fn/apply.py --write` without `--optional`, then `fix2/notes.py --write`),
`tb-draft-hi.md` over both Hindi pi-3 termbases, rebuild the book (merge_rails.py, an fm like `../../pi-2-std-terms/plain-fix/fm-hi.yaml`)
and the track (IDs kept), ↩️ markers carried and re-placed, then the upload copy and subtitle copy.

## 2026-12-06: the user's decisions (`../plain-approval.md`)

- D30 method words back to pi-1 / pi-2: `d30.py` (shared with Marathi), a stage of `rerun.py --pi1` after rework and before
  …पे०…; every replacement counted per block against the Pāli (frozen totals `d30_expected.py`): saṅgahena «के हिसाब से» 231,
  saṅgaha noun «वर्गीकृत होना / अवर्गीकृत होना» 5, sampayoga noun «जुड़ा होना / अलग होना» 7, asaṅgahita «अवर्गीकृत» 781, saṅgahita
  «वर्गीकृत» 396, vippayutta «अलग» 671, sampayutta «जुड़ा / जुड़ी / जुड़े» 453 by the subject's gender and number (जुड़े before
  धम्म). `d30cmp.py hi`: the forms against the plain backup, every difference explained by the noun changes. titles_check:
  same 199, D30-only 0. famcmp: the 9 D30 rows now «D30 user». termfix: +D30 maps (117 changed). f1 / f2 reworded
  (वर्गीकृत, जुड़ा). All checks re-run (checks.sh, check2 ALL OK, agrscan 25 all false positives), samples-hi.txt (10).

## Phase B (2026-12-06; scripts in `phaseB/`)

- Chapters: `out-pi1-final/` copied over `AI_translation/hindi/pi-3-hindi-plain-rails_split_chapters/` (16 files identical).
- Termbases: `tb-draft-hi.md` over `AI_translation/hindi/pi-3-pali-hindi-termbase-plain.md` and the track termbase.
- Book: `merge_rails.py` with `fm-hi.yaml` (HEAD's fm, termbase_approved 2026-12-06, a revised line) → 578 segments, IDs and
  line counts equal to the Pāli; its «FAIL» is the 56 footnote definitions after the last ID (expected).
- Track: `phaseB/track.py` (book + the track's four IDs) → `../../pi-3-4/add_transclusions.py` (519) →
  `verify_transclusions.py` ALL OK → `phaseB/build_upload.py hi` (4 durchens [^dN], 7 वर्तनी-भेद dropped, blank line).
- ↩️ markers (904 = the Pāli's): `phaseB/add_markers.py` (pi-2's carry-over from the HEAD track) → `anchor.py` (old cuts by
  their «…» list item) → `../../pi-2-subtitle-markers/refit.py` (align_check flagged 2) → `pali_ell.py` (a cut after the
  Pāli's r-th «…» item goes after ours) → `snap.py` (mid-phrase cut where the Pāli ends a clause → nearest clause end) →
  `pali_punct.py` («?» / full-stop ordinals). verify.py (skill) roundtrip true, 0 wrong counts; align_check 0 flagged;
  `midcheck.py` 0. Re-placed after the carry-over: 82 segments, 138 cuts.
- Subtitle copy: `phaseB/subtitle.py` (make_subtitle_copy.body; reproduces the HEAD copy from the HEAD track); 1423 pieces,
  IDs and transclusions as before, its four library IDs kept.
- Linter and parser outputs in `4-SYSTEM/scripts/{linter,parser}-root-text/output/` for the track and the subtitle copy.
- After the lint: 6 cuts moved by hand to where the Pāli piece ends (^3-66, ^3-173, ^3-174, ^3-175, ^3-185, ^3-215; a cut
  inside «आयतनों के हिसाब से» or before «हैं»), = `phaseB/track-hi-8.md` = the track (sha1 67294a7a); verify.py, align_check
  (`--pali 1-SOURCES/Text/pi-3.md`) 0 flagged, midcheck 0; subtitle copy rebuilt (65f6554e); linter and parser re-run offline
  (VAULT_API_BASE=http://127.0.0.1:9): OK, 519 / 1423 alignments, 56 footnotes, 4 durchens.
