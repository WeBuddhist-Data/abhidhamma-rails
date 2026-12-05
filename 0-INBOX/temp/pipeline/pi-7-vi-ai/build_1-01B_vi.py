# -*- coding: utf-8 -*-
"""pi-7 (Paṭṭhāna) Vietnamese zero-shot: chapter 1-01-kusalattika, PART B (Pañhāvāro … «Kusalattikaṃ niṭṭhitaṃ»).

Setter of frame family B (the question-and-answer frames of the Pañhāvāra, the ghaṭanā combinations, the pañhā
counts).  Every frame is a module constant or a helper below; notes-1-01B.md lists them «Pāli = tiếng Việt».

    import sys; sys.path.insert(0, r"D:\\Work\\OpenPecha\\abhidhamma-rails\\0-INBOX\\temp\\pipeline\\pi-7-vi-ai")
    import importlib.util  # the file name has a hyphen
    spec = importlib.util.spec_from_file_location("B", r"...\\build_1-01B_vi.py"); B = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(B)
    B.gives_sentence("Kusalo dhammo kusalassa dhammassa hetupaccayena paccayo")
    B.count_line("Hetuyā satta, ārammaṇe nava.")      B.heading_b("*Hetusabhāgaṃ*")

Importing writes nothing; run  python -I -X utf8 -B build_1-01B_vi.py  to build parts/vi/1-01-kusalattika-B.md.
Uses build_sample_vi (S) for the 24 conditions, categories, count frame «trường hợp … có …», headings and checks.
"""
import importlib.util
import pathlib
import re
import sys
import unicodedata

HERE = pathlib.Path(r"D:\Work\OpenPecha\abhidhamma-rails\0-INBOX\temp\pipeline\pi-7-vi-ai")
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))
import build_sample_vi as S  # noqa: E402

SRC = HERE / "parts" / "pali" / "1-01-kusalattika-B.md"
OUT = HERE / "parts" / "vi" / "1-01-kusalattika-B.md"
A_BUILDER = HERE / "build_1-01A_vi.py"

cap, low, join_and = S.cap, S.low, S.join_and
COND = S.COND
STEMS_RE = S.STEMS_RE


def cn(k, neg=False):
    return S.cond_neg_name(k) if neg else S.cond_name(k)


def load_family_a():
    """build_1-01A_vi.py (family A setter) if it exists when we build; None otherwise (importing it writes nothing)."""
    if not A_BUILDER.exists():
        return None
    return importlib.import_module("build_1-01A_vi")


A = load_family_a()
# family A frames used here (fallbacks = the same strings, for a build before A existed)
YATHA_A = A.YATHA if A else "(Như {x}, {s}nên được trình bày chi tiết như vậy.)"   # (Yathā X, evaṃ [S] vitthāretabbaṃ.)


# ====================================================================== family B: the pañhā frame
# «A dhammo B dhammassa Xpaccayena paccayo» = «A làm điều kiện bằng điều kiện X cho B» (= S.GIVES, pi-5 frame).
# Inside a sentence the condition phrase is placed before the FIRST dative of its clause; later pairs cut by «…»
# keep only «S cho O» («Sự thuận theo làm điều kiện bằng điều kiện kế cận cho sự chuyển đổi dòng dõi… sự thuận theo
# cho sự trong sạch…»).  A run of datives is «cho a, cho b và cho c» (S._dat).
VERB_GIVES = "làm điều kiện bằng điều kiện {x}"
CHO = "cho {o}"
UDDHARA = "{s} đối với {o}: {l}"          # Kusalo ca abyākato ca dhammā kusalassa dhammassa sahajātaṃ, purejātaṃ.

K = S.KHANDHA                              # khối
MB = S.MAHABHUTA                           # yếu tố cơ bản
VAT = S.VATTHU                             # chỗ dựa
VK = S.X_ADJ["vipākābyākataṃ kiriyābyākataṃ"]   # không xác định … thuộc quả của nghiệp hay mang tính chức năng
VA = S.VIPAKA_ABY                          # không xác định về mặt đạo đức thuộc quả của nghiệp
KA = S.KIRIYA                              # không xác định về mặt đạo đức mang tính chức năng
ABY = S.CAT["abyākata"]
TH = {"kusal": "thiện", "akusal": "bất thiện"}

# ---- people, knowledges, attainments (pi-1 … pi-6 words, asserted in CROSS_BOOK_B)
ARAHA = "bậc A-la-hán"                     # arahā (pi-2)
SEKKHA = "những người còn đang tu học"     # sekkhā (pi-1 sekkha «người còn đang tu học»)
PUTHU = "những người phàm phu"             # puthujjanā (pi-1 «người phàm phu»)
SAMANGI = "người có được tâm {a}"          # Xcittasamaṅgissa (pi-2 samaṅgissa «người có được»)
CETOPARIYA = "hiểu biết bao quát tâm"      # cetopariyañāṇa (pi-5 cetopariyāye ñāṇaṃ)
NANA = [("iddhividhañāṇa", "hiểu biết về các loại thần thông"),           # pi-2 iddhi «thần thông»
        ("cetopariyañāṇa", CETOPARIYA),
        ("pubbenivāsānussatiñāṇa", "hiểu biết về sự nhớ lại các đời sống trước"),   # pi-4
        ("yathākammūpagañāṇa", "hiểu biết về các chúng sinh đi theo nghiệp của mình"),  # pi-2 yathākammūpage
        ("anāgataṃsañāṇa", "hiểu biết về phần tương lai")]                # pi-2 anāgata «thuộc tương lai» (new)
DIBBACAKKHU = "thiên nhãn"                 # dibba cakkhu (pi-2 / pi-5 «bằng thiên nhãn»)
DIBBASOTA = "yếu tố thiên nhĩ"             # dibbā sotadhātu (pi-5 «bằng yếu tố thiên nhĩ»)
ARUPA = [("ākāsānañcāyatana", "lĩnh vực không gian vô tận"), ("viññāṇañcāyatana", "lĩnh vực thức vô tận"),
         ("ākiñcaññāyatana", "lĩnh vực không có gì cả"),
         ("nevasaññānāsaññāyatana", "lĩnh vực không phải tri giác cũng không phải không tri giác")]   # pi-2
ORD = [("paṭham", "thứ nhất"), ("dutiy", "thứ hai"), ("tatiy", "thứ ba"), ("catutth", "thứ tư")]
JHANA_N = "tầng thiền {o}"                 # paṭhamaṃ jhānaṃ (pi-1 «tầng thiền thứ nhất»)
MAGGA_N = "con đường {o}"                  # paṭhamo maggo
PARIKAMMA = "công việc chuẩn bị cho {x}"   # Xssa parikammaṃ (new)
PHALASAMAPATTI = "thành tựu thiền thuộc thành quả"      # phalasamāpatti (pi-2 samāpatti, core phala) (new)
KIRIYASAMAPATTI = "thành tựu thiền mang tính chức năng"  # kiriyasamāpatti (new)
PATISAMBHIDA = [("attha", "ý nghĩa"), ("dhamma", "các hiện tượng"), ("nirutti", "cách diễn đạt"),
                ("paṭibhāna", "tài ứng đáp")]      # pi-2 «hiểu biết thông suốt về …»
THANATHANA = "sự thông thạo về điều có thể xảy ra và điều không thể xảy ra"   # ṭhānāṭhānakosalla (pi-5 ṭhānāṭhāna)
GOTRABHU = "sự chuyển đổi dòng dõi"        # gotrabhu (pi-4 gotrabhū «người chuyển đổi dòng dõi»)
VODANA = "sự trong sạch"                   # vodāna (pi-2 / pi-5)
ANULOMA = "sự thuận theo"                  # anuloma (moment of conformity; pi-2 anulomika «thuận theo») (new)
VUTTHANA = "sự xuất khỏi"                  # vuṭṭhāna (pi-2)
BHAVANGA = "dòng sống tiềm tàng"           # bhavaṅga (new)
AVAJJANA = "sự hướng đến"                  # āvajjanā (pi-5 āvajjanā «sự hướng đến»)
PHALA = "thành quả"                        # phala (core)
NIBBANA = "Niết-bàn"
NIRODHA_VUTTHA = "của người đang xuất khỏi sự chấm dứt"   # nirodhā vuṭṭhahantassa (pi-5)
KIRIYA_N = "hiện tượng mang tính chức năng"   # kiriyaṃ / kiriyassa
VINNANA = "thức qua {s}"                   # cakkhuviññāṇa … (pi-1 «thức qua mắt»)
SENSES = [("cakkhu", "cakkhāyatanaṃ", "cakkhundriyaṃ", "mắt", "rūpāyatanaṃ", "hình sắc"),
          ("sota", "sotāyatanaṃ", "sotindriyaṃ", "tai", "saddāyatanaṃ", "âm thanh"),
          ("ghāna", "ghānāyatanaṃ", "ghānindriyaṃ", "mũi", "gandhāyatanaṃ", "mùi"),
          ("jivhā", "jivhāyatanaṃ", "jivhindriyaṃ", "lưỡi", "rasāyatanaṃ", "vị"),
          ("kāya", "kāyāyatanaṃ", "kāyindriyaṃ", "thân", "phoṭṭhabbāyatanaṃ", "vật xúc chạm")]
SUKHA_K = "sự dễ chịu nơi thân"            # kāyikaṃ sukhaṃ (pi-1 kāyika «nơi thân», sukha «sự dễ chịu»)
DUKKHA_K = "sự khó chịu nơi thân"          # kāyikaṃ dukkhaṃ (pi-1 «sự khó chịu»)
UTU, BHOJANA, SENASANA = "thời tiết", "thức ăn", "chỗ ở"   # sample utubhojana / senāsana
QUALITIES = {"saddh": "niềm tin", "sīl": "giới hạnh", "sut": "sự học hỏi", "cāg": "sự xả bỏ", "paññ": "trí tuệ"}
KILESA_W = {"rāg": "sự tham đắm", "dos": "sân hận", "moh": "si mê", "mān": "sự kiêu mạn", "diṭṭh": "quan điểm",
            "patthan": "sự mong ước"}      # pi-1 rāga «tham đắm», core dosa / moha / māna / diṭṭhi, pi-1 patthanā
CRIMES = [  # noun nominative, dative, Vietnamese (pi-2 / pi-4 / pi-5)
    ("pāṇātipāto", "pāṇātipātassa", "việc sát hại sinh mạng"),
    ("adinnādānaṃ", "adinnādānassa", "việc lấy của không được cho"),
    ("kāmesumicchācāro", "kāmesumicchācārassa", "hành vi sai trái trong các dục lạc"),
    ("musāvādo", "musāvādassa", "việc nói dối"),
    ("pisuṇavācā", "pisuṇāya vācāya", "lời nói chia rẽ"),
    ("pharusavācā", "pharusāya vācāya", "lời nói thô ác"),
    ("samphappalāpo", "samphappalāpassa", "việc nói lời phù phiếm"),
    ("abhijjhā", "abhijjhāya", "sự thèm muốn"),
    ("byāpādo", "byāpādassa", "ác ý"),
    ("micchādiṭṭhi", "micchādiṭṭhiyā", "quan điểm sai lầm")]
ANANTARIYA = [("mātughātikamma", "nghiệp giết mẹ"), ("pitughātikamma", "nghiệp giết cha"),
              ("arahantaghātikamma", "nghiệp giết bậc A-la-hán"), ("ruhiruppādakamma", "nghiệp làm chảy máu"),
              ("saṅghabhedakamma", "nghiệp chia rẽ Tăng đoàn")]   # pi-5 mātughātako «kẻ giết mẹ» …
NIYATA_MD = "quan điểm sai lầm cố định"    # niyatamicchādiṭṭhi (pi-2 niyata «cố định»)

# ---- labels (the kinds of a condition, left of «–» or in a list)
LABELS = {
    "ārammaṇādhipati": "chủ đạo theo đối tượng", "sahajātādhipati": "chủ đạo theo sự cùng sinh",
    "ārammaṇūpanissayo": "nương tựa mạnh mẽ theo đối tượng",
    "anantarūpanissayo": "nương tựa mạnh mẽ theo sự kế cận", "pakatūpanissayo": "nương tựa mạnh mẽ tự nhiên",
    "ārammaṇapurejātaṃ": "sinh trước theo đối tượng", "vatthupurejātaṃ": "sinh trước theo chỗ dựa",
    "sahajātā": "cùng sinh", "sahajātaṃ": "cùng sinh", "sahajāto": "cùng sinh",
    "nānākkhaṇikā": "khác thời điểm",
    "purejātaṃ": "sinh trước", "pacchājātaṃ": "sinh sau", "pacchājātā": "sinh sau",
    "āhāraṃ": "dưỡng chất", "indriyaṃ": "năng lực",
}
SPELL, VAR = S.SPELL, S.VAR
VARIANT_KIND = {"nānākhaṇikā": SPELL, "pahīnakilese": SPELL, "vikkhambhitakilese": SPELL, "nahetumūlake": VAR}


def variant_b(text):
    m = re.fullmatch(r"\{(?P<w>.+?) \((?P<s>[^)]+)\)\}", text.strip())
    if not m:
        raise ValueError(f"bad variant {text!r}")
    sig = ", ".join(cap(x.strip()) + "." for x in m["s"].split(".") if x.strip())
    return f"[{VARIANT_KIND[m['w']]} ({sig}): {m['w']}]"


# ---- notes in brackets
SAMKHITTA = "đã được tóm lược"             # saṃkhittaṃ (= 1-01-A «Đã được tóm lược», 4-16 «(đã được tóm lược)»)
YATHA_ONLY = "như {x}"                     # (yathā X {variant}. Saṃkhittaṃ)
NOTE_X = {
    "Saṃkhittaṃ": cap(SAMKHITTA), "saṃkhittaṃ": SAMKHITTA, "saṃkhittaṃ.": SAMKHITTA + ".",
    "mūlakaṃ saṃkhittaṃ": "chuỗi khởi đầu " + SAMKHITTA,
    "kātabbaṃ": "nên được làm",            # harmonise 2026-11-27: the majority kātabba- rendering (= 1-01-C); was «cần được thực hiện»
    "Cakkaṃ bandhitabbaṃ.": "Nên kết thành vòng xoay.",
    "Cakkaṃ kātabbaṃ.": "Nên làm thành vòng xoay.",
}
WITHOUT_VIPAKA = "(Không có {c} – {n})"     # (Avipākaṃ – 4)
WITH_VIPAKA = "(Có {c} – {n})"              # (Savipākaṃ – 5)  (sample «(savipākaṃ)» = «(có điều kiện quả của nghiệp)»)


def ref_b(x):
    """nahetumūlakaṃ / anantarapaccayaṃ / nahetupaccayā / atthipaccayaṃ / nahetumūlakaṃ {…}"""
    if x.endswith("mūlakaṃ"):
        return low(S.translate_heading_text(cap(x)))
    m = re.fullmatch(rf"(?P<neg>na|no)?(?P<k>{STEMS_RE})paccay(?:aṃ|ā|o)", x)
    if m:
        return cn(m["k"], bool(m["neg"]))
    raise ValueError(f"unknown reference {x!r}")


def note_b(t):
    inner = t[1:-1]
    if re.fullmatch(r"\d+", inner):
        return t
    if inner in NOTE_X:
        return f"({NOTE_X[inner]})"
    m = re.fullmatch(r"(?P<A>A|Sa)vipākaṃ – (?P<n>\d+)", inner)
    if m:
        return (WITHOUT_VIPAKA if m["A"] == "A" else WITH_VIPAKA).format(c=cn("vipāka"), n=m["n"])
    m = re.fullmatch(r"(?P<Y>[Yy])athā (?P<x>\S+?),? evaṃ (?:(?P<y>\S+mūlakaṃ) )?vitthāretabbaṃ(?P<dot>\.?)", inner)
    if m:   # family A frame «(Như X, [Y] nên được trình bày chi tiết như vậy.)»
        s = YATHA_A.format(x=ref_b(m["x"]), s=ref_b(m["y"]) + " " if m["y"] else "")[1:-2] + m["dot"]
        return "(" + (s if m["Y"] == "Y" else low(s)) + ")"
    m = re.fullmatch(rf"Yathā (?P<x>{STEMS_RE})paccayo vitthārito,? evaṃ (?P<y>{STEMS_RE})paccayo vitthāretabbo\.",
                     inner)
    if m:
        return S.VITTHARA.format(x=cn(m["x"]), w="", y=cn(m["y"]), z="")
    m = re.fullmatch(r"yathā (?P<x>\S+) (?P<v>\{[^}]*\})\. Saṃkhittaṃ", inner)
    if m:
        return f"({YATHA_ONLY.format(x=ref_b(m['x']))} {variant_b(m['v'])}. {cap(SAMKHITTA)})"
    if A and "sadisaṃ" in inner:            # family A: (… sadisaṃ) / (Xpaccayampi Ypaccayampi Zpaccayasadisaṃ.)
        return A.note(t)
    m = re.fullmatch(rf"Na(?P<k>{STEMS_RE})paccayā (?P<loc>\S+) (?P<n>\S+) pañhā\.", inner)
    if m:   # (Naindriyapaccayā kamme satta pañhā.)
        k2 = S.COND_LOC[m["loc"]]
        return f"({cap(S.cond_abl(m['k'], True))}, {S.COUNT_LOC.format(c=cn(k2), n=NUM[m['n']])} câu hỏi.)"
    raise ValueError(f"unknown note {t!r}")


# ====================================================================== the noun-phrase lexicon of the pañhā frame
# LEX[key] = ("NOM", vi, singular) | ("DAT", vi) | ("DYN",) | ("PRE", vi) | ("LABEL", vi) | ("GEN", vi) | ("TRUNC",)
LEX = {}


def nom(key, vi, sg=False):
    LEX[key] = ("NOM", vi, sg)


def dat(key, vi):
    LEX[key] = ("DAT", vi)


for _st, _a in TH.items():
    nom(f"{_st}o dhammo", S.CAT_NOUN.format(a=_a), True)
    dat(f"{_st}assa dhammassa", S.CAT_NOUN.format(a=_a))
    nom(f"{_st}ā hetū", f"các gốc rễ {_a}")
    nom(f"{_st}o eko khandho", f"một {K} {_a}", True)
    nom(f"{_st}ā khandhā", f"các {K} {_a}")
    nom(f"{_st}ādhipati", f"yếu tố chủ đạo {_a}", True)
    nom(f"{_st}ā cetanā", f"chủ ý {_a}", True)
    nom(f"{_st}ā āhārā", f"các dưỡng chất {_a}")
    nom(f"{_st}ā indriyā", f"các năng lực {_a}")
    nom(f"{_st}āni jhānaṅgāni", f"các chi phần của tầng thiền {_a}")
    nom(f"{_st}āni maggaṅgāni", f"các chi phần của con đường {_a}")
    nom(f"purimā purimā {_st}ā khandhā", f"các {K} {_a} trước, trước nữa")
    dat(f"pacchimānaṃ pacchimānaṃ {_st}ānaṃ khandhānaṃ", f"các {K} {_a} sau, sau nữa")
    nom(f"pacchājātā {_st}ā khandhā", f"các {K} {_a} sinh ra sau")
    nom(f"{_st}ā khandhā ca mahābhūtā ca", f"các {K} {_a} và các {MB}")
    nom(f"{_st}o eko khandho ca vatthu ca", f"một {K} {_a} và {VAT}", True)
    nom(f"{_st}ā khandhā ca kabaḷīkāro āhāro ca", f"các {K} {_a} và thức ăn trong vai trò dưỡng chất")
    nom(f"pacchājātā {_st}ā khandhā ca rūpajīvitindriyañca",
        f"các {K} {_a} sinh ra sau và năng lực sống thuộc vật chất")
    nom(f"{_st}ā khandhā ca rūpajīvitindriyañca", f"các {K} {_a} và năng lực sống thuộc vật chất")
    nom(f"{_st}aṃ", S.CAT_NOUN.format(a=_a), True)
    nom(f"{_st}aṃ kammaṃ", f"nghiệp {_a}", True)
    dat(f"{_st}ānaṃ khandhānaṃ", f"các {K} {_a}")
    nom(f"{_st}o ca abyākato ca dhammā", S.cats_vi([_st + "a", "abyākata"]))
    dat(f"{_st}assa ca abyākatassa ca dhammassa", S.cats_vi([_st + "a", "abyākata"]))
nom("abyākato dhammo", S.CAT_NOUN.format(a=ABY), True)
dat("abyākatassa dhammassa", S.CAT_NOUN.format(a=ABY))
nom("abyākatā khandhā", f"các {K} {ABY}")
for _pk, _vi in (("vipākābyākatā kiriyābyākatā", VK), ("vipākābyākatā", VA)):
    nom(f"{_pk} hetū", f"các gốc rễ {_vi}")
    nom(f"{_pk} cetanā", f"chủ ý {_vi}", True)
    nom(f"{_pk} āhārā", f"các dưỡng chất {_vi}")
    nom(f"{_pk} indriyā", f"các năng lực {_vi}")
    nom(f"{_pk} khandhā", f"các {K} {_vi}")
for _pk, _vi in (("vipākābyākatāni kiriyābyākatāni", VK), ("vipākābyākatāni", VA)):
    nom(f"{_pk} jhānaṅgāni", f"các chi phần của tầng thiền {_vi}")
    nom(f"{_pk} maggaṅgāni", f"các chi phần của con đường {_vi}")
nom("vipākābyākato kiriyābyākato eko khandho", f"một {K} {VK}", True)
nom("vipākābyākato eko khandho", f"một {K} {VA}", True)
nom("vipākābyākatakiriyābyākatādhipati", f"yếu tố chủ đạo {VK}", True)
nom("purimā purimā vipākābyākatā kiriyābyākatā khandhā", f"các {K} {VK} trước, trước nữa")
nom("purimā purimā vipākābyākatā, kiriyābyākatā khandhā", f"các {K} {VK} trước, trước nữa")   # comma only
nom("purimā purimā kiriyābyākatā khandhā", f"các {K} {KA} trước, trước nữa")
dat("pacchimānaṃ pacchimānaṃ vipākābyākatānaṃ kiriyābyākatānaṃ khandhānaṃ", f"các {K} {VK} sau, sau nữa")
dat("pacchimānaṃ pacchimānaṃ kiriyābyākatānaṃ khandhānaṃ", f"các {K} {KA} sau, sau nữa")
nom("pacchājātā vipākābyākatā kiriyābyākatā khandhā", f"các {K} {VK} sinh ra sau")
dat("vipākābyākatānaṃ kiriyābyākatānaṃ khandhānaṃ", f"các {K} {VK}")
nom("cetanā", "chủ ý", True)
# aggregates, base, great elements
nom("tayo khandhā", f"ba {K}")
nom("dve khandhā", f"hai {K}")
nom("khandhā", f"các {K}")
nom("vatthu", VAT, True)
nom("tayo khandhā ca vatthu ca", f"ba {K} và {VAT}")
nom("dve khandhā ca vatthu ca", f"hai {K} và {VAT}")
nom("ekaṃ mahābhūtaṃ", f"một {MB}", True)
nom("tayo mahābhūtā", f"ba {MB}")
nom("dve mahābhūtā", f"hai {MB}")
nom("mahābhūtā", f"các {MB}")
for _m in ("bāhiraṃ", "āhārasamuṭṭhānaṃ", "utusamuṭṭhānaṃ", "asaññasattānaṃ"):
    nom(f"{_m} ekaṃ mahābhūtaṃ", f"một {MB} {S.MOD[_m]}", True)
nom("bāhiraṃ… āhārasamuṭṭhānaṃ… utusamuṭṭhānaṃ… asaññasattānaṃ ekaṃ mahābhūtaṃ",
    f"một {MB} " + "… ".join(S.MOD[_m] for _m in ("bāhiraṃ", "āhārasamuṭṭhānaṃ", "utusamuṭṭhānaṃ",
                                                    "asaññasattānaṃ")), True)
dat("tiṇṇannaṃ khandhānaṃ", f"ba {K}")
dat("ekassa khandhassa", f"một {K}")
dat("dvinnaṃ khandhānaṃ", f"hai {K}")
dat("khandhānaṃ", f"các {K}")
dat("vatthussa", VAT)
dat("vatthussa ca", VAT)
dat("tiṇṇannaṃ mahābhūtānaṃ", f"ba {MB}")
dat("ekassa mahābhūtassa", f"một {MB}")
dat("dvinnaṃ mahābhūtānaṃ", f"hai {MB}")
LEX["sampayuttakānaṃ khandhānaṃ"] = ("DYN",)          # «các khối gắn liền với nó / chúng» (sample TAMSAMP)
SAMP_K = "các {k} gắn liền với {p}"
for _k in ("cittasamuṭṭhānānaṃ rūpānaṃ", "cittasamuṭṭhānānañca rūpānaṃ"):
    dat(_k, S.CITTASAMUTTHANA)
for _k in ("kaṭattā ca rūpānaṃ", "kaṭattārūpānaṃ"):
    dat(_k, S.KATATTARUPA)
dat("upādārūpānaṃ", S.UPADARUPA)
dat("purejātassa imassa kāyassa", "thân này đã sinh ra trước")     # = sample OBJ
dat("imassa kāyassa", "thân này")
dat("vipākassa", "quả của nghiệp")
dat("vipākānaṃ khandhānaṃ", f"các {K} là quả của nghiệp")          # = sample OBJ
nom("kabaḷīkāro āhāro", "thức ăn trong vai trò dưỡng chất", True)  # pi-1
nom("rūpajīvitindriyaṃ", "năng lực sống thuộc vật chất", True)     # = sample
LEX["paṭisandhikkhaṇe"] = ("PRE", S.PATISANDHI + ",")
LEX["purejātaṃ"] = ("LABEL", LABELS["purejātaṃ"] + ":")
# senses
for _s, _ay, _ind, _w, _oay, _ow in SENSES:
    dat(f"{_s}viññāṇassa", VINNANA.format(s=_w))
    nom(_ay, S.AYATANA.format(s=_w), True)
    nom(_oay, S.AYATANA.format(s=_ow), True)
    nom(_ind, S.INDRIYA.format(s=_w), True)
# object-condition material
for _ar, _arv in ARUPA:
    nom(f"{_ar}kusalaṃ", f"hiện tượng thiện thuộc {_arv}", True)
    dat(f"{_ar}kusalassa", f"hiện tượng thiện thuộc {_arv}")
    nom(f"{_ar}kiriyaṃ", f"{KIRIYA_N} thuộc {_arv}", True)
    dat(f"{_ar}kiriyassa", f"{KIRIYA_N} thuộc {_arv}")
    dat(f"{_ar}vipākassa ca", f"hiện tượng là quả của nghiệp thuộc {_arv}")
    nom(f"{_ar}ṃ", _arv, True)
    dat(f"{_ar}ssa", _arv)
    nom(f"{_ar}ssa parikammaṃ", PARIKAMMA.format(x=_arv), True)
    nom(f"nirodhā vuṭṭhahantassa {_ar}kusalaṃ", f"hiện tượng thiện thuộc {_arv} {NIRODHA_VUTTHA}", True)
    nom(f"nirodhā vuṭṭhahantassa {_ar}kiriyaṃ", f"{KIRIYA_N} thuộc {_arv} {NIRODHA_VUTTHA}", True)
dat("kiriyassa ca", KIRIYA_N)
nom("kiriyaṃ", KIRIYA_N, True)
for _n, _nv in NANA:
    dat(f"{_n}ssa", _nv)
    nom(f"{_n}ṃ", _nv, True)
    nom(f"{_n}ssa parikammaṃ", PARIKAMMA.format(x=_nv), True)
dat("āvajjanāya", AVAJJANA)
nom("āvajjanā", AVAJJANA, True)
nom("nibbānaṃ", NIBBANA, True)
dat("phalassa", PHALA)
nom("gotrabhu", GOTRABHU, True)
dat("gotrabhussa", GOTRABHU)
nom("vodānaṃ", VODANA, True)
dat("vodānassa", VODANA)
nom("maggo", "con đường", True)
dat("maggassa", "con đường")
nom("anulomaṃ", ANULOMA, True)
nom("arahato anulomaṃ", f"{ANULOMA} của {ARAHA}", True)
nom("bhavaṅgaṃ", BHAVANGA, True)
dat("vuṭṭhānassa", VUTTHANA)
dat("phalasamāpattiyā", PHALASAMAPATTI)
dat("sekkhāya phalasamāpattiyā", f"{PHALASAMAPATTI} của người còn đang tu học")
nom("phalasamāpatti", PHALASAMAPATTI, True)
# strong-support material
for _o, _ov in ORD:
    dat(f"{_o}assa jhānassa", JHANA_N.format(o=_ov))
    nom(f"{_o}assa jhānassa parikammaṃ", PARIKAMMA.format(x=JHANA_N.format(o=_ov)), True)
    nom(f"{_o}aṃ jhānaṃ", JHANA_N.format(o=_ov), True)
    dat(f"{_o}assa maggassa", MAGGA_N.format(o=_ov))
    nom(f"{_o}assa maggassa parikammaṃ", PARIKAMMA.format(x=MAGGA_N.format(o=_ov)), True)
    nom(f"{_o}o maggo", MAGGA_N.format(o=_ov), True)
dat("dibbassa cakkhussa", DIBBACAKKHU)
nom("dibbassa cakkhussa parikammaṃ", PARIKAMMA.format(x=DIBBACAKKHU), True)
nom("dibbacakkhu", DIBBACAKKHU, True)
dat("dibbāya sotadhātuyā", DIBBASOTA)
nom("dibbāya sotadhātuyā parikammaṃ", PARIKAMMA.format(x=DIBBASOTA), True)
nom("dibbasotadhātu", DIBBASOTA, True)
for _p, _pv in PATISAMBHIDA:
    dat(f"{_p}ppaṭisambhidāya", f"hiểu biết thông suốt về {_pv}")
dat("ṭhānāṭhānakosallassa", THANATHANA)
LEX["sekkhānaṃ"] = ("GEN", f"của {SEKKHA}")
LEX["arahato"] = ("GEN", f"của {ARAHA}")
for _q, _qv in QUALITIES.items():
    dat(_q + ("āya" if _q in ("saddh", "paññ") else "assa"), _qv)
nom("saddhā", QUALITIES["saddh"], True)
nom("sīlaṃ", QUALITIES["sīl"], True)
nom("sutaṃ", QUALITIES["sut"], True)
nom("cāgo", QUALITIES["cāg"], True)
nom("paññā", QUALITIES["paññ"], True)
for _q, _qv in KILESA_W.items():
    dat(_q + ("iyā" if _q == "diṭṭh" else "āya" if _q == "patthan" else "assa"), _qv)
nom("rāgo", KILESA_W["rāg"], True)
nom("doso", KILESA_W["dos"], True)
nom("moho", KILESA_W["moh"], True)
nom("māno", KILESA_W["mān"], True)
nom("diṭṭhi", KILESA_W["diṭṭh"], True)
nom("patthanā", KILESA_W["patthan"], True)
for _n, _d, _v in CRIMES:
    nom(_n, _v, True)
    dat(_d, _v)
for _k, _v in ANANTARIYA:
    nom(_k + "ṃ", _v, True)
    dat(_k + "ssa", _v)
nom("niyatamicchādiṭṭhi", NIYATA_MD, True)
dat("niyatamicchādiṭṭhiyā", NIYATA_MD)
LEX["upanissaya"] = ("TRUNC",)            # «upanissaya…pe…» (the condition phrase cut short)
nom("kāyikaṃ sukhaṃ", SUKHA_K, True)
nom("kāyikaṃ dukkhaṃ", DUKKHA_K, True)
dat("kāyikassa sukhassa", SUKHA_K)
dat("kāyikassa dukkhassa", DUKKHA_K)
nom("utu", UTU, True)
nom("bhojanaṃ", BHOJANA, True)
nom("senāsanaṃ", SENASANA, True)

LEX_KEYS = sorted(LEX, key=len, reverse=True)
COND_TOK = re.compile(rf"(?P<k>{STEMS_RE})paccayena paccayo")
NOTE_TOK = re.compile(r"\((?:[^(){}]|\{[^}]*\})*\)")
VAR_TOK = re.compile(r"\{[^}]*\}")
SEP_TOK = re.compile(r"…pe…|…|; |, | ")


def scan(text):
    toks, i, n = [], 0, len(text)
    while i < n:
        rest = text[i:]
        m = SEP_TOK.match(rest)
        if m:
            toks.append(("SEP", m.group(0)))
            i += m.end()
            continue
        m = COND_TOK.match(rest)
        if m:
            toks.append(("COND", m["k"]))
            i += m.end()
            continue
        m = NOTE_TOK.match(rest)
        if m:
            toks.append(("NOTE", note_b(m.group(0))))
            i += m.end()
            continue
        m = VAR_TOK.match(rest)
        if m:
            toks.append(("NOTE", variant_b(m.group(0))))
            i += m.end()
            continue
        for k in LEX_KEYS:
            if rest.startswith(k) and (len(rest) == len(k) or rest[len(k)] in " ,;…"):
                toks.append(LEX[k])
                i += len(k)
                break
        else:
            raise ValueError(f"pañhā frame: unknown phrase at {rest[:70]!r}")
    return toks


def _dat_runs(cl):
    """index of each dative -> separator to put before it («, » / « và ») when it continues a run."""
    idx = [i for i, t in enumerate(cl) if t[0] in ("DAT", "DYN")]
    joiners, run = {}, []
    for i in idx + [None]:
        if run and (i is None or any(t[0] != "SEP" or t[1] not in (" ", ", ") for t in cl[run[-1] + 1:i])):
            for j, d in enumerate(run[1:], 1):
                joiners[d] = " và " if j == len(run) - 1 else ", "
            run = []
        if i is not None:
            run.append(i)
    return joiners


def gives(text):
    """A pañhā sentence (no final '.'): «S O… S O Xpaccayena paccayo» chains, '; ' / '…pe…' between clauses."""
    toks = scan(text)
    clauses, cur = [], []
    for t in toks:
        cur.append(t)
        if t[0] == "COND":
            clauses.append(cur)
            cur = []
    if cur:
        if any(t[0] in ("NOM", "DAT", "DYN") for t in cur):
            raise ValueError(f"pañhā frame without condition: {text!r}")
        clauses.append(cur)
    if not any(t[0] == "COND" for t in toks):
        raise ValueError(f"no condition phrase: {text!r}")
    out, last_sg, gen = [], False, None
    for cl in clauses:
        cond = next((t[1] for t in cl if t[0] == "COND"), None)
        verb = VERB_GIVES.format(x=COND[cond]) if cond else None
        first_dat = next((i for i, t in enumerate(cl) if t[0] in ("DAT", "DYN")), None)
        joiners = _dat_runs(cl)
        last_dat = max(joiners) if joiners else first_dat
        for i, t in enumerate(cl):
            typ = t[0]
            if typ == "SEP":
                nxt = cl[i + 1] if i + 1 < len(cl) else None
                if nxt is not None and (i + 1) in joiners and t[1] in (" ", ", "):
                    continue                     # replaced by the run joiner
                out.append("…" if t[1].startswith("…") else t[1])
            elif typ == "NOM":
                out.append(t[1])
                last_sg = t[2]
            elif typ in ("DAT", "DYN"):
                vi = t[1] if typ == "DAT" else SAMP_K.format(k=K, p="nó" if last_sg else "chúng")
                if i in joiners:
                    out.append(joiners[i])
                if i == first_dat:
                    out.append(verb + " ")
                out.append(CHO.format(o=vi))
                if gen and i == last_dat:
                    out.append(" " + gen)
                    gen = None
            elif typ == "COND":
                if first_dat is None:
                    out.append(verb)
            elif typ in ("PRE", "LABEL", "NOTE"):
                out.append(t[1])
            elif typ == "GEN":
                gen = t[1]
            elif typ == "TRUNC":
                pass                             # its content is the condition phrase placed before the dative
            else:
                raise ValueError(typ)
    s = "".join(out)
    s = re.sub(r" +(?=[.,;…])", "", s)
    s = re.sub(r" {2,}", " ", s).strip()
    return s


def gives_sentence(text):
    return cap(gives(low(text)))


# ====================================================================== prose clauses (object / strong-support …)
ACC = {
    "taṃ": "điều ấy", "pubbe suciṇṇāni": "những việc đã khéo làm trước đây", "jhānaṃ": "tầng thiền",
    "gotrabhuṃ": GOTRABHU, "vodānaṃ": VODANA, "maggaṃ": "con đường", "phalaṃ": PHALA, "nibbānaṃ": NIBBANA,
    "kusalaṃ": S.CAT_NOUN.format(a="thiện"), "akusalaṃ": S.CAT_NOUN.format(a="bất thiện"),
    "saṅkhāre": "các tạo tác",                                   # core saṅkhāra
    "rāgaṃ": KILESA_W["rāg"], "dosaṃ": KILESA_W["dos"], "mohaṃ": KILESA_W["moh"], "mānaṃ": KILESA_W["mān"],
    "diṭṭhiṃ": KILESA_W["diṭṭh"], "patthanaṃ": KILESA_W["patthan"],
    "vicikicchaṃ": "sự hoài nghi", "uddhaccaṃ": "sự xao động", "domanassaṃ": "nỗi buồn",   # pi-1
    "pahīne kilese": "các phiền não đã được dứt bỏ", "vikkhambhite kilese": "các phiền não đã bị đè nén",
    "pubbe samudāciṇṇe kilese": "các phiền não đã từng quen khởi lên trước đây",
    "saddhaṃ": QUALITIES["saddh"], "sīlaṃ": QUALITIES["sīl"], "sutaṃ": QUALITIES["sut"],
    "cāgaṃ": QUALITIES["cāg"], "paññaṃ": QUALITIES["paññ"],
    "kāyikaṃ sukhaṃ": SUKHA_K, "kāyikaṃ dukkhaṃ": DUKKHA_K, "utuṃ": UTU, "bhojanaṃ": BHOJANA,
    "senāsanaṃ": SENASANA,
    "vatthuṃ": VAT, "rūpe": "các hình sắc", "sadde": "các âm thanh", "gandhe": "các mùi", "rase": "các vị",
    "phoṭṭhabbe": "các vật xúc chạm",
    "vipākābyākate kiriyābyākate khandhe": f"các {K} {VK}",
}
for _s, _ay, _ind, _w, _oay, _ow in SENSES:
    ACC[{"cakkhu": "cakkhuṃ", "sota": "sotaṃ", "ghāna": "ghānaṃ", "jivhā": "jivhaṃ", "kāya": "kāyaṃ"}[_s]] = _w
NOMY = {"rāgo": KILESA_W["rāg"], "diṭṭhi": KILESA_W["diṭṭh"], "vicikicchā": "sự hoài nghi",
        "uddhaccaṃ": "sự xao động", "domanassaṃ": "nỗi buồn"}
DANA = "sau khi bố thí, thọ trì giới hạnh, thực hành ngày trai giới"   # dānaṃ datvā sīlaṃ samādiyitvā uposathakammaṃ katvā
VERBS = {
    "dānaṃ deti": "bố thí", "sīlaṃ samādiyati": "thọ trì giới hạnh",
    "uposathakammaṃ karoti": "thực hành ngày trai giới",
    "jhānaṃ uppādeti": "làm phát sinh tầng thiền", "vipassanaṃ uppādeti": "làm phát sinh sự thấu suốt",
    "maggaṃ uppādeti": "làm phát sinh con đường", "abhiññaṃ uppādeti": "làm phát sinh sự hiểu biết trực tiếp",
    "samāpattiṃ uppādeti": "làm phát sinh thành tựu thiền",
    "mānaṃ jappeti": "nuôi dưỡng sự kiêu mạn", "diṭṭhiṃ gaṇhāti": "chấp giữ quan điểm",
    "attānaṃ ātāpeti paritāpeti": "làm khổ, hành hạ chính mình",
    "pariyiṭṭhimūlakaṃ dukkhaṃ paccanubhoti": "trải qua khổ đau bắt nguồn từ sự tìm cầu",
    "anuppannaṃ samāpattiṃ uppādenti": "làm phát sinh thành tựu thiền chưa sinh khởi",
    "uppannaṃ samāpajjanti": "nhập vào thành tựu thiền đã sinh khởi",
    "anuppannaṃ kiriyasamāpattiṃ uppādeti": f"làm phát sinh {KIRIYASAMAPATTI} chưa sinh khởi",
    "uppannaṃ samāpajjati": "nhập vào thành tựu thiền đã sinh khởi",
    # pi-5 ^5-? (Arahā aññāṇapakato pāṇaṃ haneyya …), pi-2 ^2-? (mātaraṃ jīvitā voropeyya …)
    "pāṇaṃ hanati": "sát hại sinh mạng", "adinnaṃ ādiyati": "lấy của không được cho", "musā bhaṇati": "nói dối",
    "pisuṇaṃ bhaṇati": "nói lời chia rẽ", "pharusaṃ bhaṇati": "nói lời thô ác",
    "samphaṃ palapati": "nói lời phù phiếm", "sandhiṃ chindati": "đột nhập nhà", "nillopaṃ harati": "cướp bóc",
    "ekāgārikaṃ karoti": "cướp một ngôi nhà", "paripanthe tiṭṭhati": "mai phục bên đường",
    "paradāraṃ gacchati": "đi lại với vợ người khác", "gāmaghātaṃ karoti": "cướp phá làng",
    "nigamaghātaṃ karoti": "cướp phá thị trấn",
    "mātaraṃ jīvitā voropeti": "tước đoạt mạng sống của mẹ",
    "pitaraṃ jīvitā voropeti": "tước đoạt mạng sống của cha",
    "arahantaṃ jīvitā voropeti": "tước đoạt mạng sống của một bậc A-la-hán",
    "duṭṭhena cittena tathāgatassa lohitaṃ uppādeti": "với tâm độc ác làm cho máu của Như Lai chảy",
    "saṅghaṃ bhindati": "chia rẽ Tăng đoàn",
    "abhinandati": "vui thích",
}
ABS = {   # absolutives «… -tvā» = «sau khi …»
    "pāṇaṃ hantvā": "sát hại sinh mạng", "adinnaṃ ādiyitvā": "lấy của không được cho", "musā bhaṇitvā": "nói dối",
    "pisuṇaṃ bhaṇitvā": "nói lời chia rẽ", "pharusaṃ bhaṇitvā": "nói lời thô ác",
    "samphaṃ palapitvā": "nói lời phù phiếm", "sandhiṃ chinditvā": "đột nhập nhà",
    "nillopaṃ haritvā": "cướp bóc", "ekāgārikaṃ karitvā": "cướp một ngôi nhà",
    "paripanthe ṭhatvā": "mai phục bên đường", "paradāraṃ gantvā": "đi lại với vợ người khác",
    "gāmaghātaṃ karitvā": "cướp phá làng", "nigamaghātaṃ karitvā": "cướp phá thị trấn",
    "mātaraṃ jīvitā voropetvā": "tước đoạt mạng sống của mẹ",
    "pitaraṃ jīvitā voropetvā": "tước đoạt mạng sống của cha",
    "arahantaṃ jīvitā voropetvā": "tước đoạt mạng sống của một bậc A-la-hán",
    "duṭṭhena cittena tathāgatassa lohitaṃ uppādetvā": "làm cho máu của Như Lai chảy với tâm độc ác",
    "saṅghaṃ bhinditvā": "chia rẽ Tăng đoàn",
}
AFTER = "sau khi {a}"
PATIGHATA = "sau khi {a}, nhằm hóa giải điều ấy, {v}"     # … tassa paṭighātatthāya …
CLAUSE = {
    "dānaṃ datvā sīlaṃ samādiyitvā uposathakammaṃ katvā": DANA,
    "kusale niruddhe vipāko tadārammaṇatā uppajjati":
        "khi hiện tượng thiện đã chấm dứt, quả của nghiệp sinh khởi theo cách lấy cùng đối tượng ấy",
    "akusale niruddhe vipāko tadārammaṇatā uppajjati":
        "khi hiện tượng bất thiện đã chấm dứt, quả của nghiệp sinh khởi theo cách lấy cùng đối tượng ấy",
    "jhāne parihīne vippaṭisārissa domanassaṃ uppajjati":
        "khi tầng thiền đã suy thoái, nỗi buồn sinh khởi nơi người ân hận",      # pi-2 vippaṭisāro «sự ân hận»
    "dibbena cakkhunā rūpaṃ passati": "thấy hình sắc bằng thiên nhãn",        # pi-5
    "dibbena cakkhunā rūpaṃ passanti": "thấy hình sắc bằng thiên nhãn",
    "dibbāya sotadhātuyā saddaṃ suṇāti": "nghe âm thanh bằng yếu tố thiên nhĩ",   # pi-5
    "dibbāya sotadhātuyā saddaṃ suṇanti": "nghe âm thanh bằng yếu tố thiên nhĩ",
}
SUBJ_PREFIX = [("sekkhā vā puthujjanā vā", f"{SEKKHA} hoặc {PUTHU}"), ("sekkhā", SEKKHA), ("arahā", ARAHA),
               ("purejātaṃ", LABELS["purejātaṃ"] + ":")]
ADV_PREFIX = [("dānaṃ datvā sīlaṃ samādiyitvā uposathakammaṃ katvā", DANA),
              ("jhānā vuṭṭhahitvā", "sau khi xuất khỏi tầng thiền"),      # pi-5 vuṭṭhahitvā «sau khi xuất khỏi»
              ("maggā vuṭṭhahitvā", "sau khi xuất khỏi con đường")]
SEE_ANICCA = "nhìn thấy rõ {x} là vô thường, là khổ đau, là cái không phải tự ngã"   # pi-5 vipassati / aniccato …
CLAUSE_RE = [
    (r"(?P<x>.+) garuṃ katvā paccavekkh(?:ati|anti)", "lấy {x} làm điều trân trọng mà quán xét"),   # pi-5 garuṃ katvā
    (r"(?P<x>.+) garuṃ katvā assādeti abhinandati", "lấy {x} làm điều trân trọng mà thỏa thích, vui thích"),
    (r"(?P<x>.+) paccavekkh(?:ati|anti)", "quán xét {x}"),                     # pi-2 paccavekkhati «quán xét»
    (r"(?P<x>.+) assādeti abhinandati", "thỏa thích, vui thích với {x}"),     # pi-5 assādeti «thỏa thích»
    (r"(?P<x>.+) assādeti", "thỏa thích với {x}"),
    (r"(?P<x>.+) ārabbha (?P<y>\S+) uppajjati", "{y} sinh khởi khi lấy {x} làm đối tượng"),
    (r"taṃ garuṃ katvā (?P<y>\S+) uppajjati", "{y} sinh khởi khi lấy điều ấy làm điều trân trọng"),
    (r"(?P<y>\S+) uppajjati", "{y} sinh khởi"),
    (r"(?P<x>.+) aniccato dukkhato anattato vipp?ass(?:ati|anti)", SEE_ANICCA),
    (r"cetopariyañāṇena (?P<c>\S+)cittasamaṅgissa cittaṃ jān(?:āti|anti)",
     "bằng " + CETOPARIYA + ", biết tâm của {c}"),
    (r"(?P<x>.+) jān(?:āti|anti)", "biết {x}"),
    (r"(?P<x>.+) upaniss(?:ā|a)ya (?P<v>.+)", "nương tựa vào {x}, {v}"),      # new: upanissāya «nương tựa vào»
    (r"(?P<x>.+) upanissāya", "nương tựa vào {x}"),
    (r"(?P<a>.+?) tassa paṭighātatthāya (?P<v>.+)", None),
]
SAMANGI_C = {"kusala": "thiện", "akusala": "bất thiện", "vipākābyākatakiriyābyākata": VK}


def _acc1(p):
    m = re.fullmatch(r"(?P<w>.+?) (?P<v>\{[^}]*\})", p)
    if m:
        return ACC[m["w"]] + " " + variant_b(m["v"])
    return ACC[p]


def acc(x):
    parts = re.split(r"…(?:pe…)?\s*", x)
    return "… ".join(_acc1(p.strip()) for p in parts)


def _fill(pat, tmpl, m):
    g = m.groupdict()
    if tmpl is None:                       # paṭighāta frame
        return PATIGHATA.format(a=ABS[g["a"]], v=VERBS[g["v"]])
    kw = {}
    for k, v in g.items():
        if k == "x":
            kw[k] = acc(v)
        elif k == "y":
            kw[k] = NOMY[v]
        elif k == "v":
            kw[k] = VERBS[v]
        elif k == "c":
            kw[k] = SAMANGI.format(a=SAMANGI_C[v])
    return tmpl.format(**kw)


def clause(c):
    c = c.strip()
    if c in CLAUSE:
        return CLAUSE[c]
    if c in VERBS:
        return VERBS[c]
    if c in ABS:
        return AFTER.format(a=ABS[c])
    m = re.fullmatch(r"(?P<c>.+?)\s*(?P<n>\((?:[^(){}]|\{[^}]*\})*\))", c)
    if m:
        return clause(m["c"]) + " " + note_b(m["n"])
    if c.endswith("…"):
        return clause(c[:-1]) + "…"
    for p, v in SUBJ_PREFIX:
        if c.startswith(p + " "):
            r = clause(c[len(p) + 1:])
            return v + (", " if r.startswith("sau khi") else " ") + r
    for p, v in ADV_PREFIX:
        for sep in (", ", " "):
            if c.startswith(p + sep):
                return v + ", " + clause(c[len(p) + len(sep):])
    for pat, tmpl in CLAUSE_RE:
        m = re.fullmatch(pat, c)
        if m:
            try:
                return _fill(pat, tmpl, m)
            except (KeyError, ValueError):
                pass
    try:
        return gives(c)
    except ValueError:
        pass
    for m in re.finditer(r"…(?:pe…)? ", c):          # two clauses cut by an ellipsis
        left, right = c[:m.start()], c[m.end():]
        try:
            return clause(left) + "… " + clause(right)
        except (KeyError, ValueError):
            continue
    raise ValueError(f"unknown clause: {c!r}")


def prose(text):
    pieces = re.split(r"(, |; )", text)
    out, i = [], 0
    while i < len(pieces):
        p = pieces[i]
        if p in (", ", "; "):
            out.append(p)
            i += 1
            continue
        try:
            out.append(clause(p))
            i += 1
            continue
        except ValueError as e:
            err = e
        for j in range(i + 2, len(pieces), 2):         # a pañhā frame with commas inside
            try:
                out.append(gives("".join(pieces[i:j + 1])))
                i = j + 1
                break
            except ValueError:
                continue
        else:
            raise err
    return "".join(out)


def labels(text):
    parts = text.split(", ")
    out = []
    for p in parts:
        m = re.fullmatch(r"(?P<w>\S+)(?: (?P<v>\{[^}]*\}))?", p)
        if not m or m["w"] not in LABELS:
            return None
        out.append(LABELS[m["w"]] + (" " + variant_b(m["v"]) if m["v"] else ""))
    return ", ".join(out)


def part(text):
    t = low(text)
    lab = labels(t)
    if lab is not None:
        return lab
    try:
        return gives(t)
    except ValueError:
        return prose(t)


EXACT_B = {
    "Pañhāvārassa vibhaṅgo.": f"Phần phân tích của {low(S.SECTION['Pañhāvāro'])}.",
    "Pañhāvārassa anulomagaṇanā.": f"Cách đếm theo chiều thuận của {low(S.SECTION['Pañhāvāro'])}.",
    "Pañhāvārassa paccanīyuddhāro.": f"Phần trích xuất cho chiều nghịch của {low(S.SECTION['Pañhāvāro'])}.",
    "Pañhāvārassa paccanīyagaṇanā.": f"Cách đếm theo chiều nghịch của {low(S.SECTION['Pañhāvāro'])}.",
    "Pañhāvārassa anulomapaccanīyaṃ.": f"Chiều thuận rồi nghịch của {low(S.SECTION['Pañhāvāro'])}.",
    "Pañhāvārassa paccanīyānulomaṃ.": f"Chiều nghịch rồi thuận của {low(S.SECTION['Pañhāvāro'])}.",
    "Kusalattikaṃ niṭṭhitaṃ.": f"{S.TIKA_NAME.format(x=S.TIKA_X['Kusala'])} {S.NITTHITA}.",   # 2-09 frame
    "Nonatthiyā ca, novigate ca (nahetupaccayasadisaṃ).":
        cap(S.count_loc("natthi", "ekaṃ", True).rsplit(" có ", 1)[0]) + " và "
        + S.count_loc("vigata", "ekaṃ", True).rsplit(" có ", 1)[0] + " (giống như " + cn("hetu", True) + ").",
}
SLIPS = {   # plain slips of the source, rendered as meant (reported in notes-1-01B.md)
    "adhipati paccayena": "adhipatipaccayena", "vippassati": "vipassati", "vippassanti": "vipassanti",
    "na jhāne": "najhāne", "no avigate": "noavigate", "na-ārammaṇe": "naārammaṇe", "sattaṃ,": "satta,",
    "assādeti, abhinandati": "assādeti abhinandati",   # ^7-2-435: the Vietnamese «thỏa thích, vui thích» keeps the comma
}


def norm(line):
    line = re.sub(r"\s+…", "…", line)          # «paññā … saddhāya» / «jivhāviññāṇassa …»
    for a, b in SLIPS.items():
        line = line.replace(a, b)
    return line


def split_sents(text):
    """split after '.' / ')' + space before a capital or '(' , never inside (…) / {…}"""
    out, depth, start = [], 0, 0
    for i, ch in enumerate(text):
        if ch in "({":
            depth += 1
        elif ch in ")}":
            depth -= 1
        elif (ch == " " and depth == 0 and i and text[i - 1] in ".)" and i + 1 < len(text)
              and (text[i + 1].isupper() or text[i + 1] == "(")):
            out.append(text[start:i])
            start = i + 1
    out.append(text[start:])
    return out


COUNT_SLIPS = [(re.compile(r"(?<![^\s,])(na|no)[ -](?=\S)"), r"\1"),     # «na pacchājāte», «na-ārammaṇe»
               (re.compile(r"ṃ-?indriy"), "indriy")]                       # «naṃindriye», «vipākaṃ-indriya»


def vib_sentence(s):
    s = s.strip()
    if s in EXACT_B:
        return EXACT_B[s]
    if NOTE_TOK.fullmatch(s):
        return note_b(s)
    body, end = (s[:-1], ".") if s.endswith(".") else (s, "")
    if body.endswith("…"):
        raise ValueError(f"sentence ending in an ellipsis: {s!r}")
    m = re.fullmatch(r"(?P<s>.+? dhamm[oā]) (?P<o>\S+(?: ca \S+ ca)? dhammassa) (?P<l>[^–]+)", body)
    if m and labels(low(m["l"])) is not None and "paccay" not in m["l"]:
        return cap(UDDHARA.format(s=gives_np(m["s"]), o=gives_np(m["o"]), l=labels(low(m["l"])))) + end
    if " – " in body:
        left, right = body.split(" – ", 1)
        return cap(part(left)) + " – " + part(right) + end
    return cap(part(body)) + end


def gives_np(text):
    t = LEX[low(text)]
    return t[1]


def vib_line(text):
    return " ".join(vib_sentence(x) for x in split_sents(norm(text).strip()))


# ====================================================================== counts (Saṅkhyāvāra of the Pañhāvāra)
NUM = dict(S.NUMW)
NUM.update({"pannarasa": "mười lăm", "satta": "bảy"})
GHAT_LIST = "các điều kiện {l}"           # Hetu-sahajāta-…-avigatanti -> «các điều kiện gốc rễ, cùng sinh, … và …»
GHAT_COUNT = "trường hợp {g} có {n}"      # … -nti satta.  (= sample COUNT_LOC with a list of conditions)
GHAT_ABL = "do {g}"                       # … -nti naārammaṇe satta … (= sample «do điều kiện X»)
SEG_FORMS = {k: [k] for k in COND}
SEG_FORMS.update({"hetādhipati": ["hetu", "adhipati"], "ārammaṇādhipati": ["ārammaṇa", "adhipati"],
                  "ārammaṇūpanissaya": ["ārammaṇa", "upanissaya"], "āhārādhipati": ["āhāra", "adhipati"],
                  "indriyādhipati": ["indriya", "adhipati"], "maggādhipati": ["magga", "adhipati"],
                  "vippayuttādhipati": ["vippayutta", "adhipati"], "avigatādhipati": ["avigata", "adhipati"],
                  "vippayuttaṃ": ["vippayutta"]})
SEG_KEYS = sorted(SEG_FORMS, key=len, reverse=True)


def seg(s):
    s = low(re.sub(r"[\s-]", "", s))
    out, i = [], 0
    while i < len(s):
        for f in SEG_KEYS:
            if s.startswith(f, i):
                out += SEG_FORMS[f]
                i += len(f)
                break
        else:
            raise ValueError(f"cannot segment conditions: {s[i:]!r} in {s!r}")
    return out


def ghat_vi(g):
    if g.endswith("īti"):
        stem = g[:-3] + "i"
    elif g.endswith("nti"):
        stem = g[:-3]
    else:
        raise ValueError(g)
    return GHAT_LIST.format(l=join_and(COND[k] for k in seg(stem)))


def loc_key(w):
    w = low(w)
    if w in S.COND_LOC:
        return S.COND_LOC[w], False
    for n in ("na", "no"):
        if w.startswith(n) and w[len(n):] in S.COND_LOC:
            return S.COND_LOC[w[len(n):]], True
    return None


CTOK = re.compile(r"\((?:[^(){}]|\{[^}]*\})*\)|…pe…|…|,|\.|\s+|[^\s,.…(){}]+")


def count_items(text):
    """chain of ablatives + 'loc num' items, separators kept; returns (vietnamese, kinds-seen)"""
    toks = CTOK.findall(text)
    out, prev, i = [], None, 0          # prev: kind of the previous content item
    while i < len(toks):
        t = toks[i]
        if t.isspace():
            nxt = next((x for x in toks[i + 1:] if not x.isspace()), None)
            if prev == "ABL" and nxt is not None and nxt not in (",", ".", "…", "…pe…") and not nxt.startswith("("):
                out.append(", ")
            else:
                out.append(" ")
        elif t == ",":
            out.append(",")
        elif t in ("…pe…", "…"):
            out.append("…")
            prev = "ELL"
        elif t == ".":
            if out and out[-1] == "…":
                pass                            # «…pe….» -> «…»
            else:
                out.append(".")
        elif t.startswith("("):
            out.append(note_b(t))
            prev = "NOTE"
        elif S.ABL_RE.fullmatch(low(t)):
            out.append(S.parse_abl(t))
            prev = "ABL"
        elif loc_key(t):
            k, neg = loc_key(t)
            j = i + 1
            while j < len(toks) and toks[j].isspace():
                j += 1
            if j >= len(toks) or toks[j] not in NUM:
                raise ValueError(f"count without number: {text!r}")
            out.append(S.count_loc(k, toks[j], neg) if toks[j] in S.NUMW else
                       S.COUNT_LOC.format(c=cn(k, neg).replace("phần ", "", 1) if neg else cn(k), n=NUM[toks[j]]))
            prev = "CNT"
            i = j
        else:
            raise ValueError(f"count line: unknown token {t!r} in {text!r}")
        i += 1
    return "".join(out)


GHAT_RE = re.compile(r"(?P<g>[^\s,.()][^,.()]*?(?:nti|īti))(?=[ .]|$)")


def count_sentence(s):
    s = s.strip()
    if s in EXACT_B:
        return EXACT_B[s]
    m = GHAT_RE.match(s)
    if m and "-" in m["g"]:
        g = ghat_vi(m["g"])
        rest = s[m.end():]
        m2 = re.match(r" (?P<n>\S+?)(?P<end>\.?)$", rest)
        if m2 and m2["n"] in NUM:
            return cap(GHAT_COUNT.format(g=g, n=NUM[m2["n"]])) + m2["end"]
        return cap(GHAT_ABL.format(g=g)) + "," + count_items(rest)
    m = re.fullmatch(r"(?P<h>\S+mūlakaṃ)\.", s)
    if m:
        return S.translate_heading_text(m["h"]) + "."
    return cap(count_items(s))


def count_line(text):
    text = norm(text)
    for rx, rep in COUNT_SLIPS:
        text = rx.sub(rep, text)
    return " ".join(count_sentence(x) for x in split_sents(text.strip()))


# ====================================================================== headings of part B
SABHAGA = "Phần tương hợp với {c}"         # Xsabhāgaṃ
GHAT_H = "Các kết hợp"                     # Xghaṭanā
GHAT_WITH = GHAT_H + " với {c}"            # Ārammaṇaghaṭanā / Sahajātaghaṭanā
GHAT_COMMON = GHAT_H + " chung"            # Sāmaññaghaṭanā; Hetusāmaññaghaṭanā = «… chung với điều kiện gốc rễ»
GHAT_MIXED = GHAT_H + " hỗn hợp với {c}"   # Adhipatimissakaghaṭanā
GHAT_MISC = GHAT_H + " hỗn tạp"            # Pakiṇṇakaghaṭanā; Kammapakiṇṇaka- = «… hỗn tạp với điều kiện nghiệp»
GHAT_HAVING = GHAT_H + " có {c}"           # Saindriyamaggaghaṭanā = «… có điều kiện năng lực và điều kiện con đường»
ADHIPATI_KIND = {"sahajātachandādhipati": f"{S.SUBJ['chandādhipati']} cùng sinh",
                 "cittādhipati": S.SUBJ["Cittādhipati"], "vīriyādhipati": S.SUBJ["Vīriyādhipati"],
                 "vīmaṃsādhipati": S.SUBJ["Vīmaṃsādhipati"]}
PACCANIYUDDHARA = "Phần trích xuất cho chiều nghịch"   # Paccanīyuddhāro


def _cond_of(x):
    k = low(x)
    return k if k in COND else None


def ghat_heading(x):
    """x = the part before 'ghaṭanā'"""
    xl = low(x).replace("-", "")
    if _cond_of(xl):
        return GHAT_WITH.format(c=cn(xl))
    if xl == "sāmañña":
        return GHAT_COMMON
    if xl.endswith("sāmañña"):
        return GHAT_COMMON + " với " + cn(_cond_of(xl[:-7]))
    if xl.endswith("missaka"):
        return GHAT_MIXED.format(c=cn(_cond_of(xl[:-7])))
    if xl == "pakiṇṇaka":
        return GHAT_MISC
    if xl.endswith("pakiṇṇaka"):
        return GHAT_MISC + " với " + cn(_cond_of(xl[:-9]))
    if xl in ADHIPATI_KIND:
        return GHAT_WITH.format(c=ADHIPATI_KIND[xl])
    for pre, add in (("sā", ("a", "ā")), ("sa", ("",))):
        if xl.startswith(pre):
            for a in add:
                try:
                    ks = seg(a + xl[len(pre):])
                    return GHAT_HAVING.format(c=join_and(cn(k) for k in ks))
                except ValueError:
                    continue
    raise ValueError(f"unknown ghaṭanā heading {x!r}")


def heading_inner(t):
    m = re.fullmatch(r"(?P<t>.+) (?P<n>\(\d+\))", t)
    if m and not m["t"].endswith(")"):
        try:
            return heading_inner(m["t"]) + " " + m["n"]
        except ValueError:
            pass
    m = re.fullmatch(r"(?P<n>\(\d+\.?\)) (?P<t>.+)", t)
    if m:
        return m["n"] + " " + heading_inner(m["t"])
    if t == "Paccanīyuddhāro":
        return PACCANIYUDDHARA
    m = re.fullmatch(r"(?P<x>\S+)sabhāgaṃ", t)
    if m and _cond_of(m["x"]):
        return SABHAGA.format(c=cn(_cond_of(m["x"])))
    m = re.fullmatch(r"(?P<x>\S+)ghaṭanā", t)
    if m:
        return ghat_heading(m["x"])
    return S.translate_heading_text(t, italic=True)


def heading_b(text):
    if text.startswith("*") and text.endswith("*"):
        return "*" + heading_inner(text[1:-1]) + "*"
    return S.translate_heading_text(text)


# ====================================================================== line driver
def mode_of(lineno):
    """1-based line number in the part-B slice -> translator"""
    if lineno <= 267:
        return "vib"
    if 689 <= lineno <= 710:
        return "uddhara"
    return "count"


def translate_line(line, lineno):
    m = S.LINE_RE.match(line)
    h, t, sid = m["h"] or "", m["t"], m["id"] or ""
    if h:
        return h + heading_b(t) + sid
    mode = mode_of(lineno)
    if mode in ("vib", "uddhara"):
        return vib_line(t) + sid
    return count_line(t) + sid


def build(collect=False):
    lines = unicodedata.normalize("NFC", SRC.read_text(encoding="utf-8")).splitlines()
    out, errs = [], []
    for n, l in enumerate(lines, 1):
        if not l.strip():
            out.append("")
            continue
        try:
            out.append(translate_line(l, n))
        except (ValueError, KeyError) as e:
            if not collect:
                raise
            errs.append(f"line {n}: {e}")
            out.append("ERROR")
    text = "\n".join(out).rstrip("\n") + "\n"
    return unicodedata.normalize("NFC", text), lines, errs


# ====================================================================== cross-book asserts (family B strings)
CROSS_BOOK_B = [
    ("quán xét", 2), ("ngày trai giới", 2), ("thọ trì", 2), ("bố thí", 5), ("giới hạnh", 1),
    ("sự thấu suốt", 1), ("sự hiểu biết trực tiếp", 2), ("thành tựu thiền", 2), ("sự xuất khỏi", 2),
    ("sự trong sạch", 2), ("người chuyển đổi dòng dõi", 4), ("người phàm phu", 1), ("người còn đang tu học", 1),
    ("là vô thường", 5), ("là khổ đau", 5), ("là cái không phải tự ngã", 5), ("nhìn thấy rõ", 5),
    ("hiểu biết bao quát tâm", 5), ("sự nhớ lại các đời sống trước", 4), ("đi theo nghiệp của mình", 2),
    ("thần thông", 2), ("thuộc tương lai", 2), ("thấy hình sắc bằng thiên nhãn", 5),
    ("nghe âm thanh bằng yếu tố thiên nhĩ", 5), ("thỏa thích", 5), ("tham đắm", 1), ("sự hoài nghi", 1),
    ("xao động", 1), ("nỗi buồn", 1), ("sự ân hận", 2), ("phiền não", 2), ("đã được dứt bỏ", 2), ("sân hận", 1),
    ("si mê", 1), ("sự kiêu mạn", 2), ("sự mong ước", 5), ("niềm tin", 1), ("sự học hỏi", 2), ("sự xả bỏ", 2),
    ("trí tuệ", 2), ("nuôi dưỡng sự kiêu mạn", 2), ("sát hại sinh mạng", 5), ("lấy của không được cho", 5),
    ("nói dối", 5), ("nói lời chia rẽ", 5), ("nói lời thô ác", 5), ("nói lời phù phiếm", 5),
    ("đột nhập nhà", 5), ("cướp bóc", 5), ("cướp một ngôi nhà", 5), ("mai phục bên đường", 5),
    ("đi lại với vợ người khác", 5), ("cướp phá làng", 5), ("cướp phá thị trấn", 5),
    ("tước đoạt mạng sống của mẹ", 2), ("tước đoạt mạng sống của cha", 2),
    ("tước đoạt mạng sống của một bậc A-la-hán", 2), ("với tâm độc ác làm cho máu của Như Lai chảy", 2),
    ("chia rẽ Tăng đoàn", 2), ("kẻ giết mẹ", 5), ("kẻ giết cha", 5), ("kẻ làm chảy máu", 5),
    ("hành vi sai trái trong các dục lạc", 4), ("việc nói lời phù phiếm", 2),
    ("sự thèm muốn", 2), ("ác ý", 2), ("quan điểm sai lầm", 2), ("cố định", 2),
    ("hiểu biết thông suốt về ý nghĩa", 2), ("điều có thể xảy ra và điều không thể xảy ra", 5),
    ("lĩnh vực không gian vô tận", 2), ("lĩnh vực thức vô tận", 2), ("lĩnh vực không có gì cả", 2),
    ("lĩnh vực không phải tri giác cũng không phải không tri giác", 2), ("tầng thiền thứ nhất", 1),
    ("sự dễ chịu", 1), ("sự khó chịu", 1), ("nơi thân", 1), ("thành quả", 5), ("sau khi xuất khỏi", 5),
    ("người đang xuất khỏi sự chấm dứt", 5), ("các tạo tác", 5), ("người có được", 2), ("thức qua mắt", 1),
    ("sự hướng đến", 5), ("bậc A-la-hán", 2), ("Như Lai", 2), ("Niết-bàn", 1), ("thiên nhãn", 2),
    ("yếu tố thiên nhĩ", 5), ("hiểu biết thông suốt về các hiện tượng", 2),
    ("hiểu biết thông suốt về cách diễn đạt", 2), ("hiểu biết thông suốt về tài ứng đáp", 2),
    ("tâm độc ác", 2), ("Tăng đoàn", 2), ("nhập", 5),
]


def check_cross_book_b():
    texts = {b: "\n".join(p.read_text(encoding="utf-8") for p in sorted(d.glob("*.md")))
             for b, d in S.RAILS_DIR.items()}
    missing = [(s, b) for s, b in CROSS_BOOK_B if s not in texts[b]]
    for s, b in missing:
        print(f"CROSS-BOOK MISSING in pi-{b}: {s}")
    assert not missing, f"{len(missing)} cross-book strings not found"
    print(f"family-B cross-book asserts: {len(CROSS_BOOK_B)} strings found in pi-1..6 rails")


def main():
    collect = "--collect" in sys.argv
    S.check_cross_book()
    check_cross_book_b()
    a = load_family_a()
    print("family A builder:", "present (frames imported where shared)" if a else "not present yet (sample constants)")
    text, lines, errs = build(collect)
    if errs:
        for e in errs[:60]:
            print("UNKNOWN", e)
        print(len(errs), "unknown lines")
        sys.exit(1)
    probs = S.check_lines(lines, text, OUT.name)
    for p in probs[:80]:
        print("PROBLEM", p)
    print("line checks:", "OK" if not probs else f"{len(probs)} problems")
    OUT.parent.mkdir(parents=True, exist_ok=True)
    with open(OUT, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    segs = len(re.findall(r"\^[0-9A-Za-z-]+\s*$", text, flags=re.M))
    print(f"wrote {OUT.name}: {len(text.splitlines())} lines, {segs} segments")
    sys.exit(1 if probs else 0)


if __name__ == "__main__":
    main()
