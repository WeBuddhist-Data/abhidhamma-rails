# pi-2 Vietnamese plain: standard-term footnotes, draft for approval (2026-12-07)

Draft only: nothing is placed in any file. List: `footnotes-vi.tsv` (this folder), built by `build_list.py` on the track copy `3-TRANSFORMATIONS/Translations/vi-Contemporary-Vietnamese-Abhidhamma/pi-2-vietnamese-plain.md` (running text only: no headings, no durchen or footnote definitions; the 3 existing `[^fN]` and 11 `[^dN]` markers stripped before matching; closing title lines that repeat a heading skipped unless the row allows them). Method as for pi-1 (`../pi-1-vi-std-footnotes/summary.md`): one note per term in the book, at its first use, in the sense of that use. pi-1's approved wording is kept wherever the pi-2 first use has the same sense.

## Counts

- Rows: **173** (Vietnamese pi-1: 124 placed; Hindi pi-2: 89).
- From pi-1: **122** = 111 carried unchanged + 11 with the text adjusted (of pi-1's 124: 119 occur in pi-2; three of them are split into two notes each, see below).
- Added for pi-2: **51** = 35 added + 16 marked unsure.
- pi-1 rows not in pi-2 (term absent from the running text): *lahutā* «khinh» (only «tự khinh» = *omāna* and «khinh miệt» occur, both plain), *bāla / paṇḍita* «tiểu nhân», *abhibhāyatana* «thắng xứ», *appaṇihita* «vô nguyện», *animitta* «vô tướng». *vīriya* «tinh tấn» stays without a note (user, pi-1).
- Checks (build_list.py): every row found; no two notes at the same spot; no «–» or «—» in any note; no «seed»; all notes NFC.

## Adjusted rows (pi-1 text changed for the pi-2 first use)

- 6. «thức» (*viññāṇa*), ^2-1: pi-1's thức / ý thức note split; «thức» first used alone in thức uẩn (^2-1), ý thức only at ^2-27
- 14. «quyền (nữ quyền)» (*indriya*), ^2-5: first use is «Nữ quyền» (^2-5; everyday «nữ quyền» = women's rights), not thu thúc môn quyền (^2-517, where the text glosses it with «phòng hộ cửa các giác quan»)
- 20. «thiền (thành tựu thiền)» (*jhāna*), ^2-11: first use is «thành tựu thiền» (samāpanna, ^2-11), not nhập thiền; the last clause explains that phrase
- 21. «cảnh» (*ārammaṇa*), ^2-11: first use is «cảnh lậu» (^2-11), not «cảnh thủ»; the second sentence now explains cảnh lậu and the cảnh X pattern
- 26. «ý thức» (*manoviññāṇa*), ^2-27: second half of pi-1's thức / ý thức note, at the first ý thức (^2-27)
- 60. «hỷ thọ (hỷ quyền)» (*somanassa*), ^2-34: first somanassa use is «hỷ quyền» in the five feeling faculties (^2-34); «hỷ thọ» only from ^2-205
- 65. «nhị đề (tam đề)» (*tika / duka*), ^2-37: pi-1's mẫu đề / tam đề / nhị đề note split; nhị đề first in the label line «Phần dựa trên nhị đề.» (^2-37, an ordinary text line), tam đề in «Phần dựa trên tam đề.» (^2-42) and in running text at ^2-66
- 68. «ái» (*rāga / taṇhā*), ^2-167: first use is ái alone (rāga, «sự hủy diệt ái», ^2-167), not hữu ái; the hữu ái sentence moved to the bhava note
- 85. «hữu (hữu ái, ly hữu ái)» (*bhava*), ^2-203: first bhava use is «ái dẫn đến hữu mới», with dục ái, hữu ái, ly hữu ái in the same line (^2-203); the hữu kiến / ly hữu kiến part moved to its own row at ^2-815
- 106. «mẫu đề» (*mātikā*), ^2-247: «ở đầu sách» dropped (in the Vibhaṅga the mẫu đề are inside chapters); the word occurs only in closing title lines («Mẫu đề.», ^2-247 and ^2-842) and headings, as in pi-1
- 157. «hữu kiến (ly hữu kiến)» (*bhavadiṭṭhi / vibhavadiṭṭhi*), ^2-815: the second half of pi-1's bhava note, at the first bhavadiṭṭhi use (^2-815); same string as sanidassana «hữu kiến» at ^2-33 (own note), so two notes

Also carried unchanged but first found at a different form than in pi-1 (regex or exclusion changed, text the same): «nhân» (exclusion «cá nhân», ^2-4 comes first), «thiện» (first standalone use after «bất thiện»), «xúc» *phoṭṭhabba* at «xúc xứ» and «xúc» *phassa* at «nhãn xúc», «thân» mental body at «thân khinh an» ^2-469 (earlier «thân» is the body, the everyday sense), «chỉ» (^2-220; «chỉ lối», «cử chỉ» excluded), «quán» *vipassanā* (^2-525; «quán rượu», «quán xét», «thường quán» excluded), «sinh tồn» *uppanna* (^2-152, «đồng sinh tồn» excluded), «giới cấm thủ» (first use is *sīlabbatupādāna*, same term, the note covers both).

## Added rows

56. «đồng sinh tồn (với tâm)» ^2-33, 76. «từ» ^2-182, 77. «bi» ^2-182, 78. «đế (thánh đế)» ^2-189, 79. «tập (khổ tập)» ^2-189, 81. «tiến hành (khổ diệt tiến hành)» ^2-189, 82. «bi (sầu, bi, khổ, ưu, não)» ^2-190, 83. «não» ^2-190, 84. «tiễn (tiễn sầu muộn)» ^2-194, 86. «bát chi thánh đạo (đạo chi)» ^2-205, 89. «vọng ngữ (lưỡng thiệt, ác khẩu, ỷ ngữ)» ^2-205, 90. «quán (thường quán)» ^2-205, 103. «lục nhập» ^2-225, 108. «thắng giải» ^2-280, 122. «thẩm định» ^2-431, 124. «giới bổn» ^2-508, 125. «học giới» ^2-508, 134. «vô lượng (bốn vô lượng)» ^2-642, 136. «phóng dật» ^2-703, 137. «vô ngại giải» ^2-718, 141. «oai nghi» ^2-751, 142. «tư tuệ (văn tuệ, tu tuệ)» ^2-753, 143. «tăng thượng (giới, tâm, tuệ)» ^2-753, 147. «yểm ly» ^2-754, 148. «dũ tịnh» ^2-760, 149. «túc mạng» ^2-760, 151. «dự lưu (nhất lai, bất lai)» ^2-807, 152. «thiền diệt (nhập thiền diệt)» ^2-808, 155. «thiện thú (ác thú)» ^2-809, 159. «phiền não tông» ^2-819, 163. «tăng thượng mạn» ^2-832, 165. «ỷ bằng» ^2-833, 169. «thủy sáp» ^2-834, 170. «giải đãi» ^2-834, 172. «thế pháp» ^2-839.

## Unsure rows

- 61. «ưu (ưu quyền)» (*domanassa*), ^2-34: single opaque syllable (everyday ưu = ưu tiên, ưu điểm); first use «ưu quyền» next to «hỷ quyền» (^2-34); pi-1 had 39 uses without a note
- 80. «diệt (khổ diệt)» (*nirodha*), ^2-189: diệt reads as 'destroy', but 'cease' (sinh diệt) is also everyday; first use ^2-189
- 92. «tứ thiền» (*catutthajjhāna*), ^2-205: the «tứ» note (vicāra) says tứ is not 'four', but in tứ thiền (and tứ uẩn hữu ^2-234, tứ vô lượng ^2-702) it is; pi-1 has the same clash (80 uses) without a note
- 104. «lão tử» (*jarāmaraṇa*), ^2-225: reads as the name Lão Tử (Laozi); the text glosses lão and tử at ^2-236; first use ^2-225
- 116. «niệm xứ» (*satipaṭṭhāna*), ^2-355: pi-1 left niệm xứ without a note (4 uses in a list); in pi-2 it opens chapter 7 and the «xứ» note (sense base) would mislead here
- 130. «kinh hành» (*caṅkama*), ^2-519: opaque (kinh = scripture), 3 uses at ^2-519
- 133. «thanh văn» (*sāvaka*), ^2-588: opaque (thanh = sound), 3 uses; first ^2-588
- 138. «khế kinh (trùng tụng, ký thuyết …)» (*navaṅga satthusāsana*), ^2-724: nine opaque names, one use each, in one line (^2-724); one note for all nine; the glosses go a little beyond the text
- 144. «trí nghiệp sở (trí đế thuận)» (*kammassakatañāṇa / saccānulomikañāṇa*), ^2-754: opaque, rare (4 uses each, ^2-754); glosses after the text's own definitions at ^2-768 and ^2-793; pi-1 had one use of each without a note
- 146. «tục trí» (*sammutiñāṇa*), ^2-754: opaque, «tục» reads as 'vulgar'; one use in a list (^2-754)
- 150. «hóa sinh» (*opapātika*), ^2-793: opaque; first use ^2-793; pi-1 had 3 uses without a note
- 154. «chuyển luân thánh vương» (*cakkavatti*), ^2-809: opaque, rare (4 uses at ^2-809)
- 156. «bàng sinh» (*tiracchāna*), ^2-811: opaque, 13 uses from ^2-811; ngạ quỷ, a-tu-la, địa ngục left as known
- 162. «mạn quá mạn» (*mānātimāna*), ^2-832: opaque, 4 uses; gloss after the text's own definition at ^2-880; first ^2-832
- 164. «vong ân» (*makkha*), ^2-833: everyday sense (ingratitude) is narrower than the text's definition (gièm pha, khắc nghiệt, ^2-892); first ^2-833
- 171. «nghiệp vô gián» (*ānantarikakamma*), ^2-836: opaque; first use ^2-836, the text lists the five at ^2-U55; the gloss of the effect goes a little beyond the text

## Against the Hindi pi-2 (89 notes)

- Hindi has a note, Vietnamese none (4): *vīriya* वीर्य (user: «tinh tấn» gets no note), *vicikicchā* विचिकित्सा («hoài nghi» is everyday and right, as decided for pi-1), *nekkhamma* नैष्क्रम्य («ly dục» reads as it means, and ^2-182 defines «ly dục giới»), *sammappadhāna* सम्यक प्रधान («chánh cần» was left without a note in pi-1; «cần» = diligent, and ^2-390 spells out the four efforts).
- Vietnamese has a note, Hindi none: 89 rows. Mostly the matrix and list terms where the Hindi uses a plain word (ty hạ / tinh lương, hy thiểu, tương ưng, câu hành, hữu vi, hiệp thế …, as in pi-1), the Sino-Vietnamese words that clash with everyday words (từ, bi, tập, tiến hành, não, tiễn, thắng giải, phóng dật, oai nghi, thiện thú / ác thú, phiền não tông), and the opaque names of the Ñāṇa and Khuddakavatthu chapters.
- Same term, different spot: the Hindi places *hiri* at ^2-900 (लज्जा), Vietnamese at «vô tàm» ^2-819 (as pi-1); *nāma* Hindi ^2-228, Vietnamese «danh sắc» ^2-225.

## Same word, two notes

- «hữu kiến»: *sanidassana* 'visible' (^2-33) and *bhavadiṭṭhi* (^2-815).
- «quán»: *anupassanā* «thường quán» (^2-205) and *vipassanā* (^2-525).
- «bi»: *karuṇā* (^2-182) and *parideva* (^2-190).
- «tứ»: *vicāra* (^2-33) and the number four in «tứ thiền» (^2-205, unsure; pi-1 has the same clash without a note).
- «xúc»: *phoṭṭhabba* (^2-5) and *phassa* (^2-15), as in pi-1.

## Left without a note (as in pi-1, or judged plain from the pi-2 text)

The pi-1 list (Niết-bàn, nghiệp, tâm, ý, tham, khổ, vô minh, hoài nghi, phi, nội phần / ngoại phần, nhất tâm, tín, tuệ, trí, chánh kiến, chánh cần, tật đố, mạng quyền …), the sense names nhãn / nhĩ / tỷ / thiệt (pi-1 had them without notes), «vô lượng» in the matrix sense (the note is only at the four states, ^2-642), «dục giới» as *kāmadhātu* at ^2-181 (^2-182 defines it at once), terms the text defines on the spot (phước hành / bất động hành, nghiệp hữu / sinh hữu, thần thông, dục định, cần hành, thu thúc môn quyền, kiết hận, uế nhiễm, cấu uế, biến chuyển), the plain or well-known ones (sầu, tịnh tín, tư duy, nhiệt tâm, sát-na, Như Lai, tỳ-khưu, ngạ quỷ, a-tu-la, địa ngục, ly dục, hạ phần / thượng phần kiết sử, điên đảo, tà mạn, tự khinh), and the deva-world names (^2-1021 on).

## Busy blocks (more than 8 markers)

- ^2-33: 33 markers (nhân, duyên, hữu vi, hiệp thế, kiết sử, phược, bộc lưu, ách, cái, khinh thị, phiền não, tâm sở, dị thục quả, phiền toái, tầm, tứ, câu hành, hỷ, xả, đạo (sơ đạo), hữu học, hy thiểu, dục giới, sắc giới, vô sắc giới, hữu kiến, hữu đối chiếu, biểu tri, sở sinh (có tâm làm sở sinh), đồng sinh tồn (với tâm), tùng tâm thông lưu, giới, pháp)

## The three existing variant footnotes

- [^f1] (^2-619, line 3780): 133 term markers fall before it.
- [^f2] (^2-893, line 5592): 172 term markers fall before it.
- [^f3] (^2-916, line 5775): 173 term markers fall before it.

So when the term notes are numbered together with them in reading order, f1 becomes f134, f2 becomes f174, f3 becomes f176.

## 12 sample rows, as they would read

Marker numbers are the reading-order numbers of the term list alone (the three variant notes not counted).

**1. uẩn** (*khandha*), ^2-1  
> Năm uẩn[^f1] – sắc uẩn, thọ uẩn, tưởng uẩn, hành uẩn…  
> [^f1]: “Uẩn” có nghĩa là nhóm, khối. Có năm uẩn: sắc, thọ, tưởng, hành và thức.

**14. quyền (nữ quyền)** (*indriya*), ^2-5  
> Ở đây, sắc ở dạng vi tế là gì?  Nữ quyền[^f14]… đoàn thực – đó được gọi là sắc ở dạng …  
> [^f14]: Ở đây, “quyền” không có nghĩa là quyền lợi hay quyền hành, mà là năng lực làm chủ trong phạm vi của nó, như các giác quan mắt, tai. “Nữ quyền” ở đây không phải là quyền của phụ nữ, mà là năng lực làm nên tính nữ.

**21. cảnh** (*ārammaṇa*), ^2-11  
> …ành tựu thiền thì ở dạng vi tế.  Thọ là cảnh[^f21] lậu thì ở dạng thô, thọ phi cảnh lậu th…  
> [^f21]: Ở đây, “cảnh” không có nghĩa là phong cảnh, mà là đối tượng mà tâm nhận biết, như một màu sắc hay một âm thanh. “Cảnh lậu” là pháp có thể làm đối tượng cho lậu; “cảnh kiết sử”, “cảnh thủ”, “cảnh phiền não” và các cụm tương tự cũng hiểu theo cách ấy.

**56. đồng sinh tồn (với tâm)** (*cittasahabhū*), ^2-33  
> …c không có tâm làm sở sinh. Có loại sắc đồng sinh tồn[^f56] với tâm, có loại sắc không đồng sinh tồ…  
> [^f56]: Ở đây, “đồng sinh tồn với tâm” không có nghĩa là cùng sống sót với tâm, mà là cùng sinh khởi và cùng có mặt với tâm.

**60. hỷ thọ (hỷ quyền)** (*somanassa*), ^2-34  
> …quyền, có loại là khổ quyền, có loại là hỷ quyền[^f60], có loại là ưu quyền, có loại là xả quy…  
> [^f60]: “Hỷ quyền” là cảm giác vui trong tâm, một loại thọ, cũng gọi là hỷ thọ; khác với “hỷ” là niềm phấn khởi.

**76. từ** (*mettā*), ^2-182  
> …c gọi là “vô sân độc giới”.  Điều mà là từ[^f76] đối với chúng sinh, sự khởi lòng từ, tr…  
> [^f76]: Ở đây, “từ” không phải là “từ” trong “từ ngữ” hay “bắt đầu từ”, mà là lòng thương mến, mong cho chúng sinh được an vui. “Từ tâm giải thoát” là tâm được giải thoát nhờ lòng từ.

**79. tập (khổ tập)** (*samudaya*), ^2-189  
> Bốn thánh đế – khổ thánh đế, khổ tập[^f79] thánh đế,  khổ diệt thánh đế, khổ diệt …  
> [^f79]: Ở đây, “tập” không có nghĩa là luyện tập hay tập hợp, mà là nguồn gốc sinh khởi: “khổ tập” là nguồn gốc của khổ.

**84. tiễn (tiễn sầu muộn)** (*salla*), ^2-194  
> … sâu bên trong, sự héo hon của tâm, ưu, tiễn[^f84] sầu muộn – đó được gọi là “sầu”.  
> [^f84]: Ở đây, “tiễn” không có nghĩa là tiễn đưa, mà là mũi tên: “tiễn sầu muộn” là mũi tên của sầu muộn.

**90. quán (thường quán)** (*anupassanā*), ^2-205  
> …y, đối với thân, vị tỳ-khưu sống thường quán[^f90] thân, nhiệt tâm, tỉnh giác, có niệm, sa…  
> [^f90]: Ở đây, “quán” không có nghĩa là quán xá, mà là sự chú tâm quan sát: “thường quán thân” là luôn chú tâm quan sát thân.

**108. thắng giải** (*adhimokkha*), ^2-280  
> … thọ làm duyên cho ái, ái làm duyên cho thắng giải[^f108], thắng giải làm duyên cho hữu,  hữu làm…  
> [^f108]: Ở đây, “thắng giải” không có nghĩa là giành giải thưởng, mà là sự quyết định dứt khoát, tâm tin chắc vào đối tượng.

**125. học giới** (*sikkhāpada*), ^2-508  
> …i nhỏ nhặt, thọ trì và tu học trong các học giới[^f125], phòng hộ cửa các giác quan, biết tiết …  
> [^f125]: Ở đây, “giới” không phải là yếu tố, mà là giới điều: “học giới” là các điều học, các giới điều mà người tu học và giữ gìn.

**155. thiện thú (ác thú)** (*sugati / duggati*), ^2-809  
> …thân tan rã, sau khi chết, tái sinh vào thiện thú[^f155], thế giới cõi trời; điều ấy không thể x…  
> [^f155]: Ở đây, “thú” không có nghĩa là con thú, mà là nơi tái sinh: “thiện thú” là nơi tái sinh tốt, “ác thú” là nơi tái sinh xấu.

