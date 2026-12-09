"""Standard Buddhist terms (approved 2026-12-04) for the pi-4 Vietnamese plain track: the rule set.

pi-4: copied from pi-3-vi-ai/standard-terms/standard_rules_vi.py (read only), with the pi-4 (Puggalapaññatti)
additions in the section «pi-4 additions» before the engine (person types, the noble persons, the five non-returners,
the dhutaṅga, the nine aṅga, the Buddha epithets, the defilement dyads); a few gates of the shared rules are narrowed
for pi-4 (marked «pi-4:»). The pi-3 header follows.

Copied from pi-2-vi-ai/standard-terms/standard_rules_vi.py (= the approved pi-1 rule set plus the pi-2 additions, so
that pi-3 gets the same forms as pi-1 and pi-2 for the same Pāli terms), with the pi-3 (Dhātukathā) additions in the
section «pi-3 additions» at the end (method words saṅgaha / asaṅgaha «yếu hiệp / bất yếu hiệp», sampayoga /
vippayoga «tương ưng / bất tương ưng» (list column «proposed»), sabhāga / visabhāga «đồng / bất đồng», the title).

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
R_POST = []  # pi-2: rules that run after all of R (they match the new terms R has just written)


def r(rid, pali, old, new, rx=False):
    R.append((rid, pali, old, new, rx))


def rp(rid, pali, old, new, rx=False):
    R_POST.append((rid, pali, old, new, rx))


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
RU = r"^(?!.*sarūpavacch)(?=.*rūp)"  # pi-4: the calf «cùng hình sắc» (sarūpavacchā) stays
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
SU = r"^(?!.*sukhasamphass)(?=.*sukh)"  # pi-4: the Kāsi cloth simile (sukhasamphassa line) keeps the plain words
many("sukha", SU, [
    ("cách thực hành dễ dàng và sự hiểu biết trực tiếp nhanh chóng", "hành dị đắc cấp"),
    ("cách thực hành dễ dàng và sự hiểu biết trực tiếp chậm chạp", "hành dị đắc trì"),
    ("cách thực hành dễ dàng", "hành dị"),
    ("sự dễ chịu trong tâm", "lạc trong tâm"), ("sự dễ chịu nơi thân", "lạc nơi thân"),
    ("sự dễ chịu", "lạc"), ("hạnh phúc", "lạc"),
])
# plain «pleasant» of a tangible / of speech (sukhasamphassa, kaṇṇasukha) stays
r("sukha", SU, r"(?<!thì )dễ chịu(?! với tai)", "lạc", rx=True)
DU = r"^(?!.*dukkhasamphass)(?=.*dukkh)"  # pi-4: the hemp cloth simile (dukkhasamphassa line) keeps the plain words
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
r("upekkha", r"(?<!ajjh)upekkh", "sự bình thản", "xả")  # pi-4: ajjhupekkhitabbo «nhìn với sự bình thản» stays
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
r("sahagata", r"arūpasahagat", "đi kèm với cái không có hình sắc", "câu hành với vô sắc")  # pi-4 rūpa- / arūpasahagatā samāpatti
r("sahagata", SA, "đi kèm", "câu hành")
r("sampayutta", r"vippayut", "không gắn liền", "bất tương ưng")
r("sampayutta", r"sampayut", "gắn liền", "tương ưng")

# ----------------------------------------------------------------------------------------------- aggregates
KH = r"^(?!.*bhogakkhandh)(?=.*khandh)"  # pi-4: bhogakkhandha «khối tài sản» stays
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
r("khandha", r"sīlakkhandh", "khối giới hạnh cao quý", "thánh giới uẩn")  # pi-4 ariya sīlakkhandha
r("khandha", r"sīlakkhandh", "khối giới hạnh", "giới uẩn")
r("khandha", r"samādhikkhandh", "khối định tâm", "định uẩn")
r("khandha", r"paññākkhandh", "khối trí tuệ", "tuệ uẩn")
r("sasankharika", r"saṅkhār(?!aparinibb|ena)", "có sự thúc đẩy", "hữu trợ")  # pi-4: not the non-returners' sa-/asaṅkhārena
r("sasankharika", r"saṅkhār(?!aparinibb|ena)", "không có sự thúc đẩy", "vô trợ")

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
    if o == "mắt":  # pi-4: the blind / one-eyed / two-eyed persons, «người có mắt», «mắt người» (dibbacakkhu) stay
        r("organ", r"^(?!.*(?:\bandh|ekacakkh|dvicakkh|cakkhum|atikkantamānusak))(?=.*(?:cakkhu|cakkhā))", o, n)
    elif o != "thân":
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
r("ayatana", AY, r"lĩnh vực(?! của các học thuyết| học thuật)", "xứ", rx=True)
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
r("cetana", r"cetan(?!ābhabb)", "chủ ý của ý", "ý tư")  # pi-4: cetanābhabbo line, «luôn hướng chủ ý» is the verb anusañceteti
r("cetana", r"cetan(?!ābhabb)", "chủ ý", "tư")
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
r("kukkucca", r"kukkucc(?!āy)", "sự hối tiếc", "hối")  # pi-4: the verb kukkuccāyati stays
r("kukkucca", r"kukkucc(?!āy)", "hối tiếc", "hối")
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
r("phala", r"phal(?!ūpajīv)", "thành quả", "quả")  # pi-4: uṭṭhāna- / puññaphalūpajīvī «thành quả của công sức / phước» (ordinary fruit) stays
r("ariya", r"ariy", "sự thật cao quý", "thánh đế")
r("ariya", r"ariy", "cao quý", "thánh")
r("sacca", r"sacc(?!avād|asandh)", r"(?<!là )sự thật", "đế", rx=True)  # pi-4: saccavādī saccasandho «nói sự thật» stays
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
                  ("gốc rễ thiện", "thiện căn")])
r("mula", MU, r"gốc rễ(?! của tranh cãi)", "căn", rx=True)  # pi-2: vivādamūla «gốc rễ của tranh cãi» is not a root term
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
r("hina", r"hīnappaṇīt", "thấp kém", "ty hạ")  # pi-4: only the dhamma pair; hīnādhimutta, hīnāyāvattati, the beings «thấp kém, ưu việt» stay
r("panita", r"hīnappaṇīt", "ưu việt", "tinh lương")
r("atita", r"atīt", "thuộc quá khứ", "quá khứ")
r("anagata", r"[aā]nāgat", "thuộc tương lai", "vị lai")  # pi-2: also atītānāgata-
r("paccuppanna", r"paccuppann", "thuộc hiện tại", "hiện tại")
r("ajjhattika", r"ajjhattik", "thuộc phần bên trong", "nội")
r("bahira", r"bāhir", "thuộc phần bên ngoài", "ngoại")
r("ajjhatta", r"ajjhatt(?!aṃ (sampasādan|arūpa|rūpa|cetosamath|anavajjasukh|abyāsekasukh|vūpasantacitt))", "ở nơi bản thân và bên ngoài bản thân", "nội phần và ngoại phần")
r("ajjhatta", r"ajjhatt(?!aṃ (sampasādan|arūpa|rūpa|cetosamath|anavajjasukh|abyāsekasukh|vūpasantacitt))", "ở nơi bản thân", "nội phần")
r("ajjhatta", r"ajjhatt(?!aṃ (sampasādan|arūpa|rūpa|cetosamath|anavajjasukh|abyāsekasukh|vūpasantacitt))", "nơi bản thân", "nội phần")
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
# pi-2: the anuppannā rule of pi-1 is replaced by the TRI rules below (it also hit the plain definition strings)  # not the sammappadhāna formula (anuppannānaṃ)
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


# ============================================================================================== pi-2 additions
# (pi-2 Vibhaṅga wording; same Pāli gate rule; each old string is our pi-2 wording before this pass)
# --- dependent origination (ch6) and conditions
r("paccaya", r"paccay", "làm điều kiện", "làm duyên")
r("paccaya", r"paccay", "điều kiện", "duyên")
r("salayatana", r"chaṭṭhāyatan|saḷāyatan", "lĩnh vực nhận biết thứ sáu", "lục nhập")
r("ps-formula", r"dukkhakkhandhassa samudayo", "sự phát sinh của toàn bộ khổ uẩn này", "tập khởi của toàn bộ khổ uẩn này")
r("ps-formula", r"dukkhakkhandhassa samudayo", "sự phát sinh của toàn bộ khối khổ đau này", "tập khởi của toàn bộ khổ uẩn này")
r("abhisankhara", r"apuññābhisaṅkhār", "sự tạo tác không thuộc về phước", "phi phước hành")
r("abhisankhara", r"(?<!a)puññābhisaṅkhār", "sự tạo tác thuộc về phước", "phước hành")
r("abhisankhara", r"āneñjābhisaṅkhār", "sự tạo tác dẫn đến trạng thái bất động", "bất động hành")
r("sankhara", r"kāyasaṅkhār", "sự tạo tác bằng thân", "thân hành")
r("sankhara", r"vacīsaṅkhār", "sự tạo tác bằng lời nói", "khẩu hành")
r("sankhara", r"cittasaṅkhār", "sự tạo tác bằng tâm", "tâm hành")
r("bhava", r"kammabhav", "sự hiện hữu dưới dạng nghiệp", "nghiệp hữu")
r("bhava", r"upapattibhav", "sự hiện hữu dưới dạng tái sinh", "sinh hữu")
r("bhava", r"kāmabhav", "sự hiện hữu ở cõi dục lạc", "dục hữu")
r("bhava", r"(?<!a)rūpabhav", "sự hiện hữu ở cõi hình sắc", "sắc hữu")
r("bhava", r"arūpabhav", "sự hiện hữu ở cõi không hình sắc", "vô sắc hữu")
r("bhava", r"nevasaññānāsaññābhav", "sự hiện hữu không phải có tri giác cũng không phải không có tri giác",
  "phi tưởng phi phi tưởng hữu")
r("bhava", r"asaññābhav", "sự hiện hữu không có tri giác", "vô tưởng hữu")
r("bhava", r"(?<![aā])saññābhav", "sự hiện hữu có tri giác", "tưởng hữu")
r("bhava", r"ekavokār", "sự hiện hữu gồm một khối", "nhất uẩn hữu")
r("bhava", r"catuvokār", "sự hiện hữu gồm bốn khối", "tứ uẩn hữu")
r("bhava", r"pañcavokār", "sự hiện hữu gồm năm khối", "ngũ uẩn hữu")
r("adhimokkha", r"adhimokkh|adhimucc", "sự quyết định", "thắng giải")
r("sampayutta", r"sampayut", "sự gắn liền", "tương ưng")
r("annamanna", r"aññamañña", "sự tương hỗ", "hỗ tương")

# --- truths (ch4 and the ñāṇa / paṭisambhidā strings)
SC = r"sacc"
many("sacca", SC, [
    ("sự thật cao quý về khổ đau", "khổ thánh đế"),
    ("sự thật cao quý về sự phát sinh của khổ đau", "khổ tập thánh đế"),
    ("sự thật cao quý về sự chấm dứt khổ đau", "khổ diệt thánh đế"),
    ("sự thật cao quý về cách thực hành dẫn đến sự chấm dứt khổ đau", "khổ diệt tiến hành thánh đế"),
    ("sự thật về sự phát sinh", "tập đế"), ("sự thật về sự chấm dứt", "diệt đế"),
    ("sự thật về con đường", "đạo đế"),
])
# the name of the fourth truth (nominative; the oblique «… dukkhanirodhagāminiyā paṭipadāya ñāṇaṃ / aññāṇaṃ» strings
# keep pi-1's «cách thực hành dẫn đến khổ diệt», as pi-1 1-1061)
r("dukkhanirodhagamini", r"dukkhanirodhagāminī paṭipadā(?!y)|dukkhanirodhagāminipaṭipad",
  "cách thực hành dẫn đến sự chấm dứt khổ đau", "khổ diệt tiến hành")
r("samudaya", r"samuday", "sự phát sinh của khổ đau", "khổ tập")
# dependent-origination truths in the ñāṇa / paṭisambhidā strings: «X tập», «X diệt» as pi-1 «khổ tập / khổ diệt»
for x in ["lão tử", "sinh", "hữu", "thủ", "ái", "thọ", "xúc", "lục nhập", "danh sắc", "thức", "hành"]:
    rp("samudaya", r"samudaye(?:petaṃ)? ?ñāṇ|samudayaṃ", f"sự phát sinh của {x}", f"{x} tập")
    rp("samudaya", r"samudaye(?:petaṃ)? ?ñāṇ|samudayaṃ", f"sự phát sinh của các {x}", f"{x} tập")
    rp("nirodha", r"nirodhe(?:petaṃ)? ?ñāṇ|nirodhagāmin|nirodhaṃ", f"sự chấm dứt {x}", f"{x} diệt")
    rp("nirodha", r"nirodhe(?:petaṃ)? ?ñāṇ|nirodhagāmin|nirodhaṃ", f"sự chấm dứt các {x}", f"{x} diệt")
# --- ñāṇa: «sự hiểu biết» (the bare «hiểu biết» rule of pi-1 left «sự trí»)
r("nana", r"ñāṇ", r"sự hiểu biết(?! (trực tiếp|rõ ràng|trọn vẹn|chân thật|thông suốt))", "trí", rx=True)
r("nana", r"ñāṇ", r"Sự hiểu biết(?! (trực tiếp|rõ ràng|trọn vẹn|chân thật|thông suốt))", "Trí", rx=True)
r("hetu", r"(?<![a-zāīūṃ])hetu(?!k)|hetū", "nguyên nhân", "nhân")
# --- paṭisambhidā (ch15)
PS = r"paṭisambhid"
many("patisambhida", PS, [
    ("hiểu biết thông suốt về ý nghĩa", "nghĩa vô ngại giải"),
    ("hiểu biết thông suốt về các hiện tượng", "pháp vô ngại giải"),
    ("hiểu biết thông suốt về cách diễn đạt", "từ vô ngại giải"),
    ("hiểu biết thông suốt về tài ứng đáp", "biện vô ngại giải"),
    ("các loại hiểu biết thông suốt", "các vô ngại giải"),
    ("loại hiểu biết thông suốt", "vô ngại giải"),
    ("hiểu biết thông suốt", "vô ngại giải"),
])
# the nine aṅgas of the teaching (ch15 ^2-724)
r("anga", r"geyyaṃ veyyākaraṇaṃ", "kinh, văn xuôi xen kệ, lời giải thích, kệ, lời cảm hứng, lời đã được nói như vậy, "
  "chuyện tiền thân, chuyện kỳ diệu chưa từng có, lời vấn đáp",
  "khế kinh, trùng tụng, ký thuyết, phúng tụng, tự thuyết, như thị ngữ, bản sinh, vị tằng hữu, phương quảng")
# --- headings and titles
r("bhajaniya", r"bhājanīy", "Phân tích theo", "Phân theo")
r("panhapucchaka", r"pañhāpucchak", "Phần hỏi đáp", "Phần vấn đáp")
r("vibhanga", r"vibhaṅgapāḷi|vibhaṅgapakaraṇ|^vibhaṅgo niṭṭhito", "Bộ “Phân tích các hiện tượng”", "Bộ Phân Tích")
r("vibhanga", r"vibhaṅgapāḷi|vibhaṅgapakaraṇ", "Phân tích các hiện tượng", "Bộ Phân Tích")
r("vedana", r"saññāvedayit", "sự chấm dứt tri giác và cảm giác", "diệt thọ tưởng")
r("pahatabba", r"^(?!.*bhogakkhandhaṃ pahāya)(?=.*(?:pahīy|pahīn|pahāy))", "dứt bỏ", "đoạn trừ")  # pi-4: leaving wealth / relatives stays


# --- uppanna triad: the «siyā uppannā / anuppannā / uppādino» answers (pi-1 5-atthakatha «đôi khi sinh tồn …»);
# the plain definition strings («… anuppannā asamuppannā …», sammappadhāna «anuppannā pāpakā») keep their words
TRI = r"(?<![a-zā])(?:an)?uppannā(?=[,\"”]| na vattabb| siyā| paññā| ceva)|siyā (?:an)?uppann"
r("uppanna", TRI, "chưa sinh khởi", "phi sinh tồn")
r("uppanna", TRI, "đã sinh khởi", "sinh tồn")
r("uppanna", TRI + r"|uppādin", "sẽ sinh khởi", "sẽ sinh")
# --- elements (ch3, ch17, ch18): Sino-Vietnamese order «X giới» (the pi-1 rule alone gave «giới X»)
DH2 = r"dhāt"
many("dhatu", DH2, [
    ("yếu tố thức", "thức giới"), ("yếu tố dễ chịu", "lạc giới"), ("yếu tố khó chịu", "khổ giới"),
    ("yếu tố niềm vui", "hỷ giới"), ("yếu tố nỗi buồn", "ưu giới"), ("yếu tố bình thản", "xả giới"),
    ("yếu tố vô minh", "vô minh giới"), ("yếu tố dục lạc", "dục giới"), ("yếu tố ác ý", "sân độc giới"),
    ("yếu tố hãm hại", "hại giới"), ("yếu tố từ bỏ", "ly dục giới"), ("yếu tố không ác ý", "vô sân độc giới"),
    ("yếu tố không hãm hại", "vô hại giới"),
])
r("kama", r"kāmadhāt|kāmabhav|kāmalok", "cõi dục lạc", "dục giới")
# --- moments, beings, requisites
r("khana", r"khaṇ", "khoảnh khắc", "sát-na")
r("manussa", r"manuss", "loài người", "nhân loại")
r("civara", r"cīvar", "y phục", "y")
r("senasana", r"cīvarapiṇḍapātasenāsan|senāsanahetu|cīvaraṃ piṇḍapātaṃ senāsanaṃ|senāsanamaṇḍan", "chỗ ở", "sàng tọa")
r("pindapata", r"piṇḍapāt", "đồ ăn khất thực", "vật thực khất thực")
r("upasaka", r"upāsak", "nam cư sĩ", "ưu-bà-tắc")
r("upasaka", r"upāsik", "nữ cư sĩ", "ưu-bà-di")
r("phassa", r"phass", "loại tiếp xúc", "loại xúc")
# --- jhāna-chapter sīla formula (ch12)
r("patimokkha", r"pātimokkh", "bộ giới luật căn bản", "giới bổn")
r("sikkhapada", r"sikkhāpad", "điều tu học", "học giới")
r("sekkha", r"sekkh", "không phải còn đang tu học cũng không phải đã hoàn tất tu học", "phi hữu học phi vô học")
r("sekkha", r"sekkh", "tỳ-khưu còn đang tu học", "tỳ-khưu hữu học")
r("sekkha", r"sekkh", "tỳ-khưu đã hoàn tất tu học", "tỳ-khưu vô học")
r("saddha", r"assaddh", "sự thiếu niềm tin", "bất tín")
r("saddha", r"assaddh", "không có niềm tin", "bất tín")
# pi-4: santuṭṭhitā (the abstract noun, «santuṭṭhitā mattaññutā») keeps «sự (không) biết đủ» as the live pi-1 text
r("santutthita", r"santuṭṭh(?!itā)", "sự không biết đủ", "sự không tri túc")
r("santutthita", r"santuṭṭh(?!itā)", "sự biết đủ", "tri túc")
r("sati", r"muṭṭhassacc", "sự mất tỉnh thức", "thất niệm")
# --- sikkhāpada (ch14) and the abstentions; the virati string «ārati virati paṭivirati veramaṇī» keeps pi-1's words
r("veramani", r"(?<!paṭivirati )veramaṇ", "sự kiềm chế", "sự tránh xa")
r("panatipata", r"pāṇātipāt", "việc sát hại sinh mạng", "sát sinh")
r("adinnadana", r"adinnādān", "việc lấy của không được cho", "trộm cắp")
r("kamesumicchacara", r"micchācār", "hành vi sai trái trong các dục lạc", "tà dâm")
r("musavada", r"musāvād", "việc nói dối", "vọng ngữ")
r("pamada", r"pamād", "sự buông thả", "phóng dật")
# --- iddhipāda (ch9)
r("iddhipada", r"iddhipād", "nền tảng thần thông bằng ý muốn", "dục như ý túc")
r("iddhipada", r"iddhipād", "nền tảng thần thông bằng tinh tấn", "tinh tấn như ý túc")
r("iddhipada", r"iddhipād", "nền tảng thần thông bằng tâm", "tâm như ý túc")
r("iddhipada", r"iddhipād", "nền tảng thần thông bằng sự thẩm xét", "thẩm như ý túc")
r("chandasamadhi", r"chandasamādh", "định tâm nhờ ý muốn", "dục định")
r("chandasamadhi", r"vīriyasamādh", "định tâm nhờ tinh tấn", "tinh tấn định")
r("chandasamadhi", r"cittasamādh", "định tâm nhờ tâm", "tâm định")
r("chandasamadhi", r"vīmaṃsāsamādh", "định tâm nhờ sự thẩm xét", "thẩm định")
r("padhanasankhara", r"padhānasaṅkhār", "sự tạo tác bằng nỗ lực", "cần hành")
r("vimamsa", r"vīmaṃs(?!ādhipat)", "sự thẩm xét", "thẩm")  # «vīmaṃsādhipateyya» strings keep pi-1's «sự thẩm xét»
# --- appamaññā (ch13)
AP = r"appamaññ"
many("appamanna", AP, [
    ("Bốn trạng thái không thể đo lường", "Bốn vô lượng"), ("bốn trạng thái không thể đo lường", "bốn vô lượng"),
    ("Ba trạng thái không thể đo lường", "Ba vô lượng"), ("ba trạng thái không thể đo lường", "ba vô lượng"),
    ("các trạng thái không thể đo lường", "tứ vô lượng"), ("trạng thái không thể đo lường", "tứ vô lượng"),
])
CV = r"cetovimutt"
many("cetovimutti", CV, [
    ("sự giải thoát của tâm nhờ lòng từ ái", "từ tâm giải thoát"),
    ("sự giải thoát của tâm nhờ lòng trắc ẩn", "bi tâm giải thoát"),
    ("sự giải thoát của tâm nhờ niềm vui đồng cảm", "tùy hỷ tâm giải thoát"),
    ("sự giải thoát của tâm nhờ sự bình thản", "xả tâm giải thoát"),
    ("sự giải thoát của tâm", "tâm giải thoát"),
])
r("karuna", r"karuṇ", "khởi lòng trắc ẩn", "khởi lòng bi")  # as pi-1 «sự khởi lòng từ»
# --- truths of the paṭisambhidā / satipaṭṭhāna, kilesas (ch17)
r("mada", r"mad[oaā]", "say sưa", "say")
r("mahicchata", r"mahicch", "sự có nhiều tham muốn", "đa dục")
r("lapana", r"lapan", "sự nói ngọt", "sự nói nịnh")
rp("kuhana", r"kuhan", "sự lừa gạt", "sự xảo trá")  # post: after the māyā rule below
r("maya", r"māy", "sự xảo trá", "ngụy kế")
r("satheyya", r"sāṭheyy", "sự gian xảo", "sự khoe khoang")
r("mana", r"mānātimān", "sự kiêu mạn chồng chất", "mạn quá mạn")
r("mana", r"omān", "sự tự ti", "tự khinh")
r("mana", r"adhimān", "sự tự đánh giá quá cao", "tăng thượng mạn")
r("mana", r"micchāmān", "sự kiêu mạn sai lầm", "tà mạn")
r("kodha", r"^(?!.*manopadoso kodho).*kodh", "sự giận dữ", "phẫn nộ")  # the pi-1 dosa string keeps «sự giận dữ»
r("upanaha", r"upanāh", "sự ôm hận", "kiết hận")
r("makkha", r"makkh", "sự gièm pha", "vong ân")
r("palasa", r"paḷās|palās", "sự ganh đua", "ỷ bằng")
r("akkhanti", r"akkhant", "sự không nhẫn nại", "bất nhẫn")
r("kosajja", r"kosajj", "sự lười biếng", "giải đãi")
# vipariyāsaggāha keeps pi-1's «sự nắm giữ điều đảo ngược» (pi-1 1-1007 and the same diṭṭhi strings); the list
# vipariyāsa (cattāro vipariyāsā, ch17) is «điên đảo»
r("vipariyasa", r"vipariyās", r"(?<!giữ )sự đảo ngược", "điên đảo", rx=True)
r("vipariyasa", r"vipariyās", r"(?<!giữ )điều đảo ngược", "điên đảo", rx=True)
r("agati", r"agat", "con đường sai trái", "thiên vị")
r("mala", r"mal", "sự dơ bẩn", "cấu uế")
r("angana", r"aṅgaṇ", "vết nhơ", "uế nhiễm")
r("kasava", r"kasāv", "chất cặn bẩn", "thủy sáp")
r("salla", r"sall", "mũi tên", "tiễn")
r("injita", r"iñjit", "sự dao động", "biến chuyển")
r("phandita", r"(?<!vip)phandit", "sự rung động", "chuyển động")
r("papancita", r"papañcit", "sự suy diễn lan man", "hý luận")
rp("lokadhamma", r"lokadhamm", "pháp thế gian", "thế pháp")
r("kilesavatthu", r"kilesavatth", "chỗ dựa của phiền não", "phiền não tông")


# ---- pi-2 batch 4: planes and beings (ch16, ch18), epithets, ch16-17 lists
r("catumaharajika", r"cātu(?:m)?mahārājik", "Tứ Đại Thiên Vương", "Tứ Thiên Vương")
r("tavatimsa", r"tāvatiṃs", "Ba Mươi Ba", "Đao Lợi")
r("duggati", r"duggat", "cõi xấu", "ác thú")
r("sugati", r"sugat", "cõi tốt lành", "thiện thú")
r("vinipata", r"vinipāt", "nơi đọa lạc", "đọa xứ")
r("tiracchana", r"tiracchān", "loài súc sinh", "bàng sinh")
r("tiracchana", r"tiracchān", "cõi súc sinh", "cõi bàng sinh")
r("gabbhaseyyaka", r"gabbhaseyy", "sinh ra từ bào thai", "thai sinh")
r("iriyapatha", r"iriyāpath", "tư thế", "oai nghi")
r("nibbida", r"nibbid", "sự nhàm chán", "yểm ly")
r("nibbida", r"nibbid", "nhàm chán", "yểm ly")
r("sacchikiriya", r"sacchik", "sự tự mình chứng nghiệm", "tác chứng")
r("sacchikiriya", r"sacchik", "tự mình chứng nghiệm", "tác chứng")
r("sacchikiriya", r"sacchik", "chứng nghiệm", "tác chứng")
r("parinna", r"pariññ|parijān", "hiểu biết trọn vẹn", "biến tri")
# epithets (16-379/380): arahant = Ứng Cúng, sammāsambuddha = Chánh Biến Tri, as the homage line
r("epithet", r"sammāsambuddh", "bậc A-la-hán, Tự Giác Ngộ Hoàn Toàn", "bậc Ứng Cúng, Chánh Biến Tri")
r("cakkavatti", r"cakkavatt", "vua chuyển luân", "chuyển luân thánh vương")
# satipaṭṭhāna formula: anupassī = thường quán (the noun anupassanā «sự quán sát» is not in the list: kept)
r("anupassi", r"anupassī", r"(?<!sự )quán sát", "thường quán", rx=True)
# vatthu as the physical base of the five consciousnesses (16, the one-fold list): vật
r("vatthu", r"(?:uppanna|purejāta|ajjhattika|asambhinna|nānā)vatthuk|viññāṇ\w* vatthu|vatthusmiṃ", "chỗ dựa", "vật")
r("miccha", r"micchāsat", "tỉnh thức sai lầm", "tà niệm")
rp("samudaya", r"dhammānaṃ samudayo", "sự phát sinh của những pháp này", "tập khởi của những pháp này")
r("nirodhasamapatti", r"nirodhasamāpatt", "thiền chấm dứt tri giác và cảm giác", "thiền diệt")
r("nirodhatanha", r"nirodhataṇh", "ái sự chấm dứt", "diệt ái")
rp("vibhavaditthi", r"vibhavadiṭṭh", "kiến về sự không còn hiện hữu", "ly hữu kiến")
rp("bhavaditthi", r"(?<!vi)bhavadiṭṭh", "kiến về sự hiện hữu", "hữu kiến")
r("savaka", r"buddhasāvak|(?<!titthiya)(?<!ariya)sāvak", "đệ tử", "thanh văn")
r("vodana", r"vodān", "sự trong sạch", "dũ tịnh")
r("anantarika", r"ānantarik", "nghiệp có quả không gián đoạn", "nghiệp vô gián")
r("pubbenivasanussati", r"pubbenivāsānussat", "sự nhớ lại các đời sống trước", "túc mạng")
r("cutupapata", r"cutūpapāt", "sự chết và sự tái sinh", "sinh tử")
r("uposatha", r"uposath", "việc hành trì ngày trai giới", "bát quan trai")
r("avarana", r"kammāvaraṇ", "sự ngăn che do nghiệp", "nghiệp chướng")
r("avarana", r"kilesāvaraṇ", "sự ngăn che do phiền não", "phiền não chướng")
r("avarana", r"vipākāvaraṇ", "sự ngăn che do dị thục quả", "dị thục chướng")
r("niyama", r"niyām", "sự cố định", "quyết định")
r("upakkilesa", r"upakkiles", "những thứ làm vẩn đục tâm", "tùy phiền não của tâm")
rp("kammassakata", r"kammassakat", "trí rằng nghiệp là tài sản của chính mình", "trí nghiệp sở")
r("gati", r"gati", "cõi tái sinh", "thú hướng")
r("parihani", r"parihāniy", "dẫn đến suy thoái", "dẫn đến thối thất")
r("sucarita", r"sucarit", "hành vi tốt bằng thân", "thân thiện hạnh")
r("sucarita", r"sucarit", "hành vi tốt bằng lời nói", "khẩu thiện hạnh")
r("sucarita", r"sucarit", "hành vi tốt bằng ý", "ý thiện hạnh")
r("sucarita", r"sucarit", "hành vi tốt", "thiện hạnh")
r("sotapatti", r"sotāpatti", "vào dòng", "dự lưu")
r("sakadagami", r"sakadāgām", "trở lại một lần", "nhất lai")
r("anagami", r"anāgām", "không trở lại", "bất lai")
r("vitakka", r"byāpādavitakk", "tầm đến sân độc", "sân độc tầm")
r("vitakka", r"vihiṃsāvitakk", "tầm đến sự hãm hại", "hại tầm")
r("sanna", r"kāmasaññ", "tưởng về dục lạc", "dục tưởng")
r("sanna", r"byāpādasaññ", "tưởng về sân độc", "sân độc tưởng")
r("sanna", r"vihiṃsāsaññ", "tưởng về sự hãm hại", "hại tưởng")
r("sankappa", r"nekkhammasaṅkapp", "tư duy về sự từ bỏ", "ly dục tư duy")
r("sankappa", r"abyāpādasaṅkapp", "tư duy về vô sân độc", "vô sân độc tư duy")
r("sankappa", r"avihiṃsāsaṅkapp", "tư duy về sự không hãm hại", "vô hại tư duy")
rp("sammuti", r"sammutiñāṇ", "trí theo quy ước", "tục trí")
rp("saccanulomika", r"saccānulomik", "sự trí đế thuận", "trí đế thuận")
rp("sammuti", r"sammutidev", "chư thiên theo quy ước", "chư thiên theo tục")
r("dosa", r"dos", r"(?<!không )sân hận", "sân", rx=True)
r("moha", r"moh", r"(?<!không )si mê", "si", rx=True)


# ---- pi-2 batch 5: leftovers of the scan
r("khandha", r"khandh", "năm khối", "năm uẩn")
rp("upadanakkhandha", r"upādānakkhandh|(?:rūp|vedan|sañ|saṅkhār|viññāṇ)upādān", "uẩn làm đối tượng cho thủ", "thủ uẩn")
rp("kamaguna", r"kāmaguṇ", "đối tượng của dục", "dục lạc")
r("vedana", r"upekkhāsahagat", "cảm giác phi khổ phi lạc", "xả")
# pañhāpucchaka summary lines of ch11/ch12: the Pāli line has no noun (the Vietnamese supplies it)
r("magganga", r"^Sappaccayā\. Saṅkhatā\. Anidassanā", "chi phần của con đường", "đạo chi")
r("jhana", r"^Sappaccayā, saṅkhatā, anidassanā, appaṭighā, arūpā, siyā lokiyā, siyā lokuttarā", "những tầng thiền", "những thiền")


# sammappadhāna definitions (ch8): the sammāvāyāma member of the definition string stays chánh tinh tấn
r("sammavayama", r"sammāvāyāmo vīriyasambojjh", "nỗ lực đúng đắn, chi phần giác ngộ là sự tinh tấn", "chánh tinh tấn, tinh tấn giác chi")


# ---- pi-2 batch 7: Step A leftover check
r("jara", r"jarāpi|jarābhay", "sự lão hóa", "lão")
r("pisuna", r"pisuṇ", "lời nói chia rẽ", "lưỡng thiệt")
r("pharusa", r"pharus", "lời nói thô ác", "ác khẩu")
r("samphappalapa", r"samphappalāp", "việc nói lời phù phiếm", "ỷ ngữ")
r("mutthassati", r"muṭṭhassat", "mất tỉnh thức", "thất niệm")


# 1-689 pañhāpucchaka summary line: the Pāli line has no noun ("Sappaccayā, saṅkhatā.")
r("khandha", r"^Sappaccayā, saṅkhatā\.", "năm khối", "năm uẩn")


r("aguttadvarata", r"aguttadvār", "sự không phòng hộ cửa", "sự không thu thúc môn quyền")


# ============================================================================================== pi-3 additions
# (pi-3 Dhātukathā wording; same Pāli gate rule; each old string is our pi-3 wording before this pass)
# --- saṅgaha / asaṅgaha (list: yếu hiệp / bất yếu hiệp, also saṅgahita / asaṅgahita). «gộp vào» (gather into)
# takes its object directly; «yếu hiệp» takes «với» (as «tương ưng với»): «được yếu hiệp với một uẩn», «bất yếu hiệp
# với bao nhiêu?», «theo cách yếu hiệp với uẩn»; no «với» before «cùng với», «theo», «và», «dựa trên» or punctuation.
# The gate «ye dhammā» covers the chain lines whose saṅgaha words are elided («…pe…»).
SG = r"saṅgah|ye dhammā"
OBJ3 = r"(?= (?:bao nhiêu|một|hai|ba|bốn|năm|sáu|bảy|tám|chín|mười|khối|lĩnh vực|yếu tố|uẩn|xứ|giới)(?!\w))"
# «na kehici khandhehi … saṅgahitā» is negated saṅgahita («không … nào»), not asaṅgahita: the «không» stays
r("sangaha", SG, r"không được gộp vào(?= (?:khối|uẩn|lĩnh vực nhận biết|xứ|yếu tố|giới) nào)", "không được yếu hiệp với",
  rx=True)
r("sangaha", SG, "sự không gộp vào", "bất yếu hiệp")
r("sangaha", SG, "sự gộp vào", "yếu hiệp")
r("sangaha", SG, r"không được gộp vào" + OBJ3, "bất yếu hiệp với", rx=True)
r("sangaha", SG, r"không được gộp vào", "bất yếu hiệp")
r("sangaha", SG, r"gộp vào" + OBJ3, "yếu hiệp với", rx=True)
r("sangaha", SG, r"gộp vào", "yếu hiệp")
r("khandha", r"ye dhammā", "theo cách gộp vào khối", "theo cách yếu hiệp với uẩn")  # chain lines, khandhasaṅgahena elided
# --- sampayoga / vippayoga (list column proposed: tương ưng / bất tương ưng, the family of sampayutta)
r("sampayoga", r"vippayog", "sự không gắn liền", "bất tương ưng")
r("sampayoga", r"sampayog", "sự gắn liền", "tương ưng")
r("sampayutta", r"manena yutt", "kết hợp với ý", "tương ưng với ý")  # verse «dve ca manena yuttā»
# --- lakkhaṇamātikā: sabhāga / visabhāga (list đồng / bất đồng)
r("sabhaga", r"sabhāg", "khác loại", "bất đồng")
r("sabhaga", r"sabhāg", "cùng loại", "đồng")
# --- titles (as pi-1 «Bộ Pháp Tụ», pi-2 «Bộ Phân Tích»; the list: Dhātukathā «Bộ Nguyên Chất Ngữ»)
r("dhatukatha", r"dhātukath", "Bộ “Thảo luận về các yếu tố”", "Bộ Nguyên Chất Ngữ")
r("dhatukatha", r"dhātukath", "“Thảo luận về các yếu tố”", "Bộ Nguyên Chất Ngữ")
r("dhatukatha", r"dhātukath", "Thảo luận về các yếu tố", "Bộ Nguyên Chất Ngữ")
r("dhammasangani", r"dhammasaṅgaṇ", "“Liệt kê các hiện tượng”", "Bộ Pháp Tụ")
r("matika", r"mātik", "ma trận", "mẫu đề")
# --- uppanna triad as the dhamma reference words (pi-1 mātikā «các pháp sinh tồn / phi sinh tồn / sẽ sinh»)
r("uppanna", r"anuppann", "hiện tượng chưa sinh khởi", "pháp phi sinh tồn")
r("uppanna", r"(?<!an)uppann", "hiện tượng đã sinh khởi", "pháp sinh tồn")
r("uppanna", r"uppād", "hiện tượng sẽ sinh khởi", "pháp sẽ sinh")
# --- the eightfold path (list aṭṭhaṅgika magga «bát chi thánh đạo»)
r("magga", r"ariy\w* aṭṭhaṅgik", "con đường cao quý gồm tám chi phần", "bát chi thánh đạo")
# --- members in the summary verses and chains
r("jara", r"jarāy", "sự lão hóa", "lão")
# verse «jarā ca maraṇaṃ»: two items, «và» kept; put first, so that it runs before pi-1's «lão tử» rule
# (same old string, same length: equal-length rules keep their order)
R.insert(0, ("jara", r"jarā ca maraṇ", "sự lão hóa và sự chết", "lão và tử", False))
# counted bases «chahāyatanehi» in the saṅgaha answers («… khối, sáu lĩnh vực nhận biết và …»): «sáu xứ», as «mười xứ»,
# «mười hai xứ»; pi-1's «lục nhập» stays for saḷāyatana itself (same line in 3-65); put first, as above
R.insert(0, ("ayatana", r"chahāyatan|chahi āyatan|cha āyatan",
             r"(?:(?<=khối, )|(?<=uẩn, ))sáu lĩnh vực nhận biết", "sáu xứ", True))
r("marana", r"maccu|jarāmata", "sự chết", "tử")
r("paticcasamuppada", r"paṭicca", "sự sinh khởi tùy thuộc vào điều kiện", "duyên khởi")
r("indriya", r"itthipum", "nữ tính, nam tính", "nữ, nam")  # itthipumaṃ jīvitaṃ = the three faculties, abbreviated
r("indriya", r"jīvitaṃ", "sự sống", "mạng")  # verse jīvitaṃ = jīvitindriya (pi-1 member jīvita «mạng»)
r("tika", r"tike|tikā|tikes", "bộ ba", "tam đề")
r("duka", r"duk", "bộ đôi xen giữa nhỏ", "nhị đề đỉnh")
r("duka", r"duk", "bộ đôi xen giữa lớn", "nhị đề đại")
r("duka", r"duk", "bộ đôi cuối", "nhị đề yêu bối")
r("duka", r"duk", "bộ đôi", "nhị đề")
r("antara", r"cūḷantare", "phần xen giữa nhỏ", "phần đỉnh")  # cūḷantara «đỉnh», mahantara «đại» (list, unsure)
r("antara", r"mahantare", "phần xen giữa lớn", "phần đại")
r("gocchaka", r"gocchak", "nhóm", "chùm")
r("dhamma", r"kehici|kāhici", "một số hiện tượng", "một số pháp")


# ============================================================================================== pi-4 additions
# (pi-4 Puggalapaññatti wording; same Pāli gate rule; each old string is our pi-4 wording before this pass; the terms
# are the list's column «proposed»). Person names keep their head noun «người» / «bậc» (approved NAME frame) and the
# frames «Thế nào là …?», «– người này được gọi là “…”»; only the term part changes.
# --- book title, paññatti (list: Bộ Nhân Chế Định; paññatti chế định)
r("puggalapannatti", r"puggalapaññatt", "Bộ “Định danh các hạng người”", "Bộ Nhân Chế Định")
r("puggalapannatti", r"puggalapaññatt", "“Định danh các hạng người”", "Bộ Nhân Chế Định")
r("puggalapannatti", r"puggalapaññatt", "Định danh các hạng người", "Bộ Nhân Chế Định")
r("puggalapannatti", r"puggalapaññatt", "sự định danh về các hạng người", "nhân chế định")
r("puggalapannatti", r"puggalapaññatt", "Sự định danh về các hạng người", "Nhân chế định")
# chapter headings «Ekakapuggalapaññatti …» «Định danh các hạng người theo nhóm một» -> «Nhân chế định theo nhóm một»
r("puggalapannatti", r"(?:ekaka|duka|tika|catukka|pañcaka|chakka|sattaka|aṭṭhaka|navaka|dasaka)puggalapaññatt",
  "Định danh các hạng người theo", "Nhân chế định theo")
rp("puggalapannatti", r"puggalapaññatt", "Bộ Nhân Chế Định theo", "Nhân chế định theo")
r("pannatti", r"paññatt", "Sáu sự định danh", "Sáu chế định")
r("pannatti", r"paññatt", "sáu sự định danh", "sáu chế định")
r("pannatti", r"paññatt", "sự định danh về các", "chế định về các")
r("pannatti", r"paññatt", "Sự định danh về các", "Chế định về các")
# the six designations: khandha / āyatana / dhātu / sacca / indriya paññatti as Sino-Vietnamese compounds
for o, n in [("khối", "uẩn"), ("lĩnh vực nhận biết", "xứ"), ("yếu tố", "giới"), ("sự thật", "đế"), ("năng lực", "quyền")]:
    r("pannatti", r"paññatt", f"sự định danh về các {o}", f"{n} chế định")
    r("pannatti", r"paññatt", f"Sự định danh về các {o}", f"{n[0].upper() + n[1:]} chế định")
r("pannatti", r"paññatt", "sự định danh về các hạng người", "nhân chế định")
r("pannatti", r"paññatt", "Sự định danh về các hạng người", "Nhân chế định")
# --- the onefold persons (^4-1 … ^4-43 and the mātikā ^4-M-7)
r("samayavimutta", r"samayavimutt", "đều được giải thoát không theo từng thời điểm", "đều là bất thời giải thoát")
r("samayavimutta", r"samayavimutt", "được giải thoát không theo từng thời điểm", "bất thời giải thoát")
r("samayavimutta", r"samayavimutt", "được giải thoát theo từng thời điểm", "thời giải thoát")
r("kuppadhamma", r"kuppadhamm", "đều không thể bị lay chuyển", "đều là bất di động pháp")
r("kuppadhamma", r"kuppadhamm", "không thể bị lay chuyển", "bất di động pháp")
r("kuppadhamma", r"kuppadhamm", "có thể bị lay chuyển", "di động pháp")
r("parihanadhamma", r"parihānadhamm", "không thể bị sa sút", "có pháp không suy đồi")
r("parihanadhamma", r"parihānadhamm", "có thể bị sa sút", "có pháp suy đồi")
r("cetanabhabba", r"cetanābhabb", "có khả năng không sa sút nhờ chủ ý", "thích hợp tư")
r("anurakkhanabhabba", r"anurakkhaṇābhabb", "có khả năng không sa sút nhờ sự gìn giữ", "ưng hộ trợ")
r("gotrabhu", r"gotrabh", "chuyển đổi dòng dõi", "chuyển tộc")
r("bhayuparata", r"bhayūparat", "kiêng tránh không vì sợ hãi", "chừa bỏ không do sợ")
r("bhayuparata", r"bhayūparat", "kiêng tránh vì sợ hãi", "chừa bỏ do sợ")
r("bhabbagamana", r"bhabbāgaman", "không có khả năng tiến bước", "không đáng đắc chứng")
r("bhabbagamana", r"bhabbāgaman", "có khả năng tiến bước", "đáng đắc chứng")
r("niyata", r"niyat", "không có hướng đi cố định", "bất định")
r("niyata", r"niyat", "có hướng đi cố định", "nhất định")
r("patipannaka", r"paṭipannak", "đang thực hành", "tiến hành")
r("phaletthita", r"phale ṭhit|phaleṭhit", "đã đứng vững trong thành quả", "đình trụ bậc quả")
r("samasisi", r"samasīs", "có hai sự kết thúc cùng lúc", "lậu mạng đồng tận")
r("thitakappi", r"ṭhitakapp", "khiến kiếp dừng lại", "đắc khi kiếp hoại lửa")
r("sekkha", r"sekkh", "còn đang tu học", "hữu học")
r("sekkha", r"sekkh", "đã hoàn tất tu học", "vô học")
r("tevijja", r"tevijj|tīhi vijjāhi", "có ba loại hiểu biết chân thật", "tam minh")
r("tevijja", r"tevijj|tīhi vijjāhi", "ba loại hiểu biết chân thật", "tam minh")
r("chalabhinna", r"chaḷabhiññ|chahi abhiññāhi", "có sáu loại hiểu biết trực tiếp", "lục thông")
r("chalabhinna", r"chaḷabhiññ|chahi abhiññāhi", "sáu loại hiểu biết trực tiếp", "lục thông")
r("sabbannuta", r"sabbaññut", "sự toàn tri", "nhất thiết chủng trí")
r("savakaparami", r"sāvakapāram", "sự toàn hảo của hàng đệ tử", "thanh văn độ")
# sammāsambuddha as the person type (list: chánh đẳng chánh giác); the homage line and the itipi epithet keep
# «Chánh Biến Tri» (rules «homage» / «epithet», longer, run first)
r("sammasambuddha", r"(?<!arahato )sammāsambuddh", "Tự Giác Ngộ Hoàn Toàn", "Chánh Đẳng Chánh Giác")
r("ubhatobhagavimutta", r"ubhatobhāgavimutt", "được giải thoát theo cả hai cách", "câu giải thoát")
r("pannavimutta", r"paññāvimutt", "được giải thoát nhờ trí tuệ", "tuệ giải thoát")
r("pannavimutti", r"paññāvimutt", "sự giải thoát nhờ trí tuệ", "tuệ giải thoát")
r("kayasakkhi", r"kāyasakkh", "chứng nghiệm bằng thân", "thân chứng")
r("ditthippatta", r"diṭṭhippatt", "đạt đến quan điểm", "kiến chí")
r("saddhavimutta", r"saddhāvimutt", "được giải thoát nhờ niềm tin", "tín giải")
r("dhammanusari", r"dhammānusār", "đi theo Giáo Pháp", "tùy pháp hành")
r("saddhanusari", r"saddhānusār", "đi theo niềm tin", "tùy tín hành")
r("sattakkhattuparama", r"sattakkhattuparam", "tái sinh tối đa bảy lần", "thất lai")
r("kolankola", r"kolaṅkol|kolaṃkol", "đi từ gia đình này sang gia đình khác", "gia gia")
r("ekabiji", r"ekabīj", "có một hạt giống", "nhất chủng")
r("sotapanna", r"sotāpann", "vào dòng", "dự lưu")
# the five non-returners (list: … Bát-niết-bàn) and parinibbāyī (viên tịch)
r("antaraparinibbayi", r"antarāparinibb", "nhập Niết-bàn trọn vẹn trong khoảng giữa", "trung gian Bát-niết-bàn")
r("upahaccaparinibbayi", r"upahaccaparinibb", "nhập Niết-bàn trọn vẹn khi gần mạng chung", "sinh Bát-niết-bàn")
r("asankharaparinibbayi", r"(?<!s)asaṅkhāraparinibb", "nhập Niết-bàn trọn vẹn không có sự thúc đẩy",
  "vô hành Bát-niết-bàn")
r("sasankharaparinibbayi", r"sasaṅkhāraparinibb", "nhập Niết-bàn trọn vẹn có sự thúc đẩy", "hữu hành Bát-niết-bàn")
r("uddhamsota", r"uddhaṃsot", "theo dòng đi lên đến cõi Sắc Cứu Cánh", "thượng lưu Sắc Cứu Cánh")
r("parinibbayi", r"parinibb", "nhập Niết-bàn trọn vẹn", "viên tịch")
# the lower / higher fetters (list: hạ phần / thượng phần kiết sử)
r("orambhagiya", r"orambhāgiy", "xiềng xích thuộc phần thấp", "hạ phần kiết sử")
r("uddhambhagiya", r"uddhambhāgiy", "xiềng xích thuộc phần cao", "thượng phần kiết sử")
# samaṅgī (list: tề toàn): «bốn hạng người có được con đường / thành quả»
r("samangi", r"maggasamaṅg", "có được con đường", "tề toàn đạo")
r("samangi", r"phalasamaṅg", "có được thành quả", "tề toàn quả")
# ariye vimokkhe «xét về sự giải thoát cao quý» (Sino-Vietnamese order)
r("vimokkha", r"ariye vimokkh", "sự giải thoát cao quý", "thánh giải thoát")
# anāgantā itthattaṃ «người không trở lại đời này» is the plain verb, not the name anāgāmī (put back after the
# anāgāmī rule)
rp("anagami", r"anāgantā", "người bất lai", "người không trở lại")
# --- the twofold persons (^4-M-8 and ch3): «người + term», as pi-2 «là người vô tàm, là người vô quý»
r("kodha", r"kodhan", "người không giận dữ", "người không phẫn nộ")
r("kodha", r"kodhan", "người giận dữ", "người phẫn nộ")
r("upanaha", r"upanāh", "người không ôm hận", "người không kiết hận")
r("upanaha", r"upanāh", "người ôm hận", "người kiết hận")
r("upanaha", r"upanayh", "sự khởi ôm hận", "sự khởi kiết hận")
r("upanaha", r"upanayh", "trạng thái khởi ôm hận", "trạng thái khởi kiết hận")
r("makkha", r"makkh", "người không gièm pha", "người không vong ân")
r("makkha", r"makkh", "người gièm pha", "người vong ân")
r("palasa", r"paḷās|palās", "người không ganh đua", "người không ỷ bằng")
r("palasa", r"paḷās|palās", "người ganh đua", "người ỷ bằng")
r("satheyya", r"saṭh", "người không gian trá", "người không khoe khoang")
# pi-4: the clause «saṭho hoti parisaṭho» keeps «người gian trá, rất gian trá» as the live pi-2 text
r("satheyya", r"saṭh", "người gian trá(?!, rất gian trá)", "người khoe khoang", rx=True)
r("maya", r"māyāv", "người không xảo trá", "người không ngụy kế")
r("maya", r"māyāv", "người xảo trá", "người ngụy kế")
r("maya", r"māyāvit", "tính xảo trá", "tính ngụy kế")
r("hiri", r"ahirik", "người không biết hổ thẹn", "người vô tàm")
r("hiri", r"hirim", "người biết hổ thẹn", "người có tàm")
r("ottappa", r"anottapp", "người không biết ghê sợ tội lỗi", "người vô quý")
r("ottappa", r"(?<!an)ottapp", "người biết ghê sợ tội lỗi", "người có quý")
r("dovacassata", r"dubbac", "người khó dạy bảo", "người nan giáo")
r("papamitta", r"pāpamitt", "người kết bạn với người xấu", "người có ác hữu")
r("kalyanamitta", r"kalyāṇamitt", "người kết bạn với người tốt", "người có thiện hữu")
r("guttadvarata", r"guttadvār", "không phòng hộ cửa các giác quan", "không thu thúc môn quyền")
r("guttadvarata", r"guttadvār", "phòng hộ cửa các giác quan", "thu thúc môn quyền")
r("mattannuta", r"mattaññ", "không biết tiết độ trong ăn uống", "không tri độ thực")
r("mattannuta", r"mattaññ", "biết tiết độ trong ăn uống", "tri độ thực")
r("sila", r"sīlavipann", "người suy đồi về giới hạnh", "người giới lụy")
r("ditthivipatti", r"diṭṭhivipann", "người suy đồi về quan điểm", "người kiến lụy")
r("sila", r"sīlasampann", "người thành tựu về giới hạnh", "người đầy đủ giới")
r("ditthisampada", r"diṭṭhisampann", "người thành tựu về quan điểm", "người đầy đủ kiến thức")
r("ditthisampada", r"diṭṭhisampad", "sự thành tựu về quan điểm", "đầy đủ kiến thức")
# --- fourfold: sappurisa (list chân nhân; asappurisa built «phi chân nhân»), learners, Dhamma speakers, welfare
r("sappurisa", r"sappuris", "người không chân chính", "phi chân nhân")
r("ugghatitannu", r"ugghaṭitaññ", "người biết ngay khi vừa được nêu ra", "người tỏ ngộ đầu đề")
r("vipancitannu", r"vipañcitaññ", "người biết khi được giải thích chi tiết", "người tỏ ngộ xiển minh")
r("neyya", r"neyy", "người cần được dẫn dắt", "người đáng tiếp độ")
r("padaparama", r"padaparam", "người chỉ dừng lại ở câu chữ", "người văn học cao siêu")
r("dhammakathika", r"dhammakathik", "người thuyết giảng Giáo Pháp", "pháp sư")
r("attahita", r"attahit", "lợi ích của bản thân", "tự lợi")
r("parahita", r"parahit", "lợi ích của người khác", "lợi tha")
r("bahussuta", r"bahussut", "học hỏi nhiều", "đa văn")
# --- the dhutaṅga (^4-M-11, ch6; list column proposed)
for g, o, n in [(r"piṇḍapātik", "chỉ ăn thức ăn khất thực", "thường đi bát"),
                (r"khalupacchābhattik", "không nhận thức ăn dâng sau bữa", "ngăn vật thực khi ngồi rồi"),
                (r"ekāsanik", "chỉ ăn trong một lần ngồi", "nhất tọa thực"),
                (r"paṃsukūlik", "mặc y may từ vải bỏ đi", "phấn tảo y"),
                (r"tecīvarik", "chỉ dùng ba y", "trì tam y"),
                (r"āraññik", "sống trong rừng", "thường ở rừng"),
                (r"rukkhamūlik", "sống dưới gốc cây", "ở cội cây"),
                (r"abbhokāsik", "sống ngoài trời", "lộ địa tọa"),
                (r"nesajjik", "chỉ ngồi không nằm", "thường ngồi"),
                (r"yathāsanthatik", "ở bất cứ chỗ nào được chỉ định", "ở chỗ tọa ngọa tự sắp"),
                (r"sosānik", "sống ở bãi tha ma", "trủng gian tọa")]:
    r("dhutanga", g, o, n)
r("appicchata", r"appicch", "sự ít ước muốn", "thiểu dục")
r("sallekha", r"sallekh", "sự giảm trừ phiền não", "đoạn giảm")
# --- the five sampadā of ch5 (sīlasampadā đầy đủ giới, as pi-1 sampadā «đầy đủ»)
for o, n in [("giới hạnh", "giới"), ("định tâm", "định"), ("trí tuệ", "tuệ"),
             ("sự hiểu biết và thấy rõ về sự giải thoát", "giải thoát tri kiến"), ("sự giải thoát", "giải thoát")]:
    r("sampada", r"sampann|sampad", f"thành tựu về {o}", f"đầy đủ {n}")
r("vimuttinanadassana", r"vimuttiñāṇadassan", "sự hiểu biết và thấy rõ về sự giải thoát", "giải thoát tri kiến")
r("nanadassana", r"ñāṇadassan", "sự hiểu biết và thấy rõ", "tri kiến")
# --- the epithets (itipi so, ^4-177): list Ứng Cúng, Chánh Biến Tri, Minh Hạnh Túc, Thiện Thệ, Thế Gian Giải,
# Vô Thượng Sĩ, Điều Ngự Trượng Phu, Thiên Nhân Sư, Phật, Thế Tôn
r("epithet", r"arahaṃ sammāsambuddho vijjācaraṇasampanno",
  "là bậc A-la-hán, bậc Tự Giác Ngộ Hoàn Toàn, bậc thành tựu hiểu biết chân thật và hạnh kiểm, bậc đã khéo đi đến "
  "đích, bậc hiểu biết thế gian, bậc vô song, bậc dẫn dắt những người đàn ông cần được rèn luyện, bậc đạo sư của chư "
  "thiên và loài người, Đức Phật, Đức Thế Tôn",
  "là bậc Ứng Cúng, Chánh Biến Tri, Minh Hạnh Túc, Thiện Thệ, Thế Gian Giải, Vô Thượng Sĩ, Điều Ngự Trượng Phu, "
  "Thiên Nhân Sư, Phật, Thế Tôn")
r("satthar", r"satthā|satthār", "bậc đạo sư", "bậc giáo chủ")
# --- other single terms of this book
r("upakkilesa", r"upakkiles", "những thứ làm vẩn đục tâm", "tùy phiền não của tâm")
r("upakkilesa", r"vigatūpakkiles", "đã lìa những thứ làm vẩn đục", "đã lìa tùy phiền não")
r("asavakkhaya", r"āsavānaṃ khayañāṇ", "sự hiểu biết về sự diệt tận các ô nhiễm", "lậu tận thông")
r("pubbenivasa", r"pubbenivāsānussatiñāṇ", "sự hiểu biết về sự nhớ lại các đời sống trước", "túc mạng thông")
r("cutupapata", r"cutūpapātañāṇ", "sự hiểu biết về sự chết và sự tái sinh của chúng sinh", "trí tử sinh của chúng sinh")
r("adhipanna", r"adhipaññ", "sự thấu suốt các hiện tượng nhờ trí tuệ cao thượng", "quán các pháp nhờ tăng thượng tuệ")
r("samatha", r"cetosamath", "sự tĩnh lặng của tâm", "tâm chỉ")
# kāya- / vacī- / manokamma with sāvajja / anavajja (^4-144 …): «thân / khẩu / ý nghiệp có lỗi», as the pi-2 rule
# «nghiệp bằng thân» -> «thân nghiệp»
for g, o, n in [(r"kāyakamm", "thân", "thân"), (r"vacīkamm", "lời nói", "khẩu"), (r"manokamm", "ý", "ý")]:
    r("kamma", g, f"nghiệp (có lỗi|không có lỗi) bằng {o}", f"{n} nghiệp \\1", rx=True)
# the taints in the knowledge of their destruction (^4-185, as the four truths «khổ tập / khổ diệt / khổ diệt tiến hành»)
r("asava", r"āsavasamuday", "sự phát sinh của các ô nhiễm", "lậu tập")
r("asava", r"āsavanirodh", "cách thực hành dẫn đến sự chấm dứt các ô nhiễm", "lậu diệt tiến hành")
r("asava", r"āsavanirodh", "sự chấm dứt các ô nhiễm", "lậu diệt")
# piṇḍapāta outside the dhutaṅga name (pi-2 «vật thực khất thực»)
r("pindapata", r"piṇḍapātena", "thức ăn khất thực", "vật thực khất thực")
r("senasana", r"senāsanalūkh", "chỗ ở", "sàng tọa")  # the four requisites (pi-2 «sàng tọa»)
# abrahmacārī brahmacāripaṭiñño (pi-2 brahmacariya «phạm hạnh»)
r("brahmacariya", r"brahmacār", "sống đời sống tu hành trong sạch", "sống phạm hạnh")
# byāpannacitto in the ten courses of action, beside «có tham ác», «có tà kiến» (list byāpāda sân độc)
r("byapada", r"byāpannacitt", "có tâm không ác ý", "có tâm không sân độc")
r("byapada", r"byāpannacitt", "có tâm ác ý", "có tâm sân độc")


# ============================================================================================== engine
LOOK = re.compile(r"\(\?<?[=!](?:[^()]|\([^()]*\))*\)")


def sort_len(o, rx):
    """length used for the longest-first order; for a regex the lookarounds do not count"""
    return len(LOOK.sub("", o)) if rx else len(o)


def _variants(rules):
    out = []
    for rid, p, o, n, rx in rules:
        out.append((rid, p, o, n, rx))
        if o and o[0].islower() and o[0].upper() != o[0] and n[:1].isalpha():
            out.append((rid, p, o[0].upper() + o[1:], n[0].upper() + n[1:], rx))
    return out


def _compile(rules):
    seen, out = set(), []
    for rid, p, o, n, rx in _variants(rules):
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


def compiled():
    """main rules longest first, then the post rules (pi-2) longest first"""
    return _compile(R) + _compile(R_POST)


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
