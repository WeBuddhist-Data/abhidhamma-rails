"""pi-7 (Paṭṭhāna) Pāli->Vietnamese keyword map, chapter 4-14-dukatika-saranaduka (the Piṭṭhiduka pairs with the
Kusalattika, second half; mirrors 4-13).

usage: python -I -X utf8 -B map_4-14_vi.py                   (writes 4-14-dukatika-saranaduka.mapped.md, verifies)
       python -I -X utf8 -B map_4-14_vi.py dump [LO HI] [miss] (distinct keyword=value; writes nothing)
       python -I -X utf8 -B map_4-14_vi.py show BID … | range LO HI [pi] [miss]   (segments; writes nothing)
       python -I -X utf8 -B map_4-14_vi.py newpairs [LO HI]   (pairs not in any earlier pi-7 mapped file; writes nothing)

Importing this module builds nothing. Resolver: OVERRIDES[bid][kw] -> value414(kw, kws, text, pali)
= your table → map_4-02_vi.combined_rules (PADA414) → map_4-10_vi.note_ref_rules → map_4-13_vi.term_ref_value →
T414 → map_4-13_vi.value413 (whole chain 4-13 … 1-01).
"""
import importlib.util
import pathlib
import sys

sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import map_common_vi as M  # noqa: E402,F401
from map_common_vi import build_part, verify  # noqa: E402


def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, HERE / fn)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


M413 = _load("map_413", "map_4-13_vi.py")
M410 = M413.M410
M402 = M413.M402
M301 = M402.M301
M101 = M402.M101
pick, lc, present, NDE = M.pick, M.lc, M.present, M.NDE

PART = "4-14-dukatika-saranaduka"
PREV = M413.value413

PADA414 = {}

T414 = {}

# short triplet names in a dukatika heading («Saraṇaduka-micchattattikaṃ» «… với bộ ba về những gì cố định theo hướng
# sai lầm»): the full triplet heading (zeroshot coordinator, 5-03: «short triplet names take the full sample
# headings»); {short keyword: full keyword the chain holds}. Later chapters may extend it.
SHORT_TIKA = {"micchattattikaṃ": "micchattaniyatattikaṃ",
              "sanidassanattikaṃ": "sanidassanasappaṭighattikaṃ"}


def short_tika_value(kw, text, pali, value, short=SHORT_TIKA):
    """A short triplet name = the heading of its full name, where the segment has it."""
    k = kw[:1].lower() + kw[1:]
    full = short.get(k)
    if not full:
        return None
    v = value(full, [full], text, pali)
    return v if v and v.startswith("bộ ba") and present(v, text) else None


OVERRIDES = {}

ALLOWED = {}


def value414(kw, kws, text, pali=None, table=None):
    """OVERRIDES aside: your table → combined_rules (PADA414) → short_tika_value → note_ref_rules → term_ref_value →
    T414 → map_4-13_vi.value413."""
    if table and lc(kw) in table:
        return table[lc(kw)]
    t = dict(T414)
    if table:
        t.update(table)

    def chain(k, ks, tx, pi):
        return PREV(k, ks, tx, pi, t)
    v = M402.combined_rules(kw, text, pali, chain, PADA414)
    if v is not None:
        return v
    v = short_tika_value(kw, text, pali, chain)
    if v is not None:
        return v
    v = M410.note_ref_rules(kw, text, pali, chain)
    if v is not None:
        return v
    v = M413.term_ref_value(kw, text, pali, chain)
    if v is not None:
        return v
    return chain(kw, kws, text, pali)


VALUE = value414


def resolver():
    return M301.resolver(PART, VALUE, OVERRIDES)


def build():
    n = build_part(PART, resolver())
    print(PART, "written", n, "lines")
    verify(PART, ALLOWED)


def newpairs(lo=0, hi=10 ** 6):
    """keyword=value pairs of this chapter not found in any earlier pi-7 mapped file (read-only audit)."""
    seen = set()
    for f in HERE.glob("*.mapped.md"):
        if f.name.startswith(PART):
            continue
        for line in f.read_text(encoding="utf-8").splitlines():
            if "] " in line:
                seen.update(line.split("] ", 1)[1].split(", "))
    res = resolver()
    out = {}
    for i, (bid, kws) in enumerate(M.read_keywords(PART)):
        if not lo <= i < hi:
            continue
        for kw in kws:
            p = f"{kw}={res(bid, kw, kws)}"
            if p not in seen:
                out.setdefault(p, []).append(bid)
    for p, b in sorted(out.items()):
        print(p, len(b), b[:3])
    print("new pairs", len(out))


if __name__ == "__main__":
    if sys.argv[1:2] == ["newpairs"]:
        newpairs(*(int(x) for x in sys.argv[2:4]))
    elif M301.main(sys.argv[1:], PART, resolver()):
        build()
