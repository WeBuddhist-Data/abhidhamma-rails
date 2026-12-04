"""pi-7 (Paṭṭhāna) Pāli->Vietnamese keyword map, chapter 2-14-atitarammanattika (sets the atītārammaṇa triplet
members).

usage: python -I -X utf8 -B map_2-14_vi.py                   (writes 2-14-atitarammanattika.mapped.md and verifies it)
       python -I -X utf8 -B map_2-14_vi.py dump [LO HI] [miss] (distinct keyword=value; writes nothing)
       python -I -X utf8 -B map_2-14_vi.py show BID … | range LO HI [pi] [miss]   (segments; writes nothing)
       python -I -X utf8 -B map_2-14_vi.py ctx "kw1|kw2" [N] [W]  (Pāli / Vietnamese line pairs; writes nothing)

Importing this module builds nothing. Resolver: OVERRIDES[bid][kw] -> value214(kw, kws, text, pali)
= map_2-13_vi.value213 (→ 2-12 … 2-01 → 1-05 … 1-01 chains) with T214.
"""
import importlib.util
import pathlib
import re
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


M213 = _load("map_213", "map_2-13_vi.py")
M201 = M213.M201
M101 = M213.M101

PART = "2-14-atitarammanattika"

# ============================================================================ ARAMMANA214: the atītārammaṇa members
# «hiện tượng có đối tượng thuộc quá khứ / … thuộc tương lai / … thuộc hiện tại» (pi-1 «có đối tượng» + the 2-13
# member, as 2-08): the adjective in every case form.
_STEMS = {"atītārammaṇ": "có đối tượng thuộc quá khứ", "anāgatārammaṇ": "có đối tượng thuộc tương lai",
          "paccuppannārammaṇ": "có đối tượng thuộc hiện tại"}
_ENDS = ("o", "ā", "aṃ", "e", "ānaṃ", "assa", "añca", "āni", "a", "ehi", "esu", "āya", "ena", "ānañca", "āyañca",
         "o ca", "assa ca")
ARAMMANA214 = {}
for _s, _v in _STEMS.items():
    for _e in _ENDS:
        ARAMMANA214[_s + _e] = _v
    ARAMMANA214[_s + "ādhipati"] = "yếu tố chủ đạo " + _v
    ARAMMANA214[_s + "acittasamaṅgissa"] = "người có được tâm " + _v

# ============================================================================ T214: this chapter's other words
T214 = dict(ARAMMANA214)
# member + 2-13 member + cittasamaṅgissa «người có được tâm vừa có đối tượng thuộc quá khứ vừa thuộc hiện tại» (2-08
# rule: the whole phrase with its inner «vừa … vừa»); proposals (in the Pāli, not keywords here)
for _a, _av in _STEMS.items():
    for _b, _bv in (("atīta", "thuộc quá khứ"), ("anāgata", "thuộc tương lai"), ("paccuppanna", "thuộc hiện tại")):
        T214[_a + "a" + _b + "cittasamaṅgissa"] = "người có được tâm vừa " + _av + " vừa " + _bv
# «sự quán sát về vô thường / về khổ đau / về cái không phải tự ngã» (the -anupassanā compounds, as the text writes them)
for _s, _v in (("aniccānupassan", "sự quán sát về vô thường"), ("dukkhānupassan", "sự quán sát về khổ đau"),
               ("anattānupassan", "sự quán sát về cái không phải tự ngã")):
    for _e in ("ā", "āya", "aṃ"):
        T214[_s + _e] = _v
T214.update({
    "paṭisandhicittaṃ": "tâm kết nối tái sinh", "paṭisandhicittassa": "tâm kết nối tái sinh",
    "bhavaṅgassa": "dòng sống tiềm tàng",          # as PANHA101 Bhavaṅgaṃ
})

OVERRIDES = {
    # «(vipākaṃ atītārammaṇaṃ ekaṃ khandhaṃ, …)» «(tùy thuộc vào một khối là quả của nghiệp và có đối tượng thuộc quá
    # khứ, …)»: the adjective of khandhaṃ, not the condition accusative of 1-01 (condition_acc_value)
    "7-20-4": {"vipākaṃ": "quả của nghiệp"},
}

ALLOWED = {}


def bare_verb_value(kw, text, pali):
    """A bare atthi / natthi that stands as a verb in the Pāli (not joined by «-» into a condition run, e.g.
    «(adhipatiyā paṭisandhi natthi)» «(… không có sự kết nối tái sinh)») = the verb «có» / «không có» where the segment
    has it (2-04 override 7-10-112 as a rule); the chain gave the condition name, a presence hit from a Xpaccayā of the
    same segment."""
    k = kw.lower()
    if k not in ("atthi", "natthi") or not pali:
        return None
    m = re.search(r"(?<![\w-])" + k + r"(?![\w-])", pali.lower())
    if not m:
        return None
    v = "có" if k == "atthi" else "không có"
    return v if present(v, text) else None


def value214(kw, kws, text, pali=None, table=None):
    if not (table and kw in table):
        v = bare_verb_value(kw, text, pali)
        if v is not None:
            return v
    t = dict(T214)
    if table:
        t.update(table)
    return M213.value213(kw, kws, text, pali, t)


VALUE = value214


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
