# Hindi pi-2 (Vibhaṅga): standard terms swapped in, reworked, footnoted and checked (steps 2–5), 2026-12-01

Done as `../hi-brief.md` asks, after the user's "Approve it" (2026-11-30) and "Yes, resume it". Nothing is committed,
uploaded or sent to an API; no other agent was started.

## Files

- **Changed (only these):** `AI_translation/hindi/pi-2-hindi-plain-rails_split_chapters/` (18 chapters + preamble);
  `AI_translation/hindi/pi-2-hindi-plain.md` (rebuilt with `merge_rails.py` and `hi/fm.yaml`: `audience_profile:`
  tipitaka-practitioner, `termbase_approved: 2026-11-30`, a `revised:` note; **`title:` unchanged**);
  `AI_translation/hindi/pi-2-pali-hindi-termbase-plain.md` = the approved std termbase, byte for byte.
- **Backup:** `../backup-hi-plain/` (chapters, book, plain termbase; `SHA256SUMS` 21/21 OK at the end). The build reads only
  the backup: `hi/finish.py --write`, then `hi/checks.sh` (from the repo root; it merges the book and runs every check).
- **Scripts in `hi/`** (copied and adapted from `../../pi-1-std-terms/`, which is untouched): `common.py`, `engine.py`
  (the practitioner engine), `swap_rules.py` (182 rules), `extra_res.py` (hand resolutions), `gswap.py` (noun swap with
  gender agreement, generalised from pi-1's `dhamma.py`), `expected.py`, `make_std.py`, `rework.py`, `loans.py`, `pe.py`,
  `finish.py`, `freeze_rl.py`, `verify_hi_fn.py`, `fnstrip.py`, `agrscan.py`, `dhscan2.py`, `leftover.py`, `checks.sh`, and the
  viewers `mm.py`, `hon.py`, `ctx.py`, `show.py`, `clauses.py`, `tb.py`, `tbp.py`, `survey.py`, `psurvey.py`. `../fn_convert.py` is the
  pi-1 converter, unchanged in logic.
- **Logs in `hi/`:** `swap-counts.tsv` (every rule and count), `mismatches.tsv` (1,643 rule × block rows, each with its
  resolution), `rework-log.tsv`, `loans-log.tsv`, `brackets-placed.tsv`, `footnotes-placed.tsv`, `pe-log.tsv`, `examples.txt`,
  `check-*.txt`. Work copies `stage2/` `stage3/` `stage4/` `chk-fn/` `chk-fn-nobr/` `merge-fn/`.
- **Approved files:** the six hashes in `../APPROVED.md` match at the start and at the end. `1-SOURCES/`, `4-SYSTEM/`,
  `3-TRANSFORMATIONS/`, all Marathi and `../../pi-1-std-terms/` are untouched (the untracked `AI_translation/marathi/pi-5-… 2.md`
  files in `git status` are not ours).

## Step 2: swap (Pāli-anchored, count-checked)

pi-2 has no practitioner version, so every rule goes straight from the pi-2 plain wording to the approved form. 177
families + 5 global rules, **31,824 + 417 changes**, every count frozen (`expected.py`; `make_std.py` stops on any
difference). Largest: siyā 2,292 (meaning fix 4), paccaya 1,529, khandha 1,345, vedanā 1,327, phassa 1,143, citta 1,128,
hetu 976, dhātu 948, āyatana 908, ārammaṇa 835, dhamma 803, saññā 787, saṅkhāra 780, indriya 773, viññāṇa 771, upādāna 585.
Order: the phrase-long names first (sense names D15b with mano, formless spheres, planes, kāma compounds), then the word
families, the dhamma senses, the global word-stock rules. The 43 families whose noun changes gender (term list) run
through `gswap.py`: per occurrence the adjectives and participles of its noun phrase and the predicate agree.

**Mismatches (1,643 rule × block rows), all resolved:**
- 838 ZERO (the plain has another wording there; checked by `leftover.py`), 371 FEWER (Hindi fewer than Pāli: pronoun,
  list member or compound rendered once; only for families whose plain word renders only that term), 33 MORE (मानसिक पक्ष,
  परिघटना, चेतना, अनुभूति render only their term; Hindi repeats a noun the Pāli leaves implied), 38 IMPLIED (मन after कुशल /
  अकुशल / अव्याकृत / विपाक / क्रिया = an implied citta, review #28);
- 327 skip: 238 Hindi-only blocks under the default (the Pāli block lacks the term) and 89 with a specific reason (मूल =
  mūla, «के कारण» = 'because of', कुशल मूल = kusalamūla, narrative शरीर …);
- 36 read by hand (`extra_res.py`): e.g. kāya at ^2-160 ok, ^2-362 / ^2-536 skip (narrative body), ^2-905 custom; citta
  ^2-467 / ^2-891 / ^2-936 custom (pītimana, ābhoga «मन लगाना» stay); the Teaching at ^2-724 / ^2-915; kāma ^2-943; paccaya
  ^2-809 skip (ṭhānāṭhāna «कारण और आधार»).
- Regex lessons found on the way: Pāli sandhi with a long vowel (dandh**ā**bhiññā, vigat**ā**bhijjhena, kāmarāg**ā**nusayo,
  kāy**ā**nupassī, puññ**ā**bhisaṅkhāro, ākiñc**aññ**āyatana / ākiñcāyatana) — all anchors now accept it.

## Step 3: rework (`rework.py`, 34 counted rules, 1,445 changes; `loans.py`; `finish.py`)

Read: the changed clauses with a gender-changed term, deduplicated (`clauses.py --gender`: 2,901 unique of 4,855), the most
frequent ~300 and a per-chapter sample next to the Pāli, plus the scans (`agrscan.py`, a distance scan, `dhscan2.py`,
`leftover.py`, `adherence_loose`). Every pattern found became a counted rule:
- **Agreement (14 rules):** «– यह “… X” कहा / कही जाता / जाती है» by the gender of X (116 + 111, plural 7 + 7); the aggregate
  definitions «जो संस्कार / विज्ञान / धम्म अतीत के, समाप्त हो चुके …» (25); «कौन-से संस्कार … और कौन-से» (4); relative clauses
  «विज्ञान, जो … से जुड़ा है» (43), «… धातु उत्पन्न होती है, जो … वाली» (26), «…विज्ञान उत्पन्न होता है, जो / जिसमें कुछ … वाला» (53);
  «धातु काम करती है» (10); «N चेतनाएँ», «N धातुएँ» (17 + 78); the dhātu pañhāpucchaka ^2-187 / ^2-188 and its repeats in
  ^2-1000…^2-1041 (871 forms, feminine predicates); ^2-771 «ले जाते हैं».
- **Merged terms split:** viññāṇa / cetanā (viññāṇa first, also kenaci), citta / mano / mānasa (mano-protect list, cetaso,
  implied citta), samādhi / ekaggatā / samāhita, phassa / phoṭṭhabba, hetu / mūla / paccaya (kusala-hetu vs kusala-mūla by
  block), vedanā / vedayita, khandha / पुंज, saṅkhāra / abhisaṅkhāra / padhānasaṅkhāra, kāma / 'work', the dhamma senses.
- **Sense names (D15b):** चक्षुविज्ञान …, चक्षुरिन्द्रिय …, «चक्षु का आयतन», «चक्षु की धातु», «चक्षु का स्पर्श», bare चक्षु … काय;
  narrative शरीर and the mental काया kept. Note: the approved termbase has «जीभ-इन्द्रिय» for *jīvhindriya*; the text uses the
  term list's जिह्वेन्द्रिय.
- **Formula families:** paṭiccasamuppāda (नामरूप, षडायतन, जरामरण, «… के प्रत्यय से», «दुःख के पुंज का समुदय होता है»); the
  truths (कामतृष्णा / भवतृष्णा / विभवतृष्णा, «दुःखनिरोधगामिनी प्रतिपदा», other X-nirodhagāminī «… के निरोध की ओर ले जाने वाली
  प्रतिपदा», «शोक परिदेव …» only in the compound, bare *paridevo* विलाप as the termbase); satipaṭṭhāna («चार स्मृतिप्रस्थान»,
  अनुपश्यना, सम्प्रजान, स्मृतिमान, अभिध्या और दौर्मनस्य); sammappadhāna (छन्द, सम्यक व्यायाम; *vāyamati* stays); iddhipāda («छन्द
  से प्राप्त समाधि और प्रधान-संस्कारों से युक्त ऋद्धिपाद»); bojjhaṅga (X-सम्बोध्यंग, धम्मविचय-सम्बोध्यंग, «सात / छह बोध्यंग»);
  maggaṅga («सम्यक …»); jhāna and paṭipadā («कष्टदायक प्रतिपदा और धीमी / शीघ्र अभिज्ञा», «चार प्रतिपदाएँ»); appamaññā
  («मैत्री-चेतोविमुक्ति», «… के साथ होने वाले चित्त से»); paṭisambhidā; the formless spheres by name; samāpatti / samāpanna.
- **Meaning fixes** (summary.md; with refs in `rework-log.tsv`): 1 viññāṇa (swap), 2 paṭicca (swap), 3 upādinnā «ग्रहण किया
  हुआ» ^2-173–^2-177 (10), 4 siyā «कुछ स्थितियों में» (2,292, swap), 11 मनुष्येतरों ^2-163 (1), «उपदेश से अनजान» (3), 12 «निरंतर
  आचरण न करना» (5), 13 पुंज (129, swap), 14 मुग्धता (4), 15 च्युति / «च्युत होकर» (swap + 2), 18 «विपाक उत्पन्न करने वाला» (swap),
  21 «दान देना नहीं है …» (wrong view, 9), 23 «कुशल और अकुशल धम्मों के विपाक» (9) and pāpakiriyā «बुरा करना» (1); also maññanā
  «अपने को कुछ मानना / मान बैठना» (17), cittassa anusandhānatā «चित्त का आलम्बन से जुड़े रहना» (3), sotadhātuvisuddhi, bhavanetti /
  bhavadiṭṭhi, D16 the heading ^2-0 and colophon ^2-1044 «विभङ्ग (विस्तृत विश्लेषण)», honorific सम्यक्सम्बुद्ध (3), «dha. sa.» in the
  variant brackets «धम्मसंगणी N» (5). The Marathi-only fixes (5–10, 16, 17, 19, 20, 22, 24–26) do not apply.
- **Brackets:** 730 first-use Pāli brackets (`brackets-placed.tsv`), content lines only, **line-level anchored** (the Pāli line
  itself must have the form: no (मग्ग) on *micchāpatho*, no (उपादा) on *upādāya rūpaṃ*).
- **Footnotes:** 162 markers `[^1]`…`[^162]` in reading order through the book, the definitions at each chapter's end; all
  18 kinds used: abyākata 17, yoga 16, parāmāsa 16, hetu 16, gantha 16, upādāya rūpa 15, sekkha 15, kāma 13, paṭipadā 12,
  kiriya 7, uddhacca 6, vibhava 3, anusaya 3, sīlabbatupādāna 2, paṭisambhidā 2, viññatti 1, sīlabbataparāmāsa 1, macchariya 1.
  pi-1 step-6 lessons built in: हेतु only in root-sense contexts (हेतु रूपी / वाला / हेतुओं वाले / नौ हेतु …; none in chapters 6
  and 17); the शीलव्रतोपादान «भी» text only after the शीलव्रतपरामर्श note (17), the alt text in chapter 6 (^2-233); काम only on
  bare *kāma* (कामों / काम, never कामावचर or a compound); each marker exactly one definition.
- **…pe… → …पे०… (`pe.py`):** 1,569 marked = every Pāli *…pe…*; in 31 blocks the Pāli also has bare «…» (cakkhu loke… sotaṃ
  loke…), so the Hindi «…» are matched to the Pāli ellipses in order (logged «by order»); ^2-1043 had one extra «…» (no ellipsis
  in the Pāli: «satta cetanā satta cittā») and gets a comma.
- **Loans (`loans.py`, 45 rules, 392 changes, `loans-log.tsv`):** the pi-1 set where pi-2 has it (ज़ोर→बल 56, पैदा→निष्पन्न /
  उत्पन्न 39, सलाह→उपदेश 22, याद→स्मरण 4, नमी, खून, गरमी, किनारा, शोर, चापलूसी, कंजूसी, मौज, जोश, महल, सफ़ेद, नमकीन, बेस्वाद, मुलायम,
  शहद, पहलू, पर्दा, «कम / बहुत सुने-सीखे»→अल्पश्रुत / बहुश्रुत) and the pi-2 words (हज़ार→सहस्र 15, दाग़→मल 7, क़द, साफ़, ख़तरा→संकट,
  इशारेबाज़ी→«संकेत करना», गुटबाज़ी→पक्षपात, दूर-दराज़→दूरस्थ, लायक़→योग्य), plus बराबर(ी)→समान(ता) 49, चीज़→वस्तु 51, शराब→सुरा 34,
  हाज़िरजवाबी→प्रतिभान 11, दवा→औषधि, सामान→सामग्री, जल्दी→शीघ्र, तेज़ हवाएँ→प्रचंड, हिस्से→भाग, खुशामद→चाटुकारिता. Most are anchored to
  their Pāli word; 7 generic nouns (चीज़, बराबर, सामान, लायक़, ख़तरा, खुशामद, साफ़-साफ़, पर्दा) have no single Pāli word and are
  anchored to the block only (said in each rule). **Left:** तरह, यानी, बल्कि (function words), कमी in «स्मृति की कमी» (keeps
  *muṭṭhassacca* apart from *asati*), दिलाना (native). No nuqta loan is left in the text except in the variant brackets.
- **Honorifics:** भगवान, तथागत, भिक्षु throughout; सम्यक्सम्बुद्ध. **Dashes:** unchanged (2,366, every line equal to the Pāli).

## Step 4: footnotes, technical

`verify_hi_fn.py`, `fnstrip.py` (fold «…पे०…» back to «…» and drop markers / definitions, `--nobr` also brackets) are copies;
the originals are unchanged. `../fn_convert.py` on the rebuilt book → `../fn-out/hi/`: **VALID**, 162 footnotes, 18 kinds,
labels 1–162 in reading order, content 965,019 code points in 1,113 segments, positions 669…888,161; clean text and
`footnotes-map.tsv` written. Not uploaded, no API.

## Step 5: checks (`check-*.txt`)

- `merge_rails.py`: 1,543 segments, 2,366 dashes; **FAIL** on the book only because the definition lines count into the next
  segment (as pi-1); the footnote-aware copy: **OK**, 1,543 segments.
- `verify_hi_fn.py`: 18/19 chapters OK; `3-dhatuvibhango` and the book body (1,543 segments) report one error, ^2-187
  «brackets 0 vs 1»: the plain's own «[पाठ में: anidassanaappaṭighā]» note, the same error on the backup (pre-existing).
- `check_chapter_ids.py`: all chapters OK (trailing lines = the definitions); on the footnote-aware copies 19/19 OK.
- `align_check --all`: 234 repeated sentences, 25 differ, **0 without the first-use brackets and footnote markers**.
  `align_hidden`: 4 unmatched, the same 4 as the plain backup (^2-704 group, «Avasesā dhammā cetanāya sampayuttā»).
- `adherence_loose` vs the std termbase: 597 misses (plain vs plain termbase: 63). Classified: 154 the bare keys *jarā* /
  *maraṇa* inside जरामरण (D26; loose-check artifact); ~231 compound-member or stem keys whose std entry differs from the
  compound form the text has (*āvacara*, *paṭṭhāna*, *pāda*, *ceto*, *vicaya*, *sikkhā*, *vipariyāsa* in «उलटी पकड़» …);
  32 *vipākadhammadhamma* (the termbase repeats the noun धम्म; the text has it once, as pi-1); ~45 loans the text replaced
  while the approved termbase keeps them (शराब, दवा, पैदा, हज़ार, दाग़, इशारेबाज़ी, दूर-दराज़, बराबरी: a termbase update needs
  re-approval); the rest (~130) are inflected forms and the plain's own misses (63).
- Scans: no धर्म, कर्म (except कर्मान्त), ग़लत, परिघटना, नुक़्ता, इंद्रिय in the chapters; no चेतना for *viññāṇa* except
  *cetanā*; no आँख / कान / नाक / जीभ in a sense-faculty use (8 / 13 / 6 / 0 left are narrative or idiom: body parts, «कान न देना», never a
  sense-faculty term); `agrscan`: 0 wrong genitives; the 1,527 "after" hits were sampled and are the subject's own agreement
  (स्कन्ध, ध्यान, विज्ञान …), the real ones found became rework rules; `dhscan2`: no feminine form left after a direct-case
  धम्म; markers and definitions paired, in order.

## Before / after (12 chapters; more in `examples.txt`)

- **1-khandhavibhango ^2-27** (line 1)
  - Pāli: Tattha katamaṃ viññāṇaṃ atītaṃ? Yaṃ viññāṇaṃ atītaṃ niruddhaṃ vigataṃ vipariṇataṃ atthaṅgataṃ abbhatthaṅgataṃ uppajjitvā vigataṃ atītaṃ atītaṃsena saṅgahitaṃ, cakkhuviññāṇaṃ sotaviññāṇaṃ ghānaviññāṇaṃ jivhāviññāṇaṃ kāyaviññāṇaṃ ma…
  - before: यहाँ अतीत की चेतना क्या है? जो चेतना अतीत की, समाप्त हो चुकी, जा चुकी, बदल चुकी, अस्त हो चुकी, पूरी तरह अस्त हो चुकी, उत्पन्न होकर जा चुकी, अतीत की है और अतीत के अंतर्गत वर्गीकृत है, यानी आँख की चेतना, कान की चेतना, नाक की चेतना, …
  - after: यहाँ अतीत का विज्ञान क्या है? जो विज्ञान अतीत का, समाप्त हो चुका, जा चुका, परिवर्तित हो चुका, अस्त हो चुका, पूरी तरह अस्त हो चुका, उत्पन्न होकर जा चुका, अतीत का है और अतीत के अंतर्गत वर्गीकृत है, यानी चक्षुविज्ञान, श्रोत्रविज्ञान,…
- **2-ayatanavibhango ^2-154** (line 1)
  - Pāli: Dvādasāyatanāni – cakkhāyatanaṃ, rūpāyatanaṃ, sotāyatanaṃ, saddāyatanaṃ, ghānāyatanaṃ, gandhāyatanaṃ, jivhāyatanaṃ, rasāyatanaṃ, kāyāyatanaṃ, phoṭṭhabbāyatanaṃ, manāyatanaṃ, dhammāyatanaṃ.…
  - before: बारह इंद्रिय-क्षेत्र – आँख का इंद्रिय-क्षेत्र, दृश्य रूप का इंद्रिय-क्षेत्र, कान का इंद्रिय-क्षेत्र, ध्वनि का इंद्रिय-क्षेत्र, नाक का इंद्रिय-क्षेत्र, गंध का इंद्रिय-क्षेत्र, जीभ का इंद्रिय-क्षेत्र, स्वाद का इंद्रिय-क्षेत्र, शरीर …
  - after: बारह आयतन – चक्षु (चक्खु) का आयतन, दृश्य रूप का आयतन, श्रोत्र (सोत) का आयतन, ध्वनि का आयतन, घ्राण (घान) का आयतन, गंध का आयतन, जिह्वा (जिव्हा) का आयतन, स्वाद का आयतन, काय का आयतन, स्प्रष्टव्य (फोट्ठब्ब) का आयतन, मन का आयतन, धम्मों …
- **3-dhatuvibhango ^2-187** (line 1)
  - Pāli: Soḷasa dhātuyo abyākatā. Dve dhātuyo siyā kusalā, siyā akusalā, siyā abyākatā. Dasa dhātuyo na vattabbā – "sukhāya vedanāya sampayuttā"tipi, "dukkhāya vedanāya sampayuttā"tipi, "adukkhamasukhāya vedanāya sampayuttā"tipi. Pañca dhā…
  - before: सोलह तत्व नैतिक रूप से अनिर्धारित हैं। दो तत्व कभी हितकर होते हैं, कभी हानिकर होते हैं, कभी नैतिक रूप से अनिर्धारित होते हैं। दस तत्वों को नहीं कहा जा सकता – न “सुखद अनुभूति से जुड़े”, न “दुःखद अनुभूति से जुड़े”, न “न दुःखद, न सुख…
  - after: सोलह धातुएँ अव्याकृत हैं। दो धातुएँ कुछ स्थितियों में कुशल होती हैं, कुछ स्थितियों में अकुशल होती हैं, कुछ स्थितियों में अव्याकृत होती हैं। दस धातुओं को नहीं कहा जा सकता – न “सुखद वेदना से जुड़ी”, न “दुःखद वेदना से जुड़ी”, न “न दु…
- **4-saccavibhango ^2-206** (line 1)
  - Pāli: Cattāri saccāni – dukkhaṃ, dukkhasamudayo, dukkhanirodho, dukkhanirodhagāminī paṭipadā.…
  - before: चार सत्य – दुःख, दुःख की उत्पत्ति, दुःख का अंत, दुःख के अंत की ओर ले जाने वाला प्रगति का ढंग।…
  - after: चार सत्य – दुःख, दुःख का समुदय, दुःख का निरोध, दुःखनिरोधगामिनी प्रतिपदा।…
- **5-indriyavibhango ^2-220** (line 1)
  - Pāli: Tattha katamaṃ cakkhundriyaṃ? Yaṃ cakkhu catunnaṃ mahābhūtānaṃ upādāya pasādo…pe… suñño gāmopeso – idaṃ vuccati "cakkhundriyaṃ".…
  - before: यहाँ आँख की क्षमता क्या है? जो आँख चार महाभूतों से व्युत्पन्न संवेदनशीलता है… यह सूना गाँव भी है – यह “आँख की क्षमता” कही जाती है।…
  - after: यहाँ चक्षुरिन्द्रिय क्या है? जो चक्षु (चक्खु) चार महाभूतों से उपादाय[^35] संवेदनशीलता है…पे०… यह सूना गाँव भी है – यह “चक्षुरिन्द्रिय” कही जाती है।…
- **6-paticcasamuppadavibhango ^2-225** (line 1)
  - Pāli: Avijjāpaccayā saṅkhārā, saṅkhārapaccayā viññāṇaṃ, viññāṇapaccayā nāmarūpaṃ, nāmarūpapaccayā saḷāyatanaṃ, saḷāyatanapaccayā phasso, phassapaccayā vedanā, vedanāpaccayā taṇhā, taṇhāpaccayā upādānaṃ, upādānapaccayā bhavo, bhavapaccay…
  - before: अज्ञान के कारण मानसिक रचनाएँ, मानसिक रचनाओं के कारण चेतना, चेतना के कारण मानसिक पक्ष और भौतिक रूप, मानसिक पक्ष और भौतिक रूप के कारण छह इंद्रिय-क्षेत्र, छह इंद्रिय-क्षेत्रों के कारण संपर्क, संपर्क के कारण अनुभूति, अनुभूति के कारण त…
  - after: अविद्या (अविज्जा) के प्रत्यय (पच्चय) से संस्कार (सङ्खार), संस्कारों के प्रत्यय से विज्ञान (विञ्ञाण), विज्ञान के प्रत्यय से नामरूप, नामरूप के प्रत्यय से षडायतन (सळायतन), षडायतन के प्रत्यय से स्पर्श (फस्स), स्पर्श के प्रत्यय से वेदन…
- **7-satipatthanavibhango ^2-355** (line 1)
  - Pāli: Cattāro satipaṭṭhānā – idha bhikkhu ajjhattaṃ kāye kāyānupassī viharati bahiddhā kāye kāyānupassī viharati ajjhattabahiddhā kāye kāyānupassī viharati ātāpī sampajāno satimā vineyya loke abhijjhādomanassaṃ, ajjhattaṃ vedanāsu vedan…
  - before: सजगता के चार आधार – यहाँ भिक्षु उद्यमी, स्पष्ट समझ रखते हुए और सजग होकर, लोक में लालच और उदासी को दूर करके, स्वयं से संबंधित शरीर में शरीर का अवलोकन करते हुए रहता है, दूसरों से संबंधित शरीर में शरीर का अवलोकन करते हुए रहता है और स…
  - after: चार स्मृतिप्रस्थान (सतिपट्ठान) – यहाँ भिक्षु उद्यमी, सम्प्रजान और स्मृतिमान होकर, लोक में अभिध्या (अभिज्झा) और दौर्मनस्य (दोमनस्स) को दूर करके, स्वयं से संबंधित शरीर में शरीर की अनुपश्यना (अनुपस्सना) करते हुए रहता है, दूसरों से सं…
- **9-iddhipadavibhango ^2-431** (line 1)
  - Pāli: Cattāro iddhipādā – idha bhikkhu chandasamādhipadhānasaṅkhārasamannāgataṃ iddhipādaṃ bhāveti, vīriyasamādhipadhānasaṅkhārasamannāgataṃ iddhipādaṃ bhāveti, cittasamādhipadhānasaṅkhārasamannāgataṃ iddhipādaṃ bhāveti, vīmaṃsāsamādhip…
  - before: सिद्धि के चार आधार – यहाँ भिक्षु चाह से प्राप्त एकाग्रता और प्रयत्न की रचनाओं से युक्त सिद्धि के आधार का अभ्यास करता है, उत्साह से प्राप्त एकाग्रता और प्रयत्न की रचनाओं से युक्त सिद्धि के आधार का अभ्यास करता है, मन से प्राप्त एकाग…
  - after: चार ऋद्धिपाद (इद्धिपाद) – यहाँ भिक्षु छन्द से प्राप्त समाधि और प्रधान-संस्कारों से युक्त ऋद्धिपाद का अभ्यास करता है, वीर्य (वीरिय) से प्राप्त समाधि और प्रधान-संस्कारों से युक्त ऋद्धिपाद का अभ्यास करता है, चित्त से प्राप्त समाधि और…
- **10-bojjhangavibhango ^2-467** (line 1)
  - Pāli: Tattha katamo satisambojjhaṅgo? Idha bhikkhu satimā hoti paramena satinepakkena samannāgato, cirakatampi cirabhāsitampi saritā hoti anussaritā – ayaṃ vuccati "satisambojjhaṅgo".…
  - before: यहाँ सजगता नामक जागृति का अंग क्या है? यहाँ भिक्षु सजग होता है, उच्चतम सजगता और सावधानी से युक्त होता है, बहुत पहले किए गए और बहुत पहले कहे गए को भी याद करने वाला और बार-बार याद करने वाला होता है – यह “सजगता नामक जागृति का अंग” कह…
  - after: यहाँ स्मृति-सम्बोध्यंग क्या है? यहाँ भिक्षु स्मृतिमान होता है, उच्चतम स्मृति (सति) और सावधानी से युक्त होता है, बहुत पहले किए गए और बहुत पहले कहे गए को भी याद करने वाला और बार-बार याद करने वाला होता है – यह “स्मृति-सम्बोध्यंग” कहा…
- **13-appamannavibhango ^2-643** (line 1)
  - Pāli: Kathañca bhikkhu mettāsahagatena cetasā ekaṃ disaṃ pharitvā viharati? Seyyathāpi nāma ekaṃ puggalaṃ piyaṃ manāpaṃ disvā mettāyeyya, evameva sabbe satte mettāya pharati.…
  - before: भिक्षु मैत्री के साथ होने वाले मन से एक दिशा को व्याप्त करके कैसे रहता है? जैसे कोई किसी प्रिय, मनभावन व्यक्ति को देखकर उसके प्रति मैत्री रखे, उसी तरह वह सभी प्राणियों को मैत्री से व्याप्त करता है।…
  - after: भिक्षु मैत्री के साथ होने वाले चित्त से एक दिशा को व्याप्त करके कैसे रहता है? जैसे कोई किसी प्रिय, मनभावन व्यक्ति को देखकर उसके प्रति मैत्री रखे, उसी तरह वह सभी प्राणियों को मैत्री से व्याप्त करता है।…
- **16-nanavibhango ^2-801** (line 1)
  - Pāli: (9) Tattha katamā catasso paṭipadā? Dukkhapaṭipadā dandhābhiññā paññā, dukkhapaṭipadā khippābhiññā paññā, sukhapaṭipadā dandhābhiññā paññā, sukhapaṭipadā khippābhiññā paññā.…
  - before: (9) यहाँ प्रगति के चार ढंग कौन-से हैं? दुःखद प्रगति और धीमे उच्च ज्ञान वाली प्रज्ञा, दुःखद प्रगति और तेज़ उच्च ज्ञान वाली प्रज्ञा, सुखद प्रगति और धीमे उच्च ज्ञान वाली प्रज्ञा, सुखद प्रगति और तेज़ उच्च ज्ञान वाली प्रज्ञा।…
  - after: (9) यहाँ चार प्रतिपदाएँ कौन-सी हैं? कष्टदायक प्रतिपदा और धीमी अभिज्ञा वाली प्रज्ञा, कष्टदायक प्रतिपदा और शीघ्र अभिज्ञा वाली प्रज्ञा, सुखद प्रतिपदा और धीमी अभिज्ञा वाली प्रज्ञा, सुखद प्रतिपदा और शीघ्र अभिज्ञा वाली प्रज्ञा।…
- **17-khuddakavatthuvibhango ^2-915** (line 1)
  - Pāli: Tattha katamāni tīṇi saṃyojanāni? Sakkāyadiṭṭhi, vicikicchā, sīlabbataparāmāso.…
  - before: यहाँ तीन बंधन कौन-से हैं? स्थायी आत्मा की ग़लत दृष्टि, संशय, सदाचार और व्रतों के बारे में ग़लत धारणा।…
  - after: यहाँ तीन संयोजन कौन-से हैं? सत्कायदृष्टि (सक्कायदिट्ठि), विचिकित्सा (विचिकिच्छा), शीलव्रतपरामर्श (सीलब्बतपरामास)[^158]।…

## Unresolved, for the user

1. **merge_rails FAIL** from the definition lines (as pi-1): accepted, the footnote-aware copy passes.
2. **Approved termbase lags** (needs re-approval if wanted): the loans now replaced in the text (शराब→सुरा, दवा, पैदा, हज़ार,
   दाग़, इशारेबाज़ी, दूर-दराज़, बराबरी, हाज़िरजवाबी→प्रतिभान); «जीभ-इन्द्रिय» vs जिह्वेन्द्रिय; compound-member entries; *sammatta* «सही».
3. **D16:** the frontmatter `title:` is unchanged (library); the heading ^2-0 and the colophon now read «विभङ्ग (विस्तृत विश्लेषण)».
4. **For a reviewer:** the right view «दान व्यर्थ नहीं है» (^2-793, *atthi dinnaṃ*) kept, while the wrong view is now «… नहीं है»;
   *bodhipakkhiyā dhammā* «जागृति के पक्ष के धम्म» (no term-list entry; बोधिपक्षीय धम्म possible); *paṭicca* (absolutive)
   «… पर निर्भर होकर» kept as the termbase; «कुछ स्थितियों में» now 2,292 times; *asaññasatta* «असंज्ञसत्त्व» / «संज्ञा-रहित
   देवता» as the termbase has both; the open decisions in `../decisions.md` (D19, पटिसम्भिदा, मनोविज्ञान note).
5. **Reading coverage:** every rule and resolution was settled by reading, but of the 2,901 unique changed gender clauses I
   read the most frequent ~300, a per-chapter sample and every scan hit, not all 2,901 one by one; a step-6 reviewer should
   sample the rest (above all the pañhāpucchaka blocks and chapters 16–18).
6. **Not done (by the brief):** step 6 (fresh review), step 7 (track copy), upload.

## Step-6 corrections applied (2026-12-01, `fix6-brief.md`, the user: "Yes, apply all")

All 36 corrections of `review6-hi.md` and the recurrences that `review6/` and my scans found are now counted rules.
They are in `rework.py` (`FIX6`, kind `fix6`, and `BLOCK6` for the passage-wide passes) and `finish.py` (brackets and
footnotes), so the build still runs from `backup-hi-plain/`: `finish.py --write`, then `checks.sh`. `fm.yaml`'s `revised:`
note names this pass; the title is unchanged. Nothing is committed or uploaded, no API was called, and no other agent was
started. Counts and block ids are in `rework-log.tsv`.

### Majors

| # | correction | rule | count |
|---|---|---|---|
| 1 | *sampajānakārī* (^2-508, ^2-523, ^2-525): «सम्प्रजन्य के साथ आचरण करना» (D28) | FIX6 | 24 |
| 1 | the काम note now sits on the bare *kāma* «कामों[^97] से अलग होकर» (^2-508) | bracket anchor *sampajañ* only; the note follows the text change | 1 note moved |
| 1 | no (सम्पजञ्ञ) bracket on *sampajānakārī*; ch 12 has no bare *sampajañña*, so it has no such bracket | bracket anchor | – |
| 2 | Ñāṇavibhaṅga ekaka (^2-751 lines 0–11, ^2-761 … ^2-765): masculine throughout | BLOCK6 `masc_lines` | 114 forms |
| 3 | ch 15 pañhāpucchaka (^2-746, ^2-749, ^2-750): feminine predicates for प्रतिसम्भिदा | BLOCK6 `fem_sentences` + 1 rule for ^2-750 | 176 forms (ch 15 and 18 together) + 1 |
| 4 | ch 18 pañhāpucchaka (^2-978, ^2-998 … ^2-1006, ^2-1031, ^2-1035, ^2-1037 … ^2-1044): feminine for धातु | BLOCK6 `fem_sentences` | (in the 176) |
| 4 | «कितनी धातुएँ» | FIX6 | 3 |
| 4 | ^2-1037 «सात चित्त न देखे हुए हैं», «… आलम्बन वाले हैं» | FIX6 | 2 |
| 4 | recurrences: «न समाए हुए धम्मों», «धम्मों की दो धातुएँ», «कही जाती हैं» (^2-998) | FIX6 | 3 + 2 |
| 4 | recurrences: «… जुड़ी होती है, … जुड़ी होती है», «लौकिक होती है, … लोकोत्तर होती है» (^2-1039, ^2-1044) | FIX6 | 2 |
| 4 | recurrences: the «गंध की धातु… स्प्रष्टव्य की धातु न देखी हुई, न सुनी हुई …» chain (^2-1037) | FIX6 | 1 |
| 3/4 | recurrences: «छोड़े जाने वाले हेतुओं» | FIX6 | 5 + 5 |
| 5 | ^2-732, ^2-733, ^2-741 «वेदना होती है, संज्ञा होती है …» restored as the backup had it | the relative-clause rules in `rework.py` now stop at the clause's first है / हैं (the wider reach caused the regression) | 0 «X होता है» left (24 verbs restored) |
| 5 | the same rule's recurrence: «… धातु उत्पन्न होती है, जो क्रिया है, …, जो उपेक्षा / सौमनस्य के साथ होने वाली है» (^2-330, ^2-331, ^2-743 …) | FIX6 | 8 |
| 6 | cittānupassanā ^2-365: «… चित्त को जानता है कि “(मेरा / उसका) चित्त …”» | FIX6 | 48 |
| 7 | «व्यर्थ» in both view lines: the wrong view keeps «दान देना व्यर्थ है, यज्ञ व्यर्थ है, आहुति व्यर्थ है» (^2-907, ^2-U9, ^2-U37, ^2-971); the right view (^2-793) keeps «दान व्यर्थ नहीं है …» | fix 21 withdrawn from `rework.py` | 4 + 1 lines as the backup had them |
| 8 | *chandaṃ adhipatiṃ karitvā* «… को अधिपति बनाकर» (^2-432, ^2-435, ^2-438, ^2-441, ^2-783), with no (पधान) bracket | FIX6 | 5 |
| 8 | the (पधान) bracket | it now goes to the first bare *padhāna* of a chapter; ch 9 has none, so it has no such bracket | – |

### Minors

Each row is one FIX6 rule unless the "rule" column says otherwise.

| correction | count |
|---|---|
| the thīna-style chains «यह अभिध्या / विचिकित्सा / प्रीति … चुकी … होती है» | 3 |
| the same, masculine plural: «ये पाँच नीवरण / यह सौमनस्य और यह दौर्मनस्य … चुके … होते हैं» | 2 |
| ^2-203 / ^2-204: each pair agrees with its own noun | 6 + 3 |
| «“… के प्रत्यय से संस्कार / विज्ञान / उपादान …, जिसका … / जो …” कहा जाता है» | 19 |
| ^2-226 «… से बनी होती है – यह “… अभिसंस्कार” कहा जाता है» | 1 |
| «जरामरण होती हैं» | 0 left: fixed by the narrowed rule, as at major 5 |
| «काम की धातु / अनुपश्यना कही जाती है», «“कामोपादान” कहा जाता है» | 3 |
| ^2-701 / ^2-702: उपेक्षा is f | 3 |
| ^2-154 «चक्षु / घ्राण … वाला» | 2 |
| «प्रज्ञा को दुर्बल करने वाले» | 3 |
| «छोड़े जाने वाले हेतुओं» | 5 |
| «अतीत की होती है» | 3 |
| «जानी जा सकने वाली हैं» | 4 |
| ch 16 regressions «जानी जा सकने वाली प्रज्ञा», «सारी प्रज्ञा», «अभिज्ञा उत्पन्न करने वाले» | 2 + 2 + 1 |
| «… ज्ञान / मिथ्या दृष्टि / विचिकित्सा से जुड़ा…पे०…» | 10 |
| «आस्रवों का विषय बनने वाले कुशल …» | 10 |
| «उत्पन्न न हुए कुशल धम्मों» | 9 |
| ^2-796 «इस जाने हुए, देखे हुए, प्राप्त किए हुए …» | 1 |
| «इस सच्चे धम्म», «बुरे प्रतिभान» | 2 |
| «प्रधान-संस्कार … कहे जाते हैं» | 8 |
| «सम्यक कर्मान्त» | 16 |
| the head word परिदेव (^2-195, ^2-238) | 4 |
| «मान का लगाव / काँटा / आवेश» | 3 |
| संज्ञा for the plain पहचान (^2-15, ^2-19, ^2-828) | 3 |
| «संज्ञा और अनुभव के निरोध», «उपेक्षा के साथ होने वाली संज्ञा» | 4 |
| «मेरा शरीर» (^2-953) | 7 |
| «टकराव वाले काय से» (^2-166) | 1 |
| «विपाक चित्त में» | 9 |
| *ārabbha* «को लेकर» in the vitakka lines (^2-885, ^2-886, ^2-889); the ñāṇa lines keep «आलम्बन बनाकर» | 3 |
| loans and plain words: लायक→योग्य, *maccu* मौत→मरण, «मुझे स्मृतिमान जानें», «सभी कामों से समृद्ध» | 5 |
| ^2-916 «[(यहाँ भवतृष्णा / विभवतृष्णा क्या है?)]» (inside the variant brackets) | 2 (`rework.py` RAW rule) |
| footnote `[^99]` on the first «योगों» of ^2-514 (anchor *yogakkhema*) | 1 (`finish.py`) |
| footnote `[^160]` on «कितने हेतु» (^2-978) | 1 (`finish.py`) |
| the brackets for *ārammaṇa*, *parāmāsa*, *anupassanā* and *sasaṅkhārika* | `finish.py`: they now anchor on *ārammaṇ*, *parāmās*, *anupassan* and *sasaṅkhārik* only; *sammā* skips «सम्यक रूप से» |

### Checks after the pass

- **Approved files:** the six approved hashes are unchanged.
- **Backup:** `backup-hi-plain/` checks 21/21.
- **Untouched:** `1-SOURCES/`, `4-SYSTEM/`, `3-TRANSFORMATIONS/`, all Marathi and `pi-1-std-terms/`.
- **`merge_rails.py`:** 1,543 segments. It reports FAIL only because of the footnote definition lines; the footnote-aware copy is OK.
- **`verify_hi_fn.py`:** 18/19 chapters OK. The one error is ^2-187, the plain's own «[पाठ में: …]» note, which the backup has too. The book body checks out (1,543 segments) apart from the same error.
- **`check_chapter_ids.py`:** 19/19 OK on the footnote-aware copies.
- **`align_check --all`:** 234 repeated sentences; 25 differ with the first-use brackets and markers, 0 without them. `align_hidden`: the same 4 unmatched sentences as the backup.
- **`adherence_loose`:** 601 misses, in the same categories as step 5.
- **Footnotes:** 162 markers, in reading order, each with exactly one definition.
- **Scans:** no धर्म, कर्म (outside कर्मान्त), ग़लत, परिघटना, इंद्रिय or nuqta outside the variant brackets.
- **`fn_convert`:** VALID, 162 footnotes.
- **`review6/` scripts:**
  - `adjpair` 0;
  - `agr` 1 («बिना कष्ट के समाधि»: के is the postposition);
  - `defn` 1 («होना कहा जाता», a verbal noun);
  - `gscan` 1 («व्यापाद से जुड़ी … संज्ञा»: it agrees with संज्ञा);
  - `subjF` 59, `mixed` 111 and `sent` 250: I read every distinct pattern. All are false positives: masculine forms of another subject (स्कन्ध, आयतन, चित्त, ध्यान in «प्रीति वाले होते हैं», «जरामरण होते हैं»), «कहा जा सकता», attributive «… वाले धम्मों / हेतुओं», or a feminine subject correctly feminine. The real ones they found are fixed above.

### Not applied

None. Every correction is applied. Only the proposals below, which need approved-file changes, are left to the user.

### Proposals for the approved files (not changed)

1. **Termbase entries that lag behind the text:**
   - the loans replaced in the text: शराब→सुरा, दवा→औषधि, पैदा→निष्पन्न / उत्पन्न, हज़ार→सहस्र, दाग़→मल, इशारेबाज़ी, दूर-दराज़, बराबरी, हाज़िरजवाबी→प्रतिभान, लायक, मौत;
   - «जीभ-इन्द्रिय» → जिह्वेन्द्रिय;
   - *sammatta* / *sammaggatā* still give «सही»;
   - *paridevo* «विलाप» → परिदेव for the defined head (D26);
   - *sampajānakārī* should not carry the सम्प्रजन्य bracket form (no change needed, only noted);
   - *Natthi* «नहीं» → «व्यर्थ» to match the decision on major #7, both books.
2. **`summary.md` fix 21:** withdraw it or reword it to «व्यर्थ», and keep pi-1 as it is.
3. **Still for a human:**
   - «जरामरण होते हैं» (78×) vs «होता है»;
   - काम 'work' (*vattati* «काम करती है», *kammaṃ kātabbaṃ*, *asakkaccakiriyatā*): consider कार्य;
   - *yogakkhemakāmā* at ^2-199 vs ^2-514;
   - *manosañcetanā* «मन से संचेतना» vs मनःसंचेतना;
   - *samādhikusala* at ^2-828;
   - the काम note on the *kāma* compounds;
   - «तत्वों के विश्लेषण» in the ^2-750 apparatus;
   - *bodhipakkhiyā* «जागृति के पक्ष के धम्म».

## Step 7: track copy rebuilt (2026-12-01, the user: "Yes, rebuild it")

- Backup of the old track files: `backup-hi-track/` (with SHA256SUMS).
- `3-TRANSFORMATIONS/Translations/hi-Contemporary-Hindi-Abhidhamma/pi-2-hindi-plain.md`: the rebuilt book file
  `AI_translation/hindi/pi-2-hindi-plain.md`, with the four library IDs of the old track copy kept in its frontmatter
  (`text_id`, `edition_id`, `toc_id`, `aligned_to_edition_id`, unchanged), then `pi-3-4/add_transclusions.py`:
  1,113 transclusions inserted, all resolve, every root content block linked once, in order;
  `pi-3-4/verify_transclusions.py`: 1,113 checked, ALL OK. The body equals the book body apart from the links;
  162 footnote definitions.
- `…/pi-2-pali-hindi-termbase-plain.md`: the approved std termbase (identical to `pi-2-pali-hindi-termbase-std.md`).
- Nothing committed, nothing uploaded.

## Termbase brought in line (2026-12-01)

Done as `../termbase-fix-brief.md` asks, after the user's "now dont ask me anything, keep going, but dont commit". No
translation text was changed in this pass, no Marathi file outside `pi-2-std-terms/` was changed, and nothing was committed.

### How

- **New `SYNC` stage** in `../profile_rules.py`: exact edits of the finished entry line, applied after every other rule
  and to the carried senses too. `../build_std.py --write` regenerates both termbases.
- **Build source fixed:** `build_std.py` had read the plain Hindi termbase from `AI_translation/hindi/`. That copy has been
  the std termbase since 2026-11-30, so the build no longer ran. It now reads `backup-hi-plain/`. With that fix and before
  any change, it reproduced the six approved files byte for byte.
- **Previous approved files:** kept in `../backup-before-termbase-fix/`.

### Hindi (36 entries)

| change | entries |
|---|---|
| शराब→सुरा (*surā*, and the *surāmeraya…veramaṇī* phrase) | 2 |
| दवा→औषधि | 1 |
| पैदा→निष्पन्न / उत्पन्न (*nibbatti*, *abhinibbatti*, *abhinibbati*, *nibbatteti*) | 4 |
| हज़ार→सहस्र | 5 |
| दाग़→मल | 2 |
| इशारेबाज़ी→«संकेत करना» | 1 |
| दूर-दराज़→दूरस्थ | 1 |
| बराबरी→समानता | 2 |
| «काम के लायक़ नहीं»→«काम के योग्य नहीं» | 1 |
| *maccu* मौत→मरण | 1 |
| जीभ-इन्द्रिय→जिह्वेन्द्रिय (D15b) | 1 |
| सही→सम्यक (*sammattaṃ*, *sammaggatā*, *diṭṭhisampanno* (2)) | 4 |
| *paridevo* विलाप→परिदेव (D26) | 1 |
| *Natthi* «नहीं»→«व्यर्थ» (step-6 major #7) | 1 |
| ख़तरा→संकट | 1 |
| पर्दा→आच्छादन | 1 |
| «साफ़-साफ़ न बताना»→«स्पष्ट न बताना» | 1 |
| खुशामद→चाटुकारिता | 1 |
| «ऊँचा क़द»→«ऊँची देह» | 2 |
| सामान→सामग्री, «स्नान की सामग्री» | 2 |
| *adhipatiṃ* प्रधान→अधिपति (step-6 major #8) | 1 |

`hi/loans.py` had already replaced हाज़िरजवाबी→प्रतिभान in the termbase.

### Marathi (17 entries)

The same decisions, only where the Marathi entry had the same lag:

| change | entries |
|---|---|
| जीभ-इन्द्रिय→जिह्वेन्द्रिय | 1 |
| विलाप→परिदेव | 1 |
| *Natthi* नाही→व्यर्थ | 1 |
| योग्य→सम्यक (*sammaggatā*, *diṭṭhisampanno puggalo*) | 2 |
| दारू→सुरा | 2 |
| हजार→सहस्र | 5 |
| डाग→मल | 2 |
| «सूचक इशारे देणे»→«संकेत करणे» | 1 |
| बरोबरी→समानता | 2 |

For *Natthi* I chose व्यर्थ, a literary tatsama also current in Marathi, so the two books share one term. The Marathi
plain says «… अर्थ नाही». Nothing else in the Marathi termbase changed. *Pantesu* «बाबतीत» looks wrong, but it is not a
lag of this kind; it is listed for the Marathi pass.

### Hashes and checks

- **Unchanged:** `footnotes-hi.tsv`, `footnotes-mr.tsv`, `brackets.tsv`, `term-list.md` (`make_term_list.py` regenerates
  them identically), and `carried-*.tsv`.
- **`check_std.py`:** all checks as before (parse 0 errors, leftovers 0, collisions 0).
- **New hashes** (in `../APPROVED.md`, "Re-approved 2026-12-01"):
  - Hindi termbase: `2392da79…ceb94`;
  - Marathi termbase: `25eddb2b…ce860`.
- **Copies:** `AI_translation/hindi/pi-2-pali-hindi-termbase-plain.md` and
  `3-TRANSFORMATIONS/Translations/hi-Contemporary-Hindi-Abhidhamma/pi-2-pali-hindi-termbase-plain.md` are now the new
  Hindi std termbase, byte for byte (`2392da79…`).
- **`summary.md`:** fix 21 is marked withdrawn, with a note on this pass.
- **`adherence_loose` on the Hindi text:** 533 misses, down from 601. None of the changed entries misses any more, except
  *jīvhindriya* at ^2-159 (see below).

### Text fixes this pass could not make (no translation text in its scope)

1. ^2-159: «जिह्वा की इन्द्रिय» → «जिह्वेन्द्रिय». The Pāli spells it *jīvhindriya* (long ī), so the sense-name rule
   (*jivhindriy*) missed it.
2. ^2-513 and its parallel: «स्नान का सामग्री देकर» → «स्नान की सामग्री देकर». My loan rule सामान→सामग्री changed the
   noun's gender (2 places).

## Fix 6b (2026-12-01)

Two text fixes left by the termbase pass. Both are counted rules, so the build still runs from `backup-hi-plain/`.

1. **^2-159 *jīvhindriya* «जिह्वा की इन्द्रिय» → «जिह्वेन्द्रिय»:** in `swap_rules.py`, the jivhā sense-name anchors
   (viññāṇa, indriya, organ) now accept the long-ī spelling, `j[iī]vh`. *jīvh-* occurs once in the pi-2 Pāli, so no other
   place was missed. The counts were refrozen: jivhāindriya 15 (+1), jivhā organ 120 (−1), indriya 772 (−1).
2. **«स्नान का सामग्री» → «स्नान की सामग्री»:** the loan rule in `loans.py` now writes «की सामग्री» after «का» (2
   places, ^2-513 and its parallel). The other सामग्री places («औषधि व सामग्री मिलें», «सामग्री के ढेर का ताप», «बाहरी
   सामग्री को सजाना») were already correct.

**Rebuild:** `finish.py --write`; the book file rebuilt with `merge_rails.py` and `fm.yaml` (its `revised:` note names
fix 6b).

**Checks:** the same results as after step 6.
- `merge_rails.py`: 1,543 segments; the footnote-aware copy is OK.
- `verify_hi_fn.py`: 18/19 chapters; the one error is the pre-existing ^2-187 bracket.
- `check_chapter_ids.py`: the footnote-aware copies 19/19.
- `align_check`: 0 differ without the brackets.
- `align_hidden`: 4 unmatched, the backup's own.
- `fn_convert`: VALID, 162 footnotes.
- `adherence_loose`: 533 misses, none on *jīvhindriya*, *sināna* or *parikkhāra*.

**Track copy:** `3-TRANSFORMATIONS/Translations/hi-Contemporary-Hindi-Abhidhamma/pi-2-hindi-plain.md` was rebuilt as at
step 7: the book file, plus the four library IDs kept from the old track copy, then `pi-3-4/add_transclusions.py` and
`verify_transclusions.py`, 1,113 ALL OK.
- Against the previous track copy, only three lines changed: the `revised:` note, ^2-159 and the line with «स्नान की
  सामग्री».

Nothing is committed or uploaded, and no Marathi or approved file was changed.
