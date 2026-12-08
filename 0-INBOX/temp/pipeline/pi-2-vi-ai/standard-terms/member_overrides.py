"""Step A hand overrides for the pi-2 Vietnamese plain termbase (standard terms 2026-12-04).

Compound members and short forms that the phrase rules cannot reach (as pi-1-vi-ai/standard-terms/member_overrides.py).
Key = headword|sense index.
1. pi-1 carried over: a pi-2 sense with the same headword and the same old rendering as a pi-1 sense that pi-1
   changed by hand gets pi-1's new value (bhūtā đại hiển, kāma … , sammā chánh, maggaṃ đường lối …), so that the
   two books agree.
2. pi-2 members: forms whose standard term the text rules give only inside a longer phrase or behind a Pāli gate
   that the bare headword does not match (āvacara giới, pañcavokāra ngũ uẩn, chandāgati thiên vị …).
KEEP: senses the phrase rules changed but whose use in pi-2 is not the technical term.
"""
OV = {}
# pi-1 member overrides carried over (same headword, same old rendering as pi-1)
OV['bhūtā|0'] = 'đại hiển'
OV['kabaḷīkāro|0'] = 'đoàn'
OV['samuppāda|0'] = 'khởi'
OV['Mātikā|0'] = 'Mẫu đề'
OV['bhava|0'] = 'hữu'
OV['vibhava|0'] = 'ly hữu'
OV['uccheda|0'] = 'đoạn'
OV['pāpa|0'] = 'ác'
OV['mittatā|0'] = 'hữu'
OV['bhojane|0'] = 'thực'
OV['vipatti|0'] = 'lụy'
OV['micchā|0'] = 'tà'
OV['purisa|1'] = 'nam'
OV['ācaya|0'] = 'sinh tử'
OV['vāyo|0'] = 'phong'
OV['pathavī|0'] = 'địa'
OV['tejo|0'] = 'hỏa'
OV['sukha|2'] = 'dị'
OV['āpo|0'] = 'thủy'
OV['samphassajā|0'] = 'sinh từ … xúc'
OV['apacaya|0'] = 'Niết-bàn'
OV['sammatta|0'] = 'chánh'
OV['micchatta|0'] = 'tà'
OV['niyatā|0'] = 'định'
OV['uttarā|0'] = 'siêu'
OV['bhūtānaṃ|0'] = 'đại hiển'
OV['ākāsa|0'] = 'không'
OV['sammā|0'] = 'chánh'
OV['bhūtehi|0'] = 'đại hiển'
OV['somanassa|0'] = 'hỷ'
OV['aṭṭhaṅgiko|0'] = 'bát chi'
OV['ājīvo|0'] = 'mạng'
OV['samudaye|0'] = 'tập'
OV['vicayo|0'] = 'trạch'
OV['vacī|0'] = 'khẩu'
OV['pañcaṅgiko|0'] = 'ngũ chi'
OV['niyataṃ|0'] = 'định'
OV['gāmi|0'] = 'nhân'
OV['aṅgaṃ|0'] = 'chi'
OV['nirodhe|0'] = 'diệt'
OV['atta|0'] = 'ngã'
OV['aniccatā|0'] = 'vô thường'
OV['maggaṃ bhāveti|0'] = 'tu tập đường lối'
OV['maggaṃ|0'] = 'đường lối'
OV['paṭipadaṃ|0'] = 'hành'
OV['uddhacca|0'] = 'trạo'
OV['paṭṭhānaṃ|0'] = 'xứ'
OV['padhānaṃ|0'] = 'cần'
OV['gutta|0'] = 'thu thúc'
OV['mattaññutā|0'] = 'tri độ'
OV['aṅgo|0'] = 'chi'
OV['thiyanā|0'] = 'sự khởi hôn trầm'
OV['samuppannā|0'] = 'sinh'
OV['arahato|0'] = 'bậc Ứng Cúng'
OV['abhiññaṃ|0'] = 'đắc'
OV['samuppannesu|0'] = 'sinh'
OV['jīvita|0'] = 'mạng'
OV['purisānaṃ|0'] = 'nhân'
OV['sīlabbata|0'] = 'giới cấm'
OV['sambuddhassa|0'] = 'Biến Tri'
OV['sammāsambuddhassa|0'] = 'bậc Chánh Biến Tri'

# pi-2 members
OV['Vibhaṅga|0'] = 'Bộ Phân Tích'
OV['Samudaya|0'] = 'tập'
OV['samudayaṃ|0'] = 'tập'
OV['samudayo|0'] = 'tập'
OV['nirodha|0'] = 'diệt'
OV['nirodhaṃ|0'] = 'diệt'
OV['Kiriya|0'] = 'duy tác'
OV['samphassaṃ|0'] = 'xúc'
OV['yoga|2'] = 'tuệ'
OV['pañcavokāra|0'] = 'ngũ uẩn'
OV['catuvokāra|0'] = 'tứ uẩn'
OV['āvacara|0'] = 'giới'
OV['āvacaraṃ|0'] = 'giới'
OV['āvacaro|0'] = 'giới'
OV['āvacarā|0'] = 'giới'
OV['āvacarassa|0'] = 'giới'
OV['āvacare|0'] = 'giới'
OV['āvacarānaṃ|0'] = 'giới'
OV['āvacarameva|0'] = 'chắc chắn … giới'
OV['satiṃ|0'] = 'niệm'
OV['muṭṭhassatī|0'] = 'thất niệm'
OV['tiracchāna|0'] = 'bàng sinh'
OV['ahetu|0'] = 'không có nhân'
OV['bhūtiko|0'] = 'đại hiển'
OV['veyyākaraṇaṃ|0'] = 'ký thuyết'
OV['āgatiṃ|0'] = 'thiên vị'
OV['Chandāgatiṃ|0'] = 'thiên vị vì ưa thích'
OV['bhayāgatiṃ|0'] = 'thiên vị vì sợ hãi'
OV['mohāgatiṃ|0'] = 'thiên vị vì si'
OV['dosāgatiṃ|0'] = 'thiên vị vì sân'

# pi-2 members whose compound now has its standard form in the text (adherence check, 2026-12-05)
OV.update({
    "āyatanapaccayā|0": "nhập … làm duyên cho",  # saḷāyatanapaccayā: lục nhập làm duyên cho
    "bhājanīyaṃ|0": "phân",  # Suttantabhājanīya: Phân theo Kinh
    "ābhiññaṃ|0": "đắc", "paṭipadaṃ dandhābhiññaṃ|0": "hành … đắc trì",  # hành nan đắc trì (as pi-1)
    "uttaraṃ|0": "siêu", "uttaro|0": "siêu",  # lokuttara siêu thế (pi-1 uttarā siêu)
    "paṭibhāna|0": "biện", "nirutti|0": "từ",  # paṭisambhidā members: biện / từ vô ngại giải
    "Pañhā|0": "vấn đáp", "Pañhāpucchakaṃ|0": "phần vấn đáp",
    "Iddhi|0": "như ý",  # iddhipāda như ý túc
    "Kāma|0": "dục",  # as pi-1 kāma
    "padhāna|0": "cần",  # sammappadhāna chánh cần, padhānasaṅkhāra cần hành
    "vācā|0": "ngữ",  # sammāvācā chánh ngữ, pisuṇā vācā lưỡng thiệt …
    "vedanāya sampayutto|0": "tương ưng với … thọ", "vedanāya sampayuttā|0": "tương ưng với … thọ",
    "vedanāya sampayuttaṃ|0": "tương ưng với … thọ",
    "vicaya|0": "trạch",  # dhammavicaya trạch pháp (pi-1 vicayo trạch)
    "samādhipadhānasaṅkhārasamannāgataṃ|0": "được trang bị … định và cần hành",
})
# vipariyāsaggāha keeps pi-1's «sự nắm giữ điều đảo ngược» (same diṭṭhi strings as pi-1)
KEEP = {"vipariyāsaggāho|0": "pi-1 keeps «sự nắm giữ điều đảo ngược»"}

# sīla and other compounds whose standard form the text now has (sát sinh, trộm cắp, tà dâm, vọng ngữ, như ý túc …)
OV.update({
    "ātipātā|0": "sát", "ātipāto|0": "sát",  # pāṇātipāta sát sinh
    "ādānā|0": "trộm cắp",  # adinnādāna trộm cắp
    "micchācārā|0": "tà dâm",  # kāmesumicchācāra tà dâm
    "musā|0": "vọng", "vādā|1": "ngữ",  # musāvāda vọng ngữ
    "pādā|0": "túc",  # iddhipādā như ý túc
    "paṭṭhānā|0": "xứ",  # satipaṭṭhānā niệm xứ (pi-1 paṭṭhānaṃ xứ)
    "guṇesu|0": "lạc", "guṇehi|0": "lạc",  # kāmaguṇa dục lạc
    "appamaññāyo|0": "vô lượng",  # Bốn / Ba vô lượng
    "senāsana|0": "sàng tọa",
    "attha|0": "nghĩa",  # atthapaṭisambhidā nghĩa vô ngại giải
    "samādhipadhānasaṅkhārasamannāgato|0": "được trang bị … định và cần hành",
})
KEEP["vipariyāsa|0"] = "member of vipariyāsaggāha: pi-1 keeps «điều đảo ngược»"
OV.update({
    "Paṭicca|0": "duyên",  # paṭiccasamuppāda duyên khởi (pi-1 paṭicca duyên)
    "Dukkha|2": "nan",  # dukkhāpaṭipadā hành nan (pi-1 dukkha|0 nan)
    "Musā|0": "vọng", "Sikkhā|0": "học", "ātimāno|0": "quá mạn", "abyāpāda|0": "vô sân độc",
    "āsekkhā|0": "vô học", "āpacaya|0": "Niết-bàn", "Sukhadukkhāhi|0": "lạc … khổ",
    "pisuṇā|0": "lưỡng thiệt", "pharusā|0": "ác khẩu", "ādānaṃ|0": "trộm cắp",
})
OV.update({
    "bhāvanāya|0": "ba đạo cao",  # bhāvanāya pahātabba, as dassanena sơ đạo (pi-1 bhāvanāya pahātabbā)
})
OV.update({
    "padaṃ|0": "giới", "padāni|0": "giới",  # sikkhāpada học giới
    "sammuti|0": "tục",  # sammutiñāṇa tục trí, sammutidevā chư thiên theo tục
    "ānantarikāni|0": "vô gián",  # nghiệp vô gián
    "jarāmaraṇanirodhe|0": "lão tử diệt",
    "avihiṃsā|0": "vô hại",  # avihiṃsādhātu vô hại giới, avihiṃsāsaṅkappa vô hại tư duy
    "aguttadvāratā|0": "sự không thu thúc môn quyền",
})
