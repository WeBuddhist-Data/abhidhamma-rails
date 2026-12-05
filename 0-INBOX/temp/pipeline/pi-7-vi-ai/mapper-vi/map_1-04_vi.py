"""pi-7 (Paṭṭhāna) Pāli->Vietnamese keyword map, chapter 1-04-upadinnattika.

usage: python -I -X utf8 -B map_1-04_vi.py                   (writes 1-04-upadinnattika.mapped.md and verifies it)
       python -I -X utf8 -B map_1-04_vi.py dump [LO HI] [miss] (distinct keyword=value; writes nothing)
       python -I -X utf8 -B map_1-04_vi.py show BID … | range LO HI [pi] [miss]   (segments; writes nothing)

Importing this module builds nothing. Resolver: OVERRIDES[bid][kw] -> value104(kw, kws, text, pali)
= map_1-03_vi.value103 (dukkhaṃ rule, T103, map_1-02_vi.value102, map_1-01_vi.value101) with T104.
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


M103 = _load("map_103", "map_1-03_vi.py")
M101 = M103.M101

PART = "1-04-upadinnattika"

# ============================================================================ UPADINNA104: the upādinna triplet members
# «hiện tượng do nghiệp tạo ra và là đối tượng của sự bám víu / không do nghiệp tạo ra nhưng là đối tượng của sự bám
# víu / không do nghiệp tạo ra và không phải là đối tượng của sự bám víu»: the adjective in every case form (as the
# vipāka members of 1-03; «hiện tượng» = dhammaṃ / dhammo, the inner «là» / «nhưng là» kept as the text writes them).
_UPADINNA_STEMS = {
    "upādinnupādāniy": "do nghiệp tạo ra và là đối tượng của sự bám víu",
    "anupādinnupādāniy": "không do nghiệp tạo ra nhưng là đối tượng của sự bám víu",
    "anupādinnaanupādāniy": "không do nghiệp tạo ra và không phải là đối tượng của sự bám víu",
}
_ENDS = ("o", "ā", "aṃ", "e", "ānaṃ", "assa", "añca", "āni", "a", "ehi", "esu", "āya")
UPADINNA104 = {}
for _s, _v in _UPADINNA_STEMS.items():
    for _e in _ENDS:
        UPADINNA104[_s + _e] = _v

# ============================================================================ T104: this chapter's other words
T104 = dict(UPADINNA104)
T104.update({
    "upādinnattike": "bộ ba về những gì do nghiệp tạo ra",   # «trong bộ ba về những gì do nghiệp tạo ra» (FORMULAS -ttikaṃ)
    # «(Cả mục về sự làm điều kiện và mục về sự nương tựa đều giống nhau)»: -pi «cả … và …» is frame
    "paccayavāropi": "mục về sự làm điều kiện", "nissayavāropi": "mục về sự nương tựa",
    "saṃsaṭṭhavāropi": "mục về sự hòa lẫn", "sampayuttavāropi": "mục về sự gắn liền",
    "gaṇetabbā": "nên đếm",                       # as gaṇetabbaṃ
    "gambhīrā": "sâu xa", "sukhumatarā": "vi tế hơn",   # «cách đếm … thì sâu xa và vi tế hơn»
    "rāgassa": "sự tham đắm", "mānassa": "sự kiêu mạn",   # «cho sự tham đắm… cho sự kiêu mạn» (as rāgo / mānaṃ)
    "rūpāyatanañca": "lĩnh vực hình sắc",
})

OVERRIDES = {}

ALLOWED = {}

_KAYIKA = {"sukhaṃ": "sự dễ chịu", "sukhassa": "sự dễ chịu", "dukkhaṃ": "sự khó chịu", "dukkhassa": "sự khó chịu"}


def kayika_value(kw, text, pali):
    """kāyikaṃ sukhaṃ / kāyikassa dukkhassa «sự dễ chịu / sự khó chịu nơi thân» (kāyika = «nơi thân», PANHA101): the
    feeling noun keeps «sự» where its first occurrence in the Pāli follows kāyika-."""
    kl = lc(kw).lower()
    if kl not in _KAYIKA or not pali:
        return None
    m = re.search(r"(\S+)\s+" + re.escape(kl) + r"(?!\w)", pali.lower())
    if m and m.group(1).startswith("kāyik"):
        return pick(text, _KAYIKA[kl])
    return None


def adhipati_noun_value(kw, text, pali):
    """A free-standing adhipati (not a ghaṭanā-run member, not a heading): «anupādinnaanupādāniyā adhipati» «yếu tố chủ
    đạo không do nghiệp tạo ra …» = «yếu tố chủ đạo» (as 1-01 kusalādhipati «yếu tố chủ đạo thiện»)."""
    if lc(kw).lower() != "adhipati" or not pali or text.lstrip().startswith("#") or M101._in_run(kw, pali):
        return None
    return pick(text, "yếu tố chủ đạo")


def value104(kw, kws, text, pali=None, table=None):
    for f in (kayika_value, adhipati_noun_value):
        v = f(kw, text, pali)
        if v is not None:
            return v
    t = dict(T104)
    if table:
        t.update(table)
    return M103.value103(kw, kws, text, pali, t)


def resolver():
    vi, pi = read_vietnamese(PART), read_pali(PART)

    def resolve(bid, kw, kws):
        ov = OVERRIDES.get(bid, {})
        if kw in ov:
            return ov[kw]
        return value104(kw, kws, vi.get(bid, ""), pi.get(bid, ""))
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
