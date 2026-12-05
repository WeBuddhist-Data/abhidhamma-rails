"""pi-7 (Paṭṭhāna) Pāli->Vietnamese keyword map, chapter 4-21-tikaduka-sauttaraduka (the Kusalattika with the
sauttara pair and every triplet with the saraṇa pair; end of the Tikaduka anuloma and of the fourth book part).

usage: python -I -X utf8 -B map_4-21_vi.py                   (writes 4-21-tikaduka-sauttaraduka.mapped.md, verifies)
       python -I -X utf8 -B map_4-21_vi.py dump [LO HI] [miss] (distinct keyword=value; writes nothing)
       python -I -X utf8 -B map_4-21_vi.py show BID … | range LO HI [pi] [miss]   (segments; writes nothing)
       python -I -X utf8 -B map_4-21_vi.py newpairs [LO HI]   (pairs not in any earlier pi-7 mapped file; writes nothing)

Importing this module builds nothing. Resolver: OVERRIDES[bid][kw] -> value421(kw, kws, text, pali)
= your table → T421 → map_4-20_vi.value420 (whole chain 4-20 … 1-01).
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


M420 = _load("map_420", "map_4-20_vi.py")
M419 = M420.M419
M418 = M420.M418
M417 = M420.M417
M416 = M420.M416
M415 = M420.M415
M402 = M420.M402
M301 = M420.M301
pick, lc, present, NDE, GAP = M.pick, M.lc, M.present, M.NDE, M.GAP

PART = "4-21-tikaduka-sauttaraduka"
PREV = M420.value420

T421 = {}


def value421(kw, kws, text, pali=None, table=None):
    """OVERRIDES aside: your table → T421 → map_4-20_vi.value420."""
    if table and lc(kw) in table:
        return table[lc(kw)]
    t = dict(T421)
    if table:
        t.update(table)
    return PREV(kw, kws, text, pali, t)


OVERRIDES = {}

ALLOWED = {}

VALUE = value421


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
