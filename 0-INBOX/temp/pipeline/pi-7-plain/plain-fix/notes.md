# Hindi pi-7 plain (Paṭṭhāna), Phase A work log

- 2026-12-08: scripts copied from ../../pi-6-plain/plain-fix/ and adapted (common.py PI7_DEV, pali-before.md, ORDER by two
  numbers, BR also masks `{…}`; pe.py EXPECTED 12912, RESOLVE ^7-49-178 «…pe. …»).
- rules_hi.py rewritten for pi-7 (52 families, Pāli-anchored; frozen by freeze.py). The plain paccaya names «X-कारण» -> «X-प्रत्यय»
  (X changed only where pi-1 has the term: hetu, ārammaṇa, kamma, vipāka, indriya), «परिघटना» -> «धम्म».
- rework_hi.py: spelling इंद्रिय -> इन्द्रिय 111; pañhāvāra frame f2m 6124 / m2f 423 (the subject set off by a comma);
  «होता हैं» -> «होते हैं» 100 (two subjects); paccaya chains «धम्म X-प्रत्यय से… उत्पन्न होती है» -> «होता है» 129 + 1 + 3;
  frame with no comma («… धम्म … के लिए … प्रत्यय होती हैं») 25.
- gswap.py (pi-7 addition COORD): PRE goes on through chains of adjectives of the same noun («A वाली और B वाली»,
  «A वाली, B परिघटना», «… वाली भी, …», «… वाली, पर स्वयं …», members ending in a word with no gender, and the «को / पर / में»
  of a participle phrase); f2m only for the comma and the genderless members (the m2f nouns are not the head of a chain).
- agrsent / agrscan read after the fixes: the remaining hits are false positives (the participle agrees with a later head:
  «विचिकित्सा के साथ होने वाला मोह», «उदासी के साथ होने वाले …», examples after «–» with feminine subjects).
- Second pass (2026-12-08): gswap COORD also starts from the masked cut («हेतु रूपी न होने वाली, मार्ग को आलम्बन बनाने वाला
  धम्म» -> «वाला»; chain scan 16 -> 0); rework «अतीत / भविष्य / वर्तमान की, … धम्म» -> «का / के» 28 and «… की न होने
  वाला / वाले» 56; the counting headings «अकेले-अकेले कारण», «N कारणों का मेल», «साथी कारण», «… कारणों की छँटाई» -> «प्रत्यय»
  703 (the Pāli names no paccaya there; the paccaya family's HONLY blocks, all of them); NEW family upādā «व्युत्पन्न» ->
  «उपादाय» 864 (pi-1, pi-2). 53 families, refrozen.
- Third pass (2026-12-08, meaning check and the leftover scan): families re-added from pi-5 / pi-6 that pi-7 uses (vokāra 1,
  phoṭṭhabba 321, saṅkhāra 15, paṭigha 87, bhava 7, sīlabbataparāmāsa 21, sīlabbata, alobha / adosa / amoha 98, kukkucca 2,
  byāpāda 8); the 33 families with 0 hits removed; NEW attavādupādāna 4 and kāyagantha 54 (pi-1 «अभिध्या रूपी कायग्रन्थ»);
  upādāna also «आसक्तियाँ». Rework (agreement): purima «पहले-पहले / बाद-बाद की … धम्म» -> «के» 53; the modifier chain before
  स्कन्ध / महाभूत / हेतु («… वाली / हुई» -> «वाले / हुए», _mchain) 134; «पहले-पहले की विचिकित्सा … वाले» -> «के» 71;
  «… की विचिकित्सा के साथ होने वाली मोह» -> «का … वाला मोह» 9; «जानी वाल…» -> «जाने» 57. 66 families, refrozen.
- Footnotes (fn/list.py, fn/apply.py -> out-pi1-fn/): 80, 17 NEW (the paccaya names at ^7-U1, from ^7-1-N).
- notes7.py -> ../notes-split.tsv, ../notes-hi.md: 23 variant readings (now 11 पाठभेद / 12 वर्तनी-भेद; proposed 5 / 18,
  6 relabelled) and the 5 editor's remarks (proposed «टिप्पणी: …»).
- out-pi1/ written: 0 errors, …पे०… 12912; 14337 of 16249 blocks changed.

Per chapter (blocks / changed / …पे०…), after the third pass:
- preamble: blocks 3, changed 1, पे० 0
- 1-00-paccaya: blocks 74, changed 71, पे० 31
- 1-01-kusalattika: blocks 1691, changed 1640, पे० 749
- 1-02-vedanattika: blocks 271, changed 244, पे० 115
- 1-03-vipakattika: blocks 283, changed 258, पे० 303
- 1-04-upadinnattika: blocks 219, changed 200, पे० 252
- 1-05-sankilitthattika: blocks 91, changed 84, पे० 108
- 2-01-vitakkattika: blocks 244, changed 224, पे० 671
- 2-02-pitittika: blocks 103, changed 94, पे० 173
- 2-03-dassanenapahatabbattika: blocks 215, changed 194, पे० 261
- 2-04-dassanenapahatabbahetukattika: blocks 222, changed 199, पे० 265
- 2-05-acayagamittika: blocks 180, changed 157, पे० 194
- 2-06-sekkhattika: blocks 174, changed 151, पे० 152
- 2-07-parittattika: blocks 187, changed 163, पे० 367
- 2-08-parittarammanattika: blocks 85, changed 76, पे० 130
- 2-09-hinattika: blocks 10, changed 7, पे० 7
- 2-10-micchattaniyatattika: blocks 151, changed 128, पे० 148
- 2-11-maggarammanattika: blocks 104, changed 95, पे० 96
- 2-12-uppannattika: blocks 50, changed 44, पे० 76
- 2-13-atitattika: blocks 47, changed 42, पे० 48
- 2-14-atitarammanattika: blocks 93, changed 84, पे० 84
- 2-15-ajjhattattika: blocks 128, changed 112, पे० 211
- 2-16-ajjhattarammanattika: blocks 67, changed 58, पे० 67
- 2-17-sanidassanasappatighattika: blocks 133, changed 124, पे० 149
- 3-01-hetugocchaka: blocks 467, changed 407, पे० 578
- 3-02-culantaraduka: blocks 499, changed 415, पे० 517
- 3-03-asavagocchaka: blocks 318, changed 265, पे० 301
- 3-04-sannojanagocchaka: blocks 288, changed 240, पे० 253
- 3-05-ganthagocchaka: blocks 283, changed 235, पे० 296
- 3-06-oghayogagocchaka: blocks 4, changed 4, पे० 2
- 3-07-nivaranagocchaka: blocks 282, changed 230, पे० 279
- 3-08-paramasagocchaka: blocks 238, changed 194, पे० 269
- 3-09-mahantaraduka: blocks 1159, changed 951, पे० 1402
- 3-10-upadanagocchaka: blocks 273, changed 226, पे० 298
- 4-01-kilesagocchaka: blocks 1191, changed 936, पे० 1667
- 4-02-dukatika-hetuduka: blocks 1118, changed 978, पे० 134
- 4-03-dukatika-sahetukaduka: blocks 232, changed 203, पे० 37
- 4-04-dukatika-sappaccayaduka: blocks 139, changed 125, पे० 48
- 4-05-dukatika-asavaduka: blocks 117, changed 105, पे० 56
- 4-06-dukatika-sannojanaduka: blocks 90, changed 80, पे० 41
- 4-07-dukatika-ganthaduka: blocks 69, changed 63, पे० 46
- 4-08-dukatika-nivaranaduka: blocks 60, changed 53, पे० 35
- 4-09-dukatika-paramasaduka: blocks 54, changed 49, पे० 37
- 4-10-dukatika-sarammanaduka: blocks 164, changed 150, पे० 116
- 4-11-dukatika-upadanaduka: blocks 54, changed 48, पे० 31
- 4-12-dukatika-kilesaduka: blocks 57, changed 49, पे० 39
- 4-13-dukatika-dassanenapahatabbaduka: blocks 167, changed 149, पे० 143
- 4-14-dukatika-saranaduka: blocks 136, changed 115, पे० 111
- 4-15-tikaduka-hetuduka: blocks 579, changed 508, पे० 195
- 4-16-tikaduka-sappaccayaduka: blocks 93, changed 80, पे० 34
- 4-17-tikaduka-asavaduka: blocks 66, changed 59, पे० 32
- 4-18-tikaduka-sarammanaduka: blocks 60, changed 53, पे० 39
- 4-19-tikaduka-kilesaduka: blocks 60, changed 52, पे० 38
- 4-20-tikaduka-dassanenapahatabbaduka: blocks 105, changed 90, पे० 60
- 4-21-tikaduka-sauttaraduka: blocks 158, changed 133, पे० 99
- 5-01-anuloma-tikatika: blocks 284, changed 236, पे० 90
- 5-02-anuloma-dukaduka: blocks 165, changed 158, पे० 132
- 5-03-paccaniya-tika: blocks 85, changed 58, पे० 38
- 5-04-paccaniya-duka: blocks 194, changed 175, पे० 55
- 5-05-paccaniya-dukatika: blocks 119, changed 117, पे० 129
- 5-06-paccaniya-tikaduka: blocks 114, changed 113, पे० 96
- 5-07-paccaniya-tikatika: blocks 110, changed 108, पे० 98
- 5-08-paccaniya-dukaduka: blocks 82, changed 82, पे० 132
- 5-09-anulomapaccaniya-tika: blocks 145, changed 113, पे० 56
- 5-10-anulomapaccaniya-duka: blocks 127, changed 101, पे० 27
- 5-11-anulomapaccaniya-dukatika: blocks 203, changed 201, पे० 24
- 5-12-anulomapaccaniya-tikaduka: blocks 252, changed 249, पे० 77
- 5-13-anulomapaccaniya-tikatika: blocks 90, changed 88, पे० 18
- 5-14-anulomapaccaniya-dukaduka: blocks 126, changed 126, पे० 7
- 5-15-paccaniyanuloma-tika: blocks 70, changed 49, पे० 10
- 5-16-paccaniyanuloma-duka: blocks 76, changed 70, पे० 11
- 5-17-paccaniyanuloma-dukatika: blocks 199, changed 197, पे० 5
- 5-18-paccaniyanuloma-tikaduka: blocks 155, changed 155, पे० 9
- 5-19-paccaniyanuloma-tikatika: blocks 127, changed 127, पे० 1
- 5-20-paccaniyanuloma-dukaduka: blocks 121, changed 119, पे० 7

## Phase B (2026-12-08)
- Approved (plain-approval.md). Marathi: title wording item 161 (refrozen, 0 errors), footnotes refreshed (80 / 80).
- notes_apply7 → out-pi1-final/ (27 notes: 5 पाठभेद, 18 spelling, 5 remarks); write_in7 (book: 16249 segments, dashes 8717);
  track7 (8079 transclusions, ALL OK); build_upload7 (5 durchens); add_markers (27464 ↩️ from the HEAD track) + fix_marker7;
  linter / parser offline OK; checks on out-pi1-final as Phase A; hashcheck7 for the files in use.
