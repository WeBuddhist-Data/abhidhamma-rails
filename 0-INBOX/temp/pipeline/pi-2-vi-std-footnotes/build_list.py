"""Build footnotes-vi.tsv: the draft standard-term footnote list for Vietnamese pi-2 (Vibhaṅga).

Same method as pi-1 (../pi-1-vi-std-footnotes/build_list.py): for each row, the first use in running
text of the track copy (reading order; no headings, no durchen or footnote definitions, the existing
[^fN] / [^dN] markers stripped; closing title lines that repeat a heading are skipped unless the row
allows them), with its block id and an excerpt. Nothing is placed in any translation file.

Rows: (a) the approved pi-1 rows whose term occurs in pi-2 (vīriya «tinh tấn» left out, as for pi-1),
with pi-1's footnote text unless the pi-2 first use is in another sense; (b) new rows for pi-2.
usage: python -I -X utf8 -B build_list.py
"""
import csv
import re
import sys

HERE = "D:/Work/OpenPecha/abhidhamma-rails/0-INBOX/temp/pipeline/pi-2-vi-std-footnotes/"
sys.path.insert(0, HERE)
from vi_text import running_lines, headings, nfc

# each row: pali, term_vi, footnote, hindi counterpart (pi-2 Hindi plain note, label), why,
#           regex, exclude-context regex, start block, allow title line
R = []


def row(pali, term, fn, hi="-", why="", rx=None, excl=None, start=None, title=False):
    R.append(dict(pali=pali, term=term, fn=fn, hi=hi, why=why,
                  rx=rx or re.escape(term).replace(r"\ ", r"\s+"), excl=excl, start=start, title=title))


P1 = "from pi-1"

# ======== (a) carried from pi-1 (same Pāli concept, same sense at the pi-2 first use) ========
row("dhamma", "pháp", "Ở đây, “pháp” không có nghĩa là luật pháp hay phương pháp, mà là bất cứ hiện tượng nào của thân hay của tâm, vật chất hay phi vật chất. Ở vài chỗ, “pháp” cũng có nghĩa là lời dạy của Đức Phật.", "धम्म f43", P1)
row("kusala", "thiện", "Ở đây, “thiện” không chỉ có nghĩa là hiền lành, tốt bụng, mà là lành mạnh về mặt đạo đức, không có lỗi và đem lại quả tốt.", "कुशल f13", P1 + " (first standalone use, after «bất thiện» in the same line)", excl=r"bất\s+thiện")
row("akusala", "bất thiện", "Ngược với thiện: có hại về mặt đạo đức, có lỗi và đem lại quả xấu.", "अकुशल f12", P1 + "; its note comes a few words before the «thiện» note (^2-11 opens with «Thọ bất thiện … thọ thiện»), as in the Hindi")
row("abyākata", "vô ký", "Không thiện cũng không bất thiện.", "अव्याकृत f14", P1)
row("vedanā", "thọ", "Ở đây, “thọ” không có nghĩa là sống lâu, mà là cảm giác đi kèm mỗi kinh nghiệm: dễ chịu, khó chịu, hay không dễ chịu cũng không khó chịu.", "वेदना f3", P1)
row("vipāka", "dị thục quả", "“Dị thục quả” là quả của nghiệp đã làm trước đây; “dị thục nhân” là pháp có thể đem lại dị thục quả.", "विपाक f31", P1 + "; dị thục nhân follows in the same phrase")
row("upādāna (upādiṇṇa)", "thủ (do thủ)", "Ở đây, “thủ” không có nghĩa là giữ gìn hay phòng thủ, mà là sự bám chặt. “Do thủ” là do nghiệp sinh ra, tức là quả của nghiệp đã làm với sự bám chặt ấy.", "ग्रहण किया हुआ f8", P1 + " (first use «do thủ», ^2-4, as in pi-1)", rx=r"do\s+thủ")
row("kilesa", "phiền não", "Ở đây, “phiền não” không có nghĩa là buồn phiền, mà là những điều làm nhơ bẩn tâm, như tham, sân, si.", "क्लेश f28", P1)
row("vitakka", "tầm", "Ở đây, “tầm” không có nghĩa là tầm mức hay tìm kiếm, mà là việc đưa tâm đến và đặt tâm lên đối tượng.", "वितर्क f32", P1)
row("vicāra", "tứ", "Ở đây, “tứ” không có nghĩa là số bốn, mà là việc tâm dừng lại trên đối tượng và tiếp tục xem xét nó.", "विचार f33", P1)
row("pīti", "hỷ", "Ở đây, “hỷ” là niềm phấn khởi, hân hoan làm cho tâm tươi tỉnh.", "प्रीति f34", P1)
row("upekkhā", "xả", "Ở đây, “xả” không có nghĩa là xả bỏ hay thải ra, mà là cảm giác không dễ chịu cũng không khó chịu, hoặc sự quân bình của tâm.", "उपेक्षा f35", P1)
row("hetu", "nhân", "Ở đây, “nhân” không chỉ có nghĩa là nguyên nhân nói chung, mà là gốc rễ của tâm: tham, sân, si, hoặc không tham, không sân, không si.", "हेतु f19", P1 + "; exclusion cá nhân added (^2-4 «thuộc về cá nhân» comes first)", excl=r"dị\s+thục\s+nhân|cá\s+nhân")
row("sekkha / asekkha", "hữu học", "“Hữu học” là thuộc về đạo và quả của bậc thánh còn đang tu học; “vô học” là thuộc về quả của bậc thánh đã tu học xong, tức A-la-hán.", "शैक्ष f36", P1)
row("paccaya", "duyên", "Ở đây, “duyên” không có nghĩa là duyên số hay nét duyên dáng, mà là điều kiện giúp cho một pháp sinh khởi. “Hữu duyên” là có điều kiện như thế.", "प्रत्यय f20", P1 + " (first use hữu duyên, as in pi-1)", excl=r"duyên\s+(sinh|khởi)")
row("rūpa", "sắc", "Ở đây, “sắc” không có nghĩa là màu sắc hay sắc đẹp, mà là vật chất. Ở nhiều chỗ khác, “sắc” là đối tượng của mắt, tức những gì mắt thấy được.", "रूप f2", P1 + "; second sense (visible object) used from ^2-6 on")
row("lokuttara", "siêu thế", "“Siêu thế” là vượt khỏi thế gian: Niết-bàn, cùng với các đạo và quả của bậc thánh.", "लोकोत्तर f44", P1)
row("āsava", "lậu", "Ở đây, “lậu” không có nghĩa là buôn lậu, mà là những ô nhiễm rỉ ra trong tâm, làm tâm nhơ bẩn.", "आस्रव f16", P1 + "; first use «cảnh lậu», right after the «cảnh» note")
row("saṃyojana", "kiết sử", "Những sợi dây trói buộc chúng sinh vào vòng sinh tử.", "संयोजन f21", P1)
row("gantha", "phược", "Sự trói buộc, như những nút thắt buộc chặt chúng sinh.", "ग्रन्थ f22", P1)
row("ogha", "bộc lưu", "Dòng nước lũ, cuốn chúng sinh trôi đi trong vòng sinh tử.", "ओघ f23", P1)
row("yoga", "ách", "Ở đây, “ách” không có nghĩa là tai ách, mà là cái ách buộc lên cổ trâu bò: những gì buộc chặt chúng sinh vào vòng sinh tử.", "योग f24", P1)
row("nīvaraṇa", "cái", "Ở đây, “cái” không phải là từ chỉ đồ vật, mà có nghĩa là sự che lấp: những chướng ngại che lấp tâm, ngăn cản các điều tốt và sự an định của tâm.", "नीवरण f25", P1)
row("parāmāsa", "khinh thị", "Ở đây, “khinh thị” không có nghĩa là coi thường người khác, mà là sự bám giữ một quan điểm sai lầm, cho đó là đúng.", "परामर्श f26", P1)
row("cetasika", "tâm sở", "Những yếu tố sinh khởi cùng với tâm và đi cùng với tâm, như thọ.", "चेतसिक f30", P1)
row("upādā rūpa", "y sinh", "Ở đây, “y sinh” không liên quan đến ngành y, mà có nghĩa là nương vào bốn yếu tố vật chất căn bản (đất, nước, lửa, gió) mà có.", "उपादाय रूप f40", P1)
row("kāmāvacara", "dục giới", "Thuộc về cõi dục, tức thế giới của các thú vui giác quan.", "कामावचर f37", P1)
row("rūpāvacara", "sắc giới", "Thuộc về cõi vật chất vi tế.", "रूपावचर f38", P1)
row("arūpāvacara", "vô sắc giới", "Thuộc về cõi phi vật chất.", "अरूपावचर f39", P1)
row("nāma", "danh", "Ở đây, “danh” không có nghĩa là tên gọi hay danh tiếng, mà là phần phi vật chất, đối lại với “sắc” là phần vật chất.", "नाम f60", P1 + " (first use danh sắc, ^2-225)")
row("hiri (ahirika)", "tàm (vô tàm)", "“Tàm” là sự hổ thẹn trong lòng khi nghĩ đến việc làm xấu; “vô tàm” là không có sự hổ thẹn ấy.", "लज्जा f87", P1 + " (first use vô tàm, ^2-819, as in pi-1)", rx=r"vô\s+tàm")
row("anottappa (ottappa)", "quý (vô quý)", "Ở đây, “quý” không có nghĩa là quý giá, mà là sự ghê sợ hậu quả của việc làm xấu, khiến ta tránh xa điều xấu; “vô quý” là không có sự ghê sợ ấy.", "अनपत्राप्य f85", P1 + " (first use vô quý, ^2-819; «quý» earlier is everyday: ngọc quý, yêu quý)", rx=r"vô\s+quý")
row("dhātu", "giới", "Ở đây, “giới” không có nghĩa là giới luật hay ranh giới, mà là yếu tố căn bản, mang tính chất riêng của nó.", "धातु f42", P1 + " (first dhātu use «địa giới», ^2-33)", excl=r"(dục|sắc)\s+giới|giới\s+(cấm|lụy|bổn)|đầy\s+đủ\s+giới|về\s+giới|học\s+giới")
row("manasikāra", "tác ý", "Sự hướng tâm đến đối tượng.", "मनस्कार f76", P1)
row("āyatana", "xứ", "Ở đây, “xứ” không có nghĩa là xứ sở, mà là nơi kinh nghiệm sinh khởi, tức một giác quan hay đối tượng của nó, như mắt hay màu sắc.", "आयतन f9", P1)
row("paṭiccasamuppāda", "duyên khởi", "Sự sinh khởi nương vào các duyên.", "प्रतीत्यसमुत्पाद f67", P1 + "; the term occurs only in the chapter's closing line «Phân tích duyên khởi đã hoàn tất.» (^2-354, an ordinary text line, not a heading; the Hindi note is there too) and the label «Đây là mục về duyên khởi.» (^2-723)")
row("sampajañña", "tỉnh giác", "Sự hiểu biết rõ ràng, tức trí tuệ.", "सम्प्रजन्य f47", P1)
row("sati", "niệm", "Ở đây, “niệm” không có nghĩa là tụng niệm, mà là sự ghi nhớ, giữ điều đang xảy ra trong tâm, không để quên.", "स्मृति f52", P1 + " (first use chánh niệm, ^2-205)")
row("samatha", "chỉ", "Ở đây, “chỉ” không có nghĩa là “chỉ có” hay sợi chỉ, mà là sự lắng dịu, yên tĩnh và vững chắc của tâm.", "शमथ f59", P1 + "; first samatha use in a list of synonyms of định (^2-220); «chỉ lối», «cử chỉ» excluded", excl=r"chỉ\s+lối|cử\s+chỉ")
row("vipassanā", "quán", "Ở đây, “quán” không có nghĩa là quán xá, mà là sự thấy rõ các pháp đúng như bản chất thật của chúng.", "विपश्यना f79", P1 + "; first vipassanā use in a list of synonyms of tuệ (^2-525); thường quán (anupassanā, own note), quán xét, quán sát, quán rượu excluded", excl=r"thường\s+quán|quán\s+(rượu|xét|sát)")
row("phoṭṭhabba", "xúc (xúc xứ)", "Ở đây, “xúc” là đối tượng mà thân cảm nhận được, như cứng, mềm, nóng, lạnh.", "स्प्रष्टव्य f10", P1 + " (first use xúc xứ, ^2-5; pi-1 first use was «hay xúc»)", rx=r"(?<![\w-])xúc(?![\w-])", excl=r"xúc\s+động|có\s+xúc")
row("phassa", "xúc (nhãn xúc)", "Ở đây, “xúc” không chỉ là sự đụng chạm bằng tay, mà là sự gặp nhau của giác quan, đối tượng và thức.", "स्पर्श f17", P1 + " (first phassa use «nhãn xúc», ^2-15; pi-1 first use was «có xúc»)", rx=r"(?<=nhãn )xúc(?![\w-])")
row("saññā", "tưởng", "Ở đây, “tưởng” không có nghĩa là tưởng tượng hay tưởng rằng, mà là sự nhận biết, ghi nhận đối tượng, như nhận ra một màu là màu xanh.", "संज्ञा f4", P1)
row("cetanā", "tư", "Ở đây, “tư” không có nghĩa là riêng tư, mà là sự cố ý, ý muốn thúc đẩy việc làm và tạo nên nghiệp.", "चेतना f18", P1, excl=r"tư\s+duy|riêng\s+tư|thứ\s+tư|tư\s+nhân")
row("samādhi", "định", "Ở đây, “định” không có nghĩa là dự định hay quyết định, mà là sự an định, tâm vững chắc trên một đối tượng.", "समाधि f53", P1 + " (first use chánh định, ^2-205)", excl=r"nhất\s+định|bất\s+định|quyết\s+định|xác\s+định|chế\s+định|định\s+(danh|nghĩa)|ổn\s+định|cố\s+định")
row("moha (amoha)", "si (vô si)", "Ở đây, “si” không có nghĩa là si mê một người, mà là sự mê mờ, không thấy rõ sự thật; “vô si” là không có sự mê mờ ấy.", "मोह f46", P1 + " (first use is si alone, ^2-167; vô si follows at ^2-206)", rx=r"(?<![\w-])si(?![\w-])")
row("abhijjhā", "tham ác (vô tham ác)", "“Tham ác” là sự tham muốn chiếm lấy của người khác; “vô tham ác” là không có sự tham muốn ấy.", "अभिध्या f56", P1, rx=r"tham\s+ác")
row("byāpāda", "sân độc (vô sân độc)", "“Sân độc” là ý muốn điều xấu cho người khác; “vô sân độc” là không có ý muốn ấy.", "व्यापाद f48", P1, rx=r"sân\s+độc")
row("passaddhi", "khinh an", "Sự lắng dịu, êm ả, hết bứt rứt.", "प्रश्रब्धि f72", P1)
row("paṭiccasamuppanna", "duyên sinh", "Sinh khởi nương vào các duyên.", "प्रतीत्यसमुत्पन्न f83", P1)
row("khandha", "uẩn", "“Uẩn” có nghĩa là nhóm, khối. Có năm uẩn: sắc, thọ, tưởng, hành và thức.", "स्कन्ध f1", P1)
row("saṅkhāra", "hành", "Ở đây, “hành” không có nghĩa là hành động hay củ hành, mà là các yếu tố tâm tạo tác, như tư (ý muốn làm).", "संस्कार f5", P1 + " (first use hành uẩn, ^2-1)", excl=r"câu\s+hành|thực\s+hành|hành\s+(nan|dị|động|vi|trì|xử|hạ|giả|trình|hương)|tu\s+hành|tiến\s+hành|thi\s+hành|vận\s+hành")
row("kasiṇa", "biến xứ", "Vật dùng làm đối tượng để tu thiền, như một đĩa đất tròn; “địa biến xứ” là biến xứ đất.", "कसिण f64", P1)
row("muditā", "tùy hỷ", "Niềm vui theo khi thấy người khác được hạnh phúc, thành công.", "मुदिता f81", P1)
row("ākāsānañcāyatana", "không vô biên xứ", "Xứ của không gian vô tận: tầng thiền vô sắc thứ nhất, lấy không gian vô tận làm đối tượng.", "आकाशानन्त्यायतन f77", P1 + "; in pi-2 the third and fourth formless bases come first (^2-302), each note stands alone")
row("viññāṇañcāyatana", "thức vô biên xứ", "Xứ của thức vô tận: tầng thiền vô sắc thứ hai, lấy thức vô tận làm đối tượng.", "विज्ञानानन्त्यायतन f78", P1)
row("ākiñcaññāyatana", "vô sở hữu xứ", "Xứ của “không có gì cả”: tầng thiền vô sắc thứ ba.", "आकिंचन्यायतन f65", P1)
row("nevasaññānāsaññāyatana", "phi tưởng phi phi tưởng xứ", "Xứ của “không có tưởng cũng không phải không có tưởng”: tầng thiền vô sắc thứ tư, trong đó tưởng vi tế đến mức không thể nói là có, cũng không thể nói là không có.", "नैवसंज्ञानासंज्ञायतन f66", P1)
row("bojjhaṅga", "giác chi", "Yếu tố đưa đến giác ngộ; có bảy giác chi.", "सम्बोध्यंग f58", P1)
row("uddhacca", "trạo cử", "Sự xao động, bất an của tâm.", "औद्धत्य f63", P1)
row("paṭigha", "phẫn nhuế", "Sự bực tức, chống đối trong tâm.", "प्रतिघ f50", P1)
row("kiriya", "duy tác", "Tâm chỉ làm công việc của nó: không phải là nghiệp, cũng không phải là quả của nghiệp.", "क्रिया f57", P1)
row("mahābhūta", "đại hiển", "Bốn yếu tố vật chất căn bản: đất, nước, lửa và gió.", "महाभूत f7", P1)
row("viññatti", "biểu tri", "Cử động của thân hay lời nói, qua đó ý muốn của mình được người khác biết.", "विज्ञप्ति f41", P1)
row("sakkāyadiṭṭhi", "thân kiến", "Ở đây, “thân” không phải là thân thể, mà là năm uẩn: “thân kiến” là quan điểm sai lầm cho rằng một uẩn là tự ngã, hoặc tự ngã có uẩn, uẩn ở trong tự ngã, hay tự ngã ở trong uẩn.", "सत्कायदृष्टि f88", P1)
row("sīlabbatupādāna (sīlabbataparāmāsa)", "giới cấm thủ", "Ở đây, “giới cấm” không có nghĩa là giới luật nhà Phật, mà là các quy tắc và nghi thức bên ngoài: “giới cấm thủ” là sự bám chặt vào quan điểm cho rằng chỉ cần giữ các quy tắc và nghi thức ấy là được thanh tịnh.", "शीलव्रतपरामर्श f89", P1 + " (first use is the clinging sīlabbatupādāna, ^2-233, same Vietnamese term; the note covers both)")
row("puthujjana", "phàm phu", "Người thường, chưa đạt đến bậc thánh.", "पृथग्जन f84", P1)
row("macchariya", "lận sắt", "Sự keo kiệt, không muốn chia sẻ những gì của mình với người khác.", "मात्सर्य f86", P1)
row("thīna", "hôn trầm", "Sự uể oải, nặng nề của tâm.", "स्त्यान f69", P1)
row("middha", "thụy miên", "Sự đờ đẫn, lờ đờ như buồn ngủ.", "मिद्ध f70", P1)
row("kukkucca", "hối (trạo hối)", "Ở đây, “hối” là sự hối tiếc, lo lắng về việc đã làm hay chưa làm; “trạo hối” là trạo cử và hối.", "कौकृत्य f71", P1, rx=r"(?<![\w-])hối(?![\w-])")
row("sukha", "lạc", "Ở đây, “lạc” không có nghĩa là lạc đường, mà là sự dễ chịu, an vui.", "-", P1)
row("sampayutta", "tương ưng", "Ở đây, “tương ưng” không có nghĩa là “tương ứng”, mà là đi liền với nhau: cùng sinh khởi, cùng diệt và cùng nhận một đối tượng.", "-", P1)
row("saṃkiliṭṭha", "phiền toái", "Ở đây, “phiền toái” không có nghĩa là rắc rối, mà là bị phiền não làm cho nhơ bẩn.", "-", P1)
row("sahagata", "câu hành", "“Câu hành với” có nghĩa là cùng đi với, cùng có mặt với.", "-", P1)
row("magga", "đạo (sơ đạo)", "Ở đây, “đạo” không có nghĩa là tôn giáo, mà là con đường giác ngộ của bậc thánh, gồm bốn chặng. “Sơ đạo” là chặng đầu tiên; “ba đạo cao” là ba chặng sau.", "-", P1, rx=r"(?<![\w-])đạo(?![\w-])")
row("paritta", "hy thiểu", "“Hy thiểu” có nghĩa là nhỏ hẹp, có tầm mức thấp.", "-", P1)
row("mahaggata", "đáo đại", "“Đáo đại” có nghĩa là đã trở nên lớn, tức tâm đã được mở rộng nhờ thiền.", "-", P1)
row("hīna", "ty hạ", "“Ty hạ” có nghĩa là thấp kém.", "-", P1)
row("paṇīta", "tinh lương", "“Tinh lương” có nghĩa là cao quý, tốt đẹp nhất.", "-", P1)
row("uppanna", "sinh tồn", "Ở đây, “sinh tồn” không có nghĩa là sống sót, mà là đã sinh khởi và đang có mặt.", "-", P1 + " (first uppanna use ^2-152; «đồng sinh tồn với tâm» at ^2-33 is another term, own row)", excl=r"đồng\s+sinh\s+tồn")
row("sanidassana", "hữu kiến", "Ở đây, “hữu kiến” có nghĩa là thấy được bằng mắt; “vô kiến” là không thấy được bằng mắt.", "-", P1 + "; the same string means bhavadiṭṭhi from ^2-815 (own row)", rx=r"hữu\s+kiến")
row("sappaṭigha", "hữu đối chiếu", "Ở đây, “đối chiếu” không có nghĩa là so sánh, mà là sự va chạm. “Hữu đối chiếu” là có va chạm, như mắt với màu sắc hay tai với âm thanh; “vô đối chiếu” là không có va chạm như thế.", "-", P1)
row("saṅkhata / asaṅkhata", "hữu vi", "“Hữu vi” là do các duyên tạo thành; “vô vi” là không do duyên nào tạo thành, tức Niết-bàn.", "-", P1)
row("lokiya", "hiệp thế", "“Hiệp thế” là thuộc về thế gian, tức vòng sinh tử.", "-", P1)
row("cittasamuṭṭhāna", "sở sinh (có tâm làm sở sinh)", "“Có tâm làm sở sinh” là do tâm làm cho sinh ra.", "-", P1, rx=r"sở\s+sinh")
row("cittānuparivatti", "tùng tâm thông lưu", "Đi theo tâm: cùng sinh khởi và cùng diệt với tâm.", "-", P1)
row("saraṇa / araṇa", "hữu tranh", "“Hữu tranh” là có sự xung đột, tức có phiền não gây xung đột; “vô tranh” là không có như thế.", "-", P1)
row("paññatti", "chế định", "Sự đặt ra tên gọi, cách gọi để chỉ một điều gì.", "-", P1)
row("dovacassatā", "nan giáo", "“Nan giáo” là khó dạy, khó bảo, không chịu nghe lời khuyên.", "-", P1)
row("bhojane mattaññutā", "tri độ thực", "Biết vừa đủ trong việc ăn uống.", "-", P1)
row("paggāha", "sách tấn", "Sự nâng đỡ, thúc đẩy tâm bằng nỗ lực.", "-", P1 + " (first use «sách tấn gánh vác», a synonym of tinh tấn, ^2-220)")
row("sīlavipatti / diṭṭhivipatti", "giới lụy", "“Giới lụy” là sự hư hỏng về giới, tức về nếp sống đạo đức; “kiến lụy” là sự hư hỏng về quan điểm.", "-", P1)
row("dosa (adosa)", "sân (vô sân)", "Ở đây, “sân” không có nghĩa là cái sân, mà là sự giận dữ, ghét bỏ; “vô sân” là không có sự giận ghét ấy.", "-", P1 + " (first use sân alone, ^2-167)", rx=r"(?<![\w-])sân(?![\w-])", excl=r"sân\s+độc")
row("kāya (mental body)", "thân (thân khinh an)", "Ở đây, “thân” không phải là thân thể, mà là nhóm các yếu tố tâm đi cùng với tâm: thọ, tưởng và hành.", "-", P1 + "; earlier «thân» in pi-2 is the body (thân xúc, thân quyền …), the everyday sense; first mental-body use «thân khinh an», ^2-469", rx=r"thân(?=\s+khinh\s+an)")
row("kammaññatā", "thích dụng", "Ở trạng thái dễ sử dụng, sẵn sàng cho việc làm.", "-", P1 + " (first use «sự không thích dụng», ^2-546)")
row("dhammavicaya", "trạch pháp", "Sự xem xét, phân biệt các pháp; một tên gọi khác của tuệ.", "-", P1)
row("sasaṅkhārika", "hữu trợ", "Có sự thúc đẩy, do tự mình hay do người khác nhắc bảo.", "ससंस्कारिक f61", P1)
row("paṭipadā / abhiññā", "hành nan (đắc trì, hành dị, đắc cấp)", "Ở đây, “hành” là sự thực hành, “đắc” là sự chứng đắc: “hành nan” là thực hành khó khăn, “hành dị” là thực hành dễ dàng; “đắc trì” là chứng đắc chậm, “đắc cấp” là chứng đắc nhanh.", "-", P1, rx=r"hành\s+nan")
row("anaññātaññassāmītindriya", "tri vị tri quyền", "Năng lực “ta sẽ biết điều chưa từng biết”: trí tuệ ở sơ đạo.", "-", P1)
row("suññata", "tánh không", "Ở đây, “tánh không” là tên gọi của thiền siêu thế: thấy các pháp là trống rỗng, không có tự ngã.", "-", P1)
row("iddhipāda", "như ý túc", "Nền tảng để thành tựu điều mình mong muốn; có bốn: dục, tinh tấn, tâm và thẩm xét.", "ऋद्धिपाद f74", P1)
row("aññindriya", "tri dĩ tri quyền", "Năng lực hiểu biết của người đã biết chân lý, có ở các chặng giữa của con đường giác ngộ.", "-", P1)
row("māna", "mạn", "Sự tự cao, so sánh mình với người khác.", "-", P1)
row("anusaya", "tùy miên", "Khuynh hướng xấu tiềm ẩn trong tâm, chờ dịp để sinh khởi.", "-", P1)
row("pariyuṭṭhāna", "triền", "Sự vây phủ của phiền não khi nó đã khởi lên trong tâm.", "-", P1)
row("aññātāvindriya", "tri cụ tri quyền", "Năng lực hiểu biết của người đã biết trọn vẹn, tức của bậc A-la-hán.", "-", P1)
row("niddesa", "xiển minh", "Phần giải thích chi tiết.", "-", P1 + "; as in pi-1 the word occurs only in closing title lines (10, all repeating a heading); first ^2-291", title=True)
row("pasāda", "tịnh sắc", "Phần vật chất trong suốt, nhạy bén ở giác quan, nhờ đó giác quan nhận được đối tượng.", "-", P1)
row("kabaḷīkāra āhāra", "đoàn thực", "Thức ăn được ăn từng miếng, tức thức ăn vật chất.", "-", P1)
row("samaṅgī", "tề toàn", "Có đầy đủ, đang có.", "-", P1)

# ======== (a') carried from pi-1 with the text adjusted to the pi-2 first use ========
row("ārammaṇa", "cảnh", "Ở đây, “cảnh” không có nghĩa là phong cảnh, mà là đối tượng mà tâm nhận biết, như một màu sắc hay một âm thanh. “Cảnh lậu” là pháp có thể làm đối tượng cho lậu; “cảnh kiết sử”, “cảnh thủ”, “cảnh phiền não” và các cụm tương tự cũng hiểu theo cách ấy.", "आलम्बन f29",
    "from pi-1, text adjusted: first use is «cảnh lậu» (^2-11), not «cảnh thủ»; the second sentence now explains cảnh lậu and the cảnh X pattern")
row("rāga / taṇhā", "ái", "Ở đây, “ái” không có nghĩa là tình yêu, mà là lòng khao khát, thèm muốn.", "राग f45",
    "from pi-1, text adjusted: first use is ái alone (rāga, «sự hủy diệt ái», ^2-167), not hữu ái; the hữu ái sentence moved to the bhava note", rx=r"(?<![\w-])ái(?![\w-])")
row("bhava", "hữu (hữu ái, ly hữu ái)", "Ở đây, “hữu” là sự hiện hữu, tức sự có mặt hay tái sinh trong một cõi. “Hữu ái” là sự khao khát được hiện hữu, được tiếp tục sống; “ly hữu ái” là sự khao khát không còn hiện hữu nữa.", "भव f51",
    "from pi-1, text adjusted: first bhava use is «ái dẫn đến hữu mới», with dục ái, hữu ái, ly hữu ái in the same line (^2-203); the hữu kiến / ly hữu kiến part moved to its own row at ^2-815", rx=r"hữu(?=\s+mới)")
row("bhavadiṭṭhi / vibhavadiṭṭhi", "hữu kiến (ly hữu kiến)", "Ở đây, “hữu kiến” không có nghĩa là thấy được, mà là quan điểm cho rằng tự ngã và thế giới tồn tại mãi mãi; “ly hữu kiến” là quan điểm cho rằng chúng sẽ hoàn toàn mất đi.", "-",
    "from pi-1, text adjusted: the second half of pi-1's bhava note, at the first bhavadiṭṭhi use (^2-815); same string as sanidassana «hữu kiến» at ^2-33 (own note), so two notes", rx=r"hữu\s+kiến", start="2-815")
row("jhāna", "thiền (thành tựu thiền)", "Ở đây, “thiền” không chỉ là việc ngồi thiền nói chung, mà là trạng thái tâm lắng sâu, an trú vững vàng trên một đối tượng; “người đang ở trong thành tựu thiền” là người đang an trú trong trạng thái ấy.", "ध्यान f15",
    "from pi-1, text adjusted: first use is «thành tựu thiền» (samāpanna, ^2-11), not nhập thiền; the last clause explains that phrase", rx=r"(?<![\w-])thiền(?![\w-])")
row("indriya", "quyền (nữ quyền)", "Ở đây, “quyền” không có nghĩa là quyền lợi hay quyền hành, mà là năng lực làm chủ trong phạm vi của nó, như các giác quan mắt, tai. “Nữ quyền” ở đây không phải là quyền của phụ nữ, mà là năng lực làm nên tính nữ.", "इन्द्रिय f11",
    "from pi-1, text adjusted: first use is «Nữ quyền» (^2-5; everyday «nữ quyền» = women's rights), not thu thúc môn quyền (^2-517, where the text glosses it with «phòng hộ cửa các giác quan»)", rx=r"(?<![\w-])quyền(?![\w-])")
row("viññāṇa", "thức", "Ở đây, “thức” là sự biết đối tượng, như mắt thấy hay tai nghe.", "विज्ञान f6",
    "from pi-1, text adjusted: pi-1's thức / ý thức note split; «thức» first used alone in thức uẩn (^2-1), ý thức only at ^2-27", excl=r"ý\s+thức|thức\s+(ăn|dậy|canh)|tỉnh\s+thức|nhận\s+thức|kiến\s+thức|hình\s+thức|ý\s+thức")
row("manoviññāṇa", "ý thức", "“Ý thức” ở đây không mang nghĩa thông thường là sự nhận thức hay ý thức trách nhiệm, mà là thức sinh khởi nơi ý, biết các đối tượng của ý.", "-",
    "from pi-1, text adjusted: second half of pi-1's thức / ý thức note, at the first ý thức (^2-27)", rx=r"ý\s+thức")
row("somanassa", "hỷ thọ (hỷ quyền)", "“Hỷ quyền” là cảm giác vui trong tâm, một loại thọ, cũng gọi là hỷ thọ; khác với “hỷ” là niềm phấn khởi.", "-",
    "from pi-1, text adjusted: first somanassa use is «hỷ quyền» in the five feeling faculties (^2-34); «hỷ thọ» only from ^2-205", rx=r"hỷ\s+(quyền|thọ)")
row("tika / duka", "nhị đề (tam đề)", "“Nhị đề” là các đề mục nhóm hai, “tam đề” là các đề mục nhóm ba, dùng để phân loại các pháp.", "-",
    "from pi-1, text adjusted: pi-1's mẫu đề / tam đề / nhị đề note split; nhị đề first in the label line «Phần dựa trên nhị đề.» (^2-37, an ordinary text line), tam đề in «Phần dựa trên tam đề.» (^2-42) and in running text at ^2-66", rx=r"nhị\s+đề|tam\s+đề")
row("mātikā", "mẫu đề", "“Mẫu đề” là bảng đề mục, làm khuôn cho các phần giải thích về sau.", "-",
    "from pi-1, text adjusted: «ở đầu sách» dropped (in the Vibhaṅga the mẫu đề are inside chapters); the word occurs only in closing title lines («Mẫu đề.», ^2-247 and ^2-842) and headings, as in pi-1", rx=r"mẫu\s+đề", title=True)

# ======== (b) added for pi-2 ========
A = "added: "
U = "unsure: added; "
row("cittasahabhū", "đồng sinh tồn (với tâm)", "Ở đây, “đồng sinh tồn với tâm” không có nghĩa là cùng sống sót với tâm, mà là cùng sinh khởi và cùng có mặt với tâm.", "-",
    A + "«sinh tồn» reads as 'survive'; in pi-2 this dyad (^2-33) comes before the uppanna note (in pi-1 it came after it and had no note)", rx=r"đồng\s+sinh\s+tồn")
row("domanassa", "ưu (ưu quyền)", "“Ưu” là cảm giác buồn khổ trong tâm, một loại thọ, ngược với hỷ thọ.", "-",
    U + "single opaque syllable (everyday ưu = ưu tiên, ưu điểm); first use «ưu quyền» next to «hỷ quyền» (^2-34); pi-1 had 39 uses without a note", rx=r"ưu\s+quyền")
row("mettā", "từ", "Ở đây, “từ” không phải là “từ” trong “từ ngữ” hay “bắt đầu từ”, mà là lòng thương mến, mong cho chúng sinh được an vui. “Từ tâm giải thoát” là tâm được giải thoát nhờ lòng từ.", "-",
    A + "misleads badly (từ = word, from); first use ^2-182, then the Appamaññā chapter (^2-642 on); pi-1 had one use («lòng từ»)", rx=r"từ(?=\s+đối\s+với\s+chúng\s+sinh)")
row("karuṇā", "bi", "Ở đây, “bi” không có nghĩa là bi thương hay bi quan, mà là lòng thương xót, mong cho chúng sinh thoát khổ.", "-",
    A + "misleads (sad, tragic); first use ^2-182", rx=r"bi(?=\s+đối\s+với\s+chúng\s+sinh)")
row("ariyasacca / sacca", "đế (thánh đế)", "“Đế” là sự thật; “thánh đế” là sự thật cao quý, sự thật của bậc thánh.", "-",
    A + "opaque (everyday đế = emperor, base); chapter 4 is on it (431 uses); pi-1 had 5 uses without a note", rx=r"thánh\s+đế")
row("samudaya", "tập (khổ tập)", "Ở đây, “tập” không có nghĩa là luyện tập hay tập hợp, mà là nguồn gốc sinh khởi: “khổ tập” là nguồn gốc của khổ.", "-",
    A + "misleads (practise, collect); first use ^2-189", rx=r"(?<=khổ )tập(?![\w-])")
row("nirodha", "diệt (khổ diệt)", "Ở đây, “diệt” không có nghĩa là tiêu diệt, mà là sự chấm dứt: “khổ diệt” là sự chấm dứt của khổ.", "-",
    U + "diệt reads as 'destroy', but 'cease' (sinh diệt) is also everyday; first use ^2-189", rx=r"(?<=khổ )diệt(?![\w-])")
row("dukkhanirodhagāminī paṭipadā", "tiến hành (khổ diệt tiến hành)", "Ở đây, “tiến hành” không có nghĩa là thực hiện một việc, mà là con đường thực hành dẫn đến: “khổ diệt tiến hành” là con đường thực hành dẫn đến sự chấm dứt của khổ.", "-",
    A + "misleads (carry out); first use ^2-189; pi-1 had 7 uses without a note", rx=r"tiến\s+hành")
row("parideva", "bi (sầu, bi, khổ, ưu, não)", "Ở đây, “bi” không phải là lòng thương xót, mà là sự than khóc khi gặp điều khổ.", "-",
    A + "same word as karuṇā «bi» (^2-182) in another sense, so a second note; first use ^2-190 (the text defines it at ^2-195)", rx=r"(?<=sầu, )bi(?![\w-])")
row("upāyāsa", "não", "Ở đây, “não” không có nghĩa là bộ não, mà là sự phiền muộn, tuyệt vọng.", "-",
    A + "misleads (brain); first use ^2-190; gloss after the text's own definition at ^2-198", rx=r"(?<![\w-])não(?![\w-])", excl=r"phiền\s+não")
row("salla", "tiễn (tiễn sầu muộn)", "Ở đây, “tiễn” không có nghĩa là tiễn đưa, mà là mũi tên: “tiễn sầu muộn” là mũi tên của sầu muộn.", "-",
    A + "misleads (see off); first use ^2-194", rx=r"tiễn(?=\s+sầu)")
row("ariya aṭṭhaṅgika magga / maggaṅga", "bát chi thánh đạo (đạo chi)", "“Chi” là yếu tố: “bát chi thánh đạo” là con đường của bậc thánh gồm tám yếu tố, kể ra ngay sau đó; mỗi yếu tố ấy là một “đạo chi”.", "-",
    A + "chi reads as 'spend, what'; one note for bát chi thánh đạo (^2-205) and đạo chi (^2-206, chapter 11); pi-1 had đạo chi (31 uses) without a note", rx=r"bát\s+chi\s+thánh\s+đạo")
row("musāvāda / pisuṇā / pharusā vācā / samphappalāpa", "vọng ngữ (lưỡng thiệt, ác khẩu, ỷ ngữ)", "“Vọng ngữ” là nói dối; “lưỡng thiệt” là nói lời chia rẽ; “ác khẩu” là nói lời thô ác; “ỷ ngữ” là nói chuyện vô ích.", "-",
    A + "four opaque names in one line (^2-205), one note", rx=r"vọng\s+ngữ")
row("anupassanā", "quán (thường quán)", "Ở đây, “quán” không có nghĩa là quán xá, mà là sự chú tâm quan sát: “thường quán thân” là luôn chú tâm quan sát thân.", "अनुपश्यना f55",
    A + "new sense of «quán» (anupassanā), first at ^2-205; vipassanā «quán» keeps pi-1's note at ^2-525", rx=r"(?<=thường )quán(?![\w-])")
row("catutthajjhāna", "tứ thiền", "Ở đây, “tứ” là số bốn: “tứ thiền” là tầng thiền thứ tư, khác với “tứ” trong “hữu tầm hữu tứ”.", "-",
    U + "the «tứ» note (vicāra) says tứ is not 'four', but in tứ thiền (and tứ uẩn hữu ^2-234, tứ vô lượng ^2-702) it is; pi-1 has the same clash (80 uses) without a note", rx=r"tứ\s+thiền")
row("saḷāyatana", "lục nhập", "“Lục nhập” là sáu xứ, tức sáu giác quan: mắt, tai, mũi, lưỡi, thân và ý.", "-",
    A + "opaque (nhập = enter); first use ^2-225")
row("jarāmaraṇa", "lão tử", "“Lão tử” là già và chết.", "-",
    U + "reads as the name Lão Tử (Laozi); the text glosses lão and tử at ^2-236; first use ^2-225")
row("adhimokkha", "thắng giải", "Ở đây, “thắng giải” không có nghĩa là giành giải thưởng, mà là sự quyết định dứt khoát, tâm tin chắc vào đối tượng.", "-",
    A + "misleads (win a prize); 151 uses from ^2-280; gloss after the text's own definition at ^2-281")
row("satipaṭṭhāna", "niệm xứ", "Ở đây, “xứ” không phải là giác quan hay đối tượng của nó; “niệm xứ” là chỗ để niệm được thiết lập: thân, thọ, tâm và các pháp.", "स्मृतिप्रस्थान f68",
    U + "pi-1 left niệm xứ without a note (4 uses in a list); in pi-2 it opens chapter 7 and the «xứ» note (sense base) would mislead here")
row("vīmaṃsāsamādhi", "thẩm định", "Ở đây, “thẩm định” không có nghĩa là đánh giá, mà là định có được nhờ lấy sự thẩm xét làm chính.", "-",
    A + "misleads (appraise); first use ^2-431 (the text explains dục định the same way at ^2-432)")
row("pātimokkha", "giới bổn", "Bộ giới luật căn bản của tỳ-khưu.", "-",
    A + "opaque, and the «giới» note (element) would mislead; first use ^2-508; the text glosses it at ^2-511")
row("sikkhāpada", "học giới", "Ở đây, “giới” không phải là yếu tố, mà là giới điều: “học giới” là các điều học, các giới điều mà người tu học và giữ gìn.", "शिक्षापद f75",
    A + "the «giới» note (element) would mislead; chapter 14 is on it; first use ^2-508")
row("caṅkama", "kinh hành", "Đi tới đi lui chậm rãi trên một lối đi, trong khi giữ tâm tu tập.", "-",
    U + "opaque (kinh = scripture), 3 uses at ^2-519")
row("sāvaka", "thanh văn", "Các đệ tử nghe và theo lời dạy của Đức Phật.", "-",
    U + "opaque (thanh = sound), 3 uses; first ^2-588")
row("appamaññā", "vô lượng (bốn vô lượng)", "Ở đây, “bốn vô lượng” là bốn tâm trải rộng không giới hạn đến mọi chúng sinh: từ, bi, tùy hỷ và xả.", "अप्रमाण f80",
    A + "new sense: in pi-1 and the pi-2 matrix (^2-35) vô lượng is appamāṇa (immeasurable), left without a note; here the four states, chapter 13 (^2-642)", rx=r"vô\s+lượng", start="2-642")
row("pamāda", "phóng dật", "Ở đây, “phóng dật” là sự buông lung, lơ là, không giữ tâm cẩn trọng.", "-",
    A + "everyday sense (dissolute, unrestrained) differs; 51 uses from ^2-703")
row("paṭisambhidā", "vô ngại giải", "Sự hiểu biết thông suốt, không bị gì ngăn ngại; có bốn, kể ra ngay sau đó.", "प्रतिसम्भिदा f82",
    A + "opaque; chapter 15 (319 uses), first ^2-718")
row("navaṅga satthusāsana", "khế kinh (trùng tụng, ký thuyết …)", "Chín loại lời dạy trong kinh điển, phân theo hình thức: bài kinh, văn xuôi xen kệ, lời giải đáp, kệ, lời cảm hứng, lời dạy “như vầy đã được nói”, chuyện tiền thân, chuyện chưa từng có, và lời giảng theo lối hỏi đáp.", "-",
    U + "nine opaque names, one use each, in one line (^2-724); one note for all nine; the glosses go a little beyond the text", rx=r"khế\s+kinh")
row("iriyāpatha", "oai nghi", "Ở đây, “oai nghi” không phải là dáng vẻ trang nghiêm, mà là các tư thế của thân: đi, đứng, ngồi, nằm.", "-",
    A + "everyday sense (dignified bearing) differs; first use ^2-751")
row("cintāmayā / sutamayā / bhāvanāmayā paññā", "tư tuệ (văn tuệ, tu tuệ)", "Ở đây, “tư” không phải là sự cố ý, mà là sự suy nghĩ: “tư tuệ” là tuệ có được nhờ tự mình suy xét; “văn tuệ” là tuệ có được nhờ nghe; “tu tuệ” là tuệ có được nhờ tu tập.", "-",
    A + "the «tư» note (cetanā) would mislead; first use ^2-753, defined at ^2-768", rx=r"tư\s+tuệ")
row("adhisīla / adhicitta / adhipaññā", "tăng thượng (giới, tâm, tuệ)", "“Tăng thượng” có nghĩa là cao hơn, vượt trội.", "-",
    A + "opaque; first use ^2-753; tăng thượng mạn has its own note", rx=r"tăng\s+thượng", excl=r"tăng\s+thượng\s+mạn")
row("kammassakatañāṇa / saccānulomikañāṇa", "trí nghiệp sở (trí đế thuận)", "“Trí nghiệp sở” là trí biết rằng nghiệp là tài sản của chính mình; “trí đế thuận” là trí chấp nhận thuận theo sự thật, như thấy rằng sắc là vô thường.", "-",
    U + "opaque, rare (4 uses each, ^2-754); glosses after the text's own definitions at ^2-768 and ^2-793; pi-1 had one use of each without a note", rx=r"trí\s+nghiệp\s+sở")
row("sammutiñāṇa", "tục trí", "Trí về những điều theo quy ước, cách gọi thông thường.", "-",
    U + "opaque, «tục» reads as 'vulgar'; one use in a list (^2-754)")
row("nibbidā", "yểm ly", "Sự chán lìa, không còn ham thích.", "-",
    A + "opaque; 16 uses from ^2-754")
row("vodāna", "dũ tịnh", "Sự trong sạch, ngược với sự vẩn đục.", "-",
    A + "opaque; 6 uses from ^2-760")
row("pubbenivāsa", "túc mạng", "Các đời sống trước đây.", "-",
    A + "opaque; first use ^2-760 (the text spells it out at ^2-829); pi-1 had one use without a note")
row("opapātika", "hóa sinh", "Chúng sinh tự nhiên sinh ra, không qua cha mẹ.", "-",
    U + "opaque; first use ^2-793; pi-1 had 3 uses without a note", rx=r"hóa\s+sinh")
row("sotāpatti / sakadāgāmī / anāgāmī", "dự lưu (nhất lai, bất lai)", "Tên của các bậc thánh: “dự lưu” là đã vào dòng thánh, “nhất lai” là còn trở lại cõi này một lần, “bất lai” là không còn trở lại cõi này.", "-",
    A + "opaque; 2 uses each, one line (^2-807)", rx=r"dự\s+lưu")
row("nirodhasamāpatti", "thiền diệt (nhập thiền diệt)", "Sự chứng nhập trong đó tưởng và thọ tạm thời chấm dứt.", "-",
    A + "opaque; first use ^2-808; the text names it «diệt thọ tưởng» at ^2-828", rx=r"thiền\s+diệt")
row("sugati / duggati", "thiện thú (ác thú)", "Ở đây, “thú” không có nghĩa là con thú, mà là nơi tái sinh: “thiện thú” là nơi tái sinh tốt, “ác thú” là nơi tái sinh xấu.", "-",
    A + "ác thú reads as 'wild beast'; first use thiện thú, ^2-809", rx=r"(thiện|ác)\s+thú")
row("cakkavatti", "chuyển luân thánh vương", "Vị vua cai trị khắp thế gian bằng chánh pháp.", "-",
    U + "opaque, rare (4 uses at ^2-809)")
row("tiracchāna", "bàng sinh", "Loài vật.", "-",
    U + "opaque, 13 uses from ^2-811; ngạ quỷ, a-tu-la, địa ngục left as known")
row("kilesavatthu", "phiền não tông", "Ở đây, “tông” không có nghĩa là tông phái, mà là nền tảng: “phiền não tông” là những phiền não làm nền tảng, như tham, sân, si.", "-",
    A + "misleads (sect); first use ^2-819", rx=r"phiền\s+não\s+tông")
row("adhimāna", "tăng thượng mạn", "Sự tự cho là mình đã chứng đắc điều mình chưa chứng đắc.", "-",
    A + "opaque; first use ^2-832, gloss after the text's own definition at ^2-882")
row("mānātimāna", "mạn quá mạn", "Mạn tăng lên: trước tự cho mình bằng người, sau lại tự cho mình hơn người.", "-",
    U + "opaque, 4 uses; gloss after the text's own definition at ^2-880; first ^2-832")
row("paḷāsa", "ỷ bằng", "Sự ganh đua, đòi ngang hàng với người khác.", "-",
    A + "opaque; first use ^2-833, gloss after the text's own definition at ^2-892")
row("makkha", "vong ân", "Ở đây, “vong ân” không chỉ là quên ơn, mà là sự gièm pha, thái độ khắc nghiệt đối với người khác.", "-",
    U + "everyday sense (ingratitude) is narrower than the text's definition (gièm pha, khắc nghiệt, ^2-892); first ^2-833")
row("kasāva", "thủy sáp", "Chất làm vẩn đục; ở đây là những gì làm tâm vẩn đục, như ái, sân, si.", "-",
    A + "opaque; first use ^2-834, the text lists them at ^2-U6")
row("kosajja", "giải đãi", "Sự lười biếng.", "-",
    A + "opaque; first use ^2-834")
row("ānantarikakamma", "nghiệp vô gián", "“Vô gián” là không có khoảng cách: “nghiệp vô gián” là nghiệp nặng đến mức chắc chắn cho quả ngay sau khi chết.", "-",
    U + "opaque; first use ^2-836, the text lists the five at ^2-U55; the gloss of the effect goes a little beyond the text", rx=r"nghiệp\s+vô\s+gián")
row("lokadhamma", "thế pháp", "Những điều của thế gian: được và mất lợi lộc, được và mất danh tiếng, được khen và bị chê, lạc và khổ.", "-",
    A + "opaque; first use ^2-839, gloss after the text's own list at ^2-954")


def find(lines, is_title, order, r):
    rx = re.compile(r"(?<![\w-])" + r["rx"] + r"(?![\w-])" if not r["rx"].startswith("(?") else r["rx"], re.I)
    excl = re.compile(r["excl"], re.I) if r["excl"] else None
    start = order[r["start"]] if r["start"] else -1
    for pos, bid, ln, t in lines:
        if pos < start:
            continue
        if is_title(t) and not r["title"]:
            continue
        for m in rx.finditer(t):
            if excl:
                a0 = max(0, m.start() - 20)
                win = t[a0:m.end() + 20]
                # exclusion only if the excluded phrase overlaps the match
                if any(a0 + e.start() < m.end() and a0 + e.end() > m.start() for e in excl.finditer(win)):
                    continue
            return (pos, m.start(), bid, ln, t, m)
    return None


def setup():
    lines = running_lines()
    htexts = set()
    for _, h in headings():
        t = re.sub(r"^#+\s*", "", h)
        t = re.sub(r"\s\^[0-9A-Za-z-]+\s*$", "", t).strip().lower()
        htexts.add(t)

    def is_title(t):
        return t.rstrip(".").strip().lower() in htexts

    order = {}
    for pos, bid, ln, t in lines:
        order.setdefault(bid, pos)
    return lines, is_title, order


def main():
    lines, is_title, order = setup()
    out = []
    missing = 0
    for r in R:
        hit = find(lines, is_title, order, r)
        if not hit:
            print("NOT FOUND:", r["pali"], r["term"])
            missing += 1
            continue
        pos, off, bid, ln, t, m = hit
        a = max(0, m.start() - 40)
        ex = ("…" if a else "") + t[a:m.start()] + "«" + m.group(0) + "»" + t[m.end():m.end() + 40] + ("…" if m.end() + 40 < len(t) else "")
        out.append((pos, m.end(), r, bid, ln, ex, is_title(t)))
    out.sort(key=lambda x: (x[0], x[1]))
    with open(HERE + "footnotes-vi.tsv", "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, delimiter="\t", lineterminator="\n", quoting=csv.QUOTE_MINIMAL)
        w.writerow(["n", "pali", "term_vi", "first_block", "first_line_excerpt", "footnote_vi", "hindi_counterpart", "why"])
        for i, (pos, end, r, bid, ln, ex, tl) in enumerate(out, 1):
            why = r["why"] + ("; first use is a closing title line" if tl and "title" not in r["why"] else "")
            w.writerow([i, r["pali"], r["term"], bid, ex, nfc(r["fn"]), r["hi"], why])
    # checks
    spots = {}
    for pos, end, r, bid, ln, ex, tl in out:
        spots.setdefault((ln, end), []).append(r["term"])
    same = {k: v for k, v in spots.items() if len(v) > 1}
    dash = [r["term"] for r in R if re.search("[\u2013\u2014]", r["fn"])]
    seed = [r["term"] for r in R if re.search(r"\bseed\b", r["fn"], re.I)]
    nonnfc = [r["term"] for r in R if nfc(r["fn"]) != r["fn"]]
    terms = [(r["pali"], r["term"]) for r in R]
    dup = {x for x in terms if terms.count(x) > 1}
    print(len(out), "rows written;", missing, "not found;", "same spot:", same or 0, "; dash in notes:", dash or 0,
          "; 'seed':", seed or 0, "; not NFC:", nonnfc or 0, "; duplicate rows:", dup or 0)


if __name__ == "__main__":
    main()
