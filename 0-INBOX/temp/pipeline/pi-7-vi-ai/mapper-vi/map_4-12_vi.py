"""pi-7 (Paṭṭhāna) Pāli->Vietnamese keyword map, chapter 4-12-dukatika-kilesaduka (the kilesa pairs with the
Kusalattika).

usage: python -I -X utf8 -B map_4-12_vi.py                   (writes 4-12-dukatika-kilesaduka.mapped.md, verifies)
       python -I -X utf8 -B map_4-12_vi.py dump [LO HI] [miss] (distinct keyword=value; writes nothing)
       python -I -X utf8 -B map_4-12_vi.py show BID … | range LO HI [pi] [miss]   (segments; writes nothing)
       python -I -X utf8 -B map_4-12_vi.py newpairs [LO HI]   (pairs not in any earlier pi-7 mapped file; writes nothing)

Importing this module builds nothing. Resolver: OVERRIDES[bid][kw] -> value412(kw, kws, text, pali)
= your table → map_4-02_vi.combined_rules (PADA412) → map_4-10_vi.note_ref_rules → T412 → map_4-11_vi.value411
(whole chain 4-11 … 1-01).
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


M411 = _load("map_411", "map_4-11_vi.py")
M410 = M411.M410
M402 = M411.M402
M301 = M402.M301
M101 = M402.M101
pick, lc, present, NDE = M.pick, M.lc, M.present, M.NDE

PART = "4-12-dukatika-kilesaduka"
PREV = M411.value411

PADA412 = {}

T412 = {}

OVERRIDES = {}

ALLOWED = {}


def value412(kw, kws, text, pali=None, table=None):
    """OVERRIDES aside: your table → combined_rules (PADA412) → note_ref_rules → T412 → map_4-11_vi.value411."""
    if table and lc(kw) in table:
        return table[lc(kw)]
    t = dict(T412)
    if table:
        t.update(table)

    def chain(k, ks, tx, pi):
        return PREV(k, ks, tx, pi, t)
    v = M402.combined_rules(kw, text, pali, chain, PADA412)
    if v is not None:
        return v
    v = M410.note_ref_rules(kw, text, pali, chain)
    if v is not None:
        return v
    return chain(kw, kws, text, pali)


VALUE = value412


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
