# Hindi pi-6 plain (Yamaka), Phase A work log

- 2026-12-07: scripts copied from ../../pi-5-plain/plain-fix/ and adapted (common.py PI6_DEV, pali-before.md, ORDER by two numbers).
- rules_hi.py rewritten for pi-6 (35 families, Pāli anchors fixed for tesaññeva, sambhava / pabhava, apariyāpanna); frozen.
- rework_hi.py: spelling इंद्रिय -> इन्द्रिय 3425; mūlayamaka agreement «मूल वाली हैं» -> «वाले हैं» 80, «नाम की हैं» -> «नाम के हैं» 24.
- gswap.py: Yamaka tenses added to F2M; PRE now stops at a locative «में» / «पर» (it had changed «पाँच समूहों वाले भव में उपेक्षा…»
  to «वाली भव», «जन्म लेने वाले पुरुषों में उपेक्षा…» to «वाली पुरुषों», «कान वाले जन्म लेने वालों में … धातु» to «कान वाली»,
  «उपेक्षा से जुड़े अंतिम चित्त» to «जुड़ी»: 36 wrong agreements, all gone).
- pe.py EXPECTED = 1330 (the Pāli count).
- out-pi1/ written: 0 errors, …पे०… 1330. leftover2: 575 hits, all deliberate (bhava «अस्तित्व के लोकों» = apariyāpanna 303;
  khandha in vokāra «… समूहों वाले भव», pi-5's approved form 272).
- agrsent 26 hits / agrscan: read, all false positives after the fixes (genitive structures; «मन से होने वाला विज्ञान» agrees
  with विज्ञान; «रहने वाली भव के राग की सुप्त प्रवृत्ति» agrees with प्रवृत्ति).

## Per chapter (out-pi1: blocks / changed / …पे०…) — all done in out-pi1
- preamble	blocks 3	changed 1	पे० 0
- 1-mulayamaka	blocks 139	changed 107	पे० 10
- 2-01-khandhayamaka	blocks 202	changed 122	पे० 0
- 2-02-khandhayamaka	blocks 169	changed 96	पे० 13
- 3-01-ayatanayamaka	blocks 95	changed 58	पे० 62
- 3-02-ayatanayamaka	blocks 48	changed 34	पे० 15
- 3-03-ayatanayamaka	blocks 49	changed 34	पे० 19
- 3-04-ayatanayamaka	blocks 69	changed 46	पे० 55
- 3-05-ayatanayamaka	blocks 69	changed 45	पे० 42
- 3-06-ayatanayamaka	blocks 69	changed 44	पे० 46
- 4-dhatuyamaka	blocks 51	changed 25	पे० 35
- 5-01-saccayamaka	blocks 160	changed 75	पे० 54
- 5-02-saccayamaka	blocks 122	changed 58	पे० 30
- 5-03-saccayamaka	blocks 33	changed 15	पे० 9
- 6-01-sankharayamaka	blocks 159	changed 91	पे० 39
- 6-02-sankharayamaka	blocks 130	changed 72	पे० 30
- 7-01-anusayayamaka	blocks 41	changed 35	पे० 24
- 7-02-anusayayamaka	blocks 34	changed 30	पे० 38
- 7-03-anusayayamaka	blocks 37	changed 33	पे० 27
- 7-04-anusayayamaka	blocks 37	changed 33	पे० 29
- 7-05-anusayayamaka	blocks 37	changed 33	पे० 28
- 7-06-anusayayamaka	blocks 37	changed 33	पे० 27
- 7-07-anusayayamaka	blocks 62	changed 55	पे० 49
- 7-08-anusayayamaka	blocks 12	changed 11	पे० 7
- 7-09-anusayayamaka	blocks 50	changed 44	पे० 41
- 7-10-anusayayamaka	blocks 37	changed 33	पे० 14
- 7-11-anusayayamaka	blocks 10	changed 9	पे० 0
- 8-cittayamaka	blocks 209	changed 125	पे० 8
- 9-01-dhammayamaka	blocks 170	changed 104	पे० 6
- 9-02-dhammayamaka	blocks 143	changed 88	पे० 8
- 9-03-dhammayamaka	blocks 72	changed 43	पे० 7
- 10-01-indriyayamaka	blocks 166	changed 146	पे० 126
- 10-02-indriyayamaka	blocks 70	changed 63	पे० 60
- 10-03-indriyayamaka	blocks 20	changed 18	पे० 0
- 10-04-indriyayamaka	blocks 20	changed 18	पे० 17
- 10-05-indriyayamaka	blocks 59	changed 50	पे० 91
- 10-06-indriyayamaka	blocks 40	changed 36	पे० 66
- 10-07-indriyayamaka	blocks 10	changed 9	पे० 15
- 10-08-indriyayamaka	blocks 39	changed 31	पे० 66
- 10-09-indriyayamaka	blocks 22	changed 19	पे० 31
- 10-10-indriyayamaka	blocks 12	changed 10	पे० 16
- 10-11-indriyayamaka	blocks 10	changed 9	पे० 15
- 10-12-indriyayamaka	blocks 39	changed 31	पे० 55
- 10-13-indriyayamaka	blocks 66	changed 48	पे० 0

## End of Phase A (2026-12-07)
- Footnotes placed (fn/list*.py, fn/apply*.py --write) -> out-pi1-fn/. famcmp, tbdraft, titles_check: done.
- checks.sh (PI6_PA = dev Pāli chapters) and scan_misc.py on out-pi1-fn: chapter ids OK, align 0 differing, align_hidden 0,
  footnotes paired and in order, 0 Pāli brackets, 0 धर्म / कर्म, …पे०… 1330. samples.py: 8 samples.
- Notes split via ../plain-fix/notes_list.py. Report: ../plain-report.md.
- 2026-12-08 Phase B: out-pi1-final (notes 27 / 14), plain-out written, track built and checked (see ../plain-report.md).
