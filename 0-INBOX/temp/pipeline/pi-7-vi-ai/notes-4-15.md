# notes-4-15 (4-15-tikaduka-hetuduka.md, Vietnamese zero-shot)

Builder: build_4-15_vi.py (imports build_sample_vi, 1-01A, 1-01B, 1-01C, 4-10, 5-03, 4-16, and the mirror 4-02 whose
Paṭicca / pañhā / count handlers and the 3-03 chain handler it reuses at run time). 1928 Pāli lines, 579 segments.
179 lines identical in Pāli with 4-02 / 4-16 … 4-20 are byte-identical in Vietnamese.

## Frames and terms (Pāli = tiếng Việt)
Dhammānulome tikadukapaṭṭhānaṃ = Các quan hệ điều kiện theo bộ ba với bộ đôi trong chiều thuận theo hiện tượng
X-ttika-hetudukaṃ = Bộ ba về X với bộ đôi về gốc rễ
kusalaṃ hetuṃ dhammaṃ = hiện tượng vừa thiện vừa là gốc rễ (4-16 rule, triplet member first; members pi-1 via 5-03 / 3-01)
kusalo hetu ceva sahetuko ca = hiện tượng vừa thiện, vừa là gốc rễ, vừa có gốc rễ (4-16 merge)
kusalo sahetuko ceva na ca hetu = hiện tượng vừa thiện vừa có gốc rễ nhưng không phải là gốc rễ
kusalo nahetu sahetuko = hiện tượng vừa thiện vừa không phải là gốc rễ nhưng có gốc rễ
Hetupadaṃ = Thuật ngữ gốc rễ (a «là N» member gives the bare noun, coordinator pair-heading rule)
Nahetupadaṃ / Ahetukapadaṃ / Hetuvippayuttapadaṃ = Thuật ngữ không phải là gốc rễ / không có gốc rễ / không gắn liền với gốc rễ
Sahetukanahetupadaṃ / Hetusampayuttanahetupadaṃ / Nahetuahetukapadaṃ = Thuật ngữ có gốc rễ nhưng không phải là gốc rễ / gắn liền với gốc rễ nhưng không phải là gốc rễ / không phải là gốc rễ và không có gốc rễ
Nahetupadapaccayacatukkaṃ = Bộ bốn về điều kiện của thuật ngữ không phải là gốc rễ
Hetugocchakaṃ niṭṭhitaṃ = Nhóm về gốc rễ đã hoàn tất
(Sahajātavārepi paccayavārepi nissayavārepi saṃsaṭṭhavārepi sampayuttavārepi sabbattha tīṇi.) = (Cả trong mục về sự cùng sinh, mục về sự làm điều kiện, mục về sự nương tựa, mục về sự hòa lẫn và mục về sự gắn liền, ở mọi chỗ đều có ba.)
(Aññamaññanissayapaccayā sahajātapaccayasadisā). = (Điều kiện lẫn nhau và điều kiện nương tựa đều giống như điều kiện cùng sinh).
(Sahajātavārampi…pe… sampayuttavārampi paṭiccavārasadisaṃ vitthāretabbaṃ.) = (Cả mục về sự cùng sinh… lẫn mục về sự gắn liền đều nên được trình bày chi tiết giống như mục về sự tùy thuộc.)
(Yathā saṃkiliṭṭhattikahetudukaṃ, evaṃ vitthāretabbaṃ.) = (Như bộ ba về những gì bị phiền não làm vẩn đục với bộ đôi về gốc rễ, nên được trình bày chi tiết như vậy.)
… hetupaccayā (ekaṃ). … (dve). … (satta). = … (một). … (hai). … (bảy). (sentences numbered in words)
uppannā / anuppannā / uppādī hetū = các gốc rễ đã sinh khởi / chưa sinh khởi / sẽ sinh khởi
sampayuttakānaṃ hetūnaṃ = các gốc rễ gắn liền với chúng (= 3-01)
paṭisandhikkhaṇe…pe… = vào khoảnh khắc kết nối tái sinh… (= 3-03)
Count words: cuddasa mười bốn, soḷasa mười sáu, ekavīsa hai mươi mốt, tevīsa hai mươi ba, pañcavīsa hai mươi lăm, aṭṭhavīsa hai mươi tám, tiṃsa ba mươi, tettiṃsa ba mươi ba, pañcatiṃsa ba mươi lăm, sattatiṃsa ba mươi bảy

## Slips rendered as meant
- ^7-49-107 «upekkhāsahagato nahetudhammo» (spacing); ^7-49-197 «Maggādhipati nahetuṃ dhammaṃ» (acc. ending) and «paṭicca maggādhipatiṃ nahetu dhammo» (nom. ending).
- ^7-49-145 «anantare cha samanantare cha» (comma); ^7-49-178 «adhipatiyā pañca…pe. …»; ^7-49-141 «vitthārebbaṃ»; ^7-49-16 «(saṃkhittaṃ.)» capitalised (as 4-16).
- ^7-49-144 «(2)…Pe….» = «(2)…».

## Kept as written (for the review)
- Two headings numbered «11-1.» (Sekkhattika and Parittattika; Paritta should be 12-1).
- ^7-49-79 «(Yathā sahajātavārampi… sampayuttavārampi evaṃ vitthāretabbaṃ.)»: stray «Yathā»? translated as written («Như cả … lẫn …, nên được trình bày chi tiết như vậy»).
- ^7-49-93 count line ends «…sattatiṃsa, (saṃkhittaṃ).» (stray comma kept); «Nahetupadaṃ.» as a text line (^7-49-84).
Harmonise 2026-11-27 (batch 2): two members joined by ca … ca on ONE dhammassa «cho A và cho B» → «cho A và B», exactly what build_1-01B_vi's gives() produces («kusalassa ca abyākatassa ca dhammassa»; coordinator family-B rule); runs of three or more datives keep «cho a, cho b và cho c». Builder: _register_b(). 20 lines.
