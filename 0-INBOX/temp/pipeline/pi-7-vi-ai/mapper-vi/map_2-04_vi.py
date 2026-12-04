"""pi-7 (Paṭṭhāna) Pāli->Vietnamese keyword map, chapter 2-04-dassanenapahatabbahetukattika (sets the
dassanena-hetuka triplet members).

usage: python -I -X utf8 -B map_2-04_vi.py                   (writes 2-04-dassanenapahatabbahetukattika.mapped.md, verifies)
       python -I -X utf8 -B map_2-04_vi.py dump [LO HI] [miss] (distinct keyword=value; writes nothing)
       python -I -X utf8 -B map_2-04_vi.py show BID … | range LO HI [pi] [miss]   (segments; writes nothing)
       python -I -X utf8 -B map_2-04_vi.py ctx "kw1|kw2" [N] [W]  (Pāli / Vietnamese line pairs; writes nothing)

Importing this module builds nothing. Resolver: OVERRIDES[bid][kw] -> value204(kw, kws, text, pali)
= map_2-03_vi.value203 (→ 2-02 → 2-01 → 1-05 … 1-01 chains) with T204.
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


M203 = _load("map_203", "map_2-03_vi.py")
M202 = M203.M202
M201 = M203.M201
M101 = M203.M101

PART = "2-04-dassanenapahatabbahetukattika"

# ============================================================================ HETUKA204: the dassanena-hetuka members
# «hiện tượng có gốc rễ cần dứt bỏ bằng sự thấy chân lý / … bằng sự tu tập / không có gốc rễ nào cần dứt bỏ bằng sự
# thấy chân lý, cũng không có gốc rễ nào cần dứt bỏ bằng sự tu tập»: Dassanena / Bhāvanāya / nevadassanena /
# nabhāvanāya as 2-03; pahātabbahetuk- (every form) = «có gốc rễ cần dứt bỏ», after nevadassanena nabhāvanāya the text
# writes «không có gốc rễ nào cần dứt bỏ» → «có gốc rễ nào cần dứt bỏ» (the «không» is neva's). The keyword's first
# occurrence in the Pāli decides (`hetuka_value`).
_ENDS = ("o", "ā", "aṃ", "e", "ānaṃ", "assa", "añca", "āni", "a", "ehi", "esu", "āya", "ena", "ānañca", "āyañca")
_HETUKA_FORMS = {"pahātabbahetuk" + e for e in _ENDS}
HETUKA204 = {f: "có gốc rễ cần dứt bỏ" for f in _HETUKA_FORMS}
HETUKA204["pahātabbahetukacittasamaṅgissa"] = "người có được tâm có gốc rễ cần dứt bỏ"   # proposal (as 2-03)
HETUKA204["pahātabbahetukādhipati"] = "yếu tố chủ đạo có gốc rễ cần dứt bỏ"            # proposal

# ============================================================================ T204: this chapter's other words
T204 = dict(HETUKA204)
T204.update({
    # sahagata kinds of the explanation (as FRAMES101 vicikicchāsahagate / uddhaccasahagate)
    **{"vicikicchāsahagat" + e: "có sự hoài nghi đi kèm" for e in _ENDS},
    **{"uddhaccasahagat" + e: "có sự xao động đi kèm" for e in _ENDS},
    "dassanattikaṃ": "bộ ba về những gì cần dứt bỏ bằng sự thấy chân lý",   # «(như bộ ba về …)» (the 2-03 title)
    "atthipaccaye": "điều kiện hiện diện",        # «nên xem ở điều kiện hiện diện trong chiều thuận» (as hetupaccaye)
    "ārammaṇaupanissayā": "điều kiện đối tượng và điều kiện nương tựa mạnh mẽ",   # «(ở đây cũng có …)»
    "missagataṃ": "loại hỗn hợp", "missakapañhā": "câu hỏi hỗn hợp",
    "pāḷiyaṃ": "kinh văn",                        # «trong kinh văn» / «theo kinh văn»
    "gaṇanāya": "khi đếm",                        # «Khi đếm, nên xem xét kỹ rồi đếm.»
    "likhitā": "được ghi ra", "samenti": "khớp",  # «không được ghi ra», «không khớp về mặt câu chữ» (na = không)
    "byañjanena": "câu chữ",                      # «về mặt câu chữ» (the chain's «hình tướng» is another sense)
    "nissayavārasadisaṃ": "giống như mục về sự nương tựa",
    "paṭiccavārasadisaṃ": "giống như mục về sự tùy thuộc",   # as 2-01 paṭiccavārasadiso
    "pavattipaṭisandhi": "đời sống và sự kết nối tái sinh",  # «(đời sống và sự kết nối tái sinh)»
    "vuṭṭhānassapi": "sự xuất khỏi",              # «cả sự xuất khỏi lẫn sự hướng đến» (-pi «cả … lẫn» = frame)
})

OVERRIDES = {
    # «Khi đếm, nên xem xét kỹ rồi đếm» / «Người đếm nên xem xét kỹ rồi đếm»: upadhāretvā (no keyword) stands between
    "7-10-111": {"gaṇetabbaṃ": "nên … đếm"},
    # «(Ở đây cũng có cùng sinh, sinh trước …)»: the verb atthi «có», not the condition (the segment names the
    # condition «điều kiện hiện diện» only for atthipaccaye in the last note)
    "7-10-112": {"atthi": "có"},
}

ALLOWED = {}


def hetuka_value(kw, text, pali):
    kl = lc(kw).lower()
    if kl not in _HETUKA_FORMS or not pali:
        return None
    m = re.search(r"(\S+)\s+" + re.escape(kl) + r"(?!\w)", pali.lower())
    if m and m.group(1) == "nabhāvanāya":
        return pick(text, "có gốc rễ nào cần dứt bỏ")
    return pick(text, "có gốc rễ cần dứt bỏ")


def value204(kw, kws, text, pali=None, table=None):
    v = hetuka_value(kw, text, pali)
    if v is not None:
        return v
    if lc(kw).lower() == "mohañca":              # as 1-02 mohaṃ: «sự si mê» where written, else «si mê»
        return pick(text, "sự si mê", "si mê")
    t = dict(T204)
    if table:
        t.update(table)
    return M203.value203(kw, kws, text, pali, t)


VALUE = value204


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
