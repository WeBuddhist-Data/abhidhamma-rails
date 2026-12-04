# notes-5-12 (5-12-anulomapaccaniya-tikaduka.md, Dhammānulomapaccanīye tikadukapaṭṭhānaṃ)

Builder: build_5-12_vi.py (imports build_sample_vi, build_5-11_vi (with 5-10, 5-09, 5-05, 1-01A / B / C, 5-03, 5-04, 5-02, 4-10, 4-15, 4-16 …) and build_5-06_vi; their tables are extended in memory only; 5-11's lexicon is copied, not changed). 659 lines, 252 segments; check_chapter_ids OK, dashcheck 0 mismatches, verify_rails_vi OK, builder asserts OK. 7 lines identical in Pāli with 5-11 / 5-10 / 5-09 / 5-06 / 4-15 / 4-16 are byte-identical except ^7-66-147 (see Readings).

## Frames (5-09 / 5-10 / 5-11 division frames with the Tikaduka combined categories)
- Dhammānulomapaccanīye tikadukapaṭṭhānaṃ (niṭṭhitaṃ.) = Các quan hệ điều kiện theo bộ ba với bộ đôi trong chiều thuận rồi nghịch theo hiện tượng (đã hoàn tất.) (S.PATTHANA_IN_MODE + S.DHAMMA_MODE)
- A dhammaṃ paṭicca naB dhammo uppajjati Xpaccayā = Tùy thuộc vào hiện tượng <A> mà hiện tượng <naB> sinh khởi do điều kiện X (5-09)
- A dhammaṃ paccayā naB dhammo uppajjati Xpaccayā = Lấy hiện tượng <A> làm điều kiện mà hiện tượng <naB> sinh khởi do điều kiện X (family C)
- positive combined (basis, pañhā subject) = 4-16 / 4-15 «hiện tượng vừa <triplet member> vừa <pair member>», merged chain for «vừa» pair members: Kusalaṃ hetuṃ = hiện tượng vừa thiện vừa là gốc rễ; Kusalaṃ hetuñceva sahetukañca = hiện tượng vừa thiện, vừa là gốc rễ, vừa có gốc rễ; Kusalaṃ sahetukañceva na ca hetuṃ = hiện tượng vừa thiện vừa có gốc rễ nhưng không phải là gốc rễ; Anidassanaappaṭighaṃ cittasaṃsaṭṭhasamuṭṭhānaṃ = hiện tượng vừa không thấy được và không có tính va chạm, vừa hòa lẫn với tâm, vừa do tâm sinh ra
- negated combined (arising, pañhā dative) = 5-06 neg_comb_noun, Pāli order: nakusalo nahetu = hiện tượng vừa không phải loại thiện vừa không phải loại gốc rễ; naakusalo nahetu ceva naahetuko ca = … vừa không phải loại bất thiện, vừa không phải loại gốc rễ, vừa không phải loại không có gốc rễ; stacked nakusalo nahetu nasahetuko = … vừa không phải loại thiện, vừa không phải là gốc rễ, vừa không phải loại có gốc rễ; nasanidassanasappaṭigho āsavavippayutto nasāsavo = … vừa không phải loại thấy được và có tính va chạm, vừa không gắn liền với ô nhiễm, vừa không phải loại đối tượng của ô nhiễm; naanidassanaappaṭigho nocittasaṃsaṭṭhasamuṭṭhāno = hiện tượng không phải loại không thấy được và không có tính va chạm cũng không phải loại vừa hòa lẫn với tâm vừa do tâm sinh ra (5-06 exception)
- «no» = «na» in the arising slot (5-06 / 5-11): noāsavo, nosaññojano … nokileso, nocitto, nocittasamuṭṭhāno, nocittasahabhū, nocittānuparivattī, nocittasaṃsaṭṭhasamuṭṭhāna…, noupādā = hiện tượng … vừa không phải loại <member a>; na + member b: nanoāsavo / nano ca āsavo / nano āsavo, nanocitto, nanocittasamuṭṭhāno, nanocittasahabhū, nanoupādā = … không phải loại không phải là … / không phải loại không …
- kenaci: nakenaci viññeyyo = … không phải loại có thể được một loại thức nào đó nhận biết; nakenaci naviññeyyo = nanakenaci viññeyyo = … không phải loại không thể được một loại thức nào đó nhận biết
- Pañhā lines = build_1-01B_vi gives_sentence() (subject / dative registered in B.LEX): two members ca … ca on one dhammassa = «cho A và B» (^7-66-3, -83, -84)
- comma before «sinh khởi» after «sinh ra» / «phái sinh» (5-03 / 4-18 rule)

## Pieces cut by …pe… (new pieces, built from the frame strings)
- A dhammaṃ paṭicca naB dhammo…pe… = Tùy thuộc vào <A> mà <naB>… (the frame without «sinh khởi do …»)
- …pe… naB dhammo…pe… / naB ca naC ca dhammā…pe… = … hiện tượng <naB>… / … hiện tượng <naB> và hiện tượng <naC>…
- …pe… naB … dhammā uppajjanti hetupaccayā = … <naB> sinh khởi do điều kiện gốc rễ
- …paṭicca nakusalo…pe… naakusalo…pe… (bare triplet word) = … mà hiện tượng không phải loại thiện… hiện tượng không phải loại bất thiện…
- bare basis «Akusalaṃ nahetuṃ sahetukaṃ…», «Abyākataṃ…», «…pe… ganthaṃ…pe…» = Tùy thuộc vào hiện tượng …… (2-09 bare-accusative rule)
- A dhammaṃ paṭicca tīṇi (no ellipsis) = Tùy thuộc vào <A>, ba trường hợp
- …pe… satta pañhā = … bảy câu hỏi
- S dhammo naOassa…pe… (^7-66-18, cut before «dhammassa … paccayo») = <S> cho <naO>… (no verb, as written; reported)

## Headings
- X-ttika-Ydukaṃ = <Bộ ba về X> với <bộ đôi về Y> (4-16 TIKADUKA_HEAD; triplet names 5-03 / 5-11, short names full; pair names 5-04 DUKA_X); ajjhattadukaṃ = bộ đôi về những gì thuộc phần bên trong
- Xādidukāni = các bộ đôi về X và các mục khác (5-05); upādānādidukāni = 5-06; āsavagocchakaṃ = nhóm về ô nhiễm; piṭṭhidukaṃ = bộ đôi cuối
- chagocchakadukāni = các bộ đôi trong sáu nhóm [new; «sáu nhóm» = 4-17 / 5-05]
- Hetugocchakaṃ niṭṭhitaṃ. = Nhóm về gốc rễ đã hoàn tất. (3-06 / 4-15)

## Notes and count sentences (new)
- (Sahetukadukasadisaṃ.) = (Giống như bộ đôi về những gì có gốc rễ.); (lokiyadukasadisaṃ) = (giống như bộ đôi về thế gian) (pi-2 heading); (saṃkhittaṃ, cittadukasadisaṃ) = (đã được tóm lược, giống như bộ đôi về tâm)
- (Ete saṃkhittā, dukattayaṃ cittadukasadisaṃ.) = (Những phần này đã được tóm lược, ba bộ đôi giống như bộ đôi về tâm.)
- (Akusalaṃ tīṇi kātabbaṃ, abyākataṃ tīṇi kātabbaṃ.) = (Với thuật ngữ bất thiện, ba trường hợp nên được làm; với thuật ngữ không xác định về mặt đạo đức, ba trường hợp nên được làm.)
- (Asaṅkhataṃ appaccayasadisaṃ.) = (Thuật ngữ không do điều kiện tạo thành giống như thuật ngữ không có điều kiện.) (5-11 PADA pattern)
- (cha pañhā kātabbā) = (sáu câu hỏi nên được làm) (= 5-11); (Etena upāyena kenaci naviññeyye ekūnavīsati pañhā kātabbā.) = (Theo cách này, trong thuật ngữ không thể được một loại thức nào đó nhận biết, mười chín câu hỏi nên được làm.)
- (Sabbattha ekavīsa.) = (Ở mọi chỗ đều có hai mươi mốt.)
- (Sahajātavārampi…pe… sampayuttavārampi paṭiccavārasadisaṃ vitthāretabbaṃ.) = 4-15 «(Cả mục về sự cùng sinh… lẫn mục về sự gắn liền đều nên được trình bày chi tiết giống như mục về sự tùy thuộc.)»
- (Yathā kusalattike pañhāvārassa anulomampi … gaṇitaṃ, evaṃ gaṇetabbaṃ.) = 5-03 / 5-16
- instrumental «Xena N» = Với <X>, <N trường hợp>.: Akusalena tīṇiyeva = Với hiện tượng bất thiện, chỉ có ba trường hợp.; Kusalaṃ appaṭighena tīṇi = Với hiện tượng vừa thiện vừa không có tính va chạm, ba trường hợp.
- «A ca B ca N» / plural «Xāni N» = <X> có N trường hợp. (5-11 «Abyākato ekaṃ.»): Abyākatāni tīṇi = Các hiện tượng không xác định về mặt đạo đức có ba trường hợp.; Acetasikāni nava = Các hiện tượng không phải là yếu tố đồng hành với tâm có chín trường hợp.
- locative «Xe N»: Cittavippayutte tīṇi = Trong thuật ngữ không gắn liền với tâm có ba trường hợp. (4-10 «(Xmūlake N)» pattern)
- {hetuyā aṭṭha?} = [trường hợp điều kiện gốc rễ có tám?] (editorial brace rule)

## Readings (translated as written)
- ^7-66-147: the note «(Yathā kusalattike pañhāvārassa … gaṇitaṃ, evaṃ gaṇetabbaṃ.)» follows 5-03 / 5-16; 4-15 has the same Pāli as «(Như trong bộ ba về thiện, cả … lẫn … đã được đếm, nên đếm như vậy.)» (model-check exemption; for the harmonise pass).
- ^7-66-96 «Sanidassanasappaṭigho nasanidassano dhammo …» (negated pair word in the subject; expected sanidassano) = Hiện tượng vừa thấy được và có tính va chạm vừa không phải loại thấy được …
- ^7-66-100 «… kenaci viññeyyaṃ dhammaṃ paṭicca … nanakenaci viññeyyo …» (basis member a, arising na + member b) as written.
- ^7-66-104 third sentence «Anidassanasappaṭighaṃ sāsavañceva …» (the two before have Anidassanaappaṭighaṃ) as written.
- ^7-66-15 heading «1-6. Kusalattika-hetusahetukadukaṃ» (content is nahetusahetuka; 1-4 has the same heading) as written.
- ^7-66-83 «naanupannassa» = naanuppannassa (spelling, rendered as meant); ^7-66-27 «nano āsavo ca» = «nano ca āsavo» (word order, same Vietnamese); ^7-66-68 «Nevavipākanavipākadhammadhammaṃ nahetuñca dhammaṃ» (stray ca, one item).
- ^7-66-18 «Abyākato sanidassano dhammo nakusalassa nasanidassanassa…pe…»: cut before «dhammassa … paccayo»; no verb in Vietnamese (a reader may need «làm điều kiện …»).
- ^7-66-73 / -82 «hetuyā aṭṭhārasa / terasa {hetuyā aṭṭha?}»: the editor's query kept in «[…]».
Harmonise 2026-11-27: «(Yathā kusalattike pañhāvārassa anulomampi … gaṇitaṃ[,] evaṃ gaṇetabbaṃ.)» «(Như chiều thuận, … đã được đếm trong bộ ba về thiện, …)» → «(Như trong bộ ba về thiện, cả chiều thuận, chiều nghịch, chiều thuận rồi nghịch lẫn chiều nghịch rồi thuận của mục hỏi đáp đã được đếm, nên đếm như vậy.)», the majority form (4-02 and ~78 lines). (via build_5-03_vi)
Harmonise 2026-11-27 (batch 2): ^7-66-147: the MODEL_EXEMPT for the «(Yathā kusalattike pañhāvārassa … gaṇitaṃ, evaṃ gaṇetabbaṃ.)» note is removed: since batch 1 5-03 / 5-12 / 5-16 have 4-15's form (the majority, ~104 lines), the line is model-checked like every other. 0 lines.
Harmonise 2026-11-27 (batch 2): editor's query «{hetuyā aṭṭha?}» «[trường hợp điều kiện gốc rễ có tám?]» → «[phải chăng trường hợp điều kiện gốc rễ có tám?]» (= 5-15; a question takes a Vietnamese question word, style rule). 2 lines (324, 369).
Harmonise 2026-11-27 (batch 2): mirror 5-18: «(Asaṅkhataṃ appaccayasadisaṃ.)» «(Thuật ngữ … giống như thuật ngữ …)» → «(Phần về những gì không do điều kiện tạo thành giống như phần về những gì không có điều kiện.)», the form of 5-18 «(Saṅkhataṃ sappaccayasadisaṃ.)» and of the other pair-member references. 1 line (95; 5-14:39 follows).
