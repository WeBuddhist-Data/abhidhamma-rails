# pi-4 Bengali termbase: review (approved and locked 2026-12-20)

Termbase: `AI_translation/bengali/pi-4-pali-bengali-termbase-plain.md` (CRLF, ordered by frequency in pi-4). Sources of every rendering: `0-INBOX/temp/pipeline/pi-4-bn/termbase-sources.tsv`. Style rules: `0-INBOX/temp/pipeline/bengali-style.md`. Nothing is translated yet.

## LOCKED

Locked 2026-12-20 after the user's approval. sha256 of `AI_translation/bengali/pi-4-pali-bengali-termbase-plain.md`:

`d86b639a9d9b2cef503707287d1884ecad268175af3ff0b1e488ec2bb9ee6453`

## Approved 2026-12-20

The user approved this termbase on 2026-12-20 with these decisions:
1. Title heading «## পুদ্গলপ্রজ্ঞপ্তিপালি», a book name like বিভঙ্গপালি / ধাতুকথাপালি (new key Puggalapaññattipāḷi; Puggalapaññatti as the book name in the colophon পুদ্গলপ্রজ্ঞপ্তি). The running text and the chapter headings keep ব্যক্তি (puggalapaññatti ব্যক্তি-প্রজ্ঞপ্তি).
2. Honorific verb forms for the Buddha and for a paccekabuddha; plain forms for everyone else (rule in `bengali-style.md`).
3. Variant readings and citation brackets stay inline while translating (skill Rule 7): «[পাঠভেদ (Sī.): …]» / «[বানানভেদ (Syā.): …]», sigla and Pāli in Roman. They become notes at the notes step (rule in `bengali-style.md`).
4. ottappa ভয় kept (pi-1..3 word).
5. cetovimutti চিত্তবিমুক্তি.
6. sevitabbo সঙ্গ করা উচিত (keeping company with a person). Its family in pi-4, all about keeping company with persons, changed with it:
   - sevitabbo সেবন করা উচিত → সঙ্গ করা উচিত;
   - sevati, sevanti, sevato সেবন করে → সঙ্গ করে (4-88, 4-116, 4-150);
   - sevanā সেবন → সঙ্গ; nisevanā নিবিড় সেবন → নিবিড় সঙ্গ; saṃsevanā সংসেবন → ঘনিষ্ঠ সঙ্গ (the pāpamittatā list, 4-56).
   The same list in pi-1/pi-2 still has সেবন / নিবিড় সেবন / সংসেবন; aligning those books is a separate job. bhajanā ভজনা and paṭisevati ভোগ করে (indulging in sensual pleasures) are unchanged.
7. Chakka ছক্ক kept.
8. sattakkhattuparamo সপ্তকৃত্বপরম kept.

## Counts

| Source | Senses | Keys (by first sense) |
|---|---|---|
| PI123 | 949 | 917 |
| TPS | 269 | 265 |
| NEW | 1035 | 1012 |
| Total | 2253 | 2194 |

- Keys: every word of `AI_translation/pali/pi-4-keywords-by-reference-pali-plain.md` (case forms such as Katamo / katamo merged into one key), plus 33 person-type names that the keyword list lacks and the title key Puggalapaññattipāḷi (marked "added: name" in the TSV).
- Senses: taken from the other pi-4 termbases (Hindi, Russian, English, Burmese, Vietnamese) so that every key has at least one sense.
- PI123 = the same key or lemma and sense in the reviewed pi-1..3 termbases (house choices kept: upasampajja লাভ করে, sammappadhāna সম্যক-প্রধান, kukkucca কৌকৃত্য, dovacassatā অবাধ্যতা, the distinct synonym words). TPS = a single term from the aligned TPS pi-4 blocks, checked against the Pāli. NEW = our own, with a one-line reason.
- Frequency: occurrences in the pi-4 Pāli (whole word for keys under 6 letters), at least the number of blocks that list the key.

## Decisions put to the user (all settled, see "Approved 2026-12-20")

1. **puggala = ব্যক্তি** (PI123, 820 times for puggalo). TPS writes পুদ্গল throughout. ব্যক্তি is the pi-1..3 word and plain Bengali; পুদ্গল would be opaque to the audience. All person phrases follow: «কোন ব্যক্তি …?», closing «এই ব্যক্তিকে “…” বলা হয়।», ariyapuggala আর্য ব্যক্তি (TPS আর্যপুদ্গল).
2. **Book title.** The keyword Puggalapaññatti is ব্যক্তি-প্রজ্ঞপ্তি in the termbase. pi-2 and pi-3 put the Pāli name in Bengali script for the title heading (বিভঙ্গপালি, ধাতুকথাপালি); by that pattern the pi-4 heading would be পুদ্গলপ্রজ্ঞপ্তিপালি (TPS form) while the running text says ব্যক্তি. Which do you want for the title heading?
3. **Person-type names** (one rendering, the same in the Mātikā list, the definition chapter and the closing formula): see the table below. Most follow TPS; NEW ones are marked. Open: sattakkhattuparamo সপ্তকৃত্বপরম (NEW, close to the Pāli; TPS paraphrases it as a phrase), and whether the bracketed explanations TPS adds to names should have any counterpart (we add nothing).
4. **Honorifics:** plain verb forms for every person type, honorific only for the Buddha (sammāsambuddha, Tathāgata, Bhagavā, Satthā). Is a paccekabuddha also honorific? The draft says no.
5. **Variant and citation brackets** (95 in pi-4): label proposal «[পাঠভেদ (Sī.): …]» / «[বানানভেদ (Syā.): …]», sigla and Pāli in Roman; citations such as «a. ni. 4.135» unchanged. Or drop them as pi-1..3 did until the Bengali variant step 3 is settled?
6. **dhamma:** ধর্ম for phenomenon and teaching (as pi-1..3); স্বভাব for "nature" in pāpadhammo / kalyāṇadhammo (পাপ-স্বভাব / কল্যাণ-স্বভাব, NEW); -ধর্মী for "subject to" (বিনাশধর্মী, পরিহানিধর্মী, বিনিপাতধর্মী). The track's requirements.md still says ঘটনা for dhamma; pi-1..3 do not use it.

## PI123 and TPS differ (we keep PI123 unless said)

| Pāli | PI123 (kept) | TPS | Why |
|---|---|---|---|
| puggala | ব্যক্তি | পুদ্গল | plain word, house choice |
| ariyapuggala | আর্য ব্যক্তি | আর্যপুদ্গল | follows puggala |
| ajjhatta | অভ্যন্তরীণ | অধ্যাত্ম | review C choice |
| ottappa | ভয় | অপত্রপ | pi-1..3 house word; unsure, see below |
| ottappī | পাপভীরু (NEW) | | PI123 has no agent form; ভয়ী would not be Bengali |
| kukkucca, kukkuccāyati | কৌকৃত্য, কৌকৃত্য করে | অনুশোচনা | house word; kept apart from vippaṭisāra অনুতাপ |
| dubbaco / suvaco | অবাধ্য / বাধ্য | দুর্বিনীত / সুবিনীত | pairs with pi-1/pi-2 dovacassatā অবাধ্যতা |
| muṭṭhassati | বিস্মৃতিপরায়ণ | মূঢ়-স্মৃতি | from PI123 muṭṭhassacca বিস্মৃতিশীলতা |
| paccekasambuddho / paccekabuddho | প্রত্যেকসম্বুদ্ধ / প্রত্যেকবুদ্ধ | প্রত্যেকবুদ্ধ for both | the Pāli has both forms; we follow the Pāli word |

## Close pairs and word families aligned

- Anger and the ten bad qualities: kodha ক্রোধ, upanāha উপনাহ, makkha ম্রক্ষ, paḷāsa পর্যাস, issā ঈর্ষা, macchariya মাৎসর্য, māyā মায়া, sāṭheyya শঠতা. Persons: ক্রোধী, উপনাহী, ম্রক্ষী, পর্যাসী, ঈর্ষাপরায়ণ, মাৎসর্যপরায়ণ, মায়াবী, শঠ. Their negatives: ক্রোধহীন, ঈর্ষাহীন, মাৎসর্যহীন ("no X" not written with অ-).
- Each synonym list has its own words, for example upanāha: উপনাহ, উপনহন, স্থাপন, ধরে রাখা, সংস্থাপন, জুড়ে রাখা, অনুবন্ধন, দৃঢ়করণ; issā: ঈর্ষা, ঈর্ষাকরণ, ঈর্ষান্বিত ভাব, অসূয়া, অসূয়াকরণ, অসূয়ান্বিত ভাব; macchariya: মাৎসর্য, মাৎসর্যকরণ, মাৎসর্যভাব, লিপ্সা, কদর্যতা, কৃপণতা, আঁকড়ে ধরা ভাব; sāṭheyya: শঠতা, ধূর্ততা, ধূর্ত আচরণ, কপটতা, কাপট্য; māyā: মায়া, মায়াবিতা, বাড়াবাড়ি, প্রবঞ্চনা, ছলনা, বিক্ষেপণ, পরিহরণ, গোপন, পরিগূহনা, ছাদনা, প্রতিচ্ছাদন, আবৃতকরণ; sovacassatā: বাধ্যতা, সমাদর, গৌরব, মান্যতা.
- The anger verbs: kuppati কুপিত হয়, byāpajjati ব্যাপন্ন হয়, patitthīyati জেদি হয়, abhisajjati রুষ্ট হয়.
- Company: sevitabbo সঙ্গ করা উচিত, bhajitabbo ভজনা করা উচিত, payirupāsitabbo সান্নিধ্যে থাকা উচিত, jigucchitabbo ঘৃণা করা উচিত, ajjhupekkhitabbo উপেক্ষা করা উচিত.
- Shame and dread: hiri লজ্জা / ottappa ভয়; hirīyati লজ্জিত হয় / ottappati ভীত হয়; hirimā লজ্জাবান / ottappī পাপভীরু; lajjī লজ্জাশীল; ahirika নির্লজ্জতা / anottappa নির্ভয়তা.
- Abstaining: virata বিরত, paṭivirata প্রতিবিরত, veramaṇī বিরমণ, uparata উপরত (bhayūparato ভয়ে-বিরত is the person name).
- Endowment: sampanno সম্পন্ন, sampadā সম্পদ, vipanno বিপন্ন, vipatti বিপত্তি, upapanno উপপন্ন, samannāgato সমন্বিত.
- Extent: Kittāvatā কতদূর, Ettāvatā এতদূর, Yāvatā যতদূর.
- Release: vimutta বিমুক্ত, vimutti বিমুক্তি (saddhāvimutto শ্রদ্ধাবিমুক্ত, paññāvimutto প্রজ্ঞাবিমুক্ত, ubhatobhāgavimutto উভয়ভাগ-বিমুক্ত, samayavimutto সময়-বিমুক্ত); mutta মুক্ত only in muttapaṭibhāna, muttācāra.
- Seeing through: vodiṭṭhā ভালোভাবে দেখা, vocaritā ভালোভাবে পরীক্ষিত.
- Similes keep plain words: kumbha কলসি, udakarahada জলাশয়, amba আম, mūsika ইঁদুর, balībadda বলদ, āsīvisa বিষধর সাপ, valāhaka মেঘ, pheggu / sāra অসার কাঠ / সার কাঠ.
- Understanding types: ugghaṭitaññū উদ্ঘটিতজ্ঞ, vipañcitaññū বিপঞ্চিতজ্ঞ, neyya নেয়.
- Scripture limbs (TPS): সূত্র, গেয়্য, ব্যাকরণ, গাথা, উদান, ইতিবুত্তক, জাতক, অদ্ভুতধর্ম, বেদল্ল.

## Unsure (items 1 to 3 and 5 settled on 2026-12-20, see above)

- **ottappa ভয়:** the pi-1..3 word, but ভয় is also plain "fear" (bhaya ভয় in bhayūparato). Keep, or change all books to অপত্রপা?
- **cetovimutti:** compounds and TPS have চিত্তবিমুক্তি; pi-2 renders the bare word চেতোবিমুক্তি. pi-4 uses চিত্তবিমুক্তি everywhere; pi-2 may need the same.
- **sevitabbo:** সেবন করা উচিত keeps the PI123 word for sevanā, but "সেবন" can read as "consume (medicine)". Alternative সঙ্গ করা উচিত (NEW).
- **paṭipanno:** প্রতিপন্ন (one on the way to a fruit) and samādapeti উদ্বুদ্ধ করে; check the sense in the definition chapter once translated.
- **Chakka ছক্ক** is the pi-1/pi-2 heading word, but ষট্ক would match চতুষ্ক / পঞ্চক / সপ্তক.
- **Added names** carry a frequency from the Pāli text, not from the keyword list.
- Some low-frequency words from the ascetic-practice list are plain everyday renderings (উবু হয়ে বসা ব্যক্তি, তুষের জল, লোমোৎপাটনকারী); worth a native reader's glance.
- Precomposed য় (U+09DF) in pi-1..3: pi-1 165, pi-2 923, pi-3 75. They fail the NFC check; a normalisation pass on pi-1..3 is a separate job.

## Person-type names

| Pāli | Bengali | Source |
|---|---|---|
| samayavimutto | সময়-বিমুক্ত | NEW (added) |
| asamayavimutto | অসময়-বিমুক্ত | NEW (added) |
| kuppadhammo | বিনাশধর্মী | TPS (added) |
| akuppadhammo | অবিনাশধর্মী | TPS (added) |
| parihānadhammo | পরিহানিধর্মী | PI123 |
| aparihānadhammo | অপরিহানিধর্মী | PI123 (added) |
| cetanābhabbo | চেতনা-যোগ্য | NEW (added) |
| anurakkhaṇābhabbo | অনুরক্ষণ-যোগ্য | TPS (added) |
| puthujjano | পৃথগ্জন | PI123 |
| gotrabhū | গোত্রভূ | TPS (added) |
| bhayūparato | ভয়ে-বিরত | NEW (added) |
| abhayūparato | নির্ভয়ে-বিরত | NEW (added) |
| bhabbāgamano | অগ্রগমন-যোগ্য | NEW (added) |
| abhabbāgamano | অগ্রগমন-অযোগ্য | NEW (added) |
| niyato | নিয়ত | PI123 |
| aniyato | অনিয়ত | PI123 (added) |
| paṭipannako | প্রতিপন্ন | PI123 (added) |
| phaleṭhito | ফলে স্থিত | PI123 (added) |
| samasīsī | সমশীর্ষক | TPS (added) |
| ṭhitakappī | স্থিতকল্প | TPS (added) |
| ariyo | আর্য | PI123 |
| anariyo | অনার্য | PI123 (added) |
| sekkho | শৈক্ষ্য | PI123 |
| asekkho | অশৈক্ষ্য | PI123 |
| nevasekkhanāsekkho | শৈক্ষ্যও নয় অশৈক্ষ্যও নয় | PI123 (added) |
| tevijjo | ত্রিবিদ্য | NEW (added) |
| chaḷabhiñño | ষড়ভিজ্ঞ | NEW (added) |
| sammāsambuddho | সম্যকসম্বুদ্ধ | TPS |
| paccekasambuddho | প্রত্যেকসম্বুদ্ধ | TPS |
| ubhatobhāgavimutto | উভয়ভাগ-বিমুক্ত | NEW (added) |
| paññāvimutto | প্রজ্ঞাবিমুক্ত | TPS (added) |
| kāyasakkhī | কায়সাক্ষী | TPS |
| diṭṭhippatto | দৃষ্টিপ্রাপ্ত | TPS (added) |
| saddhāvimutto | শ্রদ্ধাবিমুক্ত | TPS |
| dhammānusārī | ধর্মানুসারী | TPS (added) |
| saddhānusārī | শ্রদ্ধানুসারী | TPS |
| sattakkhattuparamo | সপ্তকৃত্বপরম | NEW (added) |
| kolaṅkolo | কোলংকোল | TPS (added) |
| ekabījī | একবীজী | TPS (added) |
| sakadāgāmī | সকৃদাগামী | TPS |
| anāgāmī | অনাগামী | TPS |
| antarāparinibbāyī | অন্তরা-পরিনির্বাণলাভী | TPS (added) |
| upahaccaparinibbāyī | উপহচ্চ-পরিনির্বাণলাভী | TPS (added) |
| asaṅkhāraparinibbāyī | অসংস্কার-পরিনির্বাণলাভী | PI123 (added) |
| sasaṅkhāraparinibbāyī | সসংস্কার-পরিনির্বাণলাভী | PI123 (added) |
| uddhaṃsoto akaniṭṭhagāmī | ঊর্ধ্বস্রোত অকনিষ্ঠগামী | TPS (added) |
| sotāpanno | স্রোতাপন্ন | TPS |
| Arahā | অর্হৎ | PI123 |

## Every NEW rendering (key, frequency, rendering, reason)

Sorted by frequency. Also in the TSV.

- hoti (572): হয়. house form for hoti in pi-1..3 text (review B rows: হয়, not থাকে)
- hoti (572): মনে হয়. idiom tassa evaṃ hoti
- na (261): না. negative particle; with a noun predicate নয়
- Katamo (183): কোন. interrogative; pi-1..3 text asks with কোনটি
- Katamo puggalo (173): কোন ব্যক্তি. কোন + PI123 ব্যক্তি
- vuccati puggalo (135): ব্যক্তিকে বলা হয়. closing formula, PI123 ব্যক্তি and বলা হয়
- dhamma (97): স্বভাব. moral nature in pāpa-/kalyāṇadhamma; ধর্ম would read as religion
- evaṃ (96): এভাবে. plain adverb
- neva (62): না. neva … na: X-ও নয়, Y-ও নয়
- samādapeti (55): উদ্বুদ্ধ করে. gets another to take up; উৎসাহিত করে is PI123 paggaṇhāti; TPS প্ররোচিত sounds like instigating
- kho (54): অবশ্য. emphatic particle, often left unsaid in the sentence
- karoti (50): করে. plain verb
- dhammo (47): স্বভাব. moral nature in pāpa-/kalyāṇadhammo
- dhammo (47): ধর্মী. suffix 'subject to' in kuppadhammo বিনাশধর্মী, parihānadhammo পরিহানিধর্মী
- aññāya (47): জেনে. atthamaññāya dhammamaññāya: having understood the meaning, the teaching
- saddhā (46): শ্রদ্ধাবান. adjective of PI123 শ্রদ্ধা
- bhāsitā (46): বক্তা. agent noun of speaking; kept apart from kattā কর্তা
- evaṃ hoti (46): এরকম মনে হয়. idiom, as hoti[1]
- tassa (39): তার. genitive pronoun
- manasi (37): মনে. in manasi karoti
- manasi karoti (36): মনোযোগ দেয়. attends; plain idiom
- tacchaṃ (32): যথার্থ. kept apart from bhūtaṃ সত্য
- hitāya (29): হিতের জন্য. for the benefit
- evameva (28): ঠিক তেমনই. plain adverb of comparison
- ahitāya (27): অহিতের জন্য. opposite of hitāya হিতের জন্য
- kusalā (27): দক্ষ. competent; PI123 কুশল means wholesome
- Yo (25): যে. relative pronoun
- pariyogāhetvā (24): তলিয়ে দেখে. having fathomed; kept apart from anuvicca অনুসন্ধান করে
- kattā (24): কর্তা. one who acts, against bhāsitā বক্তা
- kattā (24): খননকারী. gādhaṃ kattā: one who digs a burrow
- sevitabbo (23): সঙ্গ করা উচিত. approved 2026-12-20: keeping company with a person; সেবন reads as 'consume'
- payirupāsitabbo (23): সান্নিধ্যে থাকা উচিত. third synonym of sevitabbo / bhajitabbo; TPS সংস্রব
- tatra (23): সেখানে. plain adverb
- sampha (22): সম্প্রলাপ. samphappalāpa সম্প্রলাপ (idle chatter); PI123 lemma সংস্পর্শ is another word
- obhāso (21): আভাস. outward look in gambhīrobhāso; kept apart from obhāsa আভা
- vassitā (20): বর্ষণকারী. cloud simile: one that rains
- gādhaṃ kattā (20): গর্ত খননকারী. mouse simile: digs a burrow
- vasitā (20): বাসকারী. mouse simile: lives in it
- uttāno (20): অগভীর. plain word; TPS অগম্ভীর is bookish
- āgataviso (20): দ্রুতবিষ. snake simile: poison acts fast; kept apart from ghoraviso
- pheggu (20): অসার কাঠ. tree simile: sapwood
- sā (20): কুকুর. canine
- paritāpanānuyoga (19): পরিতাপ-সাধনা. paritāpana পরিতাপ (TPS) + anuyoga সাধনা
- ummujjitvā (18): ভেসে উঠে. water simile; TPS উন্মগ্ন is bookish
- upamā (17): উপমা. simile
- parikkhayā (17): সম্পূর্ণ ক্ষয়ে. parikkhaya: complete ending; from PI123 khaya ক্ষয়
- sāmaṃ (17): নিজেই. by oneself; kept apart from sayaṃ স্বয়ং and attanā নিজে; PI123 lemma শ্রামণ্য is another word
- paripūrakārī (17): পূর্ণ পালনকারী. one who fulfils completely; TPS সম্পাদনকারী
- parikkhīṇā (16): সম্পূর্ণ ক্ষীণ. parikkhīṇa, said of the taints; PI123 khaya family
- kāsika (16): কাশীর. place name Kāsi as plain genitive; TPS কাশিক
- ceva (16): ও. ceva … ca: X-ও Y-ও
- hāyati (16): হ্রাস পায়. decreases
- Puggalapaññatti (15): পুদ্গলপ্রজ্ঞপ্তি. approved 2026-12-20: book name as in the title heading
- dhāraṇa (15): ধারণ. wearing garlands; PI123 ধারণতা is 'retention'
- uṭṭhāna (13): পরিশ্রম. exertion; TPS উত্থান reads as rising; PI123 lemma উত্থিত is another sense
- dhāreti (13): ধারণ করে. puts on; as dhāraṇa ধারণ
- rajaggaṃ (12): ধুলোর মেঘ. warrior simile; TPS রজাগ্র is opaque
- pāpuṇāti (12): প্রাপ্ত হয়. reaches; kept apart from upasampajja লাভ করে
- sahati rajaggaṃ (12): ধুলোর মেঘ সহ্য করে. as the parts
- savaṇāya (12): শোনার জন্য. for listening
- visīdati (12): দমে যায়. warrior simile: loses heart
- saṃsīdati (12): ভেঙে পড়ে. warrior simile: sinks down; kept apart from visīdati
- santhambhati (12): অবিচল থাকে. holds steady; kept apart from tiṭṭhati স্থির থাকে
- jāneyya (12): জানবে. optative of jānāti জানে
- kathāya (12): কথা. talk, discourse
- ālokitaṃ (12): সামনে তাকানো. looking ahead (ālokita)
- samiñjitaṃ (12): গুটানো. bending the limbs
- samiñjitaṃ pasāritaṃ (12): গুটানো ও ছড়ানো. as the parts
- dhāraṇaṃ (12): ধারণ. carrying bowl or robe; PI123 ধারণতা is 'retention'
- paṭikkantaṃ (12): পিছনে ফেরা. moving back
- abhikkantaṃ (12): সামনে এগোনো. moving forward
- pasāritaṃ (12): ছড়ানো. stretching the limbs
- upadaṃsitā (12): প্রদর্শনকারী. one who shows
- dīgharattaṃ (12): দীর্ঘকাল. for a long time
- sappāyāni (12): হিতকর. beneficial (food, medicine); kept apart from patirūpa উপযুক্ত
- tiṭṭha (12): থামা. natiṭṭhabhaddantiko: one who does not stop when asked
- gandha (11): সুগন্ধি. scents worn on the body (mālāgandhavilepana)
- kāsikavattha (11): কাশীর বস্ত্র. as kāsika কাশীর + vattha বস্ত্র
- passitvā (11): দেখে. having seen, as disvā দেখে
- tiṭṭhati (11): দাঁড়িয়ে থাকে. water simile: stands on dry ground
- tiṭṭhati (11): স্থির থাকে. neither grows nor declines
- uddeso (10): উদ্দেশ. section heading, as the pi-3 heading উদ্দেশ
- pāpadhammo (10): পাপ-স্বভাব. pāpa পাপ + dhammo স্বভাব; TPS পাপধর্মপরায়ণ
- kalyāṇadhammo (10): কল্যাণ-স্বভাব. kalyāṇa কল্যাণ + dhammo স্বভাব; TPS কল্যাণধর্মপরায়ণ
- bhāsati (10): বলে. speaks
- vaḍḍhanti (10): বাড়ে. increase
- bhaṇati (10): বলে. says
- kasambu (10): আবর্জনা. refuse
- vuṭṭhāti (10): সেরে ওঠে. recovers from illness; PI123 উত্থিত হয় is 'emerges from a state'
- pihito (10): ঢাকা. pot simile: covered
- vivaṭo (10): খোলা. pot simile: uncovered; PI123 ছিদ্র is another sense
- phegguparivāro (10): অসার কাঠে পরিবৃত. as pheggu অসার কাঠ + পরিবৃত
- vaḍḍhati (10): বাড়ে. increases
- āvattidhammo (9): প্রত্যাবর্তনশীল. subject to coming back
- āvatti (9): প্রত্যাবর্তন. coming back
- eva (9): ই. restrictive particle, Bengali suffix -ই
- majjhe (9): মধ্যে. in the middle, among
- paripuṇṇaṃ (9): পরিপূর্ণ. entire
- byāpajjati (9): বিপন্ন হয়. warrior simile: comes to harm; PI123 is ill will
- anavajje (9): নির্দোষ. faultless; PI123 lemma অসম্ভব is another word
- sampajāna (9): জেনেশুনে. sampajānamusā: knowingly; PI123 সম্প্রজ্ঞান is clear comprehension
- anavajjena (9): নির্দোষ. as anavajje
- parisesā (9): অবশেষ. aparisesā: without remainder; PI123 lemma পরিষদ is another word
- vippaṭisārī (9): অনুতপ্ত. regretful
- puggalo bhāsitā (9): বক্তা ব্যক্তি. as bhāsitā বক্তা
- paṭiggahaṇā (9): গ্রহণ. accepting (gold, silver …)
- sosāniko (9): শ্মশানবাসী. cemetery dweller
- ubhatobhāgavimutto (9): উভয়ভাগ-বিমুক্ত. added: name
- Puna (8): আবার. puna caparaṃ: furthermore; TPS পুনশ্চ is bookish
- sīlesu paripūrakārī (8): শীলে পূর্ণ পালনকারী. as paripūrakārī
- puggalo paripūrakārī (8): পূর্ণ পালনকারী ব্যক্তি. as paripūrakārī
- abhiṇhaṃ (8): বারবার. repeatedly; TPS অচিরেই is another word
- anuseti (8): টিকে থাকে. anger that persists; here not the technical anusaya অনুশয়
- puggalo sīlesu paripūrakārī (8): শীলে পূর্ণ পালনকারী ব্যক্তি. as paripūrakārī
- jaññā (8): জানুক. mā maṃ jaññā: let no one know me
- laddhaṃ (8): লব্ধ. what has been obtained
- ciraṃ dīgharattaṃ (8): বহু দীর্ঘকাল. ciraṃ dīgharattaṃ
- vinaya (8): বিনয়. code of training
- ññū (7): জ্ঞ. compound final: কালজ্ঞ, মাত্রাজ্ঞ
- majjhekalyāṇaṃ (7): মধ্যে কল্যাণ. ādi- / majjhe- / pariyosānakalyāṇa
- kārī (7): কারী. compound final
- āvikatvā (7): প্রকাশ করে. having disclosed
- puggalo kattā (7): গর্ত খননকারী ব্যক্তি. as gādhaṃ kattā
- paccakkhāya (7): প্রত্যাখ্যান করে. sikkhaṃ paccakkhāya: giving up the training
- yatthicchakaṃ (6): যেখানে ইচ্ছা. yatthicchakaṃ; kept apart from nikāma ইচ্ছামতো (PI123)
- yadicchakaṃ (6): যখন ইচ্ছা. yadicchakaṃ; TPS যখনেচ্ছা
- suṇāti (6): শোনে. hears
- kissa hetu (6): কী কারণে. for what reason
- ādāyī (6): গ্রহণকারী. adinnādāyī অদত্তগ্রহণকারী
- adinnādānā paṭivirato (6): অদত্তগ্রহণ থেকে প্রতিবিরত. adinnādāna অদত্তগ্রহণ (not in PI123) + প্রতিবিরত
- patta (6): ডানা. feathers in pattabhāro; PI123 পাতা is 'leaves'
- anuyoga (6): সাধনা. pursuit; Bengali অনুযোগ means 'complaint'
- Kittāvatā (6): কতদূর. Kittāvatā: how far, to what extent
- vodiṭṭhā (6): ভালোভাবে দেখা. vodiṭṭha: well seen through
- vocaritā (6): ভালোভাবে পরীক্ষিত. vocarita: thoroughly gone over; kept apart from vodiṭṭhā
- ussāraṇaṃ (6): রণহুংকার. war-shout; TPS বিকট is the adjective
- ottappī (6): পাপভীরু. one who dreads wrongdoing; PI123 ottappa ভয় has no agent form
- tappayā (6): তৃপ্ত করা. du- / sutappaya: hard / easy to satisfy
- gantā (6): গমনকারী. one who goes; PI123 lemma গ্রন্থি is another word
- dhammassavaṇāya (6): ধর্মশ্রবণের জন্য. for hearing the teaching
- ārāmaṃ (6): বিহার. monastery park; Bengali আরাম reads as 'comfort'; PI123 আরামতা is 'delight'
- bhikkhū desenti (6): ভিক্ষুরা দেশনা করে. as desenti
- abhikkhaṇaṃ (6): প্রায়ই. frequently; kept apart from abhiṇhaṃ বারবার
- kumbho (6): কলসি. pot simile; TPS কুম্ভ is bookish
- pakāsenti (6): প্রকাশ করে. make known
- āsane (6): আসনে. on a seat
- nisinno (6): উপবিষ্ট. seated
- desenti (6): দেশনা করে. teach
- paṭiggaṇhāti (6): গ্রহণ করে. receives
- pasādaṃ upadaṃsitā (6): প্রসাদ প্রদর্শনকারী. PI123 প্রসাদ + upadaṃsitā প্রদর্শনকারী
- khīraṃ (6): দুধ. plain word; TPS দুগ্ধ
- sahati ussāraṇaṃ (6): রণহুংকার সহ্য করে. as the parts
- sandhāretuṃ (6): ধরে রাখতে. to sustain
- āvattati (6): ফিরে যায়. hīnāyāvattati: turns back to the lower life
- cuto (6): চ্যুত. having passed away
- sevanā (6): সঙ্গ. approved family of sevitabbo: pāpamittatā list (4-56); pi-1/pi-2 have সেবন in the same list
- vinayaṃ (6): বিনয়. monastic code
- puṭṭho (6): জিজ্ঞাসিত. asked
- kuppati (6): কুপিত হয়. anger synonyms: kuppati / byāpajjati / patitthīyati get three words
- abhisajjati (6): রুষ্ট হয়. becomes resentful
- patitthīyati (6): জেদি হয়. becomes obstinate
- neva manasi karoti (6): মনোযোগ দেয় না. as manasi karoti
- pana (6): কিন্তু. connective particle
- bahulaṃ (6): প্রায়ই. bahulaṃ: mostly, frequently
- tamo (6): অন্ধকার. tamo: darkness, low birth
- joti (6): আলো. joti: light, high birth
- sallekhaṃ (6): সংযমী জীবন. sallekha: effacing way of life
- nimuggo (6): ডুবে থাকা. water simile; TPS নিমগ্ন is bookish
- niṭṭhā (6): পরিসমাপ্তি. niṭṭhā: final end; Bengali নিষ্ঠা reads as 'devotion'
- upaṭṭhākaṃ (6): সেবক. attendant of a sick man
- patirūpaṃ (6): উপযুক্ত. suitable
- patirūpaṃ upaṭṭhākaṃ (6): উপযুক্ত সেবক. as the parts
- sappāyāni bhojanāni (6): হিতকর ভোজন. as the parts
- sappāyāni bhesajjāni (6): হিতকর ওষুধ. as the parts
- puggalo gambhīro (6): গভীর ব্যক্তি. pool simile: deep
- puggalo uttāno (6): অগভীর ব্যক্তি. as uttāno অগভীর
- puggalo joti (6): আলোর ব্যক্তি. as joti আলো
- pahūta (6): প্রচুর. abundant
- mahāsāla (6): মহাধনী. mahāsāla: of great wealth
- puggalo pheggu (6): অসার কাঠের মতো ব্যক্তি. as pheggu অসার কাঠ
- haññantu (6): নিহত হোক. let them be killed
- ummujjati (6): ভেসে ওঠে. water simile, as ummujjitvā
- sāhu dhammesu (6): ধর্মে সাধু. variant reading sāhu
- Ettāvatā (6): এতদূর. Ettāvatā, answering Kittāvatā কতদূর
- puthu (5): পৃথক. puthu in puthujjana
- puthu (5): বিস্তৃত. puthupañño: of broad understanding
- sañjaneti (5): সৃষ্টি করে. produces; kept apart from janeti জন্ম দেয়
- upariṭṭhimānaṃ saṃyojanānaṃ (5): ঊর্ধ্বতর সংযোজনের. upariṭṭhima: higher; PI123 saṃyojana সংযোজন
- paripuṇṇaṃ parisuddhaṃ (5): পরিপূর্ণ পরিশুদ্ধ. as the parts
- assa (5): তার. genitive pronoun
- assa (5): ঘোড়া. horse; PI123 lemma স্মৃতিহীনতা is another word
- vādī (5): বাদী. compound final: মিথ্যাবাদী
- ṭhite (5): দাঁড়ানো. standing posture
- sota (5): স্রোত. river current (anusota, paṭisota); PI123 শ্রোত্র is the ear
- Yāvatā (5): যতদূর. Yāvatā, answering Kittāvatā কতদূর
- adhimattaṃ (5): প্রবল. adhimatta: dominant (faculty)
- parikkhāraṃ (5): উপকরণ. requisites; Bengali পরিষ্কার means 'clean'
- āhāreti (5): গ্রহণ করে. āhāraṃ āhāreti; pi-1/pi-2 আহার করে doubles the word (review B row, left open)
- sevati (5): সঙ্গ করে. approved family of sevitabbo: associating with a person (4-88)
- kule (5): কুলে. in a family
- paccājāto (5): জন্ম নেয়. is born again into a family
- uttamo (5): শ্রেষ্ঠ. supreme; PI123 paṇīta is উত্তম
- sosānikā (5): শ্মশানবাসী. as sosāniko
- mūsikā (5): ইঁদুর. mouse simile
- saṅkha (5): শঙ্খ. conch; PI123 lemma সংস্কৃত is another word
- yena (5): যেখানে. relative: to where
- hāyati no vaḍḍhati (5): হ্রাস পায়, বৃদ্ধি পায় না. as the parts
- tiṭṭhati no vaḍḍhati (5): স্থির থাকে, বৃদ্ধি পায় না. as the parts
- vāhiṃ (4): বাহী. paññāvāhī: borne along by understanding
- gataṃ (4): গত. having gone to (a place)
- gataṃ (4): গত. diṭṭhigata দৃষ্টিগত
- bhajati (4): আশ্রয় নেয়. betakes oneself to a lodging; kept apart from the person sense
- sukka (4): শুক্ল. white (kaṇha-sukka pair)
- kaṇha (4): কৃষ্ণ. black
- paṭibhāge (4): প্রতিপক্ষ. counterpart; PI123 lemma প্রতিভাণ is another word
- diṭṭha (4): দৃষ্ট. seen, in diṭṭhānugati; PI123 দৃষ্টি is 'view'
- anugatiṃ (4): অনুকরণ. following after
- majja (4): মাদক. majja: intoxicant; kept apart from mada মদ (PI123)
- vādā (4): বাক্য. musāvādā: from false speech; PI123 musāvāda মিথ্যাবাক্য
- vadati (4): বলে. speaks
- yuttaṃ (4): যথাযথভাবে. fittingly
- sīghaṃ (4): দ্রুত. promptly; khippaṃ is also দ্রুত (PI123); kept as one word, both mean 'quickly'
- bhūta (4): প্রাণী. pāṇabhūta: living creatures
- bhūta (4): যথার্থ. bhūtavādī: speaker of fact; as tacchaṃ
- bhūta (4): বীজ ও উদ্ভিদ. bhūtagāma: vegetation
- abhininnāmeti (4): অভিমুখী করে. abhininnāmeti: inclines the mind
- parisuddhe (4): পরিশুদ্ধ. pure
- anaṅgaṇe (4): নির্মল. without blemish
- āneñja (4): অচল. imperturbable
- kammaniye (4): কর্মক্ষম. fit for work
- āgamano (4): অগ্রগমন. āgamana in bhabbāgamana; PI123 lemma is another word
- upaṭṭhita (4): উপস্থিত. set up (mindfulness)
- akuppa (4): অবিনাশ. akuppa: as akuppadhammo অবিনাশধর্মী
- laddhaṃ laddhaṃ (4): যা যা লব্ধ. each thing obtained
- paṭiñño (4): প্রতিজ্ঞ. samaṇapaṭiñño: professing to be a monk; PI123 lemma প্রতিঘ is another word
- passaṃ (4): দেখে. while seeing
- kaṭhalāya (4): খোলামকুচি দিয়ে. with a shard
- kaṭṭhena (4): কাঠ দিয়ে. with a stick
- sevanti (4): সঙ্গ করে. approved family of sevitabbo: associating with a person (4-116)
- payirupāsanti (4): সান্নিধ্যে থাকে. as payirupāsitabbo
- ānisaṃsaṃ (4): সুফল. ānisaṃsa: benefit
- sakkatvā (4): সৎকার করে. having honoured
- garuṃ katvā (4): গুরুত্ব দিয়ে. having treated as weighty
- ajjhupekkhitabbo (4): উপেক্ষা করা উচিত. to be looked on with equanimity
- abyāpannacitto (4): অব্যাপন্ন-চিত্ত. byāpanna ব্যাপন্ন; 'no X' written X নয় only in definitions, here a fixed adjective
- gahapati (4): গৃহপতি. householder
- gahetvā (4): গ্রহণ করে. having taken
- nisīdati (4): বসে. sits
- saṃvāsena (4): সহবাসের দ্বারা. by living together; TPS সংবাস
- seṭṭho (4): শ্রেষ্ঠ. best; kept apart from pavaro / aggo
- pavaro (4): উত্তম. most excellent; overlaps paṇīta উত্তম, flagged
- aggo (4): অগ্র. chief, first
- āgantā (4): আগমনকারী. one who comes back
- okkamati (4): প্রবেশ করে. steps into
- ābādhā (4): রোগ থেকে. from illness
- bhiyyoso (4): আরও বেশি. even more
- saṅkhaṃ gacchati (4): গণ্য হয়. comes to be counted as
- dhammakathiko bhāsati (4): ধর্মকথিক বলে. as dhammakathiko
- pariyāpuṇāti (4): শেখে. masters by study
- dhammaṃ pariyāpuṇāti (4): ধর্ম শেখে. as the parts
- puggalo pariyāpuṇāti (4): ব্যক্তি শেখে. as the parts
- puggalo āmo (4): কাঁচা ব্যক্তি. mango simile
- āmaṃ (4): কাঁচা. unripe
- puggalo pūro (4): পূর্ণ ব্যক্তি. pot simile
- udakarahado (4): জলাশয়. pool of water
- balībaddo (4): বলদ. ox
- ubbejitā (4): উদ্বেগ সৃষ্টিকারী. one who disturbs others
- puggalo ubbejitā (4): উদ্বেগ সৃষ্টিকারী ব্যক্তি. as the parts
- āvasatha (4): আশ্রয়গৃহ. āvasatha; kept apart from āvāsa আবাস
- padīpeyyassa (4): প্রদীপের. lighting
- puggalo tamo (4): অন্ধকারের ব্যক্তি. as tamo অন্ধকার
- puggalo paccājāto (4): ব্যক্তি জন্ম নেয়. as paccājāto
- pakkha (4): পক্ষ. one side (pakkhahato); PI123 পাখা is 'wings'
- yānassa (4): যানবাহনের. conveyances
- āgāriko (4): গৃহগামী. ekāgāriko, sattāgāriko: going to one / seven houses
- thane (4): স্তনে. udder
- parihārikena (4): ভরণপোষণের. maintaining
- puggalassa sutaṃ (4): ব্যক্তির শ্রুত. what one has heard
- ārambhajā (4): লঙ্ঘনজাত. as ārambha লঙ্ঘন
- samasamo (4): সমান সমান. exactly alike
- saṃvijjanti (4): বিদ্যমান থাকে. exist
- pavaḍḍhanti (4): বৃদ্ধি পায়. increase
- ārambhajā āsavā (4): লঙ্ঘনজাত আসব. as ārambha লঙ্ঘন
- āyasmato (4): আয়ুষ্মানের. of the venerable one
- ittara (4): ক্ষণস্থায়ী. ittara: brief
- Datvā (4): দিয়ে. having given
- sama (3): সম. samasīsī; PI123 সময়ে is another word
- sama (3): সম. samapekkhaṇā
- āgantvā (3): ফিরে এসে. having returned
- āhāro (3): ধারণ. paḷāsāhāro: one given to presumption
- vaco (3): বচন. in dubbaca / suvaca
- gāhī (3): গ্রাহী. nimittaggāhī: one who grasps the sign
- matta (3): মাত্রা. mattaññū মাত্রাজ্ঞ
- adhimutto (3): অধিমুক্ত. intent upon
- āso (3): আশ. compound final: nirāso নিরাশ, āsaṃso আশাবাদী
- nāmo (3): নামক. itthannāmo: of such a name
- kira (3): নাকি. hearsay particle
- itthaṃ (3): এরকম. itthannāmo; PI123 স্ত্রী is another word
- gūtha (3): বিষ্ঠা. excrement
- puggalo citto (3): চিত্তের ব্যক্তি. as -citto
- sukka dhamme (3): শুক্ল ধর্ম. as sukka শুক্ল
- tathārūpaṃ cakkhu (3): তেমন চক্ষু. such an eye
- ārāmaṃ savaṇāya (3): শ্রবণের জন্য বিহারে. as ārāmaṃ বিহার
- puggalo pañño (3): প্রজ্ঞার ব্যক্তি. as -pañño
- lujjati (3): মুছে যায়. wears away (line in water)
- lekhā (3): রেখা. line, scratch
- patta dhāraṇaṃ (3): পাত্র ধারণ. bearing the bowl
- saṅghāṭi dhāraṇaṃ (3): সংঘাটি ধারণ. bearing the outer robe
- vana (3): বন. forest
- sappi (3): ঘি. ghee
- sītībhūto (3): শীতল. sītībhūto: become cool
- nicchāto (3): তৃষ্ণামুক্ত. nicchāto: without hunger
- chāto (3): ক্ষুধার্ত. hungry
- nibbuto (3): নির্বাপিত. quenched; PI123 lemma is another word
- anukampī (3): অনুকম্পী. sympathetic
- hita (3): হিত. benefit
- sikkhaṃ āvattati (3): শিক্ষা থেকে ফিরে যায়. as āvattati
- upasaṅkamitvā (3): কাছে গিয়ে. having approached
- āgāra (3): গৃহ. house
- suñña (3): শূন্য. suññāgāra শূন্যাগার
- mātugāmo (3): নারী. womankind; TPS মাতৃজাতি
- diṭṭhikā (3): দৃষ্টিক. micchādiṭṭhika
- pattassa (3): প্রাপ্তের. of one who has reached; PI123 পাতা is 'leaves'
- akkodhano (3): ক্রোধহীন. 'no X' not written with অ-; TPS অক্রোধী
- phāsu (3): স্বস্তি. comfort
- titto (3): তৃপ্ত. contented; PI123 তিক্ত is 'bitter'
- ghaṭṭito (3): আঘাতপ্রাপ্ত. hit
- avakujja (3): উপুড়. face-down pot; TPS অধোমুখী is the person name, kept for the full compound
- ucchaṅga (3): কোল. lap of the garment; kola is a different word
- pāsāṇa (3): পাষাণ. stone; PI123 প্রাসাদ is another word
- sahāyo (3): সহায়. companion
- kittisaddo (3): কীর্তিধ্বনি. sound of fame
- abbhuggacchati (3): ছড়িয়ে পড়ে. goes abroad
- asappurisataro (3): অসৎপুরুষের চেয়েও অসৎপুরুষ. comparative
- anavajjo (3): নির্দোষ. as anavajje; PI123 অসম্ভব is another word
- vipañcita (3): বিপঞ্চিতজ্ঞ. vipañcitaññū; TPS বিপশ্চিত is another word
- neyyo (3): নেয়. neyyo: to be led
- dhammakathikā puggalā (3): ধর্মকথিক ব্যক্তি. as dhammakathika; TPS ধর্মোপদেশক
- kathikā (3): কথিক. as dhammakathika
- dhammakathikā (3): ধর্মকথিক. kept close to the Pāli term name
- vihitaṃ (3): বিহিত. anekavihita নানাবিধ; PI123 বিহিংসা is another word
- ekanta (3): একান্ত. ekanta: wholly
- paṭisevati (3): ভোগ করে. kāme paṭisevati: indulges in sensual pleasures
- padumo (3): পদ্ম. lotus
- sukhumālo (3): সুকুমার. delicate
- ādheyyamukho (3): যা শোনে তা-ই গ্রহণকারী. ādheyyamukho: takes in whatever is said
- momūho (3): অতিমূঢ়. momūho: very bewildered; PI123 moha মোহ, mūḷha মূঢ়
- ajjhāvasati (3): অধিকার করে থাকে. occupies (the battlefield)
- vijitasaṅgāmo (3): যুদ্ধজয়ী. victorious in battle
- abhivijinitvā (3): জয় করে. having conquered
- patarati (3): সাঁতরে এগোয়. water simile
- viloketi (3): চারদিকে তাকায়. water simile
- vihāya (3): ত্যাগ করে. having left behind
- abhiñño (3): অভিজ্ঞ. chaḷabhiñña ষড়ভিজ্ঞ
- anissukī (3): ঈর্ষাহীন. 'no X' not written with অ-
- amaccharī (3): মাৎসর্যহীন. 'no X' not written with অ-; PI123 macchariya মাৎসর্য
- duttappayā (3): তৃপ্ত করা কঠিন. duttappaya
- sutappayā (3): তৃপ্ত করা সহজ. sutappaya
- āsaṃso (3): আশাবাদী. āsaṃso: hopeful
- ṭhitikā (3): স্থিতিক. ciraṭṭhitika
- tathārūpiṃ (3): তেমন. of such a kind
- pavattinī (3): প্রবাহিত. proceeding
- paripūressāmi (3): পূর্ণ করব. I shall fulfil
- Aparipūraṃ (3): অপূর্ণ. unfulfilled
- kārino (3): কারী. compound final
- pāpadhammena (3): পাপ-স্বভাবের চেয়ে. as pāpadhammo
- pāpadhammataro (3): অধিকতর পাপ-স্বভাব. as pāpadhammo
- ālopiko (3): গ্রাসী. ekālopiko: living on one mouthful
- ghātako (3): ঘাতক. slaughterer
- vatthāni (3): বস্ত্র. garments; PI123 বস্তু is 'ground'
- samagga (3): ঐক্য. samagga; PI123 সময়ে is another word
- yena yeneva (3): যেখানে যেখানেই. wherever
- amutra (3): সেখানে. there
- sataṃ (3): শত. hundred
- deti (3): দেয়. gives
- Puggalapaññattipāḷi (3): পুদ্গলপ্রজ্ঞপ্তিপালি. added: title; approved 2026-12-20, as বিভঙ্গপালি / ধাতুকথাপালি
- samayavimutto (3): সময়-বিমুক্ত. added: name
- asamayavimutto (3): অসময়-বিমুক্ত. added: name
- cetanābhabbo (3): চেতনা-যোগ্য. added: name
- tevijjo (3): ত্রিবিদ্য. added: name
- chaḷabhiñño (3): ষড়ভিজ্ঞ. added: name
- sattakkhattuparamo (3): সপ্তকৃত্বপরম. added: name
- uparato (2): উপরত. bhayūparato; kept apart from virata বিরত
- eḷā (2): জড়বুদ্ধি. eḷa: dull-witted
- okkamituṃ (2): প্রবেশ করতে. to enter (the certainty)
- abhabba (2): অযোগ্য. abhabba; pairs with bhabba যোগ্য
- paññavanto (2): প্রজ্ঞাবান. possessed of understanding
- kappī (2): কল্পী. ṭhitakappī
- vijjo (2): বিদ্য. tevijja ত্রিবিদ্য
- sandhāvitvā (2): ঘুরে বেড়িয়ে. having run on (through births)
- saṃsaritvā (2): সংসরণ করে. having wandered on; kept apart from sandhāvitvā
- vemajjhaṃ (2): মধ্যভাগ. the middle (of the lifespan)
- upanayhanā (2): উপনহন. upanāha synonym list: each word distinct
- saṇṭhapanā (2): সংস্থাপন. synonym list (ṭhapanā ধরে রাখা, aṭṭhapanā স্থাপন)
- anusaṃsandanā (2): জুড়ে রাখা. synonym list
- aṭṭhapanā (2): স্থাপন. synonym list
- anuppabandhanā (2): অনুবন্ধন. synonym list
- daḷhīkammaṃ (2): দৃঢ়করণ. synonym list
- vibha (2): বিভ. fragment of a cross-reference
- appaṭinissaggo (2): ছেড়ে না দেওয়া. 'no X' not written with অ-
- yugaggāho (2): সমকক্ষতার দাবি. yugaggāho: claim to equality
- issāyitattaṃ (2): ঈর্ষান্বিত ভাব. issā synonym list
- issāyanā (2): ঈর্ষাকরণ. issā synonym list
- mānana (2): সম্মান. esteeming; PI123 মানস is another word
- vandana (2): বন্দনা. worship
- usūyanā (2): অসূয়াকরণ. usūyā synonym list
- usūyitattaṃ (2): অসূয়ান্বিত ভাব. usūyā synonym list
- garukāra (2): গুরুত্ব দান. kept apart from gāravatā গৌরব
- pūjanāsu (2): পূজায়. in honours
- āvāsa (2): আবাস. āvāsamacchariya
- aggahitattaṃ (2): আঁকড়ে ধরা ভাব. macchariya synonym list
- kadariyaṃ (2): কদর্যতা. macchariya synonym list
- pārikkhattiyaṃ (2): ধূর্ততা. sāṭheyya synonym list
- kakkaratā (2): কপটতা. sāṭheyya synonym list
- kakkariyaṃ (2): কাপট্য. sāṭheyya synonym list
- pari (2): পরি. prefix
- vocchādanā (2): আবৃতকরণ. māyā synonym list
- accāsarā (2): বাড়াবাড়ি. māyā synonym list; kept apart from ārambha লঙ্ঘন
- māyāvitā (2): মায়াবিতা. māyā synonym list
- vikiraṇā (2): বিক্ষেপণ. māyā synonym list
- paṇidahati (2): মনে পোষণ করে. pāpikaṃ icchaṃ paṇidahati
- āvi (2): প্রকাশ্য. anāvikamma; kept apart from uttānī
- uttānī (2): উন্মুক্ত. anuttānīkamma
- pariharaṇā (2): পরিহরণ. māyā synonym list
- vañcanā (2): প্রবঞ্চনা. māyā synonym list
- pāpakiriyā (2): পাপক্রিয়া. evil action
- vippaṭikula (2): বিরুদ্ধ. vippaṭikulaggāhitā
- patissavatā (2): মান্যতা. sovacassatā synonym list
- ādariyatā (2): সমাদর. sovacassatā synonym list
- gāravatā (2): গৌরব. sovacassatā synonym list
- dhammike (2): ধার্মিক. lawful
- nisevanā (2): নিবিড় সঙ্গ. approved family of sevitabbo; pi-1/pi-2 নিবিড় সেবন
- saṃsevanā (2): ঘনিষ্ঠ সঙ্গ. approved family of sevitabbo; pi-1/pi-2 সংসেবন
- ññutā (2): জ্ঞতা. mattaññutā মাত্রাজ্ঞতা
- sabbattha (2): সর্বত্র. everywhere
- gatā (2): গত. participle
- nikkhipati (2): জমিয়ে রাখে. stores what is obtained
- vissajjeti (2): বিলিয়ে দেয়. gives away
- payirupāsati (2): সান্নিধ্যে থাকে. as payirupāsitabbo
- kammanto (2): কর্মকাণ্ড. kammanto
- samācāro (2): আচরণ. conduct
- asuci (2): অশুচি. impure
- anto (2): অন্তরে. antopūti
- avassuto (2): কলুষিত. avassuto: corrupt
- pūti (2): পচা. antopūti: rotten within
- paṭicchanna (2): সংগোপিত. kept apart from gūhanā গোপন
- saṅkassara (2): সন্দেহজনক. saṅkassarasamācāro
- ehi (2): এসো. come
- pūga (2): সমিতি. pūgamajjhagato
- jānaṃ (2): জেনে. knowing
- rāja (2): রাজ. rājakula
- abhinīto (2): আনীত. brought (as a witness)
- vadehi (2): বলো. imperative
- sakkhi (2): সাক্ষী. eyewitness; PI123 সৎকায় is another word
- porī (2): শিষ্ট. porī: urbane (speech)
- nelā (2): ত্রুটিহীন. nelā: flawless (speech); kept apart from anavajja নির্দোষ
- gamā (2): গম. hadayaṅgamā হৃদয়গ্রাহী
- kantā (2): প্রিয়. kantā; PI123 গহন অরণ্য is another word
- aṭṭhakathā (2): অট্ঠকথা. commentary citation
- āsavaṃ deti (2): পুঁজ ঝরায়. wound simile
- appaccayaṃ (2): বিরক্তি. appaccaya; kept apart from anattamanatā অসন্তোষ
- duṭṭha (2): দুষ্ট. duṭṭhāruka
- vijju (2): বিদ্যুৎ. lightning; PI123 বিদ্যা is another word
- gato (2): গত. participle
- āsittaṃ (2): ঢালা. poured
- vivaṭṭati (2): গড়িয়ে যায়. runs off
- vātena (2): বাতাসে. by the wind
- potthaka (2): শণের কাপড়. potthaka: hempen cloth
- Navo (2): নবীন. new (monk)
- capalo (2): চপল. fickle
- vikiṇṇa (2): বিক্ষিপ্ত. vikiṇṇavāco
- unnaḷo (2): অহংকারী. unnaḷa: haughty
- mukharo (2): মুখর. garrulous
- ṭhāyī (2): স্থায়ী. pamādaṭṭhāyī
- cāre (2): চার. compound final in -micchācāre
- vāde (2): বাদ. compound final in musāvāde
- vajja (2): দোষ. vajja in sāvajja / anavajja
- mūsika (2): ইঁদুর. as mūsikā
- kumbha (2): কলসি. as kumbho
- udakarahada (2): জলাশয়. as udakarahado
- balībadda (2): বলদ. as balībaddo
- gava (2): গরু. cattle
- duppaṭipadāya (2): ভুল পথে চলায়. duppaṭipadā
- duppaṭipannānaṃ (2): দুষ্প্রতিপন্নদের. pairs with supaṭipanna সুপ্রতিপন্ন (TPS)
- buddhānaṃ (2): বুদ্ধদের. of the Buddhas
- avaṇṇaṃ bhāsati (2): দুর্নাম বলে. avaṇṇaṃ bhāsati; vaṇṇa is প্রশংসা
- puggalo avaṇṇaṃ bhāsati (2): দুর্নাম বলে এমন ব্যক্তি. as the parts
- puggalo janeti (2): ব্যক্তি জন্ম দেয়. as janeti
- micchāpaṭipannānaṃ (2): মিথ্যা-প্রতিপন্নদের. pairs with sammāpaṭipanna সম্যক-প্রতিপন্ন
- titthiyānaṃ (2): তীর্থিকদের. followers of other sects
- lūkha (2): রূক্ষ. lūkha: coarse (robes)
- go (2): গো. compound member
- mukhā (2): মুখ. compound member (kumbhimukhā)
- mukhā (2): মুখ. compound member (dvāra, entrance)
- daṇḍa (2): দণ্ড. stick, rod
- eḷaka (2): ছাগল. eḷakamantaraṃ: between the rams / goats
- eḷaka (2): ছাগল. eḷaka; as above
- kandaraka (2): কন্দরক. proper name
- kandarakasutte (2): কন্দরক সূত্রে. sutta name
- sutte (2): ঘুমন্ত অবস্থায়. in sleep; PI123 সূত্র is 'discourse'
- saddhiṃ (2): সঙ্গে. along with; PI123 শব্দ is another word
- attha (2): মঙ্গল. attha as 'good' (attattha); kept apart from hita হিত
- ariyena sīlakkhandhena (2): আর্য শীলস্কন্ধে. PI123 ariya আর্য + sīla শীল + khandha স্কন্ধ
- abbhokāsaṃ (2): খোলা আকাশ. open air
- guhaṃ (2): গুহা. cave
- susānaṃ (2): শ্মশান. cemetery
- pallaṅkaṃ (2): পদ্মাসন. pallaṅkaṃ ābhujitvā: sitting cross-legged
- upaṭṭhapetvā (2): উপস্থিত করে. as upaṭṭhita উপস্থিত
- ābhujitvā (2): বেঁধে. pallaṅkaṃ ābhujitvā: having folded the legs
- puñjaṃ (2): স্তূপ. heap (of straw)
- giri (2): গিরি. mountain
- vūpasantacitto (2): শান্তচিত্ত. of calmed mind; pi-2 vūpasantā শমিত
- pabbataṃ (2): পর্বত. hill; PI123 প্রব্রজিত is another word
- palāla (2): খড়. straw; PI123 প্রলাপ is another word
- kathaṃkathī (2): সংশয়ী. kathaṃkathī: one in doubt; kept apart from vicikicchā সন্দেহ
- ujuṃ (2): সোজা. straight
- gate (2): গত. participle
- gate (2): গত. participle
- jaṃ (2): জ. compound final: -ja, as in -জ (kāyasamphassaja কায়-সংস্পর্শজ)
- dubbalīkaraṇe (2): দুর্বলকারী. paññāya dubbalīkaraṇe
- jānato (2): জানে এমন. jānato: of one who knows
- vusitaṃ (2): উদযাপিত. vusitaṃ brahmacariyaṃ: the holy life has been lived
- nāparaṃ (2): এর পরে আর কিছু নেই. nāparaṃ itthattāya
- suto (2): শ্রুত. learned
- sīsaṃ (2): শীর্ষ. top
- abhirūpā (2): রূপবতী. beautiful (girl)
- kumārī (2): কুমারী. girl
- pāsādikā (2): মনোরমা. pleasing (woman); PI123 প্রাসাদ is another word
- dassanīyā (2): দর্শনীয়া. good to look at
- asukasmiṃ (2): অমুক. such-and-such
- gāme (2): গ্রামে. in a village
- abhinipajjati (2): জড়িয়ে শোয়. lies down beside
- abhinisīdati (2): জড়িয়ে বসে. sits down beside
- ajjhottharati (2): জাপটে ধরে. embraces
- piṇḍa (2): পিণ্ড. lump of alms food
- navanītaṃ (2): নবনী. fresh butter
- momūhattā (2): অতিমূঢ়তার কারণে. as momūho
- gavā (2): গাভী থেকে. from a cow
- maṇḍo (2): মণ্ড. sappimaṇḍa ঘৃতমণ্ড
- dadhi (2): দই. curd
- pakato (2): স্বভাবগত. pakato: by nature
- appa (2): অল্প. little; PI123 অপ্রমাণ is another word
- ummādā (2): উন্মাদনার কারণে. through madness
- vaṇṇitaṃ (2): প্রশংসিত. praised
- sallekhaṃ nissāya (2): সংযমী জীবনের ভিত্তিতে. as sallekha
- abbhokāsikā (2): খোলা আকাশবাসী. dhutaṅga name
- bhattikā (2): ভোজী. pacchābhattika
- mūlikā (2): বৃক্ষমূলবাসী. rukkhamūlikā: tree-root dwellers
- nesajjikā (2): নৈষদ্যিক. sitters (dhutaṅga)
- santhatikā (2): যথাসংস্থতিক. yathāsanthatikā (dhutaṅga)
- paṃsukūlikā (2): পাংশুকূলিক. rag-robe wearers (dhutaṅga)
- khalu (2): অবশ্যই. khalu: indeed
- āsanikā (2): এক-আসনিক. ekāsanikā (dhutaṅga)
- karo (2): কর. compound final
- pāramiṃ (2): পারমী. perfection
- anusañceteti (2): চিন্তা করে. anusañceteti
- anurakkhati (2): রক্ষা করে. anurakkhati; kept apart from anurakkhaṇā অনুরক্ষণ by verb form
- ādariyaṃ (2): সমাদর. as ādariyatā
- anuññātaṃ (2): অনুমোদিত. permitted
- bhagavatā (2): ভগবানের দ্বারা. by the Blessed One
- sammodati (2): সম্মত হয়. agrees
- sandhiyati (2): মিলে যায়. fits together
- saṃsandati (2): সামঞ্জস্যপূর্ণ হয়. accords
- dukkhasamphassatāya (2): দুঃখস্পর্শের কারণে. as samphasso
- saṅkāra (2): আবর্জনা. refuse; PI123 গণনা is another word
- vaṇṇavantaṃ (2): বর্ণবান. of good colour
- suvaṇṇatāya (2): সুবর্ণতার কারণে. beauty of colour
- karaṇḍake (2): পেটিকায়. casket
- sukhasamphassatāya (2): সুখস্পর্শের কারণে. pleasant to the touch
- aññatra (2): ছাড়া. apart from
- puggalo vassitā (2): বর্ষণকারী ব্যক্তি. cloud simile
- puggalo vasitā (2): বাসকারী ব্যক্তি. vasitā: one who lives (in burrow)
- abhinibbattati (2): জন্মগ্রহণ করে. abhinibbattati; kept apart from uppajjati উৎপন্ন হয়
- uṭṭhahato (2): উদ্যম করে. uṭṭhahato: of one who rises up
- ghaṭato (2): চেষ্টা করে. ghaṭato: of one who strives
- kāṇo (2): কানা. one-eyed
- rathakāra (2): রথকার. chariot maker
- acchādo (2): আচ্ছাদন. clothing
- kuṇī (2): নুলো. crippled arm
- dassanīyo (2): দর্শনীয়. good to look at
- pāsādiko (2): মনোরম. pleasing
- abhirūpo (2): রূপবান. handsome
- nesāda (2): নিষাদ. hunter
- khañjo (2): খোঁড়া. lame
- vuttike (2): জীবিকাধারী. vuttika
- caṇḍāla (2): চণ্ডাল. outcaste
- pakkhahato (2): পক্ষাঘাতগ্রস্ত. paralysed
- dalidde (2): দরিদ্র. poor
- pukkusa (2): পুক্কুস. scavenger caste
- aḍḍhe (2): ধনী. rich
- ābādho (2): রোগ. illness
- okoṭimako (2): বেঁটে. dwarfish
- duddasiko (2): দেখতে কুৎসিত. ugly
- puggalo uṇṇatoṇato (2): উন্নত-উন্নত ব্যক্তি. uṇṇatuṇṇato; TPS উন্নতোন্নত
- puggalo oṇatoṇato (2): অবনত-অবনত ব্যক্তি. oṇatoṇato; TPS অবনতাবনত
- kalyāṇadhammā (2): কল্যাণ-স্বভাব. as kalyāṇadhammo
- sīlavatī (2): শীলবতী. virtuous (woman)
- sāṇāni (2): শণের বস্ত্র. sāṇa: hemp cloth; kept apart from potthaka
- dattīhi (2): হাতায়. dattī: ladle
- tajjitā (2): ভীত-সন্ত্রস্ত. menaced; PI123 তদুৎপন্ন is tajja
- āgāraṃ (2): গৃহ. house
- seyyaṃ kappeti (2): শয়ন করে. seyyaṃ kappeti: makes his bed
- parivaṭṭaṃ (2): আত্মীয়মণ্ডলী. ñātiparivaṭṭa
- bhogakkhandhaṃ (2): ধনরাশি. bhogakkhandha
- anagāriyaṃ (2): অনাগারিকতা. homelessness
- kāsāyāni (2): কাষায় বস্ত্র. saffron robes
- āpatho (2): পথ. open way; PI123 আপত্তি is another word
- nihita (2): নিহিত. nihitadaṇḍo: with the rod laid aside
- akkhātā (2): বর্ণনাকারী. one who reports
- kucchi (2): পেট. belly
- anavajja (2): নির্দোষ. as anavajje
- ḍeti (2): ওড়ে. ḍeti: flies
- parimukhaṃ (2): সামনে. parimukhaṃ satiṃ upaṭṭhapetvā
- saṃvaṭṭa (2): সংবর্ত. world contraction; PI123 সংবর is restraint
- pubbenivāsa (2): পূর্বনিবাস. past lives
- anussarati (2): অনুস্মরণ করে. recollects
- suvaṇṇe (2): সুবর্ণ. of good colour
- atikkanta (2): অতিক্রান্ত. surpassing; kept apart from tiṇṇa উত্তীর্ণ
- upapajjamāne (2): উৎপন্ন হতে থাকা. being reborn
- upavādakā (2): নিন্দুক. revilers
- paṭivinodetvā (2): দূর করে. having dispelled
- puggalo datvā (2): দিয়ে ব্যক্তি. as datvā
- vijayasmiṃ (2): বিজয়ে. in victory
- patigādha (2): পায়ের তলায় মাটি পাওয়া. patigādhappatto: one who has found a footing
- puggalo nimuggo (2): ডুবে থাকা ব্যক্তি. as nimuggo
- bhayūparato (2): ভয়ে-বিরত. added: name
- abhayūparato (2): নির্ভয়ে-বিরত. added: name
- bhabbāgamano (2): অগ্রগমন-যোগ্য. added: name
- abhabbāgamano (2): অগ্রগমন-অযোগ্য. added: name
- avakkanti (1): অবক্রান্তি. entry
- janā (1): জন. people
- uparatā (1): উপরত. as uparato
- uḍḍayhana (1): দগ্ধ হওয়া. uḍḍayhanavelā: the time of the aeon's burning up
- sacchikaroti (1): সাক্ষাৎ করে. realises; PI123 sacchikiriyā সাক্ষাৎকরণ
- mānuse (1): মানুষের. human
- khattuṃ (1): বার. sattakkhattuṃ: seven times
- pattaṃ (1): প্রাপ্ত. having reached; PI123 পাতা is 'leaves'
- kālakiriyaṃ (1): মৃত্যু. kālakiriyaṃ: death
- atikkamitvā (1): অতিক্রম করে. having passed beyond
- atappaṃ (1): অতপ্প. Pure Abode name
- avihā (1): অবিহ. Pure Abode name
- sudassaṃ (1): সুদর্শ. Pure Abode name
- tanubhāvāya (1): ক্ষীণ হওয়ার জন্য. tanubhāvāya; as tanuttā ক্ষীণতা
- tanubhūtā (1): ক্ষীণ. tanubhūtā
- parikkhattattā (1): ধূর্ত আচরণের কারণে. as pārikkhattiyaṃ ধূর্ততা
- saṅgāhaṇā (1): একত্রকরণ. saṅgāhaṇā: holding together
- pekkhaṇā (1): প্রেক্ষণ. pekkhaṇā
- paccakkha (1): প্রত্যক্ষ. direct
- cintetabbā (1): চিন্তনীয়. to be thought of
- siddhi (1): সিদ্ধি. success
- tittha (1): তীর্থ. ford, creed; PI123 তিক্ত is 'bitter'
- patho (1): পথ. way; PI123 পৃথিবী is another word
- paṭiggāho (1): প্রতিগ্রহণ. paṭiggāho
- ku (1): কু. prefix ku- (kummagga)
- Katamo pugalo (1): কোন ব্যক্তি. slip for puggalo in the source, rendered as meant
- pugalo (1): ব্যক্তি. slip for puggalo, rendered as meant
- parikkhattatā (1): ধূর্ত আচরণ. parikkhattatā; sāṭheyya synonym list
- cāgavanto (1): ত্যাগী. cāgavanto: generous
- anavajjatā (1): নির্দোষতা. as anavajja নির্দোষ
- yātrā (1): জীবনযাত্রা. yātrā: maintenance
- purāṇaṃ (1): পুরোনো. old (feeling)
- vedī (1): বেদী. compound final (tevijja context)
- kata (1): কৃত. what was done
- kataññū (1): কৃতজ্ঞ. grateful
- paṭippassaddhā (1): প্রশমিত. paṭippassaddhā; kept apart from passaddhi প্রশান্তি
- dhamma savaṇāya (1): ধর্মশ্রবণের জন্য. as dhammassavaṇāya
- upaṭṭhātabbā (1): সেবা করা উচিত. upaṭṭhātabbā
- upaṭṭhāko (1): সেবক. as upaṭṭhākaṃ
- aññesaṃ (1): অন্যদের. of others
- puggalo okkamati (1): ব্যক্তি প্রবেশ করে. as okkamati
- gilāno vuṭṭhāti (1): রোগী সেরে ওঠে. as gilāno
- desetabbo (1): দেশনা করা উচিত. as desenti
- bho (1): ভো. vocative particle bho
- pemaniyā (1): প্রীতিকর. pemaniyā (speech)
- assavanoti (1): পুঁজ ঝরায়. as āsavaṃ deti (variant spelling)
- kathalena (1): খোলামকুচি দিয়ে. as kaṭhalāya (variant spelling)
- antarikāya (1): মধ্যে. antarikāya
- timisāya (1): অন্ধকারে. timisāya: in darkness
- abhejjaṃ (1): অভেদ্য. unbreakable
- natthi kiñci (1): কিছুই নেই. there is nothing
- pāsāṇo (1): পাষাণ. rock; PI123 প্রাসাদ is another word
- nikujjo (1): উপুড়. nikujjo: turned upside down; as avakujja
- nikkujjo (1): উপুড়. variant spelling of nikujjo
- satisammosā (1): স্মৃতিভ্রংশের কারণে. through lapse of mindfulness
- khajjakāni (1): খাবার. khajjaka: snacks
- badarā (1): কুল. jujube fruit
- vuṭṭhahanto (1): উঠে. rising up
- taṇḍulā (1): চাল. rice grains
- ākiṇṇāni (1): ছড়ানো. scattered
- tilā (1): তিল. sesame
- pakireyya (1): ছড়িয়ে ফেলে. might scatter
- modakā (1): মোদক. sweetmeats
- ukkujjo (1): উপুড় নয়. ukkujjo: upright; 'no X' written X নয়
- kupito (1): কুপিত. as kuppati কুপিত হয়
- chaḍḍenti (1): ফেলে দেয়. throw away
- potthakā (1): শণের কাপড়. as potthaka
- bālassa (1): মূর্খের. of a fool
- kūṭe (1): স্তূপে. on a heap
- abyattassa (1): অদক্ষের. of the incompetent
- jiṇṇo (1): জীর্ণ. worn out
- ukkhali (1): হাঁড়ি. pot
- parimajjanaṃ (1): মোছার কাপড়. wiping cloth
- ukkhipati (1): তোলে. lifts
- nicchāreti (1): বের করে. takes out
- sameti (1): মিলে যায়. as sandhiyati
- ādheyyaṃ (1): গ্রহণযোগ্য. ādheyyaṃ
- nikkhipanti (1): রাখে. put down
- jiṇṇaṃ (1): জীর্ণ. as jiṇṇo
- appasaddā (1): নিঃশব্দ. quiet
- ṭīkāya (1): টীকায়. commentary reference
- āyasmanto (1): আয়ুষ্মানগণ. as āyasmato
- paliveṭhanaṃ (1): মোড়ক. wrapping
- pākaṭa (1): প্রকট. obvious
- vibbhanta (1): বিভ্রান্ত. confused
- anukampā (1): অনুকম্পা. sympathy
- kathā (1): কথা. talk
- adhiko (1): অধিক. surpassing
- ḍaṃsati (1): দংশন করে. bites
- makkheti (1): লেপে দেয়. besmears; PI123 ম্রক্ষ is the noun
- ahi (1): সাপ. snake
- paribhāseyya (1): গালি দেয়. reviles; kept apart from akkosati
- alātaṃ (1): জ্বলন্ত কাঠ. firebrand
- gūthakūpo (1): বিষ্ঠাকূপ. cesspit; as gūtha বিষ্ঠা
- ciṭiciṭāyati (1): চিটচিট শব্দ করে. crackles
- cicciṭāyati (1): চিটচিট শব্দ করে. variant of ciṭiciṭāyati
- aruko (1): ক্ষত. wound; aruka as সাধারণ word here
- tinduka (1): তিন্দুক. tinduka tree
- paripūrakārino (1): পূর্ণ পালনকারী. as paripūrakārī
- avacara (1): অবচর. kāmāvacara etc.
- samā (1): সম. samā
- velāya (1): বেলায়. at the time
- udāhaṭa (1): উদাহৃত. stated
- vitthārena (1): বিস্তারিতভাবে. in detail
- vibhajiyamāne (1): বিভক্ত করে ব্যাখ্যা করা হলে. when analysed
- paripucchato (1): প্রশ্ন করে. of one who asks
- sevato (1): সঙ্গ করে. approved family of sevitabbo: kalyāṇamitte sevato (4-150)
- payirupāsato (1): সান্নিধ্যে থাকে. as payirupāsitabbo
- uddesato (1): উদ্দেশ থেকে. as uddeso
- karoto (1): করে. of one who does
- suṇato (1): শোনে. as suṇāti
- dhārayato (1): ধারণ করে. of one who retains
- vācayato (1): পড়ায়. of one who recites
- sahitaṃ (1): সংগত. sahitaṃ: coherent
- asahitassa (1): অসংগতের. asahita: incoherent
- asahitaṃ (1): অসংগত. incoherent
- vaṇṇī (1): বর্ণী. compound final
- vaṇṇi (1): বর্ণী. compound final
- pakka (1): পাকা. ripe; as puggalo pakko
- gambhīra (1): গভীর. as gambhīro
- caṇḍo (1): হিংস্র. fierce (ox)
- puggalo caṇḍo (1): হিংস্র ব্যক্তি. as the parts
- āgata (1): আগত. come
- ghora (1): ঘোর. deadly (poison)
- viso (1): বিষ. poison; PI123 শুষ্ক is another word
- puggalo titthiyānaṃ vaṇṇaṃ bhāsati (1): ব্যক্তি তীর্থিকদের প্রশংসা বলে. as the parts
- veyyākaraṇāya (1): ব্যাখ্যার জন্য. for answering
- vasa (1): বশ. vasa
- vattī (1): বর্তী. vasavattī বশবর্তী
- vena (1): বেণ. bamboo worker caste
- seyyā (1): শয্যা. place to lie down
- pāna (1): পানীয়. drink
- anna (1): অন্ন. food
- bahu (1): বহু. many
- upakaraṇe (1): উপকরণে. in means
- sāro parivāro (1): সারময় পরিবার. sāro parivāro: with a solid retinue
- puggalo sāro parivāro (1): সারময় পরিবারের ব্যক্তি. as the parts
- puggalo pheggu parivāro (1): অসার পরিবারের ব্যক্তি. as pheggu
- pheggu parivāro (1): অসার পরিবার. as pheggu
- pariṇāhaṃ (1): পরিধি. girth
- vaṇṇahārikāya (1): গুণকীর্তনে. vaṇṇahārikā
- ārohaṃ (1): উচ্চতা. height
- vaṇṇanāya (1): বর্ণনায়. describing
- saṇṭhānaṃ (1): আকৃতি. shape
- thomanāya (1): স্তবে. thomanā: eulogy
- dukkara (1): দুষ্কর. difficult to do
- kārikaṃ (1): কারিকা. kārikaṃ
- vividhaṃ (1): নানা প্রকার. various
- sādiyati (1): গ্রহণ করে. consents to
- vāḷa (1): বাল. vāḷakambala: hair blanket
- tirīṭāni (1): গাছের ছাল. tirīṭa: bark cloth
- orohana (1): নামা. orohana
- apassayiko (1): ঠেস দেওয়া. apassayiko: one who lies on thorns
- kambalaṃ (1): কম্বল. blanket
- kaḷopi (1): হাতা. kaḷopi: basket / dish
- kaṇa (1): কুঁড়ো. rice dust
- abhihaṭaṃ (1): এনে দেওয়া. brought to him
- saṅkittīsu (1): সমবায়ী ভোজে. saṅkittīsu: at a communal meal
- chava (1): চামড়া. chava
- pivati (1): পান করে. drinks
- maya (1): ময়. compound final -maya
- bhuñjamānānaṃ (1): আহাররতদের. of those eating
- sāya (1): সন্ধ্যা. evening
- pavatta (1): পতিত. pavattaphala: fallen fruit
- thusodakaṃ (1): তুষের জল. husk water
- vāka (1): গাছের আঁশ. vāka
- macchaṃ (1): মাছ. fish; PI123 মাৎসর্য is another word
- pariyāya (1): পর্যায়. regular turn
- makkhikā (1): মাছি. flies; PI123 ম্রক্ষ is another word
- piññāka (1): খইল. oilcake
- tiṇa (1): ঘাস. grass
- sāka (1): শাক. vegetables
- hattha (1): হাত. hand
- kūlāni (1): তীর. kūla
- dattiyā (1): হাতায়. as dattīhi
- daddula (1): দদ্দুল চাল. kind of grain
- nimantanaṃ (1): নিমন্ত্রণ. invitation
- kusa (1): কুশ. kusa grass
- apalekhano (1): লেহনকারী. hatthāpalekhano: hand-licker
- sāmāka (1): শ্যামাক. millet
- masāṇāni (1): শণমিশ্রিত বস্ত্র. masāṇa
- haṭa (1): আনা. abhihaṭa
- acelako (1): অচেলক. naked ascetic
- pāyamānāya (1): স্তন্যদায়িনীর. suckling woman
- ekāhikaṃ (1): একদিন অন্তর. every other day
- ulūka (1): পেঁচা. owl
- musala (1): মুষল. pestle
- kumbhi (1): কুম্ভি. pot (kumbhimukha)
- gabbhiniyā (1): গর্ভবতীর. pregnant woman
- locako (1): লোমোৎপাটনকারী. kesamassulocako
- locana (1): লোমোৎপাটন. kesamassulocana
- paṃsukūlāni (1): পাংশুকূল. as paṃsukūlikā
- paṭikkhitto (1): প্রত্যাখ্যাত. refused
- nīvāra (1): নীবার. wild rice
- paṃsu (1): ধুলা. paṃsu
- ācāma (1): ভাতের মাড়. ācāma
- phalaka (1): তক্তা. wooden boards
- dussāni (1): কাপড়. cloth (dussa)
- āsana (1): আসন. seat
- uddissa (1): উদ্দেশ করে. uddissa: on account of
- ukkuṭiko (1): উবু হয়ে বসা ব্যক্তি. ukkuṭiko
- ukkuṭika (1): উবু হয়ে বসা. ukkuṭika
- ubbhaṭṭhako (1): দণ্ডায়মান. ubbhaṭṭhako: one who stands
- khipaṃ (1): টুকরো. pieces
- saṇḍasaṇḍacārinī (1): দলে দলে চরে বেড়ানো. saṇḍasaṇḍacārinī
- kaṇṭaka (1): কাঁটা. thorn
- tatiyakaṃ (1): তিনবার. tatiyakaṃ
- ulukapakkhampi (1): পেঁচার পালক. ulūkapakkha
- upaṭṭhito (1): উপস্থিত. as upaṭṭhita
- sākuṇiko (1): পাখি শিকারি. fowler
- orabbhiko (1): মেষঘাতক. sheep butcher
- kurūra (1): নিষ্ঠুর কর্মকারী. kurūrakammanta
- māgaviko (1): মৃগ শিকারি. deer hunter
- macchaghātako (1): মৎস্যঘাতক. fisherman
- luddo (1): ব্যাধ. hunter
- bandhanāgāriko (1): কারারক্ষী. jailer
- kammantā (1): কর্মকাণ্ড. as kammanto
- sūkariko (1): শূকরঘাতক. pig butcher
- coro (1): চোর. thief
- cora (1): চোর. compound member
- anantarahitāya (1): খোলা. anantarahitāya: bare (ground)
- brāhmaṇena purohitena (1): ব্রাহ্মণ পুরোহিতের সঙ্গে. as the parts
- kārāpetvā (1): করিয়ে. having had made
- vacchatarā (1): বকনা বাছুর. young bulls (vacchatarā)
- usabhā (1): ষাঁড়. bulls
- vacchāya (1): বাছুরের. calf
- narassa (1): মানুষের. man
- gāviyā (1): গাভীর. cow
- miga (1): মৃগ. deer
- puratthimena (1): পূর্ব দিকে. eastward
- pavisati (1): প্রবেশ করে. enters
- aggiṃ (1): অগ্নি. fire
- ajā (1): ছাগল. goats
- dabbhā (1): কুশ ঘাস. dabbha grass
- muddhāvasitto (1): অভিষিক্ত. muddhāvasitto: consecrated
- vacchatariyo (1): বকনা. heifers
- purohito yāpeti (1): পুরোহিত যাপন করে. purohito … yāpeti
- visāṇena (1): শিং দিয়ে. with a horn
- assā (1): ঘোড়া. horses
- majjhima (1): মজ্ঝিম. collection title, as majjhimanikāye মজ্ঝিমনিকায়ে
- majjhimanikāye (1): মজ্ঝিমনিকায়ে. collection name
- potthake (1): পুস্তকে. in a manuscript
- yūpa (1): যূপ. sacrificial post
- purohitena (1): পুরোহিতের সঙ্গে. with the chaplain
- mahesiyā (1): মহিষীর. chief queen
- urabbhā (1): মেষ. rams
- khara (1): খুর. khura / khara
- yañña (1): যজ্ঞ. sacrifice
- sandha (1): সন্ধ. fragment
- kaṇḍuvamāno (1): চুলকাতে চুলকাতে. scratching
- pessā (1): ভৃত্য. servants
- sīhaḷa (1): সিংহলি. Sri Lankan edition
- dāsā (1): দাস. slaves
- abbhañjitvā (1): তেল মেখে. having anointed
- barihisa (1): বর্হিষ. sacrificial grass
- upalittāya (1): লেপা. smeared
- parikammāni (1): প্রস্তুতি. preparations
- mahāsālo (1): মহাধনী. as mahāsāla
- rudamānā (1): কাঁদতে কাঁদতে. weeping
- kammakarā (1): কর্মচারী. workers
- abbhokāso (1): খোলা আকাশ. as abbhokāsaṃ
- caraṇa (1): চরণ. vijjācaraṇa বিদ্যাচরণ
- sambādho (1): সংকীর্ণ. sambādho: crowded
- sukaraṃ (1): সহজ. easy
- pabbajjā (1): প্রব্রজ্যা. going forth
- pajaṃ (1): প্রজা. generation (pajaṃ)
- deva (1): দেব. gods
- sārathi (1): সারথি. charioteer
- agāraṃ (1): গৃহ. house
- ghara (1): ঘর. house
- vidū (1): বিদ. lokavidū
- ajjhāvasatā (1): গৃহে বাসকারী. ajjhāvasatā
- likhitaṃ (1): লিখিত. polished (as a conch)
- pakāseti (1): প্রকাশ করে. as pakāsenti
- putto (1): পুত্র. son
- deseti (1): দেশনা করে. as desenti
- damma (1): দম্য. purisadamma
- sugato (1): সুগত. epithet of the Buddha
- pemanīyā (1): প্রীতিকর. as pemaniyā
- ārā (1): দূরে. ārā
- lajjī (1): লজ্জাশীল. lajjī; kept apart from hiri লজ্জা
- karaṇiṃ (1): কারিণী. producing
- visaṃvādako (1): প্রতারক. visaṃvādako
- pariyantavatiṃ (1): পরিমিত. pariyantavatiṃ: measured (speech)
- ārāmo (1): আনন্দী. samaggārāmo; kept apart from ārāmaṃ বিহার
- bhinnānaṃ (1): বিভক্তদের. of the divided
- pāṭikaṅkhī (1): প্রত্যাশী. pāṭikaṅkhī
- athenena (1): চুরি না করে. 'no X' written X না করে
- methunā (1): মৈথুন থেকে. from sexual intercourse
- atipātaṃ (1): হত্যা. atipāta
- dayāpanno (1): দয়াপন্ন. compassionate
- rato (1): রত. delighting
- sucibhūtena (1): শুচিভূত. pure
- sāpadesaṃ (1): যুক্তিসহ. sāpadesaṃ: reasoned
- paccayiko (1): নির্ভরযোগ্য. dependable
- sandhātā (1): মিলনকারী. sandhātā: reconciler
- daṇḍo (1): দণ্ড. rod
- nidhānavatiṃ (1): মূল্যবান. nidhānavatiṃ: worth treasuring
- abrahmacariyaṃ (1): অব্রহ্মচর্য. unchastity; a fixed term
- gāma (1): গ্রাম. village
- sayanā (1): শয়ন. couches
- bandhana (1): বন্ধন. tying up
- ukkoṭana (1): উৎকোচ. bribery
- kūṭa (1): কূট. false
- kukkuṭa (1): মোরগ. fowl
- sāci (1): কুটিল. sāci: crooked
- samārambhā (1): সমারম্ভ থেকে. from damaging
- nacca (1): নৃত্য. dancing
- vañcana (1): প্রবঞ্চনা. as vañcanā
- hatthi (1): হাতি. elephant
- dūteyya (1): দৌত্য. errands
- dāsi (1): দাসী. female slave
- kumārikā (1): কুমারী. as kumārī
- aja (1): ছাগল. goat
- viparāmosa (1): ডাকাতি. viparāmosa
- vadha (1): বধ. killing
- mahā (1): মহা. great
- dāsa (1): দাস. slave
- vaḷava (1): ঘোড়া. horse (vaḷavā mare)
- pahiṇa (1): প্রেরণ. pahiṇagamana
- kaṃsa (1): কাংস. bronze (measure)
- sūkara (1): শূকর. pig
- ālopa (1): গ্রাস. mouthful
- āmaka (1): কাঁচা. raw
- bīja (1): বীজ. germ, plant stock
- visūka (1): বিসূক. shows
- sahasākārā (1): বলপ্রয়োগ. sahasākārā: violence
- tulā (1): তুলা. scales
- chedana (1): ছেদন. cutting
- vikāla (1): বিকাল. wrong time
- sakuṇo (1): পাখি. bird
- bhāro (1): ভার. burden
- samādāya (1): গ্রহণ করে. taking up
- abyāseka (1): অমিশ্রিত. abyāseka: unmixed
- ālokite (1): সামনে তাকানোয়. looking ahead
- samiñjite (1): সংকোচনে. bending (limbs)
- samiñjite pasārite (1): সংকোচনে ও প্রসারণে. as the parts
- patta dhāraṇe (1): পাত্র ধারণে. as patta dhāraṇaṃ
- dhāraṇe (1): ধারণে. bearing (bowl, robe)
- paṭikkante (1): ফিরে আসায়. returning
- uccāra (1): মল. excrement
- pīte (1): পানে. drinking
- asite (1): খাওয়ায়. eating
- abhikkante (1): সামনে যাওয়ায়. going forward
- bhāve (1): ভাবে. tuṇhībhāve
- paṭikkanto (1): ফিরে আসা. returned
- nisinne (1): বসায়. sitting
- bhāsite (1): কথা বলায়. speaking
- pasārite (1): প্রসারণে. stretching
- passāva (1): প্রস্রাব. urine
- jāgarite (1): জাগরণে. waking
- saṅghāṭi dhāraṇe (1): সংঘাটি ধারণে. as saṅghāṭi dhāraṇaṃ
- cīvaradhāraṇe (1): চীবর ধারণে. robe bearing
- udapādiṃ (1): উৎপন্ন হলাম. I arose
- cattālīsaṃ (1): চল্লিশ. forty
- vihārī (1): বিহারী. dwelling
- uddesaṃ (1): উদ্দেশ. as uddeso
- cuti (1): চ্যুতি. death
- upage (1): উপগ. yathākammūpage
- mukhena (1): মুখ দিয়ে. with the mouth
- puggalo paṭisevati (1): ব্যক্তি ভোগ করে. as paṭisevati
- rudamāno (1): কাঁদতে কাঁদতে. weeping
- sakid (1): সকৃৎ. once (sakadāgāmī)
- ovadiyamānā (1): উপদেশ পেয়ে. being exhorted
- jā (1): জ. compound final -ja
- anusāsiyamānā (1): অনুশাসন পেয়ে. being instructed
- pāpuṇanti (1): লাভ করে. reach
- pemo (1): প্রেম. affection
- saddho (1): শ্রদ্ধাবান. confident
- saṃvasati (1): সহবাস করে. lives together
- puggalo deti (1): ব্যক্তি দেয়. as deti
- puggalo deti cīvara (1): ব্যক্তি চীবর দেয়. as the parts
- puggalo saṃvasati (1): ব্যক্তি সহবাস করে. as the parts
- satthambhati (1): অবিচল থাকে. as santhambhati
- ullapati (1): কথা বলে. ullapati: talks to (a woman)
- ullapiyamāno (1): কথা বলা হলে. being talked to
- ujjagghiyamāno (1): উপহাসের হাসি হাসলে. being laughed at
- ujjagghati (1): হাসে. laughs
- ūhasiyamāno (1): ঠাট্টা করা হলে. being joked with
- ūhasati (1): ঠাট্টা করে. jokes
- uppaṇḍiyamāno (1): বিদ্রূপ করা হলে. being mocked
- uppaṇḍeti (1): বিদ্রূপ করে. mocks
- uhasati (1): ঠাট্টা করে. variant of ūhasati
- catuttho puggalo (1): চতুর্থ ব্যক্তি. as the parts
- methunaṃ (1): মৈথুন. sexual intercourse
- viniveṭhetvā (1): ছাড়িয়ে. having extricated
- vinimocetvā (1): মুক্ত করে. having freed
- kāmaṃ (1): যথেচ্ছ. as desired
- eva sosāniko (1): শ্মশানবাসীই. as sosāniko
- pakaraṇaṃ (1): প্রকরণ. treatise
- Kittāvatā khandhānaṃ (1): কতদূর স্কন্ধের. as Kittāvatā
- ettāvatā khandhānaṃ (1): এতদূর স্কন্ধের. as Ettāvatā
- Kittāvatā āyatanānaṃ (1): কতদূর আয়তনের. as Kittāvatā
- ettāvatā āyatanānaṃ (1): এতদূর আয়তনের. as Ettāvatā
- Kittāvatā dhātūnaṃ (1): কতদূর ধাতুর. as Kittāvatā
- ettāvatā dhātūnaṃ (1): এতদূর ধাতুর. as Ettāvatā
- Kittāvatā saccānaṃ (1): কতদূর সত্যের. as Kittāvatā
- ettāvatā saccānaṃ (1): এতদূর সত্যের. as Ettāvatā
- ñassāmi (1): জানব. I shall know
- Kittāvatā puggalānaṃ (1): কতদূর ব্যক্তির. as Kittāvatā
- citto puggalo (1): চিত্তের ব্যক্তি. as -citto
- pañño puggalo (1): প্রজ্ঞার ব্যক্তি. as -pañño
- ṭhitatto puggalo (1): স্থিতচিত্ত ব্যক্তি. ṭhitatto
- āgāmī (1): আগামী. compound final
- paṭigādha (1): পায়ের তলায় মাটি. as patigādha
- Dasa puggalā (1): দশ ব্যক্তি. ten individuals

## Changed after the sample (user approved 2026-12-20)

- saṃvāsena: সহবাসের দ্বারা → একসঙ্গে বসবাসের দ্বারা (সহবাস can read as sexual).
- khalu → khalupacchābhattika: পরবর্তী-ভোজন-প্রত্যাখ্যানকারী (one who refuses food offered after finishing his meal).
- New LOCKED sha256: `a2b793b99ddc83043d9eabac81dc8b3638c3093e26ff1ab950c2719d8a7670b3`

## Changed after the review (user approved 2026-12-20)

The decision list `0-INBOX/temp/pipeline/pi-4-bn/decisions-pi-4-bengali.md`, section T, approved by the user on 2026-12-20 ("Yes, as recommended"): the T items that change a term (T1 to T19, T21 to T39) and the termbase-only items (T44 to T59); T20 and T40 to T43 kept. Every changed line, old and new: `0-INBOX/temp/pipeline/pi-4-bn/decide/termbase-changes.md` (made by `decide/tb_edit.py`). Three lines follow from an item's change although the list names only the compound: anussutesu (T21, only in ananussutesu), laddhaṃ (T31, only in laddhaṃ laddhaṃ), āgāraṃ (T18, only in sandhāgāraṃ). Renderings, old → new:

- T1: eḷaka: ছাগল; ছাগল → চৌকাঠ; ছাগল.
- T2: haṭa: আনা → গাছের আঠা.
- T3: chava: চামড়া → শব.
- T4: daddula: দদ্দুল চাল → দদ্দুল.
- T5: kaḷopi: হাতা → ঝুড়ি; kumbhi: কুম্ভি → হাঁড়ি.
- T6: vacchatarā: বকনা বাছুর → এঁড়ে বাছুর.
- T7: haññati: নিহত হয় → পর্যুদস্ত হয়.
- T8: āmisa: আমিষ → লাভ.
- T9: vuccamāno: বললে → বলা হলে.
- T10: madāya: মদ → মত্ততা.
- T11: sampajāno: সম্প্রজ্ঞাত → সম্প্রজ্ঞানী; asampajāno: added, অসম্প্রজ্ঞানী.
- T12: paṭibhāno: প্রতিভাণ → প্রতিভান.
- T13: locako: লোমোৎপাটনকারী → উৎপাটনকারী; locana: লোমোৎপাটন → উৎপাটন.
- T14: ummādā: উন্মাদনার কারণে → উন্মত্ততার কারণে.
- T15: adhimuccitā: অধিমুক্ত হয়ে → বিশ্বাস করে বসে.
- T16: kārikaṃ: কারিকা → কৃচ্ছ্রসাধন.
- T17: ālopa: গ্রাস → লুণ্ঠন.
- T18: sandha: সন্ধ → যজ্ঞশালা; āgāraṃ: গৃহ → শালা.
- T19: khāyite: খাদিত → চর্বণ.
- T21: ananussutesu dhammesu: অশ্রুতপূর্ব ধর্মে → অশ্রুত ধর্মে; anussutesu: শ্রুতপূর্ব → শ্রুত.
- T22: āgantā: আগমনকারী → ফিরে আসে; anāgantā: added, ফিরে আসে না.
- T23: asappurisataro: অসৎপুরুষের চেয়েও অসৎপুরুষ → অসৎপুরুষের চেয়ে অধিকতর অসৎপুরুষ; sappurisataro: added, সৎপুরুষের চেয়ে অধিকতর সৎপুরুষ.
- T24: sahita: সঙ্গত → সংগত.
- T25: vaṇṇī: বর্ণী → রঙের; vaṇṇi: বর্ণী → রঙের.
- T26: lolo: লোল → চঞ্চল; puggalo lolo: লোল ব্যক্তি → চঞ্চল ব্যক্তি.
- T27: ārāmo: আনন্দী → প্রিয়; nandī: নন্দি → আনন্দিত.
- T28: ujjagghiyamāno: উপহাসের হাসি হাসলে → উপহাস করা হলে.
- T29: puṭṭho: জিজ্ঞাসিত → জিজ্ঞাসা করা হলে.
- T30: uddesato: উদ্দেশ থেকে → পাঠ শিখে.
- T31: laddhaṃ laddhaṃ: যা যা লব্ধ → যা যা পায়; laddhaṃ: লব্ধ → যা পায়.
- T32: pāpikaṃ: পাপী → পাপ.
- T33: bhogaṃ: ভোগ → সম্পদ.
- T34: ukkhipati: তোলে → বের করে দেয়.
- T35: nāma: এমনকি → এমনকি; কিনা.
- T36: bho: ভো → হে.
- T37: ukkujjo: উপুড় নয় → সোজা করে রাখা.
- T38: upāyāsa: হতাশা → ক্ষোভ.
- T39: pathavi: পৃথিবী → মাটি.
- T44: vāḷa: বাল → পশুলোম.
- T45: vuṭṭhāti: সেরে ওঠে → সেরে ওঠে; উত্থিত হয়.
- T46: saṃvasati: সহবাস করে → একসঙ্গে বসবাস করে; puggalo saṃvasati: ব্যক্তি সহবাস করে → ব্যক্তি একসঙ্গে বসবাস করে.
- T47: tatra: সেখানে → সেখানে; তন্মধ্যে.
- T48: dovacassāyaṃ: এটি অবাধ্যতা → অবাধ্য হওয়ার ভাব; sovacassāyaṃ: এটি বাধ্যতা → বাধ্য হওয়ার ভাব.
- T49: sataṃ: শত → শত; আমাদের মধ্যে.
- T50: uttamo: শ্রেষ্ঠ → উত্তম; pavaro: উত্তম → প্রবর; pāmokkho: added, প্রমুখ.
- T51: pakato: স্বভাবগত → ইচ্ছা-অভিভূত.
- T52: nissāya: আশ্রয় করে → ভিত্তিতে.
- T53: cicciṭāyati: চিটচিট শব্দ করে → চিড়চিড় করে.
- T54: dubbaṇṇatāya: দুর্বর্ণতার কারণে → এটি তার দুর্বর্ণতা; dukkhasamphassatāya: দুঃখস্পর্শের কারণে → এটি তার দুঃখ-সংস্পর্শতা; suvaṇṇatāya: সুবর্ণতার কারণে → এটি তার সুবর্ণতা; sukhasamphassatāya: সুখস্পর্শের কারণে → এটি তার সুখ-সংস্পর্শতা; appagghatāya: added, এটি তার অল্পমূল্যতা; mahagghatāya: added, এটি তার মহামূল্যতা.
- T55: aruko: ক্ষত → দুষ্ট ব্রণ.
- T56: itthī: স্ত্রী → স্ত্রীলোক.
- T57: pharusaṃ: রুক্ষ → কর্কশ.
- T58: abhinibbattati: জন্মগ্রহণ করে → জন্মগ্রহণ করে; জীবিকা উৎপন্ন হয়.
- T59: purohito yāpeti: পুরোহিত যাপন করে (marked: the chaplain subsists (phrase, not used in pi-4, the text has yāpeti বজায় রাখে in every place)); vūpasanta: শমিত (marked: stilled (participle, not used in pi-4, the text has vūpasantacitto শান্তচিত্ত)); vigata: বিগত (marked: departed, removed (compound member, not used in vigatābhijjhena cetasā, where the phrase entry stands)); hāyati no vaḍḍhati: হ্রাস পায়, বৃদ্ধি পায় না (marked: decreases and does not increase (phrase, not used in this form, the text has হ্রাসও পায় না, বৃদ্ধিও পায় না for neva hāyati no vaḍḍhati)); sāyatatiyakaṃ: added, সন্ধ্যাসহ দিনে তিনবার; sambhajanā: added, সম্ভজনা; loka: added, জগৎ; kālena kālaṃ: added, কালে কালে; kalyāṇo: added, কল্যাণময়; mattaso kārī: added, পরিমিত পালনকারী; ahiriko: added, নির্লজ্জ; anottappī: added, পাপে নির্ভয়; aguttadvāro: added, অগুপ্তদ্বার; amattaññū: added, অমাত্রাজ্ঞ; upaṭṭhitassati: added, উপস্থিতস্মৃতি; ajjhattasaṃyojano: added, অভ্যন্তরীণ-সংযোজনযুক্ত; bahiddhāsaṃyojano: added, বাহ্যিক-সংযোজনযুক্ত; anupanāhī: added, উপনাহহীন; amakkhī: added, ম্রক্ষহীন; apaḷāsī: added, পর্যাসহীন; asaṭho: added, শঠতাহীন; amāyāvī: added, মায়াহীন; hīnādhimutto: added, হীন-অধিমুক্ত; paṇītādhimutto: added, উত্তম-অধিমুক্ত; nirāso: added, নিরাশ; vigatāso: added, বিগতাশ; gūthabhāṇī: added, বিষ্ঠাভাষী; pupphabhāṇī: added, ফুলভাষী; sarāgo: added, রাগযুক্ত; sadoso: added, দ্বেষযুক্ত; samoho: added, মোহযুক্ত; samāno: added, মানযুক্ত; anusotagāmī: added, অনুস্রোতগামী; paṭisotagāmī: added, প্রতিস্রোতগামী; appassuto: added, অল্পশ্রুত; bahussuto: added, বহুশ্রুত; tecīvarikā: added, ত্রিচীবরিক.
- New LOCKED sha256: `d39d298397a3a9f7b75b1996e8bc2d5470824b9243041a5e82d01f8f5dce301b`
