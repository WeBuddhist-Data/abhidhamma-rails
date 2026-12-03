# Marathi pi-3 std-terms — notes (resumable)

Started 2026-12-03 (resumed after app restart; nothing was on disk).

## Progress
- [ ] approved hashes checked (start)
- [ ] backup-mr-text/ + SHA256SUMS
- [x] approved hashes checked at start: all 6 OK (2026-12-03)
- [x] backup-mr-text/ made: plain book + 16 chapters, SHA256SUMS 17/17 OK, identical to live
- read: mr-brief, hi/report.md (incl fix6), hi/review6-hi.md, hi/notes.md, hi/checks.sh, pi-2 mr/report.md (incl fix6, step 7)
- pi-2 mr scripts downloaded (brctl)
- read: std brief, profile, decisions.md, summary.md, review6-mr (start)
- dev copies: scratch dev/mr (backup, 16/16 sums OK), dev/pa (Pāli split), dev/hi (Hindi final), inputs
- read term-list, brackets, footnotes-mr, termbase format; survey: 616 distinct words, 578 blocks, formulaic; plan = hi architecture (swap_rules/engine/rework/finish) adapted
- design (2026-12-03):
  - scratch tools: $S/ng (contexts), mr/show.py (PA/MR/HI per block); S=session scratchpad, PI3_DEV=$S/dev
  - counting formula MR: «X एका स्कन्धात, अकरा आयतनांत, अकरा धातूंत संगृहीत / असंगृहीत»; q «किती स्कन्धांत, किती आयतनांत, किती धातूंत …»;
    «किती गोष्टींच्या बाहेर» → «किती गोष्टींत असंगृहीत»; neg «कोणत्याही स्कन्धात, कोणत्याही आयतनात किंवा कोणत्याही धातूत असंगृहीत नाही(त)»
  - conjunction keeps «A, B आणि C यांच्याशी सम्प्रयुक्त / यांच्यापासून विप्रयुक्त»; kehici «एका आयतनातील व एका धातूतील काहींशी / काहींपासून»
  - khandhasaṅgahena «स्कन्धांच्या संग्रहाने» (plain «समूहांच्या दृष्टीने समाविष्ट (नाहीत)» → «… संगृहीत / असंगृहीत आहेत»)
  - titles: plain f pl stems (case-invariant) → pi-1 MR titles (m pl direct; oblique -ल्या/-णाऱ्या/-च्या + धम्मां-); build title map from ch2 alignment
  - pi-2 MR sense names: चक्षूचे आयतन, श्रोत्राचे, घ्राणाचे, जिह्वेचे, कायाचे, मनाचे, दृश्य रूपाचे, ध्वनीचे, वासाचे, चवीचे, स्प्रष्टव्याचे, धम्मांचे आयतन; X-चा धातू; चक्षुविज्ञानाचा धातू; चक्षुरिन्द्रिय, श्रोत्रेन्द्रिय, घ्राणेन्द्रिय, जिह्वेन्द्रिय, कायेन्द्रिय, मन-इन्द्रिय, स्त्रीत्व-इन्द्रिय …, «“न जाणलेले मी जाणीन” या भावाचे इन्द्रिय», पूर्ण ज्ञानाचे इन्द्रिय, पूर्ण ज्ञान प्राप्त झालेल्याचे इन्द्रिय
  - chain (pi-2 MR): «अविद्येच्या प्रत्ययाने संस्कार», «संस्कारांच्या प्रत्ययाने विज्ञान», नामरूप, षडायतन sg
- titles plan: mr/make_titles.py → mr/titles.tsv (pali key, plain stem from ch2 alignment, pi-1 MR title with D30 जोडलेले/वेगळे→सम्प्रयुक्त/विप्रयुक्त, oblique form by right-to-left agreement conversion); 175 aligned + 24 ceva/ca (reorder key) + 6 vippayutta-sāsava (pi-1 nikkhepa text «आस्रवांपासून वेगळे, आस्रवांचा विषय होणारे धम्म»)
- pi-1 MR chapters downloaded (no dataless)
- titles.tsv built: 190 titles (182 pi-1 mātikā + 8 pi-1 nikkhepa forms). Next: swap_rules.py (writing now)
- decisions: bhava minimal swap «कम्माच्या रूपातील भव», «पुनर्जन्माच्या रूपातील भव», «कामलोकातील भव»?, «सूक्ष्म भौतिक लोकातील भव»; X-मुळे होणारा Y → «X-च्या प्रत्ययाने होणारा Y» (gender of Y); ^3-352 «नवव्या पद्धतीच्या» → «नवव्या पदाच्या» (Pāli padassa) + «संगृहीत आहेत»

## 2026-12-03 (resumed)
- swap_rules.py written (families: names/titles/senses/indriya/objects/bhava/core/mind/citta/hetu/groups/other/dhātu/dhamma/D30),
  extra_res.py (empty), make_std.py (copy of hi). First run: titles 985 (pāli 955), khandha 1188, āyatana 1194, dhātu 1236,
  dhamma 1778, kehici 212 OK; 6 errors (citta/bhava 3-227, 3-455 verses; nirodha 3-48, 3-198). Next: leftover scan.
- swap fixes: make_titles (one-word «vipākadhammadhammā» keys; «X घटनांपैकी नसलेल्या» stems for *no* titles; unique-stem
  guard; 192 titles), titles.py (masked bracket before घटना), maggasacca family, vokāra oblique, बोध्यंगां, number+इन्द्रिये,
  hetu not «मूळ यादी»; resolutions: citta 3-227/3-455. 0 errors; expected.py frozen. Scratch output: $S/st2 (lo.py).
- Next: rework.py (D30 locative formula, partial/negated forms, agreement), then loans/pe/finish.
- rework.py written: LIST locative (608), single oblique (32), किती गोष्टींत (259), ^3-64/65 singular (6), ^3-318 agr, ^3-190
  प्रत्ययाकार, ^3-352 नवव्या पदाच्या, tika/duka तिहेरी/दुहेरी गट (34), RAW ^3-112 विभङ्ग. Clean scans (no यांत/यांच्या left).
  Runner: $S/rw.py → $S/st3. Next: loans.py, pe.py, finish.py.
- fixes: नामरूप chain oblique (no double ā), citta «मन तीन» ^3-255, ^3-447 नवव्या पदाच्या, ^3-455 pi-1 ^1-1564 wording; expected refrozen.
  Title coverage (tcov.py): Pāli titles outside titles.tsv are 14 (variants, ^3-453/455 lists) and come out consistent.
  Loans: none of the pi-2 set occurs; «संचय कमी करण्याकडे» is pi-1's approved title (kept).
- loans.py (no rules; scan documented), pe.py (copy; ^3-357 «..» fixed in rework → 110 marked), finish.py (hi structure + pi-2 mr
  stems/SUFX/FN_HX; organ brackets only on own genitive). --stage4 run OK: brackets 419, footnotes 76, …पे०… 110, 0 errors.
  Next: titles_check.py, scans, then --write, termbase copy, fm.yaml + merge, checks.sh, report.
- titles_check.py (stage4): same 174, D30 only 19, pi-1 nikkhepa 8, diff 0, notfound 0. scans.py: all 0.
- 2026-12-03: finish.py --write done (PI3_DEV backup copy): chapters written = stage4 byte for byte. Next: termbase copy,
  fm.yaml + merge_rails, checks.sh, report.

## 2026-12-03 (resumed after compaction)
- finish.py --write rerun with the new rework fixes (^3-518 agr, ^3-227/^3-455 उद्भवलेले, ^3-316 असलेले) and pe.py «..» handling: EXIT 0, all rework counts OK, …पे०… 110, brackets 419, footnotes 76.
- adherence misses classified: all checker artefacts or title forms (āyatanehi N formula entries ~220, kehici «काहींशी / काहींपासून» alternates 33, bodhi/aṅga 22 → बोध्यंग, avacara/arūpa 22 → -āvacara, vitakka/vicāra pairs 18, duka/tika/indriya/aññā labels, cittasaṃsaṭṭha… 8 + samuṭṭhāna/sahagata/sahabhū/hetuka title forms 10 → termbase proposals).
- checks.sh rerunning in the background.

- 2026-12-03: finish rerun (reason text in swap_rules.py only; chapters identical). checks.sh all clean (text_pe 16/16, scans 10/10, titles diff 0, approved 6/6, fn_convert VALID; adherence 358 all artefacts). Harness refused report.md: the full report goes in the reply.

## 2026-12-03 step-6 corrections (review6-mr.md)
- rework.py FIX6 (Pāli-anchored, per-block counts): ^3-71 «दोन स्कन्ध…» → «दोन स्कन्धांत…» (2); jīvitaṃ «जीवनशक्ती» → «जीवन» (6). finish.py passes pali_raw() to rework.apply. scans.py LEFT + जीवनशक्ती. finish --write running from backup-mr-text.
- checks.sh after fix6: all as before (text_pe 16/16, scans 10/10, titles diff 0, approved 6/6, fn_convert VALID 76).
