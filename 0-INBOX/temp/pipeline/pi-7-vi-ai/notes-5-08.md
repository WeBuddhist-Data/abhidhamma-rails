# notes-5-08 (Dhammapaccanīye dukadukapaṭṭhānaṃ, 5-08-paccaniya-dukaduka.md): SETTER of the Dukaduka combined categories

Builder: build_5-08_vi.py (imports build_sample_vi, build_1-01A_vi, build_1-01B_vi, build_4-16_vi, build_5-04_vi, build_5-06_vi, build_5-07_vi; extends A.NOTE_INNER_EXACT in memory only). Output: 291 lines, 82 segments. Others: D = importlib.import_module("build_5-08_vi"); D.dukaduka_noun(members), D.comb_list(text), D.DUKADUKA_HEAD, D.duka_part(word).

## The Dukaduka pattern (for 5-02, 5-14, 5-20 …)
<D1> <D2> dhammo / dhammaṃ = hiện tượng vừa <D1> vừa <D2> (Pāli order; 4-16 / 5-07 chain; plural lists joined «… và …»)
na<D1> na<D2> dhammo / dhammaṃ = hiện tượng vừa không phải loại <D1> vừa không phải loại <D2> (5-03 negation inside the chain; members = 5-04 / 5-06 tables)
Nahetuṃ nasahetukaṃ dhammaṃ = hiện tượng vừa không phải loại gốc rễ vừa không phải loại có gốc rễ
Nanahetu nasahetuko dhammo = hiện tượng vừa không phải loại không phải là gốc rễ vừa không phải loại có gốc rễ (5-04: a negative member keeps its pi-1 form)
Nasaraṇaṃ nahetuṃ dhammaṃ = hiện tượng vừa không phải loại có xung đột vừa không phải loại gốc rễ
Three members (X ceva Y ca beside the other pair word) = one chain (4-16 / 5-06): Nahetuṃ nahetuñceva naahetukañca = hiện tượng vừa không phải loại gốc rễ, vừa không phải loại gốc rễ, vừa không phải loại không có gốc rễ (repeated word kept)
Stacked gocchaka pair beside the other pair word (5-04 head word not negated): Nahetuṃ nasahetukaṃ nahetuṃ = hiện tượng vừa không phải là gốc rễ, vừa không phải loại có gốc rễ, vừa không phải loại gốc rễ; Nasaraṇaṃ nahetuṃ nasahetukaṃ = hiện tượng vừa không phải loại có xung đột, vừa không phải là gốc rễ, vừa không phải loại có gốc rễ; Nahetuṃ āsavavippayuttaṃ nasāsavaṃ = hiện tượng vừa không phải loại gốc rễ, vừa không gắn liền với ô nhiễm, vừa không phải loại đối tượng của ô nhiễm. «nahetuṃ» is the head word only in a 3-word item right before nasahetukaṃ / naahetukaṃ; in a 2-word item it is the negated hetu member.
Negated compound pair member (5-06 exception, Pāli order on either side): Nahetuṃ nacittasaṃsaṭṭhasamuṭṭhānaṃ = hiện tượng không phải loại gốc rễ cũng không phải loại vừa hòa lẫn với tâm vừa do tâm sinh ra; Nacittasaṃsaṭṭhasamuṭṭhānaṃ nahetuṃ = hiện tượng không phải loại vừa hòa lẫn với tâm vừa do tâm sinh ra cũng không phải loại gốc rễ
«no» = «na» (5-06): noupādā = không phải loại phái sinh; nocittasampayuttaṃ = không phải loại gắn liền với tâm; «nano ca X» = nanoX (5-04); «nana ca hetuṃ» = nanahetuṃ = không phải loại không phải là gốc rễ (na + pi-1 member «na ca hetu»)
Pañhā: Nanahetu nasahetuko dhammo nahetussa nasahetukassa dhammassa hetupaccayena paccayo = Hiện tượng vừa … làm điều kiện bằng điều kiện gốc rễ cho hiện tượng vừa … (family B / 1-00 frame)

## Headings
X-Y (two pair groups) = <name X> với <name y> (= 4-16 / 5-07 «{t} với {d}»)
Hetuduka / hetudukaṃ = Bộ đôi về gốc rễ; Saraṇaduka = Bộ đôi về những gì có xung đột; Piṭṭhiduka = Bộ đôi cuối
Sahetukādidukāni = Các bộ đôi về những gì có gốc rễ và các mục khác; Saññojanādidukāni = Các bộ đôi về xiềng xích và các mục khác; Upādānādidukāni = Các bộ đôi về sự bám víu và các mục khác; Dassanādidukāni = Các bộ đôi về những gì cần dứt bỏ bằng sự thấy chân lý và các mục khác
Cūḷantaradukaṃ / -dukāni = Bộ đôi xen giữa nhỏ / Các bộ đôi xen giữa nhỏ (likewise Mahantara- «lớn»)
Āsavagocchaka(ṃ) = Nhóm về ô nhiễm; Āsavādigocchakāni = Các nhóm về ô nhiễm và các mục khác
Hetu-ārammaṇapaccayā = Điều kiện gốc rễ và điều kiện đối tượng (sample)
Paccanīyapaṭṭhānaṃ niṭṭhitaṃ. = Các quan hệ điều kiện trong chiều nghịch đã hoàn tất. (sample BOOK_TITLE + VERSE_MODE «trong chiều nghịch») [new]

## Notes [new unless marked]
(Yāva pañhāvārepi ekaṃ.) = (Cho đến cả trong mục hỏi đáp cũng có một.)
(Nava.) = (Chín trường hợp.) (5-03 «Năm trường hợp.»)
(Sabbattha ekaṃ.) = (Ở mọi chỗ đều có một.) (family A)
(… Sahajātavārampi paccayavārampi nissayavārampi saṃsaṭṭhavārampi sampayuttavārampi pañhāvārampi vitthāretabbaṃ.) = (… Cả mục về sự cùng sinh, mục về sự làm điều kiện, mục về sự nương tựa, mục về sự hòa lẫn, mục về sự gắn liền và mục hỏi đáp đều nên được trình bày chi tiết.)
(3). / (1). = kept as written

## Readings (translated as written)
^7-62-21: «naahetukañceva nana ca hetuṃ» and «nahetuvippayuttañceva nana ca hetuṃ» lack the following «nahetuṃ» of the series (two-member items).
^7-62-7 / -45 «nahetuñceva naahetukañca», «naahetukañceva nana ca hetuṃ», «nahetuñceva nahetuvippayuttañca»: the matrix pairs have sahetuka / hetusampayutta; as written (= 5-06).
^7-62-24: «Naāsavañceva naanāsavaṃ» (no «ca»): read as the ceva pair.
^7-62-47: «Nasaraṇaṃ naāsavavippayuttaṃ nasāsavaṃ / naanāsavaṃ»: negated head word (elsewhere «āsavavippayuttaṃ»); as written.
^7-62-7 / -45: «Nahetuṃ nasahetukaṃ / naahetukaṃ» after the ceva lines is identical in Pāli to ^7-62-1 / -4 and gets the same Vietnamese.
^7-62-11 «naupādādhammaṃ» = naupādā dhammaṃ (space missing); ^7-62-33 «Noupādā» (= naupādā); ^7-62-37 / -54 «paṭicca …pe…» space dropped.
