# pi-7 Vietnamese rails: review fixes (log)

## F1: chapters 1-00 … 2-17 and the shared functions of 1-01 / 1-02

Before the first edit all 73 builders reproduced their files. Changed lines (final text against the text before F1): 1-01 75, 1-02 13, 1-03 49, 1-04 80, 1-05 18, 2-01 174, 2-02 15, 2-03 57, 2-04 93, 2-05 20, 2-06 13, 2-07 19, 2-08 13, 2-10 12, 2-11 1, 2-12 11, 2-13 8, 2-14 12, 2-15 15, 2-16 7, 2-17 44; by the shared functions also 3-01 82, 3-02 51, 3-03 54, 3-04 39, 3-05 45, 3-07 34, 3-08 38, 3-09 203, 3-10 47, 4-01 164, 4-02 1, 4-12 1, 4-15 1, 4-21 1, 5-01 1, 5-10 1, 5-12 1. 1-00, 2-09, 3-06 and the rest: none. 1-05 and 3-08 were written a second time (2 lines each: ^7-6-10, ^7-6-12; ^7-31-35, ^7-31-37); whether those lines are already in the counts above was not checked.

### Shared functions (1-01)
- `list_clause` (called by tr_expl): the cut list bāhiraṃ… āhārasamuṭṭhānaṃ… utusamuṭṭhānaṃ… joins only «… ekaṃ mahābhūtaṃ»; before vatthuṃ, khandhe, plural mahābhūte, āpodhātuṃ or a bare «ekaṃ mahābhūtaṃ…» its members stay alone as cut pieces; asaññasattānaṃ stays with the noun when the product is kaṭattārūpa / rūpajīvitindriya. `panha_chunks` likewise (^7-23-52). A capital «Bāhiraṃ…» joins like the small letter (^7-2-279, ^7-5-4, -13, -17, -40, ^7-12-27).
- `long_mod` / `join_and` (np_vi, products_vi; 2-01's coord_np): D1 «, cùng với». Test: the phrase ends in a «với / bằng / có / không phải là» modifier (last part after a comma or «nhưng»).
- `set_vara` / VARA_STATE: the vāra of the line, for D3 (`vatthuṃ Xpaccayā`) and for cut heads.
- `dieu_ay` / `tam_is_deed`: D2. The nearest antecedent before «taṃ» in the line decides; deeds: dānaṃ, sīlaṃ samādiyitvā, uposathakammaṃ, suciṇṇāni.
- `front_verb`: «nhìn thấy rõ / thỏa thích / lấy / nương tựa vào» before the cut list; «mắt… là vô thường» gets the verb.
- `cut_heads`: «Xaṃ…pe… Ypaccayā» takes the vāra's verb; no comma or semicolon after a cut «…» unless the Pāli has one; a final stop before «(n)».
- `put_mods`: «các chi phần thiện của tầng thiền» (A4); an «là …» modifier stays last.
- SUBKIND pacchājātā «sinh sau»; the label without a dash takes a colon (1-01 and 1-02).
- tr_panha: the owner (sekkhānaṃ, arahato, ariyānaṃ, vuṭṭhahantassa) stands with its noun, or «đối với …,» before the frame (maggo sekkhānaṃ).
- A15 (nānākhaṇikā spelling only), A16, A17, A11.

### Shared functions (1-02)
np_simple (a member before «thuộc phần bên ngoài… / ở chúng sinh Vô Tưởng»); vipākassa vitakkassa / vicārassa / cittassa one phrase; two members with kāya / kabaḷīkāra āhāra «, loại A và loại B»; «sau khi bố thí với tâm X»; nirodhā vuṭṭhahantassa «của người …»; piece_vi keeps «và» (āvajjanāya mohassa ca).

### Single chapters
1-03 (A5, A13), 1-04 (^7-5-1), 1-05 (^7-6-10, -12), 2-01 (^7-7-37, ^7-U292, ^7-7-65, coord_np, «chỗ ở…» ^7-11-56, «các khối không có …» ^7-11-33), 2-02 (A5, A6, A8), 2-04 (^7-10-95), 2-05 note, 2-06 (M11), 2-11 (M12), 2-12 («mà bố thí»), 2-13 (M4; `category_first` for 2-14, 2-16: M1, M6), 2-14 (M5), 2-17 (M2 «gồm loại A, cùng loại B», a label in a note), 3-08 (the label Pacchājāto).

## F2: chapters 3-01 … 4-01 (findings r5 … r8), the corrections to F1, shared functions

Changed lines (final text against the text before F2, review\f2_count.py): 1-01 20, 1-03 15, 1-04 31, 1-05 9, 2-01 110, 2-03 20, 2-04 26, 2-05 9, 2-06 7, 2-07 12, 2-10 7, 2-12 3, 2-13 1, 2-14 1, 2-15 10, 2-17 8, 3-01 38, 3-02 26, 3-03 32, 3-04 23, 3-05 37, 3-07 16, 3-08 9, 3-09 107, 3-10 34, 4-01 94 (705 in all). 1-00, 1-02, 2-02, 2-08, 2-09, 2-11, 2-16, 3-06 and 4-02 … 5-20: none.

### Corrections to F1
SUBKIND pacchājātā «sinh ra sau» again (1-01; 3-08 pacchājāto likewise); the label pacchājātaṃ stays «sinh sau» (termbase). 2-14 ^7-20-22: the fourth «…» (2-13's own rule «X là vô thường… nhìn thấy rõ…»; the SLIP that merged the two cuts removed).

### Shared functions (1-01, 1-02)
- `tr_expl` / `panha_chunks`: a cut «kāyaviññāṇasahagataṃ…pe…» is its own cut member («có thức qua thân đi kèm… lấy một khối X và …»), never fused with the next noun.
- `list_clause` / `panha_chunks`: the cut list before «asaññasattānaṃ ekaṃ mahābhūtaṃ…» (no verb) and before «asaññasattānaṃ mahābhūtā» stands alone; a list without inner cuts («bāhiraṃ āhārasamuṭṭhānaṃ utusamuṭṭhānaṃ…pe… dve mahābhūte») too; its members joined with «, », not «hay».
- `join_items` (with join_and): D1 for two or more items, also in the pañhā subjects (tr_panha, panha_np_only), narrative objects and subjects, products (3-01, 3-03, 3-09); «A, cùng với B, và C, cùng với D» for two groups; «lĩnh vực không có gì cả» is no long modifier.
- vara_clause / 2-01: D3 for khandhe, vitakkaṃ, vicāraṃ, mohaṃ, «khandhe ca X» + vippayuttapaccayā (Aṭṭhakathā ^7-334: «khandhe nissāya vippayuttapaccayā uppajjanti»).
- `second_cut`: «X aniccato…pe… vipassati…pe…» keeps both «…» (3-04, 3-09, 4-01).
- `tidy_line`: the verb after the cut deeds («giới hạnh… ngày trai giới… thỏa thích, vui thích việc ấy»); «thì quán xét tầng thiền…» / under adhipati «thì lấy con đường làm điều trân trọng…»; a verb wedged into a dative list before the list; a genitive cut before its parikammaṃ «của X…»; «làm phát sinh tầng thiền… sự thấu suốt… thành tựu thiền»; «A, B và C» where the Pāli has «A Bñca C»; «một yếu tố cơ bản ở chúng sinh Vô Tưởng…»; «hai khối và…» exactly where the Pāli has «dve khandhe / khandhā ca…pe…», else «hai khối…» (rule, book-wide; 0 differences).
- 1-02 frag_vi: «ariyā maggaṃ…pe…» «quán xét»; «thức ăn X trong vai trò dưỡng chất» (not after a compound member with «và / nhưng»).
- 3-01: VA_WORDS (nouns with their own «và» never split: uể oải và đờ đẫn, giới hạnh và nghi thức); LINE_FIX (vocab): one-place fixes where the Pāli is cut or mispointed.

### Single chapters
3-02 ^7-25-79, 3-04 ^7-27-30 and 3-01 ^7-24-116 (cut noun «một khối»); 3-03 «các gốc rễ là X và các gốc rễ không phải là X» (also the ceva pairs); 3-05 ^7-28-116; 3-07 ^7-30-5, ^7-30-51; 3-08 and 3-10 «các chi phần của con đường vốn là …»; 3-09 ^7-32-74, -124, -209, -220, -360, -391, -404; 3-10 ^7-U409, ^7-33-24, -83, -112; 4-01 ^7-35-71, -101, -147, -162, -166, -170, -172, -176, -231, -351, -353.

## F3: chapters 4-02 … 5-20 (findings r9 … r12), 4-01 ^7-35-173, shared functions

Changed lines (final text against the text before F3, review\f3_count.py): 1-01 3, 3-09 1, 4-01 3, 4-02 1, 4-04 5, 4-05 3, 4-06 7, 4-07 6, 4-08 3, 4-09 5, 4-10 5, 4-11 2, 4-12 2, 4-13 7, 4-14 7, 4-15 6, 4-16 1, 4-21 6, 5-01 4, 5-02 14, 5-04 35, 5-05 12, 5-06 12, 5-07 2, 5-08 19, 5-09 1, 5-10 10, 5-11 12, 5-12 17, 5-13 3, 5-14 18, 5-15 1, 5-16 1, 5-17 49, 5-18 24, 5-19 5, 5-20 20 (332 in all). The other chapters: none.

### Shared functions
- 1-01 `cut_heads`: a bare cut basis later in the line («… Akusalaṃ dhammaṃ…pe…») also takes the vāra's verb (^7-2-341, -352, -355); the final stop before «(1) (đã được tóm lược.)» (^7-49-16, -124, ^7-50-30, ^7-55-56).
- 1-01 `tidy_line`: «… uppajjati hetupaccayā ekaṃ.» «…, có một» (3-09, 5-04, 5-14, 5-20).
- 3-01 LINE_FIX: an optional fourth element, the number of places in the line.
- 4-02 `title_join`: «cùng với» also after a first title that ends with a verb phrase (VERB_END); «…, cùng với» after a title with a colon (termbase «sáu nhóm: …»). 5-06, 5-07, 5-12, 5-13, 5-18, 5-19 now use it.
- 4-03 `vara_note`: no «cũng» before the cut in «-vāropi …pe…» lists (34 lines); the «-vārepi» lists unchanged.
- 5-02 / 5-14 / 5-15: D8, COINCIDE removed (comma join); ^7-56-19 (1-5) keeps the pair member (PAIR_FIX).
- 5-03 `neg_ceva_noca`: D9 «vừa … vừa …». 5-04: D7 (sixth pair, fixed part «không phải là gốc rễ»; also ^7-62-7, the last two lines, as 5-02's 1-5).

### Single chapters
4-01 ^7-35-126, -160, -173 (the verb before the dative list; no attribute taken from the dative); 4-02 ^7-36-114; 4-06 ^7-40-11; 4-10 ^7-44-22, -91; 4-11 ^7-45-19, -27; 4-13 ^7-47-26, -61, -76; 4-21 «11-100.» …; 5-02 ^7-56-43; 5-04 ^7-58-56; 5-05 ^7-59-6; 5-06 ^7-60-32, -82; 5-09 ^7-63-7; 5-10 D6, ^7-64-14, the heading Parāmāsadukāni; 5-11 ^7-65-36; 5-12 ^7-66-14, -18, the queries «phải chăng … ?» (also 5-15); 5-13 ^7-67-33; 5-14 ^7-68-49, -81; 5-17 … 5-20 gaṇitakena, dukamūla, -mūle, «natthi» notes, ^7-71-11, -20, -82, -86, -88, -107, -127, ^7-72-6, -37, ^7-73-27, -43, -48, ^7-74-51; the headings Cūḷantaradukāni, Mahantaradukāni, Piṭṭhidukāni, chagocchakadukāni «các bộ đôi …».

### Left
D4, D5, D11 … D15 items; «cho …» after the last condition in a pure cut chain (^7-57-9, ^7-74-92: the frame of about 480 lines in 1-01 … 4-01) and after the first in a chain with commas, counts or notes (^7-70-60, ^7-74-89, 25 more): one rule, kept; the padaṃ headings «Thuật ngữ gắn liền với …» / «… không có điều gì cao hơn» (the locked pattern of every padaṃ heading); ^7-38-14, ^7-65-36's «phần về những gì có điều kiện» (termbase sappaccayasadisaṃ); «Xādidukāni» singular (termbase); nasanidassanasappaṭigha scope (no decision).
