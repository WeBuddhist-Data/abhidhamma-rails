# pi-4 (Puggalapaññatti) on the plain profile, Hindi and Marathi: Phase A report (2026-12-06)

Brief: `plain-brief.md`. Phase A only: drafts in `plain-fix/` (Hindi) and `plain-fix-mr/` (Marathi), each with its README
and notes.md. Nothing in `AI_translation/` or `3-TRANSFORMATIONS/` changed; no commit, no upload, no network. Phase B (into
`plain-out/`) waits for the user's approval of the term verdicts, the NEW footnotes and the notes split.

## Counts

| | Hindi | Marathi |
|---|---|---|
| source | `backup-hi-text/` (= HEAD) | `backup-mr-text/` (= HEAD) |
| chain | std chain re-run with pi-1's renderings (`rerun.py --pi1`) | built directly (no Marathi std chain), Pāli-anchored |
| term families | 70 run (of the 99 std families) | 50 (889 substitutions, frozen) |
| rework items | 81 (64 kept, 38 dropped, 14 replaced, 16 added) | 46 (212 substitutions, frozen) |
| count errors | 0 | 0 |
| …पे०… | 51 (= std) | 51 |
| footnotes | 57 (51 pi-1 / pi-2 wording, 6 NEW) | 54 (50 pi-1 wording, 4 NEW) |
| inline notes | 95: 15 पाठभेद, 78 वर्तनी-भेद, 2 other | 95: 15 पाठभेद, 78 लेखनभेद, 2 other |
| termbase draft | 2144 entries, 181 changed from std, 280 differ from plain in use | 2144 entries, 241 differ from plain in use |

## Families changed and their source

Hindi (`plain-fix/famcmp.tsv`; sources: pi-1 67, pi-2 13, plain 8, title in use 3, meaning 2, plain + pi-1 धम्म 1, pi-1 निश्चित + plain 1, pi-1 अनिश्चित + plain 1, pi-1 क्षय 1, pi-1 / pi-2 1, pi-1 संचेतना 1):

| family | proposed | source | count | mark |
|---|---|---|---|---|
| Puggalapaññatti (D35 title) | व्यक्तियों का विवरण (the title in use) | title in use | 2 blocks plain kept | choice |
| X-puggalapaññatti (D38 chapter headings) | X प्रकार के व्यक्तियों का विवरण (plain) | title in use | 10 blocks plain kept | choice |
| uddeso (D38) | X प्रकारों की रूपरेखा | pi-1 | 10 |  |
| sammāsambuddha | सम्यक्सम्बुद्ध = std | pi-1 | 12 |  |
| paccekasambuddha | एकाकी बुद्ध (plain) | plain | 6 blocks plain kept | choice |
| paññatti (D35) | विवरण (plain) | title in use | 8 blocks plain kept | choice |
| samayavimutta (D37) | समय-समय पर मुक्त (plain) | plain | 2 blocks plain kept | choice |
| asamayavimutta (D37) | समय से बँधे बिना मुक्त (plain) | plain | 2 blocks plain kept | choice |
| gotrabhū (D37, review #7) | आर्यों के गोत्र में प्रवेश करने वाला (plain) | plain | 2 blocks plain kept | choice |
| ubhatobhāgavimutta (D37) | दोनों प्रकार से मुक्त (plain) | plain | 6 blocks plain kept | choice |
| paññāvimutta (D37) | प्रज्ञा द्वारा मुक्त (plain) | pi-2 | 6 blocks plain kept | choice |
| saddhāvimutta (D37) | श्रद्धा द्वारा मुक्त (plain) | plain | 10 blocks plain kept | choice |
| kāyasakkhī (D37) | कायसाक्षी = std | meaning | 11 | choice |
| diṭṭhippatta (D37) | सही दृष्टि तक पहुँचा हुआ (plain) | plain | 11 blocks plain kept | choice |
| dhammānusārī (D37) | धम्म का अनुसरण करने वाला (plain, dhamma = धम… | plain + pi-1 धम्म | 6 blocks plain kept | choice |
| saddhānusārī (D37) | श्रद्धा का अनुसरण करने वाला (plain) | plain | 6 blocks plain kept | choice |
| sotāpanna (D37) | स्रोतापन्न = std | pi-2 | 12 | choice |
| sotāpatti | स्रोतापत्ति = std | pi-2 | 16 |  |
| sakadāgāmī (D37) | सकृदागामी = std | pi-2 | 16 | choice |
| anāgāmī (D37) | अनागामी = std | pi-2 | 14 | choice |
| arahatta | अर्हत्-पद (plain) | pi-1 | 3 blocks plain kept |  |
| uddhaṃsota (D37) | ऊर्ध्वस्रोत, अकनिष्ठ लोक तक जाने वाला = std | meaning | 4 | choice |
| puthujjana | पृथग्जन = std | pi-1 | 4 |  |
| nevasekkhanāsekkha | न शैक्ष, न अशैक्ष = std | pi-1 | 2 |  |
| asekkha | अशैक्ष = std | pi-1 | 2 |  |
| sekkha | शैक्ष व्यक्ति = std | pi-1 | 4 |  |
| niyata (D47) | निश्चित नियति वाला (plain) | pi-1 निश्चित + plain | 7 blocks plain kept | choice |
| aniyata (D47) | अनिश्चित नियति वाला (plain) | pi-1 अनिश्चित + plain | 2 blocks plain kept | choice |
| bhabba (D39) | समर्थ = std | pi-2 | 10 |  |
| vimokkha | मुक्ति-अवस्था (plain) | pi-1 | 10 blocks plain kept | choice |
| cetovimutti | चेतोविमुक्ति = std | pi-2 | 22 |  |
| paññāvimutti (review #8) | प्रज्ञा द्वारा मुक्ति (plain) | pi-2 | 10 blocks plain kept |  |
| samāpatti | ध्यान-अवस्था | pi-1 | 20 |  |
| āsava | आस्रव = std | pi-1 | 78 |  |
| kilesa | क्लेश = std | pi-1 | 2 |  |
| āvaraṇa: vipāka | विपाक की बाधा = std | pi-2 | 2 |  |
| khaya | क्षय = std | pi-1 | 15 |  |
| parikkhaya | के पूर्ण क्षय से = std | pi-1 क्षय | 17 | choice |
| indriyasaṃvara: manindriya | मन-इन्द्रिय = std | pi-1 | 9 |  |
| cakkhundriya | आँख-इन्द्रिय | pi-1 | 9 |  |
| dukkhanirodhagāminī paṭipadā | दुःख / आस्रवों के अंत की ओर ले जाने वाला प्र… | pi-1 | 27 |  |
| khandha | स्कन्ध = std | pi-1 | 17 |  |
| āyatana | आयतन = std | pi-1 | 16 |  |
| dhātu | धातु = std | pi-1 | 22 |  |
| rūpakkhandha | रूप का स्कन्ध = std | pi-1 | 1 |  |
| viññāṇa | विज्ञान = std | pi-1 | 7 |  |
| vedanā | वेदना = std | pi-1 | 9 |  |
| saññā | संज्ञा = std | pi-1 | 3 |  |
| saṅkhāra | संस्कार = std | pi-1 | 1 |  |
| phoṭṭhabba | स्प्रष्टव्य = std | pi-1 | 5 |  |
| kusala | कुशल = std | pi-1 | 42 |  |
| akusala | अकुशल = std | pi-1 | 27 |  |
| samudaya | उत्पत्ति (plain); «उत्पत्ति का सत्य» | pi-1 | 9 blocks plain kept |  |
| nirodha | अंत (plain); «अंत का सत्य» | pi-1 | 9 blocks plain kept |  |
| saṃyojana | संयोजन = std | pi-1 | 34 |  |
| kamma | कम्म = std | pi-1 | 31 |  |
| sīla | शील, शीलवान = std | pi-1 | 54 |  |
| sati | स्मृति (noun); सजग (plain) for *sato / satim… | pi-1 / pi-2 | 28 |  |
| samādhi | समाधि = std | pi-1 | 27 |  |
| samāhita | समाहित = std | pi-2 | 5 |  |
| kāma | इन्द्रिय-सुख (plain, spelling इन्द्रिय) | pi-1 | 19 blocks plain kept |  |
| micchatta | मिथ्यात्व = std | pi-1 | 1 |  |
| micchāpatha (review #13) | मिथ्या मार्ग = std | pi-1 | 1 |  |
| micchā | मिथ्या = std | pi-1 | 18 |  |
| sammā (diṭṭhi) | सम्यक = std | pi-1 | 23 |  |
| abhiññā | उच्च ज्ञान (plain) | pi-1 | 13 blocks plain kept |  |
| vipassanā | विपश्यना = std | pi-1 | 13 |  |
| samatha | शमथ = std | pi-1 | 12 |  |
| anusañcetanā | बार-बार संचेतना = std | pi-1 संचेतना | 2 |  |
| cetanā | चेतना से = std | pi-2 | 3 |  |
| pamāda (D44) | लापरवाही (plain) | pi-2 | 8 blocks plain kept |  |
| bhava | भव = std | pi-1 | 12 |  |
| abhijjhā | अभिध्या = std; लालची (plain) for *abhijjhālu* | pi-1 | 14 | choice |
| byāpāda | व्यापाद = std | pi-1 | 10 |  |
| avijjā | अविद्या = std | pi-1 | 10 |  |
| thina | स्त्यान = std | pi-1 | 6 |  |
| middha | मिद्ध = std | pi-1 | 6 |  |
| kukkucca | कौकृत्य = std | pi-1 | 8 |  |
| uddhacca | औद्धत्य = std | pi-1 | 8 |  |
| vicikicchā | विचिकित्सा = std | pi-1 | 6 |  |
| macchariya | मात्सर्य = std | pi-1 | 25 |  |
| māna | मान = std | pi-1 | 6 |  |
| domanassa | उदासी (plain) | pi-1 | 6 blocks plain kept |  |
| somanassa | प्रसन्नता (plain) | pi-1 | 2 blocks plain kept |  |
| upekkhā | उपेक्षा = std | pi-1 | 5 |  |
| vimutti | मुक्ति (plain) | pi-1 | 11 blocks plain kept | choice |
| ogha | ओघ = std | pi-1 | 1 |  |
| yoga | योग = std | pi-1 | 1 |  |
| anusaya | सुप्त प्रवृत्ति (plain) | pi-1 | 1 blocks plain kept |  |
| parāmāsa | परामर्श = std | pi-1 | 1 |  |
| diṭṭhisaṃyojana | दृष्टि का संयोजन = std | pi-1 | 0 |  |
| titthāyatana (pi-1 form) | मतवादों का आधार = std | pi-1 | 1 |  |
| sampajāna | स्पष्ट समझ रखने वाला (plain) | pi-1 | 9 blocks plain kept |  |
| sampajañña | सम्प्रजन्य = std | pi-1 | 16 |  |
| paccavekkhaṇā | प्रत्यवेक्षण = std | pi-1 | 1 |  |
| vītarāga | राग से मुक्त (plain) | pi-2 | 4 blocks plain kept | choice |
| satthā | गुरु = std | pi-1 | 25 |  |
| dhamma (Teaching) | धम्म = std | pi-1 | 90 |  |
| dhamma (states) | धम्म = std | pi-1 | 77 |  |

Marathi (`plain-fix-mr/famcmp-mr.tsv`; per-language principle: Marathi pi-1, then pi-2, then pi-3):

| kind | family / item | source | count | choice |
|---|---|---|---|---|
| family | sammāsambuddha | pi-1 | 12 |  |
| family | kāyasakkhī (meaning #2) | meaning #2 | 11 | choice |
| family | uddhaṃsota (meaning #3) | meaning #3 | 4 | choice |
| family | sotāpatti (pi-2) | pi-2 | 16 |  |
| family | sotāpanna (pi-2 स्रोतापत्ती) | pi-2 स्रोतापत्ती | 12 | choice |
| family | puthujjana | pi-1 | 4 |  |
| family | nevasekkhanāsekkha | pi-1 | 2 |  |
| family | asekkha | pi-1 | 2 |  |
| family | sekkha | pi-1 | 4 |  |
| family | cetovimutti (pi-2) | pi-2 | 13 |  |
| family | āsava | pi-1 | 78 |  |
| family | kilesa | pi-1 | 2 |  |
| family | parikkhaya | pi-1 | 17 |  |
| family | indriya: manindriya / cakkhundriya (pi-2) | pi-2 | 12 |  |
| family | vedanā | pi-1 | 6 |  |
| family | saññā | pi-1 | 2 |  |
| family | phoṭṭhabba | pi-1 | 3 |  |
| family | kusala | pi-1 | 42 |  |
| family | akusala | pi-1 | 27 |  |
| family | saṃyojana | pi-1 | 34 |  |
| family | āvaraṇa: vipāka | pi-1 | 2 |  |
| family | kamma (the profile: कम्म, also inside a word) | the profile: कम्म, also insid… | 29 |  |
| family | sīla | pi-1 | 54 |  |
| family | sati (noun; the adjective सजग stays as pi-1) | pi-1 | 28 | choice |
| family | samādhi | pi-1 | 28 |  |
| family | micchā | pi-1 | 18 |  |
| family | sammā (diṭṭhi) | pi-1 | 23 |  |
| family | vipassanā | pi-1 | 13 |  |
| family | samatha | pi-1 | 12 |  |
| family | cetanā | pi-1 | 5 |  |
| family | abhijjhā (meaning #7) | meaning #7 | 18 | choice |
| family | byāpāda (noun; दुर्भावनायुक्त / -रहित stay, as Hindi) | pi-1 | 10 | choice |
| family | avijjā | pi-1 | 10 |  |
| family | thina | pi-1 | 6 |  |
| family | middha | pi-1 | 6 |  |
| family | kukkucca (noun; the verb stays, as Hindi) | pi-1 | 4 | choice |
| family | uddhacca (noun) | pi-1 | 6 |  |
| family | vicikicchā | pi-1 | 6 |  |
| family | māna | pi-1 | 6 |  |
| family | upekkhā | pi-1 | 5 |  |
| family | parāmāsa | pi-1 | 1 |  |
| family | sampajañña (noun; adjective as pi-1 «स्पष्ट जाणीव असलेला») | pi-1 | 25 | choice |
| family | paccavekkhaṇā | pi-1 | 1 |  |
| family | vīriya | pi-1 | 8 |  |
| family | vitakka | pi-1 | 5 |  |
| family | dhamma (states: घटना) | pi-1 | 94 | choice |
| family | dhamma (the Teaching: शिकवण) | pi-1 | 86 | choice |
| family | citta | pi-1 | 62 |  |
| family | bhava (pi-1 भव; «अस्तित्वात आहेत» = vijjanti stays) | pi-1 भव | 11 |  |
| family | pīti | pi-1 | 4 |  |
| rework | mātikā 4-M-0 rewritten from the pi-2 list | list (pi-2) | 1 |  |
| rework | mātikā 4-M-1 rewritten from the pi-2 list | list (pi-2) | 1 |  |
| rework | mātikā 4-M-2 rewritten from the pi-2 list | list (pi-2) | 1 |  |
| rework | mātikā 4-M-3 rewritten from the pi-2 list | list (pi-2) | 1 |  |
| rework | mātikā 4-M-4 rewritten from the pi-2 list | list (pi-2) | 1 |  |
| rework | mātikā 4-M-5 rewritten from the pi-2 list | list (pi-2) | 1 |  |
| rework | mātikā 4-M-6 rewritten from the pi-2 list | list (pi-2) | 1 |  |
| rework | khandha समूह -> स्कन्ध (sīla- / samādhi- / paññā-khandha …) | term (pi-1) | 5 |  |
| rework | khandha समूह -> स्कन्ध | term (pi-1) | 3 |  |
| rework | indriya «X-ची क्षमता» -> «X-इन्द्रिय» | term (pi-2) | 7 |  |
| rework | इंद्रिय -> इन्द्रिय (also इंद्रियसुख) | spelling (pi-1) | 61 |  |
| rework | kāmesu micchācāra «इन्द्रियसुखांबाबत(च्या) गैरवर्तन» -> «का… | term (pi-2) | 12 |  |
| rework | anottappa «वाईट कृत्याची भीती नसण्याच्या वृत्तीने» -> अनपत्… | term (pi-1) | 1 |  |
| rework | anottappa «… नसण्याची वृत्ती» -> अनपत्राप्य | term (pi-1) | 2 |  |
| rework | ottappa «वाईट कृत्याच्या भीतीने» -> अपत्राप्याने | term (pi-1) | 1 |  |
| rework | ottappa «तिची ती वाईट कृत्याची भीती» -> «तिचे ते अपत्राप्य» | term (pi-1) | 2 |  |
| rework | ottappa «वाईट कृत्याची भीती चांगली» -> «अपत्राप्य चांगले» | term (pi-1) | 6 |  |
| rework | ottappa «वाईट कृत्याची भीती म्हण…» -> «अपत्राप्य म्हण…» | term (pi-1) | 2 |  |
| rework | vedanā «जुनी / नवी अनुभूती» -> वेदना (the paccavekkhaṇā for… | term (pi-1) | 2 |  |
| rework | nīvaraṇa «पाच अडथळे» -> «पाच नीवरणे» | term (pi-1) | 2 |  |
| rework | vicāra «सततच(ा|्या) विचार» -> विचार | term (pi-1) | 5 |  |
| rework | ogha / yoga «अविद्येचा पूर, अविद्येचे जोखड» -> «अविद्येचा ओ… | term (pi-1) | 1 |  |
| rework | lokuttara «जगाच्या पलीकडील» -> लोकोत्तर | term (pi-1) | 4 |  |
| rework | amoha «मोहाचा अभाव» -> अमोह | term (pi-1) | 2 |  |
| rework | macchariya «हा कंजूसपणा सोडलेला (नसतो|असतो)» -> «हे मात्सर्… | term (pi-1) | 2 | choice |
| rework | macchariya «कंजूसपणा पाच प्रकारचा असतो» -> «मात्सर्य पाच प्… | term (pi-1) | 2 |  |
| rework | macchariya «अशा प्रकारचा कंजूसपणा» -> «अशा प्रकारचे मात्सर्… | term (pi-1) | 2 |  |
| rework | macchariya «कंजूसीचा भाव» -> «मात्सर्याचा भाव»; the verb «क… | term (pi-1) | 2 |  |
| rework | macchariya कंजूसपणा -> मात्सर्य (the adjective कंजूस stays,… | term (pi-1) | 14 |  |
| rework | pāpakiriyā «पापकर्म» -> «पाप करणे» (inside a word: the kamm… | term | 2 |  |
| rework | manasā dhammaṃ «मनाचा विषय» -> धम्म | term (pi-1) | 3 |  |
| rework | vīriya n.: «तिचा तो वीर्य ना टिकतो ना वाढतो, कमीच होतो» -> … | agreement | 1 |  |
| rework | vīriya n.: «तिचा तो वीर्य ना कमी होतो ना वाढतो, स्थिर राहतो… | agreement | 1 |  |
| rework | vīriya n.: «वीर्य चांगला» -> «वीर्य चांगले» | agreement | 6 |  |
| rework | abhijjhā f.: «जगाविषयीचा अभिध्या» -> «जगाविषयीची अभिध्या» | agreement | 2 |  |
| rework | kāmarāga f. + byāpāda m.: «क्षीण झालेली असते» -> «क्षीण झाल… | agreement | 1 |  |
| rework | ekodibhāva «मनाची समाधी असलेले» -> «चित्ताची एकरूपता असलेले» | meaning #6 | 1 |  |
| rework | ekabījī «एकच जन्म उरलेला» -> «एकच जन्म-बीज असलेला» | meaning #4 | 4 |  |
| rework | bahulo «सहज क्षुब्ध» -> «पुष्कळ क्षुब्ध» | meaning #9 | 6 |  |
| rework | sīsaṃ «रणभूमीचा» -> «आघाडीचा» | meaning #10 | 3 |  |
| rework | kaṃsakūṭa «धातूतील फसवणूक» -> «काशातील फसवणूक» | meaning #11 | 1 |  |
| rework | sucarita «चांगले आचरण» -> सदाचरण | meaning #19 | 12 |  |
| rework | sallekha «वासना छाटण्यासाठी» -> «संलेखासाठी» | meaning #20 | 6 | choice |
| rework | anukampā «करुणा» -> अनुकम्पा | meaning #8 | 4 |  |
| rework | titthiya «इतर पंथांच्या गुरूंची» -> «… अनुयायांची» | meaning #5 | 2 |  |
| rework | vimokkhe kāyena phusitvā «शरीराने स्पर्श करून» -> «कायाने स… | review #11 | 10 |  |
| kept | samāpatti ध्यान-प्राप्ती | pi-1 (= plain) | 0 |  |
| kept | sakadāgāmī «एकदा परतणारा», anāgāmī «पुन्हा न परतणारा» | pi-2 (= plain) | 0 | choice |
| kept | paññatti वर्णन (title «व्यक्तींचे वर्णन») | title in use | 0 | choice |
| kept | cuto: the plain wording in use | plain | 0 | choice |

## Decisions for the user

### A. Term verdicts (choices; the rest follows pi-1 / pi-2 / pi-3 of the same language)

Hindi (25 marked `choice` in famcmp.tsv, 16 in rework-pi1.tsv):
1. Title «व्यक्तियों का विवरण» kept (paññatti = विवरण, no bracket gloss); D38 chapter headings «X प्रकार के व्यक्तियों का विवरण».
2. Person types: paccekasambuddha, samaya- / asamayavimutta, gotrabhū, ubhatobhāgavimutta, paññā- / saddhāvimutta,
   diṭṭhippatta, dhammānusārī, saddhānusārī, niyata / aniyata: the plain wording kept (no pi-1 term).
3. kāyasakkhī → कायसाक्षी, sotāpanna → स्रोतापन्न, sakadāgāmī → सकृदागामी, anāgāmī → अनागामी, uddhaṃsota → ऊर्ध्वस्रोत (with NEW notes).
4. vimokkha «मुक्ति-अवस्था», parikkhaya, vimutti, vītarāga: plain kept; abhijjhā → अभिध्या.
5. Rework choices: cuto, the Pure Abodes, maccharī कंजूस, vusitaṃ brahmacariyaṃ, thero, majjhimo, pabbajjā ×2, methuna,
   brahmacariya, sallekha, upāyāsabahulo, kukkuccāyati, akkodhano, paṭipadā variants (plain kept or pi-1's word).

Marathi (15 marked `choice` in famcmp-mr.tsv):
1. sakadāgāmī «एकदा परतणारा», anāgāmī «पुन्हा न परतणारा» kept (Marathi pi-2 renders them so; Hindi takes the loans).
2. samāpatti «ध्यान-प्राप्ती» kept (= Marathi pi-1).
3. kāyasakkhī → कायसाक्षी, uddhaṃsota → «ऊर्ध्वस्रोत, अकनिष्ठ लोकापर्यंत पोहोचणारा», sotāpanna → स्रोतापन्न (pi-2), as Hindi.
4. abhijjhā → अभिध्या (alternative लोभ); sallekha → संलेख (alternative त्यागवृत्ती).
5. Adjectives / verbs kept as pi-1: सजग (sati), स्पष्ट जाणीव असलेला (sampajāna), दुर्भावनायुक्त / -रहित, the verb पस्तावणे,
   कंजूस and «कंजूसी करणे» (the nouns become स्मृती, सम्प्रजन्य, व्यापाद, कौकृत्य, मात्सर्य).
6. dhamma → धम्म in both senses, masculine with its agreement; «धम्म आणि शिस्त» (pi-2 «धम्म व शिस्त»); kept: «अद्भुत
   घटनांचे वर्णन» (abbhutadhamma) and ^4-148 «शिकवण उच्चारली» (as Hindi «बात कहे जाते ही»).
7. The mātikā as Marathi pi-2 / approved pi-3 (M-0 «मूळ यादी», the truths «दुःखाचे सत्य, उत्पत्तीचे सत्य, अंताचे सत्य, मार्गाचे सत्य», «“न जाणलेले मी जाणीन” या भावाचे इन्द्रिय»).
8. Title «व्यक्तींचे वर्णन» kept; cuto plain kept (as Hindi).

### B. NEW footnotes
Hindi (6): 1. विवरण (paññatti) 2. कायसाक्षी 3. सकृदागामी 4. अनागामी 5. ऊर्ध्वस्रोत 6. स्रोतापन्न.
Marathi (4): 1. वर्णन 2. कायसाक्षी 3. ऊर्ध्वस्रोत 4. स्रोतापन्न (no सकृदागामी / अनागामी: the plain words explain themselves).
Lists: `plain-fix/fn/footnote-list-hi.md`, `plain-fix-mr/fn/footnote-list-mr.md`. Not placed in Marathi: rāga (no Marathi
pi-1 / pi-2 note; the plain «आसक्ती» stays), lokiya (no occurrence).

### C. Notes split (both languages the same)
1. 23 Hindi / 16 Marathi पाठभेद → वर्तनी-भेद / लेखनभेद (ending, sandhi, synonym, same sense); the Marathi plain already had
   the other 7 as लेखनभेद. 2 Marathi लेखनभेद → पाठभेद (^4-163 neva kho, ^4-176 khurājinaṃ, as Hindi). Result 15 / 78 in both.
2. Glosses added in translation (Hindi only): ^4-131 two removed; ^4-121–123, ^4-166 ×4 brackets dropped, words kept
   (alternative: drop the words too). Marathi has none.
3. References in the language: Hindi मज्झिम / अंगुत्तर / दीघ निकाय, विस्तृत विश्लेषण, (सभी संस्करणों में); Marathi मज्झिम /
   अंगुत्तर / दीघ निकाय, विश्लेषण, (सर्व आवृत्त्यांमध्ये); ^4-182 the sutta references spelled out. 0 Latin references left.

## Checks (on out-pi1-final/)

| check | Hindi | Marathi |
|---|---|---|
| chkcopy | 57 markers, 57 definitions, …पे०… 51 folded | 54 / 54, …पे०… 51 folded |
| check_chapter_ids | 11 OK (+ the definitions after the last ID, expected) | 11 OK |
| align_check --all | 0 differing | 0 differing |
| align_hidden | 0 unmatched | 0 unmatched |
| check2 (…पे०…, block IDs, footnotes in order, Pāli brackets, धर्म / कर्म, leftovers) | ALL OK | ALL OK |
| agreement | agrscan 64, all read, none real; dhscan2 1 (adverbial) | read by hand around every gender-changing term; 5 fixed |
| titles check | same 64, different 0 | same 64, different 0 |

## Samples (before = plain in use, after = draft)

Hindi:
- ^4-M-1
  - before: विवरण छह प्रकार के हैं – समूहों का विवरण, इंद्रिय-क्षेत्रों का विवरण, तत्वों का विवरण, सत्यों का विवरण, क्षमताओं का विवरण और व्यक्तियों का विवरण। ^4-M-1
  - after: विवरण[^f1] छह प्रकार के हैं – स्कन्धों[^f2] का विवरण, आयतनों[^f3] का विवरण, धातुओं[^f4] का विवरण, सत्यों का विवरण, इन्द्रियों[^f5] का विवरण और व्यक्तियों का विवरण। ^4-M-1
- ^4-1
  - before: और समय-समय पर मुक्त व्यक्ति कौन है? इस संसार में कोई व्यक्ति समय-समय पर, अवसर-अवसर पर आठ मुक्ति-अवस्थाओं को शरीर से छूकर [वर्तनी-भेद (Sī., Pī.): phassitvā] (स्वयं अनुभव करके) रहता है, और प्रज्ञा से देखकर उसके कुछ मन के मैल पूरी त…
  - after: और समय-समय पर मुक्त व्यक्ति कौन है? इस संसार में कोई व्यक्ति समय-समय पर, अवसर-अवसर पर आठ मुक्ति-अवस्थाओं को काय से छूकर [वर्तनी-भेद (Sī., Pī.): phassitvā] रहता है, और प्रज्ञा से देखकर उसके कुछ आस्रव पूरी तरह नष्ट हो जाते हैं – ऐस…
- ^4-26
  - before: और शरीर से साक्षी व्यक्ति कौन है? इस संसार में कोई व्यक्ति आठ मुक्ति-अवस्थाओं को शरीर से छूकर (स्वयं अनुभव करके) रहता है; और प्रज्ञा से देखकर उसके कुछ मन के मैल पूरी तरह नष्ट हो जाते हैं। ऐसे व्यक्ति को “शरीर से साक्षी” कहा जाता …
  - after: और कायसाक्षी व्यक्ति कौन है? इस संसार में कोई व्यक्ति आठ मुक्ति-अवस्थाओं को काय से छूकर रहता है; और प्रज्ञा से देखकर उसके कुछ आस्रव पूरी तरह नष्ट हो जाते हैं। ऐसे व्यक्ति को “कायसाक्षी” कहा जाता है। ^4-26
- ^4-40
  - before: और ऊपर की धारा में बढ़कर सबसे ऊँचे अकनिष्ठ लोक तक जाने वाला व्यक्ति कौन है? इस संसार में कोई व्यक्ति नीचे के लोकों से बाँधने वाले पाँच बंधनों के पूरी तरह नष्ट होने से स्वतः जन्म लेने वाला होता है, वहीं पूर्ण निर्वाण पाने वाला, उस…
  - after: और ऊर्ध्वस्रोत, अकनिष्ठ लोक तक जाने वाला व्यक्ति कौन है? इस संसार में कोई व्यक्ति नीचे के लोकों से बाँधने वाले पाँच संयोजनों के पूर्ण क्षय से स्वतः जन्म लेने वाला होता है, वहीं पूर्ण निर्वाण पाने वाला, उस लोक से न लौटने वाला। वह …
- ^4-62
  - before: और दृष्टि में विफल व्यक्ति कौन है? यहाँ दृष्टि में विफलता क्या है? “दान देना व्यर्थ है, यज्ञ व्यर्थ है, आहुति व्यर्थ है, अच्छे और बुरे ढंग से किए गए [वर्तनी-भेद (Sī.): sukaṭadukkaṭānaṃ] कर्मों का कोई फल या परिणाम नहीं है, यह लोक …
  - after: और दृष्टि में विफल व्यक्ति कौन है? यहाँ दृष्टि में विफलता क्या है? “दान नहीं है, यज्ञ नहीं है, आहुति नहीं है, अच्छे और बुरे ढंग से किए गए [वर्तनी-भेद (Sī.): sukaṭadukkaṭānaṃ] कम्मों का कोई फल या परिणाम नहीं है, यह लोक नहीं है, पर…
- ^4-132
  - before: और दुर्जन व्यक्ति कौन है? इस संसार में कोई व्यक्ति जीवों की हत्या करता है, बिना दी गई चीज़ लेता है, इंद्रिय-सुखों में दुराचार करता है, झूठ बोलता है, लापरवाही का कारण बनने वाली शराब, मदिरा और नशीली चीज़ों का सेवन करता है – ऐसे व्य…
  - after: और दुर्जन व्यक्ति कौन है? इस संसार में कोई व्यक्ति जीवों की हत्या करता है, बिना दी गई चीज़ लेता है, इन्द्रिय-सुखों में मिथ्याचार करता है, झूठ बोलता है, लापरवाही का कारण बनने वाली शराब, मदिरा और नशीली चीज़ों का सेवन करता है – ऐसे …
- ^4-184
  - before: जब उसका मन इस प्रकार एकाग्र, परिशुद्ध, उजला, निर्दोष, मैल से रहित, कोमल, काम करने योग्य, स्थिर और अडोल हो जाता है, तब वह प्राणियों के मरने और जन्म लेने के ज्ञान की ओर अपना मन मोड़ता है। वह मनुष्यों की दृष्टि से परे, विशुद्ध दिव्य…
  - after: जब उसका चित्त इस प्रकार समाहित, परिशुद्ध, उजला, निर्दोष, मलिनता से रहित, कोमल, काम करने योग्य, स्थिर और अडोल हो जाता है, तब वह प्राणियों के मरने और जन्म लेने के ज्ञान की ओर अपना चित्त मोड़ता है। वह मनुष्यों की दृष्टि से परे, विशु…
- ^4-203
  - before: और व्यक्ति कैसे एक बार डूबा तो डूबा ही रहता है? इस संसार में कोई व्यक्ति पूरी तरह काली, हानिकर अवस्थाओं से युक्त होता है। इसी प्रकार व्यक्ति एक बार डूबा तो डूबा ही रहता है। और व्यक्ति कैसे ऊपर आकर फिर डूब जाता है? इस संसार में को…
  - after: और व्यक्ति कैसे एक बार डूबा तो डूबा ही रहता है? इस संसार में कोई व्यक्ति पूरी तरह काले, अकुशल धम्मों से युक्त होता है। इसी प्रकार व्यक्ति एक बार डूबा तो डूबा ही रहता है। और व्यक्ति कैसे ऊपर आकर फिर डूब जाता है? इस संसार में कोई व…

Marathi:
- ^4-M-1
  - before: वर्णने सहा प्रकारची आहेत – समूहांचे वर्णन, इंद्रिय-क्षेत्रांचे वर्णन, तत्त्वांचे वर्णन, सत्यांचे वर्णन, क्षमतांचे वर्णन आणि व्यक्तींचे वर्णन. ^4-M-1
  - after: वर्णने[^f1] सहा प्रकारची आहेत – स्कन्धांचे[^f2] वर्णन, आयतनांचे[^f3] वर्णन, धातूंचे[^f4] वर्णन, सत्यांचे वर्णन, इन्द्रियांचे[^f5] वर्णन आणि व्यक्तींचे वर्णन. ^4-M-1
- ^4-1
  - before: कोणत्या व्यक्तीला “वेळोवेळी मुक्त होणारा” म्हणतात? इथे एखादी व्यक्ती वेळोवेळी, प्रसंगाप्रसंगाने आठ मुक्ती-अवस्था शरीराने स्पर्श करून [लेखनभेद (Sī., Pī.): phassitvā] त्यात राहते, आणि प्रज्ञेने पाहिल्यामुळे तिचे काही मनाचे मळ पूर्ण…
  - after: कोणत्या व्यक्तीला “वेळोवेळी मुक्त होणारा” म्हणतात? इथे एखादी व्यक्ती वेळोवेळी, प्रसंगाप्रसंगाने आठ मुक्ती-अवस्था कायाने स्पर्श करून [लेखनभेद (Sī., Pī.): phassitvā] त्यात राहते, आणि प्रज्ञेने पाहिल्यामुळे तिचे काही आस्रव पूर्णपणे …
- ^4-26
  - before: कोणत्या व्यक्तीला “शरीराने साक्षी असलेला” म्हणतात? इथे एखादी व्यक्ती आठ मुक्ती-अवस्था शरीराने स्पर्श करून त्यात राहते, आणि प्रज्ञेने पाहिल्यामुळे तिचे काही मनाचे मळ पूर्णपणे नष्ट झालेले असतात. या व्यक्तीला “शरीराने साक्षी असलेला”…
  - after: कोणत्या व्यक्तीला “कायसाक्षी” म्हणतात? इथे एखादी व्यक्ती आठ मुक्ती-अवस्था कायाने स्पर्श करून त्यात राहते, आणि प्रज्ञेने पाहिल्यामुळे तिचे काही आस्रव पूर्णपणे नष्ट झालेले असतात. या व्यक्तीला “कायसाक्षी” म्हणतात. ^4-26
- ^4-40
  - before: कोणत्या व्यक्तीला “वरच्या प्रवाहात जाऊन सर्वोच्च अकनिष्ठ लोकापर्यंत पोहोचणारा” म्हणतात? इथे एखादी व्यक्ती खालच्या लोकांशी बांधणारी पाच बंधने पूर्णपणे नष्ट झाल्यामुळे आई-वडिलांशिवाय थेट जन्म घेणारी होते; ती तिथेच पूर्ण निर्वाण पाव…
  - after: कोणत्या व्यक्तीला “ऊर्ध्वस्रोत, अकनिष्ठ लोकापर्यंत पोहोचणारा” म्हणतात? इथे एखादी व्यक्ती खालच्या लोकांशी बांधणारी पाच संयोजने पूर्ण क्षयामुळे आई-वडिलांशिवाय थेट जन्म घेणारी होते; ती तिथेच पूर्ण निर्वाण पावणारी असते, त्या लोकातून …
- ^4-62
  - before: कोणत्या व्यक्तीला “दृष्टीत अपयशी” म्हणतात? यात दृष्टीतील अपयश म्हणजे काय? “दानात अर्थ नाही, यज्ञात अर्थ नाही, आहुतीत अर्थ नाही, चांगल्या आणि वाईट रीतीने केलेल्या [लेखनभेद (Sī.): sukaṭadukkaṭānaṃ] कर्मांचे फळ, परिणाम नाही, हे जग न…
  - after: कोणत्या व्यक्तीला “दृष्टीत अपयशी” म्हणतात? यात दृष्टीतील अपयश म्हणजे काय? “दानात अर्थ नाही, यज्ञात अर्थ नाही, आहुतीत अर्थ नाही, चांगल्या आणि वाईट रीतीने केलेल्या [लेखनभेद (Sī.): sukaṭadukkaṭānaṃ] कम्मांचे फळ, परिणाम नाही, हे जग न…
- ^4-132
  - before: कोणत्या व्यक्तीला “दुर्जन” म्हणतात? इथे एखादी व्यक्ती जीवहत्या करते, न दिलेले घेते, इंद्रियसुखांबाबत गैरवर्तन करते, खोटे बोलते, निष्काळजीपणाला कारण ठरणाऱ्या दारू, मद्य आणि मादक पदार्थांचे सेवन करते – या व्यक्तीला “दुर्जन” म्हणतात…
  - after: कोणत्या व्यक्तीला “दुर्जन” म्हणतात? इथे एखादी व्यक्ती जीवहत्या करते, न दिलेले घेते, कामांबाबत मिथ्याचार करते, खोटे बोलते, निष्काळजीपणाला कारण ठरणाऱ्या दारू, मद्य आणि मादक पदार्थांचे सेवन करते – या व्यक्तीला “दुर्जन” म्हणतात. ^4-1…
- ^4-184
  - before: अशा प्रकारे मन एकाग्र, शुद्ध, उजळ, निर्दोष, मलिन करणाऱ्या गोष्टींपासून रहित, मृदू, कार्यक्षम, स्थिर आणि अचलतेपर्यंत पोहोचलेले असताना तो प्राण्यांच्या मृत्यू आणि जन्माच्या ज्ञानाकडे मन वळवतो. शुद्ध, माणसांच्या दृष्टीच्या पलीकडील द…
  - after: अशा प्रकारे चित्त समाहित, शुद्ध, उजळ, निर्दोष, मलिन करणाऱ्या गोष्टींपासून रहित, मृदू, कार्यक्षम, स्थिर आणि अचलतेपर्यंत पोहोचलेले असताना तो प्राण्यांच्या मृत्यू आणि जन्माच्या ज्ञानाकडे चित्त वळवतो. शुद्ध, माणसांच्या दृष्टीच्या पली…
- ^4-203
  - before: व्यक्ती कशी एकदा बुडाली की बुडालेलीच राहते? इथे एखादी व्यक्ती पूर्णपणे काळ्या, हानिकारक घटनांनी युक्त असते. अशा प्रकारे व्यक्ती एकदा बुडाली की बुडालेलीच राहते. व्यक्ती कशी वर येऊन पुन्हा बुडते? इथे एखादी व्यक्ती “हितकारक घटनांच्य…
  - after: व्यक्ती कशी एकदा बुडाली की बुडालेलीच राहते? इथे एखादी व्यक्ती पूर्णपणे काळ्या, अकुशल धम्मांनी युक्त असते. अशा प्रकारे व्यक्ती एकदा बुडाली की बुडालेलीच राहते. व्यक्ती कशी वर येऊन पुन्हा बुडते? इथे एखादी व्यक्ती “कुशल धम्मांच्या बा…

## Unresolved

1. The term verdicts, the NEW footnotes and the notes split wait for the user (above).
2. Hindi glosses ^4-121–123 / ^4-166: brackets dropped, words kept; the alternative is to drop them.
3. Marathi rāga: no pi-1 / pi-2 rendering or note to follow; the plain «आसक्ती» stays.
4. Marathi termbase: 110 citation forms are not literally in the text (shared plain / std forms; `termfix-dry.txt`).
5. Phase B not started.

# Phase B (2026-12-07)

All outputs are in `plain-out/`, with the repo-relative layout. Nothing was written into `AI_translation/`,
`3-TRANSFORMATIONS/` or `4-SYSTEM/`. There was no upload, API call, commit or network call. Scripts: `plain-fix/phaseB/`.

### Your decisions applied

- Term verdicts, the NEW footnotes (6 Hindi, 4 Marathi) and the notes split: as approved.
- Hindi ^4-121–123 and ^4-166: the added words go with the brackets, as at ^4-131 (`fix2/notes.py`). Counts 1 / 1 / 1 / 4.
  All Phase A checks were re-run and are OK (…पे०… 51, IDs, check2, titles 64 / 0). The Hindi termbase draft now has 181
  changed entries and 17 not literally in the text.
- While building the track, two Marathi Phase A bugs came out and were fixed. The whole chain was re-run with the same counts.
  - The mātikā rewrite had dropped a leading blank line.
  - «ती शिकवण» had matched inside «ती शिकवणीला» at ^4-189.

### Written

| | Hindi | Marathi |
|---|---|---|
| chapters (12 files each, identical to `out-pi1-final/`) | `AI_translation/hindi/pi-4-hindi-plain-rails_split_chapters/` | `AI_translation/marathi/…` |
| termbases (AI_translation and track, identical; sha1) | e7d0c59b | 9f43d06b |
| book (`merge_rails.py`; title unchanged) | cc34040e | 5b6c045f |
| track | 2b35306e | 8c18d87b |
| subtitle copy (new) | 62229e63 | 12ade0fb |
| linter / parser outputs | `pi-4-hindi-plain{,-subtitle}` | `pi-4-marathi-plain{,-subtitle}` |

- **Books:** HEAD's frontmatter, with termbase_approved 2026-12-06 and a "revised" line. 250 segments. The only «FAIL» is
  the definitions after the last ID, which is expected. Dashes: 233, the same as HEAD.
- **Tracks:**
  - text_id, edition_id, toc_id and aligned_to_edition_id are HEAD's.
  - 226 transclusions; `verify_transclusions` is ALL OK on the plain-out copies.
- **Upload copy** (the track itself):
  - 15 durchens `[^dN]`, with the editions named in the language. Pī. is new: «पी.टी.एस. संस्करण» / «पी.टी.एस. आवृत्ती».
  - The 78 spelling notes are dropped.
  - There is a blank line between the footnote and durchen definitions.
  - Footnotes: Hindi 57, Marathi 54.
  - Two inline notes stay: the unlabeled one at ^4-176 and the see-also at ^4-182.

### ↩️ markers (969 per track; every segment has the Pāli's piece count)

- **Carry-over and re-placing:**
  - The markers were carried over from the HEAD track. 0 were moved by the «…» anchors.
  - `refit` re-placed the units align_check flagged (Hindi 6, Marathi 7, the same units as in the HEAD tracks).
  - Then the Pāli-ellipsis, snap and punctuation passes ran, as for pi-3.
- **Scan:** `cutscan.py` looked for a ↩️ inside a durchen lemma or before a postposition / verb, plus every cut with no
  punctuation before it. All of those were read.
- **Moved by hand** (`fix8.py`) to where the Pāli piece ends: Hindi 12 cuts, Marathi 10. Each segment keeps the same words and
  the same marker count.
  - Hindi: ^4-37, 38, 120, 151, 171, 174 ×3, 182 ×3, 204.
  - Marathi: ^4-16, 64, 120, 171, 174 ×3, 182 ×3.
  - These are cuts before a postposition or verb («मृत्यु ↩️ के निकट», «वस्त्रही ↩️ परिधान»), inside a term («प्रज्ञा द्वारा ↩️
    मुक्ति»), inside the ^4-182 reference, and pieces one list item off the Pāli at ^4-171 / ^4-174 / ^4-182.
- **Durchen lemma:** the linter warned that the [^d9] lemma at ^4-176 ended in a closing quote. The marker now stands before
  the ”. The Marathi [^d11] lemma now reads as the text does («धम्म जाणून ती धम्माला …»).
- **Final checks** (both languages):
  - verify.py (skill): roundtrip true, 0 wrong counts;
  - align_check (`--pali 1-SOURCES/Text/pi-4.md`): 0 flagged, out of 202 / 199 comparable units;
  - midcheck: 0.
- Left as is (the same as HEAD and mirroring the Pāli's cut): cuts like «बाँधने वाले ↩️ पाँच संयोजनों» (*orambhāgiyānaṃ ↩️
  saṃyojanānaṃ*), and the Marathi «स्वतः ↩️ उच्च ज्ञानाने» in the *sayaṃ abhiññā* formula (7 segments).

### Subtitle copies, linter, parser

- **Subtitle copies (new):**
  - Built with `make_subtitle_copy.py`'s body() against `pi-4-subtitle.md` (`phaseB/subtitle.py --new`).
  - 1195 pieces each (969 + 226). The 1219 IDs are the root's, in order.
  - Frontmatter as the pi-3 copies, with no library IDs of their own (text_id, edition_id and toc_id are left out).
    translation_of and aligned_to_edition_id are those of `pi-4-subtitle.md`.
- **Linter and parser:** OK for all 4 files.
  - They were run offline with `phaseB/run_lint.py`:
    - the cached `languages.py` list was set before the first run;
    - `VAULT_API_BASE=http://127.0.0.1:9`;
    - sockets were refused.
  - 0 network attempts. `languages.py` is unchanged, and nothing was written into `4-SYSTEM/`.
  - Results: 226 / 1195 alignments, 15 durchens; footnotes 57 (Hindi), 54 (Marathi).
  - The remaining warnings are «footnote definitions are not grouped as d1…dK then f1…fM» and «alt_titles missing», as for
    pi-2 / pi-3.

### Still open

1. The Pī. edition name «पी.टी.एस. संस्करण / आवृत्ती» is new (pi-2 / pi-3 had no Pī. reading).
2. Two durchens differ only in form: *neva kho* and *dukkhassantaṃ karoti*. Keep them as durchens, or make them spelling
   notes?
3. Two notes stay inline in the upload copy: the unlabeled one at ^4-176 and the see-also at ^4-182.
4. Marathi *rāga*: the plain «आसक्ती» stays, since there is no pi-1 / pi-2 rendering to follow.
5. Termbase renderings not literally in the text: Hindi 17, Marathi 109. Nearly all are citation forms.
6. The brief's «378 pieces» matches no count I could find. The tracks have the Pāli's count in every segment: 969 markers in
   207 segments.
7. Not done: moving plain-out into place, upload, and commit. They are left for you.

### Fix after review: ^4-M-7 cuts (2026-12-07)

- **The fault:** in the Ekaka mātikā list (^4-M-7) the cuts were one item off from the Pāli. They were HEAD's cuts, carried
  over unchanged.
  - Pāli: cuts after (5) (12) (21) (29) (36) (42) (47) (51).
  - Hindi had (6) (11) (20) (29) (36) (41) (46) (51).
  - Marathi had (6) (12) (20) (29) (36) (42) (46) (51).
- **Why the checks missed it:** align_check excuses an anchor that is one piece off when it touches a cut on either side. That
  is right for «?», which may sit on either side of a cut. An item number, though, starts its item. When every cut in a list
  is one item off, every differing number touches a cut, so each one was excused. verify.py and midcheck check only counts and
  phrase ends. My own scans read only the line with the block ID, so they missed multi-line blocks.
- **The check, fixed** (in my work folder; the shared pi-2 script is unchanged):
  - `phaseB/align_check_strict.py`: no excuse for item numbers or labels.
  - `phaseB/itemcheck.py`: for every block with numbered items, it compares the item each cut follows with the Pāli's. It
    reads whole multi-line blocks.
  - Over the whole book, before the fix, both checks found only ^4-M-7 in each language. The HEAD tracks had 6 such blocks.
- **Fixed:** `phaseB/fix9.py` puts the cuts after the Pāli's items. That is Hindi 5 cuts moved (to 5, 12, 21, 42, 47) and
  Marathi 3 (to 5, 21, 47). The words are the same and there are still 969 markers.
- **Re-run, both languages, all OK:**
  - verify.py: roundtrip true, 0 wrong counts;
  - align_check: 0 flagged;
  - align_check_strict: 0 flagged;
  - itemcheck: 0 of 9 blocks differ;
  - midcheck: 0;
  - verify_transclusions: ALL OK.
- **Rebuilt in plain-out:**
  - tracks: Hindi 87fad8c5, Marathi 0ca9fbd6;
  - subtitle copies, 1195 pieces each: Hindi 6be79843, Marathi b03d2c84;
  - linter and parser outputs, run offline: OK for all 4 files, 0 network attempts, the same 2 warnings as before;
  - nothing was written into 4-SYSTEM.
- **Found, not fixed (outside pi-4):** the strict check flags the pi-3 Marathi plain track (pi-3 plain-out) at ^3-1 and
  ^3-2, one item off. The pi-3 Hindi track has 0.
