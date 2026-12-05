"""pi-7 (Paṭṭhāna) Pāli->Vietnamese keyword map, chapter 1-01-kusalattika (FRAME SETTER for the body frames).

usage: python -I -X utf8 -B map_1-01_vi.py                 (writes 1-01-kusalattika.mapped.md and verifies it; lines
                                                           1-150 are copied from 1-01-kusalattika.sample.mapped.md)
       python -I -X utf8 -B map_1-01_vi.py dump LO HI [miss] (distinct keyword=value of keyword lines LO..HI-1)
       python -I -X utf8 -B map_1-01_vi.py show BID … [pi] [miss]   (segments by block id; writes nothing)

Importing this module builds nothing (sys.dont_write_bytecode; no file is written). Later chapters (loaded with
importlib, as map_sample_vi says):
    spec = importlib.util.spec_from_file_location("map_101", HERE / "map_1-01_vi.py") …
    F = map_101.FRAMES101        (the vāra / pañhā / count frame words: one table, lower-case keys)
    P = map_101.PANHA101         (the pañhā explanation vocabulary: knowledges, dāna / sīla narrative, upanissaya lists)
    map_101.ghatana_value(kw, text)          ghaṭanā names and their hyphen fragments (Sādhipati, Saindriya …)
    map_101.adhipati_value(kw, text)         X-ādhipati compounds (Hetādhipati «gốc rễ chủ đạo», kusalādhipati …)
    map_101.run_member_value(kw, text, pali) a bare condition stem inside a ghaṭanā run = the bare name
    map_101.locative_value(kw, text, pali)   count-line locatives incl. the split «na X» («trường hợp … điều kiện X»)
    map_101.condition_acc_value(kw, text)    a positive condition accusative in a note (āsevanaṃ «điều kiện thực hành»)
    map_101.first_of(text, pairs)            the first-rendering rule (katvā, karoti, uppādeti …)
    map_101.context101(kw, k, kws, text, pali)    all segment rules above, in order
    map_101.value101(kw, kws, text, pali=None, table=None)
        = your table -> context101 -> FRAMES101 -> PANHA101 -> map_sample_vi.value7 (context7 -> FORMULAS -> PT ->
          compose -> pi-6 chain)
Resolver for a later chapter: OVERRIDES[bid][kw] -> value101(kw, kws, text, pali, YOUR_TABLE).
Conventions: pi-1 … pi-6 conventions + notes, pi-5 / pi-6 / pi-7 map-coordinator-rules.md, vi-map-conventions-pi7.md;
the values added here are listed in notes-map-1-01.md.
"""
import pathlib
import re
import sys
from collections import Counter

sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import map_common_vi as M  # noqa: E402
import map_sample_vi as S  # noqa: E402
from map_common_vi import (GAP, NDE, build_part, en, lc, pick, present, read_keywords, read_pali,  # noqa: E402
                           read_vietnamese, verify)

PART = "1-01-kusalattika"
SAMPLE = "1-01-kusalattika.sample"
SAMPLE_N = 150
C = S.CONDITIONS

# ============================================================================ FRAMES101: the body frames
# The frame words of the six vāras, the explanation after the dash, the pañhā frame and its sub-kinds, counts and the
# anuloma / paccanīya counting. Most are already in map_sample_vi.FORMULAS (approved sample); they are repeated here
# with the forms the body adds, so a later chapter has one table to import. Keys lower case.
FRAMES101 = {
    # ---- family A (Paṭicca / Sahajāta / Paccaya / Nissaya / Saṃsaṭṭha / Sampayutta-vāra sentences)
    "paṭicca": "tùy thuộc vào",               # «Tùy thuộc vào A mà B sinh khởi do điều kiện X»
    "uppajjati": "sinh khởi", "uppajjanti": "sinh khởi",
    "nissāya": "nương tựa vào",               # «Nương tựa vào A mà B …»
    "saṃsaṭṭho": "hòa lẫn với", "saṃsaṭṭhā": "hòa lẫn với",
    "sampayutto": "gắn liền với", "sampayuttā": "gắn liền với",
    # sahajāto / sahajātā / sahajātaṃ: context101 («cùng sinh với» in the Sahajātavāra, «cùng sinh» as a sub-kind)
    # paccayā (Paccayavāra «Lấy A làm điều kiện mà B …»): map_sample_vi.context7
    # ---- the explanation after the dash («– ba khối tùy thuộc vào một khối thiện …»)
    "khandho": "khối", "khandhā": "khối", "khandhaṃ": "khối", "khandhe": "khối", "khandhānaṃ": "khối",
    "khandhassa": "khối", "khandhañca": "khối",
    "mahābhūtaṃ": "yếu tố cơ bản", "mahābhūtā": "yếu tố cơ bản", "mahābhūte": "yếu tố cơ bản",
    "mahābhūtānaṃ": "yếu tố cơ bản", "mahābhūtassa": "yếu tố cơ bản",
    "vipākābyākato": "không xác định về mặt đạo đức thuộc quả của nghiệp",
    "vipākābyākatāni": "không xác định về mặt đạo đức thuộc quả của nghiệp",
    "ahetukapaṭisandhikkhaṇe": "khoảnh khắc kết nối tái sinh không có gốc rễ",
    "āhārasamuṭṭhāne": "do dưỡng chất sinh ra", "utusamuṭṭhāne": "do thời tiết sinh ra",
    "bāhire": "thuộc phần bên ngoài",
    "vicikicchāsahagate": "có sự hoài nghi đi kèm", "uddhaccasahagate": "có sự xao động đi kèm",
    "vicikicchāsahagato": "có sự hoài nghi đi kèm", "uddhaccasahagato": "có sự xao động đi kèm",
    "pañcaviññāṇasahagataṃ": "có năm loại thức đi kèm",
    # ---- family B (pañhā frame «A làm điều kiện bằng điều kiện X cho B»)
    "paccayo": "làm điều kiện",               # Xpaccayena: map_sample_vi.condition_value «bằng điều kiện X»
    "dhammassa": "hiện tượng",
    # ārammaṇādhipati «chủ đạo theo đối tượng» / in a run «đối tượng, chủ đạo» = «đối tượng chủ đạo», sahajātādhipati,
    # ārammaṇapurejāta(ṃ), vatthupurejāta(ṃ): map_sample_vi.context7 (_SUB)
    "ārammaṇūpanissayo": "nương tựa mạnh mẽ theo đối tượng",
    "anantarūpanissayo": "nương tựa mạnh mẽ theo sự kế cận", "pakatūpanissayo": "nương tựa mạnh mẽ tự nhiên",
    "nānākkhaṇikā": "khác thời điểm",
    "kusalādhipati": "yếu tố chủ đạo thiện", "akusalādhipati": "yếu tố chủ đạo bất thiện",
    "vipākābyākatakiriyābyākatādhipati":
        "yếu tố chủ đạo không xác định về mặt đạo đức thuộc quả của nghiệp hay mang tính chức năng",
    # sub-kinds of kamma / vippayutta / atthi («– cùng sinh, sinh trước, sinh sau, dưỡng chất, năng lực»):
    # sahajātaṃ / sahajāto / sahajātā, purejātaṃ, pacchājātaṃ, pacchājātā, āhāraṃ, indriyaṃ: context101
    # ---- counts, series, notes
    "catuvīsakaṃ": "bộ hai mươi bốn",
    "anulomagaṇanā": "cách đếm theo chiều thuận", "paccanīyagaṇanā": "cách đếm theo chiều nghịch",
    "anulomapaccanīyagaṇanā": "cách đếm theo chiều thuận rồi nghịch",          # proposal (same frame)
    "paccanīyānulomagaṇanā": "cách đếm theo chiều nghịch rồi thuận",          # proposal (same frame)
    "paccanīyuddhāro": "phần trích xuất cho chiều nghịch",
    "vitthāretabbā": "nên được trình bày chi tiết", "vitthāretabbāni": "nên được trình bày chi tiết",
    "gaṇetabbāti": "nên đếm",
    "gaṇite": "khi đếm đến",                  # «nakamme gaṇite» «khi đếm đến trường hợp không do điều kiện nghiệp»
    "ṭhitena": "khi xuất phát từ",            # «nahetuyā ṭhitena» «khi xuất phát từ phần không do điều kiện gốc rễ»
    "avasesesu": "còn lại", "avasesāni": "còn lại",   # «ở những trường hợp còn lại», «Những thuật ngữ còn lại»
    "ekasadisāni": "đều giống nhau",          # «(imāni tīṇi mūlāni ekasadisāni)» «ba điểm khởi đầu này đều giống nhau»
    "paccayaṃ": "điều kiện",                  # «Ekekaṃ paccayaṃ mūlakaṃ kātūna» «Lấy từng điều kiện làm …»
    # kātabbaṃ / kātabbo: context101 («nên được làm», «Cakkaṃ kātabbaṃ» «Nên làm thành vòng xoay»)
}

# ============================================================================ PANHA101: the pañhā explanations
# 7-2-404 … 7-2-435 (ārammaṇa, adhipati, anantara, upanissaya, kamma, atthi …): values as the text writes them.
_ÑANA = {"iddhividha": "hiểu biết về các loại thần thông", "cetopariya": "hiểu biết bao quát tâm",
         "pubbenivāsānussati": "hiểu biết về sự nhớ lại các đời sống trước",
         "yathākammūpaga": "hiểu biết về các chúng sinh đi theo nghiệp của mình",
         "anāgataṃsa": "hiểu biết về phần tương lai"}
_ARUPA = {"ākāsānañcāyatana": "lĩnh vực không gian vô tận", "viññāṇañcāyatana": "lĩnh vực thức vô tận",
          "ākiñcaññāyatana": "lĩnh vực không có gì cả",
          "nevasaññānāsaññāyatana": "lĩnh vực không phải tri giác cũng không phải không tri giác"}
_ARUPA_KIND = {"kusal": "thiện", "vipāk": "quả của nghiệp", "kiriy": "mang tính chức năng"}
_KAMMA5 = {"mātughāti": "nghiệp giết mẹ", "pitughāti": "nghiệp giết cha",
           "arahantaghāti": "nghiệp giết bậc A-la-hán", "ruhiruppāda": "nghiệp làm chảy máu",
           "saṅghabheda": "nghiệp chia rẽ Tăng đoàn"}

PANHA101 = {
    # ---- ārammaṇa / adhipati / upanissaya: the dāna – sīla – uposatha narrative
    "dānaṃ": "bố thí",                        # dānaṃ datvā / dānaṃ deti «bố thí» (fused, as pi-1 cittassekaggatā)
    "datvā": "sau khi bố thí",                # the one «sau khi» of the list belongs to datvā (pi-6 dassetvā rule)
    "deti": "bố thí",
    "sīlaṃ": "giới hạnh", "sīlassa": "giới hạnh",
    "samādiyitvā": "thọ trì", "samādiyati": "thọ trì",
    "uposathakammaṃ": "ngày trai giới",       # uposathakammaṃ katvā / karoti «thực hành ngày trai giới»
    "paccavekkhati": "quán xét", "paccavekkhanti": "quán xét",
    "pubbe": "trước đây", "suciṇṇāni": "việc đã khéo làm",
    "assādeti": "thỏa thích", "abhinandati": "vui thích",
    "gotrabhu": "sự chuyển đổi dòng dõi", "gotrabhuṃ": "sự chuyển đổi dòng dõi",
    "gotrabhussa": "sự chuyển đổi dòng dõi",
    "vodānaṃ": "sự trong sạch", "vodānassa": "sự trong sạch",
    "puthujjanā": "người phàm phu", "anattato": "là cái không phải tự ngã",
    "vipassanti": "nhìn thấy rõ", "vipassati": "nhìn thấy rõ",
    "cetopariyañāṇena": "bằng hiểu biết bao quát tâm",   # instrumental «bằng» kept (as -paccayena)
    "kusalacittasamaṅgissa": "người có được tâm thiện", "akusalacittasamaṅgissa": "người có được tâm bất thiện",
    "vipākābyākatakiriyābyākatacittasamaṅgissa":
        "người có được tâm không xác định về mặt đạo đức thuộc quả của nghiệp hay mang tính chức năng",
    "parihīne": "khi" + GAP + "đã suy thoái",  # «Khi tầng thiền đã suy thoái» (locative absolute keeps «khi»)
    "niruddhe": "khi" + GAP + "đã chấm dứt",   # «khi hiện tượng thiện đã chấm dứt»
    "vippaṭisārissa": "người ân hận",
    "tadārammaṇatā": "theo cách lấy cùng đối tượng ấy",
    "kiriyassa": "mang tính chức năng",
    "āvajjanāya": "sự hướng đến", "āvajjanā": "sự hướng đến",
    "pahīne": "đã được dứt bỏ", "vikkhambhite": "đã bị đè nén", "samudāciṇṇe": "đã từng quen khởi lên",
    "phalaṃ": "thành quả",
    "cakkhuṃ": "mắt", "rūpe": "hình sắc",
    "dibbassa": "thiên", "dibbāya": "thiên", "cakkhussa": "nhãn", "cakkhunā": "nhãn",   # thiên nhãn (pi-5)
    "passati": "thấy", "passanti": "thấy",
    "sotadhātuyā": "yếu tố" + GAP + "nhĩ",    # dibbāya sotadhātuyā «yếu tố thiên nhĩ»
    "dibbasotadhātu": "yếu tố thiên nhĩ", "dibbacakkhu": "thiên nhãn",
    # ---- anantara / samanantara
    "vuṭṭhānassa": "sự xuất khỏi", "sekkhāya": "người còn đang tu học",
    "phalasamāpattiyā": "thành tựu thiền thuộc thành quả", "phalasamāpatti": "thành tựu thiền thuộc thành quả",
    "bhavaṅgaṃ": "dòng sống tiềm tàng",
    # ---- upanissaya (pakatūpanissaya)
    "upanissāya": "nương tựa vào",
    "karoti": "thực hành",                    # first rendering: «thực hành ngày trai giới» (context101)
    "uppādeti": "làm phát sinh", "uppādenti": "làm phát sinh",
    "uppādetvā": "sau khi làm cho" + GAP + "chảy",   # «sau khi làm cho máu của Như Lai chảy»
    "vipassanaṃ": "sự thấu suốt",
    "sutaṃ": "sự học hỏi", "sutassa": "sự học hỏi", "cāgaṃ": "sự xả bỏ", "cāgo": "sự xả bỏ",
    "cāgassa": "sự xả bỏ",
    "parikammaṃ": "công việc chuẩn bị",
    "paṭhamassa": "thứ nhất", "dutiyassa": "thứ hai", "tatiyassa": "thứ ba", "catutthassa": "thứ tư",
    "uppannaṃ": "đã sinh khởi",               # «thành tựu thiền đã sinh khởi» (anuppannaṃ «chưa sinh khởi»)
    "samāpajjati": "nhập vào", "samāpajjanti": "nhập vào",
    "atthappaṭisambhidāya": "hiểu biết thông suốt về ý nghĩa",
    "dhammappaṭisambhidāya": "hiểu biết thông suốt về các hiện tượng",
    "niruttippaṭisambhidāya": "hiểu biết thông suốt về cách diễn đạt",
    "paṭibhānappaṭisambhidāya": "hiểu biết thông suốt về tài ứng đáp",
    "ṭhānāṭhānakosallassa": "sự thông thạo về điều có thể xảy ra và điều không thể xảy ra",
    "gaṇhāti": "chấp giữ",                    # diṭṭhiṃ gaṇhāti «chấp giữ quan điểm»
    "dosassa": "sân hận", "mohassa": "si mê", "patthanāya": "sự mong ước",
    "attānaṃ": "chính mình", "ātāpeti": "làm khổ", "paritāpeti": "hành hạ",
    "pariyiṭṭhimūlakaṃ": "bắt nguồn từ sự tìm cầu", "paccanubhoti": "trải qua",
    "kāyikassa": "nơi thân",                  # kāyikassa sukhassa «sự dễ chịu nơi thân»
    "kiriyasamāpattiṃ": "thành tựu thiền mang tính chức năng",
    "pāṇaṃ": "sinh mạng", "hanati": "sát hại", "hantvā": "sau khi sát hại",
    "adinnaṃ": "của không được cho", "ādiyati": "lấy", "ādiyitvā": "sau khi lấy",
    "bhaṇati": "nói", "bhaṇitvā": "sau khi nói", "palapati": "nói",
    "pharusaṃ": "lời thô ác", "samphaṃ": "lời phù phiếm",   # as pisuṇaṃ «lời chia rẽ»
    "chindati": "đột nhập",                   # sandhiṃ chindati «đột nhập nhà»
    "harati": "cướp bóc",                     # nillopaṃ harati «cướp bóc» (fused)
    "ekāgārikaṃ": "cướp một ngôi nhà", "tiṭṭhati": "mai phục", "paradāraṃ": "vợ người khác",
    "gāmaghātaṃ": "cướp phá làng", "nigamaghātaṃ": "cướp phá thị trấn",
    "bhindati": "chia rẽ", "bhinditvā": "sau khi chia rẽ",
    "adinnādānassa": "việc lấy của không được cho", "adinnādānaṃ": "việc lấy của không được cho",
    "kāmesumicchācārassa": "hành vi sai trái trong các dục lạc",
    "kāmesumicchācāro": "hành vi sai trái trong các dục lạc",
    "musāvādassa": "việc nói dối", "musāvādo": "việc nói dối",
    "samphappalāpassa": "việc nói lời phù phiếm", "samphappalāpo": "việc nói lời phù phiếm",
    "byāpādassa": "ác ý", "byāpādo": "ác ý",
    "pisuṇavācā": "lời nói chia rẽ", "pharusavācā": "lời nói thô ác",
    "cakkaṃ": "vòng xoay", "bandhitabbaṃ": "nên kết thành",   # (Cakkaṃ bandhitabbaṃ.) «(Nên kết thành vòng xoay.)»
    "niyatamicchādiṭṭhiyā": "quan điểm sai lầm cố định", "niyatamicchādiṭṭhi": "quan điểm sai lầm cố định",
    "paṭighātatthāya": "nhằm hóa giải",
    "utu": "thời tiết", "utuṃ": "thời tiết", "bhojanaṃ": "thức ăn",
}
for _s, _v in _ÑANA.items():
    for _e in ("ñāṇassa", "ñāṇaṃ"):
        PANHA101[_s + _e] = _v
for _s, _v in _ARUPA.items():
    for _kk, _kv in _ARUPA_KIND.items():       # «hiện tượng thiện thuộc lĩnh vực …»: the adjective + its plane
        for _e in ("aṃ", "assa", "ā", "ānaṃ"):  # (kusalaṃ … = the adjective, sample rule; «hiện tượng» is frame)
            PANHA101[_s + _kk + _e] = f"{_kv} thuộc {_v}"
for _s, _v in _KAMMA5.items():
    PANHA101[_s + "kammaṃ"] = PANHA101[_s + "kammassa"] = _v


# ============================================================================ helpers and segment rules
def first_of(text, pairs):
    """The first-rendering rule (pi-5 coordinator): pairs = [(phrase that marks the rendering, value), …]; returns the
    value whose marking phrase stands first in the segment (None if none stands there)."""
    t = text.lower()
    best = None
    for mark, val in pairs:
        i = t.find(mark.lower())
        if i >= 0 and (best is None or i < best[0]):
            best = (i, val)
    return best[1] if best else None


_ADHI = {"citta": "tâm chủ đạo", "vīriya": "tinh tấn chủ đạo", "vīmaṃsā": "sự thẩm xét chủ đạo",
         "chanda": "ý muốn chủ đạo"}           # the four adhipati kinds as the ghaṭanā headings write them
_GH_KIND = {"sāmañña": "chung", "missaka": "hỗn hợp", "pakiṇṇaka": "hỗn tạp"}
_STEM_OF = dict({s: s for s in C}, het="hetu")   # «Hetādhipati»: hetu + adhipati (sandhi)


def _cond_seq(s):
    """'hetādhipati' -> ['hetu', 'adhipati']; 'indriya' -> ['indriya']; None if s is not a run of condition stems."""
    if not s:
        return []
    for st in sorted(_STEM_OF, key=len, reverse=True):
        tails = []
        if s.startswith(st):
            rest = s[len(st):]
            if st == "het":                    # hetu + adhipati = hetādhipati
                if rest.startswith("ādhipati"):
                    tails.append("a" + rest[1:])
            else:
                tails.append(rest)
        if st.endswith("a") and s.startswith(st[:-1] + "ā"):   # sandhi: indriya + adhipati = indriyādhipati
            tails.append("a" + s[len(st):])
        for r in tails:
            tail = _cond_seq(r)
            if tail is not None:
                return [_STEM_OF[st]] + tail
    return None


def _sa_fragment(k):
    """sa- + conditions (Sādhipati, Saindriya, Sajhāna, Sahetādhipati): the list of stems, or None."""
    if k.startswith("sādhipati"):
        return _cond_seq("adhipati" + k[len("sādhipati"):])
    if k.startswith("sa") and not any(k.startswith(x) for x in ("sahajāta", "sampayutta", "samanantara")):
        seq = _cond_seq(k[2:])
        return seq or None
    return None


def ghatana_value(kw, text=""):
    """ghaṭanā names (headings «Các kết hợp …», «Các» dropped) and their hyphen fragments:
    Xghaṭanā «kết hợp với điều kiện X» (map_sample_vi), Xsāmaññaghaṭanā «kết hợp chung với điều kiện X»,
    Xmissakaghaṭanā «kết hợp hỗn hợp với điều kiện X», Xpakiṇṇakaghaṭanā «kết hợp hỗn tạp với điều kiện X»,
    Pakiṇṇakaghaṭanā «kết hợp hỗn tạp», Sāmaññaghaṭanā «kết hợp chung», sa-Xghaṭanā «kết hợp có điều kiện X»,
    Cittādhipatighaṭanā «kết hợp với tâm chủ đạo» (vīriya / vīmaṃsā / chanda); fragments Sādhipati «có điều kiện chủ
    đạo», Saindriya «có điều kiện năng lực», Sahetādhipati «có điều kiện gốc rễ điều kiện chủ đạo» (comma dropped)."""
    k = lc(kw).lower()
    if k.endswith("ghaṭanā"):
        s = k[: -len("ghaṭanā")]
        if s == "":
            return "kết hợp"
        for kind, kv in _GH_KIND.items():
            if s.endswith(kind):
                pre = s[: -len(kind)]
                if pre == "":
                    return "kết hợp " + kv
                seq = _cond_seq(pre)
                if seq:
                    return f"kết hợp {kv} với " + " và ".join("điều kiện " + C[x] for x in seq)
        for a, av in _ADHI.items():
            if s == a[:-1] + "ādhipati":       # sandhi: citta + adhipati = cittādhipati, vīmaṃsā + …
                return "kết hợp với " + av
        seq = _sa_fragment(s)
        if seq:
            return "kết hợp có " + " ".join("điều kiện " + C[x] for x in seq)
        return None
    seq = _sa_fragment(k)
    if seq:
        return "có " + " ".join("điều kiện " + C[x] for x in seq)
    return None


def adhipati_value(kw, text=""):
    """X-ādhipati inside a ghaṭanā run «Trường hợp các điều kiện gốc rễ, chủ đạo, …» = «<X> chủ đạo» (comma dropped,
    as the sample's ārammaṇādhipati «đối tượng chủ đạo»): Hetādhipati gốc rễ chủ đạo, Indriyādhipati năng lực chủ đạo,
    Āhārādhipati dưỡng chất chủ đạo; the sub-kinds ārammaṇādhipati / sahajātādhipati stay with context7."""
    k = lc(kw).lower()
    if not k.endswith("ādhipati") or k in ("ārammaṇādhipati", "sahajātādhipati"):
        return None
    seq = _cond_seq(k)
    if seq and len(seq) >= 2:
        v = " ".join(C[x] for x in seq)
        return pick(text, v) or v
    return None


def _is_heading(text):
    return text.lstrip().startswith("#")


def _in_run(kw, pali):
    """True where the keyword stands in a hyphenated run of the Pāli («Hetu-sahajāta-…-avigatanti»)."""
    if not pali:
        return False
    k, p = re.escape(kw.lower()), pali.lower()
    return bool(re.search(r"-\s*" + k, p) or re.search(k + r"\s*-", p))


def run_member_value(kw, text, pali=None):
    """A bare condition stem (or its -nti form) inside a ghaṭanā run of the body: «các điều kiện» is said once, so the
    value is the bare name («Do các điều kiện gốc rễ, cùng sinh, nương tựa …»: nissaya «nương tựa»). Headings keep the
    whole conjunct «điều kiện X» (sample rule). Without the Pāli the run is recognised by «các điều kiện»."""
    p = S._split_condition(lc(kw).lower())
    if not p or p[2] not in ("bare", "nti") or p[0] or _is_heading(text):
        return None
    if not (_in_run(kw, pali) if pali else "các điều kiện" in text.lower()):
        return None
    return pick(text, C[p[1]])


def locative_value(kw, text, pali=None):
    """Count-line locative split from a separate «na» («na pacchājāte tīṇi» «trường hợp không do điều kiện sinh sau có
    ba»; «Na jhāne idaṃ nānākaraṇaṃ» «Ở phần không do điều kiện tầng thiền …»): the keyword is the positive word, the
    «không do» belongs to na (pi-6 coordinator), the case word «trường hợp» / «phần» stays: «trường hợp … điều kiện X»."""
    p = S._split_condition(lc(kw).lower())
    if not p or p[2] != "loc" or p[0]:
        return None
    c = C[p[1]]
    if present(f"trường hợp điều kiện {c}", text):
        return None                                   # the plain positive: map_sample_vi
    if pali:                                          # «na X» split, or a fragment of a fused naX (no free X)
        p, k = pali.lower(), re.escape(kw.lower())
        split = re.search(r"\bna[\s-]+" + k + r"(?!\w)", p)          # «na pacchājāte», «na-ārammaṇe»
        free = [mm for mm in re.finditer(r"(?<!\w)" + k + r"(?!\w)", p)
                if not re.search(r"\bna[\s-]+$", p[: mm.start()])]
        if not split and free:
            return None
    return pick(text, f"trường hợp{GAP}điều kiện {c}", f"phần{GAP}điều kiện {c}")


def condition_acc_value(kw, text, pali=None):
    """A positive condition accusative inside a bracketed note of the Pāli («(Vipākamūlake āsevanaṃ natthi.)» «(Trong
    chuỗi khởi đầu bằng điều kiện quả của nghiệp không có điều kiện thực hành.)»). Outside a note kammaṃ, maggaṃ,
    jhānaṃ … are ordinary nouns (nghiệp, con đường, tầng thiền), so the rule needs the Pāli."""
    k = lc(kw).lower()
    if not pali or not any(re.search(r"\b" + re.escape(k) + r"\b", n.lower()) for n in re.findall(r"\(([^)]*)\)", pali)):
        return None
    for st in sorted(C, key=len, reverse=True):
        if k == st + "ṃ":
            return pick(text, "điều kiện " + C[st])
    return None


_SUBKIND = {"purejātaṃ": "sinh trước", "pacchājātaṃ": "sinh sau", "āhāraṃ": "dưỡng chất", "indriyaṃ": "năng lực"}


def context101(kw, k, kws, text, pali=None):
    """Segment rules of the body frames (k: lower-cased first letter). None = no rule."""
    kl = k.lower()
    v = ghatana_value(kw, text)
    if v is not None:
        return v
    v = adhipati_value(kw, text)
    if v is not None:
        return v
    v = run_member_value(kw, text, pali)
    if v is not None:
        return v
    v = locative_value(kw, text, pali)
    if v is not None:
        return v
    if kl in ("sahajāto", "sahajātā", "sahajātaṃ"):      # Sahajātavāra «Cùng sinh với A …» / sub-kind «Cùng sinh –»
        return pick(text, "cùng sinh với", "cùng sinh") or "cùng sinh với"
    if kl in _SUBKIND:                                    # sub-kinds «– cùng sinh, sinh trước, sinh sau, …»
        return pick(text, _SUBKIND[kl])
    if kl == "pacchājātā":                                # «Các khối thiện sinh ra sau» / «Sinh sau –»
        return pick(text, "sinh ra sau", "sinh sau") or "sinh ra sau"
    if kl == "katvā":                                     # uposathakammaṃ katvā «thực hành» / garuṃ katvā «lấy … làm»
        return first_of(text, [("thực hành ngày trai giới", "thực hành"), ("lấy", "lấy" + GAP + "làm")])
    if kl == "karoti":
        return first_of(text, [("thực hành ngày trai giới", "thực hành")])
    if kl == "kātabbaṃ" or kl == "kātabbo":              # «nên được làm» / (Cakkaṃ kātabbaṃ) «Nên làm thành …»
        return pick(text, "nên làm thành", "nên được làm")
    if kl == "moho":                                      # «sự si mê có sự hoài nghi đi kèm» / list «… sân hận… si mê…»
        return pick(text, "sự si mê", "si mê")
    if kl == "rūpe":                                      # «các hình sắc» (pañhā lists); vật chất elsewhere
        return pick(text, "hình sắc", "vật chất")
    v = condition_acc_value(kw, text, pali)
    if v is not None:
        return v
    return None


def value101(kw, kws, text, pali=None, table=None):
    """table -> context101 -> FRAMES101 -> PANHA101 -> map_sample_vi.value7."""
    k = lc(kw)
    if table and k in table:
        return table[k]
    v = context101(kw, k, kws, text, pali)
    if v is not None:
        return v
    kl = k.lower()
    if kl in FRAMES101:
        return FRAMES101[kl]
    if kl in PANHA101:
        return PANHA101[kl]
    try:
        return S.value7(kw, kws, None, text)
    except KeyError:
        return None


# ============================================================================ this chapter
T101 = {}

# per-segment choices (read from the segments)
OVERRIDES = {
    # «paññaṃ upanissaya dānaṃ deti» (Pāli slip for upanissāya): the text «Nương tựa vào … trí tuệ»
    "7-2-423": {"upanissaya": "nương tựa vào"},
    # «Napurejātamūlake nahetuyā ṭhitena …» «khi xuất phát từ phần không do điều kiện gốc rễ»
    "7-2-386": {"nahetuyā": "phần không do điều kiện gốc rễ"},
    # «(Namagge idaṃ nānākaraṇaṃ.)» «(Ở phần không do điều kiện con đường, đây là sự khác biệt.)»
    "7-2-284": {"Namagge": "phần không do điều kiện con đường"},
}

# presence-check exceptions: (id, keyword) -> reason
ALLOWED = {}


def _sample_values():
    """{bid: [values in keyword order]} of the approved sample (lines 1-150, copied unchanged)."""
    out = {}
    for line in (HERE / f"{SAMPLE}.mapped.md").read_text(encoding="utf-8").splitlines():
        if line.strip():
            bid, rest = line.split("] ", 1)
            out[bid[1:]] = [p.split("=", 1)[1] for p in rest.split(", ")]
    return out


def resolver():
    vi, pi = read_vietnamese(PART), read_pali(PART)
    sample = _sample_values()
    pos = Counter()

    def resolve(bid, kw, kws):
        if bid in sample:                                 # lines 1-150: the approved sample, unchanged
            i = pos[bid]
            pos[bid] += 1
            return sample[bid][i]
        ov = OVERRIDES.get(bid, {})
        if kw in ov:
            return ov[kw]
        return value101(kw, kws, vi.get(bid, ""), pi.get(bid, ""), T101)
    return resolve


def build():
    n = build_part(PART, resolver())
    a = (HERE / f"{SAMPLE}.mapped.md").read_bytes()
    b = (HERE / f"{PART}.mapped.md").read_bytes()
    first = b"".join(b.splitlines(keepends=True)[:SAMPLE_N])
    assert first == a, "lines 1-150 differ from the sample"
    print(PART, "written", n, "lines; lines 1-150 = sample (byte for byte)")
    verify(PART, ALLOWED)


def dump(lo=SAMPLE_N, hi=10 ** 6, only_miss=False):
    vi, pi = read_vietnamese(PART), read_pali(PART)
    c, miss, where = Counter(), Counter(), {}
    for i, (bid, kws) in enumerate(read_keywords(PART)):
        if not lo <= i < hi:
            continue
        for kw in kws:
            v = OVERRIDES.get(bid, {}).get(kw) or value101(kw, kws, vi.get(bid, ""), pi.get(bid, ""), T101)
            v = v if v is not None else "???"
            c[(kw, v)] += 1
            where.setdefault((kw, v), []).append(bid)
            if v == "???" or (v != NDE and not present(v, vi.get(bid, ""))):
                miss[(kw, v)] += 1
    for (kw, v), n in sorted(c.items()):
        m = miss.get((kw, v), 0)
        if only_miss and not m:
            continue
        e = en(where[(kw, v)][0]).get(kw)
        print(f"{kw}={v}  [{n}] {where[(kw, v)][:3]}" + (f"  en:{e}" if e else "") + (f"  MISS {m}" if m else ""))
    print("distinct", len(c), "miss-pairs", len(miss), "miss-total", sum(miss.values()))


def show(bids, with_pali=False, only_miss=False):
    vi, pi = read_vietnamese(PART), read_pali(PART)
    kd = dict(read_keywords(PART))
    for bid in bids:
        kws = kd[bid]
        print(f"== [{bid}]")
        if with_pali:
            print(f"-- PI {pi.get(bid, '')}")
        print(f"-- VI {vi.get(bid, '')}")
        e = en(bid)
        out = []
        for kw in dict.fromkeys(kws):
            v = OVERRIDES.get(bid, {}).get(kw) or value101(kw, kws, vi.get(bid, ""), pi.get(bid, ""), T101)
            v = v if v is not None else "???"
            flag = "" if v != "???" and (v == NDE or present(v, vi.get(bid, ""))) else " <<MISS"
            if only_miss and not flag:
                continue
            out.append(f"{kw}={v} [{e.get(kw, '')}]{flag}")
        print("   " + " | ".join(out))


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[:1] == ["dump"]:
        dump(int(a[1]), int(a[2]), "miss" in a[3:])
    elif a[:1] == ["show"]:
        show([x for x in a[1:] if x not in ("pi", "miss")], "pi" in a, "miss" in a)
    elif not a:
        build()
