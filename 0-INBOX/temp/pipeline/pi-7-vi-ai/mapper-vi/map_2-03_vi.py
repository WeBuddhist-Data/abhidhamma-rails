"""pi-7 (Paṭṭhāna) Pāli->Vietnamese keyword map, chapter 2-03-dassanenapahatabbattika (sets the dassanena triplet
members).

usage: python -I -X utf8 -B map_2-03_vi.py                   (writes 2-03-dassanenapahatabbattika.mapped.md, verifies)
       python -I -X utf8 -B map_2-03_vi.py dump [LO HI] [miss] (distinct keyword=value; writes nothing)
       python -I -X utf8 -B map_2-03_vi.py show BID … | range LO HI [pi] [miss]   (segments; writes nothing)
       python -I -X utf8 -B map_2-03_vi.py ctx "kw1|kw2" [N] [W]  (Pāli / Vietnamese line pairs; writes nothing)

Importing this module builds nothing. Resolver: OVERRIDES[bid][kw] -> value203(kw, kws, text, pali)
= map_2-02_vi.value202 (→ 2-01 → 1-05 … 1-01 chains) with T203.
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


M202 = _load("map_202", "map_2-02_vi.py")
M201 = M202.M201
M101 = M202.M101

PART = "2-03-dassanenapahatabbattika"

# ============================================================================ DASSANA203: the dassanena triplet members
# «hiện tượng cần dứt bỏ bằng sự thấy chân lý / cần dứt bỏ bằng sự tu tập / không cần dứt bỏ bằng sự thấy chân lý cũng
# không cần dứt bỏ bằng sự tu tập». The members are separate keywords (Dassanena / Bhāvanāya / nevadassanena /
# nabhāvanāya + pahātabb-): dassanena = «sự thấy chân lý», bhāvanāya = «sự tu tập» (pi-1 MATRIX / pi-3: the
# instrumental «bằng» stands with «cần dứt bỏ», which renders pahātabb-); pahātabb- = «cần dứt bỏ» in every form.
# The fused negatives keep their «không» with « … » over the repeated «cần dứt bỏ bằng» (pahātabb-): nevadassanena =
# «không … sự thấy chân lý», nabhāvanāya = «không … sự tu tập» (the correlative «cũng» of neva … na is frame, as
# «vừa … vừa»).
DASSANA203 = {
    "dassanena": "sự thấy chân lý", "bhāvanāya": "sự tu tập",
    "nevadassanena": "không … sự thấy chân lý", "nabhāvanāya": "không … sự tu tập",
}
for _e in ("o", "ā", "aṃ", "e", "ānaṃ", "assa", "añca", "āni", "a", "ehi", "esu", "āya", "ena", "ānañca", "āyañca"):
    DASSANA203["pahātabb" + _e] = "cần dứt bỏ"
DASSANA203["pahātabbacittasamaṅgissa"] = "người có được tâm cần dứt bỏ"   # «… người có được tâm cần dứt bỏ bằng sự
DASSANA203["pahātabbādhipati"] = "yếu tố chủ đạo cần dứt bỏ"              #  thấy chân lý» (dassanena = its own kw)

# ============================================================================ T203: this chapter's other words
T203 = dict(DASSANA203)
T203.update({
    "sakabhaṇḍe": "tài sản của mình",           # «Sự tham đắm do ý muốn đối với tài sản của mình …»
    "cakkhundriyañca": "năng lực mắt",
})

OVERRIDES = {}

ALLOWED = {}


def value203(kw, kws, text, pali=None, table=None):
    if lc(kw).lower() == "anumajjantena":         # «theo sát» (2-01) / «rà soát lần lượt» (2-02) / «rà soát» (here)
        v = pick(text, "theo sát", "rà soát lần lượt", "rà soát")
        if v:
            return v
    t = dict(T203)
    if table:
        t.update(table)
    return M202.value202(kw, kws, text, pali, t)


VALUE = value203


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
