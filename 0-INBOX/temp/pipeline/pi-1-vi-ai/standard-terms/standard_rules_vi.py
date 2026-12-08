"""Standard Buddhist terms (approved 2026-12-04) for the pi-1 Vietnamese plain track: the rule set.

Shared by apply_standard_tb.py (Step A, termbase renderings; Pāli = the headword) and apply_standard_vi.py
(Step B, the rails chapter files; Pāli = the aligned Pāli line). Source of the terms:
0-INBOX/temp/pipeline/vi-standard-terms/standard-terms-proposed.tsv (column «proposed») and APPROVED.md there.

A rule = (rid, pali, old, new, rx). It fires on a Vietnamese string only if the Pāli regex `pali` (case-insensitive)
matches the Pāli string (variant brackets stripped). `old` is matched as a whole word sequence (no letter right before
or after); rx=True means `old` is a regex. Rules run longest `old` first; a capitalised twin is made for every plain
rule that starts with a lower-case letter. Text inside [...] (variant readings) is never touched.
Only Buddhist technical terms are in these rules; the frame words of our renderings stay.
"""
import re

R = []  # (rid, pali, old, new, rx)


def r(rid, pali, old, new, rx=False):
    R.append((rid, pali, old, new, rx))


def many(rid, pali, pairs):
    for o, n in pairs:
        r(rid, pali, o, n)


# ----------------------------------------------------------------------------------------------- dhamma
D = r"dhamm"
many("dhamma", D, [
    ("sự tìm hiểu các hiện tượng", "trạch pháp"),
    ("chi phần giác ngộ là sự tìm hiểu các hiện tượng", "trạch pháp giác chi"),
    ("lĩnh vực đối tượng của ý", "pháp xứ"), ("yếu tố đối tượng của ý", "pháp giới"),
    ("đối tượng của ý", "pháp"),
    ("hiện tượng", "pháp"),
])
r("dhammasangani", r"dhammasaṅgaṇ", "Liệt kê các hiện tượng", "Bộ Pháp Tụ")
r("dhammasangani", r"dhammasaṅgaṇ", "Bộ “Liệt kê các hiện tượng”", "Bộ Pháp Tụ")
r("dhammavicaya", r"vicay", "chi phần giác ngộ là sự tìm hiểu", "trạch pháp giác chi")

# ----------------------------------------------------------------------------------------------- rūpa
RU = r"rūp"
many("rupa", RU, [
    ("thuộc cõi không hình sắc", "vô sắc giới"), ("cõi không hình sắc", "vô sắc giới"),
    ("thuộc cõi hình sắc", "sắc giới"), ("cõi hình sắc", "sắc giới"),
    ("tầng thiền không hình sắc", "thiền vô sắc"),
    ("khối vật chất", "sắc uẩn"), ("lĩnh vực hình sắc", "sắc xứ"), ("yếu tố hình sắc", "sắc giới"),
    ("sự lão hóa của vật chất", "sắc lão"), ("sự liên tục của vật chất", "sắc tương tục"),
    ("sự tăng trưởng của vật chất", "sắc sinh"), ("sự nhẹ nhàng của vật chất", "sắc khinh"),
    ("sự mềm mại của vật chất", "sắc nhu"), ("sự dễ vận dụng của vật chất", "sắc thích dụng"),
    ("tính vô thường của vật chất", "sắc vô thường"),
    ("phi vật chất", "phi sắc"), ("không hình sắc", "vô sắc"),
    ("thuộc vật chất", "sắc"),
    ("Phần vật chất", "Sắc"), ("phần vật chất", "sắc"),
    ("vật chất", "sắc"), ("hình sắc", "sắc"),
])
r("nama", r"nām", "Phần tinh thần", "Danh")
r("nama", r"nām", "phần tinh thần và vật chất", "danh sắc")
r("nama", r"nām", "phần tinh thần", "danh")
r("kama", r"kāmāvacar", "thuộc cõi dục lạc", "dục giới")
r("kama", r"kāmāvacar", "cõi dục lạc", "dục giới")

# ----------------------------------------------------------------------------------------------- feeling
VE = r"vedan"
many("vedana", VE, [
    ("cảm giác không khó chịu cũng không dễ chịu", "phi khổ phi lạc thọ"),
    ("cảm giác dễ chịu", "lạc thọ"), ("cảm giác khó chịu", "khổ thọ"),
    ("khối cảm giác", "thọ uẩn"),
    ("sự chấm dứt tri giác và cảm giác", "diệt thọ tưởng"),
    ("cảm giác", "thọ"),
])
r("adukkhamasukha", r"adukkhamasukh", "không khó chịu cũng không dễ chịu", "phi khổ phi lạc")
SU = r"sukh"
many("sukha", SU, [
    ("cách thực hành dễ dàng và sự hiểu biết trực tiếp nhanh chóng", "hành dị đắc cấp"),
    ("cách thực hành dễ dàng và sự hiểu biết trực tiếp chậm chạp", "hành dị đắc trì"),
    ("cách thực hành dễ dàng", "hành dị"),
    ("sự dễ chịu trong tâm", "lạc trong tâm"), ("sự dễ chịu nơi thân", "lạc nơi thân"),
    ("sự dễ chịu", "lạc"), ("hạnh phúc", "lạc"),
])
# plain «pleasant» of a tangible / of speech (sukhasamphassa, kaṇṇasukha) stays
r("sukha", SU, r"(?<!thì )dễ chịu(?! với tai)", "lạc", rx=True)
DU = r"dukkh"
many("dukkha", DU, [
    ("cách thực hành khó khăn và sự hiểu biết trực tiếp chậm chạp", "hành nan đắc trì"),
    ("cách thực hành khó khăn và sự hiểu biết trực tiếp nhanh chóng", "hành nan đắc cấp"),
    ("cách thực hành khó khăn", "hành nan"),
    ("sự khó chịu trong tâm", "khổ trong tâm"), ("sự khó chịu nơi thân", "khổ nơi thân"),
    ("sự thật về khổ đau", "khổ đế"),
    ("sự chấm dứt khổ đau", "khổ diệt"), ("sự phát sinh của khổ đau", "khổ tập"),
    ("khối khổ đau", "khổ uẩn"),
    ("sự khó chịu", "khổ"), ("khổ đau", "khổ"),
])
r("dukkha", DU, r"(?<!thì )khó chịu", "khổ", rx=True)  # «khi tiếp xúc thì khó chịu» (dukkhasamphassa) stays
r("abhinna", r"dandhābhiññ", "sự hiểu biết trực tiếp chậm chạp", "đắc trì")
r("abhinna", r"khippābhiññ", "sự hiểu biết trực tiếp nhanh chóng", "đắc cấp")
r("somanassa", r"somanass", "niềm vui", "hỷ thọ")
r("domanassa", r"domanass", "nỗi buồn", "ưu")
r("upekkha", r"upekkh", "sự bình thản", "xả")
r("piti", r"pīt", "sự hân hoan", "hỷ")

# --------------------------------------------------------------------------------------------- sahagata / sampayutta
SA = r"sahagat"
for o, n in [("niềm vui", "hỷ thọ"), ("sự bình thản", "xả"), ("sự tham lam", "tham"), ("sự xao động", "trạo cử"),
             ("sự hoài nghi", "hoài nghi"), ("sự hân hoan", "hỷ"), ("hạnh phúc", "lạc"), ("lòng từ ái", "từ"),
             ("lòng trắc ẩn", "bi"), ("niềm vui đồng cảm", "tùy hỷ"), ("sự khó chịu", "khổ"), ("sự dễ chịu", "lạc"),
             ("nỗi buồn", "ưu"), ("…", "…")]:
    r("sahagata", SA, f"không có {o} đi kèm", f"không câu hành với {n}")
    r("sahagata", SA, f"có {o} đi kèm", f"câu hành với {n}")
r("sahagata", SA, r"có (tri giác về [^,.;–]{1,60}?) đi kèm", r"câu hành với \1", rx=True)
r("sahagata", SA, "đi kèm", "câu hành")
r("sampayutta", r"vippayut", "không gắn liền", "bất tương ưng")
r("sampayutta", r"sampayut", "gắn liền", "tương ưng")

# ----------------------------------------------------------------------------------------------- aggregates
KH = r"khandh"
many("khandha", KH, [
    ("khối tri giác", "tưởng uẩn"), ("khối tạo tác", "hành uẩn"), ("khối thức", "thức uẩn"),
    ("khối", "uẩn"),
])
SN = r"saññ"
many("sanna", SN, [
    ("không phải có tri giác cũng không phải không tri giác", "phi tưởng phi phi tưởng"),
    ("không phải tri giác cũng không phải không tri giác", "phi tưởng phi phi tưởng"),
    ("tri giác", "tưởng"),
])
SK = r"saṅkhār"
many("sankhara", SK, [("các sự tạo tác", "các hành"), ("sự tạo tác", "hành"), ("tạo tác", "hành")])
r("sasankharika", r"saṅkhār", "có sự thúc đẩy", "hữu trợ")
r("sasankharika", r"saṅkhār", "không có sự thúc đẩy", "vô trợ")

# ----------------------------------------------------------------------------------------------- sense organs, objects
ORG = [("mắt", "nhãn", r"cakkhu|cakkhā"), ("tai", "nhĩ", r"sot[aāei]|sotā|sotena"), ("mũi", "tỷ", r"ghān"),
       ("lưỡi", "thiệt", r"jivh"), ("thân", "thân", r"kāy")]
for o, n, g in ORG:
    r("organ", g, f"yếu tố thức qua {o}", f"{n} thức giới")
    r("organ", g, f"sự tiếp xúc của yếu tố thức qua {o}", f"xúc của {n} thức giới")
    r("organ", g, f"thức qua {o}", f"{n} thức")
    r("organ", g, f"sự tiếp xúc của {o}", f"{n} xúc")
    r("organ", g, f"lĩnh vực {o}", f"{n} xứ")
    r("organ", g, f"yếu tố {o}", f"{n} giới")
    r("organ", g, f"năng lực {o}", f"{n} quyền")
    if o != "thân":
        r("organ", g, o, n)
r("cetosamphassa", r"cetosamphass", "sự tiếp xúc của tâm", "ý xúc")
OBJ = [("âm thanh", "thanh", r"sadd"), ("vật xúc chạm", "xúc", r"phoṭṭhabb"), ("vị", "vị", r"ras")]
for o, n, g in OBJ:
    r("object", g, f"lĩnh vực {o}", f"{n} xứ")
    r("object", g, f"yếu tố {o}", f"{n} giới")
    if o != n:
        r("object", g, o, n)
r("gandha", r"gandh", "lĩnh vực mùi", "hương xứ")
r("gandha", r"gandh", "yếu tố mùi", "hương giới")
r("gandha", r"gandh", r"mùi(?! (thơm|hôi|rễ|lõi|vỏ|lá|hoa|trái|tanh|ôi))", "hương", rx=True)
r("mano", r"man[oāi]", "lĩnh vực ý", "ý xứ")
r("mano", r"man[oāi]", "yếu tố ý thức", "ý thức giới")
r("mano", r"man[oāi]", "yếu tố ý", "ý giới")
r("mano", r"man[oāi]", "năng lực ý", "ý quyền")
r("phassa", r"phass", "sự tiếp xúc", "xúc")
r("phassa", r"samphasso\b", r"(?<!khi )tiếp xúc", "xúc", rx=True)  # «khi tiếp xúc thì …» stays

# ----------------------------------------------------------------------------------------------- bases, elements, faculties, powers
AY = r"āyatan"
many("ayatana", AY, [
    ("sáu lĩnh vực nhận biết", "lục nhập"), ("lĩnh vực thứ sáu", "lục nhập"),
    ("lĩnh vực không gian vô tận", "không vô biên xứ"), ("lĩnh vực thức vô tận", "thức vô biên xứ"),
    ("lĩnh vực không có gì cả", "vô sở hữu xứ"),
    ("lĩnh vực phi tưởng phi phi tưởng", "phi tưởng phi phi tưởng xứ"),
    ("lĩnh vực chế ngự", "thắng xứ"),
    ("lĩnh vực nhận biết", "xứ"),
])
r("ayatana", AY, r"lĩnh vực(?! của các học thuyết)", "xứ", rx=True)
r("ayatana", AY, "lĩnh vực … vô tận", "không vô biên xứ")
DH = r"dhāt"
many("dhatu", DH, [
    ("yếu tố đất", "địa giới"), ("yếu tố nước", "thủy giới"), ("yếu tố lửa", "hỏa giới"), ("yếu tố gió", "phong giới"),
    ("yếu tố không gian", "hư không giới"), ("yếu tố không do điều kiện tạo thành", "vô vi giới"),
])
r("dhatu", DH, r"yếu tố(?! (cơ bản|chủ đạo|đồng hành))", "giới", rx=True)
IN = r"indriy"
for o, n in [("niềm tin", "tín"), ("tinh tấn", "tinh tấn"), ("tỉnh thức", "niệm"), ("định tâm", "định"),
             ("trí tuệ", "tuệ"), ("niềm vui", "hỷ"), ("sống", "mạng"), ("bình thản", "xả"), ("dễ chịu", "lạc"),
             ("khó chịu", "khổ"), ("nỗi buồn", "ưu"), ("nữ tính", "nữ"), ("nam tính", "nam"),
             ("biết được điều chưa từng biết", "tri vị tri"), ("hiểu biết trọn vẹn", "tri dĩ tri"),
             ("của người đã hiểu biết trọn vẹn", "tri cụ tri")]:
    r("indriya", IN, f"năng lực {o}", f"{n} quyền")
r("indriya", IN, "năng lực", "quyền")
r("indriya", r"aññātāv", "năng lực của người đã hiểu biết trọn vẹn", "tri cụ tri quyền")
BA = r"bal"
for o, n in [("niềm tin", "tín"), ("tinh tấn", "tinh tấn"), ("tỉnh thức", "niệm"), ("định tâm", "định"),
             ("trí tuệ", "tuệ"), ("biết hổ thẹn", "tàm"), ("biết ghê sợ tội lỗi", "quý"),
             ("không biết hổ thẹn", "vô tàm"), ("không biết ghê sợ tội lỗi", "vô quý")]:
    r("bala", BA, f"sức mạnh {o}", f"{n} lực")
r("bala", BA, "sức mạnh", "lực")
r("mahabhuta", r"bhūt", "yếu tố cơ bản", "đại hiển")
r("adhipati", r"adhipat|ādhipat", "yếu tố chủ đạo", "trưởng")
r("upada", r"upādā", "phái sinh", "y sinh")
r("pasada", r"pasād", "chất nhạy cảm", "tịnh sắc")
r("pasada", r"pasād", "lòng tin trong sáng", "tịnh tín")
r("cetasika", r"cetasik", "yếu tố đồng hành với tâm", "tâm sở")
r("cetasika", r"cetasik", "đồng hành với tâm", "tâm sở")

# ----------------------------------------------------------------------------------------------- mind factors
many("vitakka-vicara", r"vitakk|vicār", [
    ("có sự hướng tâm và sự duy trì tâm", "hữu tầm hữu tứ"),
    ("không có sự hướng tâm, chỉ có sự duy trì tâm", "vô tầm hữu tứ"),
    ("không có sự hướng tâm chỉ có sự duy trì tâm", "vô tầm hữu tứ"),
    ("không có sự hướng tâm cũng không có sự duy trì tâm", "vô tầm vô tứ"),
])
r("vitakka", r"vitakk", "sự hướng tâm đến dục lạc", "dục tầm")
r("vitakka", r"vitakk", "sự hướng tâm", "tầm")
r("vicara", r"vicār", "sự duy trì tâm", "tứ")
r("sati", r"sati|sato|satin|satī", "tỉnh thức đúng đắn", "chánh niệm")
r("sati", r"sati|sato|satin|satī", "sự mất tỉnh thức", "thất niệm")
r("sati", r"sati|sato|satin|satī", "sự thiết lập tỉnh thức", "niệm xứ")
r("sati", r"sati|sato|satin|satī", "sự tỉnh thức", "niệm")
r("sampajanna", r"sampajañ|sampajān", "sự hiểu biết rõ ràng", "tỉnh giác")
r("sampajanna", r"sampajañ|sampajān", "hiểu biết rõ ràng", "tỉnh giác")
r("samatha", r"samath", "sự tĩnh lặng", "chỉ")
r("vipassana", r"vipassan", "sự thấu suốt", "quán")
r("paggaha", r"paggāh", "sự dốc sức", "sách tấn")
r("avikkhepa", r"avikkhep", "sự không tán loạn", "bất tán loạn")
many("roots", r"lobh|dos|moh|abhijjh|byāpād", [])
r("alobha", r"alobh", "sự không tham lam", "vô tham")
r("adosa", r"ados", "sự không sân hận", "vô sân")
r("amoha", r"amoh", "sự không si mê", "vô si")
r("abhijjha", r"abhijjh", "sự không thèm muốn", "vô tham ác")
r("abhijjha", r"abhijjh", "sự thèm muốn", "tham ác")
r("byapada", r"byāpād", "sự không ác ý", "vô sân độc")
r("byapada", r"byāpād", "sự ác ý", "sân độc")
r("byapada", r"byāpād", "ác ý", "sân độc")
r("lobha", r"lobh", "sự tham lam", "tham")
r("dosa", r"dos", "sự sân hận", "sân")
r("moha", r"moh", "sự si mê", "si")
r("hiri", r"hiri|hirī|ahirik", "sự không biết hổ thẹn", "vô tàm")
r("hiri", r"hiri|hirī|ahirik", "không biết hổ thẹn", "vô tàm")
r("hiri", r"hiri|hirī", "sự biết hổ thẹn", "tàm")
r("ottappa", r"ottapp", "sự không biết ghê sợ tội lỗi", "vô quý")
r("ottappa", r"ottapp", "không biết ghê sợ tội lỗi", "vô quý")
r("ottappa", r"ottapp", "sự biết ghê sợ tội lỗi", "quý")
for o, n in [("an tịnh", "khinh an"), ("nhẹ nhàng", "khinh"), ("mềm mại", "nhu"), ("dễ vận dụng", "thích dụng")]:
    g = {"an tịnh": r"passaddh", "nhẹ nhàng": r"lahut", "mềm mại": r"mudut", "dễ vận dụng": r"kammañña"}[o]
    r("kaya-citta", g, f"sự {o} của thân tinh thần", f"thân {n}")
    r("kaya-citta", g, f"sự {o} của tâm", f"tâm {n}")
    r("kaya-citta", g, f"sự không {o}", f"sự không {n}")
    r("kaya-citta", g, f"sự {o}", n)
r("cetana", r"cetan", "chủ ý của ý", "ý tư")
r("cetana", r"cetan", "chủ ý", "tư")
r("nana", r"saccānulomik", "hiểu biết thuận theo sự thật", "trí đế thuận")
r("annana", r"aññāṇ", r"sự không biết(?! (đủ|tiết độ|hổ thẹn|ghê sợ))", "vô tri", rx=True)
r("nana", r"ñāṇ", "không gắn liền với hiểu biết", "bất tương ưng với trí")
r("nana", r"ñāṇ", "gắn liền với hiểu biết", "tương ưng với trí")
r("nana", r"ñāṇ", r"hiểu biết(?! (trực tiếp|rõ ràng|trọn vẹn|chân thật))", "trí", rx=True)
r("panna", r"paññ", "trí tuệ", "tuệ")
r("samadhi", r"samādh", "định tâm đúng đắn", "chánh định")
r("samadhi", r"samādh", "định tâm sai lầm", "tà định")
r("samadhi", r"samādh", "sự định tâm", "định")
r("samadhi", r"samādh", "định tâm", "định")
r("saddha", r"saddh|assaddh", "niềm tin", "tín")
r("viriya", r"vīriy|viriy", "sự tinh tấn", "tinh tấn")
r("chanda", r"chand", "ý muốn dục lạc", "tham dục")
r("chanda", r"chand", "ý muốn", "dục")
r("kamaraga", r"kāmarāg", "sự tham đắm dục lạc", "dục ái")
r("kamaraga", r"kāmarāg", "tham đắm dục lạc", "dục ái")
r("raga", r"rāg", "sự tham đắm", "ái")
r("raga", r"rāg", "tham đắm", "ái")
r("tanha", r"kāmataṇh", "khao khát dục lạc", "dục ái")
r("tanha", r"bhavataṇh", "khao khát được hiện hữu", "hữu ái")
r("tanha", r"vibhavataṇh", "khao khát không còn hiện hữu", "ly hữu ái")
r("tanha", r"taṇh", "khao khát", "ái")
r("marana", r"maraṇ", "sự chết", "tử")
r("bhava", r"bhav", "quan điểm về sự hiện hữu", "hữu kiến")
r("bhava", r"bhav", "quan điểm về sự không hiện hữu", "ly hữu kiến")
r("bhava", r"bhav", "ô nhiễm hiện hữu", "hữu lậu")
r("bhava", r"bhav", "sự hiện hữu", "hữu")
r("bhava", r"bhavarāg", "sự tham đắm hiện hữu", "hữu ái")
r("bhava", r"bhavarāg", "tham đắm hiện hữu", "hữu ái")
r("bhava", r"bhavacchand|bhavachand", "ý muốn hiện hữu", "hữu dục")
r("mettā", r"mett", "khởi lòng từ ái", "khởi lòng từ")  # «sự khởi từ» would read as «starting from»
r("mettā", r"mett", "lòng từ ái", "từ")
r("karuṇā", r"karuṇ", "lòng trắc ẩn", "bi")
r("muditā", r"mudit", "niềm vui đồng cảm", "tùy hỷ")
r("issa", r"iss", "sự ganh tị", "tật đố")
r("issa", r"iss", "ganh tị", "tật đố")
r("macchariya", r"macchar", "sự keo kiệt", "lận sắt")
r("macchariya", r"macchar", "keo kiệt", "lận sắt")
r("mana", r"mān|maññ", "sự kiêu mạn", "mạn")
r("mana", r"mān|maññ", "kiêu mạn", "mạn")
r("uddhacca", r"uddhacc", "xao động và hối tiếc", "trạo hối")
r("uddhacca", r"uddhacc", "sự xao động", "trạo cử")
r("uddhacca", r"uddhacc", "xao động", "trạo cử")
r("kukkucca", r"kukkucc", "sự hối tiếc", "hối")
r("kukkucca", r"kukkucc", "hối tiếc", "hối")
r("thina", r"thin", "uể oải và đờ đẫn", "hôn trầm thụy miên")
r("thina", r"thin", "sự uể oải", "hôn trầm")
r("thina", r"thin", "uể oải", "hôn trầm")
r("middha", r"middh", "sự đờ đẫn", "thụy miên")
r("middha", r"middh", "đờ đẫn", "thụy miên")
r("vicikiccha", r"vicikicch", "sự hoài nghi", "hoài nghi")
r("kankha", r"kaṅkhā\b", "sự nghi ngờ", "nghi")
r("anusaya", r"[aā]nusay", "khuynh hướng tiềm ẩn vô minh", "vô minh tùy miên")
r("anusaya", r"[aā]nusay", "khuynh hướng tiềm ẩn", "tùy miên")
r("pariyutthana", r"pariyuṭṭhān", "sự ám ảnh", "triền")
r("patigha", r"paṭigh", "sự ác cảm", "phẫn nhuế")
r("patigha", r"paṭigh", "ác cảm", "phẫn nhuế")

# ----------------------------------------------------------------------------------------------- views, wrong/right
DI = r"diṭṭh"
many("ditthi", DI, [
    ("sự mắc kẹt trong các quan điểm", "tà kiến"),
    ("quan điểm về sự trường tồn", "thường kiến"), ("quan điểm về sự đoạn diệt", "đoạn kiến"),
    ("quan điểm về tự ngã", "thân kiến"),
    ("quan điểm đúng đắn", "chánh kiến"), ("quan điểm sai lầm", "tà kiến"),
    ("sự hiểu sai lệch dưới dạng quan điểm", "kiến khinh thị"),
    ("ô nhiễm quan điểm", "kiến lậu"), ("sự bám víu vào quan điểm", "kiến thủ"),
    ("xiềng xích quan điểm", "kiến kiết sử"),
    ("quan điểm", "kiến"),
])
many("micchā-sammā", r"micch|sammā|sammap", [
    ("tư duy sai lầm", "tà tư duy"), ("nỗ lực sai lầm", "tà tinh tấn"), ("sinh kế sai lầm", "tà mạng"),
    ("lời nói sai lầm", "tà ngữ"), ("hành động sai lầm", "tà nghiệp"),
    ("tư duy đúng đắn", "chánh tư duy"), ("lời nói đúng đắn", "chánh ngữ"), ("hành động đúng đắn", "chánh nghiệp"),
    ("sinh kế đúng đắn", "chánh mạng"),
])
r("sammappadhana", r"sammappadhān", "nỗ lực đúng đắn", "chánh cần")
r("sammavayama", r"sammāvāyām", "nỗ lực đúng đắn", "chánh tinh tấn")
r("vayama", r"vāyām", r"(?<!“Và )sự nỗ lực(?! của người có)", "tinh tấn", rx=True)  # the quoted mātikā item «Và sự nỗ lực của người có kiến tương xứng» (padhāna) stays as in 1-M2-138
r("niyata", r"micchattaniyat", "cố định theo hướng sai lầm", "tà cho quả nhất định")
r("niyata", r"sammattaniyat", "cố định theo hướng đúng đắn", "chánh cho quả nhất định")
r("niyata", r"niyat", "không cố định", "bất định")
r("niyata", r"niyat", "cố định", "nhất định")

# ----------------------------------------------------------------------------------------------- jhāna, path, fruit
JH = r"jhān|jhāyi|āruppa|samāpatt|catutth|paṭham|dutiy|tatiy|pañcam"
many("jhana", r"jhān", [
    ("tầng thiền thứ nhất", "sơ thiền"), ("tầng thiền thứ hai", "nhị thiền"), ("tầng thiền thứ ba", "tam thiền"),
    ("tầng thiền thứ tư", "tứ thiền"), ("tầng thiền thứ năm", "ngũ thiền"),
    ("tầng thiền", "thiền"),
])
r("samapatti", r"samāpatt", "các thành tựu thiền", "nhập thiền")
r("samapatti", r"samāpatt", "thành tựu thiền", "nhập thiền")
r("kasina", r"pathavīkasiṇ", "đề mục bao trùm là đất", "địa biến xứ")
r("kasina", r"āpokasiṇ", "đề mục bao trùm là nước", "thủy biến xứ")
r("kasina", r"tejokasiṇ", "đề mục bao trùm là lửa", "hỏa biến xứ")
r("kasina", r"vāyokasiṇ", "đề mục bao trùm là gió", "phong biến xứ")
r("kasina", r"kasiṇ", "đề mục bao trùm", "biến xứ")
r("vimokkha", r"vimokkh", "sự giải thoát", "giải thoát")
r("vimutti", r"vimutti", "sự giải thoát", "giải thoát")
r("sunnata", r"suññat", "tính chất trống rỗng", "tánh không")
r("sunnata", r"suññat", "sự trống rỗng", "tánh không")
r("animitta", r"animitt", "tính chất không có dấu hiệu", "vô tướng")
r("appanihita", r"appaṇihit", "tính chất không mong cầu", "vô nguyện")
r("appanihita", r"appaṇihit", "sự không mong cầu", "vô nguyện")
MG = r"magg"
many("magga", MG, [
    ("con đường dẫn đến tái sinh", "đường lối dẫn đến tái sinh"),
    ("con đường gồm năm chi phần", "ngũ chi đạo"), ("con đường gồm bốn chi phần", "tứ chi đạo"),
    ("con đường gồm ba chi phần", "tam chi đạo"), ("con đường gồm tám chi phần", "bát chi đạo"),
    ("con đường gồm hai chi phần", "nhị chi đạo"),
    ("chi phần của con đường", "đạo chi"), ("con đường cao quý", "thánh đạo"),
])
r("magga", MG, r"con đường(?! lệch lạc)", "đạo", rx=True)
r("bojjhanga", r"bojjhaṅg", "chi phần giác ngộ là định tâm", "định giác chi")
r("bojjhanga", r"bojjhaṅg", "chi phần giác ngộ là sự tinh tấn", "tinh tấn giác chi")
r("bojjhanga", r"bojjhaṅg", "chi phần giác ngộ là sự tỉnh thức", "niệm giác chi")
r("bojjhanga", r"bojjhaṅg", "chi phần giác ngộ là sự hân hoan", "hỷ giác chi")
r("bojjhanga", r"bojjhaṅg", "chi phần giác ngộ là sự an tịnh", "khinh an giác chi")
r("bojjhanga", r"bojjhaṅg", "chi phần giác ngộ là sự bình thản", "xả giác chi")
r("bojjhanga", r"bojjhaṅg", "chi phần giác ngộ", "giác chi")
r("iddhipada", r"iddhipād", "nền tảng thần thông", "như ý túc")
r("phala", r"phal", "thành quả của đời sống sa-môn", "quả sa-môn")
r("phala", r"phal", "thành quả", "quả")
r("ariya", r"ariy", "sự thật cao quý", "thánh đế")
r("ariya", r"ariy", "cao quý", "thánh")
r("sacca", r"sacc", r"(?<!là )sự thật", "đế", rx=True)
r("lokuttara", r"lokuttar", "vượt thế gian", "siêu thế")
r("lokiya", r"lokiy", "thuộc thế gian", "hiệp thế")
r("pariyapanna", r"pariyāpann", "không nằm trong các cõi tồn tại", "bất liên quan luân hồi")
r("pariyapanna", r"pariyāpann", "nằm trong các cõi tồn tại", "liên quan luân hồi")
r("niyyanika", r"niyyānik", "không dẫn đến giải thoát", "phi nhân xuất luân hồi")
r("niyyanika", r"niyyānik", "dẫn đến giải thoát", "nhân xuất luân hồi")
r("acaya", r"ācay|apacay", "không dẫn đến sự tích lũy cũng không dẫn đến sự giảm trừ",
  "phi nhân sinh tử phi nhân đến Niết-bàn")
r("acaya", r"ācay", "dẫn đến sự tích lũy", "nhân sinh tử")
r("apacaya", r"apacay", "dẫn đến sự giảm trừ", "nhân đến Niết-bàn")
r("sekkha", r"sekkh", "không thuộc về người còn đang tu học cũng không thuộc về người đã hoàn tất tu học",
  "phi hữu học phi vô học")
r("sekkha", r"asekkh", "thuộc về người đã hoàn tất tu học", "vô học")
r("sekkha", r"sekkh", "thuộc về người còn đang tu học", "hữu học")
r("pahatabba", r"dassanena", "sự thấy chân lý", "sơ đạo")
r("pahatabba", r"bhāvanāya", "dứt bỏ bằng sự tu tập", "đoạn trừ bằng ba đạo cao")
r("pahatabba", r"pahātabb|pahān", "dứt bỏ", "đoạn trừ")

# ----------------------------------------------------------------------------------------------- roots, objects, defilement groups
HE = r"hetu|hetū"
many("hetu", HE, [
    ("gốc rễ", "nhân"),
])
r("hetu", HE, r"không có gốc rễ(?! nào)", "vô nhân", rx=True)  # «không có gốc rễ nào cần …» -> «không có nhân nào …»
MU = r"mūl"
many("mula", MU, [("gốc rễ không xác định về mặt đạo đức", "vô ký căn"), ("gốc rễ bất thiện", "bất thiện căn"),
                  ("gốc rễ thiện", "thiện căn"), ("gốc rễ", "căn")])
AR = r"ārammaṇ|ārabbh"
many("arammana", AR, [
    ("không có đối tượng", "vô cảnh"),
    ("đối tượng", "cảnh"),
])
# āsava, saṃyojana, gantha, ogha, yoga, nīvaraṇa, upādāna, kilesa, parāmāsa
GROUPS = [
    ("asava", r"āsav", "ô nhiễm", "lậu", [("dục lạc", "dục"), ("vô minh", "vô minh")]),
    ("samyojana", r"saṃyojan", "xiềng xích", "kiết sử",
     [("tham đắm dục lạc", "dục ái"), ("ác cảm", "phẫn nhuế"), ("kiêu mạn", "mạn"), ("hoài nghi", "hoài nghi"),
      ("hiểu sai lệch về giới hạnh và nghi thức", "giới cấm thủ"), ("tham đắm hiện hữu", "hữu ái"),
      ("ganh tị", "tật đố"), ("keo kiệt", "lận sắt"), ("vô minh", "vô minh"), ("tham đắm", "ái"),
      ("hiểu sai lệch", "khinh thị")]),
    ("ogha", r"ogh", "dòng lũ", "bộc lưu", [("dục lạc", "dục"), ("hiện hữu", "hữu"), ("quan điểm", "kiến"), ("vô minh", "vô minh")]),
    ("yoga", r"yog", "ách", "ách", [("dục lạc", "dục"), ("hiện hữu", "hữu"), ("quan điểm", "kiến"), ("vô minh", "vô minh")]),
    ("nivarana", r"nīvaraṇ", "chướng ngại", "cái",
     [("ý muốn dục lạc", "tham dục"), ("ác ý", "sân độc"), ("uể oải và đờ đẫn", "hôn trầm thụy miên"),
      ("xao động và hối tiếc", "trạo hối"), ("hoài nghi", "hoài nghi"), ("vô minh", "vô minh"),
      ("hối tiếc", "hối"), ("xao động", "trạo cử")]),
]
for rid, g, head_o, head_n, mods in GROUPS:
    for mo, mn in mods:
        r(rid, g, f"{head_o} {mo}", f"{mn} {head_n}")
    r(rid, g, f"là đối tượng của {head_o}", f"là cảnh {head_n}")
    r(rid, g, f"không phải là đối tượng của {head_o}", f"phi cảnh {head_n}")
    r(rid, g, f"đối tượng của {head_o}", f"cảnh {head_n}")
    if head_o != head_n:
        r(rid, g, head_o, head_n)
r("asava", r"āsav", "hiện tượng là cảnh lậu", "pháp cảnh lậu")
r("gantha", r"ganth", "nút thắt của thân bằng", "thân phược bằng")
r("gantha", r"ganth", "nút thắt của thân", "thân phược")
r("gantha", r"ganth", "không phải là đối tượng của nút thắt", "phi cảnh phược")
r("gantha", r"ganth", "đối tượng của nút thắt", "cảnh phược")
r("gantha", r"ganth", "nút thắt", "phược")
UP = r"upādān|upādāniy|upādiṇṇ|upādinn"
many("upadana", UP, [
    ("không do nghiệp tạo ra và không phải là đối tượng của sự bám víu", "phi do thủ phi cảnh thủ"),
    ("không do nghiệp tạo ra nhưng là đối tượng của sự bám víu", "phi do thủ cảnh thủ"),
    ("do nghiệp tạo ra và là đối tượng của sự bám víu", "do thủ cảnh thủ"),
    ("sự bám víu vào dục lạc", "dục thủ"), ("sự bám víu vào quan điểm", "kiến thủ"),
    ("sự bám víu vào giới hạnh và nghi thức", "giới cấm thủ"),
    ("sự bám víu vào học thuyết về tự ngã", "ngã chấp thủ"),
    ("không phải là đối tượng của sự bám víu", "phi cảnh thủ"),
    ("đối tượng của sự bám víu", "cảnh thủ"),
    ("sự bám víu", "thủ"),
])
r("upadinna", r"upādiṇṇ|upādinn", "không do nghiệp tạo ra", "phi do thủ")
r("upadinna", r"upādiṇṇ|upādinn", "do nghiệp tạo ra", "do thủ")
KI = r"kiles|saṃkiliṭṭh|saṃkilesik"
many("kilesa", KI, [
    ("bị phiền não làm vẩn đục và là đối tượng của phiền não", "phiền toái cảnh phiền não"),
    ("không bị phiền não làm vẩn đục nhưng là đối tượng của phiền não", "phi phiền toái cảnh phiền não"),
    ("không bị phiền não làm vẩn đục và không phải là đối tượng của phiền não", "phi phiền toái phi cảnh phiền não"),
    ("không bị phiền não làm vẩn đục", "phi phiền toái"), ("bị phiền não làm vẩn đục", "phiền toái"),
    ("không phải là đối tượng của phiền não", "phi cảnh phiền não"),
    ("đối tượng của phiền não", "cảnh phiền não"),
])
PA = r"parāmās|parāmaṭṭh"
many("paramasa", PA, [
    ("sự hiểu sai lệch về giới hạnh và nghi thức", "giới cấm thủ"),
    ("hiểu sai lệch về giới hạnh và nghi thức", "giới cấm thủ"),
    ("không bị sự hiểu sai lệch nắm giữ", "phi cảnh khinh thị"),
    ("sự hiểu sai lệch", "khinh thị"), ("hiểu sai lệch", "khinh thị"),
])
r("paramasa", PA, r"(?<!\S )bị sự hiểu sai lệch nắm giữ", "cảnh khinh thị", rx=True)  # termbase citation form
# in a sentence the passive «bị … nắm giữ» needs the copula with the noun term
r("paramasa", PA, r"(?<=\S )bị sự hiểu sai lệch nắm giữ", "là cảnh khinh thị", rx=True)

# ----------------------------------------------------------------------------------------------- triad/dyad adjectives
many("vipaka", r"vipāk", [
    ("không phải là quả của nghiệp cũng không có khả năng sinh ra quả", "phi dị thục quả phi dị thục nhân"),
    ("có khả năng sinh ra quả", "dị thục nhân"),
    ("quả nghiệp lớn", "đại dị thục quả"),
])
# «kusalassa kammassa katattā upacitattā vipākaṃ»: the kamma was done and stored, not the result, so «nghiệp» stays
r("vipaka", r"vipāk", "quả của nghiệp thiện thuộc cõi dục lạc đã được tạo và tích lũy",
  "dị thục quả của nghiệp thiện dục giới đã được tạo và tích lũy")
r("vipaka", r"vipāk", "quả của nghiệp bất thiện đã được tạo và tích lũy",
  "dị thục quả của nghiệp bất thiện đã được tạo và tích lũy")
r("vipaka", r"vipāk", r"(?<!dị thục )quả của nghiệp thiện", "dị thục quả thiện", rx=True)
r("vipaka", r"vipāk", r"(?<!dị thục )quả của nghiệp bất thiện", "dị thục quả bất thiện", rx=True)
r("vipaka", r"vipāk", r"(?<!dị thục )quả của nghiệp", "dị thục quả", rx=True)
# the regex rules above get no capitalised twin: line-initial forms
r("vipaka", r"vipāk", "Quả của nghiệp thiện", "Dị thục quả thiện")
r("vipaka", r"vipāk", "Quả của nghiệp bất thiện", "Dị thục quả bất thiện")
r("vipaka", r"vipāk", "Quả của nghiệp", "Dị thục quả")
r("abyakata", r"abyākat|byākat", "không xác định về mặt đạo đức", "vô ký")
r("kiriya", r"kiriy", "mang tính chức năng", "duy tác")
r("ekaggata", r"ekaggat", "sự nhất tâm", "nhất tâm")
r("kiriya", r"kiriyato|kiriyesu|kiriyābyākat", "chức năng", "duy tác")
r("mahaggata", r"mahaggat", "rộng lớn", "đáo đại")
r("paritta", r"paritt", "hạn hẹp", "hy thiểu")
r("appamana", r"appamāṇ", "không thể đo lường", "vô lượng")
r("hina", r"hīn", "thấp kém", "ty hạ")
r("panita", r"paṇīt", "ưu việt", "tinh lương")
r("atita", r"atīt", "thuộc quá khứ", "quá khứ")
r("anagata", r"anāgat", "thuộc tương lai", "vị lai")
r("paccuppanna", r"paccuppann", "thuộc hiện tại", "hiện tại")
r("ajjhattika", r"ajjhattik", "thuộc phần bên trong", "nội")
r("bahira", r"bāhir", "thuộc phần bên ngoài", "ngoại")
r("ajjhatta", r"ajjhatt(?!aṃ (sampasādan|arūpa|rūpa))", "ở nơi bản thân và bên ngoài bản thân", "nội phần và ngoại phần")
r("ajjhatta", r"ajjhatt(?!aṃ (sampasādan|arūpa|rūpa))", "ở nơi bản thân", "nội phần")
r("ajjhatta", r"ajjhatt(?!aṃ (sampasādan|arūpa|rūpa))", "nơi bản thân", "nội phần")
r("bahiddha", r"bahiddh(?!ā rūpāni)", "ở bên ngoài bản thân", "ngoại phần")
r("bahiddha", r"bahiddh(?!ā rūpāni)", "bên ngoài bản thân", "ngoại phần")
r("sanidassana", r"sanidassan|anidassan|paṭigh", "thấy được và có tính va chạm", "hữu kiến hữu đối chiếu")
r("sanidassana", r"anidassan", "không thấy được nhưng có tính va chạm", "vô kiến hữu đối chiếu")
r("sanidassana", r"anidassan", "không thấy được và không có tính va chạm", "vô kiến vô đối chiếu")
r("sanidassana", r"anidassan", "không thấy được", "vô kiến")
r("sanidassana", r"sanidassan", "thấy được", "hữu kiến")
r("patigha", r"sappaṭigh|appaṭigh", "không có tính va chạm", "vô đối chiếu")
r("patigha", r"sappaṭigh", "có tính va chạm", "hữu đối chiếu")
r("vinnatti", r"viññatt", "sự biểu lộ bằng thân", "thân biểu tri")
r("vinnatti", r"viññatt", "sự biểu lộ bằng lời nói", "khẩu biểu tri")
r("vinnatti", r"viññatt", "sự biểu lộ", "biểu tri")
r("ahara", r"kabaḷīkār", "thức ăn trong vai trò dưỡng chất", "đoàn thực")
r("ahara", r"āhār", "dưỡng chất", "thực")
r("sankhata", r"saṅkhat", "không do điều kiện tạo thành", "vô vi")
r("sankhata", r"saṅkhat", "do điều kiện tạo thành", "hữu vi")
r("paccaya", r"appaccay", "không có điều kiện", "vô duyên")
r("paccaya", r"sappaccay", "có điều kiện", "hữu duyên")
r("paticcasamuppanna", r"paṭiccasamuppann", "sinh khởi tùy thuộc vào điều kiện", "duyên sinh")
r("paticcasamuppada", r"paṭiccasamuppād", "sự sinh khởi tùy thuộc vào điều kiện", "duyên khởi")
r("idappaccayata", r"idappaccayat", "quy luật tùy thuộc vào điều kiện", "quy luật tùy thuộc vào duyên")
r("kamma", r"kāyakamm", "nghiệp bằng thân", "thân nghiệp")
r("kamma", r"vacīkamm", "nghiệp bằng lời nói", "khẩu nghiệp")
r("kamma", r"manokamm", "nghiệp bằng ý", "ý nghiệp")
r("duccarita", r"duccarit", "hành vi xấu bằng thân", "thân ác hạnh")
r("duccarita", r"duccarit", "hành vi xấu bằng lời nói", "khẩu ác hạnh")
r("duccarita", r"duccarit", "hành vi xấu bằng ý", "ý ác hạnh")
r("duccarita", r"duccarit", "hành vi xấu", "ác hạnh")
r("uppanna", r"(?<!an)uppannā dhammā|dhammā uppannā", "đã sinh khởi", "sinh tồn")
r("uppanna", r"anuppannā(?!\w)", "chưa sinh khởi", "phi sinh tồn")  # not the sammappadhāna formula (anuppannānaṃ)
r("uppanna", r"uppādino", "sẽ sinh khởi", "sẽ sinh")
r("jati", r"jāti", "sự sinh", "sinh")
r("jara", r"jarā", "sự lão hóa và sự chết", "lão tử")
r("jara", r"jarā\b|jarābhibhūt", "sự lão hóa", "lão")
r("soka", r"sok", "sự sầu muộn", "sầu")
r("parideva", r"paridev", "sự than khóc", "bi")
r("upayasa", r"upāyās", "sự tuyệt vọng", "não")
r("apaya", r"apāy", "cõi khổ", "khổ cảnh")
r("brahmacariya", r"brahmacariy", "đời sống tu hành trong sạch", "phạm hạnh")
r("sila", r"sīlasampad", "sự thành tựu về giới hạnh", "đầy đủ giới")
r("sila", r"sīlavipatt", "sự suy đồi về giới hạnh", "giới lụy")
r("ditthivipatti", r"diṭṭhivipatt", "sự suy đồi về quan điểm", "kiến lụy")
r("sila", r"sīl", "giới hạnh", "giới")
r("puthujjana", r"puthujjan", "người phàm phu", "phàm phu")
r("sappurisa", r"sappuris", "người chân chính", "chân nhân")
r("satthar", r"satthar", "Bậc Đạo Sư", "Bậc Giáo Chủ")
r("dovacassata", r"dovacass", "sự khó dạy bảo", "nan giáo")
r("papamittata", r"pāpamitt", "sự kết bạn với người xấu", "ác hữu")
r("kalyanamittata", r"kalyāṇamitt", "sự kết bạn với người tốt", "thiện hữu")
r("guttadvarata", r"guttadvār", "sự phòng hộ cửa các giác quan", "thu thúc môn quyền")
r("guttadvarata", r"guttadvār", "sự không phòng hộ cửa các giác quan", "sự không thu thúc môn quyền")
r("mattannuta", r"mattaññ", "sự biết tiết độ trong ăn uống", "tri độ thực")
r("mattannuta", r"mattaññ", "sự không biết tiết độ trong ăn uống", "sự không tri độ thực")
r("bhikkhu", r"bhikkhu", "vị tỳ-khưu", "vị tỳ-khưu")
r("matika", r"mātik", "Ma trận", "Mẫu đề")
r("tika", r"tika", "bộ ba", "tam đề")
r("tika", r"tika", "Bộ ba", "Tam đề")
r("duka", r"duka", "bộ đôi xen giữa nhỏ", "nhị đề đỉnh")
r("duka", r"duka", "bộ đôi xen giữa lớn", "nhị đề đại")
r("duka", r"duka", "bộ đôi cuối", "nhị đề yêu bối")
r("duka", r"duka", "bộ đôi theo kinh", "nhị đề kinh")
r("duka", r"duka", "bộ đôi", "nhị đề")
r("gocchaka", r"gocchak", "Nhóm về", "Chùm")
r("homage", r"arahato sammāsambuddhassa", "bậc A-la-hán, bậc Tự Giác Ngộ Hoàn Toàn", "bậc Ứng Cúng, bậc Chánh Biến Tri")

# ----------------------------------------------------------------------------------------------- one formula
r("ps-formula", r"Avijjāpaccayā saṅkhārā", "làm điều kiện cho", "làm duyên cho")
r("ps-formula", r"Avijjāpaccayā saṅkhārā", "như vậy là sự phát sinh của toàn bộ khổ uẩn này",
  "như vậy là tập khởi của toàn bộ khổ uẩn này")


# ----------------------------------------------------------------------------------------------- hand rules for lines whose Pāli term is implied
# mātikā (b)/(c) items: the Pāli line gives only the adjective, «dhammā» is understood from the (a) item
r("dhamma", r"^\((?:Ka|Kha|Ga)\)", "những hiện tượng", "những pháp")
# «Niyogā anāgatārammaṇā natthi»: dhammā understood
r("dhamma", r"^Niyogā", "hiện tượng", "pháp")
# «Tehi dhammehi ye dhammā sāsavā …»: the object-of-āsava etc. (sāsava = cảnh lậu)
r("arammana", r"Tehi dhammehi ye dhammā", "là đối tượng của các hiện tượng ấy", "là cảnh của các pháp ấy")
# ṭhānakusalatā: «hetū paccayā uppādāya»
r("hetu-paccaya", r"hetū (na )?paccayā", "là nguyên nhân, là điều kiện cho", "là nhân, là duyên cho")
r("hetu-paccaya", r"hetū (na )?paccayā", "không phải là nguyên nhân, không phải là điều kiện cho",
  "không phải là nhân, không phải là duyên cho")
# heading Upādābhājanīyaṃ (rūpa understood)
r("rupa", r"Upādābhājan", "vật chất phái sinh", "sắc y sinh")


# ============================================================================================== engine
LOOK = re.compile(r"\(\?<?[=!](?:[^()]|\([^()]*\))*\)")


def sort_len(o, rx):
    """length used for the longest-first order; for a regex the lookarounds do not count"""
    return len(LOOK.sub("", o)) if rx else len(o)


def _variants():
    out = []
    for rid, p, o, n, rx in R:
        out.append((rid, p, o, n, rx))
        if o and o[0].islower() and o[0].upper() != o[0] and n[:1].isalpha():
            out.append((rid, p, o[0].upper() + o[1:], n[0].upper() + n[1:], rx))
    return out


def compiled():
    seen, out = set(), []
    for rid, p, o, n, rx in _variants():
        key = (p, o)
        if key in seen:
            continue
        seen.add(key)
        if o == n:
            continue
        pat = re.compile(r"(?<!\w)(?:" + (o if rx else re.escape(o)) + r")(?!\w)")
        out.append((rid, re.compile(p, re.I), pat, n, rx, o))
    out.sort(key=lambda t: -sort_len(t[5], t[4]))
    return out


BRK = re.compile(r"(\[[^\]]*\])")
BID = re.compile(r"(\s*\^[\w-]+\s*)$")


def apply(pali, vi, rules, log=None):
    """apply the rules to one Vietnamese string; pali = aligned Pāli string. Returns new string."""
    pg = BRK.sub(" ", pali)
    m = BID.search(vi)
    tail = m.group(1) if m else ""
    body = vi[: len(vi) - len(tail)] if tail else vi
    parts = BRK.split(body)
    for rid, pr, pat, new, rx, old in rules:
        if not pr.search(pg):
            continue
        for i in range(0, len(parts), 2):  # even = outside brackets
            s = parts[i]
            if not pat.search(s):
                continue
            s2, k = pat.subn(new if rx else new.replace("\\", "\\\\"), s)
            if k and s2 != s:
                if log is not None:
                    log.append((rid, old, new, k))
                parts[i] = s2
    return "".join(parts) + tail
