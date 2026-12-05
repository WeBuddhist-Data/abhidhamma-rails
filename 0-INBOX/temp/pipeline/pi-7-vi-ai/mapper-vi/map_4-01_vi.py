"""pi-7 (Paṭṭhāna) Pāli->Vietnamese keyword map, chapter 4-01-kilesagocchaka (the kilesa gocchaka and the Piṭṭhiduka).

usage: python -I -X utf8 -B map_4-01_vi.py                   (writes 4-01-kilesagocchaka.mapped.md, verifies)
       python -I -X utf8 -B map_4-01_vi.py dump [LO HI] [miss] (distinct keyword=value; writes nothing)
       python -I -X utf8 -B map_4-01_vi.py show BID … | range LO HI [pi] [miss]   (segments; writes nothing)
       python -I -X utf8 -B map_4-01_vi.py ctx "kw1|kw2" [N] [W]  (Pāli / Vietnamese line pairs; writes nothing)
       python -I -X utf8 -B map_4-01_vi.py newpairs [LO HI]   (pairs not in any earlier pi-7 mapped file; writes nothing)

Importing this module builds nothing. Resolver: OVERRIDES[bid][kw] -> value401(kw, kws, text, pali)
= your table → context401 → gocchaka rules with the 4-01 tables → T401 → map_3-10_vi.value310 (→ 3-09 … 1-01).
"""
import importlib.util
import pathlib
import re
import sys

sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import map_common_vi as M  # noqa: E402,F401
from map_common_vi import build_part, verify  # noqa: E402


def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, HERE / fn)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


M310 = _load("map_310", "map_3-10_vi.py")
M309 = M310.M309
M303 = M310.M303
M301 = M310.M301
M101 = M310.M101
pick, lc, present = M.pick, M.lc, M.present

PART = "4-01-kilesagocchaka"

# ============================================================================ the kilesa gocchaka (pi-1 ^1-M2-75 … 82;
# zeroshot notes-4-01), every case form. The defilement noun drops «là» (as 3-03 āsava), no- forms «không phải là …»,
# the object pair drops «là» (saṃkilesika «đối tượng của phiền não»); saṃkiliṭṭha «bị phiền não làm vẩn đục» (pi-1).
KIL = "phiền não"
SKS = "là đối tượng của phiền não"
SKT = "bị phiền não làm vẩn đục"
PAIR401, STEMS401, DUKA401, GOCCHAKA401, MULAKA401 = M303.gocchaka_tables(
    "kiles", KIL, "saṃkilesik", SKS, "asaṃkilesik", "không phải là " + SKS[3:])
# the saṃkiliṭṭha pair and its fused members (the two pairs the āsava pattern lacks)
_K = {"saṃkiliṭṭh": SKT, "asaṃkiliṭṭh": "không " + SKT,
      "kilesasaṃkiliṭṭh": "vừa là " + KIL + " vừa " + SKT}
STEMS401.update(_K)
for _s, _v in _K.items():
    PAIR401.update(M301.a_forms(_s, _v))
DUKA401.update({"saṃkiliṭṭha": "bộ đôi về những gì " + SKT,
                "kilesasaṃkiliṭṭha": "bộ đôi về những gì vừa là " + KIL + " vừa " + SKT})
MULAKA401.update({"saṃkiliṭṭha": SKT, "asaṃkiliṭṭha": "không " + SKT})
SADISA401 = {"kilesagocchaka": "nhóm về " + KIL, "kilesa": "bộ đôi về " + KIL, "kilesaduka": "bộ đôi về " + KIL}

# the ten defilements by name (pi-1 ^1-1235; zeroshot notes-4-01): lobha / dosa / moha / diṭṭhi stay with the chain
# (3-01 roots, moha by first occurrence); the others «sự …» as written, every case form
DEF401 = {}
for _s, _v in (("thin", "sự uể oải"), ("thīn", "sự uể oải"), ("uddhacc", "sự xao động"),
               ("ahirik", "sự không biết hổ thẹn"), ("anottapp", "sự không biết ghê sợ tội lỗi"),
               ("mān", "sự kiêu mạn")):
    DEF401.update(M301.a_forms(_s, _v, compounds=False))
for _e in ("ā", "aṃ", "āya", "añca", "ā ca", "āyañca"):
    DEF401["vicikicch" + _e] = "sự hoài nghi"

# ============================================================================ the Piṭṭhiduka (pi-1 ^1-M2-83 … 100;
# zeroshot notes-4-01 = 4-20 / 5-04), every case form; the headings as the text writes them («bộ đôi về những gì …»)
PITTHI401 = {
    "savitakk": "có sự hướng tâm", "avitakk": "không có sự hướng tâm",
    "savicār": "có sự duy trì tâm", "avicār": "không có sự duy trì tâm",
    "sappītik": "có sự hân hoan", "appītik": "không có sự hân hoan",
    "pītisahagat": "có sự hân hoan đi kèm", "napītisahagat": "không có sự hân hoan đi kèm",
    "sukhasahagat": "có hạnh phúc đi kèm", "nasukhasahagat": "không có hạnh phúc đi kèm",
    "upekkhāsahagat": "có sự bình thản đi kèm", "naupekkhāsahagat": "không có sự bình thản đi kèm",
    "kāmāvacar": "thuộc cõi dục lạc", "nakāmāvacar": "không thuộc cõi dục lạc",
    "rūpāvacar": "thuộc cõi hình sắc", "narūpāvacar": "không thuộc cõi hình sắc",
    "arūpāvacar": "thuộc cõi không hình sắc", "naarūpāvacar": "không thuộc cõi không hình sắc",
    "pariyāpann": "nằm trong các cõi tồn tại", "apariyāpann": "không nằm trong các cõi tồn tại",
    "niyyānik": "dẫn đến giải thoát", "aniyyānik": "không dẫn đến giải thoát",
    "niyat": "cố định", "aniyat": "không cố định",
    "sauttar": "còn có điều cao hơn", "anuttar": "không còn có điều cao hơn",
    "saraṇ": "có xung đột", "araṇ": "không có xung đột",
}
for _s, _v in PITTHI401.items():
    PAIR401.update(M301.a_forms(_s, _v))
STEMS401.update(PITTHI401)
_BDV = "bộ đôi về những gì "
DUKA401.update({
    "piṭṭhi": "bộ đôi cuối",
    "dassanenapahātabba": _BDV + "cần dứt bỏ bằng sự thấy chân lý",
    "bhāvanāyapahātabba": _BDV + "cần dứt bỏ bằng sự tu tập",
    "dassana": _BDV + "cần dứt bỏ bằng sự thấy chân lý",
    "dassanenapahātabbahetuka": _BDV + "có gốc rễ cần dứt bỏ bằng sự thấy chân lý",
    "bhāvanāyapahātabbahetuka": _BDV + "có gốc rễ cần dứt bỏ bằng sự tu tập",
    "pahātabbahetuka": _BDV + "có gốc rễ cần dứt bỏ",          # «dassanena pahātabbahetukaduka-»: dassanena its own
})
for _s, _v in PITTHI401.items():
    if not _s.startswith(("na", "a")) or _s in ("arūpāvacar",):
        DUKA401[_s + "a"] = _BDV + _v
SADISA401.update({k + "duka": v for k, v in DUKA401.items()})
SADISA401.update({k: v for k, v in DUKA401.items() if k in ("dassanenapahātabbahetuka", "pahātabbahetuka")})

T401 = dict(DEF401)
for _e in ("i", "ī", "iṃ", "iyā", "iñca", "i ca", "ī ca", "iyā ca"):
    T401["pīt" + _e] = "sự hân hoan"           # the factor naming the sappītika pair (zeroshot notes-4-01)
T401.update({
    "nadassanena": "không … sự thấy chân lý",   # as 2-03 nevadassanena («không cần dứt bỏ bằng sự thấy chân lý»)
    "vicikicchāsahagatamohaṭṭhāne": "chỗ của sự si mê có sự hoài nghi đi kèm",   # «nên được đặt vào chỗ của …»
    "pahātabbabhājanakāraṇe": "do phần phân chia về hiện tượng … cần dứt bỏ",   # «do phần phân chia về hiện tượng
                                                  # không cần dứt bỏ bằng sự tu tập» (nabhāvanāya its own keyword)
    "uddharitabbo": "nên được trích xuất",
    "niyāmetabbā": "nên được xác định", "niyāmetabbaṃ": "nên được xác định",
    "vibhajitabbo": "nên được phân tích",
    "paṭisandhiyāpi": "sự kết nối tái sinh",     # «(cả ở sự kết nối tái sinh cũng có hai)» (-pi «cả … cũng» frame)
    "parikammañca": "công việc chuẩn bị",
    "likhitaṃ": "đã được ghi",                   # «điều đã được ghi ở phía dưới» (lekhaṃ «điều» no keyword)
    "nānākkhaṇikāpi": "khác thời điểm",          # «cả cùng sinh lẫn khác thời điểm»
    "dutiyavāre": "lần thứ hai",                 # «(tất cả các thuật ngữ đã được ghi ở lần thứ hai …)»
    "dutiyavārasadisaṃ": "giống như lần thứ hai",
    "dutiyagamanasadisā": "giống như hướng đi thứ hai",
    "anulomapaccayavāraṃ": "chiều thuận của mục về sự làm điều kiện",
    "anulomapaṭiccavāro": "chiều thuận của mục về sự tùy thuộc",
    "kusalākusalañca": "thiện và bất thiện",     # «hiện tượng thiện và bất thiện có hạnh phúc đi kèm» (as kusalākusalaṃ)
    "pacchimāya": "sau",                         # «sự hân hoan sau, sau nữa» (as pacchimānaṃ)
    "pākatikā": "theo cách thông thường",        # «hai trường hợp còn lại theo cách thông thường» (notes-4-01 pākatika)
    "atthapaṭisambhidāya": "hiểu biết thông suốt về ý nghĩa",   # as PANHA101 atthappaṭisambhidāya
    "sabbatthameva": "ở mọi chỗ",                # «ở mọi chỗ đều có chín câu hỏi» (eva «đều» frame)
    "vatthupi": "chỗ dựa",                       # «cả … lẫn chỗ dựa» / «cả chỗ dựa cũng» (-pi frame)
    "pañcapi": "cả năm",                         # as 2-17 sattapi «cả bảy»
    "āmasanā": "sự đề cập",                      # «sự đề cập chỉ ở các thuật ngữ khác nhau» (as āmasanaṃ)
    "arūpamissake": "phần pha lẫn với phi vật chất",
    "nti": M.NDE,                                # the quote particle of «"vipāka"nti» (the text has “ ”)
})

OVERRIDES = {
    # «(Cha kammāni …)» «(Sáu trường hợp điều kiện nghiệp: …)»: the condition counted in the note
    "7-35-175": {"kammāni": "điều kiện nghiệp"},
    # «(Yathā sappītike nahetupaccayasadisaṃ …)» «(Như ở bộ đôi về những gì có sự hân hoan …)»: the pair named in
    # the locative, as the text has it (3-02 member_ref rule: the reference phrase the segment writes)
    "7-35-169": {"sappītike": "bộ đôi về những gì có sự hân hoan"},
}

ALLOWED = {}

_HETUKA = ("pahātabbahetuko", "pahātabbahetukaṃ", "pahātabbahetukā", "pahātabbahetukassa", "pahātabbahetuke",
           "pahātabbahetukānaṃ", "pahātabbahetukañca", "pahātabbahetukādhipati")


def hetuka_value(kw, text, pali):
    """pahātabbahetuk- by its first Pāli occurrence (2-04 hetuka_value): after nadassanena / nabhāvanāya / nevadassanena
    the text writes «không có gốc rễ nào cần dứt bỏ …» → «có gốc rễ nào cần dứt bỏ» (the «không» is the negation's),
    else «có gốc rễ cần dứt bỏ»; the -ādhipati compound «yếu tố chủ đạo (…) có gốc rễ (nào) cần dứt bỏ»."""
    kl = lc(kw).lower()
    if kl not in _HETUKA or not pali:
        return None
    m = re.search(r"(\S+)\s+" + re.escape(kl) + r"(?!\w)", pali.lower())
    neg = bool(m and m.group(1) in ("nadassanena", "nabhāvanāya", "nevadassanena"))
    if kl.endswith("ādhipati"):
        return pick(text, *(("yếu tố chủ đạo … có gốc rễ nào cần dứt bỏ",) if neg else ()),
                    "yếu tố chủ đạo có gốc rễ cần dứt bỏ")
    return pick(text, *(("có gốc rễ nào cần dứt bỏ", "có gốc rễ cần dứt bỏ") if neg else
                        ("có gốc rễ cần dứt bỏ", "có gốc rễ nào cần dứt bỏ")))


def context401(kw, text, pali=None):
    """Segment rules of 4-01 (see notes-map-4-01.md)."""
    k = kw[:1].lower() + kw[1:]
    v = hetuka_value(kw, text, pali)
    if v is not None:
        return v
    if k == "anantarā":                          # «(Itare dve anantarā …)» «Hai trường hợp điều kiện kế cận còn lại»
        return pick(text, "ngay sau", "điều kiện kế cận")
    if k == "suddhake":                          # «ở phần thuần túy» (4-01) / «phần đơn thuần» (2-01)
        return pick(text, "phần thuần túy", "phần đơn thuần")
    if k == "arūpe" and pali and re.search(r"\(\S*\s*arūpe ca missake", pali):
        return pick(text, "phần phi vật chất")   # «(suddhike arūpe ca missake ca …)» «ở phần phi vật chất»
    if k == "paccavekkhitvā":                    # «sau khi đã xem xét» (4-01 note) / «sau khi đã quán xét»
        return pick(text, "sau khi đã xem xét", "sau khi đã quán xét")
    if k == "passitvā":                          # «sau khi đã xem chiều thuận» / «sau khi xem xét» / «sau khi thấy»
        return pick(text, "sau khi đã xem", "sau khi xem xét", "sau khi thấy")
    if k in ("arūpadukasadisaṃ", "arūpadukasadisā"):   # the short name arūpa = the arūpāvacara pair, as the text has it
        return pick(text, "giống như bộ đôi về những gì thuộc cõi không hình sắc")
    return None


def value401(kw, kws, text, pali=None, table=None):
    """OVERRIDES aside: your table → context401 → gocchaka rules (4-01 tables) → T401 → map_3-10_vi.value310."""
    if table and lc(kw) in table:
        return table[lc(kw)]
    v = context401(kw, text, pali)
    if v is not None:
        return v
    v = M303.gocchaka_rules(kw, text, pali, PAIR401, STEMS401, DUKA401, GOCCHAKA401, MULAKA401, SADISA401)
    if v is not None:
        return v
    t = dict(T401)
    if table:
        t.update(table)
    return heading_neg_value(kw, text, M310.value310(kw, kws, text, pali, t))


def heading_neg_value(kw, text, v):
    """A negated condition in a heading (naXpaccayā / noXpaccayā, nominative plural: «Nahetu-naārammaṇapaccayā»
    «Phần không do điều kiện gốc rễ và phần không do điều kiện đối tượng») = «phần không do điều kiện X»
    (vi-map-conventions-pi7.md, the heading rows); body lines keep «không do điều kiện X»."""
    k = lc(kw).lower()
    if (v and k.startswith(("na", "no")) and k.endswith("paccayā") and M101._is_heading(text)
            and v.startswith("không do điều kiện ") and present("phần " + v, text)):
        return "phần " + v
    return v


VALUE = value401


def resolver():
    return M301.resolver(PART, VALUE, OVERRIDES)


def build():
    n = build_part(PART, resolver())
    print(PART, "written", n, "lines")
    verify(PART, ALLOWED)


def newpairs(lo=0, hi=10 ** 6):
    """keyword=value pairs of this chapter not found in any earlier pi-7 mapped file (read-only audit)."""
    seen = set()
    for f in HERE.glob("*.mapped.md"):
        if f.name.startswith(PART):
            continue
        for line in f.read_text(encoding="utf-8").splitlines():
            if "] " in line:
                seen.update(line.split("] ", 1)[1].split(", "))
    res = resolver()
    out = {}
    for i, (bid, kws) in enumerate(M.read_keywords(PART)):
        if not lo <= i < hi:
            continue
        for kw in kws:
            p = f"{kw}={res(bid, kw, kws)}"
            if p not in seen:
                out.setdefault(p, []).append(bid)
    for p, b in sorted(out.items()):
        print(p, len(b), b[:3])
    print("new pairs", len(out))


if __name__ == "__main__":
    if sys.argv[1:2] == ["newpairs"]:
        newpairs(*(int(x) for x in sys.argv[2:4]))
    elif M301.main(sys.argv[1:], PART, resolver()):
        build()
