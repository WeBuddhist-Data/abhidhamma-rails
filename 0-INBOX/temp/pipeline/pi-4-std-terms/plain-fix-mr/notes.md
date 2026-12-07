# pi-4 plain-fix-mr notes (Marathi)


- 2026-12-06: Hindi Phase A done (../plain-fix/README.md). Marathi start. backup-mr-text existed (2026-12-04, SHA256SUMS OK, = HEAD).
- No Marathi std chain (../mr/ = Hindi copies except common.py). Plan: rules_mr.py = Family objects (../mr/engine.py, ../mr/common.py)
  mirroring the Hindi pi-1 families (fams list: ../hi/swap_rules.py patched by ../plain-fix/pi1_rules.py), Marathi plain →
  Marathi pi-1 (pi-2, pi-3) forms; then rework_mr items where the Marathi has the same fault; rerun_mr.py → out-pi1/.
- tbmap.py → tbmap.txt: per family the pi-4 termbase keys, plain vs approved std Marathi rendering.
- word counts in the plain (backup): शिकवण 87, घटना 102, मळ ~78, सदाचार 54, हितकारक 42, हानिकारक 27, बंधने 35, कर्म 33,
  सजगता 33, एकाग्रता 34, मन 226 (citta?), कंजूसपणा 31, दुर्भावना 28, गुरू 27.

## 2026-12-06 Marathi chain built
- rules_mr.py: 49 families (incl. dhamma states / Teaching, citta), frozen EXP (872 substitutions); rework_mr.py: 40 items
  (5 mātikā lists from pi-2, 1 M-5 kept), frozen counts. rerun_mr.py --log --write -> out-pi1/: 0 errors, …पे०… 51.
- Leftover scan on out-pi1: कर्म 0, धर्म 0, समूह / क्षमता / इंद्रिय / तत्त्व / हितकारक / हानिकारक / सजगता 0; घटना only
  «अद्भुत घटनांचे वर्णन» (8, kept); शिकवण only 4-148 «शिकवण उच्चारली» (kept); अडथळा = āvaraṇa (as Hindi बाधा).
- fam_mr.py -> famcmp-mr.tsv (93 rows: 49 families, 39 rework, 5 kept; 20 choice).
- Later the same day: dhamma (states / Teaching), citta and bhava families added (50 families, EXP frozen, 889); the eye
  door «डोळा-इन्द्रिय» with the mind door; rework 46 items (mātikā M-0 «मूळ यादी», M-1–M-6 incl. M-5 truths and the quoted
  «“न जाणलेले मी जाणीन”» as the approved pi-3; 5 agreement fixes after reading the gender-changing terms; vedanā in the
  paccavekkhaṇā formula). Bug fixed: the whole-block rewrite first ate the block IDs (mask hides them): now set directly.
- Footnotes 54 (4 NEW), notes 15 / 78, termbase draft 241 changed, all checks OK, titles 64 / 0. README.md written.
- plain-report.md written (Phase A, both languages). Stopped: Phase B waits for approval.
- 2026-12-06/07 Phase B fixes found while building the track: (1) rework_mr.py whole-block rewrite dropped the leading blank
  line of the mātikā blocks (add_transclusions saw 220 of 226 blocks): now kept; (2) rules_mr.py «ती शिकवण» matched inside
  «ती शिकवणीला» (^4-189 gave «तो धम्मीला»): now «ती शिकवण» + word end. rebuild.sh re-runs the whole chain: all OK, counts
  unchanged. Phase B log: ../plain-fix/notes.md.
- 2026-12-07 Phase B done for Marathi too (track, subtitle copy, lint / parse offline): see ../plain-fix/notes.md.
