# pi-6 (Yamaka) Bengali termbase: review

Status: **approved by the user 2026-12-24 («Yes, as recommended») and locked.** All 9 decisions as proposed. After the sample (2026-12-24) six ablative rows name the plane («… থেকে»), and heṭṭhā has two senses (আগে; নিচে); new lock 1afcc8f6….

- Termbase: `AI_translation/bengali/pi-6-pali-bengali-termbase-plain.md` (1,269 keys, CRLF, NFC, most frequent first), sha256 `0bbb0ed634cf1c129c99e2e478125e656ac67568b76a3629a310e9f208f7c440`
- Source of every rendering: `0-INBOX/temp/pipeline/pi-6-bn/termbase-sources.tsv`
- Sentence patterns and short forms: `0-INBOX/temp/pipeline/pi-6-bn/short-forms.md`

## Counts

| | From the word list | Added frame words |
|---|---|---|
| from Bengali pi-1 to pi-5 (OURS) | 544 | 70 |
| new | 582 | 73 |

Most new keys are house words joined, or a house verb in another tense. The new words that really are a choice are items 1 to 9 and the last section. The added frame words (tesaṃ, yattha …, vā pana, no ca, numerals, the editor's instruction words) are not in the word list but cover about a third of the running text. "(no direct equivalent)" in the word list is a marker, not a word, and is left out.

## Decisions for the user (first = proposed)

1. **anusayā bhaṅgā** (162 times; ^6-7-332 «kati anusayā anusenti, kati anusayā nānusenti, kati anusayā bhaṅgā?»): **বিভাজ্য**, "to be divided". The aṭṭhakathā says so: «Kati anusayā bhaṅgāti kati anusayā anusenti nānusentīti evaṃ vibhajitabbāti attho» (`pi-yamaka-atthakatha.md` ^6-152; again ^6-154). The question asks which tendencies must be split into "sometimes lies dormant, sometimes does not", and the answer is always "none". Other choice: ভঙ্গ (TPS), which reads as "broken". Russian has "to be divided" already; the finished English ("dissolved"), Hindi, Marathi and Burmese have "broken", against the commentary. Those are not touched here.
2. **vāra** in headings (every section heading; ^6-2-18-0 «nirodhavāro»): **পর্ব**, "section". Other choice: বার (TPS), which a plain reader takes as "time" or "day".
3. **aggamagga, aggaphala** (522 places; ^6-10-435 «aggamaggasamaṅgī»): **সর্বোচ্চ মার্গ, সর্বোচ্চ ফল**. Other choice: অর্হত্ত্বমার্গ (TPS), clearer but an explanation, since the Pāli says only "highest".
4. **pavatti, pavatte**: heading **প্রবর্তন** (^6-2-18-0), but **জীবনকালে** in the text (380 times; ^6-10-190 «pavatte … cittassa uppādakkhaṇe»: during life, not at rebirth). Other choice: প্রবর্তনে for both (TPS).
5. **sānusaya, niranusaya** (1365 times; ^6-7-88): **অনুশয়যুক্ত, অনুশয়মুক্ত**, so «কামরাগ-অনুশয়ে অনুশয়যুক্ত». Other choice: সানুশয়, নিরনুশয় (TPS).
6. **na vattabbo "pahīno"ti vā** (221 times; ^6-7-275: the tendency was never there, so it cannot be called "abandoned" or "not abandoned"): **বলা যায় না**. Other choice: বলা উচিত নয়, the pi-5 debate wording, which would sound like a rule.
7. **The ten words for "root"** (^6-1-49, once in full, then in chains): মূল, হেতু, নিদান, সম্ভব, **প্রভব**, সমুত্থান, আহার, আলম্বন, প্রত্যয়, সমুদয়. pabhava was উৎপত্তি in pi-1 to pi-3; here উৎপত্তি is uppāda in the whole book, so it needs its own word.
8. **The riddle pairs** «jīvitaṃ jīvitindriyaṃ?» (36), «vacī vacīsaṅkhāro?» (23): **জীবিত, বাক্**, so that both halves share the word. Other choice: জীবন, বাক্য as in pi-5; then the question no longer works.
9. **ekamūla, aññamaññamūla** and their longer forms (chapter 1): **একমূলবিশিষ্ট, পরস্পরমূলবিশিষ্ট**; -mūlaka is একমূলক, পরস্পরমূলক; mūlamūla is একমূলমূলবিশিষ্ট. Other choice: একমূল, পরস্পরমূল (TPS).

## Same word as before, other form or sense

| Pāli | pi-6 | Before | Why |
|---|---|---|---|
| vedanāya; kāmāvacaraṃ, -e; arūpaṃ | বেদনায়; কামাবচরে; অরূপে | বেদনা; কামাবচর; অরূপ | the place "in" or "into" |
| kāmāvacarānaṃ, arūpānaṃ | কামাবচর সত্ত্ব, অরূপ-ভবের সত্ত্ব | কামাবচর, অরূপ | here the beings are meant |
| somanassena, upekkhāya | সৌমনস্যের সঙ্গে, উপেক্ষার সঙ্গে | উপেক্ষা | reborn "with" it |
| aññaṃ | আজ্ঞা | অন্য | final knowledge, beside আজ্ঞা-ইন্দ্রিয় |
| satta | সাত | সত্ত্ব | the numeral |
| yathā … evaṃ | যেভাবে … সেভাবে | যথা, এভাবে | the editor's "just as …, so" |
| upari | পরে | ওপরে | "further on" in the text |
| sātarūpaṃ | সাতরূপ | সুখকর | the play on রূপ needs it (^6-2-26) |
| avasese | অবশিষ্ট | বাদবাকি | one word all through |
| vā pana | আর | অথবা | opens question (খ) |

## Close pairs, kept apart

uppāda উৎপত্তি / samudaya সমুদয় / pabhava প্রভব / upapatti পুনর্জন্ম; nirodha নিরোধ / bhaṅga ভঙ্গ / bhaṅgā (chapter 7) বিভাজ্য; uppajjati উৎপন্ন হয় / upapajjati জন্মগ্রহণ করে; uppannaṃ উৎপন্ন / uppajjamānaṃ উৎপন্ন হতে থাকা; pajahati পরিত্যাগ করে / pahīna প্রহীন; parijānāti পূর্ণরূপে জানে / pariññā পরিজ্ঞা; arūpa অরূপ / arūpāvacara অরূপাবচর; asaññasatta (beings) অসংজ্ঞসত্ত্ব / (realm) অসংজ্ঞসত্ত্ব-লোকে.

Two Pāli words with one Bengali word: paccanīka and paṭiloma, both প্রতিলোম. paṭiloma stands only in chapter 7, where paccanīka does not occur, and both mark the negated questions.

## Every other new word or pattern

| Bengali reason | Keys (first few) | Number |
|---|---|---|
| the Bengali letter in the same place | ca চ; ka ক; ga গ; gha ঘ | 5 |
| as তার (tassa) of pi-4, pi-5 | tesaṃ তাদের | 1 |
| as তার | yassa যার; so সে | 2 |
| the turn inside a split answer | no ca কিন্তু … না | 1 |
| opens question (খ): «আর যার …» | vā pana আর | 1 |
| house verb in the tense of the Pāli | uppajjittha উৎপন্ন হয়েছিল; nirujjhissati নিরুদ্ধ হবে; nirujjhittha নিরুদ্ধ হয়েছিল; uppajjitthāti উৎপন্ন হয়েছিল | 42 |
| points back to yato "where" | tato সেখানে | 1 |
| participle "those who are being ..."; in the sentence: যারা … করছে, তাদের | upapajjantānaṃ জন্মগ্রহণ করছে; cavantānaṃ চ্যুত হচ্ছে; parinibbantānaṃ পরিনির্বাণ লাভ করছে; upapajjantassa জন্মগ্রহণ করছে | 11 |
| the question frame "of whom, where" | yassa yattha যার যেখানে | 1 |
| uppādakkhaṇa উৎপত্তিক্ষণ is the pi-5 word; bhaṅga ভঙ্গ, so ভঙ্গক্ষণ | bhaṅgakkhaṇe ভঙ্গক্ষণে; kusalānaṃ uppādakkhaṇe কুশল ধর্মের উৎপত্তিক্ষণে; akusalānaṃ uppādakkhaṇe অকুশল ধর্মের উৎপত্তিক্ষণে; kusalānaṃ bhaṅgakkhaṇe কুশল ধর্মের ভঙ্গক্ষণে | 7 |
| uppajjati with its negation; the past negative in one word, as spoken Bengali has it | nuppajjati উৎপন্ন হয় না; nuppajjissati উৎপন্ন হবে না; nuppajjittha উৎপন্ন হয়নি; nuppajjatīti উৎপন্ন হয় না | 6 |
| made from house words | asaññasattānaṃ অসংজ্ঞসত্ত্ব; dukkhāya vedanāya দুঃখ বেদনায়; aṭṭhamakañca অষ্টম ব্যক্তি; avasesā khandhā অবশিষ্ট স্কন্ধ | 42 |
| the partner of tato | yato যেখানে | 1 |
| those in their last existence: ভবিক as in সপ্তম-ভবিক of pi-5 | pacchimabhavikānaṃ অন্তিম-ভবিক | 1 |
| "of the others", from añña অন্য | itaresaṃ অন্যদের; itarāsaṃ অন্যদের | 2 |
| anuseti with its negation | nānuseti সুপ্ত থাকে না; nānusenti সুপ্ত থাকে না; nānusetīti সুপ্ত থাকে না; nānusentīti সুপ্ত থাকে না | 4 |
| "free of the tendency"; "no X" is not written with অ- | niranusayo অনুশয়মুক্ত; niranusayā অনুশয়মুক্ত; niranusayoti অনুশয়মুক্ত | 3 |
| instrumental with sānusayo: «কামরাগ-অনুশয়ে অনুশয়যুক্ত» | paṭighānusayena প্রতিঘ-অনুশয়ে; kāmarāgānusayena কামরাগ-অনুশয়ে; mānānusayena মান-অনুশয়ে; vicikicchānusayena সন্দেহ-অনুশয়ে | 7 |
| the negative of প্রহীন; "no X" is not written with অ- | appahīno প্রহীন নয়; appahīnā প্রহীন নয়; appahīnoti প্রহীন নয়; appahīnāti প্রহীন নয় | 4 |
| as দুঃখসত্য, নিরোধসত্য of pi-5 | samudayasaccaṃ সমুদয়সত্য; maggasaccaṃ মার্গসত্য; maggasaccañca মার্গসত্য; samudayasaccañca সমুদয়সত্য | 6 |
| the feelings as places where a tendency lies | dvīsu vedanāsu দুই বেদনায়; tīsu vedanāsu তিন বেদনায় | 2 |
| locative, as a place where a tendency lies | vedanāya বেদনায় | 1 |
| "in the course of a life", said against the moment of rebirth; প্রবর্তনে would not be understood | pavatte জীবনকালে | 1 |
| uppādakkhaṇa উৎপত্তিক্ষণ, bhaṅgakkhaṇa ভঙ্গক্ষণ | cittassa bhaṅgakkhaṇe চিত্তের ভঙ্গক্ষণে; cittassa uppādakkhaṇe চিত্তের উৎপত্তিক্ষণে; pacchimacittassa bhaṅgakkhaṇe অন্তিম চিত্তের ভঙ্গক্ষণে; taṇhāya uppādakkhaṇe তৃষ্ণার উৎপত্তিক্ষণে | 6 |
| the pi-5 text has it; TPS সানুশয় is rare in plain Bengali | sānusayo অনুশয়যুক্ত; sānusayoti অনুশয়যুক্ত; sānusayā অনুশয়যুক্ত | 3 |
| apariyāpanna অন্তর্ভুক্ত নয়, as a place where the question is asked | apariyāpanne অন্তর্ভুক্ত নয় এমন ক্ষেত্রে | 1 |
| -যুক্ত "having", -হীন "without" (house pattern; অ- is not used for "no X") | acakkhukānaṃ চক্ষুহীন; sacakkhukānaṃ চক্ষুযুক্ত; aghānakānaṃ ঘ্রাণহীন; saghānakānaṃ ঘ্রাণযুক্ত | 12 |
| "in" or "into" that existence; পঞ্চবোকার-ভব is the pi-5 word | pañcavokāre পঞ্চবোকার-ভবে; pañcavokāraṃ পঞ্চবোকার-ভবে; catuvokāraṃ চতুর্বোকার-ভবে; catuvokāre চতুর্বোকার-ভবে | 4 |
| those who live on this plane: সত্ত্ব is added for the bare Pāli plural | rūpāvacarānaṃ রূপাবচর সত্ত্ব; arūpānaṃ অরূপ-ভবের সত্ত্ব; kāmāvacarānaṃ কামাবচর সত্ত্ব; pañcavokārānaṃ পঞ্চবোকার-ভবের সত্ত্ব | 11 |
| as tesaṃ; the feminine shows in স্ত্রীলোক | tāsaṃ তাদের | 1 |
| so eva | sveva সেই একই | 1 |
| the plane as a place "in", "into" | rūpāvacare রূপাবচরে; kāmāvacare কামাবচরে; kāmāvacaraṃ কামাবচরে; arūpāvacare অরূপাবচরে | 6 |
| instrumental: reborn "with" this feeling | upekkhāya উপেক্ষার সঙ্গে; somanassena সৌমনস্যের সঙ্গে | 2 |
| the Pure Abodes: শুদ্ধ (house) + আবাস; the beings there শুদ্ধাবাসবাসী | suddhāvāsānaṃ শুদ্ধাবাসবাসী; suddhāvāsaṃ শুদ্ধাবাসে; suddhāvāse শুদ্ধাবাসে | 3 |
| the aṭṭhakathā (pi-yamaka-atthakatha.md ^6-152) explains bhaṅgā as vibhajitabbā, "to be divided" into tendencies that lie dormant and that do not; TPS ভঙ্গ | bhaṅgā বিভাজ্য | 1 |
| agga "highest" + মার্গ / ফল; TPS explains it as অর্হত্ত্বমার্গ, but the Pāli says only "highest" | aggamaggaṃ paṭilabhissanti সর্বোচ্চ মার্গ লাভ করবে; aggamaggassa সর্বোচ্চ মার্গ; aggamaggasamaṅgī সর্বোচ্চ-মার্গসমঙ্গী; aggamaggasamaṅgīnaṃ সর্বোচ্চ-মার্গসমঙ্গী | 9 |
| bhāva here is the sex (itthibhāva, purisabhāva); এই একই ভাবে would read "in this way" | eteneva bhāvena এই একই লিঙ্গে | 1 |
| dassetvā "having shown" is used for passing through | katici bhave dassetvā কয়েকটি ভব কাটিয়ে | 1 |
| "can be said": the tendency was never there, so neither word fits; বলা উচিত is kept for the debate frame of pi-5 | vattabbo বলা যায় | 1 |
| the last consciousness of a life: অন্তিম, as in অন্তিম-ভবিক; TPS চ্যুতিচিত্ত is an explanation | pacchimacittassa অন্তিম চিত্ত; pacchimacittasamaṅgīnaṃ অন্তিম-চিত্তসমঙ্গী; pacchimacittaṃ অন্তিম চিত্ত; pacchimacittasamaṅgīna অন্তিম-চিত্তসমঙ্গী | 4 |
| okāsa স্থান and puggala ব্যক্তি are the house words | anulomapuggalo অনুলোম ব্যক্তি; anulomaokāso অনুলোম স্থান; anulomapuggalokāsā অনুলোম ব্যক্তি ও স্থান; paccanīkapuggalo প্রতিলোম ব্যক্তি | 10 |
| accusative of the goal "into the formless", so the locative | arūpaṃ অরূপে | 1 |
| tassa eva | tasseva সেই একই ব্যক্তির | 1 |
| as vattabbo | vattabbā বলা যায় | 1 |
| not satta "being" | satta সাত | 1 |
| tesaṃ eva | tesaññeva সেই একই ব্যক্তিদের | 1 |
| the realm, said against the beings (অসংজ্ঞসত্ত্ব) | asaññasatte অসংজ্ঞসত্ত্ব-লোকে; asaññasattaṃ অসংজ্ঞসত্ত্ব-লোকে | 2 |
| as অনাগামীফলসমঙ্গী of pi-5 | anāgāmimaggasamaṅgī অনাগামীমার্গসমঙ্গী; anāgāmimaggasamaṅgiñca অনাগামীমার্গসমঙ্গী; anāgāmimaggasamaṅgiṃ অনাগামীমার্গসমঙ্গী; anāgāmimaggasamaṅgi অনাগামীমার্গসমঙ্গী | 4 |
| compound of house words | ñāṇasampayuttānaṃ জ্ঞান-সম্প্রযুক্ত; somanassasampayuttapacchimacittaṃ সৌমনস্য-সম্প্রযুক্ত অন্তিম চিত্ত; upekkhāsampayuttapacchimacittaṃ উপেক্ষা-সম্প্রযুক্ত অন্তিম চিত্ত; upekkhāsampayuttapacchimacittasamaṅgīnaṃ উপেক্ষা-সম্প্রযুক্ত অন্তিম-চিত্তসমঙ্গী | 7 |
| same root as: ekamūla একমূলবিশিষ্ট, aññamaññamūla পরস্পরমূলবিশিষ্ট; the longer forms (mūlamūla, mūlaka) keep the same pieces, so the eight forms stay apart | akusalamūlena অকুশলমূল; nāmamūlena নামমূল; kusalamūlena কুশলমূল; abyākatamūlena অব্যাকৃতমূল | 86 |
| numeral + house word | dutiye citte দ্বিতীয় চিত্ত | 1 |
| na + āyatana, a negated answer | nāyatanā আয়তন নয়; nāyatanaṃ আয়তন নয়; nāyatananti আয়তন নয় | 3 |
| te eva | teva সেই একই | 1 |
| verb form, said of a mind that has passed its moment | vītikkantaṃ পেরিয়ে গেছে | 1 |
| the kind of consciousness, then চিত্তের + উৎপত্তিক্ষণে / ভঙ্গক্ষণে; parts are house words | taṇhāvippayuttacitte তৃষ্ণা-বিপ্রযুক্ত চিত্ত; kusalavippayuttacittassa uppādakkhaṇe কুশল-বিপ্রযুক্ত চিত্তের উৎপত্তিক্ষণে; savitakkasavicārapacchimacittassa সবিতর্ক-সবিচার অন্তিম চিত্ত; savitakkasavicārapacchimacittassa bhaṅgakkhaṇe সবিতর্ক-সবিচার অন্তিম চিত্তের ভঙ্গক্ষণে | 79 |
| abhisamaya উপলব্ধি is the house word; the negative is a clause because "no X" is not written with অ- | anabhisametāvīnaṃ যাদের সত্য-উপলব্ধি হয়নি; abhisametāvīnaṃ সত্য-উপলব্ধিকারী | 2 |
| the pi-1 to pi-3 wording | avitakkaavicāraṃ অবিতর্ক-অবিচার; avitakkaavicārapacchimacittasamaṅgīnaṃ অবিতর্ক-অবিচার অন্তিম-চিত্তসমঙ্গী; savitakkasavicārabhūmiyaṃ সবিতর্ক-সবিচার ভূমিতে; avitakkaavicārabhūmiyaṃ অবিতর্ক-অবিচার ভূমিতে | 4 |
| final knowledge, the first part of আজ্ঞা-ইন্দ্রিয়; not añña "other" | aññaṃ আজ্ঞা; aññañca আজ্ঞা; aññanti আজ্ঞা | 3 |
| pi-5 has জীবন; here it stands beside জীবিত-ইন্দ্রিয় («jīvitaṃ jīvitindriyaṃ?»), so the same word is needed | jīvitaṃ জীবিত; jīvitañca জীবিত; jīvitanti জীবিত | 3 |
| first part of অজ্ঞাত-জ্ঞাতার্থী-ইন্দ্রিয় (pi-1 to pi-3) | anaññātaññassāmīti অজ্ঞাত-জ্ঞাতার্থী; anaññātaññassāmītiṃ অজ্ঞাত-জ্ঞাতার্থী; anaññātaññassāmītiñca অজ্ঞাত-জ্ঞাতার্থী; anaññātaññāssāmīti অজ্ঞাত-জ্ঞাতার্থী | 4 |
| upapatti পুনর্জন্ম (pi-5) + চিত্ত | upapatticittassa পুনর্জন্ম-চিত্ত | 1 |
| modelled on দিব্যচক্ষু; also the TPS word | paññācakkhu প্রজ্ঞাচক্ষু | 1 |
| house words দ্বিক … ছক্ক + মূলক | dukamūlakaṃ দ্বিকমূলক | 1 |
| house words | tikamūlakaṃ ত্রিকমূলক; pañcakamūlakaṃ পঞ্চকমূলক; chakkamūlakaṃ ছক্কমূলক; catukkamūlakaṃ চতুষ্কমূলক | 4 |
| section of a chapter = পর্ব (TPS has বার, which a plain reader takes as "time" or "day") | atītānāgatavāro অতীত ও অনাগত পর্ব; paccuppannavāro বর্তমান পর্ব; atītavāro অতীত পর্ব; anāgatavāro অনাগত পর্ব | 77 |
| in this chapter it stands beside বাক্-সংস্কার («vacī vacīsaṅkhāro?»), so the same word is needed; elsewhere বাক্য | vacī বাক্; vaciñca বাক্; vacīti বাক্ | 3 |
| the editor's names for the parts that ask "whose" and "where" | yassakampi ব্যক্তি-অংশ; yassayatthakampi ব্যক্তি-ও-স্থান-অংশ; yatthakaṃ স্থান-অংশ; yatthakampi স্থান-অংশ | 13 |
| instruction "yathā … evaṃ": যেভাবে … সেভাবে | yathā যেভাবে | 1 |
| partner of yathā | evaṃ সেভাবে; tathā সেভাবে | 2 |
| the editor's instruction: «(চক্র গাঁথতে হবে)» | bandhitabbaṃ গাঁথতে হবে | 1 |
| section of a chapter = পর্ব (TPS has বার, which a plain reader takes as "time" or "day"); mūlacakka "wheel built on each term in turn" = মূলচক্র (TPS) | padasodhanamūlacakkavāro পদশোধন-মূলচক্র পর্ব; suddhakhandhamūlacakkavāro শুদ্ধ স্কন্ধ-মূলচক্র পর্ব; suddhāyatanamūlacakkavāro শুদ্ধ আয়তন-মূলচক্র পর্ব; suddhadhātumūlacakkavāro শুদ্ধ ধাতু-মূলচক্র পর্ব | 7 |
| negative of vītikkantaṃ | avītikkantaṃ পেরিয়ে যায়নি | 1 |
| the editor's instruction | kātabbaṃ করতে হবে; vibhajitabbaṃ ভাগ করতে হবে; uddharitabbā তুলে ধরতে হবে; jānitabbaṃ জানতে হবে | 4 |
| the four methods of chapter 1, with the house word পদ্ধতি | mūlanayo মূল-পদ্ধতি; mūlamūlanayo মূলমূল-পদ্ধতি; mūlakanayo মূলক-পদ্ধতি; mūlamūlakanayo মূলমূলক-পদ্ধতি | 4 |
| sota "stream" স্রোত (pi-1, pi-2) | taṇhāsotaṃ তৃষ্ণাস্রোত | 1 |
| the editor's instruction; pi-5 বিস্তার করা উচিত | vitthāretabbaṃ বিস্তার করতে হবে | 1 |
| plain word | kattha কোথায়; atirekaṃ অতিরিক্ত | 2 |
| the ten words for "root": each keeps its own Bengali word; pabhava is প্রভব here (উৎপত্তি in pi-1 to pi-3), because উৎপত্তি is uppāda all through this book | kusalasamuṭṭhānaṃ কুশল থেকে সমুত্থিত; akusalasamuṭṭhānaṃ অকুশল থেকে সমুত্থিত; nāmasamuṭṭhānaṃ নাম থেকে সমুত্থিত; kusalappabhavā কুশল-প্রভব | 22 |
| the running on of arising and ceasing, as a heading; pi-5 pavattita প্রবর্তিত, TPS প্রবর্তন | pavatti প্রবর্তন | 1 |
| diṭṭhi দৃষ্টি + saññā সংজ্ঞা | diṭṭhisaññā দৃষ্টি-সংজ্ঞা | 1 |
| here a play on রূপ («piyarūpaṃ sātarūpaṃ rūpaṃ, na rūpakkhandho»), so রূপ must stay in the word; pi-2 has সুখকর | sātarūpaṃ সাতরূপ | 1 |
| "below" in the Pāli is "earlier" for a reader | heṭṭhā আগে | 1 |
| as vibhajitabbaṃ | vibhattaṃ ভাগ করা হয়েছে | 1 |
| sahajāta সহজাত, house word | kusalamūlasahajātā dhammā কুশলমূলের সহজাত ধর্ম; akusalamūlasahajātā dhammā অকুশলমূলের সহজাত ধর্ম; abyākatamūlasahajātā dhammā অব্যাকৃতমূলের সহজাত ধর্ম; nāmamūlasahajātā নামমূলের সহজাত | 4 |
| compound of two house words | samādhigandho সমাধিগন্ধ; sīlagandho শীলগন্ধ; paññāgandho প্রজ্ঞাগন্ধ; attharaso অর্থরস | 6 |
| from অবিভ্রান্ত (pi-5) | asammohantena বিভ্রান্ত না হয়ে | 1 |
| chapter title: the topic + যমক | āyatanayamakaṃ আয়তন-যমক; dhātuyamakaṃ ধাতু-যমক; cittayamakaṃ চিত্ত-যমক; mūlayamakaṃ মূল-যমক | 20 |
| sāmañña here "in general", not শ্রামণ্য | suddhacittasāmaññaṃ শুদ্ধ চিত্তের সাধারণ রূপ; suddhacittasāmañña শুদ্ধ চিত্তের সাধারণ রূপ | 2 |
| the editor's name for the part on চিত্ত | cittake চিত্ত-অংশ | 1 |
| house words সমস্ত, সৎকায়, অন্তর্ভুক্ত | sabbasakkāyapariyāpannesu সমস্ত সৎকায়ের অন্তর্ভুক্ত | 1 |
| sadisa সদৃশ, house word | ghānasadiso ঘ্রাণের সদৃশ; ghānadhātusadisā ঘ্রাণধাতুর সদৃশ | 2 |
| one word for avasesa all through (pi-5 also has বাদবাকি) | avasese অবশিষ্ট | 1 |
| heading words; না- marks "not that element" (also TPS) | kāmadhātumūlakaṃ কামধাতুমূলক; rūpadhātumūlakaṃ রূপধাতুমূলক; arūpadhātumūlakaṃ অরূপধাতুমূলক; nakāmadhātumūlakaṃ না-কামধাতুমূলক | 9 |
| heading: the special part mixed with the kinds of consciousness of the Suttas / the Abhidhamma | suttantacittamissakaviseso সূত্রের চিত্ত-মিশ্রিত বিশেষ; abhidhammacittamissakaviseso অভিধর্মের চিত্ত-মিশ্রিত বিশেষ | 2 |
| from নির্দেশ | niddiṭṭhe নির্দেশিত | 1 |
| title kept as in কথাবত্থুপালি; yamaka "pair of questions" = যমক, also the TPS word | yamakapāḷi যমকপালি; yamakāni যমক; yamakapakaraṇaṃ যমক প্রকরণ | 3 |
| slip for sotāyatana, rendered as meant | sotāyananti শ্রোত্র-আয়তন | 1 |
| two words printed together: uppajjittha + rūpāyatanañca | uppajjittharūpāyatanañca উৎপন্ন হয়েছিল, রূপ-আয়তন | 1 |
| satta "seven" + অনুশয় | sattānusayā সাত অনুশয় | 1 |
| upapatti + nāma "what is called" | upapattināma পুনর্জন্ম বলে | 1 |
| "above" in the Pāli is "later" for a reader; ওপরে would point the wrong way | upari পরে | 1 |
| same sense as nānākaraṇa | nānaṃ পার্থক্য | 1 |
| tanti "text" + পার্থক্য | tantinānākaraṇaṃ পাঠের পার্থক্য | 1 |
| as bandhitabbaṃ | bandhantena গাঁথার সময়; bandhitaṃ গাঁথা হয়েছে | 2 |
| as vitthāretabbaṃ | vitthāritaṃ বিস্তার করা হয়েছে | 1 |
| পদ as in পদশোধন, -মূলক | ekekapadamūlakaṃ একেকটি পদমূলক | 1 |
| peyyāla পুনরাবৃত্তি (pi-5) | peyyālena পুনরাবৃত্তি সংক্ষেপ করে | 1 |
| plain wording | sakabhāvena নিজের ভাবে; ekattena এক করে; ubhato উভয় দিকে; sesepi বাকিগুলোতেও | 5 |
- 2026-12-24: 39 rows changed by the approved decision list (ekamūlaka with two senses), and the rows "dissociated from both" worded as in the text. New lock 93c868eb….
- 2026-12-24: 27 rows for one mind with two qualities («… কিন্তু …», «… উভয়ের সঙ্গে সম্প্রযুক্ত»), approved with the notes table (`work/minds.py`). New lock 65c59bb5….
