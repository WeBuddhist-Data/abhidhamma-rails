# Hindi pi-3 std-terms notes

- 2026-12-02: restarted after stall; hi/ created.
- start: approved sha256 all 6 OK
- read: hi-brief, std brief, profile, pi-2 hi-brief, pi-2 hi/report, pi-3 summary.md, decisions.md
- files were dataless: brctl download + cat >/dev/null run
- backup: backup-hi-text/ (book + 16 chapter files, SHA256SUMS) started 2026-12-02; build reads from there
- plan: hi/common.py (SRC=backup-hi-text), engine.py copy, swap_rules.py (pi-3 families), make_std.py, rework.py,
  loans.py, pe.py, finish.py, verify_hi_fn.py, fnstrip.py, agrscan.py, leftover.py, checks.sh, fm.yaml
- dev copies of Hindi + Pāli in session scratchpad (fast disk); scripts live in hi/
- backup-hi-text done: 17 sums; termbase in use still 202b17 (plain). Scratch copies verified = backup (0 diffs).
- hi/common.py written (PI3_DEV env = scratch dir with hi/ pa/), hi/engine.py + py copied from pi-2.
- survey: Hindi text 32k words, 403 distinct; 685 unique sentences. tbdiff (plain→std) in scratch tbdiff.txt (432).
- design: counting formula «X एक स्कन्ध में, ग्यारह आयतनों में, ग्यारह धातुओं में संगृहीत है»; «कितनों में असंगृहीत है?»;
  sampayoga keeps the plain's «A, B और C से सम्प्रयुक्त»; kehici «… में से किन्हीं से सम्प्रयुक्त / विप्रयुक्त».
- renderings decided (pi-2 approved where pi-3 tb silent): कम्म रूपी भव, पुनर्जन्म रूपी भव, कामलोक में भव, संज्ञा वाला भव,
  संज्ञा से रहित भव, «न संज्ञा वाला, न संज्ञा से रहित भव», N वोकार वाला भव; पूर्ण ज्ञान की इन्द्रिय, पूर्ण ज्ञान पा चुके की इन्द्रिय;
  X-इन्द्रिय (श्रद्धा-, सुख-, उपेक्षा- …), चक्षुरिन्द्रिय …, मन-इन्द्रिय, जीवितेन्द्रिय; विषय→आलम्बन only for ārammaṇa
  («का विषय बनने वाला» -niya stays); «मन के विषयों का आयतन/तत्व» → «धम्मों का आयतन / की धातु»; N धातुएँ (nom pl).
- gswap.py copied from pi-2 (f2m धम्म etc, m2f धातु etc).
- step 2 swap_rules.py: ~110 families, all counts match the Pāli (0 errors); mismatches auto-resolved (ZERO 247, FEWER 101,
  MORE 21, HONLY 20 = mano «मन का आयतन/धातु» kept, citta compounds 12 by hand in extra_res.py). Not yet frozen.
- next: rework.py (D30 formulas, kehici, agreement, nāmarūpa sg), loans, pe, finish (brackets/footnotes), checks.
- D30 participles + kehici (212=212) + saṅgahena in swap (family E); rework.py: locative LIST formula (643), कितनों में (259),
  कितनी धातुओं, agreement (coordinated adj, धातुएँ, नामरूप sg ^3-64/65). gswap: … added to BOUND. rūpa(matter) after nāmarūpa.
- dev loop: scratch dev3.py (PI3_DEV=scratch) writes scratch s3/. Next: read before/after pairs, loans (बिल्कुल), pe, finish.
- FROZEN: expected.py (115 swap rules), rework.py counts (12 rules), pe.py EXPECTED=110, loans 1 rule (बिल्कुल→सबसे, 2).
- finish.py adapted (PA anchors pi-3, FN_KEY saṅgaha → संग्रह/संगृहीत, FN_ALT none): dev run = brackets 413, footnotes 62
  (saṅgaha 11, hetu 11, gantha 11, parāmāsa 11, yoga 10, sekkha 6, abyākata 2, kāma 0), …पे०… 110. Next: check scripts.
- 19:46 restart: scratch gone; rebuilding dev copies from backup-hi-text + Pāli split
- dev copies rebuilt in scratch/dev (hi 16 = backup sums, pa 17)
- finish dry run gave brackets 0: brackets.tsv was dataless at read → guard added (62/8)
- 20:08 BUILT: finish.py --write (brackets 413, footnotes 62, pe 110, all counts OK); termbase in use = approved std (c6740e82)
- checks.sh running (bg)
- checks mostly done: verify 16/16 + book 578 OK; merge FAIL(defs)/fn OK; align 0 diff w/o brackets; hidden 0; adherence 264 misses; agrscan 7 fp; leftover 0 real
- approved check: 2 FAILED were iCloud empty reads (e3b0c442) of evicted files; after brctl download all 6 match. checks.sh now downloads first.
- fn_convert VALID 62; dhscan2 259 = false positives (की/कितनी/किसी/गिनती/किन्हीं/रूपी)
- 20:32 protected folders: 0 files newer than hi-brief.md (1-SOURCES, 4-SYSTEM, 3-TRANSFORMATIONS, Marathi pi-3). Report: harness refused report.md write → full report in reply. DONE.
- 21:07 step-6 fixes started (fix6-brief.md)
- fix6 rules in rework.py (FIX6 kind fix6 + RAW), finish anchors (saṅgaha compound, asaṅgaha āsaṅgah, yoga a?yog), FN_SKIP ^3-352; uppanna swap removed (refrozen 114). dry run: brackets 420, footnotes 62
- 21:10 rebuilt after fix6 (brackets 420, footnotes 62); titles_check: same 174, D30-only 25, diff 0, notfound 0; running checks.sh
- 21:20 fix6 checks all pass (merge 578, verify 16/16 + book, align 0, fn_convert VALID 62, approved 6/6, backups OK, adherence 262). leftover: uppann row removed (pi-1 text kept). DONE
