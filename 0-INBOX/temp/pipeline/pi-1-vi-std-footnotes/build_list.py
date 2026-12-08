"""Build footnotes-vi.tsv: the draft standard-term footnote list for Vietnamese pi-1.

For each row, the first use in running text of the track copy (reading order; no
headings, no durchen definitions; closing title lines that repeat a heading are skipped
unless the row allows them), with its block id and an excerpt.
Nothing is placed in any translation file.
"""
import csv
import re
import sys

HERE = "D:/Work/OpenPecha/abhidhamma-rails/0-INBOX/temp/pipeline/pi-1-vi-std-footnotes/"
sys.path.insert(0, HERE)
from vi_text import running_lines, headings, nfc

# (pali, term_vi, regex, exclude-context regex, start block, allow title line,
#  hindi counterpart, why, footnote)
R = []


def row(pali, term, fn, hi="-", why="", rx=None, excl=None, start=None, title=False):
    R.append(dict(pali=pali, term=term, fn=fn, hi=hi, why=why,
                  rx=rx or re.escape(term).replace(r"\ ", r"\s+"), excl=excl, start=start, title=title))


# ---- from the Hindi/Marathi list (same Pāli concept) ----
row("dhamma", "pháp", "Ở đây, “pháp” không có nghĩa là luật pháp hay phương pháp, mà là bất cứ hiện tượng nào của thân hay của tâm, vật chất hay phi vật chất. Ở vài chỗ, “pháp” cũng có nghĩa là lời dạy của Đức Phật.", "धम्म", "everyday sense misleads (law, method)")
row("kusala", "thiện", "Ở đây, “thiện” không chỉ có nghĩa là hiền lành, tốt bụng, mà là lành mạnh về mặt đạo đức, không có lỗi và đem lại quả tốt.", "कुशल", "everyday sense (kind, good-natured) is too narrow")
row("akusala", "bất thiện", "Ngược với thiện: có hại về mặt đạo đức, có lỗi và đem lại quả xấu.", "अकुशल", "technical sense (harmful, bringing bad result) not obvious; kept with kusala")
row("abyākata", "vô ký", "Không thiện cũng không bất thiện.", "अव्याकृत", "means nothing to a first-time reader")
row("vedanā", "thọ", "Ở đây, “thọ” không có nghĩa là sống lâu, mà là cảm giác đi kèm mỗi kinh nghiệm: dễ chịu, khó chịu, hay không dễ chịu cũng không khó chịu.", "वेदना", "everyday sense misleads (long life)")
row("vipāka", "dị thục quả", "“Dị thục quả” là quả của nghiệp đã làm trước đây; “dị thục nhân” là pháp có thể đem lại dị thục quả.", "विपाक", "means nothing to a first-time reader; note also covers dị thục nhân (vipākadhamma) in the same block")
row("upādāna (upādiṇṇa)", "thủ (do thủ)", "Ở đây, “thủ” không có nghĩa là giữ gìn hay phòng thủ, mà là sự bám chặt. “Do thủ” là do nghiệp sinh ra, tức là quả của nghiệp đã làm với sự bám chặt ấy.", "उपादान", "thủ misleads (keep, defend); its first use is inside do thủ (upādiṇṇa), so the note explains both", rx=r"do\s+thủ")
row("kilesa", "phiền não", "Ở đây, “phiền não” không có nghĩa là buồn phiền, mà là những điều làm nhơ bẩn tâm, như tham, sân, si.", "क्लेश", "everyday sense misleads (sorrow, worry)")
row("vitakka", "tầm", "Ở đây, “tầm” không có nghĩa là tầm mức hay tìm kiếm, mà là việc đưa tâm đến và đặt tâm lên đối tượng.", "वितर्क", "opaque; everyday sense misleads (range)")
row("vicāra", "tứ", "Ở đây, “tứ” không có nghĩa là số bốn, mà là việc tâm dừng lại trên đối tượng và tiếp tục xem xét nó.", "विचार", "everyday sense misleads (four)")
row("pīti", "hỷ", "Ở đây, “hỷ” là niềm phấn khởi, hân hoan làm cho tâm tươi tỉnh.", "प्रीति", "single Sino-Vietnamese syllable; must be kept apart from hỷ thọ (somanassa)")
row("upekkhā", "xả", "Ở đây, “xả” không có nghĩa là xả bỏ hay thải ra, mà là cảm giác không dễ chịu cũng không khó chịu, hoặc sự quân bình của tâm.", "उपेक्षा", "everyday sense misleads (discharge, let go)")
row("hetu", "nhân", "Ở đây, “nhân” không chỉ có nghĩa là nguyên nhân nói chung, mà là gốc rễ của tâm: tham, sân, si, hoặc không tham, không sân, không si.", "हेतु", "everyday sense (any cause) is too wide; first use in the hetu sense (dị thục nhân at ^1-M1-3 is covered by the vipāka note)", excl=r"dị\s+thục\s+nhân")
row("sekkha / asekkha", "hữu học", "“Hữu học” là thuộc về đạo và quả của bậc thánh còn đang tu học; “vô học” là thuộc về quả của bậc thánh đã tu học xong, tức A-la-hán.", "शैक्ष", "means nothing to a first-time reader")
row("ārammaṇa", "cảnh", "Ở đây, “cảnh” không có nghĩa là phong cảnh, mà là đối tượng mà tâm nhận biết, như một màu sắc hay một âm thanh. “Cảnh thủ” là pháp có thể làm đối tượng cho sự bám chặt (thủ).", "आलम्बन", "everyday sense misleads (scenery); first use is cảnh thủ, and the cảnh X pattern (cảnh phiền não, cảnh lậu …) runs through the matrix")
row("paccaya", "duyên", "Ở đây, “duyên” không có nghĩa là duyên số hay nét duyên dáng, mà là điều kiện giúp cho một pháp sinh khởi. “Hữu duyên” là có điều kiện như thế.", "प्रत्यय", "everyday sense misleads (fate, charm); first use hữu duyên also misleads", excl=r"duyên\s+(sinh|khởi)")
row("rūpa", "sắc", "Ở đây, “sắc” không có nghĩa là màu sắc hay sắc đẹp, mà là vật chất. Ở nhiều chỗ khác, “sắc” là đối tượng của mắt, tức những gì mắt thấy được.", "रूपी|रूप", "everyday sense misleads (colour, beauty); second sense (visible object) used from ^1-1 on")
row("lokuttara", "siêu thế", "“Siêu thế” là vượt khỏi thế gian: Niết-bàn, cùng với các đạo và quả của bậc thánh.", "लोकोत्तर", "technical sense not obvious")
row("āsava", "lậu", "Ở đây, “lậu” không có nghĩa là buôn lậu, mà là những ô nhiễm rỉ ra trong tâm, làm tâm nhơ bẩn.", "आस्रव", "everyday sense misleads (smuggling, leak)")
row("saṃyojana", "kiết sử", "Những sợi dây trói buộc chúng sinh vào vòng sinh tử.", "संयोजन", "means nothing to a first-time reader")
row("gantha", "phược", "Sự trói buộc, như những nút thắt buộc chặt chúng sinh.", "ग्रन्थ", "means nothing to a first-time reader")
row("ogha", "bộc lưu", "Dòng nước lũ, cuốn chúng sinh trôi đi trong vòng sinh tử.", "ओघ", "means nothing to a first-time reader")
row("yoga", "ách", "Ở đây, “ách” không có nghĩa là tai ách, mà là cái ách buộc lên cổ trâu bò: những gì buộc chặt chúng sinh vào vòng sinh tử.", "योग", "everyday sense misleads (misfortune)")
row("nīvaraṇa", "cái", "Ở đây, “cái” không phải là từ chỉ đồ vật, mà có nghĩa là sự che lấp: những chướng ngại che lấp tâm, ngăn cản các điều tốt và sự an định của tâm.", "नीवरण", "everyday word (classifier 'the/thing') misleads badly")
row("parāmāsa", "khinh thị", "Ở đây, “khinh thị” không có nghĩa là coi thường người khác, mà là sự bám giữ một quan điểm sai lầm, cho đó là đúng.", "परामर्श", "everyday sense misleads (to despise)")
row("cetasika", "tâm sở", "Những yếu tố sinh khởi cùng với tâm và đi cùng với tâm, như thọ.", "चेतसिक", "means nothing to a first-time reader")
row("upādā rūpa", "y sinh", "Ở đây, “y sinh” không liên quan đến ngành y, mà có nghĩa là nương vào bốn yếu tố vật chất căn bản (đất, nước, lửa, gió) mà có.", "उपादाय रूप|उपादाय", "everyday sense misleads (medicine, biomedical)")
row("kāmāvacara", "dục giới", "Thuộc về cõi dục, tức thế giới của các thú vui giác quan.", "कामावचर", "technical")
row("rūpāvacara", "sắc giới", "Thuộc về cõi vật chất vi tế.", "रूपावचर", "technical")
row("arūpāvacara", "vô sắc giới", "Thuộc về cõi phi vật chất.", "अरूपावचर", "technical")
row("nāma", "danh", "Ở đây, “danh” không có nghĩa là tên gọi hay danh tiếng, mà là phần phi vật chất, đối lại với “sắc” là phần vật chất.", "नाम", "everyday sense misleads (name, fame)")
row("rāga / taṇhā", "ái", "Ở đây, “ái” không có nghĩa là tình yêu, mà là lòng khao khát, thèm muốn. “Hữu ái” là sự khao khát được hiện hữu, được tiếp tục sống.", "राग", "everyday sense misleads (love); one Vietnamese term ái for taṇhā and rāga; first use hữu ái", rx=r"(?<![\w-])ái(?![\w-])")
row("bhava", "hữu (hữu kiến)", "Ở đây, “hữu” là sự hiện hữu, tức sự có mặt hay tái sinh trong một cõi. “Hữu kiến” ở đây không có nghĩa là thấy được, mà là quan điểm cho rằng tự ngã và thế giới tồn tại mãi mãi; “ly hữu kiến” là quan điểm cho rằng chúng sẽ hoàn toàn mất đi.", "भव", "first standalone bhava use after hữu ái; the same string hữu kiến means 'visible' at ^1-M1-22, so the note says it differs here", rx=r"hữu\s+kiến", start="1-M2-111")
row("hiri (ahirika)", "tàm (vô tàm)", "“Tàm” là sự hổ thẹn trong lòng khi nghĩ đến việc làm xấu; “vô tàm” là không có sự hổ thẹn ấy.", "लज्जा", "means nothing to a first-time reader; first use is vô tàm (^1-M2-115), tàm alone follows at ^1-M2-116", rx=r"vô\s+tàm")
row("anottappa (ottappa)", "quý (vô quý)", "Ở đây, “quý” không có nghĩa là quý giá, mà là sự ghê sợ hậu quả của việc làm xấu, khiến ta tránh xa điều xấu; “vô quý” là không có sự ghê sợ ấy.", "अनपत्राप्य + अपत्राप्य", "everyday sense misleads (precious); Hindi had two notes (ottappa, anottappa), one note covers both here", rx=r"vô\s+quý")
row("jhāna", "thiền (nhập thiền)", "Ở đây, “thiền” không chỉ là việc ngồi thiền nói chung, mà là trạng thái tâm lắng sâu, an trú vững vàng trên một đối tượng; “nhập thiền” là đi vào trạng thái ấy.", "ध्यान", "unsure: first use is nhập thiền (samāpatti) at ^1-M2-120, Hindi placed jhāna at ^1-58", rx=r"(?<![\w-])thiền(?![\w-])")
row("dhātu", "giới", "Ở đây, “giới” không có nghĩa là giới luật hay ranh giới, mà là yếu tố căn bản, mang tính chất riêng của nó.", "धातु", "everyday sense misleads (precept, boundary); first dhātu use, after dục giới etc. which have their own notes", excl=r"(dục|sắc)\s+giới|giới\s+(cấm|lụy)|đầy\s+đủ\s+giới|về\s+giới")
row("manasikāra", "tác ý", "Sự hướng tâm đến đối tượng.", "मनस्कार", "means nothing to a first-time reader")
row("āyatana", "xứ", "Ở đây, “xứ” không có nghĩa là xứ sở, mà là nơi kinh nghiệm sinh khởi, tức một giác quan hay đối tượng của nó, như mắt hay màu sắc.", "आयतन", "everyday sense misleads (homeland, region)")
row("paṭiccasamuppāda", "duyên khởi", "Sự sinh khởi nương vào các duyên.", "प्रतीत्यसमुत्पाद", "technical")
row("indriya", "quyền", "Ở đây, “quyền” không có nghĩa là quyền lợi hay quyền hành, mà là năng lực làm chủ trong phạm vi của nó, như các giác quan mắt, tai. “Thu thúc môn quyền” là canh giữ các cửa giác quan.", "इन्द्रिय", "everyday sense misleads (right, power); first use thu thúc môn quyền")
row("sampajañña", "tỉnh giác", "Sự hiểu biết rõ ràng, tức trí tuệ.", "सम्प्रजन्य", "technical sense (wisdom) not obvious")
row("sati", "niệm", "Ở đây, “niệm” không có nghĩa là tụng niệm, mà là sự ghi nhớ, giữ điều đang xảy ra trong tâm, không để quên.", "स्मृति", "everyday sense misleads (recite)")
row("samatha", "chỉ", "Ở đây, “chỉ” không có nghĩa là “chỉ có” hay sợi chỉ, mà là sự lắng dịu, yên tĩnh và vững chắc của tâm.", "शमथ", "everyday word (only, thread) misleads badly")
row("vipassanā", "quán", "Ở đây, “quán” không có nghĩa là quán xá, mà là sự thấy rõ các pháp đúng như bản chất thật của chúng.", "विपश्यना", "everyday sense misleads (shop, inn)")
row("phoṭṭhabba", "xúc (hay xúc)", "Ở đây, “xúc” là đối tượng mà thân cảm nhận được, như cứng, mềm, nóng, lạnh.", "स्प्रष्टव्य", "unsure: same Vietnamese word as phassa, both first used in ^1-1 two words apart; two notes proposed", rx=r"(?<![\w-])xúc(?![\w-])", excl=r"xúc\s+động|có\s+xúc")
row("phassa", "xúc (có xúc)", "Ở đây, “xúc” không chỉ là sự đụng chạm bằng tay, mà là sự gặp nhau của giác quan, đối tượng và thức.", "स्पर्श", "everyday sense too narrow (touch); see phoṭṭhabba", rx=r"(?<=có )xúc")
row("saññā", "tưởng", "Ở đây, “tưởng” không có nghĩa là tưởng tượng hay tưởng rằng, mà là sự nhận biết, ghi nhận đối tượng, như nhận ra một màu là màu xanh.", "संज्ञा", "everyday sense misleads (imagine, assume)")
row("cetanā", "tư", "Ở đây, “tư” không có nghĩa là riêng tư, mà là sự cố ý, ý muốn thúc đẩy việc làm và tạo nên nghiệp.", "चेतना", "everyday sense misleads (private)", excl=r"tư\s+duy|riêng\s+tư|thứ\s+tư|tư\s+nhân")
row("vīriya", "tinh tấn", "Sự siêng năng, nỗ lực bền bỉ không lùi bước.", "वीर्य", "unsure: tinh tấn is fairly known; no misleading sense, kept as plain definition")
row("samādhi", "định", "Ở đây, “định” không có nghĩa là dự định hay quyết định, mà là sự an định, tâm vững chắc trên một đối tượng.", "समाधि", "everyday sense misleads (intend, decide); first use is định quyền in ^1-1", excl=r"nhất\s+định|bất\s+định|quyết\s+định|xác\s+định|chế\s+định|định\s+(danh|nghĩa)|ổn\s+định|cố\s+định")
row("moha (amoha)", "si (vô si)", "Ở đây, “si” không có nghĩa là si mê một người, mà là sự mê mờ, không thấy rõ sự thật; “vô si” là không có sự mê mờ ấy.", "मोह", "everyday sense misleads (infatuation); first use is vô si in ^1-1", rx=r"(?<![\w-])si(?![\w-])")
row("abhijjhā", "tham ác (vô tham ác)", "“Tham ác” là sự tham muốn chiếm lấy của người khác; “vô tham ác” là không có sự tham muốn ấy.", "अभिध्या|अनभिध्या", "technical, kept apart from tham (lobha)", rx=r"tham\s+ác")
row("byāpāda", "sân độc (vô sân độc)", "“Sân độc” là ý muốn điều xấu cho người khác; “vô sân độc” là không có ý muốn ấy.", "व्यापाद|अव्यापाद", "technical, kept apart from sân (dosa)", rx=r"sân\s+độc")
row("passaddhi", "khinh an", "Sự lắng dịu, êm ả, hết bứt rứt.", "प्रश्रब्धि", "means nothing to a first-time reader")
row("paṭiccasamuppanna", "duyên sinh", "Sinh khởi nương vào các duyên.", "प्रतीत्यसमुत्पन्न", "technical")
row("viññāṇa", "thức (ý thức)", "Ở đây, “thức” là sự biết đối tượng, như mắt thấy hay tai nghe. “Ý thức” ở đây không mang nghĩa thông thường là sự nhận thức hay ý thức trách nhiệm, mà là thức sinh khởi nơi ý, biết các đối tượng của ý.", "विज्ञान", "thức misleads (wake), ý thức misleads (awareness, conscience); first viññāṇa use is ý thức giới in ^1-3 (tỉnh thức at ^1-M2-129 is not viññāṇa)", rx=r"ý\s+thức")
row("khandha", "uẩn", "“Uẩn” có nghĩa là nhóm, khối. Có năm uẩn: sắc, thọ, tưởng, hành và thức.", "स्कन्ध", "means nothing to a first-time reader")
row("saṅkhāra", "hành", "Ở đây, “hành” không có nghĩa là hành động hay củ hành, mà là các yếu tố tâm tạo tác, như tư (ý muốn làm).", "संस्कार", "everyday sense misleads (act, onion); first saṅkhāra use is hành uẩn at ^1-40 (câu hành, hành nan are other words)", excl=r"câu\s+hành|thực\s+hành|hành\s+(nan|dị|động|vi|trì|xử|hạ|giả|trình|hương)|tu\s+hành|tiến\s+hành|thi\s+hành|vận\s+hành")
row("kasiṇa", "biến xứ", "Vật dùng làm đối tượng để tu thiền, như một đĩa đất tròn; “địa biến xứ” là biến xứ đất.", "कसिण", "means nothing to a first-time reader")
row("muditā", "tùy hỷ", "Niềm vui theo khi thấy người khác được hạnh phúc, thành công.", "मुदिता", "technical sense; kept from Hindi list")
row("ākāsānañcāyatana", "không vô biên xứ", "Xứ của không gian vô tận: tầng thiền vô sắc thứ nhất, lấy không gian vô tận làm đối tượng.", "आकाशानन्त्यायतन", "means nothing to a first-time reader")
row("viññāṇañcāyatana", "thức vô biên xứ", "Xứ của thức vô tận: tầng thiền vô sắc thứ hai, lấy thức vô tận làm đối tượng.", "विज्ञानानन्त्यायतन", "means nothing to a first-time reader")
row("ākiñcaññāyatana", "vô sở hữu xứ", "Xứ của “không có gì cả”: tầng thiền vô sắc thứ ba.", "आकिंचन्यायतन", "means nothing to a first-time reader")
row("nevasaññānāsaññāyatana", "phi tưởng phi phi tưởng xứ", "Xứ của “không có tưởng cũng không phải không có tưởng”: tầng thiền vô sắc thứ tư, trong đó tưởng vi tế đến mức không thể nói là có, cũng không thể nói là không có.", "नैवसंज्ञानासंज्ञायतन", "means nothing to a first-time reader")
row("bojjhaṅga", "giác chi", "Yếu tố đưa đến giác ngộ; có bảy giác chi.", "सम्बोध्यंग|बोध्यंग", "technical")
row("uddhacca", "trạo cử", "Sự xao động, bất an của tâm.", "औद्धत्य", "means nothing to a first-time reader")
row("paṭigha", "phẫn nhuế", "Sự bực tức, chống đối trong tâm.", "प्रतिघ", "means nothing to a first-time reader")
row("kiriya", "duy tác", "Tâm chỉ làm công việc của nó: không phải là nghiệp, cũng không phải là quả của nghiệp.", "क्रिया", "means nothing to a first-time reader")
row("mahābhūta", "đại hiển", "Bốn yếu tố vật chất căn bản: đất, nước, lửa và gió.", "महाभूत", "means nothing to a first-time reader")
row("viññatti", "biểu tri", "Cử động của thân hay lời nói, qua đó ý muốn của mình được người khác biết.", "विज्ञप्ति", "means nothing to a first-time reader")
row("sakkāyadiṭṭhi", "thân kiến", "Ở đây, “thân” không phải là thân thể, mà là năm uẩn: “thân kiến” là quan điểm sai lầm cho rằng một uẩn là tự ngã, hoặc tự ngã có uẩn, uẩn ở trong tự ngã, hay tự ngã ở trong uẩn.", "सत्कायदृष्टि", "thân misleads (body)")
row("sīlabbataparāmāsa", "giới cấm thủ", "Ở đây, “giới cấm” không có nghĩa là giới luật nhà Phật, mà là các quy tắc và nghi thức bên ngoài: “giới cấm thủ” là sự bám chặt vào quan điểm cho rằng chỉ cần giữ các quy tắc và nghi thức ấy là được thanh tịnh.", "शीलव्रतपरामर्श", "giới misleads (the Buddhist precepts); also covers sīlabbatupādāna, same Vietnamese term")
row("puthujjana", "phàm phu", "Người thường, chưa đạt đến bậc thánh.", "पृथग्जन", "everyday sense (vulgar, common man) is not the sense")
row("macchariya", "lận sắt", "Sự keo kiệt, không muốn chia sẻ những gì của mình với người khác.", "मात्सर्य", "means nothing to a first-time reader")
row("thīna", "hôn trầm", "Sự uể oải, nặng nề của tâm.", "स्त्यान", "technical")
row("middha", "thụy miên", "Sự đờ đẫn, lờ đờ như buồn ngủ.", "मिद्ध", "means nothing to a first-time reader")
row("kukkucca", "hối (trạo hối)", "Ở đây, “hối” là sự hối tiếc, lo lắng về việc đã làm hay chưa làm; “trạo hối” là trạo cử và hối.", "कौकृत्य", "single syllable, first use inside trạo hối", rx=r"(?<![\w-])hối(?![\w-])")

# ---- added: Vietnamese terms the Hindi list lacks (Hindi used plain words there) ----
row("sukha", "lạc", "Ở đây, “lạc” không có nghĩa là lạc đường, mà là sự dễ chịu, an vui.", why="added: everyday sense misleads (lost); Hindi used plain सुखद")
row("sampayutta", "tương ưng", "Ở đây, “tương ưng” không có nghĩa là “tương ứng”, mà là đi liền với nhau: cùng sinh khởi, cùng diệt và cùng nhận một đối tượng.", why="added: read as tương ứng (corresponding); ~600 uses")
row("saṃkiliṭṭha", "phiền toái", "Ở đây, “phiền toái” không có nghĩa là rắc rối, mà là bị phiền não làm cho nhơ bẩn.", why="added: everyday sense misleads (troublesome)")
row("sahagata", "câu hành", "“Câu hành với” có nghĩa là cùng đi với, cùng có mặt với.", why="added: means nothing to a first-time reader; ~300 uses")
row("magga", "đạo (sơ đạo)", "Ở đây, “đạo” không có nghĩa là tôn giáo, mà là con đường giác ngộ của bậc thánh, gồm bốn chặng. “Sơ đạo” là chặng đầu tiên; “ba đạo cao” là ba chặng sau.", why="added: everyday sense misleads (religion); Hindi used plain सत्य-दर्शन / मानसिक अभ्यास", rx=r"(?<![\w-])đạo(?![\w-])")
row("paritta", "hy thiểu", "“Hy thiểu” có nghĩa là nhỏ hẹp, có tầm mức thấp.", why="added: means nothing; Hindi plain सीमित")
row("mahaggata", "đáo đại", "“Đáo đại” có nghĩa là đã trở nên lớn, tức tâm đã được mở rộng nhờ thiền.", why="added: means nothing; Hindi plain उन्नत")
row("hīna", "ty hạ", "“Ty hạ” có nghĩa là thấp kém.", why="added: means nothing; Hindi plain हीन")
row("paṇīta", "tinh lương", "“Tinh lương” có nghĩa là cao quý, tốt đẹp nhất.", why="added: means nothing; Hindi plain उत्तम")
row("uppanna", "sinh tồn", "Ở đây, “sinh tồn” không có nghĩa là sống sót, mà là đã sinh khởi và đang có mặt.", why="added: everyday sense misleads (survive)")
row("sanidassana", "hữu kiến", "Ở đây, “hữu kiến” có nghĩa là thấy được bằng mắt; “vô kiến” là không thấy được bằng mắt.", why="added: kiến reads as 'view'; same string means bhavadiṭṭhi at ^1-M2-111 (see bhava)", rx=r"hữu\s+kiến")
row("sappaṭigha", "hữu đối chiếu", "Ở đây, “đối chiếu” không có nghĩa là so sánh, mà là sự va chạm. “Hữu đối chiếu” là có va chạm, như mắt với màu sắc hay tai với âm thanh; “vô đối chiếu” là không có va chạm như thế.", why="added: everyday sense misleads (compare)")
row("mātikā / tika / duka", "mẫu đề (tam đề, nhị đề)", "“Mẫu đề” là bảng đề mục ở đầu sách, làm khuôn cho các phần giải thích về sau; “tam đề” là các đề mục nhóm ba, “nhị đề” là các đề mục nhóm hai.", why="unsure: added, but the word occurs only in closing title lines (here the line closing the triads); no note if titles count as headings", title=True, rx=r"mẫu\s+đề")
row("saṅkhata / asaṅkhata", "hữu vi", "“Hữu vi” là do các duyên tạo thành; “vô vi” là không do duyên nào tạo thành, tức Niết-bàn.", why="added: means nothing to a first-time reader")
row("lokiya", "hiệp thế", "“Hiệp thế” là thuộc về thế gian, tức vòng sinh tử.", hi="- (Marathi लौकिक)", why="added: means nothing; Marathi list has लौकिक")
row("cittasamuṭṭhāna", "sở sinh (có tâm làm sở sinh)", "“Có tâm làm sở sinh” là do tâm làm cho sinh ra.", why="added: means nothing to a first-time reader", rx=r"sở\s+sinh")
row("cittānuparivatti", "tùng tâm thông lưu", "Đi theo tâm: cùng sinh khởi và cùng diệt với tâm.", why="added: means nothing to a first-time reader")
row("saraṇa / araṇa", "hữu tranh", "“Hữu tranh” là có sự xung đột, tức có phiền não gây xung đột; “vô tranh” là không có như thế.", why="unsure: added; means nothing, but rare (5 uses)")
row("bāla / paṇḍita", "tiểu nhân", "Ở đây, “tiểu nhân” không có nghĩa là kẻ hèn hạ, mà là người ngu; “quân tử” là người trí.", why="unsure: added; everyday Confucian sense (petty man / gentleman) misleads, but rare (4 uses)")
row("paññatti", "chế định", "Sự đặt ra tên gọi, cách gọi để chỉ một điều gì.", why="added: means nothing (approved A5 term)")
row("dovacassatā", "nan giáo", "“Nan giáo” là khó dạy, khó bảo, không chịu nghe lời khuyên.", why="added: means nothing to a first-time reader")
row("bhojane mattaññutā", "tri độ thực", "Biết vừa đủ trong việc ăn uống.", why="added: means nothing to a first-time reader")
row("paggāha", "sách tấn", "Sự nâng đỡ, thúc đẩy tâm bằng nỗ lực.", why="added: everyday sách = book; opaque")
row("sīlavipatti / diṭṭhivipatti", "giới lụy", "“Giới lụy” là sự hư hỏng về giới, tức về nếp sống đạo đức; “kiến lụy” là sự hư hỏng về quan điểm.", why="unsure: added; opaque, rare (4 uses)")
row("somanassa", "hỷ thọ", "Cảm giác vui trong tâm, một loại thọ; khác với “hỷ” là niềm phấn khởi.", why="added: must be kept apart from hỷ (pīti); Hindi सौमनस्य had no note")
row("dosa (adosa)", "sân (vô sân)", "Ở đây, “sân” không có nghĩa là cái sân, mà là sự giận dữ, ghét bỏ; “vô sân” là không có sự giận ghét ấy.", why="unsure: added; everyday sân = yard, but tham, sân, si is a well-known triad", rx=r"(?<![\w-])sân(?![\w-])", excl=r"sân\s+độc")
row("kāya (mental body)", "thân (thân khinh an)", "Ở đây, “thân” không phải là thân thể, mà là nhóm các yếu tố tâm đi cùng với tâm: thọ, tưởng và hành.", why="added: misleads badly (body); first use of thân in the book is this sense (^1-40 defines it)", rx=r"(?<![\w-])thân(?![\w-])")
row("lahutā", "khinh (thân khinh)", "Ở đây, “khinh” không có nghĩa là coi thường, mà là nhẹ nhàng, không nặng nề.", why="added: everyday sense misleads (despise)", rx=r"(?<![\w-])khinh(?![\w-])", excl=r"khinh\s+(an|thị)")
row("kammaññatā", "thích dụng", "Ở trạng thái dễ sử dụng, sẵn sàng cho việc làm.", why="unsure: added; thích reads as 'like', but the dictionary sense (fit for use) is close")
row("dhammavicaya", "trạch pháp", "Sự xem xét, phân biệt các pháp; một tên gọi khác của tuệ.", why="unsure: added; opaque, in a list of synonyms of paññā")
row("sasaṅkhārika", "hữu trợ", "Có sự thúc đẩy, do tự mình hay do người khác nhắc bảo.", why="added: means nothing to a first-time reader")
row("paṭipadā / abhiññā", "hành nan (đắc trì, hành dị, đắc cấp)", "Ở đây, “hành” là sự thực hành, “đắc” là sự chứng đắc: “hành nan” là thực hành khó khăn, “hành dị” là thực hành dễ dàng; “đắc trì” là chứng đắc chậm, “đắc cấp” là chứng đắc nhanh.", why="added: the four modes mean nothing to a first-time reader; ~250 uses; one note for all four", rx=r"hành\s+nan")
row("abhibhāyatana", "thắng xứ", "Cách tu thiền làm chủ, vượt lên trên đối tượng.", why="unsure: added; opaque, one use")
row("anaññātaññassāmītindriya", "tri vị tri quyền", "Năng lực “ta sẽ biết điều chưa từng biết”: trí tuệ ở sơ đạo.", why="added: means nothing to a first-time reader")
row("suññata", "tánh không", "Ở đây, “tánh không” là tên gọi của thiền siêu thế: thấy các pháp là trống rỗng, không có tự ngã.", why="unsure: added; first use at ^1-145 is a closing title (Mục về tánh không), first running use ^1-343")
row("appaṇihita", "vô nguyện", "Ở đây, “vô nguyện” là tên gọi của thiền siêu thế: không còn mong cầu nơi các pháp.", why="unsure: added; opaque name of the path")
row("iddhipāda", "như ý túc", "Nền tảng để thành tựu điều mình mong muốn; có bốn: dục, tinh tấn, tâm và thẩm xét.", why="unsure: added; opaque, 4 uses (chánh cần, niệm xứ in the same list left without note)")
row("aññindriya", "tri dĩ tri quyền", "Năng lực hiểu biết của người đã biết chân lý, có ở các chặng giữa của con đường giác ngộ.", why="added: means nothing to a first-time reader")
row("māna", "mạn", "Sự tự cao, so sánh mình với người khác.", why="added: single syllable, opaque")
row("anusaya", "tùy miên", "Khuynh hướng xấu tiềm ẩn trong tâm, chờ dịp để sinh khởi.", why="unsure: added; opaque, 9 uses in lists")
row("pariyuṭṭhāna", "triền", "Sự vây phủ của phiền não khi nó đã khởi lên trong tâm.", why="unsure: added; opaque, 9 uses in lists")
row("animitta", "vô tướng", "“Vô tướng” là không có dấu hiệu; ở đây là tên gọi của một loại quả siêu thế.", why="unsure: added; opaque name of the fruition")
row("aññātāvindriya", "tri cụ tri quyền", "Năng lực hiểu biết của người đã biết trọn vẹn, tức của bậc A-la-hán.", why="added: means nothing to a first-time reader")
row("niddesa", "xiển minh", "Phần giải thích chi tiết.", why="unsure: added (approved A1 term); occurs only in closing title lines in pi-1", title=True)
row("pasāda", "tịnh sắc", "Phần vật chất trong suốt, nhạy bén ở giác quan, nhờ đó giác quan nhận được đối tượng.", why="added: means nothing to a first-time reader")
row("kabaḷīkāra āhāra", "đoàn thực", "Thức ăn được ăn từng miếng, tức thức ăn vật chất.", why="added: means nothing to a first-time reader")
row("samaṅgī", "tề toàn", "Có đầy đủ, đang có.", why="unsure: added; opaque, 8 uses")


def main():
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

    out = []
    for r in R:
        rx = re.compile(r"(?<![\w-])" + r["rx"] + r"(?![\w-])" if not r["rx"].startswith("(?") else r["rx"], re.I)
        excl = re.compile(r["excl"], re.I) if r["excl"] else None
        start = order[r["start"]] if r["start"] else -1
        hit = None
        for pos, bid, ln, t in lines:
            if pos < start:
                continue
            if is_title(t) and not r["title"]:
                continue
            for m in rx.finditer(t):
                if excl:
                    win = t[max(0, m.start() - 20):m.end() + 20]
                    # exclusion only if the excluded phrase overlaps the match
                    bad = False
                    for e in excl.finditer(win):
                        a = max(0, m.start() - 20) + e.start()
                        b = max(0, m.start() - 20) + e.end()
                        if a < m.end() and b > m.start():
                            bad = True
                    if bad:
                        continue
                hit = (pos, m.start(), bid, ln, t, m)
                break
            if hit:
                break
        if not hit:
            print("NOT FOUND:", r["pali"], r["term"])
            continue
        pos, off, bid, ln, t, m = hit
        a = max(0, m.start() - 40)
        ex = ("…" if a else "") + t[a:m.start()] + "«" + m.group(0) + "»" + t[m.end():m.end() + 40] + ("…" if m.end() + 40 < len(t) else "")
        out.append((pos, off, r, bid, ln, ex, is_title(t)))
    out.sort(key=lambda x: (x[0], x[1]))
    with open(HERE + "footnotes-vi.tsv", "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, delimiter="\t", lineterminator="\n", quoting=csv.QUOTE_MINIMAL)
        w.writerow(["n", "pali", "term_vi", "first_block", "first_line_excerpt", "footnote_vi", "hindi_counterpart", "why"])
        for i, (pos, off, r, bid, ln, ex, tl) in enumerate(out, 1):
            why = r["why"] + ("; first use is a closing title line" if tl and "title" not in r["why"] else "")
            w.writerow([i, r["pali"], r["term"], bid, ex, nfc(r["fn"]), r["hi"], why])
    bad = [r for r in R if re.search("[\u2013\u2014]", r["fn"])]
    print(len(out), "rows written;", "dash in notes:", len(bad))


if __name__ == "__main__":
    main()
