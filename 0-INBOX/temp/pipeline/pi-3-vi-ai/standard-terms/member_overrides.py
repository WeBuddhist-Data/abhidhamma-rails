"""Step A hand overrides for the pi-3 Vietnamese plain termbase (standard terms 2026-12-04).

Key = headword|sense index. Compound members and short forms that the phrase rules cannot reach (as
pi-1 / pi-2 member_overrides.py). Senses with the same headword and the same old rendering as a pi-1 or pi-2
sense are carried over automatically by apply_standard_tb.py (pi-2 first), so only pi-3 cases are here.
KEEP: senses the rules or the carry-over would change but whose use in pi-3 is not the technical term.
"""
OV = {
    # title members (pi-1 saṅgaṇī «Tụ»)
    "kathā|0": "Ngữ",
    # members whose compound has its standard form in the text (pi-1 / pi-2 members: aṅgaṃ chi, paṭṭhānaṃ xứ,
    # padhānaṃ cần, jīvita mạng, purisa nam …)
    "bodhi|0": "giác", "aṅgā|0": "chi", "aṅgehi|0": "chi",  # bojjhaṅga giác chi
    "upaṭṭhānā|0": "xứ", "upaṭṭhānaṃ|0": "xứ", "upaṭṭhānena|0": "xứ", "sati|0": "niệm",  # satipaṭṭhāna niệm xứ
    "padhānā|0": "cần", "padhānaṃ|0": "cần", "padhānena|0": "cần",  # sammappadhāna chánh cần
    "samuppādo|0": "khởi", "samudaya|0": "tập",  # duyên khởi, tập đế
    "jīvita|0": "mạng", "jīvitaṃ|0": "mạng", "pumaṃ|0": "nam",  # mạng quyền; verse itthipumaṃ jīvitaṃ «nữ, nam, mạng»
    "ñassāmi|0": "tri", "aññā / aññātāvī|0": "tri dĩ tri và tri cụ tri",  # tri vị tri / tri dĩ tri / tri cụ tri quyền
    "vokāra|0": "uẩn", "upapatti|0": "sinh",  # nhất / tứ / ngũ uẩn hữu, sinh hữu
    "mataṃ|0": "tử",  # verse jātijarāmataṃ «lão tử»
    "Uppannā|0": "sinh tồn", "uppannehi|0": "sinh tồn", "uppādīhi|0": "sẽ sinh",  # uppanna triad (pi-1 mātikā)
    "pañhā|0": "vấn đáp", "pucchake|0": "phần vấn đáp",  # pañhāpucchaka (pi-2 «Phần vấn đáp»)
    "yuttā|0": "tương ưng",  # verse manena yuttā = sampayutta
    "dukā|0": "nhị đề", "duke|0": "nhị đề",  # mātikā dyads (pi-1 «nhị đề»)
    "sambuddha|0": "Biến Tri",  # homage line (pi-1 sambuddhassa «Biến Tri»)
    "avacarehi|0": "giới",  # kāmāvacara dục giới (pi-1 «thuộc cõi» -> «giới»)
    "gāmīhi dhammehi|0": "pháp nhân",  # ācaya- / apacayagāmī «nhân sinh tử / nhân đến Niết-bàn» (= gāmino dhammā, pi-1)
    "āyatanāni / pādā|0": "xứ và túc",  # dvādasāyatanāni mười hai xứ, iddhipādā như ý túc (pi-2 pādā «túc»)
    "paṭighā saṅgahitā|0": "đối chiếu … được yếu hiệp",  # sappaṭighā «hữu đối chiếu»
    "aṭṭhaṅgikena|0": "bát chi",  # ariya aṭṭhaṅgika magga «bát chi thánh đạo» (= aṭṭhaṅgiko, pi-1 / pi-2)
    "bhāga|0": "đồng",  # sabhāga «đồng», visabhāga «bất đồng»
    # niyata «nhất định», aniyata «bất định»: the member is «định», as pi-1 / pi-2 niyatā «định», niyatā dhammā «pháp … định»
    "niyatehi|0": "định", "niyatehi dhammehi|0": "pháp … định",
    # aggregate + saṅgahita: the text reads «thức uẩn / hành uẩn được yếu hiệp»
    "viññāṇa saṅgahitā|0": "thức uẩn được yếu hiệp", "viññāṇa saṅgahito|0": "thức uẩn được yếu hiệp",
    "saṅkhāra saṅgahitā|0": "hành uẩn được yếu hiệp", "saṅkhāra saṅgahito|0": "hành uẩn được yếu hiệp",
}
KEEP = {
    # summary verse «niddese saṅgahaṃ gatā»: ordinary «collected» (user decision 2026-11-20 «được tập hợp»), not the
    # saṅgaha method; the text keeps «được tập hợp»
    "saṅgahaṃ gatā|0": "verse: ordinary «collected», user wording «được tập hợp»",
}
