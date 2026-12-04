"""pi-7 (Paṭṭhāna) Pāli->Vietnamese keyword map, chapter 4-20-tikaduka-dassanenapahatabbaduka (the Kusalattika with
the Piṭṭhiduka pairs 83 … 98).

usage: python -I -X utf8 -B map_4-20_vi.py                   (writes 4-20-tikaduka-dassanenapahatabbaduka.mapped.md, verifies)
       python -I -X utf8 -B map_4-20_vi.py dump [LO HI] [miss] (distinct keyword=value; writes nothing)
       python -I -X utf8 -B map_4-20_vi.py show BID … | range LO HI [pi] [miss]   (segments; writes nothing)
       python -I -X utf8 -B map_4-20_vi.py newpairs [LO HI]   (pairs not in any earlier pi-7 mapped file; writes nothing)

Importing this module builds nothing. Resolver: OVERRIDES[bid][kw] -> value420(kw, kws, text, pali)
= your table → T420 → map_4-19_vi.value419 (whole chain 4-19 … 1-01).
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


M419 = _load("map_419", "map_4-19_vi.py")
M418 = M419.M418
M417 = M419.M417
M416 = M419.M416
M415 = M419.M415
M402 = M419.M402
M301 = M419.M301
pick, lc, present, NDE, GAP = M.pick, M.lc, M.present, M.NDE, M.GAP

PART = "4-20-tikaduka-dassanenapahatabbaduka"
PREV = M419.value419

T420 = {}


def value420(kw, kws, text, pali=None, table=None):
    """OVERRIDES aside: your table → T420 → map_4-19_vi.value419."""
    if table and lc(kw) in table:
        return table[lc(kw)]
    t = dict(T420)
    if table:
        t.update(table)
    return PREV(kw, kws, text, pali, t)


OVERRIDES = {}

ALLOWED = {}

VALUE = value420


def resolver():
    return M301.resolver(PART, VALUE, OVERRIDES)


def build():
    n = build_part(PART, resolver())
    print(PART, "written", n, "lines")
    verify(PART, ALLOWED)


if __name__ == "__main__":
    if sys.argv[1:2] == ["newpairs"]:
        M415.newpairs(*(int(x) for x in sys.argv[2:4]), part=PART, res=resolver())
    elif M301.main(sys.argv[1:], PART, resolver()):
        build()
