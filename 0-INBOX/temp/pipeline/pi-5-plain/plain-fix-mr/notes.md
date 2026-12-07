# Marathi pi-5 plain (Kathāvatthu), Phase A work log

- 2026-12-07: tools copied from ../plain-fix/ (common.py LG=mr, engine.py, pe.py, rerun_mr.py, readmm.py, sent.py,
  perchap.py, freeze.py); lift.py and pm.py written to find the plain renderings (Pāli-anchored word lifts, side-by-side
  windows). Renderings of pi-1 … pi-4 looked up in the approved books (count script in the scratchpad).
- mgswap.py written: the Marathi gender agreement (three genders; direct case only; PRE = the noun phrase walked back over
  the old gender's variable words and invariable adjectives, stopping at a genitive, a topic demonstrative, a governed
  «-च्या»; POST = the predicate to the boundary or the first finite verb, oblique forms and later clauses left).
- rules_mr.py: 73 families (pi-1 renderings, then pi-2 …); rework_mr.py: इंद्रिय -> इन्द्रिय (443), 4 agreement items,
  the doubled ellipsis «……» (3; it broke the …पे०… count in ^5-238, ^5-285, ^5-305).
- Step 1 done: out-pi1/ written, 0 count errors, …पे०… 4108 = Pāli (frozen in pe.py), counts frozen (freeze.py).
  Agreement: agrscan_mr.py -> check-agrscan.txt (148 hits / 25 distinct, read: topic markers «X हा आलम्बन असलेले»,
  bahuvrīhi «आलम्बन नसलेला», list predicates; none left to fix); leftovers -> check-leftover.txt (समूह 69 = vokāra,
  बंधन 33 = bandhana, परिणाम 41 = "result", «शिकवणीत» 20 = sāsana / pāvacana, कर्मकांड kept outside sīlabbata).
- Chapter progress: all 32 files through step 1 (the families run book-wide; per chapter counts: perchap.py).
- Kept as the Marathi pi-1 / pi-2 / pi-4 keep them (no family): sakadāgāmī «एकदा परतणारा», anāgāmī «पुन्हा न परतणारा»,
  brahmacariya «पवित्र जीवन», ahirika «निर्लज्जपणा», the spheres «सूक्ष्म भौतिक लोक» / «अभौतिक लोक», paccaya «कारण»
  (pi-2 compound member), vokāra «समूह असलेला भव», parāmāsa «चुकीची धारणा» (as the Hindi), vibhavataṇhā «अस्तित्वाच्या
  अभावाची तृष्णा» (as the Hindi «अनस्तित्व की तृष्णा»), the -iya adjectives «X चा विषय होणारा» (pi-2).
- uddhaṃsota (pi-4) added (15). The footnote draft placed only 44 notes against the Hindi 72: the Marathi termbase still had
  the plain wording for pi-1 terms the families had missed. Added (Pāli-anchored, counted, frozen): alobha / adosa / amoha
  (39), muditā (4, m->f via mgswap), lokuttara «जगाच्या पलीकडील» -> लोकोत्तर (110), lokiya «(या) जगाशी संबंधित» -> लौकिक (147),
  mahābhūta «मूळ भौतिक घटक» -> महाभूते (14; rework: «होणारे» -> «होणारी» in 2 sentences of ^5-698), paṭigha «तिटकारा» ->
  प्रतिघ (35), passaddhi «प्रशांती» -> प्रश्रब्धी (1), nāmarūpa -> «नाम आणि रूप» (pi-2, 8), paccaya where the Hindi has प्रत्यय:
  «आधार» (53) and «कारण» (15, n->m), kiriya «क्रियात्मक» -> क्रिया (20). saḷāyatana was already «सहा आयतने» (āyatana family).
  85 families frozen; out-pi1/ rewritten, 0 errors, …पे०… 4108. agrscan_mr.py again: 148 hits / 25 distinct (unchanged).
- Footnotes: fn/list_mr.py (T extended with the terms above) + fn/apply_mr.py -> footnote-list-mr.md, rows-mr.tsv,
  out-pi1-fn/: 72 notes, 0 NEW (paññatti वर्णन has pi-4 f1), 1 pi-3, 4 pi-4; 11 table terms not in the text.
- 2026-12-07: famcmp.py -> famcmp-{hi,mr}.tsv; tbdraft.py -> tb-draft, termdiff; titles_check.py -> titles-check (heading res added: Hindi citta 5-24-1-0, 5-24-2-1-0; bhava 5-296 skip = the closing «सब कुछ के अस्तित्व» is sabbam atthi; Marathi citta 5-17-6-1-0, 5-21-2-1-0, 5-24-1-0, 5-24-2-1-0, dhamma 5-12-3-1-0, saṃyojana 5-17-2-1-0, nīvaraṇa 5-21-5-1-0). Footnotes redone (Hindi 73, Marathi 72).

## 2026-12-07 (end of Phase A)
- Alignment fixes (align_check showed new differences against the source; all back to the source's counts, 704 / 97 and
  hidden 13): āsava guarded in «धूळरहित, मळरहित» (vītamala); dhātu res apply in 5-122, 5-463, 5-467, 5-469 (rūpadhātu =
  the element of visible form, as the Hindi); dhamma custom in 5-605 / 5-706 «अव्याकृत घटना» -> «अव्याकृत धम्म».
- kamma: «कर्म» -> «कम्म» now also inside a word (पापकर्म etc.; 601 in all); कर्मान्त and कर्मकांड excluded.
- mahābhūta n pl: rework item ^5-698 «होणारे» -> «होणारी» (2).
- Footnote fix: f1 (रूप, ^5-17) had pi-1's रूपावचर note (the note word regex «रूप» matched रूपावचर first); list_mr.py now
  «रूप(?!ावचर)»: f1 = pi-1 f33 = pi-2 f2 «… भौतिक पदार्थ». Re-applied; 72 / 72.
- Read by hand around the gender changes: muditā «मुदिता उत्पन्न होते», paccaya «कोणताही प्रत्यय नसतो», mahābhūta
  «महाभूते … असतात», dhātu «दृश्य रूपाचा धातू आहे»: agree.
- Checks on out-pi1-fn/: chkcopy 72 / 72, …पे०… 4108; chapter ids 31 OK; align 704 / 97 (= source); align_hidden 13
  (= source); footnotes in order, 0 in headings, Pāli brackets 0, धर्म 0, कर्म 0; agrscan 148 / 25 (unchanged).
  samples.py -> samples-mr.txt (8).

## Phase B (2026-12-07, approved: plain-approval.md)
- Review leftovers fixed: sotāpanna emphatic «प्रवाहात प्रवेश केलेलीच» -> स्रोतापन्नच (3; 162); vedayita ^5-234 custom
  «जी … अनुभूती उत्पन्न होते, तीही» -> «जो … अनुभव उत्पन्न होतो, तोही» (2; vedayita 4); kathā titles (151)–(153) and
  their closing lines «ओळख आणि अनुभूती यांविषयी» -> «संज्ञा आणि अनुभव …» (6; saññāvedayita 49).
- Scan leftover2.py -> fixed: sammatta- / micchattaniyata «योग्य / चुकीच्या दिशेने निश्चित» -> «सम्यक्त्वात / मिथ्यात्वात
  निश्चित» (pi-1), -niyāma «… दिशेच्या / दिशेचा निश्चित मार्ग», «योग्यतेच्या निश्चित मार्ग» -> «सम्यक्त्वाच्या / मिथ्यात्वाच्या …»;
  sammā / micchā before «उपजीविके-» (oblique) and «योग्य / चुकीच्या शब्दांचा आधार» -> «सम्यक / मिथ्या वाणीचा आधार»;
  bhava «अस्तित्वातून अस्तित्वात जातो» -> «भवातून भवात» (1). sammā 211 (Pāli 210, read: two in one block).
- out-pi1/ rewritten (0 errors, …पे०… 4108); footnotes re-run: 72 (unchanged).
- ../plain-fix/phaseB/notes_apply.py mr -> out-pi1-final/: 92 पाठभेद / 101 लेखनभेद, one form, Aṭṭha. -> अट्ठकथा.
- «(?.)» in the ^5-871 note (hatthibhaṇḍā assabhaṇḍā) -> «(?)» (a typo; the Pāli has «(?)»), in out-pi1-final, the plain-out
  chapter, the book and track-mr-0/1.
- ../plain-fix/phaseB/write_in.py mr -> plain-out/AI_translation/marathi (32 files, book 9eea5bb8, termbase 3f69f4a4).
- track.py mr: IDs kept (JEAbOQsRoBXfED9d4cqrX, v8dZnha1SsRI40G50orIF, BNNto8BaVjtSsD1HMvSLD, WjnE60LMIzQETFlXoh9Hd); 919
  transclusions ALL OK.
- build_upload.py mr: 83 durchens (93 segments), 101 लेखनभेद dropped (88 brackets), 183 references inline. D50 lemma
  shortened to «वाजवीन»: a carried ↩️ sat inside «मी अमृताचा नगारा ↩️ वाजवीन» (linter warning, now gone).
- add_markers.py: 5523 / 5523 carried, per-segment = Pāli, 0 not carried, 6 inside reference brackets (as HEAD).
- plain-out/3-TRANSFORMATIONS/.../pi-5-marathi-plain.md (a9f80c6a); transclusions ALL OK; lint / parse offline OK (0 network),
  durchens 83 / 83, footnotes 72 / 72, 919 alignments.

### Per-chapter progress (Phase B)
- preamble: blocks 1 (^5-0–^5-0), readings 0, spelling 0, durchens 0, ↩️ 0: written, in the book and the track
- 1-puggalakatha: blocks 238 (^5-1–^5-238), readings 4, spelling 17, durchens 4, ↩️ 685: written, in the book and the track
- 2-parihanikatha: blocks 30 (^5-239–^5-268), readings 2, spelling 7, durchens 2, ↩️ 231: written, in the book and the track
- 3-brahmacariyakatha: blocks 10 (^5-269–^5-278), readings 4, spelling 8, durchens 4, ↩️ 172: written, in the book and the track
- 4-jahatikatha: blocks 3 (^5-279–^5-281), readings 1, spelling 1, durchens 1, ↩️ 56: written, in the book and the track
- 5-sabbamatthitikatha: blocks 15 (^5-282–^5-296), readings 11, spelling 5, durchens 11, ↩️ 282: written, in the book and the track
- 6-atitakkhandhadikatha: blocks 2 (^5-297–^5-298), readings 0, spelling 1, durchens 0, ↩️ 61: written, in the book and the track
- 7-ekaccam-atthitikatha: blocks 2 (^5-299–^5-300), readings 9, spelling 0, durchens 7, ↩️ 35: written, in the book and the track
- 8-satipatthanakatha: blocks 3 (^5-301–^5-303), readings 0, spelling 0, durchens 0, ↩️ 39: written, in the book and the track
- 9-hevatthikatha: blocks 3 (^5-304–^5-306), readings 1, spelling 0, durchens 1, ↩️ 34: written, in the book and the track
- 10-dutiyavaggo: blocks 47 (^5-307–^5-353), readings 13, spelling 10, durchens 10, ↩️ 636: written, in the book and the track
- 11-tatiyavaggo: blocks 33 (^5-354–^5-386), readings 5, spelling 3, durchens 4, ↩️ 365: written, in the book and the track
- 12-catutthavaggo: blocks 31 (^5-387–^5-417), readings 6, spelling 4, durchens 6, ↩️ 321: written, in the book and the track
- 13-pancamavaggo: blocks 27 (^5-418–^5-444), readings 1, spelling 2, durchens 1, ↩️ 133: written, in the book and the track
- 14-chatthavaggo: blocks 26 (^5-445–^5-470), readings 2, spelling 1, durchens 2, ↩️ 137: written, in the book and the track
- 15-sattamavaggo: blocks 32 (^5-471–^5-502), readings 2, spelling 8, durchens 2, ↩️ 210: written, in the book and the track
- 16-atthamavaggo: blocks 44 (^5-503–^5-546), readings 6, spelling 7, durchens 5, ↩️ 355: written, in the book and the track
- 17-navamavaggo: blocks 24 (^5-547–^5-570), readings 1, spelling 1, durchens 1, ↩️ 171: written, in the book and the track
- 18-dasamavaggo: blocks 34 (^5-571–^5-604), readings 2, spelling 0, durchens 1, ↩️ 175: written, in the book and the track
- 19-ekadasamavaggo: blocks 25 (^5-605–^5-629), readings 4, spelling 4, durchens 2, ↩️ 150: written, in the book and the track
- 20-dvadasamavaggo: blocks 24 (^5-630–^5-653), readings 1, spelling 2, durchens 1, ↩️ 103: written, in the book and the track
- 21-terasamavaggo: blocks 32 (^5-654–^5-685), readings 3, spelling 0, durchens 3, ↩️ 102: written, in the book and the track
- 22-cuddasamavaggo: blocks 25 (^5-686–^5-710), readings 1, spelling 6, durchens 1, ↩️ 144: written, in the book and the track
- 23-pannarasamavaggo: blocks 32 (^5-711–^5-742), readings 0, spelling 1, durchens 0, ↩️ 131: written, in the book and the track
- 24-solasamavaggo: blocks 33 (^5-743–^5-775), readings 0, spelling 1, durchens 0, ↩️ 140: written, in the book and the track
- 25-sattarasamavaggo: blocks 26 (^5-776–^5-801), readings 5, spelling 5, durchens 5, ↩️ 124: written, in the book and the track
- 26-attharasamavaggo: blocks 26 (^5-802–^5-827), readings 2, spelling 0, durchens 2, ↩️ 136: written, in the book and the track
- 27-ekunavisatimavaggo: blocks 29 (^5-828–^5-856), readings 1, spelling 0, durchens 1, ↩️ 117: written, in the book and the track
- 28-visatimavaggo: blocks 21 (^5-857–^5-877), readings 2, spelling 7, durchens 2, ↩️ 79: written, in the book and the track
- 29-ekavisatimavaggo: blocks 14 (^5-878–^5-891), readings 1, spelling 0, durchens 1, ↩️ 67: written, in the book and the track
- 30-bavisatimavaggo: blocks 16 (^5-892–^5-907), readings 1, spelling 0, durchens 1, ↩️ 83: written, in the book and the track
- 31-tevisatimavaggo: blocks 11 (^5-908–^5-918), readings 2, spelling 0, durchens 2, ↩️ 49: written, in the book and the track
