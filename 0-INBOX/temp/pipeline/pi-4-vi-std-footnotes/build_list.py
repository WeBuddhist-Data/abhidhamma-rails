"""Build footnotes-vi.tsv: the draft standard-term footnote list for Vietnamese pi-4 (Puggalapaññatti, «Bộ Nhân Chế Định»).

Same method as pi-1 to pi-3 (../pi-3-vi-std-footnotes/build_list.py): for each row, the first use in running
text of the track copy (reading order; no headings, no durchen or footnote definitions, the existing
[^fN] / [^dN] markers stripped; closing title lines that repeat a heading are skipped unless the row
allows them), with its block id and an excerpt. Nothing is placed in any translation file.

Rows: (a) the approved pi-1 / pi-2 / pi-3 rows whose term occurs in the pi-4 running text, with the placed wording
(the latest book's where several have it) unless the pi-4 first use is in another sense or form; (b) new rows for
pi-4 (its person types, and other words that mislead or are opaque as rendered).
Hindi counterpart: the pi-4 Hindi plain note (fn-out/hi footnotes-map, first note of that term).
usage: python -I -X utf8 -B build_list.py
"""
import csv
import re
import sys

HERE = "D:/Work/OpenPecha/abhidhamma-rails/0-INBOX/temp/pipeline/pi-4-vi-std-footnotes/"
sys.path.insert(0, HERE)
from vi_text import running_lines, headings, nfc

# each row: pali, term_vi, footnote, hindi counterpart (pi-4 Hindi plain note, label), why,
#           regex, exclude-context regex, start block, allow title line
R = []


def row(pali, term, fn, hi="-", why="", rx=None, excl=None, start=None, title=False):
    R.append(dict(pali=pali, term=term, fn=fn, hi=hi, why=why,
                  rx=rx or re.escape(term).replace(r"\ ", r"\s+"), excl=excl, start=start, title=title))


P1 = "from pi-1"
P2 = "from pi-2"
P3 = "from pi-3"

# ======== (a) carried unchanged (same Pāli concept, same sense at the pi-4 first use) ========
# the matrix of the six designations (^4-M-1 … ^4-M-6)
row("paññatti", "chế định", "Sự đặt ra tên gọi, cách gọi để chỉ một điều gì.", "प्रज्ञप्ति f1",
    P2 + " (first use «Có sáu chế định», ^4-M-1; the book title «Bộ Nhân Chế Định» is a heading)")
row("khandha", "uẩn", "“Uẩn” có nghĩa là nhóm, khối. Có năm uẩn: sắc, thọ, tưởng, hành và thức.", "-", P3 + " (first use «uẩn chế định», ^4-M-1)")
row("āyatana", "xứ", "Ở đây, “xứ” không có nghĩa là xứ sở, mà là nơi kinh nghiệm sinh khởi, tức một giác quan hay đối tượng của nó, như mắt hay màu sắc.", "-",
    P3 + " (first use «xứ chế định», ^4-M-1; «đọa xứ» and «xứ Ca-thi» come later)", excl=r"đọa\s+xứ|xứ\s+Ca")
row("dhātu", "giới", "Ở đây, “giới” không có nghĩa là giới luật hay ranh giới, mà là yếu tố căn bản, mang tính chất riêng của nó.", "-",
    P3 + " (first use «giới chế định», ^4-M-1; giới as sīla from ^4-M-8 on is covered by the «giới lụy» note)",
    excl=r"(dục|sắc)\s+giới|giới\s+(cấm|lụy|bổn)")
row("ariyasacca / sacca", "đế (bốn đế)", "“Đế” là sự thật: “bốn đế” là bốn sự thật của bậc thánh, tức khổ đế, tập đế, diệt đế và đạo đế.", "-",
    P3 + " (first use «đế chế định», ^4-M-1; «bốn đế – khổ đế, tập đế, diệt đế, đạo đế» at ^4-M-5)", rx=r"(?<![\w-])đế(?![\w-])")
row("indriya", "quyền", "Ở đây, “quyền” không có nghĩa là quyền lợi hay quyền hành, mà là năng lực làm chủ trong phạm vi của nó, như các giác quan mắt, tai. Trong hai mươi hai quyền có “nữ quyền”: đây không phải là quyền của phụ nữ, mà là năng lực làm nên tính nữ.", "-",
    P3 + " (first use «quyền chế định», ^4-M-1; «hai mươi hai quyền … nữ quyền» at ^4-M-6, as the note says)", rx=r"(?<![\w-])quyền(?![\w-])")
row("rūpa", "sắc", "Ở đây, “sắc” không có nghĩa là màu sắc hay sắc đẹp, mà là vật chất. Ở nhiều chỗ khác, “sắc” là đối tượng của mắt, tức những gì mắt thấy được.", "-",
    P3 + " (first use «sắc uẩn», ^4-M-2; second sense from «sắc xứ», ^4-M-3)")
row("vedanā", "thọ", "Ở đây, “thọ” không có nghĩa là sống lâu, mà là cảm giác đi kèm mỗi kinh nghiệm: dễ chịu, khó chịu, hay không dễ chịu cũng không khó chịu.", "-", P3 + " (first use «thọ uẩn», ^4-M-2)")
row("saññā", "tưởng", "Ở đây, “tưởng” không có nghĩa là tưởng tượng hay tưởng rằng, mà là sự nhận biết, ghi nhận đối tượng, như nhận ra một màu là màu xanh.", "-", P3 + " (first use «tưởng uẩn», ^4-M-2)")
row("saṅkhāra", "hành", "Ở đây, “hành” không có nghĩa là hành động hay củ hành, mà là các yếu tố tâm tạo tác, như tư (ý muốn làm).", "-", P3 + " (first use «hành uẩn», ^4-M-2)",
    excl=r"câu\s+hành|thực\s+hành|hành\s+(nan|dị|động|vi|trì|xử|hạ|giả|trình|hương)|tu\s+hành|tiến\s+hành|thi\s+hành|vận\s+hành")
row("viññāṇa", "thức", "Ở đây, “thức” là sự biết đối tượng, như mắt thấy hay tai nghe.", "-", P3 + " (first use «thức uẩn», ^4-M-2; «kiến thức» excluded, own row)",
    excl=r"ý\s+thức|thức\s+(ăn|dậy|canh|uống)|tỉnh\s+thức|nhận\s+thức|kiến\s+thức|hình\s+thức")
row("phoṭṭhabba", "xúc (xúc xứ)", "Ở đây, “xúc” là đối tượng mà thân cảm nhận được, như cứng, mềm, nóng, lạnh.", "-",
    P3 + " (first use «xúc xứ», ^4-M-3, as in pi-2 and pi-3)", rx=r"xúc(?=\s+xứ)")
row("dhamma", "pháp", "Ở đây, “pháp” không có nghĩa là luật pháp hay phương pháp, mà là bất cứ hiện tượng nào của thân hay của tâm, vật chất hay phi vật chất. Ở vài chỗ, “pháp” cũng có nghĩa là lời dạy của Đức Phật.", "-",
    P3 + " (first use «pháp xứ», ^4-M-3; «Giáo Pháp» from ^4-M-8 on is the second sense the note names)",
    excl=r"pháp\s+tụ|phương\s+pháp|diệu\s+pháp")
row("manoviññāṇa", "ý thức", "“Ý thức” ở đây không mang nghĩa thông thường là sự nhận thức hay ý thức trách nhiệm, mà là thức sinh khởi nơi ý, biết các đối tượng của ý.", "-",
    P3 + " (first use «ý thức giới», ^4-M-4)", rx=r"ý\s+thức")
row("samudaya", "tập (tập đế)", "Ở đây, “tập” không có nghĩa là luyện tập hay tập hợp, mà là nguồn gốc sinh khởi: “tập đế” là sự thật về nguồn gốc của khổ.", "-",
    P3 + " (first use «tập đế», ^4-M-5; «khổ tập» at ^4-27 is the same sense, no second note)", rx=r"tập(?=\s+đế)")
row("nirodha", "diệt (diệt đế)", "Ở đây, “diệt” không có nghĩa là tiêu diệt, mà là sự chấm dứt: “diệt đế” là sự thật về sự chấm dứt của khổ.", "-",
    P3 + " (first use «diệt đế», ^4-M-5; «khổ diệt» at ^4-27 is the same sense)", rx=r"diệt(?=\s+đế)")
row("magga", "đạo (đạo đế)", "Ở đây, “đạo” không có nghĩa là tôn giáo, mà là con đường giác ngộ của bậc thánh: “đạo đế” là sự thật về con đường dẫn đến sự chấm dứt của khổ.", "-",
    P3 + " (first use «đạo đế», ^4-M-5)", rx=r"(?<![\w-])đạo(?=\s+đế)")
row("sukha", "lạc", "Ở đây, “lạc” không có nghĩa là lạc đường, mà là sự dễ chịu, an vui.", "-", P3 + " (first use «lạc quyền», ^4-M-6)")
row("somanassa", "hỷ thọ (hỷ quyền)", "“Hỷ quyền” là cảm giác vui trong tâm, một loại thọ, cũng gọi là hỷ thọ; khác với “hỷ” là niềm phấn khởi.", "-",
    P3 + " (first use «hỷ quyền», ^4-M-6; the pīti «hỷ» note follows at ^4-183)", rx=r"hỷ\s+(quyền|thọ)")
row("domanassa", "ưu (ưu quyền)", "“Ưu” là cảm giác buồn khổ trong tâm, một loại thọ, ngược với hỷ thọ.", "-", P3 + " (first use «ưu quyền», ^4-M-6)", rx=r"ưu\s+quyền")
row("upekkhā", "xả", "Ở đây, “xả” không có nghĩa là xả bỏ hay thải ra, mà là cảm giác không dễ chịu cũng không khó chịu, hoặc sự quân bình của tâm.", "-", P3 + " (first use «xả quyền», ^4-M-6)")
row("sati", "niệm", "Ở đây, “niệm” không có nghĩa là tụng niệm, mà là sự ghi nhớ, giữ điều đang xảy ra trong tâm, không để quên.", "-",
    P3 + " (first use «niệm quyền», ^4-M-6)", excl=r"niệm\s+xứ")
row("samādhi", "định", "Ở đây, “định” không có nghĩa là dự định hay quyết định, mà là sự an định, tâm vững chắc trên một đối tượng.", "-", P3 + " (first use «định quyền», ^4-M-6)",
    excl=r"nhất\s+định|bất\s+định|quyết\s+định|chế\s+định|định\s+(danh|nghĩa|kỳ)|ổn\s+định|cố\s+định")
row("anaññātaññassāmītindriya", "tri vị tri quyền", "Năng lực “ta sẽ biết điều chưa từng biết”: trí tuệ ở sơ đạo.", "-", P3 + " (^4-M-6)")
row("aññindriya", "tri dĩ tri quyền", "Năng lực hiểu biết của người đã biết chân lý, có ở các chặng giữa của con đường giác ngộ.", "-", P3 + " (^4-M-6)")
row("aññātāvindriya", "tri cụ tri quyền", "Năng lực hiểu biết của người đã biết trọn vẹn, tức của bậc A-la-hán.", "-", P3 + " (^4-M-6)")
# the persons of the matrix (^4-M-7 …) and later
row("puthujjana", "phàm phu", "Người thường, chưa đạt đến bậc thánh.", "-", P2 + " (first use «(9) Phàm phu», ^4-M-7)")
row("sotāpatti / sakadāgāmī / anāgāmī", "dự lưu (nhất lai, bất lai)", "Tên của các bậc thánh: “dự lưu” là đã vào dòng thánh, “nhất lai” là còn trở lại cõi này một lần, “bất lai” là không còn trở lại cõi này.", "-",
    P2 + " (first of the three is «(40) Bậc nhất lai», ^4-M-7; «Bậc dự lưu» at (47))", rx=r"(?<![\w-])(?:nhất\s+lai|dự\s+lưu|bất\s+lai)(?![\w-])")
row("saṃyojana", "kiết sử", "Những sợi dây trói buộc chúng sinh vào vòng sinh tử.", "-", P3 + " (first use «kiết sử nội phần», ^4-M-8)")
row("makkha", "vong ân", "Ở đây, “vong ân” không chỉ là quên ơn, mà là sự gièm pha, thái độ khắc nghiệt đối với người khác.", "-", P2 + " (^4-M-8; ^4-47 defines it as gièm pha)")
row("paḷāsa", "ỷ bằng", "Sự ganh đua, đòi ngang hàng với người khác.", "-", P2 + " (^4-M-8)")
row("macchariya", "lận sắt", "Sự keo kiệt, không muốn chia sẻ những gì của mình với người khác.", "मात्सर्य f4", P2 + " (^4-M-8)")
row("hiri (ahirika)", "tàm (vô tàm)", "“Tàm” là sự hổ thẹn trong lòng khi nghĩ đến việc làm xấu; “vô tàm” là không có sự hổ thẹn ấy.", "-", P2 + " (^4-M-8)", rx=r"vô\s+tàm")
row("anottappa (ottappa)", "quý (vô quý)", "Ở đây, “quý” không có nghĩa là quý giá, mà là sự ghê sợ hậu quả của việc làm xấu, khiến ta tránh xa điều xấu; “vô quý” là không có sự ghê sợ ấy.", "-",
    P2 + " (^4-M-8)", rx=r"vô\s+quý")
row("dovacassatā", "nan giáo", "“Nan giáo” là khó dạy, khó bảo, không chịu nghe lời khuyên.", "-", P2 + " (^4-M-8)")
row("bhojane mattaññutā", "tri độ thực", "Biết vừa đủ trong việc ăn uống.", "-", P2 + " (^4-M-8)")
row("indriyesu guttadvāratā", "thu thúc môn quyền", "“Thu thúc môn quyền” là canh giữ các cửa giác quan: khi thấy, nghe, ngửi, nếm, chạm hay nghĩ, không để tâm chạy theo đối tượng mà sinh tham ác hay ưu.", "-",
    "added (user, 2026-12-07): pi-2 left it without a note, defined on the spot; here first used at ^4-M-8 and defined only at ^4-57")
row("sampajañña", "tỉnh giác", "Sự hiểu biết rõ ràng, tức trí tuệ.", "-", P2 + " (^4-M-8)")
row("sīlavipatti / diṭṭhivipatti", "giới lụy", "“Giới lụy” là sự hư hỏng về giới, tức về nếp sống đạo đức; “kiến lụy” là sự hư hỏng về quan điểm.", "-", P2 + " (^4-M-8; also covers giới as sīla, used from here on)")
row("rāga / taṇhā", "ái", "Ở đây, “ái” không có nghĩa là tình yêu, mà là lòng khao khát, thèm muốn.", "-", P3 + " (first use «chưa lìa ái đối với các dục lạc», ^4-M-9)",
    rx=r"(?<![\w-])ái(?![\w-])")
row("dosa (adosa)", "sân (vô sân)", "Ở đây, “sân” không có nghĩa là cái sân, mà là sự giận dữ, ghét bỏ; “vô sân” là không có sự giận ghét ấy.", "-",
    P2 + " (first use «người có sân», ^4-M-10)", rx=r"(?<![\w-])sân(?![\w-])", excl=r"sân\s+độc")
row("moha (amoha)", "si (vô si)", "Ở đây, “si” không có nghĩa là si mê một người, mà là sự mê mờ, không thấy rõ sự thật; “vô si” là không có sự mê mờ ấy.", "-",
    P2 + " (^4-M-10; «vô si» at ^4-80)", rx=r"(?<![\w-])si(?![\w-])")
row("māna", "mạn", "Sự tự cao, so sánh mình với người khác.", "-", P2 + " (^4-M-10)", excl=r"tản\s+mạn")
row("samatha", "chỉ", "Ở đây, “chỉ” không có nghĩa là “chỉ có” hay sợi chỉ, mà là sự lắng dịu, yên tĩnh và vững chắc của tâm.", "-",
    P2 + " (first use «tâm chỉ», ^4-M-10; «chỉ» = 'only' is frequent in pi-4, so the regex takes «tâm chỉ» only)", rx=r"(?<=tâm )chỉ(?![\w-])")
row("vipassanā", "quán", "Ở đây, “quán” không có nghĩa là quán xá, mà là sự thấy rõ các pháp đúng như bản chất thật của chúng.", "-",
    P2 + " (first use «quán các pháp nhờ tăng thượng tuệ», ^4-M-10)", excl=r"thường\s+quán|quán\s+(rượu|xét|sát)")
row("adhisīla / adhicitta / adhipaññā", "tăng thượng (giới, tâm, tuệ)", "“Tăng thượng” có nghĩa là cao hơn, vượt trội.", "-",
    P2 + " (first use «tăng thượng tuệ», ^4-M-10)", rx=r"tăng\s+thượng", excl=r"tăng\s+thượng\s+mạn")
row("akusala", "bất thiện", "Ngược với thiện: có hại về mặt đạo đức, có lỗi và đem lại quả xấu.", "-",
    P3 + " (first use «các pháp xấu ác bất thiện», ^4-M-11; it comes before the «thiện» note, ^4-12, and reads alone)")
row("samaṅgī", "tề toàn", "Có đầy đủ, đang có.", "-", P2 + " (first use «tề toàn đạo», ^4-M-14)")
row("mātikā", "mẫu đề", "“Mẫu đề” là bảng đề mục, làm khuôn cho các phần giải thích về sau.", "-",
    P3 + " (running text only in the closing line «Mẫu đề của Bộ Nhân Chế Định đã hoàn tất.», ^4-M-16, an ordinary text line; elsewhere a heading)", rx=r"mẫu\s+đề")
row("jhāna", "thiền (nhập thiền)", "Ở đây, “thiền” không chỉ là việc ngồi thiền nói chung, mà là trạng thái tâm lắng sâu, an trú vững vàng trên một đối tượng; “nhập thiền” là đi vào trạng thái ấy.", "-",
    P1 + " (pi-1's wording, since the pi-4 first use is «nhập thiền», ^4-3, as in pi-1; pi-2 explains «thành tựu thiền», pi-3 dropped the clause)",
    rx=r"(?<![\w-])thiền(?![\w-])")
row("sahagata", "câu hành", "“Câu hành với” có nghĩa là cùng đi với, cùng có mặt với.", "-", P3 + " (first use «nhập thiền câu hành với sắc», ^4-3)")
row("pamāda", "phóng dật", "Ở đây, “phóng dật” là sự buông lung, lơ là, không giữ tâm cẩn trọng.", "-", P2 + " (^4-3)")
row("kilesa", "phiền não", "Ở đây, “phiền não” không có nghĩa là buồn phiền, mà là những điều làm nhơ bẩn tâm, như tham, sân, si.", "-", P3 + " (first use «phiền não chướng», ^4-12)")
row("kusala", "thiện", "Ở đây, “thiện” không chỉ có nghĩa là hiền lành, tốt bụng, mà là lành mạnh về mặt đạo đức, không có lỗi và đem lại quả tốt.", "-",
    P3 + " (first kusala use «các pháp thiện», ^4-12; «thiện hữu» ^4-M-8 is a good friend, «thiện hạnh» and «thiện thú» come later, all excluded)",
    excl=r"bất\s+thiện|thiện\s+(hữu|hạnh|thú|kiến|hiện)")
row("ānantarikakamma", "nghiệp vô gián", "“Vô gián” là không có khoảng cách: “nghiệp vô gián” là nghiệp nặng đến mức chắc chắn cho quả ngay sau khi chết.", "-", P2 + " (^4-14)")
row("dukkhanirodhagāminī paṭipadā", "tiến hành (khổ diệt tiến hành)", "Ở đây, “tiến hành” không có nghĩa là thực hiện một việc, mà là con đường thực hành dẫn đến: “khổ diệt tiến hành” là con đường thực hành dẫn đến sự chấm dứt của khổ.", "प्रतिपदा f8",
    P2 + " (first use «Đây là khổ diệt tiến hành», ^4-27; «người tiến hành» at ^4-M-7 is another sense, own row)", rx=r"(?<=diệt )tiến\s+hành")
row("opapātika", "hóa sinh", "Chúng sinh tự nhiên sinh ra, không qua cha mẹ.", "-", P2 + " (first use «mà được hóa sinh», ^4-35, said of the non-returner)")
row("byāpāda", "sân độc (vô sân độc)", "“Sân độc” là ý muốn điều xấu cho người khác; “vô sân độc” là không có ý muốn ấy.", "-", P2 + " (^4-42; «vô sân độc» at ^4-139)", rx=r"sân\s+độc")
row("rūpāvacara", "sắc giới", "Thuộc về cõi vật chất vi tế.", "-",
    P3 + " (first rūpa-sphere use «ái sắc giới», ^4-44; the «sắc giới» of the eighteen elements at ^4-M-4 is rūpadhātu, covered by the «sắc» and «giới» notes)",
    start="4-1", excl=r"vô\s+sắc\s+giới")
row("arūpāvacara", "vô sắc giới", "Thuộc về cõi phi vật chất.", "-", P3 + " (^4-44)", start="4-1")
row("uddhacca", "trạo cử", "Sự xao động, bất an của tâm.", "औद्धत्य f10", P2 + " (^4-44)")
row("abhijjhā", "tham ác (vô tham ác)", "“Tham ác” là sự tham muốn chiếm lấy của người khác; “vô tham ác” là không có sự tham muốn ấy.", "-", P2 + " (^4-57)", rx=r"tham\s+ác")
row("ogha", "bộc lưu", "Dòng nước lũ, cuốn chúng sinh trôi đi trong vòng sinh tử.", "-", P3 + " (^4-60, «vô minh bộc lưu»)")
row("yoga", "ách", "Ở đây, “ách” không có nghĩa là tai ách, mà là cái ách buộc lên cổ trâu bò: những gì buộc chặt chúng sinh vào vòng sinh tử.", "-", P3 + " (^4-60, «vô minh ách»)")
row("anusaya", "tùy miên", "Khuynh hướng xấu tiềm ẩn trong tâm, chờ dịp để sinh khởi.", "-", P2 + " (^4-60)")
row("pariyuṭṭhāna", "triền", "Sự vây phủ của phiền não khi nó đã khởi lên trong tâm.", "-", P2 + " (^4-60)")
row("parāmāsa", "khinh thị", "Ở đây, “khinh thị” không có nghĩa là coi thường người khác, mà là sự bám giữ một quan điểm sai lầm, cho đó là đúng.", "परामर्श f12", P3 + " (^4-62)")
row("dhammavicaya", "trạch pháp", "Sự xem xét, phân biệt các pháp; một tên gọi khác của tuệ.", "-", P2 + " (^4-80)")
row("musāvāda / pisuṇā / pharusā vācā / samphappalāpa", "vọng ngữ (lưỡng thiệt, ác khẩu, ỷ ngữ)", "“Vọng ngữ” là nói dối; “lưỡng thiệt” là nói lời chia rẽ; “ác khẩu” là nói lời thô ác; “ỷ ngữ” là nói chuyện vô ích.", "-",
    P2 + " (first use «sau khi đoạn trừ vọng ngữ», ^4-99; the other three from ^4-137)", rx=r"vọng\s+ngữ")
row("hīna", "ty hạ", "“Ty hạ” có nghĩa là thấp kém.", "-", P3 + " (^4-104)")
row("paṇīta", "tinh lương", "“Tinh lương” có nghĩa là cao quý, tốt đẹp nhất.", "-", P3 + " (^4-104)")
row("navaṅga satthusāsana", "khế kinh (trùng tụng, ký thuyết …)", "Chín loại lời dạy trong kinh điển, phân theo hình thức: bài kinh, văn xuôi xen kệ, lời giải đáp, kệ, lời cảm hứng, lời dạy “như vầy đã được nói”, chuyện tiền thân, chuyện chưa từng có, và lời giảng theo lối hỏi đáp.", "-",
    P2 + " (^4-158)", rx=r"khế\s+kinh")
row("sugati / duggati", "thiện thú (ác thú)", "Ở đây, “thú” không có nghĩa là con thú, mà là nơi tái sinh: “thiện thú” là nơi tái sinh tốt, “ác thú” là nơi tái sinh xấu.", "-",
    P2 + " (first use «khổ cảnh, ác thú», ^4-168; «thiện thú» in the next person)", rx=r"(thiện|ác)\s+thú")
row("thīna", "hôn trầm", "Sự uể oải, nặng nề của tâm.", "-", P2 + " (^4-182)")
row("middha", "thụy miên", "Sự đờ đẫn, lờ đờ như buồn ngủ.", "-", P2 + " (^4-182)")
row("kukkucca", "hối (trạo hối)", "Ở đây, “hối” là sự hối tiếc, lo lắng về việc đã làm hay chưa làm; “trạo hối” là trạo cử và hối.", "-",
    P2 + " (first use «sự trạo hối», ^4-182; the everyday «hối tiếc» of ^4-86 is excluded)", rx=r"(?<=trạo )hối(?![\w-])")
row("nīvaraṇa", "cái", "Ở đây, “cái” không phải là từ chỉ đồ vật, mà có nghĩa là sự che lấp: những chướng ngại che lấp tâm, ngăn cản các điều tốt và sự an định của tâm.", "-",
    P3 + " (first nīvaraṇa use «năm cái này», ^4-183; «cái chum», «cái cây» before it are the classifier)", rx=r"(?<=năm )cái(?![\w-])")
row("vitakka", "tầm", "Ở đây, “tầm” không có nghĩa là tầm mức hay tìm kiếm, mà là việc đưa tâm đến và đặt tâm lên đối tượng.", "-", P3 + " (^4-183, «hữu tầm hữu tứ»)")
row("vicāra", "tứ", "Ở đây, “tứ” không có nghĩa là số bốn, mà là việc tâm dừng lại trên đối tượng và tiếp tục xem xét nó.", "-",
    P3 + " (^4-183, «hữu tầm hữu tứ»; «tứ thiền» later in the same block has its own note)", excl=r"tứ\s+(thiền|uẩn|vô\s+lượng)")
row("pīti", "hỷ", "Ở đây, “hỷ” là niềm phấn khởi, hân hoan làm cho tâm tươi tỉnh.", "-",
    P3 + " (first pīti use «có hỷ và lạc», ^4-183; «hỷ quyền» ^4-M-6 is somanassa, own row; «hoan hỷ» ^4-178 is everyday, excluded)",
    excl=r"hỷ\s+(quyền|thọ)|hoan\s+hỷ")
row("catutthajjhāna", "tứ thiền", "Ở đây, “tứ” là số bốn: “tứ thiền” là tầng thiền thứ tư, khác với “tứ” trong “hữu tầm hữu tứ”.", "-",
    P2 + " (^4-183, after «hữu tầm hữu tứ» in the same block, as in pi-2)")
row("kammaññatā", "thích dụng", "Ở trạng thái dễ sử dụng, sẵn sàng cho việc làm.", "-", P2 + " (^4-183)")
row("pubbenivāsa", "túc mạng", "Các đời sống trước đây.", "-", P2 + " (first use «túc mạng thông», ^4-183)")
row("lokuttara", "siêu thế", "“Siêu thế” là vượt khỏi thế gian: Niết-bàn, cùng với các đạo và quả của bậc thánh.", "-", P3 + " (^4-187)")

# ======== (a') carried with the text adjusted to the pi-4 first use ========
row("cetanā (cetanābhabba)", "tư (người thích hợp tư)", "Ở đây, “tư” không có nghĩa là riêng tư, mà là sự cố ý, ý muốn thúc đẩy việc làm và tạo nên nghiệp. “Người thích hợp tư” là người giữ được sự chứng đắc thiền nhờ luôn hướng chủ ý đến nó.", "-",
    "from pi-3, text adjusted: first use is the person name «(7) Người thích hợp tư» (^4-M-7, defined only at ^4-7), so a sentence on the name is added",
    rx=r"(?<![\w-])tư(?![\w-])", excl=r"tư\s+duy|riêng\s+tư|thứ\s+tư|tư\s+nhân|suy\s+tư")
row("āsava (samasīsī)", "lậu (lậu mạng đồng tận)", "Ở đây, “lậu” không có nghĩa là buôn lậu, mà là những ô nhiễm rỉ ra trong tâm, làm tâm nhơ bẩn. “Người lậu mạng đồng tận” là người mà sự cạn kiệt các lậu và sự chấm dứt mạng sống xảy ra cùng một lúc.", "-",
    "from pi-3, text adjusted: the first «lậu» is inside the person name «(19) Người lậu mạng đồng tận» (^4-M-7, defined at ^4-16), so the note sits after the whole name and adds a sentence on it",
    rx=r"lậu\s+mạng\s+đồng\s+tận")
row("sekkha / asekkha", "hữu học (người hữu học)", "“Người hữu học” là bậc thánh còn đang tu học, ở đạo hoặc quả; “người vô học” là bậc thánh đã tu học xong, tức A-la-hán.", "शैक्ष f2",
    "from pi-3, text adjusted: pi-4 uses the words for persons («(23) Người hữu học», ^4-M-7; ^4-19), so the note speaks of persons, as the Hindi pi-4 footnote_alt does",
    rx=r"hữu\s+học")
row("bhava", "hữu (các hữu)", "Ở đây, “hữu” là sự hiện hữu, tức sự có mặt hay tái sinh trong một cõi.", "-",
    "from pi-3, text adjusted: only the first sentence; pi-4 has no «nghiệp hữu, sinh hữu»; first bhava use «đối với các hữu», ^4-M-9 («hữu học», «hữu hành», «ác hữu», «thiện hữu» before it are other words)",
    rx=r"(?<=các )hữu(?![\w-])")
row("sāvaka (sāvakapāramī)", "thanh văn (thanh văn độ)", "“Thanh văn” là các đệ tử nghe và theo lời dạy của Đức Phật; “thanh văn độ” là mức hoàn thiện cao nhất mà một đệ tử có thể đạt đến.", "-",
    "from pi-2, text adjusted: first use is «đạt đến thanh văn độ» (^4-M-12; ^4-202 names Xá-lợi-phất and Mục-kiền-liên), so a clause on «thanh văn độ» is added",
    rx=r"thanh\s+văn")
row("vipāka", "dị thục quả", "“Dị thục quả” là quả của nghiệp đã làm trước đây.", "-",
    "from pi-3, text adjusted: the «dị thục nhân» clause dropped (not in pi-4); first use «sự ngăn che do dị thục quả», ^4-12")

# ======== (b) added for pi-4 ========
A = "added: "
U = "unsure: added; "
row("puggala", "nhân (nhân chế định)", "Ở đây, “nhân” không có nghĩa là nguyên nhân, mà là người: “nhân chế định” là sự chế định về các hạng người.", "-",
    A + "«nhân» is the person in the book's own name (Bộ Nhân Chế Định) and in the sixth designation «nhân chế định» (^4-M-1); the reader knows «nhân» as cause (the hetu «nhân» of pi-1 to pi-3, which pi-4 never has)",
    rx=r"nhân(?=\s+chế\s+định)")
row("samayavimutta / asamayavimutta", "thời giải thoát (bất thời giải thoát)", "“Người thời giải thoát” là người chỉ thỉnh thoảng, vào từng thời điểm, an trú trong các giải thoát của thiền; “người bất thời giải thoát” là người được giải thoát không tùy thuộc vào thời điểm như thế.", "-",
    A + "opaque name, the first item of the matrix (^4-M-7); defined only at ^4-1 and ^4-2, after the whole matrix", rx=r"thời\s+giải\s+thoát")
row("kuppadhamma / akuppadhamma", "di động pháp (bất di động pháp)", "Ở đây, “di động” không có nghĩa là di chuyển, mà là có thể bị lay chuyển: “người di động pháp” là người mà sự chứng đắc thiền còn có thể bị lay chuyển, mất đi; “người bất di động pháp” là người mà sự chứng đắc ấy không thể bị lay chuyển.", "-",
    A + "everyday «di động» = mobile, moving (^4-M-7; defined at ^4-3, ^4-4)", rx=r"di\s+động\s+pháp")
row("anurakkhaṇābhabba", "ưng hộ trợ", "“Người ưng hộ trợ” là người chỉ giữ được sự chứng đắc thiền khi biết gìn giữ, bảo vệ nó.", "-",
    A + "opaque name (^4-M-7; defined at ^4-8)", rx=r"ưng\s+hộ\s+trợ")
row("gotrabhū", "chuyển tộc", "Ở đây, “chuyển tộc” không có nghĩa là đổi dòng họ, mà là sự chuyển từ hàng phàm phu sang hàng thánh: người có những pháp mà ngay sau đó trạng thái thánh khởi lên.", "-",
    A + "reads as 'changing one's clan' (^4-M-7; defined at ^4-10, wording taken from it); the Hindi decided no note (D37 open: the book defines it), but there the definition is far from the first use too")
row("niyata / aniyata (persons)", "nhất định (người nhất định, người bất định)", "Ở đây, “người nhất định” không có nghĩa là một người nào đó, mà là người có hướng đi đã cố định, chắc chắn, hoặc về cảnh khổ hoặc về giác ngộ; “người bất định” là người có hướng đi chưa cố định như thế.", "-",
    U + "pi-1 to pi-3 left «nhất định / bất định» without a note (the matrix sense of dhammas); here they name persons («(15) Người nhất định», ^4-M-7), and «người nhất định» reads as 'a certain person' (the Hindi review #22 met the same risk, D47); ^4-14 lists who they are without saying fixed in what",
    rx=r"nhất\s+định")
row("paṭipanna / phalaṭṭha", "tiến hành (người tiến hành, người đình trụ bậc quả)", "Ở đây, “người tiến hành” không có nghĩa là người tiến hành một việc gì, mà là người đang đi trên đạo của bậc thánh, chưa đạt đến quả; “người đình trụ bậc quả” là người đã đạt đến quả và đứng vững ở đó.", "-",
    A + "everyday «tiến hành» = carry out («(17) Người tiến hành», ^4-M-7; defined at ^4-15); another sense than pi-2's «khổ diệt tiến hành» note, which is carried at ^4-27",
    rx=r"tiến\s+hành")
row("ṭhitakappī", "đắc khi kiếp hoại lửa", "“Người đắc khi kiếp hoại lửa” là người đang thực hành để đạt quả dự lưu, mà dù đã đến lúc thế giới bị lửa thiêu hủy, thế giới cũng chưa bị thiêu hủy cho đến khi người ấy đạt quả ấy.", "-",
    A + "opaque name (^4-M-7; defined at ^4-17, wording taken from it)", rx=r"đắc\s+khi\s+kiếp\s+hoại\s+lửa")
row("tevijja", "tam minh", "“Tam minh” là ba trí hiểu biết: nhớ lại các đời sống trước, thấy chúng sinh chết đi và tái sinh theo nghiệp của mình, và biết các lậu đã được diệt tận.", "-",
    A + "opaque; the book never defines it (^4-20 only says «người được trang bị tam minh»); the three are those of ^4-183 to ^4-185")
row("chaḷabhiñña", "lục thông", "“Lục thông” là sáu năng lực hiểu biết vượt trên người thường: các thần thông, nghe được những âm thanh rất xa, biết tâm người khác, nhớ lại các đời sống trước, thấy chúng sinh chết đi và tái sinh, và diệt tận các lậu.", "-",
    A + "opaque; the book never defines it (^4-21 only says «người được trang bị lục thông»)")
row("sammāsambuddha / paccekabuddha", "Chánh Đẳng Chánh Giác (Độc Giác)", "“Bậc Chánh Đẳng Chánh Giác” là một vị Phật, người tự mình giác ngộ hoàn toàn và biết tất cả; “bậc Độc Giác” là người tự mình giác ngộ một mình, nhưng không có trí biết tất cả như một vị Phật.", "-",
    U + "both names are widely known to Buddhist readers and ^4-22, ^4-23 define them; added because a first-time reader meets them in the bare list (^4-M-7) and «Độc Giác» is opaque",
    rx=r"Chánh\s+Đẳng\s+Chánh\s+Giác")
row("ubhatobhāgavimutta / paññāvimutta", "câu giải thoát (tuệ giải thoát)", "“Người câu giải thoát” là người được giải thoát theo cả hai cách: vừa nhờ các tầng thiền cao, vừa nhờ tuệ diệt tận các lậu; “người tuệ giải thoát” là người diệt tận các lậu chỉ nhờ tuệ.", "-",
    A + "«câu» (both) is opaque (^4-M-7; defined at ^4-24, ^4-25)", rx=r"câu\s+giải\s+thoát")
row("kāyasakkhī", "thân chứng", "“Người thân chứng” là người đã tự mình chứng nghiệm các giải thoát của thiền, nhưng mới diệt tận một số lậu. Ở đây, “thân” không phải là thân thể, mà là nhóm các pháp của tâm.", "कायसाक्षी f3",
    A + "opaque, and «thân» misleads (^4-M-7; defined at ^4-26); after the Hindi note (nāmakāya, aṭṭhakathā ^4-19, ^4-58); also covers «bằng thân» in the definitions from ^4-1")
row("diṭṭhippatta / saddhāvimutta", "kiến chí (tín giải)", "“Người kiến chí” là người đã đạt đến nhờ cái thấy của tuệ; “người tín giải” là người được giải thoát phần nào nhờ tín. Cả hai đã thấy rõ bốn đế nhưng mới diệt tận một số lậu.", "-",
    A + "opaque names (^4-M-7; defined at ^4-27, ^4-28); the Hindi D37 left दृष्टिप्राप्त without a note (open)", rx=r"kiến\s+chí")
row("dhammānusārī / saddhānusārī", "tùy pháp hành (tùy tín hành)", "“Người tùy pháp hành” là người đang thực hành để đạt quả dự lưu, đi theo sự dẫn dắt của tuệ; “người tùy tín hành” là người đang thực hành như thế, đi theo sự dẫn dắt của tín.", "-",
    A + "opaque names (^4-M-7; defined at ^4-29, ^4-30)", rx=r"tùy\s+pháp\s+hành")
row("sattakkhattuparama / kolaṃkola / ekabījī", "thất lai (gia gia, nhất chủng)", "Đây là ba hạng bậc dự lưu, gọi theo số lần còn tái sinh: “người thất lai” còn tái sinh nhiều nhất bảy lần; “người gia gia” còn tái sinh qua hai hoặc ba gia đình; “người nhất chủng” chỉ còn tái sinh một lần nữa.", "-",
    A + "three opaque names in a row («(37) Người thất lai», (38), (39), ^4-M-7; defined at ^4-31 to ^4-33), one note at the first, as pi-3's ngũ uẩn hữu note",
    rx=r"thất\s+lai")
row("antarā- / upahacca- / asaṅkhāra- / sasaṅkhāraparinibbāyī", "Bát-niết-bàn (trung gian, sinh, vô hành, hữu hành Bát-niết-bàn)", "“Bát-niết-bàn” là sự tịch diệt hoàn toàn, không còn tái sinh. Bốn tên này chỉ bốn hạng bậc bất lai, gọi theo lúc và cách họ đạt đến đó: “trung gian” là trước khi đến giữa tuổi thọ, “sinh” là sau khi đã qua giữa tuổi thọ, “vô hành” là không cần sự thúc đẩy, “hữu hành” là cần có sự thúc đẩy.", "-",
    A + "four opaque names in a row («(42) Người trung gian Bát-niết-bàn» … (45), ^4-M-7; defined at ^4-36 to ^4-39), one note at the first; «sinh» would read as birth",
    rx=r"trung\s+gian\s+Bát-niết-bàn")
row("uddhaṃsota akaniṭṭhagāmī", "thượng lưu Sắc Cứu Cánh", "Ở đây, “thượng lưu” không có nghĩa là tầng lớp trên của xã hội, mà là đi ngược dòng lên cao: bậc bất lai này tái sinh lần lượt lên các cõi cao hơn, cho đến cõi Sắc Cứu Cánh, cao nhất trong các cõi ấy.", "-",
    A + "everyday «thượng lưu» = upper class (^4-M-7; defined at ^4-40, which names the five realms in order); the note sits after the whole name", rx=r"thượng\s+lưu\s+Sắc\s+Cứu\s+Cánh")
row("diṭṭhisampanna", "kiến thức (đầy đủ kiến thức)", "Ở đây, “kiến thức” không có nghĩa là sự hiểu biết, học thức, mà là cái thấy, quan điểm: “người đầy đủ kiến thức” là người có chánh kiến.", "-",
    A + "everyday «kiến thức» = knowledge («(19) … người đầy đủ kiến thức», ^4-M-8; ^4-82: «Mọi chánh kiến đều là đầy đủ kiến thức»)", rx=r"kiến\s+thức")
row("Kāsi", "Ca-thi (vải xứ Ca-thi)", "Ca-thi là tên một xứ thời Đức Phật, nổi tiếng với loại vải mịn, đẹp và quý.", "-",
    U + "a place name, opaque to a first-time reader («(11) Ba hạng người giống như vải xứ Ca-thi», ^4-M-9); ^4-117 shows the cloth is fine and costly, so the simile still reads", rx=r"Ca-thi")
row("ugghaṭitaññū / vipañcitaññū / neyya (niddesa)", "tỏ ngộ đầu đề (tỏ ngộ xiển minh, đáng tiếp độ)", "Ba hạng người này được gọi theo cách thấu hiểu Giáo Pháp: “người tỏ ngộ đầu đề” hiểu ngay khi đề mục vừa được nêu ra; “người tỏ ngộ xiển minh” hiểu khi đề mục được giải thích chi tiết (xiển minh); “người đáng tiếp độ” cần được dẫn dắt từng bước.", "-",
    A + "opaque names («(5) Người tỏ ngộ đầu đề, người tỏ ngộ xiển minh, người đáng tiếp độ …», ^4-M-10; defined at ^4-148 to ^4-150), one note at the first; it takes in pi-3's «xiển minh» note («Phần giải thích chi tiết.»), whose first pi-4 use is this «tỏ ngộ xiển minh», so no separate xiển minh note",
    rx=r"tỏ\s+ngộ\s+đầu\s+đề")
row("padaparama", "văn học cao siêu", "Ở đây, “văn học cao siêu” không có nghĩa là văn chương cao siêu, mà là người chỉ dừng lại ở chữ nghĩa: dù nghe nhiều, học nhiều, vẫn không thấu hiểu Giáo Pháp trong đời này.", "-",
    A + "everyday «văn học cao siêu» = lofty literature, the opposite of the meaning (^4-M-10; defined at ^4-151)")
row("dhammakathika", "pháp sư", "Ở đây, “pháp sư” không phải là thầy phù phép, mà là người thuyết giảng Giáo Pháp.", "-",
    A + "everyday «pháp sư» = sorcerer, magician («(7) Bốn hạng pháp sư», ^4-M-10; ^4-156)")
row("khalupacchābhattika", "ngăn vật thực khi ngồi rồi", "“Người ngăn vật thực khi ngồi rồi” là vị tỳ-khưu, khi đã thôi ăn, không nhận thêm thức ăn nào được dâng sau đó.", "-",
    A + "ascetic practice, opaque (^4-M-11); the book never defines the practices (^4-200 is an abbreviated list)")
row("ekāsanika", "nhất tọa thực", "“Nhất tọa thực” là mỗi ngày chỉ ăn một lần, ngay tại một chỗ ngồi.", "-", A + "ascetic practice, opaque (^4-M-11; not defined, ^4-200)")
row("paṃsukūlika", "phấn tảo y", "“Phấn tảo y” là chỉ mặc y may từ vải bị vứt bỏ.", "-", A + "ascetic practice, opaque (^4-M-11; not defined, ^4-200)")
row("tecīvarika", "trì tam y", "“Trì tam y” là chỉ giữ và dùng ba tấm y.", "-", A + "ascetic practice, opaque (^4-M-11; not defined, ^4-200)")
row("abbhokāsika", "lộ địa tọa", "“Lộ địa tọa” là sống ngoài trời, không ở dưới mái che hay dưới gốc cây.", "-", A + "ascetic practice, opaque (^4-M-11; not defined, ^4-200)")
row("nesajjika", "thường ngồi", "“Người thường ngồi” là người giữ lối sống chỉ đi, đứng và ngồi, không nằm xuống.", "-",
    U + "ascetic practice; the words are plain but «thường» reads as 'usually', not 'never lying down' (^4-M-11; not defined, ^4-200)", rx=r"(?<=người )thường\s+ngồi(?![\w-])")
row("yathāsanthatika", "ở chỗ tọa ngọa tự sắp", "“Ở chỗ tọa ngọa tự sắp” là bằng lòng với bất cứ chỗ nằm ngồi nào được chỉ cho mình.", "-", A + "ascetic practice, opaque (^4-M-11; not defined, ^4-200)",
    rx=r"chỗ\s+tọa\s+ngọa\s+tự\s+sắp")
row("sosānika", "trủng gian tọa", "“Trủng gian tọa” là sống ở bãi tha ma.", "-", A + "ascetic practice, opaque (^4-M-11; defined nowhere)")
row("sabbaññutā", "nhất thiết chủng trí", "“Nhất thiết chủng trí” là trí biết tất cả mọi điều, trí của một vị Phật toàn giác.", "-",
    A + "opaque (^4-M-12; also ^4-22, ^4-23, never explained)")
row("sammattaniyāma", "quyết định (bước vào quyết định)", "Ở đây, “quyết định” không có nghĩa là sự quyết định, mà là con đường đã cố định: bước vào đó là chắc chắn đi đến giác ngộ.", "-",
    U + "everyday «quyết định» = decision (pi-2 has it only so); here «bước vào quyết định, tức sự đúng đắn trong các pháp thiện» (^4-12, ^4-13, ^4-94); the apposition helps, so maybe no note",
    rx=r"quyết\s+định")
row("parinibbāyati", "viên tịch", "Ở đây, “viên tịch” không chỉ là sự qua đời của một vị tu sĩ, mà là sự tịch diệt hoàn toàn (Bát-niết-bàn), không còn tái sinh nữa.", "-",
    A + "everyday «viên tịch» = a monk's death; here the non-returner «viên tịch tại đó» (^4-35, 12 uses); APPROVED.md names it")
row("sallekha", "đoạn giảm", "“Đoạn giảm” là lối sống gọt giũa, làm cho các phiền não giảm dần.", "-",
    A + "opaque (first use «chỉ dựa vào đoạn giảm», ^4-199); not in pi-1 to pi-3; the Hindi D49 sallekha has संलेख, no note")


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


def setup(lines=None):
    lines = lines if lines is not None else running_lines()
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
    nonnfc = [r["term"] for r in R if nfc(r["fn"]) != r["fn"] or nfc(r["term"]) != r["term"]]
    terms = [(r["pali"], r["term"]) for r in R]
    dup = {x for x in terms if terms.count(x) > 1}
    print(len(out), "rows written;", missing, "not found;", "same spot:", same or 0, "; dash in notes:", dash or 0,
          "; 'seed':", seed or 0, "; not NFC:", nonnfc or 0, "; duplicate rows:", dup or 0)


if __name__ == "__main__":
    main()
