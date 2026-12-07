# pi-4 plain-fix notes (Hindi)

- 2026-12-06 start: read template.
- famcmp.py / lk.py written (pi-1, pi-2 tracks; pi-3 = ../../pi-3-std-terms/plain-out/ track, since 42bb536b restored the original plain in 3-TRANSFORMATIONS). famcmp-raw.tsv 99 families.
- famcmp segs_track fixed (multi-line blocks). famsub.py -> famsub.tsv (per substitution, pi-1/2/3 std vs plain). First verdict pass (in head):
  keep std where pi-1 std (khandha … dhamma, āsava, kilesa, sekkha/asekkha, puthujjana, sammāsambuddha, khaya, cetovimutti pi-2 …);
  DROP (plain = pi-1/2): samudaya, nirodha, somanassa, domanassa, abhiññā, anusaya, pamāda, arahatta (अर्हत्-पद), vimokkha
  (pi-1 मुक्ति-अवस्था), vimutti (pi-1 मुक्ति), kāma (इन्द्रिय-सुख), sampajāna (pi-2 स्पष्ट समझ), sati «सजग» sub, paññāvimutti (pi-2);
  choice: paññatti नामकरण (pi-1/2), niyata (plain निश्चित नियति), titles kept, person names (plain unless meaning error).
- pi1_rules.py + rerun.py --pi1: 70 swap families, 81 rework items (16 added), …पे०… 51, 0 errors; out-pi1/ written. kw.py, vocab.py added.
- famcmp_build.py -> famcmp.tsv (99, 25 choice); reworkcmp.py -> rework-pi1.tsv (kept 64, dropped 38, replaced 14, added 16; 16 choice); titles_check.py (plain-fix copy, pi-3 plain-out): same 64, diff 0; samples.py.
- termfix.py -> tb-draft-hi.md (2144 entries, 182 changed from std, 17 not literally in the text); termdiff.py hi.
- 2026-12-06 17:43 fn/: notes_src.py (pi-1 81, pi-2 89, pi-3 56 notes), list.py (57 notes: 51 pi-1/pi-2, 6 NEW: विवरण, कायसाक्षी, सकृदागामी, अनागामी, ऊर्ध्वस्रोत, स्रोतापन्न; pi-3's own 0), apply.py --write -> out-pi1-fn/ (57 placed, order kept, defs at end of 11-dasaka). Unplaced Pāli hits are everyday senses (hetu, paccaya requisites, kiriya, sasaṅkhāra effort).
- 2026-12-06 17:47 fix2/: notes_list.py hi -> notes-list-hi.tsv (95 notes: 38 पाठभेद, 55 वर्तनी-भेद, 1 unlabeled ^4-176, 1 देखें ^4-182); notes.py --write -> out-pi1-final/: A 23 पाठभेद→वर्तनी-भेद (15 stay), B 6 subs (^4-131 2 glosses removed; ^4-121/122/123/166 brackets dropped, words kept: choice), C refs in Hindi (ma. ni. 4, a. ni. 25, dī. ni. 1, vibha. 2, सर्वत्र 2, +3 specific). 0 Latin refs left.
- 2026-12-06 17:49 checks on out-pi1-final ALL OK (see README); termfix/termdiff/samples regenerated from out-pi1-final; README.md written. Hindi Phase A done; Marathi next.
- 2026-12-06 Phase B start: plain-approval.md 4 applied in fix2/notes.py (^4-121/122/123 and ^4-166 ×4: words removed with the brackets; counts 1/1/1/4 OK); Phase A checks re-run.
- 2026-12-06/07 Phase B (both languages; scripts in plain-fix/phaseB/): write_in.py hi|mr -> plain-out (chapters = out-pi1-final,
  tb-draft as both termbases, fm-<lg>.yaml from HEAD's book fm + revised + termbase_approved 2026-12-06, merge_rails: 250
  segments, FAIL only = definitions after the last ID; dashes 233 = HEAD). track.py hi|mr -> track-<lg>-0 (4 IDs kept) ->
  -1 (226 transclusions, verify ALL OK). build_upload.py -> track-<lg>-2 (15 durchens, 78 spelling notes dropped; the
  unlabeled ^4-176 note and ^4-182 see-also stay inline). Next: ↩️ markers (carry over from head-track, re-place), subtitle
  copies, linter / parser offline.
- 2026-12-07 Phase B (cont.), both languages: ↩️ carried over (add_markers 969 = Pāli) → anchor (0 moved) → refit (hi 6, mr 7
  flagged units) → pali_ell (hi 3, mr 2) → snap → pali_punct → track-<lg>-7: align 0 flagged, midcheck 0. cutscan.py (lemma
  and postposition / verb scan) + a list of cuts with no punctuation before them: fix8.py moved hi 12 / mr 10 cuts by hand
  (^4-37, 38, 120, 151, 171, 174 ×3, 182 ×3, 204; mr ^4-16, 64, 120, 171, 174 ×3, 182 ×3) → track-<lg>-8: verify.py
  roundtrip true / 969 / wrong 0, align 0 flagged (202 / 199 comparable), midcheck 0. Lint: [^d9] lemma ended in ” : marker
  now before the closing quote (build_upload.py, track-2/-8); mr [^d11] lemma «धम्म जाणून ती धम्माला …» (as the text).
  Tracks → plain-out (verify_transclusions ALL OK on the copies). subtitle.py --new (no library IDs of its own;
  translation_of / aligned_to_edition_id = pi-4-subtitle.md's) → 1195 pieces each, IDs = the root's 1219 in order.
  run_lint.py (offline wrapper: cached languages.py, VAULT_API_BASE 127.0.0.1:9, sockets refused): lint + parse OK for the
  4 files, network attempts 0, languages.py md5 unchanged, nothing written in 4-SYSTEM. Phase B done.
- 2026-12-07 coordinator: ^4-M-7 cuts one item off (HEAD's). Cause: align_check's «near» excuse also applied to item numbers;
  my scans read only the ID line. align_check_strict.py + itemcheck.py (whole blocks) → only ^4-M-7 in each language;
  fix9.py → track-<lg>-9 (hi 5 cuts, mr 3) → all checks 0 → plain-out track, subtitle copies, lint / parse redone offline.
  pi-3 Marathi plain: strict check flags ^3-1, ^3-2 (not touched).
