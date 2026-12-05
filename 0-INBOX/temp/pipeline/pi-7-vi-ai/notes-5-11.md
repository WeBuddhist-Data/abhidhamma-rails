# notes-5-11 (5-11-anulomapaccaniya-dukatika.md, Dhammānulomapaccanīye dukatikapaṭṭhānaṃ)

Builder: build_5-11_vi.py (imports build_sample_vi, build_5-10_vi (with 5-09, 1-01A / B / C, 5-03, 5-04, 5-02, 4-10, 4-16, 4-02 …) and build_5-05_vi; their tables are extended in memory only). 378 lines, 203 segments; check_chapter_ids OK, dashcheck 0 mismatches, verify_rails_vi OK, builder asserts OK. 6 lines identical in Pāli with 5-10 / 5-09 / 5-05 / 4-02 / 4-10 / 4-03 are byte-identical. build_5-17_vi.py did not exist at build time (MODELS lists 5-17's output: it is compared automatically once it exists).

## Frames (5-09 / 5-10 division frames with the Dukatika combined categories)
- Dhammānulomapaccanīye dukatikapaṭṭhānaṃ (niṭṭhitaṃ.) = Các quan hệ điều kiện theo bộ đôi với bộ ba trong chiều thuận rồi nghịch theo hiện tượng (đã hoàn tất.) (S.PATTHANA_IN_MODE + S.DHAMMA_MODE)
- A dhammaṃ paṭicca naB dhammo uppajjati Xpaccayā = Tùy thuộc vào hiện tượng <A> mà hiện tượng <naB> sinh khởi do điều kiện X (5-09)
- A dhammaṃ paccayā naB dhammo uppajjati Xpaccayā = Lấy hiện tượng <A> làm điều kiện mà hiện tượng <naB> sinh khởi do điều kiện X (family C)
- positive combined (basis, pañhā subject) = 4-02 / 4-10 D.dukatika_noun with the 5-10 positive pair members: Hetuṃ kusalaṃ = hiện tượng vừa là gốc rễ vừa thiện; Nahetuṃ kusalaṃ = hiện tượng vừa không phải là gốc rễ vừa thiện; Hetu ceva sahetuko ca kusalo = hiện tượng vừa là gốc rễ, vừa có gốc rễ, vừa thiện; Sahetuko ceva na ca hetu kusalo = hiện tượng vừa có gốc rễ nhưng không phải là gốc rễ vừa thiện; Nahetuṃ sahetukaṃ kusalaṃ = hiện tượng vừa không phải là gốc rễ nhưng có gốc rễ vừa thiện
- negated combined (arising, pañhā dative) = 5-05: nahetu nakusalo = hiện tượng vừa không phải loại gốc rễ vừa không phải loại thiện; nanahetu nakusalo = … vừa không phải loại không phải là gốc rễ …; nahetussa ceva naahetukassa ca nakusalassa = … vừa không phải loại gốc rễ, vừa không phải loại không có gốc rễ, vừa không phải loại thiện; stacked nahetu nasahetuko nakusalo / āsavavippayutto naanāsavo nakusalo = hiện tượng vừa không phải là gốc rễ, vừa không phải loại có gốc rễ, vừa không phải loại thiện / vừa không gắn liền với ô nhiễm, vừa không phải loại không phải là đối tượng của ô nhiễm, vừa …; nocittasaṃsaṭṭhasamuṭṭhāno nakusalo = hiện tượng không phải loại thiện cũng không phải loại vừa hòa lẫn với tâm vừa do tâm sinh ra (5-06; comma before «sinh khởi»)
- «no» = «na» in the arising slot (5-04 / 5-10 table): noāsavo, nosaññojano, nogantho, noogho, noyogo, nonīvaraṇo, noparāmāso, noupādāno, nokileso = hiện tượng vừa không phải loại ô nhiễm / xiềng xích / … vừa …
- Pañhā lines = build_1-01B_vi gives_sentence() (subject / dative registered in B.LEX): two members ca … ca on one dhammassa = «cho A và B» (^7-65-29, ^7-65-32); chain «…, pacchājātapaccayena paccayo, …» = «…, làm điều kiện bằng điều kiện sinh sau, …»
- runs of conditions sharing one count (family B has none) = 4-10: Ārammaṇe tīṇi, adhipatiyā upanissaye purejāte atthiyā avigate tīṇi = Trường hợp điều kiện đối tượng có ba, trường hợp điều kiện chủ đạo, điều kiện nương tựa mạnh mẽ, điều kiện sinh trước, điều kiện hiện diện và điều kiện chưa mất đi có ba

## New pair members (positive, pi-1 member b; cross-book asserted)
- nooghaṃ = hiện tượng … không phải là dòng lũ; noyogaṃ = … không phải là ách; nonīvaraṇaṃ = … không phải là chướng ngại; noupādānaṃ = … không phải là sự bám víu

## Headings
- Xduka-Yttikaṃ = <Bộ đôi về X> với <bộ ba về Y> (4-10 DUKATIKA_HEAD, 5-04 DUKA_X, 5-03 triplet headings; short names full)
- Xādidukāni- = Các bộ đôi về X và các mục khác với … (5-05 / 3-06): Hetusahetukādidukāni, Sappaccayādidukāni, Sanidassanādidukāni, Āsavasāsavādidukāni, Saññojanādidukāni
- Dvigocchakāni = Hai nhóm [new; cf. 5-05 Chagocchakāni «Sáu nhóm»]
- Nahetu-naārammaṇapaccayā = Phần không do điều kiện gốc rễ và phần không do điều kiện đối tượng (family A)

## Notes (new)
- (tīṇi) = (ba trường hợp); (Ekaṃ.) = (Một trường hợp.)
- (cittasamuṭṭhānameva, ārammaṇaṃ natthi) = (chỉ có những gì do tâm sinh ra, không có điều kiện đối tượng)
- (Etena upāyena nava pañhā kātabbā.) = (Theo cách này, chín câu hỏi nên được làm.); (Nava pañhā kātabbā.) = (Chín câu hỏi nên được làm.); Nava pañhā = Chín câu hỏi
- (Saṃkhittaṃ, hetuhetusampayuttadukaṃ hetusahetukadukasadisaṃ. …) = (Đã được tóm lược, bộ đôi về những gì vừa là gốc rễ vừa gắn liền với gốc rễ giống như bộ đôi về những gì vừa là gốc rễ vừa có gốc rễ. …)
- (Āsavaāsavasampayuttadukaṃ āsavasāsavadukasadisaṃ.) = (Bộ đôi về những gì vừa là ô nhiễm vừa gắn liền với ô nhiễm giống như bộ đôi về những gì vừa là ô nhiễm vừa là đối tượng của ô nhiễm.)
- (saṃkhittaṃ sappaccayasadisaṃ) = (đã được tóm lược, giống như phần về những gì có điều kiện) (comma added; «phần về» = 5-10)
- (Akusalaṃ kusalasadisaṃ.) = (Thuật ngữ bất thiện giống như thuật ngữ thiện.); (Anāgato atītasadiso.) = (Thuật ngữ thuộc tương lai giống như thuật ngữ thuộc quá khứ.)
- Abyākato ekaṃ. = Hiện tượng không xác định về mặt đạo đức có một trường hợp.
- Abyākatamūlaṃ = chuỗi khởi đầu bằng thuật ngữ không xác định về mặt đạo đức (S.CHAIN_FROM + PADA); tīṇiyeva / ekaṃyeva = chỉ có ba / một; dve = có hai; Abyākatamūle dve = Trong chuỗi khởi đầu bằng … có hai (4-10 «Xmūlake N»)
- paccayavasena = theo sự làm điều kiện; (Abyākatavāre sabbattha paccayavasena gaṇetabbaṃ.) = (Trong mục về hiện tượng không xác định về mặt đạo đức, ở mọi chỗ đều nên đếm theo sự làm điều kiện.)
- (Yathā kusalattike pañhāvāraṃ, evaṃ vitthāretabbaṃ.) = 4-16 / 5-10 wording

## Readings (translated as written)
- ^7-65-52 «nanocittasamuṭṭhāno» (basis cittasamuṭṭhānaṃ; expected nacitta…): na + nocittasamuṭṭhāna = «không phải loại không do tâm sinh ra».
- ^7-65-68 «nasappītiko akusalo» (na missing on the triplet word): «vừa không phải loại có sự hân hoan vừa bất thiện».
- ^7-65-29 «Nahetuṃ anidassanasappaṭighaṃ / anidassanaappaṭighaṃ … paṭicca nahetu …» (pattern elsewhere nanahetu): as written «vừa không phải loại gốc rễ …».
- ^7-65-32 «hetu ceva sahetuko kusalo ca» / «nana hetussa» (ca missing): same Vietnamese as the full forms.
- ^7-65-41 / -46 / -61 «Noāsavaṃ … paṭicca noāsavo …» (also saññojana, gantha, ogha, yoga, nīvaraṇa, parāmāsa, upādāna, kilesa): basis = pair member b, arising «no» = «na» (5-10 table).
- ^7-65-103 «novigate» = family B «không do điều kiện đã mất đi»; ^7-65-105 «noavigate» = «không do điều kiện chưa mất đi».
