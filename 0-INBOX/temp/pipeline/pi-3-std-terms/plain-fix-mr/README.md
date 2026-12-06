# Marathi pi-3 (Dhātukathā) back to the plain profile with Marathi pi-1's renderings (the pi-2 way) (Phase A 2026-12-06, Phase B 2026-12-06)

Phase B (below) wrote the approved drafts into the chapters, termbases, book, track and subtitle copy; nothing uploaded or committed.
Brief: `../plain-brief.md`. Progress log: `notes.md`. Done after Hindi (`../plain-fix/`), the same way.

- Source: `../backup-mr-text/pi-3-marathi-plain-rails_split_chapters/` (the plain chapters in use).
- `rerun_mr.py [--pi1] [--write] [--log]`: the colleague's chain (`../mr`: swap, rework with the D30 formulas and fix6, …पे०…)
  without loans, brackets and footnotes. `out-same/` = colleague's renderings; `out-pi1/` = Marathi pi-1's (pi-2's where pi-1
  lacks the term). 0 count errors both. Changes to the colleague's rules: `pi1_rules_mr.py` (15 families dropped, 23 rewritten,
  2 guarded; rework: ^3-64/65 singular «आहे» dropped, 3 new items, the ^3-112 note keeps pi-2's «“विश्लेषण”»), log `log-pi1.tsv`.
- Term check: `famcmp_mr.py` → `famcmp-raw.tsv` (each family vs the Marathi pi-1 / pi-2 tracks), `famcmp_build_mr.py` →
  `famcmp.tsv` (proposed form, source, count; 11 marked `choice`, 9 `D30` kept by the brief); `lk_mr.py` (look-ups),
  `vocab_mr.py` (draft words absent from pi-1 / pi-2: the D30 forms, inflections with सोबत / पासून, plain words), `samples-mr.txt` (8).
- `../mr/titles_check.py` on the draft: same 174, D30 only 19, pi-1 nikkhepa text 8, diff 0 (pi-1's 1-matika.md changed on
  2026-12-03 after the colleague's check: three ^3-146 titles follow it now, rework item).
- Termbase: `termfix_mr.py` → `tb-draft-mr.md` (669 entries, 69 changed from the std termbase; `termfix-dry.txt`), the book title
  «तत्त्वांवरील चर्चा» without a bracket gloss; `../plain-fix/termdiff.py mr` → `termdiff-mr.txt` (vs the plain termbase in use: 437).
- Footnotes: `fn/notes_src.py` (Marathi pi-1 81 + pi-2 86 notes) → `fn/list_mr.py` → `fn/footnote-list-mr.md` (57: 54 with pi-1 /
  pi-2 wording, one of them pi-1 f17 लौकिक which the Hindi pi-1 lacks; 3 NEW, one optional), `fn/apply_mr.py --optional --write`
  → `out-pi1-fn/` (all 57 placed, in reading order).
- Notes: `../plain-fix/fix2/notes_list.py mr` → `fix2/notes-list-mr.tsv` (11); `fix2/notes.py --write` → `out-pi1-final/`
  (4 पाठभेद, 7 लेखनभेद, the Hindi split).
- Checks: `checks.sh` (check_chapter_ids, align_check --all, align_hidden on `chk-final/`), `../plain-fix/check2.py out-pi1-final mr`
  (…पे०…, footnotes, brackets, धर्म / कर्म, block IDs), `../mr/scans.py` (`check-scans.txt`; `check-scans-same.txt` for out-same).

To write in after approval (Phase B): `out-pi1-final/*.md` over `AI_translation/marathi/pi-3-marathi-plain-rails_split_chapters/`
(drop the optional प्रत्ययाकार note first if refused: `fn/apply_mr.py --write` without `--optional`, then `fix2/notes.py --write`),
`tb-draft-mr.md` over both Marathi pi-3 termbases, rebuild the book (merge_rails.py, an fm like
`../../pi-2-std-terms/plain-fix-mr/fm-mr.yaml`) and the track (IDs kept), ↩️ markers carried and re-placed, then the upload copy
and subtitle copy.

## 2026-12-06: the user's decisions (`../plain-approval.md`)

- D30 method words back to pi-1 / pi-2 with `../plain-fix/d30.py` (MR rules) in `rerun_mr.py --pi1`, counted per block against
  the Pāli (`d30_expected.py`, same totals as Hindi): «च्या दृष्टीने» 231, «समाविष्ट असणे / असमाविष्ट असणे» 5, «जोडलेले असणे /
  वेगळे असणे» 7 (with «कशाशीही जोडलेली आढळत नाहीत»), «असमाविष्ट» 781, «समाविष्ट» 396, «वेगळा / वेगळी / वेगळे / वेगळ्या» 671,
  «जोडलेला / जोडलेली / जोडलेले / जोडलेल्या» 453 by agreement. titles: same 193, D30 only 0. famcmp 9 rows «D30 user»;
  termfix +D30 maps (122 changed); f1 / f2 reworded (समाविष्ट, जोडलेला). Checks re-run (check2 ALL OK; align 7 differing =
  agreement; scans 6a-c 0, 6d 8 right), samples-mr.txt (10).

## Phase B (2026-12-06; scripts in `../plain-fix/phaseB/`, same steps as Hindi)

- Chapters written in (16 identical), termbase draft over both termbases, book rebuilt with `fm-mr.yaml` (578 segments; «FAIL»
  only for the 57 footnote definitions), track (IDs kept, 519 transclusions ALL OK, 4 durchens, 7 लेखनभेद dropped), ↩️ markers
  904 (verify.py roundtrip true, 0 wrong; align_check 0 flagged; 0 mid-phrase cuts where the Pāli ends a clause; re-placed
  after the carry-over: 60 segments, 100 cuts; ^3-227 pieces 10-11 left one sentence off, as in the old track), subtitle copy
  (1423 pieces, IDs kept), linter and parser outputs.
- After the lint (it warned the [^d1] lemma at ^3-66 was split by a ↩️): 6 cuts moved by hand to where the Pāli piece ends
  (^3-66, ^3-173, ^3-174, ^3-215, ^3-217, ^3-225), = `../plain-fix/phaseB/track-mr-8.md` = the track (sha1 0438a629);
  verify.py, align_check 0 flagged, midcheck 0; subtitle copy rebuilt (bdb542cf); linter and parser re-run offline: OK,
  519 / 1423 alignments, 57 footnotes, 4 durchens. Left: ^3-227 pieces 10–11 one sentence off (inherited).
