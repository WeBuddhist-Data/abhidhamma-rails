"""pi-7 Paṭṭhāna, Vietnamese plain RAILS: chapter 4-01-kilesagocchaka (the defilement cluster, eight pairs, and the
final pairs «Piṭṭhidukaṃ», eighteen pairs).

Built on build_rails_3-03_vi (the gocchaka-pattern setter: Cluster, gocchaka_pairs8, Gocchaka; importlib, read-only)
and the strings of 3-10 (build_rails_3-10_vi, read-only; it chains 3-03 … 3-08). This file gives the cluster (kilesa
«phiền não», saṃkilesika / saṃkiliṭṭha, pi-1 / termbase), the eighteen final pairs (pi-1 / termbase) and the chapter's
own strings. Exposed for the combined chapters (4-12 …): KILESA (Cluster), KILESA_PAIRS, PITTHI_PAIRS, PITTHI (key →
PairDef), PAIRS, TITLES, VOCAB, make_engine.

usage: python -I -X utf8 -B build_rails_4-01_vi.py            (build, check, write)
       python -I -X utf8 -B build_rails_4-01_vi.py --show a b (debug)
       python -I -X utf8 -B build_rails_4-01_vi.py --same     (compare with the chapter as written; writes nothing)
"""
import importlib.util
import pathlib
import sys

RAILS_DIR = pathlib.Path(r"D:\Work\OpenPecha\abhidhamma-rails\0-INBOX\temp\pipeline\pi-7-vi-ai\rails")
sys.path.insert(0, str(RAILS_DIR))
import build_rails_sample_vi as S  # noqa: E402  (read-only import; writes nothing)

cap, low = S.cap, S.low


def _load(fname, modname):
    spec = importlib.util.spec_from_file_location(modname, RAILS_DIR / fname)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


G = _load("build_rails_3-03_vi.py", "build_rails_3_03_vi__s41")        # gocchaka-pattern setter (read-only)
U = _load("build_rails_3-10_vi.py", "build_rails_3_10_vi__s41")        # 3-10's strings (read-only)
P, G7 = G.P, G.G7
_c, _n, PAT = G._c, G._n, G.PAT
NAME = "4-01-kilesagocchaka.md"
KIL_N = "phiền não"                                                                            # termbase / pi-1
KILESA = G.Cluster("kil", "kiles", KIL_N, obj=("saṃkilesik", "asaṃkilesik"),
                   obj_vi=(f"là đối tượng của {KIL_N}", f"không phải là đối tượng của {KIL_N}"))
KILESA_PAIRS = G.gocchaka_pairs8(
    KILESA, ["Kilesadukaṃ", "Saṃkilesikadukaṃ", "Saṃkiliṭṭhadukaṃ", "Kilesasampayuttadukaṃ",
             "Kilesasaṃkilesikadukaṃ", "Kilesasaṃkiliṭṭhadukaṃ", "Kilesakilesasampayuttadukaṃ",
             "Kilesavippayuttasaṃkilesikadukaṃ"],
    ("saṃkiliṭṭh", "asaṃkiliṭṭh"), (f"bị {KIL_N} làm vẩn đục", f"không bị {KIL_N} làm vẩn đục"))     # pi-1


def _m(key, stem, vi, first=""):
    """A final-pair member: an a-stem written as one word (first="") or after a fixed first word («dassanena »)."""
    return P.compound(key, vi, [first], stem)


DAS, BHA = "dứt bỏ bằng sự thấy chân lý", "dứt bỏ bằng sự tu tập"                            # pi-1
PITTHI_DEF = [   # (Pāli title, topic, (key, Pāli stem, first word, vi) × 2): pi-1 matrix / termbase titles
    ("Dassanenapahātabbadukaṃ", f"những gì cần {DAS}",
     ("das", "pahātabb", "dassanena ", f"cần {DAS}"), ("ndas", "pahātabb", "nadassanena ", f"không cần {DAS}")),
    ("Bhāvanāyapahātabbadukaṃ", f"những gì cần {BHA}",
     ("bha", "pahātabb", "bhāvanāya ", f"cần {BHA}"), ("nbha", "pahātabb", "nabhāvanāya ", f"không cần {BHA}")),
    ("Dassanenapahātabbahetukadukaṃ", f"những gì có gốc rễ cần {DAS}",
     ("dash", "pahātabbahetuk", "dassanena ", f"có gốc rễ cần {DAS}"),
     ("ndash", "pahātabbahetuk", "nadassanena ", f"không có gốc rễ nào cần {DAS}")),
    ("Bhāvanāyapahātabbahetukadukaṃ", f"những gì có gốc rễ cần {BHA}",
     ("bhah", "pahātabbahetuk", "bhāvanāya ", f"có gốc rễ cần {BHA}"),
     ("nbhah", "pahātabbahetuk", "nabhāvanāya ", f"không có gốc rễ nào cần {BHA}")),
    ("Savitakkadukaṃ", "những gì có sự hướng tâm",
     ("svt", "savitakk", "", "có sự hướng tâm"), ("avt", "avitakk", "", "không có sự hướng tâm")),
    ("Savicāradukaṃ", "những gì có sự duy trì tâm",
     ("svc", "savicār", "", "có sự duy trì tâm"), ("avc", "avicār", "", "không có sự duy trì tâm")),
    ("Sappītikadukaṃ", "những gì có sự hân hoan",
     ("spt", "sappītik", "", "có sự hân hoan"), ("apt", "appītik", "", "không có sự hân hoan")),
    ("Pītisahagatadukaṃ", "những gì có sự hân hoan đi kèm",
     ("pts", "pītisahagat", "", "có sự hân hoan đi kèm"), ("npts", "napītisahagat", "", "không có sự hân hoan đi kèm")),
    ("Sukhasahagatadukaṃ", "những gì có hạnh phúc đi kèm",
     ("sks", "sukhasahagat", "", "có hạnh phúc đi kèm"), ("nsks", "nasukhasahagat", "", "không có hạnh phúc đi kèm")),
    ("Upekkhāsahagatadukaṃ", "những gì có sự bình thản đi kèm",
     ("ups", "upekkhāsahagat", "", "có sự bình thản đi kèm"),
     ("nups", "naupekkhāsahagat", "", "không có sự bình thản đi kèm")),
    ("Kāmāvacaradukaṃ", "những gì thuộc cõi dục lạc",
     ("kmv", "kāmāvacar", "", "thuộc cõi dục lạc"), ("nkmv", "nakāmāvacar", "", "không thuộc cõi dục lạc")),
    ("Rūpāvacaradukaṃ", "những gì thuộc cõi hình sắc",
     ("rpv", "rūpāvacar", "", "thuộc cõi hình sắc"), ("nrpv", "narūpāvacar", "", "không thuộc cõi hình sắc")),
    ("Arūpāvacaradukaṃ", "những gì thuộc cõi không hình sắc",
     ("arpv", "arūpāvacar", "", "thuộc cõi không hình sắc"),
     ("narpv", "naarūpāvacar", "", "không thuộc cõi không hình sắc")),
    ("Pariyāpannadukaṃ", "những gì nằm trong các cõi tồn tại",
     ("pry", "pariyāpann", "", "nằm trong các cõi tồn tại"), ("apry", "apariyāpann", "", "không nằm trong các cõi tồn tại")),
    ("Niyyānikadukaṃ", "những gì dẫn đến giải thoát",
     ("nyy", "niyyānik", "", "dẫn đến giải thoát"), ("anyy", "aniyyānik", "", "không dẫn đến giải thoát")),
    ("Niyatadukaṃ", "những gì cố định",
     ("nyt", "niyat", "", "cố định"), ("anyt", "aniyat", "", "không cố định")),
    ("Sauttaradukaṃ", "những gì còn có điều cao hơn",
     ("sut", "sauttar", "", "còn có điều cao hơn"), ("anut", "anuttar", "", "không có điều gì cao hơn")),
    ("Saraṇadukaṃ", "những gì có xung đột",
     ("srn", "saraṇ", "", "có xung đột"), ("arn", "araṇ", "", "không có xung đột")),
]
PITTHI_PAIRS = [P.PairDef(t, tp, _m(a[0], a[1], a[3], a[2]), _m(b[0], b[1], b[3], b[2]))
                for t, tp, a, b in PITTHI_DEF]
PITTHI = {pd.title: pd for pd in PITTHI_PAIRS}
PAIRS = KILESA_PAIRS + PITTHI_PAIRS
TITLES = {"Kilesagocchakaṃ": P.gocchaka_title(KIL_N), "Piṭṭhidukaṃ": "Bộ đôi cuối"}            # termbase / pi-1
KINDS = {}
THINGS = {   # the ten kilesa words and the piṭṭhi nouns outside a slot: vi → (nominative, accusative, dative forms)
    "sự uể oải": (["thinaṃ"], ["thinaṃ"], ["thinassa"]),                                    # termbase / pi-1
    "sự xao động": (["uddhaccaṃ"], ["uddhaccaṃ"], ["uddhaccassa"]),
    "sự không biết hổ thẹn": (["ahirikaṃ"], ["ahirikaṃ"], ["ahirikassa"]),
    "sự không biết ghê sợ tội lỗi": (["anottappaṃ"], ["anottappaṃ"], ["anottappassa"]),
    "quan điểm": (["diṭṭhi"], ["diṭṭhiṃ"], ["diṭṭhiyā"]),
    "sự hoài nghi": (["vicikicchā"], ["vicikicchaṃ"], ["vicikicchāya"]),
    "sự kiêu mạn": (["māno"], ["mānaṃ"], ["mānassa"]),
    "sự hướng tâm": (["vitakko"], ["vitakkaṃ"], ["vitakkassa"]),
    "sự duy trì tâm": (["vicāro"], ["vicāraṃ"], ["vicārassa"]),
    "sự hân hoan": (["pīti"], ["pītiṃ"], ["pītiyā"]),
    "sự bình thản": (["upekkhā"], ["upekkhaṃ"], ["upekkhāya"]),
    "sự dễ chịu": (["sukhaṃ"], ["sukhaṃ"], ["sukhassa"]),                                   # termbase sukhaṃ
}


def things_vocab(table):
    nouns, ncase, plex, ca_prod, acc, noms = {}, {}, {}, {}, {}, {}
    for vi, (ns, as_, ds) in table.items():
        for f in ns + as_ + ds:
            nouns[f] = (vi + "{M}", False)
        for f in ns:
            ncase[f] = "N"
            plex[f], noms[f] = ("N", vi), vi
            plex[f + " ca"], ca_prod[f + " ca"] = ("N+", vi), vi
            nouns[f + " ca"] = (vi + "{M}", False)
        for f in as_:
            acc[f] = vi
            if f.endswith("ṃ"):
                cf = f[:-1] + "ñca"
                nouns[cf], acc[cf], ca_prod[cf] = (vi + "{M}", False), vi, vi
                plex[cf] = ("N+", vi)
        for f in ds:
            ncase[f] = "D"
            plex[f], plex[f + " ca"] = ("D", vi), ("D+", vi)
    return {"NOUNS": nouns, "NOUN_CASE": ncase, "PLEX": plex, "CA_PRODUCTS": ca_prod, "ACC_OBJ": acc, "NOMS": noms}


def _bd(t):
    return f"bộ đôi về {next(pd.topic for pd in PAIRS if pd.title == t)}"


KD, SKD, KSKD = _bd("Kilesadukaṃ"), _bd("Saṃkiliṭṭhadukaṃ"), _bd("Kilesasaṃkiliṭṭhadukaṃ")
KSD = _bd("Kilesasampayuttadukaṃ")
DD, DHD, BHD = _bd("Dassanenapahātabbadukaṃ"), _bd("Dassanenapahātabbahetukadukaṃ"), \
    _bd("Bhāvanāyapahātabbahetukadukaṃ")
SVD, SVCD, SPD = _bd("Savitakkadukaṃ"), _bd("Savicāradukaṃ"), _bd("Sappītikadukaṃ")
PSD, SKSD, NYD, ARD = _bd("Pītisahagatadukaṃ"), _bd("Sukhasahagatadukaṃ"), _bd("Niyyānikadukaṃ"), \
    _bd("Arūpāvacaradukaṃ")
LOKI = "bộ đôi về thế gian trong bộ đôi xen giữa nhỏ"                                       # (3-03 …)
_v6 = ("mục về sự tùy thuộc, mục về sự cùng sinh, mục về sự làm điều kiện, mục về sự nương tựa, mục về sự hòa lẫn "
       "và mục về sự gắn liền")
V6 = cap(_v6)
SAH, PUR = _c("sahajāta"), _c("purejāta")
ALL_4_01 = {   # the chapter's notes (termbase: ghaṭanādhipatipi, pākatikā, dutiyavāra-, likhitaṃ, kammāni, passitvā,
    # arūpamissake, pahātabbabhājanakāraṇe, āmasanā, suddhake, uddharitabbo, vibhajitabbo, ninnānā, ekoyeva)
    "(cakkaṃ, saṃkhittaṃ)": "(vòng xoay, đã được tóm lược)",
    "(arūpe dosamūlakaṃ natthi)": "(ở cõi không hình sắc không có chuỗi khởi đầu bằng sự sân hận)",
    "(evaṃ navapi pañhā kātabbā)": "(cả chín câu hỏi cũng nên được làm như vậy)",      # (= 3-09)
    "(Evaṃ sabbe paccayā kātabbā.)": "(Tất cả các điều kiện nên được làm như vậy.)",
    "(Evaṃ itare dve gaṇanāpi sahajātavāropi kātabbo.)":
        "(Hai cách đếm còn lại và mục về sự cùng sinh cũng nên được làm như vậy.)",
    "(Ārammaṇapaccaye nokilesamūle pañca viññāṇā kātabbā.)":
        f"(Trong {_c('ārammaṇa')}, ở chuỗi khởi đầu bằng hiện tượng không phải là {KIL_N}, năm loại thức nên được "
        "làm.)",
    "(Cakkaṃ. Evaṃ nava pañhā kātabbā.)": "(Vòng xoay. Chín câu hỏi nên được làm như vậy.)",
    "(evaṃ nahetupañhā cattāri kātabbā.)": f"(bốn câu hỏi về {_n('hetu')} nên được làm như vậy.)",
    "(Mūlaṃ pucchitabbaṃ.)": "(Phần khởi đầu nên được hỏi.)",
    "(saṃkhittaṃ. Vitthāretabbaṃ.)": "(đã được tóm lược. Nên được trình bày chi tiết.)",
    "(saṃkhittaṃ. Sahajātaṃ sahajātasadisaṃ, purejātaṃ purejātasadisaṃ.)":
        f"(đã được tóm lược. Cùng sinh giống như {SAH}, sinh trước giống như {PUR}.)",
    "(sahajātaṃ sahajātasadisaṃ, purejātaṃ purejātasadisaṃ.)":
        f"(cùng sinh giống như {SAH}, sinh trước giống như {PUR}.)",
    "(yathā lokiyadukaṃ, evaṃ ninnānākaraṇaṃ.)": "(cũng như bộ đôi về thế gian, như vậy, không có sự khác biệt.)",
    "(Yathā lokiyadukaṃ, evaṃ ninnānākaraṇaṃ.)": "(Cũng như bộ đôi về thế gian, như vậy, không có sự khác biệt.)",
    "(kusalattikasadisaṃ)": "(giống như bộ ba về thiện)",
    "(Kilesasampayuttadukaṃ saṃkiliṭṭhadukasadisaṃ, ninnānākaraṇaṃ.)":
        f"({cap(KSD)} giống như {SKD}, không có sự khác biệt.)",
    "(Evaṃ paṭiccavāropi sahajātavāropi paccayavāropi nissayavāropi saṃsaṭṭhavāropi sampayuttavāropi "
    "kilesadukasadisā. Ninnānākaraṇaṃ. Āmasanaṃ nānaṃ.)":
        f"({V6} cũng giống như {KD}. Không có sự khác biệt. Sự đề cập là điểm khác.)",
    "(evaṃ cattāri, kilesadukasadisaṃ.)": f"(như vậy có bốn, giống như {KD}.)",
    "(itare dve kilesadukasadisā, ghaṭanārammaṇāpi kilesadukasadisā)":
        f"(hai câu còn lại giống như {KD}, {_c('ārammaṇa')} trong các kết hợp cũng giống như {KD})",
    "(Itare dvepi kilesadukasadisā. Ghaṭanādhipatipi.)":
        f"(Cả hai câu còn lại cũng giống như {KD}. {cap(_c('adhipati'))} trong các kết hợp cũng vậy.)",
    "(kilesadukasadisā)": f"(giống như {KD})",
    "(Itare dve anantarā kilesadukasadisā, ninnānākaraṇā. Ghaṭanānantarampi sabbe paccayā kilesadukasadisā, "
    "ninnānākaraṇā. Upanissaye lokuttaraṃ natthi, idaṃ dukaṃ kilesadukasadisaṃ, ninnānākaraṇaṃ.)":
        f"(Hai câu còn lại ở {_c('anantara')} giống như {KD}, không có sự khác biệt. {cap(_c('anantara'))} trong các "
        f"kết hợp và tất cả các điều kiện cũng giống như {KD}, không có sự khác biệt. Trong {_c('upanissaya')} không "
        f"có điều vượt thế gian, bộ đôi này giống như {KD}, không có sự khác biệt.)",
    "(Itarepi tīṇi kātabbā.)": "(Ba câu còn lại cũng nên được làm.)",
    "(Dve adhipati tīṇipi kātabbā, itare dvepi tīṇi kātabbā.)":
        "(Hai loại chủ đạo nên được làm ở cả ba, ở hai câu còn lại cũng nên được làm cả ba.)",
    "(navapi kātabbā, āvajjanāpi vuṭṭhānampi natthi)":
        "(cả chín nên được làm, sự hướng đến và sự xuất khỏi cũng không có)",
    "(purejātapaccayo pacchājātapaccayopi natthi)": f"({PUR} và {_c('pacchājāta')} cũng không có)",
    "(Navapi, tīṇiyeva padā kātabbā.)": "(Cả chín, chỉ ba thuật ngữ nên được làm.)",
    "(Kilesasaṃkiliṭṭhadukasadisaṃ ninnānākaraṇaṃ, sabbe vārā.)":
        f"(Giống như {KSKD}, không có sự khác biệt, tất cả các mục.)",
    "(Itare dve gaṇanāpi sahajātavāropi kātabbo.)": "(Hai cách đếm còn lại và mục về sự cùng sinh cũng nên được làm.)",
    "(Itare dve gaṇanāpi nissayavāropi kātabbo.)": "(Hai cách đếm còn lại và mục về sự nương tựa cũng nên được làm.)",
    "(saṃkhittaṃ, purejātasadisaṃ)": f"(đã được tóm lược, giống như {PUR})",
    "(yathā dassanadukaṃ, evaṃ vitthāretabbaṃ, ninnānākaraṇaṃ)":
        f"(cũng như {DD}, nên được trình bày chi tiết như vậy, không có sự khác biệt)",
    "(Paccayavārapaccanīye nahetupaccaye uddhaccasahagate tīṇi, moho uddharitabbo. Sabbepi vārā dassanadukasadisā, "
    "uddhaccapaccanīyampi nānaṃ.)":
        f"(Trong chiều nghịch của mục về sự làm điều kiện, ở {_n('hetu')}, ở phần có sự xao động đi kèm có ba, sự si "
        f"mê nên được trích xuất. Tất cả các mục cũng giống như {DD}, chiều nghịch về sự xao động cũng là điểm "
        "khác.)",
    "(dassanadukasadisā bhāvanā ninnānākaraṇā)": f"(phần về sự tu tập giống như {DD}, không có sự khác biệt)",
    "(Sabbapaccayā dassanadukasadisā, bhāvanā ninnānākaraṇā.)":
        f"(Tất cả các điều kiện giống như {DD}, phần về sự tu tập không có sự khác biệt.)",
    "(Paccanīyavibhaṅgo dassanadukasadiso vibhajitabbo. Evaṃ tīṇi gaṇanāpi gaṇetabbā.)":
        f"(Phần phân tích chiều nghịch nên được phân tích giống như {DD}. Ba cách đếm cũng nên đếm như vậy.)",
    "(paṭiccasadisaṃ, saṃkhittaṃ)": f"(giống như {PAT}, đã được tóm lược)",
    "(Avasesesu dvīsu anantarūpanissayo, pakatūpanissayo.)":
        "(Ở hai câu còn lại: nương tựa mạnh mẽ theo sự kế cận, nương tựa mạnh mẽ tự nhiên.)",
    "(Saṃkhittaṃ. Vatthupurejātaṃ saṃkhittaṃ.)": "(Đã được tóm lược. Sinh trước theo chỗ dựa đã được tóm lược.)",
    "(Vatthupurejātaṃ saṃkhittaṃ.)": "(Sinh trước theo chỗ dựa đã được tóm lược.)",
    "(Evaṃ paṭiccavāropi sahajātavāropi paccayavāropi nissayavāropi saṃsaṭṭhavāropi sampayuttavāropi dassanena "
    "pahātabbahetukadukasadisā. Uddhaccasahagato moho vicikicchāsahagatamohaṭṭhāne ṭhapetabbo.)":
        f"({V6} cũng giống như {DHD}. Sự si mê có sự xao động đi kèm nên được đặt vào chỗ của sự si mê có sự hoài "
        "nghi đi kèm.)",
    "(dassanena pahātabbahetukadukasadisā)": f"(giống như {DHD})",
    "(ārabbha dassanena pahātabbahetukadukasadisā)": f"(theo cách “lấy làm đối tượng”, giống như {DHD})",
    "(ghaṭanārammaṇā tīṇipi kātabbā)": f"({_c('ārammaṇa')} trong các kết hợp cũng nên được làm cả ba)",
    "(Anantarapaccaye nabhāvanāya pahātabbahetukakāraṇā vicikicchāsahagato moho na kātabbo, uddhaccasahagato moho "
    "kātabbo.)":
        f"(Trong {_c('anantara')}, vì lý do của hiện tượng không có gốc rễ nào cần {BHA}, sự si mê có sự hoài nghi đi "
        "kèm không nên được làm, sự si mê có sự xao động đi kèm nên được làm.)",
    "(ghaṭanūpanissayāpi tīṇipi kātabbā)": f"({_c('upanissaya')} trong các kết hợp cũng nên được làm cả ba)",
    "(nabhāvanāya pahātabbabhājanakāraṇe nānākkhaṇikā labbhati )":
        f"(do phần phân chia về hiện tượng không cần {BHA}, khác thời điểm có thể có)",       # (stray space dropped)
    "(Saṃkhittaṃ. Yathā dassanena pahātabbahetukadukaṃ evaṃ bhāvanāya pahātabbahetukapaccayāpi paccanīyāpi "
    "vibhāgopi gaṇanāpi ninnānākaraṇā.)":
        f"(Đã được tóm lược. Cũng như {DHD}, các điều kiện, chiều nghịch, sự phân chia và các cách đếm của {BHD} cũng "
        "như vậy, không có sự khác biệt.)",
    "(Parantena sakabhaṇḍachandarāgopi kātabbo.)":
        "(Ở phần cuối, sự tham muốn đối với tài sản của mình cũng nên được làm.)",
    "(Parantena \"sakabhaṇḍachandarāgo\"ti kātabbaṃ.)":
        "(Ở phần cuối, nên làm là “sự tham muốn đối với tài sản của mình”.)",
    "(Savitakkamūlakā avasesā dve pañhā kātabbā, ahetukaṃ ninnānaṃ.)":
        "(Hai câu hỏi còn lại của chuỗi khởi đầu bằng hiện tượng có sự hướng tâm nên được làm, phần không có gốc rễ "
        "không khác.)",
    "(Saṃkhittaṃ. Hetupaccayasadisaṃ. \"Ahetuka\"nti niyāmetabbaṃ.)":
        f"(Đã được tóm lược. Giống như {_c('hetu')}. Nên được xác định là “không có gốc rễ”.)",
    "(Avasesā dve pañhā hetupaccayasadisā ninnānā, ahetukanti niyāmetabbaṃ.)":
        f"(Hai câu hỏi còn lại giống như {_c('hetu')}, không có sự khác biệt, nên được xác định là “không có gốc "
        "rễ”.)",
    "(paṭisandhiyāpi dve)": "(ở sự kết nối tái sinh cũng có hai)",
    "(paṭisandhiyāpi pavattisadisāyeva)": "(ở sự kết nối tái sinh cũng giống hệt như đời sống)",
    "(paṭisandhikkhaṇe dve kātabbā)": "(khoảnh khắc kết nối tái sinh, hai câu nên được làm)",
    "(tīṇi, paṭisandhiyāpi)": "(có ba, ở sự kết nối tái sinh cũng vậy)",
    "(Nava pañhā kātabbā. \"Ahetukā\"ti niyāmetabbā tīṇiyeva. Moho uddharitabbo, yathā paṭiccavāre "
    "hetupaccayasadisāyeva pañhā pañcaviññāṇā atirekā moho vitakkaṃ.)":
        f"(Chín câu hỏi nên được làm. Chỉ ba câu nên được xác định là “không có gốc rễ”. Sự si mê nên được trích "
        f"xuất, cũng như trong {PAT}, các câu hỏi giống hệt như {_c('hetu')}, năm loại thức là phần thêm, sự si mê, "
        "sự hướng tâm.)",
    "(Evaṃ cha pañhā kātabbā anulomasadisā, ahetukāti niyāmetabbā, tīṇiyeva, moho uddharitabbo.)":
        "(Sáu câu hỏi nên được làm như vậy, giống như chiều thuận, nên được xác định là “không có gốc rễ”, chỉ ba, sự "
        "si mê nên được trích xuất.)",
    "(heṭṭhā likhitaṃ lekhaṃ iminā kāraṇena daṭṭhabbaṃ)": "(phần đã được ghi ở trên nên được xem theo cách này)",
    "(tīṇipi upanissayā sabbattha kātabbā)": "(cả ba loại nương tựa mạnh mẽ nên được làm ở mọi chỗ)",
    "(tīṇipi upanissayā)": "(cả ba loại nương tựa mạnh mẽ)",
    "(dutiyavāre likhitapadā sabbe kātabbā)": "(tất cả các thuật ngữ đã được ghi ở lần thứ hai nên được làm)",
    "(tīṇi, pacchājātā)": "(có ba, sinh ra sau)",
    "(Evaṃ cattāri, sahajātāpi nānākkhaṇikāpi kātabbā.)":
        "(Như vậy có bốn, cùng sinh và khác thời điểm cũng nên được làm.)",
    "(ekaṃ, paṭiccasadisaṃ)": f"(có một, giống như {PAT})",
    "(paṭisandhikkhaṇe sahajātāpi dvepi kātabbā)":
        "(khoảnh khắc kết nối tái sinh, cả hai câu cùng sinh cũng nên được làm)",
    "(paṭisandhikkhaṇe, tīṇi)": "(khoảnh khắc kết nối tái sinh, có ba)",
    "(Yathā savitakkadukaṃ, evaṃ kātabbaṃ, ninnānākaraṇaṃ. Idha magge cattāri kātabbāni. Savicāraduke imaṃ "
    "nānākaraṇaṃ.)":
        f"(Cũng như {SVD}, nên được làm như vậy, không có sự khác biệt. Ở đây, trong {_c('magga')}, bốn câu nên được "
        f"làm. Trong {SVCD}, đây là điểm khác biệt.)",
    "(Yathā savitakkadukaṃ sabbattha, evaṃ sappītikadukaṃ kātabbaṃ, sabbattha pavattipaṭisandhi navapi pañhā.)":
        f"(Cũng như {SVD} ở mọi chỗ, {SPD} nên được làm như vậy, ở mọi chỗ đời sống và sự kết nối tái sinh, cả chín "
        "câu hỏi.)",
    "(yāva asaññasattāpi)": f"(cũng {P.YAVA_A})",
    "(Saṃkhittaṃ. Yathā savitakkaduke anulomapaccayavāraṃ, evaṃ pavattipaṭisandhi nava pañhā paripuṇṇā pīti "
    "ninnānākaraṇā.)":
        f"(Đã được tóm lược. Cũng như chiều thuận của mục về sự làm điều kiện ở {SVD}, như vậy đời sống và sự kết "
        "nối tái sinh, chín câu hỏi đầy đủ, sự hân hoan không có sự khác biệt.)",
    "(Pavattipaṭisandhi kātabbā paṭiccavārasadisā, yāva asaññasattā.)":
        f"(Đời sống và sự kết nối tái sinh nên được làm giống như {PAT}, {P.YAVA_A}.)",
    "(Anulomasadisā nava pañhā, pavattiyeva paṭisandhi natthi, ekoyeva moho.)":
        "(Chín câu hỏi giống như chiều thuận, chỉ trong đời sống, không có phần về sự kết nối tái sinh, chỉ một sự si mê.)",
    "(dutiyavārasadisaṃ)": "(giống như lần thứ hai)",
    "(sahajātāpi nānākkhaṇikāpi kātabbā… dve nānākkhaṇikā)":
        "(cùng sinh và khác thời điểm cũng nên được làm… hai câu khác thời điểm)",
    "(saṃkhittaṃ. Savitakkadukasadisaṃ kātabbaṃ.)": f"(đã được tóm lược. Nên được làm giống như {SVD}.)",
    "(Paccanīyavibhaṅgagaṇanāpi savitakkadukasadisā. Yadipi na sameti imaṃ anulomaṃ paccavekkhitvā gaṇetabbaṃ, "
    "itare dve gaṇanā gaṇetabbā.)":
        f"(Phần phân tích chiều nghịch và cách đếm cũng giống như {SVD}. Nếu có chỗ không khớp, nên đếm sau khi đã quán "
        "xét chiều thuận này, hai cách đếm còn lại nên đếm.)",
    "(evaṃ pītisahagatadukaṃ vitthāretabbaṃ, sappītikadukasadisaṃ ninnānākaraṇaṃ, āmasanaṃ ninnānaṃ.)":
        f"({PSD} nên được trình bày chi tiết như vậy, giống như {SPD}, không có sự khác biệt, sự đề cập không khác.)",
    "(Evaṃ sukhasahagatadukaṃ vitthāretabbaṃ, yathā sappītikadukassa anulomapaṭiccavāro.)":
        f"({cap(SKSD)} nên được trình bày chi tiết như vậy, như chiều thuận của {PAT} của {SPD}.)",
    "(mūlaṃ kātabbaṃ.)": "(phần khởi đầu nên được làm.)",
    "(mūlaṃ kātabbaṃ)": "(phần khởi đầu nên được làm)",
    "(Yathā sappītike nahetupaccayasadisaṃ, ninnānaṃ sabbatthameva nava pañhā.)":
        f"(Cũng như ở phần về những gì có sự hân hoan, giống như {_n('hetu')}, không khác, ở mọi chỗ đều có chín câu "
        "hỏi.)",
    "(Evaṃ itare dve gaṇanāpi sahajātavāropi paṭiccavārasadisā. Paccayavāre pavattipi paṭisandhipi vitthāretabbā, "
    "yathā sappītikadukapaccayavārapaccanīyepi pavatte vatthu ca vitthāretabbaṃ, yathā sappītikaduke ekoyeva moho, "
    "evaṃ itare dve gaṇanāpi nissayavāropi saṃsaṭṭhavāropi sampayuttavāropi yathā sappītikadukaṃ, evaṃ kātabbaṃ.)":
        f"(Như vậy, hai cách đếm còn lại và mục về sự cùng sinh cũng giống như {PAT}. Trong mục về sự làm điều kiện, "
        f"đời sống và sự kết nối tái sinh nên được trình bày chi tiết, cũng như trong chiều nghịch của mục về sự làm "
        f"điều kiện ở {SPD}, trong đời sống chỗ dựa cũng nên được trình bày chi tiết, cũng như ở {SPD} chỉ một sự si "
        "mê, hai cách đếm còn lại, mục về sự nương tựa, mục về sự hòa lẫn và mục về sự gắn liền cũng vậy: cũng như "
        f"{SPD}, nên được làm như vậy.)",
    "(Ārammaṇepi adhipatiyāpi sappītikadukasadisā, sukhanti nānākaraṇaṃ.)":
        f"(Ở {_c('ārammaṇa')} và {_c('adhipati')} cũng giống như {SPD}, “sự dễ chịu” là điểm khác biệt.)",
    "(Mūlaṃ. Tīṇipi sappītikadukasadisā.)": f"(Phần khởi đầu. Cả ba cũng giống như {SPD}.)",
    "(dutiyagamanasadisaṃ)": "(giống như hướng đi thứ hai)",                          # termbase
    "(Cha kammāni cattāri sahajātāpi nānākkhaṇikāpi kātabbā, dve nānākkhaṇikā.)":
        f"(Sáu {_c('kamma')}, bốn câu cùng sinh và khác thời điểm cũng nên được làm, hai câu khác thời điểm.)",
    "(Evaṃ paccanīyavibhaṅgopi gaṇanāpi sappītikadukasadisaṃ kātabbaṃ, yadipi vimati atthi anulomaṃ passitvā "
    "gaṇetabbaṃ.)":
        f"(Phần phân tích chiều nghịch và các cách đếm cũng nên được làm như vậy, giống như {SPD}, nếu có chỗ "
        "nghi ngờ, nên đếm sau khi xem xét chiều thuận.)",
    "(Sappītikadukasadisaṃ, anulome navapi pañhā.)": f"(Giống như {SPD}, trong chiều thuận có cả chín câu hỏi.)",
    "(yathā savitakkadukasadisaṃ paccayavāre nānākaraṇaṃ. \"Upekkha\"nti navapi pañhā kātabbā, "
    "paṭisandhipavattipi vatthupi.)":
        f"(theo cách giống như {SVD}, trong mục về sự làm điều kiện có điểm khác biệt. Cả chín câu hỏi nên được làm "
        "là “sự bình thản”, cả sự kết nối tái sinh, đời sống và chỗ dựa.)",
    "(Evaṃ navapi pañhā pavattipaṭisandhiyo yathā savitakkadukassa evaṃ kātabbā. Tīṇiyeva moho, pavatte vatthupi "
    "kātabbā.)":
        f"(Cả chín câu hỏi, đời sống và sự kết nối tái sinh, nên được làm như vậy, như của {SVD}. Chỉ ba câu có sự si "
        "mê, trong đời sống chỗ dựa cũng nên được làm.)",
    "(Yathā savitakkadukaṃ sampayuttavāro evaṃ kātabbo.)":
        f"(Mục về sự gắn liền nên được làm như vậy, như {SVD}.)",
    "(Evaṃ pañca pañhā yathā savitakkaduke evaṃ kātabbā.)":
        f"(Năm câu hỏi nên được làm như vậy, như ở {SVD}.)",
    "(Evaṃ cattāri pañhā yathā savitakkadukassa.)": f"(Như vậy, bốn câu hỏi, như của {SVD}.)",
    "(Yathā sappītikadukaṃ evaṃ ārammaṇampi adhipatipi vitthāretabbā, \"upekkhā\"ti nānaṃ.)":
        f"(Cũng như {SPD}, {_c('ārammaṇa')} và {_c('adhipati')} cũng nên được trình bày chi tiết như vậy, “sự bình "
        "thản” là điểm khác.)",
    "(tīṇi upanissayā dutiyagamanasadisā)": "(ba loại nương tựa mạnh mẽ giống như hướng đi thứ hai)",
    "(sappītikadukasadisā)": f"(giống như {SPD})",
    "(Cattāri sahajātā nānākkhaṇikā kātabbā, dve nānākkhaṇikā ca.)":
        "(Bốn câu cùng sinh, khác thời điểm nên được làm, và hai câu khác thời điểm.)",
    "(Imāni paccayāni sappītikakaraṇena vibhajitabbāni.)":
        f"(Các điều kiện này nên được phân tích theo cách làm của {SPD}.)",
    "(Evaṃ paccanīyavibhaṅgopi itare tīṇi gaṇanāpi sappītikadukasadisā kātabbā.)":
        f"(Phần phân tích chiều nghịch và ba cách đếm còn lại cũng nên được làm như vậy, giống như {SPD}.)",
    "(itare dve pākatikā)": "(hai câu còn lại theo cách thông thường)",
    "(Avasesā tīṇi pākatikā. Saṃkhittaṃ.)": "(Ba câu còn lại theo cách thông thường. Đã được tóm lược.)",
    "(Avasesā gaṇanāpi sahajātavāropi kātabbo.)": "(Các cách đếm còn lại và mục về sự cùng sinh cũng nên được làm.)",
    "(paṭiccasadisā. Mūlaṃ kātabbaṃ.)": f"(giống như {PAT}. Phần khởi đầu nên được làm.)",
    "(suddhake arūpamissake ca \"vipāka\"nti niyāmetabbaṃ, rūpamissake natthi. Saṃkhittaṃ)":
        "(ở phần đơn thuần và phần pha lẫn với phi vật chất nên được xác định là “quả của nghiệp”, ở phần pha lẫn "
        "với vật chất thì không có. Đã được tóm lược)",
    "(Nakāmāvacaraṃ paṭiccavārasadisaṃ ninnānaṃ, idha sabbe mahābhūtā kātabbā.)":
        f"(Hiện tượng không thuộc cõi dục lạc giống như {PAT}, không khác, ở đây tất cả các yếu tố cơ bản nên được "
        "làm.)",
    "(yāva asaññasattā, itare pañcapi pañhā, anulomaṃ kātabbaṃ)":
        f"({P.YAVA_A}, cả năm câu hỏi còn lại, chiều thuận nên được làm)",
    "(saṃkhittaṃ. Mūlaṃ. Itarepi pañhā kātabbā)":
        "(đã được tóm lược. Phần khởi đầu. Các câu hỏi còn lại cũng nên được làm)",
    "(yāva ajjhattikaṃ mahābhūtaṃ)": "(cho đến yếu tố cơ bản thuộc phần bên trong)",
    "(suddhike arūpe ca missake ca \"vipāka\"nti niyāmetabbaṃ)":
        "(ở phần đơn thuần, ở phần phi vật chất và ở phần pha lẫn nên được xác định là “quả của nghiệp”)",
    "(anulomaṃ)": "(chiều thuận)",
    "(paccanīyaṃ)": "(chiều nghịch)",
    "(Yathā cūḷantaraduke lokiyadukaṃ. Evaṃ imampi dukaṃ kātabbaṃ, ninnānākaraṇaṃ.)":
        f"(Cũng như {LOKI}. Bộ đôi này cũng nên được làm như vậy, không có sự khác biệt.)",
    "(yāva asaññasattā kātabbā)": f"(nên được làm {P.YAVA_A})",                      # (3-01 «… kātabbaṃ»)
    "(arūpadukasadisā kātabbā)": f"(nên được làm giống như {ARD})",
    "(arūpadukasadisā kātabbā, āmasanā nānāpadāyeva)":
        f"(nên được làm giống như {ARD}, sự đề cập chỉ là các thuật ngữ khác nhau)",
    "(saṃkhittaṃ. Pañcapi pañhā kātabbā. Yathā niyyānikadukaṃ evaṃ paṭiccavāropi sahajātavāropi paccayavāropi "
    "nissayavāropi saṃsaṭṭhavāropi sampayuttavāropi kātabbā, ninnānākaraṇaṃ āmasanaṃ nānaṃ)":
        f"(đã được tóm lược. Cả năm câu hỏi nên được làm. Cũng như {NYD}, {_v6} cũng nên được làm như vậy, không có sự "
        "khác biệt, sự đề cập là điểm khác)",
    "(niyyānikadukasadisā ninnānākaraṇā)": f"(giống như {NYD}, không có sự khác biệt)",
    "(arūpadukasadisaṃ)": f"(giống như {ARD})",
    "(arūpāvacaradukasadisaṃ)": f"(giống như {ARD})",
    "(Yāva ajjhattikā mahābhūtā. Yathā cūḷantaraduke lokiyadukasadisaṃ ninnānākaraṇaṃ.)":
        f"(Cho đến các yếu tố cơ bản thuộc phần bên trong. Giống như {LOKI}, không có sự khác biệt.)",
    "(Pañca pañhā arūpāvacaradukasadisā, anulomapaṭiccasadisā.)":
        f"(Năm câu hỏi giống như {ARD}, giống như {PAT} trong chiều thuận.)",
    "(yathā arūpāvacaradukassa paccayavāropi evaṃ kātabbo)":
        f"(mục về sự làm điều kiện cũng nên được làm như vậy, như của {ARD})",
    "(Evaṃ itare dve gaṇanāpi nissayavāropi kātabbo, saṃsaṭṭhavārepi dve pañhā kātabbā sabbattha.)":
        "(Hai cách đếm còn lại và mục về sự nương tựa cũng nên được làm như vậy, trong mục về sự hòa lẫn cũng nên "
        "được làm hai câu hỏi ở mọi chỗ.)",
    "(arūpadukasadisaṃ, cattāri)": f"(giống như {ARD}, có bốn)",
    "(arūpadukasadisā)": f"(giống như {ARD})",
    "(anulomamātikā gahetabbā)": f"({G.Q.MAT_A} nên được lấy)",
}
ALL_4_01["(sahajātāpi nānākkhaṇikāpi kātabbā\x03 dve nānākkhaṇikā)"] = \
    ALL_4_01.pop("(sahajātāpi nānākkhaṇikāpi kātabbā… dve nānākkhaṇikā)")                      # (see SLIPS)
NOTES_4_01 = dict(ALL_4_01)
INLINE_4_01 = dict(ALL_4_01)
VOCAB = G7.merge(U.VOCAB, things_vocab(THINGS), {
    "SLIPS": [
        (r"paccavekkha(ti|nti) assāde(ti|nti) abhinanda(ti|nti)", r"paccavekkha\1, assāde\2 abhinanda\3",
         "missing comma between «paccavekkhati» and «assādeti abhinandati», rendered as meant"),
        (r"\b(attha|dhamma|nirutti|paṭibhāna)paṭisambhidāya", r"\1ppaṭisambhidāya",
         "spelling -paṭisambhidāya = -ppaṭisambhidāya (1-01)"),
        (r"samāpattiṃ uppādeti (?=[^\s,;.…(])", "samāpattiṃ uppādeti, ",
         "missing comma after «samāpattiṃ uppādeti» (^7-35-37, ^7-35-…), rendered as meant"),
        (r"ārammaṇādhipati sahajātādhipati\.", "ārammaṇādhipati, sahajātādhipati.",
         "missing comma between the two sub-kinds, rendered as meant"),
        (r"nabhāvanāya pahātabbassa, rāgassa", "nabhāvanāya pahātabbassa rāgassa",
         "misplaced comma in «nabhāvanāya pahātabbassa, rāgassa» (^7-35-42; cf. «nadassanena pahātabbassa rāgassa»)"),
        (r"diṭṭhi uppajjati appītike khandhe", "diṭṭhi uppajjati, appītike khandhe",
         "missing comma between two clauses (^7-35-154), rendered as meant"),
        (r"paṭisandhikkhaṇe… upekkhāsahagataṃ dhammaṃ paṭicca", "paṭisandhikkhaṇe…. Upekkhāsahagataṃ dhammaṃ "
         "paṭicca", "a new head with no full stop and no capital (^7-35-…), rendered as meant"),
        (r"abhinandati taṃ garuṃ katvā", "abhinandati, taṃ garuṃ katvā",
         "missing comma before «taṃ garuṃ katvā» (^7-35-…), rendered as meant"),
        (r"garuṃ katvā paccavekkhati viññāṇañcāyatanaṃ", "garuṃ katvā paccavekkhati, viññāṇañcāyatanaṃ",
         "missing comma before a cut object (^7-35-…), rendered as meant"),
        (r"anāgataṃsañāṇassa, parikammaṃ anāgataṃsañāṇassa", "anāgataṃsañāṇassa parikammaṃ anāgataṃsañāṇassa",
         "misplaced comma in «anāgataṃsañāṇassa, parikammaṃ» (^7-35-…), rendered as meant"),
        (r"\(sahajātāpi nānākkhaṇikāpi kātabbā… dve nānākkhaṇikā\)",
         "(sahajātāpi nānākkhaṇikāpi kātabbā\x03 dve nānākkhaṇikā)",
         "(technical) the «…» inside this note protected from the pañhā splitter; rendered «…»"),
        (r"rūpāvacarādhipati vipākaṃ, rūpāvacaraṃ ekaṃ", "rūpāvacarādhipati, vipākaṃ rūpāvacaraṃ ekaṃ",
         "misplaced comma (^7-35-231; vipākaṃ goes with ekaṃ khandhaṃ: ^7-35-199, -242, -269)"),
        (r"upapatticittassa sukhasahagataṃ bhavaṅgañca", "upapatticittassa, sukhasahagataṃ bhavaṅgañca",
         "missing comma between two pairs (^7-35-172), rendered as meant"),
        (r"vatthuṃ, araṇe khandhe", "vatthuṃ araṇe khandhe",
         "editorial comma inside the object list (^7-35-351, ^7-35-353)"),
        (r"uddhacca…", "uddhaccaṃ…", "slip uddhacca…pe… = uddhaccaṃ…pe… (^7-34-…)"),
    ],
    "LINE_FIX": [
        ("^7-35-71", ", cho sự hướng đến, cho sự si mê", ", cho sự hướng đến và cho sự si mê"),   # mohassa ca
        # «senāsanaṃ Xca Y-āya saddhāya…pe…»: the dative's attribute never on the first member, the verb before the
        # dative list (as the first and second narratives of the same segments)
        ("^7-35-173", "chỗ ở, sự dễ chịu có hạnh phúc đi kèm… cho niềm tin… cho sự mong ước… làm điều kiện bằng điều "
         "kiện nương tựa mạnh mẽ cho sự dễ chịu nơi thân, ",
         "chỗ ở và sự dễ chịu làm điều kiện bằng điều kiện nương tựa mạnh mẽ cho… niềm tin có hạnh phúc đi kèm… cho sự "
         "mong ước… cho sự dễ chịu nơi thân, "),
        ("^7-35-126", "chỗ ở và sự hướng tâm cho niềm tin có sự hướng tâm… cho trí tuệ… cho sự tham đắm… làm điều kiện "
         "bằng điều kiện nương tựa mạnh mẽ cho sự mong ước, ",
         "chỗ ở và sự hướng tâm làm điều kiện bằng điều kiện nương tựa mạnh mẽ cho niềm tin có sự hướng tâm… cho trí "
         "tuệ… cho sự tham đắm… cho sự mong ước, "),
        ("^7-35-160", "chỗ ở và sự hân hoan cho niềm tin có sự hân hoan… cho trí tuệ… cho sự tham đắm… cho sự si mê… cho "
         "sự kiêu mạn… cho quan điểm… cho sự mong ước… làm điều kiện bằng điều kiện nương tựa mạnh mẽ cho con đường, ",
         "chỗ ở và sự hân hoan làm điều kiện bằng điều kiện nương tựa mạnh mẽ cho niềm tin có sự hân hoan… cho trí "
         "tuệ… cho sự tham đắm… cho sự si mê… cho sự kiêu mạn… cho quan điểm… cho sự mong ước… cho con đường, "),
    ],
    "FIXED_NP": {"vicikicchañca sampayuttake ca khandhe vatthuñca": "sự hoài nghi, các khối gắn liền và chỗ dựa",
                 "uddhaccañca sampayuttake ca khandhe vatthuñca": "sự xao động, các khối gắn liền và chỗ dựa",
                 "cittasamuṭṭhānaṃ": "vật chất do tâm sinh ra"},                      # (^7-35-6: «rūpaṃ» missing)
    "CA_PRODUCTS": {"cittasamuṭṭhānañca": "vật chất do tâm sinh ra"},                  # (cut before «rūpaṃ»)
    "PLEX": {"xsksaṃ kāyaviññāṇaṃ": ("N", "thức qua thân có sự dễ chịu đi kèm"),        # user decision (body)
             "xsksaṃ kāyaviññāṇañca": ("N+", "thức qua thân có sự dễ chịu đi kèm"),
             "sakabhaṇḍe chandarāgo": ("N", "sự tham muốn đối với tài sản của mình"),
             "parabhaṇḍe chandarāgassa": ("D", "sự tham muốn đối với tài sản của người khác"),
             "xanytaṃ domanassaṃ": ("N", "nỗi buồn không cố định"),                      # (= 2-10)
             "xnytassa domanassassa": ("D", "nỗi buồn cố định"),
             "xanytā micchādiṭṭhi": ("N", "quan điểm sai lầm không cố định"),            # (= 2-10)
             "sakapariggahe chandarāgo": ("N", "sự tham muốn đối với những gì mình sở hữu"),
             "parapariggahe chandarāgassa": ("D", "sự tham muốn đối với những gì người khác sở hữu"),
             "dutiyassa jhānassa parikammañca": ("N+", "công việc chuẩn bị của tầng thiền thứ hai"),   # (1-01)
             "kāyaviññāṇadhātu": ("N", "yếu tố thức qua thân"),                          # (1-02 «yếu tố ý thức …»)
             "nirodhā vuṭṭhahantassa nevasaññānāsaññāyatanañca": (
                 "N+", "lĩnh vực không phải tri giác cũng không phải không tri giác của người đang xuất khỏi sự chấm "
                       "dứt")},                                                          # (1-02)
    "FRAG": {"dibbena": "bằng thiên nhãn", "ekaṃyeva": "chỉ có một",                     # (1-02 dibbena cakkhunā)
             "maggā vuṭṭhahitvā": "sau khi xuất khỏi con đường", "maggā": "sau khi xuất khỏi con đường",  # (1-01)
             "novigatapaccayena paccayo": f"làm điều kiện {S.nabl('vigata')}"},          # (as written: «novigata»)
    "PIECES": {"(saṃkhittaṃ).": "(đã được tóm lược)",                                # «. …» = «…» (1-01's cut rule)"novigatapaccayena paccayo": f"làm điều kiện {S.nabl('vigata')}",       # (as written: «novigata»)
               "yaṃ vatthuṃ āmasantassa micchattaniyatā khandhā uppajjanti":
                   "nơi người chạm đến chỗ dựa nào mà các khối cố định theo hướng sai lầm sinh khởi",   # (2-10 frame)
               "taṃ vatthu micchattaniyatānaṃ khandhānaṃ ārammaṇapaccayena paccayo":
                   f"chỗ dựa ấy làm điều kiện {S.instr('ārammaṇa')} cho các khối cố định theo hướng sai lầm"},
    "CLOSING": {"Dhammānulome dukapaṭṭhānaṃ niṭṭhitaṃ.":
                f"{P.PAIR_HEADINGS['Dhammānulome dukapaṭṭhānaṃ']} đã hoàn tất."},          # (= 2-17's closing)
    "INLINE_NOTES": INLINE_4_01,
    "NOTES": NOTES_4_01,
    "HEADINGS": {"(Catuttho bhāgo)": "(Phần thứ tư)",                                       # (3-01 «(Phần thứ ba)»)
                 "1-6. Paṭiccavārādi": "1-6. Mục về sự tùy thuộc và các mục khác",        # (coordinator, 4-02)
                 "4-5. Nissaya-saṃsaṭṭhavāro": "4-5. Mục về sự nương tựa và mục về sự hòa lẫn"},   # (3-02 «4-6. …»)
})
REUSED = [
    ("kilesā dhammā", "Các hiện tượng là phiền não", "1"),
    ("no kilesā dhammā", "Các hiện tượng không phải là phiền não", "1"),
    ("saṃkilesikā dhammā", "Các hiện tượng là đối tượng của phiền não", "1"),
    ("asaṃkilesikā dhammā", "Các hiện tượng không phải là đối tượng của phiền não", "1"),
    ("saṃkiliṭṭhā dhammā", "Các hiện tượng bị phiền não làm vẩn đục", "1"),
    ("asaṃkiliṭṭhā dhammā", "Các hiện tượng không bị phiền não làm vẩn đục", "1"),
    ("kilesasampayuttā dhammā", "Các hiện tượng gắn liền với phiền não", "1"),
    ("kilesavippayuttā dhammā", "Các hiện tượng không gắn liền với phiền não", "1"),
    ("kilesā ceva dhammā saṃkilesikā ca", "Các hiện tượng vừa là phiền não vừa là đối tượng của phiền não", "1"),
    ("saṃkilesikā ceva dhammā no ca kilesā", "Các hiện tượng là đối tượng của phiền não nhưng không phải là phiền não",
     "1"),
    ("kilesā ceva dhammā saṃkiliṭṭhā ca", "Các hiện tượng vừa là phiền não vừa bị phiền não làm vẩn đục", "1"),
    ("saṃkiliṭṭhā ceva dhammā no ca kilesā", "Các hiện tượng bị phiền não làm vẩn đục nhưng không phải là phiền não",
     "1"),
    ("kilesā ceva dhammā kilesasampayuttā ca", "Các hiện tượng vừa là phiền não vừa gắn liền với phiền não", "1"),
    ("kilesasampayuttā ceva dhammā no ca kilesā", "Các hiện tượng gắn liền với phiền não nhưng không phải là phiền não",
     "1"),
    ("Kilesagocchakaṃ", "Nhóm về phiền não", "1"),
    ("Piṭṭhidukaṃ", "Bộ đôi cuối", "1"),
] + [(f"(pi-1 matrix) {a[3]}", f"Các hiện tượng {a[3]}", "1") for _t, _tp, a, b in PITTHI_DEF] \
  + [(f"(pi-1 matrix) {b[3]}", f"Các hiện tượng {b[3]}", "1") for _t, _tp, a, b in PITTHI_DEF]
EXTRA = [
    ("Termbase notes (reported)", [
        ("na- members of the final pairs (Nakāmāvacaraṃ, Narūpāvacaro, Nadassanena pahātabbo …) and Nokilesaṃ",
         "pi-1 «không thuộc …», «không cần dứt bỏ …», «không phải là phiền não» (positive pair members, APPROVED §1, "
         "the coordinator's noX rule); the termbase «không phải loại …» is the paccanīya form: adherence misses, "
         "decision-level"),
        ("nadassanena / nabhāvanāya pahātabbahetuko", "pi-1 «không có gốc rễ nào cần dứt bỏ …» (the termbase pair "
         "entry «có gốc rễ cần dứt bỏ» is not contained): decision-level"),
        ("sukhaṃ / sukhassa (noun, in the sukhasahagata pair)", "termbase «sự dễ chịu»; the pair member is «có hạnh "
         "phúc đi kèm» (user decision); «sukhasahagataṃ kāyaviññāṇaṃ» «thức qua thân có sự dễ chịu đi kèm»"),
        ("Dassanenapahātabbadukaṃ / Bhāvanāyapahātabbadukaṃ (titles)", "no termbase heading entries: «Bộ đôi về những "
         "gì cần dứt bỏ bằng sự thấy chân lý / sự tu tập» from pi-1's members"),
        ("ceva (in «X ceva no ca Y»)", "APPROVED §4 (no direct equivalent): adherence miss, decision-level"),
        ("chandarāgo, sakapariggahe / parapariggahe, āmasantassa, Parantena, atirekā", "no entries: «sự tham muốn», "
         "«những gì mình / người khác sở hữu», «chạm đến», «ở phần sau», «phần thêm»"),
    ]),
    ("Unsure Pāli (translated as written)", [
        ("… kammapaccayena paccayo (…) …pe… novigatapaccayena paccayo. (^7-35-…)", "«novigata» in a positive chain "
         "(suspected slip for avigata): «làm điều kiện không do điều kiện đã mất đi», as written"),
        ("yaṃ vatthuṃ āmasantassa … (^7-35-331)", "āmasantassa where 2-10 has parāmasantassa: «người chạm đến»"),
        ("(saṃkhittaṃ). …Āsevanapaccayena paccayo… dve. (^7-34-61)", "«. …» rendered «…» (the dot before a cut)"),
        ("thinaṃ {thīnaṃ (sī. syā.)}", "«[khác chính tả (Sī., Syā.): thīnaṃ]»"),
        ("several missing commas, a missing full stop before a new head, «uddhacca…», «cittasamuṭṭhānaṃ.» without "
         "«rūpaṃ», «nabhāvanāya pahātabbassa, rāgassa», -paṭisambhidāya with one p", "rendered as meant (SLIPS)"),
    ]),
]
NOTES_MD = RAILS_DIR / "notes-rails-4-01.md"


def make_engine():
    return G.Gocchaka("4-01", KILESA, PAIRS, VOCAB, titles=TITLES, kinds=KINDS)


def main():
    E = make_engine()
    if len(sys.argv) > 1 and sys.argv[1] == "--same":
        G.same(E, NAME)
        return
    E.run(NAME, "adh-4-01", NOTES_MD, lambda e: G.gocchaka_notes(e, NAME, "4-01-kilesagocchaka", VOCAB, EXTRA,
                                                                   REUSED), REUSED)


if __name__ == "__main__":
    main()
