# Marathi pi-7 plain (Paṭṭhāna), Phase A work log

- 2026-12-08: scripts copied from ../../pi-6-plain/plain-fix-mr/ and adapted (common.py PI7_DEV; pe.py EXPECTED 12912,
  «..» read as a «…» (TR_ANY, ^7-9-83), RESOLVE_FIRST ^7-49-178 «…pe. …»).
- rules_mr.py: the pi-6 families plus a pi-7 tail (DROP of the families pi-7 does not use, the paccaya names «X-चा प्रत्यय» /
  «X-च्या रूपाने प्रत्यय», NEW sekkha, parāmāsa, upādā, paccaya; hetu «मूळ» -> «हेतू» n -> m; ārammaṇa «विषय» -> «आलम्बन»
  outside ārabbha and «…चा विषय होणारा»; cetasika «चेतसिक»; mahābhūta «महाभूत»). 64 families, frozen by freeze.py.
- mgswap.py (pi-7): CHAIN for f -> m (the chains of qualifiers of one noun: «A नसलेली, पण B असलेली घटना» -> «… नसलेला,
  पण … असलेला धम्म»), starting after the last stop word («धम्मावर अवलंबून», «साठी», «–»), across «noun व noun» pairs and
  quoted names; nofin (POST stops at an oblique «-्या» word when no finite verb follows).
- rework_mr.py: spelling इंद्रिय -> इन्द्रिय 537; pañhāvāra frame to m 3320 / to f, n 264; the list «… असतो… तीन… Y-च्या
  रूपाने प्रत्यय असते…» -> «असतो» 577 sentences (one item, every member); paccaya chain «… उत्पन्न होते» -> «होतो» 13;
  «त्या त्या धम्म ते …» -> «ते ते धम्म …» 4.
- Checks on the draft: chain scan (f adjective, then «… धम्म»): 2039 -> 0 (the last 4, «बाह्य, दिसणारी व आघात करणारा धम्म», fixed by trying the member
  right before the separator first); «धम्म … असते / होते» scan 74 -> 25, read: all correct (another subject:
  प्रमुखता, चित्त, «नसते» lines); agrscan_mr (परामर्श, महाभूत added) read: the hits are possessed nouns («हेतू नसलेली
  चेतना») and modifiers of the next noun.
- Second pass (2026-12-08): hetu also anchored on «nahetu» (the paccanīya «मुळाचा प्रत्यय नसताना» and the tika-duka «स्वतः
  मूळ नसलेला» were left as HONLY: 1334 blocks -> 23); NEW families from the titles check against pi-1's mātikā: kāmāvacara /
  rūpāvacara / arūpāvacara «… लोकाशी संबंधित» -> «कामावचर / रूपावचर / अरूपावचर» 426 / 385 / 336 (= the Hindi counts),
  saṃkilesika «क्लेशांकडे नेणारा» -> «क्लेशांचा विषय होणारा» 862 (pi-1; Hindi «क्लेशों का विषय» 862), kenaciviññeyya
  «कोणत्यातरी चेतनेने» -> «विज्ञानाने» 251; rework: the Vitakkattika title «सततचा» dropped 25, «परामर्शापासून वेगळा, पण तिचा»
  -> «त्याचा» 21, «एक / दोन आधार असलेले» -> «प्रत्यय» 2 (headings). 69 families, refrozen.
- Third pass (2026-12-08, meaning check and the leftover scan): kukkucca «कौकृत्य» 2 (out of DROP); NEW thinamiddha «स्त्यान व
  मिद्धा» 24 and kāyagantha 54; cetanā excl fixed («कर्मामुळे» was taken for «कर»; «इरादा» 9 -> चेतना); upādāna «X-ला धरून
  ठेवणे» -> «X-चे उपादान», «कर्मकांड आणि व्रतांना …» -> शीलव्रतोपादान; gantha «गाठी» plural; citta «मनापासून वेगळा» ->
  «चित्तापासून वेगळा» 107 (cittavippayutta, pi-1 «चित्तापासून वेगळे») and «मने» -> «चित्ते» 4 (^7-8-29 bhavaṅga / cuti).
  Rework: «ज्या ज्या धम्म» -> «जे जे» 4; «झालेल्या / पावलेल्या / गेलेल्या चित्त आणि चेतसिक धम्म» -> «-लेले» 3; mgswap
  over-reach undone (करणारी स्कन्ध / हेतू 6, असलेली मोह 2, नसलेली … धम्म 4 + 5, the «…ली चेतना» chains 45 + 4);
  nānākkhaṇikā «वेगवेगळ्या क्षणी असणारी –» 122; «ग्रन्थांला» -> «ग्रन्थांना» 6. 72 families, refrozen.
- Footnotes (fn/list_mr.py, fn/apply_mr.py -> out-pi1-fn/): 80, 17 NEW (the paccaya names at ^7-U1, from ^7-1-N).
- notes7.py (in ../plain-fix/) -> ../notes-mr.md: the same 23 readings (now 21 पाठभेद + 2 with no label; proposed 5 / 18,
  20 relabelled) and the 5 remarks (proposed «टीप: …»).
- out-pi1/ written: 0 errors, …पे०… 12912; 13563 of 16249 blocks changed.

Per chapter (blocks / changed / …पे०…), after the third pass:
- preamble: blocks 3, changed 1, पे० 0
- 1-00-paccaya: blocks 74, changed 71, पे० 31
- 1-01-kusalattika: blocks 1691, changed 1316, पे० 749
- 1-02-vedanattika: blocks 271, changed 213, पे० 115
- 1-03-vipakattika: blocks 283, changed 240, पे० 303
- 1-04-upadinnattika: blocks 219, changed 192, पे० 252
- 1-05-sankilitthattika: blocks 91, changed 77, पे० 108
- 2-01-vitakkattika: blocks 244, changed 216, पे० 671
- 2-02-pitittika: blocks 103, changed 85, पे० 173
- 2-03-dassanenapahatabbattika: blocks 215, changed 191, पे० 261
- 2-04-dassanenapahatabbahetukattika: blocks 222, changed 193, पे० 265
- 2-05-acayagamittika: blocks 180, changed 147, पे० 194
- 2-06-sekkhattika: blocks 174, changed 146, पे० 152
- 2-07-parittattika: blocks 187, changed 162, पे० 367
- 2-08-parittarammanattika: blocks 85, changed 75, पे० 130
- 2-09-hinattika: blocks 10, changed 7, पे० 7
- 2-10-micchattaniyatattika: blocks 151, changed 127, पे० 148
- 2-11-maggarammanattika: blocks 104, changed 93, पे० 96
- 2-12-uppannattika: blocks 50, changed 43, पे० 76
- 2-13-atitattika: blocks 47, changed 41, पे० 48
- 2-14-atitarammanattika: blocks 93, changed 82, पे० 84
- 2-15-ajjhattattika: blocks 128, changed 109, पे० 211
- 2-16-ajjhattarammanattika: blocks 67, changed 56, पे० 67
- 2-17-sanidassanasappatighattika: blocks 133, changed 118, पे० 149
- 3-01-hetugocchaka: blocks 467, changed 388, पे० 578
- 3-02-culantaraduka: blocks 499, changed 388, पे० 517
- 3-03-asavagocchaka: blocks 318, changed 251, पे० 301
- 3-04-sannojanagocchaka: blocks 288, changed 226, पे० 253
- 3-05-ganthagocchaka: blocks 283, changed 224, पे० 296
- 3-06-oghayogagocchaka: blocks 4, changed 4, पे० 2
- 3-07-nivaranagocchaka: blocks 282, changed 216, पे० 279
- 3-08-paramasagocchaka: blocks 238, changed 182, पे० 269
- 3-09-mahantaraduka: blocks 1159, changed 894, पे० 1402
- 3-10-upadanagocchaka: blocks 273, changed 217, पे० 298
- 4-01-kilesagocchaka: blocks 1191, changed 899, पे० 1667
- 4-02-dukatika-hetuduka: blocks 1118, changed 922, पे० 134
- 4-03-dukatika-sahetukaduka: blocks 232, changed 190, पे० 37
- 4-04-dukatika-sappaccayaduka: blocks 139, changed 123, पे० 48
- 4-05-dukatika-asavaduka: blocks 117, changed 103, पे० 56
- 4-06-dukatika-sannojanaduka: blocks 90, changed 79, पे० 41
- 4-07-dukatika-ganthaduka: blocks 69, changed 63, पे० 46
- 4-08-dukatika-nivaranaduka: blocks 60, changed 53, पे० 35
- 4-09-dukatika-paramasaduka: blocks 54, changed 49, पे० 37
- 4-10-dukatika-sarammanaduka: blocks 164, changed 150, पे० 116
- 4-11-dukatika-upadanaduka: blocks 54, changed 48, पे० 31
- 4-12-dukatika-kilesaduka: blocks 57, changed 49, पे० 39
- 4-13-dukatika-dassanenapahatabbaduka: blocks 167, changed 149, पे० 143
- 4-14-dukatika-saranaduka: blocks 136, changed 115, पे० 111
- 4-15-tikaduka-hetuduka: blocks 579, changed 507, पे० 195
- 4-16-tikaduka-sappaccayaduka: blocks 93, changed 81, पे० 34
- 4-17-tikaduka-asavaduka: blocks 66, changed 59, पे० 32
- 4-18-tikaduka-sarammanaduka: blocks 60, changed 53, पे० 39
- 4-19-tikaduka-kilesaduka: blocks 60, changed 52, पे० 38
- 4-20-tikaduka-dassanenapahatabbaduka: blocks 105, changed 90, पे० 60
- 4-21-tikaduka-sauttaraduka: blocks 158, changed 133, पे० 99
- 5-01-anuloma-tikatika: blocks 284, changed 236, पे० 90
- 5-02-anuloma-dukaduka: blocks 165, changed 158, पे० 132
- 5-03-paccaniya-tika: blocks 85, changed 53, पे० 38
- 5-04-paccaniya-duka: blocks 194, changed 175, पे० 55
- 5-05-paccaniya-dukatika: blocks 119, changed 117, पे० 129
- 5-06-paccaniya-tikaduka: blocks 114, changed 110, पे० 96
- 5-07-paccaniya-tikatika: blocks 110, changed 108, पे० 98
- 5-08-paccaniya-dukaduka: blocks 82, changed 82, पे० 132
- 5-09-anulomapaccaniya-tika: blocks 145, changed 108, पे० 56
- 5-10-anulomapaccaniya-duka: blocks 127, changed 100, पे० 27
- 5-11-anulomapaccaniya-dukatika: blocks 203, changed 200, पे० 24
- 5-12-anulomapaccaniya-tikaduka: blocks 252, changed 249, पे० 77
- 5-13-anulomapaccaniya-tikatika: blocks 90, changed 87, पे० 18
- 5-14-anulomapaccaniya-dukaduka: blocks 126, changed 126, पे० 7
- 5-15-paccaniyanuloma-tika: blocks 70, changed 44, पे० 10
- 5-16-paccaniyanuloma-duka: blocks 76, changed 69, पे० 11
- 5-17-paccaniyanuloma-dukatika: blocks 199, changed 195, पे० 5
- 5-18-paccaniyanuloma-tikaduka: blocks 155, changed 152, पे० 9
- 5-19-paccaniyanuloma-tikatika: blocks 127, changed 119, पे० 1
- 5-20-paccaniyanuloma-dukaduka: blocks 121, changed 117, पे० 7

## Phase B (2026-12-08)
- Approved (plain-approval.md). Marathi: title wording item 161 (refrozen, 0 errors), footnotes refreshed (80 / 80).
- notes_apply7 → out-pi1-final/ (27 notes: 5 पाठभेद, 18 spelling, 5 remarks); write_in7 (book: 16249 segments, dashes 8717);
  track7 (8079 transclusions, ALL OK); build_upload7 (5 durchens); add_markers (27464 ↩️ from the HEAD track) + fix_marker7;
  linter / parser offline OK; checks on out-pi1-final as Phase A; hashcheck7 for the files in use.
