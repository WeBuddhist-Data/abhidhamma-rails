"""pi-7 (Paṭṭhāna) Pāli->Vietnamese keyword map, chapter 2-15-ajjhattattika (sets the ajjhatta triplet members).

usage: python -I -X utf8 -B map_2-15_vi.py                   (writes 2-15-ajjhattattika.mapped.md and verifies it)
       python -I -X utf8 -B map_2-15_vi.py dump [LO HI] [miss] (distinct keyword=value; writes nothing)
       python -I -X utf8 -B map_2-15_vi.py show BID … | range LO HI [pi] [miss]   (segments; writes nothing)
       python -I -X utf8 -B map_2-15_vi.py ctx "kw1|kw2" [N] [W]  (Pāli / Vietnamese line pairs; writes nothing)

Importing this module builds nothing. Resolver: OVERRIDES[bid][kw] -> value215(kw, kws, text, pali)
= map_2-14_vi.value214 (→ 2-13 … 2-01 → 1-05 … 1-01 chains) with T215.
"""
import importlib.util
import pathlib
import sys
from collections import Counter

sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import map_common_vi as M  # noqa: E402,F401
from map_common_vi import (NDE, build_part, en, present, read_keywords, read_pali,  # noqa: E402
                           read_vietnamese, verify)


def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, HERE / fn)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


M214 = _load("map_214", "map_2-14_vi.py")
M201 = M214.M201
M101 = M214.M101

PART = "2-15-ajjhattattika"

# ============================================================================ AJJHATTA215: the ajjhatta triplet members
# «hiện tượng ở nơi bản thân / ở bên ngoài bản thân / ở nơi bản thân và ở bên ngoài bản thân» (FORMULAS Ajjhattattikaṃ
# «bộ ba về những gì ở nơi bản thân», pi-1 bahiddhā «ở bên ngoài bản thân»): every case form; bahiddhā is indeclinable.
_ENDS = ("o", "ā", "aṃ", "e", "ānaṃ", "assa", "añca", "āni", "a", "ehi", "esu", "āya", "ena", "ānañca", "āyañca",
         "o ca", "assa ca")
AJJHATTA215 = {}
for _e in _ENDS:
    AJJHATTA215["ajjhatt" + _e] = "ở nơi bản thân"
AJJHATTA215["ajjhattādhipati"] = "yếu tố chủ đạo ở nơi bản thân"
AJJHATTA215["ajjhattacittasamaṅgissa"] = "người có được tâm ở nơi bản thân"
for _k in ("bahiddhā", "bahiddhā ca"):
    AJJHATTA215[_k] = "ở bên ngoài bản thân"
AJJHATTA215["ajjhattabahiddhā"] = "ở nơi bản thân và ở bên ngoài bản thân"

# ============================================================================ T215: this chapter's other words
T215 = dict(AJJHATTA215)
T215.update({
    "paro": "người khác",                        # «người khác nhìn thấy rõ …» (the chain's «một người» was other text)
    "cittasamaṅgissa": "người có được tâm",      # «bahiddhā cittasamaṅgissa» «của người có được tâm ở bên ngoài …»
    "ninnānākaraṇaṃ": "không có sự khác biệt",   # «(…, không có sự khác biệt)»
    "pañcāyatanāni": "năm lĩnh vực",              # «năm lĩnh vực và chỗ dựa nên được làm» (numeral inside the compound)
    "mātikāpadāni": "thuật ngữ của ma trận",      # «các thuật ngữ của ma trận» (mātikā «ma trận», pi-1)
    "anulomapadāni": "thuật ngữ của chiều thuận",  # «nên đếm các thuật ngữ của chiều thuận»
    "gaṇetabbāni": "nên đếm",
})

OVERRIDES = {}

ALLOWED = {}


def value215(kw, kws, text, pali=None, table=None):
    t = dict(T215)
    if table:
        t.update(table)
    return M214.value214(kw, kws, text, pali, t)


VALUE = value215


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
