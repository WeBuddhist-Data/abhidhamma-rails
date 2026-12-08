"""Step A hand overrides for the pi-1 Vietnamese plain termbase (standard terms 2026-12-04).

Compound members and short forms that the phrase rules cannot reach: a member whose compound now has its
Sino-Vietnamese standard form gets the member morpheme of that form (paṭipadā hành, dandhābhiññā đắc trì,
jīvitindriya mạng quyền, kāmāvacara dục giới …), so that termbase and text agree. Key = headword|sense index.
KEEP: senses the phrase rules changed but whose use in pi-1 is not the technical term.
"""
OV = {
    # mode of progress: dukkhāpaṭipadā dandhābhiññā = hành nan đắc trì, sukhāpaṭipadā khippābhiññā = hành dị đắc cấp
    "paṭipadaṃ|0": "hành", "paṭipadaṃ dandha|0": "hành … trì", "paṭipadaṃ khippa|0": "hành … cấp",
    "dandha|0": "trì", "khippa|0": "cấp", "abhiññaṃ|0": "đắc", "dukkha|0": "nan", "sukha|0": "dị",
    # spheres and paths
    "kāma|0": "dục", "avacarā|0": "giới", "avacara|0": "giới", "avacare|0": "giới", "avacaraṃ|0": "giới",
    "avacarassa|0": "giới", "avacarameva|0": "chắc chắn … giới",
    "maggaṃ|0": "đường lối", "maggaṃ bhāveti|0": "tu tập đường lối",  # rūpūpapattiyā maggaṃ bhāveti: the way to rebirth
    "āruppā|0": "thiền vô sắc", "ānañca|0": "vô biên", "viññāṇañca|0": "thức vô biên",
    "ākiñcañña|0": "vô sở hữu", "asaññā|0": "phi tưởng", "nāsaññā|0": "phi phi tưởng",
    "apacaya|0": "Niết-bàn", "ācaya|0": "sinh tử", "gāmiṃ|0": "nhân", "gāmi|0": "nhân", "gāmino dhammā|0": "pháp nhân",
    "uttarā|0": "siêu",
    # path factors and other dyads
    "sammā|0": "chánh", "sammā|1": "Chánh", "micchā|0": "tà", "ājīvo|0": "mạng",
    "caturaṅgiko|0": "tứ chi", "tivaṅgiko|0": "tam chi", "pañcaṅgiko|0": "ngũ chi", "duvaṅgiko|0": "nhị chi",
    "aṭṭhaṅgiko|0": "bát chi", "aṅgaṃ|0": "chi", "aṅgāni|0": "chi", "aṅgo|0": "chi", "sambojjha|0": "giác",
    "vicayo|0": "trạch", "paṭṭhānaṃ|0": "xứ", "iddhi|0": "như ý",
    # dependent arising
    "paṭicca|0": "duyên", "samuppannā|0": "sinh", "samuppannesu|0": "sinh",
    "samuppannā arūpino|0": "phi sắc … sinh", "samuppannā arūpino dhammā|0": "pháp phi sắc … sinh",
    "samuppannesu dhammesu|0": "pháp … sinh", "samuppāda|0": "khởi", "paccayā|0": "làm duyên cho",
    # matter
    "kabaḷīkāro|0": "đoàn", "ākāsa|0": "hư không", "vacī|0": "khẩu", "bhūtānaṃ|0": "đại hiển", "bhūtaṃ|0": "đại hiển",
    "bhūtā|0": "đại hiển", "bhūtehi|0": "đại hiển", "santati|0": "tương tục", "jaratā|0": "lão",
    "aniccatā|0": "vô thường", "purisa|0": "nam", "itthi|0": "nữ",
    # mind and its factors
    "jīvita|0": "mạng", "somanassa|0": "hỷ", "hiri|0": "tàm", "ottappa|0": "quý", "bhava|0": "hữu",
    "vibhava|0": "ly hữu", "samphassajaṃ|0": "sinh từ … xúc", "samphassajā|0": "sinh từ … xúc",
    "samphassajāya|0": "sinh từ … xúc", "samphassajāya vedanāya|0": "thọ sinh từ … xúc",
    "aññā|0": "tri dĩ tri", "aññāta|0": "tri", "aññātāvī|0": "tri cụ tri", "muṭṭhasaccaṃ|0": "thất niệm",
    "thiyitattaṃ|0": "trạng thái khởi hôn trầm", "thiyanā|0": "sự khởi hôn trầm",
    "Kiriyāmanoviññāṇa|0": "ý thức … duy tác", "Kiriyā manoviññāṇa|0": "ý thức … duy tác",
    "Kiriyāmano|0": "ý … duy tác", "Kiriyā mano|0": "ý … duy tác",
    "kiriyāhetukamanoviññāṇa|0": "ý thức … duy tác vô nhân",
    # truths, views, others
    "samudaye|0": "tập", "nirodhe|0": "diệt", "sakkāya|0": "thân", "atta|0": "ngã", "uccheda|0": "đoạn",
    "sassata|0": "thường", "vipatti|0": "lụy", "sāmañña|0": "sa-môn", "vata|0": "cấm",
    "sīlabbata|0": "giới cấm", "vacassatā|0": "giáo",
    "indriyesu|0": "quyền", "gutta|0": "thu thúc", "dvāratā|0": "môn", "maraṇaṃ|0": "tử", "Abhibhu|0": "thắng",
    "arahato|0": "bậc Ứng Cúng", "sammāsambuddhassa|0": "bậc Chánh Biến Tri",
    "Mātikā|0": "Mẫu đề",
    # elements: pathavīdhātu địa giới, pathavīkasiṇa địa biến xứ
    "pathavī|0": "địa", "āpo|0": "thủy", "tejo|0": "hỏa", "vāyo|0": "phong",
    "Pañcamaṃ|0": "ngũ",  # pañcamaṃ jhānaṃ ngũ thiền (the heading «Tâm thứ năm» 1-155 keeps the ordinal)
    "saṅkhārena|0": "hữu trợ",  # sasaṅkhārena hữu trợ
    "ākāsa|0": "không",  # ākāsānañcāyatana không vô biên xứ (ākāsadhātu has its own headword)
    "saccaṃ|0": "đế", "padhānaṃ|0": "cần",  # lokuttaraṃ saccaṃ/sammappadhānaṃ bhāveti
    # niyata triad and dyad: niyata nhất định, aniyata bất định
    "niyatā|0": "định", "niyataṃ|0": "định", "niyatameva|0": "chắc chắn … định", "niyatā dhammā|0": "pháp … định",
    "micchatta|0": "tà", "sammatta|0": "chánh",  # micchattaniyata tà cho quả nhất định
    "mittatā|0": "hữu", "pāpa|0": "ác",  # pāpamittatā ác hữu, kalyāṇamittatā thiện hữu
    "Piṭṭhi|0": "yêu bối", "antara|0": "đỉnh", "antaradukaṃ|0": "nhị đề",  # cūḷantara/mahantara/piṭṭhi duka
    "vāda|0": "chấp",  # attavādupādāna ngã chấp thủ
    "saṅgaṇī|0": "Tụ",  # Dhammasaṅgaṇī Bộ Pháp Tụ
    "bhojane|0": "thực", "mattaññutā|0": "tri độ",  # bhojane mattaññutā tri độ thực
    "purisānaṃ|0": "nhân",  # sappurisānaṃ chân nhân
    "sampadā|0": "đầy đủ",  # sīlasampadā đầy đủ giới
    "sambuddhassa|0": "Biến Tri",  # sammāsambuddhassa bậc Chánh Biến Tri
    "uddhacca|0": "trạo",  # uddhacca trạo cử, uddhaccakukkucca trạo hối
    "abhiññanti|0": "đắc",  # dandhābhiññanti đắc trì
    "anulomika|0": "thuận",  # saccānulomikañāṇa trí đế thuận
    "parāmāso kāyagantho|0": "thân phược bằng … thủ", "parāmāsasaṃyojanaṃ|0": "thủ kiết sử",  # sīlabbataparāmāsa giới cấm thủ
    "vuccati abhijjhā kāya|0": "được gọi là … thân phược bằng tham ác",
    "vuccati byāpādo kāya|0": "được gọi là … thân phược bằng sân độc",
    "vuccati sīlabbataparāmāso kāya|0": "được gọi là … thân phược bằng giới cấm thủ",
    "vuccati idaṃsaccābhiniveso kāya|0": "được gọi là … thân phược bằng sự cố chấp rằng chỉ điều này là sự thật",
}
KEEP = {
    "ajjhattaṃ|0": "abhibhāyatana «không có tưởng về sắc ở nơi bản thân» and jhāna «sự trong sáng nơi bản thân»: plain «within oneself»",
    "sacca|0": "only in idaṃsaccābhinivesa «chỉ điều này là sự thật» (adherence to a view), not the noble truth",
}
