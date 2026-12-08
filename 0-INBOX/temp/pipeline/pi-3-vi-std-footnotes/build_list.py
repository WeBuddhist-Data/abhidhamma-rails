"""Build footnotes-vi.tsv: the draft standard-term footnote list for Vietnamese pi-3 (Dhātukathā).

Same method as pi-1 and pi-2 (../pi-2-vi-std-footnotes/build_list.py): for each row, the first use in running
text of the track copy (reading order; no headings, no durchen or footnote definitions, the existing
[^fN] / [^dN] markers stripped; closing title lines that repeat a heading are skipped unless the row
allows them), with its block id and an excerpt. Nothing is placed in any translation file.

Rows: (a) the approved pi-1 / pi-2 rows whose term occurs in the pi-3 running text, with the placed wording
(pi-2's where both have it) unless the pi-3 first use is in another sense or form; (b) new rows for pi-3.
Hindi counterpart: the pi-3 Hindi plain note (fn-out/hi footnotes-map, first note of that term).
usage: python -I -X utf8 -B build_list.py
"""
import csv
import re
import sys

HERE = "D:/Work/OpenPecha/abhidhamma-rails/0-INBOX/temp/pipeline/pi-3-vi-std-footnotes/"
sys.path.insert(0, HERE)
from vi_text import running_lines, headings, nfc

# each row: pali, term_vi, footnote, hindi counterpart (pi-3 Hindi plain note, label), why,
#           regex, exclude-context regex, start block, allow title line
R = []


def row(pali, term, fn, hi="-", why="", rx=None, excl=None, start=None, title=False):
    R.append(dict(pali=pali, term=term, fn=fn, hi=hi, why=why,
                  rx=rx or re.escape(term).replace(r"\ ", r"\s+"), excl=excl, start=start, title=title))


P1 = "from pi-1"
P2 = "from pi-2"

# ======== (a) carried unchanged (same Pāli concept, same sense at the pi-3 first use) ========
row("sampayutta", "tương ưng", "Ở đây, “tương ưng” không có nghĩa là “tương ứng”, mà là đi liền với nhau: cùng sinh khởi, cùng diệt và cùng nhận một đối tượng.", "-", P1 + " (first use in the method list, ^3-1; bất tương ưng follows)")
row("khandha", "uẩn", "“Uẩn” có nghĩa là nhóm, khối. Có năm uẩn: sắc, thọ, tưởng, hành và thức.", "-", P1)
row("āyatana", "xứ", "Ở đây, “xứ” không có nghĩa là xứ sở, mà là nơi kinh nghiệm sinh khởi, tức một giác quan hay đối tượng của nó, như mắt hay màu sắc.", "-", P1)
row("dhātu", "giới", "Ở đây, “giới” không có nghĩa là giới luật hay ranh giới, mà là yếu tố căn bản, mang tính chất riêng của nó.", "-", P1 + " (first use «mười tám giới», ^3-2)",
    excl=r"(dục|sắc)\s+giới|giới\s+(cấm|lụy|bổn)")
row("paṭiccasamuppāda", "duyên khởi", "Sự sinh khởi nương vào các duyên.", "-", P1)
row("iddhipāda", "như ý túc", "Nền tảng để thành tựu điều mình mong muốn; có bốn: dục, tinh tấn, tâm và thẩm xét.", "-", P1)
row("appamaññā", "vô lượng (bốn vô lượng)", "Ở đây, “bốn vô lượng” là bốn tâm trải rộng không giới hạn đến mọi chúng sinh: từ, bi, tùy hỷ và xả.", "-",
    P2 + " (in pi-3 the four states come first, ^3-2 «bốn vô lượng»; the matrix sense appamāṇa follows at ^3-96, own row)", rx=r"vô\s+lượng")
row("bojjhaṅga", "giác chi", "Yếu tố đưa đến giác ngộ; có bảy giác chi.", "-", P1)
row("phassa", "xúc (xúc, thọ, tưởng …)", "Ở đây, “xúc” không chỉ là sự đụng chạm bằng tay, mà là sự gặp nhau của giác quan, đối tượng và thức.", "-",
    P1 + " (first use is phassa, item 16 of the internal matrix, ^3-2; the phoṭṭhabba «xúc xứ» note follows at ^3-23)", rx=r"(?<![\w-])xúc(?=,\s+thọ)")
row("vedanā", "thọ", "Ở đây, “thọ” không có nghĩa là sống lâu, mà là cảm giác đi kèm mỗi kinh nghiệm: dễ chịu, khó chịu, hay không dễ chịu cũng không khó chịu.", "-", P1)
row("saññā", "tưởng", "Ở đây, “tưởng” không có nghĩa là tưởng tượng hay tưởng rằng, mà là sự nhận biết, ghi nhận đối tượng, như nhận ra một màu là màu xanh.", "-", P1)
row("cetanā", "tư", "Ở đây, “tư” không có nghĩa là riêng tư, mà là sự cố ý, ý muốn thúc đẩy việc làm và tạo nên nghiệp.", "-", P1,
    excl=r"tư\s+duy|riêng\s+tư|thứ\s+tư|tư\s+nhân")
row("adhimokkha", "thắng giải", "Ở đây, “thắng giải” không có nghĩa là giành giải thưởng, mà là sự quyết định dứt khoát, tâm tin chắc vào đối tượng.", "-", P2)
row("manasikāra", "tác ý", "Sự hướng tâm đến đối tượng.", "-", P1)
row("mātikā", "mẫu đề", "“Mẫu đề” là bảng đề mục, làm khuôn cho các phần giải thích về sau.", "-",
    P2 + " (running text at ^3-5 «Toàn bộ Bộ Pháp Tụ là mẫu đề của Bộ Nguyên Chất Ngữ»; elsewhere only in headings)", rx=r"mẫu\s+đề")
row("rūpa", "sắc", "Ở đây, “sắc” không có nghĩa là màu sắc hay sắc đẹp, mà là vật chất. Ở nhiều chỗ khác, “sắc” là đối tượng của mắt, tức những gì mắt thấy được.", "-",
    P1 + "; second sense (visible object) from ^3-23 «sắc xứ» on")
row("saṅkhāra", "hành", "Ở đây, “hành” không có nghĩa là hành động hay củ hành, mà là các yếu tố tâm tạo tác, như tư (ý muốn làm).", "-", P1 + " (first use hành uẩn, ^3-9)",
    excl=r"câu\s+hành|thực\s+hành|hành\s+(nan|dị|động|vi|trì|xử|hạ|giả|trình|hương)|tu\s+hành|tiến\s+hành|thi\s+hành|vận\s+hành")
row("viññāṇa", "thức", "Ở đây, “thức” là sự biết đối tượng, như mắt thấy hay tai nghe.", "-", P2 + " (first use thức uẩn, ^3-10)",
    excl=r"ý\s+thức|thức\s+(ăn|dậy|canh)|tỉnh\s+thức|nhận\s+thức|kiến\s+thức|hình\s+thức")
row("phoṭṭhabba", "xúc (xúc xứ)", "Ở đây, “xúc” là đối tượng mà thân cảm nhận được, như cứng, mềm, nóng, lạnh.", "-",
    P2 + " (first use «xúc xứ», ^3-23, as in pi-2)", rx=r"xúc(?=\s+xứ)")
row("dhamma", "pháp", "Ở đây, “pháp” không có nghĩa là luật pháp hay phương pháp, mà là bất cứ hiện tượng nào của thân hay của tâm, vật chất hay phi vật chất. Ở vài chỗ, “pháp” cũng có nghĩa là lời dạy của Đức Phật.", "-",
    P1 + " (first use «Pháp xứ», ^3-25, as in pi-2; «Bộ Pháp Tụ» at ^3-5 is a book name, own row; «phương pháp» excluded)",
    excl=r"pháp\s+tụ|phương\s+pháp|diệu\s+pháp")
row("manoviññāṇa", "ý thức", "“Ý thức” ở đây không mang nghĩa thông thường là sự nhận thức hay ý thức trách nhiệm, mà là thức sinh khởi nơi ý, biết các đối tượng của ý.", "-",
    P2 + " (first use «ý thức giới», ^3-32)", rx=r"ý\s+thức")
row("somanassa", "hỷ thọ (hỷ quyền)", "“Hỷ quyền” là cảm giác vui trong tâm, một loại thọ, cũng gọi là hỷ thọ; khác với “hỷ” là niềm phấn khởi.", "-",
    P2 + " (first use «hỷ quyền», ^3-54, as in pi-2; here before the pīti «hỷ» note, ^3-89)", rx=r"hỷ\s+(quyền|thọ)")
row("domanassa", "ưu (ưu quyền)", "“Ưu” là cảm giác buồn khổ trong tâm, một loại thọ, ngược với hỷ thọ.", "-", P2 + " (first use «ưu quyền», ^3-54)", rx=r"ưu\s+quyền")
row("sukha", "lạc", "Ở đây, “lạc” không có nghĩa là lạc đường, mà là sự dễ chịu, an vui.", "-", P1 + " (first use «Lạc quyền», ^3-54)")
row("upekkhā", "xả", "Ở đây, “xả” không có nghĩa là xả bỏ hay thải ra, mà là cảm giác không dễ chịu cũng không khó chịu, hoặc sự quân bình của tâm.", "-", P1 + " (first use «xả quyền», ^3-54)")
row("sati", "niệm", "Ở đây, “niệm” không có nghĩa là tụng niệm, mà là sự ghi nhớ, giữ điều đang xảy ra trong tâm, không để quên.", "-",
    P1 + " (first standalone use «niệm quyền», ^3-54; «niệm xứ» at ^3-2 has its own note)", excl=r"niệm\s+xứ")
row("samādhi", "định", "Ở đây, “định” không có nghĩa là dự định hay quyết định, mà là sự an định, tâm vững chắc trên một đối tượng.", "-", P1 + " (first use «định quyền», ^3-54)",
    excl=r"nhất\s+định|bất\s+định|quyết\s+định|xác\s+định|chế\s+định|định\s+(danh|nghĩa)|ổn\s+định|cố\s+định")
row("anaññātaññassāmītindriya", "tri vị tri quyền", "Năng lực “ta sẽ biết điều chưa từng biết”: trí tuệ ở sơ đạo.", "-", P1)
row("aññindriya", "tri dĩ tri quyền", "Năng lực hiểu biết của người đã biết chân lý, có ở các chặng giữa của con đường giác ngộ.", "-", P1)
row("aññātāvindriya", "tri cụ tri quyền", "Năng lực hiểu biết của người đã biết trọn vẹn, tức của bậc A-la-hán.", "-", P1)
row("paccaya", "duyên", "Ở đây, “duyên” không có nghĩa là duyên số hay nét duyên dáng, mà là điều kiện giúp cho một pháp sinh khởi. “Hữu duyên” là có điều kiện như thế.", "-",
    P1 + " (first use «do vô minh làm duyên», ^3-62; hữu duyên at ^3-114)", excl=r"duyên\s+(sinh|khởi)")
row("nāma", "danh", "Ở đây, “danh” không có nghĩa là tên gọi hay danh tiếng, mà là phần phi vật chất, đối lại với “sắc” là phần vật chất.", "-", P1 + " (first use «Danh sắc», ^3-64)")
row("saḷāyatana", "lục nhập", "“Lục nhập” là sáu xứ, tức sáu giác quan: mắt, tai, mũi, lưỡi, thân và ý.", "-", P2)
row("rāga / taṇhā", "ái", "Ở đây, “ái” không có nghĩa là tình yêu, mà là lòng khao khát, thèm muốn.", "-", P2 + " (first use «ái do thọ làm duyên», ^3-66)",
    rx=r"(?<![\w-])ái(?![\w-])")
row("parideva", "bi (sầu, bi, khổ, ưu, não)", "Ở đây, “bi” không phải là lòng thương xót, mà là sự than khóc khi gặp điều khổ.", "-",
    P2 + " (first use «Sầu… bi…», ^3-72; karuṇā «bi» is named only in the «bốn vô lượng» note, ^3-2)", rx=r"(?<![\w-])bi(?![\w-])")
row("upāyāsa", "não", "Ở đây, “não” không có nghĩa là bộ não, mà là sự phiền muộn, tuyệt vọng.", "-", P2 + " (first use ^3-72)",
    rx=r"(?<![\w-])não(?![\w-])", excl=r"phiền\s+não")
row("satipaṭṭhāna", "niệm xứ", "Ở đây, “xứ” không phải là giác quan hay đối tượng của nó; “niệm xứ” là chỗ để niệm (sự ghi nhớ, không để quên) được thiết lập: thân, thọ, tâm và các pháp.", "-",
    "from pi-2, text adjusted: «(sự ghi nhớ, không để quên)» added, because in pi-3 niệm xứ (^3-2) comes before the «niệm» note (^3-54)")
row("kusala", "thiện", "Ở đây, “thiện” không chỉ có nghĩa là hiền lành, tốt bụng, mà là lành mạnh về mặt đạo đức, không có lỗi và đem lại quả tốt.", "-",
    P1 + " (first use «Các pháp thiện», ^3-77)", excl=r"bất\s+thiện")
row("akusala", "bất thiện", "Ngược với thiện: có hại về mặt đạo đức, có lỗi và đem lại quả xấu.", "-", P1 + " (in pi-3 it follows the «thiện» note in the same line, ^3-77)")
row("abyākata", "vô ký", "Không thiện cũng không bất thiện.", "अव्याकृत f3", P1)
row("vipāka", "dị thục quả", "“Dị thục quả” là quả của nghiệp đã làm trước đây; “dị thục nhân” là pháp có thể đem lại dị thục quả.", "-", P1 + "; dị thục nhân follows at ^3-82")
row("saṃkiliṭṭha", "phiền toái", "Ở đây, “phiền toái” không có nghĩa là rắc rối, mà là bị phiền não làm cho nhơ bẩn.", "-", P1)
row("kilesa", "phiền não", "Ở đây, “phiền não” không có nghĩa là buồn phiền, mà là những điều làm nhơ bẩn tâm, như tham, sân, si.", "-", P1 + " (first use «cảnh phiền não», ^3-82)")
row("vitakka", "tầm", "Ở đây, “tầm” không có nghĩa là tầm mức hay tìm kiếm, mà là việc đưa tâm đến và đặt tâm lên đối tượng.", "-", P1)
row("vicāra", "tứ", "Ở đây, “tứ” không có nghĩa là số bốn, mà là việc tâm dừng lại trên đối tượng và tiếp tục xem xét nó.", "-",
    P1 + " (first vicāra use «hữu tầm hữu tứ», ^3-88; «tứ uẩn hữu» ^3-69 and «Tứ vô lượng» ^3-75 come before it and mean four, excluded)",
    excl=r"tứ\s+(uẩn|vô\s+lượng)")
row("sahagata", "câu hành", "“Câu hành với” có nghĩa là cùng đi với, cùng có mặt với.", "-", P1)
row("pīti", "hỷ", "Ở đây, “hỷ” là niềm phấn khởi, hân hoan làm cho tâm tươi tỉnh.", "-",
    P1 + " (first pīti use «câu hành với hỷ», ^3-89; «hỷ quyền» ^3-54 is somanassa, own row)", excl=r"hỷ\s+(quyền|thọ)")
row("hetu", "nhân", "Ở đây, “nhân” không chỉ có nghĩa là nguyên nhân nói chung, mà là gốc rễ của tâm: tham, sân, si, hoặc không tham, không sân, không si.", "हेतु f4",
    P1 + " (first use «các pháp có nhân cần đoạn trừ bằng sơ đạo», ^3-93; dị thục nhân excluded)", excl=r"dị\s+thục\s+nhân|cá\s+nhân")
row("sekkha / asekkha", "hữu học", "“Hữu học” là thuộc về đạo và quả của bậc thánh còn đang tu học; “vô học” là thuộc về quả của bậc thánh đã tu học xong, tức A-la-hán.", "शैक्ष f5", P1)
row("mahaggata", "đáo đại", "“Đáo đại” có nghĩa là đã trở nên lớn, tức tâm đã được mở rộng nhờ thiền.", "-", P1)
row("paritta", "hy thiểu", "“Hy thiểu” có nghĩa là nhỏ hẹp, có tầm mức thấp.", "-", P1)
row("paṇīta", "tinh lương", "“Tinh lương” có nghĩa là cao quý, tốt đẹp nhất.", "-", P1)
row("hīna", "ty hạ", "“Ty hạ” có nghĩa là thấp kém.", "-", P1)
row("uppanna", "sinh tồn", "Ở đây, “sinh tồn” không có nghĩa là sống sót, mà là đã sinh khởi và đang có mặt.", "-", P1, excl=r"đồng\s+sinh\s+tồn")
row("sanidassana", "hữu kiến", "Ở đây, “hữu kiến” có nghĩa là thấy được bằng mắt; “vô kiến” là không thấy được bằng mắt.", "-",
    P1 + "; in pi-3 «hữu kiến» is only this sense (no bhavadiṭṭhi)", rx=r"hữu\s+kiến")
row("sappaṭigha", "hữu đối chiếu", "Ở đây, “đối chiếu” không có nghĩa là so sánh, mà là sự va chạm. “Hữu đối chiếu” là có va chạm, như mắt với màu sắc hay tai với âm thanh; “vô đối chiếu” là không có va chạm như thế.", "-", P1)
row("lokiya", "hiệp thế", "“Hiệp thế” là thuộc về thế gian, tức vòng sinh tử.", "-", P1)
row("lokuttara", "siêu thế", "“Siêu thế” là vượt khỏi thế gian: Niết-bàn, cùng với các đạo và quả của bậc thánh.", "-", P1)
row("āsava", "lậu", "Ở đây, “lậu” không có nghĩa là buôn lậu, mà là những ô nhiễm rỉ ra trong tâm, làm tâm nhơ bẩn.", "-", P1 + " (first use «Các pháp là lậu», ^3-125)")
row("saṃyojana", "kiết sử", "Những sợi dây trói buộc chúng sinh vào vòng sinh tử.", "-", P1)
row("gantha", "phược", "Sự trói buộc, như những nút thắt buộc chặt chúng sinh.", "ग्रन्थ f6", P1)
row("ogha", "bộc lưu", "Dòng nước lũ, cuốn chúng sinh trôi đi trong vòng sinh tử.", "-", P1)
row("yoga", "ách", "Ở đây, “ách” không có nghĩa là tai ách, mà là cái ách buộc lên cổ trâu bò: những gì buộc chặt chúng sinh vào vòng sinh tử.", "योग f7", P1)
row("nīvaraṇa", "cái", "Ở đây, “cái” không phải là từ chỉ đồ vật, mà có nghĩa là sự che lấp: những chướng ngại che lấp tâm, ngăn cản các điều tốt và sự an định của tâm.", "-", P1)
row("parāmāsa", "khinh thị", "Ở đây, “khinh thị” không có nghĩa là coi thường người khác, mà là sự bám giữ một quan điểm sai lầm, cho đó là đúng.", "परामर्श f8", P1)
row("cetasika", "tâm sở", "Những yếu tố sinh khởi cùng với tâm và đi cùng với tâm, như thọ.", "-", P1)
row("cittasamuṭṭhāna", "sở sinh (có tâm làm sở sinh)", "“Có tâm làm sở sinh” là do tâm làm cho sinh ra.", "-", P1, rx=r"sở\s+sinh")
row("cittasahabhū", "đồng sinh tồn (với tâm)", "Ở đây, “đồng sinh tồn với tâm” không có nghĩa là cùng sống sót với tâm, mà là cùng sinh khởi và cùng có mặt với tâm.", "-",
    P2 + " (first use «không đồng sinh tồn với tâm», ^3-143)", rx=r"đồng\s+sinh\s+tồn")
row("cittānuparivatti", "tùng tâm thông lưu", "Đi theo tâm: cùng sinh khởi và cùng diệt với tâm.", "-", P1)
row("upādā rūpa", "y sinh", "Ở đây, “y sinh” không liên quan đến ngành y, mà có nghĩa là nương vào bốn yếu tố vật chất căn bản (đất, nước, lửa, gió) mà có.", "-", P1)
row("kāmāvacara", "dục giới", "Thuộc về cõi dục, tức thế giới của các thú vui giác quan.", "-", P1)
row("rūpāvacara", "sắc giới", "Thuộc về cõi vật chất vi tế.", "-",
    P1 + " (first rūpāvacara use «Các pháp sắc giới», ^3-169; the earlier «sắc giới» from ^3-32 is rūpadhātu, the visible-form element, covered by the «sắc» and «giới» notes)",
    start="3-167")
row("arūpāvacara", "vô sắc giới", "Thuộc về cõi phi vật chất.", "-", P1, start="3-167")
row("saraṇa / araṇa", "hữu tranh", "“Hữu tranh” là có sự xung đột, tức có phiền não gây xung đột; “vô tranh” là không có như thế.", "-", P1)
row("niddesa", "xiển minh", "Phần giải thích chi tiết.", "-",
    P1 + "; first use is the closing line «Xiển minh đề mục về yếu hiệp và bất yếu hiệp, phần thứ nhất.» (^3-170, an ordinary text line, not the heading: it adds «phần thứ nhất»); also in verse at ^3-352")
row("tika / duka", "nhị đề (tam đề)", "“Nhị đề” là các đề mục nhóm hai, “tam đề” là các đề mục nhóm ba, dùng để phân loại các pháp.", "-",
    P2 + " (first running-text use is the summary verse «Hai nhị đề đỉnh, có tám nhị đề đại.», ^3-190; «Tam đề» / «Nhị đề» before that are headings)", rx=r"nhị\s+đề|tam\s+đề")
row("jarāmaraṇa", "lão tử", "“Lão tử” là già và chết.", "-",
    P2 + " (the compound first in the summary verse ^3-318; «Sinh… lão… tử» apart at ^3-71)")

# ======== (a') carried with the text adjusted to the pi-3 first use ========
row("indriya", "quyền", "Ở đây, “quyền” không có nghĩa là quyền lợi hay quyền hành, mà là năng lực làm chủ trong phạm vi của nó, như các giác quan mắt, tai. Trong hai mươi hai quyền có “nữ quyền”: đây không phải là quyền của phụ nữ, mà là năng lực làm nên tính nữ.", "-",
    "from pi-2, text adjusted: first use is «hai mươi hai quyền» (^3-2), not «Nữ quyền»; the nữ quyền sentence now points ahead to ^3-51", rx=r"(?<![\w-])quyền(?![\w-])")
row("ariyasacca / sacca", "đế (bốn đế)", "“Đế” là sự thật: “bốn đế” là bốn sự thật của bậc thánh, tức khổ đế, tập đế, diệt đế và đạo đế.", "-",
    "from pi-2, text adjusted: pi-3 never has «thánh đế»; first use «bốn đế» (^3-2), so the note names the four", rx=r"(?<=bốn )đế(?![\w-])")
row("jhāna", "thiền", "Ở đây, “thiền” không chỉ là việc ngồi thiền nói chung, mà là trạng thái tâm lắng sâu, an trú vững vàng trên một đối tượng.", "-",
    "from pi-2, text adjusted: first use «bốn thiền» (^3-2); the «thành tựu thiền» clause dropped (not in pi-3)", rx=r"(?<![\w-])thiền(?![\w-])")
row("ariya aṭṭhaṅgika magga", "bát chi thánh đạo", "“Chi” là yếu tố: “bát chi thánh đạo” là con đường của bậc thánh gồm tám yếu tố.", "-",
    "from pi-2, text adjusted: «kể ra ngay sau đó» and the «đạo chi» clause dropped (pi-3 does not list the eight factors, and has no «đạo chi»)", rx=r"bát\s+chi\s+thánh\s+đạo")
row("asaṅkhata / saṅkhata", "vô vi (hữu vi)", "“Vô vi” là không do duyên nào tạo thành, tức Niết-bàn; “hữu vi” là do các duyên tạo thành.", "-",
    "from pi-1, text adjusted: the two halves swapped; pi-3 has «ngoại trừ điều vô vi» from ^3-25 (93 uses), «hữu vi» only once (^3-114)", rx=r"vô\s+vi")
row("samudaya", "tập (tập đế)", "Ở đây, “tập” không có nghĩa là luyện tập hay tập hợp, mà là nguồn gốc sinh khởi: “tập đế” là sự thật về nguồn gốc của khổ.", "-",
    "from pi-2, text adjusted: pi-3 has «tập đế» (^3-41), not «khổ tập»", rx=r"tập(?=\s+đế)")
row("magga", "đạo (đạo đế)", "Ở đây, “đạo” không có nghĩa là tôn giáo, mà là con đường giác ngộ của bậc thánh: “đạo đế” là sự thật về con đường dẫn đến sự chấm dứt của khổ.", "-",
    "from pi-1, text adjusted: first standalone magga use is «đạo đế» (^3-41; «bát chi thánh đạo» at ^3-2 has its own note); the four-stage half moved to the «sơ đạo» row (^3-93)",
    rx=r"(?<![\w-])đạo(?=\s+đế)")
row("nirodha", "diệt (diệt đế)", "Ở đây, “diệt” không có nghĩa là tiêu diệt, mà là sự chấm dứt: “diệt đế” là sự thật về sự chấm dứt của khổ.", "-",
    "from pi-2, text adjusted: pi-3 has «Diệt đế» (^3-42), not «khổ diệt»", rx=r"diệt(?=\s+đế)")
row("upādāna", "thủ", "Ở đây, “thủ” không có nghĩa là giữ gìn hay phòng thủ, mà là sự bám chặt.", "-",
    "from pi-1, text adjusted: pi-1's thủ / do thủ note split; first «thủ» is upādāna in the dependent-origination series («thủ do ái làm duyên», ^3-66), «do thủ» only at ^3-84",
    rx=r"(?<![\w-])thủ(?![\w-])", excl=r"do\s+thủ|cảnh\s+thủ|phòng\s+thủ")
row("bhava", "hữu (nghiệp hữu, sinh hữu)", "Ở đây, “hữu” là sự hiện hữu, tức sự có mặt hay tái sinh trong một cõi. “Nghiệp hữu” là nghiệp đưa đến sự hiện hữu; “sinh hữu” là sự tái sinh do nghiệp ấy.", "-",
    "from pi-2, text adjusted: first bhava use is «nghiệp hữu» (^3-66, the durchen [^d1] sits on the same word), «sinh hữu» at ^3-67; the hữu ái sentence dropped (not in pi-3)",
    rx=r"(?<=nghiệp )hữu(?![\w-])")
row("upādiṇṇa", "do thủ", "“Do thủ” là do nghiệp sinh ra, tức là quả của nghiệp đã làm với sự bám chặt.", "-",
    "from pi-1, text adjusted: second half of pi-1's thủ / do thủ note, at the first «do thủ» (^3-84); «ấy» dropped", rx=r"do\s+thủ")
row("ārammaṇa", "cảnh", "Ở đây, “cảnh” không có nghĩa là phong cảnh, mà là đối tượng mà tâm nhận biết, như một màu sắc hay một âm thanh. “Cảnh phiền não” là pháp có thể làm đối tượng cho phiền não; “cảnh thủ”, “cảnh lậu”, “cảnh khinh thị” và các cụm tương tự cũng hiểu theo cách ấy.", "-",
    "from pi-2, text adjusted: first use is «cảnh phiền não» (^3-82), not «cảnh lậu»; the examples follow the pi-3 order")
row("magga (stages)", "sơ đạo (ba đạo cao)", "Con đường giác ngộ của bậc thánh gồm bốn chặng: “sơ đạo” là chặng đầu tiên; “ba đạo cao” là ba chặng sau.", "-",
    "from pi-1, text adjusted: second half of the magga note, at the first «sơ đạo» (^3-93)", rx=r"sơ\s+đạo")

# ======== (b) added for pi-3 ========
A = "added: "
U = "unsure: added; "
row("saṅgaha / asaṅgaha (saṅgahita / asaṅgahita)", "yếu hiệp (bất yếu hiệp)", "“Yếu hiệp” có nghĩa là được tính vào: một pháp “được yếu hiệp với” một uẩn, một xứ hay một giới là pháp ấy được tính vào uẩn, xứ hay giới đó; “bất yếu hiệp” là không được tính vào.", "संग्रह f1",
    A + "the book's main method word, 2,240 uses, opaque (yếu = weak / important, hiệp = join); first use ^3-1; gloss after the Hindi note (inclusion in the count, aṭṭhakathā ^3-8)",
    rx=r"yếu\s+hiệp")
row("sabhāga / visabhāga", "đồng (bất đồng)", "“Đồng” là cùng loại, có cùng đặc tính; “bất đồng” là khác loại. Ở đây “bất đồng” không có nghĩa là không cùng ý kiến.", "-",
    A + "the matrix of marks «Đồng, bất đồng.» (^3-4, the only use) is cryptic, and everyday «bất đồng» = disagree", rx=r"Đồng(?=,\s+bất\s+đồng)")
row("Dhammasaṅgaṇī", "Bộ Pháp Tụ", "Tên bộ sách thứ nhất của Tạng Vi Diệu Pháp.", "-",
    U + "a book name, not a term; one running-text use (^3-5), where the whole matrix of that book is said to be this book's matrix")
row("Dhātukathā", "Bộ Nguyên Chất Ngữ", "Tên của bộ sách này, nghĩa là “lời bàn về các giới” (các yếu tố căn bản); “nguyên chất” ở đây không có nghĩa là tinh khiết, không pha trộn.", "-",
    U + "the book's own title; everyday «nguyên chất» = pure, unmixed; running text only at ^3-5 and the last line (^3-518); Hindi glosses the title in a bracket (D31), no note")
row("pañcavokāra / catuvokāra / ekavokāra bhava", "ngũ uẩn hữu (tứ uẩn hữu, nhất uẩn hữu)", "“Ngũ uẩn hữu”, “tứ uẩn hữu” và “nhất uẩn hữu” là sự hiện hữu có năm uẩn, có bốn uẩn, hay chỉ có một uẩn.", "-",
    U + "three opaque names (^3-67, ^3-69, ^3-70), one note at the first; «tứ» here is four, before the vicāra «tứ» note (^3-88)", rx=r"ngũ\s+uẩn\s+hữu")
row("appamāṇa", "vô lượng (các pháp vô lượng)", "Ở đây, “các pháp vô lượng” không phải là bốn vô lượng nói ở trên, mà là các pháp không có giới hạn, cao hơn các pháp hy thiểu và đáo đại.", "-",
    U + "pi-1 and pi-2 left the matrix sense without a note, but there it came before the four-states note; in pi-3 «bốn vô lượng» (^3-2, ^3-75) comes first, so «Các pháp vô lượng» (^3-96) would be read as those states",
    rx=r"vô\s+lượng", start="3-96")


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
