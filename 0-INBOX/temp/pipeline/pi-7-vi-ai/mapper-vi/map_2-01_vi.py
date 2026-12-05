"""pi-7 (Paṭṭhāna) Pāli->Vietnamese keyword map, chapter 2-01-vitakkattika (sets the vitakka triplet members).

usage: python -I -X utf8 -B map_2-01_vi.py                   (writes 2-01-vitakkattika.mapped.md and verifies it)
       python -I -X utf8 -B map_2-01_vi.py dump [LO HI] [miss] (distinct keyword=value; writes nothing)
       python -I -X utf8 -B map_2-01_vi.py show BID … | range LO HI [pi] [miss]   (segments; writes nothing)

Importing this module builds nothing. Resolver: OVERRIDES[bid][kw] -> value201(kw, kws, text, pali)
= map_1-05_vi.value105 (1-05 … 1-01 chains) with T201.
"""
import importlib.util
import pathlib
import re
import sys
from collections import Counter

sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import map_common_vi as M  # noqa: E402
from map_common_vi import (NDE, build_part, en, lc, pick, present, read_keywords, read_pali,  # noqa: E402
                           read_vietnamese, verify)


def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, HERE / fn)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


M105 = _load("map_105", "map_1-05_vi.py")
M101 = M105.M104.M101

PART = "2-01-vitakkattika"

# ============================================================================ VITAKKA201: the vitakka triplet members
# «hiện tượng có sự hướng tâm và sự duy trì tâm / không có sự hướng tâm, chỉ có sự duy trì tâm / không có sự hướng
# tâm cũng không có sự duy trì tâm»: the adjective in every case form (as the 1-02 … 1-05 members); the comma of
# «không có sự hướng tâm, chỉ có sự duy trì tâm» dropped (pi-1 avitakkavicāramattā dhammā). The members vitakka /
# vicāra alone («cho sự hướng tâm», «cùng với sự duy trì tâm») = the factor nouns «sự hướng tâm» / «sự duy trì tâm».
_STEMS = {
    "savitakkasavicār": "có sự hướng tâm và sự duy trì tâm",
    "avitakkavicāramatt": "không có sự hướng tâm chỉ có sự duy trì tâm",
    "avitakkaavicār": "không có sự hướng tâm cũng không có sự duy trì tâm",
}
_ENDS = ("o", "ā", "aṃ", "e", "ānaṃ", "assa", "añca", "āni", "a", "ehi", "esu", "āya", "ena")
VITAKKA201 = {}
for _s, _v in _STEMS.items():
    for _e in _ENDS:
        VITAKKA201[_s + _e] = _v
    VITAKKA201[_s + "ādhipati"] = "yếu tố chủ đạo " + _v
    VITAKKA201[_s + "acittasamaṅgissa"] = "người có được tâm " + _v
for _s, _v in (("vitakk", "sự hướng tâm"), ("vicār", "sự duy trì tâm")):
    for _e in ("o", "aṃ", "assa", "añca", "e", "ena"):
        VITAKKA201[_s + _e] = _v

# ============================================================================ T201: this chapter's other words
T201 = dict(VITAKKA201)
T201.update({
    # member compounds of the notes
    "avitakkavicāramattamūlakā": "khởi đầu bằng hiện tượng không có sự hướng tâm chỉ có sự duy trì tâm",
    "vicākānaṃ": "quả của nghiệp",               # Pāli slip for vipākānaṃ («các khối là quả của nghiệp …», 7-7-114)
    # heading «Natthi-vigatāvigatapaccayā» extracted unsplit: the whole heading, comma dropped
    "natthivigatāvigatapaccayā": "điều kiện vắng mặt điều kiện đã mất đi và điều kiện chưa mất đi",
    "naanantarampi": "phần không do điều kiện kế cận",   # «Cả phần không do điều kiện kế cận …» (-pi «cả» = frame)
    # pañhā explanation words
    "anulomañca": "sự thuận theo",               # «Sự thuận theo và sự hướng tâm … cho sự chuyển đổi dòng dõi»
    "vodānañca": "sự trong sạch", "bhavaṅgañca": "dòng sống tiềm tàng", "cuticittañca": "tâm lúc chết",
    "purimo": "trước", "pacchimassa": "sau",      # as purimā / pacchimānaṃ («sự hướng tâm trước, trước nữa … sau»)
    "pañcannaṃ": "năm",                           # pañcannaṃ viññāṇānaṃ «cho năm loại thức» (viññāṇānaṃ «loại thức»)
    # notes
    "paṭiccavārasadiso": "giống như mục về sự tùy thuộc", "paṭiccavārasadisā": "giống như mục về sự tùy thuộc",
    "paripuṇṇā": "đầy đủ",                        # as paripuṇṇaṃ
    "paṭhamaudāharaṇe": "ví dụ đầu tiên",         # «trong ví dụ đầu tiên» (locative «trong» = frame)
    "sattasu": "bảy",                             # sattasu ṭhānesu «ở bảy chỗ»
    "uddharitabbā": "cần nêu ra",
    "suddhikaṃ": "phần đơn thuần",                # «như trường hợp cõi không hình sắc ở phần đơn thuần»
    "vibhajitabbaṃ": "nên được phân tích", "vibhajitabbā": "nên được phân tích",   # as vibhajitabbāni
    "vīsatipaccayā": "hai mươi điều kiện",        # «hai mươi điều kiện còn lại»
    "āgacchati": "xuất hiện",                     # «Chỗ nào hiện tượng … xuất hiện»
    "anumajjantena": "theo sát",                  # «nên đếm theo sát các thuật ngữ này»
    "dassetabbo": "nên chỉ ra", "dīpetabbā": "nên được chỉ ra",
    "gacchantena": "khi đi",                      # «khi đi cùng với quả của nghiệp» (participle keeps «khi»)
    # count numerals
    "aṭṭhavīsa": "hai mươi tám", "catuttiṃsa": "ba mươi bốn", "ekūnatiṃsa": "hai mươi chín",
    "pañcatiṃsa": "ba mươi lăm", "sattatiṃsa": "ba mươi bảy", "sattavīsa": "hai mươi bảy", "tettiṃsa": "ba mươi ba",
})

OVERRIDES = {}

ALLOWED = {}


def value201(kw, kws, text, pali=None, table=None):
    if lc(kw).lower() == "doso":                  # as 1-02 dosaṃ: «sự sân hận» where written, else «sân hận»
        return pick(text, "sự sân hận", "sân hận")
    if kw == "rūpaṃ" and not present("vật chất", text):   # «dibbena cakkhunā rūpaṃ passati» «Thấy hình sắc bằng
        return pick(text, "hình sắc")             # thiên nhãn» where the segment has no «vật chất» (1-0x unchanged)
    t = dict(T201)
    if table:
        t.update(table)
    return M105.value105(kw, kws, text, pali, t)


VALUE = value201


def resolver():
    vi, pi = read_vietnamese(PART), read_pali(PART)

    def resolve(bid, kw, kws):
        ov = OVERRIDES.get(bid, {})
        if kw in ov:
            return ov[kw]
        return VALUE(kw, kws, vi.get(bid, ""), pi.get(bid, ""))
    return resolve


def build():
    n = build_part(PART, resolver())
    print(PART, "written", n, "lines")
    verify(PART, ALLOWED)


def dump(lo=0, hi=10 ** 6, only_miss=False):
    vi = read_vietnamese(PART)
    res = resolver()
    c, miss, where = Counter(), Counter(), {}
    for i, (bid, kws) in enumerate(read_keywords(PART)):
        if not lo <= i < hi:
            continue
        for kw in kws:
            v = res(bid, kw, kws)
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
    res = resolver()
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
            v = res(bid, kw, kws)
            v = v if v is not None else "???"
            flag = "" if v != "???" and (v == NDE or present(v, vi.get(bid, ""))) else " <<MISS"
            if only_miss and not flag:
                continue
            out.append(f"{kw}={v} [{e.get(kw, '')}]{flag}")
        print("   " + " | ".join(out))


def ctx(kws, n=1, w=250, part=None):
    """Pāli / Vietnamese line pairs around the first n occurrences of each keyword (read-only)."""
    import re
    part = part or PART
    vi, pi = read_vietnamese(part), read_pali(part)
    for kw in kws:
        c = 0
        for bid, kl in read_keywords(part):
            if kw not in kl:
                continue
            for a, b in zip(pi.get(bid, "").split("\n"), vi.get(bid, "").split("\n")):
                m = re.search(r"(?<!\w)" + re.escape(kw) + r"(?!\w)", a)
                if m:
                    j = int(m.start() / max(1, len(a)) * len(b))
                    print(f"[{bid}] {kw}\n PI {a[max(0, m.start() - w):m.start() + w]}\n"
                          f" VI {b[max(0, j - w - 100):j + w + 100]}")
                    c += 1
                    break
            if c >= n:
                break


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[:1] == ["ctx"]:
        ctx(a[1].split("|"), *(int(x) for x in a[2:4]))
    elif a[:1] == ["dump"]:
        nums = [int(x) for x in a[1:] if x.isdigit()]
        dump(*(nums or [0, 10 ** 6]), only_miss="miss" in a)
    elif a[:1] == ["show"]:
        b = [x for x in a[1:] if x not in ("pi", "miss")]
        if b[:1] == ["range"]:
            b = [bid for bid, _ in read_keywords(PART)][int(b[1]):int(b[2])]
        show(b, "pi" in a, "miss" in a)
    elif not a:
        build()
