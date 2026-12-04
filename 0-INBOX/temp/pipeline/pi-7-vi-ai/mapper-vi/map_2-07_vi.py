"""pi-7 (Paṭṭhāna) Pāli->Vietnamese keyword map, chapter 2-07-parittattika (sets the paritta triplet members).

usage: python -I -X utf8 -B map_2-07_vi.py                   (writes 2-07-parittattika.mapped.md and verifies it)
       python -I -X utf8 -B map_2-07_vi.py dump [LO HI] [miss] (distinct keyword=value; writes nothing)
       python -I -X utf8 -B map_2-07_vi.py show BID … | range LO HI [pi] [miss]   (segments; writes nothing)
       python -I -X utf8 -B map_2-07_vi.py ctx "kw1|kw2" [N] [W]  (Pāli / Vietnamese line pairs; writes nothing)

Importing this module builds nothing. Resolver: OVERRIDES[bid][kw] -> value207(kw, kws, text, pali)
= map_2-06_vi.value206 (→ 2-05 … 2-01 → 1-05 … 1-01 chains) with T207.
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


M206 = _load("map_206", "map_2-06_vi.py")
M201 = M206.M201
M101 = M206.M101

PART = "2-07-parittattika"

# ============================================================================ PARITTA207: the paritta triplet members
# «hiện tượng hạn hẹp / rộng lớn / không thể đo lường» (pi-1 MATRIX): the adjective in every case form.
_STEMS = {"paritt": "hạn hẹp", "mahaggat": "rộng lớn", "appamāṇ": "không thể đo lường"}
_ENDS = ("o", "ā", "aṃ", "e", "ānaṃ", "assa", "añca", "āni", "a", "ehi", "esu", "āya", "ena", "ānañca", "āyañca",
         "o ca", "assa ca")
PARITTA207 = {}
for _s, _v in _STEMS.items():
    for _e in _ENDS:
        PARITTA207[_s + _e] = _v
    PARITTA207[_s + "ādhipati"] = "yếu tố chủ đạo " + _v
    PARITTA207[_s + "acittasamaṅgissa"] = "người có được tâm " + _v

# ============================================================================ T207: this chapter's other words
T207 = dict(PARITTA207)
T207.update({
    # «quán xét thiên nhãn, quán xét yếu tố thiên nhĩ» (as PANHA101 dibbassa «thiên», cakkhussa «nhãn», sotadhātuyā)
    "dibbaṃ": "thiên", "sotadhātuṃ": "yếu tố … nhĩ",
    "phalasamāpattiṃ": "thành tựu thiền thuộc thành quả",   # as phalasamāpattiyā
    "uposathaṃ": "ngày trai giới",                # as uposathakammaṃ («thực hành ngày trai giới»; «… ngày trai giới…»)
    "niddisitabbaṃ": "nên được chỉ rõ",           # «nên được chỉ rõ là quả của nghiệp»
    "tasseva": "chính điều ấy",                   # «làm điều kiện … cho chính điều ấy»
})

OVERRIDES = {}

ALLOWED = {}


def cakkhum_value(kw, text, pali):
    """cakkhuṃ in «dibbaṃ cakkhuṃ» «thiên nhãn» = «nhãn» (as cakkhussa / cakkhunā), else the chain's «mắt»; the
    keyword's first occurrence in the Pāli decides."""
    if lc(kw).lower() != "cakkhuṃ" or not pali:
        return None
    m = re.search(r"(\S+)\s+" + re.escape(kw) + r"(?!\w)", pali)
    if m and m.group(1).lower() == "dibbaṃ":
        return pick(text, "nhãn")
    return None


def value207(kw, kws, text, pali=None, table=None):
    v = cakkhum_value(kw, text, pali)
    if v is not None:
        return v
    t = dict(T207)
    if table:
        t.update(table)
    return M206.value206(kw, kws, text, pali, t)


VALUE = value207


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
                where.setdefault(("MISS", kw, v), []).append(bid)
    for (kw, v), n in sorted(c.items()):
        m = miss.get((kw, v), 0)
        if only_miss and not m:
            continue
        e = en(where[(kw, v)][0]).get(kw)
        mw = where.get(("MISS", kw, v), [])[:3]
        print(f"{kw}={v}  [{n}] {where[(kw, v)][:3]}" + (f"  en:{e}" if e else "") + (f"  MISS {m} {mw}" if m else ""))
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


def ctx(kws, n=1, w=250):
    M201.ctx(kws, n, w, PART)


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
