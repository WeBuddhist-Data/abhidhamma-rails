"""Build the SAMPLE Pāli->Vietnamese keyword maps for pi-7 (Paṭṭhāna): preamble, 1-00-paccaya, and the first 150 keyword
lines of 1-01-kusalattika (-> 1-01-kusalattika.sample.mapped.md; the later 1-01 agent continues from line 151 and
copies these 150 lines unchanged).

usage: python -I -X utf8 -B map_sample_vi.py                     (writes the three sample *.mapped.md and verifies them)
       python -I -X utf8 -B map_sample_vi.py dump PART [miss]    (every distinct keyword=value with count, first
                                                                 segments and the pi-1 … pi-6 map values; writes nothing)
       python -I -X utf8 -B map_sample_vi.py show PART lo hi [pi] (segments lo..hi: Vietnamese (and Pāli), every pair
                                                                 with the English value; writes nothing)
       python -I -X utf8 -B map_sample_vi.py look kw ...         (pi-1 … pi-6 map values; writes nothing)

Importing this module builds nothing. Later part scripts (map_1-01_vi.py, map_5-20_vi.py …, loaded with importlib)
import from here:
    import map_sample_vi as S
    from map_sample_vi import FORMULAS, PT, CONDITIONS, condition_value, context7, value7
Resolution order per keyword: OVERRIDES[bid][kw] -> value7(): your table -> context7 (segment rules: the 24 conditions
in every form, dhamma «hiện tượng» / (no direct equivalent), taṃsampayuttaka «gắn liền với nó / chúng», kiñci kāle
«có lúc», the negated categories na-kusala …) -> FORMULAS (the recurring Paṭṭhāna frame words, section headings,
count words) -> PT (pi-7 terms) -> two-word composition (Vietnamese order as it stands) -> the pi-6 chain (pi-6
context6 / FORMULAS / YM -> pi-5 … pi-1).
Conventions: pi-1 … pi-6 vi-map-conventions*.md + notes-map-*.md, pi-5 / pi-6 map-coordinator-rules.md,
vi-map-conventions-pi7.md.
"""
import pathlib
import sys
from collections import Counter

sys.dont_write_bytecode = True
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import map_common_vi as M  # noqa: E402
from map_common_vi import (CORE, GAP, NDE, build_part, compose, en, lc, pi1_map_values, pi2_map_values,  # noqa: E402
                           pi3_map_values, pi4_map_values, pi5_map_values, pi6_map_values, pi6_value, pick, present,
                           read_keywords, read_pali, read_vietnamese, verify)

PARTS = ["preamble", "1-00-paccaya", "1-01-kusalattika.sample"]

# ---------------------------------------------------------------------------- the 24 conditions
# stem -> Vietnamese name (vi-zeroshot-terms.md, user-approved 2026-11-23); longest stems are tried first
CONDITIONS = {
    "hetu": "gốc rễ", "ārammaṇa": "đối tượng", "adhipati": "chủ đạo", "anantara": "kế cận",
    "samanantara": "kế cận liền ngay", "sahajāta": "cùng sinh", "aññamañña": "lẫn nhau", "nissaya": "nương tựa",
    "upanissaya": "nương tựa mạnh mẽ", "purejāta": "sinh trước", "pacchājāta": "sinh sau", "āsevana": "thực hành",
    "kamma": "nghiệp", "vipāka": "quả của nghiệp", "āhāra": "dưỡng chất", "indriya": "năng lực",
    "jhāna": "tầng thiền", "magga": "con đường", "sampayutta": "gắn liền", "vippayutta": "không gắn liền",
    "atthi": "hiện diện", "natthi": "vắng mặt", "vigata": "đã mất đi", "avigata": "chưa mất đi",
}
_STEMS = sorted(CONDITIONS, key=len, reverse=True)
# locative stems of the count lines (hetuyā, adhipatiyā, atthiyā, natthiyā / ārammaṇe, anantare, vigate …)
_LOC_I = {"hetuyā": "hetu", "adhipatiyā": "adhipati", "atthiyā": "atthi", "natthiyā": "natthi"}

# form -> (positive candidates, negative candidates); «{c}» = the condition name. Candidates are tried in order and
# the first one present in the segment wins (the first one is returned when none is present, so verify() flags it).
_FORMS = [
    ("paccayasadisaṃ", ["giống như điều kiện {c}"], ["giống như phần không do điều kiện {c}"]),
    ("paccayavāro", ["mục về điều kiện {c}"], ["mục về phần không do điều kiện {c}"]),
    ("paccayādi", ["điều kiện {c} và các mục khác"], ["phần không do điều kiện {c} và các mục khác"]),
    ("paccayoti", ["điều kiện {c}"], ["phần không do điều kiện {c}"]),
    ("paccayopi", ["điều kiện {c}"], ["phần không do điều kiện {c}"]),
    ("paccayampi", ["điều kiện {c}"], ["phần không do điều kiện {c}"]),
    ("paccayena", ["bằng điều kiện {c}"], ["không" + GAP + "bằng điều kiện {c}"]),
    ("paccayassa", ["điều kiện {c}"], ["phần không do điều kiện {c}"]),
    ("paccayaṃ", ["điều kiện {c}"], ["phần không do điều kiện {c}"]),
    ("paccayo", ["điều kiện {c}"], ["phần không do điều kiện {c}"]),
    # the ablative (question / answer chains) «do điều kiện X»; in a heading the nominative plural
    # (Natthi-vigatapaccayā «Điều kiện vắng mặt và điều kiện đã mất đi») «điều kiện X»
    ("paccayā", ["do điều kiện {c}", "điều kiện {c}"], ["không do điều kiện {c}", "phần không do điều kiện {c}"]),
    ("dukāni", ["bộ đôi khởi đầu bằng điều kiện {c}"], ["bộ đôi khởi đầu bằng phần không do điều kiện {c}"]),
    ("dukaṃ", ["bộ đôi khởi đầu bằng điều kiện {c}"], ["bộ đôi khởi đầu bằng phần không do điều kiện {c}"]),
    ("tikaṃ", ["bộ ba khởi đầu bằng điều kiện {c}"], ["bộ ba khởi đầu bằng phần không do điều kiện {c}"]),
    ("mūlakaṃ", ["chuỗi khởi đầu bằng điều kiện {c}"], ["chuỗi khởi đầu bằng phần không do điều kiện {c}"]),
    ("mūlakādi", ["chuỗi khởi đầu bằng điều kiện {c} và các mục khác"],
     ["chuỗi khởi đầu bằng phần không do điều kiện {c} và các mục khác"]),
    ("mūlake", ["chuỗi khởi đầu bằng điều kiện {c}"], ["chuỗi khởi đầu bằng phần không do điều kiện {c}"]),
    ("ghaṭanā", ["kết hợp với điều kiện {c}"], ["kết hợp với phần không do điều kiện {c}"]),
    ("gaṇanā", ["cách đếm"], ["cách đếm"]),
    # ghaṭanā counts «Hetu-sahajāta-…-avigatanti N» «Trường hợp các điều kiện gốc rễ, cùng sinh, … và chưa mất đi
    # có N» (the Vietnamese names the run once: «các điều kiện» + the bare names)
    ("nti", ["điều kiện {c}", "{c}"], ["không do điều kiện {c}"]),
    # negative accusative of the «…sadisaṃ» notes (Navipākaṃ namaggaṃ … nakammapaccayasadisaṃ)
    ("ṃ", [], ["phần không do điều kiện {c}", "không do điều kiện {c}"]),
]
# the count-line locative «trường hợp điều kiện X» (Hetuyā nava «trường hợp điều kiện gốc rễ có chín»; Nahetuyā dve
# «trường hợp không do điều kiện gốc rễ có hai»); a bare stem (an extraction fragment of a hyphenated heading,
# Anantara-samanantarapaccayā «Điều kiện kế cận và điều kiện kế cận liền ngay») = the whole conjunct
_LOC = (["trường hợp điều kiện {c}", "điều kiện {c}"], ["trường hợp không do điều kiện {c}", "không do điều kiện {c}"])
_BARE = (["điều kiện {c}", "trường hợp điều kiện {c}", "{c}"],
         ["phần không do điều kiện {c}", "không do điều kiện {c}", "trường hợp không do điều kiện {c}"])


def _split_condition(k):
    """(negative?, stem, form) of a condition keyword (lower case, -ti of a quote kept for the form table), or None.
    Negation prefixes: na- (nahetu, naārammaṇa, naanantara …), no- (noatthi, nonatthi, novigata, noavigata)."""
    def match(s):
        if s in _LOC_I:
            return _LOC_I[s], "loc"
        for st in _STEMS:
            if st.endswith("a") and s == st[:-1] + "e":     # locative of the count lines: anantare, vipāke, magge
                return st, "loc"
            if s.startswith(st):
                rest = s[len(st):]
                for form, _, _ in _FORMS:
                    if rest == form:
                        return st, form
                if rest == "":
                    return st, "bare"
        return None
    m = match(k)
    if m:
        return (False,) + m
    for pre in ("no", "na"):
        if k.startswith(pre):
            m = match(k[len(pre):])
            if m:
                return (True,) + m
    return None


def condition_candidates(kw):
    """Candidate values of a condition keyword in any of its forms, best first; None if the keyword is not one."""
    k = lc(kw).lower()
    p = _split_condition(k)
    if not p:
        return None
    neg, st, form = p
    c = CONDITIONS[st]
    if form == "loc":
        cands = _LOC[1 if neg else 0]
    elif form == "bare":
        cands = _BARE[1 if neg else 0]
    else:
        pos, ng = next((a, b) for f, a, b in _FORMS if f == form)
        cands = ng if neg else pos
    return [x.format(c=c) for x in cands]


def condition_value(kw, text):
    """The value of a condition keyword in THIS segment (the first candidate present), or None if the keyword is not
    a condition or no candidate stands in the segment (then the other chains try; verify() flags a miss). The bare
    verbs atthi / natthi («có» / «không có») count as condition names only in a heading (Natthi-vigatapaccayā)."""
    c = condition_candidates(kw)
    if not c:
        return None
    return pick(text, *c)                          # bare atthi / natthi: the verb «có» / «không có» falls through


# ---------------------------------------------------------------------------- the recurring Paṭṭhāna frame words
# Values as build_sample_vi.py / vi-zeroshot-terms.md / zeroshot-coordinator-rules.md write the formulas (the
# translation file is the truth; later agents check each value against their segment). Keys lower case.
_NUM = {"ekaṃ": "một", "eko": "một", "ekā": "một", "eka": "một", "dve": "hai", "tayo": "ba", "tīṇi": "ba",
        "tisso": "ba", "cattāro": "bốn", "cattāri": "bốn", "pañca": "năm", "cha": "sáu", "satta": "bảy",
        "aṭṭha": "tám", "nava": "chín", "dasa": "mười", "ekādasa": "mười một", "dvādasa": "mười hai",
        "terasa": "mười ba", "cuddasa": "mười bốn", "pannarasa": "mười lăm", "soḷasa": "mười sáu",
        "sattarasa": "mười bảy", "aṭṭhārasa": "mười tám", "ekūnavīsati": "mười chín", "vīsati": "hai mươi",
        "ekavīsa": "hai mươi mốt", "bāvīsa": "hai mươi hai", "tevīsa": "hai mươi ba", "tevīsati": "hai mươi ba",
        "pañcavīsa": "hai mươi lăm", "ekūnapaññāsa": "bốn mươi chín", "aṭṭhacattālīsa": "bốn mươi tám"}
# count-group headings «Bộ N» (Tikaṃ «Bộ ba», Dvādasakaṃ «Bộ mười hai»; the keyword carries its numeral, pi-3)
_GROUP = {"dukaṃ": "bộ đôi", "tikaṃ": "bộ ba", "catukkaṃ": "bộ bốn", "pañcakaṃ": "bộ năm", "chakkaṃ": "bộ sáu",
          "sattakaṃ": "bộ bảy", "aṭṭhakaṃ": "bộ tám", "navakaṃ": "bộ chín", "dasakaṃ": "bộ mười",
          "ekādasakaṃ": "bộ mười một", "dvādasakaṃ": "bộ mười hai", "terasakaṃ": "bộ mười ba",
          "cuddasakaṃ": "bộ mười bốn", "pannarasakaṃ": "bộ mười lăm", "soḷasakaṃ": "bộ mười sáu",
          "sattarasakaṃ": "bộ mười bảy", "aṭṭhārasakaṃ": "bộ mười tám", "vīsakaṃ": "bộ hai mươi",
          "ekavīsakaṃ": "bộ hai mươi mốt", "bāvīsakaṃ": "bộ hai mươi hai", "tevīsakaṃ": "bộ hai mươi ba"}
# the …mūlakaṃ series «Chuỗi N điều kiện»
_MULAKA = {"eka": "một", "du": "hai", "ti": "ba", "catu": "bốn", "pañca": "năm", "sabba": "tất cả các",
           "tevīsati": "hai mươi ba"}

FORMULAS = {
    # ---- book frame (pi-1 CORE)
    "abhidhammapiṭake": CORE["abhidhammapiṭake"], "abhidhamma": CORE["abhidhamma"],
    "namo": CORE["namo"], "bhagavato": "Đức Thế Tôn", "arahato": CORE["arahato"],
    "sambuddhassa": CORE["sambuddhassa"], "sammāsambuddhassa": CORE["sammāsambuddhassa"],
    "paṭṭhānapāḷi": "Các quan hệ điều kiện",       # book title kept whole (as pi-5 / pi-6 titles)
    "paṭṭhānapakaraṇaṃ": "Các quan hệ điều kiện",  # Bộ “Các quan hệ điều kiện” đã hoàn tất
    "paṭṭhāna": "quan hệ điều kiện",               # member
    "paṭṭhānavaraṃ": "quan hệ điều kiện cao quý",  # verse «Các quan hệ điều kiện cao quý theo bộ ba»
    "pāḷi": NDE,                                   # pi-2 … pi-6
    "bhāgo": "phần",                               # (Paṭhamo bhāgo) «(Phần thứ nhất)»
    "niṭṭhito": "đã hoàn tất", "niṭṭhitā": "đã hoàn tất", "niṭṭhitaṃ": "đã hoàn tất",
    # ---- the six paṭṭhānas (titles, kept whole with «Các», as the pi-6 yamaka titles)
    "tikapaṭṭhānaṃ": "Các quan hệ điều kiện theo bộ ba",
    "dukapaṭṭhānaṃ": "Các quan hệ điều kiện theo bộ đôi",
    "dukatikapaṭṭhānaṃ": "Các quan hệ điều kiện theo bộ đôi với bộ ba",
    "tikadukapaṭṭhānaṃ": "Các quan hệ điều kiện theo bộ ba với bộ đôi",
    "tikatikapaṭṭhānaṃ": "Các quan hệ điều kiện theo bộ ba với bộ ba",
    "dukadukapaṭṭhānaṃ": "Các quan hệ điều kiện theo bộ đôi với bộ đôi",
    # ---- the four modes (anuloma / paccanīya and their combinations); locative heading frame dropped (pi-1)
    "dhammānulome": "chiều thuận theo hiện tượng", "dhammapaccanīye": "chiều nghịch theo hiện tượng",
    "dhammānulomapaccanīye": "chiều thuận rồi nghịch theo hiện tượng",
    "dhammapaccanīyānulome": "chiều nghịch rồi thuận theo hiện tượng",
    "paccayānulomaṃ": "chiều thuận theo điều kiện", "paccayapaccanīyaṃ": "chiều nghịch theo điều kiện",
    "paccayānulomapaccanīyaṃ": "chiều thuận rồi nghịch theo điều kiện",
    "paccayapaccanīyānulomaṃ": "chiều nghịch rồi thuận theo điều kiện",
    "anulomaṃ": "chiều thuận", "anulome": "chiều thuận", "anulomamhi": "chiều thuận",   # pi-6
    "paccanīyaṃ": "chiều nghịch", "paccanīye": "chiều nghịch", "paccanīyamhi": "chiều nghịch",
    "anulomapaccanīyaṃ": "chiều thuận rồi nghịch", "anulomapaccanīye": "chiều thuận rồi nghịch",
    "anulomapaccanīyamhi": "chiều thuận rồi nghịch",
    "paccanīyānulomaṃ": "chiều nghịch rồi thuận", "paccanīyānulome": "chiều nghịch rồi thuận",
    "paccanīyānulomamhi": "chiều nghịch rồi thuận",
    # ---- section headings and the vāra names (vi-zeroshot-terms.md)
    "paccayuddeso": "phần nêu đề mục các điều kiện",   # inner «các» kept
    "paccayaniddeso": "phần giải thích các điều kiện",
    "pucchāvāro": "mục hỏi", "niddesavāro": "mục giải thích", "niddesavāre": "mục giải thích",
    "paṭiccavāro": "mục về sự tùy thuộc", "sahajātavāro": "mục về sự cùng sinh",
    "paccayavāro": "mục về sự làm điều kiện", "nissayavāro": "mục về sự nương tựa",
    "saṃsaṭṭhavāro": "mục về sự hòa lẫn", "sampayuttavāro": "mục về sự gắn liền",
    "pañhāvāro": "mục hỏi đáp", "vibhaṅgavāro": "mục phân tích", "saṅkhyāvāro": "mục đếm số",
    "paṭiccavāre": "mục về sự tùy thuộc", "sahajātavāre": "mục về sự cùng sinh",     # locative «trong» dropped
    "paccayavāre": "mục về sự làm điều kiện", "nissayavāre": "mục về sự nương tựa",
    "saṃsaṭṭhavāre": "mục về sự hòa lẫn", "sampayuttavāre": "mục về sự gắn liền", "pañhāvāre": "mục hỏi đáp",
    "pañhāvārassa": "mục hỏi đáp",
    "paṭiccavārādi": "mục về sự tùy thuộc và các mục khác",
    "vāro": "mục", "vāra": "mục",                  # pi-1 / pi-6
    "suddhaṃ": "đơn thuần",
    "paccayacatukkaṃ": "bộ bốn về điều kiện",
    "gaṇanā": "cách đếm",                          # Gaṇanā hetumūlakā «Cách đếm khởi đầu bằng điều kiện gốc rễ»
    "padaṃ": "thuật ngữ", "pada": "thuật ngữ", "padāni": "thuật ngữ",   # pi-6 pada «thuật ngữ»
    "kusalapadaṃ": "thuật ngữ thiện", "akusalapadaṃ": "thuật ngữ bất thiện",
    "abyākatapadaṃ": "thuật ngữ không xác định về mặt đạo đức",
    "kusalābyākatapadaṃ": "thuật ngữ thiện và không xác định về mặt đạo đức",
    "akusalābyākatapadaṃ": "thuật ngữ bất thiện và không xác định về mặt đạo đức",
    "kusalākusalapadaṃ": "thuật ngữ thiện và bất thiện",
    "kusalākusalābyākatapadaṃ": "thuật ngữ thiện, bất thiện và không xác định về mặt đạo đức",  # «, » dropped below
    "dumūlakādi": "chuỗi hai điều kiện và các mục khác",
    "pañcamūlakādikā": "chuỗi năm điều kiện và các mục khác",
    # ---- the triplet headings Xttikaṃ «Bộ ba về X» (vi-zeroshot-terms.md; proposals for the later chapters)
    "kusalattikaṃ": "bộ ba về thiện", "vedanāttikaṃ": "bộ ba về cảm giác", "vipākattikaṃ": "bộ ba về quả của nghiệp",
    "upādinnattikaṃ": "bộ ba về những gì do nghiệp tạo ra",
    "saṃkiliṭṭhattikaṃ": "bộ ba về những gì bị phiền não làm vẩn đục",
    "vitakkattikaṃ": "bộ ba về sự hướng tâm", "pītittikaṃ": "bộ ba về sự hân hoan",
    "dassanenapahātabbattikaṃ": "bộ ba về những gì cần dứt bỏ bằng sự thấy chân lý",
    "dassanenapahātabbahetukattikaṃ": "bộ ba về những gì có gốc rễ cần dứt bỏ bằng sự thấy chân lý",
    "ācayagāmittikaṃ": "bộ ba về những gì dẫn đến sự tích lũy",
    "sekkhattikaṃ": "bộ ba về những gì thuộc về người còn đang tu học",
    "parittattikaṃ": "bộ ba về những gì hạn hẹp",
    "parittārammaṇattikaṃ": "bộ ba về những gì có đối tượng hạn hẹp",
    "hīnattikaṃ": "bộ ba về những gì thấp kém",
    "micchattaniyatattikaṃ": "bộ ba về những gì cố định theo hướng sai lầm",
    "maggārammaṇattikaṃ": "bộ ba về những gì lấy con đường làm đối tượng",
    "uppannattikaṃ": "bộ ba về những gì đã sinh khởi", "atītattikaṃ": "bộ ba về những gì thuộc quá khứ",
    "atītārammaṇattikaṃ": "bộ ba về những gì có đối tượng thuộc quá khứ",
    "ajjhattattikaṃ": "bộ ba về những gì ở nơi bản thân",
    "ajjhattārammaṇattikaṃ": "bộ ba về những gì có đối tượng ở nơi bản thân",
    "sanidassanasappaṭighattikaṃ": "bộ ba về những gì thấy được và có tính va chạm",
    "kusalattike": "bộ ba về thiện",               # «(Yathā kusalattike …)» «Như … trong bộ ba về thiện»
    # ---- notes, verse, closings
    "vitthāretabbaṃ": "nên được trình bày chi tiết", "vitthāretabbo": "nên được trình bày chi tiết",
    "vitthārito": "đã được trình bày chi tiết", "vitthāro": "được trình bày chi tiết",
    "vācanāmaggena": "theo lối tụng đọc",
    "asammuyhantena": "không nhầm lẫn",            # «… mà không nhầm lẫn» («mà» = connective frame)
    "sajjhāyantena": "trong khi tụng đọc",
    "saṃkhittā": "đã được tóm lược", "saṃkhittaṃ": "đã được tóm lược",   # (not pi-2 «co rút»: other sense)
    "gaṇetabbaṃ": "nên đếm", "gaṇitaṃ": "đã được đếm",
    "sabbattha": "ở mọi chỗ",                      # «(sabbattha ekaṃ)» «(ở mọi chỗ đều có một)»; pi-5 «ở mọi nơi»
    "pañhā": "câu hỏi",
    "sadisaṃ": "giống như",
    "tikañca": "bộ ba", "tikañceva": "bộ ba", "tikaṃ": "bộ ba",      # verse «theo bộ ba» («theo» / -ñca = frame)
    "dukaṃ": "bộ đôi", "dukañca": "bộ đôi", "dukañceva": "bộ đôi",
    "dukuttamaṃ": "bộ đôi tối thượng",
    "nayā": "phương pháp", "naya": "phương pháp", "nayo": "phương pháp",   # pi-3
    "sugambhīrā": "thật vô cùng sâu xa",
    # ---- the dependent-arising frame (family A) and the vāra verbs (families C)
    "paṭicca": "tùy thuộc vào",                    # pi-2 / pi-5 (not pi-1 «tùy thuộc vào điều kiện»: other text)
    "uppajjati": "sinh khởi", "uppajjanti": "sinh khởi",
    "uppajjeyya": "sinh khởi", "uppajjeyyuṃ": "sinh khởi",   # optative: «có thể» is frame (pi-5 coordinator)
    "siyā": NDE,                                   # «Phải chăng … có thể …?» is the question frame
    "nissāya": "nương tựa vào",                    # Nissayavāro «Nương tựa vào A mà B sinh khởi …» (1-01-C)
    "sahajāto": "cùng sinh với", "sahajātā": "cùng sinh với",      # Sahajātavāro «Cùng sinh với A mà B …»
    "saṃsaṭṭho": "hòa lẫn với", "saṃsaṭṭhā": "hòa lẫn với",        # Saṃsaṭṭhavāro «Hòa lẫn với …»
    "sampayutto": "gắn liền với", "sampayuttā": "gắn liền với",    # Sampayuttavāro «Gắn liền với …»
    "mūlakaṃ": "chuỗi khởi đầu",                   # «(mūlakaṃ saṃkhittaṃ)» «(chuỗi khởi đầu đã được tóm lược)»
    "paccayā": "lấy" + GAP + "làm điều kiện",      # Paccayavāro «Lấy A làm điều kiện mà B sinh khởi …» (1-01-C)
    "ārabbha": "lấy" + GAP + "làm",                # pi-1 («… sinh khởi khi lấy … làm đối tượng»)
    "garuṃ": "điều trân trọng", "katvā": "lấy" + GAP + "làm",   # garuṃ katvā «khi lấy … làm điều trân trọng»
    "anantarā": "ngay sau", "samanantarā": "liền sau",          # Yesaṃ yesaṃ dhammānaṃ anantarā / samanantarā
    "paccayo": "làm điều kiện",                    # Xpaccayena paccayo «làm điều kiện bằng điều kiện X cho …»
    "aññamaññaṃ": "cho nhau",                      # aññamaññaṃ Xpaccayena paccayo «làm điều kiện cho nhau bằng …»
    # ---- the pañhā frame (family B, 1-01-B; proposals)
    "ārammaṇādhipati": "chủ đạo theo đối tượng", "sahajātādhipati": "chủ đạo theo sự cùng sinh",
    "ārammaṇapurejātaṃ": "sinh trước theo đối tượng", "vatthupurejātaṃ": "sinh trước theo chỗ dựa",
    "ārammaṇūpanissayo": "nương tựa mạnh mẽ theo đối tượng",
    "anantarūpanissayo": "nương tựa mạnh mẽ theo sự kế cận", "pakatūpanissayo": "nương tựa mạnh mẽ tự nhiên",
    "nānākkhaṇikā": "khác thời điểm", "ghaṭanā": "kết hợp",
    # ---- the categories (pi-1 / pi-2 words as the text writes them)
    "kusalākusalaṃ": "thiện và bất thiện",         # «nghiệp thiện và bất thiện»
    "kammaṃ": "nghiệp",
    "vipāko": "quả của nghiệp", "vipākā": "quả của nghiệp", "vipākānaṃ": "quả của nghiệp",   # «là» dropped (pi-1)
    "vipākaṃ": "quả của nghiệp", "vipākassa": "quả của nghiệp",
    "kaṭattā": "do nghiệp đã tạo sinh ra",          # kaṭattā ca rūpaṃ «vật chất do nghiệp đã tạo sinh ra»
    "imassa": "này", "kāyassa": "thân",
    "pacchājātā": "sinh ra sau",                   # pacchājātā cittacetasikā «… sinh ra sau»
    "purejātassa": "đã sinh ra trước",
    "purimā": "trước", "pacchimānaṃ": "sau",       # «… trước, trước nữa … sau, sau nữa» (one keyword = one word)
    "kesañci": "một số",
    "kāle": "lúc",                                 # kiñci kāle «có lúc» (kiñci: context7)
    "okkantikkhaṇe": "khoảnh khắc nhập thai",      # locative frame «vào» dropped (pi-6 uppādakkhaṇe)
    "paṭisandhikkhaṇe": "khoảnh khắc kết nối tái sinh",
    "kabaḷīkāro": "thức ăn", "āhāro": "dưỡng chất", "āhārā": "dưỡng chất",   # pi-1 / pi-2
    "jhānaṅgāni": "chi phần của tầng thiền", "maggaṅgāni": "chi phần của con đường",
    "cetanā": "chủ ý", "indriyā": "năng lực",
    "rūpajīvitindriyaṃ": "năng lực sống thuộc vật chất",
    "cittacetasikā": "tâm và các yếu tố đồng hành với tâm",   # pi-1 (inner «các» kept)
    "cittacetasikānaṃ": "tâm và các yếu tố đồng hành với tâm",
    "samanantaraniruddhā": "vừa chấm dứt liền trước", "samanantaravigatā": "vừa mất đi liền trước",
    "paṭuppannānaṃ": "thuộc hiện tại",
    "utubhojanampi": "thời tiết và thức ăn", "puggalopi": "người", "senāsanampi": "chỗ ở",
    "rūpino": "thuộc vật chất", "arūpino": "phi vật chất", "arūpīnaṃ": "phi vật chất", "rūpīnaṃ": "thuộc vật chất",
    "kiriyābyākatā": "không xác định về mặt đạo đức mang tính chức năng",
    "kiriyābyākatānaṃ": "không xác định về mặt đạo đức mang tính chức năng",
    "kiriyābyākataṃ": "không xác định về mặt đạo đức mang tính chức năng",   # context7: «… mang tính chức năng»
    "vipākābyākataṃ": "không xác định về mặt đạo đức thuộc quả của nghiệp",
    "vipākābyākatā": "không xác định về mặt đạo đức thuộc quả của nghiệp",
    "vipākābyākatānaṃ": "không xác định về mặt đạo đức thuộc quả của nghiệp",
    "āhārasamuṭṭhānaṃ": "do dưỡng chất sinh ra", "utusamuṭṭhānaṃ": "do thời tiết sinh ra",
    "bāhiraṃ": "thuộc phần bên ngoài", "asaññasattānaṃ": "chúng sinh Vô Tưởng",   # pi-1 / pi-6
    "arūpe": "cõi không hình sắc",                 # «ở cõi không hình sắc» (locative «ở» = frame, pi-6)
    # ---- distribution phrase words (family A; the numeral keywords take their numeral, pi-3)
    **_NUM,
}
for _k, _v in _GROUP.items():
    FORMULAS.setdefault(_k, _v)
for _k, _v in _MULAKA.items():
    FORMULAS[_k + "mūlakaṃ"] = f"chuỗi {_v} điều kiện"
FORMULAS["kusalākusalābyākatapadaṃ"] = FORMULAS["kusalākusalābyākatapadaṃ"].replace(",", "")

# ---------------------------------------------------------------------------- pi-7 terms (the declined categories)
PT = {}
_CATS = {
    # stem -> Vietnamese (the -o, -ā, -aṃ, -e, -ānaṃ, -assa, -ñca forms all take it; Vietnamese has no inflection)
    "kusal": "thiện", "akusal": "bất thiện", "abyākat": "không xác định về mặt đạo đức",
    "khandh": "khối", "mahābhūt": "yếu tố cơ bản", "rūp": "vật chất", "vatthu": "chỗ dựa",
    "cittasamuṭṭhān": "do tâm sinh ra", "kaṭattārūp": "vật chất do nghiệp đã tạo sinh ra",
    "upādārūp": "vật chất phái sinh", "taṃsamuṭṭhān": "do chúng sinh ra",
}
_ENDS = ("o", "ā", "aṃ", "e", "ānaṃ", "assa", "añca", "āni", "a", "ehi", "esu", "āya")
for _s, _v in _CATS.items():
    for _e in _ENDS:
        PT.setdefault(_s + _e, _v)
PT.update({"vatthu": "chỗ dựa", "vatthuṃ": "chỗ dựa", "vatthuñca": "chỗ dựa",
           "cittasamuṭṭhānānaṃ": "do tâm sinh ra", "upādārūpānaṃ": "vật chất phái sinh",
           "kaṭattārūpānaṃ": "vật chất do nghiệp đã tạo sinh ra",
           "rūpāyatanaṃ": "lĩnh vực hình sắc", "saddāyatanaṃ": "lĩnh vực âm thanh", "gandhāyatanaṃ": "lĩnh vực mùi",
           "rasāyatanaṃ": "lĩnh vực vị", "phoṭṭhabbāyatanaṃ": "lĩnh vực vật xúc chạm",
           "cakkhāyatanaṃ": "lĩnh vực mắt", "sotāyatanaṃ": "lĩnh vực tai", "ghānāyatanaṃ": "lĩnh vực mũi",
           "jivhāyatanaṃ": "lĩnh vực lưỡi", "kāyāyatanaṃ": "lĩnh vực thân",
           "cakkhundriyaṃ": "năng lực mắt", "sotindriyaṃ": "năng lực tai", "ghānindriyaṃ": "năng lực mũi",
           "jivhindriyaṃ": "năng lực lưỡi", "kāyindriyaṃ": "năng lực thân",
           "manodhātu": "yếu tố ý", "manodhātuyā": "yếu tố ý",
           "manoviññāṇadhātu": "yếu tố ý thức", "manoviññāṇadhātuyā": "yếu tố ý thức"})
for _s, _v in {"cakkhu": "mắt", "sota": "tai", "ghāna": "mũi", "ghāṇa": "mũi", "jivhā": "lưỡi", "kāya": "thân"}.items():
    PT[_s + "viññāṇadhātu"] = PT[_s + "viññāṇadhātuyā"] = "yếu tố thức qua " + _v

# negated categories (5-03 NEG): na<X> «không phải loại <X>»; the later chapters extend this with 5-03's MEMBERS
NEG_CATS = {"kusal": "thiện", "akusal": "bất thiện", "abyākat": "không xác định về mặt đạo đức",
            "vipāk": "quả của nghiệp"}

_SUB = {"ārammaṇādhipati": ["chủ đạo theo đối tượng", "đối tượng chủ đạo"],
        "sahajātādhipati": ["chủ đạo theo sự cùng sinh", "cùng sinh chủ đạo"],
        "ārammaṇapurejātaṃ": ["sinh trước theo đối tượng", "đối tượng sinh trước"],
        "ārammaṇapurejāta": ["sinh trước theo đối tượng", "đối tượng sinh trước"],
        "vatthupurejātaṃ": ["sinh trước theo chỗ dựa", "chỗ dựa sinh trước"],
        "vatthupurejāta": ["sinh trước theo chỗ dựa", "chỗ dựa sinh trước"]}
_DHAMMA = {"dhammo","dhammā", "dhammaṃ", "dhamme", "dhammānaṃ", "dhammassa", "dhammehi", "dhammesu"}
_TAM_SAMP = {"taṃsampayuttakā", "taṃsampayuttakānaṃ", "taṃsampayuttakānañca", "taṃsampayuttako",
             "taṃsampayuttakaṃ", "taṃsampayuttakassa"}


def context7(kw, k, kws, text):
    """Segment rules of the pi-7 frame (k: lower-cased first letter). None = no rule."""
    kl = k.lower()
    v = condition_value(kw, text)                  # the 24 conditions in every form
    if v is not None and kl not in FORMULAS:
        return v
    if kl in _DHAMMA:                              # «hiện tượng»; none where the segment has no word for it
        return "hiện tượng" if present("hiện tượng", text) else NDE   # («Tâm và các yếu tố đồng hành với tâm …»)
    if kl in _TAM_SAMP:                            # «các hiện tượng gắn liền với nó» / after two subjects «với chúng»
        return pick(text, "gắn liền với nó", "gắn liền với chúng") or "gắn liền với nó"
    if kl in ("sampayuttakānaṃ", "sampayuttakā", "sampayuttako", "sampayuttakaṃ"):
        return "gắn liền"                          # no taṃ: «với nó» is supplied (pi-3: governing «với» dropped)
    if kl in _SUB:                                 # the sub-kinds: pañhā line «chủ đạo theo đối tượng»; inside a
        return pick(text, *_SUB[kl]) or _SUB[kl][0]   # ghaṭanā run «đối tượng, chủ đạo» (comma dropped)
    if kl == "paccayā":                            # Paccayavāro «Lấy A làm điều kiện …»; pi-2 «do … làm điều kiện»;
        return pick(text, "lấy" + GAP + "làm điều kiện", "do" + GAP + "làm điều kiện",   # a hyphen-split
                    "điều kiện") or "lấy" + GAP + "làm điều kiện"                       # «naaññamañña-paccayā»
    if kl == "kiñci":                              # kiñci kāle «có lúc» (fused idiom; kāle = «lúc», as pi-1
        return pick(text, "có lúc", "một số", "nào đó") or "có lúc"   # cittassekaggatā / ekaggatā)
    if kl.startswith("kiriyābyākat") and not present_strict_(FORMULAS.get("kiriyābyākataṃ"), text):
        return "không xác định về mặt đạo đức" + GAP + "mang tính chức năng"   # «… thuộc quả của nghiệp hay mang …»
    if kl.startswith("na") and kl not in FORMULAS:  # negated categories: nakusalaṃ «không phải loại thiện»
        for s, x in NEG_CATS.items():
            if any(kl == "na" + s + e for e in _ENDS):
                return "không phải loại " + x
    return None


def present_strict_(value, text):
    return bool(value) and present(value, text)


def _single(kws, text, table):
    def single(w):
        k = lc(w)
        if table and k in table:
            return table[k]
        v = context7(w, k, kws, text)
        if v is not None:
            return v
        if k.lower() in FORMULAS:
            return FORMULAS[k.lower()]
        if k.lower() in PT:
            return PT[k.lower()]
        try:
            return pi6_value(w, kws, text)
        except KeyError:
            return None
    return single


def value7(kw, kws, table=None, text=None):
    """table -> context7 -> FORMULAS -> PT -> two-word composition -> the pi-6 chain."""
    k = lc(kw)
    t = text or ""
    if table and k in table:
        return table[k]
    v = context7(kw, k, kws, t)
    if v is not None:
        return v
    if k.lower() in FORMULAS:
        return FORMULAS[k.lower()]
    if k.lower() in PT:
        return PT[k.lower()]
    if " " in kw:
        v = compose(kw, kws, t, _single(kws, t, table))
        if v is not None:
            return v
    return pi6_value(kw, kws, t)


# part-specific values (everything recurring lives in FORMULAS / PT / the rules)
SAMPLE = {}

# per-segment choices (read from the segments)
OVERRIDES = {}

# presence-check exceptions: (id, keyword) -> reason
ALLOWED = {}


def resolver_for(part):
    vi = read_vietnamese(part)

    def resolve(bid, kw, kws):
        ov = OVERRIDES.get(bid, {})
        if kw in ov:
            return ov[kw]
        return value7(kw, kws, SAMPLE, vi.get(bid, ""))
    return resolve


def dump(part, only_miss=False):
    res = resolver_for(part)
    vi = read_vietnamese(part)
    c, miss, where = Counter(), Counter(), {}
    for bid, kws in read_keywords(part):
        for kw in kws:
            try:
                v = res(bid, kw, kws)
            except KeyError:
                v = "???"
            c[(kw, v)] += 1
            where.setdefault((kw, v), []).append(bid)
            if v == "???" or (v != NDE and not present(v, vi.get(bid, ""))):
                miss[(kw, v)] += 1
    for (kw, v), n in sorted(c.items()):
        m = miss.get((kw, v), 0)
        if only_miss and not m:
            continue
        ps = []
        for i, f in ((1, pi1_map_values), (2, pi2_map_values), (3, pi3_map_values), (4, pi4_map_values),
                     (5, pi5_map_values), (6, pi6_map_values)):
            p = [x for x, _ in f(kw).most_common(2) if x != v]
            if p:
                ps.append(f"pi{i}:{p}")
        e = en(where[(kw, v)][0]).get(kw)
        print(f"{kw}={v}  [{n}] {where[(kw, v)][:4]}" + ("  " + " ".join(ps) if ps else "")
              + (f"  en:{e}" if e else "") + (f"  MISS {m}" if m else ""))
    print("distinct", len(c), "miss-pairs", len(miss), "miss-total", sum(miss.values()))


def show(part, lo, hi, with_pali=False):
    res = resolver_for(part)
    vi, pi = read_vietnamese(part), read_pali(part)
    for i, (bid, kws) in enumerate(read_keywords(part)):
        if lo <= i < hi:
            print(f"== {i} [{bid}]")
            if with_pali:
                print(f"-- PI {pi.get(bid, '')}")
            print(f"-- VI {vi.get(bid, '')}")
            e = en(bid)
            out = []
            for kw in dict.fromkeys(kws):
                try:
                    v = res(bid, kw, kws)
                except KeyError:
                    v = "???"
                flag = "" if v == NDE or present(v, vi.get(bid, "")) else " <<MISS"
                out.append(f"{kw}={v} [{e.get(kw, '')}]{flag}")
            print("   " + " | ".join(out))


def look(kws):
    """the pi-1 … pi-6 map values of each keyword (exact keyword and lower-case first letter)."""
    for kw in kws:
        for k in dict.fromkeys((kw, lc(kw), kw[:1].upper() + kw[1:])):
            out = [f"pi{i}:{dict(f(k).most_common(4))}" for i, f in
                   ((1, pi1_map_values), (2, pi2_map_values), (3, pi3_map_values), (4, pi4_map_values),
                    (5, pi5_map_values), (6, pi6_map_values)) if f(k)]
            if out:
                print(k, " ".join(out))


if __name__ == "__main__":
    if sys.argv[1:2] == ["look"]:
        look(sys.argv[2:])
    elif sys.argv[1:2] == ["dump"]:
        dump(sys.argv[2], sys.argv[3:4] == ["miss"])
    elif sys.argv[1:2] == ["show"]:
        show(sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), "pi" in sys.argv[5:])
    else:
        for p in PARTS:
            build_part(p, resolver_for(p))
            verify(p, ALLOWED)
