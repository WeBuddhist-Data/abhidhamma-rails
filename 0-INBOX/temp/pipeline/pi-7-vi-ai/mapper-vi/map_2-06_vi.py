"""pi-7 (Paṭṭhāna) Pāli->Vietnamese keyword map, chapter 2-06-sekkhattika (sets the sekkha triplet members).

usage: python -I -X utf8 -B map_2-06_vi.py                   (writes 2-06-sekkhattika.mapped.md and verifies it)
       python -I -X utf8 -B map_2-06_vi.py dump [LO HI] [miss] (distinct keyword=value; writes nothing)
       python -I -X utf8 -B map_2-06_vi.py show BID … | range LO HI [pi] [miss]   (segments; writes nothing)
       python -I -X utf8 -B map_2-06_vi.py ctx "kw1|kw2" [N] [W]  (Pāli / Vietnamese line pairs; writes nothing)

Importing this module builds nothing. Resolver: OVERRIDES[bid][kw] -> value206(kw, kws, text, pali)
= map_2-05_vi.value205 (→ 2-04 → 2-03 → 2-02 → 2-01 → 1-05 … 1-01 chains) with T206.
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


M205 = _load("map_205", "map_2-05_vi.py")
M201 = M205.M201
M101 = M205.M101

PART = "2-06-sekkhattika"

# ============================================================================ SEKKHA206: the sekkha triplet members
# «hiện tượng thuộc về người còn đang tu học / thuộc về người đã hoàn tất tu học / không thuộc về người còn đang tu học
# cũng không thuộc về người đã hoàn tất tu học» (pi-1 MATRIX). The category adjective in its singular forms; the
# persons of the pañhā (sekkhā / sekkhānaṃ / sekkhāya «những người còn đang tu học», 1-01 / 1-03) are not touched: the
# member value is taken only where the segment has it (`sekkha_value`).
_STEMS = {
    "sekkh": "thuộc về người còn đang tu học",
    "asekkh": "thuộc về người đã hoàn tất tu học",
    "nevasekkhanāsekkh": "không thuộc về người còn đang tu học cũng không thuộc về người đã hoàn tất tu học",
}
_ENDS = ("o", "aṃ", "assa", "e", "añca", "ena", "ehi", "esu", "o ca", "assa ca")
SEKKHA206 = {}
for _s, _v in _STEMS.items():
    for _e in _ENDS:
        SEKKHA206[_s + _e] = _v
    SEKKHA206[_s + "acittasamaṅgissa"] = "người có được tâm " + _v     # proposals (as 1-01 kusalacittasamaṅgissa)
    SEKKHA206[_s + "ādhipati"] = "yếu tố chủ đạo " + _v

# ============================================================================ T206: this chapter's other words
T206 = {
    "maggapaccaya": "do điều kiện con đường",   # Pāli slip for maggapaccayā in the chain «…pe… maggapaccaya…» (7-12-5)
}

OVERRIDES = {}

ALLOWED = {}


def sekkha_value(kw, text):
    v = SEKKHA206.get(lc(kw).lower()) or SEKKHA206.get(kw)
    return pick(text, v) if v else None


def value206(kw, kws, text, pali=None, table=None):
    v = sekkha_value(kw, text)
    if v is not None:
        return v
    t = dict(T206)
    if table:
        t.update(table)
    return M205.value205(kw, kws, text, pali, t)


VALUE = value206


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
