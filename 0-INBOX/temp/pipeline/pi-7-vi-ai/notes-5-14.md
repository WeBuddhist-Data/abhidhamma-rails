# notes-5-14 (5-14-anulomapaccaniya-dukaduka.md, Dhammānulomapaccanīye dukadukapaṭṭhānaṃ)

Builder: build_5-14_vi.py (imports build_sample_vi and build_5-12_vi (with 5-11, 5-10, 5-09, 5-06, 5-05, 1-01A / B / C, 5-03, 5-04, 5-02, 5-08, 4-10, 4-15, 4-16 …); their tables are extended in memory only). 351 lines, 126 segments; check_chapter_ids OK, dashcheck 0 mismatches, verify_rails_vi OK, builder asserts OK. 4 lines identical in Pāli with 5-12 / 5-11 / 5-10 / 5-09 / 5-08 / 5-02 are byte-identical.

## Frames (5-09 division frames with the Dukaduka combined categories)
- Dhammānulomapaccanīye dukadukapaṭṭhānaṃ (niṭṭhitaṃ.) = Các quan hệ điều kiện theo bộ đôi với bộ đôi trong chiều thuận rồi nghịch theo hiện tượng (đã hoàn tất.) (S.PATTHANA_IN_MODE + S.DHAMMA_MODE)
- Anulomapaccanīyapaṭṭhānaṃ niṭṭhitaṃ. = Các quan hệ điều kiện trong chiều thuận rồi nghịch đã hoàn tất. (5-02 / 5-08 closing pattern, mode word S.VERSE_MODE «trong chiều thuận rồi nghịch»)
- A dhammaṃ paṭicca naB dhammo uppajjati Xpaccayā = Tùy thuộc vào hiện tượng <A> mà hiện tượng <naB> sinh khởi do điều kiện X (5-09); paccayā = Lấy hiện tượng <A> làm điều kiện mà … (family C)
- positive Dukaduka (basis, pañhā subject) = 5-02 P2.comb_list: Hetuṃ sahetukaṃ = hiện tượng vừa là gốc rễ vừa có gốc rễ; Hetuṃ hetuñceva sahetukañca = hiện tượng vừa là gốc rễ, vừa là gốc rễ, vừa có gốc rễ; Nahetuṃ nahetuṃ sahetukaṃ = hiện tượng vừa không phải là gốc rễ vừa không phải là gốc rễ nhưng có gốc rễ; Nahetuṃ nocittasaṃsaṭṭhasamuṭṭhānaṃ = hiện tượng không phải là gốc rễ cũng không phải vừa hòa lẫn với tâm vừa do tâm sinh ra
- negated Dukaduka (arising, pañhā dative) = 5-08 D8.dukaduka_noun over the 5-11 / 5-12 nominative / dative words: nahetu nasahetuko = hiện tượng vừa không phải loại gốc rễ vừa không phải loại có gốc rễ; nahetu nahetu nasahetuko = … vừa không phải loại gốc rễ, vừa không phải là gốc rễ, vừa không phải loại có gốc rễ (stacked head word un-negated); nanahetu āsavavippayutto nasāsavo = … vừa không phải loại không phải là gốc rễ, vừa không gắn liền với ô nhiễm, vừa không phải loại đối tượng của ô nhiễm; nahetu nocittasaṃsaṭṭhasamuṭṭhāno = hiện tượng không phải loại gốc rễ cũng không phải loại vừa hòa lẫn với tâm vừa do tâm sinh ra (5-06 / 5-08 exception, Pāli order on either side)
- Pañhā lines = build_1-01B_vi gives_sentence() (subject / dative registered in B.LEX): nahetussa nasahetukassa ca nanahetussa nasahetukassa ca dhammassa = cho A và B
- comma before «sinh khởi» after «sinh ra» (5-03 / 4-18 rule)

## New negated words (na + the pi-1 member, 5-04 rule)
- nacittavisaṃsaṭṭho = hiện tượng … không phải loại không hòa lẫn với tâm
- nana ca hetu = nanahetu = … không phải loại không phải là gốc rễ (5-08 rule, nominative)
- nanocittānuparivattī / nanocittasaṃsaṭṭhasamuṭṭhāno / …sahabhū / …ānuparivattī = … không phải loại không vận hành theo tâm / không phải loại không phải vừa hòa lẫn với tâm vừa do tâm sinh ra (vừa cùng tồn tại với tâm / vừa vận hành theo tâm) (5-12 rule)

## Headings
- X-Y = <X> với <y> (5-08 DUKADUKA_HEAD; pair names 5-02 / 5-08 / 5-04)
- Xdukādi = bộ đôi về X và các mục khác (5-10): cūḷantaradukādi = bộ đôi xen giữa nhỏ và các mục khác; mahantaradukādi = bộ đôi xen giữa lớn và các mục khác; dassanenapahātabbadukādi = bộ đôi về những gì cần dứt bỏ bằng sự thấy chân lý và các mục khác; hetudukādi = bộ đôi về gốc rễ và các mục khác
- hetusahetukādidukāni = các bộ đôi về những gì vừa là gốc rễ vừa có gốc rễ và các mục khác (5-05 / 5-11)
- saññojanādigocchakaṃ / Saññojanagocchakādi = nhóm về xiềng xích và các mục khác; Upādānagocchakādi = Nhóm về sự bám víu và các mục khác [new]

## Notes and count sentences (new)
- (Sahetukasadisaṃ.) = (Giống như phần về những gì có gốc rễ.); (Lokiyasadisaṃ.) = (Giống như phần về những gì thuộc thế gian.) («phần về» reference form, 5-10)
- (Hetusahetukadukasadisaṃ.) = (Giống như bộ đôi về những gì vừa là gốc rễ vừa có gốc rễ.) (5-12 Xdukasadisaṃ)
- (Sabbattha pañhe saṃkhittaṃ.) = (Ở mọi chỗ, các câu hỏi đã được tóm lược.)
- (Etena upāyena sabbattha vitthāretabbaṃ.) = (Theo cách này, ở mọi chỗ đều nên được trình bày chi tiết.)
- (saṃkhittaṃ. Nayavasena vitthāretabbaṃ) = (đã được tóm lược. Nên được trình bày chi tiết theo phương pháp); nayavasena = theo phương pháp
- tīṇimeva = chỉ có ba trường hợp (= 5-11 / 5-12 tīṇiyeva)
- frame + count word without a full stop («… hetupaccayā ekaṃ…») = «… do điều kiện gốc rễ, một trường hợp…» (comma; 5-12 «Tùy thuộc vào <A>, ba trường hợp»)
- Ekaṃ (sabbattha pañca.) = Một trường hợp (ở mọi chỗ đều có năm.)

## Readings (translated as written)
- ^7-68-43 «Hetuñceva sahetukaṃ hetuṃ», ^7-68-54 «Āsavañceva sāsavaṃ hetuñca»: the closing «ca» of the ceva pair is missing; same Vietnamese as the full form.
- ^7-68-43 / -44 arising «naahetuko ceva nana ca hetu nanahetu», ^7-68-6 / -7 «… ceva nanahetu ca»: the negated «na ca hetu» member and the negated hetu word both stand, so «không phải loại không phải là gốc rễ» appears twice (as written).
- ^7-68-35 … -37 «nanocittasaṃsaṭṭhasamuṭṭhāno…» = na + pi-1 member b (double negation as written).
- ^7-68-40 «Nahetuṃ araṇaṃ dhammaṃ paccayā nanahetu … / nahetu …»: the basis is the same in all three sentences.
- ^7-68-45 «(Saṅkhataṃ sappaccayasadisaṃ).», ^7-68-9 «…pe….»: punctuation kept as in the Pāli (the «…pe….» ends in «…»).
Harmonise 2026-11-27 (batch 2): «(Asaṅkhataṃ appaccayasadisaṃ.)» → «(Phần về những gì … giống như phần về những gì …)» via build_5-12_vi (identical Pāli). 1 line (39).
