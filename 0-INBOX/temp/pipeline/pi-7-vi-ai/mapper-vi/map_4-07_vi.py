"""pi-7 (Paṭṭhāna) Pāli->Vietnamese keyword map, chapter 4-07-dukatika-ganthaduka (the gantha pairs with the
Kusalattika).

usage: python -I -X utf8 -B map_4-07_vi.py                   (writes 4-07-dukatika-ganthaduka.mapped.md, verifies)
       python -I -X utf8 -B map_4-07_vi.py dump [LO HI] [miss] (distinct keyword=value; writes nothing)
       python -I -X utf8 -B map_4-07_vi.py show BID … | range LO HI [pi] [miss]   (segments; writes nothing)
       python -I -X utf8 -B map_4-07_vi.py newpairs [LO HI]   (pairs not in any earlier pi-7 mapped file; writes nothing)

Importing this module builds nothing. Resolver: OVERRIDES[bid][kw] -> value407(kw, kws, text, pali)
= your table → map_4-02_vi.combined_rules (PADA407) → T407 → map_4-06_vi.value406 (whole chain 4-06 … 1-01).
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


M406 = _load("map_406", "map_4-06_vi.py")
M402 = M406.M402
M301 = M402.M301
M101 = M402.M101
pick, lc, present, NDE = M.pick, M.lc, M.present, M.NDE

PART = "4-07-dukatika-ganthaduka"
PREV = M406.value406

PADA407 = {}

T407 = {
    # «(saṃkhittaṃ, lokiyalokuttaragamanasadisaṃ)» «(đã được tóm lược, giống như hướng đi của những gì thuộc thế gian
    # và vượt thế gian)»: one fused keyword = the whole phrase (X-gamanasadisaṃ «giống như hướng đi …», as 3-01
    # dutiyagamanasadisaṃ; the reference «những gì thuộc thế gian và vượt thế gian» as written, zeroshot 4-07)
    "lokiyalokuttaragamanasadisaṃ": "giống như hướng đi của những gì thuộc thế gian và vượt thế gian",
}

OVERRIDES = {}

ALLOWED = {}


def value407(kw, kws, text, pali=None, table=None):
    """OVERRIDES aside: your table → combined_rules (PADA407) → T407 → map_4-06_vi.value406."""
    if table and lc(kw) in table:
        return table[lc(kw)]
    t = dict(T407)
    if table:
        t.update(table)

    def chain(k, ks, tx, pi):
        return PREV(k, ks, tx, pi, t)
    v = M402.combined_rules(kw, text, pali, chain, PADA407)
    if v is not None:
        return v
    return chain(kw, kws, text, pali)


VALUE = value407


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
