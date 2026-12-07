# Hindi pi-4 std-terms, steps 2-5 — progress notes

Started 2026-12-03. Brief: pi-4-std-terms/hi-brief.md. Template: pi-3-std-terms/hi/.

## Progress
- [ ] read briefs, pi-3 template
- [ ] approved hashes checked (start)
- [ ] backup-hi-text + SHA256SUMS
- start: approved sha256 6/6 OK
- read: hi-brief, std brief, profile, pi-3 hi-brief, pi-3 hi/report, review6-hi, pi-4 summary/decisions/review-terms/term-list/brackets/footnotes
- backup-hi-text done (13 sums, layout as pi-3). dev copy: scratchpad/dev/{hi,pa} (PI4_DEV)
- read pi-3 scripts (common engine gswap swap_rules rework finish loans pe verify fnstrip checks agrscan dhscan2 leftover titles_check fm). tbdiff4.tsv (443 changed entries) in scratch
- swap_rules.py v1 (~90 families) runs; now reviewing MORE/HONLY mismatches
- 21:10 swap: patterns fixed (anusaya [aā], māna samāno, sammā samādiṭṭh); extra_res nirodha 4-M-5 ok, dhamma 4-60 apply, kamma 4-14 apply; HONLY reviewed (nirodha = anta/pariyosāna, byāpāda = byāpatti/byāpajjati as pi-1, bandhana, vippaṭisārī, sammodati: skip); 0 errors; frozen expected.py; stage2 written
- 21:21 step 3 started: leftover.py (pi-4 CHK), adherence on stage2 (443 misses, grouped in scratch adh2g.txt); reading ch 1-4 + 4-182..185; writing rework.py
- 21:33 rework extended (pending list + adherence stage3 161 misses: real ones fixed); pe: variant-bracket «…» excluded, 51 = Pāli 51
- 21:36 agrscan/dhscan2 copied+adapted; ch5-11 word-diffed; all rework (78?) and loans (33) counts frozen; pe EXPECTED 51; dry run clean
- 21:38 footnote kāma anchor widened (compounds; 25 footnotes); titles_check.py written (vs pi-3 std lists + pi-1 headings): 65 same, 0 diff after M6 aligned to pi-3; stage4 built clean
- 21:40 step 4: finish --write done (0 errors), termbase copied, fm.yaml + merge (FAIL only from fn definition lines, as pi-3); copied verify_hi_fn/fnstrip/fn_convert, wrote scans.py + checks.sh; next: run checks.sh (background)
- 21:43 agreement fix काले/उजले (5), meaning #15 aligned to std upapāta जन्म लेना; rewrite + merge; checks.sh rerun (git status replaced by find -newer brief: git hangs)
- 21:44 4-191 उसके वे / आस्रवों के क्षय (2 rules); rewrite + merge; final checks.sh run
- 21:45 4-168 बदरंग (2), 4-139 अनभिध्या (1); rewrite + merge; final checks.sh
- 21:47 DONE: final checks clean (see hi/check-summary.txt); report.md write refused by the harness, full report given in the reply

## fix6 (2026-12-04)
- fix6 started: read fix6-brief.md and review6-hi.md (1 major, 14 minor)
- fix6 edits: loans.py (theto दृढ़, मौजूद→विद्यमान 4, मेहनत→श्रम 2), rework.py (−^4-174 padhāna, −^4-168 dubbaṇṇo; +9 fix6 rules; RAW ^4-51), finish.py (PA akusala/dosa/byāpāda/magga; HF saddhā श्रद्धावान; BR_SKIP T-1, kusala 4-156; BR_ONCE sakadāgāmi). Major: mirror D40 («दान है …»): pi-1 ^1-1371 has the atthi formula but paired with «व्यर्थ है» (^1-1369), which D40 replaced; word-for-word pi-1 would keep the asymmetry and undo अभिज्ञा. Pre-fix6 copies in scratchpad *.pre6
- fix6 build: --stage4 then --write OK: rework 117 rules / 485 changes (fix6 10 / 25), loans 35 / 235, brackets 252, footnotes 25, pe 51; 45 lines changed vs pre-fix6 output, all expected; fm.yaml revised note updated. Running checks.sh
- fix6 DONE: checks as step 5 (verify 12/12+book, ids OK, align nobr/hidden 0, agrscan 96, dhscan2 9, approved 6/6, backup 13/13, fn_convert VALID 25, scans 0, titles 65/0, readonly 0, termbase cmp yes, merge FAIL only fn defs/fn copy OK); adherence 144 (+14 intended: phusitvā 8, 4-124 brahmacārī/cārī, 4-167, 4-168, 4-174, 4-191); review6/br.py rerun: only intended flags. Step-6 section appended to report.md (write accepted).
