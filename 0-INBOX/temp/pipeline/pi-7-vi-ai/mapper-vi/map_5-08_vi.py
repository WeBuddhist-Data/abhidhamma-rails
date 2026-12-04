"""pi-7 (Paṭṭhāna) Pāli->Vietnamese keyword map, chapter 5-08-paccaniya-dukaduka (Dhammapaccanīye dukadukapaṭṭhānaṃ:
negated pair with negated pair; end of the Paccanīya).

usage: python -I -X utf8 -B map_5-08_vi.py                   (writes 5-08-paccaniya-dukaduka.mapped.md, verifies)
       python -I -X utf8 -B map_5-08_vi.py dump [LO HI] [miss] (distinct keyword=value; writes nothing)
       python -I -X utf8 -B map_5-08_vi.py show BID … | range LO HI [pi] [miss]   (segments; writes nothing)
       python -I -X utf8 -B map_5-08_vi.py newpairs [LO HI]   (pairs not in any earlier pi-7 mapped file; writes nothing)

Importing this module builds nothing. Resolver: OVERRIDES[bid][kw] -> value508(kw, kws, text, pali)
= your table → T508 → map_5-07_vi.value507 (whole chain 5-07 … 1-01).
"""
import importlib.util
import pathlib
import re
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


M507 = _load("map_507", "map_5-07_vi.py")
M506 = M507.M506
M505 = M507.M505
M504 = M507.M504
M503 = M507.M503
M502 = M507.M502
M501 = M507.M501
M415 = M507.M415
M402 = M507.M402
M301 = M507.M301
pick, lc, present, NDE, GAP = M.pick, M.lc, M.present, M.NDE, M.GAP

PART = "5-08-paccaniya-dukaduka"
PREV = M507.value507

T508 = {}


def value508(kw, kws, text, pali=None, table=None):
    """OVERRIDES aside: your table → T508 → map_5-07_vi.value507."""
    if table and lc(kw) in table:
        return table[lc(kw)]
    t = dict(T508)
    if table:
        t.update(table)

    def chain(k, ks, tx, pi):
        return PREV(k, ks, tx, pi, t)
    return chain(kw, kws, text, pali)


OVERRIDES = {}

ALLOWED = {}

VALUE = value508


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
