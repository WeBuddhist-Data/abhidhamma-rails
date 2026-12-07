# pi-5 plain-fix notes (Hindi)

- 2026-12-07 start. Template: pi-4 plain-fix-mr (built directly, no std chain). Copied engine.py, gswap.py, pe.py, py;
  common.py adapted (pi-5 paths, LG, PI5_DEV fast copy checked against SHA256SUMS; mask uses one private-use char per item).
- The chapters in AI_translation are iCloud-dataless: backup (cp) slow; the dev copy in the scratchpad was made from git HEAD
  (git show), hashes in dev/hi.sha; common.py checks the dev copy against backup SHA256SUMS (or HEAD hashes until it exists).
- Tools: tb.py (termbase look-up pi-1…pi-5), tbcmp.py → tbcmp-hi.tsv / ../plain-fix-mr/tbcmp-mr.tsv, vocab.py, lk.py
  (Pāli → target windows, any book), stats.py (per-block counts), left.py (leftovers in a draft).
- pe.py: all inline notes are apparatus; dry run: …पे०… 4106, one block off: ^5-904 (Hindi 3 «…», Pāli 2 …pe…).
- rules_hi.py v1: 66 families (persons, phrase terms, word families; gswap for gender changes; FRAME protects
  «सच्ची और परम» from gswap's «और» boundary). Read and resolved: citta (mano stays; attention list «मन का मुड़ना …»
  stays; 5-371 / 5-477 custom; 5-390 / 5-744 / 5-746 apply), ārammaṇa (not «के विषय में», not «विषय बनाकर» = ārabbha),
  bhava (not «व्यक्तिगत अस्तित्व» = attabhāva, not «अस्तित्व में» = atthi), dhamma 5-351 / 5-352 apply. 0 family errors.

## 2026-12-07 (later): Phase A step 1 done for Hindi (out-pi1/, 0 errors)
- Families added after the leftover pass: dhātu (m2f; rūpadhātu as the element of visible form applied by hand in 5-122,
  5-463, 5-467, 5-469), kāmadhātu (pi-2 «इन्द्रिय-सुखों का लोक»), the fine-material / immaterial sphere (pi-2 / pi-3
  «सूक्ष्म भौतिक लोक» / «अभौतिक लोक», also -āvacara: a decision, pi-1 writes रूपावचर / अरूपावचर), the four arūpa āyatanas
  (pi-1 / pi-2), saṃyojana, gantha, nīvaraṇa (also nīvuta), vedayita (saññāvedayitanirodha / nirodhasamāpatti «संज्ञा
  और अनुभव की समाप्ति», pi-2; bare vedayitaṃ अनुभव, pi-1), dhamma as mind-object, diṭṭhi (bare «ग़लत दृष्टि» -> दृष्टि,
  pi-1; after micchā), abhisaṅkhāra and kāya/vacī/citta-saṅkhāra (pi-2), cetanā incl. sañcetanā (pi-1 «मानसिक चेतना
  रूपी आहार»; the verb «इरादा करना» stays), Pāli anchors widened (sati, pīti, bhavataṇhā, abyākata ā-, yoganiya, arūpesu,
  rūparāga, satipaṭṭhāna «सजगता का आधार», nirodhaṃ samāpanna). Heading blocks resolved to follow their chapter body.
- gswap.py (pi-5 copy): one addition, a «… वाला / वाले / वाली» possessor before a genitive stops the PRE swap
  («इरादा करने वाले के इरादे» -> «… वाले की चेतना», not «वाली की»).
- rework_hi.py: इंद्रिय -> इन्द्रिय (406, pi-1 spelling); ^5-904 «…» (the Pāli has 2 …pe…); agreement chains after the
  gender changes (viññāṇa 47, saṅkhāra 1, dhamma relative clauses 27, 5-349 9, 5-391 1) and 11 explicit agreement items.
- Counts frozen (EXP in rules_hi.py, 80 families; pe.py EXPECTED 4108 = Pāli). Scans: check-agrscan.txt (344 hits,
  read: list predicates agreeing with a nearer noun, «वाला» heads etc.; no further error found by reading the patterns),
  check-agrsent.txt (233, read the same way), check-leftover.txt.
- Per chapter (perchap.py): every chapter re-run; blocks changed per chapter, e.g. 1-puggalakatha 218 / 269, 10-dutiyavaggo
  48 / 69, 31-tevisatimavaggo 10 / 21 (all 32 files done).
- uddhaṃsota (pi-4) added (15). Checking the Marathi footnote gaps against the termbases showed two pi-1 terms the Hindi
  plain still rendered loosely: alobha / adosa / amoha «लोभ का अभाव …» -> अलोभ / अद्वेष / अमोह (39) and muditā «दूसरों के सुख
  पर प्रसन्नता» -> मुदिता (4). Added; 86 families frozen; out-pi1/ rewritten, 0 errors, …पे०… 4108.
- Footnotes: fn/notes_src.py (pi-1, pi-2 notes from 3-TRANSFORMATIONS, pi-3, pi-4 from the inbox plain-out), fn/list.py,
  fn/apply.py (copied from pi-4, adapted) -> footnote-list-hi.md, rows-hi.tsv, out-pi1-fn/: 73 notes, 1 NEW (नामकरण,
  rewording pi-4 f1), 1 pi-3 (जुड़ा), 5 pi-4; 27 table terms not in the text (not placed).
- 2026-12-07: famcmp.py -> famcmp-{hi,mr}.tsv; tbdraft.py -> tb-draft, termdiff; titles_check.py -> titles-check (heading res added: Hindi citta 5-24-1-0, 5-24-2-1-0; bhava 5-296 skip = the closing «सब कुछ के अस्तित्व» is sabbam atthi; Marathi citta 5-17-6-1-0, 5-21-2-1-0, 5-24-1-0, 5-24-2-1-0, dhamma 5-12-3-1-0, saṃyojana 5-17-2-1-0, nīvaraṇa 5-21-5-1-0). Footnotes redone (Hindi 73, Marathi 72).

## 2026-12-07 (end of Phase A)
- Alignment fixes (align_check showed new differences against the source; all back to the source's counts): āsava no longer
  turns the stock «धूल-रहित, मैल-रहित धम्म की आँख» (virajaṃ vītamalaṃ) into आस्रव (lookbehind in the मैल-रहित sub).
- Meaning check of the debate frames (puggalo upalabbhati saccikaṭṭhaparamatthena, ājānāhi niggahaṃ, hañci … tena vata re
  vattabbe, anuloma / paṭikamma / niggaha / upanayana / niggamana, sakavādī / paravādī, na hevaṃ vattabbe, āmantā): read once
  each against the Pāli in ^5-1 … ^5-10; renderings correct in both languages; no meaning fix needed.
- Notes split: notes_list.py -> ../notes-split.tsv, ../notes-hi.md, ../notes-mr.md (193 variant segments in 111 blocks, the
  brief's 137 = lines; proposed 92 पाठभेद / 101 वर्तनी-भेद, the same in both; 8 Hindi relabels; 3 doubtful).
- Checks on out-pi1-fn/ (checks.sh, align_check_hi.py, scan_misc.py, agrscan / agrsent): chkcopy 73 / 73, …पे०… 4108;
  chapter ids 31 OK; align 42 / 5 (danda split 706 / 15 = source); align_hidden 0; footnotes in order, 0 in headings,
  Pāli brackets 0, धर्म 0, कर्म 0; agrscan 354 / 248, agrsent 250 / 152 (the hits on the changed terms read: 1 pattern,
  false positive «… धम्म की आँख उत्पन्न होती है», 5-278 / 5-346). samples.py -> samples-hi.txt (8).

## Phase B (2026-12-07, approved: plain-approval.md)
- Review leftovers fixed (Pāli-anchored, counts frozen): sakadāgāmī / anāgāmī lookahead also before «…» (^5-663, ^5-810,
  ^5-811: 316 / 356, +3 / +1).
- Scan leftover2.py (relaxed family patterns where the family's own does not match, Pāli term in the block) -> fixed:
  pañca viññāṇā «पाँचों इंद्रिय-चेतनाएँ» -> «पाँच प्रकार के विज्ञान» (27; chain-pl item 9, agreement «करतीं» -> करते 3;
  इन्द्रिय spelling 406 -> 379, viññāṇa chain-sg stays 47); phoṭṭhabba «स्पर्श-योग्य वस्तु» -> स्प्रष्टव्य (8); phassa
  «संपर्क-युक्त / रहित / सहित / संबंधी / अंतराल» -> स्पर्श-… (18); vokārabhava «… वाले अस्तित्व में» -> भव (4) and «एक भव से
  दूसरे अस्तित्व में» -> भव (1); sammatta- / micchattaniyata «सही / ग़लत की ओर नियत» -> «सम्यक्त्व / मिथ्यात्व में निश्चित»
  (pi-1) and -niyāma «सही / ग़लत निश्चित मार्ग», «सही होने के निश्चित मार्ग» -> «सम्यक्त्व / मिथ्यात्व का (के) निश्चित मार्ग»;
  micchākammanta «ग़लत कम्म» -> «मिथ्या कम्म» (as «सम्यक कम्म»); ārammaṇa «उत्पन्न हो चुके विषय वाली» and the kathā (86)
  title / closing «रूप के विषय वाला होने» -> आलम्बन. Left (listed in the report): see plain-report Phase B.
- out-pi1/ rewritten (0 errors, …पे०… 4108); footnotes re-run: 73, 1 NEW (unchanged).
- phaseB/notes_apply.py hi -> out-pi1-final/: 92 पाठभेद / 101 वर्तनी-भेद, one form, commentary names अट्ठकथा / टीका.
- phaseB/write_in.py hi -> plain-out/AI_translation/hindi (32 chapter files, book 5e61d977, termbase in both places 68a03857;
  merge 1400 segments, dashes 1801 = HEAD; the only FAIL is "trailing lines after last ID" = the footnote definitions).
- phaseB/track.py hi -> track-hi-0/1.md: IDs kept (text_id Po2JgAdicUq6k36OZ72cK, edition_id SoIclmuy8133DsmDPNIO1, toc_id
  A28BHr1OaT6eJmRSCkTeA, aligned_to_edition_id WjnE60LMIzQETFlXoh9Hd); 919 transclusions ALL OK.
- phaseB/build_upload.py hi -> track-hi-2.md: 83 durchens (93 reading segments; the 92 approved + ^5-868 karonti, whose
  edition group holds a «;» so the split table missed it; it was पाठभेद in both drafts already), 101 spelling segments
  dropped (88 spelling-only brackets), 183 reference notes left inline.
- phaseB/add_markers.py (pi-4's, without the Pāli assertion) HEAD -> track-hi-3.md: 5523 / 5523 markers carried (Pāli 5523;
  per-segment count = Pāli in every segment; 0 not carried; 6 inside reference brackets, as in HEAD) -> markers-hi.md.
- track-hi-3.md -> plain-out/3-TRANSFORMATIONS/.../pi-5-hindi-plain.md (85a6c9bb); verify_transclusions on it: ALL OK.
- run_lint.py lint / parse (offline, 0 network attempts): OK; durchens 83 / 83, footnotes 73 / 73; 919 alignments.
  Warnings: definitions not grouped d…f (as pi-4), alt_titles missing.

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
