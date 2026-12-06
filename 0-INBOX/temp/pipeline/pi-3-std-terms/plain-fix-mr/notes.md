# pi-3 Marathi plain-fix notes (Phase A)

- 2026-12-06 start, after Hindi.
- famcmp_mr.py → famcmp-raw.tsv (104 families); lk_mr.py look-ups done.
- pi-1/pi-2 Marathi forms: nayo पद्धत; Dhammasaṅgaṇī «धम्मांची गणना»; Duka दुहेरी गट; antara मधले; «डोळ्याद्वारे होणारे विज्ञान»; «डोळा-इन्द्रिय»; pi-2 «सात बोध्यंग»; truth names «उत्पत्तीचे/अंताचे/मार्गाचे सत्य»; bhava list pi-2 ^2-234 (इन्द्रियसुखांच्या लोकातील भव, सूक्ष्म भौतिक लोकातील भव, अभौतिक लोकातील भव, संज्ञा असलेला/नसलेला भव, नैवसंज्ञानासंज्ञा भव, एक/चार/पाच समूह असलेला भव, नव्या जन्माचा भव).
- Plain pi-3 draft uses अस्तित्व for bhava («कर्माच्या रूपातील अस्तित्व», «ओळख नसलेले अस्तित्व», «ओळखीचा अभावही नसलेले अस्तित्व»...).
- Next: pi1_rules_mr.py + rerun_mr.py.
- pi1_rules_mr.py + rerun_mr.py written. out-same: 104 swap, 14 rework, …पे०… 110, 0 errors. out-pi1: 89 swap, 15 rework,
  …पे०… 110, 0 errors (nevasaññā row now takes all 6 blocks → saññā/bhava counts lower, expected None).
  DROP 15: D31, 5 organs, sadda, bala, somanassa, domanassa, parideva, upāyāsa, samudaya, nirodha, maggasacca.
  REWRITE: sense viññāṇa «Xद्वारे होणारे विज्ञान» (incl. mano), sense indriya «डोळा-इन्द्रिय», indriya named (आनंद/खिन्नता kept),
  naya only «पद्धतींची मूळ यादी», nayamukha «दृष्टिकोनांची मूळ यादी», dhammasaṅgaṇī «“धम्मांची गणना”», bhava list pi-2
  (कम्माचा भव, नव्या जन्माचा भव, इन्द्रियसुखांच्या लोकातील भव, नैवसंज्ञानासंज्ञा भव, एक समूह असलेला भव), chain pi-2
  (नाम आणि रूप, सहा आयतने), khandha guard, dhātu guard (title). rework: drop ^3-64/65 singular आहे; add truth names (36),
  aṭṭhaṅgika «आठ अंगांचा मार्ग» (11); RAW ^3-112 keeps «“विश्लेषण”» (pi-2), duka label only.
- ^3-146 titles: pi-1 1-matika.md changed 2026-12-03 after colleague's check → rework (5); titles_check same 174, D30 19, nikkhepa 8, diff 0. vocab_mr: only D30 / inflected / plain forms.
- famcmp_build_mr.py → famcmp.tsv (109 rows; 11 choice: D31 title, nayamukha, kammabhava, upapattibhava, kāmabhava, nevasaññā, vokāra, samudaya, nirodha, maggasacca, paccayākāra; 9 D30).
- termfix_mr.py → tb-draft-mr.md (669 entries, 69 changed vs std; 97 renderings not literal in the draft text, 7 found in std
  text with the std rendering = 6 sense-viññāṇa citation forms (text has only the oblique «…द्वारे होणाऱ्या विज्ञानाचा धातू») + upapatti
  «नवा जन्म» (text «नव्या जन्माचा भव»)). AS_TEXT buddho समजलेली, nāsaññā नैवसंज्ञानासंज्ञा. termdiff-mr.txt: 437 (9 added, 428 changed).
- Next: footnotes (fn/), then notes split (fix2/), checks, README.
- fn/: notes_src.py (Marathi pi-1 81 + pi-2 86) → list_mr.py → footnote-list-mr.md, rows-mr.tsv: 57 notes (54 pi-1/pi-2 wording incl. pi-1 f17 लौकिक which Hindi pi-1 lacks; 3 NEW: संग्रह (approved std note), सम्प्रयुक्त/विप्रयुक्त, optional प्रत्ययाकार); pi-1/pi-2 wording never differ; apply_mr.py --optional --write → out-pi1-fn (57 placed, list order).
- fix2/notes.py → out-pi1-final: ^3-112, ^3-343 पाठभेद → लेखनभेद (Hindi split) → 4 पाठभेद / 7 लेखनभेद; refs already Marathi.
- checks: chkcopy 57/57, …पे०… 110; chapter ids 15 OK + ch 15 trailing defs; align 75 repeated, 6 differing (= colleague's nobr
  baseline 6; आहे/आहेत number); align_hidden 0 unmatched; check2 ALL OK; scans: 6a-c 0; scan 1/5 = the pi-1 plain words kept
  (समूह vokāra, खिन्नता, पद्धत, तत्त्वांवरील title, उत्पत्ती truth names, words inside footnote texts); 6d = «पद्धत … समजलेली आहे» (f, right).
- termfix re-run on out-pi1-final: 95 not literal (8 std-found). samples-mr.txt. README.md written.
- MARATHI PHASE A DONE. Next: plain-report.md.
- plain-report.md written (2026-12-06). Phase A done; stop.

## 2026-12-06 user decisions (plain-approval.md)
- D30 method words → pi-1/pi-2 plain forms (Hindi वर्गीकृत…/जुड़ा/अलग, Marathi समाविष्ट…/जोडलेला/वेगळा), counted Pāli-anchored rules in the re-run; reword NEW f1/f2; rerun checks, termbase, titles. All else approved (incl. optional प्रत्ययाकार note). ^3-112/213/343 spelling. Then Phase B.
- 2026-12-06 D30 stage (../plain-fix/d30.py, MR rules) in rerun_mr.py --pi1: 0 errors; totals same as Hindi (d30_expected.py
  here): saṅgahena 231, saṅgaha noun 5, sampayoga noun 7 (incl. «कशाशीही जोडलेली आढळत नाहीत» ^3-305/^3-408), asaṅgahita 781,
  saṅgahita 396, vippayutta 671 (वेगळे 595, वेगळा 42, वेगळ्या 25, वेगळी 9), sampayutta 453 (जोडलेले 337, जोडलेल्या 86,
  जोडलेला 21, जोडलेली 7). Fixes on the way: «च्या संग्रहाने» attached, CONT/NUM guard for «सहा आयतनांच्या प्रत्ययाने»,
  कोणताही/कोणतेही as quantifiers. d30cmp mr: all differences from the plain backup explained by noun gender changes
  (घटना f → धम्म m 806, तत्त्व n → धातू m, क्षमता f → इन्द्रिय n, अस्तित्व n → भव m). titles: same 193, D30 only 0, nikkhepa 8,
  diff 0. famcmp 109 rows (11 choice, 9 D30 user); termfix 669, 122 changed, 97 not literal (10 std-found; 2 split by f1);
  termdiff 430. f1/f2 reworded (समाविष्ट / जोडलेला), fn 57 placed, notes 4/7, checks.sh: align 75 / 7 differing (agreement:
  number and gender follow the subject; Pāli -ā/-aṃ), check2 ALL OK, scans 6a-c 0, 6d 8 (all right: पद्धत, वेदना, संज्ञा,
  खिन्नता), scan 4 = the new plain words (intended). samples-mr (10). Phase A redo DONE both; next Phase B.
- Phase B (with Hindi, scripts in ../plain-fix/phaseB/): chapters, termbases (434ffc3f), book (fm-mr.yaml), track (IDs kept,
  519 transclusions, 4 durchens, 7 लेखनभेद dropped), markers 904 (re-placed 60 segments / 100 cuts; ^3-227 10-11 left),
  subtitle copy (1423 pieces, IDs kept) written. Linter / parser running.
- 2026-12-06 Phase B (cont.): see ../plain-fix/notes.md (Phase B is shared, in ../plain-fix/phaseB/). Marathi markers moved by
  hand after the lint warning: ^3-66 (was inside the [^d1] lemma), ^3-173, ^3-174, ^3-215, ^3-217, ^3-225; subtitle copy
  rebuilt; linter + parser rerun offline.
