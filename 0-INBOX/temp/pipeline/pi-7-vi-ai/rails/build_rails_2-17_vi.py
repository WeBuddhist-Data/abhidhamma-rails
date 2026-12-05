"""pi-7 Paṭṭhāna, Vietnamese plain RAILS: chapter 2-17-sanidassanasappatighattika (the visible-impinging triplet; the
last triplet: it closes the tikapaṭṭhāna and the second part of the book).

Built on build_rails_1-02_vi (the triplet-member slots) and build_rails_2-13_vi (this group's frames), by importlib,
read-only. New here: the members as modifiers of the matter products («anidassanasappaṭighe mahābhūte paṭicca
sanidassanasappaṭighaṃ cittasamuṭṭhānaṃ rūpaṃ kaṭattārūpaṃ upādārūpaṃ» = «… mà có vật chất do tâm sinh ra, vật chất do
nghiệp đã tạo sinh ra, vật chất phái sinh thấy được và có tính va chạm»: the member after the product list it
precedes in Pāli; two or three members «X và Y» / «X, Y và Z» as 1-02's cats without the noun), the water element and
the sex faculties, the «iminā kāraṇena … pañhā vibhajitabbā» notes, the short number forms (ekavīsa …).

usage: python -I -X utf8 -B build_rails_2-17_vi.py            (build, check, write)
       python -I -X utf8 -B build_rails_2-17_vi.py --show a b (debug)
"""
import importlib.util
import pathlib
import re
import sys

RAILS_DIR = pathlib.Path(r"D:\Work\OpenPecha\abhidhamma-rails\0-INBOX\temp\pipeline\pi-7-vi-ai\rails")
sys.path.insert(0, str(RAILS_DIR))
import build_rails_sample_vi as S  # noqa: E402  (read-only import; writes nothing)


def _load(fname, modname):
    spec = importlib.util.spec_from_file_location(modname, RAILS_DIR / fname)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


B13 = _load("build_rails_2-13_vi.py", "build_rails_2_13_vi")
TR = B13.TR
T0 = TR.T1
PE = S.PE
NAME = "2-17-sanidassanasappatighattika.md"
SAN, ANS, ANA = ("thấy được và có tính va chạm", "không thấy được nhưng có tính va chạm",
                 "không thấy được và không có tính va chạm")                   # termbase; pi-1 rails
MEMBERS = [TR.Member("san", "sanidassanasappaṭigh", SAN), TR.Member("ans", "anidassanasappaṭigh", ANS),
           TR.Member("ana", "anidassanaappaṭigh", ANA)]
S.PALI_NUM.setdefault("pañcavīsati", 25)          # (in memory only: the count 25 of this chapter)
S.VI_NUM.setdefault(25, "hai mươi lăm")
WATER = "yếu tố nước"
FOOD = "thức ăn trong vai trò dưỡng chất"         # 1-01 kabaḷīkāro āhāro
MULAKE = {"anidassanasappaṭigh": f"phần khởi đầu bằng hiện tượng {ANS}",       # termbase -mūlake / -mūlakā
          "anidassanaappaṭigh": f"phần khởi đầu bằng hiện tượng {ANA}"}
MULAKA = {k: f"khởi đầu bằng hiện tượng {v}" for k, v in (("anidassanasappaṭigh", ANS), ("anidassanaappaṭigh", ANA))}
WAY = "theo cách này"                              # iminā kāraṇena (termbase kāraṇena «theo cách»)
AN = "phân tích"                                   # vibhajitabbā «nên được phân tích»
GROUP3 = "sự phân loại vật chất theo nhóm ba"     # termbase tividharūpasaṅgaho
LIFE = "đời sống và sự kết nối tái sinh"          # termbase pavattipaṭisandhi
VOCAB = B13.merge(B13.SHARED, {
    "SLIPS": [
        (r"\bekavīsa\b", "ekavīsati", "short number form ekavīsa = ekavīsati (as 1-04's tevīsa)"),
        (r"\b(?:bāvīsa|dvāvīsa)\b", "bāvīsati", "short number forms bāvīsa / dvāvīsa = bāvīsati"),
        (r"\btevīsa\b", "tevīsati", "short number form tevīsa = tevīsati (1-04)"),
        (r"\bcatuvīsa\b", "catuvīsati", "short number form catuvīsa = catuvīsati"),
        (r"\bpañcavīsa\b", "pañcavīsati", "short number form pañcavīsa = pañcavīsati (25)"),
        (r"\bkaṭatārūpaṃ", "kaṭattārūpaṃ", "slip kaṭatārūpaṃ = kaṭattārūpaṃ (^7-23-3)"),
        (r"āhārasamuṭṭhānaṃ…, utusamuṭṭhānaṃ", "āhārasamuṭṭhānaṃ… utusamuṭṭhānaṃ",
         "stray comma after … dropped (^7-23-20)"),
        (r"utusamuṭṭhānaṃ…, asaññasattānaṃ", "utusamuṭṭhānaṃ… asaññasattānaṃ", "stray comma after … dropped (^7-23-25)"),
        (r"rūpāyatanaṃ cakkhāyatanaṃ…", "rūpāyatanaṃ, cakkhāyatanaṃ…", "missing comma (^7-23-2), as the twin lines"),
        (r"\bnissayavipāka-", "nissaya-vipāka-", "missing hyphen in a run (^7-23-58)"),
        (r"dānaṃ deti sīlaṃ samādiyati", "dānaṃ deti, sīlaṃ samādiyati",
         "missing comma between dānaṃ deti and sīlaṃ samādiyati (^7-23-37), as 2-13"),
        (r"samāpattiṃ uppādeti pāṇaṃ hanati", "samāpattiṃ uppādeti, pāṇaṃ hanati", "missing comma (^7-23-37)"),
    ],
    "NOUNS": {"āpodhātuṃ": (f"{WATER}{{M}}", False), "āpodhātu": (f"{WATER}{{M}}", False)},
    "NOUN_CASE": {"āpodhātu": "N"},
    "FIXED_NP": {"itthindriyaṃ": "năng lực nữ tính", "purisindriyaṃ": "năng lực nam tính",   # termbase
                 "indriyaṃ": "năng lực"},          # «āpodhātu, indriyaṃ…pe…» (^7-23-1 (4)) as written
    "PLEX": {
        "āpodhātu": ("N", WATER), "itthindriyassa": ("D", "năng lực nữ tính"),
        "kabaḷīkārāhārassa ca": ("D+", FOOD), "kabaḷīkāro āhāro": ("N", FOOD),
        "rūpajīvitindriyaṃ": ("N", "năng lực sống thuộc vật chất"),
    },
    "ACC_OBJ": {"itthindriyaṃ": "năng lực nữ tính", "purisindriyaṃ": "năng lực nam tính",
                "jīvitindriyaṃ": "năng lực sống", "āpodhātuṃ": WATER, "kabaḷīkāraṃ āhāraṃ": FOOD, "rūpaṃ": "hình sắc"},
    "FRAG": {"aniccato": "là vô thường", "phalā vuṭṭhahitvā": "sau khi xuất khỏi thành quả",
             "jhānā": "sau khi xuất khỏi tầng thiền",                     # «jhānā…pe…» (cut before vuṭṭhahitvā)
             "jhānā vuṭṭhahitvā": "sau khi xuất khỏi tầng thiền",
             "ariyā maggā vuṭṭhahitvā": "các bậc thánh sau khi xuất khỏi con đường",
             "mahābhūte paṭicca": "tùy thuộc vào các yếu tố cơ bản"},
    "HEADINGS": {"Sanidassanasappaṭighattikaṃ": "Bộ ba về những gì thấy được và có tính va chạm",
                 "Nahetutikaṃ": f"Bộ ba khởi đầu bằng {T0.name_of('hetu', True)}",            # as 1-01 Namaggatikaṃ
                 "2-6. Sahajāta-paccaya-nissaya-saṃsaṭṭha-sampayuttavāro":
                     "2-6. Mục về sự cùng sinh, mục về sự làm điều kiện, mục về sự nương tựa, mục về sự hòa lẫn và "
                     "mục về sự gắn liền"},
    "CLOSING": {"Pañhāvāro niṭṭhito.": "Mục hỏi đáp đã hoàn tất.",
                "Sanidassanasappaṭighattikaṃ niṭṭhitaṃ.": "Bộ ba về những gì thấy được và có tính va chạm đã hoàn tất.",
                "Dhammānulome tikapaṭṭhānaṃ niṭṭhitaṃ.":
                    f"{S.PATTHANA_TITLES['Tikapaṭṭhānaṃ']} trong chiều thuận theo hiện tượng đã hoàn tất.",
                "Dutiyo bhāgo niṭṭhito.": "Phần thứ hai đã hoàn tất."},              # APPROVED §6 part closings
    "INLINE_NOTES": {
        "(avipākaṃ-4)": f"(không có {S.cname('vipāka')}-4)", "(savipākaṃ-5)": f"(có {S.cname('vipāka')}-5)",
        "(ārammaṇasadisaṃ)": f"(giống như {S.cname('ārammaṇa')})",
        "(kammaṃ vibhajitvā nakammeneva ekavīsati pañhā kātabbā)":
            f"(sau khi phân tích {S.cname('kamma')}, chỉ với {T0.name_of('kamma', True)}, hai mươi mốt câu hỏi nên "
            "được làm)",
        "(paṭisandhipi kaṭattāpi natthi, pañcavokāreyeva kātabbā)":
            "(không có sự kết nối tái sinh, cũng không có vật chất do nghiệp đã tạo sinh ra, chỉ nên được làm ở cõi "
            "năm khối)",
        "(iminā kāraṇena vibhajitabbā ekavīsāpi)": f"({WAY}, cả hai mươi mốt câu hỏi cũng nên được {AN})",
        "(saṃkhittaṃ, sabbe pañhā vibhajitabbā)": f"(đã được tóm lược, tất cả các câu hỏi nên được {AN})",
        "(saṃkhittaṃ, sattapi pañhā vibhajitabbā)": f"(đã được tóm lược, cả bảy câu hỏi nên được {AN})",
        "(Evaṃ sattapi pañhā vibhajitabbā)": f"(Cả bảy câu hỏi nên được {AN} như vậy)",
        "(nahetusadisaṃ kātabbaṃ. Paripuṇṇaṃ. Moho natthi)":
            f"(nên được làm giống như {T0.name_of('hetu', True)}. Đầy đủ. Không có sự si mê)",
        "(paripuṇṇaṃ)": "(đầy đủ)",
        "(saṃkhittaṃ, sabbattha ekavīsati)": "(đã được tóm lược, ở mọi chỗ đều có hai mươi mốt)",
        "(paṭiccavārasadisaṃ sādhukaṃ kātabbaṃ. Aññamaññapaccaye paṭiccavāre aññamaññasadisaṃ, nissayapaccaye "
        "paṭiccavārasadisaṃ)":
            f"(nên được làm một cách kỹ lưỡng giống như mục về sự tùy thuộc. Ở {S.cname('aññamañña')} giống như "
            f"{S.cname('aññamañña')} trong mục về sự tùy thuộc, ở {S.cname('nissaya')} giống như mục về sự tùy thuộc)",
        "(yāva asaññasattā vitthāretabbā)": "(nên được trình bày chi tiết cho đến chúng sinh Vô Tưởng)",
        "(evaṃ avasesā cha pañhā vibhajitabbā. Sahajātaṃ, pacchājātaṃ, āhāraṃ, indriyampi kātabbā)":
            f"(sáu câu hỏi còn lại nên được {AN} như vậy. Cùng sinh, sinh sau, dưỡng chất và năng lực cũng nên được "
            "làm)",
        "(saṃkhittaṃ, asaññasattānañca kātabbā)": "(đã được tóm lược, và nên được làm cho chúng sinh Vô Tưởng)",
        "(yāva asaññasattā kātabbā)": "(nên được làm cho đến chúng sinh Vô Tưởng)",
        "(saṃkhittaṃ)": "(đã được tóm lược)",
        "(paṭhamagamanasadisaṃ)": "(giống như hướng đi thứ nhất)",                    # termbase
        "(idhāpi saṃkhittaṃ)": "(ở đây cũng đã được tóm lược)",
    },
    "NOTES": {
        "(Anidassanasappaṭighamūlake iminā kāraṇena satta pañhā vibhajitabbā, pariyosānapadā natthi.)":
            f"(Trong {MULAKE['anidassanasappaṭigh']}, {WAY} bảy câu hỏi nên được {AN}, không có các thuật ngữ cuối "
            "cùng.)",
        "(Iminā kāraṇena anidassanaappaṭighamūlake satta pañhā vibhajitabbā, niṭṭhānapadā natthi.)":
            f"(Theo cách này, trong {MULAKE['anidassanaappaṭigh']}, bảy câu hỏi nên được {AN}, không có các thuật "
            "ngữ kết thúc.)",
        "(Iminā kāraṇena sattapi pañhā vibhajitabbā.)": f"(Theo cách này, cả bảy câu hỏi nên được {AN}.)",
        "(Anidassanasappaṭighamūlakā satta pañhā iminā kāraṇena vibhajitabbā.)":
            f"(Bảy câu hỏi {MULAKA['anidassanasappaṭigh']} nên được {AN} {WAY}.)",
        "(Anidassanaappaṭighamūlake satta pañhā iminā kāraṇena kātabbā.)":
            f"(Trong {MULAKE['anidassanaappaṭigh']}, bảy câu hỏi nên được làm {WAY}.)",
        "(Iminā kāraṇena satta pañhā vibhajitabbā.)": f"(Theo cách này, bảy câu hỏi nên được {AN}.)",
        "(Anidassanasappaṭighamūlake iminā kāraṇena sattapi pañhā vibhajitabbā.)":
            f"(Trong {MULAKE['anidassanasappaṭigh']}, {WAY} cả bảy câu hỏi nên được {AN}.)",
        "(Anidassanaappaṭighamūlakā iminā kāraṇena satta pañhā vibhajitabbā.)":
            f"(Bảy câu hỏi {MULAKA['anidassanaappaṭigh']} nên được {AN} {WAY}.)",
        "(Iminā kāraṇena satta pañhā vitthāretabbā asammohantena.)":
            "(Theo cách này, bảy câu hỏi nên được trình bày chi tiết một cách không nhầm lẫn.)",
        "(Anidassanasappaṭighamūlakā iminā kāraṇena sattapi pañhā vitthāretabbā.)":
            f"(Cả bảy câu hỏi {MULAKA['anidassanasappaṭigh']} nên được trình bày chi tiết {WAY}.)",
        "(Anidassanaappaṭighamūlake iminā kāraṇena sattapi pañhā vitthāretabbā.)":
            f"(Trong {MULAKE['anidassanaappaṭigh']}, {WAY} cả bảy câu hỏi nên được trình bày chi tiết.)",
        "(Ghaṭane iminā kāraṇena sattapi pañhā vibhajitabbā.)":
            f"(Ở phần kết hợp, {WAY} cả bảy câu hỏi nên được {AN}.)",                   # termbase Ghaṭane «kết hợp»
        "(Iminā kāraṇena ekavīsati pañhā vibhajitabbā.)": f"(Theo cách này, hai mươi mốt câu hỏi nên được {AN}.)",
        "(Evaṃ sattapi pañhā vibhajitabbā.)": f"(Cả bảy câu hỏi nên được {AN} như vậy.)",
        "(Sahajātavāropi paccayavāropi nissayavāropi paṭiccavārasadisā, saṃsaṭṭhavāropi sampayuttavāropi arūpeyeva "
        "kātabbā.)":
            "(Mục về sự cùng sinh, mục về sự làm điều kiện và mục về sự nương tựa cũng giống như mục về sự tùy thuộc, "
            "mục về sự hòa lẫn và mục về sự gắn liền chỉ nên được làm ở cõi không hình sắc.)",
        "(Anidassanaappaṭighamūlakeyeva iminā kāraṇena satta pañhā vibhajitabbā.)":
            f"(Chỉ trong {MULAKE['anidassanaappaṭigh']}, {WAY} bảy câu hỏi nên được {AN}.)",
        "(Anidassanaappaṭighamūlake sattapi pañhā vibhajitabbā, adhipati tividharūpasaṅgahena.)":
            f"(Trong {MULAKE['anidassanaappaṭigh']}, cả bảy câu hỏi nên được {AN}, {S.cname('adhipati')} với "
            f"{GROUP3}.)",
        "(Evaṃ satta pañhā vibhajitabbā, tividharūpasaṅgaho.)": f"(Bảy câu hỏi nên được {AN} như vậy, {GROUP3}.)",
        "(Evaṃ satta pañhā sahajātā nānākkhaṇikā iminā kāraṇena vibhajitabbā, tividharūpasaṅgaho.)":
            f"(Như vậy, bảy câu hỏi cùng sinh, khác thời điểm nên được {AN} {WAY}, {GROUP3}.)",
        "(Evaṃ satta pañhā vitthāretabbā, pavattipaṭisandhi.)":
            f"(Bảy câu hỏi nên được trình bày chi tiết như vậy, {LIFE}.)",
        "(Evaṃ satta pañhā pavattipaṭisandhi vibhajitabbā, sattasupi kabaḷīkāro āhāro kātabbo.)":
            f"(Như vậy, bảy câu hỏi về {LIFE} nên được {AN}, ở cả bảy câu hỏi {FOOD} cũng nên được làm.)",
        "(Evaṃ pavattipaṭisandhi satta pañhā vibhajitabbā, rūpajīvitindriyañca ante ante.)":
            f"(Như vậy, bảy câu hỏi về {LIFE} nên được {AN}, và năng lực sống thuộc vật chất ở từng chỗ cuối.)",
        "(Avasesā pañca pañhā evaṃ vitthāretabbā. Sahajātā, pacchājātā.)":
            "(Năm câu hỏi còn lại nên được trình bày chi tiết như vậy. Cùng sinh, sinh sau.)",
        "(Paṭiccavāre nissayapaccayasadisaṃ.)": f"(Giống như {S.cname('nissaya')} trong mục về sự tùy thuộc.)",
        "(Avasesā cattāro pañhā vitthāretabbā. Paṭiccavāre sahajātapaccayasadisā, ninnānākaraṇā.)":
            f"(Bốn câu hỏi còn lại nên được trình bày chi tiết. Giống như {S.cname('sahajāta')} trong mục về sự tùy "
            "thuộc, không có sự khác biệt.)",
        "(Avasesā catasso pañhā vibhajitabbā.)": f"(Bốn câu hỏi còn lại nên được {AN}.)",
        "(Natthivigatapaccayaṃ anantarasadisaṃ. Avigatapaccayaṃ atthisadisaṃ.)":
            f"({TR.cap(S.cname('natthi'))} và {S.cname('vigata')} giống như {S.cname('anantara')}. "
            f"{TR.cap(S.cname('avigata'))} giống như {S.cname('atthi')}.)",
        "(Evaṃ sabbo gaṇanavāro gaṇetabbo.)": "(Toàn bộ mục đếm nên đếm như vậy.)",
    },
})
REUSED = [
    ("sanidassanasappaṭighā dhammā", f"các hiện tượng {SAN}", "1"),
    ("anidassanasappaṭighā dhammā", f"các hiện tượng {ANS}", "1"),
    ("anidassanaappaṭighā dhammā", f"các hiện tượng {ANA}", "1"),
]
EXTRA = [
    ("Frames set here", [
        ("anidassanasappaṭighe mahābhūte paṭicca sanidassanasappaṭighaṃ cittasamuṭṭhānaṃ rūpaṃ kaṭattārūpaṃ "
         "upādārūpaṃ", f"tùy thuộc vào các yếu tố cơ bản {ANS} mà có vật chất do tâm sinh ra, vật chất do nghiệp đã tạo "
         f"sinh ra, vật chất phái sinh {SAN} (the member after the product list it precedes)"),
        ("… sanidassanasappaṭighañca anidassanaappaṭighañca cittasamuṭṭhānaṃ rūpaṃ …", f"vật chất do tâm sinh ra … "
         f"{SAN} và {ANA}"),
        ("tayo khandhā anidassanaappaṭighañca cittasamuṭṭhānaṃ rūpaṃ", f"ba khối và vật chất do tâm sinh ra {ANA}"),
        ("Cakkhuṃ…pe… phoṭṭhabbe… aniccato…pe… domanassaṃ uppajjati", "Mắt… các vật xúc chạm… là vô thường… nỗi buồn "
         "sinh khởi (aniccato standing alone after the cut)"),
        ("Dhammānulome tikapaṭṭhānaṃ niṭṭhitaṃ. / Dutiyo bhāgo niṭṭhito.", "Các quan hệ điều kiện theo bộ ba trong "
         "chiều thuận theo hiện tượng đã hoàn tất. / Phần thứ hai đã hoàn tất."),
        ("(avipākaṃ-4) / (savipākaṃ-5) (hyphen, as written)", "(không có điều kiện quả của nghiệp-4) / (có điều kiện "
         "quả của nghiệp-5)"),
    ]),
    ("Unsure Pāli and termbase gaps (reported)", [
        ("rūpāyatanaṃ, āpodhātu, indriyaṃ…pe… (^7-23-1 (4))", "«năng lực…» as written (the twin lines have itthindriyaṃ)"),
        ("pañcavokāreyeva (note)", "«chỉ … ở cõi năm khối» (not in the termbase; khandha «khối»)"),
        ("kaṭattāpi (note)", "«vật chất do nghiệp đã tạo sinh ra» (1-01's kaṭattārūpaṃ)"),
        ("niṭṭhānapadā / pariyosānapadā", "«các thuật ngữ kết thúc» / «các thuật ngữ cuối cùng» (termbase "
         "pariyosānapadā; niṭṭhānapadā not in it)"),
        ("catasso / cattāro pañhā", "«bốn câu hỏi»"),
        ("Anidassanaappaṭighe mahābhūte ca āpodhātuñca paṭicca (^7-23-7)", "translated as written; suspected slip for "
         "anidassanasappaṭighe (every twin line)"),
        ("Bahiddhārammaṇaṃ … napurejātapaccayā … nakammapaccayā – ajjhattārammaṇe khandhe … (2-16 ^7-22-6)",
         "translated as written (the ajjhattārammaṇa explanation under the bahiddhārammaṇa head)"),
        ("Rūpāyatanañca cakkhāyatanañca cakkhuviññāṇañca … (^7-23-54)", "«A và B và C» (1-01's chunker joins each "
         "«ca» with «và»)"),
        ("pañcavīsati (25)", "added in memory to the sample's number tables (S.PALI_NUM / S.VI_NUM, «hai mươi lăm»); "
         "the sample file is unchanged"),
    ]),
]
NOTES_MD = RAILS_DIR / "notes-rails-2-17.md"


def install_products(E):
    """Members as modifiers of the matter products: «[pre] Xaṃ / Xañca Yañca … P1 P2 P3» = «[pre và] P1, P2, P3 X / X và
    Y»; with «ca» on the member or on the first product the item is joined with «và»."""
    T = E.T
    pv0 = T.products_vi
    forms = {m.tok + e for m in E.members for e in ("aṃ", "añca")}

    def products_vi(p):
        ws = p.strip().split(" ")
        i = next((k for k, w in enumerate(ws) if w in forms), None)
        if i is not None:
            j = i
            while j < len(ws) and ws[j] in forms:
                j += 1
            pre, mem, rest = " ".join(ws[:i]), ws[i:j], " ".join(ws[j:])
            if rest and not any(rest.startswith(x) for x in ("ekaṃ ", "dve ", "tayo ", "khandh", "mahābhūt")):
                keys = [E.member_of(w) for w in mem]
                mem_vi = ", ".join(E.by_key[k].vi for k in keys[:-1]) + (" và " if len(keys) > 1 else "") \
                    + E.by_key[keys[-1]].vi
                r = E._try(pv0, rest)
                if r is not None:
                    E.fired["member after the product list"] += 1
                    with_ca = mem[0].endswith("ñca") or any(rest.startswith(x) for x in T.CA_PRODUCTS)
                    item = f"{r} {mem_vi}"
                    if len(keys) > 1:                     # one matter cannot be both: «…, gồm loại A, cùng loại B»
                        kinds = [f"loại {E.by_key[k].vi}" for k in keys]
                        item = f"{r}, gồm {', '.join(kinds[:-1])}, cùng {kinds[-1]}"
                    if not pre:
                        return item
                    return f"{pv0(pre)}{' và ' if with_ca else ', '}{item}"
        return pv0(p)

    T.products_vi = products_vi
    T.CA_PRODUCTS["āpodhātu ca"] = WATER
    T.FIXED_NP.setdefault("āpodhātu", WATER)
    for k, v in list(T.FIXED_NP.items()):           # «Phoṭṭhabbāyatanaṃ cakkhāyatanassa…pe… rasāyatanassa»
        if k.endswith("āyatanaṃ"):
            T.PLEX.setdefault(k[:-1] + "ssa", ("D", v))
    for mb in E.members:                             # «anidassanaappaṭighānañca cittasamuṭṭhānānaṃ rūpānaṃ»
        for k, (c, v) in [(k, cv) for k, cv in T.PLEX.items() if cv[0] == "D" and " " in k or k.endswith("rūpānaṃ")]:
            if not k.startswith(tuple(m.tok for m in E.members)) and "§" not in k:
                T.PLEX.setdefault(f"{mb.tok}ānañca {k}", ("D+", f"{v} {mb.vi}"))


def make_engine():
    E = B13.make_engine("2-17", MEMBERS, VOCAB)
    install_products(E)
    return E


def main():
    E = make_engine()
    E.run(NAME, "adh-2-17", NOTES_MD,
          lambda e: TR.generic_notes(e, NAME, "2-17-sanidassanasappatighattika", VOCAB, EXTRA, REUSED), REUSED)


if __name__ == "__main__":
    main()
