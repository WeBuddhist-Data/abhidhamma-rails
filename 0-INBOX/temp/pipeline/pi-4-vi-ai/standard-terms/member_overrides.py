"""Step A hand overrides for the pi-4 Vietnamese plain termbase (standard terms 2026-12-04).

Key = headword|sense index. Compound members and short forms that the phrase rules cannot reach (as
pi-1 / pi-2 / pi-3 member_overrides.py), and senses whose cross-book carry-over does not fit pi-4. Senses with the
same headword and the same old rendering as a pi-3, pi-2 or pi-1 sense are carried over automatically by
apply_standard_tb.py (pi-3 first), so only pi-4 cases are here.
KEEP: senses the rules or the carry-over would change but whose use in pi-4 is not the technical term (the text
keeps the old wording there).
"""
OV = {
    # --- title and matrix (list: paññatti chế định; Puggalapaññatti Bộ Nhân Chế Định; the six designations
    # as Sino-Vietnamese compounds «uẩn / xứ / giới / đế / quyền / nhân chế định»)
    "paññatti|0": "chế định", "paññattiyo|0": "chế định", "puggala|0": "nhân",
    "Puggalapaññatti|0": "Nhân Chế Định",  # title «Bộ Nhân Chế Định», headings «Nhân chế định theo nhóm …»
    "Kittāvatā khandhānaṃ|0": "uẩn chế định bao quát đến mức nào",
    "ettāvatā khandhānaṃ|0": "uẩn chế định bao quát đến mức ấy",
    "Kittāvatā āyatanānaṃ|0": "xứ chế định bao quát đến mức nào",
    "ettāvatā āyatanānaṃ|0": "xứ chế định bao quát đến mức ấy",
    "Kittāvatā dhātūnaṃ|0": "giới chế định bao quát đến mức nào",
    "ettāvatā dhātūnaṃ|0": "giới chế định bao quát đến mức ấy",
    "Kittāvatā saccānaṃ|0": "đế chế định bao quát đến mức nào",
    "ettāvatā saccānaṃ|0": "đế chế định bao quát đến mức ấy",
    "Kittāvatā puggalānaṃ|0": "nhân chế định bao quát đến mức nào",
    # --- members of the person names (the text has the list term for the whole compound)
    "vimutto|0": "giải",  # samaya- / ubhatobhāga- / paññā- / saddhāvimutto «thời / câu / tuệ giải thoát», «tín giải»
    "samaya|0": "thời",  # samayavimutto «thời giải thoát»
    "bhāga|0": "câu",  # ubhatobhāgavimutto «câu giải thoát»
    "dhammo|1": "pháp",  # kuppadhammo «di động pháp», parihānadhammo «có pháp suy đồi»
    "kuppa|0": "di động", "akuppa|0": "bất di động", "parihāna|0": "suy đồi",
    "bhabba|0": "thích hợp", "abhabba|0": "không đáng",  # cetanā- / anurakkhaṇābhabbo; abhabbāgamano «không đáng đắc chứng»
    "anurakkhaṇā|0": "ưng hộ",  # anurakkhaṇābhabbo «ưng hộ trợ»
    "āgamano|0": "đắc chứng",  # bhabbāgamano «đáng đắc chứng»
    "gotra|0": "tộc", "bhū|0": "chuyển",  # gotrabhū «chuyển tộc»
    "bhaya|0": "sợ", "uparato|0": "chừa bỏ", "uparatā|0": "chừa bỏ",  # bhayūparato «chừa bỏ do sợ»
    "sama|0": "đồng", "sīsī|0": "lậu mạng đồng tận",  # samasīsī «lậu mạng đồng tận»
    "ṭhita|0": "đắc khi kiếp hoại lửa",  # ṭhitakappī «đắc khi kiếp hoại lửa»
    "ṭhito|0": "đình trụ", "ṭhitā|0": "đình trụ",  # phale ṭhito «đình trụ bậc quả»
    "samaṅgino|0": "tề toàn", "samaṅgino puggalā|0": "người tề toàn",  # magga- / phalasamaṅgino «tề toàn đạo / quả»
    "vijjo|0": "minh", "abhiñño|0": "thông",  # tevijjo «tam minh», chaḷabhiñño «lục thông»
    "sambuddho|0": "Giác",  # sammāsambuddho «bậc Chánh Đẳng Chánh Giác», paccekasambuddho «bậc Độc Giác»
    "patto|0": "chí", "pattassa|0": "chí",  # diṭṭhippatto «kiến chí»
    "anusārī|0": "tùy … hành",  # dhammānusārī / saddhānusārī «tùy pháp hành / tùy tín hành»
    "bījī|0": "chủng", "bījissa|0": "chủng", "eka|0": "nhất",  # ekabījī «nhất chủng»
    "kola|0": "gia",  # kolaṃkolo «gia gia»
    "antarā|0": "trung gian", "upahacca|0": "sinh",  # antarā- / upahaccaparinibbāyī
    "akaniṭṭha|0": "Sắc Cứu Cánh",  # uddhaṃsoto akaniṭṭhagāmī «thượng lưu Sắc Cứu Cánh»
    # --- the twofold persons and their members
    "hiriko|0": "tàm",  # ahiriko «người vô tàm»
    "vaco|0": "giáo",  # dubbaco «người nan giáo»
    "mitto|0": "hữu",  # pāpamitto / kalyāṇamitto «có ác hữu / có thiện hữu»
    "dvāro|0": "môn quyền", "guttadvāro|0": "thu thúc môn quyền",
    "matta|0": "độ", "ññū|0": "tri",  # mattaññū «tri độ»; ugghaṭitaññū / vipañcitaññū «tỏ ngộ …»
    "vuccati mattaññutā|0": "được gọi là tri độ",
    "vipanno|0": "lụy",  # sīla- / diṭṭhivipanno «giới lụy / kiến lụy»
    "sampanno|0": "đầy đủ", "sampadāya|0": "đầy đủ",  # sīla- / diṭṭhisampanno «đầy đủ giới / kiến thức»
    # --- fourfold
    "ugghaṭita|0": "tỏ ngộ đầu đề", "vipañcita|0": "tỏ ngộ xiển minh", "pada|0": "văn học",
    "kathikā|0": "pháp sư", "kathiko|0": "pháp sư", "dhammakathikā|0": "pháp sư",
    "sutā|0": "đa văn",  # bahussutā
    # the nine aṅga (list): khế kinh, trùng tụng, ký thuyết, phúng tụng, tự thuyết, như thị ngữ, bản sinh,
    # vị tằng hữu, phương quảng
    "geyyaṃ|0": "trùng tụng", "gāthaṃ|0": "phúng tụng", "udānaṃ|0": "tự thuyết", "jātakaṃ|0": "bản sinh",
    "abbhutadhammaṃ|0": "vị tằng hữu", "abbhuta|0": "vị tằng hữu", "vedallaṃ|0": "phương quảng",
    "pasanno|0": "có tịnh tín",
    "yadicchakaṃ|0": "nhập thiền nào mình muốn",  # samāpatti «nhập thiền»
    "duccaritaṃ carati|0": "thực hiện … ác hạnh", "caritena|0": "hạnh",  # «thực hiện thân ác hạnh», «mang thân ác hạnh»
    "samā|0": "chánh",  # variant of sammā: «có chánh kiến»
    "ñāṇaṃ|0": "tri",  # aññāṇaṃ «vô tri»
    # --- precepts (pi-2 sát sinh, trộm cắp, tà dâm, vọng ngữ, lưỡng thiệt, ác khẩu, ỷ ngữ)
    "pāṇa|0": "sinh", "atipātā|0": "sát", "atipātaṃ|0": "sát", "musā|0": "vọng",
    "micchācārī|0": "có tà dâm", "cāre|0": "tà dâm",
    "pisuṇāya|0": "lưỡng thiệt", "pharusāya|0": "ác khẩu", "pharusaṃ|0": "ác khẩu",
    "palāpā|0": "ỷ ngữ", "sampha|0": "ỷ ngữ",
    "vācāya|0": "khẩu",  # vācāya duccaritaṃ «khẩu ác hạnh»; pisuṇāya / pharusāya vācāya «lưỡng thiệt / ác khẩu»
    "byāpanna|0": "sân độc", "abyāpanna|0": "không sân độc", "abyāpannacitto|0": "có tâm không sân độc",
    # --- ch5 and the gradual training
    "brahma|0": "phạm", "cariyaṃ|0": "hạnh", "cariya|0": "hạnh", "brahmacārī|0": "sống phạm hạnh",
    "paṭipadā|0": "tiến hành", "gāminī paṭipadā|0": "tiến hành", "nirodho|0": "diệt",  # khổ diệt tiến hành
    "upakkilese|0": "tùy phiền não",
    "upekkhā|0": "xả",  # xả quyền (ajjhupekkhitabbo keeps «bình thản»: other headword)
    "uddhato|0": "trạo cử", "vigatābhijjhena cetasā|0": "tâm đã lìa tham ác",
    "adhipaññā|0": "tăng thượng tuệ", "adhipaññādhamma|0": "pháp nhờ tăng thượng tuệ",
    "ñāṇa|0": "tri", "dassana|0": "kiến",  # ñāṇadassana «tri kiến»
    "ñāṇāya|0": "thông",  # pubbenivāsānussati- / āsavānaṃ khayañāṇāya «túc mạng thông / lậu tận thông»
    "sāvaka|0": "thanh văn", "pāramiṃ|0": "độ",  # sāvakapāramiṃ «thanh văn độ»
    # the dhutaṅga members (list: thường đi bát, ngăn vật thực khi ngồi rồi, nhất tọa thực, trì tam y, ở cội cây,
    # chỗ tọa ngọa tự sắp)
    "piṇḍa|0": "đi bát", "khalu|0": "ngăn", "bhattikā|0": "vật thực khi ngồi rồi", "āsanikā|0": "nhất tọa thực",
    "cīvarikā|0": "tam y", "mūlikā|0": "cội cây", "santhatikā|0": "tọa ngọa tự sắp", "appa|0": "thiểu",
    # the Buddha epithets (^4-177): Ứng Cúng, Chánh Biến Tri, Minh Hạnh Túc, Thiện Thệ, Vô Thượng Sĩ, Điều Ngự
    # Trượng Phu, Thiên Nhân Sư, Phật, Thế Tôn
    "arahaṃ|0": "Ứng Cúng", "bhagavā|0": "Thế Tôn", "vijjā|0": "Minh", "caraṇa|0": "Hạnh",
    "sugato|0": "Thiện Thệ", "anuttaro|0": "Vô Thượng Sĩ", "damma|0": "Điều Ngự", "sārathi|0": "Trượng Phu",
    "paṇīte dhamme|0": "pháp … tinh lương",  # hīnappaṇīte dhamme «các pháp ty hạ và tinh lương»
    "maggaṃ|0": "đạo",  # ariyamaggaṃ «thánh đạo» (carry-over from pi-2 «đường lối» does not fit)
    "uddhaṃsoto|0": "thượng lưu", "uddhaṃsotassa|0": "thượng lưu",  # «thượng lưu Sắc Cứu Cánh Bát-niết-bàn»
}
KEEP = {
    # «santuṭṭhitā mattaññutā» (^4-58, ^4-78): the live pi-1 text of the same clause (1-1353 / 1-1355) keeps
    # «sự (không) biết đủ»; the carry-over from pi-2 («tri túc») would split identical Pāli
    "santuṭṭhitā|0": "as the live pi-1 text: «sự biết đủ»", "asantuṭṭhitā|0": "as the live pi-1 text: «sự không biết đủ»",
    # «Idhekacco saṭho hoti parisaṭho» (^4-51, ^4-71): the live pi-2 text (2-894) keeps «người gian trá, rất gian
    # trá»; user decision kept (the person heading still reads «người khoe khoang», list term)
    "saṭho|0": "as the user decision and the live pi-2 text: «người gian trá»",
    # the blind / one-eyed / two-eyed persons: «loại con mắt» (ordinary eye, simile)
    "tathārūpaṃ cakkhu|0": "simile of the eyes: ordinary «mắt»",
    # beings «thấp kém, ưu việt» in the divine-eye formula (not the dhamma pair)
    # ajjhattaṃ as adverb «ở nơi bản thân» (anavajjasukhaṃ / abyāsekasukhaṃ / vūpasantacitto / cetosamatha): the
    # list's «nội phần» is used only for the internal fetters (headword ajjhatta)
    "ajjhattaṃ|0": "adverb «within oneself»: ordinary «ở nơi bản thân»",
    # titthāyatanaṃ «lĩnh vực của các học thuyết ngoại đạo»: not the sense base
    "āyatanaṃ|0": "titthāyatana: ordinary «lĩnh vực»",
    # atthasaṃhita «gắn liền với ý nghĩa», attham aññāya «hiểu ý nghĩa»: ordinary «meaning»
    "attha|0": "ordinary «ý nghĩa»",
    # cloth similes: «hạnh phúc» / «khổ đau» of those who follow the person (hitāya sukhāya / ahitāya dukkhāya)
    "sukhāya|0": "Kāsi cloth simile: ordinary «well-being»", "dukkhāya|0": "hemp cloth simile: ordinary «harm»",
    # kaṇṇasukhā vācā «lời nói … dễ chịu với tai»: ordinary «pleasant», ordinary «speech»
    "sukhā|0": "pleasant speech: ordinary", "vācā|0": "ordinary «speech» (nelā vācā …)",
    # uṭṭhānaphalūpajīvī: «sinh kế» (livelihood), not the path factor ājīva
    "ājīvo|0": "livelihood of the uṭṭhāna- / puññaphalūpajīvī: ordinary «sinh kế»",
    # ukkuṭikappadhānamanuyutto «chuyên tâm nỗ lực»: ordinary «exertion», not sammappadhāna
    "padhāna|0": "ukkuṭikappadhāna: ordinary «nỗ lực»",
    # sukha|1 / dukkha|1 also cover the cloth similes (sukha- / dukkhasamphassa «dễ chịu / khó chịu khi tiếp xúc»,
    # kept); sense 0 «lạc» / «khổ» covers lạc quyền / khổ quyền
    "sukha|1": "cloth simile «dễ chịu khi tiếp xúc» kept", "dukkha|1": "cloth simile «khó chịu khi tiếp xúc» kept",
}
