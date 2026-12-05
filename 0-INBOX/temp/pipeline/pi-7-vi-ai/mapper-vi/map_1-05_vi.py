"""pi-7 (Paṭṭhāna) Pāli->Vietnamese keyword map, chapter 1-05-sankilitthattika.

usage: python -I -X utf8 -B map_1-05_vi.py                   (writes 1-05-sankilitthattika.mapped.md and verifies it)
       python -I -X utf8 -B map_1-05_vi.py dump [LO HI] [miss] (distinct keyword=value; writes nothing)
       python -I -X utf8 -B map_1-05_vi.py show BID … | range LO HI [pi] [miss]   (segments; writes nothing)

Importing this module builds nothing. Resolver: OVERRIDES[bid][kw] -> value105(kw, kws, text, pali)
= map_1-04_vi.value104 (kāyika / adhipati rules, T104, 1-03, 1-02, 1-01 chains) with T105.
"""
import importlib.util
import pathlib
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


M104 = _load("map_104", "map_1-04_vi.py")

PART = "1-05-sankilitthattika"

# ============================================================================ SANKILITTHA105: the saṃkiliṭṭha members
# «hiện tượng bị phiền não làm vẩn đục và là đối tượng của phiền não / không bị phiền não làm vẩn đục nhưng là đối
# tượng của phiền não / không bị phiền não làm vẩn đục và không phải là đối tượng của phiền não»: the adjective in every
# case form (as the 1-03 / 1-04 members); compounds with -ādhipati / -cittasamaṅgissa in the Vietnamese order.
_SANK_STEMS = {
    "saṃkiliṭṭhasaṃkilesik": "bị phiền não làm vẩn đục và là đối tượng của phiền não",
    "asaṃkiliṭṭhasaṃkilesik": "không bị phiền não làm vẩn đục nhưng là đối tượng của phiền não",
    "asaṃkiliṭṭhaasaṃkilesik": "không bị phiền não làm vẩn đục và không phải là đối tượng của phiền não",
}
_ENDS = ("o", "ā", "aṃ", "e", "ānaṃ", "assa", "añca", "āni", "a", "ehi", "esu", "āya")
SANKILITTHA105 = {}
for _s, _v in _SANK_STEMS.items():
    for _e in _ENDS:
        SANKILITTHA105[_s + _e] = _v
    SANKILITTHA105[_s + "ādhipati"] = "yếu tố chủ đạo " + _v            # as 1-02 sampayuttādhipati
    SANKILITTHA105[_s + "acittasamaṅgissa"] = "người có được tâm " + _v  # as 1-01 kusalacittasamaṅgissa

# ============================================================================ T105: this chapter's other words
T105 = dict(SANKILITTHA105)

OVERRIDES = {
    # «2-6 Sahajāta-paccaya-nissaya-saṃsaṭṭha-sampayuttavāro» «2-6 Mục về sự cùng sinh, mục về sự làm điều kiện, …»:
    # heading fragments split at a hyphen take the whole Vietnamese phrase (coordinator rule)
    "7-1-1-1-8-7-0": {"Sahajāta": "mục về sự cùng sinh", "paccaya": "mục về sự làm điều kiện",
                      "saṃsaṭṭha": "mục về sự hòa lẫn"},
}

ALLOWED = {}


def value105(kw, kws, text, pali=None, table=None):
    t = dict(T105)
    if table:
        t.update(table)
    return M104.value104(kw, kws, text, pali, t)


def resolver():
    vi, pi = read_vietnamese(PART), read_pali(PART)

    def resolve(bid, kw, kws):
        ov = OVERRIDES.get(bid, {})
        if kw in ov:
            return ov[kw]
        return value105(kw, kws, vi.get(bid, ""), pi.get(bid, ""))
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
