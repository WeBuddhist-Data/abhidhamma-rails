"""pi-7 Paṭṭhāna, Vietnamese plain RAILS: chapter 2-01-vitakkattika (the directed-thought triplet).

Built on build_rails_1-02_vi (the triplet-member slots, importlib, read-only), which runs every body frame of
build_rails_1-01_vi in a private instance. This file gives the three members and the chapter's new strings; later
chapters of the group (2-02 … 2-06) import it for the shared vocabulary (VOCAB_SHARED, PART_HEADINGS).

usage: python -I -X utf8 -B build_rails_2-01_vi.py            (build, check, write)
       python -I -X utf8 -B build_rails_2-01_vi.py --show a b (debug)
"""
import importlib.util
import pathlib
import re
import sys

RAILS_DIR = pathlib.Path(r"D:\Work\OpenPecha\abhidhamma-rails\0-INBOX\temp\pipeline\pi-7-vi-ai\rails")
sys.path.insert(0, str(RAILS_DIR))
import build_rails_sample_vi as S  # noqa: E402,F401  (read-only import; writes nothing)


def _load(fname, modname):
    spec = importlib.util.spec_from_file_location(modname, RAILS_DIR / fname)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


TR = _load("build_rails_1-02_vi.py", "build_rails_1_02_vi")      # triplet-slot setter (read-only)
NAME = "2-01-vitakkattika.md"

VITAKKA = "sự hướng tâm"          # vitakko (termbase)
VICARA = "sự duy trì tâm"         # vicāro (termbase)
MEMBERS = [
    TR.Member("savitakka", "savitakkasavicār", "có sự hướng tâm và sự duy trì tâm"),
    TR.Member("vicaramatta", "avitakkavicāramatt", "không có sự hướng tâm chỉ có sự duy trì tâm"),
    TR.Member("avitakka", "avitakkaavicār", "không có sự hướng tâm cũng không có sự duy trì tâm"),
]

# --- shared by the group (2-01 … 2-06) ----------------------------------------------------------------------------
# Pāli numbers above 24 (long and short forms; S.PALI_NUM stops at catuvīsati): added in this process only
NUM_EXTRA = {
    21: ("ekavīsa",), 22: ("bāvīsa", "dvāvīsati"), 23: ("tevīsa",), 24: ("catuvīsa",),
    25: ("pañcavīsa", "pañcavīsati"), 26: ("chabbīsa", "chabbīsati"), 27: ("sattavīsa", "sattavīsati"),
    28: ("aṭṭhavīsa", "aṭṭhavīsati"), 29: ("ekūnatiṃsa",), 30: ("tiṃsa",), 31: ("ekatiṃsa",),
    32: ("dvattiṃsa", "battiṃsa"), 33: ("tettiṃsa",), 34: ("catuttiṃsa",), 35: ("pañcatiṃsa",), 36: ("chattiṃsa",),
    37: ("sattatiṃsa",), 38: ("aṭṭhatiṃsa",), 39: ("ekūnacattālīsa",), 40: ("cattālīsa",),
}
VI_TENS = {2: "hai mươi", 3: "ba mươi", 4: "bốn mươi"}
VI_UNIT = {1: "mốt", 2: "hai", 3: "ba", 4: "bốn", 5: "lăm", 6: "sáu", 7: "bảy", 8: "tám", 9: "chín"}


def extend_numbers():
    for n, forms in NUM_EXTRA.items():
        S.VI_NUM.setdefault(n, VI_TENS[n // 10] + (" " + VI_UNIT[n % 10] if n % 10 else ""))
        for f in forms:
            S.PALI_NUM.setdefault(f, n)


extend_numbers()

PART_HEADINGS = {"(Dutiyo bhāgo)": "(Phần thứ hai)", "Tikapaṭṭhānaṃ": "Các quan hệ điều kiện theo bộ ba",
                 "Natthivigatāvigatapaccayā": f"{S.cap(S.cname('natthi'))}, {S.cname('vigata')} và "
                                              f"{S.cname('avigata')}"}
SHARED_CLOSING = {"Paccanīyānulomaṃ": "Chiều nghịch rồi thuận.","Paccanīyuddhāro.": "Phần trích xuất cho chiều nghịch."}

# vitakka / vicāra as nouns (explanations, pañhā, narratives)
NOUNS_VV = {"vitakko": (f"{VITAKKA}{{M}}", False), "vitakkaṃ": (f"{VITAKKA}{{M}}", False),
            "vitakkassa": (f"{VITAKKA}{{M}}", False),
            "vicāro": (f"{VICARA}{{M}}", False), "vicāraṃ": (f"{VICARA}{{M}}", False),
            "vicārassa": (f"{VICARA}{{M}}", False)}
NOUN_CASE_VV = {"vitakko": "N", "vitakkassa": "D", "vicāro": "N", "vicārassa": "D", "adhipati": "N"}
PLEX_VV = {"vitakko": ("N", VITAKKA), "vitakkassa": ("D", VITAKKA), "vitakkassa ca": ("D+", VITAKKA),
           "vicāro": ("N", VICARA), "vicārassa": ("D", VICARA), "vicārassa ca": ("D+", VICARA),
           "anulomañca": ("N+", "sự thuận theo"), "vodānañca": ("N+", "sự trong sạch"),
           "phalañca": ("N+", "thành quả"), "bhavaṅgañca": ("N+", "dòng sống tiềm tàng"),
           "cuticittañca": ("N+", "tâm lúc chết"), "jhānassa": ("D", "tầng thiền"),
           "kaṭattā rūpānaṃ": ("D", "vật chất do nghiệp đã tạo sinh ra")}
CA_PRODUCTS_VV = {"vitakko ca": VITAKKA, "vicāro ca": VICARA, "ca vitakko ca": VITAKKA, "ca vicāro ca": VICARA,
                  "ca cittasamuṭṭhānañca rūpaṃ": "vật chất do tâm sinh ra",
                  "ca kaṭattā ca rūpaṃ": "vật chất do nghiệp đã tạo sinh ra"}
PURIMA_X = {"purimo purimo": "trước, trước nữa", "pacchimassa pacchimassa": "sau, sau nữa"}


def coord_np(T, orig_np_vi):
    """np_vi with a coordination of two or more items marked by «ca» / «-ñca» on each item (vitakkañca vatthuñca,
    vitakkañca mahābhūte ca, ekaṃ khandhañca vitakkañca vatthuñca): «A và B», «A, B và C». A single item, or a
    phrase 1-01 already reads, goes to 1-01's np_vi unchanged."""
    def np_vi(p):
        p = p.strip()
        if p in T.FIXED_NP:
            return T.FIXED_NP[p]
        ws, items, cur = p.split(" "), [], []
        for w in ws:
            if w == "ca":
                T.need(cur, f"ca without item in {p!r}")
                items.append(" ".join(cur))
                cur = []
            elif w.endswith("ñca") and len(w) > 3:
                cur.append(w[:-3] + "ṃ")
                items.append(" ".join(cur))
                cur = []
            else:
                cur.append(w)
        if cur or len(items) < 2:
            return orig_np_vi(p)
        vis = [orig_np_vi(x) for x in items]
        if len(vis) == 1:
            return vis[0]
        if T.long_mod(vis[0]):                   # APPROVED D1: «A, cùng với B (và C)»
            more = vis[1:]
            return f"{vis[0]}, cùng với " + (f"{', '.join(more[:-1])} và {more[-1]}" if len(more) > 1 else more[0])
        return f"{', '.join(vis[:-1])} và {vis[-1]}"
    return np_vi


SV = f"hiện tượng {MEMBERS[0].vi}"
VM = f"hiện tượng {MEMBERS[1].vi}"


def LOC_NEG(stem):          # noqa: N802   «trường hợp không do điều kiện X» (count locative, negated)
    return TR.T1.count_place(stem, True)


def NAME_NEG(stem):         # noqa: N802   «phần không do điều kiện X»
    return TR.T1.name_of(stem, True)


def MUL(word):              # noqa: N802   Xmūlake «Chuỗi khởi đầu bằng (phần không do) điều kiện X»
    return f"Chuỗi khởi đầu bằng {TR.T1.cond_heading_name(word)}"


VOCAB = {
    "SLIPS": [
        (r"\bPaṭisandhikkhaṇe vatthuṃ paṭicca avitakkavicāramattā khandhā mahābhūte paṭicca",
         "Paṭisandhikkhaṇe vatthuṃ paṭicca avitakkavicāramattā khandhā, mahābhūte paṭicca",
         "missing comma between two clauses supplied, as meant (^7-7-1x)"),
        (r"dve khandhā vicāro ca paṭisandhikkhaṇe…", "dve khandhā vicāro ca. Paṭisandhikkhaṇe…",
         "missing full stop before paṭisandhikkhaṇe supplied, as meant (^7-7-9)"),
        (r"savitakkasavicārassa ca maggassa ca vitakkassa ca", "savitakkasavicārassa maggassa ca vitakkassa ca",
         "stray ca after the member (its twins read savitakkasavicārassa maggassa ca), as meant (^7-7-83)"),
        (r"\bavitakka vicāramatt", "avitakkavicāramatt", "avitakka vicāramatta- written apart (^7-7-1xx)"),
    ],
    "NOUNS": dict(NOUNS_VV),
    "NOUN_CASE": dict(NOUN_CASE_VV),
    "PREMODS": {"vipākaṃ": "là quả của nghiệp", "vipāko": "là quả của nghiệp", "vipākā": "là quả của nghiệp",
                "vipāke": "là quả của nghiệp"},
    "PLEX": {**PLEX_VV, "dutiye jhāne vicārassa": ("D", f"{VICARA} trong tầng thiền thứ hai")},
    "ACC_OBJ": {"vitakkaṃ": VITAKKA, "vicāraṃ": VICARA, "phoṭṭhabbaṃ": "vật xúc chạm"},
    "NOMS": {"vitakko": VITAKKA, "vicāro": VICARA},
    "HEADINGS": {"Vitakkattikaṃ": "Bộ ba về sự hướng tâm", **PART_HEADINGS},
    "CLOSING": {"Vitakkattikaṃ niṭṭhitaṃ.": "Bộ ba về sự hướng tâm đã hoàn tất.", **SHARED_CLOSING},
    "NOTES": {
        "(Savitakkasavicāramūlakā satta pañhā iminā kāraṇena vibhajitabbā.)":
            f"(Bảy câu hỏi khởi đầu bằng {SV} nên được phân tích theo cách này.)",
        "(Savitakkasavicāramūlakā iminā kāraṇena satta pañhā vibhajitabbā.)":
            f"(Theo cách này, bảy câu hỏi khởi đầu bằng {SV} nên được phân tích.)",
        "(Avitakkavicāramattamūlakā pañca pañhā iminā kāraṇena vibhajitabbā.)":
            f"(Năm câu hỏi khởi đầu bằng {VM} nên được phân tích theo cách này.)",
        "(Dve paccayā sajjhāyamaggena vibhattā, evaṃ avasesā vīsatipaccayā vibhajitabbā.)":
            "(Hai điều kiện đã được phân tích theo lối tụng đọc, hai mươi điều kiện còn lại nên được phân tích như "
            "vậy.)",
        "(Napurejātamūlake yathā suddhikaṃ arūpaṃ, tathā arūpā kātabbā)":
            f"(Trong {S.low(MUL('napurejāta'))}, cũng như phần ở cõi không hình sắc của phần đơn thuần, các phần ở "
            "cõi không hình sắc nên được làm như vậy)",
        "(Naāsevanamūlake avitakkavicāramattaṃ vipākena saha gacchantena napurejātasadisaṃ kātabbaṃ, "
        "avitakkavicāramattañca avitakkavicāramattagacchantena vipāko dassetabbo.)":
            f"(Trong {S.low(MUL('naāsevana'))}, {VM}, khi đi cùng với quả của nghiệp, nên được làm giống như "
            f"{NAME_NEG('purejāta')}; và với {VM}, khi đi cùng với {VM}, quả của nghiệp nên được chỉ ra.)",
        "(Sahajātavāropi paṭiccavārasadiso kātabbo.)":
            "(Mục về sự cùng sinh cũng nên được làm giống như mục về sự tùy thuộc.)",
        "(Avasesesu dvīsu ghaṭanesu pavatti paṭisandhi vitthāretabbā.)":
            "(Ở hai sự kết hợp còn lại, đời sống và sự kết nối tái sinh nên được trình bày chi tiết.)",
        "(Hetupaccayaṃ anumajjantena paccayavāro vitthāretabbo.)":
            f"(Mục về sự làm điều kiện nên được trình bày chi tiết bằng cách rà soát lần lượt {S.cname('hetu')}.)",
        "(Yathā paṭiccagaṇanā evaṃ gaṇetabbā.)": "(Cũng như cách đếm trong mục về sự tùy thuộc, nên đếm như vậy.)",
        "(Adhipatiyā sattatiṃsa, purejāte ca āsevane ca ekavīsa, ayaṃ ettha viseso.)":
            f"({S.cap(S.loc('adhipati'))} có ba mươi bảy, {S.loc('purejāta')} và {S.loc('āsevana')} có hai mươi "
            "mốt, đây là điểm riêng ở chỗ này.)",
        "(Hetupaccayaṃ anumajjantena sabbe paccayā vitthāretabbā)":
            f"(Tất cả các điều kiện nên được trình bày chi tiết bằng cách rà soát lần lượt {S.cname('hetu')})",
        "(Paṭhamaghaṭanāyaṃ sampuṇṇā satta pañhā kātabbā.)":
            "(Ở sự kết hợp thứ nhất, bảy câu hỏi đầy đủ nên được làm.)",
        "(Paṭisandhikkhaṇe pañca pañhā kātabbā.)": "(Khoảnh khắc kết nối tái sinh, năm câu hỏi nên được làm.)",
        "(Yattha avitakkavicāramattaṃ āgacchati tattha vipākaṃ kātabbaṃ.)":
            f"(Ở đâu {VM} xuất hiện thì ở đó quả của nghiệp nên được làm.)",
        "(Naadhipatimūlake sattatiṃsa pañhā kātabbā.)":
            f"(Trong {S.low(MUL('naadhipati'))}, ba mươi bảy câu hỏi nên được làm.)",
        "(Navipāke sattatiṃsa pañhā kātabbā.)":
            f"(Trong {LOC_NEG('vipāka')}, ba mươi bảy câu hỏi nên được "
            "làm.)",
        "(Nissayampi ninnānaṃ)": f"({S.cap(S.cname('nissaya'))} cũng không khác.)",
        "(Paccanīyaṃ kātabbaṃ asammohantena.)": "(Chiều nghịch nên được làm một cách không nhầm lẫn.)",
        "(Sampayuttavāropi vitthāretabbo)": "(Mục về sự gắn liền cũng nên được trình bày chi tiết)",
        "(Savitakkasavicāramūlakā sattapi pañhā paripuṇṇā.)":
            f"(Cả bảy câu hỏi khởi đầu bằng {SV} đều đầy đủ.)",
        "(Avitakkavicāramattamūlakā pañca pañhā kātabbā, vipākanti niyāmetabbā.)":
            f"(Năm câu hỏi khởi đầu bằng {VM} nên được làm, nên được xác định là quả của nghiệp.)",
        "(Savitakkasavicāramūlake avasesā pañhā sahajātapaccayasadisā.)":
            f"(Trong chuỗi khởi đầu bằng {SV}, các câu hỏi còn lại giống như {S.cname('sahajāta')}.)",
        "(Avitakkavicāramattamūlakā pañca pañhā.)": f"(Năm câu hỏi khởi đầu bằng {VM}.)",
        "(Natthipaccayañca vigatapaccayañca anantarasadisaṃ, avigataṃ atthisadisaṃ.)":
            f"({S.cap(S.cname('natthi'))} và {S.cname('vigata')} giống như {S.cname('anantara')}, "
            f"{S.cname('avigata')} giống như {S.cname('atthi')}.)",
        "(Ghaṭanā kusalattikasadisāyeva.)": "(Các kết hợp giống hệt như bộ ba về thiện.)",
        "(Paccanīyaṃ gaṇentena imāni padāni anumajjantena gaṇetabbāni.)":
            "(Khi đếm chiều nghịch, nên đếm bằng cách rà soát lần lượt các thuật ngữ này.)",
        "(Anulomapaccanīyagaṇanā iminā kāraṇena gaṇetabbā.)":
            "(Cách đếm theo chiều thuận rồi nghịch nên đếm theo cách này.)",
        "(Paccanīyānulomaṃ iminā kāraṇena vibhajitabbaṃ.)":
            "(Chiều nghịch rồi thuận nên được phân tích theo cách này.)",
        "(Naāhāra-naindriyapaccayā najhānapaccayā namaggapaccayā nasampayuttapaccayā navippayuttapaccayā "
        "nonatthipaccayā novigatapaccayā vitthāretabbā.)":
            "(" + S.cap(", ".join(NAME_NEG(x) for x in ("āhāra", "indriya", "jhāna", "magga", "sampayutta",
                                                        "vippayutta", "natthi"))) + f" và {NAME_NEG('vigata')} "
            "nên được trình bày chi tiết.)",
        "(Avasesā sahajātapaccayasadisā.)": f"(Các phần còn lại giống như {S.cname('sahajāta')}.)",
        "(Pañhāvāragaṇanaṃ evaṃ asammohantena gaṇetabbaṃ.)":
            "(Cách đếm của mục hỏi đáp nên đếm như vậy một cách không nhầm lẫn.)",
    },
    "INLINE_NOTES": {
        "(paṭiccavārasadisā)": "(giống như mục về sự tùy thuộc)",
        "(paṭhamaudāharaṇe pavatte paṭisandhikkhaṇe satta pañhā kātabbā)":
            "(ở ví dụ đầu tiên, trong đời sống và khoảnh khắc kết nối tái sinh, bảy câu hỏi nên được làm)",
        "(evaṃ paṭisandhikkhaṇe cattāro)": "(cũng vậy, khoảnh khắc kết nối tái sinh có bốn)",
        "(anantarapaccayopi samanantarapaccayopi sadiso)":
            f"({S.cname('anantara')} và {S.cname('samanantara')} cũng giống nhau)",
        "(pavattipi, paṭisandhipi dīpetabbā)": "(cả đời sống, cả sự kết nối tái sinh đều nên được chỉ ra)",
        "(paṭisandhikāni cattāri.)": "(bốn mục có sự kết nối tái sinh.)",
        "(dve vārā vitthāretabbā)": "(hai mục nên được trình bày chi tiết)",
        "(yathā paṭiccanaye tathā pañca pañhā kātabbā)":
            "(như trong phương pháp của mục về sự tùy thuộc, năm câu hỏi cũng nên được làm như vậy)",
        "(paripuṇṇaṃ kātabbaṃ)": "(nên được làm đầy đủ)",
    },
    "FRAG": {
        "cakkhuṃ aniccato dukkhato anattato": "nhìn thấy rõ mắt là vô thường, là khổ đau, là cái không phải tự ngã",
        "cakkhuṃ garuṃ katvā": "lấy mắt làm điều trân trọng",
    },
    "EXACT": {
        "Hetupaccayo.": f"{S.cap(S.cname('hetu'))}.",
        "Paccanīye – nahetuyā tettiṃsa pañhā, sattasu ṭhānesu satta mohā uddharitabbā mūlapadesuyeva.":
            f"Trong chiều nghịch – {LOC_NEG('hetu')} có ba mươi ba câu "
            "hỏi, ở bảy chỗ, bảy sự si mê nên được trích xuất, chỉ trong các thuật ngữ gốc.",
        "Naārammaṇe satta cittasamuṭṭhānā uddharitabbā.":
            f"{S.cap(LOC_NEG('ārammaṇa'))}, bảy phần do tâm sinh ra "
            "nên được trích xuất.",
        "Savitakkasavicāramūlakā satta pañhā naadhipatiyā kātabbā.":
            f"Bảy câu hỏi khởi đầu bằng {SV} nên được làm trong "
            f"{LOC_NEG('adhipati')}.",
        "Naanantarampi {naanantarepi (ka.)} nasamanantarampi naaññamaññampi naupanissayampi satta pañhā rūpaṃyeva.":
            f"{S.cap(NAME_NEG('anantara'))} {S.variant('{naanantarepi (ka.)}')}, {NAME_NEG('samanantara')}, "
            f"{NAME_NEG('aññamañña')} và {NAME_NEG('upanissaya')} cũng có bảy câu hỏi, chỉ là vật chất.",
        "Napurejāte sattatiṃsa paṭiccavārapaccanīyasadisaṃ.":
            f"{S.cap(LOC_NEG('purejāta'))} có ba mươi bảy, giống như "
            "chiều nghịch của mục về sự tùy thuộc.",
        "Napacchājāte sattatiṃsa, naāsevanepi sadisaṃ.":
            f"{S.cap(LOC_NEG('pacchājāta'))} có ba mươi bảy, {LOC_NEG('āsevana')} cũng giống vậy.",
        "Yattha avitakkavicāramattopi āgacchati, tattha vipākā kātabbā.":
            f"Ở đâu {VM} cũng xuất hiện, ở đó các quả của nghiệp nên được làm.",
    },
}
GROUP_KEYS = ("NOUNS", "NOUN_CASE", "PREMODS", "PLEX", "ACC_OBJ", "NOMS", "FRAG")
GROUP_VOCAB = {k: dict(VOCAB[k]) for k in GROUP_KEYS}
GROUP_VOCAB["HEADINGS"] = {**PART_HEADINGS, "Paccayānulomādi": "Chiều thuận theo điều kiện và các mục khác",
                           "1-4. Paccayānulomādi": "1-4. Chiều thuận theo điều kiện và các mục khác"}
GROUP_VOCAB["CLOSING"] = dict(SHARED_CLOSING)
GROUP_VOCAB["FRAG"].update({   # cut pieces of the narratives (2-03 …)
    "diṭṭhi": "quan điểm", "vicikicchā": "sự hoài nghi", "uddhaccaṃ": "sự xao động", "moho": "sự si mê",
    "jhānā vuṭṭhahitvā": "sau khi xuất khỏi tầng thiền", "pubbe": "trước đây",
    "jhānā vuṭṭhahitvā jhānaṃ garuṃ katvā": "sau khi xuất khỏi tầng thiền thì lấy tầng thiền làm điều trân trọng",
    "pubbe suciṇṇāni garuṃ katvā": "lấy những việc đã khéo làm trước đây làm điều trân trọng",
    "kabaḷīkāro": "thức ăn"})
GROUP_VOCAB["FIXED_NP"] = {"pañcaviññāṇaṃ": "năm loại thức"}
MOHA = "sự si mê"                                                   # moho (1-01, termbase)
GROUP_VOCAB["NOUNS"].update({"mohaṃ": (f"{MOHA}{{M}}", False), "mohassa": (f"{MOHA}{{M}}", False)})
GROUP_VOCAB["NOUN_CASE"].update({"moho": "N", "mohassa": "D"})
GROUP_VOCAB["PLEX"].update({"mohassa ca": ("D+", MOHA)})
GROUP_VOCAB["ACC_OBJ"].update({"vicikicchāsahagate khandhe": "các khối có sự hoài nghi đi kèm",
                               "uddhaccasahagate khandhe": "các khối có sự xao động đi kèm"})
GROUP_VOCAB["FRAG"].update({"cetopariyañāṇena": "bằng hiểu biết bao quát tâm", "vipassati": "nhìn thấy rõ"})
GROUP_CA = {"moho ca": MOHA, "ca moho ca": MOHA}
INSIGHT_CUT = "⋯"            # «X aniccato…pe… vipassati»: the cut insight clause kept as one piece (never output)
GROUP_VOCAB["PLEX"].update({"pacchimānaṃ¦pacchimānaṃ": ("D", "những gì sau, sau nữa")})   # (cut before its noun)
GROUP_VOCAB["INLINE_NOTES"] = {   # notes met in several chapters of the group
    "(paripuṇṇaṃ, paṭisandhi natthi)": "(đầy đủ, không có sự kết nối tái sinh)",
    "(paṭisandhikkhaṇe natthi)": "(không có khoảnh khắc kết nối tái sinh)",
    "(paṭisandhi natthi)": "(không có sự kết nối tái sinh)",
    "(dasa pañhā kātabbā)": "(mười câu hỏi nên được làm)",
    "(dve pañhā kātabbā)": "(hai câu hỏi nên được làm)",
    "(evaṃ gaṇetabbaṃ)": "(nên đếm như vậy)", "(evaṃ gaṇetabbaṃ )": "(nên đếm như vậy)",
    "(avasesā hetupaccayasadisā)": f"(các phần còn lại giống như {S.cname('hetu')})",
    "(paripuṇṇaṃ hetupaccayasadisaṃ)": f"(đầy đủ, giống như {S.cname('hetu')})",
    "(paripuṇṇaṃ)": "(đầy đủ)",
    "(paṭiccavārasadisaṃ)": "(giống như mục về sự tùy thuộc)",
    "(paṭiccavārasadisā)": "(giống như mục về sự tùy thuộc)",
    "(tīṇi)": "(có ba)", "(satta)": "(có bảy)",
    "(kusalattikasadisā)": "(giống như bộ ba về thiện)",
}
GROUP_VOCAB.setdefault("NOTES", {}).update({
    "(Nissayavāro paccayavārasadiso.)": "(Mục về sự nương tựa giống như mục về sự làm điều kiện.)",
    "(Sampayuttavāro saṃsaṭṭhavārasadiso.)": "(Mục về sự gắn liền giống như mục về sự hòa lẫn.)",
    "(Sampayuttavāro saṃsaṭṭhavārasadiso)": "(Mục về sự gắn liền giống như mục về sự hòa lẫn)",
})
GROUP_VOCAB["ACC_OBJ"].update({"uposathakammaṃ": "ngày trai giới"})
GROUP_VOCAB["VP"] = {"anuppannaṃ kusalasamāpattiṃ uppādenti": "làm phát sinh thành tựu thiền thiện chưa sinh khởi"}
GROUP_VOCAB["NOTES"].update({
    "(Evaṃ anumajjantena gaṇetabbaṃ.)": "(Nên đếm bằng cách rà soát lần lượt như vậy.)",
    "(Sahajātavāro paṭiccavārasadiso.)": "(Mục về sự cùng sinh giống như mục về sự tùy thuộc.)",
    "(Ñatvā gaṇetabbaṃ.)": "(Nên đếm sau khi đã biết.)",
})


def group_vocab(own):
    """2-02 … 2-06: the group's shared vocabulary under the chapter's own (the chapter's entries win)."""
    out = {k: dict(v) for k, v in GROUP_VOCAB.items()}
    for k, v in own.items():
        if isinstance(v, list):
            out[k] = list(v)
        else:
            out[k] = {**out.get(k, {}), **v}
    return out


REUSED = [
    ("savitakkasavicārā dhammā", "có sự hướng tâm và sự duy trì tâm", "1"),
    ("avitakkāvicārā dhammā", "không có sự hướng tâm cũng không có sự duy trì tâm", "1"),
]
EXTRA = [
    ("Group frames set here (install_shared; 2-02 … 2-06 import build_rails_2-01_vi)", [
        ("A ca Bñca / Añca Bñca / Añca B ca / Añca Bñca Cñca (coordinated accusatives, explanation)",
         "«A và B», «A, B và C» (coord_np; two items as 1-01's np_vi)"),
        ("khandhe ca vitakkañca vippayuttapaccayā / cittasamuṭṭhānaṃ rūpaṃ vitakkaṃ vippayuttapaccayā",
         "«tùy thuộc vào các khối và sự hướng tâm, do điều kiện không gắn liền» / «vật chất do tâm sinh ra tùy thuộc vào "
         "sự hướng tâm, do điều kiện không gắn liền» (D3; the vāra's lead)"),
        ("āhāre indriye jhāne magge sattatiṃsa (count locatives sharing one number)",
         "«trường hợp điều kiện dưỡng chất, trường hợp điều kiện năng lực, trường hợp điều kiện tầng thiền, trường "
         "hợp điều kiện con đường có ba mươi bảy» (coordinator rule 2026-11-28)"),
        ("… avigate sabbattha ekādasa / … namagge sabbe ekādasa",
         "«…, trường hợp điều kiện chưa mất đi, ở mọi chỗ đều có mười một» / «…, tất cả đều có mười một»"),
        ("X atthipaccayā… natthipaccayā, vigatapaccayā, avigatapaccayā (saṃkhittaṃ).",
         "«… do điều kiện hiện diện… do điều kiện vắng mặt, do điều kiện đã mất đi, do điều kiện chưa mất đi (đã được "
         "tóm lược).»"),
        ("head – expl… naindriyapaccayā – expl… najhānapaccayā – expl… namaggapaccayā… (several explanations)",
         "«head – expl… không do điều kiện năng lực – expl… không do điều kiện tầng thiền – expl… không do điều kiện "
         "con đường…»"),
        ("… dve khandhe ca…pe… / … khandhe ca vitakkañca…pe… (a cut accusative)", "«hai khối và…» / «các khối và sự "
         "hướng tâm…»"),
        ("… (note) savitakkasavicāro…pe… / Avitakkavicāramatto…pe… (a member alone after a cut)",
         "«hiện tượng có sự hướng tâm và sự duy trì tâm…»"),
        ("… patthanāya… upanissayapaccayena paccayo. (cut just before the verb)",
         "«… cho sự mong ước…» (the verb stands before its «cho …» objects; the final «.» absorbed)"),
        ("…, maggaṃ…pe… samāpattiṃ…pe… X sīlaṃ…pe… patthanaṃ upanissāya … (no full stop)",
         "«…, con đường… thành tựu thiền… nương tựa vào giới hạnh X… sự mong ước mà …»"),
        ("ariyā X jhānā vuṭṭhahitvā, maggā vuṭṭhahitvā, phalā vuṭṭhahitvā phalaṃ paccavekkhanti",
         "«các bậc thánh sau khi xuất khỏi tầng thiền X, sau khi xuất khỏi con đường, sau khi xuất khỏi thành quả thì "
         "quán xét thành quả»"),
        ("purimo purimo vitakko … pacchimassa pacchimassa vitakkassa", "«sự hướng tâm trước, trước nữa … cho sự hướng "
         "tâm sau, sau nữa»"),
        ("X parikammañca vitakko ca (every «… parikammaṃ» of 1-01 with -ñca)", "«công việc chuẩn bị của X và sự hướng "
         "tâm»"),
        ("Pāli numbers 21 … 40, long and short forms (ekavīsa, tevīsa, aṭṭhavīsa, tettiṃsa, sattatiṃsa …)",
         "«hai mươi mốt», «hai mươi ba», «hai mươi tám», «ba mươi ba», «ba mươi bảy» … (S.PALI_NUM extended in the "
         "process only; the short forms are not slips)"),
    ]),
    ("Termbase notes (reported)", [
        ("avitakkavicāramatta (member)", "termbase «không có sự hướng tâm chỉ có sự duy trì tâm» (no comma); pi-1 "
         "rails write «không có sự hướng tâm, chỉ có sự duy trì tâm»: the termbase form kept (a comma would clash "
         "with the «, » that joins two modifiers)"),
        ("savitakkasavicāra (member) in cats «hiện tượng X và hiện tượng Y»", "the member itself holds «và»: «hiện "
         "tượng có sự hướng tâm và sự duy trì tâm và hiện tượng …» reads heavily; the 1-02 frame kept unchanged"),
        ("Navipākapaccayādi / Naanantarapaccayādi (headings)", "1-01's «Phần không do điều kiện … và các mục khác» "
         "(termbase)"),
        ("viseso (note, ^7-7-48)", "«điểm riêng» (not in the termbase; kept apart from nānākaraṇaṃ «điểm khác biệt»)"),
        ("ninnānaṃ (note, ^7-7-5x)", "«không khác» (not in the termbase)"),
    ]),
    ("Unsure Pāli (translated as written)", [
        ("(Naāsevanamūlake … avitakkavicāramattañca avitakkavicāramattagacchantena vipāko dassetabbo.) (^7-7-38)",
         "read as «và với hiện tượng X, khi đi cùng với hiện tượng X, quả của nghiệp nên được chỉ ra»"),
        ("Naārammaṇe satta cittasamuṭṭhānā uddharitabbā. (^7-7-49)", "cittasamuṭṭhānā rendered «bảy phần do tâm sinh "
         "ra» (the noun is not written)"),
        ("Naāhāra-naindriya-…-nasampayuttanavippayutta-…paccayā (^7-7-55)", "hyphen missing in "
         "nasampayuttanavippayutta; the run read one by one (1-02's negated-run expansion)"),
    ]),
]
NOTES_MD = RAILS_DIR / "notes-rails-2-01.md"


SHARED_SLIPS = [
    (r"\bvipassati assādeti abhinandati", "vipassati, assādeti abhinandati",
     "missing comma between vipassati and assādeti supplied (the same chapters write it elsewhere), as meant"),
    (r"\bvipassanti assādenti abhinandanti", "vipassanti, assādenti abhinandanti",
     "missing comma between vipassanti and assādenti supplied, as meant"),
    (r"– ārammaṇādhipati sahajātādhipati\.", "– ārammaṇādhipati, sahajātādhipati.",
     "missing comma between the two sub-kind labels supplied, as meant"),
    (r"sīlaṃ samādiyitvā, uposathakammaṃ katvā", "sīlaṃ samādiyitvā uposathakammaṃ katvā",
     "a single comma inside the dāna chain: the chain read as one clause (1-01's GIFT, which has its own commas)"),
    (r"\bvicākānaṃ\b", "vipākānaṃ", "slip vicākānaṃ = vipākānaṃ (as meant; coordinator's list)"),
]
SHARED_NOTES = ("Group slips (SHARED_SLIPS, applied in 2-01 … 2-06)",
                [(f"/{a}/ → {b}", n) for a, b, n in SHARED_SLIPS])
EXTRA.insert(1, SHARED_NOTES)
ACC_COORD = re.compile(r"(\S+(?: \S+)*?) ca (\S+)ñca")          # «khandhe ca vitakkañca» (narrative object)
REL_ACC = re.compile(r"(?:(.+?) )?(khandhe ca \S+ñca|vitakkaṃ|vicāraṃ|mohaṃ|\S+ñca \S+ñca) (\S+paccayā)")
NOTE_COMMA = "‹c›"            # «, » inside a bracketed note while a pañhā line is cut into pieces (never output)
GROUP_MARK = "§G{}§"
PAIR_JOIN = "¦"                 # joins two members that qualify one noun into one token (never in the output)


def multi_variant(braced):
    """{a (sī.), b (syā. ka.)} → «[dị bản (Sī.): a; (Syā., Ka.): b]» (the sample's S.var frame, one bracket as the
    Pāli has one pair of braces)."""
    out = []
    for part in re.findall(r"([^,{}()]+?) \(([^()]+)\)", braced):
        word, sig = part[0].strip(), ", ".join(S.SIGLA[s] for s in part[1].split())
        out.append(f"({sig}): {word}")
    assert out, braced
    return S.var(out[0].split("): ")[0][1:], out[0].split("): ", 1)[1]).rstrip("]") + "".join(
        "; " + x for x in out[1:]) + "]"


GROUP_WORDS = {"sabbattha": ", ở mọi chỗ", "sabbe": ", tất cả"}     # «… avigate sabbattha ekādasa», «… sabbe ekādasa»


def shared_count(T, base_tr_count, E_fired):
    """1-01's tr_count; several count locatives sharing one number («āhāre indriye jhāne magge sattatiṃsa»,
    «naanantare nasamanantare … satta») = «trường hợp A, trường hợp B … đều có N» (the Pāli's commas supplied)."""
    def tr_count(s):
        toks = s.split(" ")
        groups, out, i = [], [], 0
        while i < len(toks):
            j = i
            while j < len(toks) and T.is_loc(toks[j]):
                j += 1
            word = toks[j] if j < len(toks) and toks[j] in GROUP_WORDS else None
            jn = j + 1 if word else j
            if j - i >= 2 and jn < len(toks) and toks[jn].rstrip(".,…;") in S.PALI_NUM:
                k = len(groups)
                groups.append((toks[i:j], toks[jn].rstrip(".,…;"), word))
                mark = f"§g{k}"
                S.PALI_NUM[mark] = 1000 + k
                S.VI_NUM[1000 + k] = GROUP_MARK.format(k)
                out += [toks[i], mark + toks[jn][len(toks[jn].rstrip('.,…;')):]]
                i = jn + 1
            else:
                out.append(toks[i])
                i += 1
        if not groups:
            return base_tr_count(s)
        try:
            res = base_tr_count(" ".join(out))
        finally:
            for k in range(len(groups)):
                S.PALI_NUM.pop(f"§g{k}", None)
                S.VI_NUM.pop(1000 + k, None)
        for k, (locs, n, word) in enumerate(groups):
            st0, ng0 = T.loc_word(locs[0])
            one = f"{T.count_place(st0, ng0)} có {GROUP_MARK.format(k)}"
            places = [T.count_place(*T.loc_word(x)) for x in locs]
            # coordinator 2026-11-28: «trường hợp A, trường hợp B, … có N» (one «trường hợp» per Pāli locative);
            # sabbattha / sabbe keep 1-01's «ở mọi chỗ đều có N» («tất cả đều có N»)
            grp = f"{', '.join(places)}{GROUP_WORDS[word] + ' đều' if word else ''} có {T.num_vi(n)}"
            E_fired["count locatives sharing one number"] += 1
            T.need(one in res or S.cap(one) in res, f"count group {locs!r}")
            res = res.replace(S.cap(one), S.cap(grp), 1) if S.cap(one) in res else res.replace(one, grp, 1)
        return res
    return tr_count


CUT_STEM_RE = re.compile(r"(?<=… )(" + "|".join(sorted(map(re.escape, S.COND), key=len, reverse=True)) + r")(?=…)")
ABL_LIST = re.compile(r"(.+?\w+paccayā…) ((?:\w+paccayā, )+\w+paccayā)( \([^()]*\))?(\.?)")


def install_shared(E):
    """The group's shared additions into an engine's private 1-01 instance (2-02 … 2-06 call it too)."""
    T = E.T
    T.CA_PRODUCTS.update(CA_PRODUCTS_VV)
    T.PURIMA.update(PURIMA_X)
    T.np_vi = coord_np(T, T.np_vi)
    E.slips = SHARED_SLIPS + E.slips
    # two or three members joined by «ca» as the modifiers of one noun («pītisahagatā ca sukhasahagatā ca tayo khandhā»,
    # «pītisahagatañca sukhasahagatañca ekaṃ khandhaṃ»): one modifier token «X và Y» (a vāra head keeps its form)
    forms = sorted({f for mb in E.members for f in mb.forms()}, key=len, reverse=True)
    falt = "|".join(TR.ci(f) for f in forms)
    fw = rf"(?:{falt})(?!\w)"
    pair_ca = re.compile(rf"(?<!\w)((?>{fw} ca(?: {fw} ca)+))(?= (?!dhamm)\w)")      # atomic: the whole run, then
    pair_nca = re.compile(rf"(?<!\w)((?>{fw}(?: {fw})+))(?= (?!dhamm)\w)")           # the word after it
    base_norm = T.norm_pali

    base_plex = [(k, cv) for k, cv in T.PLEX.items() if "_" not in k and "§" not in k]
    base_acc = [(k, v) for k, v in T.ACC_OBJ.items() if "_" not in k]
    base_nom = [(k, v) for k, v in T.NOMS.items() if "_" not in k]

    def join_pair(m):
        words = [w for w in m.group(1).split(" ") if w != "ca"]
        if len(words) < 2 or not all(E.member_of(w) for w in words):
            return m.group(0)
        if " ca " not in m.group(1) and not all(w.endswith("ñca") for w in words):
            return m.group(0)
        tok = PAIR_JOIN.join(words)                    # «X ca Y ca» → «X¦Y» (the «ca»s rendered by «và»)
        lt = S.low(tok)
        if lt not in T.MODS:
            vi = " và ".join(E.vi_of(w) for w in words)
            T.MODS[lt] = vi
            E.member_forms.add(lt)
            key = "pair:" + lt                         # a pseudo-member: member_of / vi_of / with_mind work on it
            E.form2key[lt] = key
            E.by_key[key] = TR.Member(key, lt, vi)
            for k, (c, v) in base_plex:                # the pair before a pañhā noun («… gotrabhussa», «… cuticittaṃ»)
                if c[0] in "ND":
                    T.PLEX.setdefault(f"{lt} {k}", (c, f"{v} {vi}"))
            for k, v in base_acc:
                T.ACC_OBJ.setdefault(f"{lt} {k}", f"{v} {vi}")
            for k, v in base_nom:
                T.NOMS.setdefault(f"{lt} {k}", f"{v} {vi}")
            T.VP.setdefault(f"{lt} jhānaṃ uppādeti", f"làm phát sinh tầng thiền {vi}")
        E.fired["members joined by ca as the modifiers of one noun"] += 1
        return tok

    def norm_pali(t):
        t = base_norm(t)
        t = pair_ca.sub(join_pair, t)
        t = pair_nca.sub(join_pair, t)
        t2 = re.sub(r"\baniccato… (vipassa(?:ti|nti))\b", rf"aniccato{INSIGHT_CUT}\1", t)
        if t2 != t:
            E.fired["X aniccato…pe… vipassati = «nhìn thấy rõ X là vô thường…» (verb once)"] += 1
        return t2
    T.norm_pali = norm_pali
    base_obj = E.obj_list

    def obj_list(t):
        """1-02's obj_list; an object «A ca Bñca» (two coordinated accusatives) = «A và B»."""
        if "…" not in t and (m := ACC_COORD.fullmatch(t.strip())):
            return f"{base_obj(m.group(1))} và {base_obj(m.group(2) + 'ṃ')}"
        try:
            return base_obj(t)
        except Exception as e:                       # noqa: BLE001
            if type(e).__name__ != "Unplaced":
                raise
            items = t.split("…")                     # an item of two objects written without a comma
            out = []                                 # («… patthanaṃ sukhasahagataṃ kāyaviññāṇaṃ upanissāya»)
            for x in items:
                xs = x.strip()
                if not xs or S.low(xs) in T.ACC_OBJ:
                    out.append(T.ACC_OBJ[S.low(xs)] if xs else "")
                    continue
                ws = xs.split(" ")
                hit = next((k for k in range(1, len(ws)) if S.low(" ".join(ws[:k])) in T.ACC_OBJ
                            and " ".join(ws[k:]) in T.ACC_OBJ), None)
                T.need(hit, f"narrative object {xs!r}")
                out.append(f"{T.ACC_OBJ[S.low(' '.join(ws[:hit]))]}, {T.ACC_OBJ[' '.join(ws[hit:])]}")
                E.fired["two objects without a comma (comma supplied)"] += 1
            return (S.PE + " ").join(out).replace(f"{S.PE} {S.PE}", S.PE).strip()
    E.obj_list = obj_list
    T.obj_list = obj_list
    base_vc = T.vara_clause
    precheck = [False]

    def vara_clause(c):
        """1-01's vara_clause; a relation clause whose accusative is vitakka / vicāra or a coordination
        («khandhe ca vitakkañca vippayuttapaccayā») = «[Y ]LEAD A và B, do điều kiện Z» (D3)."""
        mo = c.strip().rstrip("…")
        if precheck[0] and (m := re.fullmatch(r"((?:\S+… )+)(\S[^…]*)", c.strip())):
            # cut modifiers before a verbless NP, only where 1-01's merge would give «……» (tr_expl retries)
            lead = [w.rstrip("…") for w in m.group(1).split()]
            if all(S.low(w) in T.MODS for w in lead) and not re.search(rf"\b(?:{T.VERB_RE})\b", m.group(2)):
                r = E._try(base_vc, m.group(2))
                if r is not None:
                    E.fired["cut modifiers before a verbless noun phrase"] += 1
                    out = " ".join(T.MODS[S.low(w)] + S.PE for w in lead) + " " + r
                    return S.cap(out) if c.strip()[:1].isupper() else out
        if " " not in mo and mo.endswith("o") and E.member_of(mo):   # a member alone after a cut: «hiện tượng X»
            v = E.cat(E.member_of(mo)) + c.strip()[len(mo):]
            E.fired["member alone after a cut = hiện tượng X"] += 1
            return S.cap(v) if mo[:1].isupper() else v
        try:
            return base_vc(c)
        except Exception as e:                       # noqa: BLE001
            if type(e).__name__ != "Unplaced":
                raise
            cs = c.strip()
            lc = S.low(cs)
            if (m := REL_ACC.fullmatch(lc)) and T.is_abl(m.group(3)):
                stem, neg = T.abl_word(m.group(3))
                out = (T.products_vi(m.group(1)) + " " if m.group(1) else "") + \
                    f"{T.lead(T.VARA_STATE['verb'], T.np_vi(m.group(2)))}, {T.abl_vi(stem, neg)}"     # APPROVED D3
                E.fired["relation clause with coordinated object"] += 1
                return S.cap(out) if cs[:1].isupper() else out
            if lc in S.PALI_NUM:                                  # a lone count after a cut («… satta.»)
                return f"có {T.num_vi(lc)}"
            if T.is_abl(lc):                                       # a lone condition ablative after a cut
                st, ng = T.abl_word(lc)
                r = T.abl_vi(st, ng)
                return S.cap(r) if cs[:1].isupper() else r
            if (m := re.fullmatch(rf"(.+?) ({T.VERB_RE}) (.+)", lc)) and m.group(2) in T.VERBS and all(
                    w.rstrip("…") in T.PREMODS or w.rstrip("…") in T.MODS for w in m.group(3).split(" ")):
                # what arises cut after its modifiers («vatthuṃ paccayā ahetukā X…»)
                x = E._try(T.np_vi, m.group(1))
                if x is not None:
                    y = ", ".join(T.PREMODS.get(w) or T.MODS[w] for w in m.group(3).split(" "))
                    if m.group(3).split(" ")[-1].rstrip("…").endswith(("ā", "ī")) and y.startswith("không "):
                        y = "các khối " + y                # «mà có các khối không có gốc rễ …» (khandhā cut; never «có không»)
                    E.fired["what arises cut after its modifiers"] += 1
                    r = f"{T.lead(m.group(2), x)} mà có {y}"
                    return S.cap(r) if cs[:1].isupper() else r
            ws = [w.rstrip("…") for w in lc.split(" ")]
            if ws and all(w in T.PREMODS or w in T.MODS or w in T.NUMW for w in ws):
                # a cut modifier group with «ahetukaṃ» or a number («ahetukaṃ X…», «asaññasattānaṃ ekaṃ…»)
                r = ""                                             # Pāli order, every «…» kept
                for raw in lc.split(" "):
                    w = raw.rstrip("…")
                    v = T.PREMODS.get(w) or T.MODS.get(w) or T.NUMW[w]
                    r += ("" if not r else (" " if r.endswith(S.PE) else ", ")) + v + raw[len(w):]
                E.fired["cut modifier group"] += 1
                return S.cap(r) if cs[:1].isupper() else r
            if m := re.fullmatch(r"((?:\S+… )+)(\S.*)", cs):        # cut modifiers before another clause
                lead = [w.rstrip("…") for w in m.group(1).split()]
                if all(S.low(w) in T.MODS for w in lead):
                    r = E._try(vara_clause, m.group(2))
                    if r is not None:
                        E.fired["cut modifiers before another clause"] += 1
                        return " ".join(T.MODS[S.low(w)] + S.PE for w in lead) + " " + r
            if m := re.fullmatch(r"(\([^()]*\)) (.+)", cs):        # a note before the clause
                return (T.INLINE_NOTES.get(m.group(1)) or T.note_vi(m.group(1))) + " " + vara_clause(m.group(2))
            if m := re.fullmatch(r"(.+?) (\([^()]*\))", cs):        # a note after a cut clause («ekaṃ (…)»)
                r = E._try(vara_clause, m.group(1))
                if r is not None:
                    return r + " " + (T.INLINE_NOTES.get(m.group(2)) or T.note_vi(m.group(2)))
            if E.member_of(cs) and cs.endswith("o"):               # a member alone after a cut (what arises)
                return E.cat(E.member_of(cs))
            hm = T.HEAD_TOK.match(cs)
            if hm and hm.lastgroup in ("ACC", "NOM"):              # a vāra head again after a cut
                r = E._try(T.flow, cs)
                if r is None and getattr(E, "head_cut", None):
                    r = E.head_cut(cs)
                if r is not None:
                    E.fired["vāra head inside a cut explanation"] += 1
                    return r
            time, body = "", lc
            if " " in lc and lc.split(" ", 1)[0] in T.TIME:
                time, body = T.TIME[lc.split(" ", 1)[0]] + ", ", lc.split(" ", 1)[1]
            if time and body in E.frag:                            # «arūpe bhāvanāya…» (a cut member after a time)
                r = time + E.frag[body]
                return S.cap(r) if cs[:1].isupper() else r
            if time and (m := re.fullmatch(r"(\([^()]*\)) (.+)", body)):   # «ahetukapaṭisandhikkhaṇe (…) X paccayā Y»
                r = E._try(vara_clause, m.group(2))
                if r is not None:
                    r = time.rstrip(", ") + " " + (T.INLINE_NOTES.get(m.group(1)) or T.note_vi(m.group(1))) + ", " + r
                    return S.cap(r) if cs[:1].isupper() else r
            r = E._try(T.np_vi, body)                             # a cut accusative («dve khandhe ca vitakkañca…»)
            if r is None and body.endswith(" ca"):
                r = E._try(T.np_vi, body[:-3])
                r = r + " và" if r is not None else None
            if r is not None:
                E.fired["cut noun phrase before its verb"] += 1
                r = time + r
                return S.cap(r) if cs[:1].isupper() else r
            raise
    T.vara_clause = vara_clause
    base_lc = T.list_clause

    def list_clause(c):
        """1-01's list_clause; the cut list before a clause keeps its members alone (the retry never joins them)."""
        return base_vc2(c) if precheck[0] else base_lc(c)
    base_vc2 = vara_clause
    T.list_clause = list_clause
    base_te = T.tr_expl

    def tr_expl(e):
        """1-01's tr_expl; where its merge of cut modifiers into a verbless noun phrase would put two «…» side by
        side, the modifiers stay in Pāli order before the phrase («thuộc phần bên ngoài… do thời tiết sinh ra… một yếu
        tố cơ bản…»)."""
        r = base_te(e)
        if S.PE + S.PE in r or f"{S.PE} {S.PE}" in r:
            precheck[0] = True
            try:
                r = base_te(e)
            finally:
                precheck[0] = False
        return r
    T.tr_expl = tr_expl
    T.tr_count = shared_count(T, T.tr_count, E.fired)
    base_ts = T.tr_sentence

    def tr_sentence(s, ctx):
        """1-02's tr_sentence; a head with several «Xpaccayā – explanation» parts in one sentence (^7-7-40):
        «head – expl… Ypaccayā – expl… Zpaccayā…»."""
        if s.count(" – ") >= 2 and not ctx.get("panha") and s not in T.EXACT:
            r = E._try(multi_dash, s)
            if r is not None:
                E.fired["several condition explanations in one sentence"] += 1
                return r
        return base_ts(s, ctx)

    def abl_chain(t):
        out = ""
        for piece in re.split(r"(…\s*|, |\s*\([^()]*\)\s*)", t):
            if not piece:
                continue
            if piece.startswith("…"):
                out += S.PE + " "
            elif piece == ", ":
                out = out.rstrip() + ", "
            elif piece.strip().startswith("("):
                n = piece.strip()
                out = out.rstrip() + " " + (T.INLINE_NOTES.get(n) or T.note_vi(n))
            else:
                out += T.abl_vi(*T.abl_word(piece.strip()))
        return out.strip()

    def multi_dash(s):
        parts = s.split(" – ")
        out = T.flow(parts[0])
        for p in parts[1:-1]:
            m = re.fullmatch(r"(.*?)(…\s*(?:\([^()]*\)\s*)?|\s+\([^()]*\)\s*)((?:\w+paccayā(?:…\s*|, ))*\w+paccayā)", p)
            T.need(m, f"multi-dash part {p[:50]!r}")
            sep = m.group(2)
            nm = re.search(r"\([^()]*\)", sep)
            sep_vi = (S.PE if "…" in sep else "") + (" " + (T.INLINE_NOTES.get(nm.group(0)) or T.note_vi(nm.group(0)))
                                                     if nm else "") + " "
            out += " – " + T.tr_expl(m.group(1)) + sep_vi + abl_chain(m.group(3))
        last = parts[-1]
        if m := re.fullmatch(r"(.*?)((?:…\s*\w+paccayā(?=…|\s*\(|\.|$)(?:\s*\([^()]*\)(?=…))?)+)(…?)(\s*\([^()]*\))?(\.?)",
                             last):
            note = (" " + (T.INLINE_NOTES.get(m.group(4).strip()) or T.note_vi(m.group(4).strip()))) if m.group(4) \
                else ""
            end = (S.PE if m.group(3) else "") + note + ("" if m.group(3) and not note else m.group(5))
            out += " – " + T.tr_expl(m.group(1)) + S.PE + " " + abl_chain(m.group(2).lstrip("… ")) + end
        else:
            out += " – " + T.tr_expl(last)
        return out
    T.tr_sentence = tr_sentence
    base_tp = T.tr_panha

    def tr_panha(s):
        """1-02's tr_panha; a cut «…» just before the verb («… patthanāya… upanissayapaccayena paccayo.») ends the
        Vietnamese once the verb has moved before its «cho …» objects: the final «.» is absorbed («….» never)."""
        r = base_tp(s)
        if r.endswith(S.PE + "."):
            E.fired["cut before the verb: final full stop absorbed"] += 1
            r = r[:-1]
        return r
    T.tr_panha = tr_panha
    base_chunks = T.panha_chunks

    def panha_chunks(words):
        """1-02's chunker; «pacchimānaṃ pacchimānaṃ» cut before its noun («… pacchimānaṃ pacchimānaṃ…pe…») is one
        dative «cho những gì sau, sau nữa»."""
        ws = list(words)
        for i in range(len(ws) - 1):
            if ws[i] == ws[i + 1] == "pacchimānaṃ" and (i + 2 == len(ws) or ws[i + 2] in ("…", ",")):
                ws[i:i + 2] = ["pacchimānaṃ¦pacchimānaṃ"]
                E.fired["pacchimānaṃ pacchimānaṃ cut before its noun"] += 1
                break
        return base_chunks(ws)
    T.panha_chunks = panha_chunks
    for k, cv in list(T.PLEX.items()):                             # «X parikammañca» (with «và» after it)
        if k.endswith(" parikammaṃ") and cv[0] == "N":
            T.PLEX.setdefault(k[:-1] + "ñca", ("N+", cv[1]))
    base_flow = E.flow

    def flow(p):
        """1-02's flow; a head whose conditions end in a comma list («atthipaccayā… natthipaccayā, vigatapaccayā,
        avigatapaccayā (saṃkhittaṃ).»)."""
        if m := ABL_LIST.fullmatch(p):
            ab = ", ".join(T.abl_vi(*T.abl_word(x)) for x in m.group(2).split(", "))
            note = (" " + T.note_vi(m.group(3).strip())) if m.group(3) else ""
            return base_flow(m.group(1)) + " " + ab + note + m.group(4)
        p2 = CUT_STEM_RE.sub(lambda mm: mm.group(1) + "paccayā", p)  # «… āhāra… indriya… avigatapaccayā.»
        if p2 != p:
            E.fired["bare condition stem cut by … in a head = the ablative, as meant"] += 1
        return base_flow(p2)
    E.flow = flow
    T.flow = flow
    pat = T.HEAD_TOK.pattern                                       # a count cut by «…» in a head («… tīṇi…»)
    cnt_old = "nava|dasa))(?=[\\s.]|$)"
    T.need(cnt_old in pat, "HEAD_TOK count pattern")
    T.HEAD_TOK = re.compile(pat.replace(cnt_old, "nava|dasa))(?=[\\s.…]|$)"), re.X)

    def head_cut(cs):
        """A vāra head whose arising member is cut by «…pe…» («X dhammaṃ paṭicca nevadassanena nabhāvanāya…»):
        «LEAD hiện tượng X mà hiện tượng Y…» (the cut member completed, as meant); None if not one."""
        cuts = E.vocab.get("CUT_MEMBER", {})
        if not cuts:
            return None
        calt = "|".join(sorted(map(re.escape, cuts), key=len, reverse=True))
        m = re.fullmatch(rf"(.+? (?:{T.VERB_RE})) ({calt})(?:(…)\s*(.*))?", cs)
        if not m:
            return None
        head = E._try(base_flow, m.group(1))
        if head is None:
            return None
        out = f"{head} mà {E.cat(cuts[m.group(2)])}{m.group(3) or ''}"
        rest = m.group(4)
        if rest:
            r = E._try(base_flow, rest) if T.is_abl(rest.split(" ")[0].rstrip("….,")) else None
            if r is None:
                r = T.tr_expl(rest)
            out += " " + (S.low(r) if not rest[:1].isupper() else r)
        E.fired["vāra head with its arising member cut"] += 1
        return out
    E.head_cut = head_cut
    base_flow2 = T.flow

    def flow2(p):
        if (m := re.search(r"(?<!\w)(\S+) (\{[^{}]*\})(?= )", p)) and E.member_of(m.group(1)):
            # a variant after a member in a vāra head («nevasekkhanāsekkho {…} dhammo»): put after its Vietnamese
            plain = p[:m.start(2) - 1] + p[m.end(2):]
            r = flow2(plain)
            key = E.member_of(m.group(1))
            k = sum(1 for w in re.findall(r"\S+", p[:m.start(1)]) if E.member_of(w) == key)
            cat = E.cat(key)
            pos = -1
            for _ in range(k + 1):
                pos = S.low(r).find(cat, pos + 1)
                T.need(pos >= 0, f"variant place {p[:50]!r}")
            E.fired["variant after a member in a head"] += 1
            return r[:pos + len(cat)] + " " + multi_variant(m.group(2)) + r[pos + len(cat):]
        r = head_cut(p)
        if r is not None:
            return r
        if m := re.fullmatch(r"(.*\w+paccayā \([^()]*\)), (\w+paccayā.*)", p):   # «… navipākapaccayā (…), naāhāra…»
            a = E._try(base_flow2, m.group(1))
            b = E._try(base_flow2, m.group(2))
            if a is not None and b is not None:
                return f"{a}, {S.low(b)}"
        try:
            return base_flow2(p)
        except Exception as e:                       # noqa: BLE001
            if type(e).__name__ != "Unplaced":
                raise
            # «… naadhipatipaccayā (paripuṇṇaṃ) asaññasattānaṃ…pe… X paccayā Y.»: the explanation follows with no dash
            if m := re.fullmatch(r"(.+?\w+paccayā \([^()]*\)) ((?!\w+paccayā)\S.*)", p):
                a = E._try(base_flow2, m.group(1))
                if a is not None:
                    E.fired["explanation after a note, no dash"] += 1
                    return a + " " + T.tr_expl(m.group(2))
            raise
    E.flow = flow2
    T.flow = flow2
    base_narr1 = E.narr1

    def narr1(lc):
        """1-02's narr1; a subject before the member's jhānā chain («ariyā X jhānā vuṭṭhahitvā§…»)."""
        subj_re = "|".join(sorted(map(re.escape, T.SUBJ_N), key=len, reverse=True))
        if m := re.fullmatch(rf"({subj_re}) (\S+ā jhānā vuṭṭhahitvā§.+)", lc):
            return f"{T.SUBJ_N[m.group(1)]} {base_narr1(m.group(2))}"
        if m := re.fullmatch(r"((?:(?:maggaṃ|samāpattiṃ|abhiññaṃ|vipassanaṃ)…\s*)+)(\S.+? upanissāya .+)", lc):
            # «…, maggaṃ…pe… samāpattiṃ…pe… X sīlaṃ…pe… patthanaṃ upanissāya …» (no full stop after the cut
            # objects of the previous «uppādeti»): the cut objects first, then the new «nương tựa vào …» clause
            lead = (S.PE + " ").join(T.ACC_OBJ[x.strip()] for x in m.group(1).split("…") if x.strip())
            E.fired["cut objects of the previous verb before a new upanissāya clause"] += 1
            return f"{lead}{S.PE} {narr1(m.group(2))}"
        try:
            return base_narr1(lc)
        except Exception as e:                       # noqa: BLE001
            if type(e).__name__ != "Unplaced":
                raise
            if m := re.fullmatch(r"(.+?) upanissāya… (.+)", lc):  # «X… Y upanissāya…pe… vipassati» (verb cut off)
                o = E._try(E.obj_list, m.group(1))
                r = E._try(E.narr_any, m.group(2))
                if o is not None and r is not None:
                    E.fired["upanissāya cut before its verb"] += 1
                    return f"nương tựa vào {o}{S.PE} {r}"
            if m := re.fullmatch(rf"({subj_re}) (.+)", lc):    # «ariyā X pahīne kilese paccavekkhanti»
                r = E._try(base_narr1, m.group(2))
                if r is not None:
                    E.fired["subject before a narrative clause"] += 1
                    return f"{T.SUBJ_N[m.group(1)]} {r}"
            raise
    E.narr1 = narr1
    T.narr_clause1 = narr1
    for a in E.members:                                            # «Xassa ca Yassa ca dhammassa» after a cut
        for b in E.members:
            if a is not b:
                T.PLEX.setdefault(f"{a.tok}assa ca {b.tok}assa ca dhammassa", ("D", E.cats([a.key, b.key])))
        E.frag.setdefault(f"{a.tok}ena cittena", E.with_mind(a.key))  # «… Xena cittena (saṃkhittaṃ)» (a cut)
        T.CLAUSES.setdefault(f"jhāne parihīne vippaṭisārissa {a.tok}aṃ domanassaṃ uppajjati",
                             f"khi tầng thiền đã suy thoái, nỗi buồn {a.vi} sinh khởi nơi người ân hận")
    for mb in E.members:                                           # the jhāna preparation with a member
        T.PLEX.setdefault(f"{mb.tok}assa jhānassa parikammaṃ", ("N", f"công việc chuẩn bị của tầng thiền {mb.vi}"))
        T.PLEX.setdefault(f"{mb.tok}assa jhānassa parikammañca",
                          ("N+", f"công việc chuẩn bị của tầng thiền {mb.vi}"))
    for k, vi in T._ORD.items():
        T.PLEX.setdefault(f"{k}assa jhānassa parikammañca", ("N+", f"công việc chuẩn bị của tầng thiền {vi}"))
    T.CA_PRODUCTS.update(GROUP_CA)
    base_loose, base_note = E.panha_loose, E.note_vi

    def panha_loose(s):
        """1-02's panha_loose; the «, » inside a bracketed note does not cut the note into pieces."""
        return base_loose(re.sub(r"\([^()]*\)", lambda m: m.group(0).replace(", ", NOTE_COMMA), s))

    def note_vi(n):
        return base_note(n.replace(NOTE_COMMA, ", "))
    E.panha_loose = panha_loose
    E.note_vi = note_vi
    T.note_vi = note_vi
    base_piece = E.piece_vi

    def piece_vi(p):
        """1-02's piece_vi; a piece that is only a bracketed note («…, (note), …»)."""
        if re.fullmatch(r"\([^()]*\)", p.strip()):
            return note_vi(p.strip())
        return base_piece(p)
    E.piece_vi = piece_vi
    for k, v in list(T.ACC_OBJ.items()):                           # «X aniccato…pe… vipassati» (one piece)
        for vb in ("vipassati", "vipassanti"):
            E.frag.setdefault(f"{k} aniccato{INSIGHT_CUT}{vb}", f"nhìn thấy rõ {v} là vô thường{S.PE}")
    return E


def make_engine():
    E = install_shared(TR.Triplet("2-01", MEMBERS, VOCAB))
    T = E.T
    sv, vm, av = (m.key for m in MEMBERS)
    # ^7-7-1xx: a pañhā body cut by a note before its count; a head list cut three times before its count
    T.EXACT["Savitakkasavicāro dhammo savitakkasavicārassa dhammassa nissayapaccayena paccayo – savitakkasavicāro "
            "eko khandho tiṇṇannaṃ khandhānaṃ (saṃkhittaṃ) satta."] = (
        f"{E.panha_frame([sv], 'nissaya', [sv])} – {E.panha_np_only('savitakkasavicāro eko khandho tiṇṇannaṃ khandhānaṃ')}"
        f" {T.INLINE_NOTES['(saṃkhittaṃ)']} có bảy.")
    T.EXACT["Savitakkasavicāro ca avitakkavicāramatto ca dhammā savitakkasavicārassa dhammassa… avitakkaavicārassa "
            "dhammassa… savitakkasavicārassa ca avitakkaavicārassa ca dhammassa… tīṇi."] = (
        f"{S.cap(E.cats([sv, vm]))} cho {E.cat(sv)}{S.PE} cho {E.cat(av)}{S.PE} cho {E.cats([sv, av])}{S.PE} có ba.")
    return E


def main():
    E = make_engine()
    E.run(NAME, "adh-2-01", NOTES_MD, lambda e: TR.generic_notes(e, NAME, "2-01-vitakkattika", VOCAB, EXTRA, REUSED),
          REUSED)


if __name__ == "__main__":
    main()
