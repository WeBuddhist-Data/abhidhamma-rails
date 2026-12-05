"""pi-7 (Paṭṭhāna) Pāli->Vietnamese keyword map, chapter 1-03-vipakattika.

usage: python -I -X utf8 -B map_1-03_vi.py                   (writes 1-03-vipakattika.mapped.md and verifies it)
       python -I -X utf8 -B map_1-03_vi.py dump [LO HI] [miss] (distinct keyword=value; writes nothing)
       python -I -X utf8 -B map_1-03_vi.py show BID … | range LO HI [pi] [miss]   (segments; writes nothing)

Importing this module builds nothing. Resolver: OVERRIDES[bid][kw] -> value103(kw, kws, text, pali)
= map_1-02_vi.value102 (sampayutta rule, dosaṃ / mohaṃ, T102, map_1-01_vi.value101) with T103.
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


M102 = _load("map_102", "map_1-02_vi.py")
M101 = M102.M101

PART = "1-03-vipakattika"

# ============================================================================ VIPAKA103: the vipāka triplet members
# «hiện tượng là quả của nghiệp / có khả năng sinh ra quả / không phải là quả của nghiệp cũng không có khả năng sinh
# ra quả». The members are the adjectives (pi-2), every case form the same; the head «hiện tượng» is dhammaṃ / dhammo
# where the Pāli has it, and inside the -dhammadhamma compounds it is not part of the value (as kusalaṃ «thiện»; the
# explanation writes «một khối có khả năng sinh ra quả»). The bare vipāk- forms (vipāko, vipākaṃ, vipākā …) stay with
# FORMULAS «quả của nghiệp» («là» dropped), so the count-line locative vipāke keeps «trường hợp điều kiện quả của nghiệp».
_VIPAKA_STEMS = {"vipākadhammadhamm": "có khả năng sinh ra quả",
                 "nevavipākanavipākadhammadhamm": "không phải là quả của nghiệp cũng không có khả năng sinh ra quả"}
_ENDS = ("o", "ā", "aṃ", "e", "ānaṃ", "assa", "añca", "āni", "a", "ehi", "esu", "āya", "o ca", "ā ca", "e ca")
VIPAKA103 = {"vipākañca": "quả của nghiệp", "vipākoca": "quả của nghiệp"}
for _s, _v in _VIPAKA_STEMS.items():
    for _e in _ENDS:
        VIPAKA103[_s + _e] = _v
# compounds with a member (Vietnamese order as the text writes it)
VIPAKA103.update({
    "vipākadhammadhammacittasamaṅgissa": "người có được tâm có khả năng sinh ra quả",
    "vipākadhammadhammādhipati": "yếu tố chủ đạo có khả năng sinh ra quả",
    "vipākādhipati": "yếu tố chủ đạo là quả của nghiệp",
})

# ============================================================================ T103: this chapter's other words
T103 = dict(VIPAKA103)
T103.update({
    "vigatāvigatapaccayā": "điều kiện đã mất đi và điều kiện chưa mất đi",   # heading «Natthi-vigatāvigatapaccayā»
    "asammohantena": "không nhầm lẫn",            # «lối tụng đọc cho người không nhầm lẫn» (as asammuyhantena)
    "sajjhāyamaggo": "lối tụng đọc",              # «Đây là lối tụng đọc …» (as sajjhāyamaggena «theo lối tụng đọc»)
    "vibhajitabbāni": "nên được phân tích",       # «(Tất cả các thuật ngữ nên được phân tích.)»
    "kātabbā": "nên được làm",                    # «(Sự kết nối tái sinh cũng nên được làm cho …)»
    "cittasamuṭṭhānānañca": "do tâm sinh ra",
    "cakkhuviññāṇasahagataṃ": "có thức qua mắt đi kèm", "cakkhuviññāṇasahagatānaṃ": "có thức qua mắt đi kèm",
    "cakkhuviññāṇasahagato": "có thức qua mắt đi kèm",
    "kāyaviññāṇasahagatānaṃ": "có thức qua thân đi kèm", "kāyaviññāṇasahagato": "có thức qua thân đi kèm",
    "jhānaṅgā": "chi phần của tầng thiền",        # as jhānaṅgāni (FORMULAS)
    "cakkhāyatanañca": "lĩnh vực mắt",
    "rūpajīvitindriyañca": "năng lực sống thuộc vật chất",
    "assādenti": "thỏa thích", "abhinandanti": "vui thích",   # plural of assādeti / abhinandati (1-01)
    "pañcaviññāṇaṃ": "năm loại thức",             # «Năm loại thức làm điều kiện …» (the keyword carries its numeral)
    "viññāṇānaṃ": "loại thức",                    # pañcannaṃ viññāṇānaṃ «cho năm loại thức» (numeral = pañcannaṃ)
    "sekkhānaṃ": "người còn đang tu học",         # «của những người còn đang tu học» («những» dropped)
})

OVERRIDES = {
    # «(Natthi-vigataṃ anantarasadisaṃ …)» «(Điều kiện vắng mặt và điều kiện đã mất đi giống như …)»: the text names
    # both conditions in full (not a run with «các điều kiện» said once)
    "7-4-119": {"Natthi": "điều kiện vắng mặt"},
}

ALLOWED = {}


def dukkham_value(kw, text, pali):
    """dukkhaṃ in «pariyiṭṭhimūlakaṃ dukkhaṃ paccanubhoti» «trải qua khổ đau bắt nguồn từ sự tìm cầu» = «khổ đau» (the
    first occurrence decides; the feeling «khó chịu» elsewhere stays with the chain)."""
    if lc(kw).lower() != "dukkhaṃ" or not pali:
        return None
    m = re.search(r"(\S+)\s+dukkhaṃ(?!\w)", pali.lower())
    if m and m.group(1) == "pariyiṭṭhimūlakaṃ":
        return pick(text, "khổ đau")
    return None


def value103(kw, kws, text, pali=None, table=None):
    v = dukkham_value(kw, text, pali)
    if v is not None:
        return v
    t = dict(T103)
    if table:
        t.update(table)
    return M102.value102(kw, kws, text, pali, t)


def resolver():
    vi, pi = read_vietnamese(PART), read_pali(PART)

    def resolve(bid, kw, kws):
        ov = OVERRIDES.get(bid, {})
        if kw in ov:
            return ov[kw]
        return value103(kw, kws, vi.get(bid, ""), pi.get(bid, ""))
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


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[:1] == ["dump"]:
        nums = [int(x) for x in a[1:] if x.isdigit()]
        dump(*(nums or [0, 10 ** 6]), only_miss="miss" in a)
    elif a[:1] == ["show"]:
        b = [x for x in a[1:] if x not in ("pi", "miss")]
        if b[:1] == ["range"]:
            b = [bid for bid, _ in read_keywords(PART)][int(b[1]):int(b[2])]
        show(b, "pi" in a, "miss" in a)
    elif not a:
        build()
