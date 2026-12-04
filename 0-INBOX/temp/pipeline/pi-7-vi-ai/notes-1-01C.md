# notes-1-01C: chapter 1-01-kusalattika part C (Pāli lines 865 … 2214: Sahajāta-, Paccaya-, Nissaya-, Saṃsaṭṭha-, Sampayuttavāro)

Builder: build_1-01C_vi.py (imports build_1-01A_vi and build_sample_vi). It puts «paṭicca» in place of each vāra's relation word and runs A's parsers with A's four relation templates (FRAME, PATICCA, DIST, DIST_ELL) swapped for the vāra's own; all other strings are A's. Output: parts\vi\1-01-kusalattika-C.md, 1350 lines, 600 segments.

## The vāra relation words (new, settled here; "Pāli = tiếng Việt")
A dhammaṃ sahajāto B dhammo uppajjati Xpaccayā = Cùng sinh với A mà B sinh khởi do điều kiện X
<X> sahajāto / sahajātā / sahajātaṃ <Y> = <Y> cùng sinh với <X> (ba khối cùng sinh với một khối thiện)
A dhammaṃ paccayā B dhammo uppajjati Xpaccayā = Lấy A làm điều kiện mà B sinh khởi do điều kiện X
<X> paccayā <Y> = <Y> lấy <X> làm điều kiện (các khối thiện lấy chỗ dựa làm điều kiện)
A dhammaṃ nissāya B dhammo uppajjati Xpaccayā = Nương tựa vào A mà B sinh khởi do điều kiện X
<X> nissāya <Y> = <Y> nương tựa vào <X> (heading «Mục về sự nương tựa», condition «nương tựa»; pi-1 «dựa vào» not used because khandhe nissāya vatthu would read «chỗ dựa dựa vào các khối»)
A dhammaṃ saṃsaṭṭho B dhammo uppajjati Xpaccayā = Hòa lẫn với A mà B sinh khởi do điều kiện X [pi-1 «hòa lẫn với tâm»]
<X> saṃsaṭṭho / saṃsaṭṭhā <Y> = <Y> hòa lẫn với <X>
A dhammaṃ sampayutto B dhammo uppajjati Xpaccayā = Gắn liền với A mà B sinh khởi do điều kiện X [pi-1 «gắn liền với»]
<X> sampayutto / sampayuttā <Y> = <Y> gắn liền với <X>
<X> <rel>…pe… / bare accusative / «A dhammaṃ…pe…» = the vāra's relation + «…» (as A / 2-09 do with «tùy thuộc vào»)
Vatthuṃ / Khandhe / Khandhā vatthuṃ Xpaccayā (no relation word) = A's text unchanged in every vāra (identical Pāli): «Tùy thuộc vào chỗ dựa, do điều kiện X.» etc.

## Other new frames, terms and notes
kusalaṃ ekaṃ khandhañca vatthuñca / tayo khandhe ca vatthuñca = một khối thiện và chỗ dựa / ba khối và chỗ dựa
cakkhāyatanaṃ … kāyāyatanaṃ = lĩnh vực mắt … thân (sample); cakkhuviññāṇaṃ … kāyaviññāṇaṃ = thức qua mắt … thân [pi-1]
kusalā / akusalā / vipākābyākatā / kiriyābyākatā khandhā = các khối thiện / bất thiện / không xác định về mặt đạo đức thuộc quả của nghiệp / … mang tính chức năng; ahetukā (ahetuka-)vipākābyākatā kiriyābyākatā khandhā = các khối không có gốc rễ, không xác định về mặt đạo đức thuộc quả của nghiệp hay mang tính chức năng
vipākābyākataṃ…pe… (bare adjective) = hiện tượng không xác định về mặt đạo đức thuộc quả của nghiệp…
frame with a comma instead of the dash («… kammapaccayā, akusalaṃ …») = comma kept («… do điều kiện nghiệp, …»)
A dhammaṃ paccayā B dhammo…pe… C dhammo…pe… D dhammā uppajjanti X… = Lấy A làm điều kiện mà B… C… D sinh khởi do điều kiện X…
Xpaccayā… ekaṃ / tīṇi = … một / ba trường hợp (A «ba trường hợp»)
sattarasa = mười bảy
Atthipaccayādi (heading) = Điều kiện hiện diện và các mục khác
Xvāre anulomaṃ / paccanīyaṃ / anulomapaccanīyaṃ / paccanīyānulomaṃ. = Chiều thuận / Chiều nghịch / Chiều thuận rồi nghịch / Chiều nghịch rồi thuận trong mục về … .
Anulomapaccanīyaṃ. = Chiều thuận rồi nghịch.; Sahajātavāro. (etc.) = Mục về sự cùng sinh. (etc.)
(Yathā paṭiccavāre[,] evaṃ vitthāretabbaṃ.) = (Như trong mục về sự tùy thuộc, nên được trình bày chi tiết như vậy.) (also paccayavāre «trong mục về sự làm điều kiện»)
(Yathā paṭiccavāragaṇanā, evaṃ gaṇetabbaṃ.) = (Như cách đếm trong mục về sự tùy thuộc, nên đếm như vậy.)
(Yathā Xpaccayaṃ / Xmūlakaṃ / anulome Xpaccayaṃ / paṭiccavāre naXpaccayā / paṭiccavāre paccanīyaṃ, evaṃ vitthāretabbaṃ / gaṇetabbaṃ.) = (Như điều kiện X / chuỗi khởi đầu bằng … / điều kiện X trong chiều thuận / phần không do điều kiện X trong mục về sự tùy thuộc / chiều nghịch trong mục về sự tùy thuộc, [S ]nên được trình bày chi tiết / nên đếm như vậy.)
(S yathā …): Indriyapaccayā = điều kiện năng lực; Jhānapaccayāpi maggapaccayāpi = cả … lẫn … đều; Avasesaṃ = phần còn lại
(Xpaccayā yathā Ypaccayā.) = (Điều kiện X thì như điều kiện Y.) (A frame)
(Xpaccayā Ypaccayasadisaṃ.) / (… sadisaṃ kātabbaṃ) = (Điều kiện X giống như điều kiện Y.) / (… nên được làm giống như …)
(Imāni / Sabbāni padāni Xsadisāni.) = (Các thuật ngữ này / Tất cả các thuật ngữ đều giống như …)
(Navipākaṃ namaggaṃ navippayuttaṃ nakammapaccayasadisaṃ.) = (Phần không do điều kiện quả của nghiệp, … và … giống như phần không do điều kiện nghiệp.)
(Paṭiccattaṃ nāma sahajātattaṃ, sahajātattaṃ nāma paṭiccattaṃ.) = (Cái gọi là sự tùy thuộc chính là sự cùng sinh, cái gọi là sự cùng sinh chính là sự tùy thuộc.) (same frame for paccaya / nissaya, saṃsaṭṭha / sampayutta)
paripuṇṇaṃ = đầy đủ (2-09); (Paripuṇṇaṃ.) = (Đầy đủ.); kātabbaṃ / kātabbo = nên được làm; pada = thuật ngữ
saṃkhittaṃ (no stop / lowercase) = đã được tóm lược (A)
(sabbattha N) = (ở mọi chỗ đều có N) (A «ở mọi chỗ đều có một»)
ṭhapetvā = ngoại trừ [pi-6]; nānākaraṇaṃ = sự khác biệt [pi-6, 3-06]; avasesāni = những phần còn lại; alikhita pada = thuật ngữ không được ghi ra; etenupāyena = theo cách này
(Na jhāne / Namagge idaṃ nānākaraṇaṃ.) = (Ở phần không do điều kiện tầng thiền / con đường, đây là sự khác biệt.)
paṭisandhi natthi = không có sự kết nối tái sinh; nakamme / navippayutte (locative) = ở trường hợp không do điều kiện nghiệp / không gắn liền
Xmhi / Xyā ṭhitena = khi xuất phát từ … (A); mūlāni = các điểm khởi đầu
{āruppe (sabbattha)} = [dị bản (ở mọi chỗ): āruppe]

## Rendered as meant (slips)
^7-2-267 «khandhe vippayuttapaccayā, kusalaṃ dhammaṃ paccayā kusalo ca …»: a new frame after a comma; full stop supplied.
^7-2-267 «… upādārūpaṃ khandhe vippayuttapaccayā;»: comma supplied before the elliptic «khandhe vippayuttapaccayā» (as in part A ^7-2-69).
^7-2-334 (Nissayavāro) «dve khandha nissāya» = dve khandhe.
Count lines: commas supplied in «napurejāte tīṇi napacchājāte tīṇi» (^7-2-370) and «āsevane ekaṃ kamme dve» (^7-U69); «na ārammaṇe» / «na āsevane» joined (A).
(Yathā paṭiccavāre evaṃ …) without comma: same Vietnamese as the form with comma.

## As written (for review)
Frames with a comma, or a full stop, where the other lines have a dash (^7-2-259, ^7-2-261, ^7-2-262, ^7-2-267, ^7-2-279, ^7-2-282, ^7-2-329, ^7-2-354): punctuation kept, no dash added.
^7-2-264 «Kusalaṃ dhammaṃ paccayā kusalo dhammo uppajjati indriyapaccayā…pe…» continues with abyākata items; ^7-2-345 (Saṃsaṭṭhavāro) «vatthuṃ vippayuttapaccayā» kept with A's «tùy thuộc vào chỗ dựa».
^7-2-343 «vipākābyākataṃ…pe…» (adjective only), ^7-2-355 «kiriyābyākataṃ ekaṃ khandhaṃ.» (no arising item): abbreviated as in the Pāli.
^7-2-284 «ahetukavipākābyākatā» written as one compound: same Vietnamese as «ahetukā vipākābyākatā».
