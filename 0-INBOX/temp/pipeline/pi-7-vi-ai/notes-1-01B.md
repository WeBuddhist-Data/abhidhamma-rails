# notes-1-01B: frame family B (setter), chapter 1-01-kusalattika part B (Pāli lines 2215 … 4241, Pañhāvāro … «Kusalattikaṃ niṭṭhitaṃ»)

Builder: build_1-01B_vi.py (imports build_sample_vi and build_1-01A_vi; load with importlib.import_module("build_1-01B_vi") after sys.path.insert of pi-7-vi-ai; importing writes nothing). Helpers for other chapters: gives(text) / gives_sentence(text) (pañhā frame), vib_line(text) (Vibhaṅga lines), count_line(text) (pañhā counts, ghaṭanā lines), heading_b(text) (headings), note_b("(…)"), LEX (noun phrases, nominative / dative), LABELS, CLAUSE / CLAUSE_RE / ACC / VERBS / ABS (prose of the object and strong-support examples). Output: parts\vi\1-01-kusalattika-B.md, 2027 lines, 711 segments.

## Family B frames ("Pāli = tiếng Việt")
A dhammo B dhammassa Xpaccayena paccayo = A làm điều kiện bằng điều kiện X cho B [sample GIVES, pi-5 frame]
… – <explanation> = … – <explanation> (lowercase after the dash, dash kept)
S O Xpaccayena paccayo (inside) = S làm điều kiện bằng điều kiện X cho O
S1 O1… S2 O2… Sn On Xpaccayena paccayo = S1 làm điều kiện bằng điều kiện X cho O1… S2 cho O2… Sn cho On (the condition phrase stands before the FIRST dative of its clause)
S1… S2… Sn O1… O2… On Xpaccayena paccayo = S1… S2… Sn làm điều kiện bằng điều kiện X cho O1… cho O2… cho On
S O1 O2 O3 (a run of datives, with or without ca / commas) = S … cho O1, cho O2 và cho O3 [sample _dat]
S Xpaccayena paccayo… Ypaccayena paccayo (Paccanīyuddhāro) = S làm điều kiện bằng điều kiện X cho O… làm điều kiện bằng điều kiện Y
A ca B ca dhammā C dhammassa sahajātaṃ, purejātaṃ. = Hiện tượng A và hiện tượng B đối với hiện tượng C: cùng sinh, sinh trước.
sampayuttakānaṃ khandhānaṃ = các khối gắn liền với chúng (after a singular subject: với nó) [sample TAMSAMP]
upanissaya…pe… (condition phrase cut short) = rendered by the condition phrase before the dative; «…» kept
sekkhānaṃ / arahato + datives = … cho X, cho Y và cho Z của những người còn đang tu học / của bậc A-la-hán (genitive after the run)
Ārammaṇādhipati, sahajātādhipati = chủ đạo theo đối tượng, chủ đạo theo sự cùng sinh
ārammaṇūpanissayo, anantarūpanissayo, pakatūpanissayo = nương tựa mạnh mẽ theo đối tượng, nương tựa mạnh mẽ theo sự kế cận, nương tựa mạnh mẽ tự nhiên
ārammaṇapurejātaṃ, vatthupurejātaṃ = sinh trước theo đối tượng, sinh trước theo chỗ dựa
sahajātā / sahajātaṃ / sahajāto, nānākkhaṇikā = cùng sinh, khác thời điểm
purejātaṃ, pacchājātaṃ / pacchājātā, āhāraṃ, indriyaṃ = sinh trước, sinh sau, dưỡng chất, năng lực
purejātaṃ (label without a dash) = sinh trước: …
Pañhāvārassa vibhaṅgo. = Phần phân tích của mục hỏi đáp.
Pañhāvārassa anulomagaṇanā. / paccanīyagaṇanā. = Cách đếm theo chiều thuận / chiều nghịch của mục hỏi đáp.
Pañhāvārassa paccanīyuddhāro. = Phần trích xuất cho chiều nghịch của mục hỏi đáp.; (2) Paccanīyuddhāro (heading) = (2) Phần trích xuất cho chiều nghịch
Pañhāvārassa anulomapaccanīyaṃ. / paccanīyānulomaṃ. = Chiều thuận rồi nghịch / Chiều nghịch rồi thuận của mục hỏi đáp.
Kusalattikaṃ niṭṭhitaṃ. = Bộ ba về thiện đã hoàn tất. [= 2-09]

## Counts and combinations (family B; count frame of the sample / family A)
Hetuyā satta = trường hợp điều kiện gốc rễ có bảy; Nahetuyā pannarasa = trường hợp không do điều kiện gốc rễ có mười lăm [sample]
Hetupaccayā adhipatiyā cattāri = Do điều kiện gốc rễ, trường hợp điều kiện chủ đạo có bốn [sample / A]
Nahetupaccayā naārammaṇapaccayā naadhipatiyā … = Không do điều kiện gốc rễ, không do điều kiện đối tượng, trường hợp không do điều kiện chủ đạo … [A]
X-Y-Z-nti N (ghaṭanā) = Trường hợp các điều kiện X, Y và Z có N
X-Y-Z-nti naārammaṇe N, … (anulomapaccanīya) = Do các điều kiện X, Y và Z, trường hợp không do điều kiện đối tượng có N, …
compounds inside a ghaṭanā are split into conditions: hetādhipati = gốc rễ, chủ đạo; ārammaṇādhipati = đối tượng, chủ đạo; ārammaṇūpanissaya = đối tượng, nương tựa mạnh mẽ; āhārādhipati / indriyādhipati / maggādhipati / vippayuttādhipati / avigatādhipati = X, chủ đạo
(Avipākaṃ – N) / (Savipākaṃ – N) = (Không có điều kiện quả của nghiệp – N) / (Có điều kiện quả của nghiệp – N)
(N) after a count = (N)
pannarasa = mười lăm [= 4-16]
…pe…. (line end) = … [A]
Nonatthiyā ca, novigate ca (nahetupaccayasadisaṃ). = Trường hợp không do điều kiện vắng mặt và trường hợp không do điều kiện đã mất đi (giống như phần không do điều kiện gốc rễ).
(Naindriyapaccayā kamme satta pañhā.) = (Không do điều kiện năng lực, trường hợp điều kiện nghiệp có bảy câu hỏi.) [pañhā «câu hỏi» = A]

## Headings (family B)
Xsabhāgaṃ = Phần tương hợp với điều kiện X
Xghaṭanā (N) (X a condition) = Các kết hợp với điều kiện X (N)
Sāmaññaghaṭanā = Các kết hợp chung; Xsāmaññaghaṭanā / X-sāmaññaghaṭanā = Các kết hợp chung với điều kiện X
Xmissakaghaṭanā = Các kết hợp hỗn hợp với điều kiện X
Pakiṇṇakaghaṭanā = Các kết hợp hỗn tạp; Kammapakiṇṇakaghaṭanā = Các kết hợp hỗn tạp với điều kiện nghiệp
Sa<X>[-<Y>…]ghaṭanā (Saindriyamagga-, Sādhipati-indriya-magga-, Sahetu-adhipati-magga-, Sāhāra- …) = Các kết hợp có điều kiện X, điều kiện Y và điều kiện Z
Sahajāta(-)chandādhipatighaṭanā = Các kết hợp với ý muốn chủ đạo cùng sinh; Citta- / Vīriya- / Vīmaṃsādhipatighaṭanā = Các kết hợp với tâm / tinh tấn / sự thẩm xét chủ đạo [sample]
Xdukaṃ, Tikaṃ … Catuvīsakaṃ, (sāhāraṃ) …, Naadhipatyādi, X-Ydukāni, Xmūlakaṃ = sample translate_heading_text (unchanged)

## Notes in brackets
(Saṃkhittaṃ) / (saṃkhittaṃ) / (saṃkhittaṃ.) = (Đã được tóm lược) / (đã được tóm lược) / (đã được tóm lược.) [A / 4-16]
(mūlakaṃ saṃkhittaṃ) = (chuỗi khởi đầu đã được tóm lược)
(kātabbaṃ) = (cần được thực hiện)
(Cakkaṃ bandhitabbaṃ.) / (Cakkaṃ kātabbaṃ.) = (Nên kết thành vòng xoay.) / (Nên làm thành vòng xoay.)
(Yathā X, evaṃ vitthāretabbaṃ.) = (Như X, nên được trình bày chi tiết như vậy.) [A YATHA]; lowercase inside a line: (như X, nên được trình bày chi tiết như vậy); X = anantarapaccayaṃ «điều kiện kế cận», atthipaccayaṃ «điều kiện hiện diện», nahetupaccayā «phần không do điều kiện gốc rễ», Xmūlakaṃ «chuỗi khởi đầu bằng …»
(Yathā X, evaṃ Ymūlakaṃ vitthāretabbaṃ.) = (Như X, Y nên được trình bày chi tiết như vậy.) [A YATHA with subject]
(Yathā Xpaccayo vitthārito evaṃ Ypaccayo vitthāretabbo.) = (Như điều kiện X đã được trình bày chi tiết, điều kiện Y cũng nên được trình bày chi tiết như vậy.) [sample VITTHARA]
(yathā X {variant}. Saṃkhittaṃ) = (như X [dị bản (…): …]. Đã được tóm lược)
(… sadisaṃ) / (Xpaccayampi Ypaccayampi Zpaccayasadisaṃ.) = A.note (giống như … / Cả … lẫn … đều giống như …)

## New terms ("Pāli = tiếng Việt")
kusala- / akusala- / vipākābyākata-kiriyābyākata- + hetū / āhārā / indriyā = các gốc rễ / dưỡng chất / năng lực + category
kusalādhipati = yếu tố chủ đạo thiện; kusalā cetanā = chủ ý thiện [= A]; jhānaṅgāni / maggaṅgāni = các chi phần của tầng thiền / con đường + category
kusalo eko khandho = một khối thiện; tiṇṇannaṃ / ekassa / dvinnaṃ khandhānaṃ = cho ba / một / hai khối; purimā purimā … khandhā = các khối … trước, trước nữa; pacchimānaṃ pacchimānaṃ … khandhānaṃ = các khối … sau, sau nữa; pacchājātā … khandhā = các khối … sinh ra sau
arahā = bậc A-la-hán; sekkhā = những người còn đang tu học [pi-1]; puthujjanā = những người phàm phu [pi-1]
paccavekkhati = quán xét [pi-2]; garuṃ katvā paccavekkhati = lấy … làm điều trân trọng mà quán xét
dānaṃ datvā sīlaṃ samādiyitvā uposathakammaṃ katvā = sau khi bố thí, thọ trì giới hạnh, thực hành ngày trai giới [pi-2 uposatha, samādiyitvā]
pubbe suciṇṇāni = những việc đã khéo làm trước đây; jhānā / maggā vuṭṭhahitvā = sau khi xuất khỏi tầng thiền / con đường [pi-5]
gotrabhu = sự chuyển đổi dòng dõi [pi-4 gotrabhū «người chuyển đổi dòng dõi»]; vodāna = sự trong sạch [pi-2]; anuloma (moment) = sự thuận theo; vuṭṭhāna = sự xuất khỏi [pi-2]; bhavaṅga = dòng sống tiềm tàng; āvajjanā = sự hướng đến [pi-5]
aniccato dukkhato anattato vipassati = nhìn thấy rõ … là vô thường, là khổ đau, là cái không phải tự ngã [pi-5]
cetopariyañāṇa = hiểu biết bao quát tâm [pi-5]; iddhividhañāṇa = hiểu biết về các loại thần thông; pubbenivāsānussatiñāṇa = hiểu biết về sự nhớ lại các đời sống trước [pi-4]; yathākammūpagañāṇa = hiểu biết về các chúng sinh đi theo nghiệp của mình [pi-2]; anāgataṃsañāṇa = hiểu biết về phần tương lai
Xcittasamaṅgissa cittaṃ jānāti = biết tâm của người có được tâm X [pi-2 samaṅgissa]
dibbena cakkhunā rūpaṃ passati = thấy hình sắc bằng thiên nhãn; dibbāya sotadhātuyā saddaṃ suṇāti = nghe âm thanh bằng yếu tố thiên nhĩ [pi-5]; dibbacakkhu = thiên nhãn; dibbasotadhātu = yếu tố thiên nhĩ
assādeti abhinandati = thỏa thích, vui thích với … [pi-5 assādeti]; taṃ ārabbha X uppajjati = X sinh khởi khi lấy điều ấy làm đối tượng; taṃ garuṃ katvā X uppajjati = X sinh khởi khi lấy điều ấy làm điều trân trọng
rāgo / diṭṭhi / vicikicchā / uddhaccaṃ / domanassaṃ = sự tham đắm / quan điểm / sự hoài nghi / sự xao động / nỗi buồn [pi-1]; doso / moho / māno / patthanā = sân hận / si mê / sự kiêu mạn / sự mong ước [core, pi-1]
kusale niruddhe vipāko tadārammaṇatā uppajjati = khi hiện tượng thiện đã chấm dứt, quả của nghiệp sinh khởi theo cách lấy cùng đối tượng ấy
jhāne parihīne vippaṭisārissa domanassaṃ uppajjati = khi tầng thiền đã suy thoái, nỗi buồn sinh khởi nơi người ân hận [pi-2 vippaṭisāra]
pahīne / vikkhambhite / pubbe samudāciṇṇe kilese = các phiền não đã được dứt bỏ / đã bị đè nén / đã từng quen khởi lên trước đây
X-āyatanakusala / -vipāka / -kiriya (formless) = hiện tượng thiện / hiện tượng là quả của nghiệp / hiện tượng mang tính chức năng thuộc lĩnh vực … [pi-2 formless names]
nirodhā vuṭṭhahantassa = của người đang xuất khỏi sự chấm dứt [pi-5]; phalasamāpatti = thành tựu thiền thuộc thành quả; kiriyasamāpatti = thành tựu thiền mang tính chức năng; sekkhāya phalasamāpattiyā = cho thành tựu thiền thuộc thành quả của người còn đang tu học
cakkhuviññāṇa … kāyaviññāṇa = thức qua mắt … thân [pi-1]
upanissāya = nương tựa vào …, (verb); saddhā / sīla / suta / cāga / paññā = niềm tin / giới hạnh / sự học hỏi / sự xả bỏ / trí tuệ [pi-1 / pi-2]
dānaṃ deti / sīlaṃ samādiyati / uposathakammaṃ karoti = bố thí / thọ trì giới hạnh / thực hành ngày trai giới; jhānaṃ / vipassanaṃ / maggaṃ / abhiññaṃ / samāpattiṃ uppādeti = làm phát sinh tầng thiền / sự thấu suốt / con đường / sự hiểu biết trực tiếp / thành tựu thiền [pi-1 / pi-2]
mānaṃ jappeti = nuôi dưỡng sự kiêu mạn [pi-2]; diṭṭhiṃ gaṇhāti = chấp giữ quan điểm; attānaṃ ātāpeti paritāpeti = làm khổ, hành hạ chính mình; pariyiṭṭhimūlakaṃ dukkhaṃ paccanubhoti = trải qua khổ đau bắt nguồn từ sự tìm cầu
anuppannaṃ samāpattiṃ uppādeti, uppannaṃ samāpajjati = làm phát sinh thành tựu thiền chưa sinh khởi, nhập vào thành tựu thiền đã sinh khởi
parikamma = công việc chuẩn bị cho …; paṭhamaṃ jhānaṃ … = tầng thiền thứ nhất … thứ tư [pi-1]; paṭhamo maggo … = con đường thứ nhất … thứ tư
attha- / dhamma- / nirutti- / paṭibhānappaṭisambhidā = hiểu biết thông suốt về ý nghĩa / các hiện tượng / cách diễn đạt / tài ứng đáp [pi-2]; ṭhānāṭhānakosalla = sự thông thạo về điều có thể xảy ra và điều không thể xảy ra [pi-5 ṭhānāṭhāna]
pāṇaṃ hanati … nigamaghātaṃ karoti = sát hại sinh mạng, lấy của không được cho, nói dối, nói lời chia rẽ, nói lời thô ác, nói lời phù phiếm, đột nhập nhà, cướp bóc, cướp một ngôi nhà, mai phục bên đường, đi lại với vợ người khác, cướp phá làng, cướp phá thị trấn [pi-5]
mātaraṃ / pitaraṃ / arahantaṃ jīvitā voropeti = tước đoạt mạng sống của mẹ / của cha / của một bậc A-la-hán; duṭṭhena cittena tathāgatassa lohitaṃ uppādeti = với tâm độc ác làm cho máu của Như Lai chảy; saṅghaṃ bhindati = chia rẽ Tăng đoàn [pi-2]
X-tvā = sau khi …; … tassa paṭighātatthāya dānaṃ deti = sau khi …, nhằm hóa giải điều ấy, bố thí; lohitaṃ uppādetvā = sau khi làm cho máu của Như Lai chảy với tâm độc ác
pāṇātipāta … micchādiṭṭhi (nouns) = việc sát hại sinh mạng, việc lấy của không được cho, hành vi sai trái trong các dục lạc, việc nói dối, lời nói chia rẽ, lời nói thô ác, việc nói lời phù phiếm, sự thèm muốn, ác ý, quan điểm sai lầm [pi-2 / pi-4]
mātughāti- / pitughāti- / arahantaghāti- / ruhiruppāda- / saṅghabheda-kamma = nghiệp giết mẹ / giết cha / giết bậc A-la-hán / làm chảy máu / chia rẽ Tăng đoàn [pi-5 kẻ giết mẹ …]; niyatamicchādiṭṭhi = quan điểm sai lầm cố định
kāyikaṃ sukhaṃ / dukkhaṃ = sự dễ chịu / sự khó chịu nơi thân [pi-1]; utu / bhojana / senāsana = thời tiết / thức ăn / chỗ ở [sample]
paṭisandhikkhaṇe = vào khoảnh khắc kết nối tái sinh, [sample]

## Rendered as meant (slips) and other notes
^7-2-415 «adhipati paccayena» (space) = adhipatipaccayena.
^7-2-406, ^7-2-411 «vippassati / vippassanti» = vipassati / vipassanti.
^7-2-423 «paññaṃ upanissaya» = upanissāya.
^7-2-435 «assādeti, abhinandati» (comma): rendered as the other places («thỏa thích, vui thích với …»).
^7-2-423 «purimā purimā vipākābyākatā, kiriyābyākatā khandhā» (comma) = without the comma.
Count lines: «na pacchājāte», «na jhāne», «na ārammaṇe», «na-ārammaṇe», «no avigate» = one word; «naṃindriye», «vipākaṃ-indriya» = naindriye, vipāka-indriya; «sattaṃ» (^7-2-555 area) = satta.
Ghaṭanā compounds with missing or extra hyphens / spaces («aññamaññanissaya», «sahajātaaññamañña», «sampayuttaatthi», «nissaya -vipāka», «Avigata āhāra») are split into conditions as meant; «vippayuttaṃ-avigatanti» (^7-2-517) = vippayutta.
Translated as written, suspected slips: ^7-2-451 «…-vippayutta-atthi-vigatanti tīṇi» (vigata, the parallels have avigata) = «… hiện diện và đã mất đi có ba»; ^7-2-484 Indriyasabhāgaṃ closes with «(1)» though it lists 14 counts; ^7-2-411 has no closing count number.
Harmonise 2026-11-27: kātabba- «(cần được thực hiện)» → «nên được làm», the majority rendering (≈600 lines): NOTE_X «(kātabbaṃ)», ^7-U165.
