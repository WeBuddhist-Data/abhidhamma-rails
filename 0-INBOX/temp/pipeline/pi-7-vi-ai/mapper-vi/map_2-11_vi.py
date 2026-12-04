"""pi-7 (Paṭṭhāna) Pāli->Vietnamese keyword map, chapter 2-11-maggarammanattika (sets the maggārammaṇa triplet members).

usage: python -I -X utf8 -B map_2-11_vi.py                   (writes 2-11-maggarammanattika.mapped.md and verifies it)
       python -I -X utf8 -B map_2-11_vi.py dump [LO HI] [miss] (distinct keyword=value; writes nothing)
       python -I -X utf8 -B map_2-11_vi.py show BID … | range LO HI [pi] [miss]   (segments; writes nothing)
       python -I -X utf8 -B map_2-11_vi.py ctx "kw1|kw2" [N] [W]  (Pāli / Vietnamese line pairs; writes nothing)

Importing this module builds nothing. Resolver: OVERRIDES[bid][kw] -> value211(kw, kws, text, pali)
= map_2-10_vi.value210 (→ 2-09 … 2-01 → 1-05 … 1-01 chains) with T211.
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


M210 = _load("map_210", "map_2-10_vi.py")
M201 = M210.M201
M101 = M210.M101

PART = "2-11-maggarammanattika"

# ============================================================================ MAGGA211: the maggārammaṇa members
# «hiện tượng lấy con đường làm đối tượng / lấy con đường làm gốc rễ / lấy con đường làm yếu tố chủ đạo» (the text
# writes the three members whole, as pi-1 1-M1-16 «lấy … làm đối tượng / gốc rễ / yếu tố chủ đạo»): every case form.
_STEMS = {"maggārammaṇ": "lấy con đường làm đối tượng", "maggahetuk": "lấy con đường làm gốc rễ"}
_ENDS = ("o", "ā", "aṃ", "e", "ānaṃ", "assa", "añca", "āni", "a", "ehi", "esu", "āya", "ena", "ānañca", "āyañca",
         "o ca", "assa ca")
MAGGA211 = {}
for _s, _v in _STEMS.items():
    for _e in _ENDS:
        MAGGA211[_s + _e] = _v
    MAGGA211[_s + "acittasamaṅgissa"] = "người có được tâm " + _v
# maggādhipati (-in stem): -i, -ī, -ino, -inaṃ, -īnaṃ, -issa, -iñca, -iṃ …
_ADH = "lấy con đường làm yếu tố chủ đạo"
for _e in ("i", "ī", "ino", "inaṃ", "īnaṃ", "issa", "iñca", "iṃ", "inā", "iyā", "inī", "ino ca", "issa ca", "īnañca"):
    MAGGA211["maggādhipat" + _e] = _ADH

# ============================================================================ T211: this chapter's other words
T211 = dict(MAGGA211)
T211.update({
    # «Nương tựa mạnh mẽ tự nhiên – sự quán xét làm điều kiện … cho sự quán xét» (as 2-08 «sự quán xét về …»; the
    # chain's «sự xem xét lại» was another text's sense)
    "paccavekkhaṇā": "sự quán xét", "paccavekkhaṇāya": "sự quán xét",
    # «(khi lấy trường hợp không do điều kiện đối tượng, …)»: locative absolute keeps «khi» (1-01 rule)
    "gahite": "khi lấy",
    # proposal (not a keyword here): «biết tâm của người có được tâm lấy con đường làm yếu tố chủ đạo»
    "maggādhipaticittasamaṅgissa": "người có được tâm lấy con đường làm yếu tố chủ đạo",
})

OVERRIDES = {}

ALLOWED = {}


def value211(kw, kws, text, pali=None, table=None):
    t = dict(T211)
    if table:
        t.update(table)
    return M210.value210(kw, kws, text, pali, t)


VALUE = value211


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
