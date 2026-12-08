# Marathi pi-6 plain (Yamaka), Phase A work log

- 2026-12-07: scripts copied from ../../pi-5-plain/plain-fix-mr/ and adapted (common.py PI6_DEV, pali-before.md).
- rules_mr.py: the pi-5 file adapted (35 families in use, the rest in DROP; pi-5 resolutions dropped). New: nāma (pi-2 «नाम»;
  sg «मानसिक घटना» = nāmaṃ -> «नाम»), vokāra («पाच समूह असलेल्या भवात», pi-5), the three saṅkhāras («…ला घडवणारा संस्कार»),
  bare «रचना» -> संस्कार, vīriya, the lokuttara indriyas («…चे इन्द्रिय», pi-1 / pi-2), स्त्रीत्व- / पुरुषत्व-इन्द्रिय (pi-1),
  oblique X-इन्द्रिया, emphatic «च», the Hindi Pāli anchors (saññā, bhava), citta not mano (मनाचे आयतन, मनाचा धातू, मन म्हणजे),
  dhamma HONLY-APPLY (as the Hindi), bhava plural «अस्तित्वे» (katici bhave -> «काही भव», as the Hindi «कुछ भव»).
- hetu (hetuvāra, kusalahetū; 9): «कारण» -> «हेतू» (pi-1; the Hindi plain has «हेतु»).
- rework_mr.py: spelling 3425 and 17 agreement / plural items (frozen), read in agrscan_mr.py and mgdiff (scratch).
- pe.py EXPECTED = 1330.
- out-pi1/ written: 0 errors, …पे०… 1330. leftover2: 1838 hits, all deliberate (citta = mano 878; bhava «अस्तित्वात समाविष्ट»
  = pariyāpanna 612; khandha in the vokāra «… समूह असलेला भव» 348). agrscan_mr: 11 hits, both forms correct (read).

## Per chapter (out-pi1: blocks / changed / …पे०…) — all done in out-pi1
- preamble	blocks 3	changed 1	पे० 0
- 1-mulayamaka	blocks 139	changed 107	पे० 10
- 2-01-khandhayamaka	blocks 202	changed 120	पे० 0
- 2-02-khandhayamaka	blocks 169	changed 96	पे० 13
- 3-01-ayatanayamaka	blocks 95	changed 56	पे० 62
- 3-02-ayatanayamaka	blocks 48	changed 34	पे० 15
- 3-03-ayatanayamaka	blocks 49	changed 34	पे० 19
- 3-04-ayatanayamaka	blocks 69	changed 46	पे० 55
- 3-05-ayatanayamaka	blocks 69	changed 45	पे० 42
- 3-06-ayatanayamaka	blocks 69	changed 44	पे० 46
- 4-dhatuyamaka	blocks 51	changed 24	पे० 35
- 5-01-saccayamaka	blocks 160	changed 73	पे० 54
- 5-02-saccayamaka	blocks 122	changed 58	पे० 30
- 5-03-saccayamaka	blocks 33	changed 15	पे० 9
- 6-01-sankharayamaka	blocks 159	changed 90	पे० 39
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
- 9-01-dhammayamaka	blocks 170	changed 103	पे० 6
- 9-02-dhammayamaka	blocks 143	changed 88	पे० 8
- 9-03-dhammayamaka	blocks 72	changed 43	पे० 7
- 10-01-indriyayamaka	blocks 166	changed 145	पे० 126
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
