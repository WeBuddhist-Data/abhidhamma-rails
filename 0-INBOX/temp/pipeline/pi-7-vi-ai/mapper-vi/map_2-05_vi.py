"""pi-7 (Paṭṭhāna) Pāli->Vietnamese keyword map, chapter 2-05-acayagamittika (sets the ācayagāmi triplet members).

usage: python -I -X utf8 -B map_2-05_vi.py                   (writes 2-05-acayagamittika.mapped.md and verifies it)
       python -I -X utf8 -B map_2-05_vi.py dump [LO HI] [miss] (distinct keyword=value; writes nothing)
       python -I -X utf8 -B map_2-05_vi.py show BID … | range LO HI [pi] [miss]   (segments; writes nothing)
       python -I -X utf8 -B map_2-05_vi.py ctx "kw1|kw2" [N] [W]  (Pāli / Vietnamese line pairs; writes nothing)

Importing this module builds nothing. Resolver: OVERRIDES[bid][kw] -> value205(kw, kws, text, pali)
= map_2-04_vi.value204 (→ 2-03 → 2-02 → 2-01 → 1-05 … 1-01 chains) with T205.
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


M204 = _load("map_204", "map_2-04_vi.py")
M201 = M204.M201
M101 = M204.M101

PART = "2-05-acayagamittika"

# ============================================================================ ACAYA205: the ācayagāmi triplet members
# «hiện tượng dẫn đến sự tích lũy / dẫn đến sự giảm trừ / không dẫn đến sự tích lũy cũng không dẫn đến sự giảm trừ»
# (pi-1 MATRIX ācaya sự tích lũy, apacaya sự giảm trừ, gāmino dẫn đến): the adjective in every case form of the -in stem.
_STEMS = {
    "ācayagām": "dẫn đến sự tích lũy",
    "apacayagām": "dẫn đến sự giảm trừ",
    "nevācayagāmināpacayagām": "không dẫn đến sự tích lũy cũng không dẫn đến sự giảm trừ",
}
_ENDS = ("ī", "iṃ", "ino", "inā", "inaṃ", "īnaṃ", "issa", "ini", "iñca", "iyā", "inī", "inīnaṃ", "īnañca", "ino ca",
         "issa ca", "imhi")
ACAYA205 = {}
for _s, _v in _STEMS.items():
    for _e in _ENDS:
        ACAYA205[_s + _e] = _v
    ACAYA205[_s + "icittasamaṅgissa"] = "người có được tâm " + _v     # proposals (as 1-01 kusalacittasamaṅgissa)
    ACAYA205[_s + "iādhipati"] = "yếu tố chủ đạo " + _v

# ============================================================================ T205: this chapter's other words
T205 = dict(ACAYA205)
T205.update({
    "dassitanayena": "theo phương pháp đã được chỉ ra",   # «nên được làm theo phương pháp đã được chỉ ra»
    "kusalasamāpattiṃ": "thành tựu thiền thiện",
    "paṭibhānapaṭisambhidāya": "hiểu biết thông suốt về tài ứng đáp",   # spelling of paṭibhānappaṭisambhidāya
})

OVERRIDES = {}

ALLOWED = {}

import map_sample_vi as S  # noqa: E402  (read-only: CONDITIONS)


def paccaye_value(kw, text):
    """Xpaccaye in a note («Ở điều kiện cùng sinh, trong mục về sự tùy thuộc, …», «Như ở điều kiện gốc rễ …») =
    «điều kiện X» (no «trường hợp»: not a count line; as 2-02 hetupaccaye, 2-04 atthipaccaye)."""
    kl = lc(kw).lower()
    if not kl.endswith("paccaye"):
        return None
    name = S.CONDITIONS.get(kl[:-len("paccaye")])
    return pick(text, "điều kiện " + name) if name else None


def value205(kw, kws, text, pali=None, table=None):
    v = paccaye_value(kw, text)
    if v is not None:
        return v
    t = dict(T205)
    if table:
        t.update(table)
    return M204.value204(kw, kws, text, pali, t)


VALUE = value205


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
