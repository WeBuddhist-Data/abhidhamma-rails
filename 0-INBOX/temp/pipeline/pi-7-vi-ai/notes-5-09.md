# notes-5-09 (5-09-anulomapaccaniya-tika.md, Dhammānulomapaccanīye tikapaṭṭhānaṃ)

Builder: build_5-09_vi.py (imports build_sample_vi, build_1-01A_vi, build_1-01C_vi, build_1-01B_vi, build_5-03_vi,
build_4-10_vi; their tables are extended in memory only). 373 lines, 145 segments; check_chapter_ids OK, dashcheck
0 mismatches, verify_rails_vi OK, builder asserts OK.

## Division frames (SET HERE for the anulomapaccanīya division, 5-09 … 5-14)
Positive basis, negated outcome. Positive side = family A / pi-1 wording «hiện tượng <pi-1 member>» (S.CAT_NOUN,
«là» kept: vipāka «hiện tượng là quả của nghiệp»); negated side = 5-03 N.neg_noun «hiện tượng không phải loại <X>»
(«là» dropped); the explanation after the dash = family A (A.distribution) unchanged.
- Dhammānulomapaccanīye tikapaṭṭhānaṃ = Các quan hệ điều kiện theo bộ ba trong chiều thuận rồi nghịch theo hiện tượng
  (S.PATTHANA_IN_MODE + S.DHAMMA_MODE; = 5-03 «… trong chiều nghịch …», 5-01 «… với bộ ba trong chiều thuận …»;
  for 5-10 … 5-14 put «theo bộ đôi», «theo bộ đôi với bộ ba», «theo bộ ba với bộ đôi», «theo bộ ba với bộ ba»,
  «theo bộ đôi với bộ đôi» before «trong chiều thuận rồi nghịch theo hiện tượng»). NB S.translate_heading_text does
  not parse «Dhammā…» (its regex wants «Dhamma\S+»): build the heading from the two tables as here.
- Dhammānulomapaccanīye tikapaṭṭhānaṃ niṭṭhitaṃ. = Các quan hệ điều kiện theo bộ ba trong chiều thuận rồi nghịch theo hiện tượng đã hoàn tất.
- A dhammaṃ paṭicca naB dhammo uppajjati Xpaccayā = Tùy thuộc vào hiện tượng <A> mà hiện tượng không phải loại <B> sinh khởi do điều kiện X
- … nahetupaccayā = … sinh khởi không do điều kiện gốc rễ (sample negative ablative)
- A dhammaṃ paṭicca naB ca naC ca dhammā uppajjanti … = Tùy thuộc vào hiện tượng <A> mà hiện tượng không phải loại <B> và hiện tượng không phải loại <C> sinh khởi … (three: «…, … và …»)
- Añca Cñca dhammaṃ paṭicca … = Tùy thuộc vào hiện tượng <A> và hiện tượng <C> mà … (= family A / 1-04)
- A dhammaṃ paṭicca naB dhammo uppajjati hetupaccayā – <dist> = … do điều kiện gốc rễ – <family A distribution>
- A dhammo naB dhammassa Xpaccayena paccayo = Hiện tượng <A> làm điều kiện bằng điều kiện X cho hiện tượng không phải loại <B>
- A dhammo naB ca naC ca dhammassa Xpaccayena paccayo = … cho hiện tượng không phải loại <B> và cho hiện tượng không phải loại <C> (three: «cho a, cho b và cho c»; family B)
- frames cut by …pe… / … : the next frame after «… » starts lower case («… tùy thuộc vào hiện tượng …», «… hiện tượng …»)
- one-word compounds «Vipākadhammadhammaṃ», «navipākadhammadhammo», «nanevavipākanavipākadhammadhammassa» (dhamma merged
  into the category word) = the same frames as the two-word forms.
- The negation stays on the member as written; a negated SUBJECT in a pañhā line is rendered as written («Hiện tượng
  không phải loại …», ^7-63-51).

## Notes and other formulas (new or confirmed here)
- (Cittasamuṭṭhānarūpameva ettha vattati, ekūnavīsati pañhā kātabbā.) = (Ở đây chỉ có vật chất do tâm sinh ra được áp dụng, mười chín câu hỏi nên được làm.) (kātabbā = family C «nên được làm»)
- Paccanīyaṃ vitthāretabbaṃ. = Chiều nghịch nên được trình bày chi tiết.
- Pañhāvāraṃ vitthāretabbaṃ. = Mục hỏi đáp nên được trình bày chi tiết.
- Pañhāvārampi vitthāretabbaṃ. = Mục hỏi đáp cũng nên được trình bày chi tiết. (= 5-02 without evaṃ)
- Pañhāvāre na sadisaṃ. = Trong mục hỏi đáp thì không giống.
- Vitthāretabbaṃ. = Nên được trình bày chi tiết.
- Paccayavārepi hetuyā chabbīsa, … = Cả trong mục về sự làm điều kiện, trường hợp điều kiện gốc rễ có hai mươi sáu, … (4-15 «cả trong …, …»)
- vāra lists «Xvārampi Yvārampi … vitthāretabbaṃ / paṭiccavārasadisaṃ» = «Cả X lẫn Y đều nên được trình bày chi tiết / đều giống như mục về sự tùy thuộc»; more items «, », «… » where the Pāli has …pe…, the last pair «lẫn», but «và» after «mục về sự hòa lẫn» (asserted equal to 5-03's five-vāra note and 4-10's «cả mục về sự cùng sinh… lẫn mục hỏi đáp / mục về sự gắn liền …»):
  - Sahajātavārampi paccayavārampi vitthāretabbaṃ = Cả mục về sự cùng sinh lẫn mục về sự làm điều kiện đều nên được trình bày chi tiết
  - Nissayavārampi saṃsaṭṭhavārampi sampayuttavārampi paṭiccavārasadisaṃ = Cả mục về sự nương tựa, mục về sự hòa lẫn và mục về sự gắn liền đều giống như mục về sự tùy thuộc
  - Sahajātavārampi paccayavārampi nissayavārampi saṃsaṭṭhavārampi sampayuttavārampi vitthāretabbaṃ = Cả mục về sự cùng sinh, mục về sự làm điều kiện, mục về sự nương tựa, mục về sự hòa lẫn và mục về sự gắn liền đều nên được trình bày chi tiết
  - Sahajātavārampi…pe… sampayuttavārampi pañhāvārampi vitthāretabbaṃ = Cả mục về sự cùng sinh… mục về sự gắn liền lẫn mục hỏi đáp đều nên được trình bày chi tiết (5-02 pattern)
  - (… pañhāvārampi sabbattha vitthāretabbaṃ). = (… lẫn mục hỏi đáp, ở mọi chỗ đều nên được trình bày chi tiết).
- (Cha pañhā.) / (Pañca pañhā.) / (pañca pañhā) = (Sáu câu hỏi.) / (Năm câu hỏi.) / (năm câu hỏi) (= 1-03 «(Bảy câu hỏi)»)
- (Cha pañhā, saṃkhittaṃ.) = (Sáu câu hỏi, đã được tóm lược.)
- (Saṃkiliṭṭhasaṃkilesikattikasadisaṃ.) = (Giống như bộ ba về những gì bị phiền não làm vẩn đục.)
- (mahābhūtā natthi) = (không có các yếu tố cơ bản)
- sukhavedanā (what arises) = cảm giác dễ chịu (pi-1 member wording)
- sukhāya vedanāya sampayutte khandhe / sampayuttaṃ ekaṃ khandhaṃ = các khối / một khối gắn liền với cảm giác dễ chịu (= 1-02)
- bare «mahābhūtaṃ…pe…» = tùy thuộc vào yếu tố cơ bản… (2-09 bare-accusative rule)
- bare «vipākābyākataṃ kiriyābyākataṃ…pe…» = tùy thuộc vào hiện tượng không xác định về mặt đạo đức thuộc quả của nghiệp hay mang tính chức năng… (= family C ^7-2-343 «vipākābyākataṃ…pe…» with «hiện tượng»)
- numbers: ekūnavīsa / ekūnavīsati mười chín, pannarasa mười lăm, chabbīsa hai mươi sáu, aṭṭhārasa mười tám, sattarasa mười bảy, soḷasa mười sáu, tevīsa hai mươi ba, cuddasa mười bốn, ekūnapaññāsa bốn mươi chín, aṭṭhavīsa hai mươi tám, catuvīsa hai mươi bốn, pañcatiṃsa ba mươi lăm, ekavīsa hai mươi mốt (all = earlier setters)

## Source points (translated as written)
- ^7-63-51: «Naanidassanaappaṭigho dhammo naanidassanasappaṭighassa ca naanidassanaappaṭighassa ca dhammassa …»: the
  subject is negated while the five other sentences of the series start «Anidassanaappaṭigho»; probably a slip
  (na- added), rendered as written «Hiện tượng không phải loại không thấy được và không có tính va chạm …».
- ^7-63-10 «paccayo ….» and ^7-63-48 «hetupaccayā … hetuyā»: space before the ellipsis dropped (typography only).
- Words added for readability (reported): «hiện tượng» in the bare «vipākābyākataṃ kiriyābyākataṃ…pe…» and «tùy
  thuộc vào» before the bare accusatives «vipākābyākataṃ…», «mahābhūtaṃ…» (family C / 2-09 precedent).
Harmonise 2026-11-27 (batch 2): two members joined by ca … ca on ONE dhammassa «cho A và cho B» → «cho A và B», exactly what build_1-01B_vi's gives() produces («kusalassa ca abyākatassa ca dhammassa»; coordinator family-B rule); runs of three or more datives keep «cho a, cho b và cho c». Builder: panha(). 10 lines; ^ line 89's three-member «nasukhāya … ca nadukkhāya … ca naadukkhamasukhāya … ca dhammassa» keeps «cho a, cho b và cho c» (1-04 / 2-01 write a three-member group on one dhammassa «cho A, B và C»: left for review).
