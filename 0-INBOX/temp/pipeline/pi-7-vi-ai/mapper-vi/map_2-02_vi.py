"""pi-7 (Paṭṭhāna) Pāli->Vietnamese keyword map, chapter 2-02-pitittika (sets the pīti triplet members).

usage: python -I -X utf8 -B map_2-02_vi.py                   (writes 2-02-pitittika.mapped.md and verifies it)
       python -I -X utf8 -B map_2-02_vi.py dump [LO HI] [miss] (distinct keyword=value; writes nothing)
       python -I -X utf8 -B map_2-02_vi.py show BID … | range LO HI [pi] [miss]   (segments; writes nothing)
       python -I -X utf8 -B map_2-02_vi.py ctx "kw1|kw2" [N] [W]  (Pāli / Vietnamese line pairs; writes nothing)

Importing this module builds nothing. Resolver: OVERRIDES[bid][kw] -> value202(kw, kws, text, pali)
= map_2-01_vi.value201 (→ 1-05 … 1-01 chains) with T202.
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


M201 = _load("map_201", "map_2-01_vi.py")
M101 = M201.M101

PART = "2-02-pitittika"

# ============================================================================ PITI202: the pīti triplet members
# «hiện tượng có sự hân hoan đi kèm / có hạnh phúc đi kèm / có sự bình thản đi kèm»: the adjective in every case form
# (as the 1-02 … 2-01 members). The translation writes the triplet member sukhasahagata «có hạnh phúc đi kèm» (pi-1
# sukha «hạnh phúc»), but «có sự dễ chịu đi kèm» for the bodily consciousness «sukhasahagataṃ kāyaviññāṇaṃ» «thức qua
# thân có sự dễ chịu đi kèm» (as 1-02): the keyword's first occurrence in the Pāli decides (`sukha_value`).
_STEMS = {
    "pītisahagat": "có sự hân hoan đi kèm",
    "sukhasahagat": "có hạnh phúc đi kèm",
    "upekkhāsahagat": "có sự bình thản đi kèm",
}
_ENDS = ("o", "ā", "aṃ", "e", "ānaṃ", "assa", "añca", "āni", "a", "ehi", "esu", "āya", "ena", "ānañca", "āyañca")
PITI202 = {}
for _s, _v in _STEMS.items():
    for _e in _ENDS:
        PITI202[_s + _e] = _v
    PITI202[_s + "ādhipati"] = "yếu tố chủ đạo " + _v
    PITI202[_s + "acittasamaṅgissa"] = "người có được tâm " + _v

# ============================================================================ T202: this chapter's other words
T202 = dict(PITI202)
T202.update({
    "kiriyamanoviññāṇadhātuyā": "yếu tố ý thức mang tính chức năng",
    "vipākamanoviññāṇadhātuyā": "yếu tố ý thức là quả của nghiệp",   # as 1-02 vipākamanodhātuyā (inner «là» kept)
    "gamanāni": "hướng đi",                       # «(Và chính những hướng đi ấy nên được xác định.)»
    "niyāmetabbaṃ": "nên được xác định", "niyāmetabbāni": "nên được xác định",
    "gaṇanāni": "cách đếm",                       # as gaṇanā («cả bốn cách đếm»)
    "kātabbāni": "nên được làm",                  # as kātabbaṃ / kātabbā
    "hetupaccaye": "điều kiện gốc rễ",            # «Như ở điều kiện gốc rễ trong mục về sự tùy thuộc» (no «trường hợp»)
})

# words whose Vietnamese differs by segment: the form the segment has (first in the list that is present)
_PICK = {
    "anulomaṃ": ("sự thuận theo",),               # pañhā «Sự thuận theo … cho sự chuyển đổi dòng dõi» (2-01 Anulomañca);
                                                  # the mode «chiều thuận» stays with the chain
    "anumajjantena": ("theo sát", "rà soát lần lượt"),   # 2-01 «theo sát»; «trong khi rà soát lần lượt phần …»
    "dīpetabbo": ("nên chỉ ra", "nên được chỉ ra"),       # as 2-01 dassetabbo
    "gacchati": ("đi lại", "đi đến"),             # paradāraṃ gacchati «đi lại với vợ người khác»
    "passitvā": ("sau khi thấy", "sau khi xem xét"),     # «Nên được làm sau khi xem xét phương pháp …»
}

OVERRIDES = {}

ALLOWED = {}


def sukha_value(kw, text, pali):
    """sukhasahagat- before kāyaviññāṇ- («thức qua thân có sự dễ chịu đi kèm») = «có sự dễ chịu đi kèm»; the triplet
    member elsewhere «có hạnh phúc đi kèm». The keyword's first occurrence in the Pāli decides."""
    kl = lc(kw).lower()
    if not kl.startswith("sukhasahagat") or not pali:
        return None
    m = re.search(r"(?<!\w)" + re.escape(kl) + r"\s+(\S+)", pali.lower())
    if m and m.group(1).startswith("kāyaviññāṇ"):
        return pick(text, "có sự dễ chịu đi kèm")
    return None


_VARA = {"paṭicca": "mục về sự tùy thuộc", "sahajāta": "mục về sự cùng sinh", "paccaya": "mục về sự làm điều kiện",
         "nissaya": "mục về sự nương tựa", "saṃsaṭṭha": "mục về sự hòa lẫn", "sampayutta": "mục về sự gắn liền"}


def vara_fragment_value(kw, text, pali):
    """A vāra name cut at a hyphen out of a heading «Sahajāta-paccaya-nissaya-saṃsaṭṭha-sampayuttavāro» «Mục về sự cùng
    sinh, mục về sự làm điều kiện, …» = the whole Vietnamese phrase (coordinator rule; as 1-05's override)."""
    kl = lc(kw).lower()
    if kl not in _VARA or not pali or not text.lstrip().startswith("#"):
        return None
    if re.search(r"(?<![\w-])" + re.escape(kw) + r"-[\w-]*vār", pali, re.I) or \
            re.search(r"-" + re.escape(kw) + r"-[\w-]*vār", pali, re.I):
        return pick(text, _VARA[kl])
    return None


def value202(kw, kws, text, pali=None, table=None):
    for f in (sukha_value, vara_fragment_value):
        v = f(kw, text, pali)
        if v is not None:
            return v
    kl = lc(kw).lower()
    if kl in _PICK:
        v = pick(text, *_PICK[kl])
        if v:
            return v
    t = dict(T202)
    if table:
        t.update(table)
    return M201.value201(kw, kws, text, pali, t)


VALUE = value202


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
