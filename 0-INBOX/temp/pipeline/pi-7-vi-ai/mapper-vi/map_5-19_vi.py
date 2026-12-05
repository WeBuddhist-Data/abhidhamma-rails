"""pi-7 (Paṭṭhāna) Pāli->Vietnamese keyword map, chapter 5-19-paccaniyanuloma-tikatika (Dhammapaccanīyānulome
tikatikapaṭṭhānaṃ: negated triplet-with-triplet basis, positive triplet-with-triplet outcome).

usage: python -I -X utf8 -B map_5-19_vi.py                   (writes 5-19-paccaniyanuloma-tikatika.mapped.md, verifies)
       python -I -X utf8 -B map_5-19_vi.py dump [LO HI] [miss] (distinct keyword=value; writes nothing)
       python -I -X utf8 -B map_5-19_vi.py show BID … | range LO HI [pi] [miss]   (segments; writes nothing)
       python -I -X utf8 -B map_5-19_vi.py newpairs [LO HI]   (pairs not in any earlier pi-7 mapped file; writes nothing)

Importing this module builds nothing. Resolver: OVERRIDES[bid][kw] -> value519(kw, kws, text, pali)
= your table → T519 → map_5-18_vi.value518 (whole chain 5-18 … 1-01, paccanīyānuloma slot mode kept).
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


M518 = _load("map_518", "map_5-18_vi.py")
M517 = M518.M517
M516 = M518.M516
M514 = M518.M514
M510 = M518.M510
assert M510.SLOT_MODE == M510.PACCANIYANULOMA_POS   # paccanīyānuloma slots kept
M415 = M518.M415
M301 = M518.M301
pick, lc, present, NDE, GAP = M.pick, M.lc, M.present, M.NDE, M.GAP

PART = "5-19-paccaniyanuloma-tikatika"
PREV = M518.value518

T519 = {}


def dvaya_value(kw, text, pali, value):
    """<X>ttikadvayaṃ (heading fragment «Kusalattika-atītattikadvayaṃ» «Bộ ba về thiện với cặp bộ ba về những gì thuộc
    quá khứ»; zeroshot 5-15 / 5-18 / 5-19 dvaya «cặp») = «cặp » + the chain's <X>ttikaṃ heading. None = no rule."""
    k = kw[:1].lower() + kw[1:]
    m = re.match(r"(.+ttik)advay(?:aṃ|a)$", k)
    if not m:
        return None
    head = value(m.group(1) + "aṃ", [m.group(1) + "aṃ"], text, pali)
    if head and head.startswith("bộ ba") and present("cặp " + head, text):
        return "cặp " + head
    return None


def value519(kw, kws, text, pali=None, table=None):
    """OVERRIDES aside: your table → T519 → dvaya_value → map_5-18_vi.value518."""
    if table and lc(kw) in table:
        return table[lc(kw)]
    t = dict(T519)
    if table:
        t.update(table)

    def chain(k, ks, tx, pi):
        return PREV(k, ks, tx, pi, t)
    v = dvaya_value(kw, text, pali, chain)
    if v is not None:
        return v
    return chain(kw, kws, text, pali)


OVERRIDES = {}

ALLOWED = {}

VALUE = value519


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
