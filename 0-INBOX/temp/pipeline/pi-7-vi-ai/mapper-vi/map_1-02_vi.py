"""pi-7 (Paṭṭhāna) Pāli->Vietnamese keyword map, chapter 1-02-vedanattika (sets the triplet-member values of the
triplet chapters: the vedanā members).

usage: python -I -X utf8 -B map_1-02_vi.py                   (writes 1-02-vedanattika.mapped.md and verifies it)
       python -I -X utf8 -B map_1-02_vi.py dump [LO HI] [miss] (distinct keyword=value; writes nothing)
       python -I -X utf8 -B map_1-02_vi.py show BID … [pi] [miss]   (segments by block id; writes nothing)

Importing this module builds nothing. Resolver: OVERRIDES[bid][kw] -> map_1-01_vi.value101(kw, kws, text, pali, T102).
Later triplet chapters: VEDANA102 (the vedanā members in their forms) and T102 (this chapter's table).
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


M101 = _load("map_101", "map_1-01_vi.py")
value101 = M101.value101

PART = "1-02-vedanattika"

# ============================================================================ VEDANA102: the vedanā triplet members
# «Hiện tượng gắn liền với cảm giác dễ chịu / khó chịu / không khó chịu cũng không dễ chịu» (pi-1 / pi-2 / pi-3 words).
VEDANA102 = {
    "sukhāya": "dễ chịu", "dukkhāya": "khó chịu",          # vedanā member (not pi-4 / pi-5 «khổ đau»: other sense;
    "adukkhamasukhāya": "không khó chịu cũng không dễ chịu",  #  in 7-3-53 / 55 dukkhāya stands first in «dukkhāya
    "vedanāya": "cảm giác",                                   #  vedanāya»; «khổ đau» is dukkhaṃ, no keyword)
    # sahagata kinds of the explanation («một khối có sự khó chịu đi kèm, có thức qua thân đi kèm»)
    "sukhasahagataṃ": "có sự dễ chịu đi kèm", "sukhasahagatassa": "có sự dễ chịu đi kèm",
    "dukkhasahagataṃ": "có sự khó chịu đi kèm", "dukkhasahagatassa": "có sự khó chịu đi kèm",
    "kāyaviññāṇasahagataṃ": "có thức qua thân đi kèm", "kāyaviññāṇasahagatassa": "có thức qua thân đi kèm",
    "catuviññāṇasahagataṃ": "có bốn loại thức đi kèm",      # as 1-01 pañcaviññāṇasahagataṃ «có năm loại thức đi kèm»
    # compounds with the member (Vietnamese order as the text writes it)
    "sampayuttacittasamaṅgissa": "người có được tâm gắn liền",   # «tâm của người có được tâm gắn liền với cảm giác …»
    "sampayuttādhipati": "yếu tố chủ đạo gắn liền",             # «yếu tố chủ đạo gắn liền với cảm giác …» (kusalādhipati)
}

# ============================================================================ T102: this chapter's other words
T102 = dict(VEDANA102)
T102.update({
    "upapatticittassa": "tâm tái sinh", "cuticittaṃ": "tâm lúc chết",        # pi-6 upapatticittassa «tâm tái sinh»
    "vipākamanodhātuyā": "yếu tố ý là quả của nghiệp",                       # as Vipākamanodhātu (chain)
    "ariyā": "bậc thánh",                         # «Các bậc thánh … quán xét» (pi-1 / pi-2 / pi-4; not pi-5 «cao quý»)
    "patthanaṃ": "sự mong ước",                   # as 1-01 patthanāya
    "saddhāpañcamakesu": "năm mục khởi đầu bằng niềm tin",   # «(ở năm mục khởi đầu bằng niềm tin, nên đưa vào …)»
    "kusalattikassa": "bộ ba về thiện",           # «của bộ ba về thiện» (genitive «của» = frame, as kusalattike)
    "sajjhāyamaggena": "theo lối tụng đọc",       # as vācanāmaggena
    "gaṇitā": "đã được đếm",                      # as gaṇitaṃ
})

# the category participle sampayutta- vs the Sampayuttavāra verb
_SAMP = {"sampayutto", "sampayuttā", "sampayuttaṃ", "sampayuttassa", "sampayutte", "sampayuttena", "sampayuttāya",
         "sampayuttānaṃ"}
_VERB_OBJ = {"dhammaṃ", "dhamme", "khandhaṃ", "khandhe"}


def sampayutta_value(kw, text, pali):
    """sampayutt- after its member («sukhāya vedanāya sampayutto dhammo» «hiện tượng gắn liền với cảm giác dễ chịu»)
    = the category participle «gắn liền» (pi-1 … pi-5 chain: the «với» belongs to the case of the member); after an
    accusative object (Sampayuttavāra «… dhammaṃ sampayutto …» «Gắn liền với hiện tượng …») = the vāra verb «gắn liền
    với» (FRAMES101). The keyword's first occurrence in the Pāli decides (first-rendering rule)."""
    kl = lc(kw).lower()
    if kl not in _SAMP or not pali:
        return None
    m = re.search(r"(\S+)\s+" + re.escape(kl) + r"(?!\w)", pali.lower())
    if m and m.group(1).strip("(…,.;") in _VERB_OBJ:
        return pick(text, "gắn liền với", "gắn liền")
    return pick(text, "gắn liền") or "gắn liền"


def mixed_value(kw, text):
    """dosaṃ / mohaṃ: «sự sân hận» / «sự si mê» where the text writes the nominaliser, else «sân hận» / «si mê»."""
    kl = lc(kw).lower()
    if kl == "dosaṃ":
        return pick(text, "sự sân hận", "sân hận")
    if kl == "mohaṃ":
        return pick(text, "sự si mê", "si mê")
    return None


OVERRIDES = {}

ALLOWED = {}


def value102(kw, kws, text, pali=None, table=None):
    """sampayutta rule -> dosaṃ / mohaṃ -> (table + T102) -> map_1-01_vi.value101."""
    v = sampayutta_value(kw, text, pali)
    if v is not None:
        return v
    v = mixed_value(kw, text)
    if v is not None:
        return v
    t = dict(T102)
    if table:
        t.update(table)
    return value101(kw, kws, text, pali, t)


def resolver():
    vi, pi = read_vietnamese(PART), read_pali(PART)

    def resolve(bid, kw, kws):
        ov = OVERRIDES.get(bid, {})
        if kw in ov:
            return ov[kw]
        return value102(kw, kws, vi.get(bid, ""), pi.get(bid, ""))
    return resolve


def build():
    n = build_part(PART, resolver())
    print(PART, "written", n, "lines")
    verify(PART, ALLOWED)


def dump(lo=0, hi=10 ** 6, only_miss=False):
    vi, pi = read_vietnamese(PART), read_pali(PART)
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
