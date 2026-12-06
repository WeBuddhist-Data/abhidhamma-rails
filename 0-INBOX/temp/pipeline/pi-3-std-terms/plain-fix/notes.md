# pi-3 Hindi plain-fix notes (Phase A)

- 2026-12-05 start: read brief; created folder.
- famcmp.py (families vs Hindi pi-1 / pi-2 tracks) -> famcmp-raw.tsv; lk.py (look up a Pāli word in pi-1 / pi-2 / pi-3 plain); vocab.py (draft words not in pi-1 / pi-2).
- pi1_rules.py written (DROP organs, somanassa, domanassa, parideva, upāyāsa, samudaya, nirodha, maggasacca, D31 title, esa nayo; REWRITE sense viññāṇa / indriya, indriya named, naya → विधियों की मूल सूची, nayamukha, bhava list as pi-2 ^2-234, vokāra समूह, citta/upādā/dhātu guards; rework: minor 6 dropped, विज्ञान agr, truth names as pi-2, no comma in anaññātaññassāmi, अष्टांगिक → आठ अंगों वाला, बीच के बड़े / छोटे).
- rerun.py / --pi1: 0 errors; out-same/, out-pi1/ written. titles_check on out-pi1: same 174, D30 25, diff 0. vocab: only D30 forms + few plain words left.
- famcmp.tsv (118 rows, 10 choice, 9 D30) via famcmp_build.py; termfix.py -> tb-draft-hi.md (675 entries, 64 changed vs std; 100 renderings not literally in text, 94 also missing in std text = inflected/elided); termdiff.py hi -> termdiff-hi.txt (434 vs plain in use). Next: footnotes.
- fn: notes_src.py (pi-1 81 + pi-2 89 notes) -> fn/list.py -> footnote-list-hi.md / rows-hi.tsv (56: 53 pi-1/pi-2, 3 NEW incl. 1 optional प्रत्ययाकार); fn/apply.py --optional --write -> out-pi1-fn/ (all 56 placed, reading order = list). Next: inline notes.
- fix2/notes_list.py -> notes-list-hi.tsv (11 notes: 6 पाठभेद, 5 वर्तनी-भेद); fix2/notes.py --write -> out-pi1-final (A 2 relabel, B 1 gloss removed, C 1 ref; 4 पाठभेद / 7 वर्तनी-भेद). termfix re-run on out-pi1-final pending. Next: checks.
- checks (2026-12-06 resume): chapter ids 16 OK (ch15 56 trailing = defs), align 27/0 differing (std 5), align hidden 0 unmatched, check2 ALL OK (…पे०… 110 = std, fn 56 paired, 0 brackets, 0 धर्म/कर्म), agrscan 5 (same 7, std 7; list false positives), dhscan2 pending.
- dhscan2 278 vs same 267: the extra hits are the same sentences with the new words (false positives on «की धातु»). termfix re-run on out-pi1-final: 675 entries, 64 changed, 100 not literal (94 also in std). chk-final chapter ids 16/16.
- Hindi README written; samples-hi.txt (8). HINDI PHASE A DONE. Next: Marathi in plain-fix-mr/.
- 2026-12-06 (during Marathi): fn/list.py SUF + «ाँ»: the indriya note (pi-1 f42) now at ^3-2 «बाईस इन्द्रियाँ» (first use; was ^3-50 «आँख-इन्द्रिय»). apply/notes rerun; checks.sh + check2.py ALL OK again (56 paired, …पे०… 110). samples-hi regenerated.

## 2026-12-06 user decisions (plain-approval.md)
- D30 method words → pi-1/pi-2 plain forms (Hindi वर्गीकृत…/जुड़ा/अलग, Marathi समाविष्ट…/जोडलेला/वेगळा), counted Pāli-anchored rules in the re-run; reword NEW f1/f2; rerun checks, termbase, titles. All else approved (incl. optional प्रत्ययाकार note). ^3-112/213/343 spelling. Then Phase B.
- 2026-12-06 D30 stage done: d30.py (shared hi/mr) run in rerun.py --pi1 after rework, before pe.mark; Pāli-counted per block,
  frozen totals d30_expected.py {saṅgahena 231, saṅgaha noun 5, sampayoga noun 7, asaṅgahita 781, saṅgahita 396 (incl.
  saṅgahaṃ gatā), vippayutta 671, sampayutta 453 (जुड़े 383, जुड़ा 54, जुड़ी 16)}; 0 errors. ASG anchor also catches the
  sandhi saṅgahitā-asaṅgahita. d30cmp.py: forms vs the plain backup, all differences explained by the noun changes
  (परिघटना f → धम्म m, क्षमता f → इन्द्रिय f, तत्व m → धातु f …). titles_check: same 199, D30-only 0, diff 0. vocab: only
  अवर्गीकृत new. famcmp (9 rows «D30 user»), termfix (+D30 maps; 117 changed, 101 not literal, 9 std-found: 2 split by f1),
  termdiff 423. f1/f2 reworded (वर्गीकृत / जुड़ा), fn 56 placed, notes 4/7, checks.sh + check2 ALL OK, agrscan 25 (all
  false positives: lists, «धातु में से किन्हीं से जुड़ा» with an m subject), samples-hi (10). Next: Marathi chain.
- 2026-12-06 Phase B start. State before: tracks, track termbases, subtitle copies = HEAD (hi track 2653f4c6, tb 202b17e4,
  subtitle ea11dff3; mr track ca6d94bf, tb 37504c70, subtitle ad9d08ac); AI_translation pi-3 book / termbase / chapters = the
  std local version (backup-std-text-local/, book cabca345 hi / c11b0e95 mr). Track rebuild method = std Step 7
  (hi/report.md: book + track IDs + ../../pi-3-4/add_transclusions.py + verify_transclusions.py).
- Phase B done so far (both languages): chapters written in (16 files, identical to out-pi1-final); termbase drafts over the
  AI_translation and track termbases (hi a47c6718, mr 434ffc3f); books rebuilt (merge_rails.py with fm-hi.yaml / fm-mr.yaml from
  HEAD's book fm + revised line, termbase_approved 2026-12-06; 578 segments, IDs and line counts OK, «FAIL» only for the 56 / 57
  footnote definitions after the last ID, as expected); tracks: phaseB/track.py (IDs kept) → add_transclusions 519 →
  verify_transclusions ALL OK → phaseB/build_upload.py (4 durchens, 7 spelling notes dropped, blank line) → markers:
  add_markers.py (carry-over from HEAD) → anchor.py (old cuts by «…» items) → refit (align_check flagged hi 2 / mr 3) →
  pali_ell.py (cuts after the Pāli's r-th «…» item) → snap.py → pali_punct.py («?» / full stop ordinals) = track-<lg>-7.md;
  verify.py roundtrip true, 904 markers, wrong 0; align_check 0 flagged; 0 cuts mid-phrase where the Pāli ends a clause.
  Re-placed after the carry-over: hi 82 segments / 138 cuts, mr 60 / 100. Marathi ^3-227 pieces 10-11 one sentence off
  (inherited from the old track; a re-fit by sentence ends would put cuts out of order) left. Tracks written. Next: subtitle copies.
- 2026-12-06 Phase B (cont.): subtitle copies written (1423 pieces, IDs kept). Linter (offline: VAULT_API_BASE=127.0.0.1:9; the
  first, aborted run made one GET /v2/languages; languages.py unchanged = HEAD 1f35832e) + parser: 4 files OK. The Marathi
  lint warned the [^d1] lemma at ^3-66 was split by a ↩️ («कम्माचा ↩️ भव»); a scan for cuts before postpositions / verbs
  then found more. Moved by hand in the tracks (each to where the Pāli piece ends, as the same formula elsewhere):
  hi ^3-66, ^3-173, ^3-174, ^3-175, ^3-185, ^3-215; mr ^3-66, ^3-173, ^3-174, ^3-215, ^3-217, ^3-225 = track-<lg>-8.md.
  verify.py roundtrip true / 904 / wrong 0; align_check --pali pi-3.md flagged 0; midcheck 0; subtitle copies rebuilt
  (6 blocks each differ); linter + parser rerun.
