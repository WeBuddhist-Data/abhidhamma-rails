"""pi-7 (Paṭṭhāna) Pāli->Vietnamese keyword map, chapter 2-08-parittarammanattika (sets the parittārammaṇa triplet
members).

usage: python -I -X utf8 -B map_2-08_vi.py                   (writes 2-08-parittarammanattika.mapped.md and verifies it)
       python -I -X utf8 -B map_2-08_vi.py dump [LO HI] [miss] (distinct keyword=value; writes nothing)
       python -I -X utf8 -B map_2-08_vi.py show BID … | range LO HI [pi] [miss]   (segments; writes nothing)
       python -I -X utf8 -B map_2-08_vi.py ctx "kw1|kw2" [N] [W]  (Pāli / Vietnamese line pairs; writes nothing)

Importing this module builds nothing. Resolver: OVERRIDES[bid][kw] -> value208(kw, kws, text, pali)
= map_2-07_vi.value207 (→ 2-06 … 2-01 → 1-05 … 1-01 chains) with T208.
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


M207 = _load("map_207", "map_2-07_vi.py")
M201 = M207.M201
M101 = M207.M101

PART = "2-08-parittarammanattika"

# ============================================================================ ARAMMANA208: the parittārammaṇa members
# «hiện tượng có đối tượng hạn hẹp / có đối tượng rộng lớn / có đối tượng không thể đo lường» (pi-1 ārammaṇā «có đối
# tượng» + the 2-07 member): the adjective in every case form.
_STEMS = {"parittārammaṇ": "có đối tượng hạn hẹp", "mahaggatārammaṇ": "có đối tượng rộng lớn",
          "appamāṇārammaṇ": "có đối tượng không thể đo lường"}
_ENDS = ("o", "ā", "aṃ", "e", "ānaṃ", "assa", "añca", "āni", "a", "ehi", "esu", "āya", "ena", "ānañca", "āyañca",
         "o ca", "assa ca")
ARAMMANA208 = {}
for _s, _v in _STEMS.items():
    for _e in _ENDS:
        ARAMMANA208[_s + _e] = _v
    ARAMMANA208[_s + "ādhipati"] = "yếu tố chủ đạo " + _v
    ARAMMANA208[_s + "acittasamaṅgissa"] = "người có được tâm " + _v

# ============================================================================ T208: this chapter's other words
T208 = dict(ARAMMANA208)
T208.update({
    # «biết tâm của người có được tâm vừa có đối tượng không thể đo lường vừa không thể đo lường» (the inner «vừa …
    # vừa» renders the two members of the compound and stays, as the pi-5 inner connectives)
    "appamāṇārammaṇaappamāṇacittasamaṅgissa":
        "người có được tâm vừa có đối tượng không thể đo lường vừa không thể đo lường",
    # «quán xét sự quán xét về con đường / về tầng thiền thứ nhất …»
    "maggapaccavekkhaṇaṃ": "sự quán xét về con đường",
    "paṭhamajjhānapaccavekkhaṇaṃ": "sự quán xét về tầng thiền thứ nhất",
    "phalapaccavekkhaṇaṃ": "sự quán xét về thành quả", "nibbānapaccavekkhaṇaṃ": "sự quán xét về Niết-bàn",
})

OVERRIDES = {}

ALLOWED = {}


def value208(kw, kws, text, pali=None, table=None):
    t = dict(T208)
    if table:
        t.update(table)
    return M207.value207(kw, kws, text, pali, t)


VALUE = value208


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
